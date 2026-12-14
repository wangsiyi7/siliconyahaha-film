"""Verify a named release download or a directory with the full v1.0.1 set."""

import argparse
import hashlib
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def entries(rows):
    result = {}
    for row in rows.splitlines():
        value, name = row.split("  ", 1)
        if not name or name in result or len(value) != 64:
            raise ValueError("Malformed checksum list")
        result[name] = value
    return result


def digest(src, expected, label):
    actual = hashlib.file_digest(src, "sha256").hexdigest()
    if expected != actual:
        raise ValueError(f"Checksum mismatch for {label}")


def verify(path, known):
    if path.name not in known:
        raise ValueError(f"No v1.0.1 record for {path.name}. Keep the original filename.")
    with path.open("rb") as src:
        digest(src, known[path.name], path.name)
        if path.suffix != ".zip":
            print(f"OK  {path.name}")
            return
        src.seek(0)
        with zipfile.ZipFile(src) as archive:
            prefix = path.stem + "/"
            manifest = prefix + "checksums.sha256"
            contents = entries(archive.read(manifest).decode("utf-8-sig"))
            files = archive.namelist()
            if len(files) != len(contents) + 1 or set(files) != {
                manifest,
                *(prefix + name for name in contents),
            }:
                raise ValueError(f"Unexpected ZIP inventory in {path.name}")
            for member, expected in contents.items():
                with archive.open(prefix + member) as item:
                    digest(item, expected, member)
            print(f"OK  {path.name} ({len(contents)} files verified inside)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "paths", type=Path, nargs="+", help="Individual downloads or a full release directory"
    )
    args = parser.parse_args()
    original = entries((ROOT / "release/SHA256SUMS.txt").read_text("utf-8"))
    extra = entries((ROOT / "release/Homepage.sha256").read_text("utf-8"))
    if set(extra) != {"SiliconYahaha-Homepage.zip"} or original.keys() & extra.keys():
        raise ValueError("Unexpected homepage checksum record")
    known = original | extra
    for item in args.paths:
        if item.is_dir():
            for name in known:
                # Preserve support for complete downloads made before the supplement.
                if name in original or (item / name).exists():
                    verify(item / name, known)
        else:
            verify(item, known)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        sys.exit(f"verify_download: {error}")
