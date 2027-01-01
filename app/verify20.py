# NQT syllabus verifier: every generator topic (T('sec','key',...) in nqt_gen*.js) has a lesson, every numeric
# worked example's calc() equals its stated value v, and every lesson has the required parts.
import re, sys, content35
keys = []
for f in ['nqt_gen.js', 'nqt_gen2.js']:
    keys += re.findall(r"^T\('(?:num|rea|adv)','([a-z0-9_]+)'", open(f).read(), re.M)
fails = []
for k in keys:
    if k not in content35.LESSONS: fails.append(('no lesson', k))
for k in content35.LESSONS:
    if k not in keys: fails.append(('lesson for unknown topic', k))
allL = list(content35.LESSONS.items()) + [(k, l) for k, _, l in content35.VERBAL]
n_ex = n_calc = 0
for k, L in allL:
    if not (L['idea'] and L['rules'] and L['ex'] and L['traps']): fails.append(('incomplete', k))
    for e in L['ex']:
        n_ex += 1
        if len(e['steps']) < 2: fails.append(('too few steps', k, e['q'][:40]))
        if e['calc'] is not None:
            n_calc += 1
            got = e['calc']()
            if abs(got - e['v']) > 0.01: fails.append(('wrong worked answer', k, e['q'][:50], got, e['v']))
import content39   # 🏯 simpler (Heavenly Library) explanations: one per lesson, numbers checked
n_simple = 0
for k, L in allL:
    z = content39.SIMPLE.get(k)
    if not z: fails.append(('no simpler explanation', k)); continue
    if not (z['story'] and z['plain'] and z['q'] and len(z['steps']) >= 2 and z['ans']): fails.append(('incomplete simpler', k))
    if z['calc'] is not None:
        n_simple += 1
        if abs(z['calc']() - z['v']) > 0.01: fails.append(('wrong simpler answer', k, z['calc'](), z['v']))
for k in content39.SIMPLE:
    if k not in dict(allL): fails.append(('simpler for unknown lesson', k))
print(len(content39.SIMPLE), 'simpler explanations,', n_simple, 'checked by calculation')
print(len(keys), 'topics,', len(allL), 'lessons,', n_ex, 'worked examples,', n_calc, 'checked by calculation,', len(fails), 'fails')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
