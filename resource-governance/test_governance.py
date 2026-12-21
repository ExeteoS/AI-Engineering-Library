"""Isolated installer checks; no changes to the real home directory (MIT)."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("governance.py")
PATHS = {
    "codex": ".codex/AGENTS.md",
    "kilo": ".config/kilo/AGENTS.md",
    "cline": "Documents/Cline/Rules/exeteos-governance.md",
}

@unittest.skipIf(not sys.platform.startswith("linux") or os.geteuid() == 0,
                 "Installer requires a regular Linux account")
class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.home = tempfile.TemporaryDirectory()
        self.addCleanup(self.home.cleanup)
        self.root = Path(self.home.name)
        self.env = dict(os.environ, HOME=self.home.name)

    def cli(self, agent, action, *options, succeeds=True):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), action, "--agent", agent, *options],
            env=self.env, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode == 0, succeeds,
                         result.stdout + result.stderr)
        return result.stdout

    def target(self, agent):
        target = self.root / PATHS[agent]
        target.parent.mkdir(parents=True, exist_ok=True)
        return target

    def test_lifecycle(self):
        for agent in PATHS:
            with self.subTest(agent=agent):
                p = self.target(agent)
                self.assertIn("absent", self.cli(agent, "inspect"))
                self.cli(agent, "verify", succeeds=False)
                self.cli(agent, "install", "--dry-run")
                self.assertFalse(p.exists())
                self.cli(agent, "install")
                before = p.read_bytes()
                self.assertNotIn(b"{{ENTRY}}", before)
                self.assertIn(str(SCRIPT.parent / "AGENTS.md").encode(), before)
                self.cli(agent, "verify")
                self.cli(agent, "install")
                self.assertEqual(p.read_bytes(), before)
                self.cli(agent, "uninstall", "--dry-run")
                self.assertTrue(p.exists())
                self.cli(agent, "uninstall")
                self.assertFalse(p.exists())

    def test_custom_content_is_preserved(self):
        for agent in PATHS:
            with self.subTest(agent=agent):
                p = self.target(agent)
                for payload in (b"", b"existing rules"):
                    p.write_bytes(payload)
                    self.assertIn("different", self.cli(agent, "inspect"))
                    for action in ("install", "uninstall", "verify"):
                        self.cli(agent, action, succeeds=False)
                        self.assertEqual(p.read_bytes(), payload)

    def test_missing_parent(self):
        for agent in PATHS:
            with self.subTest(agent=agent):
                self.cli(agent, "install", succeeds=False)
                self.assertFalse((self.root / PATHS[agent]).exists())

    def test_symlink_refusal(self):
        for agent in PATHS:
            with self.subTest(agent=agent):
                p = self.target(agent)
                source = self.root / "protected"
                source.write_text("unchanged")
                p.symlink_to(source)
                self.cli(agent, "install", succeeds=False)
                self.cli(agent, "uninstall", succeeds=False)
                self.assertTrue(p.is_symlink())
                self.assertEqual(source.read_text(), "unchanged")

if __name__ == "__main__":
    unittest.main()
