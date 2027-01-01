"""📜 GATE PYQs in Gargey Codes (v1.37): the GATE CSE previous-year questions from Gargey the Boss
(gate_pyq*.py: questions reworded, original numbers kept, answers solved in code and checked against the
official IIT answer keys), limited to the CS subjects (Engineering Maths left out)."""
import hashlib, re
from gate_pyq import NAT, MCQ
from gate_pyq2 import NAT2, MCQ2
from gate_pyq3 import NAT3, MCQ3

SUBJ = {'Number systems': 'dl', 'Digital logic': 'dl', 'Computer organization': 'coa', 'Data structures': 'pds', 'C programming': 'pds',
        'Algorithms': 'algo', 'Theory of computation': 'toc', 'Compiler design': 'cd', 'Operating systems': 'os', 'Databases': 'dbms',
        'Computer networks': 'cn'}
SUBJECTS = [('pds', 'Programming & Data Structures', '🧱'), ('algo', 'Algorithms', '⚙️'), ('dbms', 'Databases (DBMS)', '🗄️'),
            ('os', 'Operating Systems', '🖥️'), ('cn', 'Computer Networks', '🌐'), ('coa', 'Computer Organization (COA)', '🔩'),
            ('dl', 'Digital Logic', '💡'), ('toc', 'Theory of Computation', '🤖'), ('cd', 'Compiler Design', '🛠️')]


# PYQs whose topic is not in the GATE 2027 CS syllabus (CN revision): 'out' = skip, 'part' = only partly affected
SYL2027 = {'py_60702df3': ('out', 'ARP is not in the 2027 syllabus.'),
           'py_6e2b73d1': ('out', 'Email protocols (SMTP/POP/IMAP) are not in the 2027 syllabus.'),
           'py_c2f23541': ('out', 'UDP and IPv6 are not in the 2027 syllabus.'),
           'py_1d989fc3': ('part', 'UDP is not in the 2027 syllabus, but IPv4 fragmentation still is: worth doing.')}


def build():
    qs = []
    for d in NAT + NAT2 + NAT3:
        if d['t'] not in SUBJ: continue
        q = {'type': 'nat', 'q': d['q'], 'ans': d['a'], 'tol': 0, 'unit': '', 'e': d['e']}
        if 'lo' in d: q['lo'], q['hi'] = d['lo'], d['hi']
        qs.append((d, q))
    for d in MCQ + MCQ2 + MCQ3:
        if d['t'] not in SUBJ: continue
        qs.append((d, {'type': 'mcq', 'q': d['q'], 'opts': d['o'], 'a': d['a'] - 1, 'e': d['e']}))
    out = {k: [] for k, _, _ in SUBJECTS}
    for d, q in qs:
        q['id'] = 'py_' + hashlib.md5(d['q'].encode()).hexdigest()[:8]
        q['y'] = d['y']
        q['topic'] = d['t']
        L = len(d['e'])
        q['d'] = d.get('d') or ('e' if L < 180 else ('h' if L > 330 else 'm'))
        if q['id'] in SYL2027: q['syl'], q['syln'] = SYL2027[q['id']]
        out[SUBJ[d['t']]].append(q)
    for k in out:
        out[k].sort(key=lambda q: (-int(re.search(r'\d{4}', q['y']).group()), q['y'], q['id']))
    return out


if __name__ == '__main__':
    o = build()
    ids = [q['id'] for v in o.values() for q in v]
    assert len(ids) == len(set(ids))
    for v in o.values():
        for q in v:
            if q['type'] == 'mcq': assert len(q['opts']) == 4 and 0 <= q['a'] < 4
            if 'lo' in q: assert q['lo'] <= q['ans'] <= q['hi']
    print({k: len(v) for k, v in o.items()}, sum(len(v) for v in o.values()))
