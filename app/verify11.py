"""Checks the 📖 Brainrot Story (content16.py). For every chapter and each choice it runs the program with the choice
in place of {C} and stores the output (the consequence). It checks each 'out' step's marked answer against the real
output, checks that mcq/msq answers are valid, and checks that every code step's rules accept the model answer and
alternatives and reject the wrong ones, and that the code runs with the model answer. Writes story_out.json."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content9, content16

fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)

def py(code):
    r = subprocess.run([sys.executable, '-I', '-c', code], capture_output=True, text=True, timeout=60, env={'PYTHONIOENCODING': 'utf-8'})
    return r.returncode, r.stdout.rstrip('\n'), r.stderr

def fill(t):
    out = []
    for line in t['code'].split('\n'):
        if line.strip() == '@@':
            ind = line[:len(line) - len(line.lstrip())]
            out += [ind + l for l in t['sol'].split('\n')]
        else: out.append(line)
    return '\n'.join(out)

res, ids = {}, set()
for ch in content16.CHAPTERS:
    if ch['program'].count('{C}') != 1: fail(ch['id'], '{C} count')
    outs = []
    for c in ch['choices']:
        rc, out, err = py(ch['program'].replace('{C}', c['code']))
        if rc: fail(ch['id'], c['label'], err[-300:])
        outs.append(out)
    if len(set(outs)) != len(outs): fail(ch['id'], 'choices give the same output')
    res[ch['id']] = {'choices': outs}
    print('==', ch['id'], ch['title']); [print('   ', c['label'], '→', o.replace('\n', ' | ')[:200]) for c, o in zip(ch['choices'], outs)]
    for s in ch['steps']:
        if s['id'] in ids: fail('dup id', s['id'])
        ids.add(s['id'])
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
            print('    code', s['id'], '→', out.replace('\n', ' | ')[:100])
        if len(s['opts'] if 'opts' in s else [1, 2]) < 2: fail(s['id'], 'options')
json.dump(res, open(os.path.join(HERE, 'story_out.json'), 'w'), ensure_ascii=False, indent=1)
print(len(content16.CHAPTERS), 'chapters,', len(ids), 'steps ·', fails, 'fails'); sys.exit(1 if fails else 0)
