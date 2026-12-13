"""A smiling ink-and-honey orrery, rendered against transparent film."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stage import *

r.resolution_x = 1280
r.resolution_y = 1280
r.image_settings.color_mode = "RGBA"
r.film_transparent = True
r.motion_blur_shutter = 0.265
c.max_bounces = 3
c.diffuse_bounces = 1
c.glossy_bounces = 2
world("fff5db", 0.437)
gold = mat("ffb81e", 0.324, spec=0.33, coat=0.238)
honey = mat("f59526", 0.404)
juice = mat("ff6127", 0.343, coat=0.221)
jade = mat("76b99a", 0.374, coat=0.261)
cream = mat("fff1ce", 0.393, coat=0.136)
forest = mat("133831", 0.375, coat=0.211)
eye = mat("132622", 0.281, coat=0.19)
white = mat("fff9eb", 0.258, emit=0.26)
brass = mat("eaad45", 0.253, 0.548)
o = empty("Orbital system")
ball = empty("Tilt", par=o)
orb("A small planet", (0, 0, 0), 1.465, gold, ball, n=96)


def surface(x, z, h=1.468):
    return (x, -sqrt(max(0.001, h * h - x * x - z * z)), z)


for s in [-1, 1]:
    g = empty("Blink", surface(0.451 * s, 0.363), ball, (-13, 0, 19 * s))
    orb("Eye", (0, 0, 0), (0.094, 0.046, 0.191), eye, g, k=0.762, n=40)
    orb("Gleam", (-0.023, -0.039, 0.068), (0.025, 0.011, 0.037), white, g, n=20)
    for t in [22, 65 if s > 0 else 86]:
        for df, v in [(-2.5, 1), (-0.51, 0.212), (0, 0.155), (0.8, 0.181), (2.9, 1)]:
            pose(g, t + df, sc=(1.21 - 0.21 * v, 1, v))
    orb(
        "Freckle",
        surface(0.791 * s, -0.019),
        (0.182, 0.039, 0.09),
        juice,
        ball,
        (0, 0, 33 * s),
        n=34,
    )


def smile(u):
    x = 1.11 * u - 0.555
    return surface(x, -0.45 + 0.29 * (2 * u - 1) ** 2, 1.488)


tube("Grin", [smile(i / 18) for i in range(19)], 0.059, forest, ball)
for j in (0, 1):
    orb("Inky tip", smile(j), 0.059, forest, ball, n=18)
# Four highlighted craters on the far side.
for j, (lo, lat, sz) in enumerate(
    [
        (-1.913, 0.615, 0.224),
        (-2.236, 0.469, 0.109),
        (-1.866, 0.245, 0.153),
        (2.411, -0.239, 0.272),
        (2.626, 0.292, 0.188),
        (1.949, -0.429, 0.098),
    ]
):
    p = empty("Crater", par=ball, ang=(0, 0, math.degrees(lo)))
    orb(
        "Peel",
        (0, -1.414 * cos(lat), 1.414 * sin(lat)),
        (sz, 0.092, sz),
        honey,
        p,
        (-math.degrees(lat), 0, 0),
    )
# The front arc passes below the mouth.
axis = empty("Ecliptic", par=o)


def band(rad0, rad1, z, col):
    obj = grid(
        "Ring plane",
        lambda u, v: (
            (rad1 + (rad0 - rad1) * v) * cos(tau * u),
            (rad1 + (rad0 - rad1) * v) * sin(tau * u),
            z,
        ),
        168,
        1,
        (0, 0, 0),
        col,
        axis,
    )
    sol = obj.modifiers.new("Thickness", "SOLIDIFY")
    sol.thickness = 0.046
    sol.offset = 0
    bevel(obj, 0.018, 2)


band(1.767, 2.018, 0, juice)
band(2.036, 2.296, 0, cream)
ring("Hairline", (0, 0, 0), 2.418, 0.017, brass, axis, n=128)
ring("Inner line", (0, 0, 0), 1.769, 0.023, juice, axis, n=120)
ring("Outer line", (0, 0, 0), 2.293, 0.022, cream, axis, n=128)
for j, (sz, col, distance, h, ang, spd) in enumerate(
    [
        (0.238, jade, 2.441, 0.115, 162, 2.7),
        (0.168, juice, 2.481, 0.092, 316, 2.7),
        (0.112, honey, 2.445, -0.035, 330, 2.7),
        (0.086, white, 2.464, 0.069, 178, 2.7),
    ]
):
    planet = empty("Revolve", par=axis)
    orb("Orbiting moon", (distance, 0, h), sz, col, planet, n=36)
    for f in (-3, 102):
        pose(planet, f, ang=(0, 0, f * spd + ang))
    linear(planet)
for f, tilt, rot, sz in [
    (-2, (-19, 8, -148), (27, 37, -11), 0.81),
    (9, (-5, -8, -73), (23, 26, 4), 1.064),
    (21, (-2, 2, 7), (17, 13, 3), 1.034),
    (31, (-8, 4, 0), (22, 16, 4), 0.988),
    (47, (-3, -4, -12), (18, 7, 0), 1),
    (62, (-5, -10, -22), (17, -13, 0), 0.98),
    (84, (-7, 6, 11), (20, -19, 4), 1.041),
    (99, (8, -8, 97), (23, 3, 0), 0.941),
]:
    pose(ball, f, ang=tilt)
    pose(axis, f, ang=rot)
    pose(o, f, loc=(0, 0, 0.077 * sin(f * 0.121)), sc=sz)
light("Window", (-3.72, -4.944, 6.546), (0, 0, 0), 787, 5.28, "fff4dd")
light("Sky", (4.36, -3.467, 1.81), (0, 0, 0), 291, 4.41, "d8f4ff")
light("Glint", (2.763, 1.8, 4.22), (0, 0, 0.1), 807, 3.01, "ffeeab")
light("Edge", (-3.9, 1.6, 0.016), (0, 0, 0.1), 348, 2.976, "ffe8d4")
scene.view_settings.exposure = -0.17
ca = cam()
shot(ca, 1, (0, -11.34, 0.747), (0, 0, 0), 65, (0, -0.435, 0.121), 6.6)
finish("planet", 96)
