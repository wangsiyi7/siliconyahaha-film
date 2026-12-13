import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stage import *

# Late light along the coast. Paper cliffs, enamel bicycle and a working lantern.
ochre = mat("eeb04d", 0.429)
orange = mat("d34624", 0.374, coat=0.129)
pine = mat("105445", 0.4)
teal = mat("20877f", 0.45)
cedar = mat("9b542b", 0.551)
fern = mat("468952", 0.514)
linden = mat("a3b853", 0.58)
cream = mat("fff4d4", 0.478)
ivory = mat("fff9e3", 0.375)
rock = mat("a77355", 0.638)
sand = mat("e1b484", 0.634)
metal = mat("3b544e", 0.346, 0.532)
inky = mat("163832", 0.402)
charcoal = mat("223538", 0.427)
chrome = mat("b3c1ba", 0.273, 0.67)
brass = mat("da8f3d", 0.286, 0.66)
leather = mat("9c4727", 0.483)
glow = mat("ffca50", 0.368, emit=3.36)


def bicycle(pos, angle, sz=1):
    o = empty("Sea-green bicycle", pos, ang=(0, 0, angle))
    o.scale = xyz(sz)
    for j, x in enumerate([-1.097, 1.067]):
        p = empty("Tyre", (x, 0, 0.644), o)
        ring("Tread", (0, 0, 0), 0.602, 0.045, charcoal, p, (90, 0, 0), n=64)
        ring("Ivory wall", (0, -0.03, 0), 0.567, 0.022, cream, p, (90, 0, 0), n=64)
        ring("Spoke bed", (0, -0.001, 0), 0.547, 0.016, chrome, p, (90, 0, 0))
        cyl("Hub", (0, 0, 0), 0.074, 0.218, metal, 0.011, p, (90, 0, 0), n=22)
        cyl("Nut", (0, -0.132, 0), 0.037, 0.097, brass, 0.009, p, (90, 0, 0), n=8)
        for k in range(26):
            a = k * pi / 13
            rod(
                "Spoke",
                (0.052 * cos(a - 0.34), 0.036 if k % 2 else -0.036, 0.052 * sin(a - 0.34)),
                (0.544 * cos(a), 0, 0.544 * sin(a)),
                0.0058,
                chrome,
                p,
                n=6,
            )
        fender = [
            (0.694 * cos(a), 0, 0.694 * sin(a))
            for a in [(i / 18) * 2.13 + 0.19 + j * 0.54 for i in range(19)]
        ]
        tube("Fender", fender, 0.045, pine, p)
    # Diamond frame
    pts = [
        (-1.097, -0.004, 0.644),
        (-0.715, 0.009, 1.5),
        (0.199, -0.009, 0.548),
        (0.452, 0, 1.49),
        (1.067, 0, 0.644),
    ]
    for i, j, t in [
        (0, 1, 0.052),
        (0, 2, 0.057),
        (1, 2, 0.049),
        (1, 3, 0.046),
        (2, 3, 0.053),
        (2, 4, 0.03),
        (3, 4, 0.033),
    ]:
        rod("Frame", pts[i], pts[j], t, teal if i != 0 else pine, o, 0.015, n=20)
    for pt in pts[1:4]:
        orb("Joint", pt, 0.068, teal, o, n=20)
    tube(
        "Rear rack",
        [(0.53, 0.001, 1.385), (1.296, 0.001, 1.393), (1.56, 0.001, 1.386)],
        0.035,
        brass,
        o,
    )
    rod("Support", (1.479, -0.051, 1.39), (1.09, -0.051, 0.644), 0.018, chrome, o)
    rod("Post", (0.401, 0, 1.332), (0.527, 0, 1.7), 0.035, chrome, o)
    orb("Leather saddle", (0.456, 0, 1.733), (0.264, 0.162, 0.076), leather, o, k=0.84, n=28)
    cyl("Crank", (0.198, -0.099, 0.551), 0.196, 0.045, chrome, 0.016, o, (90, 0, 0), n=44)
    cyl("Chainwheel", (0.198, -0.135, 0.551), 0.152, 0.042, pine, 0.011, o, (90, 0, 0), n=32)
    cyl("Outer", (0.198, -0.16, 0.551), 0.038, 0.062, brass, 0.013, o, (90, 0, 0))
    for j in (-1, 1):
        rod(
            "Crank",
            (0.198, j * 0.19, 0.551),
            (0.198 + j * 0.191, j * 0.19, 0.551 + j * 0.154),
            0.027,
            chrome,
            o,
        )
        box(
            "Pedal",
            (0.198 + j * 0.191, j * 0.233, 0.551 + j * 0.154),
            (0.186, 0.106, 0.048),
            charcoal,
            0.018,
            o,
        )
    tube(
        "Chain",
        [
            (0.206, -0.093, 0.74),
            (1.099, -0.093, 0.723),
            (1.16, -0.093, 0.643),
            (1.09, -0.093, 0.568),
            (0.195, -0.093, 0.36),
        ],
        0.016,
        metal,
        o,
        False,
        False,
    )
    rod("Stem", (-0.743, 0, 1.367), (-0.61, 0, 1.851), 0.041, chrome, o)
    tube(
        "Bars",
        [
            (-0.503, -0.412, 1.939),
            (-0.76, -0.272, 1.977),
            (-0.775, 0, 1.815),
            (-0.76, 0.272, 1.977),
            (-0.503, 0.412, 1.939),
        ],
        0.034,
        metal,
        o,
    )
    for j in [-1, 1]:
        rod(
            "Grip", (-0.735, j * 0.289, 1.971), (-0.453, j * 0.415, 1.939), 0.052, leather, o, 0.019
        )
    cyl("Bell", (-0.736, -0.263, 2.056), 0.082, 0.076, brass, 0.029, o, n=24)
    tube(
        "Cable",
        [(-0.667, -0.28, 1.951), (-1.02, -0.166, 1.715), (-1.008, -0.125, 1.27)],
        0.013,
        charcoal,
        o,
    )
    # woven basket, tulips
    basket = empty("Willow basket", (-1.114, 0, 1.571), o)
    cyl("Base", (0, 0, -0.053), 0.196, 0.28, "b56930", 0.018, basket, n=28, a2=0.284)
    for k in range(7):
        ring(
            "Weave",
            (0, 0, -0.194 + k * 0.051),
            0.201 + k * 0.014,
            0.018,
            ochre if k % 2 else cedar,
            basket,
            n=28,
        )
    for i in range(14):
        a = i * tau / 14
        rod(
            "Reed",
            (0.2 * cos(a), 0.2 * sin(a), -0.21),
            (0.306 * cos(a), 0.306 * sin(a), 0.143),
            0.009,
            ochre,
            basket,
            n=8,
        )
    for j in range(7):
        a = j * 2.393
        q = (0.232 * cos(a), 0.232 * sin(a), 0.235 + 0.151 * random.random())
        rod("Stem", (0, 0, 0), q, 0.011, fern, basket, n=6)
        orb("Flower", q, (0.087, 0.073, 0.093), [cream, orange, ochre][j % 3], basket, n=14)
    return o


def lighthouse(x, y, z, scale=1):
    o = empty("Light station", (x, y, z), ang=(0, 0, -13))
    o.scale = xyz(scale)
    cyl("Stone base", (0, 0, 0.14), 1.317, 0.28, sand, 0.066, o, n=48, a2=1.189)
    for j in range(7):
        a = 1.067 - 0.077 * j
        b = a - 0.077
        cyl(
            "Tower",
            (0, 0, 0.549 + j * 0.598),
            a,
            0.603,
            cream if j % 2 == 0 else orange,
            0.009,
            o,
            n=48,
            a2=b,
        )
        if j % 2 == 0 and j > 0:
            for ang in [0, 90, 180, 270]:
                q = empty("Porthole", (0, 0, 0.553 + j * 0.598), o, (0, 0, ang))
                cyl("Rim", (0, -a + 0.03, 0), 0.178, 0.082, brass, 0.024, q, (90, 0, 0), n=24)
                cyl("Glass", (0, -a - 0.024, 0), 0.124, 0.061, inky, 0.014, q, (90, 0, 0), n=24)
    rounded("Arch", (0, -1.046, 0.744), (0.658, 1.102, 0.084), 0.264, pine, o, (90, 0, 0), 0.036)
    orb("Knob", (0.216, -1.093, 0.676), 0.047, brass, o, n=14)
    for j in range(4):
        box("Step", (0, -1.15 - j * 0.144, 0.24 - j * 0.054), (0.814, 0.247, 0.125), sand, 0.024, o)
    cyl("Balcony", (0, 0, 4.5), 0.945, 0.222, orange, 0.048, o, n=48)
    cyl("Gallery", (0, 0, 4.618), 0.981, 0.094, cream, 0.029, o, n=48)
    for j in range(12):
        a = j * tau / 12
        rod(
            "Balustrade",
            (0.922 * cos(a), 0.922 * sin(a), 4.612),
            (0.922 * cos(a), 0.922 * sin(a), 5.045),
            0.018,
            pine,
            o,
            n=8,
        )
    ring("Handrail", (0, 0, 5.033), 0.923, 0.029, pine, o)
    cyl("Gallery", (0, 0, 4.81), 0.516, 0.375, pine, 0.035, o, n=48)
    for j in range(8):
        a = j * pi / 4
        cyl("Frame", (0.489 * cos(a), 0.489 * sin(a), 5.425), 0.037, 0.957, pine, 0.013, o, n=12)
    cyl("Glass", (0, 0, 5.411), 0.439, 0.851, mat("ffbd50", emit=1.14), 0.045, o, n=48)
    for j in range(5):
        ring("Prism", (0, 0, 5.109 + 0.15 * j), 0.447, 0.026, glow, o, n=36)
    cyl("Roof", (0, 0, 6.17), 0.765, 0.625, orange, 0.053, o, n=48, a2=0.048)
    ring("Cornice", (0, 0, 5.914), 0.697, 0.051, orange, o)
    cyl("Pin", (0, 0, 6.592), 0.041, 0.546, brass, 0.017, o, n=14)
    orb("Finial", (0, 0, 6.886), 0.101, brass, o, n=20)
    # Keeper's cottage
    box("Boathouse", (1.789, 0.418, 0.739), (1.86, 1.535, 1.478), cream, 0.033, o)
    for i in (-1, 1):
        box(
            "Tiles",
            (1.789, 0.418 + i * 0.514, 1.675),
            (2.154, 1.205, 0.164),
            orange,
            0.041,
            o,
            (-25 * i, 0, 0),
        )
        for q in range(12):
            box(
                "Flute",
                (0.78 + 0.189 * q, 0.418 + i * 0.514, 1.74),
                (0.054, 1.203, 0.066),
                clayred,
                0.023,
                o,
                (-25 * i, 0, 0),
            )
    box("Chimney", (2.298, 0.498, 2.028), (0.258, 0.249, 0.864), cedar, 0.031, o)
    for i in [-1, 1]:
        box("Window", (1.774 + 0.423 * i, -0.377, 0.796), (0.431, 0.079, 0.586), teal, 0.031, o)
        box("Reveal", (1.774 + 0.423 * i, -0.439, 0.796), (0.04, 0.03, 0.586), cream, 0.009, o)
        box("Sill", (1.774 + 0.423 * i, -0.436, 0.47), (0.521, 0.097, 0.08), pine, 0.018, o)
    return o


clayred = mat("ed6033", 0.45)


def camprop(hero):
    head = hero["body"]
    o = empty("Rangefinder", (0, -0.624, 0.761), head, (6, 0, 0))
    rounded("Silver body", (0, 0, 0), (0.734, 0.428, 0.257), 0.065, chrome, o, (90, 0, 0), 0.034)
    rounded(
        "Leather grip", (0, -0.01, -0.021), (0.719, 0.293, 0.261), 0.024, inky, o, (90, 0, 0), 0.017
    )
    for j, (a, l, m) in enumerate(
        [
            (0.208, 0.094, metal),
            (0.187, 0.088, chrome),
            (0.173, 0.087, charcoal),
            (0.162, 0.063, metal),
            (0.13, 0.025, brass),
        ]
    ):
        cyl("Lens", (-0.039, -0.144 - 0.052 * j, 0), a, l, m, 0.011, o, (90, 0, 0), n=42)
    cyl(
        "Optics",
        (-0.039, -0.373, 0),
        0.116,
        0.021,
        mat("133439", 0.108, 0.421, coat=0.42),
        0.007,
        o,
        (90, 0, 0),
    )
    orb("Glint", (-0.074, -0.383, 0.039), (0.029, 0.011, 0.018), ivory, o, n=16)
    cyl("Release", (0.226, 0, 0.233), 0.069, 0.055, brass, 0.013, o, n=23)
    box("Finder", (-0.201, 0, 0.218), (0.145, 0.196, 0.061), metal, 0.022, o)
    box("View", (0.259, -0.145, 0.129), (0.128, 0.03, 0.083), blackglass, 0.014, o)
    for s in (-1, 1):
        tube(
            "Camera strap",
            [
                (s * 0.303, -0.515, 0.818),
                (s * 0.464, -0.374, 0.922),
                (s * 0.477, -0.215, 1.106),
                (s * 0.437, 0.108, 1.128),
            ],
            0.021,
            leather,
            head,
        )


blackglass = mat("152124", 0.133, 0.365)


def gull(loc, vel, scale, seed):
    p = empty("Gull", loc)
    p.scale = xyz(scale)
    for f in [-3, 198]:
        pose(p, f, (loc[0] + vel[0] * f, loc[1] + vel[1] * f, loc[2] + vel[2] * f))
    linear(p)
    facing = 1 if vel[0] > 0 else -1
    sub = empty("Glide", par=p, ang=(-14, 0, 52 if facing == 1 else -123))
    ortho = mat("fff9e5", 0.43, emit=0.164)
    orb("Body", (0, 0, 0), (0.109, 0.335, 0.095), ortho, sub, n=22)
    orb("Head", (0, -0.264, 0.034), 0.092, ortho, sub, n=16)
    rod("Beak", (0, -0.34, 0.039), (0, -0.468, 0.021), 0.037, ochre, sub, n=10, r2=0.003)
    for s in [-1, 1]:
        w = empty("Wing", (0.059 * s, -0.05, 0.026), sub)

        def fn(u, v):
            return (
                s * u * 1.061,
                -0.051 * sin(u * pi)
                + 0.358 * u * u
                + (v - 0.37) * (0.058 + 0.246 * max(0, sin((u + 0.277) * pi / 1.277)) ** 0.76),
                0.256 * sin(u * pi) - 0.069 * u + 0.044 * sin(pi * v),
            )

        wing = grid("Airfoil", fn, 18, 6, (0, 0, 0), ortho, w)
        sol = wing.modifiers.new("Skin", "SOLIDIFY")
        sol.thickness = 0.021
        wing.data.materials.append(charcoal)
        for j, q in enumerate(wing.data.polygons):
            if j % 18 >= 15:
                q.material_index = 1
        for f in range(-4, 198, 3):
            u = sin(f * 0.44 + seed)
            bend = u * (13.5 + 13 * sin(f * 0.09 + seed)) + 5.5
            pose(w, f, ang=(3.2 * u, -s * bend, s * 2.09 * u))
    return p


def sailboat(x, y, sz, vel, colour):
    o = empty("Sailing dinghy", (x, y, 0))
    o.scale = xyz(sz)
    orb("Keel", (0, 0, 0.097), (1.364, 0.452, 0.391), colour, o, k=0.89, n=28)
    orb("Gunwale", (0, 0, 0.252), (1.379, 0.46, 0.23), cream, o, k=0.89, n=28)
    box("Seat", (-0.296, 0, 0.436), (0.89, 0.456, 0.132), pine, 0.043, o)
    cyl("Mast", (0, 0, 1.65), 0.033, 3.17, cedar, 0.006, o, n=14)
    for s in (-1, 1):

        def fn(u, v):
            a = 1.116 if s < 0 else 0.988
            h = 3.122 if s < 0 else 2.704
            return (
                s * (0.054 + a * u * (1 - v)),
                -0.152 * sin(u * pi) * (1 - v**1.7),
                0.589 + 0.084 * u + (h - 0.589) * v,
            )

        z = grid("Sail", fn, 16, 15, (0, 0, 0), ivory if s < 0 else ochre, o)
        z.data.materials.append(colour)
        for j, q in enumerate(z.data.polygons):
            if j // 16 in (2, 3):
                q.material_index = 1
    mesh(
        "Pennant",
        [(0, 0, 3.303), (-0.48, 0, 3.12), (0, 0, 3.02)],
        [(0, 1, 2)],
        (0, 0, 0),
        orange,
        o,
    )
    for f in range(-5, 204, 4):
        pose(
            o,
            f,
            (x + vel * f, y, 0.032 + 0.053 * sin(f * 0.104 + x)),
            ang=(2 * sin(0.105 * f), 3.197 * sin(0.116 * f + x), 12 if vel < 0 else -15),
        )
    return o
