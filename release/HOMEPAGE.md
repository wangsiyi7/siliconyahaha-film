# 下一站，兔子洞

这个包有两个入口。将 `site/` 的内容放到同一个静态目录，打开 `index.html` 是完整的影片首页，打开 `embed.html` 是只包含播放器的页面。两者共用同一份影片，无需安装依赖，也不会自动出声。

## 三分钟预览

在解压得到的 `SiliconYahaha-Homepage` 目录下运行以下命令，然后访问 [本地首页](http://127.0.0.1:8012/) 或 [播放器](http://127.0.0.1:8012/embed.html)。浏览器可能阻止从本地文件直接加载字幕，请使用 HTTP 预览。

```sh
python -m http.server 8012 --bind 127.0.0.1 --directory site
```

## 选一种接法

**替换首页**　先在原站的分支或预览环境中试用。静态站可将 `site/` 下的文件部署到目标目录，保留其余路由。框架项目请复用站点布局与资源前缀。检查「作品」和「博客」导航是否与原站一致，并保留原站 SEO、统计和现有功能。保留旧版入口和可回退版本。

**嵌入现有页面**　例如把 `site/` 内容放到站点的 `/film/` 目录，然后在合适的位置插入下面的片段。子路径部署时相应调整地址。

```html
<iframe src="/film/embed.html" title="下一站，兔子洞"
        width="1280" height="720" loading="lazy" allowfullscreen
        style="display:block;width:100%;height:auto;aspect-ratio:16/9;border:0"></iframe>
```

**只取影片**　`media/film.mp4` 是 1280 × 720 的网页版本，简体中文、英文和章节使用三个独立 VTT 文件。自托管时让服务器提供正确的 `video/mp4`、`text/vtt` 与 `image/svg+xml`，并支持视频字节范围请求。下载带中文字幕的 1080p 成片请用 [Mandarin.mp4](https://github.com/wangsiyi7/siliconyahaha-film/releases/download/v1.0.1/SiliconYahaha-Mandarin.mp4)。

检查宽屏与手机布局、字幕切换、章节跳转、键盘关闭和原站链接。若原站限制内联脚本或样式，请将它们移入站内文件并遵循站点既有策略。

[给 Agent 的操作说明](https://wangsiyi7.github.io/siliconyahaha-film/agent.md) · [原仓库](https://github.com/wangsiyi7/siliconyahaha-film) · [许可与署名](https://github.com/wangsiyi7/siliconyahaha-film/blob/main/RIGHTS.md)

## English

Serve the contents of `site/` over HTTP. Use `index.html` as a standalone page or `embed.html` inside an existing site. All playback assets are local. Preserve the host site's navigation, verify its links and test a preview before publishing. Keep `LICENSE`, `RIGHTS.md` and `OFL.txt` for attribution. The checksum list covers every file in this archive except the list itself.
