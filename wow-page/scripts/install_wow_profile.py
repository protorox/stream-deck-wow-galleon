#!/usr/bin/env python3
import argparse
import json
import os
import shutil
import uuid
from datetime import datetime
from pathlib import Path

PROFILE_NAME = "WoW - Menu (Galleon)"
DEFAULT_ROOT = Path.home() / "Library/Application Support/com.elgato.StreamDeck/ProfilesV2"


def hotkey_action(title: str, key_code: int, ctrl: bool = True, alt: bool = True, shift: bool = False, cmd: bool = False):
    mods = (1 if shift else 0) | (2 if ctrl else 0) | (4 if alt else 0) | (8 if cmd else 0)
    return {
        "ActionID": str(uuid.uuid4()).upper(),
        "Name": "Hotkey",
        "UUID": "com.elgato.streamdeck.system.hotkey",
        "LinkedTitle": False,
        "Settings": {
            "Coalesce": True,
            "Hotkeys": [
                {
                    "KeyCmd": cmd,
                    "KeyCtrl": ctrl,
                    "KeyOption": alt,
                    "KeyShift": shift,
                    "KeyModifiers": mods,
                    "NativeCode": key_code,
                    "QTKeyCode": key_code,
                    "VKeyCode": key_code,
                }
            ],
        },
        "State": 0,
        "States": [
            {
                "Title": title,
                "ShowTitle": True,
                "TitleAlignment": "middle",
                "TitleColor": "#FFFFFF",
                "FontSize": 12,
                "FontStyle": "Bold",
            }
        ],
    }


def find_device_model(profiles_root: Path) -> str:
    manifests = sorted(profiles_root.glob("*.sdProfile/manifest.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    for manifest in manifests:
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
            model = data.get("Device", {}).get("Model")
            if model:
                return model
        except Exception:
            continue
    raise RuntimeError(
        f"Could not detect Stream Deck device model in {profiles_root}. Open Stream Deck once so it creates ProfilesV2 data."
    )


def build_profile(model: str):
    profile_uuid = str(uuid.uuid4()).upper()
    page_uuid = str(uuid.uuid4()).upper()

    root_manifest = {
        "Device": {"Model": model, "UUID": ""},
        "Name": PROFILE_NAME,
        "Pages": {"Current": page_uuid, "Pages": [page_uuid]},
        "Version": "2.0",
    }

    actions = {
        "0,0": hotkey_action("Character", 49),   # Ctrl+Alt+1
        "1,0": hotkey_action("Spellbook", 50),   # Ctrl+Alt+2
        "2,0": hotkey_action("Talents", 51),     # Ctrl+Alt+3
        "0,1": hotkey_action("Map", 52),         # Ctrl+Alt+4
        "1,1": hotkey_action("Bags", 53),        # Ctrl+Alt+5
        "2,1": hotkey_action("Journal", 54),     # Ctrl+Alt+6
        "0,2": hotkey_action("Collections", 55), # Ctrl+Alt+7
        "1,2": hotkey_action("Achievements", 56),# Ctrl+Alt+8
        "2,2": hotkey_action("Social", 57),      # Ctrl+Alt+9
        "0,3": hotkey_action("Guild", 48),       # Ctrl+Alt+0
        "1,3": hotkey_action("Group", 189),      # Ctrl+Alt+-
        "2,3": hotkey_action("Menu", 27, ctrl=False, alt=False, shift=False, cmd=False),  # Esc
    }

    page_manifest = {"Controllers": [{"Type": "Keypad", "Actions": actions}]}
    return profile_uuid, page_uuid, root_manifest, page_manifest


def write_profile(profiles_root: Path, profile_uuid: str, page_uuid: str, root_manifest: dict, page_manifest: dict):
    profile_dir = profiles_root / f"{profile_uuid}.sdProfile"
    page_dir = profile_dir / "Profiles" / page_uuid

    page_dir.mkdir(parents=True, exist_ok=False)
    (profile_dir / "manifest.json").write_text(json.dumps(root_manifest, indent=2), encoding="utf-8")
    (page_dir / "manifest.json").write_text(json.dumps(page_manifest, indent=2), encoding="utf-8")

    return profile_dir


def backup_existing(profiles_root: Path):
    existing = sorted(profiles_root.glob("*.sdProfile/manifest.json"))
    matching_dirs = []
    for mf in existing:
        try:
            data = json.loads(mf.read_text(encoding="utf-8"))
        except Exception:
            continue
        if data.get("Name") == PROFILE_NAME:
            matching_dirs.append(mf.parent)

    if not matching_dirs:
        return []

    backup_root = profiles_root / f"_backup_wow_menu_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    backup_root.mkdir(parents=True, exist_ok=True)
    backed_up = []
    for d in matching_dirs:
        target = backup_root / d.name
        shutil.move(str(d), str(target))
        backed_up.append(target)
    return backed_up


def main():
    parser = argparse.ArgumentParser(description="Install WoW menu profile into Stream Deck ProfilesV2")
    parser.add_argument("--profiles-root", type=Path, default=DEFAULT_ROOT, help="Path to Stream Deck ProfilesV2")
    args = parser.parse_args()

    profiles_root = args.profiles_root.expanduser().resolve()

    if not profiles_root.exists():
        raise SystemExit(
            f"Profiles root not found: {profiles_root}\nInstall/open Stream Deck first, then run again."
        )

    model = find_device_model(profiles_root)
    backed_up = backup_existing(profiles_root)
    profile_uuid, page_uuid, root_manifest, page_manifest = build_profile(model)
    profile_dir = write_profile(profiles_root, profile_uuid, page_uuid, root_manifest, page_manifest)

    print(f"Installed profile: {PROFILE_NAME}")
    print(f"Device model: {model}")
    print(f"Profile dir: {profile_dir}")
    if backed_up:
        print("Backed up previous WoW profile(s):")
        for p in backed_up:
            print(f"- {p}")
    print("Next: open Stream Deck, assign this profile to WoW via Smart Profile.")


if __name__ == "__main__":
    main()
