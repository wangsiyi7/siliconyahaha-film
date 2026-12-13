"""Narration, caption conform, and two stereo mixes for the 72-second film."""

from room import *
from listen import raw_read
import subprocess, re


def timestamp(t):
    f = round(t * 1000)
    return f"{f // 3600000:02}:{f // 60000 % 60:02}:{f // 1000 % 60:02},{f % 1000:03}"


def subs(cues):
    srt = "\n\n".join(
        f"{i + 1}\n{timestamp(x['start'])} --> {timestamp(x['end'])}\n{x['caption']}"
        for i, x in enumerate(cues)
    )
    put(OUT / "SiliconYahaha.zh-CN.srt", "\ufeff" + srt + "\n")
    put(AUDIO / "cues.json", json.dumps(cues, indent=2, ensure_ascii=False))


def narration():
    out = audio()
    duck = np.zeros(len(out), dtype="float32")
    cuts = []
    lines = json.loads(safe(AUDIO / "v1/lines.json").read_text("utf8"))
    for i, line in enumerate(lines):
        data = raw_read(i)
        buf = sig.resample_poly(data, 2, 1).astype("float32")
        buf = filt(buf, 92, 11278)
        buf -= 0.108 * filt(buf, 2480, 4610) + 0.083 * filt(buf, 6321, 9910)
        # Medium-speed RMS leveling, leaving the consonant attacks audible.
        dyn = np.sqrt(np.maximum(0, uniform_filter1d(buf * buf, n(0.135), mode="constant")))
        ref = np.percentile(dyn, 73)
        gain = np.clip((ref / (dyn + 1e-5)) ** 0.413, 0.628, 1.34)
        buf *= uniform_filter1d(gain, n(0.053))
        buf *= 0.135 / max(1e-5, rms(buf))
        buf = 0.703 * np.tanh(buf / 0.703)
        start = line["start"]
        end = start + len(buf) / S
        time0 = max(start - 0.063, 0)
        time1 = min(line["limit"], end + 0.241)
        caption = line["caption"]
        cuts.append(
            dict(
                start=round(time0, 3),
                end=round(time1, 3),
                voice_start=start,
                voice_end=round(end, 3),
                caption=caption,
            )
        )
        add(out, start, buf)
        duck[n(start - 0.076) : n(end + 0.021)] = 1
    subs(cuts)
    duck = uniform_filter1d(duck, n(0.309))
    duck = uniform_filter1d(duck, n(0.13))
    room(out, 0.053, 0.423, 0.38, 0.26)
    write("voice", out)
    return out, duck


def read(name):
    return sf.read(str(safe(AUDIO / (name + ".wav"))), dtype="float32")[0]


def measure(path):
    rr = subprocess.run(
        [
            FF,
            "-nostdin",
            "-hide_banner",
            "-nostats",
            "-i",
            str(path),
            "-filter:a",
            "ebur128=peak=true:framelog=verbose",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        encoding="utf8",
        errors="replace",
        check=True,
    )
    text = rr.stderr.split("Summary:")[-1]
    val = {k: float(re.search(k + r":\s*(-?[\d.]+)", text)[1]) for k in ["I", "LRA", "Peak"]}
    print(path.name, val, flush=True)
    return val


def limit(data, threshold=0.794):
    peak = np.max(abs(data), axis=1)
    window = maximum_filter1d(peak, n(0.046))
    gain = np.minimum(1, threshold / (window + 1e-9))
    gain = uniform_filter1d(gain, n(0.026))
    data *= gain[:, None]
    return data


def master(file, src, lufs=-15.6):
    p = safe(AUDIO / (file + ".wav"))
    audio_gate(src, [(0, 0), (0.028, 1), (len(src) / S - 0.079, 1), (len(src) / S - 0.006, 0)])
    sf.write(p, src, S, subtype="FLOAT")
    vals = measure(p)
    for i in range(2):
        gain = db(lufs - vals["I"])
        out = limit(src * gain)
        sf.write(p, out, S, subtype="PCM_24")
        vals = measure(p)
        if abs(vals["I"] - lufs) < 0.4:
            break
        src = out
    return vals


def mix():
    vo, duck = narration()
    m = read("music")
    fx = read("effects")
    # Instrumental master retains the same edits and sound effects.
    m *= 0.102 / rms(m)
    fx *= 0.027 / rms(fx)
    no_vo = m + fx
    full = vo * 1.04 + m * (0.94 - 0.476 * duck[:, None]) + fx * (1 - 0.24 * duck[:, None])
    # Ease down the train bed just before the voice handoff. Let the harbour breathe.
    report = {}
    report["Mandarin"] = master("mandarin", full, -15.55)
    report["No voice"] = master("instrumental", no_vo, -16.21)
    report["Music"] = master("soundtrack", m, -16.49)
    put("audio/measurements.json", json.dumps(report, indent=2))


if __name__ == "__main__":
    mix()
