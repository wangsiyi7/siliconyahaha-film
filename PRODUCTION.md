# 制作手册 · Next Stop, Rabbit Hole

一张车票在键盘旁打印出来。兔子带上相机，接下来的 72 秒里，网页中的工具变成了旅途中的道具。这份手册从成片往回走，带你找到每个镜头、声音和时间点。

[正片](https://wangsiyi7.github.io/siliconyahaha-film/#watch) · [下载中心](https://github.com/wangsiyi7/siliconyahaha-film/releases/tag/v1.0.1) · [许可](RIGHTS.md) · [English quick start](#english-quick-start)

## 选择起点

| 目标 | 需要的文件 | 从这里开始 |
| --- | --- | --- |
| 看电影、改展示页 | [Git 仓库](https://github.com/wangsiyi7/siliconyahaha-film) | 在仓库根目录运行 `python -m http.server 8000 --bind 127.0.0.1 --directory docs`，打开 [localhost](http://127.0.0.1:8000/)。静态页面没有构建步骤。 |
| 重新剪片、换旁白 | [SiliconYahaha-Edit.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Edit.zip) | 解压并用 Blender 4.5 LTS 打开 `SiliconYahaha.blend`。让 `media` 与它保持同级。[五轨说明](https://github.com/wangsiyi7/siliconyahaha-film/tree/main/edit) |
| 修改三维场景 | [renders 目录](https://github.com/wangsiyi7/siliconyahaha-film/tree/main/renders) | 贴图已打包进场景。在 Blender 中打开 `loop.blend`，跳到第 56 帧，与[制作展示](https://wangsiyi7.github.io/siliconyahaha-film/#making)对照。 |
| 合成整部影片、改动画或音乐 | [SiliconYahaha-Source.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Source.zip) | 将整包解压到独立的目录，在包含 `requirements.txt` 的目录里执行下文命令。十组镜头和混音都已备好，可在本机 CPU 合成。 |

Git 历史收录源代码、小型素材、已打包的场景和网页。GitHub 自动提供的 `Source code (zip)` 是仓库快照。完整制作包另含渲染素材、采样、分轨、配音和字体。要在克隆的仓库内继续开发，请用 `python tools/restore.py PATH_TO_ZIP` 从制作包或剪辑包恢复大文件。该命令先校对版本指纹，只补缺少的媒体，遇到同名异内容文件会停止。

## 找到镜头

| 时间 | 画面与节奏 | 合成入口 |
| --- | --- | --- |
| 00:00 – 00:18 | 书桌上的玉兔、鼠标点击、车票、车站发车 | [opening.py](source/opening.py) |
| 00:18 – 00:34 | 微信里的链接落成一张阅读卡，切换模型，扫描汽水 | [tools_reel.py](source/tools_reel.py) |
| 00:34 – 00:50 | 报告翻页、榜单、日历与快乐星球 | [archive_reel.py](source/archive_reel.py) |
| 00:50 – 01:12 | 博客里的问题、一张秦皇岛明信片、海岸与片尾 | [closing.py](source/closing.py) |
| 竖版 00:00 – 00:30 | 为小屏重新构图、排字和配乐 | [portrait.py](source/portrait.py) · [social_mix.py](source/social_mix.py) |

[plan.py](source/plan.py) 给出十组镜头的尺寸、透明度和帧数。`renders/plates` 下的 1,176 帧素材参与合成，另有文字、界面动画、图形转场和重复使用的镜头，最终横版是 1,728 帧。为了让文字在不同画幅上保持清晰，排版和图形由 [Skia](source/ink.py) 绘制。透明素材在 MKV 中左半为 RGB，右半为灰度蒙版。[dailies.py](source/dailies.py) 读取并还原透明度。

## 准备环境

- 参考环境为 Python 3.12、FFmpeg 与 FFprobe 8.1.2。让后两者位于 PATH，或设置 `FILM_FFMPEG`、`FILM_FFPROBE`。编码需要 libx264、libx264rgb、libvpx-vp9 和 AAC。
- 制作包在 `assets/fonts` 内提供 Noto Sans SC 与 Noto Serif SC 可变字体。Windows 优先使用已安装的字体，包含 Georgia、Arial、Consolas 等。可用 `FILM_FONTS` 指向自己的字体目录。Linux 建议安装 `fonts-liberation2`。不同字体和渲染器版本可能改变字距或像素，请复核换行。
- Windows 下将工程放在 D 盘，脚本会检查项目边界。所有输出在工程内。重复运行会更新同名文件，请保留原始下载包，另存自己的修改。重渲三维镜头需要额外的帧序列空间。

### Windows PowerShell

```powershell
$base = (Resolve-Path -LiteralPath .).Path
if ([IO.Path]::GetPathRoot($base) -ne 'D:\') { throw $base }
$env:TEMP = [IO.Path]::GetFullPath((Join-Path $base 'tmp'))
if ([IO.Path]::GetPathRoot($env:TEMP) -ne 'D:\') { throw $env:TEMP }
$env:TMP = $env:TEMP
$env:TMPDIR = $env:TEMP
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PIP_CACHE_DIR = Join-Path $env:TEMP 'pip'
$env:PYTHONPATH = Join-Path $env:TEMP 'packages'
New-Item -ItemType Directory -Force -Path $env:TEMP | Out-Null
python -B -m pip install --no-cache-dir --target $env:PYTHONPATH -r requirements.txt
```

### Linux 或 macOS

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

## 合成与检查

以下命令从已有镜头开始。前两行生成横版成片。先单独运行 `python -B -s source/finish.py 0` 可以预览开场的画面层。再次剪辑时，只需重新计算有修改的段落，再执行相应封装步骤。

```sh
python -B -s source/finish.py 0 1 2 3 captions
python -B -s source/mux.py Mandarin Music
python -B -s source/portrait.py render
python -B -s source/mux.py Short
python -B -s source/web_ready.py cover frames web
python -B -s source/web_extra.py
python -B -s source/portable.py
python -B -s source/contact_print.py
python -B -s source/qc.py Mandarin Music Short covers
```

- `tmp/edit` 保存四个画面段和独立的底部字幕层。`out` 收集成片、封面和网站用素材。展示页使用精选版本，发布前请手动审片，再更新 `docs`。
- `portable.py` 复用已编码的视频，封装两条音轨、两种字幕与 13 个章节，生成工程根目录下的 `SiliconYahaha-Chapters.mp4`。需要使用支持音轨和章节切换的播放器。
- `preview/quality` 存放质量报告。[qc.py](source/qc.py) 检查帧数、黑帧、音频和片尾二维码。若改变网址或移除二维码，请连同测试预期一起修改。

## 核对画面

首发成片的前 18 秒使用 Mitchell 三次采样及未预乘的透明纸纹。v1.0.1 恢复了这两处开场处理，保留首发成片的所有镜头、声音与剪辑点。可以只重做第 0 段，再重新封装横版。

```sh
python -B -s source/finish.py 0
python -B -s tools/verify_frames.py opening
```

完成全部画面合成后，可用 `python -B -s tools/verify_frames.py` 一次核对四个横版段落、透明字幕层和竖版。脚本用 FFmpeg 按显示顺序解码为 BGRA，逐段计算 SHA-256，对照原版的无损中间文件。压缩方式和容器时间戳的差异不会干扰核对。

`MATCH` 表示整个段落的像素与参照一致。`DIFF` 表示至少一个像素发生变化。主动改编、字体变动、系统和渲染器版本不同都可能造成变化。若只想确认下载是否完整，请直接核对发行文件的 SHA-256。

## 录音棚

配乐《一张去海边的票》以 D 大调、120 BPM 写成。在 24 fps 下，每拍正好 12 帧。试着对照车票出现的瞬间，找到声音与图形的落点。

[score.py](source/score.py) 记录乐器、音高、时值和力度，使用 [VSCO 2 CE](assets/vsco/provenance.json) 的 124 个乐器采样。[foley.py](source/foley.py) 合成纸张、车站、按键与海浪等声音。改编后按顺序运行以下命令，再回到合成步骤。

```sh
python -B -s source/score.py
python -B -s source/foley.py
python -B -s source/mix.py
python -B -s source/social_mix.py
```

旁白来自 `audio/v1` 的 19 条 24 kHz 录音，逐句起点和文字见 [lines.json](audio/v1/lines.json)。修改对白后用 `mix.py` 更新时码与中文字幕，并在 [localize.py](source/localize.py) 同步英文，再运行 `python -B -s source/web_extra.py copytext`。已有录音可以离线使用。请在发行改编作品之前核对[语音与素材许可](RIGHTS.md)。

## 改一组三维镜头

`workbench`、`station`、`coast` 分别是工作台、车站和海岸。`reader`、`switch`、`soda`、`reports`、`calendar`、`smile-orbit` 负责六组产品道具。`loop` 是可循环的玉兔。另有独立海报场景 `brand-poster.blend`。

原始建模脚本使用 Blender 3.0.1 接口，后续渲染使用 Blender 4.5.17。推荐从打包好的 .blend 文件开始。保持原有尺寸、帧范围与透明度，先用一帧小样查看效果。将下方示例替换为本机的 Blender 可执行文件路径。

```powershell
python -B -s source/replate.py loop --blender 'D:\tools\Blender\blender.exe' --proof 56
python -B -s source/replate.py loop --blender 'D:\tools\Blender\blender.exe'
```

第一条命令缩小到原尺寸的四分之一，使用少量采样。第二条命令使用本地 CPU 渲染完整镜头，并在 `tmp/rebuild/full` 中生成新的 MKV 与校验 JSON。对比后将这两个文件放回 `renders/plates`，再合成受影响的段落。脚本不会自动替换原素材。

## 重建五轨剪辑工程

生成横版、字幕层和混音后运行 `python -B -s source/editor_media.py`，再在 Blender 4.5 的 Video Editing 模板中执行 [timeline.py](source/timeline.py)。它会重建 `edit/SiliconYahaha.blend`。使用独立工作副本，以免覆盖自己调整过的时间线。

横版字幕层、16 段画面、旁白、音效和音乐可分开调整。移动工程时保留 `edit/media` 的相对位置。片内产品标题和转场已经合成在每段画面中，修改它们时请返回对应的 Python 文件。

## English quick start

1. For the interactive screening room, clone [the repository](https://github.com/wangsiyi7/siliconyahaha-film) and serve `docs` over HTTP. Use `?lang=en` for English, `?lang=en&t=34#watch` to open the reports chapter and `?lang=en#short` for the vertical cut.
2. For editorial work, download **SiliconYahaha-Edit.zip** from [the release](https://github.com/wangsiyi7/siliconyahaha-film/releases/tag/v1.0.1). Keep `media` next to the Blender 4.5 file. Mute channel 3 to replace the narration or channel 5 to hide the lower captions.
3. For compositing, extract **SiliconYahaha-Source.zip**. This archive includes the ten rendered plates, eleven 3D scenes, sound, fonts and Python source. On Windows use drive D. Install Python 3.12 and FFmpeg with FFprobe, then use the platform setup and the nine commands under **合成与检查** above. Existing plates need no GPU or cloud account.
4. For a new render, edit a packed scene in Blender 4.5 LTS and use `source/replate.py` with `--proof 56` before rendering a full take. Review the new files under `tmp/rebuild` before replacing any plate.
5. After compositing, run `python tools/verify_frames.py` to compare the decoded picture and lower subtitle layers with the original intermediates. Font and library differences can change rendered pixels.
6. Check the [rights guide](RIGHTS.md) before redistributing a remix. For contributions to the repository, see [CONTRIBUTING.md](https://github.com/wangsiyi7/siliconyahaha-film/blob/main/CONTRIBUTING.md).
