# Code Chess verifier: python-chess checks every puzzle line (legal moves, forced mate, wrong candidates fail,
# explanations for wrong moves generated from the real position), and every model C++ answer is compiled into
# a harness that compares it with a reference implementation. Writes chess_out.json (required by content.py).
import json, os, re, subprocess, sys, tempfile
import chess
import content38
from content9 import compact

D = os.path.dirname(os.path.abspath(__file__))
fails = []


def forced(b, n):
    """Can White (to move) force checkmate within n moves?"""
    for m in list(b.legal_moves):
        b.push(m)
        if b.is_checkmate(): b.pop(); return True
        ok = False
        if n > 1 and not b.is_stalemate() and b.legal_moves.count():
            ok = all(_after(b, r, n - 1) for r in list(b.legal_moves))
        b.pop()
        if ok: return True
    return False


def _after(b, r, n):
    b.push(r); res = forced(b, n); b.pop(); return res


# ---- C++ tasks ----
for k, t in content38.TASKS.items():
    cs = compact(t['sol'])
    miss = [msg for rx, msg in t['checks'] if not re.search(rx, cs)]
    if miss: fails.append((k, 'model answer fails its rules', miss))
    if all(re.search(rx, compact('return 0;')) for rx, _ in t['checks']): fails.append((k, 'a trivial answer passes'))
    if '@@' not in t['code']: fails.append((k, 'no @@'))
    fn, test = t['harness']
    src = '#include <bits/stdc++.h>\nusing namespace std;\n' + fn % ('    ' + t['sol']) + '\nint main(){srand(7);' + test + 'puts("OK");return 0;}\n'
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, 'a.cpp'), 'w').write(src)
        c = subprocess.run(['g++', '-O1', '-o', os.path.join(d, 'a'), os.path.join(d, 'a.cpp')], capture_output=True, text=True)
        if c.returncode: fails.append((k, 'does not compile', c.stderr[:300])); continue
        r = subprocess.run([os.path.join(d, 'a')], capture_output=True, text=True, timeout=10)
        if r.stdout.strip() != 'OK': fails.append((k, 'wrong behaviour against the reference'))

# ---- tutorial data ----
for k, t in content38.TASKS.items():
    ex = content38.EXPLAIN.get(k)
    if not ex: fails.append((k, 'no tutorial explanation')); continue
    for piece, _ in ex['parts']:
        if piece not in t['sol']: fails.append((k, 'tutorial piece not in the model line', piece))
    sk = ex['skel']
    if sk.count('___') != len(ex['fill']): fails.append((k, 'blank count mismatch'))
    filled = sk
    for f in ex['fill']: filled = filled.replace('___', f, 1)
    if compact(filled) != compact(t['sol']): fails.append((k, 'filled blanks differ from the model line', filled))

# ---- puzzles ----
out = {}
for P in content38.PUZZLES:
    b = chess.Board(P['fen']); n = len(P['turns']); turns = []
    if not forced(b.copy(), n): fails.append((P['id'], 'not a forced mate in %d' % n))
    for ti, (cands, good, tasks, reply, why) in enumerate(P['turns']):
        left = n - ti
        for tk in tasks:
            if tk not in content38.TASKS: fails.append((P['id'], 'unknown task', tk))
        if good not in cands: fails.append((P['id'], 'correct move not among candidates'))
        wrong = {}
        for c in cands:
            try: m = b.parse_san(c)
            except ValueError: fails.append((P['id'], 'illegal candidate', c)); continue
            bb = b.copy(); bb.push(m)
            wins = bb.is_checkmate() or (left > 1 and not bb.is_stalemate() and all(_after(bb, r, left - 1) for r in list(bb.legal_moves)))
            if c == good and not wins: fails.append((P['id'], 'correct move does not force mate', c))
            if c != good:
                if wins: fails.append((P['id'], 'a wrong candidate also wins', c)); continue
                if bb.is_stalemate(): wrong[c] = 'Stalemate! Black has no legal move but is NOT in check, so the game is a draw. A mate must give check.'
                else:
                    esc = next(r for r in sorted(bb.legal_moves, key=lambda mv: not bb.is_capture(mv)) if not (left > 1 and _after(bb, r, left - 1)) and not (bb.copy().is_checkmate()))
                    san = bb.san(esc); bb2 = bb.copy(); bb2.push(esc)
                    if 'x' in san: wrong[c] = f'Black answers {san}, capturing your piece, and the attack is over.'
                    elif bb.is_check(): wrong[c] = f'It is check, but not mate: Black escapes with {san}.'
                    else: wrong[c] = f'No check and no trap: Black calmly plays {san} and there is no mate {"next move" if left == 1 else "in time"}.'
        m = b.parse_san(good); uci = m.uci(); b.push(m)
        if ti == n - 1:
            if not b.is_checkmate(): fails.append((P['id'], 'final move is not checkmate'))
            if reply: fails.append((P['id'], 'reply after mate'))
            turns.append({'uci': uci, 'reply': None, 'wrong': wrong})
        else:
            try: r = b.parse_san(reply)
            except Exception: fails.append((P['id'], 'illegal reply', reply)); break
            if not _after(b, r, left - 1): fails.append((P['id'], 'reply escapes the mate', reply))
            turns.append({'uci': uci, 'reply': r.uci(), 'replySan': reply, 'wrong': wrong}); b.push(r)
    out[P['id']] = turns

json.dump(out, open(os.path.join(D, 'chess_out.json'), 'w'), ensure_ascii=False, indent=0)
print(len(content38.TASKS), 'C++ tasks compiled and tested,', len(content38.PUZZLES), 'puzzles,', sum(len(P['turns']) for P in content38.PUZZLES), 'moves,', len(fails), 'fails')
for f in fails: print('FAIL', f)
for pid, ts in out.items():
    for t in ts:
        for c, w in t['wrong'].items(): print(' ', pid, c, '→', w)
sys.exit(1 if fails else 0)
