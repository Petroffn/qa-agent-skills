# Mobile MCP setup

[Українська](mobile-setup.uk.md)

The MCP server runs on your machine over stdio. Its tools address virtual devices by explicit ID. Install only the platform dependencies you need.

| Platform | Dependencies |
|---|---|
| iOS Simulator | macOS, Xcode with a simulator runtime, working `xcrun simctl`. For touch, accessibility and text, install [idb client and companion](https://fbidb.io/idb/installation/) with label-aware `idb ui tap` support if you plan to tap by label. |
| Android Emulator | Android SDK platform-tools and emulator, plus at least one configured AVD. Put `adb` and `emulator` on PATH. |

## Connect the server

Run from the clone on the machine hosting the simulators:

```sh
QA_REPO="$PWD"
python3 -m venv "$QA_REPO/.venv"
"$QA_REPO/.venv/bin/python" -m pip install -r "$QA_REPO/integrations/mobile-mcp/requirements.txt"

codex mcp add qa-mobile --env "PATH=$PATH" -- \
  "$QA_REPO/.venv/bin/python" "$QA_REPO/integrations/mobile-mcp/server.py"

claude mcp add --transport stdio --scope local --env "PATH=$PATH" qa-mobile -- \
  "$QA_REPO/.venv/bin/python" "$QA_REPO/integrations/mobile-mcp/server.py"
```

Run the registration command for the client you use. For a project-local Claude Code connection, run its registration command from the target project with `QA_REPO` still pointing to the clone. Restart the agent and check its MCP list. For cold boots, configure the client tool timeout to at least 180 seconds, or preboot the target manually. Codex uses `tool_timeout_sec` under `[mcp_servers.qa-mobile]` in its MCP configuration.

## Quick check

1. Call `mobile_list` with `ios` or `android`. Use the simulator UDID or Android AVD name with `mobile_boot` if the target is off, then retain the returned device ID.
2. Call `mobile_launch` with `app_id: settings`, then `mobile_screenshot`.
3. Open a Settings category without changing a setting. On Android, pass pixel coordinates from the original screenshot and its reported width and height to `mobile_tap`. On iOS, use an accessibility label discovered via `mobile_screen_elements` or simulator point coordinates. Capture a second screenshot and confirm the page changed.

For a real app, use `mobile_install` with an absolute path to a simulator `.app` directory or a compatible emulator `.apk`, then supply its bundle ID or package to `mobile_launch`. Android text input accepts printable ASCII other than percent. Use synthetic credentials in test flows.

A command-line smoke is available from the clone. The no-argument mode checks registration without needing a simulator.

```sh
.venv/bin/python scripts/smoke-mobile.py
.venv/bin/python scripts/smoke-mobile.py --platform android --device-id emulator-5554 --open-settings
```

Android device discovery, Settings launch and screenshots have been exercised through MCP on a running emulator. iOS device checks require a working CoreSimulator service and idb for interactive input.

## iOS Settings smoke

Use a normal macOS Terminal and an English-language simulator. Install both idb tools with the [official Homebrew formula](https://fbidb.io/idb/installation/):

```sh
brew tap meta/fb
brew trust meta/fb
brew install meta/fb/idb
```

If Homebrew reports outdated Command Line Tools, install a compatible package from [Apple Developer Downloads](https://developer.apple.com/download/all/?q=Command%20Line%20Tools). Open and boot the simulator in Xcode → Open Developer Tool → Device Hub (Xcode 27+) or Simulator (older Xcode). If Settings is already in a subsection, return to its main screen.

```sh
.venv/bin/python scripts/smoke-mobile.py --ios-settings
```

The script starts its own MCP stdio session. With multiple booted simulators, add `--device-id <UDID>`. Use `--output-dir <path>` to change the screenshot directory. Success prints `PASS: Settings → General via MCP`.
