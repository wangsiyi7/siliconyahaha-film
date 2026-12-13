"""Compare exported Blender preview data with the approved MP4 and the uncompressed mix."""

from review import *
import numpy as np, soundfile as sf
import cv2

cv2.setNumThreads(1)
pre = folder("preview/conform")
quality = folder("preview/quality")


def compare():
    report = json.loads(safe(quality / "vse.json").read_text("utf8"))
    indexes = report["frames"]
    ims = decoded(OUT / "SiliconYahaha-Mandarin.mp4", indexes, 768)
    contact = Image.new("RGB", (4 * 384, 4 * 216), "#0b2822")
    tests = []
    for j, (f, target) in enumerate(zip(indexes, ims)):
        with Image.open(safe(pre / f"frame-{f}.png")) as pic:
            assert pic.size == (1920, 1080)
            im = pic.convert("RGB").resize(target.size, Image.Resampling.LANCZOS)
        contact.paste(im.resize((384, 216), Image.Resampling.LANCZOS), (j % 4 * 384, j // 4 * 216))
        ref = np.array(target).astype("float32")
        cur = np.array(im).astype("float32")
        e = np.abs(cur - ref)
        tests.append([f, round(float(e.mean()), 3), round(float(e[365:432, 144:624].mean()), 3)])
    contact.save(safe(PRE / "editor-replay.jpg"), quality=94, subsampling=0)
    print("Frame | mean abs | subtitle mean abs", tests, flush=True)
    mix, s = sf.read(safe(pre / "mixdown.wav"), dtype="float32")
    ref, t = sf.read(safe(AUDIO / "mandarin.wav"), dtype="float32")
    L = min(len(mix), len(ref))
    err = mix[:L] - ref[:L]
    qa = dict(
        samples=len(mix),
        target=len(ref),
        hz=s,
        max_error=float(np.abs(err).max()),
        rms_error_dbfs=round(float(10 * np.log10((err**2).mean() + 1e-24)), 2),
        similarity=round(
            float(
                (mix[:L] * ref[:L]).mean() / np.sqrt((ref[:L] ** 2).mean() * (mix[:L] ** 2).mean())
            ),
            8,
        ),
    )
    report.update(audio=qa, mean_abs_rgb_8bpp=tests)
    put(quality / "vse-check.json", json.dumps(report, indent=2))
    print(qa, flush=True)
    assert s == t == 48000 and L == len(ref) and qa["similarity"] > 0.99999
    assert all(v < 3 and w < 4 for _, v, w in tests)


if __name__ == "__main__":
    compare()
