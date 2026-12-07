# Releasing Moyu Anki Overlay

[中文](#中文)

## Build and verify

Open a shell at the repository root. The build needs Bash and Python 3. On Windows, use Git Bash with Python available as `python3`. Runtime dependencies come from Anki itself.

```bash
bash -n pack-ankiaddon.sh
./pack-ankiaddon.sh
python3 -m zipfile -t dist/moyu_anki_overlay.ankiaddon
```

The archive contains the Python modules, Anki configuration and manifest at its root. MathJax is served by Anki's local media server from Anki's own assets. The build excludes user settings, logs, caches, screenshots, and developer tooling. The manifest uses AnkiWeb ID `1829742558`, the minimum point version `250900` (Anki 25.09), and the source commit time for `mod`. From a source ZIP without Git history, the build uses the current time unless `SOURCE_DATE_EPOCH` is supplied.

To run the tests, set up a disposable Python 3.13 environment. For example, on macOS:

```bash
python3.13 -m venv .tools/anki-test
source .tools/anki-test/bin/activate
python -m pip install 'aqt[qt]==25.9'
QT_QPA_PLATFORM=offscreen QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu python -m unittest discover -s tests -v
```

The same test suite also runs on Anki 26.09.4. It uses Anki's installer in temporary folders, compares the archive with the source, verifies settings preservation and the legacy-folder conflict, and exercises the installed add-on with Anki's local MathJax and Qt. It checks inline and display formulas, rich card markup, the MathJax switch, window flags, keyboard review, and mouse-event handling.

## GitHub Releases

[Check and release add-on](../.github/workflows/release.yml) runs for PRs and pushes to `main`. It builds one `.ankiaddon` and tests those exact bytes on GitHub-hosted Windows and macOS runners with both Anki versions. Once all checks pass, a run for the current `main` head publishes a stable release tagged `main-<12-character commit SHA>`. The release points at the tested commit and includes `moyu_anki_overlay.ankiaddon`. If `main` has advanced by publication time, the newer commit gets its own run. In **Actions**, rerun a failed workflow or select **Run workflow** on `main` to retry. A rerun for an already published commit verifies the existing asset.

The Qt tests run offscreen. For native desktop testing, use a disposable Anki profile on each OS and record the Anki and OS versions and the results:

1. Install the release package, restart, and check that the overlay opens once and pauses when the main reviewer opens. Check **Check for Updates**, file reinstall, and a source-folder replacement with saved settings.
2. Open a card with inline math on the front, display math on the back, and a rich-text note with a list and an explicit color. Check answer reveal, scrolling on a tall card, and formula source when MathJax is disabled.
3. Try toggling the overlay, revealing with the keyboard, grading, and undoing. Move and resize the window. Test single, double, and triple click, refocus after switching apps, and check that dragging does not submit a rating.
4. Check always-on-top while switching apps. On macOS, also check native full-screen windows and Spaces. On Windows, check focus and CJK font selection using a font installed on that computer.

## Update the existing AnkiWeb listing

1. Download `moyu_anki_overlay.ankiaddon` from the verified GitHub release.
2. Sign in to AnkiWeb with the account that owns [the existing listing](https://ankiweb.net/shared/info/1829742558). Open **Edit** on that listing, or select it under **My Add-ons**. Use the listing's replacement upload control. The site's general **Upload** page is for creating a new listing.
3. Upload the release asset for the applicable version range. Keep Anki 25.09 as the minimum supported version and preserve the existing version ranges as appropriate. Update the bilingual description and release notes, then save.
4. Reopen the public listing and verify that the code is still **`1829742558`** and that the new upload appears. On a disposable Anki profile, use **Get Add-ons…** or **Check for Updates**, restart, and check the new version. GitHub publication and AnkiWeb upload are separate steps. [Anki's add-on sharing guide](https://docs.ankiweb.net/addons/sharing)

## 中文

### 打包与验证

在仓库根目录用 Bash 执行 `./pack-ankiaddon.sh`，再运行 `python3 -m zipfile -t dist/moyu_anki_overlay.ankiaddon`。Windows 可用安装了 Python 的 Git Bash。输出只有一份可用于 Windows、macOS 和 AnkiWeb 的 `.ankiaddon`。包内使用 AnkiWeb 编号 `1829742558`，最低版本为 25.09。MathJax 由 Anki 自带的本地媒体服务提供。测试命令见[上方的本地验证步骤](#build-and-verify)。

GitHub Actions 在 PR 和 `main` 更新时构建同一份安装包，用 Windows、macOS 运行器分别在 Anki 25.09 和 26.09.4 上运行测试。全部通过后为当前 `main` 的提交发布正式 GitHub Release，标签为 `main-<提交 SHA 的前 12 位>`。如果检查期间已有新提交，较新的提交会触发自己的流程。需要重试时可在 **Actions** 中重跑，或选择 `main` 后点击 **Run workflow**。

自动测试使用离屏 Qt，检查安装和配置保留、MathJax 与富文本输出、窗口标志以及模拟键鼠操作。系统焦点、窗口层级、macOS 全屏和 Spaces、真实鼠标和输入法需要按[桌面验证清单](#github-releases)单独测试并记录机型、系统与 Anki 版本。

### 更新 AnkiWeb 上的原插件

1. 下载通过检查的 GitHub Release 中的 `moyu_anki_overlay.ankiaddon`。
2. 用原发布者帐号登录 AnkiWeb，打开[现有插件页面](https://ankiweb.net/shared/info/1829742558)的 **Edit（编辑）**，或从 **My Add-ons（我的插件）** 进入同一个条目。使用现有条目的替换上传功能。网站的通用 **Upload** 入口用于创建新条目。
3. 上传刚下载的安装包，核对版本范围，保留最低版本 25.09，更新中英文描述及版本说明，保存。
4. 打开公开页面，确认仍显示 **`1829742558`**，并核对更新日期。用临时 Anki 配置文件测试「获取插件…」或「检查更新」，重启后确认版本。GitHub Actions 发布到 GitHub，AnkiWeb 由维护者登录后更新。[Anki 官方打包说明](https://docs.ankiweb.net/addons/sharing)
