import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "plugins" / "obsidian" / "skills" / "obsidian-cli" / "SKILL.md").read_text(encoding="utf-8")


class ObsidianCliContractTests(unittest.TestCase):
    def test_skill_documents_running_app_and_wsl_wrapper(self) -> None:
        self.assertIn("Requires Obsidian to be open", SKILL)
        self.assertIn("https://help.obsidian.md/cli", SKILL)
        self.assertIn("don't install the unrelated npm package `obsidian-cli`", SKILL)
        self.assertIn("On WSL, run `Obsidian.com`", SKILL)

    def test_skill_documents_vault_resolution_order(self) -> None:
        self.assertIn("contains the current directory", SKILL)
        self.assertIn("most recently focused vault", SKILL)
        self.assertIn("`vault=<name>` only works as the first parameter", SKILL)

    def test_skill_does_not_teach_the_removed_silent_flag(self) -> None:
        self.assertIsNone(re.search(r"(?<!`)silent(?!`)", SKILL))
        self.assertIn("There is no `silent` flag", SKILL)
        self.assertIn("add `newtab`", SKILL)


if __name__ == "__main__":
    unittest.main()
