# Output Lab verifier: compiles every content32 puzzle with gcc, runs it with its stdin, checks the real
# output equals `want`, checks MCQ distractors differ from it, and computes every MSQ statement's truth
# from the real run ('V' statements by printing the variable just before main's final return).
# Writes olab_out.json, which content.py requires.
import json, os, re, subprocess, tempfile, sys
import content32, content34

D = os.path.dirname(os.path.abspath(__file__))
out, fails = {}, []


def run(src, stdin):
    with tempfile.TemporaryDirectory() as t:
        c, exe = os.path.join(t, 'p.c'), os.path.join(t, 'p')
        open(c, 'w').write(src)
        cp = subprocess.run(['gcc', '-std=c11', '-Wall', '-O0', c, '-o', exe], capture_output=True, text=True)
        if cp.returncode:
            raise RuntimeError(cp.stderr)
        r = subprocess.run([exe], input=stdin, capture_output=True, text=True, timeout=10)
        warns = sorted(set(re.findall(r'\[-W([\w-]+)\]', cp.stderr)))
        return r.stdout, r.stderr, warns


for p in content32.PUZ:
    cerr = ''
    if p['want'] == content32.CE:   # must be rejected by the compiler
        try:
            run(p['code'], p['stdin'])
            fails.append((p['id'], 'expected a compile error but it compiled'))
            got, warns = '', []
        except RuntimeError as ex:
            got, warns = content32.CE, []
            cerr = next((l.split('error: ', 1)[1] for l in str(ex).splitlines() if 'error: ' in l), '')
    elif p['want'].startswith(content32.INF):   # must never stop; its output must start with the given characters
        pre = p['want'][len(content32.INF):]
        with tempfile.TemporaryDirectory() as t:
            c, exe = os.path.join(t, 'p.c'), os.path.join(t, 'p')
            open(c, 'w').write(p['code'])
            cp = subprocess.run(['gcc', '-std=c11', '-Wall', '-O0', c, '-o', exe], capture_output=True, text=True)
            warns = sorted(set(re.findall(r'\[-W([\w-]+)\]', cp.stderr)))
            pr = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            first = pr.stdout.read(20000).decode(errors='replace')
            import time; time.sleep(0.5); alive = pr.poll() is None; pr.kill(); pr.wait()
        got = p['want'] if (alive and first.startswith(pre)) else 'FINITE OR WRONG START: ' + first[:40]
        inf_out = first
    else:
        got, _, warns = run(p['code'], p['stdin'])
    if got != p['want']:
        fails.append((p['id'], 'output', repr(got), repr(p['want'])))
    opts = [p['want']] + p['wrong']
    if len(set(opts)) != 4:
        fails.append((p['id'], 'mcq options not distinct'))
    vs = [s for s in p['msq'] if s[0] == 'V']
    vals = []
    if vs:
        i = p['code'].rindex('return 0;')
        probe = ''.join(f'fprintf(stderr, "%d\\n", {s[1]}); ' for s in vs)
        _, err, _ = run(p['code'][:i] + probe + p['code'][i:], p['stdin'])
        vals = [int(x) for x in err.split()]
    truths, k = [], 0
    for s in p['msq']:
        if s[0] == 'O': truths.append(s[1] in (inf_out if p['want'].startswith(content32.INF) else got))
        elif s[0] == 'N': truths.append(len(got) == s[1])
        elif s[0] == 'V': truths.append(vals[k] == s[2]); k += 1
        else: truths.append(bool(s[2]))
    if all(truths) or not any(truths):
        fails.append((p['id'], 'msq needs both true and false statements', truths))
    tr = content34.TRACE.get(p['id'])
    if tr:
        k_ = tr['cols'].index('prints')
        assert all(len(r) == len(tr['cols']) for r in tr['rows']), p['id']
        joined = ''.join(r[k_] for r in tr['rows'])
        if joined != (p['want'][len(content32.INF):] if p['want'].startswith(content32.INF) else got):
            fails.append((p['id'], 'trace prints column does not join into the output', repr(joined)))
    br = content34.BREAK.get(p['id'])
    if not br or len(br) < 2:
        fails.append((p['id'], 'no step-by-step breakdown'))
    elif p['want'].startswith(content32.INF):
        if ''.join(x[2] for x in br) != p['want'][len(content32.INF):]: fails.append((p['id'], 'breakdown must join into the shown start'))
    elif p['want'] != content32.CE and ''.join(x[2] for x in br) != got:
        fails.append((p['id'], 'breakdown pieces do not join into the real output', repr(''.join(x[2] for x in br)), repr(got)))
    out[p['id']] = {'out': got, 'truths': truths, 'warn': warns, 'cerr': cerr}

json.dump(out, open(os.path.join(D, 'olab_out.json'), 'w'), ensure_ascii=False, indent=0)
print(len(content32.PUZ), 'puzzles,', sum(len(p['msq']) for p in content32.PUZ), 'MSQ statements,', len(fails), 'fails')
for f in fails: print('FAIL', f)
for k, v in out.items():
    if v['warn']: print('warnings', k, v['warn'])
sys.exit(1 if fails else 0)
