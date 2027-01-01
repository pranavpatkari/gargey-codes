# verify29: every Syntax Racer snippet and its "another way" compile with g++ -std=c++17 -Wall and print the expected output.
import json, os, re, subprocess, sys, tempfile
WHO = {'you', 'lin', 'mo', 'yan'}
n_prog = 0
sys.path.insert(0, os.path.dirname(__file__))
from content48 import RACES, TIERS

bad = 0
tiers = {t[0] for t in TIERS}
ids = set()
tmp = tempfile.mkdtemp()
for r in RACES:
    assert r['id'] not in ids, r['id']; ids.add(r['id'])
    assert r['tier'] in tiers
    for piece, why in r['lines']:
        if piece not in r['code']:
            print('PIECE NOT IN CODE', r['id'], repr(piece)); bad += 1
    progs = [('code', r['code'], r['want']), ('alt', r['alt'], r['want'])]
    B = r.get('bug')
    if B:
        assert r['code'].count(B['fix']) == 1, r['id'] + ' fix line must occur once'
        end = r['code'].index(B['fix']) + len(B['fix'])
        assert end < len(r['code']) and r['code'][end] == '\n', r['id'] + ' fix line must be a whole line, not the last'
        assert B['scene'] and all(w in WHO for w, _ in B['scene']), r['id']
        norm = lambda x: re.sub(r'\s*([()\[\]{},;=+\-*/%<>!&|:?])\s*', r'\1', re.sub(r'\s+', ' ', x.strip()))
        assert norm(B['wrong']) not in {norm(a) for a in [B['fix']] + B['alts']}, r['id']
        progs.append(('wrong', r['code'].replace(B['fix'], B['wrong']), B['got']))
        assert B['got'] != r['want']
        for j, a in enumerate(B['alts']):
            progs.append(('fix%d' % j, r['code'].replace(B['fix'], a), r['want']))
    for which, snip, want in progs:
        assert '\t' not in snip and not snip.endswith('\n')
        if '    @@' in r['harness']:
            src = r['harness'].replace('    @@', '\n'.join('    ' + l for l in snip.split('\n')))
        else:
            src = r['harness'].replace('@@', snip)
        f = os.path.join(tmp, f"{r['id']}_{which}.cpp"); exe = f[:-4]
        open(f, 'w').write(src)
        c = subprocess.run(['g++', '-std=c++17', '-Wall', '-Wno-sign-compare', '-o', exe, f], capture_output=True, text=True)
        if c.returncode:
            print('COMPILE FAIL', r['id'], which, c.stderr[:600]); bad += 1; continue
        if c.stderr.strip():
            print('WARN', r['id'], which, c.stderr[:300])
        o = subprocess.run([exe], input=r['stdin'], capture_output=True, text=True, timeout=5).stdout.strip()
        if o != want:
            print('WRONG', r['id'], which, repr(o), 'want', repr(want)); bad += 1
        n_prog += 1
if not bad:
    import hashlib
    json.dump({r['id']: hashlib.sha1(json.dumps([r['code'], r['alt'], r['want'], r.get('bug')], ensure_ascii=False).encode()).hexdigest() for r in RACES}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'race_out.json'), 'w'))
print(len(RACES), 'races,', sum(1 for r in RACES if r.get('bug')), 'with bugs,', n_prog, 'programs ran,', bad, 'problems')
sys.exit(1 if bad else 0)
