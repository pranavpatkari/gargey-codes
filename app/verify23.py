# 🛠️ C++ Syntax Gym verifier: for every drill, compile the program with the model answer and each alternative
# (g++ -std=c++17), run all stdin/stdout tests, check every regex accepts them, check the typical mistake is
# rejected by at least one regex AND really fails (compile error, wrong output, or never finishes), and store
# what g++ actually says about the mistake in gym_out.json for the app.
import json, os, re, subprocess, sys, tempfile
import content40
from content40 import gymc as compact

def build_run(code, tests):
    d = tempfile.mkdtemp()
    src, exe = os.path.join(d, 'main.cpp'), os.path.join(d, 'a')
    open(src, 'w').write(code)
    c = subprocess.run(['g++', '-std=c++17', '-O0', '-o', exe, src], capture_output=True, text=True)
    if c.returncode:
        return 'ce', c.stderr, []
    outs = []
    for inp, _ in tests:
        try:
            r = subprocess.run([exe], input=inp, capture_output=True, text=True, timeout=2)
            outs.append(r.stdout)
        except subprocess.TimeoutExpired:
            return 'tle', '', outs
    return 'ok', '', outs

def first_error(stderr, code):
    lines = code.split('\n')
    for l in stderr.split('\n'):
        m = re.match(r'.*?main\.cpp:(\d+):(\d+): error: (.*)', l)
        if m:
            msg = m.group(3).replace('\u2018', "'").replace('\u2019', "'")
            return {'line': int(m.group(1)), 'msg': msg, 'src': lines[int(m.group(1)) - 1].strip()}
    return None

fails, out = [], {}
for d in content40.DRILLS:
    assert d['code'].count('@@') == 1, d['id']
    fill = lambda ans: re.sub(r'@@', lambda _: ans, d['code'])
    norm = lambda s: s.rstrip()
    for ans in [d['sol']] + d['alts']:
        st, err, outs = build_run(fill(ans), d['tests'])
        if st != 'ok': fails.append((d['id'], 'answer does not run', ans, st, err[:300])); continue
        for (inp, want), got in zip(d['tests'], outs):
            if norm(got) != norm(want): fails.append((d['id'], 'wrong output', ans, inp, got, want))
        for rx, msg in d['checks']:
            if not re.search(rx, compact(ans)): fails.append((d['id'], 'check rejects a correct answer', ans, rx))
    if all(re.search(rx, compact(d['bad'])) for rx, _ in d['checks']): fails.append((d['id'], 'mistake passes every check', d['bad']))
    st, err, outs = build_run(fill(d['bad']), d['tests'])
    if st == 'ce':
        e = first_error(err, fill(d['bad']))
        if not e: fails.append((d['id'], 'no parsable error', err[:300]))
        res = {'kind': 'ce', **(e or {})}
    elif st == 'tle':
        res = {'kind': 'tle'}
    else:
        wrong = [(inp, got, want) for (inp, want), got in zip(d['tests'], outs) if norm(got) != norm(want)]
        if not wrong: fails.append((d['id'], 'mistake gives correct output', d['bad'])); continue
        inp, got, want = wrong[0]
        res = {'kind': 'wa', 'input': inp, 'got': norm(got), 'want': norm(want)}
    out[d['id']] = res
units = {u[0] for u in content40.UNITS}
for d in content40.DRILLS:
    if d['unit'] not in units: fails.append((d['id'], 'unknown unit'))
ids = [d['id'] for d in content40.DRILLS]
if len(ids) != len(set(ids)): fails.append(('duplicate ids',))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gym_out.json'), 'w'), ensure_ascii=False, indent=1)
kinds = {}
for r in out.values(): kinds[r['kind']] = kinds.get(r['kind'], 0) + 1
print(len(content40.DRILLS), 'drills,', sum(1 + len(d['alts']) for d in content40.DRILLS), 'correct answers compiled and tested; mistakes:', kinds, ';', len(fails), 'fails')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
