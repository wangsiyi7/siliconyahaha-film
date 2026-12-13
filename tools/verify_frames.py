"""Compare fully decoded frames with the approved cut, independent of container metadata."""

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
# SHA-256 over tightly packed, display-order BGRA frames decoded by FFmpeg.
# Example: ffmpeg -i opening.mkv -pix_fmt bgra -f hash -hash sha256 -
REFERENCE = {
    "opening": [
        "opening.mkv",
        1920,
        1080,
        432,
        "9f5c8c705ab6909315595c51a33cb613fc86d96e9de45403335caf8ec89cb6e2",
    ],
    "tools_reel": [
        "tools_reel.mkv",
        1920,
        1080,
        384,
        "af9b325f15deb7d0250516fb1b349637879efdda7a14e1091cc88ae01e5ade04",
    ],
    "archive_reel": [
        "archive_reel.mkv",
        1920,
        1080,
        384,
        "4537e30d5e33a7a07eeefe5e501141530fcde9a33bc2718ae501104ee5b404a7",
    ],
    "closing": [
        "closing.mkv",
        1920,
        1080,
        528,
        "5765c336df325e3f15bb7f1a482d68e84356797b4e9ddfcf77b0c8cf44da5d74",
    ],
    "captions": [
        "band.mov",
        1200,
        168,
        1728,
        "5d2b8ddff04bcc6f85b452155fe1c1691e3825b2b3b79c36efa5af482e3394d6",
    ],
    "portrait": [
        "portrait.mkv",
        1080,
        1920,
        720,
        "570ca83f0aea952d379ef947a97f26db80b45c0d22e7719f783e39ca63e78393",
    ],
}


def inspect(app, name):
    filename, width, height, count, digest = REFERENCE[name]
    src = ROOT / "tmp" / "edit" / filename
    if not src.is_file():
        raise FileNotFoundError(
            f"Missing {filename}. Run the corresponding compositing step first."
        )
    command = [
        app,
        "-v",
        "error",
        "-nostdin",
        "-threads",
        "1",
        "-filter_threads",
        "1",
        "-i",
        str(src),
        "-map",
        "0:v:0",
        "-an",
        "-fps_mode",
        "passthrough",
        "-vcodec",
        "rawvideo",
        "-pix_fmt",
        "bgra",
        "-threads",
        "1",
        "-f",
        "rawvideo",
        "pipe:1",
    ]
    raw = hashlib.sha256()
    total = 0
    with subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE) as p:
        while block := p.stdout.read(1024 * 1024):
            total += len(block)
            raw.update(block)
        if p.wait() != 0:
            raise ValueError("FFmpeg could not decode " + filename)
    if total != width * height * 4 * count:
        raise ValueError("Unexpected pixel count in " + filename)
    actual = raw.hexdigest()
    same = actual == digest
    print(f"{name:14} {count:4} frames  {'MATCH' if same else 'DIFF'}  {actual}", flush=True)
    return same


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "segments", nargs="*", metavar="SEGMENT", help="Defaults to all of " + ", ".join(REFERENCE)
    )
    args = parser.parse_args()
    ffmpeg = shutil.which(os.environ.get("FILM_FFMPEG", "ffmpeg"))
    if not ffmpeg:
        parser.error("Install FFmpeg or set FILM_FFMPEG")
    selected = args.segments or list(REFERENCE)
    if set(selected) - set(REFERENCE):
        parser.error("Valid names are " + ", ".join(REFERENCE))
    results = [inspect(ffmpeg, name) for name in selected]
    if not all(results):
        sys.exit("Decoded frames differ. Check fonts, renderer versions and intentional edits.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
