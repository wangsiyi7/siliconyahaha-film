"""Opening, the real picker and the Rabbit Hole express."""

from design import *


# The opening negative used cubic filtering for full-size 3D camera plates.
# Keep it even at 1:1, so the edge response matches the theatrical master.
def camera_plate(d, name, frame):
    image = plate(name, frame)
    area = rect(0, 0, image.width(), image.height())
    d.c.drawImageRect(image, area, area, sampling, sk.Paint(AntiAlias=True))


# The paper was printed with straight alpha, including inside the tilted ticket.
# Filtering premultiplied grain here changes the result at low opacity.
@lru_cache(maxsize=1)
def paper_grain():
    g = np.random.default_rng(88)
    a = g.standard_normal((H, W), dtype="float32")
    b = g.standard_normal((H // 3, W // 3), dtype="float32")
    c = a * 2.74 + b.repeat(3, 0).repeat(3, 1) * 1.52
    rgba = np.empty((H, W, 4), np.uint8)
    rgba[:, :, :3] = np.where(c[:, :, None] > 0, 255, 0)
    rgba[:, :, 3] = np.abs(c).clip(0, 22).astype(np.uint8)
    return sk.Image.fromarray(
        rgba,
        colorType=sk.ColorType.kRGBA_8888_ColorType,
        alphaType=sk.AlphaType.kUnpremul_AlphaType,
    )


def print_grain(d, a=1):
    d.c.drawImage(paper_grain(), 0, 0, fast_sampling, sk.Paint(Alphaf=a))


def workbench(d, t):
    camera_plate(d, "workbench", 1 + round(t * FPS))
    # The first beat belongs to the blinking eyes. Ink greetings follow the waving paw.
    for idx, (at, x, y, l, ang) in enumerate(
        [(1.37, 1380, 491, 85, -34), (1.459, 1411, 533, 99, -9), (1.545, 1416, 573, 73, 16)]
    ):
        k = frac(at, at + 0.935, t)
        if not 0 < k < 1:
            continue
        shift = out(k) * 36
        a = rad(ang)
        x -= 64 * smo(1.5, 2.61, t)
        y += 15 * sin(k * tau)
        x1, y1 = v2(x, y, a, shift)
        x2, y2 = v2(x, y, a, shift + l * math.sin(k * pi) ** 0.48)
        d.ln(x1 + 2, y1 + 3, x2 + 2, y2 + 3, "a46431", 13, 0.49)
        d.ln(x1, y1, x2, y2, WHITE, 11)
    spark(d, 904, 278, t, 2.028, 24, WHITE, 0.49)
    spark(d, 842, 331, t, 2.205, 14, WHITE, 0.446)


def pick(d, t):
    a = smo(5.099, 6.13, t)
    b = smo(6.322, 7.224, t)
    c = smo(7.488, 8.137, t)
    f = math.floor((t - 6.208) * FPS + 0.29)
    k = 1.447 + (0.021 * smo(3.75, 5.27, t)) + a * 1.581 + 0.128 * b + 0.636 * c
    cx = 720 + 11 * smo(4, 5.34, t) + a * 290 + 10 * b - 27 * c
    cy = 373 + a * 91 + 52 * b + 2 * c
    x0, y0 = 960 - k * cx, 540 - k * cy
    with d.trans(x0, y0, k * 0.5):
        d.im("home_pick.png" if t >= 6.208 else "home.png", 0, 0, quick=True)
        if 0 <= f < 12:
            d.im("hops/%02d.png" % f, 2 * 814, 2 * 205, quick=True)
    # A sketched underline on the actual result, after the actual CSS hop.
    if t >= 6.605:
        with d.trans(x0, y0, k):
            u = fall(6.76, 7.214, t)
            brush(d, 1256, 653, 41, 1.5, RED, u, 1.16)
    k0 = smo(5.131, 6.145, t)
    k1 = smo(6.488, 7.316, t)
    k2 = smo(7.515, 7.86, t)
    px = 960 + (1845 - 960) * (1 - k0) + k0 * (1042 - cx) * k + 662 * k1
    py = 540 + (1226 - 540) * (1 - k0) + k0 * (422 - cy) * k + 650 * k1 - 124 * math.sin(k0 * pi)
    if 5.22 < t < 7.86:
        flash(d, px, py, t, 6.206, 0.734, ORANGE, 0.41)
        cursor(
            d,
            px,
            py,
            (1.12 + 0.32 * k0 - 0.232 * pulse(t, 6.216, 0.049)) * (1 - k2),
            -11 + 8 * k0 + 9 * k1,
        )


def railmap(d, t, col1="1b443b", col2="0e302b", light=False):
    fill(d, lin_grad(0, 0, W, H, [col1, col2]))
    line = "fbecbb" if not light else "317459"
    with d.trans(960 - 88 * (t % 20), 534, rot=-8):
        for i in range(-18, 31):
            d.ln(i * 103, -1014, i * 103, 1014, line, 1.6, 0.096, False)
        for i in range(-12, 12):
            d.ln(-1940, i * 103, 3620, i * 103, line, 1.6, 0.093, False)
    with d.trans(960 - 46 * t, 540 + 18 * cos(t), rot=-7):
        for i, offset in enumerate([-1, 1]):
            p = VectorPath()
            p.moveTo(-1635, offset * 210)
            p.lineTo(-668, offset * 210)
            p.quadTo(-590, offset * 210, -530, offset * 270)
            p.lineTo(-344, offset * 461)
            p.quadTo(-298, offset * 508, -210, offset * 508)
            p.lineTo(472, offset * 508)
            p.quadTo(564, offset * 508, 634, offset * 431)
            p.lineTo(900, offset * 140)
            p.quadTo(942, offset * 99, 1003, offset * 99)
            p.lineTo(2201, offset * 99)
            c = [YELLOW, ORANGE][i]
            d.path(p, c, 0.68, 17)
            for x, y in [
                (-935, 210),
                (-670, 210),
                (-450, 352),
                (-198, 508),
                (180, 508),
                (470, 508),
                (790, 260),
                (1130, 99),
            ]:
                d.circle(x, y * offset, 21, c)
                d.circle(x, y * offset, 12, "f8eed5" if light else "224639")
        d.ln(943, -990, 943, 1100, line, 8, 0.22)
        for i in range(5):
            d.circle(943, -870 + i * 410, 18, line, 0.66, 5)
    printer(d, t, line, 0.45)


def ticket(d, t):
    u = pop(7.664, 8.342, t)
    m = fall(8.26, 9.64, t)
    z = pull(9.623, 10.15, t)
    x = mix(895, 960, u) + 9 * sin((t - 8) * 2) - 148 * z
    y = mix(1125, 511, u) + 12 * sin(t * 3.4) - 132 * z + 6 * pulse(t, 9.201, 0.036)
    k = mix(0.685, 0.908, u) + 0.021 * m + 0.22 * z
    with d.trans(x, y, k, -10 + 5.6 * m + 6.2 * z):
        with d.trans(-826, -277):
            d.shadow(0, 0, 1652, 554, 24, 48, 35, 8, "070e09", 0.43)
            p = VectorPath()
            p.addRoundRect(rect(0, 0, 1652, 554), 27, 27)
            for yy in [0, 554]:
                q = VectorPath()
                q.addCircle(1241, yy, 28)
                p = sk.Op(p, q, sk.PathOp.kDifference_PathOp)
            d.c.save()
            d.c.clipPath(p, True)
            d.draw(0, 0, 1652, 554, "fff0d6")
            d.draw(0, 0, 1652, 88, "c64421")
            d.txt("RABBIT  HOLE", 59, 61, 45, WHITE, "code", track=5)
            d.txt("AI   EVENTS", 1179, 60, 39, WHITE, "mono", align="r", track=4)
            d.txt("线上  →  线下", 1443, 61, 40, WHITE, "sans", 700, "c")
            d.txt("下一站，", 62, 314, 112, PINE, "sans", 800)
            d.txt("兔子洞", 562, 321, 170, PINE, "serif", 900, track=5)
            d.ln(65, 392, 1177, 392, PINE, 3)
            d.txt("未来活动", 65, 488, 53, RED, "sans", 700)
            arrow(d, 336, 467, 102, RED, 8)
            d.txt("往期回看", 515, 488, 53, PINE, "sans", 700)
            d.txt("SY   008", 1177, 488, 41, FERN, "mono", align="r", track=4)
            dash(d, 1241, 38, 1241, 520, PINE, 0.745, 3, 17, 13)
            barcode(d, 1304, 365, 281, 93, PINE)
            d.txt("SILICONYAHAHA", 1443, 510, 28, FERN, "code", align="c", track=3)
            for i in range(8):
                d.ln(1278, 130 + i * 27, 1620, 130 + i * 27, "dfae79", 1.8, 0.46)
            ringmark(d, 1449, 224, 116, RED, t, 9.196)
            with d.trans(0, 0, 0.978):
                print_grain(d, 0.91)
            d.c.restore()
        for ix in range(9):
            th = tau * ix / 9
            r = fall(8.267, 8.752, t)
            a = uniform(t, 8.26, 8.762)
            if a <= 0.001:
                continue
            ax, ay = 906 * cos(th), 354 * sin(th)
            d.ln(
                ax * (1 + 0.047 * r),
                ay * (1 + 0.046 * r),
                ax * (1 + 0.102 * r),
                ay * (1 + 0.143 * r),
                WHITE,
                7,
                a,
            )


def next_stop(d, t):
    if t < 7.984:
        pick(d, t)
    else:
        railmap(d, t - 8)
    if t > 7.646:
        if t < 7.984:
            with d.fade(smo(7.67, 7.988, t)):
                railmap(d, t - 8)
        ticket(d, t)
    if t > 9.58:
        u = frac(9.59, 10, t)
        # A punch in the stub opens directly on the train.
        x, y = 1541 - 541 * u, 414 + 126 * u
        r = 1821 * u**2.232
        d.circle(x, y, r + 37 * u, CREAM)
        d.circle(x, y, r + 24 * u, TOMATO)
        d.circle(x, y, r, FERN)
        if r > 1:
            d.c.save()
            aperture(d, x, y, r - 1)
            camera_plate(d, "station", 1)
            d.c.restore()


def station_shot(d, t):
    camera_plate(d, "station", 1 + round((t - 10) * 24))
    spark(d, 1621, 476, t, 14.542, 21, WHITE, 0.79)
    spark(d, 1584, 431, t, 14.718, 13, WHITE, 0.664)


def arrivals(d, t):
    # A camera print tucked behind the transit pass.
    railmap(d, t - 15.8, "eff0da", "dbdfc6", True)
    q = pop(15.841, 16.411, t)
    r = pop(15.95, 16.581, t)
    with d.trans(572, 504 + (1 - q) * 774, 0.983, rot=-9 + 4 * fall(15.9, 17.717, t)):
        d.shadow(-456, -351, 912, 715, 1, 27, 23, 9, SHADOW, 0.274)
        d.draw(-456, -351, 912, 715, "fffcf3")
        d.im("still-station.jpg", -422, -317, 844, 487)
        d.txt("周末，线下见！", -399, 297, 77, PINE, "hand", 700)
        d.txt("AI  EVENTS", 406, 301, 28, RED, "mono", align="r", track=3)
        with d.trans(21, -331, rot=-7):
            d.draw(-142, -39, 284, 78, "dbb267", 0, 0.611)
    with d.trans(
        1383 + 716 * (1 - r), 531, 1 + 0.014 * sin(t * 3), rot=5.33 - 3 * smo(15.87, 17.91, t)
    ):
        d.shadow(-397, -326, 794, 652, 16, 23, 11, 12, SHADOW, 0.22)
        d.draw(-397, -326, 794, 652, CARD, 16)
        with d.clip(-397, -326, 794, 652, 16):
            d.draw(-397, -326, 794, 212, DEEP)
            d.txt("兔子洞", -345, -177, 113, WHITE, "serif", 900)
            d.txt("线下活动库", 337, -177, 42, WHITE, "sans", 600, "r", track=1)
            d.circle(-395, 72, 20, "e1e5ce")
            d.circle(395, 72, 20, "e1e5ce")
            dash(d, -370, 72, 368, 72, PINE, 0.38, 3)
            for j, s in enumerate(["未来活动", "往期回看"]):
                u = fall(16.161 + 0.143 * j, 16.62 + 0.143 * j, t)
                d.circle(-304, -9 + 170 * j, 23, [RED, PINE][j])
                d.txt(s, -235, -9 + 170 * j + 28, 75, PINE, "sans", 750)
                if u > 0:
                    arrow(d, 188 + (1 - u) * 301, -8 + 170 * j, 113, [RED, PINE][j], 9)
            d.ln(-351, 245, 351, 245, PINE, 2, 0.31)
            label(d, "SILICONYAHAHA   /   RABBIT HOLE", -342, 296, 24, PINE, "code", track=3)
    ringmark(d, 989, 744, 122, RED, t, 17.174, txt="已到站", rot=-9.5)
    print_grain(d)


def opening(d, t):
    if t < 4:
        workbench(d, t)
    elif t < 7.646:
        pick(d, t)
    elif t < 10:
        next_stop(d, t)
    elif t < 16:
        station_shot(d, t)
    elif t < 18:
        arrivals(d, t)
    if abs(t - 4) < 0.3:
        cutpaper(d, t, 4, "1a4438", "d24c24", "f0ead6", 0.492)
    if abs(t - 16) < 0.3:
        cutpaper(d, t, 16, "cf4f27", "f7d778", "f3f2de", 0.451, True)
