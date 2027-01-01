"""🗓️ GATE CS 2027 last-39-days plan + full syllabus checklist (v1.38).

Dates from the official schedule (gate2027.iitm.ac.in/examination_schedule, checked 29 Dec 2026):
CS1 6 Feb 2027 forenoon, CS2 6 Feb afternoon, CS3 7 Feb forenoon; your session is on the admit card.
Syllabus topics are paraphrased from the official GATE 2027 CS syllabus PDF (revised for 2027 in Digital Logic,
COA and Computer Networks). Marks per subject are APPROXIMATE typical values from recent papers, except
General Aptitude (15 marks) and Engineering Mathematics (about 13 marks), which come from the exam pattern."""
from datetime import date, timedelta

EXAM = '2027-02-06'
START = date(2026, 12, 29)

# tier 1 = do first (most marks per hour), 2 = do if on schedule, 3 = only the quick-win parts
SYLLABUS = [
 {'id': 'ga', 'name': 'General Aptitude', 'emoji': '🧠', 'tier': 1, 'marks': 'exactly 15',
  'why': 'Fixed 15 marks, the easiest in the paper, and it overlaps with your TCS NQT preparation. Do 30 minutes every day.',
  'topics': [('Verbal: grammar, vocabulary, idioms, reading comprehension, sentence ordering', 'hy'),
             ('Quant: percentages, ratios, averages, time-speed-distance, work, profit and loss', 'hy'),
             ('Quant: data interpretation (tables, bar and pie charts), basic probability and counting', 'hy'),
             ('Analytical: deduction and induction, analogies, number and letter series, coding', ''),
             ('Spatial: transformations, rotation and reflection, paper folding and cutting, patterns in 2D/3D', '')]},
 {'id': 'pds', 'name': 'Programming & Data Structures', 'emoji': '🧱', 'tier': 1, 'marks': '≈ 8–12',
  'why': 'Pure C tracing and data-structure logic: exactly what the Output Lab trains. High marks and fast to revise.',
  'topics': [('C: pointers, arrays, strings, scope, static, parameter passing, recursion tracing', 'hy'),
             ('Stacks and queues (including expression evaluation and conversions)', 'hy'),
             ('Linked lists: insertion, deletion, reversal, tricky pointer code', ''),
             ('Trees: traversals, BST insert/delete, height and node counting formulas', 'hy'),
             ('Binary heaps: insert, delete, build-heap, array indexing', 'hy'),
             ('Graphs: representations (adjacency list and matrix)', '')]},
 {'id': 'os', 'name': 'Operating Systems', 'emoji': '🖥️', 'tier': 1, 'marks': '≈ 8–10',
  'why': 'You have already done its PYQs, so revision gives marks quickly. Numericals repeat every year.',
  'topics': [('System calls, processes, threads, inter-process communication', ''),
             ('Concurrency and synchronisation: critical section, semaphores, classic problems', 'hy'),
             ('Deadlock: conditions, Banker\'s algorithm, resource-allocation graphs', 'hy'),
             ('CPU scheduling: FCFS, SJF/SRTF, Round Robin, priority (waiting/turnaround numericals)', 'hy'),
             ('I/O scheduling (disk scheduling)', ''),
             ('Memory management and virtual memory: paging, page tables, TLB, page replacement', 'hy'),
             ('File systems', '')]},
 {'id': 'dbms', 'name': 'Databases (DBMS)', 'emoji': '🗄️', 'tier': 1, 'marks': '≈ 7–9',
  'why': 'A short syllabus with very predictable questions (keys, normal forms, SQL output, serialisability).',
  'topics': [('ER model', ''), ('Relational model: relational algebra, tuple calculus', 'hy'), ('SQL: query output, joins, GROUP BY / HAVING, NULLs', 'hy'),
             ('Integrity constraints, functional dependencies, candidate keys, closures', 'hy'), ('Normal forms: 1NF, 2NF, 3NF, BCNF, decomposition', 'hy'),
             ('File organisation, indexing: B and B+ trees (order, splits, node counts)', 'hy'),
             ('Transactions and concurrency control: conflict/view serialisability, recoverability, 2PL, timestamps', 'hy')]},
 {'id': 'dm', 'name': 'Discrete Maths & Probability', 'emoji': '🔢', 'tier': 1, 'marks': '≈ 8–10 of the ~13 Engineering Maths',
  'why': 'Most of the Engineering Mathematics marks come from discrete maths and probability. Linear algebra and calculus are smaller: do only the quick formulas.',
  'topics': [('Propositional and first-order logic', 'hy'), ('Sets, relations, functions, partial orders, lattices', ''), ('Monoids, groups', ''),
             ('Graphs: connectivity, matching, colouring', 'hy'), ('Combinatorics: counting, recurrence relations, generating functions', 'hy'),
             ('Probability: random variables, uniform / normal / exponential / Poisson / binomial, mean, median, mode, standard deviation, conditional probability, Bayes', 'hy')]},
 {'id': 'coa', 'name': 'Computer Organization (COA)', 'emoji': '🔩', 'tier': 1, 'marks': '≈ 8–10',
  'why': 'You have done its PYQs. Cache and pipeline numericals appear every year. Note the topics made explicit in 2027.',
  'topics': [('Machine instructions and addressing modes', 'hy'), ('ALU, data path', ''), ('Control unit design: hardwired and microprogrammed', 'new'),
             ('Instruction pipelining and pipeline hazards (speed-up, stalls)', 'hy'), ('Memory interfacing and memory hierarchy', 'new'),
             ('Cache memory mapping (direct, set-associative), hit ratio and access-time numericals', 'hy'), ('I/O interface: interrupt and DMA', '')]},
 {'id': 'algo', 'name': 'Algorithms', 'emoji': '⚙️', 'tier': 2, 'marks': '≈ 7–9',
  'why': 'Asymptotics, sorting and graph algorithms are reliable marks. NP-completeness is not in the 2027 syllabus.',
  'topics': [('Searching, sorting, hashing', 'hy'), ('Asymptotic worst-case time and space complexity, recurrences', 'hy'),
             ('Greedy, dynamic programming, divide-and-conquer', 'hy'), ('Graph traversals (BFS, DFS), minimum spanning trees, shortest paths', 'hy')]},
 {'id': 'cn', 'name': 'Computer Networks', 'emoji': '🌐', 'tier': 2, 'marks': '≈ 6–9',
  'why': 'The 2027 syllabus is SMALLER than before: skip UDP, ARP, DHCP, ICMP, IPv6, SMTP, FTP and email. Focus on the numericals that remain.',
  'topics': [('Principles of layering', ''), ('Switching: circuit, packet, virtual circuit; performance metrics (delay, throughput)', 'hy'),
             ('Data link: framing, error detection, medium access control, Ethernet', 'hy'), ('Routing: distance vector and link state', 'hy'),
             ('IPv4: addressing, fragmentation, CIDR, subnetting, NAT', 'hy'), ('TCP: flow control, congestion control, sliding-window numericals', 'hy'),
             ('Socket API', 'new'), ('Application layer: DNS and HTTP only', 'new')],
  'removed': 'Not in the 2027 CS syllabus: UDP, ARP, DHCP, ICMP, IPv6, SMTP, FTP, email.'},
 {'id': 'toc', 'name': 'Theory of Computation', 'emoji': '🤖', 'tier': 2, 'marks': '≈ 6–8',
  'why': 'Many questions just ask "regular, context-free or neither?" or "decidable?". You can score here without building every DFA.',
  'topics': [('Regular expressions and finite automata (DFA/NFA, minimisation)', 'hy'), ('Context-free grammars and pushdown automata', ''),
             ('Regular and context-free languages, pumping lemma, closure properties', 'hy'), ('Turing machines and undecidability', 'hy')]},
 {'id': 'dl', 'name': 'Digital Logic', 'emoji': '💡', 'tier': 3, 'marks': '≈ 3–5',
  'why': 'Small. Do K-maps and number representation (it overlaps with COA), skip deep circuit design if time runs out.',
  'topics': [('Boolean algebra and minimisation: algebraic, K-map, tabular', 'new'), ('Combinational and sequential circuit design', 'new'),
             ('Number representation and arithmetic: fixed and floating point (IEEE 754)', 'hy')]},
 {'id': 'cd', 'name': 'Compiler Design', 'emoji': '🛠️', 'tier': 3, 'marks': '≈ 3–5',
  'why': 'Lowest return for the time. Learn only first/follow sets and parsing-table basics, plus basic-block questions.',
  'topics': [('Lexical analysis, parsing (FIRST/FOLLOW, LL(1), LR), syntax-directed translation', 'hy'), ('Runtime environments', ''),
             ('Intermediate code generation', ''), ('Local optimisation, data-flow analysis: constant propagation, liveness, common subexpressions', '')]},
 {'id': 'la', 'name': 'Linear Algebra & Calculus', 'emoji': '📐', 'tier': 3, 'marks': '≈ 3–5 of the ~13 Engineering Maths',
  'why': 'Learn the quick formulas only (determinant, rank, eigenvalue tricks, simple limits and integrals).',
  'topics': [('Matrices, determinants, systems of linear equations', 'hy'), ('Eigenvalues and eigenvectors, LU decomposition', 'hy'),
             ('Limits, continuity, differentiability, maxima and minima, mean value theorem, integration', '')]},
]


def T(t, go=''):
    return {'t': t, 'go': go}


GA = T('🧠 General Aptitude: 1 lesson + 10 practice questions (30 min)', 'nqlearn')

# (title, subject id for the syllabus link, tasks); 39 days from 29 Dec 2026 to 5 Feb 2027
DAYS = [
 ('Plan + DBMS: keys and FDs', 'dbms', [T('Read the strategy and the 2027 syllabus changes on the plan screen'), T('DBMS: candidate keys, attribute closure, minimal cover'), T('📜 Do the first 10 DBMS PYQs', 'gpq:dbms')]),
 ('DBMS: normal forms', 'dbms', [T('1NF → BCNF, lossless and dependency-preserving decomposition'), T('🎓 GATE Abyss DBMS levels 1–2', 'gsub:dbms'), T('📜 Continue the DBMS PYQs', 'gpq:dbms')]),
 ('DBMS: SQL + relational algebra', 'dbms', [T('SQL output questions: joins, GROUP BY/HAVING, NULL, nested queries'), T('Relational algebra and tuple calculus: what a query returns'), T('📜 Continue the DBMS PYQs', 'gpq:dbms')]),
 ('DBMS: transactions + B+ trees', 'dbms', [T('Conflict/view serialisability (precedence graph), recoverable and cascadeless schedules, 2PL'), T('B+ tree order, splits, maximum and minimum keys'), T('📜 Finish all DBMS PYQs', 'gpq:dbms'), T('🎓 GATE Abyss DBMS remaining levels', 'gsub:dbms'), T('🧩 Conflict-serializability simulator ×2', 'pzp:serial')]),
 ('C programming tracing', 'pds', [T('Pointers, arrays, strings, static and scope'), T('🖨️ Output Lab: if/else and GATE-style C levels', 'olab'), T('📜 First 15 Programming & DS PYQs', 'gpq:pds')]),
 ('Recursion + stacks/queues', 'pds', [T('Recursion tracing, stack-based expression evaluation, queue using stacks'), T('📜 Continue the Programming & DS PYQs', 'gpq:pds')]),
 ('Trees + heaps', 'pds', [T('Traversals, BST insert/delete, node/height formulas, heap operations'), T('📜 Finish all Programming & DS PYQs', 'gpq:pds'), T('🧩 Heap simulator ×2', 'pzp:heap'), T('🔁 Weekly review: redo every question you got wrong this week')]),
 ('OS: processes + scheduling', 'os', [T('Scheduling numericals: FCFS, SRTF, RR, priority'), T('🎓 GATE Abyss OS levels', 'gsub:os'), T('📜 First 20 OS PYQs (revision round)', 'gpq:os'), T('🧩 CPU scheduling simulator ×3 (all four algorithms)', 'pzp:sched')]),
 ('OS: sync, deadlock, memory', 'os', [T('Semaphores, Banker\'s algorithm, paging/TLB/page-replacement numericals'), T('📜 Finish all OS PYQs', 'gpq:os'), T('🧩 Page replacement simulator ×3 (FIFO, LRU, Optimal)', 'pzp:page'), T("🧩 Banker's algorithm + paging translation simulators", 'pzp:banker'), T('🧩 Disk scheduling simulator ×2', 'pzp:disk')]),
 ('COA: instructions + pipelining', 'coa', [T('Addressing modes, pipeline speed-up and hazard stall counting'), T('📜 First 20 COA PYQs', 'gpq:coa')]),
 ('COA: cache + memory', 'coa', [T('Cache mapping: tag/index/offset bits, hit ratio, average access time'), T('Memory interfacing and hierarchy (made explicit in 2027)'), T('🧩 Cache address-bits simulator ×3', 'pzp:cache'), T('📜 Continue the COA PYQs', 'gpq:coa')]),
 ('COA: control unit, I/O + number representation', 'coa', [T('Hardwired vs microprogrammed control (new emphasis in 2027), interrupts and DMA'), T('IEEE 754 floating point, two\'s complement (Digital Logic overlap)'), T('📜 Finish all COA PYQs', 'gpq:coa'), T('🎓 GATE Abyss COA levels', 'gsub:coa')]),
 ('Discrete: logic + sets', 'dm', [T('Propositional and first-order logic: validity, equivalences, quantifiers'), T('Relations, partial orders, lattices, groups: definitions and quick checks')]),
 ('Discrete: graphs + counting', 'dm', [T('Graph connectivity, matching, colouring; counting, recurrences, generating functions'), T('🔁 Weekly review: redo every wrong question from this week')]),
 ('Probability', 'dm', [T('Conditional probability, Bayes, expectation, the standard distributions'), T('📚 Probability and permutation lessons (shared with aptitude)', 'nqlearn')]),
 ('Algorithms: asymptotics + sorting', 'algo', [T('Growth rates, recurrences (master theorem), sorting algorithm properties'), T('📜 First 14 Algorithms PYQs', 'gpq:algo')]),
 ('Algorithms: greedy + DP', 'algo', [T('Huffman, activity selection, knapsack, LCS, matrix-chain style DP'), T('📜 Continue the Algorithms PYQs', 'gpq:algo')]),
 ('Algorithms: graphs + hashing', 'algo', [T('BFS/DFS, MST (Kruskal/Prim), Dijkstra/Bellman-Ford, hashing with probing'), T('📜 Finish all Algorithms PYQs', 'gpq:algo')]),
 ('CN: switching, data link, delays', 'cn', [T('Transmission/propagation delay, throughput, framing, error detection, CSMA/CD, Ethernet'), T('📜 CN PYQs (skip the ones tagged "not in 2027")', 'gpq:cn')]),
 ('CN: IPv4, CIDR, routing', 'cn', [T('Subnetting, CIDR, NAT, IPv4 fragmentation, distance vector vs link state'), T('🧩 Subnetting simulator ×3', 'pzp:subnet'), T('📜 Continue the CN PYQs', 'gpq:cn')]),
 ('CN: TCP, sockets, DNS/HTTP', 'cn', [T('TCP flow and congestion control (slow start numericals), sliding window efficiency'), T('Socket API calls and their order (new in 2027), DNS, HTTP'), T('🧩 TCP congestion-window simulator ×2', 'pzp:tcp'), T('📜 Finish the CN PYQs', 'gpq:cn'), T('🔁 Weekly review: redo every wrong question from this week')]),
 ('TOC: regular languages', 'toc', [T('Identify regular languages, regular expressions, DFA minimisation, closure properties'), T('🧩 DFA tracing simulator ×3', 'pzp:dfa'), T('📜 First 12 TOC PYQs', 'gpq:toc')]),
 ('TOC: CFLs + decidability', 'toc', [T('CFL vs regular vs neither, PDA basics, decidable/undecidable classic list'), T('📜 Finish the TOC PYQs', 'gpq:toc'), T('🎓 GATE Abyss TOC levels', 'gsub:toc')]),
 ('Digital logic + linear algebra', 'dl', [T('K-maps, minimal SOP/POS, flip-flop basics'), T('Determinant, rank, eigenvalue shortcuts (trace = sum, determinant = product)'), T('📜 Digital Logic PYQs', 'gpq:dl')]),
 ('Compiler quick wins', 'cd', [T('FIRST/FOLLOW, LL(1) table conflicts, basic blocks, liveness'), T('📜 Compiler Design PYQs (easy and medium only)', 'gpq:cd')]),
 ('FULL MOCK 1', '', [T('Take a full 3-hour mock under exam conditions (65 questions)'), T('Note every mistake: concept gap, silly error or time trouble')]),
 ('Mock 1 analysis + repair', '', [T('Re-learn the 3 weakest topics from mock 1 using the syllabus checklist'), T('⏱ GATE Abyss mini mock', 'gmock')]),
 ('Weak-topic day', '', [T('Redo wrong PYQs in your two weakest tier-1 subjects'), T('Make a one-page formula sheet: OS, COA, CN numericals')]),
 ('FULL MOCK 2', '', [T('Full 3-hour mock'), T('Analyse: aim to cut silly mistakes in half')]),
 ('Mock 2 analysis + repair', '', [T('Repair the weakest topics; revise the formula sheet'), T('🖨️ Output Lab: retry the programs you missed', 'olab')]),
 ('Revision: DBMS + OS', 'dbms', [T('Fast revision of DBMS and OS with the syllabus checklist'), T('⏱ GATE Abyss mini mock', 'gmock')]),
 ('FULL MOCK 3', '', [T('Full 3-hour mock'), T('Analyse and update the formula sheet')]),
 ('Revision: COA + CN', 'coa', [T('Cache, pipeline, IPv4, TCP numericals one more time'), T('Redo every wrong COA and CN PYQ')]),
 ('Revision: PDS + Algorithms + Discrete', 'pds', [T('C tracing, trees/heaps, graph algorithms, counting and probability'), T('Redo every wrong PDS and Algorithms PYQ')]),
 ('FULL MOCK 4', '', [T('Full 3-hour mock at your real session time (9:30 or 2:30)'), T('Light analysis only: no new topics from now on')]),
 ('Formula sheet + TOC/DL recap', 'toc', [T('Formula sheet twice'), T('TOC language-class identification and K-maps recap')]),
 ('Light revision', '', [T('Only the formula sheet and your mistake list'), T('Download the admit card; check your CS session (CS1, CS2 or CS3) and the centre location')]),
 ('Rest + exam kit', '', [T('Light formula look-through, then rest and sleep early'), T('Pack: printed admit card, original photo ID, plan to reach the centre early'), T('Remember: no negative marks for MSQ and NAT, so attempt them all')]),
 ('Day before CS1/CS2', '', [T('No new topics. Sleep on time.'), T('If your session is CS3 (7 Feb), you get one more light revision day')]),
]
assert len(DAYS) == 39, len(DAYS)


def build():
    days = []
    for i, (title, sub, tasks) in enumerate(DAYS):
        d = START + timedelta(days=i)
        ts = ([GA] if i < 30 else []) + tasks
        days.append({'n': i + 1, 'date': d.isoformat(), 'title': title, 'sub': sub,
                     'tasks': [dict(t, id='d%d_%d' % (i + 1, k)) for k, t in enumerate(ts)]})
    syl = []
    for s in SYLLABUS:
        syl.append(dict(s, topics=[{'id': '%s_%d' % (s['id'], k), 't': t, 'f': f} for k, (t, f) in enumerate(s['topics'])]))
    return {'exam': EXAM, 'days': days, 'syllabus': syl}


if __name__ == '__main__':
    b = build()
    assert b['days'][-1]['date'] == '2027-02-05', b['days'][-1]['date']
    print(len(b['days']), 'days,', sum(len(d['tasks']) for d in b['days']), 'tasks,', sum(len(s['topics']) for s in b['syllabus']), 'syllabus topics')
