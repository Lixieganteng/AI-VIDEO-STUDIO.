import bpy
import math
from mathutils import Vector

# ============================================================
# AI VIDEO STUDIO - CUTE CLAY 3D FARMYARD SCENE
# Output: 720x1280, 30 FPS, 5 seconds
# Run inside Blender in background mode.
# ============================================================

# Reset scene
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.cameras, bpy.data.lights):
    pass

scene = bpy.context.scene
# Stable headless rendering: CPU Cycles (no GPU/display required)
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 8
# Disable denoising explicitly: this Blender build has no OpenImageDenoiser (OIDN).
scene.cycles.use_denoising = False
for view_layer in scene.view_layers:
    view_layer.cycles.use_denoising = False
scene.cycles.max_bounces = 3
scene.cycles.diffuse_bounces = 2
scene.cycles.glossy_bounces = 2
scene.cycles.transparent_max_bounces = 2

# Limit CPU threads to keep GitHub Actions memory usage predictable
scene.render.threads_mode = "FIXED"
scene.render.threads = 2
scene.render.resolution_x = 720
scene.render.resolution_y = 1280
scene.render.resolution_percentage = 100
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 150
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = "/studio/output/frame_"
scene.render.film_transparent = False

# Color management
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0
scene.view_settings.gamma = 1

# ---------- Materials ----------
def material(name, color, roughness=0.72):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat

cream = material("Warm peach skin", (0.95, 0.62, 0.39))
skin_light = material("Cheek blush", (1.0, 0.38, 0.32))
hair = material("Chestnut brown hair", (0.16, 0.055, 0.025))
hair_light = material("Hair highlight", (0.28, 0.10, 0.045))
white = material("Warm white", (0.96, 0.91, 0.78))
black = material("Deep cocoa", (0.025, 0.018, 0.015), 0.35)
red = material("Bright red hoodie", (0.78, 0.045, 0.035))
blue = material("Denim blue", (0.035, 0.18, 0.52))
shoe_red = material("Sneaker red", (0.78, 0.07, 0.045))
sole = material("Sneaker sole", (0.98, 0.91, 0.78))
green = material("Fresh grass", (0.38, 0.62, 0.25))
green_dark = material("Tree green", (0.12, 0.38, 0.18))
wood = material("Honey wood", (0.48, 0.24, 0.09))
wood_light = material("Light wood", (0.72, 0.43, 0.20))
sky_blue = material("Sky blue", (0.24, 0.65, 0.92))
cow_white = material("Cow white", (0.95, 0.91, 0.80))
cow_spot = material("Cow dark patches", (0.10, 0.07, 0.06))
pink = material("Soft pink", (1.0, 0.38, 0.43))
orange = material("Puppy caramel", (0.78, 0.37, 0.12))
gray = material("Cat gray", (0.38, 0.40, 0.43))
yellow = material("Chick yellow", (1.0, 0.68, 0.06))
cone_mat = material("Wafer cone", (0.65, 0.34, 0.12))
icecream = material("Vanilla ice cream", (1.0, 0.83, 0.58))
sprinkle = material("Colorful sprinkles", (0.12, 0.55, 0.85))

# ---------- Modeling helpers ----------
def smooth(obj):
    if obj.type == "MESH":
        for p in obj.data.polygons:
            p.use_smooth = True
    return obj

def uv(name, loc, scale, mat, segments=32, rings=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    if mat:
        obj.data.materials.append(mat)
    smooth(obj)
    return obj

def cube(name, loc, scale, mat, bevel=0.12):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new("Soft rounded edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    return obj

def rod(name, start, end, radius, mat, vertices=16):
    a, b = Vector(start), Vector(end)
    direction = b - a
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices, radius=radius, depth=direction.length,
        location=(a + b) / 2
    )
    obj = bpy.context.object
    obj.name = name
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = direction.to_track_quat("Z", "Y")
    if mat:
        obj.data.materials.append(mat)
    bevel = obj.modifiers.new("Rounded ends", "BEVEL")
    bevel.width = min(radius * 0.45, 0.12)
    bevel.segments = 3
    smooth(obj)
    return obj

# ---------- Ground and distant scenery ----------
cube("Large grassy ground", (0, 2, -0.28), (24, 28, 0.5), green, 0.25)
# A simple blue backdrop behind the set
cube("Blue background", (0, 7, 5.5), (24, 0.3, 14), sky_blue, 0.1)

# Cottage on the left
cube("Cottage walls", (-5.0, 2.7, 1.55), (3.5, 2.2, 3.0), white, 0.12)
# roof as two sloping blocks
roof1 = cube("Cottage roof left", (-5.9, 2.55, 3.35), (2.0, 2.8, 0.35), shoe_red, 0.08)
roof1.rotation_euler[1] = math.radians(-34)
roof2 = cube("Cottage roof right", (-4.1, 2.55, 3.35), (2.0, 2.8, 0.35), shoe_red, 0.08)
roof2.rotation_euler[1] = math.radians(34)
cube("Cottage door", (-5.0, 1.55, 1.05), (0.72, 0.15, 1.8), wood, 0.08)
cube("Cottage window", (-5.0, 1.48, 2.25), (0.95, 0.12, 0.8), sky_blue, 0.05)
cube("Window vertical frame", (-5.0, 1.38, 2.25), (0.08, 0.08, 0.85), wood, 0.02)
cube("Window horizontal frame", (-5.0, 1.38, 2.25), (1.0, 0.08, 0.08), wood, 0.02)

# Trees
for x, y, h in [(-8, 3, 3.2), (7.5, 4, 3.7), (-7.5, 7, 2.7), (8.5, 8, 3.0)]:
    rod("Tree trunk", (x, y, 0), (x, y, h * 0.55), 0.22, wood)
    uv("Round tree canopy", (x, y, h), (1.15, 1.0, 1.25), green_dark)

# ---------- Ice cream stall on the right ----------
cube("Stall counter", (4.5, 1.5, 1.25), (3.3, 1.5, 1.5), wood_light, 0.12)
cube("Stall counter front panel", (4.5, 0.72, 1.25), (3.0, 0.08, 0.85), red, 0.05)
for x in (3.2, 5.8):
    rod("Stall support", (x, 1.7, 1.9), (x, 1.7, 4.0), 0.09, wood)
cube("Stall canopy", (4.5, 1.65, 3.9), (3.7, 2.0, 0.22), white, 0.08)
for i in range(6):
    stripe = cube("Red canopy stripe", (2.95 + i * 0.62, 0.62, 3.88), (0.32, 0.10, 0.18), red, 0.03)
# Ice cream tubs on counter
for i, mat in enumerate((pink, yellow, sprinkle)):
    x = 3.55 + i * 0.9
    uv("Ice cream scoop", (x, 0.85, 2.25), (0.36, 0.34, 0.34), mat)
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.24, radius2=0.06, depth=0.55, location=(x, 0.85, 1.88))
    bpy.context.object.data.materials.append(cone_mat)

# ---------- Main chibi boy ----------
boy_parts = []
def boy_uv(name, loc, scale, mat):
    obj = uv(name, loc, scale, mat)
    boy_parts.append(obj)
    return obj
def boy_cube(name, loc, scale, mat, bevel=0.12):
    obj = cube(name, loc, scale, mat, bevel)
    boy_parts.append(obj)
    return obj
def boy_rod(name, a, b, radius, mat):
    obj = rod(name, a, b, radius, mat)
    boy_parts.append(obj)
    return obj

# Legs and shoes
boy_uv("Boy left leg", (-0.42, 0, 0.72), (0.34, 0.38, 0.72), blue)
boy_uv("Boy right leg", (0.42, 0, 0.72), (0.34, 0.38, 0.72), blue)
boy_uv("Boy left sneaker", (-0.43, -0.16, 0.18), (0.48, 0.65, 0.25), shoe_red)
boy_uv("Boy right sneaker", (0.43, -0.16, 0.18), (0.48, 0.65, 0.25), shoe_red)
boy_uv("Left sneaker sole", (-0.43, -0.16, 0.06), (0.49, 0.66, 0.10), sole)
boy_uv("Right sneaker sole", (0.43, -0.16, 0.06), (0.49, 0.66, 0.10), sole)

# Body and arms
boy_uv("Red hoodie body", (0, 0, 1.75), (0.83, 0.52, 0.88), red)
boy_uv("Hoodie hood", (0, 0.28, 2.2), (0.55, 0.32, 0.42), red)
boy_rod("Left hoodie arm", (-0.62, 0, 2.05), (-1.0, -0.25, 1.65), 0.22, red)
boy_rod("Right hoodie arm", (0.62, 0, 2.05), (1.0, -0.28, 1.85), 0.22, red)
boy_uv("Left hand", (-1.02, -0.28, 1.62), (0.25, 0.23, 0.24), cream)
boy_uv("Right hand", (1.02, -0.30, 1.9), (0.25, 0.23, 0.24), cream)

# Head
boy_uv("Large chibi head", (0, -0.03, 3.25), (1.22, 0.95, 1.18), cream)
# Ears
boy_uv("Left ear", (-1.12, -0.02, 3.22), (0.27, 0.22, 0.34), cream)
boy_uv("Right ear", (1.12, -0.02, 3.22), (0.27, 0.22, 0.34), cream)
# Hair cap and locks
boy_uv("Hair cap", (0, 0.02, 4.05), (1.18, 0.90, 0.55), hair)
for x, z, sx in [(-0.72, 4.02, 0.48), (-0.28, 4.25, 0.55), (0.25, 4.28, 0.55), (0.72, 4.08, 0.48)]:
    boy_uv("Sculpted hair lock", (x, -0.18, z), (sx, 0.68, 0.34), hair_light if x == -0.28 else hair)
# Eyes facing camera (-Y)
boy_uv("Left eye", (-0.43, -0.91, 3.38), (0.19, 0.10, 0.25), black)
boy_uv("Right eye", (0.43, -0.91, 3.38), (0.19, 0.10, 0.25), black)
boy_uv("Left eye sparkle", (-0.48, -1.005, 3.47), (0.055, 0.035, 0.07), white)
boy_uv("Right eye sparkle", (0.38, -1.005, 3.47), (0.055, 0.035, 0.07), white)
boy_uv("Nose", (0, -0.99, 3.12), (0.10, 0.08, 0.08), pink)
boy_uv("Smile", (0, -0.92, 2.91), (0.24, 0.07, 0.12), black)
boy_uv("Left blush", (-0.78, -0.78, 3.05), (0.18, 0.055, 0.09), skin_light)
boy_uv("Right blush", (0.78, -0.78, 3.05), (0.18, 0.055, 0.09), skin_light)

# Ice cream held in left hand
boy_uv("Ice cream cone", (-1.22, -0.42, 1.92), (0.18, 0.18, 0.42), cone_mat)
boy_uv("Ice cream scoop", (-1.22, -0.48, 2.28), (0.30, 0.28, 0.28), icecream)
for i in range(5):
    boy_uv("Ice cream sprinkle", (-1.35 + i * 0.06, -0.72, 2.34 + (i % 2) * 0.08), (0.035, 0.025, 0.035), sprinkle)

# ---------- Cute farm animals ----------
# Cow at back left
uv("Cow body", (-6.1, -0.2, 1.25), (0.95, 0.52, 0.72), cow_white)
uv("Cow head", (-5.25, -0.55, 1.8), (0.58, 0.48, 0.62), cow_white)
uv("Cow muzzle", (-5.22, -0.98, 1.55), (0.38, 0.12, 0.25), pink)
for x in (-5.48, -5.02):
    uv("Cow eye", (x, -0.96, 1.9), (0.07, 0.06, 0.09), black)
uv("Cow patch", (-6.3, -0.65, 1.55), (0.42, 0.08, 0.34), cow_spot)
for x in (-5.55, -4.95):
    rod("Cow horn", (x, -0.48, 2.25), (x, -0.45, 2.55), 0.09, wood_light)

# Puppy foreground left
uv("Puppy body", (-2.55, -1.0, 0.58), (0.62, 0.43, 0.45), orange)
uv("Puppy head", (-2.45, -1.25, 1.05), (0.48, 0.42, 0.48), orange)
uv("Puppy muzzle", (-2.42, -1.64, 0.93), (0.28, 0.12, 0.20), white)
for x in (-2.62, -2.28):
    uv("Puppy eye", (x, -1.62, 1.15), (0.07, 0.05, 0.08), black)
uv("Puppy nose", (-2.42, -1.77, 1.0), (0.09, 0.05, 0.07), black)
for x in (-2.82, -2.1):
    uv("Puppy floppy ear", (x, -1.25, 1.18), (0.22, 0.18, 0.38), wood)

# Cat foreground right
uv("Cat body", (2.25, -1.0, 0.55), (0.55, 0.42, 0.42), gray)
uv("Cat head", (2.25, -1.3, 1.02), (0.45, 0.40, 0.43), gray)
uv("Cat muzzle", (2.25, -1.67, 0.92), (0.23, 0.09, 0.16), white)
for x in (1.98, 2.52):
    ear = uv("Cat ear", (x, -1.25, 1.43), (0.18, 0.16, 0.30), gray)
    inner = uv("Cat inner ear", (x, -1.39, 1.44), (0.09, 0.04, 0.17), pink)
for x in (2.10, 2.40):
    uv("Cat eye", (x, -1.65, 1.10), (0.055, 0.04, 0.07), black)
uv("Cat nose", (2.25, -1.77, 0.99), (0.06, 0.04, 0.05), pink)
# Tail
rod("Cat tail", (2.7, -0.8, 0.55), (3.0, -0.8, 1.2), 0.09, gray)

# Chick at lower right
uv("Chick body", (3.35, -1.0, 0.45), (0.38, 0.34, 0.40), yellow)
uv("Chick head", (3.35, -1.15, 0.85), (0.30, 0.29, 0.30), yellow)
uv("Chick beak", (3.35, -1.45, 0.80), (0.12, 0.10, 0.09), orange)
for x in (3.23, 3.47):
    uv("Chick eye", (x, -1.42, 0.92), (0.035, 0.03, 0.05), black)

# ---------- Animation: gentle idle bounce ----------
root = bpy.data.objects.new("BOY_ANIMATION_ROOT", None)
scene.collection.objects.link(root)
for obj in boy_parts:
    obj.parent = root
    obj.matrix_parent_inverse = root.matrix_world.inverted()

root.location = (0, 0, 0)
root.keyframe_insert(data_path="location", frame=1)
root.location.z = 0.10
root.keyframe_insert(data_path="location", frame=20)
root.location.z = 0
root.keyframe_insert(data_path="location", frame=40)
root.location.z = 0.10
root.keyframe_insert(data_path="location", frame=60)
root.location.z = 0
root.keyframe_insert(data_path="location", frame=80)
root.location.z = 0.10
root.keyframe_insert(data_path="location", frame=100)
root.location.z = 0
root.keyframe_insert(data_path="location", frame=120)
root.location.z = 0.10
root.keyframe_insert(data_path="location", frame=140)
root.location.z = 0
root.keyframe_insert(data_path="location", frame=150)

# ---------- Camera and lighting ----------
bpy.ops.object.camera_add(location=(0, -18, 7.0))
camera = bpy.context.object
camera.name = "Vertical portrait camera"
target = Vector((0, 0.7, 2.25))
direction = target - camera.location
camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
camera.data.type = "ORTHO"
camera.data.ortho_scale = 10.4
camera.data.lens = 50
scene.camera = camera

bpy.ops.object.light_add(type="AREA", location=(-5, -8, 10))
key = bpy.context.object
key.name = "Large softbox key light"
key.data.energy = 1500
key.data.shape = "DISK"
key.data.size = 8
key.rotation_euler = (math.radians(25), 0, math.radians(-25))

bpy.ops.object.light_add(type="AREA", location=(6, 1, 7))
fill = bpy.context.object
fill.name = "Warm fill light"
fill.data.energy = 900
fill.data.size = 7
fill.rotation_euler = (math.radians(20), 0, math.radians(145))

# Soft world illumination
world = bpy.data.worlds.new("Pastel blue world") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.22, 0.48, 0.72, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.45

# Set frame and render quality
scene.frame_set(1)
scene.render.image_settings.color_mode = "RGB"
scene.render.resolution_percentage = 100
scene.render.filepath = "/studio/output/frame_"
scene.camera.data.dof.use_dof = True
scene.camera.data.dof.focus_object = root
scene.camera.data.dof.aperture_fstop = 8

# Save project for inspection and render animation
import os
os.makedirs("/studio/output", exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath="/studio/output/ai-video-studio-clay-scene.blend")
print("AI VIDEO STUDIO: clay 3D scene created successfully.")
print("Render engine: Cycles CPU | Samples: 8 | Frames: 150")
