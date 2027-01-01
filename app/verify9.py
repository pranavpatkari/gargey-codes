"""Checks the practice programs in content12.py (Java, from Izumi's programs), content13.py (Node.js path) and
content14.py (Oracle SQL path): rules accept the model answer and alternatives and reject the wrong answers; every
answer runs inside its code (java Main.java; node; SQL parsed as Oracle by sqlglot, then run on PostgreSQL against the
lesson's HR tables). Printed output goes into tasks_out.json. Needs: java, node + /tmp/jsv/node_modules (express, pg,
bcryptjs, jsonwebtoken, cors), psql (PGHOST/PGPASSWORD set for a local server)."""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9
from verify3 import SCHEMA, psql, split_sql, parse_ok, to_pg
NM = os.environ.get('NM', '/tmp/jsv')
mods = sys.argv[1:] or ['content12', 'content13', 'content14']

fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)
def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=120)
def fill(t):
    out = []
    for line in t['code'].split('\n'):
        if line.strip() == '@@':
            ind = line[:len(line) - len(line.lstrip())]
            out += [ind + l for l in t['sol'].split('\n')]
        else: out.append(line)
    return '\n'.join(out)

outs = json.load(open(os.path.join(HERE, 'tasks_out.json')))
total = 0
for m in mods:
    tasks = __import__(m).TASKS
    for t in tasks:
        total += 1
        assert t['code'].count('@@') == 1, t['id']
        for ans in [t['sol']] + t['alts']:
            c = content9.compact(ans)
            for ch in t['checks']:
                if not re.search(ch['re'], c, re.I): fail(t['id'], 'rule rejects a good answer:', ch['msg'], '|', c[:110])
        for w in t['wrong']:
            if all(re.search(ch['re'], content9.compact(w), re.I) for ch in t['checks']): fail(t['id'], 'wrong answer accepted:', w[:70])
        code, lang = fill(t), t['lang']
        if lang == 'sql' and not t.get('run', True):   # Oracle-only: parse it, do not run it
            if t.get('parse', True):
                for st_ in split_sql('\n'.join(l for l in code.split('\n') if not l.strip().startswith('--'))):
                    po = parse_ok(st_)
                    if po is not True: fail(t['id'], 'oracle parse', po, '|', st_[:80])
            continue
        if not t.get('run', True) or lang in ('sh', 'docker'): continue
        d = tempfile.mkdtemp(dir=NM if lang == 'node' else None)
        if lang == 'java':
            open(os.path.join(d, 'Main.java'), 'w').write(code); r = run(['java', 'Main.java'], cwd=d)
        elif lang == 'js': r = run(['node', '-e', code], cwd=d)
        elif lang == 'node':
            p = os.path.join(d, 'app.js'); open(p, 'w').write(code); r = run(['node', p], cwd=d)
        elif lang == 'pg':
            body = '\n'.join(l for l in code.split('\n') if not l.strip().startswith('--'))
            res = psql(SCHEMA + '\nBEGIN;\n' + body + '\nROLLBACK;')
            if 'ERROR' in res: fail(t['id'], 'postgres', res[res.find('ERROR'):][:300]); continue
            print('==', t['id'], '→', ' | '.join(l.strip() for l in res.strip().split('\n') if l.strip())[:150])
            continue
        elif lang == 'sql':
            stmts = [s for s in split_sql('\n'.join(l for l in code.split('\n') if not l.strip().startswith('--')))]
            for s in stmts:
                if not t.get('parse', True): break
                po = parse_ok(s)
                if po is not True: fail(t['id'], 'oracle parse', po, '|', s[:80])
            res = psql(SCHEMA + '\nBEGIN;\n' + '\n'.join(to_pg(s) + ';' for s in stmts) + '\nROLLBACK;')
            if 'ERROR' in res: fail(t['id'], 'postgres', res[res.find('ERROR'):][:300]); continue
            print('==', t['id'], '→', ' | '.join(l.strip() for l in res.strip().split('\n') if l.strip())[:150])
            continue
        if r.returncode != t.get('exit', 0): fail(t['id'], 'run', (r.stderr or r.stdout).strip()[-300:]); continue
        outs[t['id']] = r.stdout.rstrip()
        print('==', t['id'], '→', r.stdout.strip().replace('\n', ' | ')[:150])
json.dump(outs, open(os.path.join(HERE, 'tasks_out.json'), 'w'), ensure_ascii=False, indent=1)
print(total, 'practice programs ·', fails, 'fails')
sys.exit(1 if fails else 0)
