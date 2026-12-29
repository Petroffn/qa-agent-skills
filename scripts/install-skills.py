"""Install one language of the QA skills for Codex or Claude Code."""

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESTINATIONS = {"codex": ".agents/skills", "claude": ".claude/skills"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=DESTINATIONS, required=True)
    parser.add_argument("--lang", choices=("en", "uk"), required=True)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--global", dest="global_install", action="store_true")
    parser.add_argument("--skill", action="append", help="Install only this skill; repeat for multiple skills.")
    args = parser.parse_args()
    source = ROOT / "skills" / args.lang
    packages = {path.name: path for path in source.iterdir() if (path / "SKILL.md").is_file()}
    selected = sorted(set(args.skill or packages))
    unknown = set(selected) - packages.keys()
    if unknown:
        parser.error(f"Unknown skills: {', '.join(sorted(unknown))}.")
    project = Path.home() if args.global_install else args.project.expanduser().resolve()
    if not project.is_dir():
        parser.error(f"Project directory does not exist: {project}")
    destination = project / DESTINATIONS[args.agent]
    pending = []
    for name in selected:
        path = destination / name
        if not path.exists() and not path.is_symlink():
            pending.append(name)
        elif (
            not path.is_symlink()
            and path.is_dir()
            and not (path / "SKILL.md").is_symlink()
            and {p.name for p in path.iterdir()} == {"SKILL.md"}
            and (path / "SKILL.md").is_file()
            and (path / "SKILL.md").read_bytes() == (packages[name] / "SKILL.md").read_bytes()
        ):
            print(f"Already installed: {path}")
        else:
            parser.error(f"Existing skill differs: {path}. Move it aside before reinstalling.")
    destination.mkdir(parents=True, exist_ok=True)
    for name in pending:
        shutil.copytree(packages[name], destination / name)
        print(f"Installed: {destination / name}")


if __name__ == "__main__":
    main()
