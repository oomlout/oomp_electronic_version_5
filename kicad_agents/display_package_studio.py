"""Per-package display corrections for the studio and Blender measuring mat."""
from contextlib import ExitStack, contextmanager
from unittest.mock import patch

from kicad_agents import display_drawing_studio as drawing

recipe = drawing.recipe
_surface = drawing.surface
_scene = drawing.drawing_scene


def surface(kind, colour, roughness):
    material = _surface(kind, colour, roughness)
    if kind == "lens":
        # These packages model the die or aperture under a clear encapsulant.
        material["spec_trans"] = .96
    return material


def drawing_scene(*args, model, check):
    result = _scene(*args, model=model, check=check)
    if check:
        return
    pixels, info = result
    # Replacing an object's BSDF in the studio leaves the original default in
    # the material table read by mat_package. Preserve the textured ink blend.
    for role, definition in model.MATERIALS.items():
        if role != "coating" or not getattr(model, "MARKING", {}).get("text"):
            info["materials"][role] = surface(*definition)
    return pixels, info


@contextmanager
def _package_scene(model):
    with ExitStack() as stack:
        stack.enter_context(patch.object(drawing, "surface", surface))
        stack.enter_context(patch.object(drawing, "drawing_scene", drawing_scene))
        if getattr(model, "STUDIO_TURN", False):
            # The studio and mat look from opposite sides along X. Leave
            # the Blender model in its original orientation for the mat.
            solids = model.solids

            def turned():
                for role, shape in solids():
                    yield role, shape.rotate((0, 0, 0), (0, 0, 1), 180)

            stack.enter_context(patch.object(model, "solids", turned))
        yield


def run(model, adapter, output=None):
    """Use the same package corrections in ranked checks and explicit renders."""
    with _package_scene(model):
        drawing.run(model, adapter, output)


def main(model, adapter):
    with _package_scene(model):
        drawing.main(model, adapter)
