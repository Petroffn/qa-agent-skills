# QA Agent Skills

[Українська](README.uk.md)

QA workflows for coding agents, localized in English and Ukrainian. Choose one language per installation. Skills use the target project's instructions, test commands and environments.

## Install

Clone this repository with an account that has access. From the project where you want the skills, run:

```sh
python3 /absolute/path/to/qa-agent-skills/scripts/install-skills.py --agent codex --lang en
```

Use `--agent claude` for Claude Code, `--lang uk` for Ukrainian, or `--skill qa-review` for one package. The default destination is project-local. See [installation and updates](docs/install.md) and [mobile MCP setup](docs/mobile-setup.md).

Try asking: “Use qa-review to check this change and report which checks ran with evidence.”

## Catalog

| Skill | What it delivers |
|---|---|
| [qa-review](skills/en/qa-review/SKILL.md) | A revision-specific QA verdict and evidence |
| [qa-requirements-review](skills/en/qa-requirements-review/SKILL.md) | Prioritized questions about unclear or untestable requirements |
| [qa-test-design](skills/en/qa-test-design/SKILL.md) | Prioritized test cases and observable expected results |
| [qa-regression-selection](skills/en/qa-regression-selection/SKILL.md) | Risk-based regression coverage for a change |
| [qa-explore](skills/en/qa-explore/SKILL.md) | Exploratory findings and coverage |
| [qa-bug-investigation](skills/en/qa-bug-investigation/SKILL.md) | Reproduction steps and evidence for a bug |
| [qa-web-flow](skills/en/qa-web-flow/SKILL.md) | Browser scenario results and evidence |
| [qa-api-contract](skills/en/qa-api-contract/SKILL.md) | Observed API contract discrepancies |
| [qa-mobile-flow](skills/en/qa-mobile-flow/SKILL.md) | Per-platform mobile scenario results |
| [qa-automation](skills/en/qa-automation/SKILL.md) | A runnable automated test in the project's stack |
| [skill-evaluation](skills/en/skill-evaluation/SKILL.md) | Agent evaluations with observable criteria |
| [skill-change-verification](skills/en/skill-change-verification/SKILL.md) | Verification scoped to a skill change |

The optional mobile MCP server connects to iOS Simulator and Android Emulator. It accepts user-supplied builds. Its smoke instructions use system Settings.

## Validate

Run `python3 scripts/validate-skills.py` for package checks. [Behavioral scenarios](evals/README.md) can be run in either language and agent. [MIT license](LICENSE).
