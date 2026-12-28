"""Shared materials for the reviewed KiCad 2016, 2520 and 3225 seam-sealed parts."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from kicad_agents import display_render as studio


def reviewed(recipes, part, fingerprint):
    recipe = recipes[part]
    content = json.dumps(recipe, sort_keys=True, separators=(',', ':')).encode()
    if hashlib.sha256(content).hexdigest() != fingerprint:
        raise ValueError("Check the exact crystal order, artwork and package against the drawing")
    if recipe["family"] != "crystal" or not recipe["seam_sealed_lid"]:
        raise ValueError("Expected a reviewed metal-lid quartz crystal")
    return recipe


def surfaces():
    def rgb(*value):
        return {"type": "rgb", "value": list(value)}

    return {
        "lid": {"type": "principled", "base_color": rgb(.61, .65, .70),
                "metallic": 1., "roughness": .24, "anisotropic": .22},
        "ink": {"type": "roughplastic", "diffuse_reflectance": rgb(.018, .019, .021),
                "alpha": .4, "int_ior": 1.48},
        "ceramic": {"type": "roughplastic", "diffuse_reflectance": rgb(.035, .035, .04),
                    "alpha": .34, "int_ior": 1.48},
        "pin_indicator": {"type": "principled", "base_color": rgb(.80, .57, .22),
                          "metallic": 1., "roughness": .28},
    }


def run(batch, adapter, output=None):
    import mitsuba as mi

    sources = (adapter, batch.__file__, __file__)
    hashes = tuple(map(studio.digest, sources))
    recipe = batch.prepare(json.loads(studio.RECIPES.read_bytes()))
    if output and output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError("Use a fresh staging directory")
    mi.set_variant(studio.render_variant())
    load = mi.load_dict
    for material in surfaces().values():
        load(material)

    def finish(scene, *args, **kwargs):
        metal = surfaces()
        top = scene["coating"]["bsdf"]
        if top.get("type") != "blendbsdf" or "weight" not in top:
            raise ValueError("Missing top marking mask")
        top.update(body=metal["lid"], ink=metal["ink"])
        for role in ("pin_indicator", "ceramic"):
            scene[role]["bsdf"] = metal[role]
        return load(scene, *args, **kwargs)

    with patch.object(mi, "load_dict", finish):
        studio.generate(batch.PART, output=output, check=output is None, force=True)
    if output is None:
        return
    if hashes != tuple(map(studio.digest, sources)) or recipe != batch.prepare(json.loads(studio.RECIPES.read_bytes())):
        raise RuntimeError("Reviewed crystal inputs changed while running")
    path = output / "manifest.json"
    manifest = json.loads(path.read_bytes())
    manifest["model"].update(adapter_sha256=hashes[0], queue_sha256=hashes[1], material_source_sha256=hashes[2])
    manifest["input_fingerprint"] = hashlib.sha256(
        (manifest["input_fingerprint"] + "".join(hashes)).encode("ascii")).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf8")


def main(batch, adapter):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--output", type=Path, help="Render only in a fresh staging directory")
    mode.add_argument("--check", action="store_true", help="Verify without rendering (default)")
    run(batch, adapter, parser.parse_args().output)
