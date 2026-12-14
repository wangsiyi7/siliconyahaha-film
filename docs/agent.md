# 《下一站，兔子洞》网站接入指南

[复制任务指令](https://wangsiyi7.github.io/siliconyahaha-film/author/) · [首页预览](https://wangsiyi7.github.io/siliconyahaha-film/home/) · [播放器预览](https://wangsiyi7.github.io/siliconyahaha-film/home/embed.html) · [项目仓库](https://github.com/wangsiyi7/siliconyahaha-film) · [English](#english)

在接收影片的网站工程里操作。只做使用者选定的一项。若仅要求下载，直接读「下载资料」。

## 文件怎么选

| 需要 | 下载 | 取用范围 |
| --- | --- | --- |
| 影片做首页 | [Homepage.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Homepage.zip) | 使用 `SiliconYahaha-Homepage/site/`，内含完整页面、嵌入页和本地媒体 |
| 只要播放器 | [Homepage.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Homepage.zip) | 只取 `site/embed.html`、`site/images/coast.webp` 和 `site/media/` |
| 素材、动效或配图 | [Website.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Website.zip) | 在 `SiliconYahaha-Website/` 中按需选取，文件放在同一层 |
| 发送给朋友或线下放映 | [Mandarin.mp4](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Mandarin.mp4) | 1920 × 1080，普通话，画面内含中文字幕 |
| 原始时间线或三维场景 | [Edit.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Edit.zip) · [Source.zip](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Source.zip) | 只有做剪辑或重渲染时才需要 |

**固定本次输入**　读取一次[文件清单](https://wangsiyi7.github.io/siliconyahaha-film/author/assets.json)，记录 `tag`、`filename`、`url`、`bytes` 和 `sha256`。当前媒体为 [v1.0.1](https://github.com/wangsiyi7/siliconyahaha-film/releases/tag/v1.0.1)。两个网页包在 `members` 中还列出了包内路径、字节数和哈希。先核对来源与完整文件，再解压选用的成员，路径应留在独立工作目录内。下载失败、返回 HTML 或校验不一致时，停止导入该文件并报告。

**变更边界**　改站前检查项目说明、工作区差异、首页路由、静态文件前缀和部署方式，保留当前版本和未提交的工作。站点中已有的功能、导航、URL、语言切换与分析设置应继续可用。优先自托管资源，保持原有内容安全策略。除非站点所有者已授权正式发布，完成到可访问的预览即可。

## 替换首页 · Homepage

1. 在临时预览中完整保留 `site/` 的相对路径。首页的封面、视频和字幕使用同目录下的 `images/`、`media/`。无构建依赖。
2. 静态站将 `site/index.html` 的主体接入现有首页，先检查重名资源。框架项目沿用现有布局、环境与路由，在首页组件中移植海报、章节和弹窗。将静态资源放在独立的 `film/` 目录，按实际公共前缀重写媒体路径，避免全局 CSS 影响站内其他页面。不要把整个仓库覆盖到站点根目录。
3. 用原站真实导航替换示例的「作品」「博客」链接。保留原站其他入口和元数据，旧版首页保留可回退的提交或部署版本。确认现有站点并非因首页替换丢失内容入口。
4. 通过下方验收后，沿用原项目已经授权的发布流程。交付变更文件、预览或正式地址和恢复到上一版本的具体方法。

在解压后的 `SiliconYahaha-Homepage` 目录预览，打开 [127.0.0.1:8012](http://127.0.0.1:8012/)。

```sh
python -m http.server 8012 --bind 127.0.0.1 --directory site
```

## 嵌入影片 · Embed

保留首页。若将上表中的播放器文件放在 `/film/`，可以直接加入以下片段。部署在子目录时，随站点公共前缀调整路径。

```html
<iframe src="/film/embed.html" title="下一站，兔子洞"
        loading="lazy" allowfullscreen width="1280" height="720"
        style="display:block;width:100%;height:auto;aspect-ratio:16/9;border:0"></iframe>
```

已有播放器组件时可以只取媒体。使用原生 `controls`、`playsinline` 与 `preload="none"`。网页版本为 1280 × 720，文字可切换。以下路径以首页包内的 `site/` 内容托管在 `/film/` 为例。

```html
<video controls playsinline preload="none" width="1280" height="720"
       aria-label="下一站，兔子洞" style="display:block;width:100%;height:auto"
       poster="/film/images/coast.webp">
  <source src="/film/media/film.mp4" type="video/mp4">
  <track kind="captions" src="/film/media/film.zh-CN.vtt" srclang="zh-CN" label="简体中文" default>
  <track kind="subtitles" src="/film/media/film.en.vtt" srclang="en" label="English">
  <track kind="chapters" src="/film/media/film.chapters.vtt" srclang="zh-CN" label="章节">
  <a href="/film/media/film.mp4">打开影片</a>
</video>
```

若使用 `Website.zip`，改用扁平路径 `film-poster.webp`、`film.mp4` 与同级的三个 `.vtt` 文件。React 使用 `playsInline`、`srcLang` 和组件样式。示例中的内联样式可移至原站样式表。

## 下载资料 · Download

将上表的 `SiliconYahaha-Mandarin.mp4` 和 `SiliconYahaha-Website.zip` 保存到独立的资料目录。保留原文件名，先检查已有文件，匹配则复用，不同则并排保存。链接遇到重定向时跟随 GitHub 的下载地址。按清单核对字节数和 SHA-256，给出两个本地路径和核对结果。到此结束，不改站点、不提交、不部署。

可用 Python 3.11+ 对两个文件分别计算哈希，也可以在本仓库运行[核验脚本](https://github.com/wangsiyi7/siliconyahaha-film/blob/main/tools/verify_download.py)。

```sh
python -c "from pathlib import Path; from hashlib import sha256; import sys; [print(sha256(Path(p).read_bytes()).hexdigest(),p) for p in sys.argv[1:]]" SiliconYahaha-Mandarin.mp4 SiliconYahaha-Website.zip
```

## 参考改编 · Reuse

在 [制作对照](https://wangsiyi7.github.io/siliconyahaha-film/#making) 选一个细节。可从 `Website.zip` 取 `rabbit-still.webp` 先试布局，再按需使用 `rabbit-loop.webm`（透明）或 `rabbit-loop.mp4`（带背景）。遵循原站尺寸、排版和交互。装饰性图像的替代文字留空，承载入口功能时提供可读名称。默认显示静态图，减少动态效果、离开视口或标签页不可见时暂停。循环动效提供可操作的暂停方式。交付一处可撤回的预览并注明改动。

## 更新素材 · Update

首次接入时在项目已有的依赖记录或单独的 `film-assets.lock.json` 记录每个实际采用的文件。至少保存版本、下载地址、压缩包指纹、成员路径与指纹、目标路径和安装后指纹。改写过路径或样式的文件也要记录变更原因。

1. 重新读取[文件清单](https://wangsiyi7.github.io/siliconyahaha-film/author/assets.json)与[发布页](https://github.com/wangsiyi7/siliconyahaha-film/releases/latest)，对比版本和哈希。补充附件可能沿用同一影片版本。遇到清单落后于发布页，先报告差异，避免混用。
2. 只比较已经接入的文件。上游未变则跳过。未改动的媒体可在校验后替换。保留本地改动，手工移植过的组件、两边都有改动的文件和缺少旧记录的文件只给出差异，单列待合并项。不要删除本地文件。
3. 在新预览里核验更改，保留上一批文件和版本。只为已验证的更新写入新记录。报告原版本、新版本、变更、跳过、冲突和回退方法。

## 交付前检查

- 通过 HTTP 预览手机与桌面，验证实际部署的子路径。核对导航、作品、博客与现有深链接。
- 确认首屏无自动播放。检查起播、暂停、中英文字幕与 00:58 的海边章节。弹窗可用 Escape 关闭，焦点返回触发处。页面离开后停止声音。
- 确认服务器正确提供 `video/mp4`、`text/vtt`、`image/svg+xml`，生产环境建议支持 HTTP 字节范围。查看网络和控制台，排除资源缺失。
- 保留 [MIT 许可](https://github.com/wangsiyi7/siliconyahaha-film/blob/main/LICENSE)、[素材署名及独立权利说明](https://github.com/wangsiyi7/siliconyahaha-film/blob/main/RIGHTS.md)和适用的字体声明。记录作品链接、改编内容及许可。

## 从仓库导出

可选。使用当前主分支的仓库副本，在仓库根目录选一条命令。需要 Python 3.11+。无需下载完整制作包。每次选择新的输出目录，已有文件出现差异时脚本会停止。

```sh
python tools/export_site.py home --out build/home
python tools/export_site.py embed --out build/player
python tools/export_site.py rabbit --out build/rabbit
```

## English

Choose one task at the [prompt picker](https://wangsiyi7.github.io/siliconyahaha-film/author/en.html). Fetch the [manifest](https://wangsiyi7.github.io/siliconyahaha-film/author/assets.json) once per installation. Pin the version, URLs, sizes, archive and member hashes. Work inside the receiving site and retain existing routes and local changes.

- **Homepage** — Preview `SiliconYahaha-Homepage/site/` over HTTP. Adapt only the homepage to the current layout, navigation and public base path. Keep rollback information. Use the existing deployment process only when authorized.
- **Embed** — Keep the homepage. Use `embed.html` with `images/coast.webp` and `media/`, or use the native player above. Check captions, keyboard access and mobile playback.
- **Download** — Save the original Mandarin MP4 and website ZIP to an independent directory. Verify both against the manifest and report local paths, byte counts and hashes. Leave the site unchanged.
- **Reuse** — Try a still first. Add the transparent rabbit only where useful. Provide pause and reduced motion behavior, keep attribution, and return a preview.
- **Update** — Compare the previous installation record with the new manifest and local hashes. Skip unrelated files, preserve edits and flag conflicts. Verify the result and report how to restore the previous version.
