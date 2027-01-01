# Concept puzzles verifier: runs the JS generators (puzzles.js) under Node with a fixed seed, then checks every
# instance with INDEPENDENT Python code: seating/grid clues are re-parsed from their text and brute-forced
# (exactly one solution, equal to the generator's), simulator answers are recomputed from the raw inputs.
import ipaddress, json, re, subprocess, sys, os
from itertools import permutations

D = os.path.dirname(os.path.abspath(__file__))
dump = r'''
const P = require(process.argv[1]);
let seed = 20261229; P.PZ_RNG.r = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
const out = [];
for (const T of P.PZ_TYPES) for (let i = 0; i < (['seat','circle','grid'].includes(T.id) ? 60 : 300); i++) {
  const x = T.gen(); out.push({type: T.id, m: x.m, steps: x.steps.map(s => ({q: s.q, kind: s.kind, ans: s.ans, opts: s.opts, tol: s.tol}))});
}
console.log(JSON.stringify(out));
'''
data = json.loads(subprocess.run(['node', '-e', dump, os.path.join(D, 'puzzles.js')], capture_output=True, text=True, check=True).stdout)
fails = []


def F(i, msg):
    fails.append((data[i]['type'], i, msg))


# ---------- seating / grid clue parsers ----------
def lin_pred(c, n):
    pats = [
        (r'^(\w+) sits at one of the two ends\.$', lambda x: lambda p: p[x] in (0, n - 1)),
        (r'^(\w+) sits at the extreme left end\.$', lambda x: lambda p: p[x] == 0),
        (r'^(\w+) sits at the extreme right end\.$', lambda x: lambda p: p[x] == n - 1),
        (r'^(\w+) does not sit at either end\.$', lambda x: lambda p: 0 < p[x] < n - 1),
        (r'^(\w+) sits exactly in the middle of the row\.$', lambda x: lambda p: p[x] == (n - 1) // 2),
        (r'^(\w+) sits immediately to the left of (\w+)\.$', lambda x, y: lambda p: p[x] == p[y] - 1),
        (r'^(\w+) sits second to the right of (\w+)\.$', lambda x, y: lambda p: p[x] == p[y] + 2),
        (r'^(\w+) sits somewhere to the left of (\w+)\.$', lambda x, y: lambda p: p[x] < p[y]),
        (r'^(\w+) and (\w+) sit next to each other\.$', lambda x, y: lambda p: abs(p[x] - p[y]) == 1),
        (r'^(\w+) does not sit next to (\w+)\.$', lambda x, y: lambda p: abs(p[x] - p[y]) > 1),
        (r'^Exactly (\d+) (?:person sits|people sit) between (\w+) and (\w+)\.$', lambda k, x, y: lambda p: abs(p[x] - p[y]) - 1 == int(k)),
    ]
    for rx, mk in pats:
        m = re.match(rx, c)
        if m: return mk(*m.groups())
    raise ValueError('unparsed clue: ' + c)


def circ_pred(c, n=6):
    md = lambda v: v % n
    pats = [
        (r'^(\w+) sits immediately to the left of (\w+)\.$', lambda x, y: lambda p: p[x] == md(p[y] + 1)),   # facing centre: left = clockwise
        (r'^(\w+) sits immediately to the right of (\w+)\.$', lambda x, y: lambda p: p[x] == md(p[y] - 1)),
        (r'^(\w+) sits second to the left of (\w+)\.$', lambda x, y: lambda p: p[x] == md(p[y] + 2)),
        (r'^(\w+) sits opposite (\w+)\.$', lambda x, y: lambda p: p[x] == md(p[y] + 3)),
        (r'^(\w+) is not a neighbour of (\w+)\.$', lambda x, y: lambda p: md(p[x] - p[y]) not in (1, n - 1)),
        (r'^(\w+) sits between (\w+) and (\w+)\.$', lambda x, y, z: lambda p: {md(p[x] + 1), md(p[x] - 1)} == {p[y], p[z]}),
    ]
    for rx, mk in pats:
        m = re.match(rx, c)
        if m: return mk(*m.groups())
    raise ValueError('unparsed clue: ' + c)


def grid_pred(c, people):
    pats = [
        (r'^The person who lives in (\w+) does not code in (\w+)\.$', lambda C, L: lambda s: s['l'][s['c'].index(C)] != L),
        (r'^The person who lives in (\w+) codes in (\w+)\.$', lambda C, L: lambda s: s['l'][s['c'].index(C)] == L),
        (r'^(\w+) does not live in (\w+)\.$', lambda P_, C: lambda s: s['c'][people.index(P_)] != C),
        (r'^(\w+) lives in (\w+)\.$', lambda P_, C: lambda s: s['c'][people.index(P_)] == C),
        (r'^(\w+) does not code in (\w+)\.$', lambda P_, L: lambda s: s['l'][people.index(P_)] != L),
        (r'^(\w+) codes in (\w+)\.$', lambda P_, L: lambda s: s['l'][people.index(P_)] == L),
    ]
    for rx, mk in pats:
        m = re.match(rx, c)
        if m: return mk(*m.groups())
    raise ValueError('unparsed clue: ' + c)


# ---------- reference simulators ----------
def page_ref(alg, refs, F_=3):
    fr, loaded, last, res, faults = [], {}, {}, [], 0
    for t, p in enumerate(refs):
        if p in fr: res.append('Hit')
        elif len(fr) < F_: fr.append(p); loaded[p] = t; faults += 1; res.append('Miss (fill an empty frame)')
        else:
            if alg == 'FIFO': v = min(fr, key=lambda q: loaded[q])
            elif alg == 'LRU': v = min(fr, key=lambda q: last[q])
            else:
                nxt = lambda q: next((k for k in range(t + 1, len(refs)) if refs[k] == q), 10 ** 9)
                v = max(fr, key=lambda q: (nxt(q), -loaded[q]))
            fr[fr.index(v)] = p; loaded[p] = t; faults += 1; res.append('Miss, replace %d' % v)
        last[p] = t
    return res, faults


def sched_ref(alg, ps, q=2):
    n = len(ps); rem = [p['bt'] for p in ps]; ct = [0] * n; t = 0
    if alg == 'RR':
        order = sorted(range(n), key=lambda i: (ps[i]['at'], i)); queue = []; k = 0
        def admit(u):
            nonlocal k
            while k < n and ps[order[k]]['at'] <= u: queue.append(order[k]); k += 1
        admit(t)
        while any(rem):
            if not queue: t = ps[order[k]]['at']; admit(t); continue
            i = queue.pop(0); run = min(q, rem[i]); t += run; rem[i] -= run; admit(t)
            if rem[i]: queue.append(i)
            else: ct[i] = t
    else:
        while any(rem):
            ready = [i for i in range(n) if rem[i] and ps[i]['at'] <= t]
            if not ready: t = min(ps[i]['at'] for i in range(n) if rem[i]); continue
            key = {'FCFS': lambda i: ps[i]['at'], 'SJF': lambda i: ps[i]['bt'], 'SRTF': lambda i: rem[i]}[alg]
            i = min(ready, key=lambda i: (key(i), ps[i]['at'], i))
            run = 1 if alg == 'SRTF' else rem[i]; t += run; rem[i] -= run
            if not rem[i]: ct[i] = t
    wt = [ct[i] - ps[i]['at'] - ps[i]['bt'] for i in range(n)]
    return ct, round(sum(wt) / n, 2)


def heap_push(h, x, mn):
    h = h + [x]; i = len(h) - 1
    while i > 0:
        pa = (i - 1) // 2
        if (h[i] < h[pa]) if mn else (h[i] > h[pa]): h[i], h[pa] = h[pa], h[i]; i = pa
        else: break
    return h


def heap_pop(h, mn):
    h = h[:]; last = h.pop()
    if not h: return h
    h[0] = last; i = 0
    better = (lambda a, b: a < b) if mn else (lambda a, b: a > b)
    while True:
        l, r, m = 2 * i + 1, 2 * i + 2, i
        if l < len(h) and better(h[l], h[m]): m = l
        if r < len(h) and better(h[r], h[m]): m = r
        if m == i: break
        h[i], h[m] = h[m], h[i]; i = m
    return h


LANGS = {"strings with an even number of a's": lambda s: s.count('a') % 2 == 0, 'strings that end with ab': lambda s: s.endswith('ab'),
         'strings that contain aa': lambda s: 'aa' in s, "strings whose number of b's is divisible by 3": lambda s: s.count('b') % 3 == 0,
         'strings that start with b': lambda s: s.startswith('b'), 'strings that do not contain bb': lambda s: 'bb' not in s}

for i, x in enumerate(data):
    T, m, st = x['type'], x['m'], x['steps']
    try:
        if T == 'seat':
            sol, n = m['sol'], len(m['sol'])
            preds = [lin_pred(c, n) for c in m['clues']]
            sols = [p for p in permutations(sol) if all(f({nm: k for k, nm in enumerate(p)}) for f in preds)]
            if sols != [tuple(sol)] and len(sols) != 1: F(i, 'not exactly one solution: %d' % len(sols))
            if len(sols) == 1 and list(sols[0]) != sol: F(i, 'unique solution differs from generator')
            for k in range(n):
                if st[k]['ans'] != sol[k]: F(i, 'seat step answer')
            q = st[n]['q']; pos = {nm: k for k, nm in enumerate(sol)}
            mm = re.match(r'Who sits immediately to the right of (\w+)\?', q)
            if mm and st[n]['ans'] != sol[pos[mm.group(1)] + 1]: F(i, 'right-of answer')
            mm = re.match(r'How many people sit between (\w+) and (\w+)\?', q)
            if mm and st[n]['ans'] != abs(pos[mm.group(1)] - pos[mm.group(2)]) - 1: F(i, 'between answer')
        elif T == 'circle':
            sol = m['sol']; preds = [circ_pred(c) for c in m['clues']]
            sols = [(sol[0],) + p for p in permutations(sol[1:]) if all(f({nm: k for k, nm in enumerate((sol[0],) + p)}) for f in preds)]
            if len(sols) != 1 or list(sols[0]) != sol: F(i, 'circle: %d solutions' % len(sols))
            for k in range(1, 6):
                if st[k - 1]['ans'] != sol[k]: F(i, 'circle seat answer')
            q = st[5]['q']; pos = {nm: k for k, nm in enumerate(sol)}
            mm = re.match(r'Who sits opposite (\w+)\?', q)
            if mm and st[5]['ans'] != sol[(pos[mm.group(1)] + 3) % 6]: F(i, 'opposite answer')
            mm = re.match(r'Who sits immediately to the right of (\w+)\?', q)
            if mm and st[5]['ans'] != sol[(pos[mm.group(1)] - 1) % 6]: F(i, 'circle right answer')
        elif T == 'grid':
            people, cities, langs = m['people'], ['Pune', 'Delhi', 'Chennai', 'Kolkata'], ['C', 'Java', 'Python', 'Go']
            preds = [grid_pred(c, people) for c in m['clues']]
            sols = [(c, l) for c in permutations(cities) for l in permutations(langs) if all(f({'c': list(c), 'l': list(l)}) for f in preds)]
            if len(sols) != 1 or list(sols[0][0]) != m['sc'] or list(sols[0][1]) != m['sl']: F(i, 'grid: %d solutions' % len(sols))
            for k, p in enumerate(people):
                if st[2 * k]['ans'] != m['sc'][k] or st[2 * k + 1]['ans'] != m['sl'][k]: F(i, 'grid answers')
            L = re.match(r'Who codes in (\w+)\?', st[-1]['q']).group(1)
            if st[-1]['ans'] != people[m['sl'].index(L)]: F(i, 'grid final')
        elif T == 'page':
            res, faults = page_ref(m['alg'], m['refs'])
            if [s['ans'] for s in st[:-1]] != res: F(i, 'page steps %s %s' % (m, res))
            if st[-1]['ans'] != faults: F(i, 'page faults')
            for s in st[:-1]:
                if s['ans'] not in s['opts']: F(i, 'answer not among options')
        elif T == 'sched':
            ct, awt = sched_ref(m['alg'], m['ps'])
            if [s['ans'] for s in st[:4]] != ct: F(i, 'sched CT %s %s %s' % (m, ct, [s['ans'] for s in st[:4]]))
            if abs(st[4]['ans'] - awt) > 0.001: F(i, 'sched AWT')
        elif T == 'cache':
            A, c, b, w, addr = m['A'], m['c'], m['b'], m['ways'], m['addr']
            lines = 2 ** (c - b); sets = 1 if w == 0 else lines // w; idx = sets.bit_length() - 1
            exp = [b, idx, A - idx - b] + ([(addr >> b) % sets] if sets > 1 else [])
            if [s['ans'] for s in st] != exp: F(i, 'cache %s %s' % (m, exp))
        elif T == 'dfa':
            s = m['s']; lang = st[-1]['ans']; acc = LANGS[lang](s)
            if st[-2]['ans'] != ('Accepted' if acc else 'Rejected'): F(i, 'dfa acceptance for %s (%s)' % (s, lang))
            if len(st) != len(s) + 2: F(i, 'dfa step count')
        elif T == 'subnet':
            net = ipaddress.ip_network('%s/%d' % (ipaddress.ip_address(m['ip']), m['p']), strict=False)
            exp = [str(net.netmask), str(net.network_address), str(net.broadcast_address), net.num_addresses - 2]
            if [s['ans'] for s in st] != exp: F(i, 'subnet %s %s' % (exp, [s['ans'] for s in st]))
        elif T == 'heap':
            h = []; exp = []
            for v in m['xs']: h = heap_push(h, v, m['min']); exp.append(' '.join(map(str, h)))
            exp.append(' '.join(map(str, heap_pop(h, m['min']))))
            if [s['ans'] for s in st] != exp: F(i, 'heap')
        elif T == 'serial':
            ops = m['sched']; E = set()
            for a in range(len(ops)):
                for b2 in range(a + 1, len(ops)):
                    u, v = ops[a], ops[b2]
                    if u['t'] != v['t'] and u['x'] == v['x'] and 'W' in (u['op'], v['op']): E.add('T%d→T%d' % (u['t'], v['t']))
            if sorted(st[0]['ans']) != sorted(E): F(i, 'serial edges')
            orders = [' → '.join('T%d' % t for t in o) for o in permutations([1, 2, 3])
                      if all(o.index(int(e[1])) < o.index(int(e[-1])) for e in E)]
            if st[1]['ans'] != ('Yes' if orders else 'No'): F(i, 'serial yes/no')
            if orders and sorted(st[2]['ans']) != sorted(orders): F(i, 'serial orders')
        elif T == 'tcp':
            cw, th, w = 1, m['ss'], []
            for k in range(1, 11):
                w.append(cw)
                if k == m['timeoutAt']: th = max(1, cw // 2); cw = 1
                elif cw < th: cw = min(2 * cw, th)
                else: cw += 1
            if [s['ans'] for s in st] != w: F(i, 'tcp')
        elif T == 'banker':
            al, mx, av = m['alloc'], m['max'], m['avail']; need = [[mx[i][j] - al[i][j] for j in range(3)] for i in range(4)]
            for i in range(4):
                if st[i]['ans'] != ' '.join(map(str, need[i])): F(i, 'banker need')
            safe = []
            for o in permutations(range(4)):
                w = av[:]; ok = True
                for i2 in o:
                    if all(need[i2][j] <= w[j] for j in range(3)): w = [w[j] + al[i2][j] for j in range(3)]
                    else: ok = False; break
                if ok: safe.append(' → '.join('P%d' % k for k in o))
            if st[4]['ans'] != ('Safe' if safe else 'Unsafe'): F(i, 'banker safe')
            if safe:
                good = [o for o in st[5]['opts'] if o in safe]
                if sorted(st[5]['ans']) != sorted(good) or not good: F(i, 'banker sequence')
        elif T == 'disk':
            alg, head, reqs = m['alg'], m['head'], m['reqs']
            if alg == 'FCFS': order = reqs[:]
            elif alg == 'SSTF':
                order, pos, left = [], head, reqs[:]
                while left:
                    nx = min(left, key=lambda c: (abs(c - pos), c)); order.append(nx); left.remove(nx); pos = nx
            else: order = sorted(c for c in reqs if c >= head) + sorted((c for c in reqs if c < head), reverse=True)
            path = [head] + order
            if alg == 'SCAN' and any(c < head for c in reqs):
                ups = [c for c in order if c >= head]; path = [head] + ups + ([199] if (ups[-1] if ups else head) != 199 else []) + [c for c in order if c < head]
            dist = sum(abs(path[k + 1] - path[k]) for k in range(len(path) - 1))
            if [int(x['ans']) for x in st[:-1]] != order: F(i, 'disk order %s' % m)
            if st[-1]['ans'] != dist: F(i, 'disk distance %s %s %s' % (m, dist, st[-1]['ans']))
        elif T == 'paging':
            L, off, fr, la = m['L'], m['off'], m['frames'], m['la']
            exp = [off, L - off, la >> off, la % (1 << off), fr[la >> off] * (1 << off) + la % (1 << off)]
            if [x['ans'] for x in st] != exp: F(i, 'paging')
        elif T == 'capacity':
            q = round(m['dau'] * m['rpu'] / 86400); pk = q * m['peak']; tb = m['dau'] * m['rpu'] * m['wr'] * m['kb'] * 1e3 * m['days'] / 1e12
            if abs(st[0]['ans'] - q) > 1 or st[1]['ans'] != pk or abs(st[2]['ans'] - tb) > 0.06: F(i, 'capacity %s' % m)
        elif T == 'ring':
            pos, hs, names = m['pos'], m['keys'], ['S1', 'S2', 'S3', 'S4']
            own = lambda h, ps: next((names[k] for k, p_ in ps if p_ >= h), names[ps[0][0]])
            allp = list(enumerate(pos)); rest = [(k, p_) for k, p_ in allp if k != m['gone']]
            for k, h in enumerate(hs):
                if st[k]['ans'] != own(h, allp): F(i, 'ring owner')
            moved = sorted('key%d' % (k + 1) for k, h in enumerate(hs) if own(h, allp) == names[m['gone']])
            if st[5]['ans'] != moved: F(i, 'ring moved')
        elif T == 'token':
            tok, last, res = m['cap'], 0, []
            for t in m['times']:
                tok = min(m['cap'], tok + m['rate'] * (t - last)); last = t
                if tok >= 1 - 1e-9: tok -= 1; res.append('Allowed')
                else: res.append('Rejected (429)')
            if [x['ans'] for x in st[:-1]] != res or st[-1]['ans'] != res.count('Rejected (429)'): F(i, 'token')
        for s in st:
            if s['kind'] == 'choice':
                ok = s['ans'] if isinstance(s['ans'], list) else [s['ans']]
                if not all(a in s['opts'] for a in ok): F(i, 'choice answer not among options: %s' % s['q'][:50])
    except Exception as ex:
        F(i, 'error: %r' % ex)

counts = {}
for x in data: counts[x['type']] = counts.get(x['type'], 0) + 1
print(len(data), 'puzzle instances checked', counts, '|', len(fails), 'fails')
for f in fails[:15]: print('FAIL', f)
sys.exit(1 if fails else 0)
