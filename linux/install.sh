#!/usr/bin/env bash
# Installs Gargey Codes for your user only (no sudo): files, an app-menu entry and a `gargey-codes` command.
set -e
SRC="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
DEST="${XDG_DATA_HOME:-$HOME/.local/share}/gargey-codes/app"
mkdir -p "$DEST" "$HOME/.local/bin" "${XDG_DATA_HOME:-$HOME/.local/share}/applications" "${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/192x192/apps"
cp "$SRC/index.html" "$SRC/run.sh" "$SRC/judge.py" "$SRC/gargey-codes.png" "$DEST/"
chmod +x "$DEST/run.sh"
ln -sf "$DEST/run.sh" "$HOME/.local/bin/gargey-codes"
cp "$SRC/gargey-codes.png" "${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/192x192/apps/gargey-codes.png"
cat > "${XDG_DATA_HOME:-$HOME/.local/share}/applications/gargey-codes.desktop" <<DESK
[Desktop Entry]
Type=Application
Name=Gargey Codes
Comment=Learn coding, DSA, TCS NQT and GATE with games
Exec=$DEST/run.sh
Icon=gargey-codes
Terminal=false
Categories=Education;Development;
Actions=full;
[Desktop Action full]
Name=Fullscreen (PS3 style)
Exec=$DEST/run.sh --full
DESK
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "${XDG_DATA_HOME:-$HOME/.local/share}/applications" || true
echo "Installed. Start it from your app menu (Gargey Codes) or run: gargey-codes"
case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) echo "Tip: add ~/.local/bin to PATH to use the gargey-codes command.";; esac
