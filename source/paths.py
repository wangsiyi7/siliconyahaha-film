import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if not ROOT.is_dir() or (os.name == "nt" and ROOT.drive.upper() != "D:"):
    raise RuntimeError("On Windows, use a project folder on D:")


def safe(path):
    target = (ROOT / Path(path)).resolve()
    if ROOT not in target.parents:
        raise ValueError(target)
    return target


def folder(path):
    d = safe(path)
    d.mkdir(exist_ok=True, parents=True)
    return d


def put(path, data):
    target = safe(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str):
        target.write_text(data, encoding="utf-8")
    else:
        target.write_bytes(data)
    return target


for k in ["TMP", "TEMP", "TMPDIR"]:
    os.environ[k] = str(folder("tmp"))
SITE = folder("assets/site")
ASSET = folder("assets")
PRE = folder("preview")
SRC = folder("source")
REND = folder("renders")
OUT = folder("out")
TMP = folder("tmp")
AUDIO = folder("audio")
FF = os.environ.get("FILM_FFMPEG", "ffmpeg")
FB = os.environ.get("FILM_FFPROBE", "ffprobe")
FPS = 24
W, H = 1920, 1080
