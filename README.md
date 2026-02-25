# Stream Deck WoW Menu Profile (Galleon 100 SD)

This repo ships a WoW micro-menu page for Stream Deck devices, including the built-in Stream Deck on Corsair Galleon 100 SD.

## Best install paths

### 1. One-command installer (easiest)
This writes the profile directly into Stream Deck profiles.

Windows:
```powershell
python .\wow-page\scripts\install_wow_profile_windows.py
```

macOS:
```bash
python3 /Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/scripts/install_wow_profile.py
```

### 2. Export/import profile package (`.streamDeckProfile`)
Builds an importable profile file with bundled icons.

Windows/macOS:
```bash
python3 /Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/scripts/create_wow_streamdeck_profile.py
```

Output file:
- `/Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/dist/WoW-Menu-Galleon.streamDeckProfile`

Import in Stream Deck:
- `Profiles` -> down-arrow menu -> `Import`

## Included actions
- Character
- Spellbook
- Talents
- Map
- Bags
- Journal
- Collections
- Achievements
- Social
- Guild
- Group Finder
- Game Menu (Esc)

## WoW keybinds
Use:
- `/Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/wow-keybinds.md`
