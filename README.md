# Moyu Anki Overlay

English | [简体中文](README.zh-CN.md)

Moyu puts due cards from your selected Anki deck in a small, always-on-top desktop window. Reveal the answer by hovering or pressing a key, then grade with the keyboard or mouse. Anki saves each review in your current collection and syncs it with your cards and review history.

<img src="docs/screenshots/overlay.png" alt="The Moyu review overlay showing a question and answer" width="640">

## Before you install

- Use **Anki Desktop 25.09 or newer**. Windows and macOS share one add-on package. Get or update Anki from its [official download page](https://apps.ankiweb.net/).
- The add-on uses Anki's bundled Qt and MathJax. Keep Anki running while you review. You can minimize its main window.
- Choose one installation method. If you already have Moyu, check [updating and keeping your settings](#updating-and-keeping-your-settings) first because older versions could use a different folder name.

## Install

### Option 1 — Enter the AnkiWeb code in Anki

1. In Anki on your computer, choose **Tools → Add-ons → Get Add-ons…**.
2. Enter **`1829742558`** and confirm the download. [Moyu on AnkiWeb](https://ankiweb.net/shared/info/1829742558)
3. Quit Anki completely and reopen it. AnkiWeb and GitHub are published separately and may have different versions available.

### Option 2 — Download the installer from GitHub Releases

1. Open the [latest GitHub release](https://github.com/zoeyzhang233666/moyu-anki-overlay/releases/latest). Under **Assets**, download **`moyu_anki_overlay.ankiaddon`**, the same file for Windows and macOS. Keep the `.ankiaddon` extension.
2. In Anki, open **Tools → Add-ons → Install from File…**, select the downloaded file, and confirm.
3. Quit Anki completely and reopen it.

### Option 3 — Install manually from a source ZIP

1. On the [GitHub release page](https://github.com/zoeyzhang233666/moyu-anki-overlay/releases/latest), select **Source code (zip)** under **Assets**. For the current development snapshot, use **Code → Download ZIP** on the [repository home page](https://github.com/zoeyzhang233666/moyu-anki-overlay).
2. Extract the ZIP and find the folder containing `__init__.py`. In Anki, open **Tools → Add-ons → View Files** to locate the parent add-ons directory, `addons21`, then quit Anki completely.
   - **Windows** — Paste `%APPDATA%\Anki2\addons21` into the File Explorer address bar and press Enter.
   - **macOS** — In Finder, press `⌘⇧G`, paste `~/Library/Application Support/Anki2/addons21`, and press Return.
   - For a custom Anki data directory, use the location Anki opens with **View Files**.
3. Rename the extracted folder that contains `__init__.py` to **`1829742558`** and put it inside `addons21`. If that numbered folder already exists, use the source update steps below. Check that the files sit directly inside the numbered folder.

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

4. Reopen Anki. Under **Tools**, look for **显示/隐藏摸鱼复习条** (Show/Hide Moyu Overlay) and **摸鱼复习条设置…** (Moyu Overlay Settings).

## Start reviewing

1. Open Anki and select a deck with due cards. Stay on the deck screen. If auto-show is enabled, the overlay appears after the profile opens. You can also use **Tools → 显示/隐藏摸鱼复习条** (Show/Hide Moyu Overlay). The default shortcut is **Ctrl+Shift+M** on Windows and **⌘⇧M** on macOS. You can see your current shortcut in **Tools**.
2. Hover over the overlay or press **Space / Enter** while the overlay can receive keystrokes to reveal the answer.
3. With the answer visible, press **1** for Again, **2** for Hard, **3** for Good, or **4** for Easy. Space and Enter default to Good after reveal. The next card starts with its answer hidden. Press a review key to continue immediately, or move the pointer away and back to reveal by hovering.
4. Once the answer is visible, a single click defaults to Good, a double click hides the overlay, and a triple click rates Again. After switching windows, the first single click may only restore focus. Drag the card to move it or drag either edge to resize. Dragging never grades a card.
5. Use **⌘Z** on macOS or **Ctrl+Z** on Windows to undo the last eligible rating. By default **0 / Esc** reveals the answer first, then deletes the current card on the next press. Other cards from the same note are retained.

Open **Tools → 摸鱼复习条设置…** (Moyu Overlay Settings) to adjust appearance, fonts, shortcuts, mouse actions, or MathJax. On Windows, you can choose an installed system font for Chinese characters, such as Microsoft YaHei. The overlay hides when you enter the main Anki reviewer.

<img src="docs/screenshots/settings.png" alt="Moyu settings for appearance, fonts, and shortcuts" width="360">

The overlay displays card HTML/CSS, including paragraphs, lists, and explicit text colors. Anki's bundled MathJax renders `\(...\)` and `\[...\]` formulas by default. Turning MathJax off shows the formula source. Use Anki's main reviewer for template scripts, audio playback, and typing answers. The overlay uses native macOS support for Spaces and full-screen apps. Windows manages always-on-top behavior through its own window manager.

## Updating and keeping your settings

### If you already use the numbered folder `1829742558`

- **AnkiWeb** — Use **Tools → Add-ons → Check for Updates**, then restart Anki.
- **GitHub installer** — Download the newer `.ankiaddon`, install it over the current copy with **Install from File…**, and restart. GitHub and AnkiWeb use the same folder, so Anki retains your saved settings.
- **Source ZIP** — Quit Anki and move the existing `1829742558` folder outside `addons21` as a backup. Install the new source as in Option 3, then copy `meta.json` and `user_files` from the backup if present. Keep the new release's `config.json` for its defaults. Your settings live in `meta.json`.
- When switching channels, keep using the numbered folder. **Check for Updates** may replace a GitHub or source installation if AnkiWeb later publishes a newer upload. To switch immediately to the version currently on AnkiWeb, enter the same add-on code again.

### If an older copy uses `moyu_anki_overlay` or another custom folder name

1. Quit Anki completely and back up the old folder outside `addons21`.
2. If `addons21` has no `1829742558` folder yet, rename the old folder to `1829742558`, then follow the update steps for your chosen channel. If the old folder is a symbolic link, copy its contents into a regular folder first.
3. If both folders already exist, back up both and decide whose settings to keep. Move the old folder out of `addons21` and update the numbered copy. To use the legacy settings, copy its `meta.json` and `user_files` (if present) into the numbered folder before reinstalling the desired version. Settings from the two copies are kept separately.
4. Restart Anki, confirm that only one copy is enabled, and check your settings. The installer asks Anki to disable the known legacy folder `moyu_anki_overlay`, leaving its settings there. For a source ZIP install or a custom old folder name, move the old folder outside `addons21` yourself.

## Moving to another computer

Install Anki, sign in to the same AnkiWeb account, and sync your decks, media, and review history. Then reinstall Moyu using one of the three methods above. Add-ons and their settings are stored locally. To bring your settings with you, quit Anki on the old computer and back up the add-on folder. After installing on the new computer, quit Anki and restore the saved settings using the [source update steps](#if-you-already-use-the-numbered-folder-1829742558), or reselect your preferences in Moyu Settings. Check the font and overlay position if you switch operating systems or screen sizes.

## Development and releases

The [release guide](docs/releasing.md) covers local packaging, automated checks, GitHub Releases, and how to update the existing AnkiWeb listing with the same file.

## Acknowledgements

Special thanks to [@Prologue23](https://github.com/Prologue23) for contributing MathJax support, enabling LaTeX formulas to render directly in the Moyu review overlay ([PR #1](https://github.com/zoeyzhang233666/moyu-anki-overlay/pull/1)).

## License and feedback

You may modify and use this personal study tool. Please credit the source when redistributing it. For install, rendering, and input issues, include your Anki and operating system versions in a report. [GitHub Issues](https://github.com/zoeyzhang233666/moyu-anki-overlay/issues)
