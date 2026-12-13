"""A narration master for user-initiated streaming, with separate Chinese captions."""

from mux import *
from PIL import Image
import re

web = folder(OUT / "website")
film = safe(web / "film.mp4")


def copytext():
    from localize import make

    make()
    text = safe(OUT / "SiliconYahaha.zh-CN.srt").read_text(encoding="utf-8-sig")
    cues = text.strip().split("\n\n")
    assert len(cues) == 19
    lines = []
    for n, cue in enumerate(cues, 1):
        ident, timing, words = cue.split("\n", 2)
        assert int(ident) == n and "-->" in timing
        timing = re.sub(r"(?<=\d),(?=\d{3}\b)", ".", timing)
        if n in (18, 19):
            timing += " line:6% position:50% align:center"
        lines.append(ident + "\n" + timing + "\n" + words)
    put(web / "film.zh-CN.vtt", "WEBVTT\n\n" + "\n\n".join(lines) + "\n\n")
    with Image.open(safe(OUT / "SiliconYahaha-Cover.png")) as cover:
        cover.convert("RGB").resize((1280, 720), Image.Resampling.LANCZOS).save(
            safe(web / "film-poster.webp"), quality=91, method=6
        )


def encode():
    playlist = put(
        plates / "stream.ffconcat",
        "ffconcat version 1.0\n" + "\n".join("file " + x + ".mkv" for a, b, x in CUTS) + "\n",
    )
    tmp = safe(plates / "film-web.partial.mp4")
    run(
        [
            "-threads",
            "1",
            "-f",
            "concat",
            "-safe",
            "1",
            "-i",
            str(playlist),
            "-i",
            str(safe(AUDIO / "mandarin.wav")),
            "-filter_threads",
            "1",
            "-vf",
            "settb=expr=1/24,setpts=N,scale=1280:720:flags=lanczos+accurate_rnd+full_chroma_int:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-r",
            "24",
            "-t",
            "72",
            "-vcodec",
            "libx264",
            "-profile:v",
            "high",
            "-level:v",
            "3.1",
            "-preset",
            "fast",
            "-crf",
            "21",
            "-maxrate",
            "2500k",
            "-bufsize",
            "4500k",
            "-threads",
            "2",
            "-g",
            "48",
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
            "-ar",
            "48000",
            "-ac",
            "2",
            "-b:a",
            "144k",
            "-metadata",
            "title=下一站，兔子洞 | 椒盐玉兔 SiliconYahaha",
            "-metadata",
            "comment=https://siliconyahaha.com/",
            "-movflags",
            "+faststart",
            "-video_track_timescale",
            "24000",
            str(tmp),
        ],
        "webfilm",
    )
    check(tmp, 1728, 1280, 720)
    os.replace(tmp, film)


def score():
    track = safe(OUT / "SiliconYahaha-Score.m4a")
    run(
        [
            "-threads",
            "1",
            "-i",
            str(safe(AUDIO / "soundtrack.wav")),
            "-vn",
            "-acodec",
            "aac",
            "-b:a",
            "256k",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-movflags",
            "+faststart",
            "-metadata",
            "title=一张去海边的票",
            "-metadata",
            "album=下一站，兔子洞",
            "-metadata",
            "genre=Soundtrack",
            str(track),
        ],
        "score-aac",
    )
    st = ffinfo(track)[0]
    assert st["channels"] == 2 and abs(float(st["duration"]) - 72) < 0.025


def verify():
    from qc import decoded, qr, frames, audio, metadata, fingerprint

    v, a = metadata(film)["streams"]
    assert (
        v["width"] == 1280
        and v["height"] == 720
        and v["avg_frame_rate"] == "24/1"
        and v["pix_fmt"] == "yuv420p"
        and v["codec_name"] == "h264"
    )
    assert a["codec_name"] == "aac" and a["channels"] == 2 and a["sample_rate"] == "48000"
    assert float(v["duration"]) == 72 and abs(float(a["duration"]) - 72) < 0.025
    with film.open("rb") as f:
        assert b"moov" in f.read(256)
    cap = safe(web / "film.zh-CN.vtt").read_text(encoding="utf8")
    assert cap.startswith("WEBVTT\n\n") and cap.count("-->") == 19 and "生活不止" in cap
    points = [1620, 1677, 1723]
    info = dict(
        qr={str(t): qr(im) for t, im in zip(points, decoded(film, points))},
        loudness=audio(film),
        bytes=film.stat().st_size,
        SHA256=fingerprint(film),
    )
    stamp(info)
    assert all(q["native"] != "miss" for q in info["qr"].values())
    info["frame_checks"] = frames(film, 1728)
    assert info["frame_checks"]["dark_frames"] == 0
    stamp(info["frame_checks"])
    put("preview/quality/web.json", json.dumps(info, indent=2))


if __name__ == "__main__":
    for cmd in sys.argv[1:] or ["copytext", "score", "encode", "verify"]:
        dict(copytext=copytext, score=score, encode=encode, verify=verify)[cmd]()
