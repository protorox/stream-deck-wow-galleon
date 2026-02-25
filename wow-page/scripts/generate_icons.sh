#!/usr/bin/env bash
set -euo pipefail

OUT_DIR="$(cd "$(dirname "$0")/.." && pwd)/icons"
mkdir -p "$OUT_DIR"

# filename|title|subtitle|color1|color2
while IFS='|' read -r file title subtitle c1 c2; do
  cat > "$OUT_DIR/$file.svg" <<SVG
<svg xmlns="http://www.w3.org/2000/svg" width="144" height="144" viewBox="0 0 144 144">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="$c1"/>
      <stop offset="100%" stop-color="$c2"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="144" height="144" rx="20" fill="url(#bg)"/>
  <rect x="8" y="8" width="128" height="128" rx="16" fill="none" stroke="#E9D8A6" stroke-opacity="0.35" stroke-width="2"/>
  <text x="72" y="62" text-anchor="middle" font-family="Verdana, sans-serif" font-size="19" fill="#F4E6C4" font-weight="700">$title</text>
  <text x="72" y="98" text-anchor="middle" font-family="Verdana, sans-serif" font-size="22" fill="#FFFFFF" font-weight="700">$subtitle</text>
</svg>
SVG

done <<'DATA'
bags|Bags|B|#5B3A29|#B77A4A
map|Map|M|#1C3E5A|#4D89B4
journal|Journal|J|#3C2D4D|#7A5CA0
character|Character|C|#2F4F3A|#79A96C
spellbook|Spellbook|P|#4D2E2E|#B06A6A
talents|Talents|N|#2E4B4E|#6FB0B7
achievements|Achievements|Y|#5A4A1C|#C0A247
collections|Collections|Shift+P|#2E3F56|#6E90BE
adventure|Adventure|Shift+J|#4E3A2A|#B4875C
social|Social|O|#3F2E56|#8C6EBE
guild|Guild|J|#2E4B3F|#6CAF8A
group_finder|Group|I|#4A2E2E|#A86A6A
game_menu|Menu|Esc|#2D2D2D|#6A6A6A
DATA

echo "Generated SVG icons in $OUT_DIR"
