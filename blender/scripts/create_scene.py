
import bpy
import math
import os

# RESET SCENE
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene

# RENDER SETTINGS
scene.render.engine = "BLENDER_EEVEE_NEXT" if hasattr(
    bpy.types, "BLENDER_EEVEE_NEXT"
) else "BLENDER_EEVEE"

scene.render.resolution_x = 720
scene.render.resolution_y = 1280
scene.render.resolution_percentage = 100
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 150

scene.render.image_settings.file_format = "PNG"
scene.render.filepath = "/studio/output/frame_"

# COLOR
scene.view_settings.view_transform = "Standard"

# MATERIALS
def make_material(name, color, roughness=0.6):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    mat.node_tree.nodes["Principled BSDF"].inputs[
        "Base Color"
    ].default_value = (*color, 1)
    mat.node_tree.nodes["Principled BSDF"].inputs[
        "Roughness"
    ].default_value = roughness
    return mat

cream = make_material("Cream", (0.95, 0.72, 0.56))
teal = make_material("Teal", (0.02, 0.4, 0.36))
brown = make_material("Dark Brown", (0.06, 0.025, 0.018))
black = make_material("Black", (0.005, 0.005, 0.005))
pink = make_material("Pink", (0.95, 0.35, 0.48))
blue = make_material("Blue", (0.025, 0.07, 0.2))

# SPHERE HELPER
def create_sphere(name, location, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32,
        ring_count=24,
        location=location
    )
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    return obj

# CUBE HELPER
def create_cube(name, location, scale, material):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(
        location=False,
        rotation=False,
        scale=True
    )
    obj.data.materials.append(material)

    bevel = obj.modifiers.new("Rounded Edges", "BEVEL")
    bevel.width = 0.12
    bevel.segments = 4

    obj.modifiers.new("Weighted Normals", "WEIGHTED_NORMAL")
    return obj

# HEAD
create_sphere(
    "Character Head",
    (0, 0, 3.2),
    (0.9, 0.75, 0.9),
    cream
)

# HAIR
create_sphere(
    "Hair Cap",
    (0, 0.04, 3.75),
    (0.93, 0.78, 0.5),
    brown
)

for x, z in [
    (-0.65, 3.65),
    (-0.35, 3.9),
    (0, 3.98),
    (0.35, 3.9),
    (0.65, 3.65)
]:
    create_sphere(
        "Curly Hair",
        (x, -0.08, z),
        (0.28, 0.3, 0.28),
        brown
    )

# EYES
for x in [-0.32, 0.32]:
    create_sphere(
        "Eye",
        (x, -0.69, 3.28),
        (0.1, 0.07, 0.14),
        black
    )

# BODY
create_cube(
    "Teal Jacket",
    (0, 0, 2.05),
    (1.1, 0.55, 0.95),
    teal
)

create_cube(
    "Cream Shirt",
    (0, -0.29, 2.05),
    (0.45, 0.08, 0.85),
    cream
)

# ARMS
for x in [-0.68, 0.68]:
    arm = create_sphere(
        "Arm",
        (x, 0, 2.05),
        (0.2, 0.23, 0.55),
        teal
    )
    arm.rotation_euler[1] = x * 0.35

    create_sphere(
        "Hand",
        (x * 1.12, 0, 1.55),
        (0.17, 0.17, 0.17),
        cream
    )

# LEGS
for x in [-0.28, 0.28]:
    create_cube(
        "Blue Pants",
        (x, 0, 1.2),
        (0.36, 0.4, 0.8),
        blue
    )

    create_sphere(
        "Pink Shoes",
        (x, -0.15, 0.75),
        (0.28, 0.4, 0.18),
        pink
    )

# FLOOR
floor_mat = make_material("Floor", (0.65, 0.48, 0.52))
create_cube(
    "Floor",
    (0, 0, 0.4),
    (200, 200, 0.2),
    floor_mat
)

# CAMERA
bpy.ops.object.camera_add(location=(5, -10, 4))
camera = bpy.context.object
camera.rotation_euler = (
    math.radians(75),
    0,
    math.radians(25)
)
camera.data.type = "ORTHO"
camera.data.ortho_scale = 5.5
scene.camera = camera

# LIGHT
bpy.ops.object.light_add(
    type="AREA",
    location=(0, -5, 7)
)
light = bpy.context.object
light.data.energy = 1000
light.data.shape = "DISK"
light.data.size = 6
light.rotation_euler = (0, 0, 0)

# ANIMATION
for frame in range(1, 151):
    scene.frame_set(frame)

    for obj in bpy.data.objects:
        if obj.name == "Character Head":
            obj.location.z = 3.2 + 0.04 * math.sin(frame / 12)

            obj.keyframe_insert(
                data_path="location",
                frame=frame
            )

# OUTPUT
os.makedirs("/studio/output", exist_ok=True)

print("Blender scene successfully created.")
print("Ready to render.")
