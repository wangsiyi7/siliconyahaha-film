# 下载与校验 · Release v1.0.1

[打开下载页](https://github.com/wangsiyi7/siliconyahaha-film/releases/tag/v1.0.1) · [SHA-256 清单](SHA256SUMS.txt) · [制作手册](../PRODUCTION.md)

**[直接下载 1080p 中文正片](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Mandarin.mp4)**　72 秒，63.8 MB，含普通话旁白和画面内的中文字幕。

## 给椒盐玉兔

[复制给 Agent](https://wangsiyi7.github.io/siliconyahaha-film/author/) · [预览首页](https://wangsiyi7.github.io/siliconyahaha-film/home/) · [下载独立首页](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Homepage.zip) · [接入手册](../docs/agent.md)

这份 17.2 MB 的补充包可以独立使用。解压后用 `site/index.html` 做影片首页，或把 `site/embed.html` 嵌入原网页。播放器、720p 网页版、海报和字幕都在包内。[包内说明](HOMEPAGE.md)中有本地预览命令。

原十份附件保留[初始校验清单](SHA256SUMS.txt)。主页补充包使用[独立校验值](Homepage.sha256)。[JSON 清单](../docs/author/assets.json)汇总了全部下载地址、字节数、指纹和两个网站包内的文件记录。主页模板与导出工具在主分支中，原影片标签保持不变。

## 从哪里开始

- **观看**　普通话和中英文可选字幕用 [Chapters.mp4](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Chapters.mp4)。放映设备不能切换字幕时可用 [Mandarin.mp4](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Mandarin.mp4)。
- **剪辑**　完整解压 [Edit.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Edit.zip)，在 Blender 4.5 中打开主文件。[五轨结构](../edit/README.md)
- **创作**　[Source.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Source.zip) 包含 306 个制作文件和一份校验清单。解压即可独立使用。改代码时，也可以在 Git 仓库中恢复媒体。
- **网页**　[Website.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Website.zip) 提供带独立字幕的横版、透明循环动画、静态替代图和嵌入示例。整座放映室在 [展示页源码](../docs/index.html) 中。

## 画面复现

v1.0.1 保留了首发成片，更新了开场的三维图像采样和纸纹合成。制作包新增 [verify_frames.py](../tools/verify_frames.py)，可在重新合成后逐段核对像素。画面指纹以原版无损中间文件为准，忽略容器时间戳。[核对方法](../PRODUCTION.md#核对画面)

## 校验一份下载

保持下载文件名不变。在仓库根目录执行以下命令，用实际下载路径替换示例路径。需要 Python 3.11 或以上版本，全程只读。

```sh
python tools/verify_download.py /path/to/SiliconYahaha-Mandarin.mp4
python tools/verify_download.py /path/to/SiliconYahaha-Homepage.zip
python tools/verify_download.py /path/to/SiliconYahaha-Source.zip
```

传入一个目录会核对原版的十个媒体与制作附件。如目录中还有首页补充包，也会一并核对。ZIP 会先校验整个文件，随后流式验证包内每一项，无需解压。请以可信来源取得的清单为准。文件指纹用于核对内容一致性。

未安装 Python 时，可用 PowerShell 取得下载文件的 SHA-256，与[清单](SHA256SUMS.txt)中同名文件对照。

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\SiliconYahaha-Source.zip'
```

## 在克隆的仓库中补齐媒体

```sh
python tools/restore.py --dry-run /path/to/SiliconYahaha-Source.zip
python tools/restore.py /path/to/SiliconYahaha-Source.zip /path/to/SiliconYahaha-Edit.zip
```

可单独传入任一压缩包。制作包对应 167 个媒体与字体文件，剪辑包对应 6 个媒体与字幕文件。脚本会跳过已匹配的文件，遇到本地改动就停止，并保留原文件。制作包与 GitHub 自动生成的仓库快照用途不同。

## English

[Download the homepage](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Homepage.zip) or [copy a task for your agent](https://wangsiyi7.github.io/siliconyahaha-film/author/en.html). The homepage supplement has its own [checksum](Homepage.sha256). The original ten files and tag are unchanged. The [asset manifest](../docs/author/assets.json) covers all eleven downloads.

Use **SiliconYahaha-Chapters.mp4** for selectable captions and audio, **SiliconYahaha-Edit.zip** for a five-channel Blender timeline and **SiliconYahaha-Source.zip** for a complete offline production tree.

Run `python tools/verify_download.py PATH` from the repository with Python 3.11 or newer. Supply an individual download in its original name or a folder containing the ten original downloads. The homepage supplement is checked when present. ZIP contents are checked without extraction. The checksums identify the published bytes. Use a trusted copy of the manifest.

To work in a Git clone, `python tools/restore.py --dry-run PATH` lists the media counts. Omit `--dry-run` to restore the missing files. Your existing work is preserved. See [the rights guide](../RIGHTS.md) before redistributing individual assets.
