"""Checks the Tarot levels 2–9 and the card deep dives (levels.py, filled by content21.py and content22.py) in Python:
'out' answers must match the real output, code rules must accept the model answer and alternatives and reject wrong
answers, and the code must run. It also checks that every trial has levels 2–9 in order and every card has a deep
dive. Writes levels_out.json (code step outputs). C++ and Java are checked by verify13.py."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import verify12, content17, levels
for m in ('content21', 'content22'):
    try: __import__(m)
    except ModuleNotFoundError as e:
        if e.name != m: raise
res, ids = {}, set()
for tr in content17.TRIALS:
    ls = levels.LEVELS.get(tr['id'], [])
    if [l['lv'] for l in ls] != list(range(2, 10)): verify12.fail(tr['id'], 'levels', [l['lv'] for l in ls])
    for c in tr['cards']:
        if c['id'] not in levels.DEEP: verify12.fail(c['id'], 'no deep dive')
for item in levels.ITEMS():
    for s in item['steps']:
        if s['id'] in ids: verify12.fail('dup', s['id'])
        ids.add(s['id'])
        verify12.check_step(s, res)
json.dump(res, open(os.path.join(HERE, 'levels_out.json'), 'w'), ensure_ascii=False, indent=1)
print(len(ids), 'steps ·', verify12.fails, 'fails'); sys.exit(1 if verify12.fails else 0)
