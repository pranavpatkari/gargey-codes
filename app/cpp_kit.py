"""C++ for the DSA section: loads app/cpp/*.cpp and tests every C++ solution with g++.

Each file in app/cpp/ holds sections that start with a marker line:
    // @@ q <challenge id>        the tested solution (helpers first, the main function last or first)
    // @@ tpl <pattern id>        the pattern's template
    // @@ syn <pattern id> <row>  one syntax-row cell (row = index into the pattern's syn rows)
The main function of a challenge has the same name as in the JavaScript and Java versions.

Run:  python3 app/cpp_kit.py            (every challenge that has C++)
      python3 app/cpp_kit.py h1 tp2     (only these ids)
"""
import glob, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

CPP_NODES = '''struct ListNode {
    int val; ListNode* next;
    ListNode(int v, ListNode* n = nullptr) : val(v), next(n) {}
};
struct TreeNode {
    int val; TreeNode* left; TreeNode* right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};
'''

CPP_H = r'''#include <bits/stdc++.h>
using namespace std;
%NODES%
const int NUL = INT_MIN;
ListNode* mk(const vector<int>& a) { ListNode* h = nullptr; for (int i = (int)a.size() - 1; i >= 0; i--) h = new ListNode(a[i], h); return h; }
TreeNode* tree(const vector<int>& a) {
    if (a.empty() || a[0] == NUL) return nullptr;
    TreeNode* r = new TreeNode(a[0]); deque<TreeNode*> q{r}; size_t i = 1;
    while (!q.empty() && i < a.size()) { TreeNode* n = q.front(); q.pop_front();
        if (i < a.size() && a[i] != NUL) { n->left = new TreeNode(a[i]); q.push_back(n->left); } i++;
        if (i < a.size() && a[i] != NUL) { n->right = new TreeNode(a[i]); q.push_back(n->right); } i++; }
    return r;
}
string show(const string& s) { string o = "\""; for (char c : s) { if (c == '"' || c == '\\') o += '\\'; o += c; } return o + "\""; }
string show(char c) { return show(string(1, c)); }
string show(const char* s) { return show(string(s)); }
string show(bool b) { return b ? "true" : "false"; }
string show(int x) { return to_string(x); }
string show(long x) { return to_string(x); }
string show(long long x) { return to_string(x); }
string show(double x) { ostringstream o; o << setprecision(15) << x; return o.str(); }
string show(ListNode* n) { string o = "["; for (bool f = true; n; n = n->next, f = false) o += (f ? "" : ",") + to_string(n->val); return o + "]"; }
string show(TreeNode* t) {
    vector<TreeNode*> all{t}; vector<string> r;
    if (!t) return "[]";
    for (size_t i = 0; i < all.size(); i++) { TreeNode* n = all[i]; if (!n) { r.push_back("null"); continue; } r.push_back(to_string(n->val)); all.push_back(n->left); all.push_back(n->right); }
    while (!r.empty() && r.back() == "null") r.pop_back();
    string o = "["; for (size_t i = 0; i < r.size(); i++) o += (i ? "," : "") + r[i]; return o + "]";
}
template <class T> string show(const vector<T>& v) { string o = "["; for (size_t i = 0; i < v.size(); i++) { if (i) o += ","; o += show(v[i]); } return o + "]"; }
string show(const vector<bool>& v) { string o = "["; for (size_t i = 0; i < v.size(); i++) { if (i) o += ","; o += show((bool)v[i]); } return o + "]"; }
%CLASSES%
int main() {
%CALLS%
}
'''


def clit(v, t):
    """A C++ expression for test value v of Java-style type t."""
    t = t.replace(' ', '')
    if t in ('int', 'Integer'): return str(v)
    if t in ('long', 'Long'): return str(v) + 'LL'
    if t == 'double': return repr(float(v))
    if t in ('boolean', 'Boolean'): return 'true' if v else 'false'
    if t == 'String': return 'string(%s)' % json.dumps(v)
    if t == 'char': return "'" + v + "'"
    if t.endswith('[]'): return '%s{%s}' % (ctype(t), ', '.join(clit(x, t[:-2]) for x in v))
    m = re.fullmatch(r'List<(.+)>', t)
    if m: return '%s{%s}' % (ctype(t), ', '.join(clit(x, m.group(1)) for x in v))
    if t == 'ListNode': return 'mk(vector<int>{%s})' % ', '.join(map(str, v))
    if t == 'TreeNode': return 'tree(vector<int>{%s})' % ', '.join('NUL' if x is None else str(x) for x in v)
    raise ValueError('type ' + t)


def ctype(t):
    """The C++ type used for a Java-style type name (shown to learners too)."""
    t = t.replace(' ', '')
    base = {'int': 'int', 'Integer': 'int', 'long': 'long long', 'Long': 'long long', 'double': 'double', 'boolean': 'bool',
            'Boolean': 'bool', 'String': 'string', 'char': 'char', 'Character': 'char', 'ListNode': 'ListNode*', 'TreeNode': 'TreeNode*'}
    if t in base: return base[t]
    if t.endswith('[]'): return 'vector<%s>' % ctype(t[:-2])
    m = re.fullmatch(r'List<(.+)>', t)
    if m: return 'vector<%s>' % ctype(m.group(1))
    raise ValueError(t)


def load():
    """{'q': {id: code}, 'tpl': {pat: code}, 'syn': {pat: {row: code}}} from app/cpp/*.cpp."""
    out = {'q': {}, 'tpl': {}, 'syn': {}}
    for f in sorted(glob.glob(os.path.join(HERE, 'cpp', '*.cpp'))):
        cur, buf = None, []
        def flush():
            if not cur: return
            code = '\n'.join(buf).strip('\n')
            kind, *rest = cur
            if kind == 'q': assert rest[0] not in out['q'], 'duplicate ' + rest[0]; out['q'][rest[0]] = code
            elif kind == 'tpl': out['tpl'][rest[0]] = code
            elif kind == 'syn': out['syn'].setdefault(rest[0], {})[int(rest[1])] = code
        for line in open(f).read().split('\n'):
            m = re.match(r'^// @@ (q|tpl|syn) (\S+)(?: (\d+))?\s*$', line)
            if m:
                flush(); cur, buf = [x for x in m.groups() if x is not None], []
            elif cur: buf.append(line)
        flush()
    return out


def check(qs, cpp):
    fails, classes, calls = [], [], []
    for q in qs:
        code = cpp[q['id']]
        if re.search(r'\b' + q['fn'] + r'\s*\(', code) is None: fails.append((q['id'], 'cpp', 'no function ' + q['fn'])); continue
        classes.append('namespace Q_%s {\n%s\n}' % (q['id'], code))
        for a, e in q['tests']:
            body = ' '.join('auto a%d = %s;' % (i, clit(v, t)) for i, (v, t) in enumerate(zip(a, q['types'])))
            calls.append('    { %s cout << "%s\\t" << show(Q_%s::%s(%s)) << "\\n"; }' % (body, q['id'], q['id'], q['fn'], ', '.join('a%d' % i for i in range(len(a)))))
    src = CPP_H.replace('%NODES%', CPP_NODES).replace('%CLASSES%', '\n'.join(classes)).replace('%CALLS%', '\n'.join(calls))
    d = tempfile.mkdtemp(); p = os.path.join(d, 'm.cpp'); open(p, 'w').write(src)
    r = subprocess.run(['g++', '-std=c++17', '-O1', '-fmax-errors=60', '-w', '-o', os.path.join(d, 'm'), p], capture_output=True, text=True)
    if r.returncode:
        lines = src.split('\n')
        for mm in re.finditer(r'm\.cpp:(\d+):\d+: error: (.*)', r.stderr):
            ln = int(mm.group(1)); owner = next((l for l in reversed(lines[:ln]) if l.startswith('namespace Q_')), '?')
            fails.append((owner[10:].split()[0], 'cpp', mm.group(2)[:200] + ' :: ' + lines[ln - 1].strip()[:120]))
        return fails
    r = subprocess.run([os.path.join(d, 'm')], capture_output=True, text=True, timeout=120)
    if r.returncode: fails.append(('?', 'cpp', 'crash ' + str(r.returncode) + r.stderr[-300:]))
    outs = r.stdout.strip().split('\n') if r.stdout.strip() else []
    from dsa_kit import norm
    k = 0
    for q in qs:
        if q['id'] not in [c[10:].split()[0] for c in classes]: continue
        for a, e in q['tests']:
            if k >= len(outs): fails.append((q['id'], 'cpp', 'no output')); k += 1; continue
            qid, got = outs[k].split('\t', 1); k += 1
            if norm(json.loads(got), q['uo'], q['ret']) != norm(e, q['uo'], q['ret']): fails.append((q['id'], 'cpp', 'args %s got %s want %s' % (json.dumps(a)[:120], got[:120], json.dumps(e)[:120])))
    return fails


def all_patterns():
    sys.path.insert(0, HERE)
    import dsa1, dsa2, dsa3, dsa4, dsa8, dsa7, dsa_nqt
    P = dsa1.PATTERNS + dsa2.PATTERNS + dsa3.PATTERNS + dsa4.PATTERNS + dsa8.PATTERNS + dsa7.PATTERNS + dsa_nqt.PATTERNS
    for p in P:
        for q in p['qs']:
            q['fn'] = re.search(r'^function (\w+)', q['sol']['js'], re.M).group(1)
    return P


if __name__ == '__main__':
    P = all_patterns(); cpp = load()
    want = set(sys.argv[1:])
    qs = [q for p in P for q in p['qs'] if q['id'] in cpp['q'] and (not want or q['id'] in want)]
    missing = [q['id'] for p in P for q in p['qs'] if q['id'] not in cpp['q']]
    f = check(qs, cpp['q'])
    for x in f: print('FAIL', *x)
    nt = sum(1 for p in P if p['id'] in cpp['tpl']); ns = sum(len(cpp['syn'].get(p['id'], {})) for p in P)
    print('%d challenges in C++ (%d missing), %d fails, %d/%d templates, %d syntax cells' % (len(qs), len(missing), len(f), nt, len(P), ns))
