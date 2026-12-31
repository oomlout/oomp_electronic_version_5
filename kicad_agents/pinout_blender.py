"""Build a self-contained tabletop scene in Blender. All lengths are in mm."""
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mat_blender import package_material
from render_device import select_device


def surface(name, color, roughness):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = (*color, 1)
    shader.inputs['Roughness'].default_value = roughness
    return mat, shader


def grain(mat, shader, scale, depth, stretch=None):
    nodes = mat.node_tree.nodes
    link = mat.node_tree.links.new
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = scale
    noise.inputs['Detail'].default_value = 5
    if stretch:
        tex = nodes.new('ShaderNodeTexCoord')
        mapping = nodes.new('ShaderNodeMapping')
        mapping.inputs['Scale'].default_value = stretch
        link(tex.outputs['Generated'], mapping.inputs['Vector'])
        link(mapping.outputs[0], noise.inputs['Vector'])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Distance'].default_value = depth
    link(noise.outputs[0], bump.inputs['Height'])
    link(bump.outputs[0], shader.inputs['Normal'])
    return noise.outputs[0]


def light(name, loc, size, energy, color, w):
    bpy.ops.object.light_add(type='AREA', location=Vector(loc) * w)
    obj = bpy.context.object
    obj.name = name
    obj.data.energy = energy * w*w
    obj.data.size = size*w
    obj.data.color = color
    obj.rotation_euler = (-obj.location).to_track_quat('-Z', 'Y').to_euler()


def print_on_object(obj, label, x, size, mat, tilt):
    """Project subdivided lettering onto the actual surface in local coordinates."""
    from mathutils.bvhtree import BVHTree
    bpy.ops.object.text_add()
    text = bpy.context.object
    text.name = obj.name + ' | ' + label
    text.data.body = label
    text.data.size = size
    text.data.align_x = text.data.align_y = 'CENTER'
    text.data.materials.append(mat)
    bpy.ops.object.convert(target='MESH')
    text.parent = obj
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.subdivide(number_cuts=10)
    bpy.ops.object.mode_set(mode='OBJECT')
    tree = BVHTree.FromPolygons([v.co for v in obj.data.vertices],
                               [f.vertices[:] for f in obj.data.polygons])
    front = Vector((0, -tilt, 1)).normalized()
    up = Vector((0, 1, tilt)).normalized()
    for v in text.data.vertices:
        start = Vector((x+v.co.x, 0, 0)) + up*v.co.y + front*20
        hit, _, _, _ = tree.ray_cast(start, -front)
        if hit is None:
            raise ValueError('Lettering exceeds the reference object')
        v.co = hit + front*(size*.009)


def battery(length):
    """Turn the jacket, crimp, insulating ring and terminals as one AA cell."""
    metal, shader = surface('Nickel terminals', (.65,.66,.66), .26)
    shader.inputs['Metallic'].default_value = 1
    body, shader = surface('Graphite sleeve', (.029,.043,.049), .32)
    shader.inputs['Metallic'].default_value = .35
    # Axial position, radius and material of the band ending at that station.
    profile = [(-25.25,0,0),(-25.25,5.9,0),(-25.18,6.1,0),(-25.04,6.2,0),
               (-25.04,6.86,1),(-24.91,7.1,1),(-24.6,7.25,1), (22.7,7.25,1),
               (23.04,7.18,1),(23.3,6.91,1),
               (23.3,6.4,2),(23.15,6.25,1),(23.15,5.65,1),(23.3,5.5,0),
               (23.3,3.0,0),(23.42,2.8,0),(25.08,2.65,0),(25.25,2.43,0),(25.25,0,0)]
    vertices, faces = [], []
    n = 128
    for i,(x,r,_) in enumerate(profile):
        for j in range(n):
            angle = math.tau*j/n
            vertices.append((x,r*math.cos(angle),r*math.sin(angle)))
            if i:
                a, b = i*n+j, i*n+(j+1)%n
                faces.append((a-n,b-n,b,a))
    mesh = bpy.data.meshes.new('AA cell')
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new('AA battery', mesh)
    bpy.context.collection.objects.link(obj)
    for mat in (metal, body):
        mesh.materials.append(mat)
    for f in mesh.polygons:
        f.material_index = profile[f.index//n+1][2]
        f.use_smooth = abs(f.normal.x) < .9
    ink, _ = surface('Cell lettering', (.91,.9,.81), .43)
    for x, label, size, mat in [(-20,'−',6,ink),(-11,'AA',6,ink),
                                (3,f'{length:g} mm',2.55,ink),(18,'+',7,ink)]:
        print_on_object(obj, label, x, size, mat, .63)
    return obj


def prop(plan):
    x, y = plan['reference_center_mm']
    size = plan['reference_mm']
    if plan['reference'] == 'AA battery':
        obj = battery(size)
        obj.location = (x,y,7.25)
        obj.rotation_euler.z = -.055
        return
    # A rounded end, a tapered germ and a shallow longitudinal crease.
    bpy.ops.mesh.primitive_uv_sphere_add(segments=80, ring_count=64)
    obj = bpy.context.object
    obj.name = 'Rice grain'
    for v in obj.data.vertices:
        a, b, c = v.co
        t = (1 - a*a)
        ridge = 1 - .13*math.exp(-((b-.15)*7)**2) if c > 0 else 1
        v.co = (a*.5, b*.175*(1+.12*a+.26*a*a)+.028*t,
                c*.147*ridge*(1+.20*a*a) + .017*a)
    obj.scale = (size,)*3
    obj.rotation_euler.z = -.105
    obj.location = (x,y-.021*size,size*.148)
    bpy.ops.object.shade_smooth()
    mat, shader = surface('Rice starch', (.91,.763,.476), .48)
    shader.inputs['Subsurface Weight'].default_value = .36
    shader.inputs['Subsurface Scale'].default_value = .023*size
    grain(mat, shader, 9, .004*size, (1,5,5))
    obj.data.materials.append(mat)
    # A warm, darker tint of the grain keeps the scale mark secondary.
    ink, _ = surface('Rice lettering', (.34,.235,.118), .62)
    print_on_object(obj, f'Rice   {size:g} mm', 0, .042, ink, plan['tilt'])


def render(folder, pixels, samples):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = .001
    scene.render.engine = 'CYCLES'
    select_device(scene, bpy.context.preferences.addons['cycles'].preferences)
    # Keep the fine ink and pin legends crisp even at the oblique camera angle.
    scene.cycles.pixel_filter_type = 'BLACKMAN_HARRIS'
    scene.cycles.filter_width = .91
    scene.cycles.samples = samples
    scene.cycles.max_bounces = 5
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 3
    scene.cycles.use_denoising = True
    scene.render.use_persistent_data = False
    scene.world = bpy.data.worlds.new('Studio')
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Very High Contrast'
    scene.view_settings.exposure = .0
    scene.world.color = (.19, .23, .29)
    plan = json.loads((folder/'sheet.json').read_bytes())
    w, h = plan['sheet_mm']
    roll = -.07
    stock = min(.11,w*.004)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,-stock))
    table = bpy.context.object
    table.name = 'Teal work surface'
    table.scale = (w*1.6, h+w*.72, 1)
    table.rotation_euler.z = roll
    mat, shader = surface('Teal rubber', (.002,.202,.188), .82)
    grain(mat, shader, 730, w*.00015)
    table.data.materials.append(mat)
    bpy.ops.mesh.primitive_plane_add(size=1)
    paper = bpy.context.object
    paper.name = 'Pinout sheet'
    paper.scale = (w,h,1)
    solid = paper.modifiers.new('Stock', 'SOLIDIFY')
    solid.thickness = stock
    mat, shader = surface('Paper', (1,1,1), .86)
    tex = mat.node_tree.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(str(folder/'paper.png'))
    mat.node_tree.links.new(tex.outputs[0], shader.inputs['Base Color'])
    grain(mat, shader, 610, w*.00009)
    paper.data.materials.append(mat)

    package = json.loads((folder/'package.json').read_bytes())
    if plan['orientation'] == 'side':
        vertices = [list(map(float, line.split()[1:4])) for line in
                    (folder/'termination.obj').read_text().splitlines() if line.startswith('v ')]
        _, ys, zs = zip(*vertices)
        lead_length = max(zs)*package['unit_mm']
        lead_thickness = (max(ys)-min(ys))*package['unit_mm']
    for role, spec in package['materials'].items():
        bpy.ops.wm.obj_import(filepath=str(folder/(role+'.obj')), forward_axis='Y', up_axis='Z')
        obj = bpy.context.selected_objects[0]
        obj.scale = (package['unit_mm'],)*3
        x, y = plan['center_mm']
        _, depth, height = package['bounds_mm']
        if plan['orientation'] == 'side':
            # Rest the LED on its rim and the tips of its two leads.
            angle = math.atan2(lead_length, (depth-lead_thickness)/2)
            obj.rotation_euler.x = -angle
            obj.location = (x, y-height/2, lead_thickness*math.sin(angle)/2)
        elif plan['orientation'] == 'header':
            obj.rotation_euler = (math.pi, 0, -math.pi/2)
            obj.location = (x,y,height)
        elif plan['orientation'] == 'bottom':
            obj.rotation_euler.x = math.pi
            obj.location = (x,y,height)
        else:
            obj.location = (x,y,0)
        bump = 0 if role in package['bump_disabled_roles'] else package['unit_mm'] * (.00035 if role == 'termination' else .00018)
        obj.data.materials.clear()
        obj.data.materials.append(package_material(role, spec, folder, bump))

    prop(plan)

    light('Window', (-.59,.24,.81), .36, 18, (1,.945,.865), w)
    light('Fill', (.46,-.36,.6), .48, 4.5, (.75,.86,1), w)
    if plan['orientation'] == 'side':
        light('Lead reflection', (0, .66, .51), .25, 1.6, (.86,.91,1), w)
    tilt = plan['tilt']
    bpy.ops.object.camera_add(location=(math.sin(roll)*tilt*2.65*w,-math.cos(roll)*tilt*2.65*w,2.65*w))
    cam = scene.camera = bpy.context.object
    cam.rotation_euler = (math.atan(tilt),0,roll)
    cam.data.type = 'ORTHO'
    cam.location.y -= w*.035
    cam.data.ortho_scale = w*plan['frame_width']*max(1,plan['frame_ratio'])
    scene.render.resolution_x = pixels
    scene.render.resolution_y = round(pixels*plan['frame_ratio'])
    scene.render.resolution_percentage = 100
    scene.render.filepath = '//pinout.png'
    scene.render.image_settings.color_mode = 'RGB'
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                area.spaces.active.region_3d.view_perspective = 'CAMERA'
                area.spaces.active.overlay.show_overlays = False
                area.spaces.active.shading.color_type = 'TEXTURE'
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(folder/'pinout.blend'), compress=True)
    scene.render.filepath = str(folder/'pinout.png')
    bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    path, resolution, samples = sys.argv[sys.argv.index('--')+1:][:3]
    render(Path(path).resolve(), int(resolution), int(samples))
