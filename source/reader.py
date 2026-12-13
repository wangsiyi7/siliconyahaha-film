"""Three real phone screens from the product plate, never retypeset."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stage import *

world("f2f8ff", 0.48)
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "None"
r.film_transparent = True
r.image_settings.color_mode = "RGBA"
r.motion_blur_shutter = 0.317
c.use_denoising = False
c.max_bounces = 2
c.diffuse_bounces = 1
c.glossy_bounces = 2
black = mat("101512", 0.239, 0.34, spec=0.531)
rubber = mat("303d39", 0.438)
rim = mat("95a79e", 0.271, 0.805, coat=0.29)
orange = mat("e46e3d", 0.251, 0.46)
glass = mat("131a1a", 0.113, 0.436, spec=0.523, coat=0.4)
metal = mat("53645d", 0.223, 0.827)


def screen(i):
    col = tex("screen%d.png" % i)
    nd = col.node_tree.nodes
    lk = col.node_tree.links
    texnode = nd.get("Image Texture")
    texnode.interpolation = "Linear"
    emiss = nd.new("ShaderNodeEmission")
    lk.new(texnode.outputs["Color"], emiss.inputs["Color"])
    lk.new(emiss.outputs["Emission"], nd.get("Material Output").inputs["Surface"])
    return col


def phone(i):
    par = empty("Reader " + str(i))
    rounded(
        "Phone",
        (0, 0, 0),
        (1.817, 3.876, 0.187),
        0.238,
        [rim, metal, rim][i],
        par,
        edge=0.039,
        n=14,
    )
    rounded(
        "Polished rail", (0, 0, 0.026), (1.819, 3.875, 0.038), 0.239, rim, par, edge=0.008, n=14
    )
    rounded("Gasket", (0, 0, 0.094), (1.779, 3.846, 0.038), 0.226, black, par, edge=0.014, n=14)
    rounded("Glass", (0, 0, 0.111), (1.756, 3.824, 0.026), 0.217, glass, par, edge=0.012, n=14)
    rounded("OLED", (0, 0, 0.124), (1.689, 3.754, 0.0095), 0.188, black, par, n=18, pic=screen(i))
    rounded("Earpiece", (0, 1.899, 0.124), (0.354, 0.021, 0.009), 0.01, metal, par, n=6)
    for side in [-1, 1]:
        for sy in [-1, 1]:
            box(
                "Seam", (0.909 * side, sy * 1.355, 0.004), (0.007, 0.024, 0.132), rubber, 0.003, par
            )
        for x in range(6):
            cyl(
                "Grille",
                (side * (0.294 + x * 0.062), -1.938, 0),
                0.017,
                0.009,
                black,
                0.003,
                par,
                (90, 0, 0),
                n=14,
            )
    box("Port", (0, -1.936, 0), (0.262, 0.018, 0.071), black, 0.008, par)
    for j, ys in enumerate([0.934, 0.588, 0.214, 0.545]):
        side = 1 if j == 3 else -1
        box(
            "Button",
            (0.916 * side, ys, -0.008),
            (0.039, [0.143, 0.257, 0.257, 0.513][j], 0.068),
            orange if j == 0 else metal,
            0.017,
            par,
            n=5,
        )
    return par


p, ls, rs = [phone(i) for i in range(3)]
for f, x, y, z, tx, ty, tz, sc in [
    (-2, 2.167, 0.714, -2.675, 22, -29, 64, 0.895),
    (9, 1.575, 0.114, -0.251, 67, -18, 31, 1.094),
    (19, 1.434, 0.08, 0.058, 89, 6, 1, 1.03),
    (35, 1.419, 0.004, 0.096, 85, 2, -12, 0.993),
    (60, 1.379, -0.066, 0.039, 86, -4, -17, 1.026),
    (71, 1.407, -0.28, 0.064, 85, -6, -8, 1.056),
    (83, 0.597, -0.542, 0.053, 90, 3, 15, 0.988),
    (97, -0.045, -0.377, 0.036, 91, -2, -3, 1.047),
    (108, 0.0, -0.368, 0.012, 90, 0, 0, 1.021),
    (126, 0, -0.469, 0.027, 91, 0.5, 2, 1.034),
    (146, 0.026, -0.537, 0.047, 88, 0, -3, 1.054),
]:
    pose(p, f, (x, y, z), (tx, ty, tz), sc)
for j, ob in [(-1, ls), (1, rs)]:
    d = 3 * j
    for f, x, y, z, tilt, spin, yaw, sz in [
        (1, 7.201, 1.46, -0.437, 70, 13, 76, 0.887),
        (69, 6.654, 1.63, -0.339, 72, 18, 72, 0.914),
        (81, 3.715, 1.02, -0.174, 76, 15, 44, 0.952),
        (95, 2.542, 0.301, 0.034, 87, 3, -28, 1.024),
        (108, 2.479, 0.393, -0.006, 90, 6, -19, 0.998),
        (125, 2.449, 0.304, -0.029, 89, 5, -21, 1.003),
        (146, 2.437, 0.315, 0.011, 90, 4, -23, 1.016),
    ]:
        pose(ob, f + d, (x * j, y, z), (tilt, spin * j, yaw * j), sz)
light("Strip", (-3.1, -4.6, 4.716), (0, 0, 0), 481, 5.13, "fff6e6", "RECTANGLE", 1.8)
light("Sky", (3.438, -2.05, 4.427), (0, 0, 0), 440, 4.813, "e9faff")
light("Edge", (1.025, 2.23, -2.62), (0, 0, 0), 345, 2.667, "ffecbd", "RECTANGLE", 4)
light("Rim", (-5.5, 1.65, 0.188), (-1, 0, 0), 294, 2.34, "effcff", "RECTANGLE", 5.3)
ca = cam()
for f, loc, aim, lens in [
    (1, (0, -10.828, 1.246), (0, 0, -0.009), 53),
    (26, (0, -11.66, 0.693), (0, 0, 0), 52.76),
    (67, (0.178, -11.487, 0.27), (0, 0, 0), 52.33),
    (98, (0.074, -12.475, 0.088), (0, 0, 0), 52.28),
    (146, (-0.226, -12.646, 0.143), (0, 0, 0), 52.45),
]:
    shot(ca, f, loc, aim, lens)
ca.data.dof.use_dof = False
finish("reader", 144)
