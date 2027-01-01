"""DSA patterns 37–43 (v1.17): the frequently asked classics that were still missing.

Chosen by checking the app against the standard "most asked" lists (Blind 75, Grind 75, NeetCode 150,
LeetCode Top Interview 150): monotonic deque, two heaps, and the classic DP, backtracking, tree, graph and
string problems from those lists. Every challenge has tested Python, JavaScript and Java solutions."""
from dsa_kit import PAT, Q
from dsa2 import HEAP_JS as H

PATTERNS = [
# =====================================================================================================
PAT('mq', 'Monotonic deque (sliding window max/min)', '🚂', 'Stacks & queues',
 'Keep a double-ended queue of indexes whose values stay in order (decreasing for a max, increasing for a min). New items push out weaker items from the back; items that slid out of the window leave from the front. The front is always the best value in the window, and every index enters and leaves once, so it is O(n).',
 'A queue for a ride where a taller kid arriving makes the shorter kids behind... give up and leave: the tallest one still in line is always at the front.',
 ['"maximum / minimum of every window of size k"', '"longest stretch where max − min ≤ limit"', '"shortest subarray with sum ≥ k" (with negative numbers)', 'DP where dp[i] needs the best of the last k values'],
 [('Deque', 'A queue you can add to and remove from at both ends.'),
  ('Monotonic', 'Values in the deque only go down (or only go up) from front to back.'),
  ('Front = answer', 'The front index holds the window\'s max (or min).'),
  ('Expire', 'Pop the front when its index has fallen out of the window (i − k).')],
 ['For each index i:', 'Pop from the BACK while the back value is worse than a[i] (smaller, for a max window).', 'Push i at the back.', 'Pop from the FRONT if it is outside the window (≤ i − k).', 'Once i ≥ k − 1, the front is the answer for this window.'],
 'O(n) time, O(k) space.',
 [('Make a deque', 'from collections import deque\ndq = deque()', 'const dq = []; let head = 0;   // array + head index', 'Deque<Integer> dq = new ArrayDeque<>();'),
  ('Back / front value', 'a[dq[-1]], a[dq[0]]', 'a[dq[dq.length - 1]], a[dq[head]]', 'a[dq.peekLast()], a[dq.peekFirst()]'),
  ('Pop back / front', 'dq.pop(); dq.popleft()', 'dq.pop(); head++', 'dq.pollLast(); dq.pollFirst()'),
  ('Push back', 'dq.append(i)', 'dq.push(i)', 'dq.offerLast(i)')],
 ('''from collections import deque
def window_max(a, k):
    dq, out = deque(), []                    # indexes, values decreasing
    for i, x in enumerate(a):
        while dq and a[dq[-1]] <= x:          # weaker items can never win
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:                    # front slid out of the window
            dq.popleft()
        if i >= k - 1:
            out.append(a[dq[0]])
    return out''',
  '''function windowMax(a, k) {
  const dq = [], out = []; let head = 0;          // dq[head..] = indexes
  for (let i = 0; i < a.length; i++) {
    while (dq.length > head && a[dq[dq.length - 1]] <= a[i]) dq.pop();
    dq.push(i);
    if (dq[head] <= i - k) head++;                 // expired
    if (i >= k - 1) out.push(a[dq[head]]);
  }
  return out;
}''',
  '''static int[] windowMax(int[] a, int k) {
    Deque<Integer> dq = new ArrayDeque<>();
    int[] out = new int[a.length - k + 1];
    for (int i = 0; i < a.length; i++) {
        while (!dq.isEmpty() && a[dq.peekLast()] <= a[i]) dq.pollLast();
        dq.offerLast(i);
        if (dq.peekFirst() <= i - k) dq.pollFirst();   // expired
        if (i >= k - 1) out[i - k + 1] = a[dq.peekFirst()];
    }
    return out;
}'''),
 ['Storing values instead of indexes: you then cannot tell when the front has left the window.', 'Forgetting to expire the front before reading it.', 'Using a JS array with shift() (O(n) each time); keep a head index instead.'],
 [
 Q('mq1', 'Coldest hour in every window', 'Easy',
   'A cold-storage warehouse logs the temperature every hour. The manager wants the coldest reading in every block of k consecutive hours.',
   'Return the minimum of every contiguous window of size k.',
   ['int[]', 'int'], 'int[]',
   [[[[4, 2, 12, 3, 8, 1, 7], 3], [2, 2, 3, 1, 1]], [[[1], 1], [1]], [[[5, 4, 3, 2, 1], 2], [4, 3, 2, 1]], [[[1, 3, 1, 3], 2], [1, 1, 1]], [[[2, 2, 2], 3], [2]]],
   ['Same as window maximum, with the order flipped: keep values INCREASING from front to back.', 'Pop the back while it is ≥ the new value; it can never be the minimum again.', 'Expire the front when it is ≤ i − k; once i ≥ k − 1, record a[front].'],
   'A warmer reading that arrived earlier than a colder one can never be the coldest again while the colder one is in the window, so it is thrown away for good. That keeps the deque increasing, and its front is the minimum.',
   'O(n) time, O(k) space.',
   'from collections import deque\ndef coldest_hours(a, k):\n    dq, out = deque(), []\n    for i, x in enumerate(a):\n        while dq and a[dq[-1]] >= x:\n            dq.pop()\n        dq.append(i)\n        if dq[0] <= i - k:\n            dq.popleft()\n        if i >= k - 1:\n            out.append(a[dq[0]])\n    return out',
   'function coldestHours(a, k) {\n  const dq = [], out = []; let head = 0;\n  for (let i = 0; i < a.length; i++) {\n    while (dq.length > head && a[dq[dq.length - 1]] >= a[i]) dq.pop();\n    dq.push(i);\n    if (dq[head] <= i - k) head++;\n    if (i >= k - 1) out.push(a[dq[head]]);\n  }\n  return out;\n}',
   'static int[] coldestHours(int[] a, int k) {\n    Deque<Integer> dq = new ArrayDeque<>();\n    int[] out = new int[a.length - k + 1];\n    for (int i = 0; i < a.length; i++) {\n        while (!dq.isEmpty() && a[dq.peekLast()] >= a[i]) dq.pollLast();\n        dq.offerLast(i);\n        if (dq.peekFirst() <= i - k) dq.pollFirst();\n        if (i >= k - 1) out[i - k + 1] = a[dq.peekFirst()];\n    }\n    return out;\n}'),
 Q('mq2', 'Steadiest stretch of the signal', 'Medium',
   'A radio engineer wants the longest run of consecutive readings where the strongest and weakest reading differ by at most limit.',
   'Return the length of the longest contiguous subarray with max − min ≤ limit.',
   ['int[]', 'int'], 'int',
   [[[[8, 2, 4, 7], 4], 2], [[[10, 1, 2, 4, 7, 2], 5], 4], [[[4, 2, 2, 2, 4, 4, 2, 2], 0], 3], [[[1], 0], 1], [[[1, 5, 6, 7, 8, 10, 6, 5, 6], 4], 5]],
   ['A variable sliding window: grow on the right, shrink on the left while max − min > limit.', 'You need the window\'s max AND min quickly: keep two deques, one decreasing (max) and one increasing (min).', 'When shrinking, if the left index is at the front of a deque, pop it from that front.'],
   'Two monotonic deques give the current max and min in O(1). The window only moves forward, and every index enters and leaves each deque once, so the whole scan is O(n).',
   'O(n) time, O(n) space.',
   'from collections import deque\ndef steady_stretch(a, limit):\n    mx, mn = deque(), deque()\n    left = best = 0\n    for i, x in enumerate(a):\n        while mx and a[mx[-1]] <= x:\n            mx.pop()\n        mx.append(i)\n        while mn and a[mn[-1]] >= x:\n            mn.pop()\n        mn.append(i)\n        while a[mx[0]] - a[mn[0]] > limit:\n            if mx[0] == left:\n                mx.popleft()\n            if mn[0] == left:\n                mn.popleft()\n            left += 1\n        best = max(best, i - left + 1)\n    return best',
   'function steadyStretch(a, limit) {\n  const mx = [], mn = []; let hx = 0, hn = 0, left = 0, best = 0;\n  for (let i = 0; i < a.length; i++) {\n    while (mx.length > hx && a[mx[mx.length - 1]] <= a[i]) mx.pop();\n    mx.push(i);\n    while (mn.length > hn && a[mn[mn.length - 1]] >= a[i]) mn.pop();\n    mn.push(i);\n    while (a[mx[hx]] - a[mn[hn]] > limit) {\n      if (mx[hx] === left) hx++;\n      if (mn[hn] === left) hn++;\n      left++;\n    }\n    best = Math.max(best, i - left + 1);\n  }\n  return best;\n}',
   'static int steadyStretch(int[] a, int limit) {\n    Deque<Integer> mx = new ArrayDeque<>(), mn = new ArrayDeque<>();\n    int left = 0, best = 0;\n    for (int i = 0; i < a.length; i++) {\n        while (!mx.isEmpty() && a[mx.peekLast()] <= a[i]) mx.pollLast();\n        mx.offerLast(i);\n        while (!mn.isEmpty() && a[mn.peekLast()] >= a[i]) mn.pollLast();\n        mn.offerLast(i);\n        while (a[mx.peekFirst()] - a[mn.peekFirst()] > limit) {\n            if (mx.peekFirst() == left) mx.pollFirst();\n            if (mn.peekFirst() == left) mn.pollFirst();\n            left++;\n        }\n        best = Math.max(best, i - left + 1);\n    }\n    return best;\n}'),
 Q('mq3', 'Shortest burst despite refunds', 'Hard',
   'A shop\'s hourly takings include refunds (negative numbers). The owner wants the shortest run of consecutive hours whose total reaches at least k.',
   'Return the length of the shortest non-empty subarray with sum ≥ k, or −1. Values can be negative.',
   ['int[]', 'int'], 'int',
   [[[[1], 1], 1], [[[1, 2], 4], -1], [[[2, -1, 2], 3], 3], [[[84, -37, 32, 40, 95], 167], 3], [[[-28, 81, -20, 28, -29], 89], 3], [[[1, 1, 1, 1], 10], -1]],
   ['Negatives break the normal sliding window. Use prefix sums: sum(i..j) = P[j+1] − P[i].', 'Keep a deque of prefix indexes with INCREASING prefix values. While P[j] − P[front] ≥ k, record j − front and pop the front.', 'Before pushing j, pop the back while P[back] ≥ P[j]: a later, smaller prefix is always a better start.'],
   'Each prefix index is a possible start. A start whose prefix is larger than a later one is useless (the later one gives a bigger sum and a shorter length), so the deque stays increasing. Once a start has been used to reach k, it can never give a shorter answer later, so it is popped.',
   'O(n) time, O(n) space.',
   'from collections import deque\ndef shortest_burst(a, k):\n    p = [0]\n    for x in a:\n        p.append(p[-1] + x)\n    dq, best = deque(), len(a) + 1\n    for j in range(len(p)):\n        while dq and p[j] - p[dq[0]] >= k:\n            best = min(best, j - dq.popleft())\n        while dq and p[dq[-1]] >= p[j]:\n            dq.pop()\n        dq.append(j)\n    return best if best <= len(a) else -1',
   'function shortestBurst(a, k) {\n  const p = [0];\n  for (const x of a) p.push(p[p.length - 1] + x);\n  const dq = []; let head = 0, best = a.length + 1;\n  for (let j = 0; j < p.length; j++) {\n    while (dq.length > head && p[j] - p[dq[head]] >= k) best = Math.min(best, j - dq[head++]);\n    while (dq.length > head && p[dq[dq.length - 1]] >= p[j]) dq.pop();\n    dq.push(j);\n  }\n  return best <= a.length ? best : -1;\n}',
   'static int shortestBurst(int[] a, int k) {\n    long[] p = new long[a.length + 1];\n    for (int i = 0; i < a.length; i++) p[i + 1] = p[i] + a[i];\n    Deque<Integer> dq = new ArrayDeque<>();\n    int best = a.length + 1;\n    for (int j = 0; j < p.length; j++) {\n        while (!dq.isEmpty() && p[j] - p[dq.peekFirst()] >= k) best = Math.min(best, j - dq.pollFirst());\n        while (!dq.isEmpty() && p[dq.peekLast()] >= p[j]) dq.pollLast();\n        dq.offerLast(j);\n    }\n    return best <= a.length ? best : -1;\n}'),
 Q('mq4', 'Stepping stones with the best score', 'Medium',
   'Gargey crosses a river on numbered stones, each with a score (some negative). From stone i he can jump to any of the next k stones. He starts on the first stone and must end on the last.',
   'Return the maximum total score of a path from index 0 to index n − 1, jumping 1..k steps each time.',
   ['int[]', 'int'], 'int',
   [[[[1, -1, -2, 4, -7, 3], 2], 7], [[[10, -5, -2, 4, 0, 3], 3], 17], [[[1, -5, -20, 4, -1, 3, -6, -3], 2], 0], [[[5], 1], 5], [[[3, -10, -10, 4], 1], -13]],
   ['DP: best[i] = a[i] + max(best[i−k .. i−1]).', 'That "max of the last k values" is a sliding window maximum over best[].', 'Keep a decreasing deque of indexes of best[]; the front is the best previous stone.'],
   'Without the deque, each stone scans k earlier stones: O(nk). The monotonic deque keeps the best of the last k results at its front, so each stone costs O(1) on average.',
   'O(n) time, O(k) space.',
   'from collections import deque\ndef best_crossing(a, k):\n    best = [0] * len(a)\n    best[0] = a[0]\n    dq = deque([0])\n    for i in range(1, len(a)):\n        if dq[0] < i - k:\n            dq.popleft()\n        best[i] = a[i] + best[dq[0]]\n        while dq and best[dq[-1]] <= best[i]:\n            dq.pop()\n        dq.append(i)\n    return best[-1]',
   'function bestCrossing(a, k) {\n  const best = new Array(a.length).fill(0); best[0] = a[0];\n  const dq = [0]; let head = 0;\n  for (let i = 1; i < a.length; i++) {\n    if (dq[head] < i - k) head++;\n    best[i] = a[i] + best[dq[head]];\n    while (dq.length > head && best[dq[dq.length - 1]] <= best[i]) dq.pop();\n    dq.push(i);\n  }\n  return best[a.length - 1];\n}',
   'static int bestCrossing(int[] a, int k) {\n    int[] best = new int[a.length];\n    best[0] = a[0];\n    Deque<Integer> dq = new ArrayDeque<>();\n    dq.offerLast(0);\n    for (int i = 1; i < a.length; i++) {\n        if (dq.peekFirst() < i - k) dq.pollFirst();\n        best[i] = a[i] + best[dq.peekFirst()];\n        while (!dq.isEmpty() && best[dq.peekLast()] <= best[i]) dq.pollLast();\n        dq.offerLast(i);\n    }\n    return best[a.length - 1];\n}'),
 ]),
# =====================================================================================================
PAT('th', 'Two heaps (running median)', '⚖️', 'Heaps',
 'Split the numbers into two halves: a MAX-heap holding the smaller half and a MIN-heap holding the larger half. Keep their sizes equal (or the small half one bigger). The middle of the data is then always at the top of one or both heaps, in O(log n) per number.',
 'Two teams for tug of war: the strongest of the weak team and the weakest of the strong team stand right at the middle line.',
 ['"median of a data stream"', '"median of every window"', 'pick the best affordable option again and again (projects, capital)', '"the smallest value ≥ x" for many queries'],
 [('Max-heap', 'Gives the LARGEST item first. In Python: push −x into heapq.'),
  ('Min-heap', 'Gives the SMALLEST item first.'),
  ('Balance', 'After each insert, move one top across so the sizes differ by at most one.'),
  ('Median', 'Odd count: top of the bigger half. Even: average of both tops.')],
 ['Push the new number into the small half (max-heap) if it is ≤ its top, else into the large half.', 'Rebalance: if small has 2 more, move its top to large; if large is bigger, move its top to small.', 'Median = top of small (odd), or (top small + top large) / 2 (even).'],
 'O(log n) per insert, O(1) to read the median, O(n) space.',
 [('Max-heap', 'heapq.heappush(lo, -x); -lo[0]', 'const lo = new Heap((a, b) => a > b);', 'PriorityQueue<Integer> lo = new PriorityQueue<>(Collections.reverseOrder());'),
  ('Min-heap', 'heapq.heappush(hi, x); hi[0]', 'const hi = new Heap((a, b) => a < b);', 'PriorityQueue<Integer> hi = new PriorityQueue<>();'),
  ('Move a top across', 'heapq.heappush(hi, -heapq.heappop(lo))', 'hi.push(lo.pop());', 'hi.add(lo.poll());'),
  ('Sizes', 'len(lo), len(hi)', 'lo.size, hi.size', 'lo.size(), hi.size()')],
 ('''import heapq
def running_medians(nums):
    lo, hi, out = [], [], []                 # lo: max-heap (negated), hi: min-heap
    for x in nums:
        if not lo or x <= -lo[0]:
            heapq.heappush(lo, -x)
        else:
            heapq.heappush(hi, x)
        if len(lo) > len(hi) + 1:
            heapq.heappush(hi, -heapq.heappop(lo))
        elif len(hi) > len(lo):
            heapq.heappush(lo, -heapq.heappop(hi))
        out.append(-lo[0] if len(lo) > len(hi) else (-lo[0] + hi[0]) / 2)
    return out''',
  H + '''function runningMedians(nums) {
  const lo = new Heap((a, b) => a > b), hi = new Heap((a, b) => a < b), out = [];
  for (const x of nums) {
    if (!lo.size || x <= lo.peek()) lo.push(x); else hi.push(x);
    if (lo.size > hi.size + 1) hi.push(lo.pop());
    else if (hi.size > lo.size) lo.push(hi.pop());
    out.push(lo.size > hi.size ? lo.peek() : (lo.peek() + hi.peek()) / 2);
  }
  return out;
}''',
  '''static double[] runningMedians(int[] nums) {
    PriorityQueue<Integer> lo = new PriorityQueue<>(Collections.reverseOrder()), hi = new PriorityQueue<>();
    double[] out = new double[nums.length];
    for (int i = 0; i < nums.length; i++) {
        int x = nums[i];
        if (lo.isEmpty() || x <= lo.peek()) lo.add(x); else hi.add(x);
        if (lo.size() > hi.size() + 1) hi.add(lo.poll());
        else if (hi.size() > lo.size()) lo.add(hi.poll());
        out[i] = lo.size() > hi.size() ? lo.peek() : (lo.peek() + (double) hi.peek()) / 2;
    }
    return out;
}'''),
 ['Forgetting that Python\'s heapq is a MIN-heap: negate values for the max half.', 'Rebalancing before deciding which heap gets the new number, so the halves stop being "small" and "large".', 'Integer division for the even-count median.'],
 [
 Q('th1', 'Live median of queue times', 'Hard',
   'A ticket counter shows the median waiting time after every customer, so the manager can see the "typical" wait in real time.',
   'Return the median after each number arrives, as text: whole numbers like "5", halves like "1.5" (the values are non-negative).',
   ['int[]'], 'String[]',
   [[[[1, 2, 3]], ['1', '1.5', '2']], [[[5, 15, 1, 3]], ['5', '10', '5', '4']], [[[2]], ['2']], [[[6, 10, 2, 6, 5, 0]], ['6', '8', '6', '6', '6', '5.5']], [[[0, 0, 1]], ['0', '0', '0']]],
   ['Two heaps: a max-heap for the smaller half, a min-heap for the larger half.', 'After each insert, rebalance so the small half has the same size or one more.', 'Median: top of the small half if the count is odd, else the average of both tops. Turn x into text: even sum → sum/2, odd sum → floor(sum/2) + ".5".'],
   'Sorting after every arrival would cost O(n log n) each time. The two heaps keep only what matters, the two middle values, at their tops, so each arrival costs O(log n).',
   'O(n log n) total, O(n) space.',
   'import heapq\ndef live_medians(nums):\n    lo, hi, out = [], [], []\n    for x in nums:\n        if not lo or x <= -lo[0]:\n            heapq.heappush(lo, -x)\n        else:\n            heapq.heappush(hi, x)\n        if len(lo) > len(hi) + 1:\n            heapq.heappush(hi, -heapq.heappop(lo))\n        elif len(hi) > len(lo):\n            heapq.heappush(lo, -heapq.heappop(hi))\n        s = -lo[0] * 2 if len(lo) > len(hi) else -lo[0] + hi[0]\n        out.append(str(s // 2) + (".5" if s % 2 else ""))\n    return out',
   H + 'function liveMedians(nums) {\n  const lo = new Heap((a, b) => a > b), hi = new Heap((a, b) => a < b), out = [];\n  for (const x of nums) {\n    if (!lo.size || x <= lo.peek()) lo.push(x); else hi.push(x);\n    if (lo.size > hi.size + 1) hi.push(lo.pop());\n    else if (hi.size > lo.size) lo.push(hi.pop());\n    const s = lo.size > hi.size ? lo.peek() * 2 : lo.peek() + hi.peek();\n    out.push(Math.floor(s / 2) + (s % 2 ? ".5" : ""));\n  }\n  return out;\n}',
   'static String[] liveMedians(int[] nums) {\n    PriorityQueue<Integer> lo = new PriorityQueue<>(Collections.reverseOrder()), hi = new PriorityQueue<>();\n    String[] out = new String[nums.length];\n    for (int i = 0; i < nums.length; i++) {\n        int x = nums[i];\n        if (lo.isEmpty() || x <= lo.peek()) lo.add(x); else hi.add(x);\n        if (lo.size() > hi.size() + 1) hi.add(lo.poll());\n        else if (hi.size() > lo.size()) lo.add(hi.poll());\n        int s = lo.size() > hi.size() ? lo.peek() * 2 : lo.peek() + hi.peek();\n        out[i] = (s / 2) + (s % 2 != 0 ? ".5" : "");\n    }\n    return out;\n}'),
 Q('th2', 'Grow the studio with k projects', 'Hard',
   'A small game studio has w rupees. Each project needs at least capital[i] to start and adds profits[i] when done. The studio can finish at most k projects, one after another.',
   'Return the most capital the studio can have after finishing at most k projects.',
   ['int', 'int', 'int[]', 'int[]'], 'int',
   [[[2, 0, [1, 2, 3], [0, 1, 1]], 4], [[3, 0, [1, 2, 3], [0, 1, 2]], 6], [[1, 0, [1, 2], [1, 1]], 0], [[2, 1, [5, 1, 3], [2, 0, 1]], 9], [[5, 10, [1, 2], [0, 0]], 13]],
   ['Greedy: each time, among the projects you can afford right now, take the most profitable.', 'Sort projects by capital (or put them in a min-heap by capital). Move every affordable one into a MAX-heap by profit.', 'Pop the best profit, add it to w, repeat k times; stop early if nothing is affordable.'],
   'Two heaps play different roles here: one releases projects as they become affordable (smallest capital first), the other always gives the best affordable profit. Taking the best affordable project never hurts, because capital only grows.',
   'O(n log n) time, O(n) space.',
   'import heapq\ndef grow_studio(k, w, profits, capital):\n    order = sorted(range(len(profits)), key=lambda i: capital[i])\n    best, i = [], 0\n    for _ in range(k):\n        while i < len(order) and capital[order[i]] <= w:\n            heapq.heappush(best, -profits[order[i]])\n            i += 1\n        if not best:\n            break\n        w -= heapq.heappop(best)\n    return w',
   H + 'function growStudio(k, w, profits, capital) {\n  const order = profits.map((_, i) => i).sort((a, b) => capital[a] - capital[b]);\n  const best = new Heap((a, b) => a > b);\n  let i = 0;\n  for (let t = 0; t < k; t++) {\n    while (i < order.length && capital[order[i]] <= w) best.push(profits[order[i++]]);\n    if (!best.size) break;\n    w += best.pop();\n  }\n  return w;\n}',
   'static int growStudio(int k, int w, int[] profits, int[] capital) {\n    Integer[] order = new Integer[profits.length];\n    for (int i = 0; i < order.length; i++) order[i] = i;\n    Arrays.sort(order, (a, b) -> capital[a] - capital[b]);\n    PriorityQueue<Integer> best = new PriorityQueue<>(Collections.reverseOrder());\n    int i = 0;\n    for (int t = 0; t < k; t++) {\n        while (i < order.length && capital[order[i]] <= w) best.add(profits[order[i++]]);\n        if (best.isEmpty()) break;\n        w += best.poll();\n    }\n    return w;\n}'),
 Q('th3', 'Median of the last k readings', 'Hard',
   'A heart-rate monitor smooths its display by showing the median of the last k readings, updated as each new reading arrives.',
   'Return the median of every window of size k, as text ("3", "-1.5", "2.5").',
   ['int[]', 'int'], 'String[]',
   [[[[1, 3, -1, -3, 5, 3, 6, 7], 3], ['1', '-1', '-1', '3', '5', '6']], [[[1, 2, 3, 4], 2], ['1.5', '2.5', '3.5']], [[[5], 1], ['5']], [[[-1, -2], 2], ['-1.5']], [[[2, 2, 2, 2], 2], ['2', '2', '2']]],
   ['Two heaps again, but now numbers also LEAVE when they slide out of the window.', 'To remove x: it lives in the small half if x ≤ top of small, else in the large half. Remove it there, then rebalance.', 'Turn the median into text carefully for negative sums: sign + |s| / 2 + ".5" when s is odd.'],
   'The window\'s numbers stay split into a small half and a large half with balanced sizes, so the middle is at the tops. Removing a number from a heap here costs O(k) (simple and fine for interviews); a lazy-deletion map makes it O(log k).',
   'O(n·k) time with simple removal, O(k) space.',
   'import heapq\ndef window_medians(a, k):\n    lo, hi, out = [], [], []\n    def balance():\n        if len(lo) > len(hi) + 1:\n            heapq.heappush(hi, -heapq.heappop(lo))\n        elif len(hi) > len(lo):\n            heapq.heappush(lo, -heapq.heappop(hi))\n    def median():\n        s = -lo[0] * 2 if len(lo) > len(hi) else -lo[0] + hi[0]\n        return ("-" if s < 0 else "") + str(abs(s) // 2) + (".5" if s % 2 else "")\n    for i, x in enumerate(a):\n        if not lo or x <= -lo[0]:\n            heapq.heappush(lo, -x)\n        else:\n            heapq.heappush(hi, x)\n        balance()\n        if i >= k:\n            old = a[i - k]\n            if old <= -lo[0]:\n                lo.remove(-old)\n                heapq.heapify(lo)\n            else:\n                hi.remove(old)\n                heapq.heapify(hi)\n            balance()\n        if i >= k - 1:\n            out.append(median())\n    return out',
   H + 'function windowMedians(a, k) {\n  const lo = new Heap((x, y) => x > y), hi = new Heap((x, y) => x < y), out = [];\n  const balance = () => { if (lo.size > hi.size + 1) hi.push(lo.pop()); else if (hi.size > lo.size) lo.push(hi.pop()); };\n  const remove = (h, x) => { const rest = h.a.slice(); rest.splice(rest.indexOf(x), 1); h.a = []; for (const v of rest) h.push(v); };\n  const median = () => { const s = lo.size > hi.size ? lo.peek() * 2 : lo.peek() + hi.peek(); return (s < 0 ? "-" : "") + Math.floor(Math.abs(s) / 2) + (s % 2 ? ".5" : ""); };\n  for (let i = 0; i < a.length; i++) {\n    if (!lo.size || a[i] <= lo.peek()) lo.push(a[i]); else hi.push(a[i]);\n    balance();\n    if (i >= k) {\n      const old = a[i - k];\n      if (old <= lo.peek()) remove(lo, old); else remove(hi, old);\n      balance();\n    }\n    if (i >= k - 1) out.push(median());\n  }\n  return out;\n}',
   'static String[] windowMedians(int[] a, int k) {\n    PriorityQueue<Integer> lo = new PriorityQueue<>(Collections.reverseOrder()), hi = new PriorityQueue<>();\n    String[] out = new String[a.length - k + 1];\n    for (int i = 0; i < a.length; i++) {\n        if (lo.isEmpty() || a[i] <= lo.peek()) lo.add(a[i]); else hi.add(a[i]);\n        balance(lo, hi);\n        if (i >= k) {\n            int old = a[i - k];\n            if (old <= lo.peek()) lo.remove(old); else hi.remove(old);\n            balance(lo, hi);\n        }\n        if (i >= k - 1) {\n            long s = lo.size() > hi.size() ? 2L * lo.peek() : (long) lo.peek() + hi.peek();\n            out[i - k + 1] = (s < 0 ? "-" : "") + (Math.abs(s) / 2) + (s % 2 != 0 ? ".5" : "");\n        }\n    }\n    return out;\n}\nstatic void balance(PriorityQueue<Integer> lo, PriorityQueue<Integer> hi) {\n    if (lo.size() > hi.size() + 1) hi.add(lo.poll());\n    else if (hi.size() > lo.size()) lo.add(hi.poll());\n}'),
 Q('th4', 'Next free booking slot', 'Medium',
   'A co-working space has bookings [start, end]. For each booking, the receptionist wants the booking that starts soonest at or after it ends (starts are all different), so the room can be handed over.',
   'Return for each interval i the index of the interval with the smallest start ≥ end_i, or −1.',
   ['int[][]'], 'int[]',
   [[[[[1, 2]]], [-1]], [[[[3, 4], [2, 3], [1, 2]]], [-1, 0, 1]], [[[[1, 4], [2, 3], [3, 4]]], [-1, 2, -1]], [[[[2, 3], [3, 4], [5, 6]]], [1, 2, -1]], [[[[1, 10], [4, 5], [6, 9]]], [-1, 2, -1]]],
   ['Two max-heaps: one of (start, index), one of (end, index).', 'Take intervals from the largest end down. Pop starts while the NEXT start is still ≥ this end; the last one popped is the smallest such start.', 'Record its index, then push it back: it may also be the answer for the next (smaller) end.'],
   'Processing ends from largest to smallest means the valid starts (≥ end) only grow as we go. The max-heap of starts lets us walk down to the smallest start that is still ≥ the current end, and pushing it back keeps it available for smaller ends.',
   'O(n log n) time, O(n) space.',
   'import heapq\ndef next_slot(iv):\n    starts = [(-s, i) for i, (s, e) in enumerate(iv)]\n    ends = [(-e, i) for i, (s, e) in enumerate(iv)]\n    heapq.heapify(starts)\n    heapq.heapify(ends)\n    ans = [-1] * len(iv)\n    while ends:\n        e, i = heapq.heappop(ends)\n        e = -e\n        if starts and -starts[0][0] >= e:\n            top = heapq.heappop(starts)\n            while starts and -starts[0][0] >= e:\n                top = heapq.heappop(starts)\n            ans[i] = top[1]\n            heapq.heappush(starts, top)\n    return ans',
   H + 'function nextSlot(iv) {\n  const starts = new Heap((x, y) => x[0] > y[0]), ends = new Heap((x, y) => x[0] > y[0]);\n  iv.forEach(([s, e], i) => { starts.push([s, i]); ends.push([e, i]); });\n  const ans = new Array(iv.length).fill(-1);\n  while (ends.size) {\n    const [e, i] = ends.pop();\n    if (starts.size && starts.peek()[0] >= e) {\n      let top = starts.pop();\n      while (starts.size && starts.peek()[0] >= e) top = starts.pop();\n      ans[i] = top[1];\n      starts.push(top);\n    }\n  }\n  return ans;\n}',
   'static int[] nextSlot(int[][] iv) {\n    PriorityQueue<int[]> starts = new PriorityQueue<>((x, y) -> y[0] - x[0]), ends = new PriorityQueue<>((x, y) -> y[0] - x[0]);\n    for (int i = 0; i < iv.length; i++) { starts.add(new int[]{iv[i][0], i}); ends.add(new int[]{iv[i][1], i}); }\n    int[] ans = new int[iv.length];\n    Arrays.fill(ans, -1);\n    while (!ends.isEmpty()) {\n        int[] cur = ends.poll();\n        if (!starts.isEmpty() && starts.peek()[0] >= cur[0]) {\n            int[] top = starts.poll();\n            while (!starts.isEmpty() && starts.peek()[0] >= cur[0]) top = starts.poll();\n            ans[cur[1]] = top[1];\n            starts.add(top);\n        }\n    }\n    return ans;\n}'),
 ]),
# =====================================================================================================
PAT('dp3', 'Dynamic programming: the most-asked classics', '🏆', 'Recursion & DP',
 'Most interview DP problems are one of a few shapes: "count the ways", "best value with a rule about neighbours", or "best value with a state" (holding / not holding, last digit used…). Define dp[i] in one sentence, write how it comes from the last one or two states, set the first values, and fill the table left to right.',
 'Climbing a staircase while writing on each step "the best I could do to get here", so the next step only has to read the last few notes.',
 ['"number of ways to decode / reach / make"', '"cannot pick two neighbours" (also in a circle)', '"maximum product" (a negative can flip the best)', '"with a cooldown / a fee / at most k transactions"', '"assign + or − to reach a target"'],
 [('State', 'What dp[i] means, in one sentence. Get this right and the rest follows.'),
  ('Transition', 'How dp[i] is built from earlier states.'),
  ('Base case', 'The first value(s) you know without any work.'),
  ('Rolling variables', 'When dp[i] only needs the last 1–2 values, keep 2 variables instead of a table.')],
 ['Say what dp[i] means.', 'Write the transition from smaller i.', 'Set the base cases.', 'Fill left to right (or loop over a target for "count the ways").', 'Shrink to rolling variables if only the last few states are used.'],
 'Usually O(n) or O(n · target) time; O(1) to O(target) space.',
 [('Table', 'dp = [0] * (n + 1)', 'const dp = new Array(n + 1).fill(0);', 'int[] dp = new int[n + 1];'),
  ('Rolling pair', 'a, b = b, max(b, a + x)', '[a, b] = [b, Math.max(b, a + x)];', 'int t = Math.max(b, a + x); a = b; b = t;'),
  ('Count ways to a target', 'for t in range(1, T + 1): for x in nums: ...', 'for (let t = 1; t <= T; t++) for (const x of nums) ...', 'for (int t = 1; t <= T; t++) for (int x : nums) ...')],
 ('''def house_robber(a):
    take, skip = 0, 0                      # best so far if we robbed / skipped the last house
    for x in a:
        take, skip = skip + x, max(take, skip)
    return max(take, skip)''',
  '''function houseRobber(a) {
  let take = 0, skip = 0;
  for (const x of a) [take, skip] = [skip + x, Math.max(take, skip)];
  return Math.max(take, skip);
}''',
  '''static int houseRobber(int[] a) {
    int take = 0, skip = 0;
    for (int x : a) { int t = skip + x; skip = Math.max(take, skip); take = t; }
    return Math.max(take, skip);
}'''),
 ['Not deciding what dp[i] means before writing code.', 'Off-by-one between "first i items" and "item i".', 'For "count orderings" loop the target outside the items; for "count combinations" loop the items outside.'],
 [
 Q('dp3a', 'Decode the secret SMS', 'Medium',
   'An old pager encodes letters as numbers: A = 1 … Z = 26. A message arrives as a string of digits with no spaces.',
   'Return the number of ways to decode s ("06" is not valid; "0" alone decodes to nothing).',
   ['String'], 'int',
   [[['12'], 2], [['226'], 3], [['06'], 0], [['11106'], 2], [['10'], 1], [['2101'], 1]],
   ['dp[i] = ways to decode the first i characters.', 'One digit: if s[i−1] is not "0", add dp[i−1]. Two digits: if s[i−2..i−1] is 10..26, add dp[i−2].', 'dp[0] = 1 (the empty prefix). Keep just two variables.'],
   'Each position either ends a 1-digit code or a 2-digit code, so the ways to reach it are the sum of the ways to reach the two positions before it, when those codes are valid. Zeros are the trap: "0" alone is never a letter.',
   'O(n) time, O(1) space.',
   'def decode_ways(s):\n    prev, cur = 1, 1 if s[0] != "0" else 0\n    for i in range(2, len(s) + 1):\n        nxt = 0\n        if s[i - 1] != "0":\n            nxt += cur\n        if 10 <= int(s[i - 2:i]) <= 26:\n            nxt += prev\n        prev, cur = cur, nxt\n    return cur',
   'function decodeWays(s) {\n  let prev = 1, cur = s[0] !== "0" ? 1 : 0;\n  for (let i = 2; i <= s.length; i++) {\n    let nxt = 0;\n    if (s[i - 1] !== "0") nxt += cur;\n    const two = Number(s.slice(i - 2, i));\n    if (two >= 10 && two <= 26) nxt += prev;\n    [prev, cur] = [cur, nxt];\n  }\n  return cur;\n}',
   'static int decodeWays(String s) {\n    int prev = 1, cur = s.charAt(0) != \'0\' ? 1 : 0;\n    for (int i = 2; i <= s.length(); i++) {\n        int nxt = 0;\n        if (s.charAt(i - 1) != \'0\') nxt += cur;\n        int two = Integer.parseInt(s.substring(i - 2, i));\n        if (two >= 10 && two <= 26) nxt += prev;\n        prev = cur;\n        cur = nxt;\n    }\n    return cur;\n}'),
 Q('dp3b', 'Houses on a ring road', 'Medium',
   'Festival stalls are arranged in a circle, so the first and last stalls are neighbours. You cannot collect from two neighbouring stalls.',
   'Return the most you can collect from houses in a circle without taking two adjacent ones.',
   ['int[]'], 'int',
   [[[[2, 3, 2]], 3], [[[1, 2, 3, 1]], 4], [[[1, 2, 3]], 3], [[[5]], 5], [[[200, 3, 140, 20, 10]], 340]],
   ['The circle only adds one rule: the first and last cannot both be taken.', 'So solve the straight-line problem twice: without the last house, and without the first.', 'Answer = max of the two (a single house is a special case).'],
   'Any valid plan skips the first house or skips the last house (or both). Each of those is the ordinary straight-line house robber, so two linear passes cover every possibility.',
   'O(n) time, O(1) space.',
   'def ring_road(a):\n    if len(a) == 1:\n        return a[0]\n    def line(b):\n        take = skip = 0\n        for x in b:\n            take, skip = skip + x, max(take, skip)\n        return max(take, skip)\n    return max(line(a[:-1]), line(a[1:]))',
   'function ringRoad(a) {\n  if (a.length === 1) return a[0];\n  const line = b => { let take = 0, skip = 0; for (const x of b) [take, skip] = [skip + x, Math.max(take, skip)]; return Math.max(take, skip); };\n  return Math.max(line(a.slice(0, -1)), line(a.slice(1)));\n}',
   'static int ringRoad(int[] a) {\n    if (a.length == 1) return a[0];\n    return Math.max(line(a, 0, a.length - 2), line(a, 1, a.length - 1));\n}\nstatic int line(int[] a, int lo, int hi) {\n    int take = 0, skip = 0;\n    for (int i = lo; i <= hi; i++) { int t = skip + a[i]; skip = Math.max(take, skip); take = t; }\n    return Math.max(take, skip);\n}'),
 Q('dp3c', 'Best product streak', 'Medium',
   'A trader multiplies daily growth factors (some negative after a crash). He wants the run of consecutive days with the largest product.',
   'Return the largest product of a non-empty contiguous subarray.',
   ['int[]'], 'int',
   [[[[2, 3, -2, 4]], 6], [[[-2, 0, -1]], 0], [[[-2, 3, -4]], 24], [[[-2]], -2], [[[0, 2]], 2], [[[-1, -2, -3, 0]], 6]],
   ['Like Kadane, but a negative number turns the smallest product into the largest.', 'Track both the max and the min product of a run ending here.', 'For each x: new max = max(x, x·max, x·min); new min = min(x, x·max, x·min).'],
   'The best run ending at i is either x alone, or x stuck onto the best or worst run ending at i − 1 (the worst one wins when x is negative). Keeping both extremes makes one pass enough.',
   'O(n) time, O(1) space.',
   'def best_product(a):\n    hi = lo = best = a[0]\n    for x in a[1:]:\n        hi, lo = max(x, x * hi, x * lo), min(x, x * hi, x * lo)\n        best = max(best, hi)\n    return best',
   'function bestProduct(a) {\n  let hi = a[0], lo = a[0], best = a[0];\n  for (let i = 1; i < a.length; i++) {\n    const x = a[i];\n    [hi, lo] = [Math.max(x, x * hi, x * lo), Math.min(x, x * hi, x * lo)];\n    best = Math.max(best, hi);\n  }\n  return best;\n}',
   'static int bestProduct(int[] a) {\n    int hi = a[0], lo = a[0], best = a[0];\n    for (int i = 1; i < a.length; i++) {\n        int x = a[i];\n        int h = Math.max(x, Math.max(x * hi, x * lo));\n        lo = Math.min(x, Math.min(x * hi, x * lo));\n        hi = h;\n        best = Math.max(best, hi);\n    }\n    return best;\n}'),
 Q('dp3d', 'Ordered ways to reach the score', 'Medium',
   'In a quiz game you can earn points in steps of the given sizes, in any order. Different orders count as different ways.',
   'Return the number of ordered sequences of numbers from nums (reuse allowed) that add up to target.',
   ['int[]', 'int'], 'int',
   [[[[1, 2, 3], 4], 7], [[[9], 3], 0], [[[1], 5], 1], [[[2, 3], 7], 3], [[[1, 2], 5], 8]],
   ['dp[t] = number of ordered ways to make t.', 'The last number used can be any x ≤ t: dp[t] = sum of dp[t − x].', 'dp[0] = 1. Loop t on the OUTSIDE so different orders are counted separately.'],
   'Because the loop is over totals first, each total looks at every possible last step, and sequences that differ only in order land in different branches, so they are all counted.',
   'O(target · len(nums)) time, O(target) space.',
   'def ordered_ways(nums, target):\n    dp = [1] + [0] * target\n    for t in range(1, target + 1):\n        for x in nums:\n            if x <= t:\n                dp[t] += dp[t - x]\n    return dp[target]',
   'function orderedWays(nums, target) {\n  const dp = new Array(target + 1).fill(0); dp[0] = 1;\n  for (let t = 1; t <= target; t++) for (const x of nums) if (x <= t) dp[t] += dp[t - x];\n  return dp[target];\n}',
   'static int orderedWays(int[] nums, int target) {\n    int[] dp = new int[target + 1];\n    dp[0] = 1;\n    for (int t = 1; t <= target; t++) for (int x : nums) if (x <= t) dp[t] += dp[t - x];\n    return dp[target];\n}'),
 Q('dp3e', 'Cheapest climb to the roof', 'Easy',
   'Each step of a staircase charges a toll cost[i] when you step on it. You may start on step 0 or step 1 and climb 1 or 2 steps at a time to get past the top.',
   'Return the minimum total cost to reach the top (just past the last step).',
   ['int[]'], 'int',
   [[[[10, 15, 20]], 15], [[[1, 100, 1, 1, 1, 100, 1, 1, 100, 1]], 6], [[[0, 0]], 0], [[[5, 10]], 5], [[[0, 1, 2, 2]], 2]],
   ['dp[i] = cheapest cost to stand at step i (before paying it).', 'dp[i] = min(dp[i−1] + cost[i−1], dp[i−2] + cost[i−2]).', 'dp[0] = dp[1] = 0; the answer is dp[n].'],
   'You can arrive at any step from one or two steps below, paying the toll of the step you left. Two rolling values are enough.',
   'O(n) time, O(1) space.',
   'def cheapest_climb(cost):\n    a = b = 0\n    for i in range(2, len(cost) + 1):\n        a, b = b, min(b + cost[i - 1], a + cost[i - 2])\n    return b',
   'function cheapestClimb(cost) {\n  let a = 0, b = 0;\n  for (let i = 2; i <= cost.length; i++) [a, b] = [b, Math.min(b + cost[i - 1], a + cost[i - 2])];\n  return b;\n}',
   'static int cheapestClimb(int[] cost) {\n    int a = 0, b = 0;\n    for (int i = 2; i <= cost.length; i++) { int t = Math.min(b + cost[i - 1], a + cost[i - 2]); a = b; b = t; }\n    return b;\n}'),
 Q('dp3f', 'Trading with a cooling-off day', 'Medium',
   'A trading app makes you wait one day after selling before you can buy again. You can hold at most one share at a time but trade as often as you like.',
   'Return the maximum profit with a one-day cooldown after every sale.',
   ['int[]'], 'int',
   [[[[1, 2, 3, 0, 2]], 3], [[[1]], 0], [[[2, 1]], 0], [[[1, 2, 4]], 3], [[[6, 1, 3, 2, 4, 7]], 6]],
   ['Three states per day: holding a share, just sold (cooling), and free (not holding, can buy).', 'hold = max(hold, free − p); sold = hold + p; free = max(free, sold of yesterday).', 'Start: hold = −∞, sold = 0, free = 0. Answer: max(sold, free).'],
   'A small state machine replaces guessing which days to trade. Each day every state is updated from yesterday\'s states only, so one pass with three variables is enough.',
   'O(n) time, O(1) space.',
   'def cooldown_profit(prices):\n    hold, sold, free = float("-inf"), 0, 0\n    for p in prices:\n        hold, sold, free = max(hold, free - p), hold + p, max(free, sold)\n    return max(sold, free)',
   'function cooldownProfit(prices) {\n  let hold = -Infinity, sold = 0, free = 0;\n  for (const p of prices) [hold, sold, free] = [Math.max(hold, free - p), hold + p, Math.max(free, sold)];\n  return Math.max(sold, free);\n}',
   'static int cooldownProfit(int[] prices) {\n    int hold = Integer.MIN_VALUE / 2, sold = 0, free = 0;\n    for (int p : prices) {\n        int h = Math.max(hold, free - p), s = hold + p, f = Math.max(free, sold);\n        hold = h; sold = s; free = f;\n    }\n    return Math.max(sold, free);\n}'),
 Q('dp3g', 'Plus or minus to hit the target', 'Medium',
   'A maths puzzle: put a + or − in front of every number so the total equals the target.',
   'Return the number of sign assignments that make the sum equal target.',
   ['int[]', 'int'], 'int',
   [[[[1, 1, 1, 1, 1], 3], 5], [[[1], 1], 1], [[[1], 2], 0], [[[1, 2, 1], 0], 2], [[[0, 0, 1], 1], 4]],
   ['If P is the plus-group sum: P − (total − P) = target, so P = (total + target) / 2.', 'If that is not a whole number (or target is out of range), the answer is 0.', 'Now count subsets with sum P (0/1 knapsack counting): loop numbers outside, sums from high to low.'],
   'Turning signs into "pick a subset for the plus side" changes an exponential search into a subset-sum count. Looping sums downwards makes sure each number is used at most once.',
   'O(n · P) time, O(P) space.',
   'def sign_ways(nums, target):\n    total = sum(nums)\n    if abs(target) > total or (total + target) % 2:\n        return 0\n    p = (total + target) // 2\n    dp = [1] + [0] * p\n    for x in nums:\n        for s in range(p, x - 1, -1):\n            dp[s] += dp[s - x]\n    return dp[p]',
   'function signWays(nums, target) {\n  const total = nums.reduce((s, x) => s + x, 0);\n  if (Math.abs(target) > total || (total + target) % 2) return 0;\n  const p = (total + target) / 2, dp = new Array(p + 1).fill(0); dp[0] = 1;\n  for (const x of nums) for (let s = p; s >= x; s--) dp[s] += dp[s - x];\n  return dp[p];\n}',
   'static int signWays(int[] nums, int target) {\n    int total = 0;\n    for (int x : nums) total += x;\n    if (Math.abs(target) > total || (total + target) % 2 != 0) return 0;\n    int p = (total + target) / 2;\n    int[] dp = new int[p + 1];\n    dp[0] = 1;\n    for (int x : nums) for (int s = p; s >= x; s--) dp[s] += dp[s - x];\n    return dp[p];\n}'),
 ]),
# =====================================================================================================
PAT('bt2', 'Backtracking: the most-asked classics', '🧬', 'Recursion & DP',
 'Build the answer one choice at a time; when a partial answer breaks a rule, undo the last choice and try the next one. For duplicates, sort first and skip a value equal to the one just tried at the same depth.',
 'Trying keys on a ring: pick one, and if the lock doesn\'t turn, take it out and try the next, never trying the same-shaped key twice.',
 ['"all combinations / all ways / every valid string"', '"no duplicate combinations" (input has repeats)', '"each number used once"', '"split the string into pieces that are all palindromes"'],
 [('Path', 'The choices made so far (a list or a string being built).'),
  ('Choose, explore, un-choose', 'Append, recurse, then pop: the heart of backtracking.'),
  ('Prune', 'Stop a branch early when it can no longer lead to an answer.'),
  ('Skip duplicates', 'After sorting: at the same depth, skip a value equal to the previous one.')],
 ['Write a helper dfs(start, path, ...).', 'If path is a full answer, save a COPY.', 'For each choice from start: skip duplicates/invalid ones, append, recurse, pop.', 'Prune as early as possible (sum too big, too many open brackets...).'],
 'Exponential in the worst case (it lists every answer); pruning keeps it practical.',
 [('Save a copy', 'out.append(path[:])', 'out.push([...path]);', 'out.add(new ArrayList<>(path));'),
  ('Choose / un-choose', 'path.append(x); dfs(...); path.pop()', 'path.push(x); dfs(...); path.pop();', 'path.add(x); dfs(...); path.remove(path.size() - 1);'),
  ('Skip a duplicate', 'if i > start and a[i] == a[i - 1]: continue', 'if (i > start && a[i] === a[i - 1]) continue;', 'if (i > start && a[i] == a[i - 1]) continue;')],
 ('''def subsets_no_dups(a):
    a.sort()
    out, path = [], []
    def dfs(start):
        out.append(path[:])
        for i in range(start, len(a)):
            if i > start and a[i] == a[i - 1]:    # same value at the same depth
                continue
            path.append(a[i])
            dfs(i + 1)
            path.pop()
    dfs(0)
    return out''',
  '''function subsetsNoDups(a) {
  a = [...a].sort((x, y) => x - y);
  const out = [], path = [];
  const dfs = start => {
    out.push([...path]);
    for (let i = start; i < a.length; i++) {
      if (i > start && a[i] === a[i - 1]) continue;
      path.push(a[i]); dfs(i + 1); path.pop();
    }
  };
  dfs(0);
  return out;
}''',
  '''static List<List<Integer>> subsetsNoDups(int[] a) {
    int[] b = a.clone(); Arrays.sort(b);
    List<List<Integer>> out = new ArrayList<>();
    dfs(b, 0, new ArrayList<>(), out);
    return out;
}
static void dfs(int[] a, int start, List<Integer> path, List<List<Integer>> out) {
    out.add(new ArrayList<>(path));
    for (int i = start; i < a.length; i++) {
        if (i > start && a[i] == a[i - 1]) continue;
        path.add(a[i]); dfs(a, i + 1, path, out); path.remove(path.size() - 1);
    }
}'''),
 ['Saving path itself instead of a copy (every saved answer then changes).', 'Skipping duplicates with i > 0 instead of i > start (that loses valid answers like [2, 2]).', 'Forgetting to sort before skipping duplicates.'],
 [
 Q('bt2a', 'Words from an old phone keypad', 'Medium',
   'On an old phone keypad, 2 = abc, 3 = def, 4 = ghi, 5 = jkl, 6 = mno, 7 = pqrs, 8 = tuv, 9 = wxyz. A user types digits and wants every letter combination.',
   'Return all letter combinations for the digits 2–9 (any order). Empty input gives [].',
   ['String'], 'List<String>',
   [[['23'], ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']], [[''], []], [['2'], ['a', 'b', 'c']], [['79'], ['pw', 'px', 'py', 'pz', 'qw', 'qx', 'qy', 'qz', 'rw', 'rx', 'ry', 'rz', 'sw', 'sx', 'sy', 'sz']]],
   ['One digit = one level of choices; the letters of that digit are the options.', 'dfs(i, path): if i == len(digits), save path; else for each letter of digits[i], recurse with path + letter.', 'Handle the empty string first (no combinations).'],
   'The number of answers is the product of the option counts, and backtracking visits each exactly once. Strings are immutable, so path + letter needs no un-choose step.',
   'O(4ⁿ · n) time, O(n) recursion depth.',
   'def keypad_words(digits):\n    if not digits:\n        return []\n    keys = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}\n    out = []\n    def dfs(i, path):\n        if i == len(digits):\n            out.append(path)\n            return\n        for ch in keys[digits[i]]:\n            dfs(i + 1, path + ch)\n    dfs(0, "")\n    return out',
   'function keypadWords(digits) {\n  if (!digits) return [];\n  const keys = { 2: "abc", 3: "def", 4: "ghi", 5: "jkl", 6: "mno", 7: "pqrs", 8: "tuv", 9: "wxyz" }, out = [];\n  const dfs = (i, path) => {\n    if (i === digits.length) { out.push(path); return; }\n    for (const ch of keys[digits[i]]) dfs(i + 1, path + ch);\n  };\n  dfs(0, "");\n  return out;\n}',
   'static List<String> keypadWords(String digits) {\n    List<String> out = new ArrayList<>();\n    if (digits.isEmpty()) return out;\n    String[] keys = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};\n    dfs(digits, 0, "", keys, out);\n    return out;\n}\nstatic void dfs(String d, int i, String path, String[] keys, List<String> out) {\n    if (i == d.length()) { out.add(path); return; }\n    for (char ch : keys[d.charAt(i) - \'0\'].toCharArray()) dfs(d, i + 1, path + ch, keys, out);\n}'),
 Q('bt2b', 'Every balanced bracket design', 'Medium',
   'A designer wants every way to arrange n pairs of brackets so they are all properly matched, for a decorative border.',
   'Return all strings of n pairs of well-formed parentheses (any order).',
   ['int'], 'List<String>',
   [[[1], ['()']], [[2], ['(())', '()()']], [[3], ['((()))', '(()())', '(())()', '()(())', '()()()']]],
   ['Build the string left to right, tracking how many "(" and ")" are used.', 'You may add "(" if open < n; you may add ")" only if close < open.', 'When the length is 2n, save it.'],
   'The two rules keep every partial string valid, so no invalid string is ever built and nothing has to be checked at the end. The count is the Catalan number.',
   'O(4ⁿ / √n) answers, each O(n) to build.',
   'def bracket_designs(n):\n    out = []\n    def dfs(path, op, cl):\n        if len(path) == 2 * n:\n            out.append(path)\n            return\n        if op < n:\n            dfs(path + "(", op + 1, cl)\n        if cl < op:\n            dfs(path + ")", op, cl + 1)\n    dfs("", 0, 0)\n    return out',
   'function bracketDesigns(n) {\n  const out = [];\n  const dfs = (path, op, cl) => {\n    if (path.length === 2 * n) { out.push(path); return; }\n    if (op < n) dfs(path + "(", op + 1, cl);\n    if (cl < op) dfs(path + ")", op, cl + 1);\n  };\n  dfs("", 0, 0);\n  return out;\n}',
   'static List<String> bracketDesigns(int n) {\n    List<String> out = new ArrayList<>();\n    dfs("", 0, 0, n, out);\n    return out;\n}\nstatic void dfs(String path, int op, int cl, int n, List<String> out) {\n    if (path.length() == 2 * n) { out.add(path); return; }\n    if (op < n) dfs(path + "(", op + 1, cl, n, out);\n    if (cl < op) dfs(path + ")", op, cl + 1, n, out);\n}', uo=1),
 Q('bt2c', 'Topping combos when toppings repeat', 'Medium',
   'A pizza shop\'s topping list has repeats (two portions of cheese count as "cheese, cheese"). The menu should list every different topping combination once.',
   'Return all unique subsets of nums, which may contain duplicates (any order).',
   ['int[]'], 'List<List<Integer>>',
   [[[[1, 2, 2]], [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]], [[[0]], [[], [0]]], [[[4, 4, 1]], [[], [1], [1, 4], [1, 4, 4], [4], [4, 4]]], [[[3, 3, 3]], [[], [3], [3, 3], [3, 3, 3]]]],
   ['Sort first so equal values sit together.', 'Save the path at every node of the recursion (every path is a subset).', 'At the same depth, skip a value equal to the previous one: i > start and a[i] == a[i − 1].'],
   'Sorting groups duplicates; skipping repeats at the same depth means "start a branch with this value" happens once per distinct value, while deeper levels may still take the next copy (that is how [2, 2] appears).',
   'O(n · 2ⁿ) time, O(n) recursion depth.',
   'def topping_sets(nums):\n    a = sorted(nums)\n    out, path = [], []\n    def dfs(start):\n        out.append(path[:])\n        for i in range(start, len(a)):\n            if i > start and a[i] == a[i - 1]:\n                continue\n            path.append(a[i])\n            dfs(i + 1)\n            path.pop()\n    dfs(0)\n    return out',
   'function toppingSets(nums) {\n  const a = [...nums].sort((x, y) => x - y), out = [], path = [];\n  const dfs = start => {\n    out.push([...path]);\n    for (let i = start; i < a.length; i++) {\n      if (i > start && a[i] === a[i - 1]) continue;\n      path.push(a[i]); dfs(i + 1); path.pop();\n    }\n  };\n  dfs(0);\n  return out;\n}',
   'static List<List<Integer>> toppingSets(int[] nums) {\n    int[] a = nums.clone();\n    Arrays.sort(a);\n    List<List<Integer>> out = new ArrayList<>();\n    dfs(a, 0, new ArrayList<>(), out);\n    return out;\n}\nstatic void dfs(int[] a, int start, List<Integer> path, List<List<Integer>> out) {\n    out.add(new ArrayList<>(path));\n    for (int i = start; i < a.length; i++) {\n        if (i > start && a[i] == a[i - 1]) continue;\n        path.add(a[i]);\n        dfs(a, i + 1, path, out);\n        path.remove(path.size() - 1);\n    }\n}', uo=2),
 Q('bt2d', 'Coins that can be used only once', 'Medium',
   'A cashier has a pile of coins (some of the same value) and must find every different set of coins, each coin used at most once, that adds up exactly to the bill.',
   'Return all unique combinations of candidates (each used at most once) that sum to target (any order).',
   ['int[]', 'int'], 'List<List<Integer>>',
   [[[[10, 1, 2, 7, 6, 1, 5], 8], [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]], [[[2, 5, 2, 1, 2], 5], [[1, 2, 2], [5]]], [[[3], 2], []], [[[1, 1, 1], 2], [[1, 1]]]],
   ['Sort; skip equal values at the same depth (as in subsets with duplicates).', 'Recurse with i + 1 (each coin once) and target − a[i].', 'Prune: since the list is sorted, stop the loop as soon as a[i] > remaining target.'],
   'Sorting enables both the duplicate skip and early stopping. Using i + 1 makes each coin usable once; equal coins can still both be used, because only the same depth skips them.',
   'O(2ⁿ) in the worst case, much less with pruning.',
   'def coin_sets(candidates, target):\n    a = sorted(candidates)\n    out, path = [], []\n    def dfs(start, left):\n        if left == 0:\n            out.append(path[:])\n            return\n        for i in range(start, len(a)):\n            if a[i] > left:\n                break\n            if i > start and a[i] == a[i - 1]:\n                continue\n            path.append(a[i])\n            dfs(i + 1, left - a[i])\n            path.pop()\n    dfs(0, target)\n    return out',
   'function coinSets(candidates, target) {\n  const a = [...candidates].sort((x, y) => x - y), out = [], path = [];\n  const dfs = (start, left) => {\n    if (left === 0) { out.push([...path]); return; }\n    for (let i = start; i < a.length; i++) {\n      if (a[i] > left) break;\n      if (i > start && a[i] === a[i - 1]) continue;\n      path.push(a[i]); dfs(i + 1, left - a[i]); path.pop();\n    }\n  };\n  dfs(0, target);\n  return out;\n}',
   'static List<List<Integer>> coinSets(int[] candidates, int target) {\n    int[] a = candidates.clone();\n    Arrays.sort(a);\n    List<List<Integer>> out = new ArrayList<>();\n    dfs(a, 0, target, new ArrayList<>(), out);\n    return out;\n}\nstatic void dfs(int[] a, int start, int left, List<Integer> path, List<List<Integer>> out) {\n    if (left == 0) { out.add(new ArrayList<>(path)); return; }\n    for (int i = start; i < a.length; i++) {\n        if (a[i] > left) break;\n        if (i > start && a[i] == a[i - 1]) continue;\n        path.add(a[i]);\n        dfs(a, i + 1, left - a[i], path, out);\n        path.remove(path.size() - 1);\n    }\n}', uo=2),
 Q('bt2e', 'Cut a name into mirror words', 'Medium',
   'A word game asks players to cut a name into pieces where every piece reads the same backwards (a palindrome), and list every possible way.',
   'Return every way to split s into palindromic pieces (pieces in order; the list of ways in any order).',
   ['String'], 'List<List<String>>',
   [[['aab'], [['a', 'a', 'b'], ['aa', 'b']]], [['a'], [['a']]], [['abba'], [['a', 'b', 'b', 'a'], ['a', 'bb', 'a'], ['abba']]], [['aaa'], [['a', 'a', 'a'], ['a', 'aa'], ['aa', 'a'], ['aaa']]]],
   ['Choose the first piece: every prefix s[start..end] that is a palindrome.', 'Recurse on the rest of the string from end + 1.', 'When start reaches the end of s, the pieces chosen form one answer.'],
   'Each level picks one palindromic piece and hands the remainder to the next level, so every valid split is built exactly once. Checking a piece is a palindrome with two pointers keeps it simple.',
   'O(n · 2ⁿ) time in the worst case, O(n) recursion depth.',
   'def mirror_cuts(s):\n    out, path = [], []\n    def is_pal(i, j):\n        while i < j:\n            if s[i] != s[j]:\n                return False\n            i, j = i + 1, j - 1\n        return True\n    def dfs(start):\n        if start == len(s):\n            out.append(path[:])\n            return\n        for end in range(start, len(s)):\n            if is_pal(start, end):\n                path.append(s[start:end + 1])\n                dfs(end + 1)\n                path.pop()\n    dfs(0)\n    return out',
   'function mirrorCuts(s) {\n  const out = [], path = [];\n  const isPal = (i, j) => { while (i < j) if (s[i++] !== s[j--]) return false; return true; };\n  const dfs = start => {\n    if (start === s.length) { out.push([...path]); return; }\n    for (let end = start; end < s.length; end++) {\n      if (isPal(start, end)) { path.push(s.slice(start, end + 1)); dfs(end + 1); path.pop(); }\n    }\n  };\n  dfs(0);\n  return out;\n}',
   'static List<List<String>> mirrorCuts(String s) {\n    List<List<String>> out = new ArrayList<>();\n    dfs(s, 0, new ArrayList<>(), out);\n    return out;\n}\nstatic void dfs(String s, int start, List<String> path, List<List<String>> out) {\n    if (start == s.length()) { out.add(new ArrayList<>(path)); return; }\n    for (int end = start; end < s.length(); end++) {\n        if (isPal(s, start, end)) {\n            path.add(s.substring(start, end + 1));\n            dfs(s, end + 1, path, out);\n            path.remove(path.size() - 1);\n        }\n    }\n}\nstatic boolean isPal(String s, int i, int j) {\n    while (i < j) if (s.charAt(i++) != s.charAt(j--)) return false;\n    return true;\n}', uo=1),
 ]),
# =====================================================================================================
PAT('tr2', 'Trees: the most-asked classics', '🌳', 'Trees',
 'Most tree questions are one recursive function that answers "what does this subtree tell its parent?" (a height, a yes/no, a count). Decide what to return, handle the empty tree, combine the left and right answers, and you are done. Turning a tree into text and back is the same walk, with "#" for missing children.',
 'Asking every manager in an org chart to report one number up to their boss, who combines the reports of their two direct reports.',
 ['"are these two trees the same / is one inside the other"', '"is it balanced", "count nodes where..."', '"serialize / deserialize", "encode the tree as a string"', 'anything that needs the height or a value from both children'],
 [('Base case', 'An empty tree (None / null) usually answers 0, true, or "#".'),
  ('Post-order', 'Get the left and right answers first, then combine them at the node.'),
  ('Carry a value down', 'Pass extra info into the recursion (like the maximum seen on the path).'),
  ('Preorder with markers', 'node, left, right, writing "#" for null: enough to rebuild the exact tree.')],
 ['Decide what one call returns for a subtree.', 'Return the base value for an empty subtree.', 'Recurse into the left and right children.', 'Combine them (and the node\'s own value) into this subtree\'s answer.'],
 'O(n) time, O(h) recursion depth (h = height).',
 [('Empty tree check', 'if not node: return 0', 'if (!node) return 0;', 'if (node == null) return 0;'),
  ('Recurse both sides', 'l, r = f(node.left), f(node.right)', 'const l = f(node.left), r = f(node.right);', 'int l = f(node.left), r = f(node.right);'),
  ('Height', '1 + max(l, r)', '1 + Math.max(l, r)', '1 + Math.max(l, r)')],
 ('''def height(node):
    if not node:
        return 0
    return 1 + max(height(node.left), height(node.right))''',
  '''function height(node) {
  if (!node) return 0;
  return 1 + Math.max(height(node.left), height(node.right));
}''',
  '''static int height(TreeNode node) {
    if (node == null) return 0;
    return 1 + Math.max(height(node.left), height(node.right));
}'''),
 ['Forgetting the null case (crash on a leaf\'s children).', 'Recomputing height at every node for "balanced" (O(n²)); return height and a "not balanced" signal together.', 'Serializing without "#" markers: the shape can then not be rebuilt.'],
 [
 Q('tr2a', 'Are the two org charts identical?', 'Easy',
   'After a database migration, HR checks whether the old and new org charts have exactly the same shape and the same names in every position.',
   'Return true if the two binary trees are structurally identical with equal values.',
   ['TreeNode', 'TreeNode'], 'boolean',
   [[[[1, 2, 3], [1, 2, 3]], True], [[[1, 2], [1, None, 2]], False], [[[], []], True], [[[1, 2, 1], [1, 1, 2]], False], [[[1], []], False]],
   ['Both empty: same. Exactly one empty: different.', 'Values differ: different.', 'Otherwise: same(left, left) and same(right, right).'],
   'Two trees are equal when their roots match and both pairs of subtrees are equal, which is exactly the recursion. It stops at the first difference.',
   'O(n) time, O(h) space.',
   'def same_chart(p, q):\n    if not p and not q:\n        return True\n    if not p or not q or p.val != q.val:\n        return False\n    return same_chart(p.left, q.left) and same_chart(p.right, q.right)',
   'function sameChart(p, q) {\n  if (!p && !q) return true;\n  if (!p || !q || p.val !== q.val) return false;\n  return sameChart(p.left, q.left) && sameChart(p.right, q.right);\n}',
   'static boolean sameChart(TreeNode p, TreeNode q) {\n    if (p == null && q == null) return true;\n    if (p == null || q == null || p.val != q.val) return false;\n    return sameChart(p.left, q.left) && sameChart(p.right, q.right);\n}'),
 Q('tr2b', 'Is this team inside the company?', 'Easy',
   'A consultant has a team chart and wants to know whether it appears exactly, as a whole branch, somewhere inside the company\'s org chart.',
   'Return true if sub is identical to some subtree of root (a node and ALL its descendants).',
   ['TreeNode', 'TreeNode'], 'boolean',
   [[[[3, 4, 5, 1, 2], [4, 1, 2]], True], [[[3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2]], False], [[[1, 1], [1]], True], [[[1], [2]], False], [[[1, 2, 3], [1, 2]], False]],
   ['Walk every node of root as a possible starting point.', 'At each one, check "same tree" against sub.', 'Answer true if any starting point matches.'],
   'A subtree must match from some node all the way down, so try every node as the top and reuse the "same tree" check. [1, 2] is not a subtree of [1, 2, 3] because the extra 3 is part of that node\'s subtree.',
   'O(n · m) time, O(h) space.',
   'def inside_company(root, sub):\n    def same(p, q):\n        if not p and not q:\n            return True\n        if not p or not q or p.val != q.val:\n            return False\n        return same(p.left, q.left) and same(p.right, q.right)\n    if not root:\n        return not sub\n    return same(root, sub) or inside_company(root.left, sub) or inside_company(root.right, sub)',
   'function insideCompany(root, sub) {\n  const same = (p, q) => (!p && !q) || (!!p && !!q && p.val === q.val && same(p.left, q.left) && same(p.right, q.right));\n  if (!root) return !sub;\n  return same(root, sub) || insideCompany(root.left, sub) || insideCompany(root.right, sub);\n}',
   'static boolean insideCompany(TreeNode root, TreeNode sub) {\n    if (root == null) return sub == null;\n    return same(root, sub) || insideCompany(root.left, sub) || insideCompany(root.right, sub);\n}\nstatic boolean same(TreeNode p, TreeNode q) {\n    if (p == null && q == null) return true;\n    if (p == null || q == null || p.val != q.val) return false;\n    return same(p.left, q.left) && same(p.right, q.right);\n}'),
 Q('tr2c', 'Is the family tree balanced?', 'Easy',
   'A genealogy app warns when a family tree is very lopsided: at some person, one side is more than one generation deeper than the other.',
   'Return true if at every node the heights of the left and right subtrees differ by at most 1.',
   ['TreeNode'], 'boolean',
   [[[[3, 9, 20, None, None, 15, 7]], True], [[[1, 2, 2, 3, 3, None, None, 4, 4]], False], [[[]], True], [[[1, None, 2, None, 3]], False], [[[1, 2, 3, 4]], True]],
   ['Return the height of each subtree, but return −1 as soon as something below is unbalanced.', 'At a node: get l and r; if either is −1 or |l − r| > 1, return −1.', 'Otherwise return 1 + max(l, r). Balanced means the root\'s result is not −1.'],
   'Computing height separately at every node costs O(n²). Returning a height that doubles as a "broken" flag (−1) lets one post-order pass answer the question in O(n).',
   'O(n) time, O(h) space.',
   'def balanced_tree(root):\n    def h(node):\n        if not node:\n            return 0\n        l, r = h(node.left), h(node.right)\n        if l < 0 or r < 0 or abs(l - r) > 1:\n            return -1\n        return 1 + max(l, r)\n    return h(root) >= 0',
   'function balancedTree(root) {\n  const h = node => {\n    if (!node) return 0;\n    const l = h(node.left), r = h(node.right);\n    if (l < 0 || r < 0 || Math.abs(l - r) > 1) return -1;\n    return 1 + Math.max(l, r);\n  };\n  return h(root) >= 0;\n}',
   'static boolean balancedTree(TreeNode root) {\n    return h(root) >= 0;\n}\nstatic int h(TreeNode node) {\n    if (node == null) return 0;\n    int l = h(node.left), r = h(node.right);\n    if (l < 0 || r < 0 || Math.abs(l - r) > 1) return -1;\n    return 1 + Math.max(l, r);\n}'),
 Q('tr2d', 'Employees nobody above outranks', 'Medium',
   'In a company tree, an employee is "good" if no one on the path from the CEO down to them has a higher rating.',
   'Return the number of nodes whose value is ≥ every value on the path from the root to them.',
   ['TreeNode'], 'int',
   [[[[3, 1, 4, 3, None, 1, 5]], 4], [[[3, 3, None, 4, 2]], 3], [[[1]], 1], [[[2, None, 4, 10, 8, None, None, 4]], 4], [[[5, 4, 3, 2, 1]], 1]],
   ['Carry the largest value seen so far on the path DOWN into the recursion.', 'A node is good if node.val ≥ that maximum.', 'Count it, update the maximum, and add the counts from both children.'],
   'This is the "carry a value down" shape: the path maximum is passed as an argument, so each node is checked in O(1) and visited once.',
   'O(n) time, O(h) space.',
   'def good_employees(root):\n    def dfs(node, best):\n        if not node:\n            return 0\n        good = 1 if node.val >= best else 0\n        best = max(best, node.val)\n        return good + dfs(node.left, best) + dfs(node.right, best)\n    return dfs(root, float("-inf"))',
   'function goodEmployees(root) {\n  const dfs = (node, best) => {\n    if (!node) return 0;\n    const good = node.val >= best ? 1 : 0;\n    best = Math.max(best, node.val);\n    return good + dfs(node.left, best) + dfs(node.right, best);\n  };\n  return dfs(root, -Infinity);\n}',
   'static int goodEmployees(TreeNode root) {\n    return dfs(root, Integer.MIN_VALUE);\n}\nstatic int dfs(TreeNode node, int best) {\n    if (node == null) return 0;\n    int good = node.val >= best ? 1 : 0;\n    best = Math.max(best, node.val);\n    return good + dfs(node.left, best) + dfs(node.right, best);\n}'),
 Q('tr2e', 'Pack the tree into text', 'Medium',
   'A game saves its skill tree to a file as one line of text, so it can be rebuilt exactly when the game loads.',
   'Return the preorder serialization of the tree: values and "#" for every missing child, separated by commas.',
   ['TreeNode'], 'String',
   [[[[1, 2, 3, None, None, 4, 5]], '1,2,#,#,3,4,#,#,5,#,#'], [[[]], '#'], [[[1]], '1,#,#'], [[[-3, None, 7]], '-3,#,7,#,#']],
   ['Preorder: write the node, then its left subtree, then its right subtree.', 'Write "#" for every null so the shape is kept.', 'Collect the parts in a list and join with commas at the end.'],
   'Preorder with null markers is unambiguous: reading it back, each value is followed by exactly its left subtree and then its right subtree, so the same tree can be rebuilt.',
   'O(n) time, O(n) space.',
   'def pack_tree(root):\n    out = []\n    def dfs(node):\n        if not node:\n            out.append("#")\n            return\n        out.append(str(node.val))\n        dfs(node.left)\n        dfs(node.right)\n    dfs(root)\n    return ",".join(out)',
   'function packTree(root) {\n  const out = [];\n  const dfs = node => {\n    if (!node) { out.push("#"); return; }\n    out.push(String(node.val));\n    dfs(node.left);\n    dfs(node.right);\n  };\n  dfs(root);\n  return out.join(",");\n}',
   'static String packTree(TreeNode root) {\n    List<String> out = new ArrayList<>();\n    dfs(root, out);\n    return String.join(",", out);\n}\nstatic void dfs(TreeNode node, List<String> out) {\n    if (node == null) { out.add("#"); return; }\n    out.add(String.valueOf(node.val));\n    dfs(node.left, out);\n    dfs(node.right, out);\n}'),
 Q('tr2f', 'Unpack the tree from text', 'Medium',
   'When the game loads, it reads the saved line ("1,2,#,#,3,...") and must rebuild the exact skill tree.',
   'Rebuild and return the tree from its preorder serialization with "#" for null.',
   ['String'], 'TreeNode',
   [[['1,2,#,#,3,4,#,#,5,#,#'], [1, 2, 3, None, None, 4, 5]], [['#'], []], [['1,#,#'], [1]], [['-3,#,7,#,#'], [-3, None, 7]]],
   ['Split by commas and read the tokens with a moving index.', 'build(): take the next token; if it is "#", return null.', 'Otherwise make the node, then node.left = build() and node.right = build(), in that order.'],
   'The reader mirrors the writer: preorder wrote node, left, right, so reading node, then building left, then right consumes the tokens in exactly the same order.',
   'O(n) time, O(n) space.',
   'def unpack_tree(data):\n    parts = data.split(",")\n    pos = [0]\n    def build():\n        tok = parts[pos[0]]\n        pos[0] += 1\n        if tok == "#":\n            return None\n        node = TreeNode(int(tok))\n        node.left = build()\n        node.right = build()\n        return node\n    return build()',
   'function unpackTree(data) {\n  const parts = data.split(","); let pos = 0;\n  const build = () => {\n    const tok = parts[pos++];\n    if (tok === "#") return null;\n    const node = new TreeNode(Number(tok));\n    node.left = build();\n    node.right = build();\n    return node;\n  };\n  return build();\n}',
   'static int pos;\nstatic TreeNode unpackTree(String data) {\n    pos = 0;\n    return build(data.split(","));\n}\nstatic TreeNode build(String[] parts) {\n    String tok = parts[pos++];\n    if (tok.equals("#")) return null;\n    TreeNode node = new TreeNode(Integer.parseInt(tok));\n    node.left = build(parts);\n    node.right = build(parts);\n    return node;\n}'),
 ]),
# =====================================================================================================
PAT('gx', 'Graphs: the most-asked classics', '🕸️', 'Graphs',
 'Many graph questions become easy once you flip the question or colour the nodes: search from the BORDER (or the ocean) instead of from every cell, colour nodes in two colours to test "two groups", and colour nodes white/grey/black to find cycles in directed graphs. A tree is a graph that is connected and has exactly n − 1 edges.',
 'Finding which towns drain to the sea by walking uphill from the coast, instead of pouring water in every town.',
 ['"which cells can reach the border / both oceans"', '"capture regions not connected to the edge"', '"is it a valid tree"', '"split into two groups with no conflict" (bipartite)', '"nodes that never reach a cycle" (safe states)'],
 [('Reverse search', 'Start from the targets (border, ocean, exits) and walk backwards.'),
  ('Bipartite', 'Nodes can be coloured in 2 colours with every edge joining different colours.'),
  ('Three colours', '0 = unvisited, 1 = on the current path (grey), 2 = finished (black). Hitting grey = cycle.'),
  ('Tree test', 'n − 1 edges AND everything connected (no cycle follows).')],
 ['Build an adjacency list (or use the grid directly).', 'Pick the starting set: border cells, every uncoloured node, ...', 'DFS/BFS marking visited / colours.', 'Read the answer from the marks (both oceans, colour conflict, grey hit, count of visited).'],
 'O(V + E) time (or O(rows · cols) on grids), O(V) space.',
 [('Adjacency list', 'g = [[] for _ in range(n)]\nfor a, b in edges: g[a].append(b); g[b].append(a)', 'const g = Array.from({ length: n }, () => []);\nfor (const [a, b] of edges) { g[a].push(b); g[b].push(a); }', 'List<List<Integer>> g = new ArrayList<>();\nfor (int i = 0; i < n; i++) g.add(new ArrayList<>());'),
  ('Four neighbours', 'for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):', 'for (const [dr, dc] of [[1,0],[-1,0],[0,1],[0,-1]])', 'int[][] D = {{1,0},{-1,0},{0,1},{0,-1}};'),
  ('Colour array', 'color = [0] * n', 'const color = new Array(n).fill(0);', 'int[] color = new int[n];')],
 ('''def is_two_groups(graph):
    color = [0] * len(graph)                  # 0 = none, 1 / -1 = the two groups
    for s in range(len(graph)):
        if color[s]:
            continue
        color[s], stack = 1, [s]
        while stack:
            u = stack.pop()
            for v in graph[u]:
                if color[v] == color[u]:
                    return False
                if not color[v]:
                    color[v] = -color[u]
                    stack.append(v)
    return True''',
  '''function isTwoGroups(graph) {
  const color = new Array(graph.length).fill(0);
  for (let s = 0; s < graph.length; s++) {
    if (color[s]) continue;
    color[s] = 1; const stack = [s];
    while (stack.length) {
      const u = stack.pop();
      for (const v of graph[u]) {
        if (color[v] === color[u]) return false;
        if (!color[v]) { color[v] = -color[u]; stack.push(v); }
      }
    }
  }
  return true;
}''',
  '''static boolean isTwoGroups(int[][] graph) {
    int[] color = new int[graph.length];
    for (int s = 0; s < graph.length; s++) {
        if (color[s] != 0) continue;
        color[s] = 1;
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(s);
        while (!stack.isEmpty()) {
            int u = stack.pop();
            for (int v : graph[u]) {
                if (color[v] == color[u]) return false;
                if (color[v] == 0) { color[v] = -color[u]; stack.push(v); }
            }
        }
    }
    return true;
}'''),
 ['Starting a search from every cell instead of from the border (O(n²) searches).', 'Only colouring from node 0: a graph can have several separate parts.', 'Using a plain visited set for directed cycles: you need "on the current path" (grey), not just "seen".'],
 [
 Q('gxa', 'Rain that reaches both oceans', 'Medium',
   'An island map gives the height of every cell. The Pacific touches the top and left edges, the Atlantic the bottom and right. Rain flows to a neighbour (up/down/left/right) with an equal or lower height.',
   'Return all cells [r, c] from which water can flow to BOTH oceans (any order).',
   ['int[][]'], 'List<List<Integer>>',
   [[[[[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]], [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]], [[[[1]]], [[0, 0]]], [[[[1, 1], [1, 1]]], [[0, 0], [0, 1], [1, 0], [1, 1]]], [[[[1, 2], [2, 1]]], [[0, 1], [1, 0]]]],
   ['Searching from every cell is slow. Flip it: walk UPHILL from each ocean\'s edge.', 'From the Pacific edges, mark every cell reachable by moving to a neighbour with height ≥ current. Do the same from the Atlantic edges.', 'The answer is every cell marked by both searches.'],
   'Water flowing downhill from a cell to the ocean is the same path as walking uphill from the ocean to that cell. Two searches from the coasts cover all cells once each, instead of one search per cell.',
   'O(rows · cols) time and space.',
   'def both_oceans(h):\n    R, C = len(h), len(h[0])\n    def walk(starts):\n        seen, stack = set(starts), list(starts)\n        while stack:\n            r, c = stack.pop()\n            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n                nr, nc = r + dr, c + dc\n                if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in seen and h[nr][nc] >= h[r][c]:\n                    seen.add((nr, nc))\n                    stack.append((nr, nc))\n        return seen\n    pac = walk([(0, c) for c in range(C)] + [(r, 0) for r in range(R)])\n    atl = walk([(R - 1, c) for c in range(C)] + [(r, C - 1) for r in range(R)])\n    return [[r, c] for r in range(R) for c in range(C) if (r, c) in pac and (r, c) in atl]',
   'function bothOceans(h) {\n  const R = h.length, C = h[0].length;\n  const walk = starts => {\n    const seen = Array.from({ length: R }, () => new Array(C).fill(false)), stack = [];\n    for (const [r, c] of starts) if (!seen[r][c]) { seen[r][c] = true; stack.push([r, c]); }\n    while (stack.length) {\n      const [r, c] = stack.pop();\n      for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {\n        const nr = r + dr, nc = c + dc;\n        if (nr >= 0 && nr < R && nc >= 0 && nc < C && !seen[nr][nc] && h[nr][nc] >= h[r][c]) { seen[nr][nc] = true; stack.push([nr, nc]); }\n      }\n    }\n    return seen;\n  };\n  const pacStarts = [], atlStarts = [];\n  for (let c = 0; c < C; c++) { pacStarts.push([0, c]); atlStarts.push([R - 1, c]); }\n  for (let r = 0; r < R; r++) { pacStarts.push([r, 0]); atlStarts.push([r, C - 1]); }\n  const pac = walk(pacStarts), atl = walk(atlStarts), out = [];\n  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if (pac[r][c] && atl[r][c]) out.push([r, c]);\n  return out;\n}',
   'static List<List<Integer>> bothOceans(int[][] h) {\n    int R = h.length, C = h[0].length;\n    boolean[][] pac = new boolean[R][C], atl = new boolean[R][C];\n    for (int c = 0; c < C; c++) { walk(h, 0, c, pac); walk(h, R - 1, c, atl); }\n    for (int r = 0; r < R; r++) { walk(h, r, 0, pac); walk(h, r, C - 1, atl); }\n    List<List<Integer>> out = new ArrayList<>();\n    for (int r = 0; r < R; r++) for (int c = 0; c < C; c++) if (pac[r][c] && atl[r][c]) out.add(Arrays.asList(r, c));\n    return out;\n}\nstatic void walk(int[][] h, int r, int c, boolean[][] seen) {\n    if (seen[r][c]) return;\n    seen[r][c] = true;\n    int[][] D = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};\n    for (int[] d : D) {\n        int nr = r + d[0], nc = c + d[1];\n        if (nr >= 0 && nr < h.length && nc >= 0 && nc < h[0].length && h[nr][nc] >= h[r][c]) walk(h, nr, nc, seen);\n    }\n}', uo=1),
 Q('gxb', 'Capture the surrounded zones', 'Medium',
   'In a territory game, "O" zones completely surrounded by "X" are captured and become "X". An "O" connected (up/down/left/right) to the edge of the board is safe.',
   'Return the board (rows as strings) after capturing every "O" region not connected to the border.',
   ['String[]'], 'String[]',
   [[[['XXXX', 'XOOX', 'XXOX', 'XOXX']], ['XXXX', 'XXXX', 'XXXX', 'XOXX']], [[['X']], ['X']], [[['OO', 'OO']], ['OO', 'OO']], [[['XXX', 'XOX', 'XXX']], ['XXX', 'XXX', 'XXX']], [[['OXO', 'XOX', 'OXO']], ['OXO', 'XXX', 'OXO']]],
   ['Safe "O"s are exactly those reachable from a border "O".', 'Flood-fill from every border "O", marking those cells safe.', 'Then every "O" that is not safe becomes "X".'],
   'Checking each region for "touches the edge?" is awkward; starting from the edge and marking what it reaches answers it directly. Everything left unmarked is surrounded.',
   'O(rows · cols) time and space.',
   'def capture_zones(board):\n    g = [list(row) for row in board]\n    R, C = len(g), len(g[0])\n    stack = [(r, c) for r in range(R) for c in range(C) if (r in (0, R - 1) or c in (0, C - 1)) and g[r][c] == "O"]\n    for r, c in stack:\n        g[r][c] = "S"\n    while stack:\n        r, c = stack.pop()\n        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):\n            if 0 <= nr < R and 0 <= nc < C and g[nr][nc] == "O":\n                g[nr][nc] = "S"\n                stack.append((nr, nc))\n    return ["".join("O" if ch == "S" else "X" for ch in row) for row in g]',
   'function captureZones(board) {\n  const g = board.map(row => row.split("")), R = g.length, C = g[0].length, stack = [];\n  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if ((r === 0 || r === R - 1 || c === 0 || c === C - 1) && g[r][c] === "O") { g[r][c] = "S"; stack.push([r, c]); }\n  while (stack.length) {\n    const [r, c] = stack.pop();\n    for (const [nr, nc] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) {\n      if (nr >= 0 && nr < R && nc >= 0 && nc < C && g[nr][nc] === "O") { g[nr][nc] = "S"; stack.push([nr, nc]); }\n    }\n  }\n  return g.map(row => row.map(ch => ch === "S" ? "O" : "X").join(""));\n}',
   'static String[] captureZones(String[] board) {\n    int R = board.length, C = board[0].length();\n    char[][] g = new char[R][];\n    for (int r = 0; r < R; r++) g[r] = board[r].toCharArray();\n    for (int r = 0; r < R; r++) for (int c = 0; c < C; c++) if ((r == 0 || r == R - 1 || c == 0 || c == C - 1) && g[r][c] == \'O\') mark(g, r, c);\n    String[] out = new String[R];\n    for (int r = 0; r < R; r++) {\n        StringBuilder sb = new StringBuilder();\n        for (char ch : g[r]) sb.append(ch == \'S\' ? \'O\' : \'X\');\n        out[r] = sb.toString();\n    }\n    return out;\n}\nstatic void mark(char[][] g, int r, int c) {\n    if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] != \'O\') return;\n    g[r][c] = \'S\';\n    mark(g, r + 1, c); mark(g, r - 1, c); mark(g, r, c + 1); mark(g, r, c - 1);\n}'),
 Q('gxc', 'Can the cables form one tree?', 'Medium',
   'A network engineer has n routers and a list of cables. The network is a valid tree if every router is connected and there are no loops.',
   'Return true if the undirected edges form a valid tree on nodes 0..n − 1.',
   ['int', 'int[][]'], 'boolean',
   [[[5, [[0, 1], [0, 2], [0, 3], [1, 4]]], True], [[5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]], False], [[1, []], True], [[4, [[0, 1], [2, 3]]], False], [[3, [[0, 1], [1, 2]]], True]],
   ['A tree on n nodes has exactly n − 1 edges. If not, return false straight away.', 'With n − 1 edges, it is a tree exactly when it is connected.', 'DFS/BFS from node 0 (or union-find) and check that all n nodes are reached.'],
   'Two facts combine: n − 1 edges plus connected implies no cycle (and vice versa). So one edge count and one traversal settle it.',
   'O(n + e) time and space.',
   'def one_tree(n, edges):\n    if len(edges) != n - 1:\n        return False\n    g = [[] for _ in range(n)]\n    for a, b in edges:\n        g[a].append(b)\n        g[b].append(a)\n    seen, stack = {0}, [0]\n    while stack:\n        u = stack.pop()\n        for v in g[u]:\n            if v not in seen:\n                seen.add(v)\n                stack.append(v)\n    return len(seen) == n',
   'function oneTree(n, edges) {\n  if (edges.length !== n - 1) return false;\n  const g = Array.from({ length: n }, () => []);\n  for (const [a, b] of edges) { g[a].push(b); g[b].push(a); }\n  const seen = new Set([0]), stack = [0];\n  while (stack.length) {\n    const u = stack.pop();\n    for (const v of g[u]) if (!seen.has(v)) { seen.add(v); stack.push(v); }\n  }\n  return seen.size === n;\n}',
   'static boolean oneTree(int n, int[][] edges) {\n    if (edges.length != n - 1) return false;\n    List<List<Integer>> g = new ArrayList<>();\n    for (int i = 0; i < n; i++) g.add(new ArrayList<>());\n    for (int[] e : edges) { g.get(e[0]).add(e[1]); g.get(e[1]).add(e[0]); }\n    boolean[] seen = new boolean[n];\n    Deque<Integer> stack = new ArrayDeque<>();\n    stack.push(0); seen[0] = true;\n    int count = 1;\n    while (!stack.isEmpty()) {\n        int u = stack.pop();\n        for (int v : g.get(u)) if (!seen[v]) { seen[v] = true; count++; stack.push(v); }\n    }\n    return count == n;\n}'),
 Q('gxd', 'Two teams with no rivals together', 'Medium',
   'A sports coach must split players into two teams. graph[i] lists the players who refuse to be on the same team as player i.',
   'Return true if the graph (adjacency lists) is bipartite.',
   ['int[][]'], 'boolean',
   [[[[[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]], False], [[[[1, 3], [0, 2], [1, 3], [0, 2]]], True], [[[[]]], True], [[[[1], [0], [3], [2]]], True], [[[[1], [0, 2], [1, 3], [2, 4], [3, 0]]], False]],
   ['Colour a start node 1; every neighbour gets the other colour (−1).', 'If a neighbour already has the SAME colour, it is impossible.', 'The graph may have several parts: start a new colouring from every uncoloured node.'],
   'Two-colouring is forced: once one node is placed, its neighbours must go to the other team, and so on. A conflict means an odd cycle, which can never be split. One pass over every edge decides it.',
   'O(V + E) time, O(V) space.',
   'def two_teams(graph):\n    color = [0] * len(graph)\n    for s in range(len(graph)):\n        if color[s]:\n            continue\n        color[s], stack = 1, [s]\n        while stack:\n            u = stack.pop()\n            for v in graph[u]:\n                if color[v] == color[u]:\n                    return False\n                if not color[v]:\n                    color[v] = -color[u]\n                    stack.append(v)\n    return True',
   'function twoTeams(graph) {\n  const color = new Array(graph.length).fill(0);\n  for (let s = 0; s < graph.length; s++) {\n    if (color[s]) continue;\n    color[s] = 1; const stack = [s];\n    while (stack.length) {\n      const u = stack.pop();\n      for (const v of graph[u]) {\n        if (color[v] === color[u]) return false;\n        if (!color[v]) { color[v] = -color[u]; stack.push(v); }\n      }\n    }\n  }\n  return true;\n}',
   'static boolean twoTeams(int[][] graph) {\n    int[] color = new int[graph.length];\n    for (int s = 0; s < graph.length; s++) {\n        if (color[s] != 0) continue;\n        color[s] = 1;\n        Deque<Integer> stack = new ArrayDeque<>();\n        stack.push(s);\n        while (!stack.isEmpty()) {\n            int u = stack.pop();\n            for (int v : graph[u]) {\n                if (color[v] == color[u]) return false;\n                if (color[v] == 0) { color[v] = -color[u]; stack.push(v); }\n            }\n        }\n    }\n    return true;\n}'),
 Q('gxe', 'Rooms where you never get stuck', 'Medium',
   'In a maze game, each room has one-way doors to other rooms. A room is safe if every path from it eventually ends in a room with no doors out, so you can never be stuck going round in a loop.',
   'Return all safe nodes of the directed graph, in increasing order.',
   ['int[][]'], 'int[]',
   [[[[[1, 2], [2, 3], [5], [0], [5], [], []]], [2, 4, 5, 6]], [[[[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []]], [4]], [[[[]]], [0]], [[[[0]]], []], [[[[1], [2], []]], [0, 1, 2]]],
   ['Three colours: 0 = unvisited, 1 = on the current path, 2 = proven safe.', 'dfs(u): mark 1; if any neighbour is 1 (a loop) or is unsafe, u is unsafe. Otherwise mark u as 2.', 'Leave unsafe nodes marked 1, so anything reaching them is unsafe too. Collect the nodes marked 2.'],
   'A node is unsafe exactly when some path from it reaches a cycle. The grey mark (1) detects a cycle on the current path, and staying grey after failing passes "unsafe" back to everything that can reach it. Each node is finished once.',
   'O(V + E) time, O(V) space.',
   'def safe_rooms(graph):\n    color = [0] * len(graph)\n    def safe(u):\n        if color[u]:\n            return color[u] == 2\n        color[u] = 1\n        for v in graph[u]:\n            if not safe(v):\n                return False\n        color[u] = 2\n        return True\n    return [u for u in range(len(graph)) if safe(u)]',
   'function safeRooms(graph) {\n  const color = new Array(graph.length).fill(0);\n  const safe = u => {\n    if (color[u]) return color[u] === 2;\n    color[u] = 1;\n    for (const v of graph[u]) if (!safe(v)) return false;\n    color[u] = 2;\n    return true;\n  };\n  const out = [];\n  for (let u = 0; u < graph.length; u++) if (safe(u)) out.push(u);\n  return out;\n}',
   'static int[] safeRooms(int[][] graph) {\n    int[] color = new int[graph.length];\n    List<Integer> out = new ArrayList<>();\n    for (int u = 0; u < graph.length; u++) if (safe(graph, u, color)) out.add(u);\n    int[] res = new int[out.size()];\n    for (int i = 0; i < res.length; i++) res[i] = out.get(i);\n    return res;\n}\nstatic boolean safe(int[][] graph, int u, int[] color) {\n    if (color[u] != 0) return color[u] == 2;\n    color[u] = 1;\n    for (int v : graph[u]) if (!safe(graph, v, color)) return false;\n    color[u] = 2;\n    return true;\n}'),
 ]),
# =====================================================================================================
PAT('sx', 'Strings: the most-asked classics', '🧵', 'Strings',
 'Interview string problems usually need one of a few tricks: a length prefix to pack strings safely, school-style digit-by-digit arithmetic, "expand around the centre" for palindromes, a low/high range for wildcards, and the prefix function (KMP) for "prefix that is also a suffix".',
 'A postal clerk who writes the weight on every parcel before stacking them, so the stack can be split again without opening anything.',
 ['"encode / decode a list of strings"', '"multiply / add numbers given as strings"', '"count palindromic substrings"', '"parentheses with * wildcards"', '"longest prefix that is also a suffix"'],
 [('Length prefix', 'Write len + "#" + word: the reader knows exactly how many characters to take, whatever the word contains.'),
  ('Centre expansion', 'Every palindrome grows out from a centre: a character (odd length) or a gap (even length).'),
  ('Range of possibilities', 'Track the lowest and highest number of open brackets that are still possible.'),
  ('Prefix function', 'pi[i] = length of the longest proper prefix of s[0..i] that is also its suffix (KMP).')],
 ['Spot which trick the question needs (packing, arithmetic, palindromes, wildcards, prefix = suffix).', 'Write the small loop that trick needs, using indexes rather than copying substrings.', 'Handle the edge cases: empty strings, zeros, one character.'],
 'Mostly O(n) (or O(n · m) for multiplication, O(n²) for counting palindromes).',
 [('Character code / digit', 'ord(ch) - ord("0")', 's.charCodeAt(i) - 48', 's.charAt(i) - \'0\''),
  ('Find from a position', 's.index("#", i)', 's.indexOf("#", i)', 's.indexOf(\'#\', i)'),
  ('Build a string', '"".join(parts)', 'parts.join("")', 'StringBuilder sb = new StringBuilder(); sb.append(x);')],
 ('''def prefix_function(s):
    pi = [0] * len(s)
    k = 0
    for i in range(1, len(s)):
        while k and s[i] != s[k]:
            k = pi[k - 1]                     # fall back to a shorter border
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi''',
  '''function prefixFunction(s) {
  const pi = new Array(s.length).fill(0);
  for (let i = 1, k = 0; i < s.length; i++) {
    while (k && s[i] !== s[k]) k = pi[k - 1];
    if (s[i] === s[k]) k++;
    pi[i] = k;
  }
  return pi;
}''',
  '''static int[] prefixFunction(String s) {
    int[] pi = new int[s.length()];
    for (int i = 1, k = 0; i < s.length(); i++) {
        while (k > 0 && s.charAt(i) != s.charAt(k)) k = pi[k - 1];
        if (s.charAt(i) == s.charAt(k)) k++;
        pi[i] = k;
    }
    return pi;
}'''),
 ['Joining strings with a separator that can appear inside the strings (use a length prefix).', 'Building lots of substrings in a loop (O(n²) copying); use indexes.', 'Forgetting even-length centres when counting palindromes.'],
 [
 Q('sxa', 'Pack a list of chat messages', 'Medium',
   'A chat app sends a list of messages as ONE string over the network. Messages can contain any character, including "#" and digits.',
   'Encode the list as one string: for each message write its length, then "#", then the message.',
   ['String[]'], 'String',
   [[[['lint', 'code', 'love', 'you']], '4#lint4#code4#love3#you'], [[[]], ''], [[['', 'a#b']], '0#3#a#b'], [[['hello']], '5#hello']],
   ['A separator alone fails if a message contains it.', 'Put the LENGTH in front: the reader then knows exactly how many characters follow.', 'For each message: append str(len) + "#" + message.'],
   'The "#" after the length only marks where the number ends; the length tells the reader how far to read, so any character, even "#", is allowed inside a message.',
   'O(total length) time and space.',
   'def pack_messages(msgs):\n    return "".join(str(len(m)) + "#" + m for m in msgs)',
   'function packMessages(msgs) {\n  return msgs.map(m => m.length + "#" + m).join("");\n}',
   'static String packMessages(String[] msgs) {\n    StringBuilder sb = new StringBuilder();\n    for (String m : msgs) sb.append(m.length()).append(\'#\').append(m);\n    return sb.toString();\n}'),
 Q('sxb', 'Unpack the message bundle', 'Medium',
   'The receiving phone gets the packed string ("4#lint4#code") and must split it back into the original messages.',
   'Decode the length-prefixed string back into the list of messages.',
   ['String'], 'List<String>',
   [[['4#lint4#code'], ['lint', 'code']], [[''], []], [['0#3#a#b'], ['', 'a#b']], [['2#12'], ['12']], [['3#a#b0#'], ['a#b', '']]],
   ['Read digits up to the next "#": that is the length L.', 'The message is the next L characters after the "#".', 'Jump past it and repeat until the end of the string.'],
   'Reading the length first means we never look for a separator inside the message itself, so messages that contain "#" or digits come back unchanged.',
   'O(total length) time and space.',
   'def unpack_messages(s):\n    out, i = [], 0\n    while i < len(s):\n        j = s.index("#", i)\n        n = int(s[i:j])\n        out.append(s[j + 1:j + 1 + n])\n        i = j + 1 + n\n    return out',
   'function unpackMessages(s) {\n  const out = []; let i = 0;\n  while (i < s.length) {\n    const j = s.indexOf("#", i), n = Number(s.slice(i, j));\n    out.push(s.slice(j + 1, j + 1 + n));\n    i = j + 1 + n;\n  }\n  return out;\n}',
   'static List<String> unpackMessages(String s) {\n    List<String> out = new ArrayList<>();\n    int i = 0;\n    while (i < s.length()) {\n        int j = s.indexOf(\'#\', i), n = Integer.parseInt(s.substring(i, j));\n        out.add(s.substring(j + 1, j + 1 + n));\n        i = j + 1 + n;\n    }\n    return out;\n}'),
 Q('sxc', 'Multiply two huge prices', 'Medium',
   'A billing system stores prices as strings because they are too big for normal integers, and needs to multiply two of them.',
   'Return the product of two non-negative integers given as strings, without converting them to numbers.',
   ['String', 'String'], 'String',
   [[['2', '3'], '6'], [['123', '456'], '56088'], [['0', '999'], '0'], [['999', '999'], '998001'], [['12345678901234567890', '10'], '123456789012345678900']],
   ['School multiplication: digit i of a times digit j of b lands at position i + j + 1 of the result.', 'Use an array of len(a) + len(b) slots; add each product and carry into position i + j.', 'Strip leading zeros at the end (keep "0" if everything is zero).'],
   'The product of an m-digit and an n-digit number has at most m + n digits. Each digit pair contributes to a fixed position, so a nested loop with carries builds the exact answer without overflow.',
   'O(m · n) time, O(m + n) space.',
   'def multiply_prices(a, b):\n    res = [0] * (len(a) + len(b))\n    for i in range(len(a) - 1, -1, -1):\n        for j in range(len(b) - 1, -1, -1):\n            total = (ord(a[i]) - 48) * (ord(b[j]) - 48) + res[i + j + 1]\n            res[i + j + 1] = total % 10\n            res[i + j] += total // 10\n    s = "".join(map(str, res)).lstrip("0")\n    return s or "0"',
   'function multiplyPrices(a, b) {\n  const res = new Array(a.length + b.length).fill(0);\n  for (let i = a.length - 1; i >= 0; i--) {\n    for (let j = b.length - 1; j >= 0; j--) {\n      const total = (a.charCodeAt(i) - 48) * (b.charCodeAt(j) - 48) + res[i + j + 1];\n      res[i + j + 1] = total % 10;\n      res[i + j] += Math.floor(total / 10);\n    }\n  }\n  const s = res.join("").replace(/^0+/, "");\n  return s || "0";\n}',
   'static String multiplyPrices(String a, String b) {\n    int[] res = new int[a.length() + b.length()];\n    for (int i = a.length() - 1; i >= 0; i--) {\n        for (int j = b.length() - 1; j >= 0; j--) {\n            int total = (a.charAt(i) - \'0\') * (b.charAt(j) - \'0\') + res[i + j + 1];\n            res[i + j + 1] = total % 10;\n            res[i + j] += total / 10;\n        }\n    }\n    StringBuilder sb = new StringBuilder();\n    for (int d : res) if (!(sb.length() == 0 && d == 0)) sb.append(d);\n    return sb.length() == 0 ? "0" : sb.toString();\n}'),
 Q('sxd', 'Count the mirror snippets', 'Medium',
   'A text-analysis tool counts every substring that reads the same backwards, at every position (the same text at different places counts separately).',
   'Return the number of palindromic substrings of s.',
   ['String'], 'int',
   [[['abc'], 3], [['aaa'], 6], [['a'], 1], [['abba'], 6], [['racecar'], 10]],
   ['Every palindrome has a centre: a character (odd length) or the gap between two characters (even length).', 'For each of the 2n − 1 centres, expand outwards while both ends match, counting one palindrome per step.', 'Sum the counts over all centres.'],
   'Expanding around each centre visits each palindrome exactly once (it has exactly one centre). Without the even centres, "bb" in "abba" would be missed.',
   'O(n²) time, O(1) space.',
   'def mirror_snippets(s):\n    count = 0\n    for c in range(2 * len(s) - 1):\n        i, j = c // 2, c // 2 + c % 2\n        while i >= 0 and j < len(s) and s[i] == s[j]:\n            count += 1\n            i -= 1\n            j += 1\n    return count',
   'function mirrorSnippets(s) {\n  let count = 0;\n  for (let c = 0; c < 2 * s.length - 1; c++) {\n    let i = Math.floor(c / 2), j = i + (c % 2);\n    while (i >= 0 && j < s.length && s[i] === s[j]) { count++; i--; j++; }\n  }\n  return count;\n}',
   'static int mirrorSnippets(String s) {\n    int count = 0;\n    for (int c = 0; c < 2 * s.length() - 1; c++) {\n        int i = c / 2, j = i + c % 2;\n        while (i >= 0 && j < s.length() && s.charAt(i) == s.charAt(j)) { count++; i--; j++; }\n    }\n    return count;\n}'),
 Q('sxe', 'Brackets with wildcard stars', 'Medium',
   'A code editor checks bracket balance in a template where "*" is a wildcard that can be "(", ")" or nothing.',
   'Return true if s (made of "(", ")", "*") can be made a valid bracket string.',
   ['String'], 'boolean',
   [[['()'], True], [['(*)'], True], [['(*))'], True], [[')('], False], [['((*'], False], [['*)'], True]],
   ['Track a RANGE of possible open-bracket counts: lo (fewest) and hi (most).', '"(" raises both; ")" lowers both; "*" lowers lo and raises hi.', 'If hi < 0, fail. Keep lo ≥ 0. At the end, valid if lo == 0.'],
   'Instead of trying every choice for each star, keep the lowest and highest number of open brackets still possible. Any count between them is reachable, so the string works if 0 is in the range at the end and hi never dropped below 0.',
   'O(n) time, O(1) space.',
   'def star_brackets(s):\n    lo = hi = 0\n    for ch in s:\n        if ch == "(":\n            lo, hi = lo + 1, hi + 1\n        elif ch == ")":\n            lo, hi = lo - 1, hi - 1\n        else:\n            lo, hi = lo - 1, hi + 1\n        if hi < 0:\n            return False\n        lo = max(lo, 0)\n    return lo == 0',
   'function starBrackets(s) {\n  let lo = 0, hi = 0;\n  for (const ch of s) {\n    if (ch === "(") { lo++; hi++; }\n    else if (ch === ")") { lo--; hi--; }\n    else { lo--; hi++; }\n    if (hi < 0) return false;\n    lo = Math.max(lo, 0);\n  }\n  return lo === 0;\n}',
   'static boolean starBrackets(String s) {\n    int lo = 0, hi = 0;\n    for (char ch : s.toCharArray()) {\n        if (ch == \'(\') { lo++; hi++; }\n        else if (ch == \')\') { lo--; hi--; }\n        else { lo--; hi++; }\n        if (hi < 0) return false;\n        lo = Math.max(lo, 0);\n    }\n    return lo == 0;\n}'),
 Q('sxf', 'Longest echo at both ends', 'Hard',
   'A song-writing tool looks for the longest opening phrase that also ends the lyric (but is not the whole lyric), to suggest a chorus.',
   'Return the longest proper prefix of s that is also a suffix ("" if none).',
   ['String'], 'String',
   [[['level'], 'l'], [['ababab'], 'abab'], [['a'], ''], [['abcab'], 'ab'], [['aaaa'], 'aaa']],
   ['This is exactly what the KMP prefix function computes.', 'pi[i] = longest proper prefix of s[0..i] that is also a suffix of it. On a mismatch, fall back with k = pi[k − 1].', 'The answer is s[: pi[n − 1]].'],
   'The prefix function reuses earlier results: when the next character does not match, the next shorter candidate border is already stored, so the whole table is built in O(n) instead of comparing every prefix with every suffix.',
   'O(n) time, O(n) space.',
   'def longest_echo(s):\n    pi = [0] * len(s)\n    k = 0\n    for i in range(1, len(s)):\n        while k and s[i] != s[k]:\n            k = pi[k - 1]\n        if s[i] == s[k]:\n            k += 1\n        pi[i] = k\n    return s[:pi[-1]]',
   'function longestEcho(s) {\n  const pi = new Array(s.length).fill(0);\n  for (let i = 1, k = 0; i < s.length; i++) {\n    while (k && s[i] !== s[k]) k = pi[k - 1];\n    if (s[i] === s[k]) k++;\n    pi[i] = k;\n  }\n  return s.slice(0, pi[s.length - 1]);\n}',
   'static String longestEcho(String s) {\n    int[] pi = new int[s.length()];\n    for (int i = 1, k = 0; i < s.length(); i++) {\n        while (k > 0 && s.charAt(i) != s.charAt(k)) k = pi[k - 1];\n        if (s.charAt(i) == s.charAt(k)) k++;\n        pi[i] = k;\n    }\n    return s.substring(0, pi[s.length() - 1]);\n}'),
 ]),
]

# ---- story chapters, boss names and plain-English summaries for the new patterns ----
CH = {
 'mq': ('The Conveyor of Kings', 'A long conveyor belt carries crowns past the throne room. Only the heaviest crown still on the belt may be shown to the court, and lighter crowns behind a heavier one are thrown off for good.', 'Keep Only the Contenders'),
 'th': ('The Balance Bridge', 'A rope bridge sways over a gorge. Half the crew stands on each side, the strongest of the weak side and the weakest of the strong side holding the middle rope.', 'Hold the Middle'),
 'dp3': ('The Hall of Old Riddles', 'The most famous riddles of the kingdom are carved into this hall. Each one is beaten by writing down the best answer for every small step before the next.', 'Remember Each Step'),
 'bt2': ('The Labyrinth of Choices', 'Every corridor splits again. Gargey marks each turn in chalk, and when a corridor fails, he rubs the mark out and tries the next one, never the same one twice.', 'Choose, Explore, Undo'),
 'tr2': ('The Grove of Reports', 'In this grove every tree whispers one number to its parent. Listen to the children first, then the parent knows its answer.', 'Ask the Children First'),
 'gx': ('The Drowned Borderlands', 'The sea rises around a hilly land. Instead of pouring water into every valley, Gargey walks inland from the shore to see what the sea can reach.', 'Start From the Edge'),
 'sx': ('The Scribe\'s Archive', 'Scrolls, numbers too long to count and mirrored words fill the archive. Each shelf needs its own small trick.', 'The Right Trick for the Text'),
}
BOSS = {
 'mq1': ('Frost Sentinel', 'It shows the coldest hour, but only inside its window.'), 'mq2': ('Static Wraith', 'Its signal jumps whenever the spread grows too wide.'),
 'mq3': ('Refund Leech', 'Negative takings break the normal window.'), 'mq4': ('River Strider', 'It hides the best stone among the last k.'),
 'th1': ('Median Mirage', 'The middle moves with every new customer.'), 'th2': ('Venture Vulture', 'It tempts you with projects you cannot afford yet.'),
 'th3': ('Pulse Phantom', 'Old readings leave as new ones arrive.'), 'th4': ('Booking Banshee', 'It hides the next free slot among many starts.'),
 'dp3a': ('Pager Poltergeist', 'Zeros scramble its messages.'), 'dp3b': ('Ring Road Raider', 'The first and last stalls are neighbours.'),
 'dp3c': ('Crash Chimera', 'One negative day flips the best into the worst.'), 'dp3d': ('Order Ogre', 'It counts every order separately.'),
 'dp3e': ('Toll Troll', 'Every step charges a toll.'), 'dp3f': ('Cooldown Kraken', 'After each sale it freezes you for a day.'),
 'dp3g': ('Sign Sphinx', 'A plus or minus on every number.'),
 'bt2a': ('Keypad Kobold', 'Every digit hides three or four letters.'), 'bt2b': ('Bracket Basilisk', 'One wrong close and the border breaks.'),
 'bt2c': ('Double Topping Djinn', 'Repeated toppings make repeated menus.'), 'bt2d': ('Coin Hoarder', 'Each coin may be spent only once.'),
 'bt2e': ('Mirror Mage', 'Every piece must read the same backwards.'),
 'tr2a': ('Twin Doppelganger', 'Two charts that look almost the same.'), 'tr2b': ('Hidden Branch Hydra', 'A team hides somewhere inside the company.'),
 'tr2c': ('Lopsided Ent', 'One side grows far deeper than the other.'), 'tr2d': ('Rank Revenant', 'Only those nobody above outranks are good.'),
 'tr2e': ('Scroll Packer', 'It must save the tree without losing its shape.'), 'tr2f': ('Scroll Unpacker', 'It must rebuild the exact tree from one line.'),
 'gxa': ('Twin Tide', 'Rain must reach both oceans.'), 'gxb': ('Siege Lord', 'It captures every zone cut off from the edge.'),
 'gxc': ('Loop Spider', 'One extra cable makes a loop.'), 'gxd': ('Rivalry Wyrm', 'Rivals must be on different teams.'),
 'gxe': ('Endless Corridor', 'Some rooms lead only round in circles.'),
 'sxa': ('Bundle Goblin', 'Messages can contain any character.'), 'sxb': ('Unbundle Goblin', 'A "#" inside a message tricks the reader.'),
 'sxc': ('Ledger Giant', 'Its numbers are too big for any integer.'), 'sxd': ('Mirror Swarm', 'Small mirrors hide inside every word.'),
 'sxe': ('Wildcard Jester', 'Each star can be anything.'), 'sxf': ('Echo Bard', 'The opening line returns at the end.'),
}
SIMPLE = {
 'mq1': ('Keep a deque of indexes with increasing values; the front is the coldest hour still in the window.', 'Like a queue where a colder reading sends all the warmer ones before it home.'),
 'mq2': ('Grow a window; keep one deque for the max and one for the min, and shrink from the left while max − min is too big.', 'Like stretching a tape measure until the tallest and shortest person differ too much, then pulling it in.'),
 'mq3': ('Use prefix sums and a deque of start positions with increasing prefix values; pop from the front each time the sum reaches k.', 'Like keeping only the cheapest starting points that could still give a big enough total.'),
 'mq4': ('best[i] = a[i] + the best of the last k results; a decreasing deque keeps that best value at its front.', 'Like hopping across stones while always remembering the best stone you could have jumped from.'),
 'th1': ('Keep the smaller half in a max-heap and the larger half in a min-heap; the middle is at their tops.', 'Like two teams in tug of war: the middle rope is held by the strongest of the weak team and the weakest of the strong team.'),
 'th2': ('Unlock projects in order of capital needed; among the unlocked ones, always take the most profitable next.', 'Like a shop that grows by always taking the best job it can afford today.'),
 'th3': ('Two heaps for the window; when a reading leaves the window, remove it from its half and rebalance.', 'Like the tug-of-war teams, but one player leaves each time a new one joins.'),
 'th4': ('Go through bookings from the latest end down, popping starts from a max-heap until the next start would be too early.', 'Like a receptionist finding the next room that frees up right after yours ends.'),
 'dp3a': ('Ways to decode the first i digits = ways ending in a 1-digit code + ways ending in a valid 2-digit code.', 'Like reading a pager message where "12" could be AB or L.'),
 'dp3b': ('Solve the straight-line robber twice: without the first house and without the last; take the better.', 'Like a round table where the first and last chair are next to each other.'),
 'dp3c': ('Track the biggest and smallest product ending here, because a negative number swaps them.', 'Like a bad day turning a deep loss into a big gain when multiplied by another bad day.'),
 'dp3d': ('ways[t] = sum of ways[t − x] for every step x; loop the total on the outside so orders count separately.', 'Like counting every order of 1-, 2- and 3-point answers that reaches the score.'),
 'dp3e': ('Cost to reach step i = the cheaper of coming from one step or two steps below (paying that step\'s toll).', 'Like climbing a staircase where every step has a toll and you can skip one.'),
 'dp3f': ('Track three states each day: holding a share, just sold, and free to buy; update each from yesterday.', 'Like a shop rule: after you sell, you must wait one day before buying again.'),
 'dp3g': ('Choosing signs = choosing the plus-group with sum (total + target) / 2; count subsets with that sum.', 'Like splitting coins into a "gain" pile and a "loss" pile that end up the right distance apart.'),
 'bt2a': ('For each digit, try each of its letters and move on to the next digit.', 'Like trying every letter on an old phone key to spell a word.'),
 'bt2b': ('Add "(" while some are left; add ")" only when it would close an open one.', 'Like never closing a door that was never opened.'),
 'bt2c': ('Sort, save every path, and skip a value equal to the previous one at the same level.', 'Like not printing "cheese" twice on a menu just because there are two portions.'),
 'bt2d': ('Sort, try coins in order, use each at most once, skip repeats at the same level, stop when a coin is too big.', 'Like paying a bill exactly from a pile of coins, each coin only once.'),
 'bt2e': ('Pick each palindromic first piece, then split the rest the same way.', 'Like cutting a name into pieces that each read the same backwards.'),
 'tr2a': ('Two trees are the same if their roots match and both pairs of children are the same.', 'Like checking two org charts box by box.'),
 'tr2b': ('Try every node of the big tree as a starting point and check "same tree" there.', 'Like searching a company chart for an exact copy of one team.'),
 'tr2c': ('Return each subtree\'s height, or −1 as soon as one side is more than one deeper.', 'Like warning when one branch of a family tree goes far deeper than the other.'),
 'tr2d': ('Pass the highest value on the path down; a node is good if it is at least that high.', 'Like counting employees nobody above them outranks.'),
 'tr2e': ('Write the tree in preorder with "#" for every missing child.', 'Like packing a toy with labels so it can be rebuilt exactly.'),
 'tr2f': ('Read the tokens in preorder: a "#" is an empty spot, otherwise make a node and build its left then right.', 'Like rebuilding the toy by following the packing labels in order.'),
 'gxa': ('Walk uphill from each ocean\'s edges; cells reached from both coasts drain to both oceans.', 'Like finding which towns drain to the sea by walking inland from the coast.'),
 'gxb': ('Mark every "O" connected to the border as safe; every other "O" becomes "X".', 'Like a siege: only zones with a road to the edge escape capture.'),
 'gxc': ('A tree needs exactly n − 1 edges and must be connected.', 'Like a cable network: one cable too many makes a loop, one too few leaves a router alone.'),
 'gxd': ('Colour nodes in two colours; neighbours must always get different colours.', 'Like a coach putting rivals on opposite teams.'),
 'gxe': ('A room is safe unless a path from it reaches a loop; mark rooms on the current path to catch loops.', 'Like marking corridors with chalk to see if you walk in circles.'),
 'sxa': ('Write each message as its length, "#", then the message.', 'Like writing the weight on each parcel before stacking them.'),
 'sxb': ('Read the number up to "#", then take exactly that many characters.', 'Like unstacking parcels using the weight written on each one.'),
 'sxc': ('Multiply digit by digit like at school; digit i × digit j lands at position i + j + 1.', 'Like long multiplication on paper, column by column.'),
 'sxd': ('Expand around every centre (a letter or a gap) and count each match.', 'Like dropping a pebble at each spot and watching the ripples match on both sides.'),
 'sxe': ('Track the lowest and highest number of open brackets still possible.', 'Like a wildcard card that can be any bracket, or none.'),
 'sxf': ('Build the KMP prefix table; its last value is the length of the longest prefix that is also a suffix.', 'Like a song whose opening line comes back at the end.'),
}

# ---- "Most asked" list: the usual interview name of each problem (Blind 75, Grind 75, NeetCode 150,
# Top Interview 150), mapped to the challenge in this app that teaches it. Grouped for the 🔥 screen.
MOST = [
 ('Arrays & hashing', [('h2', 'Two Sum'), ('h1', 'Contains Duplicate'), ('sm3', 'Valid Anagram'), ('h3', 'Group Anagrams'), ('tk2', 'Top K Frequent Elements'), ('ps4', 'Product of Array Except Self'), ('mx5', 'Valid Sudoku'), ('sxa', 'Encode and Decode Strings'), ('h4', 'Longest Consecutive Sequence'), ('cy1', 'Missing Number'), ('cy3', 'Find the Duplicate Number'), ('cy4', 'First Missing Positive')]),
 ('Two pointers & sliding window', [('tp1', 'Valid Palindrome'), ('tp2', 'Two Sum II (sorted)'), ('tp4', '3Sum'), ('tp3', 'Container With Most Water'), ('a1', 'Trapping Rain Water'), ('gr1', 'Best Time to Buy and Sell Stock'), ('vw1', 'Longest Substring Without Repeating Characters'), ('vw4', 'Longest Repeating Character Replacement'), ('fw3', 'Find All Anagrams / Permutation in String'), ('a3', 'Minimum Window Substring'), ('a2', 'Sliding Window Maximum'), ('rw2', 'Move Zeroes'), ('rw4', 'Sort Colors')]),
 ('Stack & binary search', [('st1', 'Valid Parentheses'), ('dsg1', 'Min Stack'), ('st3', 'Evaluate Reverse Polish Notation'), ('bt2b', 'Generate Parentheses'), ('ms1', 'Daily Temperatures'), ('ms4', 'Largest Rectangle in Histogram'), ('bs1', 'Binary Search'), ('mx4', 'Search a 2D Matrix'), ('bsa2', 'Koko Eating Bananas'), ('e4', 'Find Minimum in Rotated Sorted Array'), ('bs4', 'Search in Rotated Sorted Array'), ('bs3', 'Find First and Last Position')]),
 ('Linked lists', [('rv1', 'Reverse Linked List'), ('km1', 'Merge Two Sorted Lists'), ('rv3', 'Reorder List'), ('fs4', 'Remove Nth Node From End'), ('e5', 'Add Two Numbers'), ('fs1', 'Middle of the Linked List'), ('fs3', 'Palindrome Linked List'), ('dsg3', 'LRU Cache'), ('km2', 'Merge k Sorted Lists'), ('rv4', 'Reverse Nodes in k-Group')]),
 ('Trees & tries', [('td3', 'Invert Binary Tree'), ('td1', 'Maximum Depth of Binary Tree'), ('td4', 'Diameter of Binary Tree'), ('tr2c', 'Balanced Binary Tree'), ('tr2a', 'Same Tree'), ('tr2b', 'Subtree of Another Tree'), ('bst3', 'Lowest Common Ancestor of a BST'), ('tb1', 'Binary Tree Level Order Traversal'), ('tb2', 'Binary Tree Right Side View'), ('tr2d', 'Count Good Nodes in Binary Tree'), ('bst1', 'Validate Binary Search Tree'), ('bst2', 'Kth Smallest Element in a BST'), ('a17', 'Construct Tree from Preorder and Inorder'), ('a18', 'Binary Tree Maximum Path Sum'), ('tr2e', 'Serialize Binary Tree'), ('tr2f', 'Deserialize Binary Tree'), ('trie1', 'Implement Trie (prefix count)'), ('a15', 'Word Search II')]),
 ('Heaps & intervals', [('tk1', 'Kth Largest Element'), ('tk3', 'K Closest Points to Origin'), ('a20', 'Task Scheduler'), ('th1', 'Find Median from Data Stream'), ('th3', 'Sliding Window Median'), ('th2', 'IPO'), ('mi2', 'Insert Interval'), ('mi1', 'Merge Intervals'), ('gr4', 'Non-overlapping Intervals'), ('mi3', 'Meeting Rooms'), ('mi4', 'Meeting Rooms II')]),
 ('Backtracking', [('bt1', 'Subsets'), ('bt3', 'Combination Sum'), ('bt2', 'Permutations'), ('bt2c', 'Subsets II'), ('bt2d', 'Combination Sum II'), ('bt4', 'Word Search'), ('bt2e', 'Palindrome Partitioning'), ('bt2a', 'Letter Combinations of a Phone Number'), ('a16', 'N-Queens')]),
 ('Graphs', [('gd1', 'Number of Islands'), ('gd3', 'Max Area of Island'), ('gxa', 'Pacific Atlantic Water Flow'), ('gxb', 'Surrounded Regions'), ('gb1', 'Rotting Oranges'), ('ts1', 'Course Schedule'), ('ts2', 'Course Schedule II'), ('gxc', 'Graph Valid Tree'), ('uf1', 'Number of Connected Components'), ('uf2', 'Redundant Connection'), ('gb4', 'Word Ladder'), ('gxd', 'Is Graph Bipartite?'), ('gxe', 'Find Eventual Safe States'), ('a12', 'Alien Dictionary'), ('dj1', 'Network Delay Time'), ('dj4', 'Cheapest Flights Within K Stops'), ('uf4', 'Min Cost to Connect All Points'), ('a14', 'Swim in Rising Water')]),
 ('Dynamic programming', [('dp1a', 'Climbing Stairs'), ('dp3e', 'Min Cost Climbing Stairs'), ('dp1b', 'House Robber'), ('dp3b', 'House Robber II'), ('dps3', 'Longest Palindromic Substring'), ('sxd', 'Palindromic Substrings'), ('dp3a', 'Decode Ways'), ('dp1c', 'Coin Change'), ('dp3c', 'Maximum Product Subarray'), ('dps4', 'Word Break'), ('a4', 'Longest Increasing Subsequence'), ('dp2d', 'Partition Equal Subset Sum'), ('dp2a', 'Unique Paths'), ('dps1', 'Longest Common Subsequence'), ('dp3f', 'Best Time to Buy and Sell Stock with Cooldown'), ('a26', 'Coin Change II'), ('dp3g', 'Target Sum'), ('dp3d', 'Combination Sum IV'), ('a11', 'Interleaving String'), ('dps2', 'Edit Distance'), ('a9', 'Burst Balloons'), ('a10', 'Wildcard Matching')]),
 ('Greedy, maths & bits', [('dp1d', 'Maximum Subarray'), ('gr2', 'Jump Game'), ('gr3', 'Gas Station'), ('sxe', 'Valid Parenthesis String'), ('mx2', 'Rotate Image'), ('mx1', 'Spiral Matrix'), ('mx3', 'Set Matrix Zeroes'), ('fs2', 'Happy Number'), ('m3', 'Pow(x, n)'), ('sxc', 'Multiply Strings'), ('bit1', 'Single Number'), ('bit2', 'Counting Bits'), ('bit4', 'Hamming Distance'), ('e1', 'Reverse Integer'), ('e2', 'String to Integer (atoi)'), ('sm5', 'Find the Index of the First Occurrence (KMP)')]),
]
