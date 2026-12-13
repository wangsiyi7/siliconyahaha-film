from printshop import *


def beverage():
    w, h = 3072, 1344
    d = Page(w, h, "f37323")
    for i in range(39):
        x = w * (i + 0.5) / 39
        d.draw(x - 2, 0, 4, h, "ffd97c", a=0.195)
    for x in range(0, w, 96):
        d.circle(x, 35, 18, WHITE)
    d.draw(0, 95, w, 12, WHITE)
    d.draw(0, 120, w, 7, WHITE)
    d.draw(0, 1171, w, 7, WHITE)
    d.draw(0, 1194, w, 12, WHITE)
    for x in range(0, w, 64):
        d.draw(x, 1234, 32, 124, WHITE)
    for i in range(3):
        cx = 768 + 1536 * i
        d.txt("C I T R U S", cx, 322, 115, WHITE, "wide", align="c")
        d.txt("橘 子 汽 水", cx, 457, 113, PINE, "sans", 900, "c", track=2)
        d.circle(cx, 813, 292, WHITE)
        d.circle(cx, 813, 267, PINE)
        d.circle(cx, 813, 250, "ffb929")
        for j in range(8):
            a = j * pi / 4
            d.ln(
                cx + 50 * cos(a),
                813 + 50 * sin(a),
                cx + 209 * cos(a),
                813 + 209 * sin(a),
                WHITE,
                16,
            )
        d.circle(cx, 813, 41, WHITE)
        with d.trans(cx + 143, 555, rot=-27):
            d.oval(0, 0, 237, 105, PINE)
            d.ln(-98, 1, 56, 0, "a5c983", 6)
        for k in range(12):
            x1 = cx + 367 * cos(k * tau / 12)
            y1 = 813 + 304 * sin(k * tau / 12)
            if abs(x1 - cx) > 170:
                d.circle(x1, y1, 16, WHITE)
    cx = 1536
    d.draw(1065, 182, 942, 916, "fff7e8", 39)
    d.txt("橘子汽水", cx, 314, 76, PINE, "sans", 900, "c", track=16)
    d.txt("SPARKLING   /   CITRUS", cx, 391, 46, RED, "code", align="c")
    d.ln(1156, 449, 1916, 449, PINE, 6)
    barcode(d, 1156, 512, 760, 363, PINE)
    d.txt("6  012345 678903", cx, 951, 62, PINE, "mono", align="c", track=3)
    d.txt("条 码 示 意", cx, 1047, 40, PINE, "sans", 500, "c", track=9)
    save(d, "soda")


def keys():
    d = Page(1120, 1120, "df441c")
    for y, s in [(421, 1), (699, -1)]:
        d.ln(219, y, 901, y, WHITE, 72)
        for a in [-1, 1]:
            d.ln(560 + 341 * s, y, 560 + 160 * s, y + a * 177, WHITE, 72)
    save(d, "key")


def reports():
    for k in (0, 1):
        c0, c1, c2 = ("123d34", WHITE, "f9c46b") if k == 0 else ("bc331b", "fff3ce", "ffc155")
        d = Page(1080, 1460, c0)
        d.ln(92, 192, 987, 192, c1, 4)
        d.txt("FIELD NOTES", 92, 143, 53, c2, "code", track=6)
        d.txt("2024", 985, 143, 54, c2, "mono", align="r")
        d.txt("GPTs Top", 84, 424, 146, c1, "italic", track=-1)
        d.txt("100", 44, 889, 532, c1, "sans", 900, track=-48)
        if k == 0:
            d.txt("深度体验分析报告", 93, 1061, 82, c2, "serif", 800, track=8)
        else:
            d.txt("DEEP DIVE", 92, 1055, 102, c2, "code", track=6)
        d.ln(92, 1179, 987, 1179, c1, 4)
        d.txt(
            "椒盐玉兔" if k == 0 else "SiliconYahaha",
            92,
            1338,
            66,
            c1,
            "sans" if k == 0 else "book",
            700,
            track=2,
        )
        d.txt("中文" if k == 0 else "EN", 983, 1335, 55, c1, "sans", 500, "r")
        for i in range(20):
            d.draw(870 + i * 5, 1385, 2, 22, c2)
        d.draw(44, 0, 6, 1460, c1, a=0.13)
        save(d, "book%d" % k)


def months():
    for i in range(3):
        a, b, c = [
            ("fef4d6", "c14626", PINE),
            ("dce9c9", PINE, "ba3918"),
            ("fae2b0", "b23722", PINE),
        ][i]
        d = Page(1190, 1150, a)
        d.txt("兔子日历", 97, 257, 64, c, "sans", 800, track=4)
        d.txt("2024", 1099, 255, 71, c, "mono", align="r")
        d.ln(89, 310, 1103, 310, c, 4)
        d.txt(str(10 + i), 552, 856, 646, b, "sans", 900, "c", track=-56)
        d.ln(89, 933, 1103, 933, c, 4)
        d.txt("AI 大事件月刊", 94, 1059, 68, c, "serif", 800, track=5)
        d.txt(["OCT", "NOV", "DEC"][i], 1091, 1059, 64, c, "mono", align="r")
        save(d, "month%d" % i)


beverage()
keys()
reports()
months()
