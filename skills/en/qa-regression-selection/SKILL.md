---
name: qa-regression-selection
description: "Select regression tests from a diff or change description and explain the coverage."
---

# qa-regression-selection

1. Identify changed interfaces, shared code, state, data and downstream consumers.
2. Map each significant risk to an existing test or a proposed check. Include indirect callers affected by shared behavior.
3. Prioritize cases by impact and likelihood. Give a minimum run and additional coverage for broader confidence, with reasons and gaps.
4. State which items were only selected and which actually ran, if execution was requested.
