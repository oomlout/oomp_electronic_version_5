"""Place an intake STEP mesh on the approved measuring mat, in millimetres."""
import json
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mat_blender import place_camera


def render(folder, sideways):
    scene = bpy.context.scene
    scene.frame_set(6)
    scene.timeline_markers.clear()
    groups = json.loads((folder / 'mesh.json').read_bytes())
    if sideways:
        for group in groups:
            group['vertices'] = [[x, -z, y] for x, y, z in group['vertices']]
    vertices = [vertex for group in groups for vertex in group['vertices']]
    if not vertices:
        raise ValueError('STEP model contains no vertices')
    low = [min(v[i] for v in vertices) for i in range(3)]
    high = [max(v[i] for v in vertices) for i in range(3)]
    bounds = [high[i] - low[i] for i in range(3)]
    if min(bounds) <= 0:
        raise ValueError('STEP model has zero extent')
    center, field = place_camera(scene, bounds)
    origin = [(low[0] + high[0]) / 2 - center, (low[1] + high[1]) / 2 - center, low[2] - .012]
    for index, group in enumerate(groups):
        mesh = bpy.data.meshes.new(f'KiCad mesh {index}')
        mesh.from_pydata([tuple(v[i] - origin[i] for i in range(3)) for v in group['vertices']], [], group['triangles'])
        mesh.update()
        obj = bpy.data.objects.new(f'KiCad material {index}', mesh)
        scene.collection.objects.link(obj)
        material = bpy.data.materials.new(f'Source colour {index}')
        material.use_nodes = True
        shader = material.node_tree.nodes.get('Principled BSDF')
        color = group['color']
        shader.inputs['Base Color'].default_value = (*color, 1)
        shader.inputs['Roughness'].default_value = .32 if max(color) > .55 else .48
        shader.inputs['Metallic'].default_value = .38 if max(color) > .6 else .04
        obj.data.materials.append(material)
    scene.render.resolution_x = scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.filepath = str(folder / 'mat.png')
    bpy.ops.render.render(write_still=True)
    (folder / 'view.json').write_text(json.dumps({'field_mm': field, 'bounds_mm': bounds,
        'orientation': 'on_side' if sideways else 'upright', 'blender_version': bpy.app.version_string}), encoding='utf-8')


if __name__ == '__main__':
    folder, sideways = sys.argv[sys.argv.index('--') + 1:]
    render(Path(folder), sideways == '1')
