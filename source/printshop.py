from ink import *
from PIL import Image


def save(d, f):
    d.save(ASSET / (f + ".png"))


def desk():
    d = Page(720, 840, "b73919")
    d.txt("FIELD NOTES", 58, 97, 38, WHITE, "code", track=3)
    d.ln(58, 140, 662, 140, WHITE, 3)
    d.txt("GPTs Top", 55, 282, 75, WHITE, "italic")
    d.txt("100", 24, 600, 340, WHITE, "book", track=-25)
    d.ln(58, 700, 662, 700, WHITE, 3)
    d.txt("深度体验报告", 61, 780, 37, WHITE, "serif", 700, track=7)
    d.txt("01", 660, 778, 39, WHITE, "mono", align="r")
    save(d, "redbook")
    d = Page(720, 880, "c2d5b3")
    d.txt("微信小程序", 57, 98, 42, PINE, "sans", 600, track=2)
    d.ln(59, 135, 663, 135, FERN, 3)
    d.txt("兔子", 49, 342, 131, PINE, "sans", 900)
    d.txt("阅读器", 49, 489, 131, PINE, "sans", 900)
    d.txt("Rabbit Reader", 58, 602, 57, PINE, "italic")
    d.txt("HTML   PDF   MD", 55, 821, 37, PINE, "code", track=2)
    d.circle(590, 737, 78, RED)
    d.txt("</>", 590, 760, 63, WHITE, "code", align="c")
    save(d, "sagebook")
    d = Page(1680, 560, "fff0d8")
    d.draw(0, 0, 1680, 82, "215748")
    d.txt("RABBIT  HOLE     /     AI  EVENTS", 60, 57, 40, WHITE, "code", track=2)
    d.txt("线下见", 1615, 57, 42, WHITE, "sans", 600, "r", track=13)
    d.txt("下一站，", 65, 325, 110, PINE, "sans", 800)
    d.txt("兔子洞", 532, 325, 156, PINE, "serif", 900)
    d.ln(70, 395, 1135, 395, PINE, 3)
    d.txt("未来活动", 71, 496, 53, RED, "sans", 700)
    arrow(d, 346, 475, 123, RED, 9)
    d.txt("往期回看", 531, 496, 53, PINE, "sans", 700)
    for y in range(95, 560, 35):
        d.ln(1240, y, 1240, y + 17, PINE, 3)
    barcode(d, 1313, 309, 290, 138, PINE)
    d.txt("SY  /  008", 1458, 507, 34, PINE, "code", align="c", track=4)
    d.circle(1458, 189, 79, RED)
    arrow(d, 1405, 189, 105, WHITE, 11)
    save(d, "deskpass")
    d = Page(860, 480, "f5ead0")
    d.ln(35, 155, 824, 155, FERN, 4)
    d.ln(35, 401, 824, 401, FERN, 3)
    d.txt("兔子的工作台", 37, 116, 71, PINE, "serif", 900, track=2)
    d.txt("SiliconYahaha", 40, 314, 99, RED, "italic")
    d.txt("北京     /     BEIJING", 36, 450, 30, FERN, "sans", 500)
    for i in range(3):
        star(d, 666 + 56 * i, 88, 25, ORANGE)
    save(d, "deskname")
    d = Page(1800, 1800, "20493d")
    for j in range(121):
        for v in [True, False]:
            d.ln(
                *((j * 15, 0, j * 15, 1800) if v else (0, j * 15, 1800, j * 15)),
                "adc7a1",
                2 if j % 5 == 0 else 1,
                0.38 if j % 5 == 0 else 0.19,
            )
    d.draw(75, 75, 1650, 1650, "bed3ac", 0, 0.61, 3)
    for j in range(8):
        d.circle(300, 300, (j + 1) * 26, "bed3ac", 0.45, 2)
    save(d, "mat")
    d = Page(1400, 1200, "fffaeb")
    for j in range(30):
        d.ln(15, 50 + 40 * j, 1380, 50 + 40 * j, "9cb5c1", 1.5, 0.7)
    d.ln(164, 0, 164, 1200, RED, 2, 0.5)
    d.txt("把生活写进去。", 226, 364, 113, FERN, "hand", track=5)
    d.txt("SiliconYahaha", 770, 960, 64, RED, "italic")
    save(d, "notes")
    im = Image.open(SITE / "assets_rabbit-reader-interface.png").convert("RGB")
    for i, (x, y) in enumerate([(0, 1078), (1130, 2210), (2260, 3340)]):
        im.crop((x, 0, y, 2400)).save(safe(ASSET / ("screen%d.png" % i)))


if __name__ == "__main__":
    desk()
