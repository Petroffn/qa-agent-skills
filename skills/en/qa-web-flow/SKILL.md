---
name: qa-web-flow
description: "Run an explicit browser scenario and record observable checkpoints."
---

# qa-web-flow

1. Resolve the URL, browser, role, data and expected checkpoints. Use the browser tooling available to the project.
2. Prefer semantic role, label or stable test identifiers. Wait for observable state transitions. For navigation or a save, verify the destination or persisted state.
3. Capture checkpoint outcomes and evidence around deviations. Record actual browser and environment, and stop if access or required test data is missing.
4. Return steps executed, expected and actual results, evidence and blocked steps.
