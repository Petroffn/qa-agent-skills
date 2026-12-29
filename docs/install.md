# Install or update skills

[Українська](install.uk.md)

Requirements: Git access to the repository, Python 3.10 or later, and Codex or Claude Code.

1. Clone the repository into a directory you can keep for updates.
2. Open your target project and set `QA_REPO` to the absolute clone path.
3. Run one of these commands.

```sh
python3 "$QA_REPO/scripts/install-skills.py" --agent codex --lang en
python3 "$QA_REPO/scripts/install-skills.py" --agent claude --lang en
```

Repeat `--skill NAME` to install a subset. Add `--project /path/to/project` for a different project or `--global` for your account. The project destinations are `.agents/skills` for Codex and `.claude/skills` for Claude Code. Global destinations use those paths under your home directory.

You can also manually copy an individual folder from `skills/en` or `skills/uk` into the corresponding directory. Reopen the agent if the skill list is stale. Invoke a skill by name in your request.

For updates or a language change, pull the repository, move the installed folders you intend to replace out of the agent's skills directory, then rerun the installer. Identical packages are skipped and differing existing packages are preserved. Remove only the corresponding installed folders to uninstall.

[Mobile MCP setup](mobile-setup.md)
