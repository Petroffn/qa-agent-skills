"""Check stdio tool registration and optionally exercise a selected device."""

import argparse
import asyncio
import base64
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = Path(__file__).resolve().parents[1] / "integrations/mobile-mcp/server.py"
EXPECTED = {
    "mobile_list", "mobile_boot", "mobile_install", "mobile_launch", "mobile_tap",
    "mobile_text", "mobile_screen_elements", "mobile_screenshot",
}


async def smoke(args: argparse.Namespace) -> None:
    server = StdioServerParameters(command=sys.executable, args=[str(SERVER)], env={"PATH": os.environ["PATH"]})
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            names = {tool.name for tool in tools.tools}
            if names != EXPECTED:
                raise RuntimeError(f"Unexpected tool set: {names}")
            print(f"Registered {len(names)} MCP tools over stdio.")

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
            images = [item for item in result.content if item.type == "image"]
            if len(images) != 1 or images[0].mimeType != "image/png":
                raise RuntimeError("Expected one PNG image.")
            data = base64.b64decode(images[0].data, validate=True)
            if not data.startswith(b"\x89PNG\r\n\x1a\n"):
                raise RuntimeError("Invalid PNG.")
            if args.output:
                args.output.write_bytes(data)
            print(f"{args.platform}: received a PNG screenshot ({len(data)} bytes).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", choices=("ios", "android"))
    parser.add_argument("--device-id")
    parser.add_argument("--open-settings", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if bool(args.platform) != bool(args.device_id) or (args.device_id is None and (args.open_settings or args.output)):
        parser.error("Device checks require both --platform and --device-id.")
    asyncio.run(smoke(args))
