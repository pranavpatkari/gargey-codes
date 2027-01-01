"""Checks the 🎓 GATE Abyss (content24.py): every NAT answer is recomputed by its solver and must lie within the
question's tolerance; MCQ/MSQ answers must be valid; marks must be 1 or 2; ids must be unique; every subject has 6
levels of 2 questions. Prints each NAT check."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import content24
fails, ids, n = [], set(), 0
for sub in content24.SUBJECTS:
    if len(sub['levels']) != 6: fails.append((sub['id'], 'levels'))
    for lv in sub['levels']:
        if len(lv['steps']) != 2: fails.append((lv['id'], 'questions'))
        for q in lv['steps']:
            n += 1
            if q['id'] in ids: fails.append((q['id'], 'dup'))
            ids.add(q['id'])
            if q['marks'] not in (1, 2): fails.append((q['id'], 'marks'))
            if q['type'] == 'nat':
                got = q['calc']()
                ok = abs(got - q['ans']) <= max(q['tol'], 1e-9)
                print('  %-12s %-8s solver %-12s %s' % (q['id'], q['ans'], round(got, 4), 'OK' if ok else 'MISMATCH'))
                if not ok: fails.append((q['id'], 'answer', q['ans'], 'solver', got))
            elif q['type'] == 'mcq':
                if not 0 <= q['a'] < len(q['opts']) or len(set(q['opts'])) != len(q['opts']): fails.append((q['id'], 'mcq'))
            elif q['type'] == 'msq':
                if not q['a'] or len(q['a']) == len(q['opts']) or max(q['a']) >= len(q['opts']): fails.append((q['id'], 'msq'))
for f in fails: print('FAIL', *f)
print(len(content24.SUBJECTS), 'subjects,', n, 'questions ·', len(fails), 'fails'); sys.exit(1 if fails else 0)
