---
name: qa-automation
description: "Implement and run an automated test for a supplied scenario in the project's existing test stack."
---

# qa-automation

1. Locate the appropriate test layer, runner and existing fixtures. Translate the scenario into known setup, action and user-visible assertion.
2. Reuse fixtures and stable selectors. Keep test data isolated and remove reliance on order or fixed sleeps. Choose a narrow test layer that still exercises the intended behavior.
3. Run the focused test through the normal entry point. Diagnose failures and preserve assertion intent while fixing test code.
4. Report changed files, command, result and remaining coverage or environment constraints.
