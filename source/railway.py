"""A toy interurban, built in profile around moving flanged wheels."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stage import *

forest = mat("164e44", 0.38, coat=0.14)
aqua = mat("48877d", 0.4, coat=0.11)
rust = mat("d64420", 0.355, coat=0.19)
clay = mat("ed7337", 0.44)
ice = mat("fff0ce", 0.4)
milk = mat("fffbec", 0.33, coat=0.12)
honey = mat("ffa627", 0.371, 0.17)
rail = mat("8c8377", 0.34, 0.74)
steel = mat("455153", 0.35, 0.65)
black = mat("192e33", 0.42)
glass = mat("1b4047", 0.182, 0.33, spec=0.62, coat=0.16)
pane = mat("295b60", 0.275, 0.25, coat=0.22)
bulb = mat("fff3c4", 0.29, emit=3.9)
ochre = mat("da9846", 0.38, 0.44)
fog = mat("a0beb0", 0.51)


def sign(pic, loc, size, r, material, par=None, angle=0):
    return rounded(
        "Enamel placard",
        loc,
        size,
        r,
        material,
        par,
        ang=(90, 0, angle),
        edge=min(0.023, size[2] * 0.27),
        n=7,
        pic=pic,
    )


def gantry(x, y, z):
    # Fluted pole, crossbar, porcelain insulators and span.
    cyl("Pole", (x, y, z * 0.5), 0.055, z, forest, 0.006, n=18, a2=0.043)
    cyl("Shoe", (x, y, 0.355), 0.137, 0.71, steel, 0.015, n=18)
    for h in [0.63, 0.74, z - 0.72, z - 0.617, z + 0.021]:
        cyl("Band", (x, y, h), 0.08, 0.054, ochre, 0.007, n=16)
    box("Crossbar", (x, y - 0.765, z - 0.386), (0.128, 2.32, 0.108), forest, 0.031)
    rod("Stay", (x, y, z - 1.152), (x, y - 1.354, z - 0.41), 0.031, forest)
    for v in [y - 1.728, y - 0.567, y + 0.163]:
        for k in range(3):
            cyl("Insulator", (x, v, z - 0.276 + 0.061 * k), 0.079, 0.06, milk, 0.016, n=12)


def tracks():
    box("Ballast", (0, 0, -0.116), (82, 2.794, 0.231), "685f57", 0.03)
    for k in range(-32, 49):
        x = 0.475 * k
        box("Sleeper", (x, 0, 0.041), (0.222, 1.973, 0.084), "966e4b", 0.02, n=2)
        for j in (-1, 1):
            box("Clamp", (x, j * 0.722, 0.104), (0.153, 0.279, 0.038), steel, 0.009, n=2)
    for j in (-1, 1):
        box("Rail web", (0, 0.689 * j, 0.149), (60, 0.09, 0.09), steel, 0.013)
        box("Rail head", (0, 0.689 * j, 0.195), (60, 0.144, 0.039), rail, 0.014)
    for i in range(-3, 4):
        gantry(-4.377 + 8.48 * i, 1.321, 4.087)
    for j in range(3):
        y = 1.321 + [-1.728, -0.567, 0.163][j]
        tube(
            "Catenary",
            [
                (-4.377 + 8.48 * i, y, 3.965 - 0.081 * abs(sin(pi * i)))
                for i in [k / 4 for k in range(-14, 15)]
            ],
            0.012,
            black,
        )
    rod("Copper contact", (-21, 0, 3.54), (26, 0, 3.54), 0.014, steel)


def tram():
    train = empty("Interurban")
    for i in range(2):
        car = empty("Carriage", (-i * 5.966 - 2.836, 0, 0), train)
        # Chassis, wheels, suspension and cab.
        box("Frame", (0, 0, 0.581), (5.524, 1.719, 0.356), black, 0.114, car)
        box("Skirt", (0, 0, 0.839), (5.61, 1.994, 0.49), forest, 0.142, car, n=6)
        box("Car body", (0, 0, 1.606), (5.62, 2.003, 1.852), ice, 0.245, car, n=7)
        box("Red belly", (0, 0, 1.008), (5.674, 2.029, 0.813), rust, 0.163, car, n=6)
        box("Pinstripe", (0, 0, 1.36), (5.683, 2.045, 0.048), honey, 0.022, car)
        box("Roof cornice", (0, 0, 2.494), (5.737, 2.112, 0.185), forest, 0.089, car, n=5)
        box("Roof", (0, 0, 2.556), (5.62, 2.054, 0.269), aqua, 0.125, car, n=5)
        box("Equipment", (0, 0, 2.775), (1.745, 1.373, 0.24), ice, 0.084, car)
        for b in range(-6, 7):
            box("Vent", (0.12 * b, 0, 2.911), (0.063, 1.142, 0.068), aqua, 0.019, car)
        for x in [-1.752, 1.752]:
            box("Roof pod", (x, 0, 2.697), (0.728, 1.244, 0.11), forest, 0.044, car)
            for y in [-0.366, 0.366]:
                pts = [
                    (x - 0.325, y, 2.713),
                    (x + 0.263, y, 3.073),
                    (x - 0.295, y, 3.483),
                    (x - 0.871, y, 3.094),
                    (x - 0.325, y, 2.713),
                ]
                tube("Pantograph", pts, 0.025, steel, car, False, False)
                for px, py, pz in pts[1:3]:
                    orb("Hinge", (px, py, pz), 0.043, honey, car, n=14)
            rod("Pickup", (x - 0.295, -0.628, 3.483), (x - 0.295, 0.628, 3.483), 0.03, steel, car)
        for x in [-2.134, -1.549, 1.549, 2.134]:
            for side in (-1, 1):
                bog = empty("Axle", (x, 0.704 * side, 0.481), car)
                cyl("Wheel", (0, 0, 0), 0.264, 0.153, steel, 0.018, bog, (90, 0, 0), n=28)
                cyl("Hub", (0, 0.11 * side, 0), 0.174, 0.086, rail, 0.014, bog, (90, 0, 0), n=28)
                cyl("Cap", (0, 0.165 * side, 0), 0.063, 0.036, honey, 0.011, bog, (90, 0, 0), n=16)
                box("Spoke", (0, 0.159 * side, 0), (0.256, 0.016, 0.028), black, 0.006, bog)
                for f in [0, 148]:
                    pose(bog, f, ang=(0, math.degrees((f - 1) * 0.246 / 0.267), 0))
                linear(bog)
        # Passenger windows with inset rubber gaskets and bright trims.
        for j in [-1, 1]:
            side = empty("Side", par=car, ang=(0, 0, 0 if j < 0 else 180))
            for x in [-2.071, 2.071]:
                rounded(
                    "Door jamb",
                    (x, -1.012, 1.538),
                    (0.827, 1.727, 0.052),
                    0.078,
                    forest,
                    side,
                    (90, 0, 0),
                    0.01,
                    n=5,
                )
                rounded(
                    "Sliding door",
                    (x, -1.049, 1.538),
                    (0.773, 1.664, 0.039),
                    0.066,
                    "f4b52e",
                    side,
                    (90, 0, 0),
                    0.008,
                    n=5,
                )
                rounded(
                    "Door window",
                    (x, -1.075, 1.906),
                    (0.565, 0.763, 0.038),
                    0.112,
                    glass,
                    side,
                    (90, 0, 0),
                    0.012,
                    n=5,
                )
                box("Door seal", (x, -1.102, 1.543), (0.019, 0.023, 1.623), forest, 0.005, side)
                box("Step", (x, -1.061, 0.634), (0.902, 0.199, 0.067), steel, 0.018, side)
                for s in [-1, 1]:
                    rod(
                        "Door handle",
                        (x + s * 0.069, -1.103, 1.145),
                        (x + s * 0.069, -1.103, 1.41),
                        0.014,
                        rail,
                        side,
                    )
            for x in [-1.164, -0.388, 0.388, 1.164]:
                rounded(
                    "Rubber",
                    (x, -1.007, 1.939),
                    (0.715, 0.907, 0.041),
                    0.102,
                    forest,
                    side,
                    (90, 0, 0),
                    0.012,
                    n=6,
                )
                rounded(
                    "Tinted window",
                    (x, -1.032, 1.941),
                    (0.65, 0.844, 0.033),
                    0.081,
                    pane,
                    side,
                    (90, 0, 0),
                    0.01,
                    n=6,
                )
                box("Bar", (x, -1.053, 2.179), (0.656, 0.042, 0.041), ice, 0.012, side)
                rounded(
                    "Reflection",
                    (x - 0.146, -1.054, 1.831),
                    (0.062, 0.476, 0.003),
                    0.024,
                    "417276",
                    side,
                    (90, -23, 0),
                    n=3,
                )
                rounded(
                    "Reflection",
                    (x - 0.061, -1.054, 1.831),
                    (0.027, 0.483, 0.003),
                    0.012,
                    "548385",
                    side,
                    (90, -23, 0),
                    n=3,
                )
            sign("tramstamp.png", (0, -1.027, 1.034), (1.52, 0.434, 0.014), 0.033, rust, side)
            for x in [-1.237, 1.237]:
                for k in range(3):
                    box(
                        "Louvre",
                        (x, -1.021, 0.936 + 0.064 * k),
                        (0.38, 0.023, 0.021),
                        ochre,
                        0.006,
                        side,
                    )
        for s in [-1, 1]:
            cab = empty("Cab end", (s * 2.815, 0, 0), car, (0, 0, s * 90))
            box("Bumper", (0, -0.03, 0.62), (1.852, 0.158, 0.167), black, 0.068, cab)
            box("Chrome line", (0, -0.117, 0.618), (1.74, 0.042, 0.047), rail, 0.014, cab)
            rounded(
                "Cab seals",
                (0, -0.023, 1.88),
                (1.69, 0.871, 0.063),
                0.139,
                forest,
                cab,
                (90, 0, 0),
                0.019,
            )
            rounded(
                "Windscreen",
                (0, -0.068, 1.876),
                (1.582, 0.786, 0.032),
                0.106,
                glass,
                cab,
                (90, 0, 0),
                0.012,
            )
            for a in [-1, 1]:
                rod("Wiper", (0.36 * a, -0.1, 1.487), (0.605 * a, -0.1, 1.849), 0.013, black, cab)
                rod(
                    "Wiper blade",
                    (0.442 * a, -0.106, 1.669),
                    (0.691 * a, -0.106, 2.068),
                    0.014,
                    black,
                    cab,
                )
                x = 0.664 * a
                cyl(
                    "Headlight rim",
                    (x, -0.043, 1.019),
                    0.173,
                    0.082,
                    ochre,
                    0.021,
                    cab,
                    (90, 0, 0),
                    n=36,
                )
                cyl(
                    "Headlight lens",
                    (x, -0.103, 1.019),
                    0.137,
                    0.05,
                    bulb if s == 1 else clay,
                    0.024,
                    cab,
                    (90, 0, 0),
                    n=36,
                )
                cyl("Dot", (x, -0.081, 1.256), 0.045, 0.037, milk, 0.01, cab, (90, 0, 0), n=20)
            box("Windscreen split", (0, -0.106, 1.884), (0.046, 0.056, 0.79), ice, 0.01, cab)
            sign("dest.png", (0, -0.129, 2.268), (1.289, 0.341, 0.042), 0.056, forest, cab)
            sign("meet.png", (0, -0.06, 1.009), (0.834, 0.247, 0.053), 0.035, forest, cab)
            box("Coupler", (0, -0.135, 0.521), (0.34, 0.39, 0.137), steel, 0.025, cab)
        for f in range(-4, 151, 3):
            pose(
                car,
                f,
                loc=(-i * 5.966 - 2.836, 0, 0.005 * sin(0.49 * f + i * 2)),
                ang=(0.23 * sin(f * 0.18 + i), 0, 0),
            )
    for f in [0, 149]:
        pose(train, f, loc=(-6.237 + 0.246 * f, 0, 0))
    linear(train)
    return train
