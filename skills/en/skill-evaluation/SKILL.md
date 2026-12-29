---
name: skill-evaluation
description: "Design and execute observable evaluations of an agent using a skill."
---

# skill-evaluation

1. Pin the skill revision, task input, fixture and agent configuration. Include success and degraded conditions that test a real decision.
2. Define expected observable evidence before the run. Prefer outputs, tool records and reproducible checks over prose similarity. Keep evaluator expectations out of agent input.
3. Run in isolated workspaces with comparable configuration. For comparisons, change one axis at a time and record repeats when used.
4. Return criteria, outcomes, supporting artifacts and limits. Mark unrun scenarios explicitly and keep conclusions scoped to the evidence.
