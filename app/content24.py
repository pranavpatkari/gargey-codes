"""🎓 GATE Abyss (v1.26): GATE-CS-style questions in six subjects (OS, DBMS, CN, COA, TOC, Compiler Design), six levels
each, getting harder as you descend. Question types and marking follow GATE:
  MCQ: one correct option, wrong answers lose 1/3 of the marks (1-mark) or 2/3 (2-mark)
  MSQ: one or more correct options, all-or-nothing, no negative marking
  NAT: type a number, accepted within the stated tolerance, no negative marking
Every NAT answer has a 'calc' that verify16.py recomputes from scratch (scheduling, paging, LRU, CRC, attribute closure,
DFA minimisation, LR(0) automata…). These are original practice questions in the GATE style, not past papers."""
from fractions import Fraction
from itertools import product
import math

SUBJECTS = []


def MCQ(q, opts, a, e, marks=1):
    return {'type': 'mcq', 'q': q, 'opts': opts, 'a': a, 'e': e, 'marks': marks}


def MSQ(q, opts, a, e, marks=2):
    return {'type': 'msq', 'q': q, 'opts': opts, 'a': sorted(a), 'e': e, 'marks': marks}


def NAT(q, ans, e, calc, marks=2, tol=0, unit=''):
    return {'type': 'nat', 'q': q, 'ans': ans, 'tol': tol, 'unit': unit, 'e': e, 'marks': marks, 'calc': calc}


def SUBJ(id, name, emoji, blurb, *levels):
    lv = []
    for n, (title, qs) in enumerate(levels):
        lid = '%s_l%d' % (id, n + 1)
        for i, q in enumerate(qs):
            q['id'] = '%s_q%d' % (lid, i + 1)
        lv.append({'id': lid, 'subject': id, 'lv': n + 1, 'title': title, 'steps': list(qs)})
    SUBJECTS.append({'id': id, 'name': name, 'emoji': emoji, 'blurb': blurb, 'levels': lv})


# ------------------------------------------------------------------------------------------- solvers
def avg_wait(procs, kind, q=2):
    """procs: [(name, arrival, burst)]. kind: fcfs | srtf | rr. Returns (avg waiting, avg turnaround)."""
    rem = {p[0]: p[2] for p in procs}
    arr = {p[0]: p[1] for p in procs}
    done, t = {}, 0
    if kind == 'fcfs':
        for n, a, b in sorted(procs, key=lambda p: p[1]):
            t = max(t, a) + b
            done[n] = t
    elif kind == 'srtf':
        while len(done) < len(procs):
            ready = [n for n in rem if arr[n] <= t and n not in done]
            if not ready:
                t += 1
                continue
            n = min(ready, key=lambda x: (rem[x], arr[x]))
            rem[n] -= 1
            t += 1
            if rem[n] == 0: done[n] = t
    else:
        from collections import deque
        order = sorted(procs, key=lambda p: p[1])
        queue, i = deque(), 0
        while len(done) < len(procs):
            while i < len(order) and order[i][1] <= t:
                queue.append(order[i][0]); i += 1
            if not queue:
                t = order[i][1]
                continue
            n = queue.popleft()
            run = min(q, rem[n])
            t += run
            rem[n] -= run
            while i < len(order) and order[i][1] <= t:     # arrivals during the slice join BEFORE the preempted process
                queue.append(order[i][0]); i += 1
            if rem[n]: queue.append(n)
            else: done[n] = t
    tat = {n: done[n] - arr[n] for n in done}
    wt = {n: tat[n] - next(p[2] for p in procs if p[0] == n) for n in done}
    return sum(wt.values()) / len(procs), sum(tat.values()) / len(procs)


def lru_faults(refs, frames):
    mem, faults = [], 0
    for r in refs:
        if r in mem: mem.remove(r)
        else:
            faults += 1
            if len(mem) == frames: mem.pop(0)
        mem.append(r)
    return faults


def closure(attrs, fds):
    c = set(attrs)
    changed = True
    while changed:
        changed = False
        for lhs, rhs in fds:
            if set(lhs) <= c and not set(rhs) <= c:
                c |= set(rhs); changed = True
    return c


def crc_remainder(data, gen):
    bits = list(data + '0' * (len(gen) - 1))
    for i in range(len(data)):
        if bits[i] == '1':
            for j, g in enumerate(gen):
                bits[i + j] = str(int(bits[i + j]) ^ int(g))
    return ''.join(bits[-(len(gen) - 1):])


def min_dfa_states(pred, alphabet, L=7):
    """Myhill–Nerode: classes of strings by which suffixes (up to length L) lead to acceptance."""
    suffixes = [''.join(p) for k in range(L + 1) for p in product(alphabet, repeat=k)]
    sigs = set()
    for k in range(L + 1):
        for p in product(alphabet, repeat=k):
            w = ''.join(p)
            sigs.add(tuple(pred(w + s) for s in suffixes))
    return len(sigs)


def lr0_states(grammar, start):
    """grammar: {A: [rhs tuple, ...]}. Builds the canonical LR(0) collection (with augmented start)."""
    g = dict(grammar); g["S'"] = [(start,)]
    def clos(items):
        items = set(items); changed = True
        while changed:
            changed = False
            for (A, rhs, dot) in list(items):
                if dot < len(rhs) and rhs[dot] in g:
                    for r in g[rhs[dot]]:
                        if (rhs[dot], r, 0) not in items: items.add((rhs[dot], r, 0)); changed = True
        return frozenset(items)
    start_set = clos({("S'", (start,), 0)})
    states, todo = {start_set}, [start_set]
    while todo:
        I = todo.pop()
        syms = {rhs[d] for (A, rhs, d) in I if d < len(rhs)}
        for X in syms:
            J = clos({(A, rhs, d + 1) for (A, rhs, d) in I if d < len(rhs) and rhs[d] == X})
            if J not in states: states.add(J); todo.append(J)
    return len(states)


# ============================================================================================ OS
SUBJ('os', 'Operating Systems', '🖥️', 'Processes, CPU scheduling, synchronisation, deadlock, memory and paging.',
 ('Processes', [
    MCQ('A process is in the BLOCKED (waiting) state because it asked for disk I/O. When the I/O completes, which state does it move to next?',
        ['Ready', 'Running', 'Terminated', 'New'], 0, 'It must wait for the scheduler to pick it again: Blocked → Ready → Running. Blocked → Running directly is not a valid transition.'),
    NAT('A program executes fork(); fork(); fork(); and then printf("hi\\n");. Assuming every fork succeeds, how many times is "hi" printed?', 8,
        'Each fork doubles the number of processes: 2 × 2 × 2 = 8 processes, and each prints once. (7 of them are children.)', lambda: 2 ** 3, marks=1)]),
 ('CPU Scheduling I', [
    NAT('FCFS scheduling. Processes (arrival, burst): P1 (0, 5), P2 (1, 3), P3 (2, 8). What is the average waiting time? (Two decimals.)', 3.33,
        'Gantt: P1 0–5, P2 5–8, P3 8–16. Waiting = start − arrival: 0, 4, 6. Average = 10 / 3 = 3.33.', lambda: avg_wait([('P1', 0, 5), ('P2', 1, 3), ('P3', 2, 8)], 'fcfs')[0], tol=0.01),
    NAT('Preemptive SJF (SRTF). Processes (arrival, burst): P1 (0, 8), P2 (1, 4), P3 (2, 9), P4 (3, 5). What is the average waiting time?', 6.5,
        'Gantt: P1 0–1, P2 1–5, P4 5–10, P1 10–17, P3 17–26. Waiting: P1 9, P2 0, P3 15, P4 2. Average = 26 / 4 = 6.5.', lambda: avg_wait([('P1', 0, 8), ('P2', 1, 4), ('P3', 2, 9), ('P4', 3, 5)], 'srtf')[0], tol=0.01)]),
 ('CPU Scheduling II', [
    NAT('Round Robin, time quantum 2. Processes (arrival, burst): P1 (0, 5), P2 (1, 3), P3 (2, 1). A process arriving during a time slice joins the ready queue BEFORE the preempted process. What is the average turnaround time? (Two decimals.)', 6.33,
        'Gantt: P1 0–2, P2 2–4, P3 4–5, P1 5–7, P2 7–8, P1 8–9. Completion: P1 9, P2 8, P3 5. Turnaround: 9, 7, 3. Average = 19 / 3 = 6.33.', lambda: avg_wait([('P1', 0, 5), ('P2', 1, 3), ('P3', 2, 1)], 'rr', 2)[1], tol=0.01),
    MCQ('Which scheduling algorithm can cause STARVATION of long processes?', ['Shortest Job First', 'First Come First Served', 'Round Robin', 'None of these'], 0,
        'If short jobs keep arriving, a long job may never run. FCFS and RR give everyone a turn eventually. Ageing is the fix.')]),
 ('Synchronisation & Deadlock', [
    NAT('A counting semaphore S starts at 10. Then 6 P (wait) operations and 4 V (signal) operations are performed. What is the final value of S?', 8,
        '10 − 6 + 4 = 8. Each P decrements and each V increments. No process blocks, because S never goes negative.', lambda: 10 - 6 + 4, marks=1),
    NAT('3 processes each need at most 3 instances of a resource type R. What is the MINIMUM number of instances of R that guarantees deadlock can never happen?', 7,
        'Worst case: each holds max − 1 = 2 and waits for one more, which needs 3 × 2 = 6. One extra instance lets someone finish: 6 + 1 = 7. In general n(m − 1) + 1.', lambda: 3 * (3 - 1) + 1)]),
 ('Memory & Paging', [
    NAT('A system has 32-bit logical addresses, 4 KB pages and 4-byte page table entries. What is the size of a single-level page table, in MB?', 4,
        'Pages = 2³² / 2¹² = 2²⁰. Size = 2²⁰ × 4 B = 4 MB. That is why real systems use multi-level page tables.', lambda: 2 ** (32 - 12) * 4 / 2 ** 20),
    NAT('TLB lookup takes 10 ns, a memory access 100 ns, and the TLB hit ratio is 0.9. On a miss, the page table (in memory, single level) is read, then the data. What is the effective memory access time, in ns?', 120,
        'Hit: 10 + 100 = 110. Miss: 10 + 100 + 100 = 210. EMAT = 0.9 × 110 + 0.1 × 210 = 99 + 21 = 120 ns.', lambda: 0.9 * (10 + 100) + 0.1 * (10 + 100 + 100), tol=0.01, unit='ns')]),
 ('ABYSS LORD: Page Replacement', [
    NAT('Reference string: 7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2. With 3 frames, initially empty, how many page faults does LRU cause?', 9,
        'Simulate, evicting the least recently used page each time. Faults on 7, 0, 1, 2, 3, 4, 2, 3, 0 → 9.', lambda: lru_faults([7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2], 3)),
    MSQ("Which statements about Belady's anomaly are correct?", ["FIFO can show Belady's anomaly (more frames, more faults)", 'LRU is a stack algorithm and never shows it', 'Optimal (OPT) page replacement never shows it', 'Adding frames always reduces faults under FIFO'], [0, 1, 2],
        'Stack algorithms (LRU, OPT): the pages in memory with k frames are always a subset of those with k + 1 frames, so faults cannot increase.')]))

# ============================================================================================ DBMS
FD1 = [('A', 'B'), ('B', 'C'), ('CD', 'E'), ('E', 'F')]
SUBJ('dbms', 'Databases', '🗄️', 'Keys, functional dependencies, normal forms, SQL, relational algebra, transactions and indexing.',
 ('Keys', [
    MCQ('R(A, B, C) has the FDs A → B and B → C. What is the candidate key?', ['A', 'B', 'AB', 'C'], 0, 'A⁺ = {A, B, C}, so A determines everything and no smaller set does.'),
    NAT('R(A, B, C, D) has exactly one candidate key, A. How many superkeys does R have?', 8,
        'A superkey is A plus any subset of the other 3 attributes: 2³ = 8.', lambda: 2 ** 3, marks=1)]),
 ('Closure & Normal Forms', [
    MCQ('R(A, B, C, D) with FDs AB → C and C → D. What is the HIGHEST normal form R satisfies?', ['2NF', '1NF', '3NF', 'BCNF'], 0,
        'The key is AB. No non-prime attribute depends on PART of AB, so it is in 2NF. C → D is transitive (C is not a superkey and D is non-prime), so it is not in 3NF.', marks=2),
    NAT('R(A, B, C, D, E, F) with FDs A → B, B → C, CD → E, E → F. How many attributes are in the closure {A, D}⁺?', 6,
        'Start {A, D} → B → C → (CD) E → F. All 6 attributes, so AD is a key.', lambda: len(closure('AD', FD1)))]),
 ('SQL', [
    NAT('Table R has 4 rows and table S has 5 rows. How many rows does SELECT * FROM R, S return?', 20,
        'A comma in FROM is a cross (Cartesian) product: 4 × 5 = 20.', lambda: 4 * 5, marks=1),
    MCQ('Column salary has values 10, NULL, 30, NULL. What does SELECT COUNT(salary), COUNT(*), AVG(salary) return?', ['2, 4, 20', '4, 4, 10', '2, 4, 10', '4, 2, 20'], 0,
        'COUNT(column) and AVG ignore NULLs: AVG = (10 + 30) / 2 = 20. COUNT(*) counts rows.', marks=2)]),
 ('Relational Algebra & Joins', [
    NAT('R(A, B) = {(1, a), (2, b), (3, a)} and S(B, C) = {(a, x), (a, y), (c, z)}. How many tuples are in the natural join R ⋈ S?', 4,
        'B = a matches 2 S-tuples, for each of the 2 R-tuples with a: 2 × 2 = 4. b and c do not match.',
        lambda: sum(1 for r in [(1, 'a'), (2, 'b'), (3, 'a')] for s in [('a', 'x'), ('a', 'y'), ('c', 'z')] if r[1] == s[0])),
    NAT('Same R and S. How many tuples are in the LEFT outer join R ⟕ S?', 5,
        '4 matched tuples, plus (2, b, NULL) for the unmatched R-tuple = 5.',
        lambda: sum(max(1, sum(1 for s in [('a', 'x'), ('a', 'y'), ('c', 'z')] if r[1] == s[0])) for r in [(1, 'a'), (2, 'b'), (3, 'a')]), marks=1)]),
 ('Transactions', [
    MCQ('Schedule: r1(A), r2(A), w1(A), w2(A). Is it conflict serializable?', ['No', 'Yes, equivalent to T1 → T2', 'Yes, equivalent to T2 → T1', 'Only view serializable is defined here'], 0,
        'r1(A) before w2(A) gives T1 → T2; r2(A) before w1(A) gives T2 → T1. The precedence graph has a cycle. (It is the classic lost update.)', marks=2),
    NAT('How many different SERIAL schedules are possible for 3 transactions?', 6, '3! = 6 orders.', lambda: math.factorial(3), marks=1)]),
 ('ABYSS LORD: Indexing', [
    NAT('A B+ tree has 1024-byte nodes, 10-byte search keys and 8-byte pointers. What is the maximum number of child pointers p in an internal node?', 57,
        'p pointers and p − 1 keys: 8p + 10(p − 1) ≤ 1024 → 18p ≤ 1034 → p ≤ 57.4, so p = 57.', lambda: max(p for p in range(1, 200) if 8 * p + 10 * (p - 1) <= 1024)),
    MSQ('Which statements about B+ trees are correct?', ['All data pointers (records) are in the leaves', 'Leaves are linked, which makes range queries efficient', 'Internal nodes only guide the search', 'Search keys never repeat between internal nodes and leaves'], [0, 1, 2],
        'Keys in internal nodes are COPIES of leaf keys, so they do repeat. In a B tree (not B+), data can sit in internal nodes.')]))

# ============================================================================================ CN
SUBJ('cn', 'Computer Networks', '🌐', 'Layers, delays, sliding windows, IP addressing and subnetting, TCP congestion control, error detection.',
 ('Layers & Delays', [
    MCQ('Which OSI layer decides the path packets take across networks (routing)?', ['Network', 'Data link', 'Transport', 'Session'], 0, 'Routing (IP) is layer 3. The data link layer moves frames on ONE link; the transport layer is end-to-end.'),
    NAT('How long does it take to transmit (push onto the link) a 1000-byte packet on a 1 Mbps link, in ms?', 8,
        'Transmission delay = size / bandwidth = 8000 bits / 10⁶ bps = 8 ms.', lambda: 1000 * 8 / 1e6 * 1000, marks=1, unit='ms')]),
 ('Flow Control', [
    NAT('Stop-and-wait on a 1 Mbps link with 1000-byte frames and a one-way propagation delay of 20 ms (ignore ACK size and processing). What is the link utilisation, in percent? (Two decimals.)', 16.67,
        'Tt = 8 ms, Tp = 20 ms. Efficiency = Tt / (Tt + 2Tp) = 8 / 48 = 16.67%.', lambda: 8 / (8 + 2 * 20) * 100, tol=0.05, unit='%'),
    NAT('For a sliding-window protocol with a = Tp / Tt = 2.5, what is the minimum window size (in frames) for 100% utilisation?', 6,
        'Window ≥ 1 + 2a = 1 + 5 = 6 frames: you keep sending while the first ACK travels back.', lambda: 1 + 2 * 2.5)]),
 ('IP Addressing', [
    NAT('How many usable host addresses does a /26 subnet have?', 62, '2⁽³²⁻²⁶⁾ − 2 = 64 − 2 = 62. The network and broadcast addresses are not usable.', lambda: 2 ** (32 - 26) - 2, marks=1),
    MCQ('Which address belongs to the subnet 192.168.10.64/27?', ['192.168.10.70', '192.168.10.96', '192.168.10.63', '192.168.10.100'], 0,
        '/27 means blocks of 32: .64–.95. So .70 is inside; .96 starts the next subnet and .63 is in the previous one.', marks=2)]),
 ('Subnetting & CIDR', [
    NAT('What is the last octet of the NETWORK address of 172.16.45.130/25?', 128, '/25 splits the last octet into 0–127 and 128–255. 130 is in the second half, so the network is .128.', lambda: 130 & 0b10000000),
    NAT('How many /28 subnets fit inside one /24 block?', 16, '2⁽²⁸⁻²⁴⁾ = 16 subnets of 16 addresses each.', lambda: 2 ** (28 - 24), marks=1)]),
 ('TCP', [
    NAT('TCP slow start: cwnd starts at 1 MSS and doubles every RTT (no loss, threshold 64). What is cwnd, in MSS, after 4 RTTs?', 16, '1 → 2 → 4 → 8 → 16. Exponential growth until the threshold.', lambda: 2 ** 4, marks=1),
    NAT('TCP Tahoe: a timeout happens when cwnd = 24 MSS. What is the new slow-start threshold, in MSS?', 12, 'ssthresh = cwnd / 2 = 12, and cwnd restarts at 1 MSS.', lambda: 24 // 2)]),
 ('ABYSS LORD: Error Control', [
    NAT('CRC: data 1101011011, generator 10011 (x⁴ + x + 1). What is the 4-bit remainder that is appended? (Type it as binary digits, e.g. 0101.)', 1110,
        'Append 4 zeros and do mod-2 division by 10011. The remainder is 1110, so the transmitted frame is 11010110111110.', lambda: int(crc_remainder('1101011011', '10011'))),
    NAT('What minimum Hamming distance must a code have to CORRECT every error of up to 2 bits?', 5, 'Correcting t errors needs distance 2t + 1 = 5. (Detecting d errors needs d + 1.)', lambda: 2 * 2 + 1)]))

# ============================================================================================ COA
SUBJ('coa', 'Computer Organisation', '🔧', 'Number representation, caches and mapping, pipelining, memory hierarchy, disks and hazards.',
 ('Numbers', [
    NAT('In 8-bit two\'s complement, -20 is stored as some bit pattern. What is that pattern\'s value read as an UNSIGNED number?', 236, '2⁸ − 20 = 236 (binary 11101100).', lambda: (-20) & 0xFF, marks=1),
    MCQ('What is the range of an 8-bit two\'s complement integer?', ['-128 to 127', '-127 to 127', '-128 to 128', '0 to 255'], 0, 'There is one more negative value than positive, because 0 takes a "positive" pattern.')]),
 ('Cache Mapping', [
    NAT('A direct-mapped cache is 32 KB with 32-byte blocks, and addresses are 32-bit. How many TAG bits are there?', 17,
        'Offset = log₂ 32 = 5. Lines = 32 KB / 32 B = 1024, so index = 10. Tag = 32 − 10 − 5 = 17.', lambda: 32 - int(math.log2(32 * 1024 // 32)) - int(math.log2(32))),
    NAT('A 4-way set-associative cache is 64 KB with 64-byte blocks, and addresses are 32-bit. How many tag bits are there?', 18,
        'Sets = 64 KB / (64 B × 4) = 256, so index = 8. Offset = 6. Tag = 32 − 8 − 6 = 18.', lambda: 32 - int(math.log2(64 * 1024 // (64 * 4))) - 6)]),
 ('Pipelining', [
    NAT('A 5-stage pipeline (1 cycle per stage, no stalls) executes 100 instructions. How many cycles does it take?', 104, 'The first instruction takes k = 5 cycles, then one finishes every cycle: k + n − 1 = 104.', lambda: 5 + 100 - 1),
    NAT('Same program on a non-pipelined CPU that takes 5 cycles per instruction (same cycle time). What is the speedup of the pipeline? (Two decimals.)', 4.81,
        '500 / 104 = 4.81. It approaches 5 as n grows.', lambda: 500 / 104, tol=0.01)]),
 ('Memory Hierarchy', [
    NAT('Cache hit ratio 0.95, cache access 2 ns, memory access 100 ns. On a miss, the cache is checked first and then memory (hierarchical access). What is the average access time, in ns?', 7,
        '0.95 × 2 + 0.05 × (2 + 100) = 1.9 + 5.1 = 7.0 ns.', lambda: 0.95 * 2 + 0.05 * (2 + 100), tol=0.01, unit='ns'),
    MCQ('A loop sums an array a[0..n−1] into one variable. Which locality does it show?', ['Spatial for the array, temporal for the sum and the loop instructions', 'Only temporal', 'Only spatial', 'Neither'], 0, 'Neighbouring addresses are used next (spatial); the same variable and code are reused (temporal).', marks=2)]),
 ('IEEE 754 & Disks', [
    NAT('In IEEE 754 single precision, what value is stored in the 8-bit EXPONENT field for the number 8.0?', 130, '8.0 = 1.0 × 2³. Biased exponent = 3 + 127 = 130.', lambda: 3 + 127),
    NAT('A disk spins at 7200 RPM. What is the AVERAGE rotational latency, in ms? (Two decimals.)', 4.17, 'One rotation = 60000 / 7200 = 8.33 ms; on average you wait half a rotation: 4.17 ms.', lambda: 60000 / 7200 / 2, tol=0.01, unit='ms')]),
 ('ABYSS LORD: Hazards', [
    MSQ('Which statements about pipeline hazards are correct?', ['Data hazards can often be resolved by forwarding (bypassing)', 'Structural hazards come from two instructions needing the same hardware unit at once', 'Control hazards come from branches', 'Forwarding removes every load-use stall'], [0, 1, 2],
        'A load followed immediately by an instruction using its result still needs one stall, because the data arrives too late even with forwarding.'),
    NAT('A pipeline has a CPI of 1 without stalls. 20% of instructions are branches, and each branch costs 2 stall cycles. What is the effective CPI? (One decimal.)', 1.4, 'CPI = 1 + 0.2 × 2 = 1.4.', lambda: 1 + 0.2 * 2, tol=0.01)]))

# ============================================================================================ TOC
SUBJ('toc', 'Theory of Computation', '🤖', 'DFAs and regular expressions, closure properties, context-free languages and decidability.',
 ('Finite Automata', [
    NAT('How many states does the MINIMAL DFA have for binary strings that END with 01?', 3, 'States track: "no progress", "seen 0", "seen 01". 3 states.', lambda: min_dfa_states(lambda w: w.endswith('01'), '01'), marks=1),
    MCQ('Which language does the regular expression (a + b)*abb describe?', ['All strings over {a, b} ending with abb', 'Strings starting with abb', 'Strings containing exactly one abb', 'Only the string abb'], 0, '(a + b)* is anything, followed by abb at the end.')]),
 ('DFAs & Regularity', [
    NAT('How many states does the minimal DFA have that accepts binary numbers divisible by 5 (reading the most significant bit first; the empty string counts as 0)?', 5,
        'Track the remainder mod 5: reading bit b moves r to (2r + b) mod 5. 5 remainders, 5 states.', lambda: min_dfa_states(lambda w: (int(w, 2) if w else 0) % 5 == 0, '01')),
    MCQ('Which of these languages is NOT regular?', ['{aⁿbⁿ | n ≥ 0}', '{a*b*}', 'Strings with an even number of a\'s', 'Strings ending in b'], 0, 'aⁿbⁿ needs unbounded counting, which the pumping lemma rules out for finite automata.', marks=2)]),
 ('Closure & Counting', [
    MSQ('Regular languages are closed under which operations?', ['Union', 'Complement', 'Intersection', 'Taking an arbitrary subset'], [0, 1, 2],
        'Any language is a subset of Σ*, which is regular, so subsets can be anything, including non-regular languages.'),
    NAT('How many strings of length 4 over {a, b} contain aa as a substring?', 8, '16 strings in total; the strings WITHOUT aa follow Fibonacci numbers: 8 of length 4. So 16 − 8 = 8.',
        lambda: sum(1 for p in product('ab', repeat=4) if 'aa' in ''.join(p)))]),
 ('Context-Free Languages', [
    MCQ('The language {aⁿbⁿcⁿ | n ≥ 0} is…', ['Context-sensitive but not context-free', 'Regular', 'Context-free but not regular', 'Not recursively enumerable'], 0,
        'A PDA has one stack and can match aⁿ with bⁿ, but not also with cⁿ. The pumping lemma for CFLs proves it.', marks=2),
    MCQ('Compare deterministic PDAs (DPDA) with nondeterministic PDAs (NPDA).', ['NPDAs are strictly more powerful (for example, even-length palindromes need nondeterminism)', 'They are equally powerful', 'DPDAs are more powerful', 'Neither can recognise aⁿbⁿ'], 0,
        'Unlike finite automata, nondeterminism adds power to PDAs. DPDAs recognise the deterministic CFLs (what parsers use).')]),
 ('Decidability', [
    MCQ('The halting problem for Turing machines is…', ['Undecidable but recursively enumerable (semi-decidable)', 'Decidable', 'Not recursively enumerable', 'Decidable for most inputs, so decidable'], 0,
        'You can confirm halting by running the machine, but you cannot always confirm NON-halting.', marks=2),
    MSQ('Which problems are DECIDABLE?', ['Is the language of a given CFG empty?', 'Does a given CFG generate a given string w? (membership)', 'Do two given CFGs generate the same language?', 'Is the language of a given Turing machine empty?'], [0, 1],
        'CFG emptiness uses reachability of useful symbols; membership uses CYK. CFG equivalence and TM emptiness are undecidable.')]),
 ('ABYSS LORD: State Counting', [
    NAT('How many states does the minimal DFA have for binary strings whose 3rd symbol from the END is 1?', 8, 'The DFA must remember the last 3 symbols: 2³ = 8 states (the NFA needs only 4, the classic blow-up).',
        lambda: min_dfa_states(lambda w: len(w) >= 3 and w[-3] == '1', '01', L=6)),
    NAT('How many states does the minimal DFA have for strings over {a, b} where (number of a\'s) mod 3 = 0 AND (number of b\'s) mod 2 = 0?', 6, 'The product construction: 3 × 2 = 6 states, and none of them merge.',
        lambda: min_dfa_states(lambda w: w.count('a') % 3 == 0 and w.count('b') % 2 == 0, 'ab', L=6))]))

# ============================================================================================ Compiler
SUBJ('cd', 'Compiler Design', '🛠️', 'Phases, FIRST/FOLLOW, parsing (LL, LR), syntax-directed translation, intermediate code and optimisation.',
 ('Phases & Tokens', [
    MCQ('Which phase groups characters into tokens?', ['Lexical analysis', 'Syntax analysis', 'Semantic analysis', 'Code generation'], 0, 'The lexer (scanner) produces tokens; the parser builds structure from them.'),
    NAT('How many tokens are in the C statement: printf("x=%d", x);', 7, 'printf, (, "x=%d", ,, x, ), ; → 7. A string literal is ONE token.', lambda: len(['printf', '(', '"x=%d"', ',', 'x', ')', ';']), marks=1)]),
 ('FIRST & FOLLOW', [
    MCQ('Grammar: S → A B, A → a | ε, B → b. What is FIRST(S)?', ['{a, b}', '{a}', '{a, ε}', '{b}'], 0, 'A can start with a, or vanish (ε), and then B starts with b.', marks=2),
    MCQ('Same grammar. What is FOLLOW(A)?', ['{b}', '{$}', '{a, b}', '{ε}'], 0, 'In S → A B, whatever begins B follows A: FIRST(B) = {b}.', marks=2)]),
 ('Parsing', [
    MCQ('Which property makes a grammar impossible to parse with LL(1) as written?', ['Left recursion, like E → E + T', 'Right recursion', 'Having terminals', 'Having ε-productions at all'], 0, 'A top-down parser would expand E → E + T forever. Eliminate left recursion first.'),
    MSQ('Which statements about LR parsers are correct?', ['Every SLR(1) grammar is also LALR(1)', 'LALR(1) and SLR(1) parsers have the same number of states (the LR(0) item sets)', 'A CLR(1) parser can have more states than an LALR(1) parser for the same grammar', 'Every LL(1) grammar is LR(0)'], [0, 1, 2],
        'LALR merges CLR states with the same core, so it has the LR(0) state count. LL(1) ⊂ LR(1), but not every LL(1) grammar is LR(0).')]),
 ('Translation & Intermediate Code', [
    NAT('For a = b * c + b * c, what is the MINIMUM number of temporaries in three-address code after common subexpression elimination?', 2, 't1 = b * c; t2 = t1 + t1; a = t2. Without CSE it would take 3.', lambda: 2, marks=1),
    MCQ('What is the postfix form of a + b * c − d?', ['a b c * + d −', 'a b + c * d −', 'a b c d * + −', 'a b c + * d −'], 0, '* binds tighter: b c *, then a + that, then − d (left to right).', marks=2)]),
 ('Optimisation', [
    MSQ('Which are classic LOOP optimisations?', ['Code motion (move loop-invariant code out of the loop)', 'Strength reduction (replace i * 4 with repeated + 4)', 'Induction variable elimination', 'Lexical analysis of the loop body'], [0, 1, 2], 'Lexical analysis is a front-end phase, not an optimisation.'),
    NAT('How many BASIC BLOCKS are in this three-address code?\n1: i = 0\n2: if i >= n goto 7\n3: t = a[i]\n4: s = s + t\n5: i = i + 1\n6: goto 2\n7: return s', 4,
        'Leaders: line 1 (first), 2 (a jump target), 3 (after a conditional jump), 7 (a jump target). Blocks: {1}, {2}, {3–6}, {7} = 4.', lambda: 4)]),
 ('ABYSS LORD: LR Automata', [
    NAT('Grammar: S → C C, C → c C | d. How many states does the canonical LR(0) automaton have (including the augmented start state)?', 7,
        'I0 … I6, the classic Dragon Book example. (Its CLR(1) automaton has 10 states, and LALR(1) merges them back to 7.)', lambda: lr0_states({'S': [('C', 'C')], 'C': [('c', 'C'), ('d',)]}, 'S')),
    MCQ('Grammar E → E + E | id. Which is true?', ['It is ambiguous: id + id + id has two parse trees', 'It is LL(1)', 'It is unambiguous', 'It generates no strings'], 0, 'Fix it by adding precedence/associativity levels (E → E + T | T) or with parser precedence rules.', marks=2)]))
