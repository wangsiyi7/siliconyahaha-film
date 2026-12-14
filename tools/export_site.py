"""Export the standalone homepage, player or rabbit using only tracked files.

Python 3.11+, standard library. The destination is new or already identical.
No network, package manager, deployment command or edits to another project.
"""

import argparse
from hashlib import sha256
from pathlib import Path
import sys
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "docs"
NAME = "SiliconYahaha-Homepage"
PLAYER = (
    "home/embed.html",
    "images/coast.webp",
    "media/film.mp4",
    "media/film.zh-CN.vtt",
    "media/film.en.vtt",
    "media/film.chapters.vtt",
)
MODES = {
    "home": (
        *PLAYER,
        "home/index.html",
        "images/coastal-print.svg",
        "images/rabbit.svg",
    ),
    "embed": PLAYER,
    "rabbit": (
        "media/rabbit-loop.mp4",
        "media/rabbit-loop.webm",
        "media/rabbit-still.webp",
    ),
}


def site_files(mode):
    result = {}
    for name in MODES[mode]:
        src = SITE / name
        if src.resolve() != src or not src.is_file():
            raise ValueError(f"Missing or indirect source: {name}")
        if name.startswith("home/"):
            text = src.read_text(encoding="utf-8")
            for folder in ("media", "images"):
                text = text.replace(f'"../{folder}/', f'"./{folder}/')
            result[src.name] = text.encode("utf-8")
        else:
            result[name] = src.read_bytes()
    return result


def hashes(files):
    return "".join(f"{sha256(data).hexdigest()}  {key}\n" for key, data in sorted(files.items()))


def archive_files():
    contents = {"site/" + k: v for k, v in site_files("home").items()}
    for src, key in (
        ("release/HOMEPAGE.md", "README.md"),
        ("LICENSE", "LICENSE"),
        ("RIGHTS.md", "RIGHTS.md"),
        ("docs/fonts/OFL.txt", "OFL.txt"),
    ):
        text = (ROOT / src).read_text(encoding="utf-8")
        if key == "RIGHTS.md":
            text = text.replace("](docs/fonts/OFL.txt)", "](OFL.txt)")
            for link in ("assets/vsco/provenance.json", "PRODUCTION.md"):
                target = "https://github.com/wangsiyi7/siliconyahaha-film/blob/v1.0.1/" + link
                text = text.replace(f"]({link})", f"]({target})")
        contents[key] = text.encode()
    contents["checksums.sha256"] = hashes(contents).encode()
    return contents


def save_zip(handle):
    # Fixed timestamps and stored media give the same archive on Windows and Linux.
    with zipfile.ZipFile(handle, "w", compression=zipfile.ZIP_STORED) as archive:
        for name, data in sorted(archive_files().items()):
            item = zipfile.ZipInfo(NAME + "/" + name, date_time=(1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, data)


def validate_destination(path):
    path = path.expanduser().absolute()
    if path != path.resolve() or path.is_symlink():
        raise ValueError(f"Use a direct destination path without symlinks or '..': {path}")
    if path == ROOT or path == SITE or SITE in path.parents or ".git" in path.parts:
        raise ValueError("Choose a new export folder outside docs and .git.")
    return path


def export(mode, path):
    path = validate_destination(path)
    if mode == "zip":
        if path.name != NAME + ".zip":
            raise ValueError("Use --out with the filename " + NAME + ".zip")
        path.parent.mkdir(exist_ok=True, parents=True)
        with path.open("xb") as handle:
            save_zip(handle)
        return
    files = site_files(mode)
    if path.exists():
        if not path.is_dir():
            raise ValueError("Expected a directory")
        # A repeated installation may verify the result, but never repairs in place.
        for key, data in files.items():
            target = validate_destination(path / key)
            if not target.is_file() or target.read_bytes() != data:
                raise ValueError(f"Existing output differs at {key}. Choose a fresh directory.")
        print("Existing files match. Nothing changed.")
        return
    path.mkdir(parents=True, exist_ok=False)
    for key, data in files.items():
        target = validate_destination(path / key)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as handle:
            handle.write(data)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("mode", choices=[*MODES, "zip"])
    cli.add_argument("--out", type=Path, required=True, help="New folder or ZIP path")
    options = cli.parse_args()
    export(options.mode, options.out)
    print(f"OK  {options.mode}  {options.out}")
    if options.mode != "zip":
        print("Review RIGHTS.md and keep the credits with your project.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(f"export_site: {exc}")
