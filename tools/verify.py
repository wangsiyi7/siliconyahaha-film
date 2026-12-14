"""Check the film site and production inventory with Python's standard library."""

import argparse
import ast
import hashlib
from html import unescape
from html.parser import HTMLParser
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import urlsplit, unquote

import export_site

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "docs"
MEDIA = SITE / "media"
DOWNLOAD = "https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/"
TIMECODE = r"(\d{2}:\d{2}:\d{2}[.,]\d{3})"


def check(test, message):
    if not test:
        raise ValueError(message)


def text(path):
    return path.read_text(encoding="utf-8-sig")


def lookup(base, url):
    parsed = urlsplit(url)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return
    path = (base / unquote(parsed.path)).resolve()
    if parsed.path.endswith("/"):
        path = (path / "index.html").resolve()
    check(
        ROOT in path.parents and path.is_file() and path.stat().st_size > 0, f"Missing link: {url}"
    )


class ScreeningRoom(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.sections = []
        self.controls = []
        self.refs = []
        self.lang = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            check(data["id"] not in self.ids, f"Duplicate ID {data['id']}")
            self.ids.add(data["id"])
        for key in ("src", "href", "poster"):
            if data.get(key):
                self.links.append(data[key])
        if tag == "img":
            check("alt" in data, f"Missing alt attribute: {data['src']}")
        if tag == "track":
            self.lang.append((data["kind"], data["srclang"]))
        if tag in ("video", "audio"):
            check("autoplay" not in data, "No autoplay on the landing page")
            self.controls.append(tag)
        if "aria-labelledby" in data:
            self.refs.extend(data["aria-labelledby"].split())
        if "data-start" in data:
            self.sections.append(int(data["data-start"]))
            check(
                data["href"] == "media/film.mp4#t=" + data["data-start"],
                "Chapter fallback link mismatch",
            )


def seconds(value):
    h, m, s = value.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def read_cues(path, expected):
    doc = text(path).strip()
    if path.suffix == ".vtt":
        check(doc.startswith("WEBVTT\n\n"), f"Bad VTT header: {path}")
        doc = doc[8:]
    cues = []
    for index, raw in enumerate(doc.strip().split("\n\n"), 1):
        number, timing, words = raw.split("\n", 2)
        match = re.match(TIMECODE + r" --> " + TIMECODE, timing)
        check(int(number) == index and match and words.strip(), f"Malformed cue {index} in {path}")
        start, end = map(seconds, match.groups())
        check((cues[-1][1] if cues else 0) <= start < end <= 72, f"Bad times in {path} cue {index}")
        cues.append((start, end, words))
    check(len(cues) == expected, f"Expected {expected} cues in {path}")
    return cues


def check_site():
    page = ScreeningRoom()
    content = text(SITE / "index.html")
    page.feed(content)
    check(
        sorted(page.controls) == ["audio", "video", "video"], "Expected score and two film players"
    )
    check(
        page.lang == [("captions", "zh-CN"), ("subtitles", "en"), ("chapters", "zh-CN")],
        "Track list changed",
    )
    for link in page.links:
        lookup(SITE, link)
        if link.startswith("#"):
            check(link[1:] in page.ids, f"Missing anchor {link}")
    for key in page.refs:
        check(key in page.ids, f"Missing accessible label {key}")
    for value in re.findall(r"""url\(["']?([^)'"]+)""", text(SITE / "style.css")):
        lookup(SITE, value)
    for img in [
        "coast",
        "desk",
        "station",
        "color",
        "porcelain",
        "wireproof",
        "ticket",
        "ticket-en",
        "process",
        "sequence",
        "sequence-still",
    ]:
        lookup(SITE, "images/" + img + ".webp")
    for doc in [
        "README.md",
        "README.en.md",
        "PRODUCTION.md",
        "RIGHTS.md",
        "CONTRIBUTING.md",
        "edit/README.md",
        "release/README.md",
    ]:
        name = ROOT / doc
        raw = text(name)
        for uri in re.findall(r"""\]\(([^)\s]+)\)|(?:href|src|srcset)="([^"]+)""" + '"', raw):
            lookup(name.parent, uri[0] or uri[1])
    samples = json.loads(text(MEDIA / "score.json"))
    check(len(samples) == 168 and all(0 <= n <= 100 for n in samples), "Invalid waveform")
    timeline = json.loads(text(ROOT / "audio/cues.json"))
    for lang in ["en", "zh-CN"]:
        web = read_cues(MEDIA / ("film." + lang + ".vtt"), 19)
        srt = read_cues(MEDIA / ("film." + lang + ".srt"), 19)
        check(web == srt, f"Text tracks out of sync for {lang}")
        check(
            [(a, b) for a, b, _ in web] == [(row["start"], row["end"]) for row in timeline],
            f"Timing mismatch {lang}",
        )
    chapters = read_cues(MEDIA / "film.chapters.vtt", 13)
    check(
        [a for a, _, _ in chapters] == page.sections and chapters[-1][1] == 72, "Chapter mismatch"
    )
    check(all(a[1] == b[0] for a, b in zip(chapters, chapters[1:])), "Gaps in chapter list")
    print("Site: internal links, players, waveform, 13 chapters and 19 bilingual cues verified")
    return page


def check_handoff(entries):
    supplement = text(ROOT / "release/Homepage.sha256").strip().split("  ")
    name = "SiliconYahaha-Homepage.zip"
    check(len(supplement) == 2 and supplement[1] == name, "Invalid homepage checksum")
    archive = io.BytesIO()
    export_site.save_zip(archive)
    check(hashlib.sha256(archive.getbuffer()).hexdigest() == supplement[0], "Rebuild the homepage ZIP")
    entries[name] = supplement[0]
    manifest = json.loads(text(SITE / "author/assets.json"))
    assets = {item["filename"]: item for item in manifest["assets"]}
    check(manifest["schema"] == 1 and manifest["tag"] == "v1.0.1", "Wrong handoff version")
    check(len(assets) == len(manifest["assets"]) and assets.keys() == entries.keys(), "Asset inventory")
    for key, item in assets.items():
        check(item["url"] == DOWNLOAD + key, "Bad asset URL for " + key)
        check(item["sha256"] == entries[key] and item["bytes"] > 0, "Bad asset data for " + key)
    check(assets[name]["bytes"] == archive.tell(), "Homepage size mismatch")
    for key, body in export_site.archive_files().items():
        if key == "checksums.sha256":
            continue
        info = assets[name]["members"][export_site.NAME + "/" + key]
        check(info["sha256"] == hashlib.sha256(body).hexdigest(), "Bad member digest for " + key)
        check(info["bytes"] == len(body), "Bad member size for " + key)
    guide = text(SITE / "agent.md")
    for rel in ("home/index.html", "home/embed.html", "author/index.html", "author/en.html"):
        path = SITE / rel
        raw = text(path)
        parsed = ScreeningRoom()
        parsed.feed(raw)
        for link in parsed.links:
            lookup(path.parent, link)
            if link.startswith("#"):
                check(link[1:] in parsed.ids, f"Missing {link} in {rel}")
            if link.startswith(DOWNLOAD):
                check(link.removeprefix(DOWNLOAD) in assets, "Missing download " + link)
        check(set(parsed.refs) <= parsed.ids, "Invalid labels in " + rel)
        if rel.startswith("home/"):
            check(parsed.controls == ["video"] and len(parsed.lang) == 3, "Player in " + rel)
            check('preload="none"' in raw and "playsinline" in raw, "Mobile playback in " + rel)
            continue
        check("{{" not in raw, "Unfilled template value in " + rel)
        check({"home", "embed", "download", "remix", "update"} <= parsed.ids, "Prompt choices")
        prompts = re.findall(r"<pre[^>]*><code>(.*?)</code></pre>", raw, re.S)
        check(len(prompts) == 5, "Five prompts expected in " + rel)
        readme = text(ROOT / ("README.en.md" if rel.endswith("en.html") else "README.md"))
        for prompt in prompts:
            check(unescape(prompt) in readme and manifest["guide"] in prompt, "Prompt drift in " + rel)
    for action in ("替换首页", "嵌入影片", "下载资料", "参考改编", "更新素材"):
        check("## " + action in guide, "Missing agent instructions for " + action)
    print("Handoff: reproducible homepage, asset index, embedded player and ten matching prompts")


def check_production(page):
    for base in ["source", "tools"]:
        for script in (ROOT / base).glob("*.py"):
            ast.parse(text(script), filename=str(script))
    # Read the literal plan without importing Blender or initializing output directories.
    module = ast.parse(text(ROOT / "source/plan.py"))
    expr = next(
        n.value for n in module.body if isinstance(n, ast.Assign) and n.targets[0].id == "plan"
    )
    shots = {ast.literal_eval(node.args[0]): ast.literal_eval(node.args[1]) for node in expr.elts}
    check(len(shots) == 10 and sum(shots.values()) == 1176, "Unexpected plate count or duration")
    for name in list(shots) + ["brand-poster"]:
        lookup(ROOT, "renders/" + name + ".blend")
        if name in shots:
            data = json.loads(text(ROOT / "renders/plates" / (name + ".json")))
            check(
                re.fullmatch("[a-f0-9]{64}", data["hash"]) and data["size"] > 1024,
                "Bad plate metadata",
            )
    lookup(ROOT, "edit/SiliconYahaha.blend")
    check(
        len(json.loads(text(ROOT / "assets/vsco/provenance.json"))["samples"]) == 124,
        "Instrument sample count changed",
    )
    records = text(ROOT / "release/SHA256SUMS.txt").splitlines()
    entries = {row.split("  ")[1]: row.split("  ")[0] for row in records}
    check(len(entries) == len(records) == 10, "Release file count mismatch")
    check(all(re.fullmatch("[a-f0-9]{64}", v) for v in entries.values()), "Invalid SHA-256")
    check_handoff(entries)
    links = {url.removeprefix(DOWNLOAD) for url in page.links if url.startswith(DOWNLOAD)}
    check(len(links) == 8 and links.issubset(entries), "Check download links")
    for path in [
        "README.md", "README.en.md", "PRODUCTION.md", "release/README.md",
        "docs/agent.md", "release/HOMEPAGE.md",
    ]:
        files = set(re.findall(re.escape(DOWNLOAD) + r"([A-Za-z0-9.-]+)", text(ROOT / path)))
        check(files.issubset(entries) and files, "Bad release link in " + path)
    check(
        hashlib.sha256((MEDIA / "score.m4a").read_bytes()).hexdigest()
        == entries["SiliconYahaha-Score.m4a"],
        "Score mismatch",
    )
    print(
        "Production: source syntax, 11 scenes, edit, 1,176 planned frames, 124 sample references and release inventory verified"
    )


def probe(ffprobe):
    files = [
        ("film.mp4", 1280, 720, 72, "h264", True),
        ("vertical.mp4", 720, 1280, 30, "h264", True),
        ("rabbit-loop.mp4", 960, 960, 6, "h264", False),
        ("rabbit-loop.webm", 960, 960, 6, "vp9", False),
        ("score.m4a", 0, 0, 72, None, True),
    ]
    for name, w, h, length, codec, has_audio in files:
        result = json.loads(
            subprocess.check_output(
                [
                    ffprobe,
                    "-v",
                    "error",
                    "-show_format",
                    "-show_streams",
                    "-of",
                    "json",
                    str(MEDIA / name),
                ]
            )
        )
        video = [s for s in result["streams"] if s["codec_type"] == "video"]
        sound = [s for s in result["streams"] if s["codec_type"] == "audio"]
        check(abs(float(result["format"]["duration"]) - length) < 0.08, f"Wrong duration: {name}")
        if codec:
            v = video[0]
            check(
                (v["width"], v["height"], v["codec_name"], v["avg_frame_rate"])
                == (w, h, codec, "24/1"),
                f"Video parameters: {name}",
            )
            if name.endswith(".mp4"):
                check(int(v["nb_frames"]) == length * 24, f"Wrong frame count: {name}")
        check(len(sound) == int(has_audio), f"Audio track count: {name}")
        if has_audio:
            check(
                sound[0]["codec_name"] == "aac" and sound[0]["channels"] == 2,
                f"Audio format: {name}",
            )
    print("Media: horizontal, portrait, both loops and stereo score verified with FFprobe")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--media", action="store_true", help="Fail if FFprobe is unavailable")
    args = cli.parse_args()
    page = check_site()
    check_production(page)
    ffprobe = shutil.which(os.environ.get("FILM_FFPROBE", "ffprobe"))
    if ffprobe:
        probe(ffprobe)
    elif args.media:
        cli.error("Install FFprobe or set FILM_FFPROBE")
    else:
        print("FFprobe unavailable. Skipping media checks.")


if __name__ == "__main__":
    main()
