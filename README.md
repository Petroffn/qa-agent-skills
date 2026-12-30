# QA Agent Skills

**English** · [Українська](README.uk.md)

[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Skills: 12](https://img.shields.io/badge/skills-12-blue)](#catalog)
[![Workflows](https://img.shields.io/badge/Workflows-3-blue)](#workflows)
[![Testing types](https://img.shields.io/badge/Testing%20types-7-blue)](#testing-types)
[![Skill engineering](https://img.shields.io/badge/Skill%20engineering-2-blue)](#skill-engineering)
[![skills.sh](https://img.shields.io/badge/ecosystem-skills.sh-black)](https://skills.sh/)

I'm exploring how coding agents can help test real projects, from reviewing a pull request to running a scenario on a virtual phone. This open-source toolkit brings those workflows to Codex and Claude Code in English and Ukrainian.

[Quick start](#quick-start) · [Choose a skill](#choose-a-skill) · [Full catalog](#catalog) · [Mobile MCP](#mobile-mcp) · [MIT license](LICENSE)

## What's inside

| Component | What you get |
|---|---|
| 10 QA skills | Review changes, design tests, investigate bugs, test web, API and mobile flows, and write automated tests. |
| 2 skill evaluation skills | Check how an agent uses a skill and verify changes to the skill itself. |
| Mobile MCP | Launch apps, tap, type and capture screenshots on iOS Simulator or Android Emulator. |

All 12 skills are available in both languages. Install individual skills or the full set. The agent uses your project's instructions, test commands and environments.

## Quick start

Clone this repository with an account that has access. From the project where you want the skills, run:

```sh
python3 /absolute/path/to/qa-agent-skills/scripts/install-skills.py --agent codex --lang en
```

Use `--agent claude` for Claude Code, `--lang uk` for Ukrainian, or `--skill qa-review` for one package. The default destination is project-local. See [installation and updates](docs/install.md) and [mobile MCP setup](docs/mobile-setup.md).

Try asking: “Use qa-review to check this change and report which checks ran with evidence.”

## Choose a skill

| I want to… | Start with |
|---|---|
| Check a pull request and see what actually passed | `qa-review` |
| Turn a complaint into reproducible bug steps | `qa-bug-investigation` |
| Prepare test cases for a new feature | `qa-test-design` |
| Run a scenario on a virtual phone | `qa-mobile-flow` |

## Catalog

### Workflows

| Skill | What it delivers |
|---|---|
| [qa-review](skills/en/qa-review/SKILL.md) | A revision-specific QA verdict and evidence |
| [qa-regression-selection](skills/en/qa-regression-selection/SKILL.md) | Risk-based regression coverage for a change |
| [qa-bug-investigation](skills/en/qa-bug-investigation/SKILL.md) | Reproduction steps and evidence for a bug |

### Testing types

| Skill | What it delivers |
|---|---|
| [qa-requirements-review](skills/en/qa-requirements-review/SKILL.md) | Prioritized questions about unclear or untestable requirements |
| [qa-test-design](skills/en/qa-test-design/SKILL.md) | Prioritized test cases and observable expected results |
| [qa-explore](skills/en/qa-explore/SKILL.md) | Exploratory findings and coverage |
| [qa-web-flow](skills/en/qa-web-flow/SKILL.md) | Browser scenario results and evidence |
| [qa-api-contract](skills/en/qa-api-contract/SKILL.md) | Observed API contract discrepancies |
| [qa-mobile-flow](skills/en/qa-mobile-flow/SKILL.md) | Per-platform mobile scenario results |
| [qa-automation](skills/en/qa-automation/SKILL.md) | A runnable automated test in the project's stack |

### Skill engineering

| Skill | What it delivers |
|---|---|
| [skill-evaluation](skills/en/skill-evaluation/SKILL.md) | Agent evaluations with observable criteria |
| [skill-change-verification](skills/en/skill-change-verification/SKILL.md) | Verification scoped to a skill change |

## Mobile MCP

Use your own simulator `.app` or emulator `.apk` and give the agent a scenario to check. To try the connection first, open system Settings and capture a screenshot.

Settings navigation and screenshots were verified on Android Emulator and on iPhone 17 Pro Max with iOS 26.5. After [setting up the mobile MCP](docs/mobile-setup.md#ios-settings-smoke) and opening a booted simulator, run from the repository root:

```sh
.venv/bin/python scripts/smoke-mobile.py --ios-settings
```

The smoke opens Settings, taps General by accessibility label, verifies the General heading, and writes two PNGs to `smoke-artifacts/`.

## Validate

Run `python3 scripts/validate-skills.py` for package checks. [Behavioral scenarios](evals/README.md) can be run in either language and agent. [MIT license](LICENSE).
