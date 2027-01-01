"""Checks 🌱 Foundations (content25.py) in Python, C++ and Java: every lesson example runs (its output is shown in the
app), every 'out' step's marked option equals the real output, every code step's rules accept the model answer and
reject the wrong ones, and the model answer runs. Steps with 'stdin' are fed that input. Every out/code step must have
C++ and Java versions. Writes found_out.json."""
import json, os, re, subprocess, sys, tempfile, hashlib
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9, langkit, content25, content26
CACHE = os.path.join(HERE, '.langcache'); os.makedirs(CACHE, exist_ok=True)

def run(src, lang, stdin=''):
    key = hashlib.sha1((lang + '\0' + stdin + '\0' + src).encode()).hexdigest()
    cf = os.path.join(CACHE, 'f' + key + '.json')
    if os.path.exists(cf): return tuple(json.load(open(cf)))
    d = tempfile.mkdtemp()
    if lang == 'py':
        x = subprocess.run([sys.executable, '-I', '-c', src], input=stdin, capture_output=True, text=True, timeout=60, env={'PYTHONIOENCODING': 'utf-8'})
        r = (x.returncode, x.stdout.rstrip('\n'), x.stderr[-800:])
    elif lang == 'cpp':
        open(os.path.join(d, 'm.cpp'), 'w').write(src)
        c = subprocess.run(['g++', '-std=c++17', '-O2', '-Wall', '-o', os.path.join(d, 'm'), os.path.join(d, 'm.cpp')], capture_output=True, text=True)
        if c.returncode: r = (1, '', c.stderr[-1200:])
        else:
            x = subprocess.run([os.path.join(d, 'm')], input=stdin, capture_output=True, text=True, timeout=60)
            r = (x.returncode, x.stdout.rstrip('\n'), (c.stderr + x.stderr)[-800:])
    else:
        open(os.path.join(d, 'Main.java'), 'w').write(src)
        x = subprocess.run(['java', '-Dstdout.encoding=UTF-8', 'Main.java'], cwd=d, input=stdin, capture_output=True, text=True, timeout=120)
        r = (x.returncode, x.stdout.rstrip('\n'), x.stderr[-1200:])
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

fails = []
def fail(*a): fails.append(' '.join(map(str, a)))
jobs, ids = [], set()
for ch in content25.FOUND + content26.DROPS:
    if 'example' in ch:
        jobs.append(('ex', ch['id'], 'py', None, ch['example'], ''))
        for lg in ('cpp', 'java'): jobs.append(('ex', ch['id'], lg, None, langkit.PROG[(ch['id'] + '_ex', lg)], ''))
    for s in ch['steps']:
        if s['id'] in ids: fail('dup', s['id'])
        ids.add(s['id'])
        for lg in ('py', 'cpp', 'java'):
            m = dict(s)
            if lg != 'py':
                ov = langkit.STEP.get((s['id'], lg))
                if ov is None:
                    if s['type'] in ('out', 'code'): fail(s['id'], lg, 'missing version')
                    continue
                m.update(ov)
            if s['type'] == 'mcq' and not 0 <= m['a'] < len(m['opts']): fail(s['id'], lg, 'answer')
            if s['type'] == 'msq' and (not m['a'] or len(m['a']) == len(m['opts']) or max(m['a']) >= len(m['opts'])): fail(s['id'], lg, 'msq')
            if s['type'] == 'out': jobs.append(('out', s['id'], lg, m, m['code'], s.get('stdin', '')))
            if s['type'] == 'code':
                if sum(l.strip() == '@@' for l in m['code'].split('\n')) != 1: fail(s['id'], lg, '@@'); continue
                for ans in [m['sol']] + list(m.get('alts', [])):
                    for k in m['checks']:
                        if not re.search(k['re'], content9.compact(ans), re.I): fail(s['id'], lg, 'rule rejects good answer', k['msg'], '|', content9.compact(ans))
                for w in m.get('wrong', []):
                    if all(re.search(k['re'], content9.compact(w), re.I) for k in m['checks']): fail(s['id'], lg, 'wrong accepted', w)
                jobs.append(('code', s['id'], lg, m, fill(m['code'], m['sol']), s.get('stdin', '')))
res = {}
with ThreadPoolExecutor(3) as ex:
    for (kind, iid, lg, m, src, inp), (rc, out, err) in zip(jobs, ex.map(lambda j: run(j[4], j[2], j[5]), jobs)):
        if rc: fail(kind, iid, lg, 'FAILED', err[-700:]); continue
        if re.search(r'warning:(?![^\n]*Wunused-result)', err): fail(kind, iid, lg, 'warning', err[-300:])
        if kind == 'out':
            if out != m['opts'][m['a']]: fail(iid, lg, 'real output', repr(out), '!= marked', repr(m['opts'][m['a']]))
            if sum(o == out for o in m['opts']) != 1: fail(iid, lg, 'output matches several options')
        else: res.setdefault(iid, {})[lg] = out
json.dump(res, open(os.path.join(HERE, 'found_out.json'), 'w'), ensure_ascii=False, indent=1)
for f in fails: print('FAIL', f)
print(len(content25.FOUND), 'chapters,', len(content26.DROPS), 'drops,', len(ids), 'steps,', len(jobs), 'runs ·', len(fails), 'fails'); sys.exit(1 if fails else 0)
