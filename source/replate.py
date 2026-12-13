"""Offline CPU renderer for one edited camera scene. Outputs a candidate and keeps the original."""

from paths import *
from plan import plan
import argparse, sys, subprocess, json, shutil, hashlib


def call(params):
    subprocess.run(params, stdin=subprocess.DEVNULL, check=True)


def conform(item, seq, p):
    name = item["name"]
    args = [
        FF,
        "-nostdin",
        "-hide_banner",
        "-v",
        "error",
        "-y",
        "-threads",
        "2",
        "-framerate",
        "24",
        "-start_number",
        "1",
        "-i",
        str(safe(seq / "%04d.png")),
    ]
    if item["alpha"]:
        args += [
            "-filter_complex_threads",
            "2",
            "-filter_complex",
            "[0:v]split=2[c][a];[c]format=rgb24[rgb];[a]alphaextract,format=rgb24[matte];[rgb][matte]hstack=inputs=2[out]",
            "-map",
            "[out]",
        ]
    args += [
        "-an",
        "-vcodec",
        "libx264rgb",
        "-pix_fmt",
        "rgb24",
        "-preset",
        "veryfast",
        "-crf",
        ("10" if name == "reader" else "12" if item["alpha"] else "13"),
        "-g",
        "24",
        "-threads",
        "3",
        "-frames:v",
        str(item["frames"]),
        str(safe(p)),
    ]
    call(args)
    v = json.loads(
        subprocess.check_output(
            [
                FB,
                "-v",
                "error",
                "-count_packets",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=width,height,nb_read_packets",
                "-of",
                "json",
                str(safe(p)),
            ]
        )
    )["streams"][0]
    assert (
        int(v["nb_read_packets"]) == item["frames"]
        and v["width"] == item["w"] * (2 if item["alpha"] else 1)
        and v["height"] == item["h"]
    )
    put(
        p.with_suffix(".json"),
        json.dumps(
            dict(size=p.stat().st_size, hash=hashlib.sha256(p.read_bytes()).hexdigest()), indent=2
        ),
    )


def render(name, path, frame):
    app = Path(path).resolve()
    if not app.is_file():
        raise ValueError("Choose a local Blender executable")
    item = next(t for t in plan if t["name"] == name)
    orig = safe(REND / (name + ".blend"))
    key = hashlib.sha256(orig.read_bytes()).hexdigest()[:12]
    work = folder(TMP / "rebuild" / ("proof" if frame else "full") / key)
    dest = safe(work / (name + ".blend"))
    shutil.copyfile(orig, dest)
    seq = folder(work / (name + "-plates"))
    config = dict(item, dir=str(seq), backend="CPU", pct=100)
    if frame:
        if not 1 <= frame <= item["frames"]:
            raise ValueError(frame)
        config.update(at=[frame], samples=5, pct=25)
    for key in [
        "BLENDER_USER_RESOURCES",
        "BLENDER_USER_CACHE",
        "BLENDER_USER_DATAFILES",
        "BLENDER_USER_EXTENSIONS",
        "BLENDER_USER_SCRIPTS",
        "BLENDER_USER_CONFIG",
        "BLENDER_TMP",
    ]:
        os.environ[key] = str(folder(TMP / "blender-rebuild" / key.lower()))
    call(
        [
            str(app),
            "-b",
            "--factory-startup",
            "--disable-autoexec",
            "-t",
            "4",
            str(dest),
            "--python-exit-code",
            "1",
            "-P",
            str(safe(SRC / "unit_cycles.py")),
            "--",
            json.dumps(config, ensure_ascii=False),
        ]
    )
    if frame:
        print(safe(seq / ("%04d.png" % frame)))
    else:
        p = safe(work / (name + ".mkv"))
        conform(item, seq, p)
        print("Verified new plate", p)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("name", choices=[s["name"] for s in plan])
    ap.add_argument("--blender", required=True)
    ap.add_argument("--proof", type=int, default=0)
    a = ap.parse_args()
    render(a.name, a.blender, a.proof)
