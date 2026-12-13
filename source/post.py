import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bunny import *

world("fff1d9", 0.53)
base = mat("f3e2c4", 0.71, spec=0.18)
box("Stage", (0, 0, -0.22), (100, 120, 0.44), base)
lime = mat("b9cfa9", 0.5)
chalk = mat("fff6dc", 0.54)
gold = mat("ffb742", 0.34, 0.12)
rust = mat("cd4b21", 0.34)
pine = mat("164338", 0.42)
for j, (h, z, a, col) in enumerate(
    [(0.147, 0.074, 1.873, pine), (0.143, 0.207, 1.843, lime), (0.065, 0.295, 1.769, chalk)]
):
    cyl("Plinth", (0, 0, z), a, h, col, 0.035 if j != 2 else 0.02, n=96)
ring("Rim", (0, 0, 0.33), 1.668, 0.012, gold, n=96)
b = rabbit(at=(0, -0.058, 0.339), angle=-15, scale=1.112)
pose(b["head"], 1, ang=(-9, -7, 6))
pose(b["ears"][0], 1, ang=(-9, -26, -1))
pose(b["arms"][0], 1, ang=(-127, -41, -36))
# Printed cards orbiting the plinth.
rounded(
    "Book",
    (-1.694, 0.521, 1.72),
    (1.38, 1.687, 0.089),
    0.06,
    lime,
    ang=(66, 12, 15),
    edge=0.021,
    pic="sagebook.png",
)
rounded(
    "Report",
    (1.523, 0.286, 1.868),
    (1.27, 1.48, 0.083),
    0.067,
    rust,
    ang=(78, -11, -14),
    edge=0.02,
    pic="redbook.png",
)
rounded(
    "Ride",
    (0.221, -1.944, 0.808),
    (2.735, 0.912, 0.046),
    0.067,
    chalk,
    ang=(65, -5, -2),
    edge=0.012,
    pic="deskpass.png",
)
for i, (x, y, z, a) in enumerate(
    [
        (-1.148, -0.15, 2.939, 0.083),
        (1.822, 0.058, 0.782, 0.136),
        (1.3, 0.2, 3.268, 0.114),
        (-2.184, -0.117, 0.497, 0.094),
        (2.116, 0, 2.889, 0.064),
    ]
):
    orb("Pin", (x, y, z), a, [rust, gold, pine, rust, gold][i])


def spark(x, y, z, col, sz):
    o = empty("Twinkle", (x, y, z), ang=(4, 16, 0))
    for ang in (0, 90):
        orb("Spark", (0, 0, 0), (0.062 * sz, 0.058 * sz, 0.269 * sz), col, o, (0, ang, 0), k=1.34)


spark(-1.83, 0.205, 2.943, gold, 0.944)
spark(1.669, 0.22, 3.086, rust, 0.689)
spark(-1.744, -0.486, 0.758, gold, 0.766)
light("Softbox", (-4.341, -4.61, 7.34), (0, 0, 1.5), 633, 4.675, "fff5e7")
light("Shape", (3.688, -1.541, 4.738), (0, 0, 1.74), 203, 3, "dfedff")
light("Rim", (2.46, 3.902, 6.278), (0, 0, 2.3), 765, 3.302, "ffdfac")
sun((-5.36, 2.13, 7.81), 2.38, "ffe9c8", 9.3)
ca = cam()
shot(ca, 1, (0.26, -10.97, 5.606), (0, 0, 1.539), 43, (0, -0.313, 1.856), 5.8)
ca.data.shift_x = -0.202
r.use_motion_blur = False
scene.view_settings.exposure = -0.06
if __name__ == "__main__":
    finish("post", 1)
