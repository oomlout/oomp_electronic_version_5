"""Rebuild the README cover with the display-render Python environment and Blender."""
import json
import math
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
WORK = ROOT / 'tmp/readme_hero'
ART = ROOT / 'docs/catalogue'
PARTS = {
    'U1': 'electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au',
    'C1': 'electronic_capacitor_3528_avx_b_tantalum_10_micro_farad_16_volt_avx_tajb106k016rnej',
    'R1': 'electronic_resistor_1206_10000_ohm',
}


def build():
    from kicad_agents.mat_package import prepare
    from kicad_agents.intake_render import blender_path
    for ref, part in PARTS.items():
        folder = WORK / ref
        folder.mkdir(parents=True, exist_ok=True)
        prepare(ROOT / 'parts' / part, folder)
    subprocess.run([blender_path(), '-b', '--factory-startup', '--python-exit-code', '1',
                    '-P', __file__, '--', 'final'], check=True, cwd=ROOT)


def surface(name, colour, metallic=0, roughness=.4, texture=False):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    tree = mat.node_tree
    bsdf = tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (*colour, 1)
    bsdf.inputs['Metallic'].default_value = metallic
    bsdf.inputs['Roughness'].default_value = roughness
    if texture:
        noise = tree.nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value = 26
        noise.inputs['Detail'].default_value = 3
        tex = tree.nodes.new('ShaderNodeTexCoord')
        tree.links.new(tex.outputs['Object'], noise.inputs['Vector'])
        bump = tree.nodes.new('ShaderNodeBump')
        bump.inputs['Distance'].default_value = .009
        bump.inputs['Strength'].default_value = .45
        tree.links.new(noise.outputs['Fac'], bump.inputs['Height'])
        tree.links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])
    return mat


def tile(mat, x, y, w, h, z, depth, radius=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z - depth/2))
    o = bpy.context.object
    o.name = mat.name
    o.dimensions = (w, h, depth)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat)
    if radius:
        bevel = o.modifiers.new('Rolled edges', 'BEVEL')
        bevel.width, bevel.segments = radius, 4
        o.modifiers.new('Normals', 'WEIGHTED_NORMAL')


def line(mat, points, width=.12, z=.003):
    curve = bpy.data.curves.new(mat.name, 'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth = width/2
    curve.bevel_resolution = 3
    curve.use_fill_caps = True
    path = curve.splines.new('POLY')
    path.points.add(len(points)-1)
    for point, (x,y) in zip(path.points, points):
        point.co = (x,y,0,1)
    obj = bpy.data.objects.new(mat.name, curve)
    bpy.context.collection.objects.link(obj)
    obj.scale.z = .18
    obj.location.z = z
    curve.materials.append(mat)


def via(x, y, r=.185):
    for mat, radius, z in [(gold,r,.024), (hole,.55*r,.026)]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=radius, depth=.025,
                                           location=(x,y,z-.0125))
        bpy.context.object.data.materials.append(mat)


def silk(string, x, y, width, mat, font, spacing=1):
    bpy.ops.object.text_add(location=(x,y,.027))
    o = bpy.context.object
    o.name = string
    t = o.data
    t.align_x, t.align_y = 'CENTER', 'CENTER'
    t.body, t.font, t.space_character = string, font, spacing
    t.materials.append(mat)
    bpy.context.view_layer.update()
    o.scale = (width/o.dimensions.x,)*3
    t.extrude = .005/o.scale.x
    # Save only outlines, so the .blend doesn't embed system font files.
    bpy.ops.object.convert(target='CURVE')


def component(ref, x, y, angle=0):
    from kicad_agents.mat_blender import package_material
    folder = WORK / ref
    data = json.loads((folder / 'package.json').read_bytes())
    collection = bpy.data.collections.new(ref + ' ' + PARTS[ref])
    bpy.context.scene.collection.children.link(collection)
    for role, spec in data['materials'].items():
        bpy.ops.wm.obj_import(filepath=str(folder / (role+'.obj')), forward_axis='Y', up_axis='Z')
        obj = bpy.context.selected_objects[0]
        obj.name = ref + ' ' + role
        obj.location = (x,y,.065)
        obj.rotation_euler.z = math.radians(angle)
        unit = data['unit_mm']
        obj.scale = (unit,)*3
        obj.data.materials.clear()
        bump = unit * (.00035 if role == 'termination' else .00018)
        obj.data.materials.append(package_material(role, spec, folder, bump))
        collection.objects.link(obj)
        bpy.context.collection.objects.unlink(obj)


def board():
    global gold, hole
    mask = surface('Deep marine solder mask', (.005,.034,.048), .26, .43, True)
    trace = surface('Copper below mask', (.009,.063,.078), .32, .34)
    gold = surface('Immersion gold', (.86,.49,.125), .89, .29)
    hole = surface('Via bore', (.001,.002,.003), 0, .95)
    white = surface('Ivory silkscreen', (.88,.92,.89), 0, .48)
    amber = surface('Ochre silkscreen', (.99,.56,.09), .1, .4)
    bold = bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf')
    mono = bpy.data.fonts.load('C:/Windows/Fonts/consolab.ttf')
    tile(mask, 0,0,60,44,0,1.6)
    silk('OOMP', -8.32,.72, 9.05, white, bold, .97)
    silk('ELECTRONICS', -8.32,-1.62, 8.85, amber, mono, 1.35)

    # The decorative board is a specimen mount, without an electrical netlist.
    u = 2.75
    for sign in (-1,1):
        for i in range(8):
            d = (i-3.5)*.8
            tile(gold, u+d,sign*4.35,.43,1.56,.064,.1,.044)
            tile(gold, u+sign*4.35,d,1.56,.43,.064,.1,.044)
            end = 5.42 + .35*abs(i-3.5)
            drift = (i-3.5)*.39
            line(trace, [(u+d,sign*4.9),(u+d,sign*end),
                         (u+d+drift,sign*(end+abs(drift))),(u+d+drift,sign*10)])
            if i in (2,5):
                via(u+d,sign*end)
            line(trace, [(u+sign*4.95,d),(u+sign*5.38,d)])
            via(u+sign*5.38,d,.155)
        for side in (-1,1):
            x,y = u+side*3.6,sign*3.6
            line(white, [(x-side*.48,y),(x,y),(x,y-sign*.48)], .095,.02)
        for j in range(5):
            y = sign*(3.05+j*.53)
            a = -3.1-j*.73
            line(trace, [(-17,y), (a-2,y), (a,y+sign*2), (a,sign*10)],.19)
            if j in (0,3):
                via(-11+j,y)
        for j in range(6):
            x = -13.7+j*.97
            tile(gold, x,sign*6.35,.58,2.5,.043,.12,.049)
            line(trace, [(x,sign*5.25),(x,sign*4.88)],.18)
    component('U1',u,0,-90)
    silk('U1',-1.7,-3.94,1.02,white,mono)
    silk('TQFP-32',-2.18,-4.82,2.35,white,mono)
    silk('+',8.87,3.95,.54,white,bold)
    for ref, y, h, pitch, legend in [('C1',1.79,2.68,1.59,'C1  10uF'),
                                     ('R1',-2.25,1.78,1.47,'R1  10k')]:
        for side in (-1,1):
            tile(gold,10.98+side*pitch,y,1.18,h,.064,.15,.06)
            if side > 0:
                for k in (-1,1):
                    line(trace, [(10.98+pitch,y+k*.34),(13.39,y+k*.34),
                                 (13.89,y+k*.84)],.155)
                    via(13.89,y+k*.84,.146)
        component(ref,10.98,y)
        silk(legend,10.98,y-h/2-.68,3.08,white,mono,1.12)
    for sign in (-1,1):
        for i in range(3):
            x = 8.53+i*.54
            line(trace,[(x,sign*9),(x,sign*6.5),(x+1,sign*5.5),(x+1,sign*5.06)],.17)
            via(x+1,sign*5.06,.15)


def light(name, position, power, w, h, colour):
    bpy.ops.object.light_add(type='AREA', location=position)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = (-obj.location).to_track_quat('-Z','Y').to_euler()
    obj.data.shape = 'RECTANGLE'
    obj.data.size, obj.data.size_y = w,h
    obj.data.energy, obj.data.color = power,colour


def render(final):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = .001
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 96 if final else 6
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 6
    scene.cycles.adaptive_threshold = .015
    scene.render.resolution_x, scene.render.resolution_y = (2400,960) if final else (1200,480)
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.world = bpy.data.worlds.new('Studio ambient')
    scene.world.color = (.19,.23,.3)
    board()
    light('Window',(-11,-6,16),4450,12,8,(1,.94,.84))
    light('Cool strip',(4,13,9),3350,18,2,(.45,.8,1))
    light('Gold bounce',(17,-3,7),1850,4,12,(1,.78,.55))
    bpy.ops.object.camera_add(location=(0,-23,34))
    cam = scene.camera = bpy.context.object
    cam.rotation_euler = (-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.type, cam.data.ortho_scale = 'ORTHO',28.4
    if final:
        ART.mkdir(parents=True, exist_ok=True)
        for font in list(bpy.data.fonts):
            if not font.users:
                bpy.data.fonts.remove(font)
        for area in bpy.context.screen.areas:
            if area.type == 'VIEW_3D':
                area.spaces.active.region_3d.view_perspective = 'CAMERA'
                area.spaces.active.overlay.show_overlays = False
        bpy.ops.file.pack_all()
        bpy.context.preferences.filepaths.save_version = 0
        scene.render.filepath = '//electronics.png'
        bpy.ops.wm.save_as_mainfile(filepath=str(ART/'electronics.blend'), compress=True)
    else:
        scene.render.filepath = str(WORK/'draft.png')
    bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    if 'bpy' in sys.modules:
        import bpy
        render(sys.argv[-1] == 'final')
    else:
        build()
