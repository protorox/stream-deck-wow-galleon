# WoW Page (Galleon 100 SD)

This folder now includes a one-command installer that creates a ready **12-key WoW menu profile** for your built-in Stream Deck keys on the Galleon 100 SD.

## What it installs
A profile named `WoW - Menu (Galleon)` with these keys:

- `Character` -> `Ctrl+Alt+1`
- `Spellbook` -> `Ctrl+Alt+2`
- `Talents` -> `Ctrl+Alt+3`
- `Map` -> `Ctrl+Alt+4`
- `Bags` -> `Ctrl+Alt+5`
- `Journal` -> `Ctrl+Alt+6`
- `Collections` -> `Ctrl+Alt+7`
- `Achievements` -> `Ctrl+Alt+8`
- `Social` -> `Ctrl+Alt+9`
- `Guild` -> `Ctrl+Alt+0`
- `Group` -> `Ctrl+Alt+-`
- `Menu` -> `Esc`

## Fast install (macOS)

1. Quit the Stream Deck app.
2. Run:

```bash
python3 /Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/scripts/install_wow_profile.py
```

3. Open Stream Deck again.
4. In WoW, bind the matching actions to the same keys above.
5. Optional: set Smart Profile so `WoW - Menu (Galleon)` auto-loads when WoW is focused.

## Notes
- Installer auto-detects your Stream Deck device model from local profile data.
- If an older `WoW - Menu (Galleon)` profile exists, installer backs it up before replacing.
- Icons are included in `/Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/icons` for optional manual styling.
