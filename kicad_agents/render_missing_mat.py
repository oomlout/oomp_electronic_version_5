"""Build and validate the mat for one externally staged studio render."""
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from PIL import Image

from kicad_agents import mat_package, mat_render_action as mat
from kicad_agents.publish_reviewed_display import validate, validate_images
from kicad_agents.render_missing import (
    RADIAL, RECIPES, ROOT, _REVIEWED_LED_RENDERERS, digest, read, required_adapter,
)
from kicad_agents.specialized_render_dispatch import validate_bundle, validate_standard_bundle

# Select devices only in this Blender process. Leave the user's saved preferences alone.
BLENDER_SETUP = """
import bpy, os, sys
sys.dont_write_bytecode = True
scene = bpy.context.scene
if scene.render.engine == 'CYCLES' and os.environ.get('OOMP_RENDER_BACKEND') != 'scalar':
    prefs = bpy.context.preferences.addons['cycles'].preferences
    for backend in ('OPTIX', 'CUDA'):
        try:
            prefs.compute_device_type = backend
            prefs.refresh_devices()
        except (TypeError, RuntimeError):
            continue
        if any(device.type == backend for device in prefs.devices):
            for device in prefs.devices:
                device.use = device.type == backend
            scene.cycles.device = 'GPU'
            print('Measuring mat GPU:', backend)
            break
    else:
        scene.cycles.device = 'CPU'
"""


def prepare(part, manifest, scratch):
    """Reuse the pinned mat worker with the same geometry used in the studio."""
    recipe = manifest["recipe"]
    model = recipe["model"]
    if "studio_bridge_sha256" in model:
        from kicad_agents import display_drawing_studio as drawing
        bridge = digest(drawing.__file__)
        if bridge != model["studio_bridge_sha256"]:
            raise ValueError("Drawing studio changed")
        generator = mat_package.checked_module(ROOT / model["relative_path"], model["sha256"])
        if generator.PART != part.name:
            raise ValueError("Drawing selected a different part")
        # Drawing models define solids(), unlike the older build() generators.
        with patch.object(mat_package, "package_geometry", lambda *_: drawing.geometry(generator)):
            mat_package.prepare(part, scratch)
        return {"entry": "display_drawing_studio.geometry", "sha256": bridge}
    if recipe["family"] == RADIAL:
        from kicad_agents import display_render_radial as radial
        if digest(radial.__file__) != manifest["renderer_source_sha256"]:
            raise ValueError("Radial renderer changed")
        with patch.object(mat_package, "checked_renderer", lambda *_: radial):
            mat_package.prepare(part, scratch)
    else:
        mat_package.prepare(part, scratch)


def validate_radial(folder, manifest, recipe):
    model = recipe["model"]
    geometry = manifest["model"]
    bounds = list(model["expected_bounds_mm"])
    bounds[2] += model["radial_stretch"]["extra_height"]
    expected = [a*b for a, b in zip(bounds, model.get("display_scale_xyz", [1]*3), strict=True)]
    if (geometry["sha256"] != model["sha256"] or geometry["radial_stretch"] != model["radial_stretch"]
            or manifest["marking"]["evidence_sha256"] != recipe["marking"]["evidence"]["sha256"]
            or manifest["marking"]["text"] != recipe["marking"]["text"]
            or not all(math.isclose(a, b, abs_tol=model["dimension_tolerance_mm"])
                       for a, b in zip(geometry["actual_bounds_mm"], expected, strict=True))):
        raise ValueError("Radial geometry or marking differs")
    validate_images(folder, manifest, recipe)


def build(folder):
    part = folder.parents[1]
    key = part.name
    manifest = read(folder / "manifest.json")
    recipe = read(ROOT / RECIPES)[key]
    if (manifest["part_id"] != key or manifest["recipe"] != recipe
            or manifest["purpose"] != "display_only"):
        raise ValueError("Studio selected a different part or recipe")
    reviewed = key in _REVIEWED_LED_RENDERERS and not required_adapter(recipe)
    if reviewed:
        validate(key, folder, _REVIEWED_LED_RENDERERS[key] + "_queue")
    elif recipe["family"] == RADIAL:
        validate_radial(folder, manifest, recipe)
    else:
        validate_images(folder, manifest, recipe)

    inputs = mat.inputs(folder)
    pixels = recipe["output"]["pixels"]
    with tempfile.TemporaryDirectory(dir=folder) as temp:
        scratch = Path(temp)
        source = prepare(part, manifest, scratch)
        subprocess.run([mat.blender_path(), "-b", str(mat.SCENE), "--python-exit-code", "1",
                        "--python-expr", BLENDER_SETUP,
                        "-P", str(mat.renderer_for(folder)), "--", str(scratch), str(pixels)], check=True)
        with Image.open(scratch / "mat.png") as image:
            if image.size != (pixels, pixels):
                raise ValueError("Unexpected mat dimensions")
            size = recipe["output"]["thumbnail_pixels"]
            image.thumbnail((size, size), Image.Resampling.LANCZOS)
            image.convert("RGB").save(scratch / "mat_preview.webp", quality=90, method=6)
        record = {"part_id": key, "inputs": inputs, "view": read(scratch / "view.json"),
                  "marking": manifest["marking"]["text"],
                  "artifacts": {name: digest(scratch / name) for name in mat.OUTPUTS}}
        if source:
            record["geometry_source"] = source
        for name in mat.OUTPUTS:
            (scratch / name).rename(folder / name)
        (folder / "mat_manifest.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf8")
    if not mat.current(folder):
        raise ValueError("Mat outputs or inputs changed during rendering")
    if required_adapter(recipe):
        validate_bundle(key, recipe, folder)
    elif not reviewed and recipe["family"] != RADIAL:
        validate_standard_bundle(key, recipe, folder)


if __name__ == "__main__":
    build(Path(sys.argv[1]))
