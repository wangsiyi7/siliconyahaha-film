"""Three tangible parts of the workshop. Each object has a separate, animated rig."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stage import *

world("f7f2ef", 0.477)
r.resolution_x = 1360
r.resolution_y = 1360
r.image_settings.color_mode = "RGBA"
r.film_transparent = True
r.motion_blur_shutter = 0.313
c.max_bounces = 3
c.diffuse_bounces = 2
c.glossy_bounces = 2
mint = mat("73a591", 0.354, coat=0.14)
jade = mat("105245", 0.33, coat=0.11)
pine = mat("13352e", 0.415)
cream = mat("fff0d3", 0.462)
paper = mat("fff2d5", 0.568)
chalk = mat("fffaf0", 0.481)
orange = mat("dd401c", 0.342, coat=0.234)
sand = mat("eeb640", 0.409)
rose = mat("ca421e", 0.4)
brass = mat("d68b32", 0.282, 0.806)
alu = mat("d1d3d3", 0.297, 0.82)
bright = mat("f4f5f2", 0.184, 0.89)
dark = mat("24403d", 0.372, 0.28)
black = mat("132520", 0.338)
light("Key", (-4.681, -5.576, 7.598), (0, 0, 0.2), 811, 5.416, "fff1df")
light("Cool", (5.255, -3.11, 3.624), (0, 0, 0.087), 458, 4.937, "ecf9ff", "RECTANGLE", 4.2)
light("Strip", (-4.739, 1.19, 1.222), (0, 0, 0.266), 312, 1.014, "ffecd9", "RECTANGLE", 5.452)
light("Rim", (1.586, 3.566, 6.315), (0, 0, 0.038), 873, 3.543, "fff2d9")
light("Bounce", (0, -3.266, -4.926), (0, 0, 0.066), 175, 4.366, "fff1d4")
scene.view_settings.exposure = -0.168
ca = cam()
ca.data.dof.use_dof = False


def switch():
    o = empty("Mechanical switch")
    foot = empty("Socket", (0, 0, -0.905), o)
    rounded("Bottom plate", (0, 0, -0.163), (2.741, 2.741, 0.291), 0.342, pine, foot, edge=0.119)
    rounded("Housing", (0, 0, 0.002), (2.613, 2.613, 0.382), 0.334, mint, foot, edge=0.116)
    rounded("Plinth", (0, 0, 0.233), (2.534, 2.534, 0.369), 0.261, cream, foot, edge=0.129)
    rounded("Inset", (0, 0, 0.404), (2.235, 2.235, 0.154), 0.227, jade, foot, edge=0.061)
    rounded("Well", (0, 0, 0.476), (1.587, 1.578, 0.06), 0.328, black, foot, edge=0.021)
    for i in (-1, 1):
        box("Contact", (i * 0.62, 0, -0.412), (0.142, 0.232, 0.427), brass, 0.041, foot)
        cyl("Stud", (i * 0.797, 0.88, 0.511), 0.046, 0.074, brass, 0.011, foot, n=18)
        for j in (-1, 1):
            cyl("Fastener", (i * 1.052, j * 1.049, 0.411), 0.098, 0.08, brass, 0.025, foot, n=32)
            box(
                "Slot",
                (i * 1.052, j * 1.049, 0.453),
                (0.122, 0.023, 0.015),
                dark,
                0.006,
                foot,
                (0, 0, 38),
            )
        for j in range(4):
            rd = box(
                "Grille",
                (i * 1.27, (j - 1.5) * 0.279, 0.02),
                (0.049, 0.137, 0.095),
                jade,
                0.016,
                foot,
            )
        rounded("Grip", (i * 0.979, 0, 0.583), (0.248, 1.014, 0.311), 0.081, mint, foot, edge=0.048)
    cyl("Recess", (0, 0, 0.534), 0.573, 0.126, brass, 0.028, foot)
    cyl("Piston", (0, 0, 0.785), 0.211, 0.578, orange, 0.048, foot)
    spring = empty("Spring root", (0, 0, 0.589), foot)
    tube(
        "Coiled wire",
        [(0.486 * cos(i * pi / 16), 0.486 * sin(i * pi / 16), i / 224) for i in range(225)],
        0.057,
        bright,
        spring,
        False,
        False,
        res=3,
    )
    ring("Steel collar", (0, 0, 0.593), 0.485, 0.051, alu, foot)
    cap = empty("Keycap", par=o)
    rounded("Underside", (0, 0, -0.141), (2.331, 2.331, 0.174), 0.283, rose, cap, edge=0.063)
    cyl("Sleeve", (0, 0, -0.328), 0.374, 0.281, jade, 0.049, cap)
    cyl("Steel cap", (0, 0, -0.459), 0.581, 0.105, brass, 0.041, cap)
    ring("Lip", (0, 0, -0.476), 0.495, 0.041, bright, cap)
    # Softly tapered keycap profile, UVs are only used on its printed top face.
    profile = [
        (1.373, -0.119),
        (1.399, -0.084),
        (1.402, -0.045),
        (1.378, 0.045),
        (1.159, 0.484),
        (1.118, 0.546),
        (1.056, 0.572),
    ]
    pts = []
    for a, z in profile:
        h = a - 0.266
        for j, (x, y) in enumerate([(h, h), (-h, h), (-h, -h), (h, -h)]):
            for i in range(12):
                u = (j + i / 11) * pi / 2
                pts.append((x + 0.266 * cos(u), y + 0.266 * sin(u), z))
    f = [
        (j * 48 + i, j * 48 + (i + 1) % 48, (j + 1) * 48 + (i + 1) % 48, (j + 1) * 48 + i)
        for j in range(len(profile) - 1)
        for i in range(48)
    ]
    f += [tuple(reversed(range(48))), tuple(range(len(pts) - 48, len(pts)))]
    keycap = mesh(
        "Double shot",
        pts,
        f,
        (0, 0, 0),
        orange,
        cap,
        smooth=True,
        uv=[(0.5 + x / 2.112, 0.5 + y / 2.112) for x, y, z in pts],
    )
    keycap.data.materials.append(tex("key.png", 0.39))
    keycap.data.polygons[-1].use_smooth = False
    keycap.data.polygons[-1].material_index = 1
    for f, z, s in [
        (-4, 1.571, 0.725),
        (11, 1.307, 1.072),
        (22, 1.346, 1),
        (34, 1.404, 0.998),
        (42, 0.513, 1.008),
        (49, 0.935, 1),
        (55, 0.852, 1),
        (63, 0.877, 1),
        (68, 0.433, 0.996),
        (74, 0.955, 1.036),
        (81, 0.869, 1),
        (88, 0.881, 1),
        (99, 0.904, 1),
    ]:
        pose(cap, f, (0, 0, z))
        pose(spring, f, sc=(1, 1, z - 0.17))
        pose(o, f, sc=s)
    for f, ax, ay, az, z in [
        (-3, 19, 22, -86, -0.19),
        (19, 0, -5, -16, -0.086),
        (33, 0, -4, -11, -0.11),
        (51, 1, 2, 3, 0.051),
        (71, 6, 5, 17, 0.19),
        (87, -1, 7, 25, 0.161),
        (99, -12, 8, 59, -0.243),
    ]:
        pose(o, f, (0, 0, z), (ax, ay, az))
    for f, pt, angle, lens in [
        (-4, (-0.7, -10.49, 4.851), 0.166, 66),
        (20, (0.06, -10.638, 6.103), 0.091, 74),
        (52, (0.409, -9.787, 8.2), 0.108, 77),
        (74, (0.778, -9.069, 8.996), 0.083, 76),
        (98, (0.968, -5.732, 10.846), 0.174, 75),
    ]:
        shot(ca, f, pt, (0, 0, angle), lens)
    finish("switch", 96)


def soda():
    o = empty("Citrus soda")
    can = empty("Can", par=o)
    spin(
        "Aluminium",
        (0, 0, 0),
        [
            (0.001, -1.49),
            (0.61, -1.49),
            (0.698, -1.613),
            (0.772, -1.628),
            (0.816, -1.593),
            (0.863, -1.522),
            (0.964, -1.43),
            (0.999, -1.34),
            (1, -1.295),
            (1, 1.28),
            (0.991, 1.325),
            (0.957, 1.387),
            (0.829, 1.496),
            (0.807, 1.577),
            (0.818, 1.616),
            (0.793, 1.638),
            (0.721, 1.612),
            (0.684, 1.578),
            (0.667, 1.543),
            (0.001, 1.543),
        ],
        alu,
        can,
        n=112,
    )

    def wrap(s, t):
        return (1.002 * sin((s - 0.5) * tau), -1.002 * cos((s - 0.5) * tau), -1.344 + 2.692 * t)

    grid("Wrap", wrap, 160, 1, (0, 0, 0), tex("soda.png", 0.331), can, uv=True)
    for i in (-1, 1):
        ring("Lip", (0, 0, 1.593 * i), 0.796, 0.038, bright, can, n=80)
        ring("Foil line", (0, 0, 1.394 * i), 0.955, 0.022, orange, can, n=88)
        ring("Groove", (0, 0, 1.55 * i), 0.703, 0.012, metalGray, can, n=80)
    cyl("Top", (0, 0, 1.555), 0.684, 0.026, alu, 0.011, can, n=96)
    ring("Indent", (0, 0, 1.566), 0.62, 0.009, bright, can, n=64)
    oval = ring("Opening", (0, -0.333, 1.574), 0.223, 0.014, metalGray, can, n=52)
    oval.scale.y = 0.778
    rounded("Pull tab", (0, 0.107, 1.61), (0.336, 0.631, 0.034), 0.161, bright, can, edge=0.012)
    oval = cyl("Hole", (0, 0.192, 1.63), 0.104, 0.011, metalGray, 0.005, can, n=40)
    oval.scale.y = 1.218
    cyl("Stud", (0, -0.052, 1.649), 0.057, 0.043, alu, 0.015, can, n=30)
    # Tiny beads of condensation catch the moving strip light.
    dew = mat("f8f3d8", 0.124, 0.511, coat=0.382)
    for j in range(115):
        a = random.uniform(-pi, pi)
        z = random.uniform(-1.308, 1.309)
        sz = random.uniform(0.007, 0.025)
        if (abs(a) < 0.94 and -0.832 < z < 0.688) or abs(abs(a) - pi * 0.5) < 0.559:
            continue
        orb(
            "Dew",
            (1.002 * sin(a), -1.002 * cos(a), z),
            (sz, sz, sz * random.uniform(1, 1.6)),
            dew,
            can,
            n=10,
        )
    for f, z, rx, ry, rz, sc in [
        (-2, -0.32, -51, 31, 233, 0.718),
        (11, 0.16, 9, 13, 95, 1.042),
        (26, 0.083, 4, 5, 83, 1.009),
        (43, 0, 1, -3, 2, 1.048),
        (54, 0.011, -1, 0, 0, 1.083),
        (64, 0.007, -3, 0, -2, 1.074),
        (76, -0.06, 1, -11, -82, 1.039),
        (84, 0.061, 2, -14, -93, 1.053),
        (93, 0.081, 7, -9, -91, 1.08),
        (100, 0.141, 11, -7, -88, 1.148),
    ]:
        pose(o, f, (0, 0, z), (rx, ry, 0), sc)
        pose(can, f, ang=(0, 0, rz))
    light("Can streak", (2.622, -3.743, 1.426), (0, 0, 0), 123, 0.492, "fff8dc", "RECTANGLE", 5.256)
    for f, pos, k in [
        (1, (0, -9.963, 3.288), 71),
        (37, (-0.4, -10.445, 0.973), 79),
        (55, (0, -10.66, 0.059), 83),
        (97, (0.186, -10.62, 1.246), 81),
    ]:
        shot(ca, f, pos, (0, 0, 0), k)
    finish("soda", 96)


metalGray = mat("59625c", 0.304, 0.72)


def books():
    def volume(j):
        par = empty("Monograph")
        w, h, t = 2.364, 3.194, 0.351
        cover = jade if j == 0 else rose
        for s in (-1, 1):
            rounded(
                "Hardcover",
                (0, 0, s * t / 2),
                (w, h, 0.056),
                0.047,
                cover,
                par,
                edge=0.013,
                pic=("book%d.png" % j) if s == 1 else None,
            )
        rounded(
            "Edges",
            (-0.004, 0, 0),
            (w - 0.094, h - 0.096, t - 0.044),
            0.036,
            paper,
            par,
            edge=0.012,
        )
        for i in range(10):
            box(
                "Page edges",
                (-0.012, -h * 0.5 + 0.046, -0.127 + i * 0.028),
                (w - 0.113, 0.007, 0.004),
                "e3cda7",
                0.002,
                par,
            )
            box(
                "Page edges",
                (w * 0.5 - 0.049, -0.003, -0.127 + i * 0.028),
                (0.007, h - 0.094, 0.004),
                "e3cda7",
                0.002,
                par,
            )
        box("Linen spine", (-w / 2 + 0.029, 0, 0), (0.135, h, 0.404), cover, 0.051, par, n=5)
        for i in [-1, 1]:
            for y in [-1.283, -1.199, 1.199, 1.283]:
                box("Foil", (-w / 2 - 0.039, y, 0.001), (0.012, 0.023, 0.267), brass, 0.002, par)
        for k in range(3):
            box(
                "Tag",
                (w / 2 + 0.012, (k - 1) * 0.366, -0.041 + k * 0.02),
                (0.274, 0.307, 0.021),
                [mint, sand, cream][k],
                0.009,
                par,
            )
        box("Bookmark", (0.479, -1.483, 0.049), (0.181, 0.689, 0.021), sand, 0.007, par, (0, 0, 5))
        return par

    o1, o2 = volume(0), volume(1)
    for f, x, y, z, u, v, w, s in [
        (-1, 0, -1.144, -0.541, 6, 35, -29, 0.61),
        (15, -0.1, -0.469, 0.005, 82, 6, -16, 1.117),
        (30, -0.215, -0.377, 0.062, 79, -3, -22, 1.023),
        (49, -0.737, -0.346, -0.02, 88, -13, 3, 0.903),
        (68, -0.925, -0.354, -0.086, 91, -7, 18, 0.891),
        (90, -0.947, -0.413, -0.01, 88, -4, 12, 0.88),
        (101, -1.156, -0.683, -0.181, 74, 1, 17, 0.867),
    ]:
        pose(o1, f, (x, y, z), (u, v, w), s)
    for f, x, y, z, u, v, w, s in [
        (1, 0.152, 2.931, 0.344, 55, 14, 14, 0.74),
        (19, 0.319, 1.967, 0.039, 79, 2, 13, 0.913),
        (33, 0.558, 1.737, 0.084, 76, 12, 21, 0.954),
        (49, 1.144, 1.084, 0.223, 88, 11, -12, 0.929),
        (66, 1.072, 0.784, 0.197, 83, 8, -13, 0.935),
        (90, 1.181, 0.784, 0.146, 85, 6, -11, 0.94),
        (101, 1.295, 0.839, 0.246, 77, 3, -13, 0.917),
    ]:
        pose(o2, f, (x, y, z), (u, v, w), s)
    for f, loc, k in [
        (1, (0.327, -11.767, 2.491), 77),
        (19, (0, -11.399, 1.638), 77),
        (51, (-0.223, -11.667, 0.658), 65),
        (78, (0.55, -11.698, 0.541), 70),
        (99, (1.199, -11.612, 0.518), 67),
    ]:
        shot(ca, f, loc, (0, 0, 0), k)
    finish("reports", 96)


def calendar():
    root = empty("Monthly review")
    # Paper face in X,Z, binding running along X. Dates flip over the hinge.
    rounded(
        "Back panel",
        (0, 0.149, -0.046),
        (3.356, 3.419, 0.224),
        0.146,
        jade,
        root,
        (90, 0, 0),
        0.044,
    )
    rounded(
        "Leaves", (0, -0.029, -0.003), (3.178, 3.136, 0.189), 0.103, cream, root, (90, 0, 0), 0.042
    )
    for k in range(6):
        box(
            "Leaf edge",
            (0, 0.012 - 0.027 * k, -1.575),
            (3.043, 0.009, 0.009),
            "c6af81",
            0.003,
            root,
        )
    for i in range(8):
        x = (i - 3.5) * 0.376
        ring("Wire binding", (x, -0.045, 1.592), 0.309, 0.039, brass, root, (0, 90, 0), n=36)
    for i in range(3):
        p = empty("Leaf hinge", (0, -0.238 + 0.031 * i, 1.459 - 0.008 * i), root)

        # Each page curls around the pivot, with the free edge following the spine.
        def sheet(u, v):
            return ((u - 0.5) * 3.145, 0, 1.5195 * (2 * v - 1) - 1.462)

        page = grid(
            "Turning leaf", sheet, 3, 64, (0, 0, 0), tex("month%d.png" % i, 0.73), p, uv=True
        )
        page.data.materials.append(paper)
        sol = page.modifiers.new("Paper", "SOLIDIFY")
        sol.thickness = 0.013
        sol.offset = 0
        sol.material_offset = 1
        if i < 2:
            page.shape_key_add(name="Flat")
            for step in range(1, 17):
                vs = step / 16
                bend = page.shape_key_add(name="Curl %d" % step)
                dy = 0
                dz = 0.0575
                for m in range(65):
                    theta = -0.81 * sin(vs * tau) * (m / 64) * sin(vs * pi) - 1.12 * math.sin(
                        pi * vs
                    ) ** 2 * (m / 64)
                    for h in range(4):
                        pt = bend.data[(64 - m) * 4 + h]
                        pt.co.y = -dy
                        pt.co.z = dz
                    dy += sin(theta) * 3.039 / 64
                    dz -= cos(theta) * 3.039 / 64
                ff = 16 + 20 * i + step
                for tick, vv in [(ff - 1, 0), (ff, 1), (ff + 1, 0)]:
                    key(bend, tick, value=vv)
        for j in range(8):
            x = (j - 3.5) * 0.376
            cyl("Grommet", (x, -0.014, -0.118), 0.076, 0.009, "72573d", par=p, ang=(90, 0, 0), n=22)
        if i < 2:
            t = 16 + i * 20
            for k, v in [(-4, 0), (0, 3), (4, 68), (8, 195), (12, 299), (16, 356), (19, 360)]:
                pose(p, t + k, ang=(-v, 0, 0))
            # Continue the leaf around and behind its spine, beyond the camera's view.
            for k, y, z in [
                (-4, -0.238 + 0.031 * i, 1.459 - 0.008 * i),
                (4, -0.279, 1.581),
                (8, -0.066, 1.806),
                (12, 0.302, 1.626),
                (16, 0.396 - 0.033 * i, 1.448),
            ]:
                pose(p, t + k, loc=(0, y, z))

    for f, a, b, c0, z in [
        (1, 3, -6, -19, -0.176),
        (15, 2, -2, -8, -0.123),
        (26, 6, 4, 9, -0.043),
        (42, 6, 6, 16, 0.021),
        (53, 2, -4, 8, 0.047),
        (74, -7, -7, -4, -0.029),
    ]:
        pose(root, f, loc=(0, 0, z), ang=(a, b, c0))
    r.resolution_x = r.resolution_y = 1672
    shot(ca, 1, (0, -11.253, 1.624), (0, 0, 1.146), 48)
    shot(ca, 73, (0.087, -11.054, 1.671), (0, 0, 1.143), 48)
    finish("calendar", 72)


{"switch": switch, "soda": soda, "reports": books, "calendar": calendar}[
    args.get("shot", "switch")
]()
