import bpy
import math

if bpy.context.object and bpy.context.object.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
emitter = bpy.context.active_object
emitter.name = "Hair_Emitter"

modifier = emitter.modifiers.new(name="DeepShadowHair", type='PARTICLE_SYSTEM')
psys = emitter.particle_systems[-1]
settings = psys.settings

settings.type = 'HAIR'
settings.count = 5000  
settings.render_type = 'PATH'
settings.child_type = 'INTERPOLATED'
settings.rendered_child_count = 50
settings.clump_factor = 0.5
settings.kink = 'WAVE'
settings.kink_amplitude = 0.2 
settings.kink_frequency = 2.0

mat = bpy.data.materials.new(name="Pixar_Hair_Material")
mat.use_nodes = True
nodes = mat.node_tree.nodes
nodes.clear()

hair_node = nodes.new('ShaderNodeBsdfHairPrincipled')
hair_node.inputs['Color'].default_value = (0.5, 0.2, 0.05, 1)
output_node = nodes.new('ShaderNodeOutputMaterial')
mat.node_tree.links.new(hair_node.outputs['BSDF'], output_node.inputs['Surface'])
emitter.data.materials.append(mat)

bpy.ops.object.camera_add(location=(8, -8, 6), rotation=(math.radians(60), 0, math.radians(45)))
bpy.context.scene.camera = bpy.context.active_object

bpy.ops.light.add(type='POINT', location=(5, 5, 5))
light_obj = bpy.context.active_object
light_obj.data.energy = 8000

bpy.context.scene.frame_start = 1
bpy.context.scene.frame_end = 5760

for f in range(1, 5761, 50):
    angle = (f / 5760) * (math.pi * 2) * 2
    light_obj.location.x = math.cos(angle) * 8
    light_obj.location.y = math.sin(angle) * 8
    light_obj.keyframe_insert(data_path="location", frame=f)

render = bpy.context.scene.render
render.engine = 'CYCLES'
bpy.context.scene.cycles.samples = 32 

render.image_settings.file_format = 'FFMPEG'
render.ffmpeg.format = 'MPEG4'
render.ffmpeg.codec = 'H264'
render.ffmpeg.constant_rate_factor = 'MEDIUM'
render.filepath = "/Users/Soumyasree/Downloads/hair_video_output"

print("Script finished. Ready to Render Animation.")

