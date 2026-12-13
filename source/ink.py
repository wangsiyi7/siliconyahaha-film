import math, random, os
from math import sin, cos, pi, tau, sqrt, radians as rad
from contextlib import contextmanager
from functools import lru_cache
import numpy as np
import skia as sk
from paths import *

# The website's actual inks plus a few shades for the print workshop.
PAPER = "f4f2eb"
CARD = "fdf9f2"
INK = "202b25"
FERN = "194237"
PINE = "16382f"
RED = "c44627"
ORANGE = "eb572c"
MINT = "dfe7d6"
SAND = "e8d5bb"
WHITE = "fff9ea"
YELLOW = "f9d264"
MAIZE = "faedbf"
BLUE = "9bc1ca"
GRAY = "697366"
LAV = "e4e4e9"


def sat(x):
    return max(0, min(1, x))


def ease(x):
    x = sat(x)
    return x * x * (3 - 2 * x)


def smo(a, b, v):
    return ease((v - a) / (b - a))


def mix(a, b, t):
    return a + (b - a) * t


def out(x):
    return 1 - (1 - sat(x)) ** 3.6


def back(x):
    x = sat(x) - 1
    return 1 + 2.1 * x * x * x + 1.1 * x * x


def elastic(x):
    if x <= 0:
        return 0
    if x >= 1:
        return 1
    return 1 - math.exp(-6 * x) * (cos(9.2 * x) + 0.32 * sin(9.2 * x))


def col(c, a=1):
    if isinstance(c, str):
        return (round(sat(a) * 255) << 24) | int(c.strip("#"), 16)
    return (round((int(c) >> 24) * sat(a)) << 24) | (int(c) & 0xFFFFFF)


def blend(x, y, t):
    x, y = col(x), col(y)
    t = sat(t)
    return "".join("%02x" % round(mix(x >> k & 255, y >> k & 255, t)) for k in [16, 8, 0])


def load_typeface(filename, style):
    # Prefer the original typefaces, then an explicitly supplied font folder or an open substitute.
    search = []
    if os.environ.get("FILM_FONTS"):
        search.append(Path(os.environ["FILM_FONTS"]).expanduser())
    if os.name == "nt" and os.environ.get("SystemRoot"):
        search.append(Path(os.environ["SystemRoot"]) / "Fonts")
    search.append(ASSET / "fonts")
    for root in search:
        candidate = root / filename
        if candidate.is_file():
            fontface = sk.Typeface.MakeFromFile(str(candidate))
            if fontface is not None:
                return fontface
    if style in ("sans", "serif"):
        raise FileNotFoundError(f"Install {filename} or unpack assets/fonts/ from SiliconYahaha-Source.zip")
    equivalents = {
        "mono": "LiberationMono-Regular",
        "code": "LiberationMono-Bold",
        "book": "LiberationSerif-Regular",
        "bold": "LiberationSerif-Bold",
        "italic": "LiberationSerif-Italic",
        "bookbi": "LiberationSerif-BoldItalic",
        "text": "LiberationSans-Regular",
        "gothr": "LiberationSans-Regular",
    }
    if style in ("kai", "hand"):
        return face("serif", 600)
    family = equivalents.get(style, "LiberationSans-Bold") + ".ttf"
    for root in search + [
        Path("/usr/share/fonts/truetype/liberation2"),
        Path("/usr/share/fonts/truetype/liberation"),
    ]:
        if (root / family).is_file():
            return sk.Typeface.MakeFromFile(str(root / family))
    apple = {
        "mono": "Courier New",
        "code": "Courier New Bold",
        "book": "Georgia",
        "bold": "Georgia Bold",
        "italic": "Georgia Italic",
        "bookbi": "Georgia Bold Italic",
        "text": "Arial",
        "gothr": "Arial",
    }
    alternative = Path("/System/Library/Fonts/Supplemental") / (
        apple.get(style, "Arial Bold") + ".ttf"
    )
    if alternative.is_file():
        return sk.Typeface.MakeFromFile(str(alternative))
    raise FileNotFoundError(f"Set FILM_FONTS to a folder containing {filename} or {family}.")


@lru_cache(maxsize=48)
def face(f="sans", w=600):
    if f in ("sans", "serif"):
        fname = "Noto" + ("Sans" if f == "sans" else "Serif") + "SC-VF.ttf"
        tf = load_typeface(fname, f)
        vp = sk.FontArguments.VariationPosition
        vals = vp.Coordinates([vp.Coordinate(0x77676874, float(w))])
        arg = sk.FontArguments()
        arg.setVariationDesignPosition(vp(vals))
        return tf.makeClone(arg)
    fname = (
        dict(
            mono="consola",
            code="consolab",
            book="georgia",
            bold="georgiab",
            italic="georgiai",
            bookbi="georgiaz",
            goth="GOTHICB",
            gothr="GOTHIC",
            wide="ariblk",
            latin="arialbd",
            cond="ARIALNB",
            text="arial",
            hand="STXINGKA",
            kai="simkai",
        )[f]
        + ".ttf"
    )
    tf = load_typeface(fname, f)
    if tf is None:
        raise FileNotFoundError(fname)
    return tf


@lru_cache(maxsize=512)
def font(f, w, size):
    a = sk.Font(face(f, w), size)
    a.setSubpixel(True)
    a.setHinting(sk.FontHinting.kNone)
    a.setLinearMetrics(True)
    a.setEdging(sk.Font.Edging.kAntiAlias)
    return a


def fontfor(f, w, size):
    return font(f, w, round(size, 2))


def tw(s, sz, f="sans", w=600, track=0):
    fo = fontfor(f, w, sz)
    if not track:
        return fo.measureText(s)
    return sum(fo.measureText(ch) + track for ch in s) - track


def paint(c, a=1, stroke=0, blur=0, cap=True):
    pc = sk.Paint(AntiAlias=True, Color=col(c, a))
    if stroke:
        pc.setStyle(sk.Paint.kStroke_Style)
        pc.setStrokeWidth(stroke)
        pc.setStrokeJoin(sk.Paint.kRound_Join)
        if cap:
            pc.setStrokeCap(sk.Paint.kRound_Cap)
    if blur > 0:
        pc.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, blur))
    return pc


def rect(x, y, w, h):
    return sk.Rect.MakeXYWH(x, y, w, h)


def lin_grad(x, y, x1, y1, colors, stops=None, a=1):
    p = sk.Paint(AntiAlias=True)
    p.setShader(
        sk.GradientShader.MakeLinear([(x, y), (x1, y1)], [col(c, a) for c in colors], stops)
    )
    return p


def aspaint(c, a, stroke, blur=0):
    return c if isinstance(c, sk.Paint) else paint(c, a, stroke, blur)


@lru_cache(maxsize=14)
def pic(f):
    im = sk.Image.MakeFromEncoded(sk.Data.MakeFromFileName(str(safe(ASSET / f))))
    if im is None:
        raise IOError(f)
    return im.makeRasterImage()


sampling = sk.SamplingOptions(sk.CubicResampler.Mitchell())
fast_sampling = sk.SamplingOptions(sk.FilterMode.kLinear)


def from_rgb(arr):
    rgba = np.empty((arr.shape[0], arr.shape[1], 4), dtype=np.uint8)
    rgba[:, :, :3] = arr[:, :, :3]
    rgba[:, :, 3] = 255 if arr.shape[2] == 3 else arr[:, :, 3]
    return sk.Image.fromarray(rgba, sk.ColorType.kRGBA_8888_ColorType)


class Page:
    def __init__(self, w=W, h=H, bg=PAPER, scale=1):
        self.w, self.h = w, h
        self.s = sk.Surface(int(w * scale), int(h * scale))
        self.c = self.s.getCanvas()
        self.c.clear(sk.ColorTRANSPARENT if bg is None else col(bg))
        self.c.scale(scale, scale)

    def draw(self, x, y, w, h, color, r=0, a=1, stroke=0, blur=0):
        p = aspaint(color, a, stroke, blur)
        if r:
            self.c.drawRoundRect(rect(x, y, w, h), r, r, p)
        else:
            self.c.drawRect(rect(x, y, w, h), p)

    def circle(self, x, y, r, c, a=1, stroke=0, blur=0):
        if r > 0:
            self.c.drawCircle(x, y, r, aspaint(c, a, stroke, blur))

    def oval(self, x, y, w, h, c, a=1, stroke=0, blur=0):
        self.c.drawOval(rect(x - w * 0.5, y - h * 0.5, w, h), aspaint(c, a, stroke, blur))

    def ln(self, x, y, x2, y2, c, w=2, a=1, cap=True):
        self.c.drawLine(x, y, x2, y2, paint(c, a, w, cap=cap))

    def path(self, path, c, a=1, stroke=0, blur=0):
        self.c.drawPath(path, aspaint(c, a, stroke, blur))

    def poly(self, pts, c, a=1, stroke=0, close=True):
        p = sk.Path()
        p.moveTo(*pts[0])
        for x in pts[1:]:
            p.lineTo(x[0], x[1])
        if close:
            p.close()
        self.path(p, c, a, stroke)

    def arc(self, x, y, r, st, en, color, w=3, a=1):
        self.c.drawArc(rect(x - r, y - r, 2 * r, 2 * r), st, en - st, False, paint(color, a, w))

    def txt(self, s, x, y, sz, c=INK, f="sans", w=600, align="l", a=1, track=0, stroke=0, blur=0):
        if not s or a <= 0.001:
            return 0
        fo = fontfor(f, w, sz)
        p = aspaint(c, a, stroke, blur)
        wid = tw(s, sz, f, w, track)
        if align == "c":
            x -= wid * 0.5
        if align == "r":
            x -= wid
        if track:
            for ch in s:
                self.c.drawString(ch, x, y, fo, p)
                x += fo.measureText(ch) + track
        else:
            self.c.drawString(s, x, y, fo, p)
        return wid

    def im(self, i, x, y, w=None, h=None, a=1, src=None, quick=False):
        if isinstance(i, str):
            i = pic(i)
        if src is None:
            src = (0, 0, i.width(), i.height())
        if w is None:
            w = src[2]
        if h is None:
            h = w * src[3] / src[2]
        self.c.drawImageRect(
            i,
            rect(*src),
            rect(x, y, w, h),
            fast_sampling
            if quick or (src[2] == w and src[3] == h and self.c.getTotalMatrix().isIdentity())
            else sampling,
            sk.Paint(Alphaf=sat(a), AntiAlias=True),
        )

    def shadow(self, x, y, w, h, r=10, blur=22, dy=15, dx=2, c="392e20", a=0.15):
        self.draw(x + dx, y + dy, w, h, c, r, a, 0, blur)
        self.draw(x + dx * 0.35, y + dy * 0.2, w, h, c, r, a * 0.64, 0, max(1, blur * 0.26))

    @contextmanager
    def trans(self, x=0, y=0, s=1, rot=0, sy=None):
        self.c.save()
        if x or y:
            self.c.translate(x, y)
        if rot:
            self.c.rotate(rot)
        if s != 1 or sy is not None:
            self.c.scale(s, s if sy is None else sy)
        try:
            yield self
        finally:
            self.c.restore()

    @contextmanager
    def clip(self, x, y, w, h, r=0):
        self.c.save()
        if r:
            self.c.clipRRect(sk.RRect.MakeRectXY(rect(x, y, w, h), r, r), True)
        else:
            self.c.clipRect(rect(x, y, w, h), True)
        try:
            yield self
        finally:
            self.c.restore()

    @contextmanager
    def fade(self, a):
        if a < 0.998:
            self.c.saveLayer(None, sk.Paint(Alphaf=sat(a)))
        try:
            yield self
        finally:
            if a < 0.998:
                self.c.restore()

    def snapshot(self):
        return self.s.makeImageSnapshot()

    def save(self, path):
        put(path, bytes(self.snapshot().encodeToData(sk.kPNG, 100)))

    def array(self):
        return self.snapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)


def barcode(d, x, y, w, h, c=INK, seed=6):
    r = random.Random(seed)
    spec = [r.choice([1, 1, 1, 2, 2, 3, 4, 6]) for _ in range(103)]
    unit = w / sum(spec)
    p = x
    for j, q in enumerate(spec):
        if j % 2 == 0:
            d.draw(p, y, q * unit, h, c)
        p += unit * q


def star(d, x, y, r, color, rot=0, a=1):
    with d.trans(x, y, rot=rot):
        path = sk.Path()
        path.moveTo(0, -r)
        for q in range(4):
            g = q * pi / 2
            path.quadTo(0, 0, r * cos(g), r * sin(g))
        d.path(path, color, a)


def arrow(d, x, y, w, col, weight=4):
    d.ln(x, y, x + w, y, col, weight)
    for j in (-1, 1):
        d.ln(
            x + w,
            y,
            x + w - abs(w) * 0.26 * math.copysign(1, w),
            y + abs(w) * 0.26 * j,
            col,
            weight,
        )
