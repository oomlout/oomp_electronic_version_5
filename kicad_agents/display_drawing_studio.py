"""Studio bridge for small drawing-based packages. Default to geometry checks."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import yaml
from kicad_agents import display_render as studio


def recipe(model):
    folder = Path("config/zcode_part_details") / model.PART
    record = folder / "working.yaml"
    pdf = folder / "datsheet.pdf"
    part = yaml.safe_load((studio.ROOT / record).read_bytes())
    handoff = part["drawing_handoff"]
    dims = part["dimensions_mm"]
    height = dims.get("height") or sum(dims[field] for field in ("body_height", "post_length", "tail_length"))
    bounds = [dims["length"], dims["width"], round(height, 5)]
    if "peg_length" in dims:
        bounds = [dims["overall_width"], dims["length"], round(height + dims["peg_length"], 5)]
    if bounds != model.BOUNDS:
        raise ValueError("Recheck display dimensions against the drawing")
    literal = getattr(model, "MARKING", {})
    if literal and ("coating" not in model.MATERIALS or not literal["text"]):
        raise ValueError("A marked package needs text and a coating surface")
    return {
        "schema_version": 1, "family": part["taxonomy_2"], "package": model.PACKAGE,
        "represented_manufacturer": part["manufacturer"], "represented_mpn": part["part_number_manufacturer"],
        "model": {"relative_path": Path(model.__file__).resolve().relative_to(studio.ROOT).as_posix(),
                  "sha256": studio.digest(model.__file__), "source_url": part["datasheet_url"],
                  "copyright": "OOMP drawing-based display illustration", "license": "Project source, display only",
                  "expected_bounds_mm": model.BOUNDS, "dimension_tolerance_mm": .001,
                  "required_roles": list(model.MATERIALS), "studio_bridge_sha256": studio.digest(__file__)},
        "marking": {"policy": "unmarked_illustration", "text": "", "font_file": "arialbd.ttf",
                    "evidence": {"file": pdf.as_posix(), "sha256": studio.digest(studio.ROOT / pdf),
                                 "document": part["datasheet_note"], "page": model.PAGE,
                                 "source_record": record.as_posix(), "rule": handoff["marking"]},
                    "appearance_status": handoff["marking"], **literal},
        "appearance_status": handoff["model_reference"], "disable_bump_for": list(model.MATERIALS),
        "output": {"pixels": 1400, "samples": 256, "thumbnail_pixels": 480}}


def geometry(model):
    import numpy as np
    groups = defaultdict(lambda: {"vertices": [], "normals": [], "triangles": []})
    counts = Counter()
    for role, solid in model.solids():
        if not solid.isValid() or solid.Volume() <= 0:
            raise ValueError("Invalid display solid for " + role)
        counts[role] += 1
        group = groups[role]
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.002, .10)
            offset = len(group["vertices"])
            group["vertices"].extend(v.toTuple() for v in vertices)
            group["normals"].extend(face.normalAt(v).toTuple() for v in vertices)
            group["triangles"].extend(tuple(i + offset for i in t) for t in triangles)
    if groups.keys() != model.MATERIALS.keys():
        raise ValueError("Check material assignments")
    points = np.concatenate([g["vertices"] for g in groups.values()])
    lo, hi = points.min(axis=0), points.max(axis=0)
    if not np.allclose(hi - lo, model.BOUNDS, atol=.001, rtol=0):
        raise ValueError(f"{model.PACKAGE} bounds changed to {hi - lo}")
    return dict(groups), lo, hi, dict(counts)


def surface(kind, colour, roughness):
    rgb = {"type": "rgb", "value": colour}
    if kind == "plastic":
        return {"type": "roughplastic", "diffuse_reflectance": rgb, "alpha": roughness, "int_ior": 1.52}
    options = {"metal": {"metallic": 1.}, "lens": {"eta": 1.5, "spec_trans": .24}}
    return {"type": "principled", "base_color": rgb, "roughness": roughness, **options[kind]}


def drawing_scene(groups, lower, upper, recipe, settings, scratch, pixels, samples, *, model, check):
    """Keep custom regions separate from the four material names in the KiCad studio."""
    import mitsuba as mi
    from re import fullmatch
    if set(groups) != set(model.MATERIALS) or any(not fullmatch(r"[a-z][a-z0-9_]*", k) for k in groups):
        raise ValueError("Invalid drawing material names")
    base = {k: v for k, v in groups.items() if k in {"coating", "ceramic", "termination", "pin_indicator"}}
    if not base or set(recipe["disable_bump_for"]) != set(groups):
        raise ValueError("Review the model's material and bump assignments")
    original = mi.load_dict
    extra = {}
    ink = getattr(model, "INK", None)

    def meshes(_, lo, hi, directory):
        # Preserve a single physical coordinate system for all material regions.
        return float(max(hi-lo)) if check else studio.write_meshes(groups, lo, hi, directory)

    class Prepared(Exception):
        pass

    def assemble(scene):
        for role, definition in model.MATERIALS.items():
            if role not in base:
                object_id = "drawing_" + role
                if object_id in scene:
                    raise ValueError("Drawing region collides with a studio object: " + role)
                extra[role] = surface(*definition)
                scene[object_id] = dict(type="obj", filename=str(scratch / (role + ".obj")),
                                   face_normals=False, bsdf=extra[role])
            elif role == "coating" and recipe["marking"]["text"]:
                bsdf = scene[role]["bsdf"]
                if bsdf.get("type") != "blendbsdf" or "ink" not in bsdf:
                    raise ValueError("Missing studio marking material")
                bsdf["body"] = surface(*definition)
                if ink is not None:
                    bsdf["ink"] = surface(*ink)
            else:
                scene[role]["bsdf"] = surface(*definition)
        if check:
            # Stop before Mitsuba opens any mesh or texture or starts tracing.
            raise Prepared
        return original(scene)

    with patch.object(mi, "load_dict", assemble):
        try:
            result, info = studio._scene(base, lower, upper, dict(recipe, disable_bump_for=list(base)),
                                         settings, scratch, pixels, samples, mesh_writer=meshes)
        except Prepared:
            return
    info["materials"].update(extra)
    info["bump_disabled_roles"] = list(groups)
    return result, info


def run(model, adapter, output=None):
    import mitsuba as mi
    expected = recipe(model)
    if json.loads(studio.RECIPES.read_bytes()).get(model.PART) != expected:
        raise ValueError("Recipe or evidence changed since review")
    if output and output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError("Keep the existing output")
    source = Path(model.__file__).resolve()
    identity = studio.digest(adapter)

    def locate(relative, model_root):
        if relative != expected["model"]["relative_path"] or model_root is not None:
            raise ValueError("Unexpected model")
        return source

    def load(path, spec):
        if path != source or spec != expected["model"]:
            raise ValueError("Unexpected model specification")
        groups, lo, hi, counts = geometry(model)
        if output is None:
            drawing_scene(groups, lo, hi, expected, json.loads(studio.STUDIO.read_bytes()), Path("."),
                          128, 1, model=model, check=True)
        return groups, lo, hi, counts

    # Check the material plugins even in no-image mode.
    mi.set_variant(studio.render_variant())
    original = mi.load_dict
    for definition in model.MATERIALS.values():
        original(surface(*definition))
    ink = getattr(model, "INK", None)
    if ink is not None:
        if not expected["marking"]["text"]:
            raise ValueError("An ink override requires a marking")
        original(surface(*ink))

    def render(*args):
        return drawing_scene(*args, model=model, check=False)

    with patch.object(studio, "locate_model", locate), patch.object(studio, "load_coloured_step", load), \
            patch.object(studio, "render_scene", render):
        studio.generate(model.PART, output=output, check=output is None, force=True)
    if output is None:
        return
    if studio.digest(adapter) != identity or recipe(model) != expected:
        raise ValueError("Display sources changed during the run")
    path = output / "manifest.json"
    manifest = json.loads(path.read_bytes())
    manifest["model"].update(generator_sha256=studio.digest(source), adapter_sha256=identity)
    manifest["input_fingerprint"] = hashlib.sha256(
        (manifest["input_fingerprint"] + studio.digest(source) + identity).encode("ascii")).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf8")


def main(model, adapter):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--output", type=Path, help="Explicitly request images in an empty staging directory")
    mode.add_argument("--check", action="store_true", help="Validate without writing images (default)")
    run(model, adapter, parser.parse_args().output)
