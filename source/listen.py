from paths import *
import soundfile as sf
import numpy as np
import json


def raw_read(n, base="v1"):
    wav = safe(AUDIO / base / ("%02d.mp3" % n))
    data, srate = sf.read(wav, dtype="float32")
    assert srate == 24000
    if data.ndim == 2:
        data = data.mean(axis=1)
    peak = np.abs(data).max()
    ids = np.where(np.abs(data) > peak * 0.007)[0]
    buf = data[max(0, ids[0] - 930) : ids[-1] + 2294]
    if len(buf) > 400:
        buf[-400:] *= np.linspace(1, 0, 400)
    return buf


def listen(base="v1"):
    lines = json.loads(safe(AUDIO / base / "lines.json").read_text("utf8"))
    data = []
    for j, q in enumerate(lines):
        buf = raw_read(j, base)
        actual = len(buf) / 24000
        avail = q["limit"] - q["start"]
        print(j, q["caption"], round(actual, 3), round(avail, 3), round(actual / avail, 3))
        data.extend([buf, np.zeros(4700, dtype=np.float32)])
        if j in [5, 12, len(lines) - 1]:
            sf.write(safe(PRE / f"{base}-{j}.wav"), np.concatenate(data), 24000)
            data = []


if __name__ == "__main__":
    listen()
