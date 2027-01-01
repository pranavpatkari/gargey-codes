# 🎓 Output Lab technical explanations: every program has one, every listed term exists in the glossary and appears in
# the text (so the app can highlight it), and every glossary term is used by at least one program.
import json, os, re, sys
import content41, content32
ids = [p['id'] for p in content32.PUZ]
fails = []
for i in ids:
    if i not in content41.TECH: fails.append(('no technical explanation', i))
for i, (txt, terms) in content41.TECH.items():
    if i not in ids: fails.append(('unknown program', i))
    if not terms: fails.append(('no terms', i))
    for t in terms:
        if t not in content41.GLOSS: fails.append(('term not in glossary', i, t))
        elif t.lower() not in txt.lower(): fails.append(('term not in text', i, t))
used = {t for _, ts in content41.TECH.values() for t in ts}
for t in content41.GLOSS:
    if t not in used: fails.append(('glossary term never used', t))
print(len(content41.TECH), 'technical explanations,', len(content41.GLOSS), 'glossary terms,', sum(len(ts) for _, ts in content41.TECH.values()), 'term links,', len(fails), 'fails')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
