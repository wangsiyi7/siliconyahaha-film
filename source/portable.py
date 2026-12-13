"""One self-contained local file. Keep the approved encoded audio and picture streams intact."""

from localize import *
import hashlib, subprocess


def cmd(args):
    return subprocess.check_output(
        [FF, "-v", "error", "-nostdin", "-threads", "1"] + list(map(str, args))
    )


def streams(path):
    return json.loads(
        subprocess.check_output(
            [
                FB,
                "-v",
                "error",
                "-show_streams",
                "-show_chapters",
                "-show_format",
                "-of",
                "json",
                str(safe(path)),
            ]
        )
    )


def encoded(p, st):
    return (
        cmd(["-i", p, "-map", "0:" + st, "-c", "copy", "-f", "hash", "-hash", "sha256", "pipe:1"])
        .decode()
        .strip()
    )


def compare_srt(doc):
    return [x.split("\n", 1)[1] for x in doc.strip("\ufeff \r\n").replace("\r", "").split("\n\n")]


def portable():
    path = safe(ROOT / "SiliconYahaha-Chapters.mp4")
    music = safe(OUT / "SiliconYahaha-Music.mp4")
    talk = safe(OUT / "SiliconYahaha-Mandarin.mp4")
    cn = safe(OUT / "SiliconYahaha.zh-CN.srt")
    en = safe(OUT / "SiliconYahaha.en.srt")
    info = [
        ";FFMETADATA1",
        "title=下一站，兔子洞",
        "artist=SiliconYahaha",
        "comment=https://siliconyahaha.com/",
    ]
    for (a, label), (b, _) in zip(stops, stops[1:] + [(72, "")]):
        info += [
            "[CHAPTER]",
            "TIMEBASE=1/1000",
            "START=" + str(a * 1000),
            "END=" + str(b * 1000),
            "title=" + label,
        ]
    chapters = put("tmp/chapter-list.ffmeta", "\n".join(info) + "\n")
    part = safe(TMP / "chapters-test.mp4")
    cmd(
        [
            "-y",
            "-i",
            music,
            "-i",
            talk,
            "-i",
            cn,
            "-i",
            en,
            "-f",
            "ffmetadata",
            "-i",
            chapters,
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-map",
            "0:a:0",
            "-map",
            "2:s:0",
            "-map",
            "3:s:0",
            "-map_metadata",
            "4",
            "-map_chapters",
            "4",
            "-vcodec",
            "copy",
            "-acodec",
            "copy",
            "-scodec",
            "mov_text",
            "-disposition:v:0",
            "default",
            "-disposition:a:0",
            "default",
            "-disposition:a:1",
            "0",
            "-disposition:s:0",
            "default",
            "-disposition:s:1",
            "0",
            "-metadata:s:v:0",
            "handler_name=SiliconYahaha",
            "-metadata:s:a:0",
            "language=zho",
            "-metadata:s:a:0",
            "handler_name=普通话旁白",
            "-metadata:s:a:1",
            "language=zxx",
            "-metadata:s:a:1",
            "handler_name=音乐与音效",
            "-metadata:s:s:0",
            "language=zho",
            "-metadata:s:s:0",
            "handler_name=简体中文",
            "-metadata:s:s:1",
            "language=eng",
            "-metadata:s:s:1",
            "handler_name=English",
            "-video_track_timescale",
            "24000",
            "-movflags",
            "+faststart",
            part,
        ]
    )
    meta = streams(part)
    chapters = meta["chapters"]
    media = meta["streams"]
    rows = [
        (
            x["codec_type"],
            x["codec_name"],
            x.get("duration"),
            x["disposition"]["default"],
            x["tags"].get("language"),
            x["tags"].get("handler_name"),
        )
        for x in media
    ]
    print("Portable player tracks", rows, flush=True)
    assert len(chapters) == len(stops) and all(
        float(x["start_time"]) == a and x["tags"]["title"] == n
        for x, (a, n) in zip(chapters, stops)
    )
    assert all(abs(float(v["duration"]) - 72) < 0.001 for v in media[:3])
    assert [x[1] for x in rows[:5]] == ["h264", "aac", "aac", "mov_text", "mov_text"]
    assert [x[3] for x in rows[:5]] == [1, 1, 0, 1, 0]
    assert [x[4] for x in rows[1:5]] == ["zho", "zxx", "zho", "eng"]
    for i, src in enumerate([cn, en]):
        s = cmd(["-i", part, "-map", f"0:s:{i}", "-scodec", "srt", "-f", "srt", "pipe:1"]).decode(
            "utf8"
        )
        assert compare_srt(src.read_text("utf-8-sig")) == compare_srt(s), i
    print("Matched 19 subtitles x 2 languages and 13 seek points.", flush=True)
    hashes = {}
    for src, track, origin in [(music, "v:0", "v:0"), (talk, "a:0", "a:0"), (music, "a:1", "a:0")]:
        h = encoded(part, track)
        assert h == encoded(src, origin), track
        hashes[track] = h
    with part.open("rb") as f:
        assert b"moov" in f.read(200)
    put(
        "preview/quality/chapters.json",
        json.dumps(
            dict(tracks=rows, streams=hashes, chapters=chapters), ensure_ascii=False, indent=2
        ),
    )
    os.replace(part, path)
    print("Tracks bit-for-bit identical", path.stat().st_size, flush=True)


if __name__ == "__main__":
    portable()
