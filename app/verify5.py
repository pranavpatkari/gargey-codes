"""Runs every code block (Python, JavaScript, React, Node, Java) and records what it prints
into blocks_out.json (the app shows it). SQL blocks are parsed as Oracle SQL and the portable
statements run on PostgreSQL. Also checks that every hidden line appears exactly once."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content7
from verify3 import SCHEMA, psql, split_sql, parse_ok, to_pg, PARSE_ONLY

NM = os.environ.get('NM', '/tmp/jsv')
fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)

def run(cmd, cwd=None, env=None):
    return subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=120)

outs = {}
for path, blocks in content7.BLOCKS.items():
    assert len(blocks) == 15, (path, len(blocks))
    for b in blocks:
        lines = [l.strip() for l in b['code'].split('\n')]
        for s in b['steps']:
            n = lines.count(s['line'].strip())
            if n != 1: fail(b['id'], 'hidden line found', n, 'times:', s['line'][:60])
        lang, code = b['lang'], b['code']
        d = tempfile.mkdtemp(dir=NM if lang in ('node', 'react') else None)
        if lang == 'py':
            r = run([sys.executable, '-c', code], cwd=d)
        elif lang == 'js':
            r = run(['node', '-e', code])
        elif lang == 'node':
            p = os.path.join(d, 'app.js'); open(p, 'w').write(code)
            r = run(['node', p, 'Gargey'], cwd=NM, env=dict(os.environ, NODE_PATH=NM + '/node_modules'))
        elif lang == 'react':
            p = os.path.join(d, 'x.jsx'); open(p, 'w').write(code); o = os.path.join(d, 'x.cjs')
            r = run([NM + '/node_modules/.bin/esbuild', p, '--bundle', '--platform=node', '--format=cjs', '--jsx=automatic', '--outfile=' + o, '--log-level=error'], cwd=NM)
            if r.returncode == 0: r = run(['node', o], cwd=NM)
        elif lang == 'java':
            open(os.path.join(d, 'Main.java'), 'w').write(code); r = run(['java', 'Main.java'], cwd=d)
        elif lang == 'sql':
            stmts = split_sql(code); bad = [st for st in stmts if parse_ok(st) is not True]
            for st in bad: fail(b['id'], 'parse', st[:60])
            pg = [to_pg(st) + ';' for st in stmts if not any(k in st for k in PARSE_ONLY + ['GRANT', 'CREATE ROLE', 'user_views'])]
            out = psql(SCHEMA + '\nBEGIN;\n' + '\n'.join(pg) + '\nROLLBACK;')
            print('==', b['id'], f'{len(pg)}/{len(stmts)} statements run on PostgreSQL'); print(out.strip()[:900])
            if 'ERROR' in out: fail(b['id'], 'postgres error')
            continue
        if r.returncode: fail(b['id'], r.stderr.strip()[-400:]); continue
        outs[b['id']] = r.stdout.rstrip()
        print('==', b['id'], '→', r.stdout.strip().replace('\n', ' | ')[:300])
json.dump(outs, open(os.path.join(HERE, 'blocks_out.json'), 'w'), ensure_ascii=False, indent=1)
print('blocks run:', len(outs), 'fails', fails)
