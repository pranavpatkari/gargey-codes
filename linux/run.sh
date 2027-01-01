#!/usr/bin/env bash
# Gargey Codes launcher: opens the app in its own window (Chromium-based browsers) or your default browser.
#   ./run.sh             window
#   ./run.sh --full      fullscreen (PS3 style); exit fullscreen with F11
#   ./run.sh --browser   normal browser tab
#   ./run.sh --no-judge  do not start the laptop judge
# If g++ and python3 are installed, it also starts the laptop judge (judge.py) so the NQT Part B arena and the
# mock coding section can compile and test your C++ with your own g++. The judge only listens on 127.0.0.1 and
# only answers this app (it is given a random token through the page address).
DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
HASH=""
JUDGE_PID=""
if [ "$1" != "--no-judge" ] && command -v g++ >/dev/null 2>&1 && command -v python3 >/dev/null 2>&1 && [ -f "$DIR/judge.py" ]; then
  TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(16))')
  PORT=$(python3 -c 'import socket; s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1]); s.close()')
  python3 "$DIR/judge.py" --port "$PORT" --token "$TOKEN" >/dev/null 2>&1 &
  JUDGE_PID=$!
  HASH="#judge=$PORT:$TOKEN"
fi
URL="file://$DIR/index.html$HASH"
PROFILE="${XDG_DATA_HOME:-$HOME/.local/share}/gargey-codes/profile"   # keeps your progress in one place
mkdir -p "$PROFILE"
FLAGS=(--app="$URL" --user-data-dir="$PROFILE" --window-size=1366,800 --no-first-run --no-default-browser-check)
[ "$1" = "--full" ] && FLAGS+=(--start-fullscreen)
if [ "$1" != "--browser" ]; then
  for b in chromium google-chrome-stable google-chrome brave brave-browser microsoft-edge-stable vivaldi-stable; do
    if command -v "$b" >/dev/null 2>&1; then
      "$b" "${FLAGS[@]}" >/dev/null 2>&1
      [ -n "$JUDGE_PID" ] && kill "$JUDGE_PID" 2>/dev/null   # the window closed: stop the judge
      exit 0
    fi
  done
  echo "No Chromium-based browser found, opening your default browser instead."
fi
# Other browsers return at once, so the judge keeps running and stops by itself after 4 idle hours.
if command -v xdg-open >/dev/null 2>&1; then exec xdg-open "$URL"; fi
if command -v firefox >/dev/null 2>&1; then exec firefox "$URL"; fi
echo "Open this in any browser: $URL"
