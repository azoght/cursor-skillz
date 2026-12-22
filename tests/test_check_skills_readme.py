"""Unit tests for scripts/check_skills_readme.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from check_skills_readme import check_skills_readme  # noqa: E402


class TestCheckSkillsReadme(unittest.TestCase):
    def test_all_skills_described_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skills_dir = root / "skills"
            skills_dir.mkdir()
            (skills_dir / "alpha.md").write_text("# Alpha\n", encoding="utf-8")
            (skills_dir / "beta.md").write_text("# Beta\n", encoding="utf-8")

            readme = root / "README.md"
            readme.write_text(
                "# Repo\n\n## The skills\n\n"
                "### alpha\nDoes alpha things.\n\n"
                "### beta\nDoes beta things.\n",
                encoding="utf-8",
            )

            self.assertEqual(check_skills_readme(skills_dir, readme), [])

    def test_missing_skill_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skills_dir = root / "skills"
            skills_dir.mkdir()
            (skills_dir / "alpha.md").write_text("# Alpha\n", encoding="utf-8")
            (skills_dir / "undocumented.md").write_text("# New\n", encoding="utf-8")

            readme = root / "README.md"
            readme.write_text(
                "# Repo\n\n## The skills\n\n### alpha\nDoes alpha things.\n",
                encoding="utf-8",
            )

            errors = check_skills_readme(skills_dir, readme)
            self.assertEqual(len(errors), 1)
            self.assertIn("undocumented", errors[0])

    def test_empty_description_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skills_dir = root / "skills"
            skills_dir.mkdir()
            (skills_dir / "alpha.md").write_text("# Alpha\n", encoding="utf-8")

            readme = root / "README.md"
            readme.write_text(
                "# Repo\n\n## The skills\n\n### alpha\n\n## Usage\nCopy files.\n",
                encoding="utf-8",
            )

            errors = check_skills_readme(skills_dir, readme)
            self.assertEqual(len(errors), 1)
            self.assertIn("no description", errors[0])


if __name__ == "__main__":
    unittest.main()
