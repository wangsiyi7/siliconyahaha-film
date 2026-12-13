"""Distribution encodes. Camera/graphics masters stay full range until the final conversion."""

from finish import *


def run(args, log):
    begun = time.monotonic()
    dest = safe(TMP / (log + ".log"))
    stamp("Encoding", log)
    with dest.open("w", encoding="utf8") as f:
        result = subprocess.run(
            [
                FF,
                "-nostdin",
                "-hide_banner",
                "-y",
                "-loglevel",
                "warning",
                "-stats_period",
                "5",
                "-stats",
            ]
            + args,
            stdin=subprocess.DEVNULL,
            stdout=f,
            stderr=subprocess.STDOUT,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
    if result.returncode:
        print(dest.read_text(encoding="utf8", errors="replace")[-2313:])
        raise RuntimeError(result.returncode)
    stamp("Completed", log, round(time.monotonic() - begun, 2))


def delivery(name, length=72, vertical=False, preview=False):
    assert name in ("Mandarin", "Music", "Short")
    vo = name == "Mandarin"
    if not vertical:
        parts = ["file " + x + ".mkv" for a, b, x in CUTS if a < length]
        location = put(
            plates / ("program-" + str(length) + ".ffconcat"),
            "ffconcat version 1.0\n" + "\n".join(parts) + "\n",
        )
        source = ["-threads", "2", "-f", "concat", "-safe", "1", "-i", str(location)]
    else:
        source = ["-threads", "2", "-i", str(safe(plates / "portrait.mkv"))]
    aud = "social" if vertical else "mandarin" if vo else "instrumental"
    source += ["-i", str(safe(AUDIO / (aud + ".wav")))]
    layer = "[0:v]settb=expr=1/24,setpts=N,format=rgb24[base];"
    if vo:
        source += ["-threads", "1", "-i", str(safe(plates / "band.mov"))]
        layer += "[2:v]settb=expr=1/24,setpts=N,format=rgba[cc];[base][cc]overlay=x=360:y=912:format=rgb:alpha=straight:shortest=1[edit];[edit]"
    else:
        layer += "[base]"
    w, h = (1080, 1920) if vertical else (1920, 1080)
    if preview:
        w, h = 1280, 720
    # Explicit full-range RGB to limited-range Rec.709. Keep source frame cadence.
    graph = (
        layer
        + f"scale={w}:{h}:flags=lanczos+accurate_rnd+full_chroma_int:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1[v]"
    )
    output = "SiliconYahaha-" + name + ".mp4"
    file = safe((PRE if preview else OUT) / output)
    part = safe(plates / (name + ".partial.mp4"))
    enc = [
        "-filter_complex_threads",
        "2",
        "-filter_complex",
        graph,
        "-map",
        "[v]",
        "-map",
        "1:a",
        "-fps_mode",
        "cfr",
        "-r",
        "24",
        "-t",
        str(length),
        "-vcodec",
        "libx264",
        "-profile:v",
        "high",
        "-level:v",
        "4.1",
        "-threads",
        "3",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "19" if preview else "16",
        "-preset",
        "veryfast" if preview else "medium",
        "-g",
        "48",
        "-maxrate",
        "23M",
        "-bufsize",
        "38M",
        "-color_range",
        "tv",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-acodec",
        "aac",
        "-b:a",
        "224k",
        "-ar",
        "48000",
        "-ac",
        "2",
        "-movflags",
        "+faststart",
        "-video_track_timescale",
        "24000",
        "-metadata",
        "title=下一站，兔子洞 | 椒盐玉兔 SiliconYahaha",
        "-metadata",
        "comment=https://siliconyahaha.com/",
        str(part),
    ]
    run(source + enc, name + ("-proof" if preview else ""))
    check(part, int(length * 24), w, h)
    info = ffinfo(part)
    assert abs(float(info[1]["duration"]) - length) < 0.055 and info[1]["codec_name"] == "aac"
    os.replace(part, file)
    stamp("Ready", file)


if __name__ == "__main__":
    for name in sys.argv[1:]:
        if name == "sample":
            delivery("Mandarin", 18, False, True)
        elif name == "Short":
            delivery("Short", 30, True, False)
        else:
            delivery(name)
