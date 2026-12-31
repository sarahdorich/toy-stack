"""Render the pictures for a toy from its toy.yml.

    python scripts/render.py toys/shark-treasure-box
    python scripts/render.py group

The first makes one picture of the finished toy and one of each part.
The second makes docs/all-toys.jpg, the picture of everything together.
"""

import math
import sys
from pathlib import Path

import bpy
import yaml
from mathutils import Vector

ROOT = Path(__file__).resolve().parent.parent
SIZE = (1200, 900)
MARGIN = 0.12

# where each toy stands in the group picture, in mm
GROUP = {
    "clip-and-build-house-fort-kit": (0, 180),
    "dragon-egg-treasure-box": (-222, 125),
    "monster-treasure-chest": (222, 125),
    "dinosaur-volcano-treasure-box": (-195, 10),
    "mushroom-house-treasure-box": (-85, 10),
    "secret-compartment-puzzle-box": (-10, 10),
    "sleeping-cat-treasure-box": (78, 10),
    "axolotl-treasure-box": (153, 10),
    "shark-treasure-box": (233, 10),
    "charms": (0, -85),
    "finger-skateboard-half-pipe-ramp": (170, -85),
    "my-gym/mini-barbell-weight-plates": (-170, -85),
    "jumping-cat": (-98, -88),
    "rope-climbing-sloth": (-300, 125),
    "workout-dice-exercise-game": (316, -85),
    "my-gym/mini-squat-rack-pull-up-bar": (-265, -285),
    "weightlifting-gorilla-balance-game": (-175, -285),
    "my-gym/mini-gym-push-sled": (-80, -285),
    "kettlebell-treasure-box": (5, -285),
    "my-gym/plyo-box-with-secret-drawer": (95, -285),
    "my-gym/otter-rowing-machine": (222, -285),
    "toy-figurines/cat-with-wings-and-horns": (310, 10),
    "toy-figurines/mini-kitten-figurines": (345, -285),
    "toy-figurines/great-white-shark-with-crown": (372, 125),
    "tree-house-with-swing": (-350, -285),
    "my-gym/squat-rack-lifting-platform": (432, -70),
    "toy-figurines/yorkie-buddy": (68, -385),
    "toy-figurines/buddys-toy-monster": (30, -393),
    "my-gym/girl-lifter": (490, 160),
    "my-gym/extra-weight-plates": (-60, -385),
    "note-eating-monster-fidget-toy": (425, -310),
    "barbell-to-do-list-fidget-toy": (170, -400),
    "ski-and-snowboard-pen-holder": (-300, -60),
    "brick-figurines/space-hero-with-ray-blaster": (-395, 125),
    "brick-figurines/clip-on-space-hero": (110, -395),
}


def hex_to_linear(color):
    rgb = [int(color.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb] + [1]


def add_part(stl, color, at=(0, 0, 0), rotate=(0, 0, 0)):
    bpy.ops.wm.stl_import(filepath=str(stl))
    part = bpy.context.object
    part.location = at
    part.rotation_euler = [math.radians(r) for r in rotate]
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))

    plastic = bpy.data.materials.new(color)
    plastic.use_nodes = True
    shader = plastic.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = hex_to_linear(color)
    shader.inputs["Roughness"].default_value = 0.45
    part.data.materials.clear()
    part.data.materials.append(plastic)
    return part


def add_light(location, target, size, power):
    bpy.ops.object.light_add(type="AREA", location=location)
    light = bpy.context.object
    light.data.size = size
    light.data.energy = power
    light.rotation_euler = (target - light.location).to_track_quat("-Z", "Y").to_euler()


def use_gpu(scene):
    if sys.platform != "darwin":
        return
    cycles = bpy.context.preferences.addons["cycles"].preferences
    cycles.compute_device_type = "METAL"
    cycles.get_devices()
    scene.cycles.device = "GPU"


def render(parts, out, angle=35, tilt=24, size=SIZE):
    """parts is a list of (stl, color, at, rotate)"""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objects = [add_part(*p) for p in parts]
    bpy.context.view_layer.update()

    corners = [o.matrix_world @ Vector(c) for o in objects for c in o.bound_box]
    low = Vector([min(c[i] for c in corners) for i in range(3)])
    high = Vector([max(c[i] for c in corners) for i in range(3)])
    middle, r = (low + high) / 2, (high - low).length / 2

    # floor that blends into the background
    bpy.ops.mesh.primitive_plane_add(size=r * 200, location=(middle.x, middle.y, low.z))
    floor = bpy.context.object
    paper = bpy.data.materials.new("paper")
    paper.use_nodes = True
    paper.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.9, 0.88, 0.85, 1)
    paper.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1
    floor.data.materials.append(paper)

    a, t = math.radians(angle), math.radians(tilt)
    view = Vector((math.sin(a) * math.cos(t), -math.cos(a) * math.cos(t), math.sin(t)))
    bpy.ops.object.camera_add(location=middle + view * r * 6)
    camera = bpy.context.object
    camera.rotation_euler = (-view).to_track_quat("-Z", "Y").to_euler()
    camera.data.lens = 90
    camera.data.clip_end = r * 1000
    scene = bpy.context.scene
    scene.camera = camera
    scene.render.resolution_x, scene.render.resolution_y = size

    # move the camera so the toy just fits, then back up to leave the same margin around every one
    bpy.context.view_layer.update()
    spot, _ = camera.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), [n for c in corners for n in c])
    camera.location = spot + view * (spot - middle).length * MARGIN

    side = Vector((math.cos(a), math.sin(a), 0))
    add_light(middle - side * r * 3 + view * r * 2 + Vector((0, 0, r * 4)), middle, r * 3, r * r * 190)
    add_light(middle + side * r * 4 + view * r * 2 + Vector((0, 0, r * 2)), middle, r * 4, r * r * 80)

    world = bpy.data.worlds.new("world")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (1, 0.98, 0.95, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.55
    scene.world = world

    scene.render.engine = "CYCLES"
    use_gpu(scene)
    scene.cycles.samples = 64
    scene.cycles.use_denoising = True
    scene.view_settings.view_transform = "Standard"
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 90
    scene.render.filepath = str(Path(out).resolve())
    bpy.ops.render.render(write_still=True)


def load(folder):
    return yaml.safe_load((folder / "toy.yml").read_text())


def finished_parts(folder, move=(0, 0)):
    parts = []
    for p in load(folder)["finished"]:
        x, y, z = p.get("at", (0, 0, 0))
        parts.append((folder / p["file"], p["color"], (x + move[0], y + move[1], z), p.get("rotate", (0, 0, 0))))
    return parts


def render_toy(folder):
    toy = load(folder)
    angle, tilt = toy.get("angle", 35), toy.get("tilt", 24)

    # each part, the way it sits on the printer
    for part in toy["parts"]:
        stl = folder / part["file"]
        render([(stl, part["color"])], stl.with_suffix(".jpg"), part.get("angle", angle), part.get("tilt", tilt))

    render(finished_parts(folder), folder / "finished.jpg", angle, tilt)


def render_group():
    parts = [p for name, spot in GROUP.items() for p in finished_parts(ROOT / "toys" / name, spot)]
    render(parts, ROOT / "docs" / "all-toys.jpg", angle=0, tilt=24, size=(1280, 640))


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        if arg == "group":
            render_group()
        else:
            render_toy(Path(arg))
