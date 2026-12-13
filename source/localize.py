"""An optional English text track and searchable chapter markers, matched to the final cut."""

from paths import *
import re, json

translations = [
    "Where will a tap on this rabbit take us?",
    "Welcome to SiliconYahaha’s workbench.",
    "Next stop, the Rabbit Hole.",
    "Find a local talk that catches your eye.",
    "Meet the people behind the screen.",
    "Someone shared a web page in the chat.",
    "Rabbit Reader opens it right in WeChat.",
    "Want to switch AI models? Just say so.",
    "Scan a barcode and ask AI what it is.",
    "A hundred GPTs, tried one by one.",
    "The result? Two 100-page reports.",
    "See how the rankings are calculated.",
    "Flip back through the year in AI.",
    "Time for a meme break.",
    "The blog takes a different turn.",
    "What’s the local specialty in Qinhuangdao?",
    "Let’s go find out by the sea.",
    "SiliconYahaha.",
    "Life goes on. So does AI.",
]
stops = [
    (0, "玉兔的工作台"),
    (4, "点击官网里的玉兔"),
    (8, "下一站，兔子洞"),
    (18, "兔子阅读器"),
    (26, "ClawSwitch"),
    (30, "ScanBot 扫码枪助手"),
    (34, "GPTs Top 100"),
    (40, "兔子榜单"),
    (43, "兔子日历"),
    (46, "AGI 快乐星球"),
    (50, "博客与秦皇岛明信片"),
    (58, "去海边找找"),
    (66, "生活不止，AI 不停。"),
]


def at(t):
    return "00:%02d:%02d.000" % (t // 60, t % 60)


def make():
    web = folder(OUT / "website")
    z = safe(OUT / "SiliconYahaha.zh-CN.srt").read_text(encoding="utf-8-sig").strip().split("\n\n")
    assert len(z) == len(translations)
    en = []
    vtt = []
    for i, block in enumerate(z):
        key, time, text = block.split("\n", 2)
        assert int(key) == i + 1
        line = translations[i]
        assert len(line) <= 42
        en.append("\n".join([key, time, line]))
        tm = time.replace(",", ".")
        if i in (17, 18):
            tm += " line:6% position:50% align:center"
        vtt.append("\n".join([key, tm, line]))
    put(OUT / "SiliconYahaha.en.srt", "\ufeff" + "\n\n".join(en) + "\n")
    put(web / "film.en.vtt", "WEBVTT\n\n" + "\n\n".join(vtt) + "\n\n")
    chapters = []
    for i, ((a, title), (b, _)) in enumerate(zip(stops, stops[1:] + [(72, "")])):
        assert a < b
        chapters.append(f"{i + 1}\n{at(a)} --> {at(b)}\n{title}")
    put(web / "film.chapters.vtt", "WEBVTT\n\n" + "\n\n".join(chapters) + "\n\n")
    print("Text tracks", len(z), "lines per language,", len(chapters), "chapters.")


if __name__ == "__main__":
    make()
