---
name: skill-change-verification
description: "Verify an agent skill change with checks proportional to the affected behavior."
---

# skill-change-verification

1. Inspect the diff for changes to discovery, instructions, resources, localization, tool dependencies and installation.
2. Validate package metadata and links when packaging changes. Check corresponding language packages when the contract changes.
3. For behavior changes, exercise a focused success case and the affected fallback. For integration changes, check the tool at its normal entry point, including a missing dependency if relevant.
4. Report results by check type. Tie evidence to the tested revision and list blocked or unrun checks with their impact.
