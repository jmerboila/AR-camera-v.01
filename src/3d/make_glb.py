"""Builds assets/bag3d.glb: snack bag rises out of the poster and chips burst around it (5 s loop).
Run headless: blender -b --factory-startup --python src/3d/make_glb.py
Axes: Blender +Z = up along the poster, -Y = out of the poster toward the viewer (glTF export converts).
Units match ar.html: poster is 1 wide x 1.5 tall."""
import bpy, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "assets", "bag3d.glb")
FPS, END = 24, 120

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps, sc.frame_start, sc.frame_end = FPS, 1, END


def mat(name, color, img=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = 0.6
    if img:
        tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(img)
        m.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        m.node_tree.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
        m.blend_method = "CLIP" if hasattr(m, "blend_method") else None
    return m


def key(obj, frame, **props):
    for k, v in props.items():
        setattr(obj, k, v)
        obj.keyframe_insert(data_path=k, frame=frame)


# --- bag: dark body + textured front and back planes (bag art has transparent crimped edges)
root = bpy.data.objects.new("Bag", None); sc.collection.objects.link(root)
bpy.ops.mesh.primitive_cube_add(size=1)
body = bpy.context.object; body.name = "BagBody"
body.scale = (0.46, 0.08, 0.6); body.parent = root
body.data.materials.append(mat("BagDark", (0.02, 0.005, 0.006)))
front_mat = mat("BagFront", (1, 1, 1), os.path.join(HERE, "bag_front.png"))
for side, y in (("Front", -0.041), ("Back", 0.041)):
    bpy.ops.mesh.primitive_plane_add(size=1)
    p = bpy.context.object; p.name = "Bag" + side
    p.rotation_euler = (math.radians(90), 0, 0 if side == "Front" else math.pi)
    p.scale = (0.5, 0.68, 1); p.location = (0, y, 0); p.parent = root
    p.data.materials.append(front_mat)

# rise out of the poster, then sway (A-Frame target origin = poster centre)
key(root, 1, location=(0, 0.0, -0.1), scale=(0.01, 0.01, 0.01), rotation_euler=(0, 0, 0))
key(root, 18, location=(0, -0.35, 0.05), scale=(1.1, 1.1, 1.1))
key(root, 24, scale=(1, 1, 1))
for f, a in ((24, 0), (54, 25), (84, -25), (114, 0)):
    key(root, f, rotation_euler=(0, 0, math.radians(a)))
key(root, END, location=(0, -0.35, 0.05), scale=(1, 1, 1))

# --- chips: flat triangles that burst out and orbit
gold = mat("Chip", (1.0, 0.62, 0.08))
random.seed(4)
for i in range(14):
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.07, depth=0.012)
    c = bpy.context.object; c.name = f"Chip{i}"; c.data.materials.append(gold)
    a = i / 14 * 2 * math.pi
    r, z = random.uniform(0.38, 0.55), random.uniform(-0.45, 0.5)
    spin = random.uniform(1, 3) * 2 * math.pi
    key(c, 1, location=(0, -0.35, 0.05), scale=(0, 0, 0), rotation_euler=(0, 0, 0))
    for f in (14, 40, 66, 92, END):  # orbit around the bag
        t = a + (f - 14) / (END - 14) * 2 * math.pi
        key(c, f, location=(r * math.cos(t), -0.35 + r * math.sin(t) * 0.8, z), scale=(1, 1, 1),
            rotation_euler=(spin * f / END, spin * 0.5 * f / END, 0))

# smooth keys, then export
for ob in bpy.data.objects:
    if ob.animation_data and ob.animation_data.action:
        for fc in getattr(ob.animation_data.action, "fcurves", []):
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"

kw = dict(filepath=OUT, export_format="GLB", export_animations=True, export_yup=True)
try:
    bpy.ops.export_scene.gltf(**kw, export_animation_mode="SCENE")  # one clip for everything
except TypeError:
    bpy.ops.export_scene.gltf(**kw)
print("GLB", OUT, os.path.getsize(OUT))
