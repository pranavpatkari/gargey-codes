# 🧰 Level 0 + ✅ system-design MCQs: every answer index is valid, options are unique, every question has an explanation,
# ids are unique, every level 1–8 and the guide have system-design questions, and every question with chk is RUN in
# Node: the marked option must equal what JavaScript really returns (strings as-is, other values as JSON).
import json, subprocess, sys, content46, content44, content47
ALLPARTS = content46.PARTS + content47.PARTS2
fails = []
allq = [q for P in ALLPARTS for q in P['qs']] + [q for v in content46.SDQ.values() for q in v]
ids = [q['id'] for q in allq]
if len(ids) != len(set(ids)): fails.append(('duplicate ids',))
for q in allq:
    if len(set(q['opts'])) != len(q['opts']): fails.append((q['id'], 'duplicate options'))
    a = q['a'] if isinstance(q['a'], list) else [q['a']]
    if not a or any(not (0 <= i < len(q['opts'])) for i in a): fails.append((q['id'], 'bad answer index'))
    if not q['e']: fails.append((q['id'], 'no explanation'))
for P in ALLPARTS:
    if len(P['note']) < 2 or len(P['qs']) < 4: fails.append((P['id'], 'part too short'))
for lv, *_ in content44.LEVELS:
    if len(content46.SDQ.get(lv, [])) < 3: fails.append(('level', lv, 'fewer than 3 system-design questions'))
if len(content46.SDQ.get('sys', [])) < 5: fails.append(('guide quiz too short',))
chk = [q for q in allq if q.get('chk')]
js = 'const Q=' + json.dumps([[q['id'], q['chk'], q['opts'][q['a']]] for q in chk]) + ''';
const out=[];for(const [id,c,want] of Q){let r;try{r=eval(c)}catch(e){out.push([id,'throws: '+e.message]);continue}
 const shown=r===undefined?'undefined':typeof r==='string'?r:typeof r==='number'?String(r):JSON.stringify(r);if(shown!==want)out.push([id,shown,want])}console.log(JSON.stringify(out))'''
r = subprocess.run(['node', '-e', js], capture_output=True, text=True)
if r.returncode: print(r.stderr); sys.exit(1)
for f in json.loads(r.stdout): fails.append(('JS disagrees with the marked answer',) + tuple(f))
print(len(ALLPARTS), 'Level 0 parts,', sum(len(P['qs']) for P in ALLPARTS), 'syntax questions,', sum(len(v) for v in content46.SDQ.values()), 'system-design questions,', len(chk), 'answers checked by running JavaScript;', len(fails), 'fails')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
