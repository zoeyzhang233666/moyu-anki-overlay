"""Exercise the exact release package with Anki, Qt, and bundled MathJax."""
import importlib
import json
import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

import aqt
from aqt.addons import AddonManager, InstallOk
from aqt.mediasrv import MediaServer
from aqt.qt import QAction, QApplication, QEventLoop, QMainWindow, QMenu, QPoint, QTimer, Qt
from PyQt6.QtTest import QTest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "dist" / "moyu_anki_overlay.ankiaddon"
CODE = "1829742558"
LEGACY = "moyu_anki_overlay"


class TemporaryAddonManager(AddonManager):
    def deleteAddon(self, module):
        # Use a disposable directory instead of sending test files to OS Trash.
        shutil.rmtree(self.addonsFolder(module))


class PackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(["moyu-tests"])
        cls.app.setQuitOnLastWindowClosed(False)

    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        window = QMainWindow()
        self.addCleanup(window.close)
        window.pm = SimpleNamespace(addonFolder=lambda: str(self.root))
        window.form = SimpleNamespace(actionAdd_ons=QAction(window), menuTools=QMenu(window))
        self.manager = TemporaryAddonManager(window)
        window.addonManager = self.manager
        self.addCleanup(sys.path.remove, str(self.root))

    def install(self, manifest=None):
        result = self.manager.install(str(PACKAGE), manifest=manifest)
        self.assertIsInstance(result, InstallOk)
        self.assertTrue(result.compatible)
        self.assertEqual(self.manager.addon_meta(CODE).ankiweb_id(), int(CODE))
        return result

    def test_archive_has_current_runtime_files_and_valid_metadata(self):
        expected = {path.name for path in ROOT.glob("*.py")} | {
            "manifest.json", "config.json", "config.md",
        }
        with ZipFile(PACKAGE) as package:
            self.assertIsNone(package.testzip())
            self.assertCountEqual(package.namelist(), expected)
            for name in expected - {"manifest.json"}:
                data = package.read(name)
                self.assertEqual(
                    data.decode("utf-8").replace("\r\n", "\n"),
                    (ROOT / name).read_text(encoding="utf-8"),
                    name,
                )
                if name.endswith(".py"):
                    compile(data, name, "exec")
            manifest = self.manager.readManifestFile(package)
            self.assertEqual(manifest["package"], CODE)
            self.assertEqual(manifest["conflicts"], [LEGACY])
            self.assertEqual(manifest["min_point_version"], 250900)
            self.assertGreater(manifest["mod"], 0)
            self.assertTrue(json.loads(package.read("config.json"))["mathjax"])

    def test_ankiweb_file_and_source_share_settings(self):
        # A source install uses the same numbered directory and has no package
        # installer to generate metadata. Seed settings as Anki would save them.
        source = self.root / CODE
        source.mkdir()
        shutil.copy(ROOT / "__init__.py", source)
        shutil.copy(ROOT / "config.json", source)
        user_config = {"pos_x": 135, "font_size": 18, "shortcuts": {"good": "G"}}
        self.manager.writeConfig(CODE, user_config)
        user_files = source / "user_files"
        user_files.mkdir()
        (user_files / "keep.txt").write_text("keep", encoding="utf-8")

        # These are the manifest overrides applied by Anki's AnkiWeb downloader.
        ankiweb_metadata = {"package": CODE, "name": "AnkiWeb copy", "mod": 10,
                            "min_point_version": 250900, "branch_index": 0}
        for manifest in (None, ankiweb_metadata, None):
            with self.subTest(manifest=manifest):
                self.install(manifest)
                self.assertEqual(self.manager.allAddons(), [CODE])
                self.assertEqual(self.manager.addonMeta(CODE)["config"], user_config)
                self.assertTrue(self.manager.getConfig(CODE)["mathjax"])
                self.assertEqual((user_files / "keep.txt").read_text(encoding="utf-8"), "keep")

    def test_file_install_disables_legacy_directory_without_erasing_it(self):
        legacy = self.root / LEGACY
        legacy.mkdir()
        shutil.copy(ROOT / "__init__.py", legacy)
        settings = {"card_width": 300}
        self.manager.writeConfig(LEGACY, settings)

        result = self.install()

        self.assertIn(LEGACY, result.conflicts)
        self.assertFalse(self.manager.isEnabled(LEGACY))
        self.assertTrue(self.manager.isEnabled(CODE))
        self.assertEqual(self.manager.addonMeta(LEGACY)["config"], settings)

    def test_legacy_settings_survive_using_numbered_directory_before_upgrade(self):
        legacy = self.root / LEGACY
        legacy.mkdir()
        shutil.copy(ROOT / "__init__.py", legacy)
        settings = {"font_family": "Arial", "mathjax": False}
        self.manager.writeConfig(LEGACY, settings)
        legacy.rename(self.root / CODE)

        self.install()

        self.assertEqual(self.manager.allAddons(), [CODE])
        self.assertEqual(self.manager.addonMeta(CODE)["config"], settings)

    def test_packaged_overlay_renders_and_handles_qt_input(self):
        self.install()
        server = MediaServer(self.manager.mw)
        server.start()
        self.addCleanup(server.shutdown)
        self.assertTrue(server._ready.wait(10), "Anki's media server did not start")
        host = self.manager.mw
        host.serverURL = lambda: f"http://127.0.0.1:{server.getPort()}/"

        with patch.object(aqt, "mw", host):
            self.manager.loadAddons()
            addon = sys.modules[CODE]
            self.addCleanup(aqt.gui_hooks.profile_did_open.remove, addon._on_profile_loaded)
            self.addCleanup(aqt.gui_hooks.state_did_change.remove, addon._on_state_change)
            self.assertEqual(
                [action.text() for action in host.form.menuTools.actions()],
                ["显示/隐藏摸鱼复习条", "摸鱼复习条设置…"],
            )
            overlay_module = importlib.import_module(f"{CODE}.overlay")
        for name in tuple(sys.modules):
            if name == CODE or name.startswith(CODE + "."):
                self.addCleanup(sys.modules.pop, name, None)
        controller = SimpleNamespace(active=True, card=object())
        controller.current_html = lambda: (
            r'<p><em>Front</em> \(x^2\)</p>',
            r'<hr id="answer"><ul><li>Back \[\frac{1}{2}\]</li></ul>',
            r'<p style="color:red">Note \(y\)</p>',
        )
        ratings = []
        controller.answer = lambda ease: ratings.append(ease) or True
        controller.stop = lambda: setattr(controller, "active", False)
        overlay = overlay_module.MoyuOverlay(controller, {}, lambda _settings: None)
        self.addCleanup(overlay.close)
        overlay.show()
        self.assertTrue(overlay.windowFlags() & Qt.WindowType.WindowStaysOnTopHint)

        self.wait_for(lambda: self.js(overlay, "window.__moyuMathDone === 1"))
        self.assertEqual(
            self.js(overlay, "['front','back'].map(part => "
                    "document.querySelectorAll('#moyu-' + part + ' mjx-container').length)"),
            [1, 2],
        )
        self.assertTrue(self.js(overlay, """
            Boolean(document.querySelector('#moyu-front em') &&
                    document.querySelector('#moyu-back li') &&
                    getComputedStyle(document.querySelector('.moyu-extra-note p')).color
                        === 'rgb(255, 0, 0)')
        """))
        self.assertEqual(self.js(overlay, "getComputedStyle(document.querySelector('#moyu-back')).display"), "none")

        # Offscreen Qt has no reliable native focus. Simulate a focused window
        # and send real Qt key/mouse events through the widget's handlers.
        with patch.object(overlay, "_anki_active", return_value=True), \
             patch.object(overlay, "_window_has_focus", return_value=True):
            QTest.keyClick(overlay, Qt.Key.Key_Space)
            self.wait_for(lambda: overlay._rendered_expanded)
            QTest.keyClick(overlay, Qt.Key.Key_3)
            self.assertEqual(ratings, [3])

            QTest.keyClick(overlay, Qt.Key.Key_Space)
            self.wait_for(lambda: overlay._rendered_expanded)
            for _ in range(3):
                QTest.mouseClick(overlay, Qt.MouseButton.LeftButton, pos=QPoint(20, 15))
            self.assertEqual(ratings, [3, 1])
            QTest.keyClick(overlay, Qt.Key.Key_Space)
            self.wait_for(lambda: overlay._rendered_expanded)
            QTest.mouseClick(overlay, Qt.MouseButton.LeftButton, pos=QPoint(20, 15))
            QTest.qWait(QApplication.doubleClickInterval() + 60)
            self.assertEqual(ratings, [3, 1, 3])

        # The disabled setting keeps source delimiters with no MathJax output.
        self.assertTrue(self.js(overlay, "window.__moyuMathDone === 1"))
        overlay.apply_config({"mathjax": False})
        self.wait_for(lambda: self.js(overlay, r"""
            !window.__moyuMathjax &&
                document.querySelector('#moyu-front')?.textContent.includes('\\(x^2\\)')
        """))
        self.assertEqual(self.js(overlay, "document.querySelectorAll('mjx-container').length"), 0)

        with patch.object(overlay, "_anki_active", return_value=True), \
             patch.object(overlay, "_window_has_focus", return_value=True):
            QTest.keyClick(overlay, Qt.Key.Key_Space)
            self.wait_for(lambda: overlay._rendered_expanded)
            for _ in range(2):
                QTest.mouseClick(overlay, Qt.MouseButton.LeftButton, pos=QPoint(20, 15))
            self.wait_for(lambda: not overlay.isVisible())
            self.assertEqual(ratings, [3, 1, 3])

    def js(self, overlay, script):
        result = []
        loop = QEventLoop()

        def done(value):
            result.append(value)
            loop.quit()

        overlay.web.page().runJavaScript(script, done)
        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(loop.quit)
        timer.start(1000)
        if not result:
            loop.exec()
        return result[0] if result else None

    def wait_for(self, predicate):
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            if predicate():
                return
            QTest.qWait(30)
        self.fail("Timed out waiting for Qt/MathJax")
