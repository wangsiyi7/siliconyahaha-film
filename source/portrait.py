"""A native portrait recut. Recompose every shot around a 9:16 centre of interest."""

from finish import *
from tools_reel import paper_icon, gull, orange_slice, cloud
from archive_reel import chartbox, speech
from closing import mark, waves

VW, VH = 1080, 1920


def vx(x):
    return 540 + x


def vy(y):
    return 960 + y


@lru_cache(maxsize=2)
def grad_v(c1, c2):
    p = Page(VW, VH)
    p.draw(0, 0, VW, VH, lin_grad(0, 0, 650, 1920, [c1, c2]))
    return p.snapshot()


def wash_v(d, c1, c2):
    d.c.drawImage(grad_v(c1, c2), 0, 0)


def noise_v(d, a=0.85):
    with d.trans(1080, 0, 1, 90):
        grain(d, a)


def push_v(d, t, at, cols, duration=0.385, reverse=False):
    u = frac(at - duration / 2, at + duration / 2, t)
    if not 0 < u < 1:
        return
    with d.trans(540, 960, rot=180 if reverse else 0):
        for i, c in enumerate(cols):
            x = mix(823, -857, smo(0.06 * i, 0.448 + 0.04 * i, u))
            x1 = mix(821, -869, smo(0.46 + 0.069 * i, 0.873 + 0.061 * i, u))
            d.poly([(x, -974), (x1, -974), (x1 - 173, 976), (x - 173, 976)], c)


def camera(d, s, f, center, gain=1, y=0.5):
    im = plate(s, f)
    ww = im.height() * VW / VH / gain
    hh = im.height() / gain
    x0 = max(0, min(im.width() - ww, im.width() * center - ww * 0.5))
    y0 = max(0, min(im.height() - hh, im.height() * y - hh * 0.5))
    d.im(im, 0, 0, VW, VH, src=(x0, y0, ww, hh), quick=True)


def dark(d, k=0.85, top=False):
    if top:
        d.draw(0, 0, 1080, 736, lin_grad(0, 0, 0, 736, [col("081d17", k), col("102319", 0)]))
    else:
        d.draw(0, 968, 1080, 952, lin_grad(0, 968, 0, 1920, [col("102820", 0), col("081b16", k)]))


def section(d, n, c, hi):
    d.txt("SiliconYahaha", 86, 192, 44, c, "italic")
    d.txt(f"{n:02}  /  08", 994, 188, 37, c, "code", align="r", track=1.2)
    d.ln(87, 233, 990, 233, c, 2.2, 0.26)
    d.ln(87, 233, 87 + 903 * n / 8, 233, hi, 6)
    d.circle(87 + 903 * n / 8, 233, 9, hi)


def name_top(d, t, at, name, sub, c, stroke="serif", sz=137, track=-4):
    width = tw(name, sz, stroke, 900, track)
    if width > 946:
        sz *= 938 / width
    letters(d, name, 540, 451, sz, c, t, at - 0.088, 0.341, 0.019, 76, stroke, 900, "c", track, 6)
    unfold(d, sub, 540, 567, 53, c, t, at + 0.032, 0.333, 50, "sans", 600, "c", 2)


def workbench(d, t):
    f = 17 + round(t * 24)
    center = 0.624 - 0.046 * smo(0.46, 2, t)
    camera(d, "workbench", f, center)
    dark(d, 0.777)
    k = fall(0.019, 0.492, t)
    y = 1380 + 53 * (1 - k)
    d.draw(84, y - 60, 353, 94, "ffe2b0", 48, k)
    d.txt("椒盐玉兔", 260, y + 8, 52, FERN, "serif", 900, "c", k, track=4)
    letters(d, "点一下兔子，", 79, 1532, 103, WHITE, t, 0.094, 0.376, 0.036, 66, "sans", 900)
    letters(d, "会去哪儿？", 74, 1686, 139, YELLOW, t, 0.385, 0.394, 0.042, 90, "sans", 900)
    for i in range(2):
        spark(d, 904 - 63 * i, 1481 + 59 * i, t, 0.76 + 0.196 * i, 51 - i * 17, WHITE, 0.937)
    flash(d, 871, 884, t, 1.396, 0.656, WHITE, 0.433)


def website(d, t):
    k = smo(2.481, 3.347, t)
    zoom = VW / 405 + 0.122 * k
    x = 540 - 202.5 * zoom
    y = -924 * k + 12 * sin((t - 2) * 2.02)
    fillv = "f4f2eb"
    d.draw(0, 0, VW, VH, fillv)
    with d.trans(x, y, zoom * 0.5):
        d.im("phone-page.png" if t < 3.336 else "phone-pick.png", 0, 0, quick=True)
    if t > 2.72:
        a = smo(2.766, 3.277, t)
        px = mix(1061, x + 211 * zoom, a)
        py = mix(2026, y + 756 * zoom, a) - 146 * sin(a * pi)
        cursor(d, px, py, 1.83 - 0.317 * pulse(t, 3.326, 0.055))
        flash(d, px, py, t, 3.325, 1.277, RED, 0.408)
        if t > 3.437:
            brush(d, x + 333 * zoom, y + 923 * zoom, 38 * zoom, 6, RED, fall(3.45, 3.757, t), 5)


def route(d, t):
    a = t - 4
    if t < 6:
        f = 1 + round(a * 24)
        cx = 0.581 + 0.15 * smo(3.97, 5.364, t) - 0.068 * smo(5.467, 6.011, t)
        camera(d, "station", f, cx)
    else:
        f = 65 + round((t - 6) * 39)
        cx = 0.651 + 0.08 * smo(6, 6.451, t) - 0.049 * smo(6.535, 8, t)
        camera(d, "station", f, cx)
    dark(d, 0.676)
    shade = pop(3.899, 4.459, t)
    with d.trans(532, 1490 + 410 * (1 - shade), 1, rot=-3.053 + 0.914 * sin(a * 2)):
        d.shadow(-447, -178, 894, 356, 28, 16, 13, 5, "241e16", 0.23)
        d.draw(-447, -178, 894, 356, CREAM, 28)
        with d.clip(-447, -178, 894, 356, 28):
            d.draw(-447, -178, 894, 88, RED)
            d.txt("01   /   08", -376, -116, 37, WHITE, "code")
            d.txt("线下 AI 活动库", 376, -117, 40, WHITE, "sans", 700, "r", track=3)
            d.txt("下一站，", -381, 51, 74, INK, "sans", 800)
            d.txt("兔子洞", -69, 57, 105, FERN, "serif", 900)
            d.ln(-374, 111, 377, 111, FERN, 2, 0.43)
            dash(d, 286, -62, 286, 86, FERN, 0.551, 3, 12, 11)
            arrow(d, 327, 19, 76, RED, 10)
    if t > 5.68:
        q = pop(5.68, 5.899, t)
        d.circle(866, 296, 135 * q, CREAM)
        ringmark(d, 866, 296, 121, "b53619", t, 5.8, "线下见", 14)
    if t > 6.69:
        spark(d, 821, 684, t, 6.848, 51, YELLOW, 0.512)
        spark(d, 881, 628, t, 7.052, 29, WHITE, 0.412)


def tabs_v(d, t):
    wash_v(d, "306a52", "112d29")
    section(d, 2, WHITE, YELLOW)
    name_top(d, t, 8, "兔子阅读器", "微信里，直接读网页。", WHITE)
    u = t - 8
    for j in range(3):
        orbit(
            d, 555, 1099, 1367 + 110 * j, 663 + 112 * j, -48 + u * 15, MAIZE, 2, 0.239 - j * 0.041
        )
    for j, (x, y, txt, c) in enumerate(
        [
            (160, 833, "HTML", TOMATO),
            (902, 922, "SVG", "197b73"),
            (162, 1381, "MD", "50743c"),
            (890, 1431, "PDF", RED),
        ]
    ):
        v = pop(8.177 + j * 0.097, 8.581 + j * 0.097, t)
        if v > 0:
            with d.trans(
                x,
                y + 39 * sin(u * 3 + j),
                0.901 * v,
                rot=(-1) ** (j + 1) * (14 + 5 * sin(u * 3 + j)),
            ):
                d.draw(-101, -129, 202, 258, WHITE, 8)
                paper_icon(d, 0, 0, 1, c, txt)
    f = 17 + round(24 * u)
    # Only the central phone. The technique crops a rendered 3D move, not the landscape trailer.
    image = plate("reader", f)
    ww = 2120
    d.oval(542, 1634, 541, 83, "001e16", 0.468, 0, 36)
    d.im(image, 540 - ww * 0.676, 1159 - ww * 9 / 32, ww, quick=True)
    d.txt("HTML   SVG   Markdown   PDF   ZIP", 540, 1778, 38, CREAM, "mono", align="c", track=1.6)
    noise_v(d, 0.57)


def key_v(d, t):
    wash_v(d, "ede8f1", "c5c9e0")
    darkink = "2c2a42"
    section(d, 3, darkink, RED)
    name_top(d, t, 10, "ClawSwitch", "说句话，切换模型。", darkink, "bold", 148, -6)
    u = t - 10
    impact = pulse(t, 10.848, 0.069) + pulse(t, 11.398, 0.066)
    for i in range(3):
        d.circle(
            540,
            1069,
            456 + 95 * i + 33 * impact,
            "9a83ae",
            0.751 if i == 0 else 0.419,
            0 if i == 0 else 2,
        )
    d.oval(541, 1463, 564 - 49 * impact, 76, darkink, 0.379, 0, 29)
    subject(d, "switch", 1 + round(u * 48), 540, 1063, 1012)
    with d.trans(540, 1628 + 224 * (1 - pop(10.142, 10.638, t))):
        d.draw(-384, -91, 768, 182, WHITE, 92)
        d.txt("换个模型吧"[: int(sat((u - 0.244) / 0.514) * 5)], -298, 23, 68, darkink, "sans", 800)
        d.circle(282, 0, 64 - 9 * impact, RED if u < 1.407 else PINE)
        if u < 1.407:
            arrow_tip(d, 282, 24, 282, -26, WHITE, 8, 23)
        else:
            d.ln(248, -3, 275, 23, WHITE, 11)
            d.ln(275, 23, 313, -24, WHITE, 11)
            flash(d, 282, 1, t, 11.415, 0.628, PINE, 0.428)
    noise_v(d)


def scan_v(d, t):
    u = t - 12
    wash_v(d, "ffefc1", "f4c05e")
    section(d, 4, PINE, RED)
    name_top(d, t, 12, "扫码枪助手", "ScanBot   ·   商品条码识别", PINE, "sans", 139)
    for j in range(3):
        d.circle(556, 1124, 574 - 74 * j, ["ef9f35", "f4b645", "ffd872"][j])
    orange_slice(d, 181 + 42 * cos(u * 3), 803 + 52 * sin(u * 2), 144, 54 * u)
    orange_slice(d, 914, 1476 + 70 * sin(u * 3), 193, -41 * u)
    d.oval(540, 1557, 419, 77, "853609", 0.229, 0, 22)
    subject(d, "soda", 1 + round(u * 48), 540, 1099, 1026)
    p = smo(12.526, 12.813, t) * smo(13.57, 13.304, t)
    if p:
        frame_edges(d, 240, 941, 600, 339, 48, PINE, 15, p)
        frame_edges(d, 240, 941, 600, 339, 48, WHITE, 8, p)
        k = smo(12.784, 13.249, t)
        if 0 < k < 1:
            y = 945 + k * 336
            d.draw(216, y - 11, 649, 22, "f62616", 11, 1, 0, 20)
            d.draw(220, y - 7, 641, 14, "f12917", 7)
            d.draw(229, y - 2, 624, 4, WHITE, 2)
    d.draw(189, 1585, 704, 170, WHITE, 20)
    if t < 13.135:
        barcode(d, 247, 1616, 581, 104, PINE)
    else:
        d.txt("橘子汽水", 539, 1699, 75, PINE, "serif", 900, "c", track=8)
        star(d, 786, 1662, 43, RED, 50 * u)
        flash(d, 272, 1668, t, 13.134, 0.561, RED, 0.468)
    noise_v(d)


def books_v(d, t):
    wash_v(d, "49795e", "0d2d25")
    section(d, 5, WHITE, YELLOW)
    u = t - 14
    unfold(d, "GPTs Top", 540, 431, 134, WHITE, t, 13.921, 0.358, 81, "italic", 400, "c", -3)
    for j in range(3):
        d.circle(540, 1128, 458 + j * 68 + 24 * sin(3 * u), MAIZE, 0.167, 2)
    k = smo(13.89, 14.511, t)
    count = min(100, int(100.53 * k))
    d.txt("%03d" % count, 520, 669, 252, YELLOW, "sans", 900, "c", track=-13)
    for j in range(2):
        star(d, 216 + j * 632, 566, 33 + 17 * sin(u * 4.2 + j), YELLOW, u * 72)
    d.oval(540, 1501, 713, 82, "001c1a", 0.423, 0, 23)
    subject(d, "reports", 1 + round(u * 48), 540, 1111, 1064)
    unfold(d, "两份百页报告", 540, 1717, 83, WHITE, t, 14.306, 0.481, 55, "serif", 900, "c", 5)
    noise_v(d)


def rank_v(d, t):
    u = t - 16
    wash_v(d, "e4efdc", "b6d1bf")
    section(d, 6, PINE, RED)
    name_top(d, t, 16, "兔子榜单", "谁在影响 AI 圈？", PINE)
    for j in range(9):
        d.ln(101, 717 + 86 * j, 977, 717 + 86 * j, PINE, 1.739, 0.135)
        d.ln(137 + 101 * j, 645, 137 + 101 * j, 1537, PINE, 1.739, 0.135)
    for j, (x, h, c) in enumerate([(256, 281, "cc9035"), (504, 493, RED), (752, 672, FERN)]):
        k = pop(15.962 + j * 0.141, 16.438 + j * 0.141, t)
        if k > 0:
            chartbox(d, x, 1454, 217, h * k, 91, c, 3 - j, t)
    a = fall(16.407, 17.06, t)
    with d.trans(
        815 - 56 * smo(16.914, 17.81, t), 754 + 126 * smo(16.914, 17.827, t), a + 0.001, -38
    ):
        d.ln(0, 174, 0, 433, "63371b", 67)
        d.ln(7, 201, 7, 423, "8a562e", 31)
        d.draw(-38, 177, 76, 85, "e7ac38", 12)
        d.circle(0, 0, 179, "784322", 1, 36)
        d.circle(0, -2, 179, "ffd374", 1, 24)
        d.circle(0, 0, 157, "e0fbe6", 0.246)
        d.arc(0, 0, 137, 168, 252, WHITE, 15, 0.847)
    unfold(
        d,
        "统计口径   /   数据洞察   /   排名",
        540,
        1667,
        49,
        PINE,
        t,
        16.414,
        0.421,
        38,
        "sans",
        700,
        "c",
    )
    noise_v(d)


def month_v(d, t):
    u = t - 18
    wash_v(d, "f7e6c3", "edc187")
    section(d, 7, PINE, RED)
    d.circle(540, 1096, 536, "f0b765")
    d.circle(540, 1096, 492, "f4c980")
    d.circle(540, 1096, 459, WHITE, 0.74, 3)
    f = 1 + round(u * 36)
    # A folded leaf passes behind a header printed on the same stock.
    subject(d, "calendar", f, 540, 845, 1857)
    d.c.save()
    d.c.clipRect(rect(0, 0, 1080, 583), True)
    wash_v(d, "f7e6c3", "edc187")
    d.c.restore()
    d.ln(75, 592, 1005, 592, "a66c3e", 2, 0.44)
    section(d, 7, PINE, RED)
    name_top(d, t, 18, "兔子日历", "2024 年 AI 大事件月刊", PINE)
    d.ln(221, 1671, 862, 1671, PINE, 4, 0.44)
    pick = 10 + int(f >= 23) + int(f >= 43)
    for j, k in enumerate([10, 11, 12]):
        x = 223 + j * 317
        d.circle(x, 1671, 81, [PINE, "fbedcb", RED][0 if k < pick else 1 if k > pick else 2])
        d.txt(str(k), x, 1695, 78, WHITE if k <= pick else FERN, "code", align="c")
    noise_v(d)


def happy_v(d, t):
    u = t - 20
    wash_v(d, "16303c", "173d39")
    section(d, 8, WHITE, YELLOW)
    name_top(d, t, 20, "AGI 快乐星球", "每周梗图精选", YELLOW, "sans", 123, -6)
    r = random.Random(180)
    for i in range(55):
        x = (r.random() * 1130 - 65 * u) % 1130
        y = 636 + r.random() * 1143
        if i % 7 == 0:
            star(d, x, y, 19 + 8 * sin(u * 3.283 + i), YELLOW, u * 29 + i * 31)
        else:
            d.circle(x, y, r.random() * 4 + 2, WHITE, 0.5 + 0.37 * sin(i + u * 4.75))
    for j in range(3):
        orbit(d, 541, 1076, 1531 + j * 142, 585 + 138 * j, -21 + u * 13, MAIZE, 2, 0.29 - j * 0.062)
    subject(d, "smile-orbit", 1 + round(48 * u), 543, 1093, 1148)
    speech(
        d,
        282,
        757 + 25 * cos(u * 4),
        ":-)",
        RED,
        WHITE,
        pop(20.171, 20.491, t),
        -14 + 8 * cos(u * 2),
        80,
    )
    speech(d, 821, 1421 + 25 * sin(u * 4), "?!", WHITE, RED, pop(20.773, 21.17, t), 16, 85)
    with d.trans(534, 1684 + 119 * (1 - pop(20.491, 20.934, t)), rot=-1.3 + 2 * sin(u * 2)):
        d.draw(-392, -71, 784, 142, MAIZE, 17)
        d.txt("最终版_真的最终版.png", 0, 23, 56, PINE, "sans", 700, "c")
    noise_v(d, 0.74)


def note_v(d, t):
    u = t - 22
    wash_v(d, "e7d4b2", "efdda8")
    with d.trans(540, 944 + 637 * (1 - pop(21.82, 22.377, t)), rot=-3.127 + 2.41 * smo(22, 24, t)):
        d.shadow(-471, -770, 942, 1540, 2, 43, 31, 8, SHADOW, 0.21)
        d.draw(-471, -770, 942, 1540, WHITE, 4)
        for j in range(16):
            x = -445 + j * 56
            for y in [-759, 734]:
                d.poly(
                    [(x, y), (x + 27, y), (x + 1, y + 26), (x - 26, y + 26)],
                    [RED, "366e75"][j % 2],
                    0.946,
                )
        label(d, "BLOG   /   路上的见闻", -397, -627, 41, RED, "sans", 700, 2)
        gull(d, 307, -634 + 21 * sin(4 * u), 109, 11 * sin(u * 2), PINE)
        letters(
            d,
            "秦皇岛的特产",
            0,
            -383,
            126,
            PINE,
            t,
            21.964,
            0.339,
            0.025,
            71,
            "serif",
            900,
            "c",
            -5,
        )
        letters(
            d,
            "到底是什么？",
            18,
            -211,
            128,
            RED,
            t,
            22.338,
            0.344,
            0.031,
            76,
            "serif",
            900,
            "c",
            -5,
        )
        brush(d, -183, -167, 446, 11, RED, fall(22.692, 23.081, t), 9)
        d.im("coast-sail.jpg", -402, -73, 804, 626, src=(35, 135, 1015, 793), quick=True)
        waves(d, -367, 619, 0.856, "3d7476", 0.866, 0, 2 * u)
        d.txt("Qinhuangdao", 361, 665, 49, PINE, "italic", align="r")
    ringmark(d, 892, 897, 116, RED, t, 22.289, "秦皇岛", 12)
    noise_v(d)


def travel_v(d, t):
    u = t - 24
    f = 88 + round(u * 51)
    camera(d, "coast", f, 0.531 + 0.137 * smo(24.099, 25.919, t))
    dark(d, 0.657)
    unfold(d, "走啊，", 95, 1436, 100, WHITE, t, 23.973, 0.36, 55, "serif", 900)
    letters(
        d, "去海边找找。", 81, 1628, 133, WHITE, t, 24.276, 0.39, 0.044, 94, "serif", 900, track=-4
    )
    brush(d, 233, 1686, 323, 14, "f7d173", fall(24.882, 25.261, t), 8)


def end_v(d, t, still=False):
    wash_v(d, "f8efd9", "edddba")
    u = t - 26
    d.oval(530, 1216, 740, 96, "815426", 0.253, 0, 27)
    for i in range(2):
        orbit(d, 540, 833, 1070 + i * 88, 607 + i * 78, -26 + u * 6, "a87e41", 2.4, 0.52 - i * 0.14)
    k = pop(25.924, 26.552, t)
    f = 56 if still else 1 + round(u * 24)
    subject(d, "loop", f, 540, 802 + 110 * (1 - k), 1058 * (0.72 + 0.28 * k))
    letters(d, "椒盐玉兔", 540, 307, 145, PINE, t, 25.922, 0.425, 0.047, 92, "serif", 900, "c", 2)
    unfold(d, "生活不止，AI 不停。", 548, 1373, 72, PINE, t, 26.132, 0.44, 64, "sans", 800, "c", -2)
    brush(d, 552, 1406, 231, 9, RED, fall(27.1, 27.54, t), 7)
    a = fall(26.241, 26.798, t)
    if a > 0.001:
        y = round(1440 + (1 - a) * 170)
        with d.fade(a):
            d.shadow(84, y, 296, 296, 22, 21, 7, 3, SHADOW, 0.143)
            mark(d, 84, y, 8)
            d.txt("siliconyahaha.com", 420, y + 128, 51, PINE, "bold", track=-1.6)
            d.txt("扫码逛逛", 426, y + 206, 44, RED, "sans", 700, track=5)
            arrow_tip(d, 720, y + 193, 660, y + 193, RED, 6, 22)
    spark(d, 870, 481, t, 26.942, 42, WHITE, 0.811)
    spark(d, 158, 1063, t, 27.416, 33, WHITE, 0.822)
    noise_v(d)


def portrait(d, t):
    if t < 2:
        workbench(d, t)
    elif t < 4:
        website(d, t)
    elif t < 8:
        route(d, t)
    elif t < 10:
        tabs_v(d, t)
    elif t < 12:
        key_v(d, t)
    elif t < 14:
        scan_v(d, t)
    elif t < 16:
        books_v(d, t)
    elif t < 18:
        rank_v(d, t)
    elif t < 20:
        month_v(d, t)
    elif t < 22:
        happy_v(d, t)
    elif t < 24:
        note_v(d, t)
    elif t < 26:
        travel_v(d, t)
    else:
        end_v(d, t)
    for beat, repeat, palette in [
        (2, False, [PINE, RED, PAPER]),
        (4, True, [RED, YELLOW, FERN]),
        (8, False, [MAIZE, RED, FERN]),
        (12, True, [FERN, RED, YELLOW]),
        (18, False, [PINE, RED, MAIZE]),
        (22, True, [RED, YELLOW, WHITE]),
        (26, False, [FERN, ORANGE, MAIZE]),
    ]:
        if abs(t - beat) < 0.2:
            push_v(d, t, beat, palette, 0.366, repeat)
    if 19.856 < t < 20.129:
        d.circle(543, 1072, 1268 * (smo(19.852, 20, t) if t < 20 else smo(20.129, 20, t)), YELLOW)
    if abs(t - 24) < 0.15:
        d.draw(0, 0, VW, VH, WHITE, a=0.88 * pulse(t, 23.973, 0.054))


def proof_v():
    secs = [
        0.13,
        0.97,
        1.59,
        2.27,
        3.33,
        3.74,
        4.16,
        5.28,
        6.46,
        7.42,
        8.41,
        9.54,
        10.67,
        11.74,
        12.64,
        13.15,
        13.59,
        14.77,
        15.48,
        16.42,
        17.61,
        18.33,
        18.73,
        19.48,
        20.38,
        21.19,
        22.98,
        23.58,
        24.34,
        25.49,
        26.38,
        26.97,
        28.34,
        29.87,
    ]
    for kk, start in enumerate([0, 18]):
        a = secs[start : start + 18]
        w = 228
        h = 406
        out = Page(w * 6, h * 3, "1c2421")
        for j, s in enumerate(a):
            d = Page(VW, VH, scale=0.425)
            portrait(d, round(s * 24) / 24)
            x, y = j % 6 * w, j // 6 * h
            out.im(d.snapshot(), x, y, w - 4, h - 4, quick=True)
            out.draw(x, y, 51, 22, INK)
            out.txt(str(s), x + 2, y + 16, 15, WHITE, "code")
        still(out, PRE / f"portrait-{kk}.jpg", 96)
    screen.close()


def render_v():
    path = safe(plates / "portrait.first.mkv")
    p = makepipe(path, VW, VH)
    stamp("Begin portrait")
    try:
        for f in range(720):
            d = Page(VW, VH)
            portrait(d, f / 24)
            if f == 1:
                stamp("First shot")
            if f % 48 == 47:
                stamp("Portrait", f + 1)
            frame = np.asarray(d.snapshot())
            p.stdin.write(memoryview(frame))
            del d, frame
    finally:
        p.stdin.close()
        rc = p.wait()
        screen.close()
    if rc:
        raise RuntimeError(rc)
    check(path, 720, VW, VH)
    os.replace(path, safe(plates / "portrait.mkv"))
    d = Page(VW, VH)
    end_v(d, 28.8, True)
    d.save(OUT / "SiliconYahaha-Short-Cover.png")


if __name__ == "__main__":
    if "proof" in sys.argv:
        proof_v()
    if "render" in sys.argv:
        render_v()
