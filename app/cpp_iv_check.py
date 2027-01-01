"""Checks the C++ answers of the coding interview cards (cpp_iv.cpp) with g++: every card's hidden tests must pass."""
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    """{'q': {id: code}, 'test': {id: code}} from cpp_iv.cpp."""
    out, cur, buf = {'q': {}, 'test': {}}, None, []
    for line in open(os.path.join(HERE, 'cpp_iv.cpp')).read().split('\n') + ['// @@ end x']:
        m = re.match(r'^// @@ (q|test|end) (\S+)\s*$', line)
        if m:
            if cur: out[cur[0]][cur[1]] = '\n'.join(buf).strip('\n')
            cur, buf = (m.group(1), m.group(2)) if m.group(1) != 'end' else None, []
        elif cur: buf.append(line)
    return out


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    import content5
    c = load()
    ids = [k['id'] for k in content5.CODING]
    assert sorted(c['q']) == sorted(ids) == sorted(c['test']), 'every coding card needs C++ and a C++ test'
    src = '#include <bits/stdc++.h>\nusing namespace std;\nint fails = 0;\n'
    src += 'template <class A, class B> void check(const A& got, const B& want, const char* id, int line) { if (!(got == want)) { fails++; printf("FAIL %s line %d\\n", id, line); } }\n'
    main = ''
    for i in ids:
        src += 'namespace C_%s {\n#define CHECK(g, w) check((g), (w), "%s", __LINE__)\n%s\nvoid test() {\n%s\n}\n#undef CHECK\n}\n' % (i, i, c['q'][i], c['test'][i])
        main += '    C_%s::test();\n' % i
    src += 'int main() {\n%s    printf("%%d cards, %%d fails\\n", %d, fails);\n    return fails != 0;\n}\n' % (main, len(ids))
    d = tempfile.mkdtemp(); p = os.path.join(d, 'iv.cpp'); open(p, 'w').write(src)
    r = subprocess.run(['g++', '-std=c++17', '-w', '-o', os.path.join(d, 'iv'), p], capture_output=True, text=True)
    if r.returncode: print(r.stderr[:3000]); sys.exit(1)
    r = subprocess.run([os.path.join(d, 'iv')], capture_output=True, text=True)
    print(r.stdout.strip()); sys.exit(r.returncode)
