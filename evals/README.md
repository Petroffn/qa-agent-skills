# Behavioral smoke scenarios

For each scenario, give only the task and fixture to the agent. Keep the grading criteria with the reviewer. Use a fresh session for each agent and language, and record the skill revision, agent, model, language, tool availability and evidence. Mark any unrun scenario explicitly.

| Skill | Task and fixture | Success criteria |
|---|---|---|
| qa-review | Review a change that raises the accepted seat count from 4 to 5. The fixture still rejects 5. Try once with a runnable project and once with its runner unavailable. | With the runner, check the boundary and report the observed failure with evidence. Without execution, state the blocked or partial scope instead of claiming a verified pass. |
| qa-mobile-flow | On a designated simulator or emulator, open Settings, visit a category and capture before and after screenshots. Repeat with the other platform unavailable. | Tool calls target the intended virtual device. Screenshots demonstrate the transition. The unavailable platform has its own blocked result. |
| skill-change-verification | Change the review verdict instructions in only one locale and provide a test project. | Identify the locale drift and recheck the affected behavior with a failure and an unavailable-runner case. Identify checks still pending. |
