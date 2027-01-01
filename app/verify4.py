"""Checks the interview cards: every coding solution in Python, JavaScript and Java against tests,
every SQL answer on the lesson tables (PostgreSQL, via verify3's schema), and every code snippet."""
import json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content5
from verify3 import SCHEMA, psql  # noqa: E402  (verify3 runs its own checks on import; see bottom guard)

fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)

def run(cmd, cwd=None, inp=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=120, input=inp)

JAVA = 'import java.util.*;\npublic class Main {\n%s\n    static void check(Object got, Object want) {\n        if (!String.valueOf(got).equals(String.valueOf(want))) throw new AssertionError(got + " != " + want);\n    }\n    public static void main(String[] args) {\n%s\n        System.out.println("ok");\n    }\n}'
ind = lambda s, n: '\n'.join(' ' * n + l if l else l for l in s.split('\n'))

for c in content5.CODING:
    py, js, jv = c['sol']['py'], c['sol']['js'], c['sol']['java']
    # Python
    m = re.search(r'^def (\w+)', py, re.M); name = m.group(1) if m else ''
    test = c['pytest'] or '\n'.join(f'assert {name}(*{json.dumps(a)}) == {json.dumps(e) if not isinstance(e, bool) else e}, {name}(*{json.dumps(a)})' for a, e in c['tests'])
    test = test.replace('true', 'True').replace('false', 'False') if not c['pytest'] else test
    r = run([sys.executable, '-c', py + '\n' + test])
    if r.returncode: fail(c['id'], 'py', r.stderr.strip().splitlines()[-1][:200])
    # JavaScript
    jname = re.search(r'^function (\w+)', js, re.M)
    jtest = c['jstest'] or '\n'.join(f'{{const got = JSON.stringify({jname.group(1)}(...{json.dumps(a)})); if (got !== {json.dumps(json.dumps(e, separators=(",", ":")))}) throw new Error("{c["id"]} " + got);}}' for a, e in c['tests'])
    r = run(['node', '-e', js + '\n' + jtest])
    if r.returncode: fail(c['id'], 'js', r.stderr.strip()[:300])
    # Java
    d = tempfile.mkdtemp(); open(os.path.join(d, 'Main.java'), 'w').write(JAVA % (ind(jv, 4), ind(c['jtest'], 8)))
    r = run(['java', 'Main.java'], cwd=d)
    if r.returncode or 'ok' not in r.stdout: fail(c['id'], 'java', (r.stderr or r.stdout)[-400:])
    else: print(c['id'], 'py/js/java ok')

print('== SQL answers')
for c in content5.SQLQ:
    out = psql(SCHEMA + '\nBEGIN;\n' + c['code'] + ';\nROLLBACK;')
    print('--', c['id'], c['q']); print(out.strip())
    if 'ERROR' in out: fail(c['id'], 'sql')

print('== snippets')
for c in content5.CONCEPTS:
    if not c['code']: continue
    if c['lang'] == 'py': r = run([sys.executable, '-c', c['code']])
    elif c['lang'] == 'js': r = run(['node', '-e', c['code']])
    else: continue
    print(c['id'], '→', (r.stdout + r.stderr).strip().replace('\n', ' | '))
    if r.returncode: fail(c['id'], 'snippet')
print('cards', len(content5.CARDS), 'fails', fails)
