#!/usr/bin/env python3
"""Build Gargey Codes.

1. app/content.py   -> app/content.json  (curriculum, validated)
2. app/index.html + fonts + content + fehtml.js -> dist/index.html (one self-contained file)
3. copies it to android/assets/index.html for the APK

Then run `python3 android/build_apk.py dist/GargeyCodes.apk`.
"""
import base64, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(ROOT, 'app')


def face(family, weight, name):
    data = base64.b64encode(open(os.path.join(APP, 'fonts', name), 'rb').read()).decode()
    return "@font-face{font-family:%s;font-weight:%d;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}" % (family, weight, data)


subprocess.run([sys.executable, os.path.join(APP, 'content.py')], check=True)
css = '\n'.join([face('Bungee', 400, 'bungee-latin-400-normal.woff2'),
                 face('Fredoka', 500, 'fredoka-latin-500-normal.woff2'),
                 face('Fredoka', 700, 'fredoka-latin-700-normal.woff2')])
data = json.load(open(os.path.join(APP, 'content.json')))
page = open(os.path.join(APP, 'index.html')).read()
# DATA goes in LAST, so marker-like text inside the content (e.g. the /*NAME*/ build lesson) is never replaced
page = (page.replace('/*FONTS*/', css)
            .replace('/*FEHTML*/', open(os.path.join(APP, 'fehtml.js')).read())
            .replace('/*PUZZLES*/', open(os.path.join(APP, 'puzzles.js')).read())
            .replace('/*DATA*/', 'const DATA=' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + ';'))
for out in (os.path.join(ROOT, 'dist', 'index.html'), os.path.join(ROOT, 'android', 'assets', 'index.html')):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(page)
print('built dist/index.html', len(page), 'bytes')
