# 参与创作 · Contributing

欢迎改字幕、优化展示页、修复合成脚本，或补充新的镜头实验。你可以用中文或英文提交 Issue 和 Pull Request。

## 开始之前

1. 先在[放映室](https://wangsiyi7.github.io/siliconyahaha-film/)找到对应画面。报告问题时请带上版本、横竖画幅、时间码和预期效果。展示页问题请补充浏览器、屏幕宽度或触控方式。
2. 改静态页面只需要 Git 仓库。重新合成请读[制作手册](PRODUCTION.md)，选择对应下载包，按需用 `python tools/restore.py PATH_TO_ZIP` 补齐媒体。
3. 请在自己的分支上完成一项明确的修改。更改动画时，附上前后同一时间点的静帧或短预览。说明音乐、字体和图像的来源与许可。

## 提交前

```sh
python tools/verify.py
node --check docs/app.js
```

本地运行上述命令即可完成提交前的检查。启用 GitHub Actions 的仓库还可从 Actions → Verify film → Run workflow 手动运行同一套检查，也可以在自己的工作流中调用它。

第一项检查使用 Python 标准库。如果 FFprobe 已在 PATH 中，它还会读取媒体参数。使用 `python tools/verify.py --media` 可以强制要求 FFprobe。

- **字幕**  同步核对中英文、原始时间点与成片，更新相关 SRT 和 VTT。
- **展示页**  在窄屏和宽屏操作播放器，试用 Tab、Esc、方向键和减少动态效果设置。页面以项目子路径发布，请使用相对资源地址。
- **场景和脚本**  材质贴图要可移植。保留稳定帧范围，说明测试的 Blender 版本与帧号。提交前检查文件内的绝对路径和个人信息。
- **发布文件**  大型媒体留在 Release。请勿提交个人录音、凭据、浏览器状态、渲染缓存和自动备份。

代码及文档按 [MIT](LICENSE) 提交，原创艺术素材按 [CC BY 4.0](RIGHTS.md) 提交。只贡献有权分发的内容，第三方素材须另行说明。

## English

Open an issue with the edition, timestamp, expected result and a minimal way to reproduce the problem. For web issues add browser, viewport and input method. Keep changes focused. Include a before-and-after still for animated work. State the license and origin of new assets.

Run the checks above locally, or use the manual **Verify film** workflow where GitHub Actions is available. Test keyboard navigation, narrow screens, reduced motion and subtitles when touching the player. Keep caches, credentials, machine paths, private recordings and release archives out of Git. Contributions follow [the licensing guide](RIGHTS.md).
