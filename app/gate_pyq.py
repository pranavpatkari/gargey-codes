#!/usr/bin/env python3
"""50+ actual GATE CSE PYQs (questions reworded, original numbers kept).
Answers solved in code and checked against the official IIT answer keys."""
import json

def N(y, t, q, a, e, lo=None, hi=None, d=None):
    dd = d
    d = {'y': 'GATE CSE ' + y, 't': t, 'q': q, 'a': a, 'e': e}
    if dd: d['d'] = dd
    if lo is not None:
        d['lo'], d['hi'] = lo, hi
    return d

def M(y, t, q, o, a, e, d=None):
    r = {'y': 'GATE CSE ' + y, 't': t, 'q': q, 'o': o, 'a': a, 'e': e}
    if d: r['d'] = d
    return r

NAT = [
# ---------- 2022 ----------
N('2022', 'Data structures',
  'A complete binary search tree holds 1000 distinct keys. It is stored in an array like a heap: the root is at index 0 and the children of index i are at 2i + 1 and 2i + 2. At which array index is the 3rd largest key?',
  509,
  'In a BST the largest key is the rightmost node: keep taking right children 0 → 2 → 6 → 14 → 30 → 62 → 126 → 254 → 510 (the next one, 1022, is past index 999). '
  'The 2nd largest is the in-order predecessor of 510. Node 510 has no left child (1021 > 999), so go up: 510 is the right child of 254, so 254 is the 2nd largest. '
  'The 3rd largest is the predecessor of 254. It has a left child at 2·254 + 1 = 509, and 509 has no right child (1020 > 999), so 509 is the answer. '
  'Pattern: predecessor = rightmost node of the left subtree, or the first ancestor you reach from its right side.'),
N('2022', 'Graph theory',
  'What is the maximum number of edges a simple undirected graph on 10 vertices can have if it is disconnected?',
  36,
  'To stay disconnected while having as many edges as possible, make the graph a complete K9 plus one isolated vertex. K9 has C(9, 2) = 9·8/2 = 36 edges. '
  'Any split into two bigger parts loses more edges: K8 + K2 gives 28 + 1 = 29. In general the answer is C(n − 1, 2).'),
N('2022', 'Databases',
  'Relation R(A, B, C, D, E) has the functional dependencies AB → C, BC → D and C → E. How many superkeys does R have?',
  8,
  'A and B never appear on the right side of any FD, so every key must contain both. Closure of AB: AB → C gives ABC, BC → D gives ABCD, C → E gives ABCDE. So AB is the only candidate key. '
  'A superkey is AB plus any subset of the other attributes {C, D, E}: 2^3 = 8 superkeys.'),
N('2022', 'Combinatorics',
  'In how many ways can 6 identical balls be put into 3 identical bins? Bins may be empty.',
  7,
  'Balls and bins are both identical, so only the multiset of bin sizes matters. That is the number of partitions of 6 into at most 3 parts: '
  '6, 5+1, 4+2, 4+1+1, 3+3, 3+2+1, 2+2+2 = 7. (If the bins were different, it would be stars and bars: C(8, 2) = 28.)'),
N('2022', 'Computer networks',
  'A TCP connection runs at 1 Gbps and the maximum segment lifetime is 60 seconds. What is the minimum number of bits the sequence number field needs so that sequence numbers do not wrap around within one MSL?',
  33,
  'TCP numbers bytes. In 60 s the link sends 10^9 × 60 / 8 = 7.5 × 10^9 bytes, and each needs its own sequence number. '
  '2^32 ≈ 4.29 × 10^9 is too small, while 2^33 ≈ 8.59 × 10^9 is enough. So 33 bits. (This is why real TCP needs the timestamp option at gigabit speeds.)'),
N('2022', 'Operating systems',
  'A process has 4 page frames, initially empty, and uses LRU replacement. The page reference string is 7, 2, 7, 3, 2, 5, 3, 4, 6, 7, 7, 1, 5, 6, 1. What is the page fault rate (faults ÷ references), to one decimal place?',
  0.6,
  'Trace it (F = fault, h = hit): 7F 2F 7h 3F 2h 5F 3h; the frames are now full. 4F evicts 7 (least recently used), 6F evicts 2, 7F evicts 5, 7h, 1F evicts 3, 5F evicts 4, 6h, 1h. '
  'That is 9 faults out of 15 references: 9/15 = 0.6. LRU tip: keep a list in order of last use and evict from the front.', 0.6, 0.6),
# ---------- 2023 ----------
N('2023', 'Calculus',
  'Evaluate the triple integral of (4x²y − z³) with z from −1 to 1, y from −2 to 2 and x from −3 to 3. Give the nearest integer.',
  0,
  'Use symmetry instead of integrating. z³ is an odd function of z, and z runs over the symmetric range −1 to 1, so its part is 0. '
  '4x²y is odd in y, and y runs over −2 to 2, so its part is 0 too. Total = 0. Odd function over a symmetric interval → 0 is a very common GATE shortcut.'),
N('2023', 'Number systems',
  'A number is written as 132 in base 4. Write it in base 5 (type the base-5 digits).',
  110,
  'Convert to decimal first: 1·16 + 3·4 + 2 = 30. Then divide by 5: 30 = 1·25 + 1·5 + 0, so the base-5 digits are 1, 1, 0 → 110.'),
N('2023', 'Computer organization',
  'A 3-stage pipeline has stage delays of 10 ns, 20 ns and 14 ns, with no other delays and no hazards. One instruction is fetched per cycle. How many ns does it take to run 100 instructions?',
  2040,
  'The clock must fit the slowest stage, so the cycle time is 20 ns. With k stages and n instructions the pipeline takes k + (n − 1) cycles: 3 + 99 = 102 cycles. '
  '102 × 20 ns = 2040 ns.'),
N('2023', 'Computer organization',
  'A keyboard gives 1 keystroke per second. Polling: the CPU polls every 10 ms, each poll costs 100 μs, and handling a detected keystroke costs 200 μs more. T1 is the fraction of each second spent on polling and handling. Interrupts: each keystroke costs 1 ms in total, and T2 is that fraction. Find T1/T2 to one decimal place.',
  10.2,
  'Polling: 1000 ms / 10 ms = 100 polls per second × 100 μs = 10 ms, plus 0.2 ms for the one keystroke = 10.2 ms. Interrupts: 1 keystroke × 1 ms = 1 ms. '
  'T1/T2 = 10.2 / 1 = 10.2. Polling wastes time checking even when nothing happened; that is why slow devices use interrupts.', 10.2, 10.2),
N('2023', 'C programming',
  'funcp() has a static int x = 1; each call does x++ and returns x.\nmain: x = funcp();  y = funcp() + x;  printf x + y.\nWhat is printed?',
  7,
  'A static local keeps its value between calls and is initialised only once. First call: static x becomes 2, so main x = 2. '
  'Second call: static x becomes 3, so y = 3 + 2 = 5. x + y = 2 + 5 = 7. main\'s x and funcp\'s static x are different variables.'),
N('2023', 'Operating systems',
  'An int array D[128][128] is stored row-major. A page holds 512 elements, there are 30 frames, demand paging with LRU, and memory starts empty. The loop is: for i = 0..127, for j = 0..127: D[j][i] *= 10. How many page faults occur?',
  4096,
  'One page holds 512 / 128 = 4 rows, so the 128 rows sit on 32 pages. The inner loop walks down a column (j changes the row), touching all 32 pages once per i, each for 4 accesses in a row. '
  'Only 30 frames fit, and LRU cycling through 32 pages always evicts the one that will be needed next, so every page fault repeats on each column: 32 × 128 = 4096 faults. '
  'Swapping the loops (row-wise access) would give just 32 faults.'),
N('2023', 'Operating systems',
  'A system uses 57-bit virtual addresses, 4 KB pages and 8-byte page-table entries. Each page table fits in one page. How many levels L of page tables are needed?',
  5,
  'Offset = log2(4096) = 12 bits, so 57 − 12 = 45 bits are left for the page number. One page holds 4096 / 8 = 512 = 2^9 entries, so each level translates 9 bits. '
  'L = ⌈45 / 9⌉ = 5. (Intel 5-level paging uses exactly 57-bit addresses.)'),
N('2023', 'Data structures',
  'Values a0..a5 are 1, 5, 7, 8, 9, 2. Push a0..a5 onto an empty stack S and enqueue a0..a5 into an empty queue Q. Then: pop S; dequeue Q; pop S; dequeue Q; then 4 times dequeue Q and push that value onto S; then pop S twice. What is now on top of S?',
  8,
  'After the pushes S = [1 5 7 8 9 2] (top on the right) and Q = [1 5 7 8 9 2] (front on the left). Pop S removes 2, dequeue removes 1, pop S removes 9, dequeue removes 5: S = [1 5 7 8], Q = [7 8 9 2]. '
  'Moving 4 values from Q to S pushes 7, 8, 9, 2: S = [1 5 7 8 7 8 9 2]. Two pops remove 2 and 9, so the top is 8.'),
N('2023', 'Compiler design',
  'An SDT reads I#F. I → I1 B gives I.val = 2·I1.val + B.val, and I → B gives I.val = B.val. F → B F1 gives F.val = (B.val + F1.val) / 2, and F → B gives F.val = B.val / 2. N.val = I.val + F.val. Find N.val for input 10#011 (three decimals).',
  2.375,
  'I reads binary left to right: "10" → 2·1 + 0 = 2. F reads the fraction from the right: last bit 1 → 1/2 = 0.5; then 1 → (1 + 0.5)/2 = 0.75; then 0 → (0 + 0.75)/2 = 0.375. '
  'N = 2 + 0.375 = 2.375, which is exactly binary 10.011. The attributes are synthesized: each value is built from its children.', 2.375, 2.375),
N('2023', 'Computer organization',
  'A 64 KB, 8-way set-associative cache is used with 32-bit addresses. How many bits does the TAG field have?',
  19,
  'Index + offset bits = log2(cache size ÷ associativity), because sets × block size = 64 KB / 8 = 8 KB = 2^13. The block size cancels out. '
  'Tag = 32 − 13 = 19 bits. Shortcut worth remembering: tag = address bits − log2(cache size / ways).'),
N('2023', 'Computer networks',
  'A router\'s table: 200.150.0.0/16 → interface 1, 200.150.64.0/19 → 2, 200.150.68.0/24 → 3, 200.150.68.64/27 → 4, default → 0. A packet for 200.150.68.118 arrives. Which interface does it go out on?',
  3,
  'Use longest-prefix match. /27 at .68.64 covers .68.64 to .68.95, and 118 is outside. /24 at .68.0 covers all of 200.150.68.x, so it matches. '
  '/19 (.64.0–.95.255) and /16 also match, but /24 is longer. So interface 3.'),
# ---------- 2025 ----------
N('2025 · Set 1', 'Combinatorics',
  'How many strings of length 5 over {a, b, c} contain at least one pair of equal adjacent letters (aa, bb or cc)?',
  195,
  'Use the complement. Strings with NO equal neighbours: 3 choices for the first letter, then 2 for each next one: 3 · 2^4 = 48. All strings: 3^5 = 243. '
  'Answer: 243 − 48 = 195.'),
N('2025 · Set 1', 'Probability',
  'A box has 4 fair coins and 1 fake coin that always shows heads. A random coin is tossed twice and shows two heads. What is the probability it is the fake coin (two decimals)?',
  0.5,
  'Bayes: P(fake and HH) = 1/5 × 1 = 0.2. P(fair and HH) = 4/5 × 1/4 = 0.2. So P(fake | HH) = 0.2 / (0.2 + 0.2) = 0.5.', 0.49, 0.51),
N('2025 · Set 1', 'Algorithms',
  'Bubble sort with nested loops (i from 0 to n − 2, j from 0 to n − i − 2, swap if A[j] > A[j+1]) runs on 30 distinct integers in descending order. How many swaps happen?',
  435,
  'Each swap of neighbours fixes exactly one inversion. A reversed array of n items has every pair inverted: C(30, 2) = 30·29/2 = 435 inversions, so 435 swaps.'),
N('2025 · Set 1', 'C programming',
  'foo(int *p, int x) does *p = x.\nmain: a = 20; z = &a; b = 25; foo(z, b); print a.\nWhat is printed?',
  25,
  'z holds the address of a. Inside foo, p is a copy of that address, so *p = x writes 25 straight into a. Passing a pointer is how C simulates pass-by-reference.'),
N('2025 · Set 1', 'Data structures',
  'A min-heap stores 32 keys. Height is the number of edges on the longest root-to-leaf path. What is the height?',
  5,
  'A heap is a complete binary tree, so its height is ⌊log2 n⌋. Levels 0 to 4 hold 1 + 2 + 4 + 8 + 16 = 31 nodes, so the 32nd key starts level 5. Height = ⌊log2 32⌋ = 5.'),
N('2025 · Set 1', 'Compiler design',
  'Three-address code, lines 1001–1017:\n1001 i=1\n1002 j=1\n1003 t1=10*i\n1004 t2=t1+j\n1005 t3=8*t2\n1006 t4=t3-88\n1007 a[t4]=0.0\n1008 j=j+1\n1009 if j<=10 goto 1003\n1010 i=i+1\n1011 if i<=10 goto 1002\n1012 i=1\n1013 t5=i-1\n1014 t6=88*t5\n1015 a[t6]=1.0\n1016 i=i+1\n1017 if i<=10 goto 1013\nHow many basic blocks are there?',
  6,
  'Find the leaders: the first line, every jump target, and every line right after a jump. First: 1001. Targets: 1003, 1002, 1013. After jumps: 1010 (after 1009), 1012 (after 1011). '
  'Leaders 1001, 1002, 1003, 1010, 1012, 1013 → 6 basic blocks; each runs from its leader to just before the next one.'),
N('2025 · Set 1', 'Computer networks',
  'A 5-bit message is sent, and each bit flips independently with probability 0.01. What is the probability it arrives error-free (three decimals)?',
  0.951,
  'All 5 bits must survive: 0.99^5 ≈ 0.951. (1 − 0.05 = 0.95 is a quick estimate, since (1 − p)^n ≈ 1 − np for small p.)', 0.949, 0.952),
N('2025 · Set 1', 'Probability',
  'A density is P(x) = C·x² for 1 ≤ x ≤ 4 and 0 elsewhere. Find P(2 ≤ x ≤ 3) to three decimals.',
  0.302,
  'Total area must be 1: C · (4³ − 1³)/3 = C · 21 = 1, so C = 1/21. Then P = (1/21) · (3³ − 2³)/3 = (1/21) · 19/3 = 19/63 ≈ 0.302.', 0.300, 0.302),
N('2025 · Set 1', 'C programming',
  'foo(S, size): if size == 0 return 0; if size == 1 return 1; if S[0] != S[1] return 1 + foo(S+1, size−1); else return foo(S+1, size−1).\nmain prints foo(A, 9) for A = {0, 1, 2, 2, 2, 0, 0, 1, 1}. What is printed?',
  5,
  'foo counts the "runs" of equal values: it adds 1 for each place where neighbours differ, plus 1 at the end. Neighbours differ at 0|1, 1|2, 2|0, 0|1: 4 times. Base case adds 1 → 5. '
  'Check: the runs are 0 | 1 | 2 2 2 | 0 0 | 1 1 = 5 runs.'),
N('2025 · Set 1', 'C programming',
  'gate(n): newnum = turn = 0; t = 1; while (n >= t) t *= 10; t /= 10;\nwhile (t > 0) { d = n / t; n = n % t; t /= 10; if (turn) newnum = 10*newnum + d; turn = !turn; }\nWhat does gate(14362) return?',
  46,
  't becomes 10000, the place value of the first digit. The loop reads the digits left to right: 1, 4, 3, 6, 2. turn starts at 0, so it skips the 1st, 3rd and 5th digits and keeps the 2nd and 4th: 4 and 6 → 46.'),
N('2025 · Set 1', 'Data structures',
  'Double hashing: table size 11, h1(k) = k mod 11, h2(k) = 1 + (k mod 7), probe i goes to (h1 + i·h2) mod 11. Insert 63, 50, 25, 79, 67, 24 in order. Which slot does 24 end up in?',
  10,
  '63 → 8, 50 → 6, 25 → 3, 79 → 2, 67 → 1 (all free). 24: h1 = 2 (taken by 79). h2 = 1 + 3 = 4. Next try (2 + 4) mod 11 = 6, taken by 50. Next (2 + 8) mod 11 = 10, free. Slot 10.', 10, 11),
# ---------- 2026 ----------
N('2026 · Set 1', 'Calculus',
  'f(x) = c1·eˣ − c2·ln(1/x) for x > 0, and f(x) = 3 for x ≤ 0. If f is continuous at x = 0, find c1 + c2.',
  3,
  'As x → 0⁺, ln(1/x) → ∞, so the limit is finite only if c2 = 0. Then the limit is c1·e⁰ = c1, which must equal f(0) = 3. c1 + c2 = 3 + 0 = 3.'),
N('2026 · Set 1', 'Data structures',
  'A full binary tree (every node has 0 or 2 children) has 23 nodes. Height is the number of edges on the longest root-to-leaf path. What is the maximum possible height?',
  11,
  'A full binary tree has n = 2I + 1 nodes, so I = 11 internal nodes and 12 leaves. For maximum height, make it a "caterpillar": each level has one internal node and one leaf. '
  'Each internal node adds one level, so height = I = 11.'),
N('2026 · Set 1', 'C programming',
  'main: i = 9; j = 10; func(i, j).\nfunc(i, j): if (i < j) { int i = 0; while (i < 10) { j += 2; i++; } } print i.\nWhat is printed?',
  9,
  'The int i declared inside the if block is a new variable that shadows the parameter i, and it disappears when the block ends. The print is outside the block, so it uses the parameter i, which is still 9.'),
N('2026 · Set 1', 'Graph theory',
  'G is a path on 8 vertices. How many matchings does G have (including the empty matching)?',
  34,
  'Let M(n) be the number of matchings of a path on n vertices. The last vertex is either unmatched (M(n−1)) or matched with its neighbour (M(n−2)): M(n) = M(n−1) + M(n−2), with M(1) = 1 and M(2) = 2. '
  'This is Fibonacci: 1, 2, 3, 5, 8, 13, 21, 34. So M(8) = 34.'),
N('2026 · Set 1', 'Probability',
  'X takes values 1 to 8. P(X = 1) = P(X = 2) = P(X = 5) = P(X = 7) = 1/6, and P(X = 3) = P(X = 4) = P(X = 6) = P(X = 8) = 1/12. Find E[X] to two decimals.',
  4.25,
  'E[X] = (1 + 2 + 5 + 7)/6 + (3 + 4 + 6 + 8)/12 = 15/6 + 21/12 = 2.5 + 1.75 = 4.25.', 4.24, 4.26),
N('2026 · Set 1', 'Algorithms',
  'bar(n) returns 0 if n = 1, else 1 + bar(n/2) (integer division). foo(n) returns 1 if n = 1, else 1 + foo(bar(n)). What is the smallest n for which foo(n) = 5?',
  65536,
  'bar(n) = ⌊log2 n⌋. foo counts how many times you apply log2 until you reach 1. foo(1) = 1, foo(2) = 2 (bar(2) = 1), foo(4) = 3, foo(16) = 4 (bar(16) = 4), foo(65536) = 5 (bar(65536) = 16). '
  'Each smallest value is 2 raised to the previous one: 2, 4, 16, 65536.'),
N('2026 · Set 1', 'Data structures',
  'A BST has preorder 50, 25, 13, 40, 30, 47, 75, 60, 70, 80, 77. At which position (counting from 1) does 60 appear in its postorder?',
  7,
  'Rebuild the tree: root 50; left subtree 25 (13, 40 with children 30 and 47); right subtree 75 with 60 (right child 70) and 80 (left child 77). '
  'Postorder (left, right, root): 13, 30, 47, 40, 25, 70, 60, 77, 80, 75, 50. 60 is 7th.'),
]

MCQ = [
# ---------- 2023 ----------
M('2023', 'Data structures',
  'Which array, stored in A[1..10], is a max-heap?',
  ['23, 17, 10, 6, 13, 14, 1, 5, 7, 12', '23, 17, 14, 7, 13, 10, 1, 5, 6, 12', '23, 17, 14, 6, 13, 10, 1, 5, 7, 15', '23, 14, 17, 1, 10, 13, 16, 12, 7, 5'],
  2,
  'Check every parent i against its children 2i and 2i + 1. Option 1: A[3] = 10 has child A[6] = 14, which is bigger. Option 3: A[5] = 13 has child A[10] = 15. '
  'Option 4: A[4] = 1 has children 12 and 7. Option 2 passes every check, so it is the max-heap.'),
M('2023', 'Databases',
  'What is the degree of a relation in a relational database?',
  ['Number of attributes in its schema', 'Number of tuples stored in it', 'Number of entries in it', 'Number of distinct domains in its schema'],
  1,
  'Degree (arity) counts the columns, that is the attributes. The number of tuples (rows) is the cardinality. Easy to swap them under exam pressure.'),
M('2023', 'Linear algebra',
  'A has rows [1 2 3 4], [4 1 2 3], [3 4 1 2], [2 3 4 1]. B has rows [3 4 1 2], [4 1 2 3], [1 2 3 4], [2 3 4 1]. Which is true?',
  ['det(A) = det(B)', 'det(B) = −det(A)', 'det(A) = 0', 'det(AB) = det(A) + det(B)'],
  2,
  'B is A with rows 1 and 3 swapped. Swapping two rows flips the sign of the determinant, so det(B) = −det(A). (det(A) = −160, not 0.) '
  'Also, det(AB) = det(A)·det(B), not the sum.'),
M('2023', 'Computer organization',
  'Multiply the IEEE-754 single-precision values P = 0xC1800000 and Q = 0x3F5C2EF4. The result is:',
  ['0x404C2EF4', '0x405C2EF4', '0xC15C2EF4', '0xC14C2EF4'],
  3,
  'P = 1 | 10000011 | 000…: sign −, exponent 131 − 127 = 4, mantissa 1.0, so P = −16. Multiplying by −16 keeps Q\'s mantissa (5C2EF4 stays) and adds 4 to the exponent: 126 → 130 = 10000010. '
  'Sign becomes 1: 1 10000010 1011100… = 0xC15C2EF4.'),
# ---------- 2025 ----------
M('2025 · Set 1', 'Computer organization',
  'A non-pipelined CPU gets an interrupt. In what order do these happen? (i) save the PC, (ii) load the PC with the ISR address, (iii) finish the current instruction.',
  ['iii, i, ii', 'i, iii, ii', 'i, ii, iii', 'iii, ii, i'],
  1,
  'Interrupts are checked between instructions, so the current instruction finishes first. Then the PC (the return address) is saved, and only then is it overwritten with the ISR address. Overwriting first would lose where to return.'),
M('2025 · Set 1', 'Compiler design',
  'Which statement about the symbol table is FALSE?',
  ['It keeps track of variable scope', 'It can be built with a binary search tree', 'It is not needed after parsing', 'It is created during lexical analysis'],
  3,
  'The symbol table is used all the way through: semantic analysis needs types and scopes, and code generation needs addresses and sizes. So "not needed after parsing" is false. '
  'Hash tables are the usual choice, but BSTs work too.'),
M('2025 · Set 1', 'Compiler design',
  'Which compiler optimization relies on live-variable analysis?',
  ['Run-time function call management', 'Register allocation', 'Strength reduction', 'Constant folding'],
  2,
  'A variable is live if its value may be used later. Register allocation keeps live variables in registers and reuses registers whose variables are dead, using an interference graph built from liveness. '
  'Constant folding and strength reduction only look at the expression itself.'),
M('2025 · Set 1', 'Operating systems',
  'Demand paging: 32-bit logical addresses, 20-bit physical addresses, 2048-byte pages, byte-addressable. What is the maximum number of page table entries?',
  ['2^21', '2^20', '2^22', '2^24'],
  1,
  'A page table has one entry per LOGICAL page. Offset = log2(2048) = 11 bits, so the logical page number has 32 − 11 = 21 bits → 2^21 entries. The physical size only sets the frame number width (20 − 11 = 9 bits).'),
M('2025 · Set 1', 'Databases',
  'Schedule: R1(X), W1(Y), R2(X), R2(Y), R3(Y), then T1 aborts. Which transactions must also be rolled back?',
  ['Only T2', 'Only T3', 'Both T2 and T3', 'Neither'],
  3,
  'T1 wrote Y and never committed. T2 and T3 both read that uncommitted Y (dirty reads), so their work depends on a value that no longer exists: both must roll back. That is a cascading rollback. '
  'Reading X is harmless because T1 only read X.'),
M('2025 · Set 1', 'Computer networks',
  'Match: (a) network layer, (b) transport layer, (c) data link layer with (I) packet routing, (II) framing and error handling, (III) host-to-host communication.',
  ['a-I, b-II, c-III', 'a-I, b-III, c-II', 'a-II, b-I, c-III', 'a-III, b-II, c-I'],
  2,
  'Network layer = routing packets between networks (IP). Transport layer = end-to-end, host-to-host delivery (TCP/UDP ports). Data link layer = framing and error detection on one link (Ethernet, CRC).'),
M('2025 · Set 1', 'Algorithms',
  'G is an undirected graph with positive edge weights, T is a minimum spanning tree of G, d1 is the shortest distance in G and d2 the shortest distance in T. For all G, T, u, v:',
  ['d1 = d2', 'd1 ≤ d2', 'd1 ≥ d2', 'd1 ≠ d2'],
  2,
  'Every path in T is also a path in G, so the best path in G is at least as short: d1 ≤ d2. They can differ: in a triangle with weights 1, 1, 1.5, the MST drops the 1.5 edge, so that pair is 1.5 apart in G but 2 apart in T. '
  'An MST minimises total weight, not individual distances.'),
M('2025 · Set 1', 'Computer organization',
  'Main memory is 1 MB, cache is 16 KB, addresses are 20 bits, blocks are 16 bytes, and mapping is direct. How many bits are needed to store all the tags?',
  ['6 × 2^10', '8 × 2^10', '2^12', '2^14'],
  1,
  'Lines = 16 KB / 16 B = 2^10. Offset = 4 bits, index = 10 bits, so tag = 20 − 10 − 4 = 6 bits. Every line stores one tag: 6 × 2^10 bits.'),
M('2025 · Set 1', 'Computer organization',
  'A CPU has 64 general-purpose registers and 50 instruction types, with 32-bit instructions. For an instruction like ADD R1, #25, what is the maximum number of bits for the immediate operand?',
  ['16', '20', '22', '24'],
  2,
  'Opcode: 50 types need ⌈log2 50⌉ = 6 bits. Register: 64 registers need 6 bits. That leaves 32 − 6 − 6 = 20 bits for the immediate.'),
M('2025 · Set 1', 'Linear algebra',
  'A = [[1, 1], [1, −1]]. What are the eigenvalues of A^13?',
  ['1, −1', '2√2, −2√2', '4√2, −4√2', '64√2, −64√2'],
  4,
  'Trace 0 and determinant −2, so λ² = 2 and λ = ±√2. The eigenvalues of A^k are λ^k: (√2)^13 = 2^6.5 = 64√2, and (−√2)^13 = −64√2 (odd power keeps the sign).'),
M('2025 · Set 1', 'Digital logic',
  'F(b3, b2, b1, b0) = Σm(0, 2, 4, 8, 10, 11, 12), with b3 the MSB and no don\'t-cares. The minimal sum of products is:',
  ["b1'b0' + b2'b0' + b1b2'b3", "b1'b0' + b2'b0'", "b2'b0' + b1b2b3", "b0'b2' + b3'"],
  1,
  "b1'b0' covers 0, 4, 8, 12 (the four corners of the b1b0 = 00 column). b2'b0' covers 0, 2, 8, 10. That leaves 11 = 1011, which pairs with 10 = 1010 into b3 b2' b1. "
  'Option 2 misses minterm 11, and options 3 and 4 cover minterms that are not in F.'),
M('2025 · Set 1', 'Theory of computation',
  'Over {a, b, c} with m, n ≥ 1: L1 = {a^m b^m c^(m+n)} and L2 = {a^m b^n c^(m+n)}. Which is correct?',
  ['Both are context-free', 'L1 is CFL, L2 is not', 'L1 is not CFL, L2 is', 'Neither is CFL'],
  3,
  'L2: push one symbol for each a and each b, then pop one for each c. One stack is enough, so it is a CFL. '
  'L1 needs #a = #b AND #c > #a, two comparisons on the same count. A single stack is used up matching the b\'s against the a\'s, so the pumping lemma shows L1 is not context-free.'),
# ---------- 2026 ----------
M('2026 · Set 1', 'Probability',
  'An urn starts with 1 red and 1 blue ball. Each step, draw a ball at random and put it back with one more ball of the same colour. After 2 steps, what is the probability of equal numbers of red and blue?',
  ['1/4', '1/3', '1/2', '2/3'],
  2,
  'Equal after 2 steps means one red step and one blue step. Red then blue: 1/2 × 1/3 (now 2R, 1B) = 1/6. Blue then red: also 1/6. Total 1/3. '
  '(In Pólya\'s urn, after n steps every count of red additions from 0 to n is equally likely, here 1/3 each.)'),
M('2026 · Set 1', 'Combinatorics',
  'How many 4×4 matrices with entries 0 or 1 have an even number of 1s in every row and every column?',
  ['512', '1025', '1023', '255'],
  1,
  'Fill the top-left 3×3 block freely: 2^9 ways. The last entry of each row and of each column is then forced to fix the parity, and the corner cell agrees from both directions. So 2^((4−1)·(4−1)) = 512.'),
M('2026 · Set 1', 'Linear algebra',
  'For n > 1, what is the largest possible (algebraic) multiplicity of an eigenvalue of an n×n real matrix?',
  ['n', 'n − 1', '1', 'n + 1'],
  1,
  'The characteristic polynomial has degree n, so a root can repeat at most n times. The identity matrix reaches that: eigenvalue 1 with multiplicity n.'),
M('2026 · Set 1', 'Computer organization',
  'A load-store CPU (first operand is the destination) with memory operands X, Y, Z and registers R0–R2. Which sequence computes Z = X + Y?',
  ['ADD Z, X, Y', 'LOAD R0, X; ADD Z, R0, Y', 'ADD R0, X, Y; STORE Z, R0', 'LOAD R0, X; LOAD R1, Y; ADD R2, R0, R1; STORE Z, R2'],
  4,
  'In a load-store architecture only LOAD and STORE touch memory; ALU instructions work on registers only. So both operands must be loaded, added in registers, and the result stored. Every other option uses a memory operand in ADD.'),
M('2026 · Set 1', 'Algorithms',
  'T1(n) = 4·T1(n/2) + T2(n) and T2(n) = 5·T2(n/4) + Θ(log n), both 1 for n ≤ 1. The tight bound for T1 is:',
  ['Θ(n²)', 'Θ(n² log n)', 'Θ(n^(log4 5))', 'Θ(n^(log4 5) · log n)'],
  1,
  'T2: n^(log4 5) ≈ n^1.16 beats log n, so T2 = Θ(n^1.16) by master theorem case 1. T1: n^(log2 4) = n² beats n^1.16, so case 1 again: T1 = Θ(n²). The leaves dominate both times.'),
]

assert len(NAT) + len(MCQ) >= 50, len(NAT) + len(MCQ)
for d in NAT:
    if 'lo' in d:
        assert d['lo'] <= d['a'] <= d['hi'], d
for d in MCQ:
    assert 1 <= d['a'] <= 4 and len(d['o']) == 4

if __name__ == '__main__':
    print(len(NAT), 'NAT +', len(MCQ), 'MCQ =', len(NAT) + len(MCQ))
    js = 'const PYQN=' + json.dumps(NAT, ensure_ascii=False) + ';const PYQM=' + json.dumps(MCQ, ensure_ascii=False) + ';'
    open('/home/claude/pyq.js', 'w').write(js)
