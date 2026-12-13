"""Frame wide JST PH top-entry headers clear of the OOMP ruler."""
from itertools import product
from pathlib import Path
import sys

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kicad_agents import mat_blender


def place_camera(scene, bounds):
    camera = next(c for c in scene.objects if c.type == 'CAMERA' and c.data.ortho_scale == 42)
    scene.camera = camera
    # A 1.5 mm gap keeps the near end of the housing clear of the ruler.
    center = max(bounds[:2]) / 2 + 1.5
    corners = [Vector((center + x * bounds[0], center + y * bounds[1], .012 + z * bounds[2]))
               for x, y, z in product((-.5, .5), (-.5, .5), (0, 1))]
    for field in (42, 52, 62, 72):
        camera.data.ortho_scale = field
        points = [world_to_camera_view(scene, camera, corner) for corner in corners]
        if all(.035 < p.x < .965 and .035 < p.y < .965 and p.z > 0 for p in points):
            return center, field
    raise ValueError(f'JST PH housing exceeds the reviewed mat framing: {bounds}')


if __name__ == '__main__':
    mat_blender.place_camera = place_camera
    folder, resolution = sys.argv[sys.argv.index('--') + 1:]
    mat_blender.render(Path(folder), int(resolution))
