Gargey Codes 1.61 for Linux
===========================
Run without installing:
    ./run.sh            (own window)
    ./run.sh --full     (fullscreen, PS3 style; F11 leaves fullscreen)
    ./run.sh --browser  (normal browser tab)

Install for your user (app menu entry + `gargey-codes` command, no sudo):
    ./install.sh
Remove:  ./uninstall.sh      (add --all to also delete your progress)

Works best in Chromium, Chrome, Brave, Edge or Vivaldi (Arch: sudo pacman -S chromium).
Without one it opens in your default browser (Firefox works too).
Progress is saved in the browser profile at ~/.local/share/gargey-codes/profile when run.sh
uses a Chromium-based browser. Opening index.html in a normal tab keeps a separate progress.
Everything runs offline; nothing is sent anywhere.
