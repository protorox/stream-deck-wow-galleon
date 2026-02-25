# Stream Deck WoW Menu Profile (Galleon 100 SD)

One-command installer for a WoW micro-menu page on Stream Deck-compatible devices, including the built-in Stream Deck on the Corsair Galleon 100 SD.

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

## Install on Windows (recommended for your home PC)

1. Install/open Stream Deck once, then quit it.
2. Open PowerShell in this folder.
3. Run:

```powershell
python .\wow-page\scripts\install_wow_profile_windows.py
```

4. Open Stream Deck and select profile `WoW - Menu (Galleon)`.
5. In WoW keybinds, set keys from `wow-page/wow-keybinds.md`.
6. Optional: Smart Profile -> auto switch when WoW is focused.

## Install on macOS

```bash
python3 /Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/scripts/install_wow_profile.py
```

## Folder map
- `wow-page/README.md`: detailed setup
- `wow-page/wow-keybinds.md`: exact WoW binds
- `wow-page/scripts/install_wow_profile_windows.py`: Windows installer
- `wow-page/scripts/install_wow_profile.py`: macOS installer
- `wow-page/icons/`: optional icon pack
