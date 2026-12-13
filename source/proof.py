"""Fast editorial checks for any set of SMPTE positions."""

from design import *
import importlib


def proof(name, fn, ts, cols=3, w=467, cap=True, save=False, scale=0.68):
    pad = 5
    h = round(w * H / W)
    out = Page(w * cols, (h + pad) * math.ceil(len(ts) / cols), "11221a")
    for j, second in enumerate(ts):
        fr = round(second * FPS)
        t = fr / FPS
        d = Page(scale=scale)
        fn(d, t)
        if cap:
            caption(d, t)
        if save:
            still(d, PRE / (name + "_%04d.jpg" % fr), 97)
        x = w * (j % cols)
        y = j // cols * (h + pad)
        out.im(d.snapshot(), x, y, w - pad, h, quick=False)
        out.draw(x, y, 58, 21, "181a19", 2, 0.75)
        out.txt("%.2f" % t, x + 5, y + 15, 14, WHITE, "code")
    still(out, PRE / (name + ".jpg"), 94)
    print("PROOF", name, len(ts), flush=True)


if __name__ == "__main__":
    args = sys.argv[1:]
    name, fn, secs = args[:3]
    m, k = fn.split(".")
    fn = getattr(importlib.import_module(m), k)
    ts = list(map(float, secs.split(",")))
    proof(name, fn, ts, int(args[3]), int(args[4]), args[5] != "0", args[6] == "1", float(args[7]))
