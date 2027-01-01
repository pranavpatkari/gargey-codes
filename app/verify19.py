# FastAPI course verifier: runs the real project's pytest suite, extracts each chapter's code excerpts,
# checks every ✍️ model answer passes its own rules, fails for a blank attempt, and appears in the real
# (tested) file. Writes fapi_out.json, which content.py requires.
import json, os, re, subprocess, sys
import content33
from content9 import compact

D = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(D, '..', 'fastapi-registration')
fails = []

t = subprocess.run([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider'], cwd=PROJ, capture_output=True, text=True)
m = re.search(r'(\d+) passed', t.stdout)
if t.returncode or not m:
    fails.append(('pytest', t.stdout[-800:]))
for root, dirs, files in os.walk(PROJ):          # keep the shipped project clean
    for d in list(dirs):
        if d == '__pycache__':
            subprocess.run(['rm', '-rf', os.path.join(root, d)])
if os.path.exists(os.path.join(PROJ, 'app.db')):
    os.remove(os.path.join(PROJ, 'app.db'))


def read(path):
    return open(os.path.join(PROJ, path)).read()


def no_comments(src):
    out = []
    for line in src.split('\n'):
        if line.strip().startswith('#'):
            continue
        out.append(re.sub(r'\s+#\s.*$', '', line))
    return '\n'.join(out)


excerpts = {}
for ch in content33.COURSE:
    for f in ch['files']:
        lines = read(f['path']).rstrip('\n').split('\n')
        a = 0 if f['start'] is None else next((i for i, l in enumerate(lines) if f['start'] in l), None)
        b = len(lines) if f['end'] is None else next((i for i, l in enumerate(lines) if f['end'] in l), None)
        if a is None or b is None or b <= a:
            fails.append((ch['id'], 'excerpt not found', f)); continue
        # start an excerpt at a decorator if the line before is one
        while a > 0 and lines[a - 1].lstrip().startswith('@'):
            a -= 1
        excerpts[f"{ch['id']}:{f['path']}"] = '\n'.join(lines[a:b]).strip('\n')
    for s in ch['steps']:
        if s['type'] == 'mcq':
            assert 0 <= s['a'] < len(s['opts']) and len(set(s['opts'])) == len(s['opts']), s['id']
        if s['type'] == 'msq':
            assert s['a'] and len(s['a']) < len(s['opts']), s['id']
        if s['type'] != 'code':
            continue
        cs = compact(s['sol'])
        bad = [c['msg'] for c in s['checks'] if not re.search(c['re'], cs, re.I)]
        if bad:
            fails.append((s['id'], 'model answer fails its own rule', bad))
        if all(re.search(c['re'], compact('pass'), re.I) for c in s['checks']):
            fails.append((s['id'], 'a blank answer passes'))
        if cs not in compact(no_comments(read(s['file']))):
            fails.append((s['id'], 'model answer is not in the real file', s['file']))
        if '@@' not in s['code']:
            fails.append((s['id'], 'no @@ in the code'))

json.dump({'tests': int(m.group(1)) if m else 0, 'excerpts': excerpts}, open(os.path.join(D, 'fapi_out.json'), 'w'), ensure_ascii=False, indent=0)
n = sum(len(c['steps']) for c in content33.COURSE)
print(len(content33.COURSE), 'chapters,', n, 'steps,', sum(s['type'] == 'code' for c in content33.COURSE for s in c['steps']), 'DIY,',
      m.group(1) if m else 0, 'project tests passed,', len(fails), 'fails')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
