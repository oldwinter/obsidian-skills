import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")


class ManualInstallPathTests(unittest.TestCase):
    def test_manual_install_uses_plugin_skill_directories(self) -> None:
        self.assertIn("`plugins/obsidian/skills/`", README)
        self.assertIn("~/.copilot/skills/", README)
        self.assertNotIn("`/.claude`", README)
        self.assertNotIn("cp -R skills/.", README)


if __name__ == "__main__":
    unittest.main()
