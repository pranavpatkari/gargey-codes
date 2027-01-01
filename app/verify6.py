"""Checks the real-world tasks: every rule accepts the model answer and the listed alternatives,
every listed wrong answer breaks at least one rule, and every model answer runs inside its code
(Python, JavaScript, React, Node, Java; SQL on PostgreSQL against the shop tables)."""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9
from verify3 import psql, split_sql, parse_ok, to_pg
NM = os.environ.get('NM', '/tmp/jsv')
fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)
def run(cmd, cwd=None, env=None):
    return subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=120)
SHOP = """SET client_min_messages = warning; DROP SCHEMA IF EXISTS shop CASCADE; CREATE SCHEMA shop; SET search_path = shop;
CREATE TABLE users (user_id numeric PRIMARY KEY, name varchar(30), email varchar(40), city varchar(20), phone varchar(15));
INSERT INTO users VALUES (1,'Gargey','g@dhoomby.in','Pune','9876543210'),(2,'Izumi','i@dhoomby.in','Pune',NULL),(3,'Raju','r@dhoomby.in','Mumbai',NULL);
CREATE TABLE orders (order_id numeric PRIMARY KEY, user_id numeric REFERENCES users, amount numeric(10,2), order_date date);
INSERT INTO orders VALUES (101,1,1200,'2026-10-04'),(102,1,300,'2026-11-12'),(103,2,900,'2026-11-20'),(104,2,450,'2026-12-01');"""
def fill(t):
    out = []
    for line in t['code'].split('\n'):
        if line.strip() == '@@':
            ind = line[:len(line) - len(line.lstrip())]
            out += [ind + l for l in t['sol'].split('\n')]
        else: out.append(line)
    return '\n'.join(out)
outs = {}
for path, tasks in content9.TASKS.items():
    assert len(tasks) == 15, (path, len(tasks))
    for t in tasks:
        assert t['code'].count('@@') == 1, t['id']
        for ans in [t['sol']] + t['alts']:
            c = content9.compact(ans)
            for ch in t['checks']:
                if not re.search(ch['re'], c, re.I): fail(t['id'], 'rule rejects a good answer:', ch['msg'], '|', c[:90])
        for w in t['wrong']:
            c = content9.compact(w)
            if all(re.search(ch['re'], c, re.I) for ch in t['checks']): fail(t['id'], 'wrong answer accepted:', w[:60])
        code, lang = fill(t), t['lang']
        d = tempfile.mkdtemp(dir=NM if lang in ('node', 'react') else None)
        if lang == 'py': r = run([sys.executable, '-c', code], cwd=d)
        elif lang == 'js': r = run(['node', '-e', code], cwd=d)
        elif lang == 'node':
            p = os.path.join(d, 'app.js'); open(p, 'w').write(code); r = run(['node', p], cwd=d)
        elif lang == 'react':
            p = os.path.join(d, 'x.jsx'); open(p, 'w').write(code); o = os.path.join(d, 'x.cjs')
            r = run([NM + '/node_modules/.bin/esbuild', p, '--bundle', '--platform=node', '--format=cjs', '--jsx=automatic', '--outfile=' + o, '--log-level=error'], cwd=NM)
            if r.returncode == 0: r = run(['node', o], cwd=d)
        elif lang == 'java':
            open(os.path.join(d, 'Main.java'), 'w').write(code); r = run(['java', 'Main.java'], cwd=d)
        elif lang == 'sql':
            stmts = split_sql(t['sol'])
            for st in stmts:
                if parse_ok(st) is not True: fail(t['id'], 'oracle parse', st[:50])
            pre = 'ALTER TABLE users DROP COLUMN phone;' if t['id'] == 'ts1' else 'DROP TABLE orders CASCADE;' if t['id'] == 'ts3' else ''
            out = psql(SHOP + '\nBEGIN;\n' + pre + '\n' + '\n'.join(to_pg(s) + ';' for s in stmts) + '\nSELECT 1 AS ok;\nROLLBACK;')
            if 'ERROR' in out: fail(t['id'], 'postgres', out[-300:])
            res = out.strip().split('\n'); print('==', t['id'], ' | '.join(l for l in res[:8]))
            continue
        if r.returncode: fail(t['id'], 'run', r.stderr.strip()[-300:]); continue
        outs[t['id']] = r.stdout.rstrip().replace('<!-- -->', '')
        print('==', t['id'], '→', r.stdout.strip().replace('\n', ' | ')[:160])
json.dump(outs, open(os.path.join(HERE, 'tasks_out.json'), 'w'), ensure_ascii=False, indent=1)
print('tasks run', len(outs), 'fails', fails)
