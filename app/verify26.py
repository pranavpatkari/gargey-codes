# 🏗️ Build Gargey Codes verifier: every model solution passes all its tests in Node (with the same bgc_core.js judge the
# app uses), every starter FAILS, function names match, levels are complete, and the capstone mini app built from the
# model solutions works (checked in a headless browser by /tmp/bgc_ui.py at release time).
import json, os, subprocess, sys, content44
HERE = os.path.dirname(os.path.abspath(__file__))
SPECIAL = {'b9', 'b25'}
import content47
probs = [dict(p, special=p['id'] in SPECIAL) for p in content44.PROBLEMS + content47.WARM]   # + optional Level 0 warm-ups
js = open(os.path.join(HERE, 'bgc_core.js')).read() + '\nconst P=' + json.dumps(probs) + ''';
const out=[];for(const p of P){const s=bgcRun(p.sol,p.fn,p.tests,p.special),t=bgcRun(p.starter,p.fn,p.tests,p.special);
 out.push({id:p.id,sol:s.fatal?s.fatal:s.filter(r=>!r.ok).map(r=>r.err||(r.got+' != '+r.want)),starterPasses:!t.fatal&&t.every(r=>r.ok)})}
console.log(JSON.stringify(out));'''
r = subprocess.run(['node', '-e', js], capture_output=True, text=True)
if r.returncode: print(r.stderr); sys.exit(1)
fails = []
for o in json.loads(r.stdout):
    if o['sol']: fails.append((o['id'], 'model solution fails', o['sol']))
    if o['starterPasses']: fails.append((o['id'], 'starter already passes'))
for p in probs:
    if not p['sol'].lstrip().startswith('function ' + p['fn'] + '(') or not p['starter'].startswith('function ' + p['fn'] + '('): fails.append((p['id'], 'function name mismatch'))
    if len(p['tests']) < 2 or not p['hints'] or not p['real'] or not p['where']: fails.append((p['id'], 'incomplete'))
lv = {l[0] for l in content44.LEVELS} | {0}
for n in lv:
    if not any(p['level'] == n for p in probs): fails.append(('empty level', n))
ids = [p['id'] for p in probs]
if len(ids) != len(set(ids)): fails.append(('duplicate ids',))
print(len(probs), 'problems in', len(lv), 'levels,', sum(len(p['tests']) for p in probs), 'tests run on the model solutions;', len(fails), 'fails')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
