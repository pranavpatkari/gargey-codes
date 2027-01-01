# 📖 Build Gargey Codes notes + 🏛️ system design: every level 1–8 has notes and a diagram; in every diagram each arrow
# joins two existing boxes, every box lies inside the drawing, no two boxes overlap, and each box's text fits in at most
# the number of lines its height allows (the app wraps at ~6.3 px per character, 13 px per line, 11 px font).
import sys, content44, content45
fails = []
def wrap(t, w):
    per = max(1, int((w - 10) / 6.3)); lines, cur = [], ''
    for word in t.split():
        if len(cur) + len(word) + (1 if cur else 0) <= per: cur = (cur + ' ' + word).strip()
        else: lines.append(cur); cur = word
    lines.append(cur); return lines
def check(tag, g):
    ids = {b['id'] for b in g['boxes']}
    if len(ids) != len(g['boxes']): fails.append((tag, 'duplicate box id'))
    for b in g['boxes']:
        if b['x'] < 0 or b['y'] < 0 or b['x'] + b['w'] > g['w'] or b['y'] + b['h'] > g['h']: fails.append((tag, 'box outside drawing', b['id']))
        if len(wrap(b['t'], b['w'])) > max(1, int((b['h'] - 6) / 13)): fails.append((tag, 'text does not fit', b['id'], b['t']))
    bs = g['boxes']
    for i in range(len(bs)):
        for j in range(i + 1, len(bs)):
            a, c = bs[i], bs[j]
            if a['x'] < c['x'] + c['w'] and c['x'] < a['x'] + a['w'] and a['y'] < c['y'] + c['h'] and c['y'] < a['y'] + a['h']: fails.append((tag, 'boxes overlap', a['id'], c['id']))
    B = {b['id']: b for b in g['boxes']}
    for f, t, l in g['arrows']:
        if f not in ids or t not in ids: fails.append((tag, 'arrow to unknown box', f, t)); continue
        if not l: continue
        a, c = B[f], B[t]; cx = lambda q: q['x'] + q['w'] / 2; cy = lambda q: q['y'] + q['h'] / 2
        if c['y'] >= a['y'] + a['h']: x1, y1, x2, y2 = cx(a), a['y'] + a['h'], cx(c), c['y']
        elif a['y'] >= c['y'] + c['h']: x1, y1, x2, y2 = cx(a), a['y'], cx(c), c['y'] + c['h']
        elif c['x'] >= a['x'] + a['w']: x1, y1, x2, y2 = a['x'] + a['w'], cy(a), c['x'], cy(c)
        else: x1, y1, x2, y2 = a['x'], cy(a), c['x'] + c['w'], cy(c)
        curved = a['y'] >= c['y'] + c['h'] and abs(cx(a) - cx(c)) < 12
        if curved: x1, x2 = a['x'] + a['w'], c['x'] + c['w']; mx = min(g['w'] - 30, max(x1, x2) + 30)
        else: mx = (x1 + x2) / 2
        my = (y1 + y2) / 2; tw = len(l) * 5.4 + 8
        L = {'x': mx - tw / 2, 'y': my - 8, 'w': tw, 'h': 15}
        for q in g['boxes']:
            if L['x'] < q['x'] + q['w'] and q['x'] < L['x'] + L['w'] and L['y'] < q['y'] + q['h'] and q['y'] < L['y'] + L['h']: fails.append((tag, 'arrow label covers a box', l, q['id']))
        if L['x'] < 0 or L['x'] + L['w'] > g['w']: fails.append((tag, 'arrow label outside drawing', l))
    if not g['cap']: fails.append((tag, 'no caption'))
for lv, *_ in content44.LEVELS:
    L = content45.LEVEL_NOTES.get(lv)
    if not L: fails.append(('level', lv, 'no notes')); continue
    if len(L['notes']) < 3: fails.append(('level', lv, 'fewer than 3 note sections'))
    check(f'level {lv}', L['diagram'])
for t, g, notes in content45.SYSDESIGN:
    check(t, g)
    if not notes: fails.append((t, 'no notes'))
n_d = len(content45.LEVEL_NOTES) + len(content45.SYSDESIGN)
print(len(content45.LEVEL_NOTES), 'level notes,', len(content45.SYSDESIGN), 'system-design topics,', n_d, 'diagrams checked,', len(fails), 'fails')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
