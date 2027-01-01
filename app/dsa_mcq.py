"""Builds 4 explained multiple-choice questions per DSA challenge from data that is already verified:
the pattern, the complexity, the real dry run, and the tested solution code."""
import random, re

KW = set('''if elif else for while in of not and or return def class import from as is None True False lambda pass break continue
function const let var new this null undefined true false typeof static int long boolean char double void public private final
String List Map Set Integer auto bool struct nullptr size_t unsigned template typename vector string const'''.split())
TIMES = ['O(1)', 'O(log n)', 'O(n)', 'O(n log n)', 'O(n²)', 'O(2ⁿ)', 'O(n · m)', 'O(V + E)']


def time_of(cx):
    m = re.match(r'\s*(.*?)\s+time', cx)
    t = (m.group(1) if m else cx.split(',')[0]).strip().rstrip('.')
    t = re.split(r'\s+(?:for|per|with|where|if)\b', t)[0].strip()
    return t if t.startswith('O(') or t.startswith('Amortised') or t.startswith('Exponential') else cx.split(',')[0].strip().rstrip('.')


def shuffle_opts(rng, right, wrong):
    opts = [right] + wrong[:3]
    rng.shuffle(opts)
    return opts, opts.index(right)


def pick_token_q(rng, code, lang):
    lines = code.split('\n')
    cands = []
    for i, l in enumerate(lines):
        t = l.strip()
        if not t or re.match(r'^(def |function |static |public |class |import |from |#|//|[{}()\];]*$)', t): continue
        if lang == 'cpp' and not l[:1].isspace(): continue   # C++: top-level lines are signatures, structs and globals
        toks = [m for m in re.finditer(r'[A-Za-z_]\w*|\d+|\+\+|--|\+=|-=|==|!=|<=|>=|[+\-*/%<>]', re.sub(r'"[^"]*"|\'[^\']*\'', lambda x: ' ' * len(x.group()), l))]
        toks = [m for m in toks if m.group() not in KW and len(m.group()) >= 1]
        if len(toks) >= 2: cands.append((i, toks))
    if not cands: return None
    i, toks = rng.choice(cands)
    m = toks[len(toks) // 2]
    tok = m.group()
    pool = {x for _, ts in cands for x in (t.group() for t in ts)} - {tok}
    same = [x for x in pool if (x[0].isalpha() or x[0] == '_') == (tok[0].isalpha() or tok[0] == '_')]
    if len(same) < 3: same += [x for x in ['i', 'n', '0', '1', '+', '-', '<', 'len', 'max', 'min'] if x != tok and x not in same]
    rng.shuffle(same)
    line = lines[i]
    shown = line[:m.start()] + '____' + line[m.end():]
    ctx = '\n'.join(lines[max(0, i - 2):i] + [shown] + lines[i + 1:i + 2])
    return tok, same[:3], ctx


def build(pats, story):
    names = [p['name'] for p in pats]
    pool = sorted({time_of(q['cx']) for p in pats for q in p['qs']})
    byid = {p['id']: p['name'] for p in pats}
    core_names = [p['name'] for p in pats if p['group'] not in ('Advanced arena', 'TCS NQT')]
    for p in pats:
        stance = story.CH[p['id']][2]
        for q in p['qs']:
            rng = random.Random(q['id'])
            boss = story.BOSS[q['id']][0]
            mc = []
            # 1. which pattern (or which combination of patterns for arena problems)
            if q.get('uses'):
                right = ' + '.join(byid[u] for u in q['uses'])
                core = [x for x in byid if x not in q['uses'] and x not in ('sum', 'duo', 'trap', 'nqt')]
                wrong = []
                while len(wrong) < 3:
                    pick = rng.sample(core, len(q['uses']))
                    w = ' + '.join(byid[u] for u in pick)
                    if w not in wrong: wrong.append(w)
                o, a = shuffle_opts(rng, right, wrong)
                mc.append({'k': 'pat', 'q': 'Which stance%s defeat%s %s?' % ('s' if len(q['uses']) > 1 else '', '' if len(q['uses']) > 1 else 's', boss), 'o': o, 'a': a,
                           'e': 'It needs %s. %s' % (right, q['simple'])})
            else:
                wrong = [n for n in names if n != p['name'] and n in core_names]
                rng.shuffle(wrong)
                o, a = shuffle_opts(rng, p['name'], wrong)
                mc.append({'k': 'pat', 'q': 'Which stance defeats %s? (Which pattern fits this problem?)' % boss, 'o': o, 'a': a,
                           'e': 'The %s (%s). Clue: %s. %s' % (stance, p['name'], p['signals'][0], q['simple'])})
            # 2. complexity
            t = time_of(q['cx'])
            base = [x for x in TIMES if x != t]
            odd = [x for x in pool if x != t and x not in TIMES]
            rng.shuffle(base); rng.shuffle(odd)
            wrong = (odd[:2] + base[:1]) if t not in TIMES else (base[:2] + odd[:1])
            rng.shuffle(wrong)
            o, a = shuffle_opts(rng, t, wrong)
            mc.append({'k': 'cx', 'q': 'How fast is the best solution (time)?', 'o': o, 'a': a,
                       'e': q['cx'] + ' ' + q['explain'].split('. ')[0].rstrip('.') + '.'})
            # 3. dry run value
            d = q['dry']
            steps = [s for s in d['steps'] if s['ch']]
            if len(steps) >= 2:
                k = min(len(steps) - 1, max(1, len(steps) // 2))
                s = steps[k]
                var, val = s['ch'][0]
                others = []
                for st in d['steps']:
                    for v2, x in st['ch']:
                        if x != val and x not in others: others.append(x)
                rng.shuffle(others)
                fill = [x for x in ['0', '1', '-1', 'None', '[]', 'True', 'False', '2'] if x != val and x not in others]
                o, a = shuffle_opts(rng, val, (others + fill)[:3])
                trail = ' → '.join('%s = %s' % (st['ch'][0][0], st['ch'][0][1]) for st in steps[:k + 1])
                mc.append({'q': 'Dry run with %s. Right after the line  %s  runs (step %d), what is %s?' % (d['input'], s['line'], k + 1, var),
                           'o': o, 'a': a, 'e': 'Trace: %s. So %s = %s.' % (trail, var, val), 'k': 'dry', 'step': k, 'var': var})
            # 4. missing token, per language
            per = {}
            for lang in ('py', 'js', 'java', 'cpp'):
                r = pick_token_q(random.Random(q['id'] + lang), q['sol'][lang], lang)
                if not r: continue
                tok, wrong, ctx = r
                o, a = shuffle_opts(random.Random(q['id'] + lang + 'o'), tok, wrong)
                per[lang] = {'k': 'tok', 'tok': tok, 'full': ctx.replace('____', tok, 1), 'q': 'Which token completes the solution?', 'code': ctx, 'o': o, 'a': a,
                             'e': 'The tested solution uses %s here. %s' % (tok, q['simple'])}
            q['mcq'] = mc
            q['mcqCode'] = per
            q['boss'] = list(story.BOSS[q['id']])
        p['chapter'] = list(story.CH[p['id']])
