"""A shared route file, the local file reader, ClawSwitch and a scan."""

from design import *


def cloud(d, x, y, w, c, amount=1):
    with d.trans(x, y, w / 240.0):
        d.draw(-120, -24, 240, 48, c, 24, amount)
        d.circle(-53, -32, 43, c, amount)
        d.circle(-1, -51, 56, c, amount)
        d.circle(58, -25, 39, c, amount)


def gull(d, x, y, w, ang, co=FERN):
    with d.trans(x, y, w / 124, ang):
        p = VectorPath()
        p.moveTo(-62, -12)
        p.quadTo(-19, -17, 0, 18)
        p.quadTo(16, -10, 62, -8)
        d.path(p, co, 1, 7)


def harbor(d, t):
    u = t - 18
    wash(d, "a8d5de", "f9eab8")
    d.circle(1487, 296 + 22 * sin(u * 1.4), 170, "ffe08c")
    for j, (x, y, w) in enumerate(
        [(221, 192, 321), (843, 91, 222), (1347, 329, 357), (1866, 169, 293), (60, 534, 219)]
    ):
        cloud(d, x + u * (34 + 11 * j), y, w, "fcf6de")
    for j, (x, y) in enumerate([(186, 315), (354, 373), (1585, 148)]):
        gull(d, x + 88 * u, y + 32 * sin(3 * u + j), 88 - j * 14, 17 * sin(u * 3.2 + j))
    for i in range(4):
        path = VectorPath()
        path.moveTo(-60, 1084)
        for j in range(-1, 68):
            x = j * 31
            y = (
                710
                + i * 89
                + sin(0.008 * x + u * 1.68 + 1.07 * i) * 46
                + cos(x * 0.0135 - u * 2.56) * 13
            )
            path.lineTo(x, y)
        path.lineTo(2006, 1084)
        path.close()
        d.path(path, ["6bb1b5", "559c99", "358783", "226c66"][i])
    for j in range(41):
        x = (j * 173 + u * (j % 5 + 1) * 16) % 2072 - 108
        y = 778 + (j * 39) % 349 + 6 * cos(3 * u + j)
        d.ln(x, y, x + 37 + 52 * sin(j + u), y, "f7e2a5", 4, 0.54)


def paper_icon(d, x, y, k, color, txt, txtc=WHITE):
    with d.trans(x, y, k):
        d.poly([(-86, -108), (21, -108), (86, -43), (86, 108), (-86, 108)], color)
        d.poly([(21, -108), (21, -43), (86, -43)], blend(color, "ffffff", 0.47))
        d.poly([(21, -43), (86, -43), (86, 4)], blend(color, INK, 0.132))
        sz = {"HTML": 51, "ZIP": 63, "MD": 69, "SVG": 59, "PDF": 61}.get(txt, 64)
        d.txt(txt, 1, 50, sz, txtc, "code", align="c")


def share(d, t):
    harbor(d, t)
    u = pop(17.904, 18.514, t)
    v = pop(18.212, 18.853, t)
    p = smo(19.584, 20.056, t)
    with d.trans(
        960, 491 + (1 - u) * 470 - p * 440, 0.991 + 0.029 * sin(t * 2.6), -2.93 + 1.83 * sin(t * 2)
    ):
        with d.trans(-544, -153):
            d.circle(0, 6, 88, "b57645", 0.23, 0, 11)
            d.circle(0, 0, 87, WHITE)
            d.circle(0, 0, 77, "f9d66e")
            for s in [-1, 1]:
                d.oval(22 * s, -11, 12, 24, PINE)
            d.arc(0, -6, 40, 38, 142, PINE, 7)
        d.shadow(-399, -232, 689, 160, 38, 14, 9, 4, SHADOW, 0.117)
        d.draw(-399, -232, 689, 160, CARD, 38)
        d.poly([(-396, -182), (-441, -158), (-394, -137)], CARD)
        d.txt("周末去海边？", -333, -124, 83, PINE, "sans", 800)
        if v > 0.001:
            with d.trans(
                -405,
                14 + (1 - v) * 318,
                v * (1 - 0.073 * pulse(t, 19.501, 0.073)),
                0.4 + 2.18 * (1 - v),
            ):
                d.shadow(0, 0, 1036, 331, 39, 29, 17, 2, "173f3c", 0.246)
                d.draw(0, 0, 1036, 331, CARD, 39)
                d.poly([(8, 57), (-39, 81), (6, 102)], CARD)
                paper_icon(d, 155, 164, 0.87, RED, "</>")
                d.txt("海边路线.html", 294, 153, 85, INK, "sans", 800)
                d.txt("网页文件", 299, 245, 43, "737462", "sans", 500, track=5)
                d.circle(939, 169, 55, "e3ebdc")
                arrow_tip(d, 939, 141, 939, 198, FERN, 8, 27)
    h = smo(18.817, 19.449, t)
    px = 1685 - 401 * h
    py = 1132 - 472 * h - 83 * sin(pi * h)
    if 0 < h and p < 0.55:
        cursor(d, px, py, 1.376 - 0.274 * pulse(t, 19.518, 0.061), -11 + 8 * h)
        flash(d, px, py, t, 19.48, 1, RED, 0.363)
    if p > 0.01:
        d.circle(1284, 647, 1520 * p, "f2c665")
        d.circle(1284, 647, max(0, 1520 * p - 31), PINE)
    grain(d, 0.83)


def format_tabs(d, t):
    for i, (s, c) in enumerate(
        zip(["HTML", "SVG", "MD", "PDF", "ZIP"], [TOMATO, "366e63", "218387", "b13e2c", "5f5486"])
    ):
        u = pop(20.832 + i * 0.108, 21.278 + i * 0.108, t)
        if not u:
            continue
        with d.trans(
            202 + i * 157,
            715 + 28 * math.cos(1.193 * i + 2.48 * t) + 145 * (1 - u),
            0.702 * u,
            rot=-13 + i * 5.83 + 3 * sin(t * 3 + i),
        ):
            d.shadow(-102, -127, 204, 254, 11, 20, 16, 4, "051712", 0.332)
            d.draw(-102, -127, 204, 254, CREAM, 11)
            paper_icon(d, 0, -4, 0.95, c, s)


def green_desk(d, t):
    u = t - 20
    radial(d, 1361, 414, 1524, "326653", "112f27")
    shift = 150 * math.sin(u * 0.8)
    for j in range(4):
        orbit(
            d,
            1360 + shift,
            468,
            1539 + j * 154,
            791 + j * 117,
            -25 + u * 3.9,
            MAIZE,
            2,
            0.19 - j * 0.029,
        )
    for i, (x, y, r, c) in enumerate(
        [
            (1136, 139, 25, YELLOW),
            (1629, 343, 16, WHITE),
            (1681, 825, 22, "eca364"),
            (113, 900, 17, YELLOW),
        ]
    ):
        star(
            d,
            x + 36 * math.cos(u + i * 3),
            y + 61 * math.sin(u * 0.93 + i * 2),
            r * (0.916 + 0.11 * sin(2 * u + i)),
            c,
            u * 41 + i * 16,
        )
    for j in range(5):
        x = 1324 + 703 * math.cos(j * tau / 5 + u * 0.511)
        y = 536 + 425 * math.sin(j * tau / 5 + u * 0.511)
        d.circle(x, y, 6, YELLOW, 0.54)


def reader(d, t):
    u = t - 20
    f = 1 + round(24 * u)
    green_desk(d, t)
    # The format cards clear in time for the three real phone interfaces to fan out.
    back = smo(22.681, 23.329, t)
    x0 = 150 - 1162 * back
    if back < 1:
        with d.trans(x0, 0):
            m = fall(20.055, 20.559, t)
            if m > 0:
                with d.trans(0, -25 * (1 - m)):
                    d.draw(0, 218, 77, 10, YELLOW, 5, m)
                    label(d, "微信小程序", 101, 236, 41, MAIZE, "sans", 600, 6, m)
            letters(
                d,
                "兔子阅读器",
                -8,
                455,
                153,
                WHITE,
                t,
                20.123,
                0.534,
                0.046,
                112,
                "serif",
                900,
                track=-3,
                tilt=6.7,
            )
            unfold(
                d, "从聊天记录，直接打开。", 1, 557, 50, "dfebcd", t, 20.541, 0.374, 38, "sans", 500
            )
        with d.trans(-1125 * back, 0):
            format_tabs(d, t)
    first = smo(20.31, 20.942, t)
    cross = smo(22.583, 23.24, t)
    last = smo(23.371, 24.141, t)
    k = (1 - first) * 1.023 + first * (0.862 + 0.138 * cross - 0.187 * last)
    cy = 540 - 46 * first * (1 - cross) - 58 * last
    cx = 960 + 62 * first * (1 - cross)
    d.oval(1340 - 365 * cross, 916, 359 + 932 * last, 63, "021717", 0.46, 0, 27)
    subject(d, "reader", f, cx, cy, 1920 * k)
    for i, (x, y) in enumerate([(355, 135), (1627, 751), (1569, 283)]):
        spark(d, x, y, t, 23.57 + i * 0.231, 32 - i * 3, YELLOW, 0.981)
    if last > 0.42:
        y = 938 - 35 * smo(23.86, 24.384, t)
        d.ln(620, y, 794, y, WHITE, 2, 0.44 * last)
        d.ln(1127, y, 1300, y, WHITE, 2, 0.44 * last)
        d.txt("兔子阅读器", 960, y + 12, 36, WHITE, "serif", 700, "c", last, 7)
    grain(d, 0.57)


def cross_switch(d, t):
    u = t - 26
    cool = "2c2a42"
    f = round(u * 24) + 1
    wash(d, "eee9f1", "c8cedd")
    circ = "b7adcf"
    s = pop(25.91, 26.875, t)
    d.circle(504, 493, 429 * s, circ, 0.762)
    for k in range(3):
        d.circle(504, 493, 480 + 75 * k + 17 * sin(2.351 * u + k), cool, 0.141, 2)
    d.ln(79, 933, 794, 933, cool, 2, 0.342)
    beat1 = pulse(t, 27.722, 0.132)
    beat2 = pulse(t, 28.803, 0.121)
    beat = beat1 + beat2
    for m in [27.668, 28.747]:
        k = frac(m, m + 0.547, t)
        if 0 < k < 1:
            for j in [0, 1, 2]:
                d.circle(
                    508, 498, 174 + fall(0.04 * j, 1, k) * 363, WHITE, (1 - k) ** 1.35, 6 + 5 * j
                )
    d.oval(521, 878, 495 - 60 * beat, 86, cool, 0.32, 0, 34)
    subject(d, "switch", f, 517, 504, 994)
    g = frac(26.043, 26.57, t)
    with d.trans(1003 + (1 - out(g)) * 446, 0):
        label(d, "OpenClaw Skill", 2, 298, 50, "5b5074", "code", 600, 2.6)
        d.txt("ClawSwitch", -10, 478, 139, cool, "bold", track=-5)
        brush(d, 323, 520, 457, 12, RED, fall(26.411, 26.947, t), 10)
    speed = pop(26.46, 27.016, t)
    shift = out(frac(27.758, 28.174, t))
    if speed > 0:
        with d.trans(1389, 695 + (1 - speed) * 205, speed):
            d.shadow(-399, -106, 808, 212, 108, 25, 15, 5, "3a2e54", 0.127)
            d.draw(-399, -106, 808, 212, "fffdf2", 106)
            if shift < 0.96:
                with d.clip(-336, -78, 618, 162):
                    text = "换个模型吧"
                    m = int(5 * sat((t - 26.776) / 0.631))
                    wid = d.txt(text[:m], -323, 21 - shift * 152, 69, cool, "sans", 800, track=1)
                    if t < 27.682 and int(t * 6) % 2 == 0:
                        d.draw(-315 + wid, -44, 5, 81, RED, 2)
                    for i in range(6):
                        d.circle(-319 + i * 22, 60 - shift * 152, 5, (RED if i < m else "c6bed0"))
            if shift > 0.01:
                with d.clip(-349, -77, 586, 155):
                    for i in range(29):
                        ht = (
                            12
                            + 31 * (0.5 + 0.5 * sin(i * 0.674 + u * 8.43))
                            + 10 * math.cos(i * 2.177 + u * 12)
                        )
                        ht *= 0.52 + 0.56 * abs(sin(i / 28 * pi)) + 0.24 * beat
                        x = -317 + i * 17.8
                        y = 141 * (1 - shift)
                        d.ln(x, y - ht, x, y + ht, [cool, "655278", RED][i % 3], 9)
            d.circle(303, 0, 76 - 9 * beat, RED if t < 28.75 else FERN)
            if t < 28.75:
                arrow_tip(d, 303, 30, 303, -31, WHITE, 9, 30)
            else:
                d.ln(271, -1, 297, 24, WHITE, 11)
                d.ln(297, 24, 340, -26, WHITE, 11)
                flash(d, 303, 0, t, 28.768, 0.72, FERN, 0.468)
    unfold(d, "自然语言切换模型", 1006, 892, 47, cool, t, 27.731, 0.327, 31, "sans", 600, track=3)
    grain(d, 0.84)


def orange_slice(d, x, y, r, theta):
    with d.trans(x, y, r / 136, theta):
        d.circle(0, 0, 137, "e37825")
        d.circle(0, 0, 126, "fff1ce")
        for i in range(10):
            co = ["fb9a2c", "f78023", "f9a136"][i % 3]
            a0 = i * 36 + 2
            a1 = i * 36 + 34
            p = VectorPath()
            p.moveTo(*v2(0, 0, rad((a0 + a1) / 2), 14))
            p.lineTo(*v2(0, 0, rad(a0), 99))
            p.quadTo(*v2(0, 0, rad(a0), 123), *v2(0, 0, rad(a0 + 9), 117))
            p.quadTo(*v2(0, 0, rad(a0 + 17), 121), *v2(0, 0, rad(a1 - 9), 117))
            p.quadTo(*v2(0, 0, rad(a1), 123), *v2(0, 0, rad(a1), 97))
            p.close()
            d.path(p, co)
            a = rad((a0 + a1) * 0.5)
            d.ln(*v2(0, 0, a, 60), *v2(0, 0, a, 96), WHITE, 3, 0.31)


def scan(d, t):
    u = t - 30
    f = round(24 * u) + 1
    wash(d, "fcf1cb", "f9d697")
    cx, cy = 1375, 507
    d.circle(cx + 101, cy + 40, 651, "f5b43d")
    d.circle(cx, cy, 497, "fccf5a")
    d.circle(cx, cy, 457, "ffe78d")
    d.circle(cx, cy, 428, "fff3c8", 0.72, 3)
    for i in range(23):
        th = tau * i / 23 + u * 0.192
        d.ln(*v2(cx, cy, th, 462), *v2(cx, cy, th, 489), WHITE, 3, 0.82)
    orange_slice(d, 1003 + 37 * cos(u * 2.1), 196 + 76 * sin(u * 1.5), 106, 28 * u)
    orange_slice(d, 1798 + 29 * sin(u * 2.36), 968 + 54 * cos(u * 2), 204, -18 * u)
    for j in range(7):
        t0 = (j * 0.178 + u * 0.235) % 1
        d.circle(
            cx + 390 * cos(j * 0.924 + u * 0.2),
            1007 - 941 * t0,
            8 + (j % 3) * 7,
            CARD,
            0.77 * math.sin(pi * t0),
            4,
        )
    sc = 1 - 0.044 * smo(32.471, 33.069, t)
    d.oval(cx, 941, 363, 72, "9b4e18", 0.364, 0, 26)
    subject(d, "soda", f, cx, cy, 927 * sc)
    # The sweep only happens when the label physically faces the lens.
    shadow = 1 - smo(32.601, 32.959, t)
    vis = fall(31.154, 31.647, t) * shadow
    if vis > 0:
        with d.trans(cx, cy + 0.03, 1 + 0.33 * (1 - vis)):
            frame_edges(d, -277, -147, 554, 318, 52, "183e33", 12, vis)
            frame_edges(d, -277, -147, 554, 318, 52, "ffffff", 6, vis)
    u0 = frac(31.606, 32.454, t)
    if 0 < u0 < 1:
        y = 380 + smo(0, 1, u0) * 266
        a = math.sin(pi * u0) ** 0.483
        d.draw(1068, y - 7, 614, 15, "f01d06", 8, a, 0, 16)
        d.draw(1086, y - 5, 578, 10, "ef2313", 6, a)
        d.draw(1087, y - 1.4, 576, 3, "fff9b9", 2, a)
    with d.trans(138, 0):
        letters(
            d, "扫码枪助手", -4, 425, 137, DEEP, t, 30.019, 0.517, 0.046, 98, "sans", 900, track=-6
        )
        d.txt("ScanBot", -1, 266, 96, "b73619", "italic", a=fall(30.092, 30.655, t), track=-3)
        unfold(d, "扫商品条码，问 AI。", 3, 541, 55, DEEP, t, 30.462, 0.435, 52, "sans", 600)
        with d.trans(0, 654, rot=-3.2 + 2.5 * sin(u)):
            v = fall(30.644, 31.271, t)
            if v > 0:
                with d.clip(-6, -72, 666, 322):
                    d.draw(0, 154 * (1 - v), 608, 166, "fdf8ea", 9)
                    ok = pop(32.298, 32.746, t)
                    if ok < 1:
                        barcode(d, 34, 28 + 154 * (1 - v) - 200 * ok, 545, 109, DEEP)
                    if ok > 0:
                        d.circle(83, 81 + 171 * (1 - ok), 44, FERN)
                        d.ln(63, 80 + 171 * (1 - ok), 79, 96 + 171 * (1 - ok), WHITE, 7)
                        d.ln(79, 96 + 171 * (1 - ok), 106, 66 + 171 * (1 - ok), WHITE, 7)
                        d.txt(
                            "橘子汽水", 164, 110 + 171 * (1 - ok), 72, DEEP, "serif", 900, track=7
                        )
                        star(d, 538, 72 + 171 * (1 - ok), 31, RED, u * 66)
    grain(d, 0.746)


def tools_reel(d, t):
    if t < 20:
        share(d, t)
    elif t < 26:
        reader(d, t)
    elif t < 30:
        cross_switch(d, t)
    else:
        scan(d, t)
    if abs(t - 26) < 0.3:
        cutpaper(d, t, 26, "efbc4d", "d84526", "e0dbe8", 0.484, False, True)
    if abs(t - 30) < 0.3:
        cutpaper(d, t, 30, "e04c25", "ff9436", "ffcf61", 0.486, True)
