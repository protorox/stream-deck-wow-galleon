# WoW Page (Galleon 100 SD)

This folder includes both:
- direct installers (fastest), and
- a `.streamDeckProfile` package builder (official export/import style).

## Quick install

### Windows
1. Quit Stream Deck.
2. Run:
```powershell
python .\wow-page\scripts\install_wow_profile_windows.py
```
3. Open Stream Deck.

### macOS
1. Quit Stream Deck.
2. Run:
```bash
python3 /Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/scripts/install_wow_profile.py
```
3. Open Stream Deck.

## Build importable profile package

```bash
python3 /Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/scripts/create_wow_streamdeck_profile.py
```

Generated file:
- `/Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/dist/WoW-Menu-Galleon.streamDeckProfile`

Then in Stream Deck: `Profiles` -> `Import`.

## What gets installed
Profile name: `WoW - Menu (Galleon)`

- Character -> `Ctrl+Alt+1`
- Spellbook -> `Ctrl+Alt+2`
- Talents -> `Ctrl+Alt+3`
- Map -> `Ctrl+Alt+4`
- Bags -> `Ctrl+Alt+5`
- Journal -> `Ctrl+Alt+6`
- Collections -> `Ctrl+Alt+7`
- Achievements -> `Ctrl+Alt+8`
- Social -> `Ctrl+Alt+9`
- Guild -> `Ctrl+Alt+0`
- Group -> `Ctrl+Alt+-`
- Menu -> `Esc`

Icons are bundled into the generated/installed profile.

## WoW keybinds
Set WoW bindings to match:
- `/Users/gzeromacbook/Desktop/ATS/github/stream-deck/wow-page/wow-keybinds.md`
