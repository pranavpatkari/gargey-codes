"""Checks the AI & ML practice programs (content11.py): every rule accepts the model answer and its alternatives,
every wrong answer breaks at least one rule, and every Python model answer runs inside its code (run=False tasks are
compiled only; lang 'docker' / 'sh' are not run). The printed output is merged into tasks_out.json for the app."""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9, content10, content11

fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)

def fill(t):
    out = []
    for line in t['code'].split('\n'):
        if line.strip() == '@@':
            ind = line[:len(line) - len(line.lstrip())]
            out += [ind + l for l in t['sol'].split('\n')]
        else: out.append(line)
    return '\n'.join(out)

units = {u['id'] for u in content10.AI}
per = {}
outs = json.load(open(os.path.join(HERE, 'tasks_out.json')))
ids = set()
for t in content11.TASKS:
    assert t['id'] not in ids, t['id']; ids.add(t['id'])
    assert t['unit'] in units and t['code'].count('@@') == 1, t['id']
    per[t['unit']] = per.get(t['unit'], 0) + 1
    for ans in [t['sol']] + t['alts']:
        c = content9.compact(ans)
        for ch in t['checks']:
            if not re.search(ch['re'], c, re.I): fail(t['id'], 'rule rejects a good answer:', ch['msg'], '|', c[:100])
    for w in t['wrong']:
        if all(re.search(ch['re'], content9.compact(w), re.I) for ch in t['checks']): fail(t['id'], 'wrong answer accepted:', w[:70])
    if t['lang'] != 'py': continue
    code = fill(t)
    if not t['run']:
        try: compile(code, t['id'], 'exec')
        except SyntaxError as e: fail(t['id'], 'syntax', e)
        continue
    d = tempfile.mkdtemp()
    r = subprocess.run([sys.executable, '-c', code], cwd=d, capture_output=True, text=True, timeout=300)
    if r.returncode: fail(t['id'], 'run', r.stderr.strip()[-300:]); continue
    outs[t['id']] = r.stdout.rstrip()
    print('==', t['id'], '→', r.stdout.strip().replace('\n', ' | ')[:120])
assert all(2 <= per.get(u, 0) <= 4 for u in units), per
json.dump(outs, open(os.path.join(HERE, 'tasks_out.json'), 'w'), ensure_ascii=False, indent=1)
print(len(content11.TASKS), 'practice programs ·', fails, 'fails')
sys.exit(1 if fails else 0)
