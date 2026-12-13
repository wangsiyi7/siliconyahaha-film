"""One-sheet program with actual frames from the final voice-free encode."""

from closing import mark
from review import decoded
from design import *
from PIL import Image

stops = [
    (1.54, 0, "玉兔的工作台"),
    (4.77, 4, "点一下，出发"),
    (8.96, 8, "一张车票"),
    (14.37, 10, "下一站，兔子洞"),
    (18.90, 18, "群里的海边路线"),
    (23.81, 20, "兔子阅读器"),
    (27.50, 26, "ClawSwitch"),
    (32.17, 30, "ScanBot 扫码枪助手"),
    (38.87, 34, "GPTs Top 100"),
    (42.08, 40, "兔子榜单"),
    (44.54, 43, "兔子日历"),
    (48.75, 46, "AGI 快乐星球"),
    (51.54, 50, "写下来的东西"),
    (56.12, 54, "秦皇岛的特产"),
    (63.08, 58, "沿海边走走"),
    (70.08, 66, "生活不止，AI 不停。"),
]


def print_sheet():
    src = safe(OUT / "SiliconYahaha-Music.mp4")
    shots = decoded(src, [round(24 * s) for s, _, _ in stops], 576)
    pad = 84
    gap = 28
    wid = 576
    ht = 324
    canvas_w = 2 * pad + 4 * wid + 3 * gap
    total = 1958
    d = Page(canvas_w, total, "f6f0df")
    d.draw(0, 0, canvas_w, 16, PINE)
    d.draw(0, 0, 594, 16, RED)
    d.draw(594, 0, 266, 16, YELLOW)
    d.txt("下一站，兔子洞", pad - 5, 164, 107, PINE, "serif", 900, track=-3)
    d.ln(884, 86, 884, 172, PINE, 2, 0.45)
    d.txt("椒盐玉兔", 930, 115, 44, PINE, "serif", 900, track=3)
    d.txt("SiliconYahaha", 932, 172, 45, RED, "italic")
    d.txt("生活不止，AI 不停。", 2222, 112, 47, PINE, "sans", 800, "r", track=-2)
    d.txt("siliconyahaha.com", 2201, 174, 42, RED, "book", 400, "r")
    mark(d, 2286, 43, 5)
    d.ln(pad, 254, canvas_w - pad, 254, PINE, 2.25)
    for j, (im, (_, offset, caption)) in enumerate(zip(shots, stops)):
        x = pad + (j % 4) * (wid + gap)
        y = 287 + (j // 4) * 402
        im = from_rgb(np.asarray(im))
        d.im(im, x, y, wid, ht)
        d.draw(x + 0.5, y + 0.5, wid - 1, ht - 1, PINE, 0, 0.22, 1)
        d.txt(f"{offset // 60:02}:{offset % 60:02}", x, y + 366, 27, RED, "code", 600, track=-1.1)
        d.ln(x + 91, y + 343, x + 91, y + 366, PINE, 2, 0.38)
        is_en = caption == "ClawSwitch" or caption == "GPTs Top 100"
        d.txt(
            caption, x + 109, y + 366, 31 if is_en else 28, PINE, "bold" if is_en else "sans", 700
        )
    d.ln(pad, 1898, canvas_w - pad, 1898, PINE, 2, 0.63)
    for j in range(50):
        d.circle(pad + j * (canvas_w - 2 * pad) / 49, 1933, 7.5, PINE, 0.85)
    still(d, OUT / "SiliconYahaha-Frames.jpg", 96)
    with Image.open(safe(OUT / "SiliconYahaha-Frames.jpg")) as im:
        im.resize((1278, 979), Image.Resampling.LANCZOS).save(
            safe(PRE / "program.jpg"), quality=93, subsampling=0
        )


if __name__ == "__main__":
    print_sheet()
