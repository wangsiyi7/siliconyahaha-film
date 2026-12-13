"""Independent video/audio and destination checks on the exported files."""

from review import *
from pathlib import Path
import numpy as np, hashlib, re, cv2

cv2.setNumThreads(1)
verify = folder("preview/quality")
REPORT = safe(verify / "validation.json")
expected = "https://siliconyahaha.com/"


def fingerprint(p):
    with safe(p).open("rb") as fp:
        return hashlib.file_digest(fp, "sha256").hexdigest()


def audio(p):
    result = subprocess.run(
        [
            FF,
            "-nostdin",
            "-v",
            "info",
            "-xerror",
            "-nostats",
            "-threads",
            "1",
            "-i",
            str(p),
            "-vn",
            "-af",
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
    text = result.stderr.split("Summary:")[-1]
    return {k: float(re.search(k + r":\s*(-?[\d.]+)", text)[1]) for k in ["I", "LRA", "Peak"]}


def qr(image, vertical=False):
    out = {}
    for tag, w in [("native", image.width), ("mobile", 540 if vertical else 960)]:
        h = round(image.height * w / image.width)
        gray = np.asarray(image.resize((w, h), Image.Resampling.LANCZOS).convert("L"))
        detector = cv2.QRCodeDetector()
        target = detector.detectAndDecode(gray)[0]
        if target == expected:
            out[tag] = "full"
        else:
            x0, x1 = int(w * 0.035), int(w * (0.371 if vertical else 0.242))
            crop = gray[round(h * (0.723 if vertical else 0.615)) : round(h * 0.948), x0:x1]
            for factor in [1, 2, 3]:
                value = detector.detectAndDecode(
                    cv2.resize(crop, None, fx=factor, fy=factor, interpolation=cv2.INTER_CUBIC)
                )[0]
                if value == expected:
                    out[tag] = "crop" + str(factor)
                    break
            else:
                out[tag] = "miss"
    return out


def frames(p, count, vertical=False):
    a, b = (108, 192) if vertical else (192, 108)
    args = [
        FF,
        "-hide_banner",
        "-loglevel",
        "error",
        "-xerror",
        "-nostdin",
        "-threads",
        "2",
        "-filter_threads",
        "1",
        "-i",
        str(p),
        "-an",
        "-vf",
        f"scale={a}:{b}:flags=area",
        "-pix_fmt",
        "rgb24",
        "-fps_mode",
        "passthrough",
        "-vcodec",
        "rawvideo",
        "-threads",
        "1",
        "-f",
        "rawvideo",
        "pipe:1",
    ]
    reader = subprocess.Popen(args, stdout=subprocess.PIPE)
    stats = []
    prev = None
    for j in range(count + 1):
        raw = reader.stdout.read(a * b * 3)
        if not raw:
            break
        frame = np.frombuffer(raw, "uint8").reshape(b, a, 3).astype("float32")
        mean, sd = frame.mean(), frame.std()
        stats.append(
            [
                j,
                round(float(mean), 2),
                round(float(sd), 3),
                round(float(np.mean(abs(prev - frame))), 4) if prev is not None else 99,
            ]
        )
        prev = frame
    reader.stdout.close()
    assert reader.wait() == 0
    assert len(stats) == count, (len(stats), count)
    s = np.array(stats)
    put(
        verify / (p.stem + ".csv"),
        "frame,avg,std,delta\n" + "\n".join(",".join(map(str, row)) for row in stats),
    )
    # Uniform-colour frames are marked for manual review against the paper transitions.
    a = np.where(s[:, 2] < 1.6)[0]
    still = np.where(s[:, 3] < 0.053)[0]
    lengths = lambda xx: [
        [int(q[0]), int(q[-1])]
        for q in np.split(xx, np.where(np.diff(xx) != 1)[0] + 1)
        if len(q) > 0
    ]
    runs = lengths(still)
    slow = [x for x in runs if x[1] - x[0] > 3]
    return dict(
        decoded=len(s),
        dark_frames=int((s[:, 1] < 5).sum()),
        flat=lengths(a),
        steady=slow,
        average_delta=round(float(s[1:, 3].mean()), 3),
        max_delta=round(float(s[1:, 3].max()), 2),
    )


def test(name):
    portrait = name == "Short"
    p = safe(OUT / ("SiliconYahaha-" + name + ".mp4"))
    inf = metadata(p)
    vs, au = inf["streams"]
    info = {
        k: vs.get(k)
        for k in [
            "codec_name",
            "width",
            "height",
            "duration",
            "pix_fmt",
            "avg_frame_rate",
            "nb_frames",
            "color_space",
            "color_range",
        ]
    }
    info["audio"] = {
        k: au.get(k) for k in ["codec_name", "sample_rate", "channels", "duration", "bit_rate"]
    }
    assert (
        vs["codec_name"] == "h264"
        and au["codec_name"] == "aac"
        and int(au["sample_rate"]) == 48000
        and au["channels"] == 2
    )
    assert (vs["width"], vs["height"]) == ((1080, 1920) if portrait else (1920, 1080))
    assert vs["pix_fmt"] == "yuv420p" and vs["avg_frame_rate"] == "24/1"
    total = 30 if portrait else 72
    assert abs(float(vs["duration"]) - total) < 0.001 and abs(float(au["duration"]) - total) < 0.025
    with p.open("rb") as f:
        preview = f.read(256)
    info["faststart"] = b"moov" in preview
    assert info["faststart"]
    info["bytes"] = p.stat().st_size
    info["SHA256"] = fingerprint(p)
    info["loudness"] = audio(p)
    assert info["loudness"]["Peak"] < -0.49 and -18 < info["loudness"]["I"] < -14
    print(name, info, flush=True)
    scan = [26.96, 28.56, 29.9] if portrait else [67.25, 68.8, 70.14, 71.875]
    imgs = decoded(p, [round(s * 24) for s in scan])
    info["qr"] = {str(t): qr(im, portrait) for t, im in zip(scan, imgs)}
    print(name, info["qr"], flush=True)
    assert all(v["native"] != "miss" for v in info["qr"].values())
    info["frame_checks"] = frames(p, 24 * total, portrait)
    print(name, info["frame_checks"], flush=True)
    assert info["frame_checks"]["dark_frames"] == 0
    return info


def qc(args):
    data = json.loads(REPORT.read_text("utf8")) if REPORT.exists() else {}
    for s in args:
        if s == "covers":
            for name in ["Share", "Short-Cover"]:
                file = safe(OUT / ("SiliconYahaha-" + name + ".png"))
                if not file.is_file():
                    continue
                ans = qr(Image.open(file), name == "Short-Cover")
                print("Cover", name, ans, flush=True)
                assert ans["native"] != "miss"
                data[name] = ans
        else:
            data[s] = test(s)
        put(REPORT, json.dumps(data, indent=2))


if __name__ == "__main__":
    qc(sys.argv[1:])
