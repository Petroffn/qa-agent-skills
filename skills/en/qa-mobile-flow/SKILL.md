---
name: qa-mobile-flow
description: "Run an explicit scenario on iOS Simulator or Android Emulator using an available mobile MCP connection."
---

# qa-mobile-flow

1. Resolve the platform, target device, scenario and expected checkpoints. For app flows, use the supplied simulator .app or emulator .apk and its bundle ID or package. For an integration smoke, open system Settings.
2. Discover targets with mobile_list. Start the requested target with mobile_boot if needed. Use mobile_install and mobile_launch for the supplied build. Retain the returned device identifier for each subsequent operation.
3. Inspect screenshots before coordinate-based input and after state changes. On Android use original screenshot pixels and pass its dimensions. On iOS prefer accessibility labels from mobile_screen_elements, or pass simulator point coordinates. For Android text that the host cannot inject, record the limitation rather than substituting data.
4. Report each platform independently with device ID, build reference, checkpoints, screenshots and verdict. If a tool or dependency is missing, mark the affected platform blocked and name the prerequisite.
