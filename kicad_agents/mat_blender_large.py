"""Render on an extended OOMP mat with an unchanged 1 mm grid."""
import bpy
import sys
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from kicad_agents import mat_blender

scene = bpy.context.scene
scene.frame_set(6)

# Stretch the flat body by moving its corners, preserving the rounded edges.
body = bpy.data.objects['White mat | 75 x 75 x 1.2 mm']
for vertex in body.data.vertices:
    if vertex.co.x > 31.5:
        vertex.co.x += 60
    if vertex.co.y > 31.5:
        vertex.co.y += 60

def rectangles(obj, rects, height):
    verts, faces = [], []
    for x0, y0, x1, y1 in rects:
        start = len(verts)
        verts += [(x0, y0, height), (x1, y0, height), (x1, y1, height), (x0, y1, height)]
        faces.append((start, start + 1, start + 2, start + 3))
    mesh = bpy.data.meshes.new(obj.name + ' extended')
    mesh.from_pydata(verts, [], faces)
    for mat in obj.data.materials:
        mesh.materials.append(mat)
    obj.data = mesh

for step, width, height in [(1, .028, .002), (5, .055, .003), (10, .084, .004)]:
    for axis in 'XY':
        lines = []
        for i in range(step, 121, step):
            if axis == 'X': lines.append((i-width/2, -1.45, i+width/2, 120))
            else: lines.append((-1.45, i-width/2, 120, i+width/2))
        rectangles(bpy.data.objects[f'{step} mm grid {axis}'], lines, height)

axes = bpy.data.objects['Teal zero axes | 0.24 mm']
rectangles(axes, [(-1.1, -.12, 120, .12), (-.12, -1.1, .12, 120)], .005)
for axis in 'XY':
    for mm in range(70, 121, 10):
        original = bpy.data.objects[f'{axis} 60 mm']
        obj = original.copy()
        obj.data = original.data.copy()
        scene.collection.objects.link(obj)
        obj.name = f'{axis} {mm} mm'
        obj.data.body = f'{mm // 10} cm'
        obj.location[0 if axis == 'X' else 1] = mm
for name in ('oomlout symbol | far rail', 'Mat legend', 'Ruler legend'):
    bpy.data.objects[name].location.y += 60
for name in ('Key', 'Fill', 'Rim'):
    bpy.data.objects[name].location.x += 30
    bpy.data.objects[name].location.y += 30

def large_camera(scene, bounds):
    if max(bounds[:2]) > 125:
        raise ValueError('Package exceeds the extended measuring mat')
    center, field = 61.5, 205
    camera = bpy.data.objects['114 mm | Mat overview']
    scene.camera = camera
    backward = camera.rotation_euler.to_quaternion() @ Vector((0, 0, 1))
    camera.data.ortho_scale = field
    camera.data.clip_end = 5 * field
    camera.location = Vector((center, center, bounds[2]/2)) + backward * (2*field)
    return center, field

mat_blender.place_camera = large_camera
folder, resolution = sys.argv[sys.argv.index('--')+1:]
mat_blender.render(Path(folder), int(resolution))
