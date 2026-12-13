"""《一张去海边的票》. Original score for the short film. D major, 120 BPM.
Each row is one four-beat bar; lead positions are swung eighths. All performance
data below are written for the edit. No time stretching or external music bed.
"""

from room import *

R = random.Random(335)
P = audio()
B = audio()
K = audio()
# cell: bass, exposed notes for piano and supporting parts
chords = {
    "D": ("D2", "A3 C#4 E4 F#4"),
    "D6": ("D2", "A3 B3 E4 F#4"),
    "D9": ("D2", "A3 C4 E4 F#4"),
    "G": ("G2", "B3 D4 F#4 A4"),
    "G6": ("G2", "B3 D4 E4 A4"),
    "Gm": ("G2", "A#3 D4 E4 A4"),
    "F": ("F#2", "A3 C#4 E4 A4"),
    "F7": ("F#2", "A#3 C#4 E4 G#4"),
    "Bm": ("B2", "A3 D4 F#4 A4"),
    "Bm9": ("B2", "A3 C#4 D4 F#4"),
    "A": ("A2", "G3 C#4 E4 B4"),
    "A6": ("A2", "A3 C#4 F#4 B4"),
    "As": ("A2", "G3 B3 D4 E4"),
    "Em": ("E2", "G3 B3 D4 F#4"),
    "Em7": ("E2", "B3 D4 G4 B4"),
    "C": ("C3", "B3 D4 E4 G4"),
    "A#": ("A#2", "G3 A#3 C#4 E4"),
    "E7": ("E2", "G#3 B3 D4 F#4"),
    "DF": ("F#2", "A3 D4 E4 A4"),
    "Da": ("A2", "A3 D4 E4 F#4"),
    "Gf": ("F#2", "G3 B3 D4 A4"),
    "End": ("D2", "A3 D4 E4 F#4 B4"),
}
# A music-box leap becomes the little train's refrain. It opens up at the coast.
bars = [
    ("D6", "0:F#4 1:A4 2:D5 4:B4 6:A4"),
    ("G", "0:B4 1:A4 2:F#4 4:D4 6:E4 7:F#4"),
    ("D", "0:A4 2:F#4 3:E4 5:D4 6:A4"),
    ("Em A", "0:G4 1:F#4 2:E4 4:C#4 5:E4 7:A4"),
    ("D", "0:F#4 1:A4 2:D5 4:E5 5:D5 6:A4"),
    ("G6", "0:B4 1:A4 3:D5 4:E5 6:B4"),
    ("F7", "0:A#4 2:C#5 3:E5 4:F#5 6:E5"),
    ("Bm", "0:D5 1:C#5 2:B4 4:F#4 5:A4 7:B4"),
    ("Em", "0:G4 1:B4 2:D5 4:E5 5:D5 6:B4"),
    ("As A", "0:A4 3:E4 5:G4 6:C#5"),
    ("D", "0:F#4 1:A4 2:D5 5:B4 6:A4"),
    ("G", "0:B4 2:A4 3:F#4 4:D4 6:F#4"),
    ("DF", "0:A4 1:F#4 2:E4 4:D4 5:E4 7:A4"),
    ("Em A", "0:B4 1:G4 3:E4 4:G4 5:E4 7:C#4"),
    ("F F7", "0:C#5 3:A4 4:A#4 6:C#5"),
    ("Bm", "0:D5 1:B4 2:A4 3:F#4 5:A4 6:B4"),
    ("Em A", "0:G4 2:B4 3:D5 5:C#5 6:A4"),
    ("G", "0:D5 1:E5 2:F#5 4:A5 6:F#5 7:E5"),
    ("F", "0:C#5 2:A4 3:F#4 4:A4 5:C#5 7:E5"),
    ("Bm9", "0:D5 1:C#5 2:A4 3:F#4 4:D4 6:F#4 7:A4"),
    ("Em7", "0:B4 1:A4 2:G4 4:E4 6:D4 7:E4"),
    ("A6 A", "0:F#4 2:A4 4:B4 5:C#5 6:E5"),
    ("D D9", "0:D5 1:A4 2:F#4 4:E4 5:F#4 7:A4"),
    ("G6", "0:B4 1:D5 2:E5 3:B4 5:A4 6:G4"),
    ("Gm", "0:A#4 1:A4 3:G4 4:E4 6:D4 7:A4"),
    ("DF", "0:F#4 1:A4 2:D5 4:A4 6:F#4"),
    ("Bm9", "0:E4 1:F#4 2:A4 4:D4 6:C#4"),
    ("Em", "0:B3 2:D4 4:G4 5:F#4 6:E4"),
    ("As A", "0:D4 2:E4 4:A4 7:C#5"),
    ("G", "0:D5 2:A4 4:B4 7:F#4"),
    ("Gm", "0:G4 3:A4 4:A#4 6:D5"),
    ("DF", "0:A4 2:F#4 4:D4 5:E4 6:F#4"),
    ("Em A", "0:B4 1:A4 2:G4 3:E4 4:C#5 6:A4"),
    ("D6", "0:F#4 1:A4 2:D5 5:B4 6:A4"),
    ("G A", "0:B4 1:A4 2:F#4 4:E4 5:C#4 7:A4"),
    ("End", "0:D5 2:A4 3:D5"),
]
assert len(bars) == 36


def jitter(t, spread=0.006):
    return t + R.uniform(-spread, spread)


def line(g, t, k, d, v, p, opt=0, **kw):
    play(P, g, jitter(t, 0.0049), k, d, v * R.uniform(0.912, 1.046), p, opt, **kw)


def bell(t, m, v=1):
    line("glock", t, m + 12, 1.316, 0.031 * v, 0.32)
    line("harp", t + 0.012, m, 0.944, 0.128 * v, -0.185)


def part(i, bar):
    t = i * 2.0
    intro = i in (0, 1)
    port = i in (29, 30, 31, 32)
    rest = i in (8, 9, 25, 26, 27, 28)
    lift = i in (4, 5, 6, 7, 17, 18, 19, 20, 21, 22, 23, 24, 33, 34)
    turn = i in (12, 13, 14, 15, 16)
    last = i == 35
    amp = 1.04 if lift else 0.8 if intro else 0.86 if rest else 1.0
    options = bar[0].split()
    d = 2 / len(options)
    for j, c in enumerate(options):
        u = t + j * d
        k, voicing = chords[c]
        notes = list(map(N, voicing.split()))
        base = N(k)
        if base >= 46:
            base -= 12
        # Piano comping. A small strum follows the low string.
        if port or intro or rest or last:
            for z, m in enumerate(notes):
                line(
                    "keys",
                    u + z * (0.025 if last else 0.019),
                    m,
                    min(2.36, d * 1.07),
                    (0.098 if port or last else 0.068) * amp,
                    -0.26 + z * 0.1,
                )
            line("keys", u, base, d * 1.08, 0.116, 0.045)
            if i > 0 and not last:
                for z, m in enumerate([notes[0], notes[1], notes[2], notes[-1]]):
                    if z * 0.25 + 0.21 >= d:
                        break
                    line("harp", u + 0.252 + 0.238 * z, m, 0.84, 0.049 if port else 0.058, 0.33)
        else:
            for beat, vv in (
                [(0, 0.8), (0.765, 1), (1.25, 0.735)] if d > 1 else [(0, 0.94), (0.519, 0.72)]
            ):
                for z, m in enumerate(notes):
                    if (z == 1 and beat != 0) or (beat == 0 and z == 3):
                        continue
                    line(
                        "keys",
                        u + beat + 0.008 * z,
                        m,
                        0.388 if beat else 0.561,
                        (0.060 if not turn else 0.050) * vv * amp,
                        -0.3 + 0.05 * z,
                    )
            line("keys", u, base + 12, 0.65, 0.079, -0.21)
            if i not in (2, 3, 16):
                for q in range(round(2 * d)):
                    mt = notes[(q + 1) % 4]
                    line(
                        "cello",
                        u + 0.245 + q * 0.5,
                        mt - 12 if q % 2 == 0 else mt,
                        0.29,
                        0.068 * (1 - 0.102 * (q % 2)),
                        0.345,
                    )
        if i in (0, 28):
            continue
        # Upright bass. Blend in a lightly saturated, center-panned fundamental.
        pulse = (
            [(0, base, 1)]
            if port or last or i in (1, 9, 27)
            else [
                (0, base, 1),
                (0.767, base + 7, 0.47),
                (1.0, base + 7 if base < 41 else base - 5, 0.75),
                (1.767, base + 12, 0.48),
            ]
            if d == 2 and lift
            else [(0, base, 1), (1.0, base - 5 if base >= 41 else base + 7, 0.78)]
            if d == 2
            else [(0, base, 1)]
        )
        for z, (off, note, force) in enumerate(pulse):
            length = pulse[z + 1][0] - off if z + 1 < len(pulse) else d - off
            l = min(length * 0.98, 1.7 if port or last else 0.701)
            v = (0.154 if not intro and not rest else 0.128) * force
            play(B, "bass", jitter(u + off, 0.006), note, l + 0.041, v, 0)
            tm = clock(l + 0.027)
            yy = np.tanh(sine(hz(note), tm) * 1.12 + 0.185 * sine(2 * hz(note), tm))
            add(B, u + off, fade(yy * np.exp(-2.87 * tm), 0.017, min(l * 0.35, 0.16)), v * 0.713)
        if i in (4, 5, 6, 7, 17, 18, 19, 20, 21, 22, 24, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35):
            vol = 0.052 if port else 0.038 if i != 28 else 0.022
            for z, m in enumerate([notes[1], notes[-1]]):
                line(
                    "strings",
                    u - 0.028 + z * 0.069,
                    m,
                    d + 0.199,
                    vol * (1 if z else 0.87),
                    -0.58 if z else 0.49,
                    att=0.331,
                    rel=0.362,
                )
    # Fine timing offsets become audible at the syncopated eighths.
    a = [
        (int(k) * 0.25 + int(k) % 2 * 0.017, N(w))
        for k, w in (h.split(":") for h in bar[1].split())
    ]
    for j, (off, m) in enumerate(a):
        dur = a[j + 1][0] - off if j + 1 < len(a) else 2 - off
        force = (0.84 if j % 2 else 1) * (0.855 if dur < 0.28 else 1.02)
        if i in (2, 3, 4, 5, 6, 7, 8, 13, 14, 15, 16, 20, 21, 22, 23, 24):
            line("marimba", t + off, m, min(0.583, dur + 0.152), force * 0.137, 0.118)
            line("keys", t + off + 0.004, m, dur + 0.174, force * 0.092, -0.09, 1)
            if i in (4, 5, 7, 13, 15, 21, 23) and j % 3 == 0:
                line("harp", t + off + 0.013, m + 12, 0.573, force * 0.05, -0.21)
        elif port:
            line("keys", t + off, m, dur + 0.534, force * 0.148, -0.148)
            if i == 30 or (i in (29, 31) and j % 2 == 0):
                line(
                    "flute",
                    t + off - 0.036,
                    m,
                    dur + 0.114,
                    force * 0.078,
                    0.316,
                    att=0.096,
                    rel=0.131,
                )
            if j == 0:
                line("harp", t + off + 0.025, m + 12, 0.947, force * 0.054, 0.221)
        else:
            line("keys", t + off, m, dur + 0.338, force * 0.127, -0.086, 1 if i == 33 else 0)
            line("harp", t + off + 0.006, m, dur + 0.327, force * 0.109, 0.177)
            if i in (10, 11, 12, 17, 18, 19, 33, 34):
                line("marimba", t + off, m, 0.457, force * 0.096, 0.145)
            if (i, j) in (
                (0, 2),
                (1, 0),
                (8, 3),
                (9, 3),
                (10, 2),
                (12, 2),
                (17, 0),
                (17, 3),
                (19, 0),
                (25, 2),
                (28, 2),
                (33, 2),
                (34, 0),
                (35, 0),
                (35, 2),
            ):
                line("glock", t + off, m + 12, 1.147, 0.029 if j else 0.021, 0.412)
    if i in (2, 4, 7, 11, 15, 17, 19, 22, 24, 28, 32, 34):
        # A short conversation between harp and the lead.
        _, v = chords[options[-1]]
        seq = list(map(N, v.split()))
        for k, m in enumerate([seq[0], seq[2], seq[-1]]):
            line("harp", t + 1.636 + k * 0.12, m + 12, 0.451, 0.04 + 0.007 * k, -0.351)
    if last:
        for k, m in enumerate(["D3", "A3", "D4", "F#4", "A4", "B4", "D5", "F#5", "A5"]):
            line("harp", 70.017 + k * 0.081, m, 1.42, 0.122 - k * 0.006, -0.5 + k * 0.1)
    if i in (0, 1, 9, 27, 28, 29, 30, 31, 35):
        return
    # Small jazz kit with muted kick drum and a separate brushed side stick.
    levelK = 0.79 if i in (8, 25, 26, 32) else 0.93 if i in (2, 3, 10, 11, 12) else 1.0
    for st in (
        [0, 1, 1.752]
        if i in (3, 7, 14, 16, 21, 23)
        else [0, 0.757, 1.246]
        if i in (5, 13, 15, 19, 24)
        else [0, 1]
    ):
        x = clock(0.297)
        thump = pitch(62 + 83 * np.exp(-34 * x), x) * np.exp(-16 * x)
        body = np.tanh(thump * 1.31) + noise(0.297, 228, 2450) * np.exp(-78 * x) * 0.26
        add(K, jitter(t + st, 0.002), fade(body, 0.00054), (0.156 if not st else 0.115) * levelK)
    for b in [0.5, 1.5]:
        u = jitter(t + b + 0.007)
        percussion(K, "snare1_click", u, 0.095 * levelK, 0.21, 0.241, tune=-1)
        percussion(K, "snare1_pp_1", u + 0.005, 0.11 * levelK, -0.25, 0.278, tune=1)
        if lift:
            percussion(K, "snare1_nosnare_mp_1", u + 0.002, 0.082 * levelK, 0.12, 0.271)
    for b in range(8):
        u = jitter(t + b * 0.25 + 0.018 * (b % 2))
        if b % 2 == 0 and rest:
            continue
        percussion(
            K,
            "shake" + str(R.randint(1, 4)),
            u - 0.012,
            (0.045 if b % 2 else 0.024) * levelK * R.uniform(0.8, 1.02),
            -0.48,
            0.211,
            tune=R.choice([-1, 0, 1]),
        )
        if b % 2:
            play(K, "kit", u, "maraca" + str(1 if b % 4 == 1 else 3), 0.13, 0.025 * levelK, 0.535)
    if i in (4, 5, 6, 7, 14, 15, 17, 19, 20, 21, 23, 24, 33, 34):
        for b in (1, 4, 5, 7):
            percussion(
                K,
                "HighBongo1" if b % 3 else "LowBongo1",
                jitter(t + 0.252 * b),
                0.035 if b % 2 == 0 else 0.05,
                0.419,
                0.279,
                tune=-3,
            )
    if i in (3, 7, 16, 19, 22, 24, 34):
        for b in (0, 1, 2):
            percussion(
                K,
                ["snare1_pp_1", "HighBongo2", "LowBongo1"][b],
                t + 1.629 + 0.122 * b,
                0.051 + 0.018 * b,
                0.31 - 0.31 * b,
                0.255,
                -b * 2,
            )
    if i in (4, 10, 17, 23, 33):
        percussion(K, "tambourine_down_2", t, 0.081, 0.22, 0.713, -3)


def compose():
    for i, b in enumerate(bars):
        part(i, b)
        if i % 6 == 5:
            print("Music", i + 1, flush=True)
    room(P, 0.254, 1.394, 0.78, 0.184)
    room(K, 0.102, 0.762, 0.674, 0.27)
    # Intentional breath for the shutter and the first swell of surf.
    audio_gate(
        P,
        [
            (0, 0.9),
            (1.08, 0.84),
            (2.9, 0.967),
            (8, 0.93),
            (15.94, 0.97),
            (18, 0.882),
            (20, 1),
            (39, 1),
            (49.94, 0.92),
            (50.3, 0.85),
            (56, 0.924),
            (57.88, 0.423),
            (58.12, 0.727),
            (59.8, 1),
            (65.88, 0.883),
            (66, 1.03),
            (70.67, 1),
            (71.28, 0.729),
            (71.977, 0),
        ],
    )
    audio_gate(B, [(0, 1), (56, 1), (58, 0.81), (60, 0.882), (66, 1), (70.75, 0.932), (71.93, 0)])
    audio_gate(
        K, [(0, 1), (52, 1), (53.37, 0.89), (54, 0.12), (63.88, 0.06), (64, 0.57), (66, 1), (70, 1)]
    )
    x = P * 0.97 + B * 0.998 + K * 0.916
    x = filt(x, 32, 17800)
    # Transparent peak control, with attacks left intact.
    m = maximum_filter1d(np.max(abs(x), axis=1), n(0.091))
    ctrl = uniform_filter1d(np.power(np.minimum(1, 0.58 / (m + 1e-7)), 0.57), n(0.055))
    x *= ctrl[:, None]
    write("music", x)


if __name__ == "__main__":
    compose()
