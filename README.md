<p align="center">
  <a href="https://wangsiyi7.github.io/siliconyahaha-film/#watch"><img src="docs/images/ticket.webp" width="100%" alt="下一站，兔子洞 · 点击车票播放 72 秒动画短片"></a>
</p>

<p align="center">
  <a href="https://wangsiyi7.github.io/siliconyahaha-film/#watch"><b>▶︎ 播放正片</b></a> &nbsp;·&nbsp; <a href="https://wangsiyi7.github.io/siliconyahaha-film/#short">30 秒竖版</a> &nbsp;·&nbsp; <a href="https://github.com/wangsiyi7/siliconyahaha-film/releases/tag/v1.0.1">下载与工程</a> &nbsp;·&nbsp; <a href="PRODUCTION.md">制作手册</a> &nbsp;·&nbsp; <a href="README.en.md">English</a>
</p>

**点一下网页里的兔子，会去哪里？**

一张车票从工作台上冒了出来。围着红围巾的玉兔拎上箱子，穿过车站，把网页里的阅读器、日历和一摞 AI 报告装进旅程。最后，一篇博客把它带到了秦皇岛的海边。

《下一站，兔子洞》是为 [椒盐玉兔 SiliconYahaha](https://siliconyahaha.com/) 制作的开源动画短片。你可以[逐章观看](https://wangsiyi7.github.io/siliconyahaha-film/#chapters)，也可以打开成片背后的 Blender 场景、剪辑时间线和原创乐谱。

<p align="center">
  <a href="https://wangsiyi7.github.io/siliconyahaha-film/#chapters">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/sequence-still.webp">
      <img src="docs/images/sequence.webp" alt="三段动态镜头，工作台、车站与海岸" width="100%">
    </picture>
  </a>
</p>

<p align="center"><sub>1080p &nbsp; / &nbsp; 24 fps &nbsp; / &nbsp; 01:12 &nbsp; / &nbsp; 普通话 · 中英字幕</sub></p>

## 沿途停靠

点击时间，从对应的章节开始看。

| 时间 | 镜头 | 源文件 |
| :--- | :--- | :--- |
| [00:00](https://wangsiyi7.github.io/siliconyahaha-film/?t=0#watch) | 工作台上的第一声点击 | [工作台](renders/workbench.blend) |
| [00:08](https://wangsiyi7.github.io/siliconyahaha-film/?t=8#watch) | 一张前往兔子洞的车票 | [车站](renders/station.blend) |
| [00:18](https://wangsiyi7.github.io/siliconyahaha-film/?t=18#watch) | 微信里的一条链接，变成阅读卡 | [动效](source/tools_reel.py) |
| [00:34](https://wangsiyi7.github.io/siliconyahaha-film/?t=34#watch) | 翻开报告，再翻一页日历 | [翻页](source/archive_reel.py) |
| [00:50](https://wangsiyi7.github.io/siliconyahaha-film/?t=50#watch) | 秦皇岛的特产是什么？ | [明信片](source/closing.py) |
| [00:58](https://wangsiyi7.github.io/siliconyahaha-film/?t=58#watch) | 骑车去海边找答案 | [海岸](renders/coast.blend) |

## 把第 56 帧拆开看

[![玉兔的网格、白模与最终上色效果，拖动比较三种状态](docs/images/process.webp)](https://wangsiyi7.github.io/siliconyahaha-film/#making)

在[放映室](https://wangsiyi7.github.io/siliconyahaha-film/#making)拖动分界线，看网格怎样组成耳朵、围巾和车票。想自己试试，可以直接下载 [loop.blend](renders/loop.blend)，在 Blender 4.5 中跳到第 56 帧。贴图已经打包进文件。

**画面**　10 组三维镜头共 1,176 帧。Python 和 Skia 将透明素材与界面、文字和转场合成，横版最终为 1,728 帧。竖版有[独立的镜头与排版](source/portrait.py)。

**声音**　[《一张去海边的票》](https://wangsiyi7.github.io/siliconyahaha-film/#music-title)写在 D 大调上，每分钟 120 拍，刚好每拍 12 帧。[乐谱](source/score.py)里能找到每件乐器的音高与力度，[音效](source/foley.py)里藏着纸张、车站和海浪。

## 带走一份拷贝

| 用途 | 下载 | MB |
| :--- | :--- | ---: |
| 离线观看，切换旁白、字幕与 13 个章节 | [双音轨章节版](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Chapters.mp4) | 65.1 |
| 直接放映，普通话与中文字幕 | [横版正片](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Mandarin.mp4) | 63.8 |
| 重新配音，保留音乐与音效 | [无旁白版](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Music.mp4) | 63.0 |
| 手机分享，1080 × 1920 | [30 秒竖版](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Short.mp4) | 24.1 |
| 重新剪辑，16 段画面与五条轨道 | [Blender 剪辑包](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Edit.zip) | 109.7 |
| 重做动画、合成、配乐与音效 | [完整制作包](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Source.zip) | 444.7 |
| 网页嵌入，含透明循环动画 | [网站素材包](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Website.zip) | 21.3 |

[放映与海报合集](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Delivery.zip) &nbsp;·&nbsp; [16 格分镜表](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Frames.jpg) &nbsp;·&nbsp; [原声 M4A](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Score.m4a) &nbsp;·&nbsp; [SHA-256](release/SHA256SUMS.txt) &nbsp;·&nbsp; [下载校验](release/README.md)

> **要重新合成整片，请选上面的「完整制作包」。** GitHub 自动生成的 Source code 只包含仓库快照。制作包另含十组渲染素材、录音、乐器采样与字体，可以离线合成。

## 在本地开一间放映室

有 Python 3 就能预览网页。Windows 用户请在 D 盘的工作目录运行。

```sh
git clone https://github.com/wangsiyi7/siliconyahaha-film.git
cd siliconyahaha-film
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

打开 [本地放映室](http://127.0.0.1:8000/)。要在仓库内开发，可运行 `python tools/restore.py PATH_TO_ZIP` 恢复制作或剪辑素材。脚本会核对下载包的 SHA-256 并保留现有文件。

[从第一帧开始制作](PRODUCTION.md) &nbsp;·&nbsp; [五轨剪辑指南](edit/README.md) &nbsp;·&nbsp; [核对画面](PRODUCTION.md#核对画面) &nbsp;·&nbsp; [参与贡献](CONTRIBUTING.md)

## 许可与致谢

代码与技术文档使用 [MIT](LICENSE)。项目拥有权利的原创动画、模型、配乐与音效按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans) 提供。感谢 [VSCO 2 CE](assets/vsco/provenance.json) 的乐器采样和 [Noto](docs/fonts/OFL.txt) 字体。原站品牌、产品界面与合成语音有各自的权利边界，改编前请读[许可与署名](RIGHTS.md)。

---

<p align="center"><a href="https://siliconyahaha.com/"><img src="docs/images/rabbit.svg" width="38" alt="SiliconYahaha"></a><br><sub>生活不止，AI 不停。</sub></p>
