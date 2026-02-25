#!/usr/bin/env python3
import argparse
import json
import os
import shutil
import tempfile
import uuid
import zipfile
from pathlib import Path

PROFILE_NAME = "WoW - Menu (Galleon)"

LAYOUT = [
    (0, 0, "Character", 49, True, True, False, False, "character.svg"),
    (1, 0, "Spellbook", 50, True, True, False, False, "spellbook.svg"),
    (2, 0, "Talents", 51, True, True, False, False, "talents.svg"),
    (0, 1, "Map", 52, True, True, False, False, "map.svg"),
    (1, 1, "Bags", 53, True, True, False, False, "bags.svg"),
    (2, 1, "Journal", 54, True, True, False, False, "journal.svg"),
    (0, 2, "Collections", 55, True, True, False, False, "collections.svg"),
    (1, 2, "Achievements", 56, True, True, False, False, "achievements.svg"),
    (2, 2, "Social", 57, True, True, False, False, "social.svg"),
    (0, 3, "Guild", 48, True, True, False, False, "guild.svg"),
    (1, 3, "Group", 189, True, True, False, False, "group_finder.svg"),
    (2, 3, "Menu", 27, False, False, False, False, "game_menu.svg"),
]


def hotkey_action(title: str, key_code: int, ctrl: bool, alt: bool, shift: bool, cmd_or_win: bool, image: str):
    mods = (1 if shift else 0) | (2 if ctrl else 0) | (4 if alt else 0) | (8 if cmd_or_win else 0)
    return {
        "ActionID": str(uuid.uuid4()).upper(),
        "Name": "Hotkey",
        "UUID": "com.elgato.streamdeck.system.hotkey",
        "LinkedTitle": False,
        "Settings": {
            "Coalesce": True,
            "Hotkeys": [
                {
                    "KeyCmd": cmd_or_win,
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
                "Image": f"Images/{image}",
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
        except Exception:
            continue
        model = data.get("Device", {}).get("Model")
        if model:
            return model
    raise RuntimeError(
        f"Could not detect device model from {profiles_root}. Pass --device-model explicitly."
    )


def build_profile_tree(out_root: Path, device_model: str, icons_dir: Path) -> Path:
    profile_uuid = str(uuid.uuid4()).upper()
    page_uuid = str(uuid.uuid4()).upper()

    profile_dir = out_root / f"{profile_uuid}.sdProfile"
    page_dir = profile_dir / "Profiles" / page_uuid
    images_dir = page_dir / "Images"
    images_dir.mkdir(parents=True, exist_ok=False)

    actions = {}
    for x, y, title, keycode, ctrl, alt, shift, cmd_or_win, icon_name in LAYOUT:
        actions[f"{x},{y}"] = hotkey_action(title, keycode, ctrl, alt, shift, cmd_or_win, icon_name)
        src = icons_dir / icon_name
        if not src.exists():
            raise FileNotFoundError(f"Missing icon: {src}")
        shutil.copy2(src, images_dir / icon_name)

    root_manifest = {
        "Device": {"Model": device_model, "UUID": ""},
        "Name": PROFILE_NAME,
        "Pages": {"Current": page_uuid, "Pages": [page_uuid]},
        "Version": "2.0",
    }
    page_manifest = {"Controllers": [{"Type": "Keypad", "Actions": actions}]}

    (profile_dir / "manifest.json").write_text(json.dumps(root_manifest, indent=2), encoding="utf-8")
    (page_dir / "manifest.json").write_text(json.dumps(page_manifest, indent=2), encoding="utf-8")
    return profile_dir


def zip_profile(profile_dir: Path, output_file: Path):
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output_file, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in profile_dir.rglob("*"):
            if p.is_file():
                arcname = p.relative_to(profile_dir.parent)
                zf.write(p, arcname)


def main():
    default_profiles_root = Path.home() / "Library/Application Support/com.elgato.StreamDeck/ProfilesV2"
    if os.name == "nt":
        default_profiles_root = Path(os.environ.get("APPDATA", "")) / "Elgato" / "StreamDeck" / "ProfilesV2"

    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent

    parser = argparse.ArgumentParser(description="Build WoW .streamDeckProfile package with icons")
    parser.add_argument("--profiles-root", type=Path, default=default_profiles_root)
    parser.add_argument("--device-model", type=str, default="", help="Optional explicit Stream Deck model")
    parser.add_argument(
        "--output",
        type=Path,
        default=project_root / "dist" / "WoW-Menu-Galleon.streamDeckProfile",
        help="Output .streamDeckProfile path",
    )
    args = parser.parse_args()

    device_model = args.device_model
    if not device_model:
        if not args.profiles_root.exists():
            raise SystemExit(
                f"Profiles root not found: {args.profiles_root}\nOpen Stream Deck once or pass --device-model manually."
            )
        device_model = find_device_model(args.profiles_root)

    icons_dir = project_root / "icons"
    with tempfile.TemporaryDirectory(prefix="wow_profile_build_") as td:
        tmp_root = Path(td)
        profile_dir = build_profile_tree(tmp_root, device_model, icons_dir)
        output_file = args.output.expanduser().resolve()
        zip_profile(profile_dir, output_file)

    print(f"Built package: {output_file}")
    print(f"Device model: {device_model}")
    print("Import this file in Stream Deck: Profiles -> down arrow -> Import")


if __name__ == "__main__":
    main()
