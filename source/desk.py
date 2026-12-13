import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bunny import *

world("f2f4ff", 0.286)
# Paper, ceramic and lacquer.
cream = mat("fff2d2", 0.49, bump=0.066)
paper = mat("efdebb", 0.69, bump=0.13, scale=48)
sage = mat("38634a", 0.42, coat=0.08)
dark = mat("133f36", 0.46, bump=0.18)
brass = mat("de9945", 0.29, 0.72)
red = mat("cf401b", 0.42, bump=0.16)
gold = mat("f5b336", 0.45)
pale = mat("e9c192", 0.43, bump=0.15, scale=48)
box("Birch worktop", (0, 0, -0.12), (35, 27, 0.24), paper, 0.06)
box("Backdrop", (0, 6.3, 7), (38, 0.25, 15), mat("eddcc3", 0.78, bump=0.15, scale=26), 0.12)
box("Joinery", (0, 6.06, 0.22), (32, 0.2, 0.42), pale, 0.025)
# Cutting board and laid stationery.
rounded(
    "Cutting mat",
    (2.2, 0.3, 0.019),
    (7.2, 6.9, 0.035),
    0.16,
    dark,
    ang=(0, 0, -8),
    edge=0.012,
    pic="mat.png",
)
rounded(
    "Sketchpad",
    (-4.64, -3.473, 0.086),
    (4.4, 3.7, 0.165),
    0.055,
    cream,
    ang=(0, 0, 11),
    edge=0.018,
    pic="notes.png",
)


def clip(loc, angle, col, sz=1):
    e = empty("Brass loop", loc, None, (0, 0, angle))
    e.scale = xyz(sz)
    pts = [
        (0.11, -0.2, 0.01),
        (0.11, 0.24, 0.01),
        (0, 0.35, 0.01),
        (-0.11, 0.24, 0.01),
        (-0.11, -0.23, 0.012),
        (0, -0.34, 0.018),
        (0.085, -0.25, 0.026),
        (0.085, 0.17, 0.029),
        (0.006, 0.26, 0.03),
        (-0.07, 0.172, 0.029),
        (-0.07, -0.14, 0.021),
    ]
    tube("Clip", pts, 0.0145, col, e)


def pencil(loc, ang, col, size):
    o = empty("Coloured pencil", loc, None, (0, 0, ang))
    o.scale = xyz(size)
    cyl("Lacquer", (0, 0, 0), 0.087, 2.27, col, 0.006, o, (0, 90, 0), n=6)
    cyl("Cedar", (1.316, 0, 0), 0.083, 0.36, "ffcf94", 0.003, o, (0, 90, 0), n=18, a2=0.014)
    cyl("Point", (1.493, 0, 0), 0.023, 0.118, "40332c", 0.002, o, (0, 90, 0), n=16, a2=0.004)
    cyl("Eraser", (-1.266, 0, 0), 0.088, 0.26, "e97450", 0.02, o, (0, 90, 0))
    cyl("Ferrule", (-1.149, 0, 0), 0.094, 0.21, brass, 0.006, o, (0, 90, 0))
    for i in [-1, 1]:
        ring("Flute", (-1.145 + 0.067 * i, 0, 0), 0.094, 0.005, "8a581e", o, (0, 90, 0))


def book(name, loc, ang, size, cover, img):
    o = empty(name, loc, None, (0, 0, ang))
    w, h, t = size
    rounded("Cover", (0, 0, 0.023), (w, h, 0.046), 0.052, cover, o, edge=0.014)
    rounded(
        "Pages", (0.001, 0, t / 2), (w - 0.072, h - 0.08, t - 0.074), 0.024, cream, o, edge=0.01
    )
    for i in range(3):
        rounded(
            "Leaf",
            (0.01, 0, 0.052 + i * (t - 0.12) / 2),
            (w - 0.078, h - 0.073, 0.004),
            0.022,
            pale,
            o,
        )
    box(
        "Spine", (-0.5 * w + 0.043, 0, 0.5 * t), (0.099, h - 0.005, t - 0.003), cover, 0.038, o, n=5
    )
    rounded("Jacket", (0, 0, t - 0.022), (w, h, 0.047), 0.049, cover, o, edge=0.009, pic=img)
    box("Page marker", (0.2, -h * 0.47, t * 0.54), (0.124, 0.4, 0.012), gold, 0.005, o)
    return o


book("Reader", (-2.21, 0.24, 0.052), 11, (1.82, 2.22, 0.245), "b7caa8", "sagebook.png")
book("Report", (2.22, 0.35, 0.047), -15, (1.705, 1.995, 0.255), red, "redbook.png")


def mug(loc):
    co = mat("f8bd47", 0.258, coat=0.25)
    o = empty("Hand-thrown mug", loc)
    spin(
        "Enamel",
        (0, 0, 0),
        [
            (0.001, 0.008),
            (0.425, 0.008),
            (0.476, 0.035),
            (0.507, 0.128),
            (0.52, 0.33),
            (0.52, 0.919),
            (0.513, 0.948),
            (0.49, 0.963),
            (0.466, 0.946),
            (0.457, 0.909),
            (0.451, 0.17),
            (0.4, 0.105),
            (0.001, 0.1),
        ],
        co,
        o,
        n=72,
    )
    ring("Edge", (0, 0, 0.95), 0.489, 0.018, cream, o)
    cyl("Tea", (0, 0, 0.794), 0.455, 0.22, mat("5f2b14", 0.14, coat=0.31), 0.016, o)
    ring("Crema", (0, 0, 0.904), 0.442, 0.012, "cf7f42", o)
    tube(
        "Handle",
        [
            (0.48, 0, 0.727),
            (0.767, 0, 0.719),
            (0.881, 0, 0.524),
            (0.748, 0, 0.311),
            (0.483, 0, 0.273),
        ],
        0.068,
        co,
        o,
    )
    for i in range(7):
        theta = i * 0.061 + 1.21
        orb(
            "Bubbles",
            (0.419 * sin(theta), 0.419 * cos(theta), 0.905),
            random.uniform(0.008, 0.018),
            "ce8449",
            o,
            n=12,
        )


mug((3.39, 2.18, 0.041))


def pot(loc):
    o = empty("Office plant", loc)
    cyl("Terracotta", (0, 0, 0.47), 0.508, 0.915, "b95c37", 0.045, o, n=48, a2=0.715)
    ring("Rim", (0, 0, 0.902), 0.643, 0.099, "db7046", o)
    cyl("Soil", (0, 0, 0.952), 0.603, 0.052, "492f20", 0.006, o)
    for i in range(14):
        a = 2.4 * i
        hi = random.uniform(1.47, 2.626)
        mx, my = 0.934 * cos(a), 0.76 * sin(a)
        tube(
            "Stem",
            [(mx * 0.32, my * 0.25, 0.88), (mx * 0.62, my * 0.56, hi * 0.8), (mx, my, hi)],
            0.019,
            sage,
            o,
        )
        orb(
            "Leaf",
            (mx, my, hi),
            (0.252, 0.071, 0.498),
            random.choice([sage, dark, "71954e", "aec367"]),
            o,
            (0, 36 - 11 * (i % 4), math.degrees(a)),
            k=1,
            n=19,
        )


pot((3.83, 4.567, 0.008))
# Birch shelf and a stack of book spines outside focal plane.
for i, col in enumerate(
    ["e06435", "f4ba46", "f5e4c8", "166252", "84a689", "eb954c", "f5e3c1", "95623a"]
):
    h = random.uniform(2.06, 3.35)
    x = -7.856 + i * 0.43
    box("Reference", (x, 5.37, h / 2), (0.412, 1.12, h), col, 0.049)
    for b1 in [0.16, 0.28, h - 0.27]:
        box("Foil", (x, 4.801, b1), (0.346, 0.014, 0.025), brass, 0.006)
# Light falling across a window and the board. Shadow casters are out of shot.
for j in range(4):
    slit = box("Window mullion", (-7.88, -2 + 2.64 * j, 5.25), (0.33, 0.37, 10), "422d1c", 0.015)
    slit.visible_camera = False
for j in range(3):
    slit = box("Window sash", (-7.86, 1, 4.28 + j * 2.55), (0.32, 18, 0.379), "422d1c", 0.015)
    slit.visible_camera = False


# A little brass timepiece.
def clockat(loc):
    o = empty("Desk clock", loc, None, (0, 0, -8))
    cyl("Frame", (0, 0, 0.846), 0.784, 0.35, dark, 0.092, o, (90, 0, 0), n=72)
    cyl("Inset", (0, -0.188, 0.846), 0.696, 0.026, cream, 0.012, o, (90, 0, 0), n=72)
    ring("Trim", (0, -0.204, 0.846), 0.687, 0.026, brass, o, (90, 0, 0))
    for i in range(12):
        a = i * tau / 12
        box(
            "Index",
            (0.575 * sin(a), -0.212, 0.846 + 0.575 * cos(a)),
            (0.039, 0.018, 0.144 if i % 3 == 0 else 0.073),
            dark,
            0.006,
            o,
            (0, i * 30, 0),
        )
    for a, l in [(-0.7, 0.375), (0.85, 0.498)]:
        rod(
            "Hand",
            (0, -0.242, 0.846),
            (sin(a) * l, -0.242, 0.846 + cos(a) * l),
            0.031,
            dark,
            o,
            0.01,
        )
    cyl("Pin", (0, -0.285, 0.846), 0.066, 0.054, red, 0.023, o, (90, 0, 0))
    for s in (-1, 1):
        orb("Foot", (s * 0.41, 0, 0.12), (0.113, 0.123, 0.121), brass, o)


clockat((2.149, 4.105, 0.012))
# Hero's mark.
cyl("Base shade", (0, 0, 0.071), 0.994, 0.068, "a37845", 0.023, n=96)
cyl("Beech disc", (0, 0, 0.138), 1.015, 0.115, pale, 0.036, n=96)
cyl("Ivory top", (0, 0, 0.196), 0.972, 0.023, cream, 0.01, n=96)
ring("Gold leaf", (0, 0, 0.209), 0.913, 0.012, brass, n=84)
rounded(
    "Day pass",
    (0.095, -1.625, 0.065),
    (3.16, 1.054, 0.047),
    0.055,
    cream,
    ang=(0, 0, 4),
    edge=0.009,
    pic="deskpass.png",
)
clip((-1.129, -1.365, 0.104), 27, brass, 0.84)
clip((1.975, -1.316, 0.059), -55, "eba33a", 1.06)
clip((2.274, -1.456, 0.056), -18, "eae2ba", 0.92)
pencil((-3.698, -2.576, 0.268), -32, red, 1.081)
pencil((2.62, -1.986, 0.132), 33, gold, 0.931)
pencil((2.76, -2.189, 0.135), 35, sage, 0.982)
rounded(
    "Name plate",
    (-2.57, 2.86, 0.678),
    (1.78, 0.997, 0.052),
    0.056,
    pale,
    ang=(68, 0, 7),
    edge=0.015,
    pic="deskname.png",
)
box("Stand", (-2.6, 2.68, 0.122), (1.62, 0.489, 0.24), pale, 0.043, ang=(0, 0, 7))
# Mechanical keyboard at the bottom edge.
kb = empty("Keyboard", (0.14, -3.394, 0.022), None, (0, 0, -6))
rounded("Case", (0, 0, 0.129), (5.39, 1.644, 0.251), 0.172, "1c4339", kb, edge=0.068)
for i in range(11):
    for j in range(3):
        rounded(
            "Key",
            ((i - 5) * 0.464, (j - 1) * 0.463, 0.321),
            (0.418, 0.419, 0.18),
            0.059,
            red if i == 0 and j == 2 else cream if i < 10 else gold,
            kb,
            edge=0.054,
            n=4,
        )
# Rabbit animation.
hero = rabbit(at=(0, 0, 0.211), angle=4, scale=0.973)
breathe(hero, 110, 38)
blinks(hero, [12, 66])
for f, an in [
    (-3, (2, -6, -29)),
    (7, (2, -6, -29)),
    (16, (-5, 7, 6)),
    (21, (-1, 4, 2)),
    (34, (-4, 2, -2)),
    (49, (-8, -9, -12)),
    (66, (-1, -1, 2)),
    (81, (-6, 4, 6)),
    (101, (-4, 5, 3)),
]:
    pose(hero["head"], f, ang=an)
for j, ear in enumerate(hero["ears"]):
    s = j * 2 - 1
    for f, v, q in [
        (1, 17, -4),
        (10, 25, 2),
        (18, 4, -9),
        (25, 21, 0),
        (34, 12, -2),
        (53, 18, 2),
        (65, 14, -3),
        (70, 8, 1),
        (77, 23, 4),
        (88, 15, 1),
        (105, 15, -3),
    ]:
        pose(ear, f + j * 2, ang=(q + s * 3, v * s + s * j * 3, 5 * s))
wave(hero, 30, 61)
light("Large silk", (-4.4, -5.16, 7.5), (0, 0, 1.4), 313, 5.6, "fff5e8")
light("Cool card", (3, -3.5, 5.4), (0, 0, 1.45), 168, 4.3, "cbe7ff")
light("Amber rim", (2.95, 3.95, 5.95), (0, 0, 1.77), 745, 3.05, "ffd997")
sun((-9, -1.6, 6.8), 4.7, "ffedcf", 3.5)
scene.view_settings.exposure = -0.12
ca = cam()
# A pull from the painted eyes to the whole desk.
for f, po, aim, lens, fo, stop, roll in [
    (-3, (-1.89, -3.023, 2.516), (-0.045, -0.112, 1.726), 56, (-0.245, -0.49, 1.87), 1.24, 4.8),
    (9, (-1.56, -3.387, 2.546), (-0.035, -0.11, 1.718), 54, (-0.24, -0.48, 1.87), 1.29, 3.1),
    (23, (-0.926, -6.506, 3.743), (-0.495, -0.12, 1.917), 48, (0.025, -0.51, 1.824), 0.73, 1.0),
    (45, (-0.385, -8.22, 4.251), (-0.712, -0.028, 1.688), 45, (0.01, -0.4, 1.819), 0.67, 0),
    (76, (0.228, -8.938, 4.975), (-0.57, -0.035, 1.556), 44, (0.02, -0.289, 1.73), 0.88, -0.6),
    (98, (0.92, -9.017, 6.12), (-0.052, -0.14, 1.267), 42, (0.12, -0.143, 1.44), 1.72, -1.95),
]:
    shot(ca, f, po, aim, lens, fo, stop, roll)
finish("desk", 96)
