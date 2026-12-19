"""Picks the platform (PLATFORM=android|ios) and Appium server URL; loads its capabilities."""

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def platform() -> str:
    return os.getenv("PLATFORM", "android").lower()


def appium_url() -> str:
    return os.getenv("APPIUM_URL", "http://127.0.0.1:4723")


def capabilities() -> dict:
    with open(ROOT / "config" / f"{platform()}.json", encoding="utf-8") as f:
        caps = json.load(f)
    app = caps.get("appium:app")
    if app and not Path(app).is_absolute():
        caps["appium:app"] = str(ROOT / app)
    return caps
