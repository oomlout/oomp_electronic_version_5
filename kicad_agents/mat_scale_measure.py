"""Measure a prepared mat package and scene grid inside Blender, without rendering.

Run with Blender's ``-b SCENE -P THIS_SCRIPT -- SCRATCH MANIFEST [--large]``.
This reports geometry; the reviewer must compare it to independent evidence.
"""
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
args = sys.argv[sys.argv.index('--') + 1:]
scratch, manifest_path = map(Path, args[:2])
large = '--large' in args[2:]
bpy.context.scene.frame_set(6)
if large:
    # Run the actual extended-mat scene setup, stopping before it renders.
    script = ROOT / 'kicad_agents/mat_blender_large.py'
    source = script.read_text(encoding='utf-8')
    marker = 'mat_blender.place_camera = large_camera'
    if source.count(marker) != 1:
        raise ValueError('Extended mat setup changed; review this measuring tool')
    exec(compile(source.split(marker)[0], str(script), 'exec'),
         {'__file__': str(script), '__name__': '__scale_measure__'})

package = json.loads((scratch / 'package.json').read_bytes())
manifest = json.loads(manifest_path.read_bytes())
recipe = manifest['recipe']
lay_down = recipe.get('family') == 'led' and recipe.get('package', '').startswith('radial_')
points = []
role_bounds = {}
for role in package['materials']:
    bpy.ops.wm.obj_import(filepath=str(scratch / (role + '.obj')), forward_axis='Y', up_axis='Z')
    obj = bpy.context.selected_objects[0]
    obj.scale = (package['unit_mm'],) * 3
    if lay_down:
        obj.rotation_euler.x = math.pi / 2
    bpy.context.view_layer.update()
    role_points = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    points.extend(role_points)
    role_bounds[role] = [round(max(p[i] for p in role_points) -
                               min(p[i] for p in role_points), 5) for i in range(3)]
if not points:
    raise ValueError('No package geometry')
bounds = [max(p[i] for p in points) - min(p[i] for p in points) for i in range(3)]
grid = {}
for axis in 'XY':
    index = 0 if axis == 'X' else 1
    centers = set()
    for step in (1, 5, 10):
        obj = bpy.data.objects[f'{step} mm grid {axis}']
        for face in obj.data.polygons:
            coordinate = sum((obj.matrix_world @ obj.data.vertices[i].co)[index]
                             for i in face.vertices) / len(face.vertices)
            centers.add(round(coordinate, 4))
    ordered = sorted(centers)
    spacings = sorted(set(round(b - a, 4) for a, b in zip(ordered, ordered[1:])))
    if not spacings or spacings != [1.0]:
        raise ValueError(f'Unexpected {axis} grid line spacing: {spacings}')
    grid[axis] = {'line_spacing_mm': 1.0, 'line_count': len(ordered)}
print('MAT_SCALE_MEASUREMENT ' + json.dumps({
    'part_id': manifest['part_id'], 'placed_bounds_mm': [round(x, 5) for x in bounds],
    'role_bounds_mm': role_bounds,
    'orientation': 'on_side' if lay_down else 'upright', 'grid': grid,
    'extended_mat': large,
}))
