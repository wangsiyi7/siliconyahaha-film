import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stage import *


# A little hand-glazed forest rabbit. Pivot points are in local, seated coordinates.
def rabbit(name="Pepper", at=(0, 0, 0), angle=0, scale=1):
    root = empty(name, at, None, (0, 0, angle))
    root.scale = xyz(scale)
    body = empty("Breath", (0, 0, 0), root)
    head = empty("Nod", (0, -0.026, 1.14), body)
    coat = mat("15473f", 0.375, spec=0.37, bump=0.19, scale=80, coat=0.095)
    shell = mat("174940", 0.4, spec=0.41, bump=0.16, scale=82, coat=0.052)
    cream = mat("fff0ce", 0.47, bump=0.08)
    inear = mat("ffdbac", 0.56, bump=0.16)
    charcoal = mat("102821", 0.27, spec=0.4)
    dark = mat("1a231e", 0.15, spec=0.54, coat=0.11)
    glint = mat("fffdfa", 0.25, emit=0.42)
    rose = mat("ee9769", 0.5)
    hot = mat("db4821", 0.42, bump=0.25, scale=144)
    fold = mat("c73314", 0.53, bump=0.25, scale=144)
    ribbon = mat("ff692c", 0.48, bump=0.22, scale=144)
    ivory = mat("ffefcf", 0.42, bump=0.12)
    for s in [-1, 1]:
        orb(
            "Hind leg",
            (0.39 * s, 0.035, 0.43),
            (0.35, 0.415, 0.38),
            shell,
            body,
            (0, 0, -8 * s),
            0.94,
        )
        orb(
            "Boot",
            (0.405 * s, -0.32, 0.179),
            (0.241, 0.31, 0.181),
            ivory,
            root,
            (0, 0, 14 * s),
            0.88,
        )
        for a in [-1, 1]:
            x = s * 0.442 + a * 0.048
            tube(
                "Toe",
                [(x, -0.625, 0.136), (x, -0.622, 0.203), (x, -0.582, 0.252)],
                0.008,
                "926e4c",
                root,
                taper=[0.1, 1, 0.08],
            )
    orb("Tail", (-0.32, 0.442, 0.435), (0.25, 0.23, 0.237), cream, body, k=0.94)
    orb("Body", (0, 0.01, 0.729), (0.599, 0.505, 0.708), coat, body, k=0.84, n=52)
    orb("Belly", (0, -0.27, 0.637), (0.42, 0.27, 0.536), cream, body, k=0.92, n=44)
    arms = []
    for s in (-1, 1):
        arm = empty("Shoulder", (0.467 * s, -0.268, 1.018), body, (-32, 24 * s, -3 * s))
        orb("Sleeve", (0, 0, -0.233), (0.147, 0.166, 0.288), shell, arm, k=0.94)
        orb("Mitten", (0, -0.003, -0.45), (0.144, 0.151, 0.146), cream, arm, k=0.9)
        for j in [-1, 1]:
            tube(
                "Stitch",
                [
                    (0.035 * j, -0.134, -0.493),
                    (0.035 * j, -0.11, -0.54),
                    (0.035 * j, -0.083, -0.565),
                ],
                0.0056,
                "85593d",
                arm,
                taper=[0.12, 1, 0.05],
            )
        arms.append(arm)
    # Neckerchief. The folded triangular point wraps around the belly.
    collar = empty("Scarf", (0, 0, 1.146), body, (0, 3, -4))
    spin(
        "Folded collar",
        (0, 0, 0),
        [
            (0.39, -0.121),
            (0.506, -0.117),
            (0.585, -0.083),
            (0.613, -0.04),
            (0.603, 0.026),
            (0.548, 0.089),
            (0.425, 0.096),
        ],
        hot,
        collar,
        n=80,
    ).scale.y = 0.945

    def bib(u, v):
        a = 1.3 * (u * 2 - 1)
        z = -0.08 + (0.065 * v) - (0.39 * (1 - v)) * max(0, 1 - abs(u * 2 - 1)) ** 0.87
        r = 0.634 + 0.012 * sin(v * pi) + 0.029 * (-z)
        return (r * sin(a), -0.91 * r * cos(a), z)

    ob = grid("Folded silk", bib, 60, 14, (0, 0, 0), hot, collar)
    sol = ob.modifiers.new("Hem", "SOLIDIFY")
    sol.thickness = 0.026
    sol.offset = 0
    bevel(ob, 0.01, 2)
    tube("Scarf seam", [bib(i / 30, 0.099) for i in range(31)], 0.007, ribbon, collar, False, True)
    orb("Knot", (-0.567, 0.013, -0.002), (0.153, 0.153, 0.134), fold, collar, k=0.82)
    tails = []
    for j in [0, 1]:
        tip = empty("Tie", (-0.588, 0.06, -0.01), collar, (3, -27 + 53 * j, -12 - 12 * j))

        def leaf(u, v):
            taper = spow(max(0, sin(u * pi)), 0.685)
            return (
                -0.605 * u,
                0.04 * sin(pi * 1.5 * u) + 0.052 * taper * cos(v * tau),
                (0.122 + 0.006 * j) * taper * sin(v * tau) + 0.038 * sin(pi * u),
            )

        blade = grid("Tie end", leaf, 32, 28, (0, 0, 0), hot if j == 0 else ribbon, tip)
        tails.append(tip)
    # Face markings follow the curvature of the head, including the brow.
    a, b, h = 0.751, 0.611, 0.591
    z0 = 0.481
    ex = 0.895
    orb("Head", (0, 0, z0), (a, b, h), coat, head, k=ex, n=88)

    def face(lon, lat, lift=0.008):
        return Vector(
            (
                (a + lift) * sin(lon) * spow(cos(lat), ex),
                -(b + lift) * cos(lon) * spow(cos(lat), ex),
                z0 + (h + lift) * spow(sin(lat), ex),
            )
        )

    half = [
        (0, 0.053),
        (0.15, 0.119),
        (0.315, 0.302),
        (0.48, 0.322),
        (0.607, 0.249),
        (0.739, 0.044),
        (0.943, -0.027),
        (1.07, -0.168),
        (1.1, -0.37),
        (1.012, -0.629),
        (0.79, -0.836),
        (0.519, -0.944),
        (0.226, -0.985),
        (0, -0.992),
    ]
    path = half + [(-x, y) for x, y in half[-2:0:-1]]

    def cat(t):
        v = t * len(path)
        j = int(v) % len(path)
        f = v - int(v)
        p0, p1, p2, p3 = [Vector(path[(j + k) % len(path)]) for k in (-1, 0, 1, 2)]
        return 0.5 * (
            2 * p1
            + (p2 - p0) * f
            + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f**2
            + (-p0 + 3 * p1 - 3 * p2 + p3) * f**3
        )

    def patch(u, v):
        q = cat(u) * v + Vector((0, -0.325)) * (1 - v)
        return face(q[0], q[1], 0.008 + 0.025 * (1 - v**4))

    patchob = grid("Cream blaze", patch, 156, 25, (0, 0, 0), cream, head)
    import bmesh

    bm = bmesh.new()
    bm.from_mesh(patchob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.00001)
    bm.normal_update()
    bm.to_mesh(patchob.data)
    bm.free()
    dep = patchob.modifiers.new("Inlaid clay", "SOLIDIFY")
    dep.thickness = 0.013
    blink = []
    for s in (-1, 1):
        eye = empty("Blink", face(0.411 * s, 0.032, 0.04), head, (0, 0, s * 22))
        orb("Eye", (0, 0, 0), (0.069, 0.041, 0.084), dark, eye, n=36)
        orb("Catchlight", (-0.018, -0.036, 0.032), 0.017, glint, eye, n=22)
        blink.append(eye)
        orb(
            "Blush",
            face(0.576 * s, -0.192, 0.029),
            (0.083, 0.015, 0.042),
            rose,
            head,
            (12, 0, 33 * s),
            n=36,
        )
        for j in range(2):
            pts = [
                face(s * x, y - 0.115 * j, 0.035 - idx * 0.0045)
                for idx, (x, y) in enumerate(
                    [
                        (0.683, -0.29),
                        (0.779, -0.255 - 0.024 * j),
                        (0.89, -0.243 - 0.043 * j),
                        (0.985, -0.245 - 0.067 * j),
                    ]
                )
            ]
            tube("Whisker", pts, 0.0115, charcoal, head, taper=[0.31, 1, 0.9, 0.11])
        tube(
            "Smile",
            [
                face(s * x, y, 0.041)
                for x, y in [
                    (0, -0.157),
                    (0.014, -0.219),
                    (0.062, -0.271),
                    (0.138, -0.277),
                    (0.187, -0.227),
                ]
            ],
            0.0133,
            charcoal,
            head,
            taper=[1, 1, 1, 1, 0.38],
        )
    nose = empty("Nose", face(0, -0.13, 0.047), head, (8, 0, 0))
    nosepts = [
        (0, -0.026, -0.052),
        (0.067, -0.022, 0.012),
        (0.068, -0.022, 0.034),
        (0, -0.026, 0.045),
        (-0.068, -0.022, 0.034),
        (-0.067, -0.022, 0.012),
    ]
    no = mesh(
        "Button nose",
        nosepts + [(x, 0.017, z) for x, y, z in nosepts],
        [tuple(range(6)), tuple(reversed(range(6, 12)))]
        + [(j + 6, (j + 1) % 6 + 6, (j + 1) % 6, j) for j in range(6)],
        (0, 0, 0),
        mat("b5401a", 0.23),
        nose,
    )
    bevel(no, 0.019, 5)
    ears = []
    for s in [-1, 1]:
        ear = empty("Listen", (0.265 * s, 0.026, 0.905), head, (-6 if s == 1 else 6, 16 * s, 6 * s))
        orb("Ear", (0, 0, 0.445), (0.205, 0.151, 0.62), coat, ear, k=0.92, n=52)
        orb("Ear lining", (0, -0.075, 0.473), (0.137, 0.095, 0.472), inear, ear, k=0.968, n=52)
        ears.append(ear)
    return dict(root=root, body=body, head=head, eyes=blink, ears=ears, arms=arms, ties=tails)


def blinks(b, frames):
    for f in frames:
        for eye in b["eyes"]:
            for df, z in [(-2, 1), (-0.6, 0.2), (0, 0.082), (0.7, 0.13), (2.6, 1)]:
                pose(eye, f + df, sc=(1, 1, z))


def breathe(b, n, period=43, phase=0):
    for f in range(-4, n + 6, 3):
        v = sin(f * tau / period + phase)
        pose(b["body"], f, sc=(1 - v * 0.004, 1 - v * 0.004, 1 + v * 0.009))
        for j, t in enumerate(b["ties"]):
            pose(
                t,
                f,
                ang=(
                    3 + v * 3,
                    -27 + j * 53 + sin(f * 0.184 + 1.2 * j + phase) * 5,
                    -12 - 12 * j + v * 3,
                ),
            )


def wave(b, start, stop):
    o = b["arms"][1]
    for f, ang in [
        (start, (-32, 24, -3)),
        (start + 5, (-72, -28, 0)),
        (start + 11, (-100, 29, 35)),
        (start + 15, (-128, 48, 35)),
    ]:
        pose(o, f, ang=ang)
    for f in range(start + 16, stop + 1, 2):
        s = sin((f - start - 16) * 0.46)
        pose(o, f, ang=(-124 - 13 * s, 41 + 15 * s, 36 + 13 * s))
    pose(o, stop + 7, ang=(-83, 13, 24))
    pose(o, stop + 14, ang=(-32, 24, -3))
