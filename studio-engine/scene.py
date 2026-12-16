import bpy, sys

out_dir, frames = sys.argv[sys.argv.index("--") + 1:]
frames = int(frames)

scene = bpy.context.scene
cube = bpy.data.objects["Cube"]      # stand-in character
cam = scene.camera

scene.frame_start, scene.frame_end = 1, frames
scene.render.engine = "BLENDER_WORKBENCH"   # fast clay-style render
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.resolution_percentage = 100
scene.render.fps = 30
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = out_dir + "/f_"

cube.keyframe_insert("rotation_euler", frame=1)
cube.rotation_euler.z = 3.14
cube.keyframe_insert("rotation_euler", frame=frames)

start = cam.location.copy()
cam.keyframe_insert("location", frame=1)
cam.location = start * 0.8           # slow push-in
cam.keyframe_insert("location", frame=frames)

bpy.ops.render.render(animation=True)
