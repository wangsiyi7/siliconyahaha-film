"""Playback of the camera originals. Blends are rendered to 4:4:4 RGB and sidecar matte."""

from ink import *
from plan import plan
import subprocess, re, json, atexit, hashlib, time
from PIL import Image

MOV = {p["name"]: p for p in plan}
CUES = json.loads(safe(AUDIO / "cues.json").read_text("utf8"))


class Projector:
    def __init__(self):
        self.child = None
        self.cached = None
        self.last = None
        self.next = None
        self.file = None

    def close(self):
        if self.child:
            if self.child.poll() == None:
                self.child.terminate()
            self.child.stdout.close()
            self.child.wait(timeout=5)
        self.child = None
        self.last = None
        self.cached = None
        self.next = None

    def fetch(self, name, frame):
        item = MOV[name]
        w, h = item["w"], item["h"]
        alpha = item["alpha"]
        frame = max(1, min(item["frames"], int(frame)))
        key = (name, frame)
        if key == self.last:
            return self.cached
        if (
            not self.child
            or not self.next
            or self.next[0] != name
            or self.next[1] > frame
            or frame - self.next[1] > 10
        ):
            self.close()
            self.file = safe(REND / "plates" / (name + ".mkv"))
            if not self.file.exists():
                raise FileNotFoundError(self.file)
            args = [FF, "-nostdin", "-loglevel", "error", "-threads", "1", "-filter_threads", "2"]
            if frame > 1:
                args += ["-ss", str((frame - 1 - 0.18) / FPS)]
            args += [
                "-i",
                str(self.file),
                "-fps_mode",
                "passthrough",
                "-an",
                "-pix_fmt",
                "bgra" if not alpha else "bgr24",
                "-vcodec",
                "rawvideo",
                "-threads",
                "1",
                "-f",
                "rawvideo",
                "pipe:1",
            ]
            self.child = subprocess.Popen(
                args,
                stdout=subprocess.PIPE,
                stdin=subprocess.DEVNULL,
                bufsize=2**20,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            self.next = (name, frame)
        nb = w * h * (6 if alpha else 4)
        for ix in range(self.next[1], frame + 1):
            data = self.child.stdout.read(nb)
        if len(data) != nb:
            self.close()
            raise ValueError("Short camera plate " + name + " " + str(frame))
        self.last = key
        self.next = (name, frame + 1)
        if alpha:
            raw = np.frombuffer(data, "uint8").reshape(h, w * 2, 3)
            rgba = np.empty((h, w, 4), np.uint8)

            rgba[:, :, 3] = raw[:, w:, 1]
            # Crunch the 1/255 noise in the encoded matte to zero while preserving soft edges.
            lut = (
                np.clip((np.arange(256, dtype="float32") - 1.5) * 255 / 252, 0, 255)
                .round()
                .astype("uint8")
            )
            rgba[:, :, 3] = lut[rgba[:, :, 3]]
            # Composite in native premultiplied BGRA for a byte-accurate, fast raster blit.
            for c in range(3):
                tmp = np.multiply(raw[:, :w, c], rgba[:, :, 3], dtype=np.uint16)
                rgba[:, :, c] = (tmp + 127) // 255
            img = sk.Image.fromarray(
                rgba,
                colorType=sk.ColorType.kBGRA_8888_ColorType,
                alphaType=sk.AlphaType.kPremul_AlphaType,
            )
        else:
            rgba = np.frombuffer(data, "uint8").reshape(h, w, 4)
            img = sk.Image.fromarray(
                rgba,
                colorType=sk.ColorType.kBGRA_8888_ColorType,
                alphaType=sk.AlphaType.kOpaque_AlphaType,
            )
        self.cached = img
        return self.cached


screen = Projector()
atexit.register(screen.close)
plate = screen.fetch


def still(image, file, quality=94):
    if hasattr(image, "snapshot"):
        image = image.snapshot()
    return put(file, bytes(image.encodeToData(sk.kJPEG, quality)))


def contact(name, frames, cols=3, w=425):
    h = round(w * 9 / 16)
    out = Page(w * cols, (h + 3) * math.ceil(len(frames) / cols), "141c18")
    for j, t in enumerate(frames):
        img = plate(name, t)
        x = (j % cols) * w
        y = j // cols * (h + 3)
        out.draw(x, y, w - 3, h, "dddec8")
        ww = min(w - 3, h * img.width() / img.height())
        out.im(img, x + (w - ww) / 2, y, ww)
        out.draw(x, y, 36, 18, "101a13", 0, 0.62)
        out.txt(str(t), x + 4, y + 14, 14, WHITE, "code")
    screen.close()
    still(out, PRE / ("take-" + name + ".jpg"))


def inspect():
    for s in sys.argv[1:]:
        if s == "all":
            continue
        L = MOV[s]["frames"]
        fr = {
            "workbench": [1, 12, 23, 38, 62, 96],
            "station": [3, 29, 48, 49, 71, 82, 97, 118, 144],
            "coast": [1, 35, 65, 84, 85, 101, 121, 161, 192],
        }.get(s, [1, round(L * 0.18), round(L * 0.41), round(L * 0.56), round(L * 0.78), L])
        contact(s, fr)


if __name__ == "__main__":
    inspect()
