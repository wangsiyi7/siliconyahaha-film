from paths import *
import numpy as np, json, re, math
import soundfile as sf
from scipy.signal import find_peaks


def idnote(s):
    name, octave = s[:-1], int(s[-1])
    return 12 * (octave + 1) + "C C# D D# E F F# G G# A A# B".split().index(name)


def hz(k):
    return 440 * 2 ** ((k - 69) / 12)


def collect():
    res = {}
    for grp in sorted((ASSET / "vsco").iterdir()):
        if not grp.is_dir():
            continue
        record = []
        for f in sorted(grp.glob("*.wav")):
            x, sr = sf.read(f, dtype="float32")
            if x.ndim > 1:
                x = x.mean(axis=1)
            x /= np.max(np.abs(x))
            ins = grp.name
            pk = np.where(abs(x) > 0.05)[0][0]
            start = max(0, pk - int(0.01 * sr))
            if ins == "kit":
                record.append([f.name, round(start / sr, 4)])
                continue
            name = re.findall("_([A-G]#?[0-9])", f.stem)[0]
            key = idnote(name)
            part = x[start + int(0.04 * sr) : start + int(1.01 * sr)]
            spectrum = abs(np.fft.rfft(part * np.hanning(len(part)), n=131072))
            ids = find_peaks(spectrum, distance=12, height=spectrum.max() * 0.046)[0]
            peaks = sorted(ids, key=lambda i: -spectrum[i])
            notes = [round(69 + 12 * math.log2(sr * k / 131072 / 440), 2) for k in peaks[:14]]
            diffs = [
                j - key
                for j in notes
                if j >= key - 12.6 and abs((j - key) / 12 - round((j - key) / 12)) < 0.076
            ]
            record.append(
                [
                    f.name,
                    key,
                    round(start / sr, 4),
                    notes[:4],
                    round(min(diffs), 2) if diffs else None,
                ]
            )
        print(
            grp.name,
            len(record),
            " ".join(str(r[1]) + ":" + str(r[-1]) for r in record) if grp.name != "kit" else "",
        )
        res[grp.name] = record
    put("assets/tuning.json", json.dumps(res, indent=2))


if __name__ == "__main__":
    collect()
