"""Checks the ⚙️ Systems Sect (content23.py). Card programs are compiled with g++ -std=c++17 -O2 -Wall -pthread and run
ONE AT A TIME (timings must not compete), 3 times each; the fastest run's output is kept. Every card in a trial must
print the same result line, except a cursed card, which must print a WRONG one (up to 6 tries). Steps: mcq/msq answers
valid, 'out' answers equal to the real output, code rules accept the model answer and reject the wrong ones, and the
model answer compiles and runs. Writes sys_out.json."""
import json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9, content23

def build(src):
    d = tempfile.mkdtemp(); open(os.path.join(d, 'm.cpp'), 'w').write(src)
    c = subprocess.run(['g++', '-std=c++17', '-O2', '-Wall', '-pthread', '-o', os.path.join(d, 'm'), os.path.join(d, 'm.cpp')], capture_output=True, text=True)
    return (None, c.stderr) if c.returncode else (os.path.join(d, 'm'), c.stderr)

def run(exe):
    x = subprocess.run([exe], capture_output=True, text=True, timeout=120)
    return x.returncode, x.stdout.rstrip('\n'), x.stderr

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
res, ids, jobs = {}, set(), []
for tr in content23.SYS:
    first = None
    for c in tr['cards']:
        exe, err = build(c['program'])
        if not exe: fail(c['id'], 'compile', err[-800:]); continue
        if 'warning' in err: fail(c['id'], 'warning', err[-400:])
        best = None
        for _ in range(3):
            rc, out, e = run(exe)
            if rc: fail(c['id'], 'run', e[-300:]); break
            ms = float(re.search(r'time: ([\d.]+) ms$', out).group(1))
            if best is None or ms < best[0]: best = (ms, out)
        if not best: continue
        line = best[1].split('\n')[0]
        if c.get('cursed'):
            tries = 0
            while first and line == first and tries < 6:
                rc, out, e = run(exe); line = out.split('\n')[0]; best = (float(re.search(r'time: ([\d.]+) ms$', out).group(1)), out); tries += 1
        res[c['id']] = {'out': best[1], 'ms': best[0]}
        print('  %-14s %-26s %8.1f ms | %s' % (c['id'], c['name'], best[0], line))
        if not c.get('cursed'):
            if first is None: first = line
            elif line != first: fail(c['id'], 'result differs', line, 'vs', first)
    for c in tr['cards']:
        if c.get('cursed') and res.get(c['id']) and res[c['id']]['out'].split('\n')[0] == first: fail(c['id'], 'cursed card gave the right answer')
    for item in tr['cards'] + tr['levels']:
        for s in item['steps']:
            if s['id'] in ids: fail('dup', s['id'])
            ids.add(s['id'])
            if s['type'] == 'mcq' and not 0 <= s['a'] < len(s['opts']): fail(s['id'], 'answer')
            if s['type'] == 'msq' and (not s['a'] or len(s['a']) == len(s['opts']) or max(s['a']) >= len(s['opts'])): fail(s['id'], 'msq')
            if s['type'] == 'out': jobs.append(('out', s, s['code']))
            if s['type'] == 'code':
                if sum(l.strip() == '@@' for l in s['code'].split('\n')) != 1: fail(s['id'], '@@')
                for ans in [s['sol']] + s['alts']:
                    for k in s['checks']:
                        if not re.search(k['re'], content9.compact(ans), re.I): fail(s['id'], 'rule rejects good answer', k['msg'], '|', content9.compact(ans))
                for w in s['wrong']:
                    if all(re.search(k['re'], content9.compact(w), re.I) for k in s['checks']): fail(s['id'], 'wrong accepted', w)
                jobs.append(('code', s, fill(s['code'], s['sol'])))
def work(j):
    exe, err = build(j[2])
    if not exe: return j, (1, '', err), err
    return j, run(exe), err
with ThreadPoolExecutor(3) as ex:
    for (kind, s, src), (rc, out, e), err in ex.map(work, jobs):
        if rc: fail(s['id'], kind, 'FAILED', e[-600:]); continue
        if 'warning' in err: fail(s['id'], 'warning', err[-300:])
        if kind == 'out':
            if out != s['opts'][s['a']]: fail(s['id'], 'real output', repr(out), '!= marked', repr(s['opts'][s['a']]))
            if sum(o == out for o in s['opts']) != 1: fail(s['id'], 'output matches several options')
        else: res[s['id']] = out
json.dump(res, open(os.path.join(HERE, 'sys_out.json'), 'w'), ensure_ascii=False, indent=1)
for f in fails: print('FAIL', f)
print(len(content23.SYS), 'trials,', sum(len(t['cards']) for t in content23.SYS), 'cards,', len(ids), 'steps ·', len(fails), 'fails')
sys.exit(1 if fails else 0)
