#!/usr/bin/env bash
# Gargey Codes launcher: opens the app in its own window (Chromium-based browsers) or your default browser.
#   ./run.sh            window
#   ./run.sh --full     fullscreen (PS3 style); exit fullscreen with F11
#   ./run.sh --browser  normal browser tab
DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
URL="file://$DIR/index.html"
PROFILE="${XDG_DATA_HOME:-$HOME/.local/share}/gargey-codes/profile"   # keeps your progress in one place
mkdir -p "$PROFILE"
FLAGS=(--app="$URL" --user-data-dir="$PROFILE" --window-size=1366,800 --no-first-run --no-default-browser-check)
[ "$1" = "--full" ] && FLAGS+=(--start-fullscreen)
if [ "$1" != "--browser" ]; then
  for b in chromium google-chrome-stable google-chrome brave brave-browser microsoft-edge-stable vivaldi-stable; do
    if command -v "$b" >/dev/null 2>&1; then exec "$b" "${FLAGS[@]}" >/dev/null 2>&1; fi
  done
  echo "No Chromium-based browser found, opening your default browser instead."
fi
if command -v xdg-open >/dev/null 2>&1; then exec xdg-open "$URL"; fi
if command -v firefox >/dev/null 2>&1; then exec firefox "$URL"; fi
echo "Open this in any browser: $URL"
