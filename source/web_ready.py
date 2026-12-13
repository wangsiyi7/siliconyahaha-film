"""Delivery for the existing web page. No external fonts, JS, services or cookies."""

from mux import *
from closing import final_art, mark, SITE_URL
from review import decoded
from PIL import Image

web = folder(OUT / "website")
side = 960


def covers():
    # At native resolution render the title and QR as a standalone, scannable share image.
    d = Page()
    final_art(d, 69.75, still=True)
    d.save(OUT / "SiliconYahaha-Share.png")
    # Clean cover with a single line of the website's own copy.
    d = Page()
    final_art(d, 69.25, heading=False, still=True)
    d.txt("SiliconYahaha", 129, 319, 87, RED, "italic")
    d.txt("椒盐玉兔", 122, 558, 177, PINE, "serif", 900, track=-1)
    d.ln(129, 652, 785, 652, PINE, 2, 0.5)
    star(d, 811, 652, 19, RED, 15)
    d.txt("生活不止，AI 不停。", 130, 782, 73, PINE, "sans", 800, track=-3)
    brush(d, 496, 828, 247, 11, RED, 1, 8)
    d.save(OUT / "SiliconYahaha-Cover.png")
    screen.close()
    print("Saved covers", flush=True)


def webframes():
    path = safe(plates / "website.mov")
    pipe = makepipe(path, side, side, True)
    try:
        for f in range(1, 145):
            img = plate("loop", f)
            d = Page(side, side, None)
            d.oval(481, 855, 635, 68, "694623", 0.19, 0, 23)
            d.oval(479, 858, 529, 43, "49321c", 0.187, 0, 10)
            d.im(img, 0, 0, side, side, quick=True)
            # skia exports unassociated alpha; this intermediate carries it into the VP9 side data.
            raw = d.array()
            pipe.stdin.write(memoryview(raw))
            if f == 1:
                y = Image.fromarray(raw, "RGBA")
                y.save(safe(web / "rabbit-still.webp"), quality=94, method=5)
                y.save(safe(web / "rabbit-still.png"), optimize=True)
            if f % 36 == 0:
                stamp("web frame", f)
            del d, img, raw
    finally:
        pipe.stdin.close()
        rc = pipe.wait()
        screen.close()
    if rc:
        raise RuntimeError(rc)
    check(path, 144, side, side)
    return path


def package():
    path = safe(plates / "website.mov")
    if not path.exists():
        path = webframes()
    dst = safe(web / "rabbit-loop.webm")
    solid = safe(web / "rabbit-loop.mp4")
    run(
        [
            "-threads",
            "1",
            "-filter_threads",
            "2",
            "-i",
            str(path),
            "-an",
            "-vf",
            "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuva420p",
            "-pix_fmt",
            "yuva420p",
            "-vcodec",
            "libvpx-vp9",
            "-auto-alt-ref",
            "0",
            "-deadline",
            "good",
            "-cpu-used",
            "3",
            "-row-mt",
            "1",
            "-tile-columns",
            "1",
            "-threads",
            "3",
            "-g",
            "144",
            "-b:v",
            "0",
            "-crf",
            "26",
            "-color_primaries",
            "bt709",
            "-colorspace",
            "bt709",
            "-color_trc",
            "bt709",
            "-metadata:s:v:0",
            "alpha_mode=1",
            "-r",
            "24",
            str(dst),
        ],
        "WebM",
    )
    check(dst, 144, side, side)
    graph = "color=color=0xf4f2eb:s=960x960:r=24:d=6,format=rgb24[paper];[paper][0:v]overlay=shortest=1:format=rgb:alpha=straight,scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p[v]"
    run(
        [
            "-threads",
            "1",
            "-filter_complex_threads",
            "2",
            "-i",
            str(path),
            "-an",
            "-filter_complex",
            graph,
            "-map",
            "[v]",
            "-vcodec",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "17",
            "-preset",
            "medium",
            "-threads",
            "3",
            "-g",
            "144",
            "-color_primaries",
            "bt709",
            "-colorspace",
            "bt709",
            "-color_trc",
            "bt709",
            "-movflags",
            "+faststart",
            "-r",
            "24",
            str(solid),
        ],
        "web-h264",
    )
    check(solid, 144, side, side)
    alpha = decoded(dst, [0, 1, 34, 66, 104, 142, 143], alpha=True)
    contact = Image.new("RGB", (365 * 3, 365 * 2), "#092c24")
    assert all(
        im.getpixel((7, 7))[3] < 5 and im.getpixel((side // 2, side // 2))[3] > 248 for im in alpha
    )
    for j, ix in enumerate([0, 2, 3, 4, 5, 6]):
        im = alpha[ix].resize((365, 365), Image.Resampling.LANCZOS)
        if j % 2 == 0:
            contact.paste(Image.new("RGB", im.size, "#f4f2eb"), ((j % 3) * 365, (j // 3) * 365))
        contact.paste(im, ((j % 3) * 365, (j // 3) * 365), im)
    contact.save(safe(PRE / "website-check.jpg"), quality=96)
    bg = decoded(solid, [0])[0]
    bgc = bg.getpixel((7, 7))
    im = Image.eval(alpha[0].getchannel("A"), lambda x: x)

    def error(a, b):
        x = np.asarray(a).astype("float32")
        y = np.asarray(b).astype("float32")
        return round(
            float(np.mean(abs((x[:, :, :3] * x[:, :, 3:4] - y[:, :, :3] * y[:, :, 3:4]) / 255))), 3
        )

    loop = {
        "end_to_start": error(alpha[-1], alpha[0]),
        "start_to_second": error(alpha[0], alpha[1]),
        "penultimate_to_end": error(alpha[-2], alpha[-1]),
        "paper": bgc,
        "alpha": im.getextrema(),
    }
    print(loop, flush=True)
    put("preview/loop-qc.json", json.dumps(loop, indent=2))


if __name__ == "__main__":
    if "cover" in sys.argv:
        covers()
    if "frames" in sys.argv:
        webframes()
    if "web" in sys.argv:
        package()
