"""Types, gestures and custom stationery for the moving picture edit."""

from dailies import *
import qrcode
from skia import Path as VectorPath

SHADOW = "2f2012"
CREAM = "f8f0dd"
WARM = "ffefc9"
SKY = "aacdcd"
BLUSH = "f9dcba"
TOMATO = "cf4725"
DEEP = "14382f"
NAVY = "142f32"


def frac(st, en, t):
    return sat((t - st) / (en - st))


def fall(st, en, t):
    return out(frac(st, en, t))


def pop(st, en, t):
    return back(frac(st, en, t))


def smooth(st, en, t):
    return smo(st, en, t)


def uniform(t, st, en):
    return math.sin(math.pi * frac(st, en, t))


def pulse(t, at, w=0.16):
    return math.exp(-(((t - at) / w) ** 2))


def ease4(x):
    x = sat(x)
    return 8 * x**4 if x < 0.5 else 1 - 8 * (1 - x) ** 4


def pull(st, en, t):
    return ease4((t - st) / (en - st))


def v2(x, y, a, n):
    return x + math.cos(a) * n, y + math.sin(a) * n


def fill(d, c):
    d.draw(-4, -4, W + 8, H + 8, c)


@lru_cache(maxsize=2)
def washed(c1, c2, across):
    tmp = Page()
    fill(tmp, lin_grad(0, 0, W, H * 0.33 if across else H, [c1, c2]))
    return tmp.snapshot()


def wash(d, c1, c2, across=False):
    d.c.drawImage(washed(c1, c2, across), 0, 0)


@lru_cache(maxsize=2)
def halo(x, y, r, start, end, a):
    d = Page()
    p = sk.Paint(AntiAlias=True)
    p.setShader(sk.GradientShader.MakeRadial((x, y), r, [col(start, a), col(end, a)]))
    fill(d, p)
    return d.snapshot()


def radial(d, x, y, r, start, end, a=1):
    d.c.drawImage(halo(x, y, r, start, end, a), 0, 0)


@lru_cache(maxsize=2)
def texture():
    g = np.random.default_rng(88)
    a = g.standard_normal((H, W), dtype="float32")
    b = g.standard_normal((H // 3, W // 3), dtype="float32")
    c = a * 2.74 + b.repeat(3, 0).repeat(3, 1) * 1.52
    rgba = np.empty((H, W, 4), np.uint8)
    rgba[:, :, 3] = np.abs(c).clip(0, 22).astype(np.uint8)
    rgba[:, :, :3] = np.where(c[:, :, None] > 0, rgba[:, :, 3:4], 0)
    return sk.Image.fromarray(
        rgba, colorType=sk.ColorType.kBGRA_8888_ColorType, alphaType=sk.AlphaType.kPremul_AlphaType
    )


def grain(d, a=1):
    d.c.drawImage(texture(), 0, 0, fast_sampling, sk.Paint(Alphaf=a))


def arrow_tip(d, x1, y1, x2, y2, c, width=7, length=26):
    a = math.atan2(y1 - y2, x1 - x2)
    d.ln(x1, y1, x2, y2, c, width)
    for s in [-1, 1]:
        x, y = v2(x2, y2, a + 0.71 * s, length)
        d.ln(x, y, x2, y2, c, width)


def orbit(d, cx, cy, w, h, angle, which, wt, opacity):
    with d.trans(cx, cy, rot=angle):
        d.oval(0, 0, w, h, which, opacity, wt)


def flash(d, x, y, t, at, sz=1, col=WHITE, dur=0.47):
    u = frac(at, at + dur, t)
    if 0 < u < 1:
        for i in range(9):
            theta = tau * i / 9 + 0.22
            l1 = (22 + out(u) * 89) * sz
            l2 = l1 + math.sin(pi * u) ** 0.6 * sz * (39 if i % 2 else 28)
            d.ln(*v2(x, y, theta, l1), *v2(x, y, theta, l2), col, 8 * sz, (1 - u) ** 0.46)


def spark(d, x, y, t, at, rad=30, c=ORANGE, l=1.02):
    u = frac(at, at + l, t)
    if 0 < u < 1:
        star(d, x, y, rad * (math.sin(u * pi) ** 0.6), c, 112 * u - 20)


def cursor(d, x, y, s=1, angle=-6):
    pts = [(0, 0), (5, 69), (21, 52), (36, 82), (50, 75), (34, 45), (59, 43)]
    with d.trans(x, y, s, angle):
        for dx, dy, c, wt in [(2, 6, "a79476", 6), (0, 0, INK, 7), (0, 0, "fffdf3", 1)]:
            with d.trans(dx, dy):
                d.poly(pts, c, 1, 0)
                d.poly(pts, c, 1, wt)


def dash(d, x1, y1, x2, y2, ink=INK, opacity=0.44, w=2, a=12, b=10, shift=0):
    dl = math.hypot(x2 - x1, y2 - y1)
    if not dl:
        return
    theta = math.atan2(y2 - y1, x2 - x1)
    for i in range(-1, math.ceil(dl / (a + b)) + 2):
        l = i * (a + b) + shift % (a + b)
        if l > dl or l + a <= 0:
            continue
        d.ln(
            *v2(x1, y1, theta, max(0, l)),
            *v2(x1, y1, theta, min(l + a, dl)),
            ink,
            w,
            opacity,
            False,
        )


def hairs(d, x, y, r, c=INK, a=0.35):
    d.ln(x - r, y, x + r, y, c, 2, a)
    d.ln(x, y - r, x, y + r, c, 2, a)


def reg(d, x, y, c=INK, a=0.56):
    d.circle(x, y, 9, c, a, 2)
    hairs(d, x, y, 16, c, a)


def printer(d, t, c=INK, g=0.42):
    for x in [63, 1857]:
        for y in [63, 1017]:
            reg(d, x, y, c, g)


def label(d, s, x, y, size, c, f="mono", w=500, track=4, a=1):
    return d.txt(s, x, y, size, c, f, w, a=a, track=track)


def letters(
    d,
    text,
    x,
    y,
    size,
    c,
    t,
    start,
    dur=0.51,
    step=0.061,
    travel=96,
    face="serif",
    wt=900,
    align="l",
    track=0,
    tilt=0,
):
    widths = [tw(ch, size, face, wt) for ch in text]
    length = sum(widths) + (len(text) - 1) * track
    if align == "c":
        x -= length * 0.5
    if align == "r":
        x -= length
    for i, ch in enumerate(text):
        u = frac(start + i * step, start + i * step + dur, t)
        k = back(u)
        width = widths[i]
        if u > 0:
            with d.trans(
                x + width / 2,
                y + (1 - k) * travel,
                s=0.925 + 0.075 * k,
                rot=tilt * (1 - k) * ((-1) ** i),
            ):
                d.txt(ch, 0, 0, size, c, face, wt, "c", smo(0, 0.57, u))
        x += width + track
    return length


def unfold(d, s, x, y, size, ink, t, at, dur=0.49, dist=50, f="sans", wt=600, align="l", track=0):
    u = fall(at, at + dur, t)
    d.txt(s, x, y + (1 - u) * dist, size, ink, f, wt, align, smo(0, 0.84, u), track=track)


def brush(d, x, y, w, h, c, u=1, weight=9):
    if u <= 0:
        return
    with d.clip(x - 18, y - 3 * h - 50, (w + 36) * min(u, 1.0), 6 * h + 100):
        p = VectorPath()
        p.moveTo(x, y + h)
        p.cubicTo(x + w * 0.24, y - 0.12 * h, x + w * 0.73, y - h * 0.9, x + w, y + 0.68 * h)
        d.path(p, c, 0.96, weight)
        q = VectorPath()
        q.moveTo(x + w * 0.47, y + 0.39 * h)
        q.quadTo(x + w * 0.78, y - h * 0.45, x + w * 0.951, y + h)
        d.path(q, c, 0.93, weight * 0.45)


def ringmark(d, x, y, r, c, t, at, txt="线下见", rot=-13):
    u = frac(at - 0.161, at + 0.18, t)
    if not u:
        return
    sc = 1 + 0.93 * (1 - frac(at - 0.161, at, t)) ** 2 - 0.055 * pulse(t, at + 0.014, 0.052)
    with d.trans(x, y, sc * r / 125, rot):
        a = smo(at - 0.08, at, t)
        if a < 0.01:
            return
        d.circle(0, 0, 123, c, a, 8)
        d.circle(0, 0, 110, c, a, 2)
        d.ln(-95, 42, 95, 42, c, 4, a)
        d.ln(-95, -42, 95, -42, c, 4, a)
        d.txt(txt, 0, 20, 54, c, "sans", 900, "c", a, track=4)
        d.txt("RABBIT", 0, -64, 25, c, "code", align="c", track=3, a=a)
        for i in range(3):
            star(d, (i - 1) * 36, 72, 11 + 4 * (i == 1), c, 0, a)
        rnd = random.Random(15)
        for i in range(77):
            theta = rnd.uniform(0, tau)
            u, v = v2(0, 0, theta, rnd.uniform(114, 132))
            d.circle(u, v, rnd.uniform(0.51, 2.12), c, a * 0.52)


def cutpaper(d, t, at, c0=FERN, c1="dc5630", paper=PAPER, duration=0.49, up=False, reverse=False):
    # A short fan of real paper colours. At the midpoint it hides the scene cut.
    u = frac(at - duration * 0.5, at + duration * 0.5, t)
    if u <= 0 or u >= 1:
        return
    w = H if up else W
    h = W if up else H
    with d.trans(W * 0.5, H * 0.5, rot=(-90 if up else 0) + 180 * reverse):
        for i, colr in enumerate([c0, c1, paper]):
            x = mix(w * 0.57 + 300, -w * 0.68, smo(i * 0.063, 0.484 + i * 0.026, u))
            x2 = mix(w * 0.666, -w * 0.62 - 178, smo(0.457 + i * 0.063, 0.904 + i * 0.048, u))
            d.poly(
                [(x, -h * 0.53), (x2, -h * 0.53), (x2 - 157, h * 0.53), (x - 152, h * 0.53)], colr
            )


def aperture(d, x, y, r):
    path = VectorPath()
    path.addCircle(x, y, max(0.1, r))
    d.c.clipPath(path, True)


def png_site(d, name, x, y, k, px, py, alpha=1, src=None):
    # The original site plates are at 2 device pixels per CSS pixel.
    image = pic(name)
    with d.trans(x - k * px, y - k * py, k * 0.5):
        d.im(image, 0, 0, a=alpha, src=src, quick=True)


def draw_corner(d, x, y, sx, sy, l, c, w=6, a=1):
    d.ln(x + sx * l, y, x, y, c, w, a)
    d.ln(x, y, x, y + sy * l, c, w, a)


def frame_edges(d, x, y, w, h, l, c, weight=6, a=1):
    for xx, sx in [(x, 1), (x + w, -1)]:
        for yy, sy in [(y, 1), (y + h, -1)]:
            draw_corner(d, xx, yy, sx, sy, l, c, weight, a)


def slope_line(d, x, y, width, angle, color, h):
    with d.trans(x, y, rot=angle):
        d.draw(-width / 2, -h / 2, width, h, color, h / 2)


def subject(d, name, f, x, y, w, h=None, opacity=1):
    frame = plate(name, f)
    if not h:
        h = w * frame.height() / frame.width()
    d.im(frame, x - w / 2, y - h / 2, w, h, a=opacity, quick=True)


def imprint(d, name, f, x, y, w, a=0.22, dy=24, dx=9, blur=26):
    im = plate(name, f)
    height = w * im.height() / im.width()
    p = sk.Paint(AntiAlias=True)
    p.setImageFilter(sk.ImageFilters.DropShadow(dx, dy, blur, blur, col("201c17", a)))
    d.c.drawImageRect(
        im,
        rect(0, 0, im.width(), im.height()),
        rect(x - w / 2, y - height / 2, w, height),
        sampling,
        p,
    )


def tag(d, label, x, y, w, h, ink, bg=None, sz=31, wght=700, track=2, r=40):
    d.draw(x, y - h, w, h, bg if bg else ink, r, 1, 0 if bg else 2.2)
    d.txt(label, x + w * 0.5, y - h * 0.5 + sz * 0.354, sz, ink, "sans", wght, "c", track=track)


def swash(d, x, y, r, rot=0, c=ORANGE, n=11, width=7):
    for j in range(n):
        ang = rad(rot) + j * tau / n
        d.ln(*v2(x, y, ang, 0.433 * r), *v2(x, y, ang, r), c, width)


def caption(d, t, vertical=False):
    for i, v in enumerate(CUES):
        a, b = v["start"], v["end"]
        if a <= t <= b:
            # Large diegetic words replace the caption at the final lockup.
            if i in (15, 17, 18):
                return
            al = smo(a, a + 0.081, t) * smo(b, b - 0.09, t)
            text = v["caption"]
            x, y, sz = (960, 1002, 43) if not vertical else (540, 1658, 50)
            # Small centered dark translucent pill works over both bright and dark plates.
            ww = tw(text, sz, "sans", 600, 1.7) + 62
            yy = y + (1 - al) * 4
            d.draw(x - ww * 0.5, yy - sz - 14, ww, sz + 42, "101915", 20, al * 0.766)
            d.txt(text, x, yy, sz, "fffdf6", "sans", 600, "c", al, track=1.7)
            return
