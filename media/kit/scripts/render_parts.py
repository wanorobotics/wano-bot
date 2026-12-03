"""One transparent picture per printed part (Blender Workbench, fast).

blender -b -P render_parts.py -- ../../../hardware/print/stl /tmp/wano-parts
"""
import sys
from pathlib import Path

import bpy
from mathutils import Vector

stl, out = [Path(p).resolve() for p in sys.argv[-2:]]
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
scene.render.film_transparent = True
shading = scene.display.shading
shading.light, shading.color_type = "STUDIO", "OBJECT"
shading.show_cavity = shading.show_object_outline = True
data = bpy.data.cameras.new("camera")
data.type, data.clip_end = "ORTHO", 10000
camera = bpy.data.objects.new("camera", data)
scene.collection.objects.link(camera)
scene.camera = camera
W, H = scene.render.resolution_x, scene.render.resolution_y = 420, 320


def color(name):
    if name.startswith("citron"):
        return (0.62, 0.78, 0.1, 1)
    if name.startswith(("protection", "argent")):
        return (0.75, 0.77, 0.76, 1)
    if name.startswith("opale"):
        return (0.9, 0.86, 0.75, 1)
    return (0.42, 0.46, 0.45, 1)


def view(name):  # where the camera stands, so that inner faces show
    for prefix, direction in (
        ("coque-avant", (-1, 0.6, 0.45)),
        ("coque-arriere", (1, 0.6, 0.5)),
        ("capot", (0.5, 0.8, -0.9)),
        ("tete", (0.9, 0.7, -0.8)),
        ("panneau-gauche", (-0.6, -0.9, 0.6)),
        ("panneau-droit", (-0.6, 0.9, 0.6)),
    ):
        if name.startswith(prefix):
            return Vector(direction).normalized()
    return Vector((1, 0.8, 0.7)).normalized()


for path in sorted(stl.glob("*.stl")):
    bpy.ops.wm.stl_import(filepath=str(path))
    obj = bpy.context.object
    obj.color = color(path.stem)
    direction = view(path.stem)
    turn = direction.to_track_quat("Z", "Y")
    corners = [turn.inverted() @ Vector(c) for c in obj.bound_box]
    low = Vector([min(c[i] for c in corners) for i in range(3)])
    high = Vector([max(c[i] for c in corners) for i in range(3)])
    camera.rotation_euler = turn.to_euler()
    camera.location = turn @ ((low + high) / 2) + direction * 3000
    data.ortho_scale = 1.1 * max(high.x - low.x, (high.y - low.y) * W / H)
    scene.render.filepath = str(out / f"{path.stem}.png")
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(obj, do_unlink=True)
