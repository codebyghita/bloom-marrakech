"""Regenerate the self-hosted Material Symbols subset.

The site uses only a handful of icons, so we download a tiny subset font
instead of the multi-megabyte variable font. When you add a new icon to a
template, add its ligature name to ICONS below and run:

    venv\\Scripts\\python.exe scripts\\fetch_icons.py

The file is written to assets/fonts/material-symbols.woff2 and is picked up
by the @font-face rule in tailwind/source.css (no Google request at runtime).
"""

import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ICONS = [
    "add", "arrow_forward", "bed", "calendar_today", "call", "chat", "close",
    "content_cut", "domain", "door_front", "eco", "local_florist",
    "local_shipping", "location_on", "manage_search", "menu", "north_east",
    "palette", "photo_camera", "remove", "schedule", "spa", "translate",
    "verified", "water_drop", "wb_sunny",
]

URL = (
    "https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:"
    "opsz,wght,FILL,GRAD@24,400,0,0&icon_names=" + ",".join(sorted(ICONS)) + "&display=block"
)

request = urllib.request.Request(
    URL,
    headers={
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
        )
    },
)

css = urllib.request.urlopen(request, timeout=45).read().decode("utf-8")
fonts = re.findall(r"url\((https://[^)]+)\)", css)
if not fonts:
    raise SystemExit("No font URL returned by Google Fonts.")

data = urllib.request.urlopen(fonts[0], timeout=45).read()
out = ROOT / "assets" / "fonts" / "material-symbols.woff2"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(data)

print(f"{out} written ({len(data):,} bytes, {len(ICONS)} icons)")
