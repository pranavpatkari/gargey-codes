"""Checks the 🎮 Game code pack (content15.py): one explanation per code line, key lines unique, every program runs
(node -e for JavaScript, g++ -std=c++17 for C++), and every practice task's rules accept the model answer and
alternatives, reject the wrong answers, and the answer runs inside its code. Outputs go to blocks_out.json and
tasks_out.json."""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9, content15

fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)

def run(code, lang):
    d = tempfile.mkdtemp()
    if lang == 'js': return subprocess.run(['node', '-e', code], cwd=d, capture_output=True, text=True, timeout=60)
    p = os.path.join(d, 'm.cpp'); open(p, 'w').write(code)
    c = subprocess.run(['g++', '-std=c++17', '-Wall', '-Wextra', '-o', os.path.join(d, 'm'), p], capture_output=True, text=True)
    if c.returncode: return c
    if c.stderr.strip(): print('WARN', c.stderr.strip()[:300])
    return subprocess.run([os.path.join(d, 'm')], capture_output=True, text=True, timeout=60)

def fill(t):
    out = []
    for line in t['code'].split('\n'):
        if line.strip() == '@@':
            ind = line[:len(line) - len(line.lstrip())]
            out += [ind + l for l in t['sol'].split('\n')]
        elif '@@' in line: out.append(line.replace('@@', t['sol']))
        else: out.append(line)
    return '\n'.join(out)

bo = json.load(open(os.path.join(HERE, 'blocks_out.json'))); to = json.load(open(os.path.join(HERE, 'tasks_out.json')))
for b in content15.BLOCKS:
    lines = b['code'].split('\n'); ls = [l.strip() for l in lines]
    if len(content15.EXPL[b['id']]) != len(lines): fail(b['id'], 'explanations', len(content15.EXPL[b['id']]), 'lines', len(lines))
    if len(b['steps']) != 5: fail(b['id'], 'needs 5 key lines')
    for st in b['steps']:
        if ls.count(st['line'].strip()) != 1: fail(b['id'], 'key line not unique/found:', st['line'][:60])
    r = run(b['code'], b['lang'])
    if r.returncode: fail(b['id'], 'run', (r.stderr or r.stdout)[-400:]); continue
    bo[b['id']] = r.stdout.rstrip(); print('==', b['id'], '→', r.stdout.strip().replace('\n', ' | ')[:170])
for t in content15.TASKS:
    for ans in [t['sol']] + t['alts']:
        c = content9.compact(ans)
        for ch in t['checks']:
            if not re.search(ch['re'], c, re.I): fail(t['id'], 'rule rejects a good answer:', ch['msg'], '|', c[:110])
    for w in t['wrong']:
        if all(re.search(ch['re'], content9.compact(w), re.I) for ch in t['checks']): fail(t['id'], 'wrong answer accepted:', w[:70])
    r = run(fill(t), t['lang'])
    if r.returncode: fail(t['id'], 'run', (r.stderr or r.stdout)[-300:]); continue
    to[t['id']] = r.stdout.rstrip(); print('==', t['id'], '→', r.stdout.strip().replace('\n', ' | ')[:120])
json.dump(bo, open(os.path.join(HERE, 'blocks_out.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(to, open(os.path.join(HERE, 'tasks_out.json'), 'w'), ensure_ascii=False, indent=1)
print(len(content15.BLOCKS), 'programs,', len(content15.TASKS), 'tasks ·', fails, 'fails')
sys.exit(1 if fails else 0)
