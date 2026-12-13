"""Original synchronized paper, device, train and coastal Foley."""

from room import *
from math import cos

r = random.Random(906)
a = audio()
amb = audio()


def fx(t, x, v, p=0, tail=0.013, head=0.001):
    add(a, t, fade(normalize(x), head, tail), v, p)


def air(t, d=0.42, v=0.066, pan=0.6, lo=98, hi=2635, rev=False):
    x = clock(d)
    u = x / d
    knee = 0.7 if not rev else 0.29
    w = (
        env(u, (0, 0), (knee * 0.63, 0.31), (knee, 0.96), (knee + (1 - knee) * 0.3, 0.79), (1, 0))
        ** 1.45
    )
    left = noise(d, lo, hi) * w
    body = noise(d, min(285, lo * 0.82), 480) * w
    y = 0.73 * left + body
    fx(t, y, v, (u * 2 - 1) * pan)


def click(t, v=0.10, p=0.14, m=1):
    x = clock(0.097)
    h = (0.96 * sine(m * 1120, x) + 0.43 * sine(m * 619, x) + 0.81 * sine(m * 2150, x)) * np.exp(
        -178 * x
    )
    fx(t, h + 0.65 * noise(0.097, 700, 13600) * np.exp(-261 * x), v, p, head=0.00012)
    percussion(a, "wood_click_pp_1", t + 0.044, v * 0.33, p, 0.155, -8)


def pop(t, f=413, vol=0.071, p=0):
    x = clock(0.178)
    fx(
        t,
        (pitch(f * (1.421 - 0.92 * np.exp(-42 * x)), x) + 0.113 * sine(f * 1.915, x))
        * np.exp(-28 * x),
        vol,
        p,
    )


def bell(t, key=81, v=0.075, p=0):
    x = clock(0.729)
    f = hz(key)
    sound = (
        0.75 * sine(f, x) * np.exp(-7 * x)
        + 0.18 * sine(f * 2.008, x) * np.exp(-8 * x)
        + 0.073 * sine(f * 3.031, x) * np.exp(-13 * x)
    )
    fx(t, sound, v, p, head=0.006)


def page(t, v=0.125, p=0.47, d=0.369):
    x = clock(d)
    u = x / d
    w = env(
        u,
        (0, 0),
        (0.126, 0.59),
        (0.196, 0.154),
        (0.39, 0.21),
        (0.62, 1),
        (0.714, 0.821),
        (0.756, 0.322),
        (0.86, 0.137),
        (0.891, 0.296),
        (1, 0),
    )
    rasp = noise(d, 434, 9771, 2) * w + noise(d, 85, 630, 1) * np.sin(u * pi) ** 2
    fx(t, rasp, v, (u * 1.9 - 1) * p)
    for i in range(3):
        click(t + d * (0.58 + 0.111 * i), v * 0.105, p * 1.2, 0.7 + i * 0.068)


def stamp(t, v=0.196, p=0):
    x = clock(0.23)
    y = pitch(107 + 116 * np.exp(-50 * x), x) * np.exp(-34 * x)
    y += noise(0.23, 92, 1733) * np.exp(-61 * x) * 1.66
    y += noise(0.23, 849, 10132) * np.exp(-116 * x) * 0.79
    fx(t, y, v, p, head=0.00056)
    percussion(a, "wood_click_mp", t + 0.018, v * 0.373, p, 0.156, -9)
    percussion(a, "slapstick_quiet1", t + 0.011, v * 0.449, p, 0.132, -6)


def ring(t, v=0.16, p=0.38):
    for freq, gain in [(763, 0.19), (1365, 0.68), (1544, 0.53), (2971, 0.31), (5243, 0.06)]:
        x = clock(0.614)
        fx(t, sine(freq, x) * np.exp(-x * (11 + freq * 0.001)), v * gain, p, 0.084)
    click(t, v * 0.73, p, 0.98)


def button(t, v=0.146, p=0.27):
    x = clock(0.293)
    stamp(t, v * 0.807, p)
    metal = pitch(1334 + 289 * np.cos(x * 69) * np.exp(-21 * x), x)
    sprung = (sine(821, x) + 0.6 * metal + pitch(532 + 128 * np.sin(x * 56), x)) * np.exp(-31 * x)
    fx(t + 0.009, sprung, v * 0.417, p)
    click(t + 0.091, v * 0.514, p, 0.838)
    percussion(a, "snare1_click", t + 0.103, v * 0.398, p, 0.135, -2)


def lens(t, v=0.19, p=0.24):
    click(t - 0.022, v * 0.51, p, 0.87)
    stamp(t, v * 0.959, p)
    for dt, f1, g in [
        (0, 2456, 1),
        (0.012, 1136, 0.52),
        (0.075, 1864, 0.89),
        (0.11, 1986, 0.23),
        (0.154, 3260, 0.37),
    ]:
        x = clock(0.125)
        fx(
            t + dt,
            np.exp(-93 * x) * (noise(0.125, 334, 13000) + 0.173 * sine(f1, x)),
            v * g,
            p,
            head=0.00023,
        )
    air(t + 0.065, 0.253, v * 0.339, 0.175, 577, 3585, True)


def rails():
    # A passing pair of carriages, with three wheelsets and a softened Doppler brake.
    x = clock(5.27)
    t = 9.592
    u = x / 5.27
    envr = env(
        x,
        (0, 0),
        (0.488, 0.938),
        (1.822, 0.704),
        (2.462, 0.943),
        (3.278, 0.753),
        (4.1, 0.209),
        (5.27, 0),
    )
    pan = 0.59 * np.tanh((x - 2.996) * 1.784)
    for j, (lo, hi, g) in enumerate([(62, 424, 0.102), (96, 151, 0.039), (587, 5931, 0.035)]):
        add(amb, t, noise(5.27, lo, hi) * envr * (0.79 + 0.21 * sine(6.478, x)), g, pan)
    f1 = 104 + 26 * env(
        x, (0, 0), (0.747, 0.57), (2, 1), (2.7, 0.94), (3.311, 0.1), (4.38, -0.56), (5.27, -0.82)
    )
    add(
        amb,
        t,
        (pitch(f1, x) + 0.513 * pitch(f1 * 2, x) + 0.277 * pitch(f1 * 3.009, x)) * envr,
        0.018,
        pan,
    )
    add(
        amb,
        t,
        pitch(987 + 61 * np.sin(2.283 * x) - 123 * pan, x)
        * envr
        * np.exp(-(((x - 3.531) / 0.671) ** 2)),
        0.0063,
        pan,
    )
    for i in range(15):
        u = i / 14
        left = 0.54 * np.tanh((u - 0.771) * 5)
        for j in [0, 0.079]:
            t0 = 9.938 + i * 0.257 + j + r.uniform(-0.007, 0.006)
            v = (
                (0.065 if j == 0 else 0.046)
                * (0.922 + 0.144 * cos(i * pi))
                * (1 - 0.7 * max(0, (u - 0.735) / 0.265))
            )
            stamp(t0, v, left)
            percussion(amb, "wood_click_mp", t0 - 0.019, v * 0.753, left, 0.15, -13)
    air(11.779, 0.536, 0.075, 0.713, 74, 2077)
    air(12.792, 0.796, 0.146, 0.843, 89, 2498)
    bell(9.953, 74, 0.061, -0.346)
    bell(10.164, 81, 0.057, -0.19)
    bell(13.21, 78, 0.043, 0.292)
    bell(13.429, 74, 0.058, 0.321)
    for u in [13.672, 14.292]:
        pop(u, 239, 0.034, 0.181)
        stamp(u + 0.013, 0.051, 0.182)


def bird(t, p=0, v=0.024, dur=0.65, ratio=1):
    x = clock(dur)
    u = x / dur
    f = ratio * env(
        u,
        (0, 776),
        (0.131, 914),
        (0.195, 1172),
        (0.31, 1177),
        (0.427, 1020),
        (0.62, 1012),
        (0.71, 901),
        (1, 625),
    )
    f += 21 * sine(18, x) + 33 * noise(dur, 16, 67)
    w = env(
        u,
        (0, 0),
        (0.07, 0.18),
        (0.192, 0.79),
        (0.227, 0.908),
        (0.32, 1),
        (0.428, 0.438),
        (0.59, 0.49),
        (0.779, 0.21),
        (1, 0),
    )
    y = (
        pitch(f, x)
        + 0.68 * pitch(f * 2, x)
        + 0.316 * pitch(f * 2.991, x)
        + 0.354 * noise(dur, 1186, 8791)
    ) * w
    add(amb, t, y, v, p)
    add(amb, t + 0.138, y, 0.168 * v, -p)


def sea():
    # Layer independent swells, foam, and a soft wind bed. They bridge the cuts.
    d = 10.733
    x = clock(d)
    t = 56.267
    aenv = env(
        x,
        (0, 0),
        (0.671, 0.087),
        (1.25, 0.187),
        (1.707, 0.642),
        (2.485, 0.924),
        (5.45, 1),
        (8.358, 0.889),
        (9.644, 0.663),
        (10.552, 0),
    )
    for pan in [-0.818, 0.792]:
        for lo, hi, v in [
            (55, 197, 0.046),
            (143, 663, 0.059),
            (528, 2030, 0.026),
            (1907, 7388, 0.015),
        ]:
            w = 0.776 + 0.172 * noise(d, 0.237, 1.2, 1) + 0.134 * np.sin(x * 1.881 + hi)
            add(amb, t, noise(d, lo, hi) * w * aenv, v, pan)
    for st, l, pan, amp in [
        (57.3, 4.171, -0.446, 0.9),
        (58.298, 4.46, 0.651, 1),
        (60.81, 4.35, -0.553, 1.19),
        (62.53, 3.884, 0.578, 1.022),
        (64.018, 2.119, -0.211, 0.783),
    ]:
        x = clock(l)
        u = x / l
        amp0 = env(
            u,
            (0, 0),
            (0.147, 0.209),
            (0.305, 0.89),
            (0.415, 0.967),
            (0.617, 0.41),
            (0.948, 0.094),
            (1, 0),
        )
        amp1 = env(
            u,
            (0, 0),
            (0.246, 0.13),
            (0.39, 0.714),
            (0.517, 1),
            (0.721, 0.56),
            (0.953, 0.15),
            (1, 0),
        )
        ripples = 1 + 0.273 * noise(l, 3, 8, 1) + 0.17 * noise(l, 17, 38, 1)
        add(amb, st, noise(l, 88, 651) * amp0 * amp, 0.089, pan)
        add(amb, st, noise(l, 438, 5222) * amp1 * amp * ripples, 0.058, pan)
        add(amb, st, noise(l, 2070, 10307) * amp1**2 * amp * ripples, 0.037, pan)
    for st, p, v, d, k in [
        (58.704, -0.6, 0.011, 0.677, 0.896),
        (59.487, -0.454, 0.006, 0.424, 1.08),
        (60.65, 0.5, 0.012, 0.76, 0.927),
        (61.557, 0.19, 0.0067, 0.411, 1.12),
        (64.778, 0.63, 0.0074, 0.571, 0.91),
    ]:
        bird(st, p, v, d, k)


def compose():
    # Painted eyes and a little mechanical clock.
    click(0.136, 0.059, 0.23, 1.251)
    pop(0.479, 516, 0.035, 0.094)
    air(0.326, 0.73, 0.048, -0.28, 177, 1087)
    for i in range(5):
        percussion(a, "wood_click_pp_1", 1.37 + 0.5 * i, 0.028, 0.624, 0.166, 5 if i % 2 else 1)
    air(1.297, 0.364, 0.041, 0.244, 442, 1980)
    pop(2.769, 378, 0.028, 0.143)
    page(3.684, 0.136, -0.541, 0.452)
    # Hover, click, ticket, stamp
    air(5.252, 0.627, 0.042, 0.578, 166, 2371)
    click(6.208, 0.121, 0.272)
    pop(6.296, 451, 0.052, 0.318)
    bell(6.488, 78, 0.043, 0.32)
    bell(6.651, 81, 0.049, 0.392)
    page(7.702, 0.138, -0.54, 0.563)
    air(7.641, 0.514, 0.079, -0.648, 109, 1127)
    stamp(8.291, 0.118)
    stamp(9.201, 0.197, 0.28)
    air(9.654, 0.363, 0.127, 0.784)
    rails()
    page(15.756, 0.152, 0.6)
    bell(16.266, 83, 0.047, -0.161)
    stamp(17.197, 0.122, 0.22)
    air(17.644, 0.531, 0.081, -0.5)
    bell(18.084, 78, 0.072, -0.291)
    bell(18.202, 81, 0.069, -0.202)
    pop(18.548, 376, 0.062, 0.211)
    click(19.508, 0.128, 0.286)
    air(19.717, 0.624, 0.097, 0.527)
    for i in range(5):
        pop(20.917 + i * 0.117, 315 + i * 68, 0.025 + i * 0.002, -0.624 + 0.094 * i)
    air(22.735, 0.735, 0.091, -0.695, 144, 2247)
    air(23.126, 0.776, 0.079, 0.659, 91, 2150)
    bell(23.291, 76, 0.028, -0.311)
    bell(23.712, 81, 0.038, 0.438)
    air(25.697, 0.511, 0.106, -0.584, 151, 2810)
    for i in range(5):
        click(26.899 + i * 0.126, 0.037, -0.34, 0.721 + 0.11 * i)
    button(27.709, 0.151, 0.28)
    button(28.793, 0.145, 0.277)
    pop(29.032, 473, 0.059, -0.287)
    air(29.664, 0.536, 0.087, -0.321, 133, 2370)
    ring(30.154, 0.082, -0.33)
    air(31.054, 0.638, 0.074, 0.413, 237, 2395)
    # The scanning beep forms the third of the current harmony.
    for i, key in enumerate([86, 90]):
        x = clock(0.084)
        fx(32.372 + i * 0.104, sine(hz(key), x), 0.058 - i * 0.009, 0.218, 0.012, 0.005)
    ring(33.125, 0.047, 0.34)
    page(33.694, 0.107, 0.417, 0.447)
    for i in range(15):
        u = i / 15
        click(
            34.082 + 1.563 * (1 - (1 - u) ** 1.357),
            0.038 + u * 0.014,
            u * 0.764 - 0.382,
            0.66 + u * 0.63,
        )
    stamp(35.569, 0.121, 0.271)
    air(35.811, 0.475, 0.085, 0.387)
    page(36.128, 0.08, 0.33)
    page(37.321, 0.112, 0.394, 0.478)
    stamp(38.042, 0.091, 0.177)
    air(39.67, 0.469, 0.098, 0.562)
    for i in range(4):
        pop(40.11 + 0.181 * i, 285 + i * 92, 0.047, 0.217 + i * 0.092)
    click(41.373, 0.064, -0.294)
    page(42.709, 0.113, -0.602, 0.39)
    for i in range(2):
        page(43.603 + i * 0.84, 0.154, 0.483, 0.608)
    air(45.585, 0.644, 0.126, 0.573, 74, 2127)
    pop(46.174, 318, 0.059, 0.214)
    for j, k in enumerate([83, 86, 90]):
        bell(46.861 + 0.136 * j, k, 0.043, -0.556 + 0.108 * j)
    air(47.574, 0.531, 0.062, -0.469)
    pop(48.172, 637, 0.033, 0.226)
    bell(49.276, 81, 0.032, 0.342)
    page(49.668, 0.115, 0.553, 0.504)
    for j in range(3):
        percussion(a, "wood_click_mp", 51.151 + 0.266 * j, 0.046, 0.17, 0.162, -1 - j)
    click(53.537, 0.102, -0.265)
    page(53.628, 0.124, -0.52, 0.547)
    stamp(54.275, 0.096, 0.22)
    sea()
    lens(57.937, 0.137, -0.197)
    lens(61.427, 0.113, 0.242)
    air(65.643, 0.527, 0.084, -0.472)
    page(65.762, 0.103, 0.421)
    stamp(66.416, 0.083, -0.29)
    bell(67.754, 81, 0.037, -0.231)
    bell(68.044, 86, 0.034, -0.129)
    pop(69.639, 587, 0.024, -0.21)
    room(a, 0.158, 0.715)
    room(amb, 0.202, 1.266)
    y = filt(a + amb, 46, 16200)
    write("effects", y)


if __name__ == "__main__":
    from math import cos

    compose()
