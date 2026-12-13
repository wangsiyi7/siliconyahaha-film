"""Conform the 24 fps program to lossless RGB before making distribution encodes."""

from design import *
import importlib, contextlib, datetime

CUTS = [(0, 18, "opening"), (18, 34, "tools_reel"), (34, 50, "archive_reel"), (50, 72, "closing")]
plates = folder(TMP / "edit")


def stamp(*args):
    print(datetime.datetime.now().strftime("%H:%M:%S"), *args, flush=True)


def scene(d, t):
    for low, high, name in CUTS:
        if low <= t < high:
            fn = getattr(importlib.import_module(name), name)
            fn(d, t)
            break
    else:
        raise ValueError(t)
    if abs(t - 18) < 0.3:
        cutpaper(d, t, 18, "c54621", "f1c84f", "aed2cd", 0.506, False, True)
    if abs(t - 34) < 0.3:
        cutpaper(d, t, 34, "c54723", "fa8433", "fcf1db", 0.429, True, True)
    if abs(t - 50) < 0.3:
        cutpaper(d, t, 50, "fbd268", "df5131", "f9f3e5", 0.487)


def makepipe(target, w=1920, h=1080, band=False):
    args = [
        FF,
        "-hide_banner",
        "-loglevel",
        "error",
        "-nostdin",
        "-y",
        "-fflags",
        "+bitexact",
        "-filter_threads",
        "2",
        "-threads",
        "1",
        "-f",
        "rawvideo",
        "-pix_fmt",
        ("rgba" if band else "bgra"),
        "-s",
        f"{w}x{h}",
        "-framerate",
        "24",
        "-i",
        "pipe:0",
        "-an",
    ]
    if band:
        args += ["-vcodec", "qtrle", "-pix_fmt", "argb", "-threads", "1"]
    else:
        args += [
            "-vcodec",
            "libx264rgb",
            "-preset",
            "ultrafast",
            "-tune",
            "zerolatency",
            "-crf",
            "0",
            "-g",
            "24",
            "-threads",
            "2",
            "-pix_fmt",
            "rgb24",
        ]
    return subprocess.Popen(
        args + [str(safe(target))],
        stdin=subprocess.PIPE,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )


def ffinfo(path, count=False):
    return json.loads(
        subprocess.check_output(
            [FB, "-hide_banner", "-v", "error"]
            + (["-count_packets"] if count else [])
            + ["-show_format", "-show_streams", "-of", "json", str(safe(path))]
        )
    )["streams"]


def check(p, num, w=1920, h=1080):
    v = ffinfo(p, True)[0]
    assert (v["width"], v["height"]) == (w, h)
    assert int(v["nb_read_packets"]) == num, (v["nb_read_packets"], num)
    assert v["avg_frame_rate"] == "24/1", v["avg_frame_rate"]
    stamp("verified", p.name, num, round(p.stat().st_size / 1e6, 2), "MB")


def render(i):
    lo, hi, name = CUTS[i]
    p = safe(plates / (name + ".mkv"))
    tmp = safe(plates / (name + ".render.mkv"))
    start = time.monotonic()
    count = 0
    stamp("start", name)
    pipe = makepipe(tmp)
    try:
        for f in range(lo * FPS, hi * FPS):
            t = f / FPS
            d = Page()
            scene(d, t)
            img = np.asarray(d.snapshot())
            pipe.stdin.write(memoryview(img))
            count += 1
            if count % 48 == 0 or count == 1:
                stamp(name, count, round(time.monotonic() - start, 1), "sec")
            del d, img
    finally:
        pipe.stdin.close()
        rc = pipe.wait()
        screen.close()
    if rc:
        raise RuntimeError(rc)
    check(tmp, (hi - lo) * FPS)
    os.replace(tmp, p)
    return p


def captions():
    path = safe(plates / "band.mov")
    pipe = makepipe(path, 1200, 168, True)
    cache = (None, None)
    try:
        for f in range(72 * FPS):
            t = f / FPS
            i = next((i for i, cue in enumerate(CUES) if cue["start"] <= t < cue["end"]), -1)
            token = (
                -1
                if i in [-1, 17, 18]
                else i
                if CUES[i]["start"] + 0.09 < t < CUES[i]["end"] - 0.1
                else f + 100
            )
            if token != cache[0]:
                d = Page(1200, 168, None)
                with d.trans(-360, -912):
                    caption(d, t)
                cache = token, d.array()
            pipe.stdin.write(memoryview(cache[1]))
    finally:
        pipe.stdin.close()
        rc = pipe.wait()
    if rc:
        raise RuntimeError(rc)
    check(path, 72 * FPS, 1200, 168)


if __name__ == "__main__":
    for item in sys.argv[1:]:
        if item == "captions":
            captions()
        else:
            render(int(item))
