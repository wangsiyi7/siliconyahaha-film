"""A portable VSE edit. Print the actual stereo mix to three, time-aligned master stems."""

from mix import read, n, raw_read, rms, sig, uniform_filter1d, db
from paths import *
import json, soundfile as sf, numpy as np, shutil, subprocess, hashlib

package = folder("edit")
media = folder(package / "media")


def file(name):
    return safe(media / name)


def separate():
    curves = json.loads(safe(AUDIO / "cues.json").read_text("utf8"))
    total = 72 * 48000
    duck = np.zeros(total, dtype=np.float32)
    for i, line in enumerate(curves):
        start = line["voice_start"]
        end = start + len(raw_read(i)) / 24000
        duck[n(start - 0.076) : n(end + 0.021)] = 1
    duck = uniform_filter1d(uniform_filter1d(duck, n(0.309)), n(0.13))
    voice = read("voice")
    voice *= 1.04
    band = read("music")
    band *= 0.102 / rms(band)
    band *= 0.94 - 0.476 * duck[:, None]
    foley = read("effects")
    foley *= 0.027 / rms(foley)
    foley *= 1 - 0.24 * duck[:, None]
    # The same master gain is applied to both channels and to all contributions.
    # Recover it from the 24-bit reference so the silence, fades and soft limiter survive.
    ref = read("mandarin")
    y = voice + band + foley
    gain = (y[:, 0] * ref[:, 0] + y[:, 1] * ref[:, 1]) / np.maximum(
        1.0e-12, y[:, 0] * y[:, 0] + y[:, 1] * y[:, 1]
    )
    gain = np.maximum(0, np.minimum(gain, 2))
    del y, duck
    recon = np.zeros_like(ref, dtype=np.float64)
    report = {"length_samples": total, "rate": 48000, "tracks": {}}
    for name, x in [("01-score.wav", band), ("02-foley.wav", foley), ("03-narration.wav", voice)]:
        x *= gain[:, None]
        pk = float(np.max(np.abs(x)))
        assert pk < 1 and x.shape == ref.shape and np.isfinite(pk)
        sf.write(file(name), x, 48000, subtype="PCM_24")
        recon += sf.read(file(name), dtype="float64")[0]
        report["tracks"][name] = dict(peak=round(pk, 6), rms=round(float(rms(x)), 6))
    diff = recon - ref
    report["peak_residual"] = float(np.abs(diff).max())
    report["rms_dbfs"] = round(20 * np.log10(float(rms(diff)) + 1e-18), 2)
    print("Stems", report, flush=True)
    assert report["rms_dbfs"] < -122 and report["peak_residual"] < 1e-5
    put("preview/quality/stems.json", json.dumps(report, indent=2))


def picture():
    source = safe(OUT / "SiliconYahaha-Music.mp4")
    movie = file("04-picture.mp4")
    subprocess.run(
        [
            FF,
            "-v",
            "error",
            "-nostdin",
            "-y",
            "-i",
            str(source),
            "-map",
            "0:v:0",
            "-an",
            "-vcodec",
            "copy",
            "-map_metadata",
            "-1",
            "-movflags",
            "+faststart",
            str(movie),
        ],
        check=True,
    )
    shutil.copyfile(safe("tmp/edit/band.mov"), file("05-subtitles.mov"))
    shutil.copyfile(safe(OUT / "SiliconYahaha.zh-CN.srt"), file("zh-CN.srt"))
    for x in [movie, file("05-subtitles.mov")]:
        info = json.loads(
            subprocess.check_output([FB, "-v", "error", "-show_streams", "-of", "json", str(x)])
        )
        (v,) = info["streams"]
        print(x.name, v["codec_name"], v["pix_fmt"], v["avg_frame_rate"], v["nb_frames"])
        assert v["nb_frames"] == "1728" and v["avg_frame_rate"] == "24/1"


if __name__ == "__main__":
    picture()
    separate()
