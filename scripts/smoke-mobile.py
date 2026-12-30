"""Check stdio tool registration and optionally exercise a selected device."""

import argparse
import asyncio
import base64
import json
import os
import shutil
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = Path(__file__).resolve().parents[1] / "integrations/mobile-mcp/server.py"
EXPECTED = {
    "mobile_list", "mobile_boot", "mobile_install", "mobile_launch", "mobile_tap",
    "mobile_text", "mobile_screen_elements", "mobile_screenshot",
}



async def ios_settings_smoke(session: ClientSession, device_id: str | None, output_dir: Path) -> None:
    async def call(name: str, arguments: dict):
        result = await session.call_tool(name, arguments)
        if result.isError:
            raise SystemExit(f"{name}: {result.content[0].text}")
        return result

    listing = await call("mobile_list", {"platform": "ios"})
    devices = (listing.structuredContent or json.loads(listing.content[0].text))["devices"]
    booted = [device["device_id"] for device in devices if device["state"] == "Booted"]
    if device_id is None and len(booted) == 1:
        device_id = booted[0]
    if device_id not in booted:
        raise SystemExit(
            "Open a simulator in Device Hub (Xcode 27+) or Simulator first. "
            "If several are booted, pass --device-id with its UDID."
        )

    target = {"platform": "ios", "device_id": device_id}

    async def elements():
        for _ in range(12):
            result = await session.call_tool("mobile_screen_elements", {"device_id": device_id})
            if not result.isError:
                return json.loads(result.content[0].text)
            error = result.content[0].text
            if "no frontmost application" not in error:
                raise SystemExit(f"mobile_screen_elements: {error}")
            await asyncio.sleep(0.5)
        raise SystemExit("Open the booted device's window and bring Settings to the foreground.")

    async def screenshot(phase: str):
        result = await call("mobile_screenshot", target)
        path = output_dir / f"ios-settings-{phase}.png"
        path.write_bytes(screenshot_png(result))
        print(f"Saved {path}")

    await call("mobile_launch", {**target, "app_id": "settings"})
    if not any(item.get("AXUniqueId") == "com.apple.settings.general" for item in await elements()):
        raise SystemExit("Return to the main Settings screen, then rerun the command.")

    output_dir.mkdir(parents=True, exist_ok=True)
    await screenshot("before")
    await call("mobile_tap", {**target, "label": "General"})

    for _ in range(12):
        if any(item.get("AXLabel") == "General" and item.get("role") == "AXHeading"
               for item in await elements()):
            await screenshot("after")
            print("PASS: Settings → General via MCP")
            return
        await asyncio.sleep(0.5)

    await screenshot("after")
    raise SystemExit("General heading did not appear. Check the after screenshot.")


def screenshot_png(result) -> bytes:
    images = [item for item in result.content if item.type == "image"]
    if len(images) != 1 or images[0].mimeType != "image/png":
        raise RuntimeError("Expected one PNG image.")
    data = base64.b64decode(images[0].data, validate=True)
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise RuntimeError("Invalid PNG.")
    return data


async def smoke(args: argparse.Namespace) -> int | None:
    server = StdioServerParameters(command=sys.executable, args=[str(SERVER)], env={"PATH": os.environ["PATH"]})
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            names = {tool.name for tool in tools.tools}
            if names != EXPECTED:
                raise RuntimeError(f"Unexpected tool set: {names}")
            print(f"Registered {len(names)} MCP tools over stdio.")

            if args.ios_settings:
                try:
                    await ios_settings_smoke(session, args.device_id, args.output_dir)
                except SystemExit as error:
                    print(error, file=sys.stderr)
                    return 1
                return

            if args.platform is None:
                return
            target = {"platform": args.platform, "device_id": args.device_id}
            devices = await session.call_tool("mobile_list", {"platform": args.platform})
            if devices.isError:
                raise RuntimeError(devices.content)
            if args.open_settings:
                launch = await session.call_tool("mobile_launch", {**target, "app_id": "settings"})
                if launch.isError:
                    raise RuntimeError(launch.content)
            result = await session.call_tool("mobile_screenshot", target)
            if result.isError:
                raise RuntimeError(result.content)
            data = screenshot_png(result)
            if args.output:
                args.output.write_bytes(data)
            print(f"{args.platform}: received a PNG screenshot ({len(data)} bytes).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--platform", choices=("ios", "android"))
    mode.add_argument("--ios-settings", action="store_true", help="Tap General and save before/after PNGs.")
    parser.add_argument("--device-id")
    parser.add_argument("--open-settings", action="store_true")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("smoke-artifacts"))
    args = parser.parse_args()
    if args.ios_settings:
        if args.open_settings or args.output:
            parser.error("--ios-settings uses --output-dir and opens Settings automatically.")
        missing = [tool for tool in ("xcrun", "idb", "idb_companion") if not shutil.which(tool)]
        if missing:
            parser.error(f"Missing from PATH: {', '.join(missing)}. See docs/mobile-setup.md.")
    elif bool(args.platform) != bool(args.device_id) or (args.device_id is None and (args.open_settings or args.output)):
        parser.error("Device checks require both --platform and --device-id.")
    sys.exit(asyncio.run(smoke(args)))
