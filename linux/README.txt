Gargey Codes 1.67 for Linux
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
Laptop judge (NQT Part B arena, mock coding section):
If g++ and python3 are installed (Arch: sudo pacman -S gcc python), run.sh also starts judge.py so the app can
compile your C++ with your own g++ and run it on the hidden tests. It listens only on 127.0.0.1, answers only this
app (random token in the page address), limits time/memory/output, and stops when the window closes.
Start without it: ./run.sh --no-judge

Everything runs offline; nothing is sent anywhere.
