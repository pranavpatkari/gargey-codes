"""Helpers for the Python / C++ / Java language switch (v1.25).

Content keeps Python as the base. For C++ and Java it registers:
  PROG[(item_id, lang)] = full program text        (tarot cards, story chapters, level programs)
  CHOICE[(chapter_id, lang)] = [code for each story choice]
  STEP[(step_id, lang)] = dict of fields that replace the Python step's fields for that language
                          (code, sol, checks, task, why, opts, a, e, q, title, context, alts, wrong)
verify13.py compiles and runs all of it."""

PROG, CHOICE, STEP = {}, {}, {}
HDR = '#include <bits/stdc++.h>\nusing namespace std;\n'


def ind(text, n):
    return '\n'.join((' ' * n + l) if l.strip() else l for l in text.strip('\n').split('\n'))


def cpp(*parts):
    return HDR + '\n' + '\n\n'.join(p.strip('\n') for p in parts if p.strip())


def cmain(body):
    return 'int main() {\n' + ind(body, 4) + '\n}'


def java(body, main):
    b = ('\n' + ind(body, 4) + '\n') if body.strip() else ''
    return ('import java.util.*;\n\npublic class Main {' + b + '\n    public static void main(String[] args) {\n'
            + ind(main, 8) + '\n    }\n}')


def prog(id, lang, src):
    PROG[(id, lang)] = src


def step(id, lang, **f):
    if 'checks' in f:
        f['checks'] = [{'re': r, 'msg': m} for r, m in f['checks']]
    f.setdefault('alts', [])
    f.setdefault('wrong', [])
    STEP[(id, lang)] = {**STEP.get((id, lang), {}), **f}   # merge with an earlier override of the same step


def code(id, lang, code, sol, checks, why=None, task=None, alts=(), wrong=()):
    f = dict(code=code, sol=sol, checks=checks, alts=list(alts), wrong=list(wrong))
    if why: f['why'] = why
    if task: f['task'] = task
    step(id, lang, **f)


def out(id, lang, code, opts=None, e=None, a=0):
    f = dict(code=code)
    if opts is not None: f['opts'], f['a'] = opts, a
    if e: f['e'] = e
    step(id, lang, **f)


def subc(src, cc):
    """Put a story choice's code where '@@C' is: indented when '@@C' is on its own line, inline otherwise."""
    out = []
    for line in src.split('\n'):
        if line.strip() == '@@C':
            pre = line[:len(line) - len(line.lstrip())]
            out += [pre + l for l in cc.split('\n')]
        else:
            out.append(line.replace('@@C', cc))
    return '\n'.join(out)


def story(id, lang, src, choices):
    PROG[(id, lang)] = src
    CHOICE[(id, lang)] = choices
