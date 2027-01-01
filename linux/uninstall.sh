#!/usr/bin/env bash
# Removes the installed app files and menu entry. Your progress (the browser profile) is kept unless you pass --all.
D="${XDG_DATA_HOME:-$HOME/.local/share}"
rm -rf "$D/gargey-codes/app"; rm -f "$HOME/.local/bin/gargey-codes" "$D/applications/gargey-codes.desktop" "$D/icons/hicolor/192x192/apps/gargey-codes.png"
[ "$1" = "--all" ] && rm -rf "$D/gargey-codes"
echo "Gargey Codes removed."
