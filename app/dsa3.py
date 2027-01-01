"""DSA patterns 21-30: graphs, backtracking, greedy, dynamic programming, trie."""
from dsa_kit import PAT, Q
from dsa2 import HEAP_JS as H

PATTERNS = [
# ------------------------------------------------------------------ 21
PAT('gb', 'BFS: shortest path (unweighted)', '🌊', 'Graphs',
 'When every move costs the same (one step), breadth-first search finds the shortest path: it explores everything 1 step away, then 2 steps, and so on, like a ripple. The first time you reach the target is the shortest. Start from ALL sources together when several things spread at once.',
 'A rumour spreading in a hostel: minute 1 your roommates know, minute 2 their neighbours, and so on.',
 ['"minimum number of steps / moves / minutes"', '"shortest path" where every edge costs the same', '"spreads", "infects", "rots" every minute (multi-source)', 'States you can change one step at a time (lock codes, word ladders)'],
 [('BFS', 'Breadth-first search: visit nodes in order of distance from the start, using a queue.'),
  ('Unweighted', 'Every edge has the same cost, so "fewest edges" = "shortest".'),
  ('Multi-source BFS', 'Put all starting points in the queue at time 0.'),
  ('State', 'Whatever describes "where you are": a cell, a word, a lock code.'),
  ('Mark on push', 'Mark a node visited when you ADD it to the queue, not when you pop it, so it is never added twice.')],
 ['queue = [start]; mark start visited; steps = 0.', 'While queue: for each node in this level: if it is the target return steps; push unvisited neighbours (mark them).', 'steps += 1 after each level.', 'If the queue empties, the target is unreachable: −1.'],
 'O(V + E) time (cells × 4 for a grid), O(V) space.',
 [('Queue', 'q = deque([(r, c)])', 'let q = [[r, c]];', 'Deque<int[]> q = new ArrayDeque<>(); q.add(new int[]{r, c});'),
  ('Visited set of states', 'seen = {start}', 'const seen = new Set([start]);', 'Set<String> seen = new HashSet<>(List.of(start));'),
  ('8 directions', 'for dr in (-1,0,1):\n  for dc in (-1,0,1):', 'for (let dr = -1; dr <= 1; dr++) for (let dc = -1; dc <= 1; dc++)', 'for (int dr = -1; dr <= 1; dr++) for (int dc = -1; dc <= 1; dc++)'),
  ('Change one char', 's[:i] + ch + s[i+1:]', 's.slice(0, i) + ch + s.slice(i + 1)', 'char[] a = s.toCharArray(); a[i] = ch; new String(a)')],
 ('''from collections import deque
def shortest(start, target):
    q, seen, steps = deque([start]), {start}, 0
    while q:
        for _ in range(len(q)):          # one ring of the ripple
            node = q.popleft()
            if node == target:
                return steps
            for nb in neighbours(node):
                if nb not in seen:
                    seen.add(nb)         # mark when pushing
                    q.append(nb)
        steps += 1
    return -1''',
  '''function shortest(start, target) {
  let q = [start], steps = 0;
  const seen = new Set([start]);
  while (q.length) {
    const next = [];
    for (const node of q) {
      if (node === target) return steps;
      for (const nb of neighbours(node))
        if (!seen.has(nb)) { seen.add(nb); next.push(nb); }
    }
    q = next;
    steps++;
  }
  return -1;
}''',
  '''static int shortest(String start, String target) {
    Deque<String> q = new ArrayDeque<>(List.of(start));
    Set<String> seen = new HashSet<>(List.of(start));
    for (int steps = 0; !q.isEmpty(); steps++) {
        for (int s = q.size(); s > 0; s--) {
            String node = q.poll();
            if (node.equals(target)) return steps;
            for (String nb : neighbours(node))
                if (seen.add(nb)) q.add(nb);
        }
    }
    return -1;
}'''),
 ['Using DFS for "shortest": DFS finds A path, not the shortest one.', 'Marking visited only when popping: the same node gets queued many times.'],
 [
 Q('gb1', 'How fast does the rot spread?', 'Medium',
   'In a fruit warehouse grid, 0 is empty, 1 is a fresh mango and 2 is a rotten mango. Every minute, rot spreads from each rotten mango to fresh mangoes next to it (up, down, left, right).',
   'Return the minutes until no fresh mango is left, or −1 if some can never rot.',
   ['int[][]'], 'int',
   [[[[[2, 1, 1], [1, 1, 0], [0, 1, 1]]], 4], [[[[2, 1, 1], [0, 1, 1], [1, 0, 1]]], -1], [[[[0, 2]]], 0], [[[[1]]], -1], [[[[2, 1, 1, 1, 2]]], 2]],
   ['All rotten mangoes spread at the same time: put ALL of them in the queue at minute 0 (multi-source BFS).', 'Count fresh mangoes. Each BFS level is one minute; rotting a mango decreases the count.', 'while q and fresh: process one level, rot neighbours, minutes += 1. Return minutes if fresh == 0 else −1.'],
   'Multi-source BFS spreads from every rotten mango at once, so each level of the BFS is exactly one minute. If fresh mangoes remain when the queue is empty, they are cut off.',
   'O(R × C) time and space.',
   'from collections import deque\ndef rot_minutes(g):\n    R, C = len(g), len(g[0])\n    q, fresh = deque(), 0\n    for r in range(R):\n        for c in range(C):\n            if g[r][c] == 2: q.append((r, c))\n            elif g[r][c] == 1: fresh += 1\n    minutes = 0\n    while q and fresh:\n        for _ in range(len(q)):\n            r, c = q.popleft()\n            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):\n                if 0 <= nr < R and 0 <= nc < C and g[nr][nc] == 1:\n                    g[nr][nc] = 2\n                    fresh -= 1\n                    q.append((nr, nc))\n        minutes += 1\n    return minutes if fresh == 0 else -1',
   'function rotMinutes(g) {\n  const R = g.length, C = g[0].length;\n  let q = [], fresh = 0;\n  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {\n    if (g[r][c] === 2) q.push([r, c]);\n    else if (g[r][c] === 1) fresh++;\n  }\n  let minutes = 0;\n  while (q.length && fresh) {\n    const next = [];\n    for (const [r, c] of q)\n      for (const [nr, nc] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]])\n        if (nr >= 0 && nr < R && nc >= 0 && nc < C && g[nr][nc] === 1) { g[nr][nc] = 2; fresh--; next.push([nr, nc]); }\n    q = next;\n    minutes++;\n  }\n  return fresh === 0 ? minutes : -1;\n}',
   'static int rotMinutes(int[][] g) {\n    int R = g.length, C = g[0].length, fresh = 0, minutes = 0;\n    Deque<int[]> q = new ArrayDeque<>();\n    for (int r = 0; r < R; r++) for (int c = 0; c < C; c++) {\n        if (g[r][c] == 2) q.add(new int[]{r, c});\n        else if (g[r][c] == 1) fresh++;\n    }\n    int[][] D = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};\n    while (!q.isEmpty() && fresh > 0) {\n        for (int s = q.size(); s > 0; s--) {\n            int[] p = q.poll();\n            for (int[] d : D) {\n                int nr = p[0] + d[0], nc = p[1] + d[1];\n                if (nr >= 0 && nr < R && nc >= 0 && nc < C && g[nr][nc] == 1) { g[nr][nc] = 2; fresh--; q.add(new int[]{nr, nc}); }\n            }\n        }\n        minutes++;\n    }\n    return fresh == 0 ? minutes : -1;\n}'),
 Q('gb2', 'Robot across the warehouse floor', 'Medium',
   'A warehouse floor is an n × n grid: 0 is free, 1 is a rack. A robot starts at the top-left and must reach the bottom-right, moving to any of the 8 neighbouring cells.',
   'Return the number of cells on the shortest clear path (including start and end), or −1 if impossible.',
   ['int[][]'], 'int',
   [[[[[0, 1], [1, 0]]], 2], [[[[0, 0, 0], [1, 1, 0], [1, 1, 0]]], 4], [[[[1, 0, 0], [1, 1, 0], [1, 1, 0]]], -1], [[[[0]]], 1]],
   ['Equal-cost moves + "shortest" = BFS from the start cell.', 'Neighbours are the 8 cells around; skip racks and visited cells.', 'If start or end is a rack → −1. BFS storing (r, c, length); return length when you pop the end.'],
   'BFS reaches cells in order of path length, so the first time we pop the bottom-right cell we have the shortest path. Marking cells when queued prevents duplicates.',
   'O(n²) time and space.',
   'from collections import deque\ndef robot_path(g):\n    n = len(g)\n    if g[0][0] or g[n - 1][n - 1]:\n        return -1\n    q = deque([(0, 0, 1)])\n    g[0][0] = 1\n    while q:\n        r, c, d = q.popleft()\n        if r == n - 1 and c == n - 1:\n            return d\n        for dr in (-1, 0, 1):\n            for dc in (-1, 0, 1):\n                nr, nc = r + dr, c + dc\n                if 0 <= nr < n and 0 <= nc < n and g[nr][nc] == 0:\n                    g[nr][nc] = 1\n                    q.append((nr, nc, d + 1))\n    return -1',
   'function robotPath(g) {\n  const n = g.length;\n  if (g[0][0] || g[n - 1][n - 1]) return -1;\n  const q = [[0, 0, 1]];\n  g[0][0] = 1;\n  for (let i = 0; i < q.length; i++) {\n    const [r, c, d] = q[i];\n    if (r === n - 1 && c === n - 1) return d;\n    for (let dr = -1; dr <= 1; dr++) for (let dc = -1; dc <= 1; dc++) {\n      const nr = r + dr, nc = c + dc;\n      if (nr >= 0 && nr < n && nc >= 0 && nc < n && g[nr][nc] === 0) { g[nr][nc] = 1; q.push([nr, nc, d + 1]); }\n    }\n  }\n  return -1;\n}',
   'static int robotPath(int[][] g) {\n    int n = g.length;\n    if (g[0][0] == 1 || g[n - 1][n - 1] == 1) return -1;\n    Deque<int[]> q = new ArrayDeque<>();\n    q.add(new int[]{0, 0, 1});\n    g[0][0] = 1;\n    while (!q.isEmpty()) {\n        int[] p = q.poll();\n        if (p[0] == n - 1 && p[1] == n - 1) return p[2];\n        for (int dr = -1; dr <= 1; dr++) for (int dc = -1; dc <= 1; dc++) {\n            int nr = p[0] + dr, nc = p[1] + dc;\n            if (nr >= 0 && nr < n && nc >= 0 && nc < n && g[nr][nc] == 0) { g[nr][nc] = 1; q.add(new int[]{nr, nc, p[2] + 1}); }\n        }\n    }\n    return -1;\n}'),
 Q('gb3', 'Crack the bike lock', 'Medium',
   'Your bike lock has 4 wheels, each 0–9, starting at "0000". One move turns one wheel up or down by one (9 wraps to 0). Some codes jam the lock ("deadends") and must never be reached.',
   'Return the fewest moves to reach target, or −1 if impossible.',
   ['String[]', 'String'], 'int',
   [[[['0201', '0101', '0102', '1212', '2002'], '0202'], 6], [[['8888'], '0009'], 1], [[['8887', '8889', '8878', '8898', '8788', '8988', '7888', '9888'], '8888'], -1], [[['0000'], '8888'], -1], [[[], '0000'], 0]],
   ['Each lock code is a node; codes one turn apart are neighbours. Every move costs 1 → BFS.', 'Each code has 8 neighbours: 4 wheels × (up, down).', 'BFS from "0000" (unless it is a deadend), skipping deadends and seen codes; levels = moves.'],
   'The "graph" is never built: neighbours are generated on the fly by turning each wheel. Treating deadends as already visited keeps BFS from entering them.',
   'O(10⁴ × 8) time, O(10⁴) space.',
   'from collections import deque\ndef crack_lock(deadends, target):\n    seen = set(deadends)\n    if "0000" in seen:\n        return -1\n    q, moves = deque(["0000"]), 0\n    seen.add("0000")\n    while q:\n        for _ in range(len(q)):\n            s = q.popleft()\n            if s == target:\n                return moves\n            for i in range(4):\n                d = int(s[i])\n                for nd in ((d + 1) % 10, (d + 9) % 10):\n                    t = s[:i] + str(nd) + s[i + 1:]\n                    if t not in seen:\n                        seen.add(t)\n                        q.append(t)\n        moves += 1\n    return -1',
   'function crackLock(deadends, target) {\n  const seen = new Set(deadends);\n  if (seen.has("0000")) return -1;\n  seen.add("0000");\n  let q = ["0000"], moves = 0;\n  while (q.length) {\n    const next = [];\n    for (const s of q) {\n      if (s === target) return moves;\n      for (let i = 0; i < 4; i++) {\n        const d = +s[i];\n        for (const nd of [(d + 1) % 10, (d + 9) % 10]) {\n          const t = s.slice(0, i) + nd + s.slice(i + 1);\n          if (!seen.has(t)) { seen.add(t); next.push(t); }\n        }\n      }\n    }\n    q = next;\n    moves++;\n  }\n  return -1;\n}',
   'static int crackLock(String[] deadends, String target) {\n    Set<String> seen = new HashSet<>(Arrays.asList(deadends));\n    if (!seen.add("0000")) return -1;\n    Deque<String> q = new ArrayDeque<>(List.of("0000"));\n    for (int moves = 0; !q.isEmpty(); moves++) {\n        for (int s = q.size(); s > 0; s--) {\n            String cur = q.poll();\n            if (cur.equals(target)) return moves;\n            for (int i = 0; i < 4; i++) {\n                int d = cur.charAt(i) - \'0\';\n                for (int nd : new int[]{(d + 1) % 10, (d + 9) % 10}) {\n                    String t = cur.substring(0, i) + nd + cur.substring(i + 1);\n                    if (seen.add(t)) q.add(t);\n                }\n            }\n        }\n    }\n    return -1;\n}'),
 Q('gb4', 'Word ladder for the puzzle column', 'Hard',
   'A newspaper puzzle: turn one word into another by changing one letter at a time, and every in-between word must be in the dictionary.',
   'Return the number of words in the shortest transformation sequence from begin to end (including both), or 0 if impossible. end must be in the word list.',
   ['String', 'String', 'String[]'], 'int',
   [[['hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']], 5], [['hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log']], 0], [['a', 'c', ['a', 'b', 'c']], 2], [['cold', 'warm', ['cord', 'card', 'ward', 'warm', 'worm', 'word', 'wore', 'core']], 5]],
   ['Words are nodes; two words are neighbours if they differ by one letter. Shortest → BFS.', 'Generate neighbours by trying all 26 letters at each position and keeping the ones in the word set.', 'Remove a word from the set when you queue it, so it is never visited twice.'],
   'BFS over words finds the fewest changes. Generating candidates (length × 26) and checking a hash set is much faster than comparing every pair of words.',
   'O(N × L × 26) time, O(N) space.',
   'from collections import deque\ndef ladder(begin, end, words):\n    left = set(words)\n    if end not in left:\n        return 0\n    q, steps = deque([begin]), 1\n    while q:\n        for _ in range(len(q)):\n            w = q.popleft()\n            if w == end:\n                return steps\n            for i in range(len(w)):\n                for ch in "abcdefghijklmnopqrstuvwxyz":\n                    t = w[:i] + ch + w[i + 1:]\n                    if t in left:\n                        left.remove(t)\n                        q.append(t)\n        steps += 1\n    return 0',
   'function ladder(begin, end, words) {\n  const left = new Set(words);\n  if (!left.has(end)) return 0;\n  let q = [begin], steps = 1;\n  while (q.length) {\n    const next = [];\n    for (const w of q) {\n      if (w === end) return steps;\n      for (let i = 0; i < w.length; i++)\n        for (let k = 0; k < 26; k++) {\n          const t = w.slice(0, i) + String.fromCharCode(97 + k) + w.slice(i + 1);\n          if (left.has(t)) { left.delete(t); next.push(t); }\n        }\n    }\n    q = next;\n    steps++;\n  }\n  return 0;\n}',
   'static int ladder(String begin, String end, String[] words) {\n    Set<String> left = new HashSet<>(Arrays.asList(words));\n    if (!left.contains(end)) return 0;\n    Deque<String> q = new ArrayDeque<>(List.of(begin));\n    for (int steps = 1; !q.isEmpty(); steps++) {\n        for (int s = q.size(); s > 0; s--) {\n            String w = q.poll();\n            if (w.equals(end)) return steps;\n            char[] a = w.toCharArray();\n            for (int i = 0; i < a.length; i++) {\n                char old = a[i];\n                for (char ch = \'a\'; ch <= \'z\'; ch++) {\n                    a[i] = ch;\n                    String t = new String(a);\n                    if (left.remove(t)) q.add(t);\n                }\n                a[i] = old;\n            }\n        }\n    }\n    return 0;\n}'),
 ]),
# ------------------------------------------------------------------ 22
PAT('ts', 'Topological sort', '🧱', 'Graphs',
 'Order tasks so every task comes after the tasks it depends on. Count each task\'s unmet dependencies (in-degree). Start with tasks that have none; each time you finish one, reduce the count of the tasks waiting on it, and start any that reach 0. If some tasks never reach 0, there is a cycle.',
 'Getting dressed: socks before shoes, shirt before tie. Anything with nothing left to wait for can be done next.',
 ['"prerequisites", "depends on", "must come before"', '"order of courses / builds / tasks / installs"', '"is it possible to finish all" (cycle check)', 'Directed graph with no loops (DAG)'],
 [('Directed edge a → b', 'a must happen before b.'),
  ('In-degree', 'How many arrows point INTO a node: unmet dependencies.'),
  ('DAG', 'Directed Acyclic Graph: arrows and no loops. Only a DAG has a valid order.'),
  ('Kahn\'s algorithm', 'The in-degree + queue method described here.'),
  ('Adjacency list', 'For each node, the list of nodes it points to.')],
 ['Build the adjacency list and the in-degree count.', 'Queue every node with in-degree 0.', 'Pop a node, add it to the order; for each neighbour, in-degree −= 1; if it hits 0, queue it.', 'If the order has fewer nodes than the graph → there is a cycle.'],
 'O(V + E) time and space.',
 [('Adjacency list', 'adj = [[] for _ in range(n)]', 'const adj = Array.from({ length: n }, () => []);', 'List<List<Integer>> adj = new ArrayList<>(); for (…) adj.add(new ArrayList<>());'),
  ('Edge a → b', 'adj[a].append(b); indeg[b] += 1', 'adj[a].push(b); indeg[b]++;', 'adj.get(a).add(b); indeg[b]++;'),
  ('Start queue', 'q = deque(i for i in range(n) if indeg[i] == 0)', 'let q = [...Array(n).keys()].filter(i => !indeg[i]);', 'for (int i = 0; i < n; i++) if (indeg[i] == 0) q.add(i);'),
  ('Map name → list', 'defaultdict(list)', 'new Map() + get/set', 'Map<String, List<String>> + computeIfAbsent')],
 ('''from collections import deque
def topo(n, edges):              # edges: [a, b] means a before b
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in edges:
        adj[a].append(b)
        indeg[b] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        x = q.popleft()
        order.append(x)
        for y in adj[x]:
            indeg[y] -= 1
            if indeg[y] == 0:
                q.append(y)
    return order if len(order) == n else []   # [] = cycle''',
  '''function topo(n, edges) {          // [a, b]: a before b
  const adj = Array.from({ length: n }, () => []), indeg = new Array(n).fill(0);
  for (const [a, b] of edges) { adj[a].push(b); indeg[b]++; }
  const q = [];
  for (let i = 0; i < n; i++) if (indeg[i] === 0) q.push(i);
  const order = [];
  for (let i = 0; i < q.length; i++) {
    const x = q[i];
    order.push(x);
    for (const y of adj[x]) if (--indeg[y] === 0) q.push(y);
  }
  return order.length === n ? order : [];   // [] = cycle
}''',
  '''static List<Integer> topo(int n, int[][] edges) {   // [a, b]: a before b
    List<List<Integer>> adj = new ArrayList<>();
    for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
    int[] indeg = new int[n];
    for (int[] e : edges) { adj.get(e[0]).add(e[1]); indeg[e[1]]++; }
    Deque<Integer> q = new ArrayDeque<>();
    for (int i = 0; i < n; i++) if (indeg[i] == 0) q.add(i);
    List<Integer> order = new ArrayList<>();
    while (!q.isEmpty()) {
        int x = q.poll();
        order.add(x);
        for (int y : adj.get(x)) if (--indeg[y] == 0) q.add(y);
    }
    return order.size() == n ? order : new ArrayList<>();   // empty = cycle
}'''),
 ['Reversing the edge direction: read "[course, prereq]" carefully.', 'Forgetting nodes that have no edges at all (they still need to be in the order).'],
 [
 Q('ts1', 'Can you finish the degree?', 'Medium',
   'A university has n courses (0..n−1). Each pair [a, b] means you must pass b before a. If the rules contain a loop, nobody can finish.',
   'Return true if all courses can be completed.',
   ['int', 'int[][]'], 'boolean',
   [[[2, [[1, 0]]], True], [[2, [[1, 0], [0, 1]]], False], [[3, []], True], [[4, [[1, 0], [2, 1], [3, 2], [1, 3]]], False], [[3, [[1, 0], [2, 0]]], True]],
   ['Course b → course a is an arrow. Finishing everything = no cycle.', 'Kahn\'s algorithm: take courses with no unmet prerequisites, one by one.', 'count how many courses get taken; return count == n.'],
   'If there is a cycle, the courses in it each wait for another one in the cycle, so their in-degree never reaches 0 and they are never taken. Counting the taken courses detects that.',
   'O(V + E) time and space.',
   'from collections import deque\ndef can_finish(n, pre):\n    adj = [[] for _ in range(n)]\n    indeg = [0] * n\n    for a, b in pre:\n        adj[b].append(a)\n        indeg[a] += 1\n    q = deque(i for i in range(n) if indeg[i] == 0)\n    taken = 0\n    while q:\n        x = q.popleft()\n        taken += 1\n        for y in adj[x]:\n            indeg[y] -= 1\n            if indeg[y] == 0:\n                q.append(y)\n    return taken == n',
   'function canFinish(n, pre) {\n  const adj = Array.from({ length: n }, () => []), indeg = new Array(n).fill(0);\n  for (const [a, b] of pre) { adj[b].push(a); indeg[a]++; }\n  const q = [];\n  for (let i = 0; i < n; i++) if (!indeg[i]) q.push(i);\n  for (let i = 0; i < q.length; i++) for (const y of adj[q[i]]) if (--indeg[y] === 0) q.push(y);\n  return q.length === n;\n}',
   'static boolean canFinish(int n, int[][] pre) {\n    List<List<Integer>> adj = new ArrayList<>();\n    for (int i = 0; i < n; i++) adj.add(new ArrayList<>());\n    int[] indeg = new int[n];\n    for (int[] p : pre) { adj.get(p[1]).add(p[0]); indeg[p[0]]++; }\n    Deque<Integer> q = new ArrayDeque<>();\n    for (int i = 0; i < n; i++) if (indeg[i] == 0) q.add(i);\n    int taken = 0;\n    while (!q.isEmpty()) {\n        int x = q.poll();\n        taken++;\n        for (int y : adj.get(x)) if (--indeg[y] == 0) q.add(y);\n    }\n    return taken == n;\n}'),
 Q('ts2', 'Build order for the project', 'Medium',
   'A build tool must compile n modules (0..n−1). Each [a, b] means b must be built before a. When several modules are ready, it builds the lowest-numbered one first, so the order is always the same.',
   'Return the build order (smallest ready module first), or [] if there is a cycle.',
   ['int', 'int[][]'], 'int[]',
   [[[4, [[1, 0], [2, 0], [3, 1], [3, 2]]], [0, 1, 2, 3]], [[2, [[0, 1]]], [1, 0]], [[3, [[0, 1], [1, 2], [2, 0]]], []], [[3, []], [0, 1, 2]], [[5, [[0, 4], [1, 4], [2, 3]]], [3, 2, 4, 0, 1]]],
   ['Kahn\'s algorithm gives a valid order.', 'To always pick the smallest ready module, use a MIN-HEAP instead of a plain queue.', 'heap of in-degree-0 modules; pop smallest, append, lower neighbours\' in-degree; push any that hit 0.'],
   'Any ready module may go next, so a valid order is not unique. Swapping the queue for a min-heap makes the choice deterministic (lexicographically smallest order) at an extra log factor.',
   'O((V + E) log V) time, O(V + E) space.',
   'import heapq\ndef build_order(n, deps):\n    adj = [[] for _ in range(n)]\n    indeg = [0] * n\n    for a, b in deps:\n        adj[b].append(a)\n        indeg[a] += 1\n    h = [i for i in range(n) if indeg[i] == 0]\n    heapq.heapify(h)\n    order = []\n    while h:\n        x = heapq.heappop(h)\n        order.append(x)\n        for y in adj[x]:\n            indeg[y] -= 1\n            if indeg[y] == 0:\n                heapq.heappush(h, y)\n    return order if len(order) == n else []',
   H + 'function buildOrder(n, deps) {\n  const adj = Array.from({ length: n }, () => []), indeg = new Array(n).fill(0);\n  for (const [a, b] of deps) { adj[b].push(a); indeg[a]++; }\n  const h = new Heap();\n  for (let i = 0; i < n; i++) if (!indeg[i]) h.push(i);\n  const order = [];\n  while (h.size) {\n    const x = h.pop();\n    order.push(x);\n    for (const y of adj[x]) if (--indeg[y] === 0) h.push(y);\n  }\n  return order.length === n ? order : [];\n}',
   'static int[] buildOrder(int n, int[][] deps) {\n    List<List<Integer>> adj = new ArrayList<>();\n    for (int i = 0; i < n; i++) adj.add(new ArrayList<>());\n    int[] indeg = new int[n];\n    for (int[] d : deps) { adj.get(d[1]).add(d[0]); indeg[d[0]]++; }\n    PriorityQueue<Integer> h = new PriorityQueue<>();\n    for (int i = 0; i < n; i++) if (indeg[i] == 0) h.add(i);\n    int[] order = new int[n];\n    int k = 0;\n    while (!h.isEmpty()) {\n        int x = h.poll();\n        order[k++] = x;\n        for (int y : adj.get(x)) if (--indeg[y] == 0) h.add(y);\n    }\n    return k == n ? order : new int[0];\n}'),
 Q('ts3', 'Fewest semesters to graduate', 'Medium',
   'Courses 1..n with rules [a, b] meaning a must be passed before b. You can take any number of courses in a semester, as long as their prerequisites were passed in earlier semesters.',
   'Return the minimum number of semesters to take all courses, or −1 if impossible (cycle).',
   ['int', 'int[][]'], 'int',
   [[[3, [[1, 3], [2, 3]]], 2], [[3, [[1, 2], [2, 3], [3, 1]]], -1], [[4, []], 1], [[5, [[1, 2], [2, 3], [3, 4], [1, 5]]], 4]],
   ['Do Kahn\'s algorithm level by level: everything with in-degree 0 right now is one semester.', 'Count the levels; also count courses taken to detect a cycle.', 'while q: semesters += 1; process exactly len(q) courses; queue newly free ones.'],
   'Courses that become free at the same time can be taken together, so each BFS level of Kahn\'s algorithm is a semester. The number of levels is the longest chain of prerequisites.',
   'O(V + E) time and space.',
   'from collections import deque\ndef semesters(n, rel):\n    adj = [[] for _ in range(n + 1)]\n    indeg = [0] * (n + 1)\n    for a, b in rel:\n        adj[a].append(b)\n        indeg[b] += 1\n    q = deque(i for i in range(1, n + 1) if indeg[i] == 0)\n    sems = taken = 0\n    while q:\n        sems += 1\n        for _ in range(len(q)):\n            x = q.popleft()\n            taken += 1\n            for y in adj[x]:\n                indeg[y] -= 1\n                if indeg[y] == 0:\n                    q.append(y)\n    return sems if taken == n else -1',
   'function semesters(n, rel) {\n  const adj = Array.from({ length: n + 1 }, () => []), indeg = new Array(n + 1).fill(0);\n  for (const [a, b] of rel) { adj[a].push(b); indeg[b]++; }\n  let q = [];\n  for (let i = 1; i <= n; i++) if (!indeg[i]) q.push(i);\n  let sems = 0, taken = 0;\n  while (q.length) {\n    sems++;\n    taken += q.length;\n    const next = [];\n    for (const x of q) for (const y of adj[x]) if (--indeg[y] === 0) next.push(y);\n    q = next;\n  }\n  return taken === n ? sems : -1;\n}',
   'static int semesters(int n, int[][] rel) {\n    List<List<Integer>> adj = new ArrayList<>();\n    for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());\n    int[] indeg = new int[n + 1];\n    for (int[] r : rel) { adj.get(r[0]).add(r[1]); indeg[r[1]]++; }\n    Deque<Integer> q = new ArrayDeque<>();\n    for (int i = 1; i <= n; i++) if (indeg[i] == 0) q.add(i);\n    int sems = 0, taken = 0;\n    while (!q.isEmpty()) {\n        sems++;\n        for (int s = q.size(); s > 0; s--) {\n            int x = q.poll();\n            taken++;\n            for (int y : adj.get(x)) if (--indeg[y] == 0) q.add(y);\n        }\n    }\n    return taken == n ? sems : -1;\n}'),
 Q('ts4', 'Which dishes can the kitchen make?', 'Medium',
   'A cloud kitchen has recipes, each needing ingredients. Some ingredients are themselves recipes (e.g. "sandwich" needs "bread"). Given the raw supplies in stock, which recipes can be cooked?',
   'Return every recipe that can be made (any order). Ingredient lists can refer to other recipes.',
   ['String[]', 'List<List<String>>', 'String[]'], 'List<String>',
   [[[['bread'], [['yeast', 'flour']], ['yeast', 'flour', 'corn']], ['bread']], [[['bread', 'sandwich'], [['yeast', 'flour'], ['bread', 'meat']], ['yeast', 'flour', 'meat']], ['bread', 'sandwich']], [[['bread', 'sandwich', 'burger'], [['yeast', 'flour'], ['bread', 'meat'], ['sandwich', 'meat', 'bread']], ['yeast', 'flour', 'meat']], ['bread', 'sandwich', 'burger']], [[['a', 'b'], [['b'], ['a']], []], []]],
   ['Ingredient → recipe is an arrow. A recipe\'s in-degree = how many of its ingredients are still missing.', 'Supplies are the starting queue. When an item becomes available, it lowers the missing count of every recipe that uses it.', 'When a recipe\'s count hits 0 it can be made: record it and queue it as a new available item.'],
   'Topological sort works on names too: use maps instead of arrays. Recipes stuck in a cycle (a needs b, b needs a) never reach 0 missing, so they are correctly left out.',
   'O(total ingredients) time and space.',
   'from collections import deque, defaultdict\ndef cookable(recipes, ingredients, supplies):\n    used_by = defaultdict(list)\n    missing = {}\n    for r, ing in zip(recipes, ingredients):\n        missing[r] = len(ing)\n        for x in ing:\n            used_by[x].append(r)\n    q, out = deque(supplies), []\n    while q:\n        x = q.popleft()\n        for r in used_by[x]:\n            missing[r] -= 1\n            if missing[r] == 0:\n                out.append(r)\n                q.append(r)\n    return out',
   'function cookable(recipes, ingredients, supplies) {\n  const usedBy = new Map(), missing = new Map();\n  recipes.forEach((r, i) => {\n    missing.set(r, ingredients[i].length);\n    for (const x of ingredients[i]) {\n      if (!usedBy.has(x)) usedBy.set(x, []);\n      usedBy.get(x).push(r);\n    }\n  });\n  const q = [...supplies], out = [];\n  for (let i = 0; i < q.length; i++)\n    for (const r of usedBy.get(q[i]) || []) {\n      missing.set(r, missing.get(r) - 1);\n      if (missing.get(r) === 0) { out.push(r); q.push(r); }\n    }\n  return out;\n}',
   'static List<String> cookable(String[] recipes, List<List<String>> ingredients, String[] supplies) {\n    Map<String, List<String>> usedBy = new HashMap<>();\n    Map<String, Integer> missing = new HashMap<>();\n    for (int i = 0; i < recipes.length; i++) {\n        missing.put(recipes[i], ingredients.get(i).size());\n        for (String x : ingredients.get(i)) usedBy.computeIfAbsent(x, k -> new ArrayList<>()).add(recipes[i]);\n    }\n    Deque<String> q = new ArrayDeque<>(Arrays.asList(supplies));\n    List<String> out = new ArrayList<>();\n    while (!q.isEmpty()) {\n        for (String r : usedBy.getOrDefault(q.poll(), List.of())) {\n            missing.merge(r, -1, Integer::sum);\n            if (missing.get(r) == 0) { out.add(r); q.add(r); }\n        }\n    }\n    return out;\n}', uo=1),
 ]),
# ------------------------------------------------------------------ 23
PAT('uf', 'Union-Find (disjoint sets)', '🤝', 'Graphs',
 'Keep groups that only ever merge. Each item points to a parent; following parents leads to the group\'s leader (root). find(x) gets the leader, union(a, b) joins two groups by linking one leader under the other. With path compression it is almost O(1) per call.',
 'Merging WhatsApp groups: to know if two people are in the same group, check whether they have the same group admin at the top.',
 ['"connected?", "same group?", "number of groups" while edges are added', '"redundant / extra connection", "creates a cycle"', '"minimum cost to connect all" (Kruskal)', '"equations a == b, b != c" consistency'],
 [('parent[x]', 'Who x points to. A root points to itself.'),
  ('find(x)', 'Follow parents to the root: the group\'s id.'),
  ('union(a, b)', 'Link root of a under root of b (if different). Returns False if already together.'),
  ('Path compression', 'While finding, make nodes point closer to the root so later finds are faster.'),
  ('Kruskal', 'Sort edges by cost; add an edge if it joins two different groups. Builds the cheapest network.')],
 ['parent = [0, 1, …, n−1].', 'find(x): while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x].', 'union(a, b): ra, rb = find(a), find(b); if equal → already joined; else parent[ra] = rb.', 'Count groups = number of successful unions subtracted from n.'],
 'Almost O(1) per operation (inverse Ackermann), O(n) space.',
 [('Parent array', 'parent = list(range(n))', 'const parent = [...Array(n).keys()];', 'int[] parent = new int[n]; for (int i = 0; i < n; i++) parent[i] = i;'),
  ('Find with compression', 'while p[x] != x:\n    p[x] = p[p[x]]; x = p[x]', 'while (p[x] !== x) { p[x] = p[p[x]]; x = p[x]; }', 'while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }'),
  ('Sort edges by cost', 'edges.sort(key=lambda e: e[2])', 'edges.sort((a, b) => a[2] - b[2]);', 'Arrays.sort(edges, (a, b) -> a[2] - b[2]);'),
  ('Letter to index', 'ord(c) - 97', 'c.charCodeAt(0) - 97', 'c - \'a\'')],
 ('''def make(n):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]   # path compression
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb:
            return False                   # already together
        parent[ra] = rb
        return True
    return find, union''',
  '''function make(n) {
  const parent = [...Array(n).keys()];
  const find = x => {
    while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; }
    return x;
  };
  const union = (a, b) => {
    const ra = find(a), rb = find(b);
    if (ra === rb) return false;          // already together
    parent[ra] = rb;
    return true;
  };
  return { find, union };
}''',
  '''static int[] parent;
static int find(int x) {
    while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
    return x;
}
static boolean union(int a, int b) {
    int ra = find(a), rb = find(b);
    if (ra == rb) return false;          // already together
    parent[ra] = rb;
    return true;
}'''),
 ['Writing parent[a] = b instead of linking the ROOTS.', 'Comparing parent[a] == parent[b] instead of find(a) == find(b).'],
 [
 Q('uf1', 'How many separate office networks?', 'Medium',
   'n computers (0..n−1) and a list of cables [a, b]. Computers linked directly or through others form one network. IT wants the number of separate networks.',
   'Return the number of connected components.',
   ['int', 'int[][]'], 'int',
   [[[5, [[0, 1], [1, 2], [3, 4]]], 2], [[5, [[0, 1], [1, 2], [2, 3], [3, 4]]], 1], [[3, []], 3], [[4, [[0, 1], [1, 0], [2, 3]]], 2]],
   ['Start with n groups (each computer alone).', 'Every cable that joins two DIFFERENT groups reduces the count by 1.', 'count = n; for a, b in edges: if union(a, b): count −= 1.'],
   'Each successful union merges two groups into one. Cables inside an existing group change nothing, which union reports by returning False.',
   'O(E · α(n)) time, O(n) space.',
   'def networks(n, edges):\n    parent = list(range(n))\n    def find(x):\n        while parent[x] != x:\n            parent[x] = parent[parent[x]]\n            x = parent[x]\n        return x\n    count = n\n    for a, b in edges:\n        ra, rb = find(a), find(b)\n        if ra != rb:\n            parent[ra] = rb\n            count -= 1\n    return count',
   'function networks(n, edges) {\n  const parent = [...Array(n).keys()];\n  const find = x => { while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; };\n  let count = n;\n  for (const [a, b] of edges) {\n    const ra = find(a), rb = find(b);\n    if (ra !== rb) { parent[ra] = rb; count--; }\n  }\n  return count;\n}',
   'static int networks(int n, int[][] edges) {\n    int[] p = new int[n];\n    for (int i = 0; i < n; i++) p[i] = i;\n    int count = n;\n    for (int[] e : edges) {\n        int ra = root(p, e[0]), rb = root(p, e[1]);\n        if (ra != rb) { p[ra] = rb; count--; }\n    }\n    return count;\n}\nstatic int root(int[] p, int x) {\n    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }\n    return x;\n}'),
 Q('uf2', 'The extra cable that makes a loop', 'Medium',
   'A tree-shaped power network of n houses (1..n) got one extra cable, creating a loop. Find the cable to remove: the LAST cable in the list that closes a loop.',
   'Return the edge [a, b] that, when removed, leaves a tree (the last such edge in the input).',
   ['int[][]'], 'int[]',
   [[[[[1, 2], [1, 3], [2, 3]]], [2, 3]], [[[[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]], [1, 4]], [[[[1, 2], [2, 3], [3, 1]]], [3, 1]], [[[[2, 1], [3, 1], [4, 2], [1, 4]]], [1, 4]]],
   ['Add cables one by one with union-find.', 'A cable whose two ends are ALREADY in the same group creates the loop.', 'for a, b in edges: if find(a) == find(b): return [a, b]; else union.'],
   'In a tree there is exactly one path between any two houses. If both ends of a new cable are already connected, the cable adds a second path: a loop. Processing in order returns the last edge of the cycle.',
   'O(n · α(n)) time, O(n) space.',
   'def extra_cable(edges):\n    parent = list(range(len(edges) + 1))\n    def find(x):\n        while parent[x] != x:\n            parent[x] = parent[parent[x]]\n            x = parent[x]\n        return x\n    for a, b in edges:\n        ra, rb = find(a), find(b)\n        if ra == rb:\n            return [a, b]\n        parent[ra] = rb\n    return []',
   'function extraCable(edges) {\n  const parent = [...Array(edges.length + 1).keys()];\n  const find = x => { while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; };\n  for (const [a, b] of edges) {\n    const ra = find(a), rb = find(b);\n    if (ra === rb) return [a, b];\n    parent[ra] = rb;\n  }\n  return [];\n}',
   'static int[] extraCable(int[][] edges) {\n    int[] p = new int[edges.length + 1];\n    for (int i = 0; i < p.length; i++) p[i] = i;\n    for (int[] e : edges) {\n        int ra = top(p, e[0]), rb = top(p, e[1]);\n        if (ra == rb) return e;\n        p[ra] = rb;\n    }\n    return new int[0];\n}\nstatic int top(int[] p, int x) {\n    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }\n    return x;\n}'),
 Q('uf3', 'Do the witness statements agree?', 'Medium',
   'Detectives record statements about suspects a–z like "a==b" (same person, different alias) and "b!=c". Do the statements contradict each other?',
   'Return true if all equations ("x==y" / "x!=y", single lower-case letters) can be true together.',
   ['String[]'], 'boolean',
   [[[['a==b', 'b!=a']], False], [[['b==a', 'a==b']], True], [[['a==b', 'b==c', 'a==c']], True], [[['a==b', 'b!=c', 'c==a']], False], [[['c==c', 'b==d', 'x!=z']], True]],
   ['First apply every "==" as a union (they are groups of aliases).', 'Then check every "!=": the two letters must be in DIFFERENT groups.', 'pass 1: union for ==; pass 2: if find(x) == find(y) for a != → False.'],
   'Equalities are transitive, which is exactly what union-find groups capture. Doing all unions first means the inequality checks see the final groups.',
   'O(n · α(26)) time, O(26) space.',
   'def statements_ok(eqs):\n    parent = list(range(26))\n    def find(x):\n        while parent[x] != x:\n            parent[x] = parent[parent[x]]\n            x = parent[x]\n        return x\n    for e in eqs:\n        if e[1] == "=":\n            parent[find(ord(e[0]) - 97)] = find(ord(e[3]) - 97)\n    for e in eqs:\n        if e[1] == "!" and find(ord(e[0]) - 97) == find(ord(e[3]) - 97):\n            return False\n    return True',
   'function statementsOk(eqs) {\n  const parent = [...Array(26).keys()];\n  const find = x => { while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; };\n  const id = c => c.charCodeAt(0) - 97;\n  for (const e of eqs) if (e[1] === "=") parent[find(id(e[0]))] = find(id(e[3]));\n  for (const e of eqs) if (e[1] === "!" && find(id(e[0])) === find(id(e[3]))) return false;\n  return true;\n}',
   'static boolean statementsOk(String[] eqs) {\n    int[] p = new int[26];\n    for (int i = 0; i < 26; i++) p[i] = i;\n    for (String e : eqs) if (e.charAt(1) == \'=\') p[lead(p, e.charAt(0) - \'a\')] = lead(p, e.charAt(3) - \'a\');\n    for (String e : eqs) if (e.charAt(1) == \'!\' && lead(p, e.charAt(0) - \'a\') == lead(p, e.charAt(3) - \'a\')) return false;\n    return true;\n}\nstatic int lead(int[] p, int x) {\n    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }\n    return x;\n}'),
 Q('uf4', 'Cheapest roads to connect all villages', 'Medium',
   'The government wants to connect n villages (1..n) with roads. Each possible road [a, b, cost] is known. Build the cheapest set of roads so every village is reachable.',
   'Return the minimum total cost to connect all villages, or −1 if impossible (minimum spanning tree).',
   ['int', 'int[][]'], 'int',
   [[[3, [[1, 2, 5], [1, 3, 6], [2, 3, 1]]], 6], [[4, [[1, 2, 3], [3, 4, 4]]], -1], [[1, []], 0], [[4, [[1, 2, 1], [2, 3, 2], [3, 4, 3], [1, 4, 10], [1, 3, 2]]], 6]],
   ['Kruskal: consider roads from cheapest to costliest.', 'Take a road only if it connects two villages that are not yet connected (union returns True).', 'sort by cost; for each road: if union: total += cost, used += 1. Connected if used == n − 1.'],
   'The cheapest road between two separate groups is always safe to take (cut property). Union-find tells us in near O(1) whether a road would only make a loop. A spanning tree of n villages has exactly n − 1 roads.',
   'O(E log E) time, O(n) space.',
   'def connect_villages(n, roads):\n    parent = list(range(n + 1))\n    def find(x):\n        while parent[x] != x:\n            parent[x] = parent[parent[x]]\n            x = parent[x]\n        return x\n    total = used = 0\n    for a, b, cost in sorted(roads, key=lambda r: r[2]):\n        ra, rb = find(a), find(b)\n        if ra != rb:\n            parent[ra] = rb\n            total += cost\n            used += 1\n    return total if used == n - 1 else -1',
   'function connectVillages(n, roads) {\n  const parent = [...Array(n + 1).keys()];\n  const find = x => { while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; };\n  let total = 0, used = 0;\n  for (const [a, b, cost] of [...roads].sort((x, y) => x[2] - y[2])) {\n    const ra = find(a), rb = find(b);\n    if (ra !== rb) { parent[ra] = rb; total += cost; used++; }\n  }\n  return used === n - 1 ? total : -1;\n}',
   'static int connectVillages(int n, int[][] roads) {\n    int[] p = new int[n + 1];\n    for (int i = 0; i <= n; i++) p[i] = i;\n    Arrays.sort(roads, (x, y) -> x[2] - y[2]);\n    int total = 0, used = 0;\n    for (int[] r : roads) {\n        int ra = chief(p, r[0]), rb = chief(p, r[1]);\n        if (ra != rb) { p[ra] = rb; total += r[2]; used++; }\n    }\n    return used == n - 1 ? total : -1;\n}\nstatic int chief(int[] p, int x) {\n    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }\n    return x;\n}'),
 ]),
# ------------------------------------------------------------------ 24
PAT('dj', 'Weighted shortest path (Dijkstra)', '🛣️', 'Graphs',
 'When edges have different costs (time, money, effort), BFS is not enough. Dijkstra keeps a min-heap of (cost so far, node) and always expands the cheapest unfinished node. The first time a node is popped, its cost is final. Costs must not be negative.',
 'Google Maps choosing a route by travel time: it keeps extending the fastest route found so far until it reaches you.',
 ['"cheapest / fastest / minimum cost path" with weights', '"network delay", "time for a signal to reach all"', '"minimum effort", path cost = max of steps', '"at most k stops" (then use Bellman-Ford rounds)'],
 [('Weighted edge', 'A connection with a cost, e.g. [u, v, w].'),
  ('dist[x]', 'Best known cost from the source to x.'),
  ('Relax', 'If dist[u] + w < dist[v], update dist[v] and push it.'),
  ('Stale entry', 'An old (cost, node) left in the heap after a better one was found; skip it when popped.'),
  ('Bellman-Ford', 'Relax all edges k times; handles "at most k edges" and negative weights.')],
 ['dist = ∞ for all, dist[src] = 0; heap = [(0, src)].', 'Pop (d, u). If d > dist[u], skip (stale).', 'For each edge u → v with cost w: if d + w < dist[v]: dist[v] = d + w; push (dist[v], v).', 'When the heap is empty, dist holds the answers.'],
 'O((V + E) log V) time, O(V + E) space.',
 [('Infinity', 'INF = float("inf")', 'const INF = Infinity;', 'int INF = Integer.MAX_VALUE;'),
  ('Heap of (cost, node)', 'heappush(h, (d, v))', 'h.push([d, v]);   // Heap by [0]', 'pq.add(new int[]{d, v});'),
  ('Adjacency with weights', 'adj[u].append((v, w))', 'adj[u].push([v, w]);', 'adj.get(u).add(new int[]{v, w});'),
  ('Skip stale', 'if d > dist[u]: continue', 'if (d > dist[u]) continue;', 'if (d > dist[u]) continue;')],
 ('''import heapq
def dijkstra(n, edges, src):           # edges: [u, v, w]
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
    dist = [float("inf")] * n
    dist[src] = 0
    h = [(0, src)]
    while h:
        d, u = heapq.heappop(h)
        if d > dist[u]:
            continue                   # stale entry
        for v, w in adj[u]:
            if d + w < dist[v]:        # relax
                dist[v] = d + w
                heapq.heappush(h, (dist[v], v))
    return dist''',
  H + '''function dijkstra(n, edges, src) {      // edges: [u, v, w]
  const adj = Array.from({ length: n }, () => []);
  for (const [u, v, w] of edges) adj[u].push([v, w]);
  const dist = new Array(n).fill(Infinity);
  dist[src] = 0;
  const h = new Heap((a, b) => a[0] < b[0]);
  h.push([0, src]);
  while (h.size) {
    const [d, u] = h.pop();
    if (d > dist[u]) continue;                 // stale
    for (const [v, w] of adj[u])
      if (d + w < dist[v]) { dist[v] = d + w; h.push([dist[v], v]); }
  }
  return dist;
}''',
  '''static int[] dijkstra(int n, int[][] edges, int src) {   // edges: [u, v, w]
    List<List<int[]>> adj = new ArrayList<>();
    for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
    for (int[] e : edges) adj.get(e[0]).add(new int[]{e[1], e[2]});
    int[] dist = new int[n];
    Arrays.fill(dist, Integer.MAX_VALUE);
    dist[src] = 0;
    PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);
    pq.add(new int[]{0, src});
    while (!pq.isEmpty()) {
        int[] t = pq.poll();
        int d = t[0], u = t[1];
        if (d > dist[u]) continue;                           // stale
        for (int[] vw : adj.get(u))
            if (d + vw[1] < dist[vw[0]]) { dist[vw[0]] = d + vw[1]; pq.add(new int[]{dist[vw[0]], vw[0]}); }
    }
    return dist;
}'''),
 ['Using a plain queue (BFS) with weighted edges.', 'Not skipping stale heap entries (still correct, but slower).', 'Negative edge weights break Dijkstra.'],
 [
 Q('dj1', 'Time for a message to reach every server', 'Medium',
   'n servers (1..n). times[i] = [u, v, t] means a message from u reaches v in t ms (one direction). A message starts at server k.',
   'Return the time until all servers have it, or −1 if some never get it.',
   ['int[][]', 'int', 'int'], 'int',
   [[[[[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2], 2], [[[[1, 2, 1]], 2, 1], 1], [[[[1, 2, 1]], 2, 2], -1], [[[[1, 2, 4], [1, 3, 1], [3, 2, 1]], 3, 1], 2]],
   ['Each server receives the message at its shortest-path time from k.', 'Run Dijkstra from k; the answer is the LARGEST of those times.', 'If any server stays at ∞, return −1.'],
   'Every server gets the message as soon as the fastest route reaches it, so we need shortest times from k to everyone (Dijkstra). The whole network is done when the slowest of those arrives.',
   'O(E log V) time, O(V + E) space.',
   'import heapq\ndef broadcast_time(times, n, k):\n    adj = [[] for _ in range(n + 1)]\n    for u, v, t in times:\n        adj[u].append((v, t))\n    dist = [float("inf")] * (n + 1)\n    dist[k] = 0\n    h = [(0, k)]\n    while h:\n        d, u = heapq.heappop(h)\n        if d > dist[u]:\n            continue\n        for v, t in adj[u]:\n            if d + t < dist[v]:\n                dist[v] = d + t\n                heapq.heappush(h, (dist[v], v))\n    best = max(dist[1:])\n    return -1 if best == float("inf") else best',
   H + 'function broadcastTime(times, n, k) {\n  const adj = Array.from({ length: n + 1 }, () => []);\n  for (const [u, v, t] of times) adj[u].push([v, t]);\n  const dist = new Array(n + 1).fill(Infinity);\n  dist[k] = 0;\n  const h = new Heap((a, b) => a[0] < b[0]);\n  h.push([0, k]);\n  while (h.size) {\n    const [d, u] = h.pop();\n    if (d > dist[u]) continue;\n    for (const [v, t] of adj[u]) if (d + t < dist[v]) { dist[v] = d + t; h.push([dist[v], v]); }\n  }\n  const best = Math.max(...dist.slice(1));\n  return best === Infinity ? -1 : best;\n}',
   'static int broadcastTime(int[][] times, int n, int k) {\n    List<List<int[]>> adj = new ArrayList<>();\n    for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());\n    for (int[] t : times) adj.get(t[0]).add(new int[]{t[1], t[2]});\n    int[] dist = new int[n + 1];\n    Arrays.fill(dist, Integer.MAX_VALUE);\n    dist[k] = 0;\n    PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);\n    pq.add(new int[]{0, k});\n    while (!pq.isEmpty()) {\n        int[] e = pq.poll();\n        if (e[0] > dist[e[1]]) continue;\n        for (int[] vt : adj.get(e[1]))\n            if (e[0] + vt[1] < dist[vt[0]]) { dist[vt[0]] = e[0] + vt[1]; pq.add(new int[]{dist[vt[0]], vt[0]}); }\n    }\n    int best = 0;\n    for (int i = 1; i <= n; i++) best = Math.max(best, dist[i]);\n    return best == Integer.MAX_VALUE ? -1 : best;\n}'),
 Q('dj2', 'Cheapest auto ride across the city', 'Medium',
   'City junctions are 0..n−1 and roads are two-way with a fare [u, v, fare]. Find the cheapest total fare from src to dst.',
   'Return the minimum total cost from src to dst in the undirected weighted graph, or −1.',
   ['int', 'int[][]', 'int', 'int'], 'int',
   [[[4, [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1], [2, 3, 5]], 0, 3], 4], [[3, [[0, 1, 5]], 0, 2], -1], [[2, [[0, 1, 7]], 1, 0], 7], [[1, [], 0, 0], 0]],
   ['Two-way road = add the edge in both directions.', 'Dijkstra from src; you can stop as soon as dst is popped.', 'pop (d, u); if u == dst: return d; relax neighbours.'],
   'Because Dijkstra pops nodes in increasing cost order, the first time dst comes out of the heap its cost is the cheapest possible, so we can return immediately.',
   'O(E log V) time, O(V + E) space.',
   'import heapq\ndef cheapest_ride(n, roads, src, dst):\n    adj = [[] for _ in range(n)]\n    for u, v, w in roads:\n        adj[u].append((v, w))\n        adj[v].append((u, w))\n    dist = [float("inf")] * n\n    dist[src] = 0\n    h = [(0, src)]\n    while h:\n        d, u = heapq.heappop(h)\n        if u == dst:\n            return d\n        if d > dist[u]:\n            continue\n        for v, w in adj[u]:\n            if d + w < dist[v]:\n                dist[v] = d + w\n                heapq.heappush(h, (dist[v], v))\n    return -1',
   H + 'function cheapestRide(n, roads, src, dst) {\n  const adj = Array.from({ length: n }, () => []);\n  for (const [u, v, w] of roads) { adj[u].push([v, w]); adj[v].push([u, w]); }\n  const dist = new Array(n).fill(Infinity);\n  dist[src] = 0;\n  const h = new Heap((a, b) => a[0] < b[0]);\n  h.push([0, src]);\n  while (h.size) {\n    const [d, u] = h.pop();\n    if (u === dst) return d;\n    if (d > dist[u]) continue;\n    for (const [v, w] of adj[u]) if (d + w < dist[v]) { dist[v] = d + w; h.push([dist[v], v]); }\n  }\n  return -1;\n}',
   'static int cheapestRide(int n, int[][] roads, int src, int dst) {\n    List<List<int[]>> adj = new ArrayList<>();\n    for (int i = 0; i < n; i++) adj.add(new ArrayList<>());\n    for (int[] r : roads) { adj.get(r[0]).add(new int[]{r[1], r[2]}); adj.get(r[1]).add(new int[]{r[0], r[2]}); }\n    int[] dist = new int[n];\n    Arrays.fill(dist, Integer.MAX_VALUE);\n    dist[src] = 0;\n    PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);\n    pq.add(new int[]{0, src});\n    while (!pq.isEmpty()) {\n        int[] e = pq.poll();\n        if (e[1] == dst) return e[0];\n        if (e[0] > dist[e[1]]) continue;\n        for (int[] vw : adj.get(e[1]))\n            if (e[0] + vw[1] < dist[vw[0]]) { dist[vw[0]] = e[0] + vw[1]; pq.add(new int[]{dist[vw[0]], vw[0]}); }\n    }\n    return -1;\n}'),
 Q('dj3', 'The least steep hiking route', 'Medium',
   'A hiking map is a grid of heights. You walk from the top-left to the bottom-right (4 directions). A route\'s effort is its single biggest height jump between neighbouring cells. Find the easiest route.',
   'Return the minimum possible effort (max absolute height difference along the path).',
   ['int[][]'], 'int',
   [[[[[1, 2, 2], [3, 8, 2], [5, 3, 5]]], 2], [[[[1, 2, 3], [3, 8, 4], [5, 3, 5]]], 1], [[[[1, 2, 1, 1, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 1, 1, 2, 1]]], 0], [[[[5]]], 0]],
   ['Dijkstra still works when a path\'s cost is the MAX of its steps instead of the sum.', 'Relax with new = max(d, |h[nr][nc] − h[r][c]|).', 'pop the cell with the smallest effort; the first time you pop the target, return its effort.'],
   'Dijkstra only needs path cost to never go down as the path gets longer. max() satisfies that, so popping cells in order of effort finds the easiest route to the corner.',
   'O(R·C log(R·C)) time, O(R·C) space.',
   'import heapq\ndef easiest_hike(h):\n    R, C = len(h), len(h[0])\n    best = [[float("inf")] * C for _ in range(R)]\n    best[0][0] = 0\n    pq = [(0, 0, 0)]\n    while pq:\n        d, r, c = heapq.heappop(pq)\n        if (r, c) == (R - 1, C - 1):\n            return d\n        if d > best[r][c]:\n            continue\n        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):\n            if 0 <= nr < R and 0 <= nc < C:\n                nd = max(d, abs(h[nr][nc] - h[r][c]))\n                if nd < best[nr][nc]:\n                    best[nr][nc] = nd\n                    heapq.heappush(pq, (nd, nr, nc))',
   H + 'function easiestHike(h) {\n  const R = h.length, C = h[0].length;\n  const best = Array.from({ length: R }, () => new Array(C).fill(Infinity));\n  best[0][0] = 0;\n  const pq = new Heap((a, b) => a[0] < b[0]);\n  pq.push([0, 0, 0]);\n  while (pq.size) {\n    const [d, r, c] = pq.pop();\n    if (r === R - 1 && c === C - 1) return d;\n    if (d > best[r][c]) continue;\n    for (const [nr, nc] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) {\n      if (nr < 0 || nr >= R || nc < 0 || nc >= C) continue;\n      const nd = Math.max(d, Math.abs(h[nr][nc] - h[r][c]));\n      if (nd < best[nr][nc]) { best[nr][nc] = nd; pq.push([nd, nr, nc]); }\n    }\n  }\n}',
   'static int easiestHike(int[][] h) {\n    int R = h.length, C = h[0].length;\n    int[][] best = new int[R][C];\n    for (int[] row : best) Arrays.fill(row, Integer.MAX_VALUE);\n    best[0][0] = 0;\n    PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);\n    pq.add(new int[]{0, 0, 0});\n    int[][] D = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};\n    while (!pq.isEmpty()) {\n        int[] t = pq.poll();\n        int d = t[0], r = t[1], c = t[2];\n        if (r == R - 1 && c == C - 1) return d;\n        if (d > best[r][c]) continue;\n        for (int[] dd : D) {\n            int nr = r + dd[0], nc = c + dd[1];\n            if (nr < 0 || nr >= R || nc < 0 || nc >= C) continue;\n            int nd = Math.max(d, Math.abs(h[nr][nc] - h[r][c]));\n            if (nd < best[nr][nc]) { best[nr][nc] = nd; pq.add(new int[]{nd, nr, nc}); }\n        }\n    }\n    return -1;\n}'),
 Q('dj4', 'Cheapest flight with at most k stops', 'Medium',
   'A travel site has one-way flights [from, to, price] between n cities. You want the cheapest trip from src to dst, but with at most k stops in between.',
   'Return the cheapest price using at most k stops (k + 1 flights), or −1.',
   ['int', 'int[][]', 'int', 'int', 'int'], 'int',
   [[[4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1], 700], [[3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1], 200], [[3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0], 500], [[3, [[0, 1, 100]], 0, 2, 5], -1]],
   ['With a limit on the NUMBER of edges, plain Dijkstra can pick a cheap path with too many stops.', 'Bellman-Ford rounds: after round i, prices[x] is the cheapest cost using at most i flights.', 'repeat k + 1 times: tmp = copy(prices); for each flight u→v: if prices[u] + p < tmp[v]: tmp[v] = …; prices = tmp.'],
   'Each round allows one more flight. Copying the array before a round makes sure a single round never chains two flights together, so after k + 1 rounds we have the best price with at most k stops.',
   'O(k × E) time, O(n) space.',
   'def cheapest_flight(n, flights, src, dst, k):\n    INF = float("inf")\n    prices = [INF] * n\n    prices[src] = 0\n    for _ in range(k + 1):\n        tmp = prices[:]\n        for u, v, p in flights:\n            if prices[u] != INF and prices[u] + p < tmp[v]:\n                tmp[v] = prices[u] + p\n        prices = tmp\n    return -1 if prices[dst] == INF else prices[dst]',
   'function cheapestFlight(n, flights, src, dst, k) {\n  let prices = new Array(n).fill(Infinity);\n  prices[src] = 0;\n  for (let i = 0; i <= k; i++) {\n    const tmp = [...prices];\n    for (const [u, v, p] of flights) if (prices[u] + p < tmp[v]) tmp[v] = prices[u] + p;\n    prices = tmp;\n  }\n  return prices[dst] === Infinity ? -1 : prices[dst];\n}',
   'static int cheapestFlight(int n, int[][] flights, int src, int dst, int k) {\n    int INF = Integer.MAX_VALUE;\n    int[] prices = new int[n];\n    Arrays.fill(prices, INF);\n    prices[src] = 0;\n    for (int i = 0; i <= k; i++) {\n        int[] tmp = prices.clone();\n        for (int[] f : flights)\n            if (prices[f[0]] != INF && prices[f[0]] + f[2] < tmp[f[1]]) tmp[f[1]] = prices[f[0]] + f[2];\n        prices = tmp;\n    }\n    return prices[dst] == INF ? -1 : prices[dst];\n}'),
 ]),
# ------------------------------------------------------------------ 25
PAT('bt', 'Backtracking', '🌿', 'Recursion & DP',
 'Build a solution one choice at a time. After each choice, recurse to make the next one; when you come back, UNDO the choice and try the next option. It explores every possibility (all subsets, orders, combinations) and can skip branches that can no longer work.',
 'Trying outfits: pick a shirt, then try every pair of trousers with it, then take the shirt off and try the next shirt.',
 ['"all subsets / combinations / permutations"', '"generate every…", "list all ways"', '"find a word in a grid", "N-Queens", "Sudoku"', 'Small input (n ≤ 15 or so) because the answer itself is exponential'],
 [('Choice', 'One decision at the current step (include this item or not, which letter next…).'),
  ('Path', 'The partial solution built so far.'),
  ('Undo (backtrack)', 'Remove the last choice after the recursive call returns.'),
  ('Prune', 'Stop exploring a branch early when it cannot lead to a valid answer.'),
  ('Copy on save', 'When saving a path to the answers, save a COPY, because the path keeps changing.')],
 ['def go(start / state): if the path is complete → save a copy.', 'For each option: if it is allowed → choose it (append / mark).', 'Recurse: go(next state).', 'Un-choose it (pop / unmark).'],
 'Exponential, e.g. O(2ⁿ · n) for subsets, O(n! · n) for permutations.',
 [('Save a copy', 'out.append(path[:])', 'out.push([...path]);', 'out.add(new ArrayList<>(path));'),
  ('Choose / undo', 'path.append(x) … path.pop()', 'path.push(x); … path.pop();', 'path.add(x); … path.remove(path.size() - 1);'),
  ('Used flags', 'used = [False] * n', 'const used = new Array(n).fill(false);', 'boolean[] used = new boolean[n];'),
  ('Inner function', 'def go(i): …', 'const go = i => { … };', 'separate static method with the lists as parameters')],
 ('''def all_subsets(a):
    out, path = [], []
    def go(i):
        if i == len(a):
            out.append(path[:])      # save a COPY
            return
        path.append(a[i])            # choose: take a[i]
        go(i + 1)
        path.pop()                   # undo
        go(i + 1)                    # choose: skip a[i]
    go(0)
    return out''',
  '''function allSubsets(a) {
  const out = [], path = [];
  const go = i => {
    if (i === a.length) { out.push([...path]); return; }   // save a COPY
    path.push(a[i]); go(i + 1); path.pop();                 // take, then undo
    go(i + 1);                                              // skip
  };
  go(0);
  return out;
}''',
  '''static List<List<Integer>> allSubsets(int[] a) {
    List<List<Integer>> out = new ArrayList<>();
    go(a, 0, new ArrayList<>(), out);
    return out;
}
static void go(int[] a, int i, List<Integer> path, List<List<Integer>> out) {
    if (i == a.length) { out.add(new ArrayList<>(path)); return; }   // save a COPY
    path.add(a[i]); go(a, i + 1, path, out); path.remove(path.size() - 1);   // take, undo
    go(a, i + 1, path, out);                                          // skip
}'''),
 ['Saving path itself instead of a copy: every saved answer ends up the same (empty) list.', 'Forgetting to undo the choice.'],
 [
 Q('bt1', 'Every pizza topping combo', 'Medium',
   'A pizza place lists its toppings by ID. The menu designer wants every possible combination (including a plain pizza with none).',
   'Return all subsets of the distinct numbers (any order).',
   ['int[]'], 'List<List<Integer>>',
   [[[[1, 2, 3]], [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]], [[[0]], [[], [0]]], [[[5, 9]], [[], [5], [9], [5, 9]]]],
   ['Each topping has two choices: on the pizza or not.', 'Recurse over the index: take it, recurse, undo, skip it, recurse.', 'At index == n save a copy of the path.'],
   'Two choices per item gives 2ⁿ subsets, and the recursion tree has exactly one leaf per subset. Undoing the choice lets one path list be reused for every branch.',
   'O(2ⁿ · n) time, O(n) extra space besides the output.',
   'def topping_combos(a):\n    out, path = [], []\n    def go(i):\n        if i == len(a):\n            out.append(path[:])\n            return\n        path.append(a[i])\n        go(i + 1)\n        path.pop()\n        go(i + 1)\n    go(0)\n    return out',
   'function toppingCombos(a) {\n  const out = [], path = [];\n  const go = i => {\n    if (i === a.length) { out.push([...path]); return; }\n    path.push(a[i]); go(i + 1); path.pop();\n    go(i + 1);\n  };\n  go(0);\n  return out;\n}',
   'static List<List<Integer>> toppingCombos(int[] a) {\n    List<List<Integer>> out = new ArrayList<>();\n    pick(a, 0, new ArrayList<>(), out);\n    return out;\n}\nstatic void pick(int[] a, int i, List<Integer> path, List<List<Integer>> out) {\n    if (i == a.length) { out.add(new ArrayList<>(path)); return; }\n    path.add(a[i]);\n    pick(a, i + 1, path, out);\n    path.remove(path.size() - 1);\n    pick(a, i + 1, path, out);\n}', uo=2),
 Q('bt2', 'All seating orders on stage', 'Medium',
   'Three (or more) speakers with distinct badge numbers must sit in a row. The event app should list every possible seating order.',
   'Return all permutations of the distinct numbers (any order of the list; order inside each permutation matters).',
   ['int[]'], 'List<List<Integer>>',
   [[[[1, 2, 3]], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]], [[[0, 1]], [[0, 1], [1, 0]]], [[[7]], [[7]]]],
   ['At each seat, try every speaker who is not seated yet.', 'Keep a used[] flag per speaker; set it before recursing, clear it after.', 'if len(path) == n: save copy; for i: if not used[i]: use, append, recurse, pop, unuse.'],
   'The first seat has n options, the next n − 1, and so on, giving n! orders. The used flags make sure each speaker appears once per order, and undoing them reopens the seat for the next option.',
   'O(n! · n) time, O(n) extra space.',
   'def seat_orders(a):\n    out, path, used = [], [], [False] * len(a)\n    def go():\n        if len(path) == len(a):\n            out.append(path[:])\n            return\n        for i, x in enumerate(a):\n            if not used[i]:\n                used[i] = True\n                path.append(x)\n                go()\n                path.pop()\n                used[i] = False\n    go()\n    return out',
   'function seatOrders(a) {\n  const out = [], path = [], used = new Array(a.length).fill(false);\n  const go = () => {\n    if (path.length === a.length) { out.push([...path]); return; }\n    for (let i = 0; i < a.length; i++) {\n      if (used[i]) continue;\n      used[i] = true; path.push(a[i]);\n      go();\n      path.pop(); used[i] = false;\n    }\n  };\n  go();\n  return out;\n}',
   'static List<List<Integer>> seatOrders(int[] a) {\n    List<List<Integer>> out = new ArrayList<>();\n    perm(a, new boolean[a.length], new ArrayList<>(), out);\n    return out;\n}\nstatic void perm(int[] a, boolean[] used, List<Integer> path, List<List<Integer>> out) {\n    if (path.size() == a.length) { out.add(new ArrayList<>(path)); return; }\n    for (int i = 0; i < a.length; i++) {\n        if (used[i]) continue;\n        used[i] = true; path.add(a[i]);\n        perm(a, used, path, out);\n        path.remove(path.size() - 1); used[i] = false;\n    }\n}', uo=1),
 Q('bt3', 'Ways to pay with these coins', 'Medium',
   'A vending machine accepts coins of the listed values (unlimited supply). For the refund screen, list every distinct combination of coins that adds up to the amount (order does not matter).',
   'Return all unique combinations of candidates (reuse allowed) that sum to target. Any order.',
   ['int[]', 'int'], 'List<List<Integer>>',
   [[[[2, 3, 6, 7], 7], [[2, 2, 3], [7]]], [[[2, 3, 5], 8], [[2, 2, 2, 2], [2, 3, 3], [3, 5]]], [[[2], 1], []], [[[1], 2], [[1, 1]]]],
   ['To avoid [2,3] and [3,2] both, only pick coins at index ≥ the last one picked.', 'Reuse is allowed, so after picking coin i recurse with start = i (not i + 1).', 'go(start, remaining): if remaining == 0 save; for i from start: if c[i] <= remaining: pick, go(i, remaining − c[i]), undo.'],
   'Choosing in non-decreasing index order means each multiset of coins is generated once. Pruning on remaining < coin stops dead branches early.',
   'Exponential in target / smallest coin.',
   'def pay_ways(coins, target):\n    out, path = [], []\n    def go(start, rem):\n        if rem == 0:\n            out.append(path[:])\n            return\n        for i in range(start, len(coins)):\n            if coins[i] <= rem:\n                path.append(coins[i])\n                go(i, rem - coins[i])\n                path.pop()\n    go(0, target)\n    return out',
   'function payWays(coins, target) {\n  const out = [], path = [];\n  const go = (start, rem) => {\n    if (rem === 0) { out.push([...path]); return; }\n    for (let i = start; i < coins.length; i++) {\n      if (coins[i] > rem) continue;\n      path.push(coins[i]);\n      go(i, rem - coins[i]);\n      path.pop();\n    }\n  };\n  go(0, target);\n  return out;\n}',
   'static List<List<Integer>> payWays(int[] coins, int target) {\n    List<List<Integer>> out = new ArrayList<>();\n    combo(coins, 0, target, new ArrayList<>(), out);\n    return out;\n}\nstatic void combo(int[] c, int start, int rem, List<Integer> path, List<List<Integer>> out) {\n    if (rem == 0) { out.add(new ArrayList<>(path)); return; }\n    for (int i = start; i < c.length; i++) {\n        if (c[i] > rem) continue;\n        path.add(c[i]);\n        combo(c, i, rem - c[i], path, out);\n        path.remove(path.size() - 1);\n    }\n}', uo=2),
 Q('bt4', 'Find the word in the letter puzzle', 'Medium',
   'A newspaper letter grid hides words. A word can be traced through neighbouring cells (up, down, left, right), using each cell at most once.',
   'Each row is a string. Return true if word can be traced in the grid.',
   ['String[]', 'String'], 'boolean',
   [[[['ABCE', 'SFCS', 'ADEE'], 'ABCCED'], True], [[['ABCE', 'SFCS', 'ADEE'], 'SEE'], True], [[['ABCE', 'SFCS', 'ADEE'], 'ABCB'], False], [[['A'], 'A'], True]],
   ['Try every cell as the start; from there, DFS letter by letter.', 'Mark a cell as used while it is on the current path, and unmark it when you back out.', 'go(r, c, i): if i == len(word): True; check bounds, letter, used; mark; try 4 neighbours with i + 1; unmark.'],
   'This is DFS with undo: the "used" mark must be removed after exploring, because the same cell can belong to a different path that starts elsewhere. That undo step is what makes it backtracking.',
   'O(R·C·4^L) time worst case, O(L) recursion depth.',
   'def find_word(board, word):\n    R, C = len(board), len(board[0])\n    used = set()\n    def go(r, c, i):\n        if i == len(word):\n            return True\n        if not (0 <= r < R and 0 <= c < C) or (r, c) in used or board[r][c] != word[i]:\n            return False\n        used.add((r, c))\n        ok = go(r + 1, c, i + 1) or go(r - 1, c, i + 1) or go(r, c + 1, i + 1) or go(r, c - 1, i + 1)\n        used.remove((r, c))\n        return ok\n    return any(go(r, c, 0) for r in range(R) for c in range(C))',
   'function findWord(board, word) {\n  const R = board.length, C = board[0].length;\n  const used = Array.from({ length: R }, () => new Array(C).fill(false));\n  const go = (r, c, i) => {\n    if (i === word.length) return true;\n    if (r < 0 || r >= R || c < 0 || c >= C || used[r][c] || board[r][c] !== word[i]) return false;\n    used[r][c] = true;\n    const ok = go(r + 1, c, i + 1) || go(r - 1, c, i + 1) || go(r, c + 1, i + 1) || go(r, c - 1, i + 1);\n    used[r][c] = false;\n    return ok;\n  };\n  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if (go(r, c, 0)) return true;\n  return false;\n}',
   'static boolean findWord(String[] board, String word) {\n    boolean[][] used = new boolean[board.length][board[0].length()];\n    for (int r = 0; r < board.length; r++)\n        for (int c = 0; c < board[0].length(); c++)\n            if (trace(board, word, used, r, c, 0)) return true;\n    return false;\n}\nstatic boolean trace(String[] b, String w, boolean[][] used, int r, int c, int i) {\n    if (i == w.length()) return true;\n    if (r < 0 || r >= b.length || c < 0 || c >= b[0].length() || used[r][c] || b[r].charAt(c) != w.charAt(i)) return false;\n    used[r][c] = true;\n    boolean ok = trace(b, w, used, r + 1, c, i + 1) || trace(b, w, used, r - 1, c, i + 1) || trace(b, w, used, r, c + 1, i + 1) || trace(b, w, used, r, c - 1, i + 1);\n    used[r][c] = false;\n    return ok;\n}'),
 ]),
# ------------------------------------------------------------------ 26
PAT('gr', 'Greedy', '🤑', 'Recursion & DP',
 'Make the choice that looks best RIGHT NOW and never revisit it. It is fast and simple, but only correct when you can argue that a locally best choice never blocks a better overall answer (often: sort by the right key first).',
 'Giving change with the fewest Indian coins and notes: always hand over the biggest note that fits.',
 ['"maximum profit / minimum number" with a simple rule', '"can you reach the end", "jump"', '"remove the fewest intervals", "activity selection" (sort by end time)', 'A sort + one pass seems to solve it'],
 [('Greedy choice', 'The locally best option at each step.'),
  ('Exchange argument', 'Proof idea: swapping any optimal answer\'s choice for the greedy one never makes it worse.'),
  ('Running min / max', 'Keep the best value seen so far while scanning.'),
  ('Counter-example', 'One input where greedy fails, e.g. coins {1, 3, 4} for 6: greedy gives 4+1+1, best is 3+3. Then use DP.')],
 ['Find the greedy rule (often: sort by end time, take the cheapest, go as far as possible).', 'Scan once, applying the rule.', 'Convince yourself (or the interviewer) why it is safe, or find a counter-example and switch to DP.'],
 'Usually O(n) or O(n log n) with a sort.',
 [('Running minimum', 'lo = min(lo, x)', 'lo = Math.min(lo, x);', 'lo = Math.min(lo, x);'),
  ('Sort by end time', 'iv.sort(key=lambda x: x[1])', 'iv.sort((a, b) => a[1] - b[1]);', 'Arrays.sort(iv, (a, b) -> Integer.compare(a[1], b[1]));'),
  ('Max of two', 'max(a, b)', 'Math.max(a, b)', 'Math.max(a, b)'),
  ('Sum of a list', 'sum(a)', 'a.reduce((s, x) => s + x, 0)', 'Arrays.stream(a).sum()')],
 ('''def greedy(items):
    items.sort(key=best_key)       # usually: sort by the right thing
    answer = 0
    for x in items:
        if can_take(x):            # locally best and still allowed
            take(x)
            answer += 1
    return answer''',
  '''function greedy(items) {
  items.sort((a, b) => key(a) - key(b));   // sort by the right thing
  let answer = 0;
  for (const x of items) if (canTake(x)) { take(x); answer++; }
  return answer;
}''',
  '''static int greedy(int[][] items) {
    Arrays.sort(items, (a, b) -> key(a) - key(b));   // sort by the right thing
    int answer = 0;
    for (int[] x : items) if (canTake(x)) { take(x); answer++; }
    return answer;
}'''),
 ['Using greedy without checking it is correct (coin change with odd coins fails).', 'Sorting by start time when the proof needs end time.'],
 [
 Q('gr1', 'Best day to buy and sell gold', 'Easy',
   'You have gold prices for the coming days. You may buy once and sell once later. What is the most profit possible (0 if prices only fall)?',
   'Return max(price[j] − price[i]) for j > i, or 0.',
   ['int[]'], 'int',
   [[[[7, 1, 5, 3, 6, 4]], 5], [[[7, 6, 4, 3, 1]], 0], [[[2, 4, 1]], 2], [[[3]], 0]],
   ['If you sell today, you should have bought at the cheapest price BEFORE today.', 'Track the lowest price so far while scanning.', 'lo = ∞; for p: lo = min(lo, p); best = max(best, p − lo).'],
   'For each selling day the best buying day is simply the minimum so far. Keeping that minimum in one variable turns an O(n²) pair search into one pass.',
   'O(n) time, O(1) space.',
   'def gold_profit(prices):\n    lo, best = float("inf"), 0\n    for p in prices:\n        lo = min(lo, p)\n        best = max(best, p - lo)\n    return best',
   'function goldProfit(prices) {\n  let lo = Infinity, best = 0;\n  for (const p of prices) {\n    lo = Math.min(lo, p);\n    best = Math.max(best, p - lo);\n  }\n  return best;\n}',
   'static int goldProfit(int[] prices) {\n    int lo = Integer.MAX_VALUE, best = 0;\n    for (int p : prices) {\n        lo = Math.min(lo, p);\n        best = Math.max(best, p - lo);\n    }\n    return best;\n}'),
 Q('gr2', 'Hop across the river stones', 'Medium',
   'Stones are in a line across a river. From stone i you can jump forward up to a[i] stones. Starting on stone 0, can you reach the last stone?',
   'Return true if the last index is reachable.',
   ['int[]'], 'boolean',
   [[[[2, 3, 1, 1, 4]], True], [[[3, 2, 1, 0, 4]], False], [[[0]], True], [[[1, 0, 1]], False], [[[2, 0, 0]], True]],
   ['Track the farthest stone you can reach so far.', 'If you are standing beyond that farthest point, you are stuck.', 'far = 0; for i: if i > far: False; far = max(far, i + a[i]). Return True.'],
   'Every stone up to "far" is reachable, so from each of them we can extend far. If the scan ever reaches a stone beyond far, there is a gap no jump can cross.',
   'O(n) time, O(1) space.',
   'def can_cross(a):\n    far = 0\n    for i, j in enumerate(a):\n        if i > far:\n            return False\n        far = max(far, i + j)\n    return True',
   'function canCross(a) {\n  let far = 0;\n  for (let i = 0; i < a.length; i++) {\n    if (i > far) return false;\n    far = Math.max(far, i + a[i]);\n  }\n  return true;\n}',
   'static boolean canCross(int[] a) {\n    int far = 0;\n    for (int i = 0; i < a.length; i++) {\n        if (i > far) return false;\n        far = Math.max(far, i + a[i]);\n    }\n    return true;\n}'),
 Q('gr3', 'Petrol pumps on a ring road', 'Medium',
   'A ring road has pumps 0..n−1. At pump i you can fill gas[i] litres, and reaching the next pump costs cost[i] litres. Your tank starts empty. Where should you start to complete one full circle?',
   'Return the start index (unique if it exists) or −1.',
   ['int[]', 'int[]'], 'int',
   [[[[1, 2, 3, 4, 5], [3, 4, 5, 1, 2]], 3], [[[2, 3, 4], [3, 4, 3]], -1], [[[5], [4]], 0], [[[3, 1, 1], [1, 2, 2]], 0]],
   ['If total gas < total cost, no start works.', 'Otherwise drive from a candidate start; if the tank goes negative at pump i, no start between the candidate and i can work: try i + 1.', 'tank = 0; for i: tank += gas[i] − cost[i]; if tank < 0: start = i + 1; tank = 0.'],
   'Starting earlier in a failing stretch only gave you more fuel when you arrived at i, and you still failed, so every start inside that stretch fails too. Jumping the candidate to i + 1 is safe, and the total check guarantees the final candidate works.',
   'O(n) time, O(1) space.',
   'def ring_start(gas, cost):\n    if sum(gas) < sum(cost):\n        return -1\n    start = tank = 0\n    for i in range(len(gas)):\n        tank += gas[i] - cost[i]\n        if tank < 0:\n            start, tank = i + 1, 0\n    return start',
   'function ringStart(gas, cost) {\n  let total = 0, tank = 0, start = 0;\n  for (let i = 0; i < gas.length; i++) {\n    total += gas[i] - cost[i];\n    tank += gas[i] - cost[i];\n    if (tank < 0) { start = i + 1; tank = 0; }\n  }\n  return total < 0 ? -1 : start;\n}',
   'static int ringStart(int[] gas, int[] cost) {\n    int total = 0, tank = 0, start = 0;\n    for (int i = 0; i < gas.length; i++) {\n        total += gas[i] - cost[i];\n        tank += gas[i] - cost[i];\n        if (tank < 0) { start = i + 1; tank = 0; }\n    }\n    return total < 0 ? -1 : start;\n}'),
 Q('gr4', 'Cancel the fewest events', 'Medium',
   'A college hall has event requests [start, end). Two events clash if they overlap (end == next start is fine). Cancel as few events as possible so no clashes remain.',
   'Return the minimum number of intervals to remove so the rest do not overlap.',
   ['int[][]'], 'int',
   [[[[[1, 2], [2, 3], [3, 4], [1, 3]]], 1], [[[[1, 2], [1, 2], [1, 2]]], 2], [[[[1, 2], [2, 3]]], 0], [[[[1, 100], [11, 22], [1, 11], [2, 12]]], 2]],
   ['Keep as many events as possible; removed = total − kept.', 'Greedy rule: always keep the event that ENDS earliest, it leaves the most room for the rest.', 'sort by end; end = −∞; for s, e: if s >= end: keep, end = e; else remove += 1.'],
   'Among events that can come next, the one finishing first never blocks more than any other choice (exchange argument). Sorting by start time fails: [1,100] would block everything.',
   'O(n log n) time, O(1) extra space.',
   'def cancel_fewest(iv):\n    end, removed = float("-inf"), 0\n    for s, e in sorted(iv, key=lambda x: x[1]):\n        if s >= end:\n            end = e\n        else:\n            removed += 1\n    return removed',
   'function cancelFewest(iv) {\n  let end = -Infinity, removed = 0;\n  for (const [s, e] of [...iv].sort((a, b) => a[1] - b[1])) {\n    if (s >= end) end = e;\n    else removed++;\n  }\n  return removed;\n}',
   'static int cancelFewest(int[][] iv) {\n    Arrays.sort(iv, (a, b) -> Integer.compare(a[1], b[1]));\n    long end = Long.MIN_VALUE;\n    int removed = 0;\n    for (int[] x : iv) {\n        if (x[0] >= end) end = x[1];\n        else removed++;\n    }\n    return removed;\n}'),
 ]),
# ------------------------------------------------------------------ 27
PAT('dp1', 'Dynamic programming: 1D', '🪜', 'Recursion & DP',
 'When a problem breaks into smaller versions of itself that overlap, store each small answer once and build bigger answers from it. In 1D DP, dp[i] is the answer for the first i items (or for amount i), computed from a few earlier entries.',
 'Climbing stairs: the number of ways to reach step 10 is the ways to reach step 9 plus the ways to reach step 8. Write each number down instead of recounting.',
 ['"number of ways", "minimum / maximum … to reach"', '"cannot pick two adjacent"', '"fewest coins", "best sum of a contiguous part" (Kadane)', 'Brute-force recursion repeats the same sub-calls'],
 [('State', 'What dp[i] means, in words. Write this first!'),
  ('Transition', 'The formula for dp[i] using earlier entries, e.g. dp[i] = dp[i−1] + dp[i−2].'),
  ('Base case', 'The smallest answers you know directly, e.g. dp[0] = 1.'),
  ('Memoisation', 'Top-down: recursion + a cache.'),
  ('Tabulation', 'Bottom-up: fill an array from small to large. Often only the last 1–2 values are needed.')],
 ['Define dp[i] in one sentence.', 'Write the transition from smaller i.', 'Set the base cases.', 'Fill i from small to large; the answer is dp[n] (or the best over all i).'],
 'O(n) states × O(choices) each; O(n) or O(1) space.',
 [('Array of size n + 1', 'dp = [0] * (n + 1)', 'const dp = new Array(n + 1).fill(0);', 'int[] dp = new int[n + 1];'),
  ('Infinity fill', 'dp = [float("inf")] * (n + 1)', 'new Array(n + 1).fill(Infinity)', 'Arrays.fill(dp, Integer.MAX_VALUE);'),
  ('Memo decorator', 'from functools import cache\n@cache\ndef f(i): …', 'const memo = new Map();', 'Map<Integer,Integer> memo = new HashMap<>();'),
  ('Two rolling values', 'a, b = b, a + b', '[a, b] = [b, a + b];', 'int t = a + b; a = b; b = t;')],
 ('''def ways(n):
    dp = [0] * (n + 1)
    dp[0] = 1                          # base case
    for i in range(1, n + 1):
        dp[i] = dp[i - 1] + (dp[i - 2] if i >= 2 else 0)   # transition
    return dp[n]''',
  '''function ways(n) {
  const dp = new Array(n + 1).fill(0);
  dp[0] = 1;                                     // base case
  for (let i = 1; i <= n; i++)
    dp[i] = dp[i - 1] + (i >= 2 ? dp[i - 2] : 0); // transition
  return dp[n];
}''',
  '''static int ways(int n) {
    int[] dp = new int[n + 1];
    dp[0] = 1;                                      // base case
    for (int i = 1; i <= n; i++)
        dp[i] = dp[i - 1] + (i >= 2 ? dp[i - 2] : 0); // transition
    return dp[n];
}'''),
 ['Starting to code before defining dp[i] in words.', 'Wrong base case (dp[0] for "ways" is usually 1, not 0).'],
 [
 Q('dp1a', 'Ways to climb to the hostel roof', 'Easy',
   'The hostel staircase has n steps. You climb 1 or 2 steps at a time. In how many different ways can you reach the top?',
   'Return the number of distinct ways to climb n steps with moves of 1 or 2.',
   ['int'], 'int',
   [[[2], 2], [[3], 3], [[1], 1], [[5], 8], [[10], 89]],
   ['The last move to step n came from n − 1 or from n − 2.', 'ways(n) = ways(n − 1) + ways(n − 2), with ways(0) = ways(1) = 1.', 'Only two previous values are needed: a, b = b, a + b.'],
   'Every route to the top ends with either a 1-step or a 2-step move, and those two groups do not overlap, so their counts add up. Plain recursion recomputes the same steps exponentially often; storing them makes it O(n). (It is the Fibonacci sequence.)',
   'O(n) time, O(1) space.',
   'def climb_ways(n):\n    a, b = 1, 1          # ways(0), ways(1)\n    for _ in range(n - 1):\n        a, b = b, a + b\n    return b',
   'function climbWays(n) {\n  let a = 1, b = 1;\n  for (let i = 1; i < n; i++) [a, b] = [b, a + b];\n  return b;\n}',
   'static int climbWays(int n) {\n    int a = 1, b = 1;\n    for (int i = 1; i < n; i++) { int t = a + b; a = b; b = t; }\n    return b;\n}'),
 Q('dp1b', 'Festival stalls, no two side by side', 'Medium',
   'You can run stalls at a fair along one street, but the rules say you cannot run two adjacent stalls. Each stall has an expected income. Maximise your income.',
   'Return the maximum sum of non-adjacent elements.',
   ['int[]'], 'int',
   [[[[1, 2, 3, 1]], 4], [[[2, 7, 9, 3, 1]], 12], [[[5]], 5], [[[2, 1, 1, 2]], 4], [[[]], 0]],
   ['dp[i] = best income using stalls 0..i.', 'For stall i: skip it (dp[i−1]) or take it (a[i] + dp[i−2]).', 'Keep two variables: prev2, prev1; cur = max(prev1, prev2 + x).'],
   'The choice at stall i only depends on the best answers for the shorter street, so each is computed once. Two rolling variables are enough because the transition looks back only two places.',
   'O(n) time, O(1) space.',
   'def best_stalls(a):\n    prev2 = prev1 = 0\n    for x in a:\n        prev2, prev1 = prev1, max(prev1, prev2 + x)\n    return prev1',
   'function bestStalls(a) {\n  let prev2 = 0, prev1 = 0;\n  for (const x of a) [prev2, prev1] = [prev1, Math.max(prev1, prev2 + x)];\n  return prev1;\n}',
   'static int bestStalls(int[] a) {\n    int prev2 = 0, prev1 = 0;\n    for (int x : a) { int cur = Math.max(prev1, prev2 + x); prev2 = prev1; prev1 = cur; }\n    return prev1;\n}'),
 Q('dp1c', 'Fewest coins for the change', 'Medium',
   'A ticket machine has coins of certain values (unlimited). Greedy fails for values like {1, 3, 4}. Find the fewest coins that make the amount.',
   'Return the minimum number of coins to make amount, or −1 if impossible.',
   ['int[]', 'int'], 'int',
   [[[[1, 2, 5], 11], 3], [[[2], 3], -1], [[[1], 0], 0], [[[1, 3, 4], 6], 2], [[[186, 419, 83, 408], 6249], 20]],
   ['dp[x] = fewest coins to make amount x.', 'dp[x] = 1 + min(dp[x − c]) over coins c ≤ x.', 'dp = [0] + [∞] * amount; fill x = 1..amount; answer dp[amount] or −1.'],
   'Every way of making x ends with some last coin c, leaving x − c, which we already solved. Taking the best over all last coins gives dp[x]. This avoids greedy\'s trap (for 6 with {1,3,4}: 3+3 beats 4+1+1).',
   'O(amount × coins) time, O(amount) space.',
   'def fewest_coins(coins, amount):\n    INF = float("inf")\n    dp = [0] + [INF] * amount\n    for x in range(1, amount + 1):\n        for c in coins:\n            if c <= x and dp[x - c] + 1 < dp[x]:\n                dp[x] = dp[x - c] + 1\n    return -1 if dp[amount] == INF else dp[amount]',
   'function fewestCoins(coins, amount) {\n  const dp = new Array(amount + 1).fill(Infinity);\n  dp[0] = 0;\n  for (let x = 1; x <= amount; x++)\n    for (const c of coins) if (c <= x) dp[x] = Math.min(dp[x], dp[x - c] + 1);\n  return dp[amount] === Infinity ? -1 : dp[amount];\n}',
   'static int fewestCoins(int[] coins, int amount) {\n    int[] dp = new int[amount + 1];\n    Arrays.fill(dp, amount + 1);   // "infinity": more than any real answer\n    dp[0] = 0;\n    for (int x = 1; x <= amount; x++)\n        for (int c : coins) if (c <= x) dp[x] = Math.min(dp[x], dp[x - c] + 1);\n    return dp[amount] > amount ? -1 : dp[amount];\n}'),
 Q('dp1d', 'Best stretch of the season (Kadane)', 'Medium',
   'A cricket team\'s net run rate changes match by match (positive and negative). Which run of consecutive matches had the best total? At least one match must be chosen.',
   'Return the largest sum of a non-empty contiguous subarray.',
   ['int[]'], 'int',
   [[[[-2, 1, -3, 4, -1, 2, 1, -5, 4]], 6], [[[1]], 1], [[[5, 4, -1, 7, 8]], 23], [[[-3, -1, -2]], -1]],
   ['dp[i] = best sum of a stretch that ENDS at match i.', 'Either extend the previous stretch or start fresh: cur = max(x, cur + x).', 'Keep best = max over all cur.'],
   'A stretch ending at i is either just match i or the best stretch ending at i − 1 plus match i. If the previous best is negative, dropping it is better. This is 1D DP with O(1) memory, known as Kadane\'s algorithm.',
   'O(n) time, O(1) space.',
   'def best_stretch(a):\n    cur = best = a[0]\n    for x in a[1:]:\n        cur = max(x, cur + x)\n        best = max(best, cur)\n    return best',
   'function bestStretch(a) {\n  let cur = a[0], best = a[0];\n  for (let i = 1; i < a.length; i++) {\n    cur = Math.max(a[i], cur + a[i]);\n    best = Math.max(best, cur);\n  }\n  return best;\n}',
   'static int bestStretch(int[] a) {\n    int cur = a[0], best = a[0];\n    for (int i = 1; i < a.length; i++) {\n        cur = Math.max(a[i], cur + a[i]);\n        best = Math.max(best, cur);\n    }\n    return best;\n}'),
 ]),
# ------------------------------------------------------------------ 28
PAT('dp2', 'Dynamic programming: grids & knapsack', '🎒', 'Recursion & DP',
 'Two things change at once, so the table is 2D: a cell in a grid (row, col), or (item, capacity) for knapsack. dp[i][j] is built from neighbours that are already filled: the cell above and to the left, or the row for the previous item.',
 'Packing a trekking bag with a weight limit: for each item you decide "take it or not", and the best bag for this limit builds on the best bag with the remaining limit.',
 ['Grid with "number of paths", "minimum path sum", moving only right/down', '"capacity", "weight limit", "budget" with items to pick (0/1 knapsack)', '"split into two equal halves" (subset sum)', 'Two indexes describe a sub-problem'],
 [('dp[i][j]', 'Answer for the sub-problem described by i and j (cell, or first i items with capacity j).'),
  ('0/1 knapsack', 'Each item can be taken at most once.'),
  ('Subset sum', 'Can some items add up to exactly a target? A yes/no knapsack.'),
  ('Space optimisation', 'Keep only one row; for 0/1 knapsack loop capacity DOWNWARD so each item is used once.')],
 ['Draw the table: what do rows and columns mean?', 'Fill the first row / column (base cases).', 'For every other cell, combine the already-filled cells (min, max, +, or).', 'Answer in the last cell (or dp[n][capacity]).'],
 'O(rows × cols) time; O(cols) space with one rolling row.',
 [('2D array', 'dp = [[0] * C for _ in range(R)]', 'const dp = Array.from({ length: R }, () => new Array(C).fill(0));', 'int[][] dp = new int[R][C];'),
  ('Not [[0]*C]*R!', '[[0] * C] * R shares ONE row R times', 'new Array(R).fill([]) shares one array too', '—'),
  ('Loop capacity downward', 'for w in range(W, wt - 1, -1):', 'for (let w = W; w >= wt; w--)', 'for (int w = W; w >= wt; w--)'),
  ('Boolean table', 'can = [False] * (T + 1)', 'new Array(T + 1).fill(false)', 'boolean[] can = new boolean[T + 1];')],
 ('''def knapsack(wt, val, W):
    best = [0] * (W + 1)               # best[w] = best value with capacity w
    for i in range(len(wt)):
        for w in range(W, wt[i] - 1, -1):   # downward: item used once
            best[w] = max(best[w], best[w - wt[i]] + val[i])
    return best[W]''',
  '''function knapsack(wt, val, W) {
  const best = new Array(W + 1).fill(0);   // best[w] = best value with capacity w
  for (let i = 0; i < wt.length; i++)
    for (let w = W; w >= wt[i]; w--)        // downward: item used once
      best[w] = Math.max(best[w], best[w - wt[i]] + val[i]);
  return best[W];
}''',
  '''static int knapsack(int[] wt, int[] val, int W) {
    int[] best = new int[W + 1];             // best[w] = best value with capacity w
    for (int i = 0; i < wt.length; i++)
        for (int w = W; w >= wt[i]; w--)      // downward: item used once
            best[w] = Math.max(best[w], best[w - wt[i]] + val[i]);
    return best[W];
}'''),
 ['Python: [[0] * C] * R creates rows that are the same list.', 'Looping capacity upward in 0/1 knapsack (that allows reusing an item).'],
 [
 Q('dp2a', 'Delivery routes through the grid city', 'Medium',
   'A city is an m × n grid of blocks. A delivery bike starts at the top-left corner and must reach the bottom-right, moving only right or down. How many different routes are there?',
   'Return the number of unique paths in an m × n grid moving only right or down.',
   ['int', 'int'], 'int',
   [[[3, 7], 28], [[3, 2], 3], [[1, 1], 1], [[5, 5], 70]],
   ['dp[r][c] = number of ways to reach cell (r, c).', 'You arrive from above or from the left: dp[r][c] = dp[r−1][c] + dp[r][c−1].', 'First row and column are all 1. One row of size n is enough: row[c] += row[c−1].'],
   'Every route to a cell ends with a step from above or from the left, so the counts add. With a single rolling row, row[c] still holds the value from the row above when we read it, and row[c−1] is already updated for this row.',
   'O(m × n) time, O(n) space.',
   'def city_routes(m, n):\n    row = [1] * n\n    for _ in range(1, m):\n        for c in range(1, n):\n            row[c] += row[c - 1]\n    return row[-1]',
   'function cityRoutes(m, n) {\n  const row = new Array(n).fill(1);\n  for (let r = 1; r < m; r++)\n    for (let c = 1; c < n; c++) row[c] += row[c - 1];\n  return row[n - 1];\n}',
   'static int cityRoutes(int m, int n) {\n    int[] row = new int[n];\n    Arrays.fill(row, 1);\n    for (int r = 1; r < m; r++)\n        for (int c = 1; c < n; c++) row[c] += row[c - 1];\n    return row[n - 1];\n}'),
 Q('dp2b', 'Cheapest toll route', 'Medium',
   'A map grid shows the toll at each junction. A truck goes from the top-left to the bottom-right, moving only right or down, paying every toll on the way (including both ends).',
   'Return the minimum path sum from top-left to bottom-right.',
   ['int[][]'], 'int',
   [[[[[1, 3, 1], [1, 5, 1], [4, 2, 1]]], 7], [[[[1, 2, 3], [4, 5, 6]]], 12], [[[[5]]], 5], [[[[1, 2], [1, 1]]], 3]],
   ['dp[r][c] = cheapest cost to reach (r, c).', 'dp[r][c] = grid[r][c] + min(from above, from left). First row/column have only one way in.', 'Fill the table row by row; answer is the last cell.'],
   'The cheapest way into a cell must come through the cheaper of its two possible previous cells, which are already final when we fill row by row.',
   'O(m × n) time, O(m × n) space (O(n) possible).',
   'def cheapest_tolls(g):\n    R, C = len(g), len(g[0])\n    dp = [[0] * C for _ in range(R)]\n    for r in range(R):\n        for c in range(C):\n            if r == 0 and c == 0:\n                dp[r][c] = g[r][c]\n            elif r == 0:\n                dp[r][c] = dp[r][c - 1] + g[r][c]\n            elif c == 0:\n                dp[r][c] = dp[r - 1][c] + g[r][c]\n            else:\n                dp[r][c] = g[r][c] + min(dp[r - 1][c], dp[r][c - 1])\n    return dp[-1][-1]',
   'function cheapestTolls(g) {\n  const R = g.length, C = g[0].length;\n  const dp = Array.from({ length: R }, () => new Array(C).fill(0));\n  for (let r = 0; r < R; r++)\n    for (let c = 0; c < C; c++) {\n      if (r === 0 && c === 0) dp[r][c] = g[r][c];\n      else if (r === 0) dp[r][c] = dp[r][c - 1] + g[r][c];\n      else if (c === 0) dp[r][c] = dp[r - 1][c] + g[r][c];\n      else dp[r][c] = g[r][c] + Math.min(dp[r - 1][c], dp[r][c - 1]);\n    }\n  return dp[R - 1][C - 1];\n}',
   'static int cheapestTolls(int[][] g) {\n    int R = g.length, C = g[0].length;\n    int[][] dp = new int[R][C];\n    for (int r = 0; r < R; r++)\n        for (int c = 0; c < C; c++) {\n            if (r == 0 && c == 0) dp[r][c] = g[r][c];\n            else if (r == 0) dp[r][c] = dp[r][c - 1] + g[r][c];\n            else if (c == 0) dp[r][c] = dp[r - 1][c] + g[r][c];\n            else dp[r][c] = g[r][c] + Math.min(dp[r - 1][c], dp[r][c - 1]);\n        }\n    return dp[R - 1][C - 1];\n}'),
 Q('dp2c', 'Pack the trekking bag', 'Medium',
   'For a Himalayan trek your bag can carry W kg. Each item has a weight and a usefulness score; you can take each item at most once. Maximise the total usefulness.',
   'Return the maximum total value with total weight ≤ W (0/1 knapsack).',
   ['int[]', 'int[]', 'int'], 'int',
   [[[[1, 3, 4, 5], [1, 4, 5, 7], 7], 9], [[[10, 20, 30], [60, 100, 120], 50], 220], [[[5], [10], 4], 0], [[[1, 1, 1], [10, 20, 30], 2], 50]],
   ['best[w] = best value using the items seen so far with capacity w.', 'For each item: best[w] = max(skip it: best[w], take it: best[w − wt] + val).', 'Loop w from W down to wt so the item is not used twice in the same round.'],
   'Going through items one by one, the table always answers "best value for every capacity with these items". Looping capacity downward reads only values from before this item was considered, which enforces "at most once".',
   'O(n × W) time, O(W) space.',
   'def pack_bag(wt, val, W):\n    best = [0] * (W + 1)\n    for i in range(len(wt)):\n        for w in range(W, wt[i] - 1, -1):\n            best[w] = max(best[w], best[w - wt[i]] + val[i])\n    return best[W]',
   'function packBag(wt, val, W) {\n  const best = new Array(W + 1).fill(0);\n  for (let i = 0; i < wt.length; i++)\n    for (let w = W; w >= wt[i]; w--) best[w] = Math.max(best[w], best[w - wt[i]] + val[i]);\n  return best[W];\n}',
   'static int packBag(int[] wt, int[] val, int W) {\n    int[] best = new int[W + 1];\n    for (int i = 0; i < wt.length; i++)\n        for (int w = W; w >= wt[i]; w--) best[w] = Math.max(best[w], best[w - wt[i]] + val[i]);\n    return best[W];\n}'),
 Q('dp2d', 'Split the shopping bill evenly', 'Medium',
   'Two flatmates want to split a grocery bill by items (no cutting an item in two). Can the items be divided into two groups with exactly the same total?',
   'Return true if the array can be partitioned into two subsets with equal sums.',
   ['int[]'], 'boolean',
   [[[[1, 5, 11, 5]], True], [[[1, 2, 3, 5]], False], [[[2, 2]], True], [[[1]], False], [[[3, 3, 3, 4, 5]], True]],
   ['If the total is odd, it is impossible. Otherwise, can some items sum to total / 2?', 'can[s] = True if some chosen items add to s. Start with can[0] = True.', 'for each x: for s from half down to x: can[s] = can[s] or can[s − x].'],
   'One half summing to total / 2 forces the other half to match. That is subset sum: a yes/no knapsack. The downward loop uses each item at most once.',
   'O(n × total) time, O(total) space.',
   'def even_split(a):\n    total = sum(a)\n    if total % 2:\n        return False\n    half = total // 2\n    can = [True] + [False] * half\n    for x in a:\n        for s in range(half, x - 1, -1):\n            can[s] = can[s] or can[s - x]\n    return can[half]',
   'function evenSplit(a) {\n  const total = a.reduce((s, x) => s + x, 0);\n  if (total % 2) return false;\n  const half = total / 2, can = new Array(half + 1).fill(false);\n  can[0] = true;\n  for (const x of a)\n    for (let s = half; s >= x; s--) can[s] = can[s] || can[s - x];\n  return can[half];\n}',
   'static boolean evenSplit(int[] a) {\n    int total = 0;\n    for (int x : a) total += x;\n    if (total % 2 == 1) return false;\n    int half = total / 2;\n    boolean[] can = new boolean[half + 1];\n    can[0] = true;\n    for (int x : a)\n        for (int s = half; s >= x; s--) can[s] = can[s] || can[s - x];\n    return can[half];\n}'),
 ]),
# ------------------------------------------------------------------ 29
PAT('dps', 'Dynamic programming: strings', '🔤', 'Recursion & DP',
 'Comparing two strings (or a string with itself) gives a 2D table: dp[i][j] is the answer for the first i letters of one and the first j letters of the other. If the current letters match you usually take the diagonal; if not, the best of dropping a letter from one side.',
 'A diff tool comparing two versions of your code, line by line, to show what stayed the same.',
 ['Two strings: "common subsequence", "edit distance", "how many changes"', '"palindromic substring / subsequence"', '"can the string be split into dictionary words"', '"interleave", "match pattern"'],
 [('Subsequence', 'Letters in order but not necessarily next to each other ("ace" in "abcde").'),
  ('Substring', 'Letters next to each other ("bcd" in "abcde").'),
  ('Diagonal', 'dp[i−1][j−1]: both strings shortened by one letter.'),
  ('Edit operations', 'Insert, delete, or replace one character.'),
  ('Expand around centre', 'For palindromes: grow outward from each middle while both ends match.')],
 ['Make a table (len(a) + 1) × (len(b) + 1) with row/column 0 for "empty string".', 'Fill the base row/column (e.g. edit distance to empty = length).', 'For each i, j: if a[i−1] == b[j−1] use the diagonal, else combine top, left (and diagonal).', 'Answer is dp[len(a)][len(b)].'],
 'O(n × m) time, O(n × m) or O(m) space.',
 [('Table with an empty row', 'dp = [[0] * (m + 1) for _ in range(n + 1)]', 'Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0))', 'int[][] dp = new int[n + 1][m + 1];'),
  ('Letter i in the table', 'a[i - 1]  (row i = first i letters)', 'a[i - 1]', 'a.charAt(i - 1)'),
  ('Min of three', 'min(x, y, z)', 'Math.min(x, y, z)', 'Math.min(x, Math.min(y, z))'),
  ('Substring', 's[i:j]', 's.slice(i, j)', 's.substring(i, j)'),
  ('Set of words', 'words = set(word_list)', 'const words = new Set(wordList);', 'Set<String> words = new HashSet<>(Arrays.asList(list));')],
 ('''def lcs(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]   # row/col 0 = empty string
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1          # match: diagonal + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])   # drop one letter
    return dp[n][m]''',
  '''function lcs(a, b) {
  const n = a.length, m = b.length;
  const dp = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let i = 1; i <= n; i++)
    for (let j = 1; j <= m; j++)
      dp[i][j] = a[i - 1] === b[j - 1] ? dp[i - 1][j - 1] + 1          // match
                                      : Math.max(dp[i - 1][j], dp[i][j - 1]);
  return dp[n][m];
}''',
  '''static int lcs(String a, String b) {
    int n = a.length(), m = b.length();
    int[][] dp = new int[n + 1][m + 1];
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            dp[i][j] = a.charAt(i - 1) == b.charAt(j - 1) ? dp[i - 1][j - 1] + 1   // match
                                                          : Math.max(dp[i - 1][j], dp[i][j - 1]);
    return dp[n][m];
}'''),
 ['Off-by-one: table row i means the first i letters, so the letter is a[i − 1].', 'Mixing up subsequence (gaps allowed) with substring (no gaps).'],
 [
 Q('dps1', 'What stayed the same in the essay?', 'Medium',
   'A plagiarism checker compares two versions of a text (as letter strings) and wants the length of the longest sequence of letters that appears in both, in order, possibly with gaps.',
   'Return the length of the longest common subsequence.',
   ['String', 'String'], 'int',
   [[['abcde', 'ace'], 3], [['abc', 'abc'], 3], [['abc', 'def'], 0], [['bsbininm', 'jmjkbkjkv'], 1], [['oxcpqrsvwf', 'shmtulqrypy'], 2]],
   ['dp[i][j] = LCS of the first i letters of a and the first j of b.', 'Letters match → 1 + dp[i−1][j−1]. Otherwise the better of dropping a letter from a or from b.', 'Fill a (n+1) × (m+1) table; answer dp[n][m].'],
   'If the last letters match, using them is never worse, so we add 1 to the answer without them. If not, at least one of them is not in the LCS, so we try dropping each and keep the better.',
   'O(n × m) time and space.',
   'def same_part(a, b):\n    n, m = len(a), len(b)\n    dp = [[0] * (m + 1) for _ in range(n + 1)]\n    for i in range(1, n + 1):\n        for j in range(1, m + 1):\n            if a[i - 1] == b[j - 1]:\n                dp[i][j] = dp[i - 1][j - 1] + 1\n            else:\n                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])\n    return dp[n][m]',
   'function samePart(a, b) {\n  const n = a.length, m = b.length;\n  const dp = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));\n  for (let i = 1; i <= n; i++)\n    for (let j = 1; j <= m; j++)\n      dp[i][j] = a[i - 1] === b[j - 1] ? dp[i - 1][j - 1] + 1 : Math.max(dp[i - 1][j], dp[i][j - 1]);\n  return dp[n][m];\n}',
   'static int samePart(String a, String b) {\n    int n = a.length(), m = b.length();\n    int[][] dp = new int[n + 1][m + 1];\n    for (int i = 1; i <= n; i++)\n        for (int j = 1; j <= m; j++)\n            dp[i][j] = a.charAt(i - 1) == b.charAt(j - 1) ? dp[i - 1][j - 1] + 1 : Math.max(dp[i - 1][j], dp[i][j - 1]);\n    return dp[n][m];\n}'),
 Q('dps2', 'Spell-checker distance', 'Hard',
   'A keyboard app suggests corrections by how many single-letter edits (insert, delete, replace) turn the typed word into a dictionary word.',
   'Return the minimum number of edits to convert word1 into word2.',
   ['String', 'String'], 'int',
   [[['horse', 'ros'], 3], [['intention', 'execution'], 5], [['', 'abc'], 3], [['same', 'same'], 0], [['kitten', 'sitting'], 3]],
   ['dp[i][j] = edits to turn the first i letters of word1 into the first j of word2. dp[i][0] = i, dp[0][j] = j.', 'Same letter → dp[i−1][j−1]. Different → 1 + min(replace: diag, delete: up, insert: left).', 'Fill the table; answer dp[n][m].'],
   'The last letters either match (no cost) or one of three edits fixes the last position, each leaving a smaller sub-problem already in the table. Row/column 0 cover turning a word into or out of the empty string.',
   'O(n × m) time and space.',
   'def edit_distance(a, b):\n    n, m = len(a), len(b)\n    dp = [[0] * (m + 1) for _ in range(n + 1)]\n    for i in range(n + 1):\n        dp[i][0] = i\n    for j in range(m + 1):\n        dp[0][j] = j\n    for i in range(1, n + 1):\n        for j in range(1, m + 1):\n            if a[i - 1] == b[j - 1]:\n                dp[i][j] = dp[i - 1][j - 1]\n            else:\n                dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])\n    return dp[n][m]',
   'function editDistance(a, b) {\n  const n = a.length, m = b.length;\n  const dp = Array.from({ length: n + 1 }, (_, i) => Array.from({ length: m + 1 }, (_, j) => (i === 0 ? j : j === 0 ? i : 0)));\n  for (let i = 1; i <= n; i++)\n    for (let j = 1; j <= m; j++)\n      dp[i][j] = a[i - 1] === b[j - 1] ? dp[i - 1][j - 1] : 1 + Math.min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]);\n  return dp[n][m];\n}',
   'static int editDistance(String a, String b) {\n    int n = a.length(), m = b.length();\n    int[][] dp = new int[n + 1][m + 1];\n    for (int i = 0; i <= n; i++) dp[i][0] = i;\n    for (int j = 0; j <= m; j++) dp[0][j] = j;\n    for (int i = 1; i <= n; i++)\n        for (int j = 1; j <= m; j++)\n            dp[i][j] = a.charAt(i - 1) == b.charAt(j - 1) ? dp[i - 1][j - 1]\n                     : 1 + Math.min(dp[i - 1][j - 1], Math.min(dp[i - 1][j], dp[i][j - 1]));\n    return dp[n][m];\n}'),
 Q('dps3', 'Longest palindrome in the chat', 'Medium',
   'For a fun "palindrome hunter" feature, find the longest palindromic piece inside a message. If several have the same length, return the one that starts first.',
   'Return the longest palindromic substring (leftmost on ties).',
   ['String'], 'String',
   [[['babad'], 'bab'], [['cbbd'], 'bb'], [['a'], 'a'], [['forgeeksskeegfor'], 'geeksskeeg'], [['abacdfgdcaba'], 'aba']],
   ['Every palindrome has a centre: one letter (odd length) or between two letters (even length).', 'From each centre, expand outward while both ends match.', 'for i: try centres (i, i) and (i, i+1); keep the longest; only replace on STRICTLY longer to keep the leftmost.'],
   'There are 2n − 1 centres and each expansion is at most O(n), giving O(n²) with O(1) memory: simpler than a 2D DP table. Updating only on a strictly longer palindrome keeps the leftmost one on ties.',
   'O(n²) time, O(1) space.',
   'def longest_palindrome(s):\n    best = s[:1]\n    for i in range(len(s)):\n        for l, r in ((i, i), (i, i + 1)):\n            while l >= 0 and r < len(s) and s[l] == s[r]:\n                l -= 1\n                r += 1\n            if r - l - 1 > len(best):\n                best = s[l + 1:r]\n    return best',
   'function longestPalindrome(s) {\n  let best = s.slice(0, 1);\n  for (let i = 0; i < s.length; i++)\n    for (let [l, r] of [[i, i], [i, i + 1]]) {\n      while (l >= 0 && r < s.length && s[l] === s[r]) { l--; r++; }\n      if (r - l - 1 > best.length) best = s.slice(l + 1, r);\n    }\n  return best;\n}',
   'static String longestPalindrome(String s) {\n    String best = s.substring(0, Math.min(1, s.length()));\n    for (int i = 0; i < s.length(); i++)\n        for (int k = 0; k < 2; k++) {\n            int l = i, r = i + k;\n            while (l >= 0 && r < s.length() && s.charAt(l) == s.charAt(r)) { l--; r++; }\n            if (r - l - 1 > best.length()) best = s.substring(l + 1, r);\n        }\n    return best;\n}'),
 Q('dps4', 'Split the hashtag into words', 'Medium',
   'Hashtags have no spaces (#ilovecoding). To read them aloud, a screen reader must know whether the tag can be split into dictionary words (words may repeat).',
   'Return true if s can be segmented into a sequence of words from the dictionary.',
   ['String', 'String[]'], 'boolean',
   [[['leetcode', ['leet', 'code']], True], [['applepenapple', ['apple', 'pen']], True], [['catsandog', ['cats', 'dog', 'sand', 'and', 'cat']], False], [['ilovecoding', ['i', 'love', 'coding', 'cod']], True]],
   ['ok[i] = True if the first i letters can be split into words. ok[0] = True.', 'ok[i] is True if for some j < i, ok[j] is True and s[j:i] is a word.', 'Use a set for the dictionary; answer ok[len(s)].'],
   'Any valid split ends with some last word s[j:i]; the part before it must also be splittable, which ok[j] already tells us. This avoids the exponential retrying of plain recursion.',
   'O(n² ) checks (× word length for slicing), O(n) space.',
   'def can_split(s, words):\n    ws = set(words)\n    ok = [True] + [False] * len(s)\n    for i in range(1, len(s) + 1):\n        for j in range(i):\n            if ok[j] and s[j:i] in ws:\n                ok[i] = True\n                break\n    return ok[len(s)]',
   'function canSplit(s, words) {\n  const ws = new Set(words), ok = new Array(s.length + 1).fill(false);\n  ok[0] = true;\n  for (let i = 1; i <= s.length; i++)\n    for (let j = 0; j < i; j++)\n      if (ok[j] && ws.has(s.slice(j, i))) { ok[i] = true; break; }\n  return ok[s.length];\n}',
   'static boolean canSplit(String s, String[] words) {\n    Set<String> ws = new HashSet<>(Arrays.asList(words));\n    boolean[] ok = new boolean[s.length() + 1];\n    ok[0] = true;\n    for (int i = 1; i <= s.length(); i++)\n        for (int j = 0; j < i; j++)\n            if (ok[j] && ws.contains(s.substring(j, i))) { ok[i] = true; break; }\n    return ok[s.length()];\n}'),
 ]),
# ------------------------------------------------------------------ 30
PAT('trie', 'Trie (prefix tree)', '🔠', 'Strings',
 'A tree where each edge is a letter and each path from the root spells a prefix. Words that share a beginning share the same path, so "which words start with …" takes time proportional to the prefix length, not the number of words. The engine behind autocomplete.',
 'A phone contact list where typing "Ra" jumps straight to the "Ra…" section instead of scanning every name.',
 ['"prefix", "starts with", "autocomplete", "suggestions"', '"replace words with their root"', 'Many words searched against many queries', '"longest word built one letter at a time"'],
 [('Trie node', 'A map from letter → child node, plus an end-of-word flag.'),
  ('Root', 'The empty prefix; every word starts here.'),
  ('End flag', 'Marks that a complete word ends at this node ("car" inside "card").'),
  ('Prefix count', 'How many words pass through a node: the number of words with that prefix.')],
 ['root = empty node.', 'Insert: walk the letters, creating children as needed; mark the last node as a word end.', 'Search / prefix: walk the letters; if a child is missing, the prefix does not exist.', 'Collect words below a node with DFS (letters in sorted order for alphabetical results).'],
 'Insert / search O(L) for a word of length L; space O(total letters).',
 [('Node as a dict', 'node = {}; node.setdefault(c, {})', 'const node = {}; node[c] ??= {};', 'class Node { Node[] next = new Node[26]; boolean end; }'),
  ('End marker', 'node["$"] = True', 'node.$ = true;', 'node.end = true;'),
  ('Child exists?', 'if c in node:', 'if (node[c])', 'if (node.next[c - \'a\'] != null)'),
  ('Letters in order', 'for c in sorted(node):', 'for (const c of Object.keys(node).sort())', 'for (int k = 0; k < 26; k++)')],
 ('''def build(words):
    root = {}
    for w in words:
        node = root
        for c in w:
            node = node.setdefault(c, {})   # walk / create
        node["$"] = True                    # a word ends here
    return root

def starts_with(root, prefix):
    node = root
    for c in prefix:
        if c not in node:
            return False
        node = node[c]
    return True''',
  '''function build(words) {
  const root = {};
  for (const w of words) {
    let node = root;
    for (const c of w) node = node[c] ??= {};   // walk / create
    node.$ = true;                               // a word ends here
  }
  return root;
}
function startsWith(root, prefix) {
  let node = root;
  for (const c of prefix) { if (!node[c]) return false; node = node[c]; }
  return true;
}''',
  '''static class Node { Node[] next = new Node[26]; boolean end; int count; }
static Node build(String[] words) {
    Node root = new Node();
    for (String w : words) {
        Node node = root;
        for (char c : w.toCharArray()) {
            if (node.next[c - 'a'] == null) node.next[c - 'a'] = new Node();   // create
            node = node.next[c - 'a'];                                          // walk
        }
        node.end = true;                                                        // word ends here
    }
    return root;
}'''),
 ['Forgetting the end flag, so "car" looks like a word just because "card" exists.', 'Using a trie when a simple set would do (exact-word lookups only).'],
 [
 Q('trie1', 'How many contacts start with…?', 'Medium',
   'A phone\'s contact search shows a count as you type: "Ra" → 12 contacts. Given all contact names and the prefixes typed, return each count.',
   'For each query prefix, return how many words start with it.',
   ['String[]', 'String[]'], 'int[]',
   [[[['rahul', 'rajesh', 'ravi', 'priya', 'pranav'], ['ra', 'raj', 'p', 'x', 'pranav']], [3, 1, 2, 0, 1]], [[['a', 'ab', 'abc'], ['a', 'ab', 'abcd']], [3, 2, 0]], [[['same', 'same'], ['s']], [2]]],
   ['Store in each trie node how many words pass through it.', 'Insert: increase the count of every node on the word\'s path.', 'Query: walk the prefix; the count at the last node is the answer (0 if the path breaks).'],
   'Every word with the prefix passes through the prefix\'s node, so a counter there answers each query in O(prefix length), no matter how many contacts exist.',
   'O(total letters + total query letters) time.',
   'def prefix_counts(words, queries):\n    root = {}\n    for w in words:\n        node = root\n        for c in w:\n            node = node.setdefault(c, {"#": 0})\n            node["#"] += 1\n    out = []\n    for q in queries:\n        node = root\n        for c in q:\n            node = node.get(c)\n            if node is None:\n                break\n        out.append(node["#"] if node else 0)\n    return out',
   'function prefixCounts(words, queries) {\n  const root = {};\n  for (const w of words) {\n    let node = root;\n    for (const c of w) { node = node[c] ??= { "#": 0 }; node["#"]++; }\n  }\n  return queries.map(q => {\n    let node = root;\n    for (const c of q) { node = node[c]; if (!node) return 0; }\n    return node["#"];\n  });\n}',
   'static class Node { Node[] next = new Node[26]; int count; }\nstatic int[] prefixCounts(String[] words, String[] queries) {\n    Node root = new Node();\n    for (String w : words) {\n        Node node = root;\n        for (char c : w.toCharArray()) {\n            if (node.next[c - \'a\'] == null) node.next[c - \'a\'] = new Node();\n            node = node.next[c - \'a\'];\n            node.count++;\n        }\n    }\n    int[] out = new int[queries.length];\n    for (int i = 0; i < queries.length; i++) {\n        Node node = root;\n        for (char c : queries[i].toCharArray()) { node = node.next[c - \'a\']; if (node == null) break; }\n        out[i] = node == null ? 0 : node.count;\n    }\n    return out;\n}'),
 Q('trie2', 'Shorten words to their roots', 'Medium',
   'A text simplifier replaces each word with the shortest dictionary root it starts with ("cattle" → "cat" if "cat" is a root). Words with no root stay as they are.',
   'Given roots and a sentence (words separated by single spaces), return the sentence with each word replaced by its shortest root.',
   ['String[]', 'String'], 'String',
   [[[['cat', 'bat', 'rat'], 'the cattle was rattled by the battery'], 'the cat was rat by the bat'], [[['a', 'b', 'c'], 'aadsfasf absbs bbab cadsfafs'], 'a a b c'], [[['ca', 'cat'], 'catapult'], 'ca'], [[['xyz'], 'hello world'], 'hello world']],
   ['Put the roots in a trie with end flags.', 'For each word, walk the trie letter by letter; the FIRST end flag you hit is the shortest root.', 'If the walk breaks before any end flag, keep the word.'],
   'Walking a word through the trie meets its roots in order of length, so the first end flag is the shortest root. Each word costs at most its own length.',
   'O(total letters) time.',
   'def to_roots(roots, sentence):\n    trie = {}\n    for r in roots:\n        node = trie\n        for c in r:\n            node = node.setdefault(c, {})\n        node["$"] = True\n    out = []\n    for w in sentence.split(" "):\n        node, rep = trie, w\n        for i, c in enumerate(w):\n            if c not in node:\n                break\n            node = node[c]\n            if "$" in node:\n                rep = w[:i + 1]\n                break\n        out.append(rep)\n    return " ".join(out)',
   'function toRoots(roots, sentence) {\n  const trie = {};\n  for (const r of roots) {\n    let node = trie;\n    for (const c of r) node = node[c] ??= {};\n    node.$ = true;\n  }\n  return sentence.split(" ").map(w => {\n    let node = trie;\n    for (let i = 0; i < w.length; i++) {\n      node = node[w[i]];\n      if (!node) break;\n      if (node.$) return w.slice(0, i + 1);\n    }\n    return w;\n  }).join(" ");\n}',
   'static class Node { Node[] next = new Node[26]; boolean end; }\nstatic String toRoots(String[] roots, String sentence) {\n    Node trie = new Node();\n    for (String r : roots) {\n        Node node = trie;\n        for (char c : r.toCharArray()) {\n            if (node.next[c - \'a\'] == null) node.next[c - \'a\'] = new Node();\n            node = node.next[c - \'a\'];\n        }\n        node.end = true;\n    }\n    List<String> out = new ArrayList<>();\n    for (String w : sentence.split(" ")) {\n        Node node = trie;\n        String rep = w;\n        for (int i = 0; i < w.length(); i++) {\n            node = node.next[w.charAt(i) - \'a\'];\n            if (node == null) break;\n            if (node.end) { rep = w.substring(0, i + 1); break; }\n        }\n        out.add(rep);\n    }\n    return String.join(" ", out);\n}'),
 Q('trie3', 'Search box suggestions', 'Medium',
   'A shopping app\'s search box shows up to 3 product names (alphabetically first) that start with what you have typed so far, updating after every letter.',
   'For each prefix of searchWord, return up to 3 lexicographically smallest products that start with it.',
   ['String[]', 'String'], 'List<List<String>>',
   [[[['mobile', 'mouse', 'moneypot', 'monitor', 'mousepad'], 'mouse'], [['mobile', 'moneypot', 'monitor'], ['mobile', 'moneypot', 'monitor'], ['mouse', 'mousepad'], ['mouse', 'mousepad'], ['mouse', 'mousepad']]], [[['havana'], 'tatiana'], [[], [], [], [], [], [], []]], [[['bags', 'baggage', 'banner', 'box', 'cloths'], 'bags'], [['baggage', 'bags', 'banner'], ['baggage', 'bags', 'banner'], ['baggage', 'bags'], ['bags']]]],
   ['Insert the products in SORTED order and let every trie node keep a list of up to 3 words passing through it.', 'Because insertion is sorted, the first 3 stored are the 3 smallest.', 'Walk the search word letter by letter; append that node\'s list (or [] once the path breaks).'],
   'Precomputing the top 3 at every node turns each keystroke into a single step down the trie. Sorting first means each node\'s list fills with the smallest names automatically.',
   'O(sort + total letters) to build, O(1) per keystroke.',
   'def suggestions(products, word):\n    root = {}\n    for p in sorted(products):\n        node = root\n        for c in p:\n            node = node.setdefault(c, {"#": []})\n            if len(node["#"]) < 3:\n                node["#"].append(p)\n    out, node = [], root\n    for c in word:\n        node = node.get(c) if node else None\n        out.append(node["#"] if node else [])\n    return out',
   'function suggestions(products, word) {\n  const root = {};\n  for (const p of [...products].sort()) {\n    let node = root;\n    for (const c of p) {\n      node = node[c] ??= { "#": [] };\n      if (node["#"].length < 3) node["#"].push(p);\n    }\n  }\n  const out = [];\n  let node = root;\n  for (const c of word) {\n    node = node && node[c];\n    out.push(node ? node["#"] : []);\n  }\n  return out;\n}',
   'static class Node { Node[] next = new Node[26]; List<String> top = new ArrayList<>(); }\nstatic List<List<String>> suggestions(String[] products, String word) {\n    String[] ps = products.clone();\n    Arrays.sort(ps);\n    Node root = new Node();\n    for (String p : ps) {\n        Node node = root;\n        for (char c : p.toCharArray()) {\n            if (node.next[c - \'a\'] == null) node.next[c - \'a\'] = new Node();\n            node = node.next[c - \'a\'];\n            if (node.top.size() < 3) node.top.add(p);\n        }\n    }\n    List<List<String>> out = new ArrayList<>();\n    Node node = root;\n    for (char c : word.toCharArray()) {\n        node = node == null ? null : node.next[c - \'a\'];\n        out.add(node == null ? new ArrayList<>() : node.top);\n    }\n    return out;\n}'),
 Q('trie4', 'Longest word built letter by letter', 'Medium',
   'In a word-building game, a word counts only if every prefix of it ("w", "wo", "wor", "worl") is also a valid word in the list. Find the longest such word; on ties, the alphabetically smallest.',
   'Return the longest word in words that can be built one letter at a time from other words in the list (smallest on ties), or "".',
   ['String[]'], 'String',
   [[[['w', 'wo', 'wor', 'worl', 'world']], 'world'], [[['a', 'banana', 'app', 'appl', 'ap', 'apply', 'apple']], 'apple'], [[['b', 'cat']], 'b'], [[['abc']], '']],
   ['Insert all words into a trie with end flags.', 'Do a DFS from the root that only steps into children whose end flag is set (every prefix must be a word).', 'Visit children in alphabetical order and replace the best only on a STRICTLY longer word, so ties keep the smallest.'],
   'A word is buildable exactly when every node on its trie path is a word end. Restricting the DFS to such nodes explores only buildable words, and alphabetical order plus "strictly longer" handles ties.',
   'O(total letters) time and space.',
   'def longest_built(words):\n    root = {}\n    for w in words:\n        node = root\n        for c in w:\n            node = node.setdefault(c, {})\n        node["$"] = w\n    best = ""\n    def dfs(node):\n        nonlocal best\n        for c in sorted(k for k in node if k != "$"):\n            child = node[c]\n            if "$" in child:\n                if len(child["$"]) > len(best):\n                    best = child["$"]\n                dfs(child)\n    dfs(root)\n    return best',
   'function longestBuilt(words) {\n  const root = {};\n  for (const w of words) {\n    let node = root;\n    for (const c of w) node = node[c] ??= {};\n    node.$ = w;\n  }\n  let best = "";\n  const dfs = node => {\n    for (const c of Object.keys(node).filter(k => k !== "$").sort()) {\n      const child = node[c];\n      if (child.$ === undefined) continue;\n      if (child.$.length > best.length) best = child.$;\n      dfs(child);\n    }\n  };\n  dfs(root);\n  return best;\n}',
   'static class Node { Node[] next = new Node[26]; String word; }\nstatic String longestBuilt(String[] words) {\n    Node root = new Node();\n    for (String w : words) {\n        Node node = root;\n        for (char c : w.toCharArray()) {\n            if (node.next[c - \'a\'] == null) node.next[c - \'a\'] = new Node();\n            node = node.next[c - \'a\'];\n        }\n        node.word = w;\n    }\n    String[] best = {""};\n    walk(root, best);\n    return best[0];\n}\nstatic void walk(Node node, String[] best) {\n    for (Node child : node.next) {\n        if (child == null || child.word == null) continue;\n        if (child.word.length() > best[0].length()) best[0] = child.word;\n        walk(child, best);\n    }\n}'),
 ]),
]
