from helper.catalogue import recipes
from helper.three_d.common import inspect
from hashlib import sha256


def action(part_id):
    return inspect("three_d/kicad_step", part_id)


def geometry(part_id):
    model = recipes()[part_id]["model"]
    from .step import locate_model, load_coloured_step

    if not model["relative_path"].lower().endswith(".step"):
        raise ValueError("Expected a reviewed KiCad STEP model")
    path = locate_model(model["relative_path"])
    if sha256(path.read_bytes()).hexdigest() != model["sha256"]:
        raise ValueError("KiCad STEP source changed. Review the recipe before use.")
    return load_coloured_step(path, model)
