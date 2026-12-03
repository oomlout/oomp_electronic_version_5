"""Resolve the standard studio and a reviewed per-part camera direction."""
import math


def studio_for_recipe(studio, recipe):
    """Return the expected studio, or None for an invalid camera override.

    Only the camera direction may change; lighting, framing, exposure and all
    other settings stay pinned to the shared studio. The selected direction
    is part of the recipe hash and the complete studio is stored in the render
    manifest, so a changed camera cannot silently validate an older image.
    """
    direction = recipe.get('camera_direction')
    if direction is None:
        return studio
    if (not isinstance(direction, list) or len(direction) != 3
            or any(type(v) not in (int, float) or not math.isfinite(v) for v in direction)
            or sum(v * v for v in direction) < 1e-12
            or direction[0] * direction[0] + direction[1] * direction[1] < 1e-12):
        return None
    return {**studio, 'camera_direction': list(direction)}
