"""Portable 24 fps, five-channel Video Sequencer edit for Blender 4.5 LTS."""

import bpy, sys, os, json, math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import *

base = folder("edit")
media = folder("edit/media")
dest = safe(base / "SiliconYahaha.blend")
pre = folder("preview/conform")
prefs = bpy.context.preferences
prefs.filepaths.temporary_directory = str(folder("tmp/vse"))
prefs.filepaths.save_version = 0
prefs.filepaths.use_auto_save_temporary_files = False
prefs.system.memory_cache_limit = 224
if hasattr(prefs.system, "use_sequencer_disk_cache"):
    prefs.system.use_sequencer_disk_cache = False
if hasattr(prefs.system, "sequencer_disk_cache_dir"):
    prefs.system.sequencer_disk_cache_dir = str(folder("tmp/vse-cache"))
# These times refer to the cut, rather than to the handles of the paper wipes.
chapters = [
    (0, "工作台"),
    (4, "点一下，出发"),
    (8, "一张车票"),
    (10, "下一站，兔子洞"),
    (18, "海边的路线"),
    (20, "兔子阅读器"),
    (26, "ClawSwitch"),
    (30, "ScanBot"),
    (34, "GPTs Top 100"),
    (40, "兔子榜单"),
    (43, "兔子日历"),
    (46, "AGI 快乐星球"),
    (50, "博客"),
    (54, "秦皇岛的特产"),
    (58, "去海边找找"),
    (66, "椒盐玉兔"),
]


def standard(sc):
    r = sc.render
    r.resolution_x = 1920
    r.resolution_y = 1080
    r.resolution_percentage = 100
    r.pixel_aspect_x = r.pixel_aspect_y = 1
    r.fps = 24
    r.fps_base = 1.0
    r.use_sequencer = True
    r.use_compositing = False
    sc.frame_start = 1
    sc.frame_end = 1728
    sc.use_preview_range = False
    sc.sync_mode = "AUDIO_SYNC"
    sc.display_settings.display_device = "sRGB"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = 0
    sc.view_settings.gamma = 1.0
    sc.sequencer_colorspace_settings.name = "sRGB"
    sc.audio_volume = 1.0
    r.image_settings.file_format = "FFMPEG"
    r.ffmpeg.format = "MPEG4"
    r.ffmpeg.codec = "H264"
    r.ffmpeg.constant_rate_factor = "PERC_LOSSLESS"
    r.ffmpeg.ffmpeg_preset = "GOOD"
    r.ffmpeg.audio_codec = "AAC"
    r.ffmpeg.audio_channels = "STEREO"
    r.ffmpeg.audio_mixrate = 48000
    r.ffmpeg.audio_bitrate = 256
    r.ffmpeg.gopsize = 24
    r.use_file_extension = True
    r.filepath = "//exports/SiliconYahaha-"
    r.use_stamp = False


def readme():
    text = bpy.data.texts.new("剪辑说明")
    text.write("""下一站，兔子洞
SiliconYahaha  /  01:12
1920 × 1080     24 fps

空格播放，时间轴共五轨

05   中文字幕
04   十六段画面
03   普通话旁白
02   拟音与环境
01   原创配乐

画面已带转场和片内标题。
时间线标记可定位各段。

只换配音时，静音 03。
若需替换底部字幕，隐藏 05。
完整字幕见 media/zh-CN.srt。
保留相邻的 media 文件夹。

导出到工程旁的 exports 目录。
原画与建模文件另存于制作工程。
""")
    text.cursor_set(0, character=0)
    text.use_fake_user = True
    for a in bpy.context.screen.areas:
        if a.type == "FILE_BROWSER":
            a.type = "TEXT_EDITOR"
            t = a.spaces.active
            t.text = text
            t.show_line_numbers = False
            t.show_syntax_highlight = False
            t.font_size = 14
            t.show_word_wrap = True
            t.top = 0
        if a.type == "SEQUENCE_EDITOR" and a.spaces.active.view_type == "SEQUENCER":
            sp = a.spaces.active
            sp.show_region_ui = False
            if hasattr(sp, "show_seconds"):
                sp.show_seconds = True
            if hasattr(sp, "show_markers"):
                sp.show_markers = True
            if hasattr(sp, "show_region_tool_header"):
                sp.show_region_tool_header = False
            reg = next(r for r in a.regions if r.type == "WINDOW")
            with bpy.context.temp_override(area=a, region=reg):
                if bpy.ops.sequencer.view_all.poll():
                    bpy.ops.sequencer.view_all()


def build():
    sc = bpy.context.scene
    sc.name = "下一站，兔子洞"
    standard(sc)
    e = sc.sequence_editor_create()
    e.use_cache_raw = False
    e.use_cache_final = True
    e.proxy_dir = "//proxies/"
    # Give the project a base directory before any relative file is opened.
    bpy.ops.wm.save_as_mainfile(filepath=str(dest), compress=True, relative_remap=False)
    for channel, (name, fn, tag) in enumerate(
        [
            ("配乐 ｜ 一张去海边的票", "01-score.wav", 6),
            ("音效 ｜ 车站、印章、海浪", "02-foley.wav", 4),
            ("旁白 ｜ 普通话", "03-narration.wav", 3),
        ],
        1,
    ):
        st = e.strips.new_sound(name, "//media/" + fn, channel, 1)
        st.volume = 1
        st.mute = False
        st.show_waveform = True
        st.color_tag = f"COLOR_{tag:02}"
        print("Audio", fn, st.frame_final_duration, flush=True)
        assert st.frame_final_duration == 1728
    raw = e.strips.new_movie("画面", "//media/04-picture.mp4", 4, 1)
    assert raw.frame_duration == 1728
    raw.blend_type = "REPLACE"
    print("API split", raw.split.__doc__)
    for secs, _ in reversed(chapters[1:]):
        left = min([s for s in e.strips if s.channel == 4], key=lambda s: s.frame_final_start)
        left.split(1 + secs * 24, "SOFT")
    pics = sorted([s for s in e.strips if s.channel == 4], key=lambda s: s.frame_final_start)
    assert len(pics) == len(chapters)
    for j, (s, (t, txt)) in enumerate(zip(pics, chapters)):
        assert s.frame_final_start == t * 24 + 1
        s.name = f"{j + 1:02}  {txt}"
        s.color_tag = "COLOR_%02d" % ([5, 5, 5, 5, 7, 7, 7, 7, 8, 8, 8, 8, 2, 2, 2, 2][j])
        sc.timeline_markers.new(txt, frame=t * FPS + 1)
    sub = e.strips.new_movie("字幕 ｜ 中文", "//media/05-subtitles.mov", 5, 1)
    assert sub.frame_duration == 1728
    sub.transform.offset_x = 0
    sub.transform.offset_y = -456
    sub.alpha_mode = "STRAIGHT"
    sub.blend_type = "ALPHA_OVER"
    sub.color_tag = "COLOR_09"
    for j, name in enumerate(["配乐", "音效", "旁白", "画面", "字幕"], 1):
        e.channels[j].name = name
    for s in e.strips:
        s.select = False
    e.active_strip = pics[0]
    sc.frame_set(42)
    readme()
    bpy.ops.wm.save_as_mainfile(filepath=str(dest), compress=True, relative_remap=False)
    print("Editorial ready", dest, len(e.strips), flush=True)


def verify():
    sc = bpy.context.scene
    e = sc.sequence_editor
    assert len(e.strips) == 20 and len(sc.timeline_markers) == 16
    refs = set()
    for s in e.strips:
        raw_path = s.sound.filepath if s.type == "SOUND" else s.filepath
        assert raw_path.replace("\\", "/").startswith("//media/"), raw_path
        ref = safe(bpy.path.abspath(raw_path))
        assert ref.is_file() and ref.parent == base / "media"
        refs.add(ref.name)
    print("Relinked", sorted(refs))
    assert len(refs) == 5
    report = {
        "resources": sorted(refs),
        "markers": 16,
        "strips": len(e.strips),
        "channels": 5,
        "frames": [],
    }
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.image_settings.compression = 9
    for ix in [
        35,
        108,
        211,
        313,
        492,
        572,
        668,
        774,
        931,
        1008,
        1074,
        1170,
        1237,
        1350,
        1513,
        1697,
    ]:
        sc.frame_set(ix + 1)
        png = safe(pre / f"frame-{ix}.png")
        sc.render.filepath = str(png)
        bpy.ops.render.render(write_still=True)
        assert png.is_file() and png.stat().st_size > 18000
        report["frames"].append(ix)
        print("FRAME_OK", ix, png.stat().st_size, flush=True)
    mixdown = safe(pre / "mixdown.wav")
    rc = bpy.ops.sound.mixdown(
        filepath=str(mixdown),
        check_existing=False,
        container="WAV",
        codec="PCM",
        format="S24",
        mixrate=48000,
        channels="STEREO",
        accuracy=1024,
    )
    assert mixdown.exists(), rc
    put("preview/quality/vse.json", json.dumps(report, indent=2))
    print("VSE CONFORM", report, flush=True)


if __name__ == "__main__":
    if "verify" in sys.argv:
        verify()
    else:
        build()
