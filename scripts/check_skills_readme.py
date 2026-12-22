#!/usr/bin/env python3
"""Verify every skill markdown file in skills/ is documented in README.md."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")


def parse_readme_skills(readme_text: str) -> dict[str, str]:
    """Return mapping of level-3 heading names to their body text in README.md."""
    skills: dict[str, list[str]] = {}
    current_skill: str | None = None

    for line in readme_text.splitlines():
        match = HEADING_RE.match(line)
        if match:
            level = len(match.group(1))
            title = match.group(2).strip()
            if level == 3:
                current_skill = title
                skills.setdefault(current_skill, [])
            else:
                current_skill = None
        elif current_skill is not None:
            skills[current_skill].append(line)

    return {name: "\n".join(lines).strip() for name, lines in skills.items()}


def find_skill_names(skills_dir: Path) -> list[str]:
    """Return sorted skill names derived from *.md files in skills_dir."""
    if not skills_dir.is_dir():
        return []
    return sorted(p.stem for p in skills_dir.glob("*.md") if p.is_file())


def check_skills_readme(skills_dir: Path, readme_path: Path) -> list[str]:
    """Return list of validation error messages (empty if all skills are described)."""
    errors: list[str] = []

    if not readme_path.is_file():
        return [f"README not found at {readme_path}"]

    skill_names = find_skill_names(skills_dir)
    documented = parse_readme_skills(readme_path.read_text(encoding="utf-8"))

    for skill in skill_names:
        if skill not in documented:
            errors.append(
                f"Skill '{skill}' (skills/{skill}.md) is missing a '### {skill}' section in {readme_path.name}."
            )
        elif not documented[skill]:
            errors.append(
                f"Skill '{skill}' has a '### {skill}' heading in {readme_path.name} but no description."
            )

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Ensure every skill in skills/ is described in README.md."
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=Path("skills"),
        help="Path to the skills directory (default: skills)",
    )
    parser.add_argument(
        "--readme",
        type=Path,
        default=Path("README.md"),
        help="Path to README.md (default: README.md)",
    )
    args = parser.parse_args(argv)

    errors = check_skills_readme(args.skills_dir, args.readme)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    count = len(find_skill_names(args.skills_dir))
    print(
        f"OK: all {count} skill(s) in {args.skills_dir} are described in {args.readme}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
