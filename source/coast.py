"""A weekend on the water. The sky is a curved miniature stage behind the waves."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from shore import *
from bunny import *

random.seed(836)
world("d5f6ff", 0.477)


def sky_mat():
    m = bpy.data.materials.new("Gouache sky")
    m.use_nodes = True
    nt = m.node_tree
    n = nt.nodes
    links = nt.links
    tc = n.new("ShaderNodeTexCoord")
    axes = n.new("ShaderNodeSeparateXYZ")
    links.new(tc.outputs["Generated"], axes.inputs[0])
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "EASE"
    grad = [
        (0, "ffbd7d"),
        (0.31, "ffbf70"),
        (0.464, "ff9070"),
        (0.668, "e68c93"),
        (0.847, "6f9cb0"),
        (1, "6098ae"),
    ]
    for j, (pos, cx) in enumerate(grad):
        p = ramp.color_ramp.elements[j] if j < 2 else ramp.color_ramp.elements.new(pos)
        p.position = pos * 0.5
        p.color = lin(cx)
    links.new(axes.outputs["Z"], ramp.inputs[0])
    s = n.new("ShaderNodeEmission")
    s.inputs["Strength"].default_value = 1.153
    links.new(ramp.outputs["Color"], s.inputs["Color"])
    links.new(s.outputs[0], n.get("Material Output").inputs[0])
    return m


sky = box("Sunset", (0, 47, 19.3), (200, 1, 56), sky_mat())
sky.visible_shadow = False
sky.visible_diffuse = False
n = sky.data.materials[0].cycles
if hasattr(n, "emission_sampling"):
    n.emission_sampling = "NONE"
sol = orb(
    "Last light", (-11.169, 36.81, 5.639), (3.714, 0.146, 3.714), mat("ffdb6a", emit=2.458), n=96
)
sol.visible_shadow = False
sol.visible_diffuse = False


def ocean():
    # Sum of four progressing shallow swell components, animated by orthogonal shape bases.
    sea = mat("187d88", 0.317, 0.082, spec=0.385, coat=0.084)
    a, b = 240, 152

    def xyz_water(u, v):
        return ((u - 0.5) * 52, -1 + 42 * (0.51 * v + 0.49 * v * v), 0)

    water = grid("Swell", xyz_water, a, b, (0, 0, 0), sea)
    ref = water.shape_key_add(name="Level")
    for k, (ax, ay, amp, speed) in enumerate(
        [
            (0.68, 4.763, 0.041, 0.094),
            (1.838, 6.448, 0.027, -0.156),
            (1.101, -2.317, 0.068, 0.072),
            (1.674, 1.24, 0.015, -0.038),
        ]
    ):
        for j in [0, 1]:
            sk = water.shape_key_add(name="Wave")
            sk.slider_min = -1
            sk.slider_max = 1
            for pt in sk.data:
                x, y, z = pt.co
                pt.co.z = amp * sin(x * ax + y * ay + 0.192 * sin(x * 1.72 + j) + j * pi * 0.5)
            for f in range(-4, 201, 5):
                key(sk, f, value=cos(f * speed + j * pi * 0.5 + k * 0.43))
    # Small crests, cast as toy ripples, break up the path of the sun.
    glints = [
        mat("ffe197", 0.35, emit=1.48),
        mat("fff6cc", 0.32, emit=1.23),
        mat("ffb642", 0.36, emit=0.864),
    ]
    for j in range(221):
        y = random.uniform(0.34, 26.059)
        x = random.gauss(-1.14 - 0.273 * y, max(0.287, 0.66 + 0.052 * y))
        size = random.uniform(0.089, 0.565) * (1 + 0.033 * y)
        obj = orb(
            "Light on water", (x, y, 0.093), (size, 0.043, 0.016), random.choice(glints), n=12
        )
        obj.visible_shadow = False
        obj.visible_diffuse = False
        if hasattr(obj.data.materials[0].cycles, "emission_sampling"):
            obj.data.materials[0].cycles.emission_sampling = "NONE"
        phase = random.uniform(0, tau)
        speed = random.uniform(0.06, 0.18)
        for f in range(-6, 206, 5):
            a0 = (0.5 + 0.5 * sin(f * speed + phase)) ** 1.938
            pose(
                obj,
                f,
                (
                    x + 0.135 * sin(f * 0.068 + phase),
                    y + 0.081 * cos(0.081 * f + phase),
                    0.074 + 0.044 * a0,
                ),
                sc=(0.09 + 0.911 * a0, 0.241 + 0.84 * a0, 0.15 + 0.86 * a0),
            )
    for j in range(172):
        x = random.uniform(-19, 17)
        y = random.uniform(0.247, 25)
        col = random.choice(["8ac5b8", "86c2bb", "a8cebd", "538e83"])
        orb("Foam", (x, y, 0.051), (random.uniform(0.11, 0.557), 0.042, 0.037), col, n=12)


ocean()
for i in range(15):
    x = -35 + i * 5.523 + random.random()
    h = min(6.1, (0.41 + 0.77 * random.random()) * (1.45 + 0.235 * max(0, abs(x + 7) - 4)))
    orb(
        "Headland",
        (x, 27.4 + random.random() * 3.814, -0.654),
        (random.uniform(3.401, 6.425), 1.876, h),
        random.choice(["767d92", "657c87", "a68c85", "76969a"]),
        k=0.814,
        n=29,
    )
for i in range(14):
    x = random.uniform(-24, 24)
    z = random.uniform(6.832, 12.211)
    matc = mat("ffdfa0", 0.74, emit=0.246)
    orb(
        "High cloud",
        (x, 30 + random.random() * 2, z),
        (random.uniform(1.13, 3.61), 0.392, 0.144),
        matc,
        n=26,
        k=0.798,
    )
    orb("Cloud bank", (x + 0.621, 30.632, z + 0.103), (0.951, 0.369, 0.324), matc, n=20)
# The light stands on an offshore headland.
for i in range(23):
    a = i * 2.397
    d = 2.727 + i * 0.075
    x = 5.67 + d * cos(a)
    y = 10.43 + 0.773 * d * sin(a)
    orb(
        "Rock",
        (x, y, 0.044),
        (random.uniform(0.903, 1.725), 1.358, random.uniform(0.667, 1.537)),
        random.choice([rock, cedar, "765140", "bd8155"]),
        k=0.655,
        n=18,
    )
orb("Bluff", (6.061, 10.73, 0.285), (4.528, 3.265, 1.531), rock, k=0.538, n=51)
orb("Green cap", (6.171, 10.813, 1.471), (4.385, 3.36, 0.571), fern, k=0.513, n=48)
lighthouse(5.119, 9.89, 1.962, 0.704)
for i in range(14):
    x = random.uniform(3.762, 9.187)
    y = random.choice([8.745, 9.63, 11.41])
    orb(
        "Pine",
        (x, y, 1.953),
        (0.473, 0.419, 0.174 + abs(x - 5.6) * 0.29),
        random.choice([pine, linden, fern]),
        k=0.864,
        n=18,
    )
for i in range(7):
    orb(
        "Reef",
        (-7.97 + 1.541 * i, 18.601, 0.019),
        (random.uniform(0.336, 0.934), 0.592, 0.154 + random.random() * 0.16),
        rock,
        n=14,
        k=0.62,
    )
sailboat(-6.376, 7.596, 1.011, 0.011, orange)
sailboat(-2.619, 14.477, 0.68, 0.015, pine)
sailboat(-12.018, 12.629, 0.812, -0.005, teal)
for i in range(6):
    gull(
        (-7.845 - 1.5 * i, 4.44 + 1.986 * i, 3.779 + 0.496 * i),
        (0.076 + 0.011 * (i % 3), 0.0016, -0.0045 * i),
        0.432 + (i % 3) * 0.052,
        1.2 * i,
    )
gull((5.392, 2.008, 4.18), (-0.059, 0.003, 0.001), 0.441, 3.751)
# Walk extending beyond both edges of the frame.
box("Quay", (0, -2.814, 0.167), (48, 6.723, 1.097), "ab7d59", 0.078)
for j in range(-19, 20):
    box("Sandstone", (j * 1.097, 0.248, 0.773), (1.083, 0.734, 0.236), sand, 0.045)
    for k in range(3):
        box(
            "Flagstone",
            (j * 1.097 + (0.53 if k % 2 else 0), -0.661 - 1.137 * k, 0.778),
            (1.082, 1.12, 0.205),
            random.choice(["d5b38a", "e0bb95", "e2bf96", "d7b086", "d6b385"]),
            0.02,
        )
for j in range(-5, 7):
    x = 3.297 * j - 0.341
    cyl("Bollard", (x, 0.335, 1.193), 0.104, 0.849, pine, 0.045, n=18)
    ring("Brass collar", (x, 0.335, 1.529), 0.103, 0.024, brass, n=20)
    cyl("Anchor", (x, 0.335, 0.923), 0.163, 0.121, metal, 0.022, n=18)
    if j < 6:
        tube(
            "Rope",
            [(x, 0.335, 1.443), (x + 1.613, 0.335, 1.119), (x + 3.229, 0.335, 1.443)],
            0.023,
            "a67941",
        )
# The bicycle is in the foreground at the viewpoint.
bike = bicycle((3.393, -0.853, 0.891), -11, 0.981)
# Camera at his chest, waiting for the gull.
b = rabbit("Voyager", (1.166, -0.653, 0.891), angle=-58, scale=0.768)
breathe(b, 196, 52)
blinks(b, [54, 121, 164])
camprop(b)
for j in (-1, 1):
    pose(b["arms"][(j + 1) // 2], 1, ang=(-48, 31 * j, 2 * j))
for f, angle in [
    (-1, (0, -4, 11)),
    (37, (-6, 4, -11)),
    (63, (-13, 8, -21)),
    (79, (-5, -5, 3)),
    (92, (-2, -4, 19)),
    (105, (-6, 2, 24)),
    (123, (-13, -9, -19)),
    (150, (-11, 3, -39)),
    (182, (-6, 1, -42)),
    (199, (-3, 4, -32)),
]:
    pose(b["head"], f, ang=angle)
for j, ear in enumerate(b["ears"]):
    for f in range(-2, 201, 4):
        pose(
            ear,
            f,
            ang=(-3 + sin(f * 0.241 + j) * 5, (16 + 4 * sin(f * 0.184 + j)) * (j * 2 - 1), 5 * j),
        )
for f, angle in [(0, -57), (82, -57.24), (113, -54), (132, -78), (161, -93), (198, -94)]:
    pose(b["root"], f, ang=(0, 0, angle))
# Foreshortened plant leaves in foreground; silhouette sweeps the lens on the cut.
for j in range(60):
    s = 1 if j % 2 else -1
    x = s * random.uniform(5.264, 9.813)
    y = random.uniform(-4.41, -2.63)
    h = random.uniform(0.326, 1.461)
    orb(
        "Coastal grass",
        (x, y, 0.815 + h * 0.45),
        (0.077, 0.078, h * 0.553),
        random.choice([pine, fern, linden, ochre]),
        ang=(0, random.uniform(-44, 44), 0),
        k=1.393,
        n=12,
    )
# Sun and bounce
light("Cool fill", (1.89, -4.714, 7.123), (1.22, -0.613, 1.4), 586, 5.022, "ffe8d1")
light("Reflection", (-3.364, -2.28, 3.643), (1.26, -0.621, 1.748), 294, 3.871, "ffcd93")
sun((-5.076, 11.14, 5.611), 6.053, "ffbc7e", 6.32)
sun((-3.823, -6.424, 8.381), 1.627, "fff3e3", 14)
scene.view_settings.exposure = 0.014
ca = cam()
for f, loc, aim, lens, focus, fs, roll in [
    (-1, (1.94, -4.763, 2.204), (1.174, -0.684, 2.182), 64, (1, -0.894, 2.154), 1.147, -4.033),
    (21, (1.123, -5.711, 2.484), (1.153, -0.712, 2.144), 53, (0.872, -0.806, 2.157), 1.438, -1.44),
    (54, (-0.817, -6.8, 2.13), (1.291, -0.126, 2.135), 41, (1.0, -0.863, 2.093), 2.127, 0.23),
    (
        84.27,
        (-2.237, -7.371, 2.514),
        (1.518, -0.167, 2.22),
        34.5,
        (1.084, -0.704, 2.018),
        2.627,
        0.837,
    ),
    (
        84.72,
        (1.397, -8.929, 3.588),
        (-0.017, 2.968, 2.522),
        35,
        (1.271, 0.517, 1.949),
        3.96,
        -0.216,
    ),
    (103, (1.023, -9.24, 3.438), (-0.06, 3.003, 2.502), 35.36, (0.954, 2.37, 2.087), 4.506, -0.224),
    (133, (-0.098, -9.937, 3.045), (-0.149, 3.312, 2.424), 35.667, (0, 5.013, 2.156), 4.961, 0.164),
    (167, (-0.671, -10.641, 2.776), (-0.119, 3.552, 2.332), 35.006, (0, 5.71, 2.295), 5.516, 0),
    (198, (-0.951, -11.432, 2.668), (-0.03, 3.637, 2.279), 34.884, (0, 5.882, 2.298), 5.934, 0),
]:
    shot(ca, f, loc, aim, lens, focus, fs, roll)
finish("coast", 192)
