"""Virtual recording room, 48 kHz. Sampled instruments plus original physical gestures."""

from paths import *
from tuning import idnote as N, hz
import numpy as np, math, json, soundfile as sf, random
from functools import lru_cache
from scipy import signal as sig
from scipy.ndimage import maximum_filter1d, uniform_filter1d

S = 48000
DURATION = 72
rng = np.random.default_rng(1748)
random.seed(1748)
pi = np.pi


def n(t):
    return int(round(t * S))


def clock(t):
    return np.arange(n(t), dtype="float32") / S


def audio(t=72):
    return np.zeros((n(t), 2), "float32")


def curve(x, **kw):
    return np.interp(x, list(kw.keys()), list(kw.values())).astype("float32")


def env(times, *points):
    a, b = zip(*points)
    return np.interp(times, a, b).astype("float32")


def db(a):
    return 10 ** (a / 20)


def level(v):
    return 20 * np.log10(max(1e-8, float(v)))


def rms(x):
    return np.sqrt(np.mean(x * x))


def van(x, a, b, v):
    y = np.clip((x - a) / (b - a), 0, 1)
    return y * y * (3 - 2 * y) * v


def fade(x, att=0.001, rel=0.015):
    a = min(n(att), len(x))
    r = min(n(rel), len(x))
    if a:
        x[:a] *= np.linspace(0, 1, a, dtype="float32") ** 1.18
    if r:
        x[-r:] *= np.linspace(1, 0, r, dtype="float32") ** 1.23
    return x


def filt(x, lo=0, hi=0, order=2, sr=S):
    if lo and hi:
        ft = "bandpass"
        freq = [lo, hi]
    elif lo:
        ft = "highpass"
        freq = lo
    elif hi:
        ft = "lowpass"
        freq = hi
    else:
        return x
    return sig.sosfilt(
        sig.butter(order, freq, fs=sr, btype=ft, output="sos").astype(
            "float64" if 0 < lo < 20 else "float32"
        ),
        x,
        axis=0,
    ).astype("float32")


def normalize(x):
    p = np.max(np.abs(x))
    return x / max(p, 1e-8)


def noise(dur, lo, hi, poles=2):
    return normalize(filt(rng.standard_normal(n(dur), dtype=np.float32), lo, hi, poles))


def sine(f, t):
    return np.sin(2 * pi * f * t)


def pitch(f, t):
    return np.sin(np.cumsum((2 * pi / S) * np.broadcast_to(f, t.shape), dtype="float64")).astype(
        "float32"
    )


def add(m, t, x, amp=1.0, pan=0.0):
    start = n(t)
    a = max(0, start)
    b = min(len(m), start + len(x))
    if b <= a:
        return
    src = slice(a - start, b - start)
    if isinstance(pan, np.ndarray):
        pan = pan[src]
    if isinstance(amp, np.ndarray):
        amp = amp[src]
    if x.ndim == 1:
        if isinstance(pan, np.ndarray):
            g1, g2 = np.sqrt(1 - pan), np.sqrt(1 + pan)
        else:
            g1, g2 = math.sqrt(1 - pan), math.sqrt(1 + pan)
        m[a:b, 0] += x[src] * (amp * g1)
        m[a:b, 1] += x[src] * (amp * g2)
    else:
        m[a:b, 0] += x[src, 0] * (amp * math.sqrt(1 - pan))
        m[a:b, 1] += x[src, 1] * (amp * math.sqrt(1 + pan))


def scale(x, target):
    return x * (target / max(float(np.max(np.abs(x))), 1e-8))


def room(d, amount=0.205, rt=1.21, early=0.82, width=0.21):
    # A pair of uncorrelated tails, with early reflections and damped highs.
    dur = rt * 0.775
    for channel in (0, 1):
        x = d[:, channel].copy()
        y = (1 - width) * x + width * d[:, 1 - channel]
        t = clock(dur)
        kernel = noise(dur, 168, 6970, 1) * np.exp(-6.86 * t / rt)
        kernel *= np.clip((t - 0.020) / 0.029, 0, 1)
        kernel = kernel / (np.linalg.norm(kernel) + 1e-9)
        wet = sig.oaconvolve(y, kernel)[: len(y)]
        for i, delay in enumerate([0.0181, 0.0243, 0.0361, 0.0549, 0.0834, 0.1238, 0.2137, 0.2738]):
            shift = n(delay * (1.05 if channel == (i % 2) else 0.924))
            wet[shift:] += (
                y[:-shift] * early * ([0.56, -0.48, 0.31, 0.29, -0.25, 0.18, -0.14, 0.09][i])
            )
        d[:, channel] += filt(wet, 150, 8350) * amount
    return d


def write(stem, data):
    peak = float(np.max(np.abs(data)))
    assert np.isfinite(peak) and peak > 1e-5, stem
    print(stem, "peak", round(level(peak), 2), "rms", round(level(rms(data)), 2), flush=True)
    p = safe(AUDIO / (stem + ".wav"))
    sf.write(str(p), data, S, subtype="FLOAT")
    return p


tuning = json.loads(safe(ASSET / "tuning.json").read_text("utf8"))


@lru_cache(maxsize=80)
def source(g, file):
    y, sr = sf.read(str(safe(ASSET / "vsco" / g / file)), dtype="float32")
    if y.ndim == 2:
        y = y.mean(axis=1)
    y = filt(y, 24 if g == "bass" else 35 if g in ["keys", "cello"] else 62, 0, 2, sr)
    return y, sr


@lru_cache(maxsize=200)
def timbre(instrument, key, forte=0):
    g = instrument
    names = tuning[g]
    if g == "kit":
        file, onset = next((f, s) for f, s in names if f == key + ".wav")
        diff = forte
    else:
        if g == "keys":
            names = [r for r in names if ("_f_" if forte == 1 else "_pp_") in r[0]]
        if g == "cello":
            names = [r for r in names if 30 <= r[1] <= 59]
        if g == "bass":
            names = [r for r in names if r[1] in (18, 19, 22, 24, 26, 28, 30, 32, 33, 37, 40, 47)]
        if g == "strings":
            names = [r for r in names if r[1] >= 50]
        names = [r for r in names if not r[0].endswith("_1_2.wav")]
        octave = 0 if g in ["keys", "harp"] else 12
        file, note, onset, peaks, _ = min(names, key=lambda r: abs(r[1] + octave - key))
        correction = {
            "harp": -0.07,
            "keys": -0.025,
            "flute": 0.02,
            "glock": 0.1,
            "bass": {
                18: -0.08,
                19: -0.19,
                22: -0.12,
                24: -0.19,
                26: 0.06,
                28: -0.14,
                30: -0.06,
                32: -0.2,
                33: 0.23,
                47: -0.12,
            }.get(note, 0),
        }.get(g, 0)
        diff = key - (note + octave + correction)
    x, sr = source(g, file)
    x = x[int(onset * sr) : int((onset + 3.3) * sr)]
    step = sr / S * 2 ** (diff / 12)
    # Four-point interpolation preserves the upper transients.
    pos = np.arange(1, len(x) - 3, step, dtype="float64")[: n(3.1)]
    i = pos.astype("int32")
    u = (pos - i).astype("float32")
    x0 = x[i - 1]
    x1 = x[i]
    x2 = x[i + 1]
    x3 = x[i + 2]
    a = x2 - x0
    b = 2 * x0 - 5 * x1 + 4 * x2 - x3
    c = 3 * (x1 - x2) + x3 - x0
    y = x1 + 0.5 * u * (a + u * (b + u * c))
    if g in ("flute", "strings"):
        y = filt(y, 203, 7500)
    if g == "bass":
        y = filt(y, 30, 3850)
    if g == "keys":
        y = filt(y, 54, 10400)
    span = min(n(0.027), len(y))
    power = np.sqrt(np.max(uniform_filter1d(y * y, span, mode="constant")))
    denom = max(power * 3.1, abs(y).max() * 0.52)
    return (y / max(denom, 1e-8)).copy()


def play(buf, g, t, key, dur, amp, pan=0, forte=0, att=None, rel=None):
    if isinstance(key, str) and g != "kit":
        key = N(key)
    sample = timbre(g, key, forte)
    if att is None:
        att = {"bass": 0.0017, "strings": 0.135, "flute": 0.038, "marimba": 0.0015}.get(g, 0.00075)
    if rel is None:
        rel = min(
            dur * 0.48,
            {
                "keys": 0.157,
                "harp": 0.142,
                "bass": 0.088,
                "cello": 0.102,
                "marimba": 0.101,
                "glock": 0.284,
                "strings": 0.267,
                "flute": 0.096,
            }.get(g, 0.044),
        )
    signal = fade(sample[: n(dur)].copy(), att, rel)
    add(buf, t, signal, amp, pan)


def percussion(buf, key, t, vol, pan=0, dur=0.34, tune=0):
    play(buf, "kit", t, key, dur, vol, pan, forte=tune)


def audio_gate(data, points):
    x = np.arange(len(data), dtype="float32") / S
    v = env(x, *points)
    data *= v[:, None] if data.ndim > 1 else v
