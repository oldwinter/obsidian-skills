import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "plugins" / "obsidian" / "skills" / "json-canvas" / "SKILL.md").read_text(encoding="utf-8")


class CanvasIdTests(unittest.TestCase):
    def test_skill_requires_unique_16_character_hex_ids(self) -> None:
        self.assertRegex(SKILL, r"unique 16-character hex IDs")
        self.assertIn("`id` | Yes | string | Unique 16-char hex identifier", SKILL)
        self.assertIn("Generate 16-character lowercase hexadecimal strings", SKILL)


if __name__ == "__main__":
    unittest.main()
