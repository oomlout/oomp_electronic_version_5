"""Blender background entry point; creates a labelled studio placeholder."""
import json
import math
import sys
from pathlib import Path
import bpy
from mathutils import Vector

def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()

def build(mesh_path, output, label):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version=0
    scene=bpy.context.scene
    scene.render.engine='CYCLES'
    scene.cycles.device='CPU'
    scene.cycles.samples=32
    scene.cycles.use_denoising=True
    scene.render.resolution_x=900
    scene.render.resolution_y=900
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'
    scene.world=bpy.data.worlds.new('Studio world')
    scene.world.color=(0.14,0.14,0.14)
    groups=json.loads(Path(mesh_path).read_text(encoding='utf-8'))
    all_vertices=[v for group in groups for v in group['vertices']]
    low=[min(v[i] for v in all_vertices) for i in range(3)]
    high=[max(v[i] for v in all_vertices) for i in range(3)]
    scale=max(high[i]-low[i] for i in range(3))
    if scale <= 0: raise ValueError('Model has zero size')
    centre=[(low[0]+high[0])/2, (low[1]+high[1])/2, low[2]]
    for n, group in enumerate(groups):
        vertices=[tuple((v[i]-centre[i])/scale for i in range(3)) for v in group['vertices']]
        mesh=bpy.data.meshes.new(f'KiCad mesh {n}')
        mesh.from_pydata(vertices, [], group['triangles']); mesh.update()
        obj=bpy.data.objects.new(f'KiCad material {n}',mesh); scene.collection.objects.link(obj)
        mat=bpy.data.materials.new(f'Source colour {n}'); mat.diffuse_color=(*group['color'],1)
        mat.use_nodes=True; shader=mat.node_tree.nodes.get('Principled BSDF')
        shader.inputs['Base Color'].default_value=(*group['color'],1)
        shader.inputs['Roughness'].default_value=0.32 if max(group['color'])>0.55 else 0.48
        shader.inputs['Metallic'].default_value=0.38 if max(group['color'])>0.6 else 0.04
        obj.data.materials.append(mat)
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,-0.006))
    floor=bpy.context.object; floor.name='Studio floor'
    mat=bpy.data.materials.new('Soft studio floor'); mat.diffuse_color=(0.52,0.55,0.58,1); mat.use_nodes=True
    mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.52,0.55,0.58,1)
    mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.8
    floor.data.materials.append(mat)
    def area(name, position, energy, size):
        data=bpy.data.lights.new(name,'AREA'); data.energy=energy; data.shape='DISK'; data.size=size
        obj=bpy.data.objects.new(name,data); scene.collection.objects.link(obj); obj.location=position; aim(obj,(0,0,0))
    area('Key softbox',(-3,-4,6),650,5); area('Fill softbox',(4,-1,4),350,4); area('Rim softbox',(0,4,5),500,3)
    camera_data=bpy.data.cameras.new('Studio camera'); camera=bpy.data.objects.new('Studio camera',camera_data)
    scene.collection.objects.link(camera); camera.location=(2.8,-4.6,4); aim(camera,(0,0,0.04))
    camera_data.type='ORTHO'; camera_data.ortho_scale=1.75; scene.camera=camera
    # Text is a scene label, never a claim about an actual package marking.
    text_curve=bpy.data.curves.new('Part label','FONT'); text_curve.body=label[:90]; text_curve.align_x='CENTER'; text_curve.size=0.065
    text=bpy.data.objects.new('Part label (not package marking)',text_curve); scene.collection.objects.link(text)
    text.parent=camera; text.location=(0,-0.72,-2); text.rotation_euler=(0,0,0)
    label_mat=bpy.data.materials.new('Label ink'); label_mat.diffuse_color=(0.055,0.065,0.08,1); label_mat.use_nodes=True
    label_mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.055,0.065,0.08,1)
    text.data.materials.append(label_mat)
    output=Path(output); output.mkdir(parents=True,exist_ok=True)
    scene.render.filepath=str(output/'render.png')
    bpy.ops.wm.save_as_mainfile(filepath=str(output/'scene.blend'))
    bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    build(*args)
