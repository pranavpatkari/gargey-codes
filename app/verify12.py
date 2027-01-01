"""Checks the 🔮 Tarot Trials (content17.py): runs every card's program (example + big input), and requires every card
in a trial to give the same answer on the example and to print a "qi spent: N" line. Steps are checked like
verify11.py: 'out' answers against the real output, code rules against the model answer, alternatives and wrong
answers, and the model answer must run. Writes tarot_out.json."""
import json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9, content17

fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)

def py(code):
    r = subprocess.run([sys.executable, '-I', '-c', code], capture_output=True, text=True, timeout=120, env={'PYTHONIOENCODING': 'utf-8'})
    return r.returncode, r.stdout.rstrip('\n'), r.stderr

def fill(t):
    out = []
    for line in t['code'].split('\n'):
        if line.strip() == '@@':
            ind = line[:len(line) - len(line.lstrip())]
            out += [ind + l for l in t['sol'].split('\n')]
        else: out.append(line)
    return '\n'.join(out)

def check_step(s, res):
    if s['type'] == 'mcq':
        if not (0 <= s['a'] < len(s['opts'])): fail(s['id'], 'bad answer index')
    elif s['type'] == 'msq':
        if not s['a'] or len(s['a']) == len(s['opts']) or max(s['a']) >= len(s['opts']): fail(s['id'], 'msq answers')
    elif s['type'] == 'out':
        rc, out, err = py(s['code'])
        if rc: fail(s['id'], err[-200:])
        if out != s['opts'][s['a']]: fail(s['id'], 'real output', repr(out), '!= marked', repr(s['opts'][s['a']]))
        if sum(o == out for o in s['opts']) != 1: fail(s['id'], 'output matches more than one option')
    elif s['type'] == 'code':
        if sum(l.strip() == '@@' for l in s['code'].split('\n')) != 1: fail(s['id'], '@@')
        for ans in [s['sol']] + s['alts']:
            c = content9.compact(ans)
            for k in s['checks']:
                if not re.search(k['re'], c, re.I): fail(s['id'], 'rule rejects good answer', k['msg'], c)
        for w in s['wrong']:
            if all(re.search(k['re'], content9.compact(w), re.I) for k in s['checks']): fail(s['id'], 'wrong accepted', w)
        rc, out, err = py(fill(s))
        if rc: fail(s['id'], 'run', err[-300:])
        res[s['id']] = out

if __name__ == '__main__':
    res, ids = {}, set()
    for tr in content17.TRIALS:
        print('==', tr['id'], tr['title']); first = None
        for c in tr['cards']:
            t0 = time.time(); rc, out, err = py(c['program'])
            if rc: fail(c['id'], err[-300:]); continue
            lines = out.split('\n')
            if first is None: first = lines[0]
            elif lines[0] != first and not c.get('cursed'): fail(c['id'], 'example answer differs:', lines[0], 'vs', first)
            if c.get('cursed') and lines[0] == first: fail(c['id'], 'cursed card should show its wrong answer')
            m = re.search(r'qi spent: (\d+)$', lines[-1])
            if not m: fail(c['id'], 'no qi line')
            res[c['id']] = {'out': out, 'qi': int(m.group(1)) if m else None}
            print('   %-24s %-10s qi %-9s %.1fs | %s' % (c['arcana'], c['time'][:10], m and m.group(1), time.time() - t0, out.replace('\n', ' | ')[:110]))
            for s in c['steps']:
                if s['id'] in ids: fail('dup', s['id'])
                ids.add(s['id']); check_step(s, res)
    json.dump(res, open(os.path.join(HERE, 'tarot_out.json'), 'w'), ensure_ascii=False, indent=1)
    print(len(content17.TRIALS), 'trials,', sum(len(t['cards']) for t in content17.TRIALS), 'cards,', len(ids), 'steps ·', fails, 'fails')
    sys.exit(1 if fails else 0)
