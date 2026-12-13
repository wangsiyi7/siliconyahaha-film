"""A true six-second motion loop. Plates are rendered on transparent film."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from post import *

r.resolution_x = 1440
r.resolution_y = 1440
r.image_settings.color_mode = "RGBA"
r.film_transparent = True
r.use_motion_blur = True
r.motion_blur_shutter = 0.334
bpy.data.objects["Stage"].visible_camera = False
ca.data.shift_x = 0
ca.data.shift_y = -0.008
# Sample the very same cyclic pose function beyond the cut for centred motion blur.
N = 144
book = bpy.data.objects["Book"]
report = bpy.data.objects["Report"]
ticket = bpy.data.objects["Ride"]
pins = [(o, list(o.location)) for o in scene.objects if o.name.startswith("Pin")]
stars = [(o, list(o.location)) for o in scene.objects if o.name.startswith("Twinkle")]


def lobe(u, a, w):
    return math.exp(-((((u - a + 0.5) % 1 - 0.5) / w) ** 2))


for f in range(-5, N + 10, 2):
    u = (f - 1) / N
    a = tau * u
    nod = lobe(u, 0.241, 0.079)
    dip = lobe(u, 0.625, 0.081)
    greet = lobe(u, 0.206, 0.141)
    hi = lobe(u, 0.71, 0.086)
    w = sin(7 * a - 1.46) * greet + sin(6 * a) * hi * 0.77
    dr = 0.042 * sin(2 * a - 0.428)
    pose(b["root"], f, loc=(0, -0.058, 0.339), ang=(0, 0, -13 + 4.63 * sin(a - 0.4)))
    pose(b["body"], f, sc=(1 - 0.34 * dr, 1 - 0.28 * dr, 1 + dr * 0.416))
    pose(
        b["head"],
        f,
        ang=(
            -9 + 3.7 * nod + 1.6 * cos(2 * a) - 3 * hi,
            -4 - 6 * sin(a + 0.731) - 4.2 * dip,
            7 + 6 * sin(a - 1.22) + 6.7 * hi,
        ),
    )
    pose(b["arms"][0], f, ang=(-109 - 24 * greet - 10 * w + 8 * sin(a), -42 - 12 * w, -33 - 12 * w))
    pose(b["arms"][1], f, ang=(-32 - 13 * nod - 45 * dip, 25 + 7 * sin(a), -3 + 13 * dip))
    for j, sgn in enumerate([-1, 1]):
        pose(
            b["ears"][j],
            f,
            ang=(
                -7 + sgn * 4.6 * cos(2 * a + 0.405 * j) + 7 * nod,
                sgn
                * (20 + 3.1 * sin(2 * a + j) + 7 * greet + 11 * lobe(u, 0.56 + 0.019 * j, 0.029)),
                sgn * 3,
            ),
        )
        pose(
            b["ties"][j],
            f,
            ang=(
                3 + 4 * cos(2 * a),
                -27 + j * 53 + sin(4 * a + 1.2 * j) * 8,
                -12 - 12 * j + sin(3 * a) * 4.1,
            ),
        )
    pose(
        book,
        f,
        loc=(-1.713 + 0.083 * sin(a), 0.509 + 0.13 * sin(a), 1.758 + 0.147 * sin(2 * a + 0.31)),
        ang=(67 + 7 * cos(a), 11 + 5 * sin(a), 14 + 6 * sin(a + 0.93)),
    )
    pose(
        report,
        f,
        loc=(
            1.564 + 0.062 * cos(a + 0.9),
            0.298 + 0.121 * sin(a + 0.314),
            1.866 + 0.129 * sin(2 * a + 3.3),
        ),
        ang=(75 + 5.9 * cos(a + 0.7), -10 + 3.22 * sin(2 * a + 0.1), -13 + 8 * sin(a - 0.669)),
    )
    pose(
        ticket,
        f,
        loc=(
            0.212 + 0.132 * sin(a - 0.475),
            -1.94 - 0.022 * sin(2 * a),
            0.799 + 0.051 * sin(2 * a - 1.729),
        ),
        ang=(65 + 3.6 * sin(a), -4 + 2.7 * cos(a), -3.76 + 3.29 * sin(2 * a + 0.91)),
    )
    for j, (o, (x, y, z)) in enumerate(pins):
        pose(
            o,
            f,
            loc=(
                x + 0.108 * cos(a * 2 + 0.41 * j),
                y + 0.065 * sin(a + j),
                z + 0.15 * sin(a * 2 + 1.45 * j),
            ),
        )
    for j, (o, (x, y, z)) in enumerate(stars):
        k = 1 + 0.14 * sin(a * 3 + j)
        pose(
            o,
            f,
            loc=(
                x + 0.06 * sin(a + 0.414 * j),
                y + 0.062 * sin(2 * a),
                z + 0.083 * cos(a * 2 + 1.411 * j),
            ),
            ang=(4 + 14 * sin(a + j), 6 + 34 * cos(a * 2 + j), 6 * sin(a + j)),
            sc=k,
        )
    shot(
        ca,
        f,
        (0.26 + 0.289 * sin(a), -10.968 - 0.115 * cos(a), 5.636 + 0.097 * sin(a)),
        (0, 0, 1.512),
        73.8,
        (0, -0.313, 1.853),
        6.97,
    )
blinks(b, [35, 108])
finish("loop", N)
