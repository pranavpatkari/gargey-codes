# 📖 v1.45 syllabus verifier: every Tier 1 technical GATE topic (content37) has a lesson in content42 with all parts,
# a simpler story and working links; the 10 extra NQT topics (content43) are complete; every numeric worked example,
# story sum and practice answer is recomputed (calc() == v); every practice answer index is valid and unique options.
import re, sys, content37, content42, content43, content35
fails, n_calc = [], 0
def chk(tag, calc, v):
    global n_calc
    if calc is None: return
    n_calc += 1
    got = calc()
    if abs(got - v) > 0.01: fails.append(('wrong answer', tag, got, v))
def lesson(tag, L, Zs):
    if not (L['idea'] and len(L['rules']) >= 3 and L['ex'] and L['traps']): fails.append(('incomplete lesson', tag))
    for e in L['ex']:
        if len(e['steps']) < 2: fails.append(('too few steps', tag))
        chk(tag + ' ' + e['q'][:30], e['calc'], e['v'])
    if not (Zs['story'] and Zs['plain'] and len(Zs['steps']) >= 2 and Zs['ans']): fails.append(('incomplete simpler', tag))
    chk(tag + ' story', Zs['calc'], Zs['v'])
need = [f"{s['id']}{i}" for s in content37.SYLLABUS if s['tier'] == 1 and s['id'] != 'ga' for i in range(len(s['topics']))]
for k in need:
    if k not in content42.L: fails.append(('no GATE lesson', k))
for k, d in content42.L.items():
    if k not in need: fails.append(('lesson for unknown topic', k))
    lesson(k, d['lesson'], d['simple'])
    for lab, route in d['links']:
        if not re.match(r'^(gpq:(pds|os|dbms|coa)|pzp:(heap|banker|sched|disk|paging|page|serial|cache)|olab)$', route): fails.append(('bad link', k, route))
nq_keys = set(content35.LESSONS) | {k for k, _, _ in content35.VERBAL}
n_q = 0
for key, name, sec, L, Zs, qs in content43.EXTRA:
    if key in nq_keys: fails.append(('NQT key clashes with an existing lesson', key))
    lesson(key, L, Zs)
    if len(qs) < 5: fails.append(('fewer than 5 practice questions', key))
    for q in qs:
        n_q += 1
        if not (0 <= q['a'] < len(q['opts'])): fails.append(('bad answer index', key, q['q'][:30]))
        if len(set(q['opts'])) != len(q['opts']): fails.append(('duplicate options', key, q['q'][:30]))
        if not q['e']: fails.append(('no explanation', key))
        chk(key + ' practice ' + q['q'][:30], q['calc'], q['v'])
print(len(content42.L), 'GATE lessons,', len(content43.EXTRA), 'new NQT topics,', n_q, 'practice questions,', n_calc, 'answers recomputed,', len(fails), 'fails')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
