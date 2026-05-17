"""
Packages poop_emoji_BP and poop_emoji_RP into poop_emoji.mcaddon.
Run from the repo root: python3 build_mcaddon.py
"""

import zipfile, os, pathlib

ADDON_NAME = "poop_emoji.mcaddon"
PACKS = ["poop_emoji_BP", "poop_emoji_RP"]

with zipfile.ZipFile(ADDON_NAME, "w", zipfile.ZIP_DEFLATED) as zf:
    for pack in PACKS:
        for path in pathlib.Path(pack).rglob("*"):
            if path.is_file():
                zf.write(path, path)

print(f"Created {ADDON_NAME}  ({os.path.getsize(ADDON_NAME):,} bytes)")
