"""Checks the AI & ML path (content10.py): runs every lesson and drill, and every exam question that has code.
run='py' and 'torch' units execute (torch ones need PyTorch installed, else they are only compiled),
'compile' units are compiled, 'none' (Dockerfile, shell) are skipped. Needs numpy, pandas, scikit-learn, fastapi."""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content10

try:
    import torch  # noqa: F401
    HAVE_TORCH = True
except ImportError:
    HAVE_TORCH = False

fails = 0
work = tempfile.mkdtemp()
open(os.path.join(work, 'roads.csv'), 'w').write('road,potholes,km\nNH48,12,10\nSH27,3,4\n')


def run(code, label):
    global fails
    r = subprocess.run([sys.executable, '-c', code], cwd=work, capture_output=True, text=True, timeout=300)
    if r.returncode:
        fails += 1; print('FAIL', label, r.stderr.strip().splitlines()[-1][:300])
    return r.stdout


def comp(code, label):
    global fails
    try: compile(code, label, 'exec')
    except SyntaxError as e:
        fails += 1; print('FAIL compile', label, e)


for u in content10.AI:
    mode = u['run']
    if mode == 'torch' and not HAVE_TORCH: mode = 'compile'
    codes = [(u['code'], u['id'] + ' lesson')] + [(d['code'], '%s drill %d' % (u['id'], i)) for i, d in enumerate(u['drills'])]
    for code, label in codes:
        if mode in ('py', 'torch') and code.startswith('# pip install'): comp(code, label)   # needs a library not installed here
        elif mode in ('py', 'torch'):
            out = run(code, label)
            if label.endswith('lesson'): print(label, '→', out.strip().replace('\n', ' | ')[:160])
        elif mode == 'compile': comp(code, label)
    for k, q in enumerate(u['quiz']):
        if q['lang'] == 'py':
            got = run(q['code'], '%s quiz %d' % (u['id'], k)).strip()
            if got != q['opts'][q['a']]:
                fails += 1; print('FAIL quiz', u['id'], k, 'got', repr(got), 'want', repr(q['opts'][q['a']]))
print('torch' if HAVE_TORCH else 'no torch (torch units compiled only)', '·', len(content10.AI), 'units ·', fails, 'fails')
sys.exit(1 if fails else 0)
