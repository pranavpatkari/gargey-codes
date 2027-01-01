# 📖 GATE 2027 teaching lessons (v1.45) for every Tier 1 technical topic in content37.SYLLABUS (PDS, OS, DBMS,
# Discrete Maths & Probability, COA). General Aptitude is taught by the NQT lessons. Same shape as the NQT lessons:
# idea, rules, worked examples (numeric ones carry calc/v), traps, plus a 🏯 simpler story (content39 style) and
# links to practise (PYQs and simulators). verify25.py checks coverage and every calc() == v.
from math import comb, ceil, floor, log2, gcd
from content35 import LS, X
from content39 import Z


def lru_faults(refs, frames):
    mem, f = [], 0
    for r in refs:
        if r in mem: mem.remove(r)
        else:
            f += 1
            if len(mem) == frames: mem.pop(0)
        mem.append(r)
    return f


def static_rec():   # int f(int n){ static int s = 0; s += n; if (n <= 1) return s; return f(n - 1); }  f(3); then x = f(3)
    s = [0]
    def f(n):
        s[0] += n
        return s[0] if n <= 1 else f(n - 1)
    f(3)
    return f(3)


def postfix(tokens):
    st = []
    for t in tokens.split():
        if t in '+-*/':
            b, a = st.pop(), st.pop()
            st.append({'+': a + b, '-': a - b, '*': a * b, '/': a // b}[t])
        else: st.append(int(t))
    return st[0]


def rr2():   # Round Robin q = 2: P1 (0, 5), P2 (0, 3); returns average turnaround
    q, t, rem, order, ct = 2, 0, {'P1': 5, 'P2': 3}, ['P1', 'P2'], {}
    while order:
        p = order.pop(0); run = min(q, rem[p]); t += run; rem[p] -= run
        if rem[p]: order.append(p)
        else: ct[p] = t
    return (ct['P1'] + ct['P2']) / 2


def sstf(head, reqs):
    tot, pending = 0, list(reqs)
    while pending:
        n = min(pending, key=lambda r: abs(r - head)); tot += abs(n - head); head = n; pending.remove(n)
    return tot


PDS = '📜 PDS PYQs'
L = {}
# ======================= PDS =======================
L['pds0'] = dict(lesson=LS('C questions in GATE test how memory really works: where a variable lives (scope and storage duration), what a function receives (a copy), and what pointer expressions mean. Trace them like the machine does, one statement at a time.',
  ['A static local is initialised once and keeps its value between calls (static storage duration); ordinary locals are fresh on every call',
   'C passes everything by value: to change the caller\'s variable, pass its address and write through *p',
   'p + i moves i ELEMENTS; a[i] is *(a + i); an array parameter is really a pointer, so sizeof inside the function gives the pointer size',
   '*p++ is *(p++) (use, then move the pointer); ++*p increments the pointed-to value',
   'For recursion, draw one box per call (its stack frame) and write what each box returns'],
  [X('int f(int n) { static int s = 0; s += n; if (n <= 1) return s; return f(n - 1); }\nmain calls f(3); and then x = f(3);. What is x?',
     ['First call: s = 3, then f(2): s = 5, then f(1): s = 6, returns 6. s stays 6 (static).', 'Second call: s = 6 + 3 = 9, f(2): 11, f(1): 12.', 'x = 12. With an ordinary local s, the answer would be 1 every time.'], '12', static_rec, 12),
   X('int a[] = {10, 20, 30, 40}; int *p = a + 1; What are *p + 1 and *(p + 2)?',
     ['p points at a[1] = 20.', '*p + 1: dereference first, then add: 21.', '*(p + 2): move 2 elements to a[3] = 40.'], '21 and 40', lambda: 20 + 1, 21)],
  ['Thinking a static local is reset at every call.', 'Reading *p + 1 as *(p + 1).']),
  simple=Z('The Library keeps two kinds of notebooks. A static notebook stays on the shelf between visits; an ordinary local notebook is burnt when you leave the room and a blank one is handed out next time.',
    ['static: remembered between calls.', 'Parameters are copies unless you pass an address.'],
    'Mo visits the shelf 3 times; each visit he adds 2 stones to a static pouch that starts at 0. What is in it after the third visit?',
    ['Visit 1: 2.', 'Visit 2: 4 (the pouch was kept).', 'Visit 3: 6.'], '6 stones', lambda: 2 * 3, 6),
  links=[(PDS, 'gpq:pds'), ('🖨️ Output Lab (C tracing)', 'olab')])
L['pds1'] = dict(lesson=LS('A stack is last-in first-out (LIFO); a queue is first-in first-out (FIFO). GATE asks you to evaluate postfix expressions, convert infix to postfix, and reason about queues built from stacks or arrays.',
  ['Postfix evaluation: push operands; on an operator pop b then a, push a op b', 'Infix → postfix: output operands; push operators, first popping those of higher (or equal, for left-associative) precedence; ( pushes, ) pops until (',
   '^ is right-associative: a ^ b ^ c = a ^ (b ^ c)', 'Circular queue of size n: full when (rear + 1) % n == front (one slot left empty)',
   'Queue from two stacks: amortised O(1) per operation'],
  [X('Evaluate the postfix expression 6 2 3 + − 3 8 2 / + *', ['6, then 2 3 + = 5 → 6 − 5 = 1.', 'Push 3, then 8 2 / = 4 → 3 + 4 = 7.', '1 × 7 = 7.'], '7', lambda: postfix('6 2 3 + - 3 8 2 / + *'), 7),
   X('Convert a + b * c − d / e to postfix.', ['* binds tighter than +: b c * forms first → a b c * +.', 'Then − with d / e: d e /.', 'Result: a b c * + d e / −.'], 'a b c * + d e / −')],
  ['Popping in the wrong order: for a − b, the FIRST pop is b.', 'Treating ^ as left-associative.']),
  simple=Z('A stack is the pile of scrolls on Master Lin\'s desk: the last scroll placed is the first one read. A queue is the line at the sect gate: first to arrive, first to enter.',
    ['Stack: last in, first out.', 'Queue: first in, first out.'],
    'Mo stacks scrolls A, B, C, then takes 2 off the top. Which scroll is left?',
    ['Pile from bottom: A, B, C.', 'Take C, then B.', 'A is left.'], 'A'),
  links=[(PDS, 'gpq:pds')])
L['pds2'] = dict(lesson=LS('A linked list stores each element in a node that points to the next. Insertions and deletions are pointer changes, so the trick questions are about doing those changes in the right order.',
  ['Insert after node p: new->next = p->next; then p->next = new (two pointer changes, in this order)', 'Delete needs the PREVIOUS node: prev->next = cur->next',
   'Reverse with three pointers prev, cur, next: next = cur->next; cur->next = prev; prev = cur; cur = next', 'Middle: slow moves 1, fast moves 2; when fast reaches the end, slow is at the middle',
   'Cycle detection (Floyd): slow and fast meet inside a cycle if one exists'],
  [X('A list has 7 nodes. Slow moves 1 step and fast 2 steps, both starting at node 1, until fast reaches the last node. Where is slow?', ['Fast visits 1, 3, 5, 7: three moves.', 'Slow makes three moves: 1 → 2 → 3 → 4.', 'Slow is at node 4, the middle.'], 'node 4', lambda: 7 // 2 + 1, 4),
   X('Reverse 1 → 2 → 3. Show prev after each step.', ['Start prev = NULL, cur = 1. Point 1 back to NULL: prev = 1.', 'Point 2 back to 1: prev = 2.', 'Point 3 back to 2: prev = 3, the new head: 3 → 2 → 1.'], '3 → 2 → 1')],
  ['Setting p->next = new before saving p->next (the rest of the list is lost).', 'Trying to delete a node without access to the previous one.']),
  simple=Z('A linked list is a chain of disciples, each holding only the sleeve of the next one. To add someone, the newcomer must grab the next sleeve BEFORE the one in front lets go.',
    ['Save the next link first, then relink.', 'To remove someone you need the person behind them.'],
    'Seven disciples stand in a chain. Yan walks 1 step at a time and Mo 2 steps at a time from the first. When Mo reaches the last, where is Yan?',
    ['Mo: 1 → 3 → 5 → 7 (3 moves).', 'Yan: 1 → 2 → 3 → 4.', 'Yan is at the 4th, the middle.'], '4th disciple', lambda: 4, 4),
  links=[(PDS, 'gpq:pds')])
L['pds3'] = dict(lesson=LS('Trees questions are counting formulas plus traversals. In a binary search tree (BST), left < node < right, so an inorder traversal is sorted.',
  ['Traversals: preorder N L R, inorder L N R, postorder L R N', 'Max nodes with height h (root at height 0): 2^(h+1) − 1; min height for n nodes: ⌈log₂(n + 1)⌉ − 1',
   'Leaves = (nodes with two children) + 1: n₀ = n₂ + 1', 'Number of distinct BST shapes with n keys = Catalan number C(2n, n) / (n + 1)',
   'BST delete with two children: replace by the inorder successor (or predecessor)'],
  [X('A binary tree has 9 nodes with two children. How many leaves does it have?', ['Use n₀ = n₂ + 1.', 'n₂ = 9.', 'Leaves = 10.'], '10', lambda: 9 + 1, 10),
   X('How many distinct BSTs can be built from 4 distinct keys?', ['Catalan: C(2n, n) / (n + 1) with n = 4.', 'C(8, 4) = 70.', '70 / 5 = 14.'], '14', lambda: comb(8, 4) // 5, 14)],
  ['Mixing height conventions (root at height 0 or 1): read the question.', 'Forgetting that inorder of a BST is sorted, which instantly gives one traversal.']),
  simple=Z('A sect tree: every elder has at most two disciples. An elder with two disciples "splits" the line; each split adds exactly one more leaf (a disciple with no students).',
    ['Leaves = two-child elders + 1.', 'Inorder of a BST lists keys in sorted order.'],
    'In a sect tree, 5 elders have two disciples each. How many disciples have no students?',
    ['Each two-child elder adds one leaf to the single starting leaf.', '5 + 1.', '= 6.'], '6', lambda: 5 + 1, 6),
  links=[(PDS, 'gpq:pds')])
L['pds4'] = dict(lesson=LS('A binary heap is a complete binary tree stored in an array, where every parent is ≥ its children (max-heap) or ≤ (min-heap). Insert bubbles up, delete bubbles down.',
  ['0-based array: children of i are 2i + 1 and 2i + 2; parent is ⌊(i − 1)/2⌋ (1-based: 2i, 2i + 1, ⌊i/2⌋)', 'Insert: append at the end, swap up while bigger than the parent: O(log n)',
   'Delete max: move the last element to the root, swap down with the larger child: O(log n)', 'Build-heap bottom-up is O(n), not O(n log n)',
   'A heap with n nodes has ⌈n/2⌉ leaves'],
  [X('Insert 60 into the max-heap [50, 30, 40, 10, 20].', ['Append: [50, 30, 40, 10, 20, 60]; 60 is at index 5, parent index 2 (40): swap.', 'Now index 2, parent index 0 (50): swap.', 'Result: [60, 30, 50, 10, 20, 40].'], '[60, 30, 50, 10, 20, 40]'),
   X('How many leaves does a heap with 10 nodes have?', ['Leaves = ⌈n/2⌉.', '⌈10/2⌉ = 5.', 'They are at indices 5 to 9 (0-based).'], '5', lambda: ceil(10 / 2), 5)],
  ['Using 1-based formulas on a 0-based array.', 'Saying build-heap is O(n log n).']),
  simple=Z('A heap is the sect hierarchy: every elder must be stronger than the disciples under him. A strong newcomer joins at the bottom and duels his way up, one elder at a time.',
    ['New member starts at the end and swaps up.', 'The strongest is always at the top.'],
    'Elders by strength in hierarchy order: 50, 30, 40. A newcomer of strength 45 joins under elder 40. How many duels does he win?',
    ['He beats 40 (45 > 40) and moves up.', 'Next is 50: he loses (45 < 50).', 'He wins 1 duel.'], '1', lambda: 1, 1),
  links=[(PDS, 'gpq:pds'), ('🧩 Heap simulator', 'pzp:heap')])
L['pds5'] = dict(lesson=LS('A graph can be stored as an adjacency matrix (V × V table) or adjacency lists (a list of neighbours per vertex). The choice changes space and running time.',
  ['Matrix: O(V²) space, edge check O(1), listing neighbours O(V)', 'Lists: O(V + E) space, listing neighbours O(degree); better for sparse graphs',
   'Undirected: sum of degrees = 2E (handshaking lemma); an undirected list stores each edge twice', 'Max edges: V(V − 1)/2 undirected, V(V − 1) directed (no self-loops)'],
  [X('An undirected graph has degrees 3, 3, 2, 2, 2. How many edges?', ['Sum of degrees = 12.', 'Sum = 2E.', 'E = 6.'], '6', lambda: (3 + 3 + 2 + 2 + 2) // 2, 6),
   X('An undirected graph has 100 vertices and 300 edges. How many entries do the adjacency lists hold in total?', ['Each undirected edge appears in both endpoints\' lists.', '2 × 300.', '= 600 entries (the matrix would need 10,000 cells).'], '600', lambda: 2 * 300, 600)],
  ['Forgetting that undirected edges appear twice in adjacency lists.', 'Using V² space reasoning for lists.']),
  simple=Z('The sect map can be a giant table with a box for every pair of halls, or a short list per hall naming only its neighbours. For a sect with few paths, the lists use far less paper.',
    ['Table (matrix): V × V boxes.', 'Lists: one entry per path end.'],
    'Five halls; their path counts are 3, 3, 2, 2, 2. How many paths are there?',
    ['Every path touches two halls, so it is counted twice.', 'Total counts = 12.', '12 ÷ 2 = 6 paths.'], '6', lambda: 12 // 2, 6),
  links=[(PDS, 'gpq:pds')])
# ======================= OS =======================
OSP = '📜 OS PYQs'
L['os0'] = dict(lesson=LS('A process is a running program with its own address space; threads are lighter units inside one process that share its memory. A system call is how a program asks the kernel for a service (switching from user mode to kernel mode).',
  ['fork() creates a child that is a copy of the parent; both continue after the call. fork returns 0 in the child and the child\'s PID in the parent',
   'n fork() calls executed one after another by every process → 2ⁿ processes (2ⁿ − 1 new children)', 'Threads share code, data, heap and open files; each thread has its own stack and registers',
   'IPC: pipes, message queues, shared memory (fastest, needs synchronisation), signals', 'A context switch between threads of the same process is cheaper than between processes'],
  [X('for (i = 0; i < 3; i++) fork(); printf("x"); How many times is x printed?', ['Each fork doubles the number of processes: 1 → 2 → 4 → 8.', 'All 8 processes reach printf.', 'x is printed 8 times (7 children were created).'], '8', lambda: 2 ** 3, 8),
   X('Which of these is NOT shared by threads of one process: heap, global variables, stack, open files?', ['Heap, globals and open files belong to the process.', 'Each thread needs its own call chain.', 'So the stack is per-thread.'], 'the stack')],
  ['Counting only the children (7) when the question asks how many processes print.', 'Thinking threads have separate heaps.']),
  simple=Z('fork() is a cultivation clone technique: the disciple splits into two identical copies, and BOTH continue from the same moment. If every copy uses the technique again, the number doubles each time.',
    ['Each fork doubles the processes.', 'Threads are helpers who share one cave but each keep their own notebook (stack).'],
    'Mo uses the clone technique, then every copy uses it again, and again. How many Mos are there?',
    ['1 → 2.', '2 → 4.', '4 → 8.'], '8', lambda: 8, 8),
  links=[(OSP, 'gpq:os')])
L['os1'] = dict(lesson=LS('When processes share data, the code that touches it (the critical section) must be protected. Semaphores are counters with atomic wait (P) and signal (V) operations.',
  ['A solution must give mutual exclusion, progress, and bounded waiting', 'P(S): S = S − 1, block if the result is negative; V(S): S = S + 1, wake a waiter if any',
   'A counting semaphore\'s value = free resources (if ≥ 0) or −(number of waiters) (if negative)', 'Binary semaphore / mutex: value 0 or 1',
   'Producer–consumer: empty = N, full = 0, mutex = 1. Always P(empty) BEFORE P(mutex), or the producer can sleep holding the mutex → deadlock'],
  [X('A counting semaphore S = 10. Then 6 P operations and 4 V operations are done. What is S?', ['Each P subtracts 1: 10 − 6 = 4.', 'Each V adds 1: 4 + 4.', 'S = 8.'], '8', lambda: 10 - 6 + 4, 8),
   X('S starts at 2. Five processes each do P(S). How many are blocked, and what is S?', ['S goes 1, 0, −1, −2, −3.', 'The 3 processes that made it negative are blocked.', 'S = −3: three waiters.'], '3 blocked, S = −3', lambda: 2 - 5, -3)],
  ['Swapping P(mutex) and P(empty) in producer–consumer.', 'Thinking a semaphore can never be negative (in the classic definition it can).']),
  simple=Z('The sect\'s meditation cave has 10 mats. A semaphore is the gatekeeper\'s count: each disciple who enters takes a mat (P), each who leaves returns one (V). When there are none, newcomers wait at the gate.',
    ['P = take a mat (−1).', 'V = return a mat (+1).'],
    'The cave has 10 mats. 6 disciples enter, then 4 leave. How many free mats are there?',
    ['10 − 6 = 4.', '4 + 4 = 8.', '8 free mats.'], '8', lambda: 8, 8),
  links=[(OSP, 'gpq:os')])
L['os2'] = dict(lesson=LS('Deadlock: a set of processes each waits for a resource held by another. It needs four conditions at once; prevention breaks one of them, avoidance (Banker\'s algorithm) only grants requests that keep the system in a safe state.',
  ['Four conditions: mutual exclusion, hold and wait, no preemption, circular wait', 'Safe state: some order exists in which every process can get its maximum need and finish',
   "Banker's: Need = Max − Allocation; repeatedly pick a process with Need ≤ Available, then Available += its Allocation", 'n processes each needing at most k units of one resource: no deadlock is possible if units ≥ n(k − 1) + 1',
   'Resource-allocation graph: with single-instance resources, a cycle means deadlock'],
  [X('3 processes each need at most 2 units of a resource. What is the minimum number of units that guarantees no deadlock?', ['Worst case: each holds k − 1 = 1 unit and waits.', '3 × 1 = 3 units held, so one more unit lets someone finish.', 'Minimum = 3 × (2 − 1) + 1 = 4.'], '4', lambda: 3 * (2 - 1) + 1, 4),
   X('Available = 3. Allocation/Need: P0 1/2, P1 2/4, P2 3/1. Is the state safe?', ['P0 needs 2 ≤ 3: run it, Available = 3 + 1 = 4.', 'P2 needs 1 ≤ 4: Available = 7. P1 needs 4 ≤ 7: done.', 'Safe sequence P0 → P2 → P1.'], 'safe (P0, P2, P1)')],
  ['Using n × k instead of n(k − 1) + 1.', 'Thinking an unsafe state is already a deadlock (it only MAY lead to one).']),
  simple=Z('Three disciples each need 2 spirit swords to train. If every one grabs just one sword and refuses to let go, all wait forever. The Library\'s rule: always keep one spare sword beyond "everyone holds one less than they need".',
    ['Worst case: everyone holds k − 1.', 'One extra unit breaks the deadlock.'],
    '4 disciples each need 3 swords. How many swords guarantee no deadlock?',
    ['Worst case: each holds 2 → 8 swords.', 'One more lets someone finish.', '8 + 1 = 9.'], '9', lambda: 4 * (3 - 1) + 1, 9),
  links=[(OSP, 'gpq:os'), ("🧩 Banker's simulator", 'pzp:banker')])
L['os3'] = dict(lesson=LS('CPU scheduling numericals are bookkeeping: draw a Gantt chart, read off completion times, then compute turnaround and waiting times.',
  ['Turnaround time TAT = completion − arrival; waiting time WT = TAT − burst', 'FCFS: in arrival order (convoy effect). SJF: shortest burst first; SRTF is its preemptive version and gives the minimum average WT',
   'Round Robin with quantum q: run up to q, then go to the back of the queue', 'Priority scheduling can starve low-priority jobs; aging fixes it',
   'Response time = first time on the CPU − arrival'],
  [X('FCFS: P1 (arrival 0, burst 5), P2 (1, 3), P3 (2, 8). Average waiting time?', ['Completion: P1 5, P2 8, P3 16.', 'TAT: 5, 7, 14. WT = TAT − burst: 0, 4, 6.', 'Average WT = 10 / 3 = 3.33.'], '3.33', lambda: (0 + 4 + 6) / 3, 3.33),
   X('Round Robin q = 2: P1 (0, 5), P2 (0, 3), P1 first. Average turnaround time?', ['Gantt: P1 0–2, P2 2–4, P1 4–6, P2 6–7, P1 7–8.', 'Completion: P1 8, P2 7 (both arrived at 0).', 'Average TAT = (8 + 7) / 2 = 7.5.'], '7.5', rr2, 7.5)],
  ['Subtracting burst from completion without subtracting arrival.', 'Forgetting that a process arriving during a quantum joins the queue BEFORE the preempted one (in the usual convention).']),
  simple=Z('Disciples queue to use the one training dummy. Waiting time is how long each stood in line; the sect wants the average as small as possible, so letting short sessions go first helps everyone.',
    ['TAT = finish − arrival.', 'Wait = TAT − own training time.'],
    'Mo (5 min) and Yan (1 min) arrive together. If Yan goes first, what is the average wait?',
    ['Yan waits 0, then Mo waits 1.', 'Total 1.', 'Average 0.5 min (Mo first would give 2.5).'], '0.5 min', lambda: (0 + 1) / 2, 0.5),
  links=[(OSP, 'gpq:os'), ('🧩 CPU scheduling simulator', 'pzp:sched')])
L['os4'] = dict(lesson=LS('Disk scheduling decides the order in which pending cylinder requests are served to reduce total head movement.',
  ['FCFS: in order. SSTF: always the nearest pending request (can starve far requests)', 'SCAN (elevator): go to the end of the disk in one direction, then reverse',
   'C-SCAN: go to the end, jump back to cylinder 0, continue in the same direction (uniform wait)', 'LOOK / C-LOOK: like SCAN / C-SCAN but turn at the last request, not the disk end'],
  [X('Head at 50; requests 82, 170, 43, 140, 24, 16, 190. Total head movement with SSTF?', ['50 → 43 (7) → 24 (19) → 16 (8).', '16 → 82 (66) → 140 (58) → 170 (30) → 190 (20).', 'Total = 208 cylinders.'], '208', lambda: sstf(50, [82, 170, 43, 140, 24, 16, 190]), 208),
   X('Same requests, SCAN moving towards higher cylinders, disk 0–199. Total movement?', ['Up to the end: 199 − 50 = 149.', 'Then back down to 16: 199 − 16 = 183.', 'Total = 332.'], '332', lambda: (199 - 50) + (199 - 16), 332)],
  ['Forgetting that SCAN goes all the way to the disk end (LOOK does not).', 'Counting the jump back in C-SCAN differently from the question\'s convention.']),
  simple=Z('The Library\'s ladder slides along endless shelves. Each request is a shelf number; the librarian wants to slide the ladder as little as possible.',
    ['SSTF: always go to the nearest request.', 'SCAN: sweep to the end, then turn back.'],
    'The ladder is at shelf 50; requests are 43 and 60. With nearest-first, how far does it slide?',
    ['43 is 7 away, 60 is 10 away: go to 43 first (7).', 'Then 43 → 60: 17.', 'Total 24.'], '24', lambda: sstf(50, [43, 60]), 24),
  links=[(OSP, 'gpq:os'), ('🧩 Disk scheduling simulator', 'pzp:disk')])
L['os5'] = dict(lesson=LS('Paging splits memory into fixed-size pages and frames; a page table maps one to the other. Address-bit splits, page-table sizes, TLB access times and page-replacement faults are the classic numericals.',
  ['Logical address = page number | offset; offset bits = log₂(page size)', 'Page table size = number of pages × entry size',
   'With a TLB: EMAT = h(t + m) + (1 − h)(t + 2m) (t = TLB time, m = memory time)', 'FIFO can show Belady\'s anomaly (more frames, more faults); LRU and Optimal cannot',
   'Effective access with page faults: (1 − p) × m + p × fault service time'],
  [X('32-bit logical addresses, 4 KB pages, 4-byte page-table entries. Size of the page table?', ['Offset = log₂(4096) = 12 bits, so 20 bits of page number: 2²⁰ pages.', '2²⁰ × 4 bytes.', '= 4 MB.'], '4 MB', lambda: 2 ** 20 * 4 / 2 ** 20, 4),
   X('TLB 20 ns, memory 100 ns, TLB hit ratio 0.8. Effective memory access time?', ['Hit: 20 + 100 = 120 ns. Miss: 20 + 100 + 100 = 220 ns.', '0.8 × 120 + 0.2 × 220.', '= 96 + 44 = 140 ns.'], '140 ns', lambda: 0.8 * 120 + 0.2 * 220, 140),
   X('LRU with 3 frames, references 7 0 1 2 0 3 0 4. Page faults?', ['7, 0, 1: 3 faults. 2 replaces 7 (LRU): 4.', '0 hits. 3 replaces 1: 5. 0 hits.', '4 replaces 2: 6 faults.'], '6', lambda: lru_faults([7, 0, 1, 2, 0, 3, 0, 4], 3), 6)],
  ['Forgetting the second memory access on a TLB miss.', 'Using bits instead of bytes for the entry size.']),
  simple=Z('The Library is too big for the reading room, so books are split into equal chapters (pages) that are fetched into a few desks (frames). A small index card (TLB) remembers where recent chapters sit, saving a trip to the big catalogue.',
    ['Address = chapter number + line within the chapter.', 'Index card hit: one trip; miss: two trips.'],
    'A card lookup takes 1 minute, a catalogue trip 10. With the card right 9 times out of 10, what is the average time?',
    ['Hit: 1 + 10 = 11. Miss: 1 + 10 + 10 = 21.', '0.9 × 11 + 0.1 × 21.', '= 9.9 + 2.1 = 12 minutes.'], '12 minutes', lambda: 0.9 * 11 + 0.1 * 21, 12),
  links=[(OSP, 'gpq:os'), ('🧩 Paging simulator', 'pzp:paging'), ('🧩 Page replacement simulator', 'pzp:page')])
L['os6'] = dict(lesson=LS('A file system maps files to disk blocks. GATE asks about allocation methods and the maximum file size an inode can address.',
  ['Contiguous allocation: fast, but external fragmentation. Linked: no fragmentation, slow random access. Indexed: an index block of pointers',
   'Unix inode: some direct pointers, then single, double, triple indirect blocks', 'Pointers per block = block size / pointer size',
   'Max file size = (direct + p + p² + p³) × block size, where p = pointers per block'],
  [X('An inode has 10 direct pointers and 1 single indirect pointer; blocks are 1 KB and pointers 4 bytes. Maximum file size?', ['Pointers per block p = 1024 / 4 = 256.', 'Blocks reachable: 10 + 256 = 266.', '266 × 1 KB = 266 KB.'], '266 KB', lambda: (10 + 1024 // 4) * 1, 266),
   X('Add one double indirect pointer to the same inode. How many more KB?', ['Double indirect reaches p² blocks.', '256² = 65,536 blocks.', '65,536 KB (64 MB) more.'], '65,536 KB', lambda: (1024 // 4) ** 2, 65536)],
  ['Forgetting to divide the block size by the pointer size.', 'Adding the indirect block itself as data.']),
  simple=Z('Each scroll\'s record card has 10 slots naming pages directly. One more slot names a helper card full of page numbers, which lets one card reach many more pages.',
    ['Direct slots point at pages.', 'An indirect slot points at a card of page numbers.'],
    'A helper card holds 8 page numbers. With 2 direct slots and 1 helper slot, how many pages can a scroll have?',
    ['Direct: 2.', 'Helper card: 8.', '2 + 8 = 10 pages.'], '10', lambda: 2 + 8, 10),
  links=[(OSP, 'gpq:os')])
# ======================= DBMS =======================
DBP = '📜 DBMS PYQs'
L['dbms0'] = dict(lesson=LS('The ER model describes entities, their attributes and relationships. GATE asks how many tables you need when converting it to the relational model.',
  ['Strong entity → one table; multivalued attribute → its own table', '1 : N relationship → no new table: put the "1" side\'s key as a foreign key in the "N" side',
   'M : N relationship → a separate table with both keys (its primary key is the pair)', '1 : 1 → merge into either side (or both, with total participation)',
   'Weak entity → table with the owner\'s key + its partial key'],
  [X('E1 and E2 are linked by an M : N relationship R. Minimum number of tables?', ['E1 and E2 each need a table.', 'M : N needs its own table R(key1, key2, …).', '3 tables.'], '3', lambda: 3, 3),
   X('E1 and E2 are linked by a 1 : N relationship. Minimum number of tables?', ['Put E1\'s key into E2 as a foreign key.', 'No relationship table is needed.', '2 tables.'], '2', lambda: 2, 2)],
  ['Creating a table for every relationship, including 1 : N.', 'Forgetting that multivalued attributes need their own table.']),
  simple=Z('Disciples and techniques: many disciples learn many techniques, so the Library needs a third ledger just to record "who learns what". If each technique had only one teacher, his name could simply be written on the technique\'s page.',
    ['Many-to-many → extra table.', 'One-to-many → foreign key on the many side.'],
    'Halls and disciples (each disciple in one hall), plus disciples and techniques (many-to-many). Minimum tables?',
    ['Hall, Disciple, Technique: 3.', 'Hall–Disciple is 1 : N: no extra table.', 'Disciple–Technique is M : N: +1. Total 4.'], '4', lambda: 3 + 1, 4),
  links=[(DBP, 'gpq:dbms')])
L['dbms1'] = dict(lesson=LS('Relational algebra is the set of operations on tables that SQL is built on. Tuple relational calculus says WHAT to retrieve with logic formulas instead of how.',
  ['σ (select) filters rows; π (project) keeps columns and removes duplicates', '× (cross product): |R| × |S| rows; natural join ⋈ matches equal common attributes (no common attributes = cross product)',
   'Division R ÷ S answers "for all" questions (students who took ALL courses)', 'Set operations ∪ ∩ − need union-compatible relations',
   'Safe TRC expressions only return values from the database'],
  [X('R has 3 tuples and S has 4 tuples, with no common attributes. How many tuples in R ⋈ S?', ['With no common attributes, the natural join is the cross product.', '3 × 4.', '12 tuples.'], '12', lambda: 3 * 4, 12),
   X('Enrolled(student, course) ÷ Courses(course) returns what?', ['Division keeps the student values paired with EVERY course.', 'It is the "for all" operator.', 'Students enrolled in all courses.'], 'students enrolled in every course')],
  ['Forgetting that π removes duplicates (SQL SELECT does not, without DISTINCT).', 'Using join where the question says "all" (that is division).']),
  simple=Z('Relational algebra is the Library\'s set of sorting spells: one keeps only certain rows, one keeps only certain columns, one pairs every page of one book with every page of another.',
    ['σ picks rows, π picks columns.', '× pairs everything with everything.'],
    'Book A has 5 pages and book B has 6. Pairing every page of A with every page of B gives how many pairs?',
    ['Each of the 5 pages pairs with 6.', '5 × 6.', '30 pairs.'], '30', lambda: 30, 30),
  links=[(DBP, 'gpq:dbms')])
L['dbms2'] = dict(lesson=LS('SQL output questions test GROUP BY, HAVING, joins and, above all, NULL: any comparison with NULL is UNKNOWN, which WHERE treats as not true.',
  ['Logical order: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY', 'HAVING filters groups (can use aggregates); WHERE filters rows (cannot)',
   'COUNT(*) counts rows; COUNT(col) skips NULLs; AVG, SUM, MAX ignore NULLs', 'x = NULL and x <> NULL are UNKNOWN; use IS NULL',
   'LEFT JOIN keeps every left row, filling NULLs; NOT IN with a NULL in the subquery returns no rows'],
  [X('Column x holds 1, 2, NULL, 2. What are COUNT(*), COUNT(x), COUNT(DISTINCT x) and AVG(x)?', ['COUNT(*) = 4 rows. COUNT(x) skips NULL = 3.', 'DISTINCT non-null values: 1, 2 → 2.', 'AVG ignores NULL: (1 + 2 + 2) / 3 = 1.67.'], '4, 3, 2, 1.67', lambda: (1 + 2 + 2) / 3, 1.67),
   X('Same column: how many rows does WHERE x <> 2 return?', ['1 <> 2 is true: kept.', 'NULL <> 2 is UNKNOWN: dropped.', 'Only 1 row.'], '1', lambda: 1, 1)],
  ['Thinking AVG divides by all rows (NULLs included).', 'Expecting WHERE x <> 2 to return the NULL row.']),
  simple=Z('NULL is a blank page in the ledger: not zero, just unknown. Ask "is this page different from 2?" and the Library answers "I don\'t know", so the page is left out.',
    ['Comparisons with NULL are unknown.', 'Aggregates skip NULLs (except COUNT(*)).'],
    'Disciples\' scores: 4, NULL, 8. What is the average score?',
    ['Skip the blank page.', '(4 + 8) / 2.', '= 6.'], '6', lambda: (4 + 8) / 2, 6),
  links=[(DBP, 'gpq:dbms')])
L['dbms3'] = dict(lesson=LS('A functional dependency X → Y says X determines Y. The closure X⁺ (everything X determines) finds keys: X is a superkey if X⁺ contains all attributes; a candidate key is a minimal superkey.',
  ['Closure: start with X, keep adding the right side of any FD whose left side is already inside', 'Attributes that never appear on a right side MUST be in every candidate key',
   'Prime attribute: part of some candidate key', 'If K is a candidate key of n attributes total, the superkeys containing K number 2^(n − |K|)',
   'Armstrong\'s axioms: reflexivity, augmentation, transitivity'],
  [X('R(A, B, C, D, E) with A → B, B → C, CD → E. Find the candidate key.', ['A and D never appear on a right side, so both are in every key.', 'AD⁺: A → B → C; CD → E: AD⁺ = ABCDE.', 'AD is the (only) candidate key.'], 'AD'),
   X('R(A, B, C, D) has candidate key A only. How many superkeys?', ['Every superkey must contain A.', 'B, C, D can each be in or out: 2³.', '8 superkeys.'], '8', lambda: 2 ** 3, 8)],
  ['Stopping the closure too early (keep looping until nothing changes).', 'Missing that never-on-the-right attributes are mandatory.']),
  simple=Z('An FD is a Library chain: knowing a disciple\'s ID tells you his hall, and knowing his hall tells you its elder. The closure is everything you can learn by following chains from what you know.',
    ['Follow every chain until nothing new appears.', 'A key is a smallest set that reveals everything.'],
    'ID → hall, hall → elder, elder → sect. Starting from ID, how many facts (including ID) do you know?',
    ['ID, then hall.', 'Then elder, then sect.', '4 facts.'], '4', lambda: 4, 4),
  links=[(DBP, 'gpq:dbms')])
L['dbms4'] = dict(lesson=LS('Normal forms remove redundancy caused by bad dependencies. Check each FD against the rules, and check decompositions for losslessness and dependency preservation.',
  ['1NF: atomic values. 2NF: no non-prime attribute depends on PART of a candidate key', '3NF: for every X → A, X is a superkey OR A is prime',
   'BCNF: for every non-trivial X → A, X is a superkey (stricter than 3NF; may lose dependencies)', 'Lossless join: the common attributes of R1 and R2 are a key of R1 or of R2',
   'A relation with only single-attribute candidate keys is automatically in 2NF'],
  [X('R(A, B, C) with A → B and B → C (key A). Highest normal form?', ['Key A is a single attribute: 2NF holds.', 'B → C: B is not a superkey and C is not prime.', 'So 2NF, not 3NF.'], '2NF'),
   X('Is R(A, B, C) → R1(A, B), R2(B, C) lossless, given B → C?', ['Common attribute: B.', 'B → C makes B a key of R2(B, C).', 'Yes, lossless.'], 'lossless')],
  ['Calling a transitive dependency a 2NF violation.', 'Assuming every 3NF relation is in BCNF.']),
  simple=Z('Writing an elder\'s name on every disciple\'s page means changing hundreds of pages when an elder changes. Normalisation moves the elder to the hall\'s page, written once.',
    ['Each fact should be stored once.', 'Split tables so every determinant is a key.'],
    'Each of 40 disciple pages repeats the hall elder\'s name. After moving it to 4 hall pages, how many places store elder names?',
    ['Before: 40.', 'After: one per hall.', '4.'], '4', lambda: 4, 4),
  links=[(DBP, 'gpq:dbms')])
L['dbms5'] = dict(lesson=LS('B and B+ trees are the disk indexes behind databases. Questions ask for the order (fan-out) that fits a block, minimum keys per node, and the number of levels.',
  ['B+ tree internal node of order p: p × (block pointer) + (p − 1) × key ≤ block size', 'B+ leaf: n × (key + record pointer) + 1 next-leaf pointer ≤ block size',
   'Every non-root node of a B-tree of order m has at least ⌈m/2⌉ children (⌈m/2⌉ − 1 keys)', 'B+ trees keep all records in the leaves, linked for range scans; internal keys only guide the search',
   'Levels needed ≈ ⌈log_fanout(number of records)⌉'],
  [X('Block 1024 B, key 9 B, block pointer 7 B. Maximum order p of a B+ tree internal node?', ['7p + 9(p − 1) ≤ 1024.', '16p ≤ 1033 → p ≤ 64.56.', 'p = 64.'], '64', lambda: floor((1024 + 9) / 16), 64),
   X('Same block and key, record pointer 7 B, one 7 B next-leaf pointer. Keys per leaf?', ['n(9 + 7) + 7 ≤ 1024.', '16n ≤ 1017 → n ≤ 63.56.', 'n = 63.'], '63', lambda: floor((1024 - 7) / 16), 63)],
  ['Writing p keys instead of p − 1 for internal nodes.', 'Rounding up instead of down.']),
  simple=Z('Each index card in the Library has room for a fixed number of "go to card X" arrows and labels. The more arrows fit on a card, the fewer cards you flip to find any scroll.',
    ['Fit as many pointers + keys as the card allows.', 'Always round DOWN: half an arrow does not fit.'],
    'A card is 100 cm wide; each arrow takes 6 cm and each label 4 cm, and an arrow card with p arrows has p − 1 labels. Max arrows?',
    ['6p + 4(p − 1) ≤ 100.', '10p ≤ 104.', 'p = 10.'], '10', lambda: floor(104 / 10), 10),
  links=[(DBP, 'gpq:dbms')])
L['dbms6'] = dict(lesson=LS('A schedule interleaves transactions. Conflict serialisability is checked with a precedence graph; recoverability is about the order of commits; locking and timestamps are the protocols that guarantee correctness.',
  ['Conflicting operations: same item, different transactions, at least one write', 'Precedence graph: edge Ti → Tj when Ti\'s operation conflicts with and comes before Tj\'s. Acyclic ⇔ conflict serialisable',
   'Recoverable: if Tj reads data written by Ti, Ti commits before Tj. Cascadeless: read only committed data', 'Basic 2PL guarantees conflict serialisability (not freedom from deadlock); strict 2PL also avoids cascading aborts',
   'n transactions have n! serial schedules'],
  [X('Schedule: r1(A), w2(A), w1(A). Conflict serialisable?', ['r1(A) before w2(A): edge T1 → T2.', 'w2(A) before w1(A): edge T2 → T1.', 'Cycle → NOT conflict serialisable.'], 'no'),
   X('How many serial schedules do 3 transactions have?', ['Each order of the whole transactions is one serial schedule.', '3! orders.', '6.'], '6', lambda: 6, 6)],
  ['Adding edges for two reads (reads never conflict).', 'Thinking 2PL prevents deadlock.']),
  simple=Z('Two disciples update the same ledger page. If their steps interleave so that each one\'s change depends on the other going first, no single order explains the result: the Library calls it non-serialisable.',
    ['Draw an arrow for each conflicting pair in time order.', 'A circle of arrows means no valid single order.'],
    'In how many orders can Mo, Yan and Hu take their turns one after another?',
    ['3 choices for first, 2 for second, 1 for last.', '3 × 2 × 1.', '6.'], '6', lambda: 6, 6),
  links=[(DBP, 'gpq:dbms'), ('🧩 Serialisability simulator', 'pzp:serial')])
# ======================= Discrete Maths & Probability =======================
L['dm0'] = dict(lesson=LS('Logic questions ask for equivalences, tautologies and how to negate quantified statements. Translate to symbols, then use standard laws.',
  ['p → q ≡ ¬p ∨ q; its contrapositive ¬q → ¬p is equivalent, the converse q → p is not', 'De Morgan: ¬(p ∧ q) ≡ ¬p ∨ ¬q; ¬(p ∨ q) ≡ ¬p ∧ ¬q',
   'Negate quantifiers: ¬∀x P(x) ≡ ∃x ¬P(x); ¬∃x P(x) ≡ ∀x ¬P(x)', 'n variables: 2ⁿ truth-table rows and 2^(2ⁿ) different Boolean functions',
   'A tautology is true in every row; a contradiction is false in every row'],
  [X('How many different Boolean functions of 2 variables exist?', ['2 variables give 2² = 4 rows.', 'Each row can be 0 or 1 independently.', '2⁴ = 16 functions.'], '16', lambda: 2 ** (2 ** 2), 16),
   X('Negate: ∀x (P(x) → Q(x)).', ['¬∀ becomes ∃¬.', '¬(P → Q) ≡ P ∧ ¬Q.', '∃x (P(x) ∧ ¬Q(x)).'], '∃x (P(x) ∧ ¬Q(x))')],
  ['Treating the converse as equivalent to the implication.', 'Negating ∀x (P → Q) as ∀x (P → ¬Q).']),
  simple=Z('Master Lin\'s rule "if you skip practice, you lose a stone" is only broken by someone who skipped AND kept the stone. That is the negation of an implication.',
    ['p → q is false only when p is true and q is false.', '"Not all" means "some are not".'],
    'A riddle has 3 yes/no switches. How many different settings are there?',
    ['Each switch has 2 positions.', '2 × 2 × 2.', '8.'], '8', lambda: 2 ** 3, 8),
  links=[])
L['dm1'] = dict(lesson=LS('Counting relations and functions is a favourite: think of a relation as choosing which of the n² ordered pairs are in it, and a function as choosing one output per input.',
  ['Relations on an n-set: 2^(n²); reflexive: 2^(n² − n); symmetric: 2^(n(n + 1)/2)', 'Functions A → B with |A| = m, |B| = n: nᵐ; one-to-one (m ≤ n): n! / (n − m)!',
   'Onto functions from m to 2: 2ᵐ − 2 (remove the two constant functions)', 'Partial order: reflexive, antisymmetric, transitive. A lattice: every pair has a least upper bound and greatest lower bound',
   'Equivalence relation: reflexive, symmetric, transitive; its classes partition the set'],
  [X('How many reflexive relations are there on a set of 3 elements?', ['n² = 9 pairs; the 3 diagonal pairs are forced in.', '6 pairs are free.', '2⁶ = 64.'], '64', lambda: 2 ** (9 - 3), 64),
   X('How many onto functions are there from a 4-element set to a 2-element set?', ['All functions: 2⁴ = 16.', 'Remove the 2 constant (not onto) functions.', '14.'], '14', lambda: 2 ** 4 - 2, 14)],
  ['Counting the diagonal pairs as free for reflexive relations.', 'Confusing functions A → B (nᵐ) with B → A (mⁿ).']),
  simple=Z('A function is a rule where every disciple gets exactly ONE hall. Onto means no hall is left empty.',
    ['Each input chooses one output.', 'Onto: every output is used.'],
    'Each of 3 disciples picks one of 2 halls. In how many ways?',
    ['Each disciple has 2 choices.', '2 × 2 × 2.', '8 ways (6 of them use both halls).'], '8', lambda: 2 ** 3, 8),
  links=[])
L['dm2'] = dict(lesson=LS('Algebraic structures add properties step by step: a semigroup is associative, a monoid adds an identity, a group adds inverses; an abelian group is also commutative.',
  ['Group axioms: closure, associativity, identity, inverses', 'Lagrange: the order of a subgroup (and of any element) divides the order of the group',
   'In (Zₙ, +), the order of element a is n / gcd(a, n)', 'Every group of prime order is cyclic', 'Subtraction on integers is not associative, so (Z, −) is not even a semigroup'],
  [X('What is the order of 4 in (Z₆, +)?', ['Order = n / gcd(a, n).', 'gcd(4, 6) = 2.', '6 / 2 = 3: 4 + 4 + 4 = 12 ≡ 0.'], '3', lambda: 6 // gcd(4, 6), 3),
   X('Is (Z, −) a group?', ['(5 − 3) − 1 = 1 but 5 − (3 − 1) = 3.', 'Associativity fails.', 'Not a group (not even a semigroup).'], 'no')],
  ['Forgetting to check associativity.', 'Assuming every group is commutative.']),
  simple=Z('A sect technique forms a group if combining two moves gives another move, there is a "do nothing" move, and every move has an undo move.',
    ['Closed, associative, identity, inverses.', 'An element\'s order: how many repeats return to the start.'],
    'A disciple turns 4 steps around a 6-step circle each time. After how many turns is he back at the start?',
    ['4, 8 ≡ 2, 12 ≡ 0.', 'Back after 3 turns.', '= 6 / gcd(4, 6).'], '3', lambda: 3, 3),
  links=[])
L['dm3'] = dict(lesson=LS('Graph theory questions test formulas: degrees, Euler and Hamiltonian paths, planarity, colouring and matching.',
  ['Handshaking: sum of degrees = 2E, so the number of odd-degree vertices is even', 'Euler circuit: connected and all degrees even; Euler path: exactly 0 or 2 odd vertices',
   'Simple planar graph: E ≤ 3V − 6 (V ≥ 3); with no triangles: E ≤ 2V − 4. Euler: V − E + F = 2', 'Chromatic number: bipartite graphs 2, odd cycles 3, Kₙ needs n',
   'A tree with n vertices has n − 1 edges; Kₙ has n(n − 1)/2 edges'],
  [X('Maximum edges in a simple planar graph with 10 vertices?', ['E ≤ 3V − 6.', '3 × 10 − 6.', '24.'], '24', lambda: 3 * 10 - 6, 24),
   X('Chromatic number of the cycle C₅?', ['Odd cycle: two colours alternate and clash at the end.', 'A third colour fixes it.', '3.'], '3', lambda: 3, 3)],
  ['Using 3V − 6 for graphs with no triangles (use 2V − 4).', 'Mixing Euler (edges) with Hamiltonian (vertices).']),
  simple=Z('The sect wants to paint halls so that halls joined by a path have different colours. Five halls in a ring need three colours, because two colours clash where the ring closes.',
    ['Even ring: 2 colours; odd ring: 3.', 'Every path has two ends: degrees sum to 2E.'],
    'Six halls stand in a ring of paths. How many colours are needed?',
    ['Alternate red, blue around the ring.', 'An even ring closes without a clash.', '2 colours.'], '2', lambda: 2, 2),
  links=[])
L['dm4'] = dict(lesson=LS('Combinatorics questions count arrangements, distributions and solve recurrences.',
  ['Non-negative integer solutions of x₁ + … + x_k = n: C(n + k − 1, k − 1) (stars and bars)', 'Pigeonhole: n + 1 items in n boxes → some box has 2',
   'Linear recurrence aₙ = c·aₙ₋₁ + d: solve by unrolling or with the characteristic equation', 'Derangements: Dₙ = (n − 1)(Dₙ₋₁ + Dₙ₋₂), D₃ = 2, D₄ = 9',
   'Generating function of 1, 1, 1, …: 1 / (1 − x)'],
  [X('Number of non-negative integer solutions of x₁ + x₂ + x₃ = 10?', ['Stars and bars: C(n + k − 1, k − 1).', 'C(12, 2).', '66.'], '66', lambda: comb(12, 2), 66),
   X('aₙ = 2aₙ₋₁ + 1 with a₀ = 0. Find a₅.', ['a₁ = 1, a₂ = 3, a₃ = 7: aₙ = 2ⁿ − 1.', 'a₅ = 2⁵ − 1.', '31.'], '31', lambda: 2 ** 5 - 1, 31)],
  ['Using C(n + k − 1, k) and C(n + k − 1, k − 1) inconsistently: they are equal, but n and k must be right.', 'Forgetting the positive-solutions version: C(n − 1, k − 1).']),
  simple=Z('Sharing identical pills among disciples is "stars and bars": line up the pills and place dividers between them.',
    ['n identical items to k people: C(n + k − 1, k − 1).', 'Unroll a recurrence to see the pattern.'],
    'Share 4 identical pills between Mo and Yan (someone may get none). How many ways?',
    ['Mo can get 0, 1, 2, 3 or 4.', 'Yan gets the rest.', '5 ways = C(5, 1).'], '5', lambda: comb(5, 1), 5),
  links=[])
L['dm5'] = dict(lesson=LS('Probability questions use a few distributions and Bayes\' theorem. Write down what is given as conditional probabilities before calculating.',
  ['Bayes: P(A | B) = P(B | A) P(A) / P(B), with P(B) from total probability', 'Binomial: P(X = k) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ, mean np, variance np(1 − p)',
   'Poisson(λ): mean = variance = λ. Exponential(λ): mean 1/λ, memoryless', 'Uniform(a, b): mean (a + b)/2, variance (b − a)²/12',
   'Normal: symmetric, mean = median = mode; about 68% within 1 standard deviation'],
  [X('X ~ Binomial(4, 0.5). P(X = 2)?', ['C(4, 2) = 6.', '0.5⁴ = 1/16.', '6/16 = 0.375.'], '0.375', lambda: comb(4, 2) * 0.5 ** 4, 0.375),
   X('1% have a disease. The test detects 99% of cases and gives 5% false positives. P(disease | positive)?', ['P(+) = 0.01 × 0.99 + 0.99 × 0.05 = 0.0099 + 0.0495 = 0.0594.', 'P(D | +) = 0.0099 / 0.0594.', '≈ 0.167.'], '≈ 0.167', lambda: 0.0099 / 0.0594, 0.1667)],
  ['Confusing P(+ | D) with P(D | +).', 'Using the Poisson variance λ² (it is λ).']),
  simple=Z('A seer\'s crystal flags 1 in 20 innocent disciples as cursed, and almost always catches the truly cursed, who are rare. Most flagged disciples are therefore innocent: the Library always asks how rare the thing was to begin with.',
    ['Start from how common the event is.', 'Then weigh true alarms against false alarms.'],
    'Mo flips a fair coin twice. What is the chance of exactly one head?',
    ['Outcomes: HH, HT, TH, TT.', 'Exactly one head: HT, TH.', '2/4 = 0.5.'], '0.5', lambda: comb(2, 1) * 0.25, 0.5),
  links=[])
# ======================= COA =======================
COP = '📜 COA PYQs'
L['coa0'] = dict(lesson=LS('An instruction has an opcode and operand fields; addressing modes say how the effective address (EA) of an operand is found. Field widths and EA calculations are the usual numericals.',
  ['Opcode bits = ⌈log₂(number of operations)⌉; register field = ⌈log₂(number of registers)⌉', 'Immediate: operand in the instruction. Direct: EA = address field. Indirect: EA = Mem[address field]',
   'Register indirect: EA = register. Indexed: EA = base + index. PC-relative: EA = PC (address of the NEXT instruction) + offset', 'Auto-increment/decrement are used for stacks and array walks'],
  [X('24-bit instructions, 40 operations, two register operands out of 32 registers, rest immediate. Immediate field width?', ['Opcode: ⌈log₂ 40⌉ = 6 bits.', 'Two registers: 2 × 5 = 10 bits.', 'Immediate = 24 − 6 − 10 = 8 bits.'], '8 bits', lambda: 24 - ceil(log2(40)) - 2 * 5, 8),
   X('A 4-byte branch at address 1000 uses PC-relative offset −20. Target address?', ['PC already points to the next instruction: 1004.', '1004 − 20.', '984.'], '984', lambda: 1004 - 20, 984)],
  ['Using the current instruction\'s address instead of the next one for PC-relative.', 'Rounding log₂ down for the opcode.']),
  simple=Z('A command scroll has a fixed number of characters: some name the technique (opcode), some name the disciples involved (registers), and whatever is left holds a number.',
    ['Opcode bits = log₂(number of techniques), rounded up.', 'Whatever remains is the operand field.'],
    'A scroll has 16 characters; the technique name needs 4 and one disciple name needs 5. How many are left for a number?',
    ['16 − 4 = 12.', '12 − 5 = 7.', '7 characters.'], '7', lambda: 16 - 4 - 5, 7),
  links=[(COP, 'gpq:coa')])
L['coa1'] = dict(lesson=LS('The data path is the set of registers, buses and the ALU that move and process data; GATE asks about bus organisations, adder delays and number ranges.',
  ['Single bus: one transfer per cycle; more buses allow parallel transfers in fewer cycles', 'Ripple-carry adder: n-bit delay ≈ n × (one full-adder carry delay); carry-lookahead removes the chain',
   'n-bit two\'s complement range: −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1', 'Overflow in two\'s complement addition: carry into the sign bit ≠ carry out of it'],
  [X('A 16-bit ripple-carry adder uses full adders with 2 ns carry delay. Worst-case delay?', ['The carry ripples through all 16 stages.', '16 × 2 ns.', '32 ns.'], '32 ns', lambda: 16 * 2, 32),
   X('Range of an 8-bit two\'s complement number?', ['−2⁷ to 2⁷ − 1.', '−128 to 127.', '256 values in total.'], '−128 to 127', lambda: 2 ** 7 - 1, 127)],
  ['Giving the unsigned range (0 to 255).', 'Forgetting that ripple delay grows linearly with n.']),
  simple=Z('In a ripple adder, each disciple must wait for the carry from the one before. Sixteen disciples in a row means waiting for sixteen hand-offs.',
    ['Delay = number of stages × stage delay.', 'Signed 8-bit numbers go from −128 to 127.'],
    '10 disciples pass a carry along; each hand-off takes 3 seconds. How long until the last one has it?',
    ['10 hand-offs.', '10 × 3.', '30 seconds.'], '30 s', lambda: 30, 30),
  links=[(COP, 'gpq:coa')])
L['coa2'] = dict(lesson=LS('The control unit generates control signals. Hardwired control uses logic circuits (fast, hard to change); microprogrammed control reads microinstructions from a control memory (flexible, slower). Newly emphasised in the GATE 2027 syllabus.',
  ['Horizontal microinstructions: one bit per control signal (wide, highly parallel)', 'Vertical: signals encoded in fields; a group of k mutually exclusive signals needs ⌈log₂(k + 1)⌉ bits (one code for "none")',
   'Control memory size = number of microinstructions × microinstruction width', 'Microinstruction = control field + next-address (sequencing) field'],
  [X('Control signals form 3 groups of 7 mutually exclusive signals. Bits needed with vertical encoding vs horizontal?', ['Each group: ⌈log₂(7 + 1)⌉ = 3 bits.', '3 groups × 3 = 9 bits.', 'Horizontal: 21 bits.'], '9 bits (vs 21)', lambda: 3 * ceil(log2(7 + 1)), 9),
   X('A control memory holds 256 microinstructions, each with a 9-bit control field and an 8-bit next-address field. Size in bits?', ['Width = 9 + 8 = 17 bits.', '256 × 17.', '4352 bits.'], '4352 bits', lambda: 256 * 17, 4352)],
  ['Forgetting the "no signal" code (log₂(k + 1), not log₂ k).', 'Leaving out the next-address field from the width.']),
  simple=Z('The sect\'s drill master can shout every order separately (one flag per order: horizontal) or use code numbers for orders that never happen together (vertical). Codes save space but need decoding.',
    ['k exclusive orders + "none": log₂(k + 1) bits.', 'Size = number of words × word width.'],
    '7 exclusive drill orders plus "no order". How many bits for the code?',
    ['8 possibilities in total.', '2³ = 8.', '3 bits.'], '3', lambda: 3, 3),
  links=[(COP, 'gpq:coa')])
L['coa3'] = dict(lesson=LS('A pipeline overlaps the stages of consecutive instructions. Count cycles, find the clock period, and add stalls for hazards.',
  ['k-stage pipeline, n instructions, no stalls: k + n − 1 cycles', 'Clock period = slowest stage + latch (buffer) delay',
   'Speed-up over non-pipelined = (non-pipelined time) / (pipelined time); ideally → k for large n', 'Hazards: structural, data (RAW; fixed by forwarding or stalls), control (branches; flush or predict)',
   'CPI with stalls = 1 + average stall cycles per instruction'],
  [X('A 5-stage pipeline runs 100 instructions with no stalls. Cycles, and speed-up over a non-pipelined CPU taking 5 cycles per instruction?', ['Cycles = 5 + 100 − 1 = 104.', 'Non-pipelined: 100 × 5 = 500.', 'Speed-up = 500 / 104 ≈ 4.81.'], '104 cycles, ≈ 4.81', lambda: 500 / 104, 4.81),
   X('Stage delays 150, 120, 160, 140 ns; latch delay 10 ns. Time for 1000 instructions?', ['Clock = 160 + 10 = 170 ns.', 'Cycles = 4 + 1000 − 1 = 1003.', '1003 × 170 = 170,510 ns.'], '170,510 ns', lambda: (4 + 1000 - 1) * 170, 170510)],
  ['Using the average stage delay as the clock period.', 'Forgetting the latch delay.']),
  simple=Z('The sect\'s pill workshop has 4 stations. While one pill is being dried, the next is already being rolled. After the first pill fills the line, one pill comes out every step.',
    ['Time = (stages + pills − 1) steps.', 'Step length = the slowest station.'],
    'A 3-station workshop makes 10 pills, one step per station. How many steps?',
    ['First pill: 3 steps.', 'Each of the other 9 adds 1.', '3 + 9 = 12 steps.'], '12', lambda: 3 + 10 - 1, 12),
  links=[(COP, 'gpq:coa')])
L['coa4'] = dict(lesson=LS('Memory is built from chips and organised in a hierarchy (registers, cache, main memory, disk). Questions ask for chip counts, address lines and average access time. Memory interfacing is newly emphasised in GATE 2027.',
  ['Chips needed = (total words / chip words) × (total width / chip width)', 'Address lines: log₂(total words); log₂(chip words) go to every chip, the rest to a decoder',
   'Hierarchical access: T = h × t_c + (1 − h) × (t_c + t_m); simultaneous: T = h × t_c + (1 − h) × t_m', 'Locality of reference (temporal and spatial) is why caches work'],
  [X('How many 16K × 4 chips build a 64K × 8 memory, and how many address lines go to the decoder?', ['(64K / 16K) × (8 / 4) = 4 × 2 = 8 chips.', '64K needs 16 address lines; each chip uses 14.', '2 lines go to a 2-to-4 decoder.'], '8 chips, 2 decoder lines', lambda: (64 // 16) * (8 // 4), 8),
   X('Cache 10 ns, hit ratio 0.9, memory 100 ns, hierarchical access. Average access time?', ['Hit: 10 ns. Miss: 10 + 100 = 110 ns.', '0.9 × 10 + 0.1 × 110.', '= 9 + 11 = 20 ns.'], '20 ns', lambda: 0.9 * 10 + 0.1 * 110, 20)],
  ['Mixing the hierarchical and simultaneous formulas.', 'Counting only depth (words) or only width when counting chips.']),
  simple=Z('The Library\'s small desk shelf (cache) holds the scrolls you used recently; the great hall (memory) holds everything. Most of the time the scroll is on your desk.',
    ['Average = hit time + miss rate × extra trip.', 'Chips = depth ratio × width ratio.'],
    'Desk 1 min, hall trip 10 min extra, desk has the scroll 8 times out of 10. Average time?',
    ['Always check the desk: 1 min.', 'Misses add 0.2 × 10 = 2 min.', '3 minutes.'], '3 min', lambda: 1 + 0.2 * 10, 3),
  links=[(COP, 'gpq:coa')])
L['coa5'] = dict(lesson=LS('A cache splits each address into tag | index | offset. Direct-mapped caches have one line per index; k-way set-associative caches have k lines per set.',
  ['Offset bits = log₂(block size)', 'Direct-mapped: index bits = log₂(number of lines)', 'k-way: sets = lines / k; index bits = log₂(sets)',
   'Tag bits = address bits − index − offset; fully associative: no index', 'AMAT = hit time + miss rate × miss penalty'],
  [X('32-bit addresses, 64 KB direct-mapped cache, 32 B blocks. Tag, index and offset bits?', ['Offset = log₂ 32 = 5. Lines = 64K / 32 = 2048 → index 11.', 'Tag = 32 − 11 − 5.', '16 / 11 / 5.'], 'tag 16, index 11, offset 5', lambda: 32 - 11 - 5, 16),
   X('Same cache, but 4-way set-associative. Tag bits?', ['Sets = 2048 / 4 = 512 → index 9.', 'Offset still 5.', 'Tag = 32 − 9 − 5 = 18.'], '18', lambda: 32 - int(log2(2048 // 4)) - 5, 18)],
  ['Using the number of lines instead of sets for set-associative index bits.', 'Forgetting the offset bits.']),
  simple=Z('The desk has numbered slots. A scroll\'s address tells which slot it must go in (index), which line inside it you want (offset), and a name tag to check it is the right scroll (tag).',
    ['Offset = log₂(scroll length).', 'Index = log₂(slots); the rest is the tag.'],
    'Addresses have 10 digits in binary; a slot holds 4 lines; there are 8 slots. How many tag bits?',
    ['Offset = log₂ 4 = 2.', 'Index = log₂ 8 = 3.', 'Tag = 10 − 3 − 2 = 5.'], '5', lambda: 10 - 3 - 2, 5),
  links=[(COP, 'gpq:coa'), ('🧩 Cache simulator', 'pzp:cache')])
L['coa6'] = dict(lesson=LS('I/O can be done by programmed I/O (CPU polls), interrupts (device signals the CPU), or DMA (a controller moves blocks of data while the CPU does other work).',
  ['Programmed I/O wastes CPU time busy-waiting', 'Interrupt-driven: the CPU spends (interrupts per second × service time) per second; as a fraction, that is its overhead',
   'DMA burst mode: the controller takes the bus for a whole block; cycle stealing: one word at a time', 'Interrupt priority via daisy chaining or a priority encoder; vectored interrupts give the handler address'],
  [X('A device causes 100,000 interrupts per second and each takes 2 µs to service. What fraction of CPU time is spent?', ['Time per second = 100,000 × 2 µs.', '= 200,000 µs = 0.2 s.', '20% of the CPU.'], '20%', lambda: 100000 * 2e-6 * 100, 20),
   X('Why is DMA better than interrupts for a 4 KB block transfer?', ['With interrupts, the CPU handles every word.', 'With DMA, the CPU only sets up the transfer and handles one completion interrupt.', 'Far less CPU time.'], 'one interrupt per block instead of per word')],
  ['Forgetting to convert µs to seconds.', 'Thinking DMA uses no bus cycles (it steals them from the CPU).']),
  simple=Z('Master Lin can check the gate himself every minute (polling), let the gatekeeper ring a bell for each visitor (interrupts), or hire a steward who brings in a whole group and reports once (DMA).',
    ['Overhead = interrupts per second × time each.', 'DMA: one report per block.'],
    'The bell rings 30 times an hour and each answer takes 1 minute. What fraction of Master Lin\'s hour is spent at the gate?',
    ['30 × 1 = 30 minutes.', '30 / 60.', '= 0.5 (half the hour).'], '0.5', lambda: 30 / 60, 0.5),
  links=[(COP, 'gpq:coa')])
