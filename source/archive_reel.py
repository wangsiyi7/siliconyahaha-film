"""Scientific stationery, the monthly archive and the bright side of AI."""

from design import *


def inventory(d, t):
    u = t - 34
    w = frac(34.006, 35.531, t)
    n = min(100, int(math.floor((2 * w - w * w) * 100.37)))
    wash(d, "f9f2dd", "f0dfbd")
    printer(d, t, "814525")
    with d.trans(169 - 62 * (1 - out(w * 3)), 138 + 7 * sin(2 * u), rot=-1.65 + u):
        d.shadow(-37, -38, 773, 808, 2, 28, 22, 5, "633e1f", 0.188)
        d.draw(-37, -38, 773, 808, "fff9e7")
        d.ln(-5, 65, 694, 65, FERN, 2)
        label(d, "体验记录", 10, 37, 35, PINE, "sans", 800, 6)
        d.txt("FIELD NOTES", 681, 36, 31, PINE, "code", align="r", track=3)
        for j in range(100):
            x = 38 + j % 10 * 68
            y = 117 + (j // 10) * 67
            q = frac(j, j + 1, min(100, (2 * w - w * w) * 100.37))
            d.circle(x, y, 22, PINE, 0.18, 2)
            if q > 0:
                if j in [9, 21, 33, 46, 59, 72, 85, 97, 99]:
                    star(d, x, y, 35 * back(q), RED, 38 + q * 57)
                else:
                    radius = 23 * back(q)
                    d.circle(x, y, radius, FERN if j % 4 else "4b7359")
                    d.ln(x - 9, y, x - 2, y + 7, CREAM, 3.7, q)
                    d.ln(x - 2, y + 7, x + 10, y - 7, CREAM, 3.7, q)
        # A strip of semitransparent tape holds the proof sheet down.
        with d.trans(343, -31, rot=-4):
            d.draw(-120, -31, 240, 62, "eac36c", 0, 0.65)
    with d.trans(1396, 510, 1 + 0.061 * pulse(t, 35.557, 0.121)):
        d.txt("GPTs", -327, -159, 118, PINE, "italic", track=-4)
        d.txt("TOP", 286, -161, 47, RED, "code", align="r", track=6)
        d.ln(-330, -113, 292, -113, PINE, 3)
        d.txt(f"{n:03}", -21, 237, 387, RED if n == 100 else PINE, "sans", 900, "c", track=-20)
        d.ln(-333, 297, 301, 297, PINE, 3)
        d.txt("个 GPTs，亲自试过。", -327, 368, 44, INK, "serif", 700, track=4)
    if t > 35.413:
        flash(d, 1737, 406, t, 35.494, 0.94, RED, 0.393)
    grain(d)


def reports(d, t):
    u = t - 36
    f = round(u * 24) + 1
    radial(d, 489, 417, 1221, "759875", "102d27")
    for k in range(4):
        x = 503 + 28 * sin(u * 1.107)
        y = 540 + 8 * cos(u)
        d.circle(x, y, 463 + 41 * k, MAIZE, 0.14, 2)
    # The two volumes separate from a single stack.
    v = smo(37.17, 38.234, t)
    d.oval(512, 866, 557 + 218 * v, 78, "001c13", 0.38, 0, 34)
    subject(d, "reports", f, 523, 525, 973 + 69 * v)
    fadein = fall(36.047, 36.609, t)
    with d.trans(1082 + 285 * (1 - fadein), 0):
        label(d, "深度体验报告", -5, 210, 49, YELLOW, "serif", 800, 8, fadein)
        d.ln(-1, 250, 680, 250, "fcf1c8", 2, 0.399 * fadein)
        unfold(d, "GPTs Top", -4, 429, 146, CREAM, t, 36.116, 0.491, 61, "italic", 400, track=-4)
        letters(
            d, "100", -16, 749, 361, CREAM, t, 36.267, 0.543, 0.059, 151, "sans", 900, track=-24
        )
        star(d, 647, 559, 52 * pop(36.483, 36.97, t), YELLOW, u * 38)
        d.ln(1, 804, 679, 804, "fcf1c8", 2, 0.41 * fadein)
        unfold(d, "两份百页报告", -1, 886, 53, YELLOW, t, 37.339, 0.519, 66, "sans", 700, track=3)
        unfold(d, "PDF", 679, 884, 46, CREAM, t, 37.58, 0.493, 48, "mono", 400, align="r", track=5)
    for j in range(3):
        spark(d, 183 + j * 31, 335 - j * 53, t, 37.747 + j * 0.091, 21 - j * 3, MAIZE, 0.684)
    grain(d, 0.862)


def chartbox(d, x, y, w, h, dpt, co, num, t):
    # Parallel projection of three stepped pieces of painted wood.
    dx, dy = dpt, -0.44 * dpt
    x0 = x - w * 0.5
    x1 = x + w * 0.5
    d.poly([(x0, y), (x1, y), (x1 + dx, y + dy), (x0 + dx, y + dy)], "323331", 0.133)
    d.draw(x0, y - h, w, h, co)
    d.poly(
        [(x1, y), (x1, y - h), (x1 + dx, y + dy - h), (x1 + dx, y + dy)], blend(co, "27312a", 0.22)
    )
    d.poly(
        [(x0, y - h), (x1, y - h), (x1 + dx, y - h + dy), (x0 + dx, y - h + dy)],
        blend(co, "fff6da", 0.37),
    )
    if h > 72:
        with d.clip(x0, y - h, w, h):
            d.txt(str(num), x, y - h + 134, 138, "fff3cf", "italic", align="c")
            for j in range(5):
                d.ln(
                    x0 + 25, y - 16 - j * 14, x0 + 49 - (j % 2) * 9, y - 16 - j * 14, CREAM, 2, 0.69
                )


def ranks(d, t):
    u = t - 40
    wash(d, "e1eddb", "c6d9c8")
    # Oversized transparent graph paper turns into a small stage.
    x0, y0 = 1415, 818
    for j in range(-10, 11):
        y = y0 + j * 53
        d.ln(906, y, 1921, y, "506f57", 1.7, 0.165)
    for j in range(11):
        x = 921 + j * 98
        d.ln(x, 246, x, 968, "506f57", 1.6, 0.149)
    for i, (w, h, colr) in enumerate(
        [(221, 231, "e4a032"), (221, 408, "d65331"), (221, 602, "286856")]
    ):
        x = 1031 + 247 * i + 52 * math.cos(u * 0.766)
        k = pop(40.041 + i * 0.196, 40.854 + i * 0.196, t)
        if k > 0:
            chartbox(d, x, 846, w, h * k, 86, colr, 3 - i, t)
    # An optical magnifier crosses the top edges on the last beat.
    a = fall(40.812, 41.538, t)
    if a > 0:
        x = 1636 + 460 * (1 - a) - 161 * smo(41.418, 42.784, t)
        y = 258 + 132 * smo(41.667, 42.521, t) + 34 * sin(u * 3)
        with d.trans(x, y, rot=-41 + 9 * math.sin(u * 2.38)):
            d.ln(0, 163, 0, 383, "463228", 58)
            d.ln(8, 176, 8, 377, "865333", 28)
            d.draw(-36, 166, 72, 72, "d8a53e", 9)
            d.circle(0, 0, 175, "6e4e21", 1, 28)
            d.circle(0, -3, 175, "f1c562", 1, 19)
            d.circle(0, -4, 161, "ecffe5", 0.201)
            d.arc(0, 0, 130, 185, 250, WHITE, 13, 0.88)
            d.arc(0, 0, 149, 9, 72, WHITE, 5, 0.75)
    with d.trans(128, 0):
        unfold(d, "AI 媒体影响力", 6, 271, 58, RED, t, 39.96, 0.473, 57, "sans", 800, track=2)
        letters(
            d, "兔子榜单", -8, 486, 169, DEEP, t, 40.063, 0.515, 0.053, 107, "sans", 900, track=-8
        )
        for i, s in enumerate(["统计口径", "数据洞察", "榜单结果"]):
            m = fall(40.358 + 0.183 * i, 40.84 + 0.183 * i, t)
            y = 611 + i * 99 + 48 * (1 - m)
            d.circle(27, y - 17, 24, DEEP, m, 3)
            if m > 0.31:
                d.ln(16, y - 16, 24, y - 8, DEEP, 4, m)
                d.ln(24, y - 8, 39, y - 28, DEEP, 4, m)
            d.txt(s, 83, y, 54, DEEP, "serif", 800, a=m, track=5)
        brush(d, 91, 830, 241, 12, RED, fall(41.342, 41.828, t), 6)
    grain(d)


def calendar(d, t):
    u = t - 43
    f = round(u * 24) + 1
    wash(d, "f3d8b1", "f8edcb")
    d.circle(572, 509, 552, "edb871")
    d.circle(572, 509, 512, "f2c884")
    d.circle(572, 509, 471, "fff4cd", 0.82, 3)
    for i in range(24):
        th = math.radians(i * 15 + u * 8)
        d.ln(*v2(572, 509, th, 480), *v2(572, 509, th, 499), PINE, 4, 0.64)
    d.oval(573, 870, 623, 85, "8e3819", 0.288, 0, 24)
    fnum = 10 + int(f >= 23) + int(f >= 43)
    subject(d, "calendar", f, 573, 248, 1721)
    with d.trans(1113, 0):
        unfold(d, "2024", -9, 303, 144, RED, t, 42.9, 0.42, 62, "italic", 400, track=-6)
        letters(
            d, "兔子日历", -8, 511, 152, PINE, t, 43.029, 0.514, 0.058, 118, "serif", 900, track=-3
        )
        unfold(d, "AI 大事件月刊", 4, 631, 58, DEEP, t, 43.171, 0.477, 54, "sans", 600, track=3)
        d.ln(46, 779, 529, 779, PINE, 4, 0.43)
        for j, k in enumerate([10, 11, 12]):
            x = 62 + 220 * j
            s = 1 + 0.16 * pulse(t, [43.112, 43.918, 44.745][j], 0.17)
            with d.trans(x, 779, s):
                d.circle(0, 0, 58, [PINE, "f8ebc9", RED][0 if k < fnum else 1 if k > fnum else 2])
                d.circle(0, 0, 58, PINE, 0.33, 3)
                d.txt(str(k), 0, 19, 55, WHITE if k <= fnum else FERN, "code", align="c")
    grain(d)


def sparkles(d, u):
    g = random.Random(545)
    for j in range(83):
        x = (g.uniform(-100, 1960) - u * (5 + j % 4 * 8)) % 2060 - 70
        y = g.uniform(-33, 1111)
        if x < 880 and 167 < y < 879:
            continue
        a = 0.346 + 0.257 * math.sin(0.982 * j + 2.997 * u)
        if j % 7 == 0:
            star(d, x, y, 16 + 4 * a, MAIZE, j * 26 + u * 32, a)
        else:
            d.circle(x, y, 1.947 + j % 4, WHITE, a)
    for i in range(2):
        k = (u * 0.56 + 0.428 * i + 0.22) % 1
        x = 1950 - 1477 * k
        y = 23 + k * 391 + 608 * i
        d.ln(x, y, x + 115, y - 30, MAIZE, 2, math.sin(k * pi) ** 3 * 0.55)
        d.circle(x, y, 5, WHITE, 0.97 * math.sin(k * pi) ** 2)


def speech(d, x, y, text, c, co, k, angle=0, size=68):
    if k <= 0:
        return
    w = tw(text, size, "code") + 65
    with d.trans(x, y, k, angle):
        d.draw(-w * 0.5, -61, w, 122, c, 48)
        d.poly([(-18, 47), (-43, 87), (27, 58)], c)
        d.txt(text, 0, 21, size, co, "code", align="c")


def planet(d, t):
    u = t - 46
    f = round(u * 24) + 1
    radial(d, 1378, 474, 1585, "2d5250", "102634")
    sparkles(d, u)
    for i in range(3):
        orbit(
            d,
            1362,
            529,
            1363 + 223 * i,
            533 + 169 * i,
            -12 - 9 * sin(u + 0.565 * i),
            CREAM,
            2,
            0.138,
        )
    with d.trans(143, 0):
        letters(
            d,
            "AGI",
            -8,
            355,
            216,
            WHITE,
            t,
            46.011,
            0.517,
            0.081,
            123,
            "bold",
            800,
            track=-12,
            tilt=13,
        )
        letters(
            d,
            "快乐星球",
            -7,
            580,
            161,
            YELLOW,
            t,
            46.166,
            0.494,
            0.048,
            151,
            "sans",
            900,
            track=-6,
            tilt=12,
        )
        label(d, "每周梗图精选", 3, 698, 55, WHITE, "serif", 700, 6, fall(46.664, 47.241, t))
        v = pop(47.154, 47.699, t)
        if v:
            with d.trans(311, 815 + 129 * (1 - v), v, rot=-1.73 + 2 * sin(u * 2)):
                d.draw(-309, -54, 633, 108, "fff1d4", 14)
                d.draw(-285, -24, 53, 47, RED, 4)
                d.poly([(-283, 12), (-267, -8), (-256, 5), (-249, 0), (-234, 16)], WHITE)
                d.circle(-248, -13, 6, WHITE)
                d.txt("最终版_真的最终版.png", -205, 16, 44, PINE, "sans", 700)
    subject(d, "smile-orbit", f, 1363, 522, 1121)
    speech(
        d,
        1062,
        181 + 23 * math.sin(u * 2.76),
        ":-)",
        TOMATO,
        WHITE,
        pop(46.721, 47.171, t),
        -14 + 7 * math.sin(u * 3),
    )
    speech(
        d,
        1702,
        829 + 15 * math.sin(u * 3.1),
        "?!",
        CREAM,
        RED,
        pop(48.021, 48.436, t),
        7 + 5 * math.sin(u * 4),
        76,
    )
    for j in range(3):
        spark(d, 1651 + 80 * j, 201 + j * 31, t, 46.827 + 0.156 * j, 28, YELLOW, 1.036)
    grain(d, 0.76)


def archive_reel(d, t):
    if t < 36:
        inventory(d, t)
    elif t < 40:
        reports(d, t)
    elif t < 43:
        ranks(d, t)
    elif t < 46:
        calendar(d, t)
    else:
        planet(d, t)
    if 35.732 < t < 36.309:
        a = smo(35.732, 36, t) if t < 36 else smo(36.309, 36, t)
        d.circle(1337, 512, 1527 * a, RED)
        d.circle(1337, 512, max(0, 1527 * a - 56), PINE)
    if abs(t - 40) < 0.3:
        cutpaper(d, t, 40, "d2a54a", "efe6bb", "dbead5", 0.456, True)
    if abs(t - 43) < 0.3:
        cutpaper(d, t, 43, "20553e", "e8bc67", "f3d8b1", 0.478, False, True)
    if 45.692 < t < 46.334:
        a = smo(45.692, 46, t) if t < 46 else smo(46.334, 46, t)
        x = 573 + 802 * smo(45.692, 46.334, t)
        d.circle(x, 514, 1647 * a, "f09335")
        d.circle(x, 514, max(0, 1647 * a - 43), YELLOW)
        if a > 0.39:
            for k in (-1, 1):
                d.oval(x + k * 57, 514 - 31, 27 * a, 54 * a, PINE)
            d.arc(x, 517, 108, 31, 149, PINE, 16, a)
