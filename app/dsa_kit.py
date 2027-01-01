"""Helpers for the DSA patterns section: the PAT/Q builders used by dsa1..dsa3, and a test runner that
checks every solution in Python, JavaScript and Java against the same test cases."""
import json, os, re, subprocess, sys, tempfile


def PAT(id, name, emoji, group, idea, real, signals, words, steps, cx, syn, tpl, mistakes, qs):
    """A pattern. words = [(term, plain meaning)], syn = [(what, py, js, java)], tpl = (py, js, java)."""
    return {'id': id, 'name': name, 'emoji': emoji, 'group': group, 'idea': idea, 'real': real, 'signals': signals,
            'words': [list(w) for w in words], 'steps': steps, 'cx': cx, 'syn': [list(s) for s in syn],
            'tpl': {'py': tpl[0], 'js': tpl[1], 'java': tpl[2]}, 'mistakes': mistakes, 'qs': qs}


def Q(id, title, level, story, task, types, ret, tests, hints, explain, cx, py, js, java, uo=0):
    """A challenge. types = Java parameter types (also tell the JS runner to build ListNode/TreeNode),
    ret = Java return type, tests = [[args], expected], uo = 0 exact, 1 any order, 2 any order inside too."""
    return {'id': id, 'title': title, 'level': level, 'story': story, 'task': task, 'types': types, 'ret': ret,
            'tests': tests, 'hints': hints, 'explain': explain, 'cx': cx, 'sol': {'py': py, 'js': js, 'java': java}, 'uo': uo}


# ---------------------------------------------------------------- shared node classes (shown in the app too)
PY_NODES = '''class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
'''
JS_NODES = '''class ListNode { constructor(val = 0, next = null) { this.val = val; this.next = next; } }
class TreeNode { constructor(val = 0, left = null, right = null) { this.val = val; this.left = left; this.right = right; } }
'''
JAVA_NODES = '''class ListNode { int val; ListNode next; ListNode(int v) { val = v; } ListNode(int v, ListNode n) { val = v; next = n; } }
class TreeNode { int val; TreeNode left, right; TreeNode(int v) { val = v; } }
'''

PY_H = PY_NODES + r'''
import json, sys, heapq, collections, bisect, math, itertools, functools
from collections import Counter, defaultdict, deque
from typing import List, Optional
def _mk(a):
    h = None
    for v in reversed(a): h = ListNode(v, h)
    return h
def _tree(a):
    if not a or a[0] is None: return None
    r = TreeNode(a[0]); q = deque([r]); i = 1
    while q and i < len(a):
        n = q.popleft()
        if i < len(a) and a[i] is not None: n.left = TreeNode(a[i]); q.append(n.left)
        i += 1
        if i < len(a) and a[i] is not None: n.right = TreeNode(a[i]); q.append(n.right)
        i += 1
    return r
def _out(x):
    if isinstance(x, ListNode):
        r = []
        while x: r.append(x.val); x = x.next
        return r
    if isinstance(x, TreeNode):
        r = []; q = deque([x])
        while q:
            n = q.popleft()
            if n is None: r.append(None); continue
            r.append(n.val); q.append(n.left); q.append(n.right)
        while r and r[-1] is None: r.pop()
        return r
    if isinstance(x, (list, tuple)): return [_out(i) for i in x]
    return x
'''

JS_H = JS_NODES + r'''
function _mk(a){let h=null;for(let i=a.length-1;i>=0;i--)h=new ListNode(a[i],h);return h}
function _tree(a){if(!a.length||a[0]===null)return null;const r=new TreeNode(a[0]),q=[r];let i=1;
 while(q.length&&i<a.length){const n=q.shift();if(i<a.length&&a[i]!==null){n.left=new TreeNode(a[i]);q.push(n.left)}i++;if(i<a.length&&a[i]!==null){n.right=new TreeNode(a[i]);q.push(n.right)}i++}return r}
function _out(x){if(x instanceof ListNode){const r=[];while(x){r.push(x.val);x=x.next}return r}
 if(x instanceof TreeNode){const r=[],q=[x];while(q.length){const n=q.shift();if(n===null){r.push(null);continue}r.push(n.val);q.push(n.left);q.push(n.right)}while(r.length&&r[r.length-1]===null)r.pop();return r}
 if(Array.isArray(x))return x.map(_out);if(x instanceof Set)return [...x].map(_out);return x===undefined?null:x}
'''

JAVA_H = r'''import java.util.*;
import java.util.function.*;
import java.util.stream.*;
%NODES%
public class Main {
    static ListNode mk(int[] a) { ListNode h = null; for (int i = a.length - 1; i >= 0; i--) h = new ListNode(a[i], h); return h; }
    static TreeNode tree(Integer[] a) {
        if (a.length == 0 || a[0] == null) return null;
        TreeNode r = new TreeNode(a[0]); ArrayDeque<TreeNode> q = new ArrayDeque<>(); q.add(r); int i = 1;
        while (!q.isEmpty() && i < a.length) { TreeNode n = q.poll();
            if (i < a.length && a[i] != null) { n.left = new TreeNode(a[i]); q.add(n.left); } i++;
            if (i < a.length && a[i] != null) { n.right = new TreeNode(a[i]); q.add(n.right); } i++; }
        return r;
    }
    static String q(String s) { return "\"" + s.replace("\\", "\\\\").replace("\"", "\\\"") + "\""; }
    static String show(Object o) {
        if (o == null) return "null";
        if (o instanceof String) return q((String) o);
        if (o instanceof Character) return q(String.valueOf(o));
        if (o instanceof int[]) return Arrays.stream((int[]) o).mapToObj(String::valueOf).collect(Collectors.joining(",", "[", "]"));
        if (o instanceof long[]) return Arrays.stream((long[]) o).mapToObj(String::valueOf).collect(Collectors.joining(",", "[", "]"));
        if (o instanceof boolean[]) { boolean[] b = (boolean[]) o; StringJoiner j = new StringJoiner(",", "[", "]"); for (boolean x : b) j.add(String.valueOf(x)); return j.toString(); }
        if (o instanceof char[]) { char[] b = (char[]) o; StringJoiner j = new StringJoiner(",", "[", "]"); for (char x : b) j.add(q(String.valueOf(x))); return j.toString(); }
        if (o instanceof Object[]) { StringJoiner j = new StringJoiner(",", "[", "]"); for (Object x : (Object[]) o) j.add(show(x)); return j.toString(); }
        if (o instanceof Collection) { StringJoiner j = new StringJoiner(",", "[", "]"); for (Object x : (Collection<?>) o) j.add(show(x)); return j.toString(); }
        if (o instanceof ListNode) { StringJoiner j = new StringJoiner(",", "[", "]"); for (ListNode n = (ListNode) o; n != null; n = n.next) j.add(String.valueOf(n.val)); return j.toString(); }
        if (o instanceof TreeNode) { List<String> r = new ArrayList<>(); ArrayDeque<Object> qu = new ArrayDeque<>(); List<TreeNode> lv = new ArrayList<>(); lv.add((TreeNode) o);
            List<TreeNode> all = new ArrayList<>(); all.add((TreeNode) o);
            for (int i = 0; i < all.size(); i++) { TreeNode n = all.get(i); if (n == null) { r.add("null"); continue; } r.add(String.valueOf(n.val)); all.add(n.left); all.add(n.right); }
            while (!r.isEmpty() && r.get(r.size() - 1).equals("null")) r.remove(r.size() - 1);
            return "[" + String.join(",", r) + "]"; }
        return String.valueOf(o);
    }
%CLASSES%
    public static void main(String[] args) {
%CALLS%
    }
}
'''


def jlit(v, t):
    t = t.replace(' ', '')
    if v is None: return 'null'
    if t in ('int', 'Integer'): return str(v)
    if t in ('long', 'Long'): return str(v) + 'L'
    if t == 'double': return repr(float(v))
    if t in ('boolean', 'Boolean'): return 'true' if v else 'false'
    if t == 'String': return json.dumps(v)
    if t == 'char': return "'" + v + "'"
    if t.endswith('[]'):
        inner = t[:-2]
        return 'new %s{%s}' % (t, ', '.join(jlit(x, inner)[len('new ' + inner):] if inner.endswith('[]') else jlit(x, inner) for x in v))
    m = re.fullmatch(r'List<(.+)>', t)
    if m: return 'new ArrayList<>(List.of(%s))' % ', '.join(jlit(x, m.group(1)) for x in v)
    if t == 'ListNode': return 'mk(new int[]{%s})' % ', '.join(map(str, v))
    if t == 'TreeNode': return 'tree(new Integer[]{%s})' % ', '.join('null' if x is None else str(x) for x in v)
    raise ValueError('type ' + t)


def norm(x, uo, ret=''):
    if x is None and ret in ('ListNode', 'TreeNode'): x = []
    if uo == 2: x = sorted(sorted(i) if isinstance(i, list) else i for i in x)
    elif uo == 1: x = sorted(x, key=lambda i: json.dumps(i))
    return json.dumps(x, separators=(',', ':'))


def run(cmd, cwd=None, inp=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=300, input=inp)


def check_all(pats):
    fails = []
    qs = [q for p in pats for q in p['qs']]
    # ---- Python: one process per question
    for q in qs:
        py = q['sol']['py']; name = re.search(r'^def (\w+)', py, re.M).group(1)
        conv = lambda t: '_mk' if t == 'ListNode' else '_tree' if t == 'TreeNode' else ''
        body = PY_H + py + '\n_T = ' + repr(q['tests']) + '\nfor a, e in _T:\n'
        body += '    a = [%s]\n' % ', '.join('%s(a[%d])' % (conv(t), i) for i, t in enumerate(q['types']))
        body += '    print(json.dumps(_out(%s(*a))))\n' % name
        r = run([sys.executable, '-c', body])
        if r.returncode: fails.append((q['id'], 'py', r.stderr.strip().splitlines()[-1][:300])); continue
        for (a, e), line in zip(q['tests'], r.stdout.strip().split('\n')):
            if norm(json.loads(line), q['uo'], q['ret']) != norm(e, q['uo'], q['ret']): fails.append((q['id'], 'py', 'args %s got %s want %s' % (a, line, e)))
    # ---- JavaScript
    for q in qs:
        js = q['sol']['js']; name = re.search(r'^function (\w+)', js, re.M).group(1)
        conv = lambda t: '_mk' if t == 'ListNode' else '_tree' if t == 'TreeNode' else ''
        body = JS_H + js + '\nconst _T = ' + json.dumps(q['tests']) + ';\nfor (const [a, e] of _T) {\n'
        body += '  const b = [%s];\n' % ', '.join('%s(a[%d])' % (conv(t), i) for i, t in enumerate(q['types']))
        body += '  console.log(JSON.stringify(_out(%s(...b))));\n}\n' % name
        r = run(['node', '-e', body])
        if r.returncode: fails.append((q['id'], 'js', r.stderr.strip()[:400])); continue
        for (a, e), line in zip(q['tests'], r.stdout.strip().split('\n')):
            if norm(json.loads(line), q['uo'], q['ret']) != norm(e, q['uo'], q['ret']): fails.append((q['id'], 'js', 'args %s got %s want %s' % (a, line, e)))
    # ---- Java: every question is a nested static class in one file, compiled once
    classes, calls = [], []
    for q in qs:
        jv = q['sol']['java']; m = re.search(r'static\s+[\w<>\[\], ]+?\s+(\w+)\s*\(', jv)
        name = m.group(1); cls = 'Q_' + q['id']
        classes.append('    static class %s {\n%s\n    }' % (cls, '\n'.join('        ' + l if l else l for l in jv.split('\n'))))
        for a, e in q['tests']:
            calls.append('        System.out.println("%s\\t" + show(%s.%s(%s)));' % (q['id'], cls, name, ', '.join(jlit(v, t) for v, t in zip(a, q['types']))))
    src = JAVA_H.replace('%NODES%', JAVA_NODES).replace('%CLASSES%', '\n'.join(classes)).replace('%CALLS%', '\n'.join(calls))
    d = tempfile.mkdtemp(); open(os.path.join(d, 'Main.java'), 'w').write(src)
    r = run(['javac', '-nowarn', '-d', d, os.path.join(d, 'Main.java')])
    if r.returncode:
        lines = src.split('\n')
        for mm in re.finditer(r'Main\.java:(\d+): error: (.*)', r.stderr):
            ln = int(mm.group(1)); owner = next((l for l in reversed(lines[:ln]) if 'static class Q_' in l), '?')
            fails.append((owner.strip(), 'java', mm.group(2) + ' :: ' + lines[ln - 1].strip()))
        return fails, len(qs)
    r = run(['java', '-cp', d, 'Main'])
    if r.returncode: fails.append(('?', 'java', r.stderr[-600:]))
    outs = r.stdout.strip().split('\n')
    k = 0
    for q in qs:
        for a, e in q['tests']:
            if k >= len(outs): fails.append((q['id'], 'java', 'no output')); k += 1; continue
            qid, got = outs[k].split('\t', 1); k += 1
            if norm(json.loads(got), q['uo'], q['ret']) != norm(e, q['uo'], q['ret']): fails.append((q['id'], 'java', 'args %s got %s want %s' % (a, got, e)))
    return fails, len(qs)


def lint(pats):
    """Shape checks: 4 challenges, 3 hints, all fields present, ids unique."""
    errs, ids = [], set()
    for p in pats:
        if len(p['qs']) < 4: errs.append(p['id'] + ' has %d challenges' % len(p['qs']))
        for k in ('py', 'js', 'java'):
            if not p['tpl'][k].strip(): errs.append(p['id'] + ' template ' + k)
        if len(p['words']) < 3: errs.append(p['id'] + ' words')
        if len(p['syn']) < 3: errs.append(p['id'] + ' syntax rows')
        for q in p['qs']:
            if q['id'] in ids: errs.append('dup ' + q['id'])
            ids.add(q['id'])
            if len(q['hints']) != 3: errs.append(q['id'] + ' hints')
            if len(q['tests']) < 3: errs.append(q['id'] + ' tests')
            for a, e in q['tests']:
                if len(a) != len(q['types']): errs.append(q['id'] + ' arity')
    return errs


if __name__ == '__main__':
    mods = sys.argv[1:] or ['dsa1', 'dsa2', 'dsa3', 'dsa4', 'dsa7', 'dsa_nqt']
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    allp = []
    for m in mods:
        allp += __import__(m).PATTERNS
    errs = lint(allp)
    for e in errs: print('LINT', e)
    fails, n = check_all(allp)
    for f in fails: print('FAIL', *f)
    print(len(allp), 'patterns', n, 'challenges', len(errs), 'lint', len(fails), 'fails')
