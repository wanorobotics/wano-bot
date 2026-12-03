"""Transparent Cycles renders of the robot.

blender -b -P render_robot.py -- ../models/wano-bot.glb ../renders
"""
import sys
from pathlib import Path

import bpy
from mathutils import Vector

model, out = [Path(p).resolve() for p in sys.argv[-2:]]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(model))
scene = bpy.context.scene
for mat in bpy.data.materials:
    node = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if mat.use_nodes else None
    if node and "Graphite" in mat.name:
        node.inputs["Base Color"].default_value = (0.06, 0.07, 0.07, 1)
        node.inputs["Roughness"].default_value = 0.42
    if node and "Citron" in mat.name:
        node.inputs["Base Color"].default_value = (0.48, 0.66, 0.02, 1)
scene.render.engine = "CYCLES"
scene.cycles.samples = 96
scene.cycles.use_denoising = True
scene.render.film_transparent = True
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
world = bpy.data.worlds.new("studio")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.5, 0.56, 0.46, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.35


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def light(location, target, energy, size, color):
    data = bpy.data.lights.new("area", "AREA")
    data.energy, data.size, data.color = energy, size, color
    obj = bpy.data.objects.new("area", data)
    obj.location = location
    aim(obj, target)
    scene.collection.objects.link(obj)


light((2.2, -1.6, 2.4), (0, 0, 0.8), 110, 1.2, (1, 0.97, 0.9))  # key, warm
light((1.5, 2.4, 1.2), (0, 0, 0.8), 45, 1.4, (0.85, 0.95, 1))  # fill, cool
light((-2, 0.6, 2.2), (0, 0, 1), 60, 0.9, (0.9, 1, 0.75))  # rim, a touch of lime
light((2.5, 0.3, 0.2), (0, 0, 0.4), 25, 1.2, (1, 1, 1))  # low front
data = bpy.data.cameras.new("camera")
camera = bpy.data.objects.new("camera", data)
scene.collection.objects.link(camera)
scene.camera = camera
for name, location, target, lens, size in (
    ("front", (3.0, -1.5, 1.25), (0, 0, 0.62), 62, (1100, 1400)),
    ("face", (1.5, -0.55, 1.12), (0.02, 0, 0.93), 70, (1200, 900)),
    ("base", (1.7, -0.95, 0.85), (0.02, 0, 0.16), 62, (1200, 800)),
    ("arm", (1.25, -1.0, 1.25), (0.1, -0.22, 1.0), 80, (1200, 800)),
):
    camera.location = location
    aim(camera, target)
    data.lens = lens
    scene.render.resolution_x, scene.render.resolution_y = size
    scene.render.filepath = str(out / f"{name}.png")
    bpy.ops.render.render(write_still=True)
