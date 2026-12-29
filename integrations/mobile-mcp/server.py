"""Local MCP tools for explicitly selected simulators and emulators."""

import json
import re
import shlex
import shutil
import socket
import struct
import subprocess
import time
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock
from typing import Literal

from mcp.server.fastmcp import FastMCP, Image

Platform = Literal["ios", "android"]
mcp = FastMCP("qa-mobile")
android_boot_lock = Lock()


def executable(name: str) -> str:
    path = shutil.which(name)
    if path is None:
        raise ValueError(f"{name} is missing from the MCP server PATH. See docs/mobile-setup.md.")
    return path


def run(*args: str, timeout: int = 30) -> bytes:
    try:
        result = subprocess.run(
            [executable(args[0]), *args[1:]],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=timeout,
            check=True,
        )
    except subprocess.TimeoutExpired as exc:
        raise ValueError(f"{args[0]} timed out after {timeout}s.") from exc
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or exc.stdout).decode(errors="replace").strip()
        raise ValueError(f"{args[0]} exited with {exc.returncode}: {detail[-1000:]}") from exc
    return result.stdout


def lines(*args: str) -> list[str]:
    return run(*args).decode(errors="replace").splitlines()


def ios_devices() -> list[dict]:
    data = json.loads(run("xcrun", "simctl", "list", "devices", "available", "-j"))
    return [
        {"device_id": d["udid"], "name": d["name"], "state": d["state"], "runtime": runtime}
        for runtime, devices in data["devices"].items()
        for d in devices
    ]


def android_devices() -> dict[str, str]:
    devices = {}
    for line in lines("adb", "devices"):
        fields = line.split()
        if len(fields) == 2 and re.fullmatch(r"emulator-\d+", fields[0]):
            devices[fields[0]] = fields[1]
    return devices


def android_avd(serial: str) -> str:
    result = lines("adb", "-s", serial, "emu", "avd", "name")
    if len(result) < 2 or result[-1] != "OK":
        raise ValueError(f"Could not resolve the AVD for {serial}.")
    return result[0]


def require_booted(platform: Platform, device_id: str) -> None:
    if platform == "ios":
        if any(d["device_id"] == device_id and d["state"] == "Booted" for d in ios_devices()):
            return
    elif android_devices().get(device_id) == "device":
        return
    raise ValueError("Select a booted simulator or emulator from mobile_list.")


def adb(device_id: str, *args: str, timeout: int = 30) -> bytes:
    return run("adb", "-s", device_id, *args, timeout=timeout)


def idb(device_id: str, *args: str) -> bytes:
    return run("idb", *args, "--udid", device_id)


def png_size(data: bytes) -> tuple[int, int]:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("Device did not return a PNG screenshot.")
    return struct.unpack(">II", data[16:24])


def capture(platform: Platform, device_id: str) -> bytes:
    if platform == "android":
        return adb(device_id, "exec-out", "screencap", "-p")
    with TemporaryDirectory() as tmp:
        screenshot = Path(tmp) / "screen.png"
        run("xcrun", "simctl", "io", device_id, "screenshot", str(screenshot))
        return screenshot.read_bytes()


@mcp.tool()
def mobile_list(platform: Platform) -> dict:
    """List available iOS simulators or Android AVDs and connected emulators."""
    if platform == "ios":
        return {"platform": platform, "devices": ios_devices()}
    devices = [
        {"device_id": serial, "state": state, "name": android_avd(serial) if state == "device" else None}
        for serial, state in android_devices().items()
    ]
    return {"platform": platform, "devices": devices, "avds": lines("emulator", "-list-avds")}


def free_emulator_port() -> int:
    used = android_devices()
    for port in range(5554, 5683, 2):
        if f"emulator-{port}" in used:
            continue
        with socket.socket() as console, socket.socket() as adb_socket:
            try:
                console.bind(("127.0.0.1", port))
                adb_socket.bind(("127.0.0.1", port + 1))
            except OSError:
                continue
            return port
    raise ValueError("No free Android emulator port pair.")


def boot_android(avd: str) -> str:
    if avd not in lines("emulator", "-list-avds") or not re.fullmatch(r"[A-Za-z0-9_.-]+", avd):
        raise ValueError("Select an Android AVD from mobile_list.")
    with android_boot_lock:
        for serial, state in android_devices().items():
            if state == "device" and android_avd(serial) == avd:
                process = None
                break
        else:
            port = free_emulator_port()
            serial = f"emulator-{port}"
            process = subprocess.Popen(
                [executable("emulator"), "-avd", avd, "-port", str(port)],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
        deadline = time.monotonic() + 150
        while time.monotonic() < deadline:
            if process is not None and process.poll() is not None:
                raise ValueError(f"Android emulator exited with {process.returncode}. Try opening this AVD in Android Studio.")
            if android_devices().get(serial) == "device":
                if android_avd(serial) != avd:
                    raise ValueError(f"{serial} belongs to a different AVD. List devices and retry.")
                if adb(serial, "shell", "getprop", "sys.boot_completed").strip() == b"1":
                    return serial
            time.sleep(2)
        raise ValueError(f"{serial} is still starting or unavailable. Check mobile_list before retrying.")


@mcp.tool()
def mobile_boot(platform: Platform, target: str) -> dict:
    """Boot an iOS simulator by UDID or Android emulator by AVD name; wait until ready."""
    if platform == "android":
        return {"platform": platform, "device_id": boot_android(target)}
    device = next((d for d in ios_devices() if d["device_id"] == target), None)
    if device is None:
        raise ValueError("Select an iOS simulator UDID from mobile_list.")
    if device["state"] == "Shutdown":
        run("xcrun", "simctl", "boot", target)
    run("xcrun", "simctl", "bootstatus", target, timeout=150)
    return {"platform": platform, "device_id": target}


@mcp.tool()
def mobile_install(platform: Platform, device_id: str, artifact: str) -> dict:
    """Install an explicitly supplied local simulator .app or emulator .apk."""
    path = Path(artifact).expanduser().resolve(strict=True)
    require_booted(platform, device_id)
    if platform == "ios":
        if path.suffix != ".app" or not path.is_dir():
            raise ValueError("iOS requires a simulator .app directory.")
        run("xcrun", "simctl", "install", device_id, str(path), timeout=120)
    else:
        if path.suffix != ".apk" or not path.is_file():
            raise ValueError("Android requires an .apk file.")
        output = adb(device_id, "install", "-r", str(path), timeout=120)
        if b"Success" not in output.splitlines():
            raise ValueError(output.decode(errors="replace").strip())
    return {"device_id": device_id, "installed": path.name}


@mcp.tool()
def mobile_launch(platform: Platform, device_id: str, app_id: str) -> str:
    """Launch a bundle ID (iOS) or launcher package (Android). Use 'settings' for system Settings."""
    require_booted(platform, device_id)
    if app_id != "settings" and not re.fullmatch(r"[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+", app_id):
        raise ValueError("Provide a bundle ID, package name, or 'settings'.")
    if platform == "ios":
        output = run("xcrun", "simctl", "launch", device_id, "com.apple.Preferences" if app_id == "settings" else app_id)
    elif app_id == "settings":
        output = adb(device_id, "shell", "am", "start", "-W", "-a", "android.settings.SETTINGS")
    else:
        action = ["-a", "android.intent.action.MAIN", "-c", "android.intent.category.LAUNCHER", "-p", app_id]
        candidates = adb(device_id, "shell", "cmd", "package", "resolve-activity", "--brief", *action).decode().splitlines()
        component = candidates[-1].strip() if candidates else ""
        if not re.fullmatch(re.escape(app_id) + r"/[A-Za-z0-9_.$]+", component):
            raise ValueError(f"No launcher activity for {app_id}.")
        output = adb(device_id, "shell", "am", "start", "-W", "-n", shlex.quote(component))
    message = output.decode(errors="replace").strip()
    if re.search(r"(?im)^\s*(error|exception)|^Status:\s*(?!ok\b)\w+", message):
        raise ValueError(message)
    return message or "Launch requested."


@mcp.tool()
def mobile_tap(
    platform: Platform,
    device_id: str,
    x: int | None = None,
    y: int | None = None,
    screenshot_width: int | None = None,
    screenshot_height: int | None = None,
    label: str | None = None,
) -> str:
    """Tap an iOS accessibility label or point coordinates, or Android screenshot pixel coordinates.

    For Android, pass the source image dimensions. For iOS coordinate input, convert
    screenshot pixels to simulator points first, or use a visible accessibility label.
    """
    require_booted(platform, device_id)
    if label is not None:
        if platform != "ios" or not label.strip() or label.startswith("-") or x is not None or y is not None:
            raise ValueError("Pass an iOS accessibility label on its own, or x and y.")
        idb(device_id, "ui", "tap", label)
        return "Tap sent."
    if x is None or y is None or x < 0 or y < 0:
        raise ValueError("Provide nonnegative x and y coordinates.")
    if platform == "ios":
        idb(device_id, "ui", "tap", str(x), str(y))
    else:
        width, height = png_size(capture(platform, device_id))
        if (width, height) != (screenshot_width, screenshot_height) or x >= width or y >= height:
            raise ValueError("Coordinates must be inside a current screenshot at its original dimensions.")
        adb(device_id, "shell", "input", "tap", str(x), str(y))
    return "Tap sent."


@mcp.tool()
def mobile_screen_elements(device_id: str) -> str:
    """Read the accessibility tree of a booted iOS simulator using idb."""
    require_booted("ios", device_id)
    return idb(device_id, "ui", "describe-all").decode(errors="replace")


@mcp.tool()
def mobile_text(platform: Platform, device_id: str, text: str) -> str:
    """Type test data into the focused field. Android supports printable ASCII except percent."""
    require_booted(platform, device_id)
    if not text or len(text) > 512 or not text.isprintable():
        raise ValueError("Provide 1–512 printable characters.")
    if platform == "ios":
        run("idb", "ui", "text", "--udid", device_id, "--", text)
    else:
        if not text.isascii() or "%" in text:
            raise ValueError("Android ADB text supports printable ASCII except percent.")
        encoded = shlex.quote(text.replace(" ", "%s"))
        adb(device_id, "shell", "input", "text", encoded)
    return "Text sent."


@mcp.tool(structured_output=False)
def mobile_screenshot(platform: Platform, device_id: str) -> tuple[dict, Image]:
    """Capture a screenshot as an MCP image, with its source pixel dimensions."""
    require_booted(platform, device_id)
    data = capture(platform, device_id)
    width, height = png_size(data)
    return {"device_id": device_id, "width": width, "height": height}, Image(data=data, format="png")


if __name__ == "__main__":
    mcp.run(transport="stdio")
