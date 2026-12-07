# 摸鱼复习条（Moyu Anki Overlay）

[English](README.md) | 简体中文

摸鱼复习条把当前牌组的到期卡片放在桌面的置顶小窗里。默认先显示问题，悬停或按键可看答案，再用键盘或鼠标评分。评分写入当前 Anki 集合，随卡片和复习记录正常同步。

<img src="docs/screenshots/overlay.png" alt="摸鱼复习条上的问题与答案" width="640">

## 安装前

- 使用 **Anki 电脑版 25.09 或更新版本**。Windows 和 macOS 共用同一个安装包，可以从 [Anki 官网](https://apps.ankiweb.net/) 下载或升级 Anki。
- 插件使用 Anki 自带的 Qt 和 MathJax，无需单独安装 Python、Qt 或 MathJax。复习时请保持 Anki 运行，主窗口可以最小化。
- 下列三种方式任选一种。已经安装过的用户先看[更新与保留设置](#更新与保留设置)，旧版可能用过不同的插件目录名。

## 安装

### 方式一：在 Anki 里输入 AnkiWeb 编号

1. 打开电脑上的 Anki，点击 **工具 → 插件 → 获取插件…**。
2. 粘贴数字编号 **`1829742558`**，确认并等待下载。[AnkiWeb 插件页面](https://ankiweb.net/shared/info/1829742558)
3. 完全退出 Anki，再重新打开。AnkiWeb 与 GitHub 各自发布，两个渠道的更新可能有时间差。

### 方式二：从 GitHub Releases 下载安装包

1. 打开 [GitHub 最新发行版](https://github.com/zoeyzhang233666/moyu-anki-overlay/releases/latest)，在 **Assets（资源）** 下下载 **`moyu_anki_overlay.ankiaddon`**。Windows 和 macOS 都下载这个文件，并保留 `.ankiaddon` 后缀。
2. 打开 Anki，点击 **工具 → 插件 → 从文件安装…**，选择下载的文件并确认。
3. 完全退出并重新打开 Anki。

### 方式三：下载源码 ZIP 并手动放入插件目录

1. 打开 [GitHub 发行版](https://github.com/zoeyzhang233666/moyu-anki-overlay/releases/latest)，在 **Assets（资源）** 下选择 **Source code (zip)**。如果想安装仓库当前的开发快照，从[仓库首页](https://github.com/zoeyzhang233666/moyu-anki-overlay)选择 **Code → Download ZIP**。
2. 解压 ZIP，找到直接包含 `__init__.py` 的文件夹。在 Anki 里打开 **工具 → 插件 → 查看文件**，记下插件的父目录 `addons21`。然后完全退出 Anki。
   - **Windows**：在文件资源管理器的地址栏粘贴 `%APPDATA%\Anki2\addons21`，按回车。
   - **macOS**：在访达中按 `⌘⇧G`，粘贴 `~/Library/Application Support/Anki2/addons21`，按回车。
   - 如果设置过自定义数据目录，以 Anki 的 **查看文件** 指向的目录为准。
3. 将解压后含有 `__init__.py` 的整个文件夹改名为 **`1829742558`**，放入 `addons21`。如果已有同名目录，按下文的源码更新步骤操作。检查文件直接位于数字目录内。

   ```text
   addons21/
   └── 1829742558/
       ├── __init__.py
       ├── config.json
       ├── config.md
       ├── config_dialog.py
       ├── mac_window.py
       ├── manifest.json
       ├── overlay.py
       ├── review_controller.py
       └── rich_card.py
   ```

4. 重新打开 Anki。在 **工具** 菜单中找到「显示/隐藏摸鱼复习条」和「摸鱼复习条设置…」。

## 开始复习

1. 打开 Anki 并选中含到期卡片的牌组，停留在牌组界面。如果自动显示已开启，复习条会在打开配置文件后出现。也可以点击 **工具 → 显示/隐藏摸鱼复习条**。默认快捷键为 Windows 的 **Ctrl+Shift+M** 和 macOS 的 **⌘⇧M**，可在「工具」菜单核对。
2. 将鼠标移到复习条上，或在复习条接收按键时按 **空格 / 回车**，即可看答案。
3. 答案显示后，按 **1** 重来、**2** 困难、**3** 良好、**4** 简单。再按空格或回车默认评为「良好」。下一张卡先显示问题，可立即按键继续；自动悬停则等鼠标移开再移回。
4. 答案显示后，默认单击评为「良好」、双击隐藏、三击评为「重来」。切换窗口后，第一次单击可能只恢复焦点。按住卡片可拖动，拖动边缘可调宽；拖动不会评分。
5. macOS 用 **⌘Z**、Windows 用 **Ctrl+Z** 撤销最近一次有效的悬浮条评分。默认 **0 / Esc** 先显示答案，再按一次会删除当前卡片。同一笔记的其他卡片保留。

点击 **工具 → 摸鱼复习条设置…** 可调整外观、字体、快捷键、鼠标动作或关闭 MathJax。Windows 上可选电脑已有的中文字体，例如「微软雅黑」。进入 Anki 主界面的复习时，悬浮条会自动隐藏。

<img src="docs/screenshots/settings.png" alt="摸鱼复习条外观、字体和快捷键设置" width="360">

复习条显示卡片 HTML/CSS，可保留分段、列表和显式颜色。默认使用 Anki 内置的 MathJax 渲染 `\(...\)` 和 `\[...\]` 公式。关闭 MathJax 会显示公式源码。模板脚本、音频播放及输入答案控件由 Anki 主复习界面处理。macOS 另有对全屏应用和桌面空间的原生适配；Windows 的置顶行为由系统窗口管理决定。

## 更新与保留设置

### 已使用数字目录 `1829742558`

- **AnkiWeb**：打开 **工具 → 插件 → 检查更新**，按提示更新并重启。
- **GitHub 安装包**：下载新发行版的 `.ankiaddon`，再用 **从文件安装…** 覆盖并重启。安装包与 AnkiWeb 使用同一个目录，Anki 会沿用已保存的设置。
- **源码 ZIP**：退出 Anki 后，把旧的 `1829742558` 整个移到 `addons21` 外备份。按方式三放入新文件，再将备份中的 `meta.json` 和 `user_files`（如有）复制到新目录。设置在 `meta.json` 中，`config.json` 提供当前版本的默认值，使用新版随附的文件。
- 切换渠道也使用这个数字目录。若以后 AnkiWeb 发布了较新的版本，Anki 的「检查更新」可将 GitHub 或源码安装更新为 AnkiWeb 提供的版本。要立即切回 AnkiWeb 当前上架版，可重新输入插件编号。

### 旧版放在 `moyu_anki_overlay` 或其他自定义目录

1. 完全退出 Anki，在 `addons21` 外备份整个旧目录。
2. 若 `addons21` 内还没有 `1829742558`，把旧目录改名为 `1829742558`，随后按所选渠道的更新步骤操作。如果旧目录是符号链接，先把实际目录内容复制到一个普通文件夹。
3. 若两个目录已经同时存在，优先保留想继续使用的那份设置。两份都备份后，把旧目录移到 `addons21` 外，再更新保留的数字目录。若希望沿用旧目录的设置，可将旧目录中的 `meta.json` 和 `user_files`（如有）先复制到数字目录，再覆盖安装所选版本。两份设置不会自动合并。
4. 重启 Anki，确认「工具」菜单和插件列表中只有一份正在启用的摸鱼复习条，再检查设置。正式安装包会请 Anki 停用已知的旧目录 `moyu_anki_overlay`，该目录中的设置会留在原处。手动源码安装或使用其他自定义旧目录时，需要自己把旧目录移出 `addons21`。

## 换电脑

在新电脑装好 Anki 后，登录同一个 AnkiWeb 帐号同步牌组、媒体和复习记录，再任选一种方式安装摸鱼复习条。插件及其设置保存在本机。如果要沿用设置，先在旧电脑退出 Anki 并备份插件目录。在新电脑安装后退出 Anki，按[源码更新步骤](#已使用数字目录-1829742558)恢复备份中的设置，或在插件设置里重新选择字体、快捷键和位置。换到不同系统或不同分辨率后，可能需要重新选字体或移动悬浮条。

## 开发与发布

[开发者发布指南](docs/releasing.md#中文)说明本地打包、自动测试、GitHub Releases 和如何用同一安装包更新现有 AnkiWeb 编号。

## 致谢

特别感谢 [@Prologue23](https://github.com/Prologue23) 为摸鱼复习条贡献 MathJax 支持，让 LaTeX 公式能够直接在悬浮复习条中渲染显示（[PR #1](https://github.com/zoeyzhang233666/moyu-anki-overlay/pull/1)）。

## 许可与反馈

个人学习工具，可自由修改使用。公开分发请保留来源说明。欢迎报告安装、公式渲染和键鼠操作问题，并附上 Anki 版本和系统版本。[GitHub Issues](https://github.com/zoeyzhang233666/moyu-anki-overlay/issues)
