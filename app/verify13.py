"""Checks the C++ and Java language switch (langkit registries filled by content18+). Every program is compiled and
run (g++ -std=c++17 -O2 -Wall, java Main.java). Each language step is merged over its Python step: 'out' answers must
match the real output, code rules must accept the model answer and alternatives and reject the wrong ones, and the code
must compile and run with the model answer. Every Python program and code step must have both versions. Writes
lang_out.json. Usage: python3 verify13.py [id-prefix]"""
import json, os, re, subprocess, sys, tempfile, hashlib
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9, langkit
import content16, content17
for m in ('content18', 'content19', 'content20', 'content21', 'content22'):
    try: __import__(m)
    except ModuleNotFoundError as e:
        if e.name != m: raise
LANGS = ('cpp', 'java')
CACHE = os.path.join(HERE, '.langcache'); os.makedirs(CACHE, exist_ok=True)

def run(src, lang):
    key = hashlib.sha1((lang + src).encode()).hexdigest()
    cf = os.path.join(CACHE, key + '.json')
    if os.path.exists(cf): return tuple(json.load(open(cf)))
    d = tempfile.mkdtemp()
    if lang == 'cpp':
        open(os.path.join(d, 'm.cpp'), 'w').write(src)
        c = subprocess.run(['g++', '-std=c++17', '-O2', '-Wall', '-o', os.path.join(d, 'm'), os.path.join(d, 'm.cpp')], capture_output=True, text=True)
        if c.returncode: r = (1, '', c.stderr[-1500:])
        else:
            x = subprocess.run([os.path.join(d, 'm')], capture_output=True, text=True, timeout=60)
            r = (x.returncode, x.stdout.rstrip('\n'), (c.stderr + x.stderr)[-800:])
    else:
        open(os.path.join(d, 'Main.java'), 'w').write(src)
        x = subprocess.run(['java', '-Xss64m', '-Dstdout.encoding=UTF-8', 'Main.java'], cwd=d, capture_output=True, text=True, timeout=120)
        r = (x.returncode, x.stdout.rstrip('\n'), x.stderr[-1500:])
    if r[0] == 0: json.dump(r, open(cf, 'w'))
    return r

def fill(code, sol):
    out = []
    for line in code.split('\n'):
        if line.strip() == '@@':
            ind = line[:len(line) - len(line.lstrip())]
            out += [ind + l for l in sol.split('\n')]
        else: out.append(line)
    return '\n'.join(out)

BASE, PYPROG = {}, {}
for ch in content16.CHAPTERS:
    PYPROG[ch['id']] = 'story'
    for s in ch['steps']: BASE[s['id']] = s
for tr in content17.TRIALS:
    for c in tr['cards']:
        PYPROG[c['id']] = 'card'
        for s in c['steps']: BASE[s['id']] = s
try:
    import levels, content21
    try: import content22
    except ModuleNotFoundError: pass
    for item in levels.ITEMS():
        for s in item['steps']: BASE[s['id']] = s
        if item.get('program'): PYPROG[item['id']] = 'level'
except ModuleNotFoundError: pass

prefix = sys.argv[1] if len(sys.argv) > 1 else ''
fails = []
def fail(*a): fails.append(' '.join(map(str, a)))

# completeness
for pid in PYPROG:
    if not pid.startswith(prefix): continue
    for lg in LANGS:
        if PYPROG[pid] == 'story':
            if (pid, lg) not in langkit.CHOICE: fail('missing choices', pid, lg)
        if (pid, lg) not in langkit.PROG: fail('missing program', pid, lg)
for sid, s in BASE.items():
    if not sid.startswith(prefix): continue
    for lg in LANGS:
        if s['type'] in ('code', 'out') and (sid, lg) not in langkit.STEP: fail('missing step', sid, lg)

jobs = []
for (pid, lg), src in langkit.PROG.items():
    if not pid.startswith(prefix): continue
    if (pid, lg) in langkit.CHOICE:
        for i, cc in enumerate(langkit.CHOICE[(pid, lg)]): jobs.append(('prog', pid, lg, i, langkit.subc(src, cc)))
    else: jobs.append(('prog', pid, lg, None, src))
for (sid, lg), ov in langkit.STEP.items():
    if not sid.startswith(prefix): continue
    if sid not in BASE: fail('step override without base', sid); continue
    s = dict(BASE[sid]); s.update(ov)
    if s['type'] == 'out': jobs.append(('out', sid, lg, s, s['code']))
    elif s['type'] == 'code':
        if sum(l.strip() == '@@' for l in s['code'].split('\n')) != 1: fail(sid, lg, '@@ count'); continue
        c9 = content9.compact
        for ans in [s['sol']] + list(s.get('alts', [])):
            for k in s['checks']:
                if not re.search(k['re'], c9(ans), re.I): fail(sid, lg, 'rule rejects good answer:', k['msg'], '|', c9(ans))
        for w in s.get('wrong', []):
            if all(re.search(k['re'], c9(w), re.I) for k in s['checks']): fail(sid, lg, 'wrong accepted:', w)
        jobs.append(('code', sid, lg, s, fill(s['code'], s['sol'])))
    elif s['type'] in ('mcq', 'msq'):
        a = s['a'] if s['type'] == 'msq' else [s['a']]
        if max(a) >= len(s['opts']): fail(sid, lg, 'answer index')

res = {}
def work(j):
    kind, iid, lg, extra, src = j
    return j, run(src, lg)
with ThreadPoolExecutor(3) as ex:
    for (kind, iid, lg, extra, src), (rc, outp, err) in ex.map(work, jobs):
        if rc: fail(kind, iid, lg, 'FAILED:', err[-600:]); continue
        if 'warning' in err: fail(kind, iid, lg, 'compiler warning:', err[-400:])
        if kind == 'prog':
            r = res.setdefault(iid, {}).setdefault(lg, {})
            if extra is None:
                r['out'] = outp
                m = re.search(r'qi spent: (\d+)$', outp.split('\n')[-1])
                if PYPROG.get(iid) == 'card':
                    if not m: fail(iid, lg, 'no qi line')
                    else: r['qi'] = int(m.group(1))
            else: r.setdefault('choices', {})[extra] = outp
        elif kind == 'out':
            if outp != extra['opts'][extra['a']]: fail(iid, lg, 'real output', repr(outp), '!= marked', repr(extra['opts'][extra['a']]))
            if sum(o == outp for o in extra['opts']) != 1: fail(iid, lg, 'output matches several options')
        else:
            res.setdefault(iid, {})[lg] = outp
for k, v in res.items():
    if 'choices' in v.get('cpp', {}) or 'choices' in v.get('java', {}):
        for lg in v: v[lg]['choices'] = [v[lg]['choices'][i] for i in sorted(v[lg]['choices'])]
path = os.path.join(HERE, 'lang_out.json')
old = json.load(open(path)) if os.path.exists(path) else {}
if prefix:
    old = {k: v for k, v in old.items() if not k.startswith(prefix)}
old.update(res)
json.dump(old if prefix else res, open(path, 'w'), ensure_ascii=False, indent=1)
for f in fails: print('FAIL', f)
print(len(jobs), 'runs ·', len(fails), 'fails')
sys.exit(1 if fails else 0)
