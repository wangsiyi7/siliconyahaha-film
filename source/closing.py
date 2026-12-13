"""From the actual blog list to Qinhuangdao. Image area and QR area are independent."""

from design import *
from tools_reel import gull

SITE_URL = "https://siliconyahaha.com/"


@lru_cache(maxsize=1)
def matrix():
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, box_size=8, border=4)
    qr.add_data(SITE_URL)
    qr.make(fit=True)
    return qr.get_matrix()


def mark(d, x, y, unit=7, c=PINE, bg="fffef8"):
    rows = matrix()
    extent = unit * len(rows)
    d.draw(x, y, extent, extent, bg, 21)
    # Coalesce contiguous dark modules; edges are aligned to whole pixels.
    for j, row in enumerate(rows):
        start = None
        for k, s in enumerate(row + [False]):
            if s and start is None:
                start = k
            if start is not None and not s:
                d.draw(x + start * unit, y + j * unit, (k - start) * unit, unit, c)
                start = None
    return extent


@lru_cache(maxsize=1)
def metrics():
    # Pull the displayed counts from the site's own archive.
    index = safe(SITE / "writing_index.html")
    if not index.is_file():
        return json.loads(safe(ASSET / "archive-counts.json").read_text(encoding="utf8"))["counts"]
    html = index.read_text(encoding="utf8")
    pairs = re.findall(r"(文章|梗图|活动)\s*<small[^>]*>(\d+)</small>", html)
    return pairs if len(pairs) == 3 else [("文章", "32"), ("梗图", "47"), ("活动", "18")]


def blog(d, t):
    u = t - 50
    enter = smo(50.195, 51.357, t)
    go = smo(51.902, 53.094, t)
    k = 1.48 + 0.198 * enter + 1.505 * go
    x0 = -90 - 27 * enter - 116 * go
    y0 = -2 - 123 * enter + go * (542 - 872.1 * k + 125)
    fill(d, "f4f2eb")
    with d.trans(x0, y0, k * 0.5):
        d.im("blog_long.png", 0, 0, quick=True)
    for j, (s, nm) in enumerate(metrics()):
        v = pop(50.452 + 0.253 * j, 51.193 + 0.253 * j, t)
        a = smo(51.809 + j * 0.049, 52.37 + j * 0.049, t)
        if v <= 0 or a >= 1:
            continue
        x = 1494 + (1 - v) * 780 + 829 * a + 13 * sin(t * 3.71 + j * 1.673)
        y = 275 + j * 214 + 22 * sin(u * 2.71 + j)
        bg, c = [(MAIZE, INK), (FERN, WHITE), ("cb4626", WHITE)][j]
        with d.trans(x, y, 0.988 + 0.03 * sin(j + u), [-6.5, 3, -4][j] + 3 * sin(2 * u + j)):
            d.shadow(-284, -99, 568, 198, 15, 25, 13, 6, SHADOW, 0.21)
            d.draw(-284, -99, 568, 198, bg, 15)
            d.txt(s, -233, 26, 71, c, "serif", 900)
            d.txt(nm, 218, 43, 121, c, "italic", 400, "r", track=-7)
            dash(d, -18, -87, -18, 88, c, 0.451, 2, 11, 9)
            star(d, 9, -62, 9, c)
    if t > 52.614:
        with d.trans(x0, y0, k):
            m = fall(52.592, 53.248, t)
            p = paint("fbd15e", 0.77)
            p.setBlendMode(sk.BlendMode.kMultiply)
            with d.trans(244, 864.73, rot=-0.63):
                d.draw(0, -5, 182 * m, 23, p, 1.3)
            brush(d, 253, 885, 162, 2, RED, fall(53.025, 53.413, t), 1.9)
    c = smo(52.58, 53.437, t)
    if c > 0:
        x = 1853 - 854 * c
        y = 985 - 423 * c - 107 * sin(c * pi)
        cursor(d, x, y, 1.31 - 0.253 * pulse(t, 53.534, 0.062))
        flash(d, x, y, t, 53.51, 0.691, RED, 0.364)


def waves(d, x, y, k, c, opacity=0.653, tilt=0, phase=0):
    with d.trans(x, y, k, tilt):
        for i in range(4):
            path = VectorPath()
            for j in range(53):
                pos = (j * 7, i * 19 + 12 * sin(phase + j * 0.195))
                if j == 0:
                    path.moveTo(*pos)
                else:
                    path.lineTo(*pos)
            d.path(path, c, opacity, 3)


def film(d, t):
    u = t - 54
    # Three different exposures on a strip of film, photographed in the coastal miniature.
    bx = 1621 + 24 * sin(u * 1.34)
    by = -465 + out(0.8 * u) * 122 - 208 * u
    with d.trans(bx, by, 0.995, rot=10.78 - 3.63 * smo(54, 57.89, t)):
        d.shadow(-355, -184, 710, 3600, 3, 26, 12, -11, SHADOW, 0.357)
        d.draw(-355, -184, 710, 3600, "232a27")
        for j in range(49):
            for a in [-1, 1]:
                d.draw(318 * a - 15, -104 + j * 64, 31, 41, "fae6c4", 6)
        for j, (src, box) in enumerate(
            [
                ("lamp", (1251, 0, 669, 585)),
                ("sail", (7, 281, 898, 788)),
                ("gull", (303, 42, 601, 523)),
                ("bike", (1057, 288, 860, 754)),
                ("face", (567, 98, 966, 850)),
                ("lamp", (1251, 0, 669, 585)),
            ]
        ):
            y = j * 559
            with d.clip(-283, y, 566, 488, 4):
                d.im("coast-" + src + ".jpg", -283, y, 566, 488, src=box, quick=True)
            d.txt(f"QHD    {j + 1:02}", -267, y + 529, 23, "fed49e", "mono", track=3)
            d.txt("35 mm", 268, y + 529, 23, "fed49e", "mono", align="r", track=2)
            d.poly([(-102, y + 527), (-92, y + 513), (-82, y + 527)], "fed49e")


def postcard(d, t):
    u = t - 54
    wash(d, "f8eed6", "ebdbb6")
    for j in range(17):
        d.ln(0, 151 + 60 * j, 1920, 151 + 60 * j, "a88349", 1.36, 0.118)
    with d.trans(
        628,
        537 + 12 * sin(u * 2.07) + 470 * (1 - pop(53.74, 54.45, t)),
        0.94,
        rot=-3.416 + 1.114 * sin(u),
    ):
        d.shadow(-587, -422, 1257, 844, 6, 31, 17, -8, SHADOW, 0.211)
        d.draw(-587, -422, 1257, 844, "fffbef", 5)
        with d.clip(-587, -422, 1257, 844, 4):
            for j in range(30):
                x = -631 + j * 61
                for y in [-431, 399]:
                    d.poly(
                        [(x, y), (x + 29, y), (x + 1, y + 34), (x - 27, y + 34)],
                        [RED, "366e75"][j % 2],
                        0.946,
                    )
        d.txt("2026.05.03", -482, -264, 41, RED, "mono", track=2)
        d.txt("路上的见闻", -183, -261, 41, FERN, "sans", 600, track=4)
        d.ln(-478, -216, 408, -216, PINE, 2, 0.295)
        for j in range(2):
            gull(
                d,
                268 + j * 96,
                -305 - 29 * j + 15 * sin(u * 3 + j),
                93 - j * 26,
                12 * sin(u * 3 + j),
                PINE,
            )
        letters(
            d,
            "秦皇岛的特产，",
            -493,
            -21,
            126,
            PINE,
            t,
            54.061,
            0.5,
            0.034,
            89,
            "serif",
            900,
            track=-4,
        )
        letters(
            d,
            "到底是什么？",
            -493,
            161,
            143,
            RED,
            t,
            54.58,
            0.524,
            0.047,
            107,
            "serif",
            900,
            track=-7,
        )
        brush(d, -197, 211, 437, 13, RED, fall(55.415, 55.981, t), 9)
        waves(d, -71, 282, 0.591, "30767b", 0.79, 0, u * 1.9)
        d.txt("Qinhuangdao", -482, 331, 56, FERN, "italic")
    film(d, t)
    ringmark(d, 943, 798, 111, "b8422a", t, 54.279, "秦皇岛", -18)
    grain(d)


def surf(d, t):
    frame = round((t - 58) * 24) + 1
    d.im(plate("coast", frame), 0, 0)
    if abs(t - 61.456) < 0.122:
        d.draw(0, 0, 1920, 1080, "fff4d2", a=0.48 * pulse(t, 61.475, 0.041))


def final_art(d, t, heading=True, still=False):
    u = t - 66
    v = 1 if still else pop(65.871, 66.679, t)
    # Warm daylight, subtle paper texture, a slow orbital line and the true animated clay loop.
    wash(d, "f6ead1", "e8d6b4")
    x, y = 1361, 516
    for i in range(2):
        orbit(
            d,
            x + 42,
            y + 41,
            1012 + i * 88,
            652 + i * 59,
            -29 + u * 2,
            "af8241",
            2.5,
            0.418 - i * 0.099,
        )
    for i in range(3):
        a = u * 0.447 + 2.23 * i + 1.634
        xx = x + 550 * sin(a)
        yy = y + 327 * cos(a) + 56
        # Rotate by the same angle as the elliptical track.
        with d.trans(x + 42, y + 41, rot=-29 + u * 2):
            d.circle(506 * sin(a), 326 * cos(a), 9 if i != 1 else 13, [RED, PINE, YELLOW][i], 0.845)
    m = 1 + 0.009 * sin(u * 0.7)
    d.oval(x - 34, 941, 769, 83, "8a5823", 0.26, 0, 32)
    d.oval(x - 14, 944, 521, 51, "664529", 0.26, 0, 12)
    f = 1 + round(u * FPS) % 144
    if still:
        f = 56
    if not (REND / "plates/loop.mkv").exists():
        if os.environ.get("FILM_BLOCKING") != "1":
            raise FileNotFoundError("loop.mkv")
        d.im(pic("../preview/loop-0053.png"), 812, 0, 1080)
    else:
        subject(
            d, "loop", f, x + 169 * (1 - v), y - 11 + 176 * (1 - v), 1110 * m * (0.843 + 0.157 * v)
        )
    if heading:
        with d.trans(138, 0):
            letters(
                d, "椒盐玉兔", -8, 349, 166, DEEP, t, 65.973, 0.57, 0.057, 97, "serif", 900, track=2
            )
            unfold(
                d, "SiliconYahaha", 3, 462, 78, RED, t, 66.144, 0.473, 57, "italic", 400, track=0.4
            )
            a = fall(66.34, 67.032, t)
            d.ln(6, 521, 6 + 639 * a, 521, PINE, 2.0, 0.47 * a)
            star(d, 670, 521, 17 * a, RED, 17 * u)
            unfold(
                d,
                "生活不止，AI 不停。",
                0,
                638,
                71,
                DEEP,
                t,
                66.583,
                0.49,
                38,
                "sans",
                800,
                track=-2,
            )
            brush(d, 361, 666, 217, 9, RED, 1 if still else fall(68.751, 69.412, t), 7)
            size = 7
            appear = fall(66.425, 67.117, t)
            yy = round(724 + 147 * (1 - appear))
            if appear > 0:
                with d.fade(appear):
                    extent = size * len(matrix())
                    d.shadow(-5, yy - 6, extent + 10, extent + 11, 17, 13, 8, 4, "694725", 0.115)
                    mark(d, 0, yy, size)
                    d.txt("siliconyahaha.com", 283, yy + 89, 47, PINE, "bold", 600, track=-1.1)
                    d.txt("扫码逛逛", 296, yy + 172, 44, RED, "sans", 700, track=5)
                    arrow_tip(
                        d,
                        585 + 6 * sin(u * 3),
                        yy + 156,
                        526 + 6 * sin(u * 3),
                        yy + 156,
                        RED,
                        5.4,
                        21,
                    )
    if not still:
        spark(d, 1815, 351, t, 67.022, 24, "fffef1", 0.836)
        spark(d, 884, 596, t, 68.016, 29, "fffef1", 0.725)
        spark(d, 1166, 120, t, 69.511, 22, "fffef1", 1.023)
        spark(d, 1768, 611, t, 70.189, 24, "fffef1", 0.948)
    grain(d, 0.785)


def closing(d, t):
    if t < 54:
        blog(d, t)
    elif t < 58:
        postcard(d, t)
    elif t < 66:
        surf(d, t)
    else:
        final_art(d, t)
    if abs(t - 54) < 0.3:
        cutpaper(d, t, 54, "397474", "cf4b31", "f8eacb", 0.516, True)
    if 57.82 <= t <= 58.168:
        d.draw(0, 0, 1920, 1080, "fffaf1", a=0.936 * pulse(t, 57.975, 0.073))
    if abs(t - 66) < 0.3:
        cutpaper(d, t, 66, "f1bf63", "d5532a", "f7edd1", 0.451, False, True)


def postcards():
    for name, frame in [("lamp", 106), ("sail", 106), ("gull", 91), ("bike", 67), ("face", 28)]:
        still(plate("coast", frame), ASSET / ("coast-" + name + ".jpg"), 99)
    print("QR width", len(matrix()) * 7, "Counts", metrics())
    screen.close()


if __name__ == "__main__":
    postcards()
