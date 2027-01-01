"""Builds a dry run for each DSA challenge by really running the Python solution on a small example and
recording how the variables change, step by step."""
import json, re, sys
from dsa_kit import PY_H

MAX_STEPS = 14


PIN = {'dp1a': 3, 'trie2': 2, 'trie1': 1, 'bt2': 1, 'dj3': 1, 'dp1c': 3, 'bt3': 3}


def pick_test(q):
    tests = q['tests']
    if q['id'] in PIN: return tests[PIN[q['id']]]
    def size(t): return len(json.dumps(t[0]))
    def trivial(t): return t[1] in ([], 0, -1, None, '', False) or any(a in ([], '') for a in t[0])
    first = tests[0]
    if size(first) <= 70 and not trivial(first): return first
    good = [t for t in tests if not trivial(t)] or tests
    return min(good, key=size)


def trace(q):
    g = {}
    exec(PY_H, g)
    ListNode, TreeNode = g['ListNode'], g['TreeNode']

    def rep(v, depth=0):
        if isinstance(v, ListNode):
            out, seen, n = [], set(), v
            while n and id(n) not in seen and len(out) < 8:
                seen.add(id(n)); out.append(str(n.val)); n = n.next
            return '→'.join(out) + ('→…' if n else '')
        if isinstance(v, TreeNode): return 'node %s' % v.val
        if v is None: return 'None'
        if isinstance(v, bool): return str(v)
        if isinstance(v, float) and v in (float('inf'), float('-inf')): return '∞' if v > 0 else '−∞'
        if isinstance(v, (set, frozenset)):
            items = sorted(v, key=lambda x: (str(type(x)), x if not isinstance(x, tuple) else str(x)))
            s = '{' + ', '.join(rep(x, depth + 1) for x in items) + '}'
        elif isinstance(v, dict):
            s = '{' + ', '.join('%s: %s' % (rep(k, depth + 1), rep(x, depth + 1)) for k, x in v.items()) + '}'
        elif type(v).__name__ == 'deque':
            s = 'queue[' + ', '.join(rep(x, depth + 1) for x in v) + ']'
        elif isinstance(v, (list, tuple)):
            o, c = ('[', ']') if isinstance(v, list) else ('(', ')')
            s = o + ', '.join(rep(x, depth + 1) for x in v) + c
        elif isinstance(v, str): s = repr(v)
        else: s = str(v)
        return s if len(s) <= 46 else s[:44] + '…' + s[-1]

    src = q['sol']['py']
    lines = src.split('\n')
    code = compile(src, '<sol>', 'exec')
    exec(code, g)
    name = re.search(r'^def (\w+)', src, re.M).group(1)
    test = pick_test(q)
    args = json.loads(json.dumps(test[0]))
    conv = {'ListNode': g['_mk'], 'TreeNode': g['_tree']}
    args = [conv[t](a) if t in conv else a for a, t in zip(args, q['types'])]

    steps, state, total, last = [], {}, [0], ['']
    def snap(frame):
        return {k: rep(v) for k, v in frame.f_locals.items()
                if not k.startswith('_') and not callable(v) and type(v).__name__ != 'module'}

    def local(frame, event, arg):
        key = id(frame)
        prev_line, prev = state.get(key, (None, {}))
        if event in ('line', 'return'):
            now = snap(frame)
            ch = [(k, v) for k, v in now.items() if prev.get(k) != v]
            if prev_line is not None and ch:
                total[0] += 1
                if len(steps) < MAX_STEPS:
                    who = '' if frame.f_code.co_name == name else frame.f_code.co_name
                    steps.append({'line': lines[prev_line - 1].strip(), 'fn': who, 'ch': [[k, v] for k, v in ch]})
            state[key] = (frame.f_lineno, now)
            if event == 'return' and frame.f_code.co_name == name:
                last[0] = lines[frame.f_lineno - 1].strip()
        return local

    def glob(frame, event, arg):
        if frame.f_code.co_filename == '<sol>' and not frame.f_code.co_name.startswith('<') and event == 'call':
            state[id(frame)] = (None, {})
            return local
        return None

    sys.settrace(glob)
    try:
        result = g[name](*args)
    finally:
        sys.settrace(None)
    shown_in = ', '.join('%s = %s' % (p, json.dumps(a) if t not in conv else rep(conv[t](a)))
                         for p, a, t in zip(re.search(r'^def \w+\(([^)]*)\)', src, re.M).group(1).replace(' ', '').split(','), test[0], q['types']))
    return {'last': last[0], 'input': shown_in, 'steps': steps, 'more': max(0, total[0] - len(steps)),
            'result': json.dumps(g['_out'](result)) if not (result is None and q['ret'] in ('ListNode', 'TreeNode')) else '[]'}


if __name__ == '__main__':
    import dsa1, dsa2, dsa3
    pats = dsa1.PATTERNS + dsa2.PATTERNS + dsa3.PATTERNS
    for p in pats:
        for q in p['qs']:
            t = trace(q)
            print('==', q['id'], t['input'], '->', t['result'], '| steps', len(t['steps']), '+', t['more'])
    t = trace(pats[0]['qs'][1])
    for s in t['steps']: print(s)
