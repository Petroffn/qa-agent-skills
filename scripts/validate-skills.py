"""Verify the catalog and the metadata of both language editions."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "qa-review", "qa-requirements-review", "qa-test-design", "qa-regression-selection",
    "qa-explore", "qa-bug-investigation", "qa-web-flow", "qa-api-contract",
    "qa-mobile-flow", "qa-automation", "skill-evaluation", "skill-change-verification",
}


def main() -> None:
    for language in ("en", "uk"):
        directory = ROOT / "skills" / language
        actual = {path.parent.name for path in directory.glob("*/SKILL.md")}
        if actual != SKILLS:
            raise SystemExit(f"{language}: missing {SKILLS - actual}; extra {actual - SKILLS}")
        for name in sorted(SKILLS):
            path = directory / name / "SKILL.md"
            content = path.read_text(encoding="utf-8")
            match = re.fullmatch(r'---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n\n(.+)\n', content, re.S)
            if not match or match[1] != name:
                raise SystemExit(f"{path}: invalid metadata")
            description = json.loads(match[2])
            if not isinstance(description, str) or not 0 < len(description) <= 1024:
                raise SystemExit(f"{path}: invalid description")
            if not match[3].startswith(f"# {name}\n\n") or len(match[3].splitlines()) < 5:
                raise SystemExit(f"{path}: missing instructions")
            if language == "uk" and not re.search(r"[іїєІЇЄ]", description + match[3]):
                raise SystemExit(f"{path}: Ukrainian text expected")
    print(f"Validated {2 * len(SKILLS)} skill packages.")


if __name__ == "__main__":
    main()
