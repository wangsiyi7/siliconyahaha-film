"""Read back frames from actual encoded media, with the presentation timestamp honored."""

from paths import *
from PIL import Image, ImageDraw
import subprocess, json, math


def metadata(src):
    v = json.loads(
        subprocess.check_output(
            [
                FB,
                "-loglevel",
                "error",
                "-show_streams",
                "-show_format",
                "-of",
                "json",
                str(safe(src)),
            ]
        )
    )
    return v


def decoded(src, frames, width=None, alpha=False):
    src = safe(src)
    v = metadata(src)["streams"][0]
    w, h = v["width"], v["height"]
    if width:
        w, h = width, round(width * h / w)
    frames = sorted(set(int(f) for f in frames))
    assert frames and frames[0] >= 0
    lo = frames[0]
    # Accurate seek before selecting the requested 24 fps frame indices.
    vf = "select=" + "+".join("eq(n\\," + str(f - lo) + ")" for f in frames)
    if width:
        vf += f",scale={w}:{h}:flags=lanczos"
    args = [
        FF,
        "-hide_banner",
        "-loglevel",
        "error",
        "-threads",
        "2",
        "-filter_threads",
        "1",
        "-nostdin",
    ]
    if lo:
        args += ["-ss", str((lo - 0.15) / 24)]
    if alpha:
        args += ["-vcodec", "libvpx-vp9"]
    args += [
        "-i",
        str(src),
        "-an",
        "-vf",
        vf,
        "-fps_mode",
        "passthrough",
        "-frames:v",
        str(len(frames)),
        "-pix_fmt",
        "rgba" if alpha else "rgb24",
        "-vcodec",
        "rawvideo",
        "-threads",
        "1",
        "-f",
        "rawvideo",
        "pipe:1",
    ]
    p = subprocess.Popen(args, stdout=subprocess.PIPE)
    result = []
    try:
        for f in frames:
            size = w * h * (4 if alpha else 3)
            data = p.stdout.read(size)
            if len(data) != size:
                raise EOFError((f, len(data), size))
            im = Image.frombytes("RGBA" if alpha else "RGB", (w, h), data)
            result.append(im)
    finally:
        p.stdout.close()
        rc = p.wait()
    if rc:
        raise RuntimeError(rc)
    return result


def summary(file, times, cols=3, width=430, name="check", labels=True):
    frames = [int(round(x * FPS)) for x in times]
    ims = decoded(file, frames, width)
    w, h = ims[0].size
    out = Image.new(
        "RGB", (cols * (w + 4) - 4, math.ceil(len(ims) / cols) * (h + 4) - 4), "#16231d"
    )
    for i, im in enumerate(ims):
        x = (i % cols) * (w + 4)
        y = i // cols * (h + 4)
        if labels:
            dr = ImageDraw.Draw(im)
            dr.rectangle([0, 0, 52, 20], fill="#16231d")
            dr.text((7, 3), "%.2f" % (sorted(frames)[i] / 24), fill="white")
        out.paste(im, (x, y))
    out.save(safe(PRE / (name + ".jpg")), quality=96, subsampling=0)


if __name__ == "__main__":
    name, src, secs, c, w = sys.argv[1:]
    summary(src, list(map(float, secs.split(","))), int(c), int(w), name)
