import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from railway import *
from bunny import rabbit, blinks, breathe, wave

world("c9edff", 0.635)
random.seed(215)
leaf = [mat(c, 0.52) for c in ["2d7158", "509653", "8db755", "d2c457", "19604c", "e9a342"]]


def tree(x, y, z, sz, choice=2):
    o = empty("Tree", (x, y, z))
    o.scale = xyz(sz)
    cyl("Trunk", (0, 0, 0.65), 0.109, 1.3, "895230", 0.024, o, n=14, a2=0.07)
    for s in (-1, 1):
        rod("Branch", (0, 0, 0.57), (s * 0.308, 0, 1.228), 0.052, "8e4e2f", o, n=10, r2=0.028)
    if choice % 3 == 0:
        for j in range(3):
            cyl(
                "Spruce",
                (0, 0, 1.226 + j * 0.36),
                0.691 - j * 0.106,
                1.099 - 0.112 * j,
                leaf[choice],
                0.091,
                o,
                n=22,
                a2=0.018,
            )
    else:
        orb("Crown", (-0.014, 0.02, 1.58), (0.63, 0.61, 0.926), leaf[choice], o, k=0.79, n=24)
        orb("Crown", (-0.339, -0.089, 1.382), (0.503, 0.458, 0.58), leaf[choice], o, k=0.9, n=20)
        orb("Crown", (0.381, -0.1, 1.398), (0.417, 0.428, 0.554), leaf[choice], o, n=20)
    return o


def bush(x, y, z, sz):
    for j in range(4):
        orb(
            "Hedge",
            (
                x + random.uniform(-0.4, 0.4) * sz,
                y + random.uniform(-0.36, 0.33) * sz,
                z + sz * 0.244 + random.random() * 0.264 * sz,
            ),
            (0.418 * sz, 0.328 * sz, 0.474 * sz),
            random.choice(leaf[:3]),
            n=18,
        )


def clock(x, y, z, r):
    o = empty("Clock", (x, y, z))
    o.scale = xyz(r)
    cyl("Housing", (0, 0, 0), 1, 0.344, forest, 0.103, o, (90, 0, 0), n=48)
    cyl("Face", (0, -0.169, 0), 0.893, 0.069, milk, 0.031, o, (90, 0, 0), n=48)
    ring("Ring", (0, -0.217, 0), 0.889, 0.042, honey, o, (90, 0, 0))
    for i in range(12):
        a = i * tau / 12
        box(
            "Minute",
            (0.731 * sin(a), -0.221, 0.731 * cos(a)),
            (0.059, 0.023, 0.21 if i % 3 == 0 else 0.102),
            black,
            0.007,
            o,
            (0, i * 30, 0),
        )
    rod("H", (0, -0.241, 0), (0.441, -0.241, 0.238), 0.059, forest, o, 0.023)
    rod("M", (0, -0.253, 0), (-0.383, -0.253, 0.602), 0.037, black, o, 0.01)
    cyl("Pin", (0, -0.29, 0), 0.083, 0.078, rust, 0.024, o, (90, 0, 0), n=18)


def booth(x, y, z):
    o = empty("Ticket booth", (x, y, z))
    box("Office", (0, 0, 1.389), (3.517, 2.736, 2.778), "f4c879", 0.105, o, n=4)
    box("Skirting", (0, 0, 0.241), (3.592, 2.808, 0.496), clay, 0.053, o)
    for i in [-1, 1]:
        rounded(
            "Window case",
            (i * 0.765, -1.385, 1.431),
            (1.32, 1.29, 0.106),
            0.184,
            ice,
            o,
            (90, 0, 0),
            0.029,
            n=6,
        )
        rounded(
            "Glass",
            (i * 0.765, -1.485, 1.446),
            (1.177, 1.111, 0.098),
            0.132,
            pane,
            o,
            (90, 0, 0),
            0.024,
            n=7,
        )
        box("Bar", (i * 0.765, -1.543, 1.443), (0.057, 0.052, 1.122), ice, 0.011, o)
        box("Band", (i * 0.765, -1.541, 1.543), (1.11, 0.065, 0.064), ice, 0.011, o)
        box("Counter", (i * 0.765, -1.558, 0.811), (1.53, 0.363, 0.105), forest, 0.031, o)
    box("Eaves", (0, 0.015, 2.719), (3.974, 3.282, 0.258), forest, 0.116, o, n=5)
    box("Rooftop", (0, 0, 2.966), (3.664, 3.088, 0.35), aqua, 0.149, o, n=5)
    for j in range(13):
        c = rust if j % 2 == 0 else milk
        box(
            "Awning",
            (-1.689 + j * 0.2815, -1.782, 2.377),
            (0.284, 0.99, 0.098),
            c,
            0.022,
            o,
            (21, 0, 0),
        )
        rounded(
            "Flounce",
            (-1.689 + j * 0.2815, -2.228, 2.141),
            (0.282, 0.284, 0.069),
            0.103,
            c,
            o,
            (90, 0, 0),
            0.015,
            n=4,
        )
    clock(x - 0.22, y - 1.378, z + 3.284, 0.535)
    for i in range(3):
        cyl(
            "Flower pot",
            (x + 0.184 + 0.344 * i, y - 1.773, z + 0.999),
            0.094,
            0.285,
            rust,
            0.018,
            n=14,
            a2=0.148,
        )
        for j in range(3):
            orb(
                "Little leaves",
                (x + 0.19 + 0.344 * i + j * 0.035, y - 1.77, z + 1.178),
                (0.054, 0.066, 0.175),
                leaf[j],
                ang=(0, -32 + j * 35, 0),
                n=14,
            )


def bench(x, y):
    o = empty("Seat", (x, y, 0.741))
    for s in [-1, 1]:
        for j in [-1, 1]:
            box("Cast leg", (s * 0.864, j * 0.197, 0.239), (0.119, 0.083, 0.503), forest, 0.025, o)
        box(
            "Slat support",
            (s * 0.864, 0.257, 0.773),
            (0.087, 0.109, 0.626),
            forest,
            0.014,
            o,
            (-8, 0, 0),
        )
    for j in [-1, 0, 1]:
        box("Seat slat", (0, 0.185 * j, 0.524), (2.129, 0.151, 0.072), "bd622f", 0.019, o)
        box(
            "Back slat",
            (0, 0.251 + j * 0.027, 0.873 + j * 0.181),
            (2.135, 0.074, 0.151),
            "e28145",
            0.019,
            o,
            (-8, 0, 0),
        )


def suitcase(x, y, z):
    e = empty("Overnight bag", (x, y, z), ang=(0, 0, -13))
    rounded("Valise", (0, 0, 0.297), (0.795, 0.604, 0.325), 0.111, clay, e, (90, 0, 0), 0.061)
    for s in [-1, 1]:
        rounded("Strap", (0.238 * s, 0, 0.295), (0.063, 0.361, 0.636), 0.029, forest, e, edge=0.024)
        box("Buckle", (0.238 * s, -0.185, 0.334), (0.102, 0.037, 0.113), honey, 0.017, e)
    tube(
        "Handle",
        [(-0.142, 0, 0.592), (-0.117, 0, 0.717), (0.114, 0, 0.717), (0.146, 0, 0.592)],
        0.027,
        "63331d",
        e,
    )
    sign("meet.png", (0, -0.167, 0.252), (0.296, 0.087, 0.013), 0.018, forest, e)


def balloons():
    for j, (x, y, r0) in enumerate(
        [(-0.66, 3.52, 0.212), (-0.24, 3.726, 0.255), (-0.223, 3.256, 0.162)]
    ):
        o = empty("Helium", (-0.59, 3.2, 1.05))
        top = (x + 0.452, 0.36 + j * 0.134, y - 1.05)
        tube("String", [(0, 0, 0), (x + 0.275, 0.12, 1.2), top], 0.008, "d1985c", o)
        orb("Balloon", top, (r0, r0, r0 * 1.164), [rust, honey, aqua][j], o, n=28)
        for f in range(-4, 149, 4):
            pose(o, f, ang=(1.2 * sin(f * 0.069 + j), -2.4 + 4 * sin(f * 0.087 + 0.6 * j), 0))


def skyline():
    # Paper sky, cotton clouds and three depth layers of cut-paper hills.
    box("Sky", (0, 21, 6), (104, 0.5, 45), mat("77c9d0", 0.71, emit=0.377))
    cyl(
        "Amber sun",
        (-3.74, 17.2, 5.13),
        2.455,
        0.163,
        mat("ffad33", emit=0.48),
        0.048,
        ang=(90, 0, 0),
        n=84,
    )
    for x, z, sz in [
        (-11, 5.8, 1.24),
        (-6.19, 6.892, 0.91),
        (2.169, 6.146, 1.29),
        (5.678, 7.24, 0.833),
        (9.378, 4.198, 1.201),
    ]:
        o = empty("Cloud", (x, 15.7, z))
        o.scale = xyz(sz)
        for dx, dz, a, h in [
            (-0.738, 0, 0.548, 0.278),
            (0.053, 0.189, 0.76, 0.471),
            (0.77, -0.02, 0.68, 0.24),
            (0.139, -0.179, 1.192, 0.194),
        ]:
            orb("Cotton", (dx, 0, dz), (a, 0.28, h), milk, o, k=0.83, n=22)
        pose(o, 0, loc=(x, 15.7, z))
        pose(o, 150, loc=(x + 0.64, 15.7, z))
        linear(o)
    for j in range(3):
        for i in range(-5, 6):
            x = 4.38 * i + random.uniform(-1, 1)
            orb(
                "Ridge",
                (x, 14.63 - 1.66 * j, -1.04),
                (random.uniform(3.44, 5.19), 1.916, random.uniform(4.8, 6.5) - j * 0.958),
                ["78abac", "65958b", "7b9d6e"][j],
                k=0.87,
                n=22,
            )
    for i in range(-8, 10):
        x = 1.545 * i
        h = random.uniform(1.789, 3.67)
        y = random.uniform(8.663, 10.86)
        box(
            "City",
            (x, y, h * 0.5),
            (1.339, 1.538, h),
            random.choice(["d7c687", "f8c779", "f3e6c6", "d68b5e", "a3c5a7"]),
            0.083,
            n=3,
        )
        box(
            "Coping",
            (x, y, h + 0.081),
            (1.44, 1.621, 0.183),
            random.choice([aqua, clay, forest]),
            0.055,
            n=3,
        )
        for row in range(2):
            for col in range(3):
                box(
                    "Window",
                    (x + (col - 1) * 0.369, y - 0.781, h - 0.415 - 0.69 * row),
                    (0.225, 0.036, 0.414),
                    pane,
                    0.013,
                    n=1,
                )


def station():
    box("Ground", (0, 5, -0.235), (80, 40, 0.267), "8aa659")
    # Board platform, safety stripe and tactile studs
    box("Platform", (0, 3.617, 0.301), (34, 4.486, 0.753), "a99c80", 0.063)
    box("Apron", (0, 3.617, 0.682), (34.156, 4.592, 0.123), "f2d59f", 0.049)
    box("Line", (0, 1.682, 0.748), (34, 0.224, 0.019), honey, 0.008)
    for i in range(-21, 22):
        x = 0.648 * i
        box("Seam", (x, 3.718, 0.745), (0.009, 4.223, 0.004), "bc9e6e")
        box("Stripe", (x, 1.311, 0.648), (0.322, 0.028, 0.117), ice if i % 2 else rust, 0.014)
        for k in range(3):
            cyl("Dot", (x + k * 0.239, 1.683, 0.767), 0.036, 0.016, ice, n=10)
    # Map board
    sign("station.png", (-1.416, 3.158, 2.394), (3.83, 1.554, 0.117), 0.087, forest)
    rounded(
        "Backing",
        (-1.416, 3.263, 2.394),
        (3.961, 1.682, 0.174),
        0.149,
        forest,
        ang=(90, 0, 0),
        edge=0.033,
    )
    for x in [-2.842, 0.012]:
        cyl("Upright", (x, 3.268, 1.918), 0.062, 2.447, forest, 0.014, n=20)
        cyl("Foot", (x, 3.268, 0.895), 0.116, 0.35, steel, 0.021, n=20)
        orb("Finial", (x, 3.268, 3.254), 0.095, honey, n=20)
    sign("schedule.png", (-5.082, 4.576, 1.99), (1.773, 1.28, 0.112), 0.053, forest)
    bench(-4.782, 2.566)
    booth(4.455, 4.354, 0.746)
    suitcase(2.091, 2.368, 0.746)
    for i in range(-8, 9):
        x = i * 1.08
        cyl("Rail post", (x, 5.628, 1.125), 0.049, 0.811, ice, n=12)
    for z in [1.089, 1.46]:
        rod("Rail", (-13, 5.628, z), (14, 5.628, z), 0.038, ice)
    for x, y, z, sz, id0 in [
        (-7, 4, 0.736, 1.448, 2),
        (-4.115, 5.147, 0.736, 1.39, 0),
        (-1.58, 6.656, 0.05, 1.296, 1),
        (2.189, 5.557, 0.737, 1.43, 2),
        (6.951, 4.04, 0.729, 1.718, 3),
        (8.24, 3.956, 0.734, 1.756, 1),
        (-7.875, 6.217, 0.29, 1.219, 5),
    ]:
        tree(x, y, z, sz, id0)
    for i in range(-10, 12):
        bush(i * 1.091, 5.92, 0.416, 1.31)
    for x in [-3.827, -0.012, 2.18, 6.427]:
        bush(x, 4.675, 0.744, 0.872)
    # Lamp and hanging lantern.
    for x in [-3.884, 2.551, 6.499]:
        y = 3.146
        cyl("Lamp pole", (x, y, 2.044), 0.046, 2.708, forest, 0.01, n=20)
        cyl("Lamp shoe", (x, y, 1.022), 0.089, 0.565, steel, 0.019, n=16)
        ring("Lamp trim", (x, y, 3.308), 0.109, 0.042, ochre, n=18)
        orb("Opal globe", (x, y, 3.571), (0.201, 0.201, 0.254), bulb, n=24)
        cyl("Cap", (x, y, 3.807), 0.166, 0.112, forest, 0.039, n=24, a2=0.089)
    h = empty("Festival bunting", (0, 5.131, 0))
    pts = [(x, 0, 3.719 + 0.035 * (x + 0.082) ** 2) for x in [(i - 11) * 0.516 for i in range(23)]]
    tube("Cord", pts, 0.011, "714128", h)
    for i, (x, y, z) in enumerate(pts[1:-1]):
        o = mesh(
            "Flag",
            [(-0.192, 0, 0), (0, 0, -0.298), (0.192, 0, 0)],
            [(0, 1, 2)],
            (x, 0, z),
            [honey, rust, aqua, milk][i % 4],
            h,
        )
        for f in range(0, 151, 6):
            pose(o, f, ang=(-16 + 14 * sin(f * 0.177 - i * 0.43), -2.64 * x, 4))
    hero = rabbit("Passenger", (1.119, 2.313, 0.755), angle=-4, scale=0.724)
    breathe(hero, 150, 35)
    blinks(hero, [88, 128])
    wave(hero, 97, 132)
    for f, q in [
        (0, (-6, 2, -41)),
        (67, (-6, 2, -36)),
        (82, (-3, 3, -11)),
        (98, (-2, -6, 13)),
        (115, (-6, 5, 1)),
        (137, (-2, 1, -4)),
        (151, (-3, -2, 1)),
    ]:
        pose(hero["head"], f, ang=q)
    for j, ear in enumerate(hero["ears"]):
        for f in range(-1, 153, 3):
            a = 16 + 5 * sin(f * 0.24 + j * 1.49)
            pose(ear, f, ang=(3.39 * cos(f * 0.17 + j), a * (j * 2 - 1), 6 * j))
    for f in range(85, 112):
        t = (f - 90) / 14
        z = 0.75 + 1.55 * t * (1 - t) if 0 < t < 1 else 0.75
        sz = 0.734 - 0.069 * exp(-(((f - 89) / 1.9) ** 2)) - 0.064 * exp(-(((f - 105) / 2.11) ** 2))
        pose(
            hero["root"], f, loc=(1.119, 2.34 - 0.148 * max(0, min(1, t)), z), sc=(0.724, 0.724, sz)
        )


skyline()
tracks()
station()
train = tram()
# A low, warm key keeps bright enamel separated from the softer sky.
light("Soft sky", (-5, -4.95, 8.84), (0, 2, 1.64), 827, 6.64, "fff5dd")
light("Softbox", (5.2, -4.09, 6.51), (0, 3, 2.068), 447, 5.79, "fff9ef")
sun((-6, -4.6, 9.49), 3.484, "ffe3ae", 5.54)
scene.view_settings.exposure = -0.12
ca = cam()
for f in [-1, 8, 16, 24, 32, 40, 48.30]:
    tx = -6.237 + 0.246 * f
    u = f / 48
    shot(
        ca,
        f,
        (tx + 6.19 - u * 4.40, -3.65 - 3.344 * u, 1.392 + 1.326 * u + 0.19 * sin(pi * u)),
        (tx - 0.553 - 1.245 * u, 0.025, 1.521 + 0.112 * u),
        53.2 - u * 9.515,
        (tx - 0.154, -0.63, 1.54),
        1.28,
        roll=-3.4 + u * 5.09,
    )
for ob in [ca, ca.data, ca.data.dof]:
    if hasattr(ob, "animation_data"):
        hold(ob, 48.3)
for f, loc, aim, lens, focus, stop, roll in [
    (
        48.72,
        (-1.348, -7.178, 2.015),
        (-0.188, 2.875, 1.775),
        47,
        (-0.3, -0.842, 1.594),
        1.95,
        0.356,
    ),
    (64, (-1.118, -7.229, 2.427), (-0.125, 2.918, 1.863), 47.252, (0, -0.744, 1.709), 1.875, 0.134),
    (85, (-0.51, -7.213, 3.15), (-0.023, 2.956, 2.024), 48.28, (0, 2.321, 1.932), 1.728, -0.132),
    (
        114,
        (0.375, -6.921, 3.218),
        (-0.28, 2.915, 2.122),
        48.452,
        (0.487, 2.384, 1.875),
        1.828,
        -0.484,
    ),
    (
        147,
        (0.973, -6.324, 2.923),
        (-0.312, 2.822, 1.925),
        48.137,
        (0.942, 2.184, 1.981),
        1.915,
        0.08,
    ),
]:
    shot(ca, f, loc, aim, lens, focus, stop, roll)
finish("station", 144)
