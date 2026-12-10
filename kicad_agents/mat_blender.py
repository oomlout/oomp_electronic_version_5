"""Render a prepared full-marking package on the approved millimetre mat."""
import json
import math
from itertools import product
from pathlib import Path
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


def package_material(role, surface, scratch, bump_mm):
    material = bpy.data.materials.new(role)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    link = material.node_tree.links.new
    nodes.remove(nodes.get('Principled BSDF'))

    def bitmap(texture):
        node = nodes.new('ShaderNodeTexImage')
        node.image = bpy.data.images.load(str(scratch / Path(texture['filename']).name), check_existing=True)
        node.image.colorspace_settings.name = 'Non-Color' if texture['raw'] else 'sRGB'
        node.extension = 'EXTEND'
        return node.outputs['Color']

    normal = None
    if bump_mm:
        bump = nodes.new('ShaderNodeBump')
        bump.inputs['Distance'].default_value = bump_mm
        link(bitmap({'filename': 'grain.png', 'raw': True}), bump.inputs['Height'])
        normal = bump.outputs['Normal']

    def shader(spec):
        kind = spec['type']
        if kind == 'blendbsdf':
            mix = nodes.new('ShaderNodeMixShader')
            link(bitmap(spec['weight']), mix.inputs[0])
            link(shader(spec['body']), mix.inputs[1])
            link(shader(spec['ink']), mix.inputs[2])
            return mix.outputs[0]
        if kind not in ('principled', 'roughplastic', 'dielectric'):
            raise ValueError(f'Unknown reviewed surface {kind}')
        node = nodes.new('ShaderNodeBsdfPrincipled')
        color = spec.get('base_color', spec.get('diffuse_reflectance'))
        if color and color['type'] == 'bitmap':
            link(bitmap(color), node.inputs['Base Color'])
        elif color:
            node.inputs['Base Color'].default_value = (*color['value'], 1)
        node.inputs['Metallic'].default_value = spec.get('metallic', 0)
        node.inputs['Roughness'].default_value = spec.get('roughness', spec.get('alpha', 0))
        node.inputs['IOR'].default_value = spec.get('int_ior', spec.get('eta', 1.5))
        node.inputs['Transmission Weight'].default_value = spec.get('spec_trans', float(kind == 'dielectric'))
        anisotropic = node.inputs.get('Anisotropic') or node.inputs['Anisotropic IOR Level']
        anisotropic.default_value = spec.get('anisotropic', 0)
        if normal is not None:
            link(normal, node.inputs['Normal'])
        return node.outputs[0]

    link(shader(surface), nodes['Material Output'].inputs['Surface'])
    return material


def place_camera(scene, bounds):
    # Use the study's exact camera positions. Tall bodies can advance a stop
    # when a corner would be clipped despite their small footprint.
    stops = [(4, 14, 3.15), (8, 20, 4.6), (16, 30, 8.3), (24, 42, 10.8),
             (float('inf'), 114, 31.5)]
    for limit, field, center in stops:
        if max(bounds[:2]) > limit + .001:
            continue
        camera = next(c for c in scene.objects if c.type == 'CAMERA' and c.data.ortho_scale == field)
        scene.camera = camera
        corners = [Vector((center+x*bounds[0], center+y*bounds[1], .012+z*bounds[2]))
                   for x, y, z in product((-.5, .5), (-.5, .5), (0, 1))]
        points = [world_to_camera_view(scene, camera, p) for p in corners]
        if all(.035 < p.x < .965 and .035 < p.y < .965 and p.z > 0 for p in points):
            return center, field
    # For packages bigger than the mat, retain its physical size and angle.
    target = Vector((center, center, bounds[2]/2))
    backward = camera.rotation_euler.to_quaternion() @ Vector((0, 0, 1))
    while field < 2 * max(bounds):
        field *= 2
    camera.data.ortho_scale = field
    camera.data.clip_end = 5 * field
    camera.location = target + backward * (2 * field)
    return center, field


def render(scratch, pixels):
    scene = bpy.context.scene
    scene.frame_set(6)  # The whole-mat frame hides every study component.
    scene.timeline_markers.clear()
    package = json.loads((scratch / 'package.json').read_bytes())
    manifest = json.loads((scratch.parent / 'manifest.json').read_bytes())
    recipe = manifest['recipe']
    lay_down = recipe.get('family') == 'led' and recipe.get('package', '').startswith('radial_')
    bounds = package['bounds_mm']
    placed_bounds = [bounds[0], bounds[2], bounds[1]] if lay_down else bounds
    center, field = place_camera(scene, placed_bounds)
    for role, spec in package['materials'].items():
        bpy.ops.wm.obj_import(filepath=str(scratch / (role + '.obj')), forward_axis='Y', up_axis='Z')
        obj = bpy.context.selected_objects[0]
        obj.scale = (package['unit_mm'],) * 3
        if lay_down:
            obj.rotation_euler.x = math.pi / 2
            obj.location = (center, center + bounds[2] / 2, .012 + bounds[1] / 2)
        else:
            obj.location = (center, center, .012)
        bump = 0 if role in package['bump_disabled_roles'] else package['unit_mm'] * (.00035 if role == 'termination' else .00018)
        obj.data.materials.clear()
        obj.data.materials.append(package_material(role, spec, scratch, bump))
    scene.render.resolution_x = scene.render.resolution_y = pixels
    scene.render.resolution_percentage = 100
    scene.render.filepath = str(scratch / 'mat.png')
    bpy.ops.render.render(write_still=True)
    (scratch / 'view.json').write_text(json.dumps({'field_mm': field, 'bounds_mm': placed_bounds,
        'orientation': 'on_side' if lay_down else 'upright',
        'blender_version': bpy.app.version_string, 'pixels': pixels}), encoding='utf-8')


if __name__ == '__main__':
    folder, resolution = sys.argv[sys.argv.index('--')+1:]
    render(Path(folder), int(resolution))
