"""Restore untracked production or editorial media from a verified v1 archive."""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "SiliconYahaha-Source"
EDIT = "SiliconYahaha-Edit"
MEDIA = {
    "01-score.wav",
    "02-foley.wav",
    "03-narration.wav",
    "04-picture.mp4",
    "05-subtitles.mov",
    "zh-CN.srt",
}


def digest(stream):
    return hashlib.file_digest(stream, "sha256").hexdigest()


def sha(path):
    with path.open("rb") as source:
        return digest(source)


def target(name):
    path = ROOT / name
    if path.resolve() != path or ROOT not in path.parents:
        raise ValueError(f"Refusing an indirect output path: {name}")
    return path


def restore_path(bundle, rel):
    """Handle media only. Never overwrite scripts, artwork, or .blend files."""
    parts = PurePosixPath(rel).parts
    if not parts or any(s in rel for s in ("\\", ":", "..")) or rel.startswith("/"):
        raise ValueError("Bad member name")
    if bundle == EDIT:
        if len(parts) == 2 and parts[0] == "media" and parts[1] in MEDIA:
            return target("edit/" + rel)
        return None
    if (
        (
            len(parts) == 2
            and (
                (parts[0] == "audio" and rel.endswith(".wav"))
                or (parts[0] == "out" and rel.endswith(".srt"))
            )
        )
        or (
            len(parts) == 3
            and (
                (parts[:2] == ("assets", "fonts") and rel.endswith((".ttf", ".txt")))
                or (parts[:2] == ("audio", "v1") and rel.endswith(".mp3"))
                or (parts[:2] == ("renders", "plates") and rel.endswith(".mkv"))
            )
        )
        or (len(parts) == 4 and parts[:2] == ("assets", "vsco") and rel.endswith(".wav"))
    ):
        return target(rel)
    return None


def manifest(content):
    return {
        name: checksum
        for checksum, name in (row.split("  ", 1) for row in content.splitlines() if row)
    }


def restore(archive, dry_run):
    if os.name == "nt" and ROOT.drive.upper() != "D:":
        raise ValueError("Place the repository on drive D on Windows.")
    known = manifest((ROOT / "release/SHA256SUMS.txt").read_text("utf-8"))
    with archive.open("rb") as stream:
        checksum = digest(stream)
        bundle = next((name for name in (SOURCE, EDIT) if known[name + ".zip"] == checksum), None)
        if not bundle:
            raise ValueError(
                "The SHA-256 does not match this release. Use the named Source or Edit archive."
            )
        stream.seek(0)
        with zipfile.ZipFile(stream) as z:
            hashes = manifest(z.read(bundle + "/checksums.sha256").decode("utf-8"))
            missing = {}
            count = 0
            for rel, expected in hashes.items():
                dest = restore_path(bundle, rel)
                if dest is None:
                    continue
                count += 1
                if dest.exists():
                    if not dest.is_file() or sha(dest) != expected:
                        raise ValueError(
                            f"Local changes found in {rel}. Back up the file and move it aside."
                        )
                else:
                    missing[rel] = dest
            if count != (167 if bundle == SOURCE else 6):
                raise ValueError(f"Unexpected media count in {bundle}: {count}")
            print(
                f"{bundle}: verified archive, {count - len(missing)} files already match, {len(missing)} missing"
            )
            if dry_run:
                return
            for rel, dest in missing.items():
                dest.parent.mkdir(parents=True, exist_ok=True)
                with z.open(bundle + "/" + rel) as src, dest.open("xb") as out:
                    shutil.copyfileobj(src, out, 1024 * 1024)
                if sha(dest) != hashes[rel]:
                    raise OSError(f"Could not verify {rel}")
            print(f"Restored {len(missing)} media files.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "archives", type=Path, nargs="+", help="SiliconYahaha-Source.zip or SiliconYahaha-Edit.zip"
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Check only, without writing any files"
    )
    args = parser.parse_args()
    for archive in args.archives:
        restore(archive, args.dry_run)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        sys.exit(f"restore: {error}")
