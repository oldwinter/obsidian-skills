import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFUDDLE = (ROOT / "plugins" / "obsidian" / "skills" / "defuddle" / "SKILL.md").read_text(encoding="utf-8")
KNAP = (ROOT / "plugins" / "obsidian" / "skills" / "knap" / "SKILL.md").read_text(encoding="utf-8")


class DefuddleFlagTests(unittest.TestCase):
    def test_skill_teaches_upstream_markdown_flag(self) -> None:
        self.assertIn("Always use `--md`", DEFUDDLE)
        self.assertIn("defuddle parse <url> --md", DEFUDDLE)
        self.assertNotIn("--frontmatter", DEFUDDLE)
        self.assertNotIn("--user-agent", DEFUDDLE)

    def test_knap_pipeline_uses_upstream_defuddle_markdown(self) -> None:
        self.assertIn("--md --json", KNAP)
        self.assertNotIn("--markdown --json", KNAP)


if __name__ == "__main__":
    unittest.main()
