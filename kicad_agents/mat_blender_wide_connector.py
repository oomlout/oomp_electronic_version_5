"""Frame wide connector housings with the approved orthographic mat view."""
from itertools import product
from pathlib import Path
import math
import sys

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kicad_agents import mat_blender


def place_camera(scene, bounds):
    camera = next(obj for obj in scene.objects if obj.type == 'CAMERA' and obj.data.ortho_scale == 42)
    scene.camera = camera
    center = max(bounds[:2]) / 2 + 1.5
    points = [Vector((center + x * bounds[0], center + y * bounds[1], .012 + z * bounds[2]))
              for x, y, z in product((-.5, .5), (-.5, .5), (0, 1))]
    # Include the corner, its branding and the 0–2 cm labels on both rulers.
    points.extend(Vector(point) for point in ((-8, -8, 0), (24, -5, 0), (-5, 24, 0)))

    field = camera.data.ortho_scale
    projected = [world_to_camera_view(scene, camera, point) for point in points]
    left, right = min(p.x for p in projected), max(p.x for p in projected)
    bottom, top = min(p.y for p in projected), max(p.y for p in projected)
    # Round up the field in 2 mm steps with 5% clearance at each edge.
    crop = max(42, math.ceil(field * max(right - left, top - bottom) / 1.8) * 2)
    # Keep the far edge of the printed mat outside the upper crop.
    shift = Vector((((left + right) / 2 - .5) * field,
                    ((bottom + top) / 2 - .5) * field - .04 * crop, 0))
    camera.location += camera.rotation_euler.to_quaternion() @ shift
    camera.data.ortho_scale = crop
    return center, crop


if __name__ == '__main__':
    mat_blender.place_camera = place_camera
    folder, resolution = sys.argv[sys.argv.index('--') + 1:]
    mat_blender.render(Path(folder), int(resolution))
