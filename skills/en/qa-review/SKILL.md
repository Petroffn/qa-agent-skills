---
name: qa-review
description: "Review a change, execute risk-based QA checks, and issue a verdict for a specific revision."
---

# qa-review

1. Resolve the change, acceptance criteria, revision and test environment. Read project instructions for commands and permitted test data.
2. Map changed behavior and adjacent regressions to observable checks. Prioritize user impact and include meaningful negative cases.
3. Run available checks. For each, record expected result, observed result and evidence. If the revision changes, rerun affected checks before carrying their results forward.
4. Report revision, environment, findings and gaps. Use FAIL for a confirmed failure, BLOCKED when no meaningful check could run, PARTIAL when coverage is incomplete, and PASS when the planned scope passed.
