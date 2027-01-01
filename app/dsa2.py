"""DSA patterns 11-20: linked lists, stacks, trees, heaps, grid DFS."""
from dsa_kit import PAT, Q

# JavaScript has no built-in heap, so heap solutions carry this small one.
HEAP_JS = '''class Heap {                      // min-heap by "less"; flip it for a max-heap
  constructor(less = (x, y) => x < y) { this.a = []; this.less = less; }
  get size() { return this.a.length; }
  peek() { return this.a[0]; }
  push(x) {
    const a = this.a; a.push(x);
    let i = a.length - 1;
    while (i > 0) {
      const p = (i - 1) >> 1;
      if (!this.less(a[i], a[p])) break;
      [a[i], a[p]] = [a[p], a[i]]; i = p;
    }
  }
  pop() {
    const a = this.a, top = a[0], last = a.pop();
    if (a.length) {
      a[0] = last;
      for (let i = 0; ;) {
        const l = 2 * i + 1, r = l + 1; let m = i;
        if (l < a.length && this.less(a[l], a[m])) m = l;
        if (r < a.length && this.less(a[r], a[m])) m = r;
        if (m === i) break;
        [a[i], a[m]] = [a[m], a[i]]; i = m;
      }
    }
    return top;
  }
}
'''
H = HEAP_JS

PATTERNS = [
# ------------------------------------------------------------------ 11
PAT('fs', 'Fast & slow pointers', '🐢🐇', 'Linked lists',
 'Move two pointers through a list at different speeds: slow 1 step, fast 2 steps. If there is a loop, fast laps slow and they meet. If there is no loop, fast reaches the end exactly when slow is in the MIDDLE. A fixed gap between them also finds "k-th from the end" in one pass.',
 'Two runners on a track: if the track is a circle, the faster runner eventually laps the slower one.',
 ['Linked list + "cycle / loop"', '"middle of the list"', '"k-th node from the end" in one pass', 'A number sequence that may repeat forever (happy number)'],
 [('Node', 'A box holding a value and a reference (pointer) to the next box.'),
  ('head', 'The first node. A list is passed around by its head.'),
  ('null / None', 'The end of the list: next of the last node.'),
  ('Cycle', 'Some node\'s next points back to an earlier node, so the list never ends.'),
  ('Dummy node', 'A fake node placed before head so removing the first real node needs no special case.')],
 ['slow = fast = head.', 'While fast and fast.next: slow = slow.next; fast = fast.next.next.', 'If slow is fast at any point → cycle.', 'When the loop ends without meeting, slow is at the middle.'],
 'O(n) time, O(1) space.',
 [('Node class', 'class ListNode: val, next', 'class ListNode { val; next }', 'class ListNode { int val; ListNode next; }'),
  ('Move one step', 'node = node.next', 'node = node.next;', 'node = node.next;'),
  ('Two steps safely', 'while fast and fast.next:', 'while (fast && fast.next)', 'while (fast != null && fast.next != null)'),
  ('Same node?', 'slow is fast', 'slow === fast', 'slow == fast'),
  ('Dummy before head', 'dummy = ListNode(0, head)', 'const dummy = new ListNode(0, head);', 'ListNode dummy = new ListNode(0, head);')],
 ('''def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next          # 1 step
        fast = fast.next.next     # 2 steps
        if slow is fast:
            return True           # fast lapped slow
    return False                  # fast hit the end (slow = middle)''',
  '''function hasCycle(head) {
  let slow = head, fast = head;
  while (fast && fast.next) {
    slow = slow.next;             // 1 step
    fast = fast.next.next;        // 2 steps
    if (slow === fast) return true;
  }
  return false;                   // slow is at the middle here
}''',
  '''static boolean hasCycle(ListNode head) {
    ListNode slow = head, fast = head;
    while (fast != null && fast.next != null) {
        slow = slow.next;          // 1 step
        fast = fast.next.next;     // 2 steps
        if (slow == fast) return true;
    }
    return false;                  // slow is at the middle here
}'''),
 ['Checking fast.next.next without first checking fast.next → null error.', 'Comparing values instead of nodes for a cycle (two nodes can hold the same value).'],
 [
 Q('fs1', 'Halfway stop on the delivery route', 'Easy',
   'A delivery route is a linked list of stops. The rider takes a tea break at the middle stop. With an even number of stops, he breaks at the second of the two middle ones.',
   'Return the middle node (the list from the middle onward is shown as the answer).',
   ['ListNode'], 'ListNode',
   [[[[1, 2, 3, 4, 5]], [3, 4, 5]], [[[1, 2, 3, 4, 5, 6]], [4, 5, 6]], [[[1]], [1]], [[[1, 2]], [2]]],
   ['You do not know the length. Two speeds solve it in one pass.', 'Fast moves 2, slow moves 1. When fast runs out, slow is halfway.', 'while fast and fast.next: slow = slow.next; fast = fast.next.next; return slow.'],
   'Fast covers twice the distance of slow. When fast reaches the end (n steps), slow has done n/2 steps: the middle. No need to count the length first.',
   'O(n) time, O(1) space.',
   'def middle_stop(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow = slow.next\n        fast = fast.next.next\n    return slow',
   'function middleStop(head) {\n  let slow = head, fast = head;\n  while (fast && fast.next) {\n    slow = slow.next;\n    fast = fast.next.next;\n  }\n  return slow;\n}',
   'static ListNode middleStop(ListNode head) {\n    ListNode slow = head, fast = head;\n    while (fast != null && fast.next != null) {\n        slow = slow.next;\n        fast = fast.next.next;\n    }\n    return slow;\n}'),
 Q('fs2', 'The lucky number game', 'Easy',
   'A kids\' game: replace a number by the sum of the squares of its digits, again and again. If you reach 1 the number is lucky. Some numbers loop forever and never reach 1.',
   'Return true if repeating "sum of squares of digits" reaches 1, false if it loops.',
   ['int'], 'boolean',
   [[[19], True], [[2], False], [[1], True], [[7], True], [[4], False]],
   ['The sequence of numbers is like a linked list: each number points to its next number.', 'Run a slow (1 step) and fast (2 steps) through it. They meet in the loop; check if they met at 1.', 'slow = n; fast = nxt(n); while fast != 1 and slow != fast: slow = nxt(slow); fast = nxt(nxt(fast)); return fast == 1.'],
   'Every number leads to exactly one next number, and the values stay small, so the sequence must either reach 1 (which loops to itself) or enter some other loop. Floyd\'s fast/slow pointers detect the loop with O(1) memory instead of a set.',
   'O(log n) per step, O(1) space.',
   'def is_lucky_number(n):\n    def nxt(x):\n        return sum(int(d) ** 2 for d in str(x))\n    slow, fast = n, nxt(n)\n    while fast != 1 and slow != fast:\n        slow = nxt(slow)\n        fast = nxt(nxt(fast))\n    return fast == 1',
   'function isLuckyNumber(n) {\n  const nxt = x => String(x).split("").reduce((s, d) => s + d * d, 0);\n  let slow = n, fast = nxt(n);\n  while (fast !== 1 && slow !== fast) {\n    slow = nxt(slow);\n    fast = nxt(nxt(fast));\n  }\n  return fast === 1;\n}',
   'static boolean isLuckyNumber(int n) {\n    int slow = n, fast = nxt(n);\n    while (fast != 1 && slow != fast) {\n        slow = nxt(slow);\n        fast = nxt(nxt(fast));\n    }\n    return fast == 1;\n}\nstatic int nxt(int x) {\n    int s = 0;\n    for (; x > 0; x /= 10) s += (x % 10) * (x % 10);\n    return s;\n}'),
 Q('fs3', 'Is the playlist a palindrome?', 'Medium',
   'A DJ stores a playlist as a linked list of track IDs and wants to know if it plays the same forwards and backwards, using O(1) extra memory.',
   'Return true if the linked list values read the same in both directions.',
   ['ListNode'], 'boolean',
   [[[[1, 2, 2, 1]], True], [[[1, 2]], False], [[[1, 2, 3, 2, 1]], True], [[[7]], True], [[[1, 1, 2, 1]], False]],
   ['Find the middle with fast/slow.', 'Reverse the second half in place.', 'Walk from head and from the reversed half together comparing values.'],
   'We cannot walk a singly linked list backwards, so we reverse the second half (O(1) memory). Then comparing the first half with the reversed second half is a simple forward walk.',
   'O(n) time, O(1) space.',
   'def is_palindrome_list(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow = slow.next\n        fast = fast.next.next\n    prev = None\n    while slow:                      # reverse second half\n        slow.next, prev, slow = prev, slow, slow.next\n    a, b = head, prev\n    while b:\n        if a.val != b.val:\n            return False\n        a, b = a.next, b.next\n    return True',
   'function isPalindromeList(head) {\n  let slow = head, fast = head;\n  while (fast && fast.next) { slow = slow.next; fast = fast.next.next; }\n  let prev = null;\n  while (slow) { const nx = slow.next; slow.next = prev; prev = slow; slow = nx; }\n  for (let a = head, b = prev; b; a = a.next, b = b.next) if (a.val !== b.val) return false;\n  return true;\n}',
   'static boolean isPalindromeList(ListNode head) {\n    ListNode slow = head, fast = head;\n    while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }\n    ListNode prev = null;\n    while (slow != null) { ListNode nx = slow.next; slow.next = prev; prev = slow; slow = nx; }\n    for (ListNode a = head, b = prev; b != null; a = a.next, b = b.next) if (a.val != b.val) return false;\n    return true;\n}'),
 Q('fs4', 'Cancel the k-th last order', 'Medium',
   'Orders wait in a linked-list queue. A customer says "I am k-th from the end, cancel my order". Do it in one pass.',
   'Remove the k-th node from the end and return the head.',
   ['ListNode', 'int'], 'ListNode',
   [[[[1, 2, 3, 4, 5], 2], [1, 2, 3, 5]], [[[1], 1], []], [[[1, 2], 1], [1]], [[[1, 2], 2], [2]]],
   ['Keep two pointers k nodes apart. When the front one hits the end, the back one is just before the target.', 'Start both at a dummy node before head so removing the first node is not special.', 'move fast k+1 steps from dummy; then move both until fast is None; slow.next = slow.next.next.'],
   'With a gap of k nodes, when the leading pointer falls off the end the trailing one is right before the k-th last node, so we can unlink it. The dummy node handles removal of the head.',
   'O(n) time, O(1) space.',
   'def cancel_kth_last(head, k):\n    dummy = ListNode(0, head)\n    fast = slow = dummy\n    for _ in range(k + 1):\n        fast = fast.next\n    while fast:\n        fast = fast.next\n        slow = slow.next\n    slow.next = slow.next.next\n    return dummy.next',
   'function cancelKthLast(head, k) {\n  const dummy = new ListNode(0, head);\n  let fast = dummy, slow = dummy;\n  for (let i = 0; i <= k; i++) fast = fast.next;\n  while (fast) { fast = fast.next; slow = slow.next; }\n  slow.next = slow.next.next;\n  return dummy.next;\n}',
   'static ListNode cancelKthLast(ListNode head, int k) {\n    ListNode dummy = new ListNode(0, head), fast = dummy, slow = dummy;\n    for (int i = 0; i <= k; i++) fast = fast.next;\n    while (fast != null) { fast = fast.next; slow = slow.next; }\n    slow.next = slow.next.next;\n    return dummy.next;\n}'),
 ]),
# ------------------------------------------------------------------ 12
PAT('rv', 'Linked list reversal', '🔄', 'Linked lists',
 'Reverse links in place with three pointers: prev, cur and next. Each step you save cur.next, point cur back to prev, then move both forward. Many list problems are "reverse part of it, then reconnect".',
 'Turning a train around by uncoupling each coach and re-coupling it to face the other way, one coach at a time.',
 ['"reverse the list / a part of it"', '"reverse every k nodes"', '"reorder", "palindrome list"', 'O(1) extra space on a linked list'],
 [('prev', 'The already-reversed part (starts as null).'),
  ('cur', 'The node being flipped now.'),
  ('nxt', 'Saved cur.next, because flipping cur loses the way forward.'),
  ('Reconnect', 'After reversing a middle piece, link the node before it and the node after it to the new ends.')],
 ['prev = None, cur = head.', 'While cur: nxt = cur.next; cur.next = prev; prev = cur; cur = nxt.', 'prev is the new head.'],
 'O(n) time, O(1) space.',
 [('Flip one link', 'nxt = cur.next\ncur.next = prev\nprev, cur = cur, nxt', 'const nxt = cur.next; cur.next = prev; prev = cur; cur = nxt;', 'ListNode nxt = cur.next; cur.next = prev; prev = cur; cur = nxt;'),
  ('Python one-liner', 'cur.next, prev, cur = prev, cur, cur.next', '—', '—'),
  ('Walk k steps', 'for _ in range(k): node = node.next', 'for (let i = 0; i < k; i++) node = node.next;', 'for (int i = 0; i < k; i++) node = node.next;'),
  ('Dummy head', 'dummy = ListNode(0, head)', 'const dummy = new ListNode(0, head);', 'ListNode dummy = new ListNode(0, head);')],
 ('''def reverse(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next      # save the way forward
        cur.next = prev     # flip the link
        prev = cur          # move prev up
        cur = nxt           # move cur up
    return prev             # new head''',
  '''function reverse(head) {
  let prev = null, cur = head;
  while (cur) {
    const nxt = cur.next;   // save the way forward
    cur.next = prev;        // flip the link
    prev = cur;
    cur = nxt;
  }
  return prev;              // new head
}''',
  '''static ListNode reverse(ListNode head) {
    ListNode prev = null, cur = head;
    while (cur != null) {
        ListNode nxt = cur.next;   // save the way forward
        cur.next = prev;           // flip the link
        prev = cur;
        cur = nxt;
    }
    return prev;                   // new head
}'''),
 ['Flipping cur.next before saving it: the rest of the list is lost.', 'Returning head instead of prev (head is now the tail).'],
 [
 Q('rv1', 'Turn the train around', 'Easy',
   'A train\'s coaches are a linked list from engine to last coach. At the terminal the train goes back, so the order must be reversed.',
   'Reverse the linked list and return the new head.',
   ['ListNode'], 'ListNode',
   [[[[1, 2, 3, 4, 5]], [5, 4, 3, 2, 1]], [[[1, 2]], [2, 1]], [[[]], []], [[[9]], [9]]],
   ['Three pointers: prev, cur, nxt.', 'Save cur.next before you overwrite it.', 'while cur: nxt = cur.next; cur.next = prev; prev = cur; cur = nxt. Return prev.'],
   'Each coach is turned once to point to the one before it. prev grows into the reversed train and ends up as its head.',
   'O(n) time, O(1) space.',
   'def turn_train(head):\n    prev, cur = None, head\n    while cur:\n        nxt = cur.next\n        cur.next = prev\n        prev, cur = cur, nxt\n    return prev',
   'function turnTrain(head) {\n  let prev = null, cur = head;\n  while (cur) {\n    const nxt = cur.next;\n    cur.next = prev;\n    prev = cur;\n    cur = nxt;\n  }\n  return prev;\n}',
   'static ListNode turnTrain(ListNode head) {\n    ListNode prev = null, cur = head;\n    while (cur != null) {\n        ListNode nxt = cur.next;\n        cur.next = prev;\n        prev = cur;\n        cur = nxt;\n    }\n    return prev;\n}'),
 Q('rv2', 'Flip a section of the queue', 'Medium',
   'A ticket queue is a linked list. Positions left..right (1-based) were called in the wrong order and must be reversed; the rest stays.',
   'Reverse the nodes from position left to right (1-based) and return the head.',
   ['ListNode', 'int', 'int'], 'ListNode',
   [[[[1, 2, 3, 4, 5], 2, 4], [1, 4, 3, 2, 5]], [[[5], 1, 1], [5]], [[[3, 5], 1, 2], [5, 3]], [[[1, 2, 3], 1, 3], [3, 2, 1]]],
   ['Walk to the node just before position left (use a dummy).', 'Reverse right − left + 1 nodes, then reconnect both ends.', 'before = node at left−1; tail = before.next; reverse the piece; before.next = new head of piece; tail.next = node after the piece.'],
   'The section is reversed with the normal three-pointer loop for exactly right − left + 1 steps. The old first node of the section becomes its tail, so it must point to whatever came after the section.',
   'O(n) time, O(1) space.',
   'def flip_section(head, left, right):\n    dummy = ListNode(0, head)\n    before = dummy\n    for _ in range(left - 1):\n        before = before.next\n    tail = cur = before.next\n    prev = None\n    for _ in range(right - left + 1):\n        nxt = cur.next\n        cur.next = prev\n        prev, cur = cur, nxt\n    before.next = prev\n    tail.next = cur\n    return dummy.next',
   'function flipSection(head, left, right) {\n  const dummy = new ListNode(0, head);\n  let before = dummy;\n  for (let i = 1; i < left; i++) before = before.next;\n  const tail = before.next;\n  let cur = tail, prev = null;\n  for (let i = 0; i <= right - left; i++) {\n    const nxt = cur.next; cur.next = prev; prev = cur; cur = nxt;\n  }\n  before.next = prev;\n  tail.next = cur;\n  return dummy.next;\n}',
   'static ListNode flipSection(ListNode head, int left, int right) {\n    ListNode dummy = new ListNode(0, head), before = dummy;\n    for (int i = 1; i < left; i++) before = before.next;\n    ListNode tail = before.next, cur = tail, prev = null;\n    for (int i = 0; i <= right - left; i++) {\n        ListNode nxt = cur.next; cur.next = prev; prev = cur; cur = nxt;\n    }\n    before.next = prev;\n    tail.next = cur;\n    return dummy.next;\n}'),
 Q('rv3', 'Seating: first, last, second, second-last…', 'Medium',
   'For a panel discussion, speakers sit as: first, last, second, second-last, and so on. The speakers are in a linked list in their original order.',
   'Reorder L0 → L1 → … → Ln into L0 → Ln → L1 → Ln−1 → … in place and return the head.',
   ['ListNode'], 'ListNode',
   [[[[1, 2, 3, 4]], [1, 4, 2, 3]], [[[1, 2, 3, 4, 5]], [1, 5, 2, 4, 3]], [[[1]], [1]], [[[1, 2]], [1, 2]]],
   ['Three steps you already know: find the middle, reverse the second half, merge the halves alternately.', 'Cut the list after the middle so the first half ends.', 'mid via fast/slow; second = reverse(slow.next); slow.next = None; then weave first and second.'],
   'Reading the second half backwards is the hard part of a singly linked list, so we reverse it. Then we take one node from each half in turn.',
   'O(n) time, O(1) space.',
   'def panel_order(head):\n    if not head:\n        return head\n    slow = fast = head\n    while fast.next and fast.next.next:\n        slow = slow.next\n        fast = fast.next.next\n    prev, cur = None, slow.next\n    slow.next = None\n    while cur:\n        cur.next, prev, cur = prev, cur, cur.next\n    a, b = head, prev\n    while b:\n        a_next, b_next = a.next, b.next\n        a.next = b\n        b.next = a_next\n        a, b = a_next, b_next\n    return head',
   'function panelOrder(head) {\n  if (!head) return head;\n  let slow = head, fast = head;\n  while (fast.next && fast.next.next) { slow = slow.next; fast = fast.next.next; }\n  let prev = null, cur = slow.next;\n  slow.next = null;\n  while (cur) { const nx = cur.next; cur.next = prev; prev = cur; cur = nx; }\n  let a = head, b = prev;\n  while (b) {\n    const an = a.next, bn = b.next;\n    a.next = b; b.next = an;\n    a = an; b = bn;\n  }\n  return head;\n}',
   'static ListNode panelOrder(ListNode head) {\n    if (head == null) return head;\n    ListNode slow = head, fast = head;\n    while (fast.next != null && fast.next.next != null) { slow = slow.next; fast = fast.next.next; }\n    ListNode prev = null, cur = slow.next;\n    slow.next = null;\n    while (cur != null) { ListNode nx = cur.next; cur.next = prev; prev = cur; cur = nx; }\n    ListNode a = head, b = prev;\n    while (b != null) {\n        ListNode an = a.next, bn = b.next;\n        a.next = b; b.next = an;\n        a = an; b = bn;\n    }\n    return head;\n}'),
 Q('rv4', 'Reverse every k parcels', 'Hard',
   'A conveyor belt list of parcels must be reversed in batches of k for a loading machine. A last batch with fewer than k parcels stays as it is.',
   'Reverse the nodes of the list k at a time and return the head. Leftover nodes (< k) keep their order.',
   ['ListNode', 'int'], 'ListNode',
   [[[[1, 2, 3, 4, 5], 2], [2, 1, 4, 3, 5]], [[[1, 2, 3, 4, 5], 3], [3, 2, 1, 4, 5]], [[[1, 2, 3], 1], [1, 2, 3]], [[[1, 2, 3, 4], 4], [4, 3, 2, 1]]],
   ['Before reversing a batch, check that k nodes are actually left.', 'Reverse exactly k nodes, then connect the previous batch\'s tail to this batch\'s new head.', 'group_prev = dummy; loop: find kth from group_prev; if none stop; reverse group; group_prev.next = kth; old first becomes group_prev.'],
   'It is the "reverse a section" problem repeated. group_prev is the node before the current batch. After reversing, the batch\'s old first node is its new tail and becomes the next group_prev.',
   'O(n) time, O(1) space.',
   'def reverse_batches(head, k):\n    dummy = ListNode(0, head)\n    group_prev = dummy\n    while True:\n        kth = group_prev\n        for _ in range(k):\n            kth = kth.next\n            if not kth:\n                return dummy.next\n        after = kth.next\n        prev, cur = after, group_prev.next\n        while cur is not after:\n            cur.next, prev, cur = prev, cur, cur.next\n        first = group_prev.next\n        group_prev.next = kth\n        group_prev = first',
   'function reverseBatches(head, k) {\n  const dummy = new ListNode(0, head);\n  let groupPrev = dummy;\n  for (;;) {\n    let kth = groupPrev;\n    for (let i = 0; i < k; i++) { kth = kth.next; if (!kth) return dummy.next; }\n    const after = kth.next;\n    let prev = after, cur = groupPrev.next;\n    while (cur !== after) { const nx = cur.next; cur.next = prev; prev = cur; cur = nx; }\n    const first = groupPrev.next;\n    groupPrev.next = kth;\n    groupPrev = first;\n  }\n}',
   'static ListNode reverseBatches(ListNode head, int k) {\n    ListNode dummy = new ListNode(0, head), groupPrev = dummy;\n    while (true) {\n        ListNode kth = groupPrev;\n        for (int i = 0; i < k; i++) { kth = kth.next; if (kth == null) return dummy.next; }\n        ListNode after = kth.next, prev = after, cur = groupPrev.next;\n        while (cur != after) { ListNode nx = cur.next; cur.next = prev; prev = cur; cur = nx; }\n        ListNode first = groupPrev.next;\n        groupPrev.next = kth;\n        groupPrev = first;\n    }\n}'),
 ]),
# ------------------------------------------------------------------ 13
PAT('st', 'Stack', '📚', 'Stacks & queues',
 'A stack is last-in, first-out: you only touch the top. Use it whenever the most recent unfinished thing must be handled first: matching brackets, undo/backspace, evaluating expressions, going back in a path.',
 'A pile of plates: you put plates on top and take from the top.',
 ['"valid brackets / parentheses"', '"undo", "backspace", "go back"', '"evaluate expression", "calculator"', 'Nested structure; the latest open thing closes first'],
 [('Push', 'Put an item on top.'),
  ('Pop', 'Remove and return the top item.'),
  ('Peek / top', 'Look at the top without removing it.'),
  ('LIFO', 'Last In, First Out.'),
  ('Postfix (RPN)', 'Operators come after their numbers: "3 4 +" means 3 + 4.')],
 ['Create an empty stack.', 'For each item: if it opens something, push it.', 'If it closes something, pop and check / combine.', 'At the end, the stack tells you what is left unfinished.'],
 'O(n) time, O(n) space.',
 [('Make a stack', 'st = []', 'const st = [];', 'Deque<Integer> st = new ArrayDeque<>();'),
  ('Push', 'st.append(x)', 'st.push(x);', 'st.push(x);'),
  ('Pop', 'st.pop()', 'st.pop()', 'st.pop()'),
  ('Peek top', 'st[-1]', 'st[st.length - 1]', 'st.peek()'),
  ('Empty?', 'not st', 'st.length === 0', 'st.isEmpty()')],
 ('''def solve(items):
    st = []
    for x in items:
        if opens(x):
            st.append(x)                 # remember it
        else:
            if not st or not matches(st.pop(), x):
                return False             # nothing / wrong thing to close
    return not st                        # everything closed?''',
  '''function solve(items) {
  const st = [];
  for (const x of items) {
    if (opens(x)) st.push(x);
    else if (!st.length || !matches(st.pop(), x)) return false;
  }
  return st.length === 0;
}''',
  '''static boolean solve(char[] items) {
    Deque<Character> st = new ArrayDeque<>();
    for (char x : items) {
        if (opens(x)) st.push(x);
        else if (st.isEmpty() || !matches(st.pop(), x)) return false;
    }
    return st.isEmpty();
}'''),
 ['Popping an empty stack.', 'Java: using the old Stack class. Prefer ArrayDeque (faster, not synchronised).'],
 [
 Q('st1', 'Check the spreadsheet formula brackets', 'Easy',
   'A spreadsheet app must warn when a formula\'s brackets ( ) [ ] { } are not properly closed in the right order.',
   'Given only bracket characters, return true if every opening bracket is closed by the same type in the correct order.',
   ['String'], 'boolean',
   [[['()[]{}'], True], [['(]'], False], [['([{}])'], True], [['(('], False], [['){'], False]],
   ['The most recent open bracket must be the first one closed: a stack.', 'On a closing bracket, the top must be its partner.', 'pairs = {")": "(", …}; push openers; on a closer: if stack empty or pop != pairs[c] → False. End: stack empty.'],
   'Brackets nest, so the last opened must close first, which is exactly what a stack gives. Anything left on the stack at the end was never closed.',
   'O(n) time, O(n) space.',
   'def formula_ok(s):\n    pairs = {")": "(", "]": "[", "}": "{"}\n    st = []\n    for c in s:\n        if c in pairs:\n            if not st or st.pop() != pairs[c]:\n                return False\n        else:\n            st.append(c)\n    return not st',
   'function formulaOk(s) {\n  const pairs = { ")": "(", "]": "[", "}": "{" };\n  const st = [];\n  for (const c of s) {\n    if (c in pairs) {\n      if (!st.length || st.pop() !== pairs[c]) return false;\n    } else st.push(c);\n  }\n  return st.length === 0;\n}',
   'static boolean formulaOk(String s) {\n    Map<Character, Character> pairs = Map.of(\')\', \'(\', \']\', \'[\', \'}\', \'{\');\n    Deque<Character> st = new ArrayDeque<>();\n    for (char c : s.toCharArray()) {\n        if (pairs.containsKey(c)) {\n            if (st.isEmpty() || st.pop() != pairs.get(c)) return false;\n        } else st.push(c);\n    }\n    return st.isEmpty();\n}'),
 Q('st2', 'Two chats typed with backspace', 'Easy',
   'A chat app logs raw keystrokes where "#" is a backspace. Support wants to know whether two logged messages ended up as the same text.',
   'Return true if both strings are equal after applying the backspaces (# on empty text does nothing).',
   ['String', 'String'], 'boolean',
   [[['ab#c', 'ad#c'], True], [['ab##', 'c#d#'], True], [['a#c', 'b'], False], [['xy#z', 'xzz#'], True]],
   ['Typing then deleting the last letter is push/pop.', 'Build each final text with a stack, then compare.', 'for c in s: if c == "#": pop if not empty; else push. Compare the two stacks.'],
   'A backspace removes the most recently typed letter, the top of the stack. Building both final texts and comparing them is simple and O(n). (There is also an O(1)-space solution that walks both strings from the end.)',
   'O(n + m) time and space.',
   'def same_chat(a, b):\n    def typed(s):\n        st = []\n        for c in s:\n            if c == "#":\n                if st:\n                    st.pop()\n            else:\n                st.append(c)\n        return st\n    return typed(a) == typed(b)',
   'function sameChat(a, b) {\n  const typed = s => {\n    const st = [];\n    for (const c of s) {\n      if (c === "#") st.pop();\n      else st.push(c);\n    }\n    return st.join("");\n  };\n  return typed(a) === typed(b);\n}',
   'static boolean sameChat(String a, String b) {\n    return typed(a).equals(typed(b));\n}\nstatic String typed(String s) {\n    StringBuilder st = new StringBuilder();\n    for (char c : s.toCharArray()) {\n        if (c == \'#\') { if (st.length() > 0) st.deleteCharAt(st.length() - 1); }\n        else st.append(c);\n    }\n    return st.toString();\n}'),
 Q('st3', 'The postfix calculator', 'Medium',
   'An old billing machine uses postfix notation: numbers first, then the operator ("2 1 + 3 *" means (2 + 1) × 3). Division truncates toward zero.',
   'Evaluate the tokens (integers and + − * /) and return the result.',
   ['String[]'], 'int',
   [[[['2', '1', '+', '3', '*']], 9], [[['4', '13', '5', '/', '+']], 6], [[['10', '6', '9', '3', '+', '-11', '*', '/', '*', '17', '+', '5', '+']], 22], [[['7', '-2', '/']], -3]],
   ['Numbers wait on a stack until an operator needs them.', 'An operator pops two numbers: b = pop(), a = pop(), push a op b. Order matters for − and /.', 'Truncate toward zero: int(a / b) in Python, Math.trunc in JS, plain / in Java.'],
   'In postfix, every operator applies to the two most recent values, the top two of the stack. The result goes back on the stack for the next operator.',
   'O(n) time, O(n) space.',
   'def postfix_calc(tokens):\n    st = []\n    for t in tokens:\n        if t in "+-*/":\n            b, a = st.pop(), st.pop()\n            if t == "+": st.append(a + b)\n            elif t == "-": st.append(a - b)\n            elif t == "*": st.append(a * b)\n            else: st.append(int(a / b))\n        else:\n            st.append(int(t))\n    return st[0]',
   'function postfixCalc(tokens) {\n  const st = [];\n  for (const t of tokens) {\n    if ("+-*/".includes(t)) {\n      const b = st.pop(), a = st.pop();\n      st.push(t === "+" ? a + b : t === "-" ? a - b : t === "*" ? a * b : Math.trunc(a / b));\n    } else st.push(Number(t));\n  }\n  return st[0];\n}',
   'static int postfixCalc(String[] tokens) {\n    Deque<Integer> st = new ArrayDeque<>();\n    for (String t : tokens) {\n        if ("+-*/".contains(t)) {\n            int b = st.pop(), a = st.pop();\n            st.push(switch (t) { case "+" -> a + b; case "-" -> a - b; case "*" -> a * b; default -> a / b; });\n        } else st.push(Integer.parseInt(t));\n    }\n    return st.pop();\n}'),
 Q('st4', 'Clean up a folder path', 'Medium',
   'A file manager receives messy paths like "/home//izumi/./docs/../music/". It must show the clean absolute path.',
   'Simplify the Unix-style path: "." means stay, ".." means go up (not above root), repeated slashes are one slash. Return the canonical path.',
   ['String'], 'String',
   [[['/home/'], '/home'], [['/../'], '/'], [['/home//foo/'], '/home/foo'], [['/a/./b/../../c/'], '/c'], [['/home//izumi/./docs/../music/'], '/home/izumi/music']],
   ['Split by "/" and treat each part as a step into or out of a folder.', '".." pops the last folder (if any), "." and "" are ignored, anything else is pushed.', 'return "/" + "/".join(stack).'],
   'Going into a folder pushes it; going up pops the most recent folder, which is exactly a stack. Joining the stack from bottom to top gives the clean path.',
   'O(n) time, O(n) space.',
   'def clean_path(path):\n    st = []\n    for part in path.split("/"):\n        if part == "..":\n            if st:\n                st.pop()\n        elif part and part != ".":\n            st.append(part)\n    return "/" + "/".join(st)',
   'function cleanPath(path) {\n  const st = [];\n  for (const part of path.split("/")) {\n    if (part === "..") st.pop();\n    else if (part && part !== ".") st.push(part);\n  }\n  return "/" + st.join("/");\n}',
   'static String cleanPath(String path) {\n    Deque<String> st = new ArrayDeque<>();\n    for (String part : path.split("/")) {\n        if (part.equals("..")) { if (!st.isEmpty()) st.pollLast(); }\n        else if (!part.isEmpty() && !part.equals(".")) st.addLast(part);\n    }\n    return "/" + String.join("/", st);\n}'),
 ]),
# ------------------------------------------------------------------ 14
PAT('ms', 'Monotonic stack', '📈', 'Stacks & queues',
 'Keep a stack whose values stay in increasing (or decreasing) order. When a new item breaks the order, pop items, and each popped item has just found its answer: the new item is its "next greater" (or smaller). Every item is pushed and popped once, so it is O(n).',
 'People in a queue looking forward to see who blocks their view: each short person stops looking as soon as someone taller arrives.',
 ['"next greater / next smaller element"', '"how many days until warmer / higher price"', '"span", "how far back is it the highest"', '"largest rectangle", "trapping rain water"'],
 [('Monotonic', 'Always increasing or always decreasing from bottom to top.'),
  ('Next greater element', 'The first item to the RIGHT that is bigger.'),
  ('Store indexes', 'Push indexes, not values, so you can compute distances (i − j).'),
  ('Amortised O(1)', 'One step can pop many items, but each item is popped only once in total.')],
 ['Stack of indexes, waiting for their answer.', 'For each i: while stack and a[i] > a[stack top]: j = pop(); answer[j] = i (or a[i], or i − j).', 'Push i.', 'Indexes left at the end have no answer (−1 / 0).'],
 'O(n) time, O(n) space.',
 [('Fill result with default', 'ans = [-1] * n', 'const ans = new Array(n).fill(-1);', 'int[] ans = new int[n]; Arrays.fill(ans, -1);'),
  ('Top index', 'st[-1]', 'st[st.length - 1]', 'st.peek()'),
  ('While top is smaller', 'while st and a[st[-1]] < a[i]:', 'while (st.length && a[st[st.length - 1]] < a[i])', 'while (!st.isEmpty() && a[st.peek()] < a[i])'),
  ('Pop index', 'j = st.pop()', 'const j = st.pop();', 'int j = st.pop();')],
 ('''def next_greater(a):
    ans = [-1] * len(a)
    st = []                                  # indexes still waiting
    for i, x in enumerate(a):
        while st and a[st[-1]] < x:          # x answers them
            ans[st.pop()] = x
        st.append(i)
    return ans''',
  '''function nextGreater(a) {
  const ans = new Array(a.length).fill(-1), st = [];   // st: waiting indexes
  for (let i = 0; i < a.length; i++) {
    while (st.length && a[st[st.length - 1]] < a[i]) ans[st.pop()] = a[i];
    st.push(i);
  }
  return ans;
}''',
  '''static int[] nextGreater(int[] a) {
    int[] ans = new int[a.length];
    Arrays.fill(ans, -1);
    Deque<Integer> st = new ArrayDeque<>();   // waiting indexes
    for (int i = 0; i < a.length; i++) {
        while (!st.isEmpty() && a[st.peek()] < a[i]) ans[st.pop()] = a[i];
        st.push(i);
    }
    return ans;
}'''),
 ['Pushing values when you need distances (push indexes).', 'Getting < vs <= wrong for equal values: decide whether "equal" counts as greater.'],
 [
 Q('ms1', 'Days until a warmer day', 'Medium',
   'A weather app wants to show, for each day, how many days you must wait for a warmer temperature (0 if no warmer day comes).',
   'Return ans where ans[i] = number of days after i until a strictly warmer temperature, or 0.',
   ['int[]'], 'int[]',
   [[[[73, 74, 75, 71, 69, 72, 76, 73]], [1, 1, 4, 2, 1, 1, 0, 0]], [[[30, 40, 50, 60]], [1, 1, 1, 0]], [[[30, 60, 90]], [1, 1, 0]], [[[50, 40, 30]], [0, 0, 0]]],
   ['"Next warmer" = next greater element; we need the DISTANCE, so store indexes.', 'Days waiting for an answer sit on the stack; a warmer day pops them.', 'for i: while st and t[st[-1]] < t[i]: j = pop; ans[j] = i − j. push i.'],
   'The stack holds days that have not seen a warmer day yet, with temperatures decreasing from bottom to top. A warmer day resolves all cooler days on top. Each day is pushed and popped once.',
   'O(n) time, O(n) space.',
   'def wait_for_warmer(t):\n    ans = [0] * len(t)\n    st = []\n    for i, x in enumerate(t):\n        while st and t[st[-1]] < x:\n            j = st.pop()\n            ans[j] = i - j\n        st.append(i)\n    return ans',
   'function waitForWarmer(t) {\n  const ans = new Array(t.length).fill(0), st = [];\n  for (let i = 0; i < t.length; i++) {\n    while (st.length && t[st[st.length - 1]] < t[i]) {\n      const j = st.pop();\n      ans[j] = i - j;\n    }\n    st.push(i);\n  }\n  return ans;\n}',
   'static int[] waitForWarmer(int[] t) {\n    int[] ans = new int[t.length];\n    Deque<Integer> st = new ArrayDeque<>();\n    for (int i = 0; i < t.length; i++) {\n        while (!st.isEmpty() && t[st.peek()] < t[i]) {\n            int j = st.pop();\n            ans[j] = i - j;\n        }\n        st.push(i);\n    }\n    return ans;\n}'),
 Q('ms2', 'Next higher bid', 'Easy',
   'In an auction log, for every bid the auctioneer wants to show the next bid that was higher than it (or −1 if none came later).',
   'Return for each element the first greater element to its right, or −1.',
   ['int[]'], 'int[]',
   [[[[2, 1, 2, 4, 3]], [4, 2, 4, -1, -1]], [[[1, 3, 4, 2]], [3, 4, -1, -1]], [[[5]], [-1]], [[[1, 2, 3]], [2, 3, -1]]],
   ['Classic next greater element.', 'Waiting bids on a stack; a higher bid answers all lower ones on top.', 'ans = [−1]*n; for i: while st and a[st[-1]] < a[i]: ans[pop] = a[i]; push i.'],
   'Exactly the template. The stack stays decreasing, so the first bid that is bigger than the top is the next greater for it and maybe several below it.',
   'O(n) time, O(n) space.',
   'def next_higher(a):\n    ans = [-1] * len(a)\n    st = []\n    for i, x in enumerate(a):\n        while st and a[st[-1]] < x:\n            ans[st.pop()] = x\n        st.append(i)\n    return ans',
   'function nextHigher(a) {\n  const ans = new Array(a.length).fill(-1), st = [];\n  for (let i = 0; i < a.length; i++) {\n    while (st.length && a[st[st.length - 1]] < a[i]) ans[st.pop()] = a[i];\n    st.push(i);\n  }\n  return ans;\n}',
   'static int[] nextHigher(int[] a) {\n    int[] ans = new int[a.length];\n    Arrays.fill(ans, -1);\n    Deque<Integer> st = new ArrayDeque<>();\n    for (int i = 0; i < a.length; i++) {\n        while (!st.isEmpty() && a[st.peek()] < a[i]) ans[st.pop()] = a[i];\n        st.push(i);\n    }\n    return ans;\n}'),
 Q('ms3', 'Stock price span', 'Medium',
   'A trading app shows a "span" for each day: how many consecutive days, ending today, the price was less than or equal to today\'s price.',
   'Return span[i] = number of consecutive days ending at i with price ≤ price[i] (including day i).',
   ['int[]'], 'int[]',
   [[[[100, 80, 60, 70, 60, 75, 85]], [1, 1, 1, 2, 1, 4, 6]], [[[10, 20, 30]], [1, 2, 3]], [[[30, 20, 10]], [1, 1, 1]], [[[5, 5, 5]], [1, 2, 3]]],
   ['Look LEFT for the previous strictly greater price.', 'Pop every day with price ≤ today; the stack top after popping is the previous greater day.', 'span = i − (st[-1] if st else −1); push i.'],
   'Days with price ≤ today can never be the "blocker" for any future day either (today blocks better), so popping them is safe. The remaining top is the nearest higher price to the left.',
   'O(n) time, O(n) space.',
   'def price_span(p):\n    ans, st = [], []\n    for i, x in enumerate(p):\n        while st and p[st[-1]] <= x:\n            st.pop()\n        ans.append(i - (st[-1] if st else -1))\n        st.append(i)\n    return ans',
   'function priceSpan(p) {\n  const ans = [], st = [];\n  for (let i = 0; i < p.length; i++) {\n    while (st.length && p[st[st.length - 1]] <= p[i]) st.pop();\n    ans.push(i - (st.length ? st[st.length - 1] : -1));\n    st.push(i);\n  }\n  return ans;\n}',
   'static int[] priceSpan(int[] p) {\n    int[] ans = new int[p.length];\n    Deque<Integer> st = new ArrayDeque<>();\n    for (int i = 0; i < p.length; i++) {\n        while (!st.isEmpty() && p[st.peek()] <= p[i]) st.pop();\n        ans[i] = i - (st.isEmpty() ? -1 : st.peek());\n        st.push(i);\n    }\n    return ans;\n}'),
 Q('ms4', 'Biggest billboard on the skyline', 'Hard',
   'Buildings of width 1 stand side by side with given heights. A rectangular billboard must fit inside the skyline (touching the ground). Find the largest area.',
   'Return the area of the largest rectangle in the histogram.',
   ['int[]'], 'int',
   [[[[2, 1, 5, 6, 2, 3]], 10], [[[2, 4]], 4], [[[6, 2, 5, 4, 5, 1, 6]], 12], [[[1]], 1], [[[3, 3, 3]], 9]],
   ['For each bar, the widest rectangle of ITS height stretches until a shorter bar on each side.', 'Keep an increasing stack. When a shorter bar comes, pop: the popped bar\'s right limit is i, its left limit is the new top.', 'append 0 at the end to flush; on pop h = a[j]; width = i if stack empty else i − st[-1] − 1; best = max(best, h × width).'],
   'A bar can extend left and right until it meets a shorter bar. The increasing stack gives both limits at the moment we pop: the current bar is the first shorter one on the right, and the bar below it on the stack is the first shorter one on the left.',
   'O(n) time, O(n) space.',
   'def biggest_billboard(h):\n    st, best = [], 0\n    for i, x in enumerate(h + [0]):\n        while st and h[st[-1]] > x:\n            height = h[st.pop()]\n            width = i if not st else i - st[-1] - 1\n            best = max(best, height * width)\n        st.append(i)\n    return best',
   'function biggestBillboard(h) {\n  const st = [];\n  let best = 0;\n  for (let i = 0; i <= h.length; i++) {\n    const x = i === h.length ? 0 : h[i];\n    while (st.length && h[st[st.length - 1]] > x) {\n      const height = h[st.pop()];\n      const width = st.length ? i - st[st.length - 1] - 1 : i;\n      best = Math.max(best, height * width);\n    }\n    st.push(i);\n  }\n  return best;\n}',
   'static int biggestBillboard(int[] h) {\n    Deque<Integer> st = new ArrayDeque<>();\n    int best = 0;\n    for (int i = 0; i <= h.length; i++) {\n        int x = i == h.length ? 0 : h[i];\n        while (!st.isEmpty() && h[st.peek()] > x) {\n            int height = h[st.pop()];\n            int width = st.isEmpty() ? i : i - st.peek() - 1;\n            best = Math.max(best, height * width);\n        }\n        st.push(i);\n    }\n    return best;\n}'),
 ]),
# ------------------------------------------------------------------ 15
PAT('tb', 'Tree BFS (level by level)', '🌳', 'Trees',
 'Visit a tree one level at a time with a queue. Take the queue size at the start of each round: that many nodes are exactly the current level. Use it for anything "per level", and for the nearest / shallowest something.',
 'An office building evacuation floor by floor: everyone on the top floor first, then the next floor down.',
 ['"level order", "per level", "each row of the tree"', '"right side view", "zigzag"', '"minimum depth", "nearest leaf"', '"connect nodes on the same level"'],
 [('Binary tree', 'Each node has at most two children: left and right.'),
  ('Root', 'The top node.'),
  ('Leaf', 'A node with no children.'),
  ('Level / depth', 'How many edges from the root; the root is level 0 (or depth 1).'),
  ('Queue (FIFO)', 'First in, first out: deque in Python, ArrayDeque in Java, an array + index in JS.')],
 ['If the root is null, return empty.', 'queue = [root].', 'While queue: size = len(queue); repeat size times: pop a node, use it, push its children.', 'After the inner loop, one level is complete.'],
 'O(n) time, O(width) space.',
 [('Queue', 'from collections import deque\nq = deque([root])', 'let q = [root];   // next level built in a new array', 'Deque<TreeNode> q = new ArrayDeque<>(); q.add(root);'),
  ('Take from front', 'node = q.popleft()', 'for (const node of q) …', 'TreeNode node = q.poll();'),
  ('Add to back', 'q.append(child)', 'next.push(child);', 'q.add(child);'),
  ('Level size', 'for _ in range(len(q)):', 'for (const node of q) (whole level)', 'for (int s = q.size(); s > 0; s--)'),
  ('Tree node', 'node.val, node.left, node.right', 'node.val, node.left, node.right', 'node.val, node.left, node.right')],
 ('''from collections import deque
def levels(root):
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):          # exactly this level
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        out.append(level)
    return out''',
  '''function levels(root) {
  if (!root) return [];
  const out = [];
  let q = [root];
  while (q.length) {
    const next = [];
    out.push(q.map(n => n.val));          // this level
    for (const n of q) {
      if (n.left) next.push(n.left);
      if (n.right) next.push(n.right);
    }
    q = next;
  }
  return out;
}''',
  '''static List<List<Integer>> levels(TreeNode root) {
    List<List<Integer>> out = new ArrayList<>();
    if (root == null) return out;
    Deque<TreeNode> q = new ArrayDeque<>();
    q.add(root);
    while (!q.isEmpty()) {
        List<Integer> level = new ArrayList<>();
        for (int s = q.size(); s > 0; s--) {   // exactly this level
            TreeNode n = q.poll();
            level.add(n.val);
            if (n.left != null) q.add(n.left);
            if (n.right != null) q.add(n.right);
        }
        out.add(level);
    }
    return out;
}'''),
 ['Reading len(queue) inside the loop after adding children: the level mixes with the next one.', 'JS: q.shift() is O(n); build a new array per level instead.'],
 [
 Q('tb1', 'Org chart, level by level', 'Medium',
   'HR stores the reporting structure as a binary tree (each manager has up to two direct reports). For a slide they need the names grouped by level: CEO, then the next level, and so on.',
   'Return the node values level by level, left to right.',
   ['TreeNode'], 'List<List<Integer>>',
   [[[[3, 9, 20, None, None, 15, 7]], [[3], [9, 20], [15, 7]]], [[[1]], [[1]]], [[[]], []], [[[1, 2, 3, 4, None, None, 5]], [[1], [2, 3], [4, 5]]]],
   ['Level by level = BFS with a queue.', 'Before each round, the queue holds exactly one level. Remember its size.', 'while q: level = []; repeat len(q) times: pop, record val, push children; out.append(level).'],
   'The queue keeps nodes in the order they were discovered, which is level order. Fixing the count at the start of each round separates the levels.',
   'O(n) time, O(n) space.',
   'from collections import deque\ndef org_levels(root):\n    if not root:\n        return []\n    out, q = [], deque([root])\n    while q:\n        level = []\n        for _ in range(len(q)):\n            n = q.popleft()\n            level.append(n.val)\n            if n.left: q.append(n.left)\n            if n.right: q.append(n.right)\n        out.append(level)\n    return out',
   'function orgLevels(root) {\n  if (!root) return [];\n  const out = [];\n  let q = [root];\n  while (q.length) {\n    out.push(q.map(n => n.val));\n    const next = [];\n    for (const n of q) {\n      if (n.left) next.push(n.left);\n      if (n.right) next.push(n.right);\n    }\n    q = next;\n  }\n  return out;\n}',
   'static List<List<Integer>> orgLevels(TreeNode root) {\n    List<List<Integer>> out = new ArrayList<>();\n    if (root == null) return out;\n    Deque<TreeNode> q = new ArrayDeque<>();\n    q.add(root);\n    while (!q.isEmpty()) {\n        List<Integer> level = new ArrayList<>();\n        for (int s = q.size(); s > 0; s--) {\n            TreeNode n = q.poll();\n            level.add(n.val);\n            if (n.left != null) q.add(n.left);\n            if (n.right != null) q.add(n.right);\n        }\n        out.add(level);\n    }\n    return out;\n}'),
 Q('tb2', 'What you see from the right', 'Medium',
   'A family tree poster is viewed from its right edge. On each level you only see the right-most person.',
   'Return the values of the right-most node on each level, top to bottom.',
   ['TreeNode'], 'List<Integer>',
   [[[[1, 2, 3, None, 5, None, 4]], [1, 3, 4]], [[[1, None, 3]], [1, 3]], [[[]], []], [[[1, 2, 3, 4]], [1, 3, 4]]],
   ['Do level-order BFS.', 'The last node processed in each level is the one you see.', 'for each level: record the value of the last node in that level.'],
   'Level order visits each level left to right, so the last node of each level is the right-most. Note in [1,2,3,4] the 4 is visible from the right even though it is a left child, because nothing is to its right.',
   'O(n) time, O(n) space.',
   'from collections import deque\ndef right_view(root):\n    if not root:\n        return []\n    out, q = [], deque([root])\n    while q:\n        for i in range(len(q)):\n            n = q.popleft()\n            if n.left: q.append(n.left)\n            if n.right: q.append(n.right)\n        out.append(n.val)          # last node of this level\n    return out',
   'function rightView(root) {\n  if (!root) return [];\n  const out = [];\n  let q = [root];\n  while (q.length) {\n    out.push(q[q.length - 1].val);\n    const next = [];\n    for (const n of q) {\n      if (n.left) next.push(n.left);\n      if (n.right) next.push(n.right);\n    }\n    q = next;\n  }\n  return out;\n}',
   'static List<Integer> rightView(TreeNode root) {\n    List<Integer> out = new ArrayList<>();\n    if (root == null) return out;\n    Deque<TreeNode> q = new ArrayDeque<>();\n    q.add(root);\n    while (!q.isEmpty()) {\n        TreeNode n = null;\n        for (int s = q.size(); s > 0; s--) {\n            n = q.poll();\n            if (n.left != null) q.add(n.left);\n            if (n.right != null) q.add(n.right);\n        }\n        out.add(n.val);\n    }\n    return out;\n}'),
 Q('tb3', 'Nearest exit in the maze tree', 'Easy',
   'A game maze is a binary tree of rooms; leaves are exits. From the entrance (root), what is the fewest number of rooms you pass through to reach an exit, counting the entrance and the exit?',
   'Return the minimum depth: number of nodes on the shortest root-to-leaf path (0 for an empty tree).',
   ['TreeNode'], 'int',
   [[[[3, 9, 20, None, None, 15, 7]], 2], [[[2, None, 3, None, 4, None, 5, None, 6]], 5], [[[]], 0], [[[1, 2]], 2]],
   ['"Nearest / shortest" in a tree → BFS: the first leaf you meet is the closest.', 'Count levels as you go. Stop at the first node with no children.', 'depth = 1; for each level: if a node has no left and no right → return depth; else push children; depth += 1.'],
   'BFS explores by distance from the root, so the first leaf found is on the shallowest level and we can stop early. (DFS would have to explore the whole tree.) A node with only one child is not a leaf.',
   'O(n) time worst case, often much less.',
   'from collections import deque\ndef nearest_exit(root):\n    if not root:\n        return 0\n    q, depth = deque([root]), 1\n    while q:\n        for _ in range(len(q)):\n            n = q.popleft()\n            if not n.left and not n.right:\n                return depth\n            if n.left: q.append(n.left)\n            if n.right: q.append(n.right)\n        depth += 1',
   'function nearestExit(root) {\n  if (!root) return 0;\n  let q = [root], depth = 1;\n  for (;;) {\n    const next = [];\n    for (const n of q) {\n      if (!n.left && !n.right) return depth;\n      if (n.left) next.push(n.left);\n      if (n.right) next.push(n.right);\n    }\n    q = next;\n    depth++;\n  }\n}',
   'static int nearestExit(TreeNode root) {\n    if (root == null) return 0;\n    Deque<TreeNode> q = new ArrayDeque<>();\n    q.add(root);\n    for (int depth = 1; ; depth++) {\n        for (int s = q.size(); s > 0; s--) {\n            TreeNode n = q.poll();\n            if (n.left == null && n.right == null) return depth;\n            if (n.left != null) q.add(n.left);\n            if (n.right != null) q.add(n.right);\n        }\n    }\n}'),
 Q('tb4', 'Zigzag announcement order', 'Medium',
   'At an award show, levels of a team tree are called on stage alternately: level 0 left→right, level 1 right→left, level 2 left→right, and so on.',
   'Return the zigzag level order traversal.',
   ['TreeNode'], 'List<List<Integer>>',
   [[[[3, 9, 20, None, None, 15, 7]], [[3], [20, 9], [15, 7]]], [[[1]], [[1]]], [[[]], []], [[[1, 2, 3, 4, None, None, 5]], [[1], [3, 2], [4, 5]]]],
   ['Normal level order, then reverse every second level.', 'Keep a flag that flips after each level.', 'level = values of this level; if flag: level.reverse(); out.append(level); flag = not flag.'],
   'The visiting order of BFS stays the same; only the way we write each level changes. Reversing a level costs O(level size), so the total is still O(n).',
   'O(n) time, O(n) space.',
   'from collections import deque\ndef zigzag(root):\n    if not root:\n        return []\n    out, q, rev = [], deque([root]), False\n    while q:\n        level = []\n        for _ in range(len(q)):\n            n = q.popleft()\n            level.append(n.val)\n            if n.left: q.append(n.left)\n            if n.right: q.append(n.right)\n        out.append(level[::-1] if rev else level)\n        rev = not rev\n    return out',
   'function zigzag(root) {\n  if (!root) return [];\n  const out = [];\n  let q = [root], rev = false;\n  while (q.length) {\n    const level = q.map(n => n.val);\n    out.push(rev ? level.reverse() : level);\n    rev = !rev;\n    const next = [];\n    for (const n of q) {\n      if (n.left) next.push(n.left);\n      if (n.right) next.push(n.right);\n    }\n    q = next;\n  }\n  return out;\n}',
   'static List<List<Integer>> zigzag(TreeNode root) {\n    List<List<Integer>> out = new ArrayList<>();\n    if (root == null) return out;\n    Deque<TreeNode> q = new ArrayDeque<>();\n    q.add(root);\n    boolean rev = false;\n    while (!q.isEmpty()) {\n        List<Integer> level = new ArrayList<>();\n        for (int s = q.size(); s > 0; s--) {\n            TreeNode n = q.poll();\n            level.add(n.val);\n            if (n.left != null) q.add(n.left);\n            if (n.right != null) q.add(n.right);\n        }\n        if (rev) Collections.reverse(level);\n        out.add(level);\n        rev = !rev;\n    }\n    return out;\n}'),
 ]),
# ------------------------------------------------------------------ 16
PAT('td', 'Tree DFS (recursion)', '🌲', 'Trees',
 'Solve the problem for a node by first solving it for its left and right subtrees (recursion), then combining the two answers. Most tree questions are 5 lines once you decide what each call returns.',
 'Asking each team lead "how many people are under you?": each lead asks their own leads, adds the answers, and adds 1 for themselves.',
 ['"depth / height", "diameter", "balanced"', '"path from root to leaf", "path sum"', '"mirror", "invert", "same tree"', 'Any question where the answer for a node depends on its children'],
 [('Recursion', 'A function that calls itself on a smaller part (a subtree).'),
  ('Base case', 'The smallest input answered directly, usually "node is null".'),
  ('Pre-order', 'Handle the node, then left, then right (good for passing info DOWN).'),
  ('Post-order', 'Left, right, then the node (good for combining answers coming UP).'),
  ('Height', 'Number of nodes on the longest path from a node down to a leaf.')],
 ['Write the base case: if not node: return the neutral answer.', 'Get left = f(node.left), right = f(node.right).', 'Combine them with node.val into the answer for this node.', 'If you need a global best (diameter), update an outside variable while combining.'],
 'O(n) time, O(height) space for the call stack.',
 [('Base case', 'if not node: return 0', 'if (!node) return 0;', 'if (node == null) return 0;'),
  ('Recurse', 'l = f(node.left)', 'const l = f(node.left);', 'int l = f(node.left);'),
  ('Outer best value', 'best = 0 then nonlocal best', 'let best = 0; (closure)', 'int[] best = {0};  // array so the helper can change it'),
  ('Leaf check', 'not node.left and not node.right', '!node.left && !node.right', 'node.left == null && node.right == null')],
 ('''def height(node):
    if not node:                 # base case
        return 0
    l = height(node.left)        # solve left
    r = height(node.right)       # solve right
    return 1 + max(l, r)         # combine''',
  '''function height(node) {
  if (!node) return 0;           // base case
  const l = height(node.left);   // solve left
  const r = height(node.right);  // solve right
  return 1 + Math.max(l, r);     // combine
}''',
  '''static int height(TreeNode node) {
    if (node == null) return 0;     // base case
    int l = height(node.left);      // solve left
    int r = height(node.right);     // solve right
    return 1 + Math.max(l, r);      // combine
}'''),
 ['Forgetting the null base case.', 'Returning the global answer from the helper when the helper should return something else (e.g. height, while the answer is the diameter).'],
 [
 Q('td1', 'How deep is the org chart?', 'Easy',
   'A company wants to know how many levels of management its org chart has, counting the CEO and the lowest employees.',
   'Return the maximum depth (number of nodes on the longest root-to-leaf path).',
   ['TreeNode'], 'int',
   [[[[3, 9, 20, None, None, 15, 7]], 3], [[[1, None, 2]], 2], [[[]], 0], [[[1, 2, 3, 4, None, None, None, 5]], 4]],
   ['A null node has depth 0.', 'Depth of a node = 1 + the deeper of its two subtrees.', 'return 0 if not node else 1 + max(f(node.left), f(node.right)).'],
   'Each call trusts the recursion to give the depths of the two subtrees and adds one level for itself. The base case stops at missing children.',
   'O(n) time, O(h) space.',
   'def org_depth(root):\n    if not root:\n        return 0\n    return 1 + max(org_depth(root.left), org_depth(root.right))',
   'function orgDepth(root) {\n  if (!root) return 0;\n  return 1 + Math.max(orgDepth(root.left), orgDepth(root.right));\n}',
   'static int orgDepth(TreeNode root) {\n    if (root == null) return 0;\n    return 1 + Math.max(orgDepth(root.left), orgDepth(root.right));\n}'),
 Q('td2', 'A route that costs exactly the budget', 'Easy',
   'A trekking map is a tree of trails from base camp (root) to peaks (leaves). Each node is the cost of that stop. Is there a route from base camp to a peak that costs exactly your budget?',
   'Return true if some root-to-leaf path has values summing to target.',
   ['TreeNode', 'int'], 'boolean',
   [[[[5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 22], True], [[[1, 2, 3], 5], False], [[[], 0], False], [[[1, 2], 1], False], [[[-2, None, -3], -5], True]],
   ['Pass the remaining budget DOWN the tree.', 'At a leaf, check whether the remaining budget equals the leaf\'s value.', 'if not node: False; rem = t − node.val; if leaf: return rem == 0; return f(left, rem) or f(right, rem).'],
   'Information flows downward here (pre-order): each call subtracts its own cost from the budget. The check only happens at leaves because the path must end at a peak. Note [1,2] with target 1 is false: node 1 is not a leaf.',
   'O(n) time, O(h) space.',
   'def exact_route(node, t):\n    if not node:\n        return False\n    t -= node.val\n    if not node.left and not node.right:\n        return t == 0\n    return exact_route(node.left, t) or exact_route(node.right, t)',
   'function exactRoute(node, t) {\n  if (!node) return false;\n  t -= node.val;\n  if (!node.left && !node.right) return t === 0;\n  return exactRoute(node.left, t) || exactRoute(node.right, t);\n}',
   'static boolean exactRoute(TreeNode node, int t) {\n    if (node == null) return false;\n    t -= node.val;\n    if (node.left == null && node.right == null) return t == 0;\n    return exactRoute(node.left, t) || exactRoute(node.right, t);\n}'),
 Q('td3', 'Mirror the menu for Urdu', 'Easy',
   'A website menu is a tree. For a right-to-left language the whole menu must be mirrored: every left child swaps with its right child, at every level.',
   'Invert the binary tree (mirror it) and return the root.',
   ['TreeNode'], 'TreeNode',
   [[[[4, 2, 7, 1, 3, 6, 9]], [4, 7, 2, 9, 6, 3, 1]], [[[2, 1, 3]], [2, 3, 1]], [[[]], []], [[[1, 2]], [1, None, 2]]],
   ['Mirroring a tree = swap the two children, then mirror each subtree.', 'Base case: null stays null.', 'node.left, node.right = f(node.right), f(node.left); return node.'],
   'If both subtrees are mirrored and then swapped, the whole tree is mirrored. The recursion does this at every node.',
   'O(n) time, O(h) space.',
   'def mirror(node):\n    if not node:\n        return None\n    node.left, node.right = mirror(node.right), mirror(node.left)\n    return node',
   'function mirror(node) {\n  if (!node) return null;\n  [node.left, node.right] = [mirror(node.right), mirror(node.left)];\n  return node;\n}',
   'static TreeNode mirror(TreeNode node) {\n    if (node == null) return null;\n    TreeNode l = mirror(node.left);\n    node.left = mirror(node.right);\n    node.right = l;\n    return node;\n}'),
 Q('td4', 'Longest cable in the network', 'Medium',
   'Office routers form a tree. Network latency is worst between the two routers that are farthest apart. Count that distance in cable hops (edges).',
   'Return the diameter: the number of edges on the longest path between any two nodes.',
   ['TreeNode'], 'int',
   [[[[1, 2, 3, 4, 5]], 3], [[[1, 2]], 1], [[[1]], 0], [[[1, 2, None, 3, 4, 5, None, None, 6]], 4]],
   ['The longest path passes through some "highest" node and goes down both sides.', 'At each node, path through it = height(left) + height(right). The helper returns the HEIGHT, and updates a global best.', 'def h(n): if not n: 0; l, r = h(n.left), h(n.right); best = max(best, l + r); return 1 + max(l, r).'],
   'For every node we know the heights of its subtrees from recursion, so the longest path bending at that node is l + r edges. We keep the biggest of these. The helper returns height so parents can use it.',
   'O(n) time, O(h) space.',
   'def longest_cable(root):\n    best = 0\n    def h(n):\n        nonlocal best\n        if not n:\n            return 0\n        l, r = h(n.left), h(n.right)\n        best = max(best, l + r)\n        return 1 + max(l, r)\n    h(root)\n    return best',
   'function longestCable(root) {\n  let best = 0;\n  const h = n => {\n    if (!n) return 0;\n    const l = h(n.left), r = h(n.right);\n    best = Math.max(best, l + r);\n    return 1 + Math.max(l, r);\n  };\n  h(root);\n  return best;\n}',
   'static int longestCable(TreeNode root) {\n    int[] best = {0};\n    h(root, best);\n    return best[0];\n}\nstatic int h(TreeNode n, int[] best) {\n    if (n == null) return 0;\n    int l = h(n.left, best), r = h(n.right, best);\n    best[0] = Math.max(best[0], l + r);\n    return 1 + Math.max(l, r);\n}'),
 ]),
# ------------------------------------------------------------------ 17
PAT('bst', 'Binary search tree', '🔍🌳', 'Trees',
 'In a BST every value in the left subtree is smaller than the node and every value in the right subtree is bigger. So you can search like binary search (go left or right), and an in-order walk visits values in sorted order.',
 'A library where each shelf sign says "books before M to the left, after M to the right".',
 ['Tree is a "BST" / "binary search tree"', '"k-th smallest", "sorted order"', '"validate", "is it a BST"', '"range", "between low and high", "lowest common ancestor in a BST"'],
 [('BST property', 'left subtree < node < right subtree, for every node (not just direct children).'),
  ('In-order', 'Left, node, right. On a BST this gives values in increasing order.'),
  ('Bounds', 'Valid range (low, high) a node\'s value must lie in, passed down while validating.'),
  ('LCA', 'Lowest common ancestor: the deepest node that has both targets below it (or is one of them).')],
 ['Compare the target with node.val.', 'Smaller → go left. Bigger → go right. Equal → found.', 'For sorted order, do in-order traversal.', 'Prune: skip a whole subtree if its range cannot contain what you need.'],
 'O(h) for search (h = height; log n if balanced), O(n) for full traversal.',
 [('Search loop', 'while node and node.val != x:\n    node = node.left if x < node.val else node.right', 'while (node && node.val !== x) node = x < node.val ? node.left : node.right;', 'while (node != null && node.val != x) node = x < node.val ? node.left : node.right;'),
  ('Minus / plus infinity', 'float("-inf"), float("inf")', '-Infinity, Infinity', 'Long.MIN_VALUE, Long.MAX_VALUE'),
  ('Explicit stack', 'st = []', 'const st = [];', 'Deque<TreeNode> st = new ArrayDeque<>();'),
  ('In-order recursion', 'go(n.left); visit(n); go(n.right)', 'go(n.left); visit(n); go(n.right);', 'go(n.left); visit(n); go(n.right);')],
 ('''def inorder(node, out):
    if not node:
        return
    inorder(node.left, out)
    out.append(node.val)        # values come out sorted
    inorder(node.right, out)

def search(node, x):
    while node and node.val != x:
        node = node.left if x < node.val else node.right
    return node''',
  '''function inorder(node, out) {
  if (!node) return;
  inorder(node.left, out);
  out.push(node.val);          // values come out sorted
  inorder(node.right, out);
}
function search(node, x) {
  while (node && node.val !== x) node = x < node.val ? node.left : node.right;
  return node;
}''',
  '''static void inorder(TreeNode node, List<Integer> out) {
    if (node == null) return;
    inorder(node.left, out);
    out.add(node.val);          // values come out sorted
    inorder(node.right, out);
}
static TreeNode search(TreeNode node, int x) {
    while (node != null && node.val != x) node = x < node.val ? node.left : node.right;
    return node;
}'''),
 ['Validating by comparing only with direct children: a grandchild can still break the rule.', 'Using int bounds in Java when values can be Integer.MIN/MAX: use long or null bounds.'],
 [
 Q('bst1', 'Is the price index valid?', 'Medium',
   'A shop stores product prices in a BST so it can search fast. After a buggy import, you must check that the tree is still a valid BST (strictly smaller on the left, strictly bigger on the right).',
   'Return true if the tree is a valid binary search tree.',
   ['TreeNode'], 'boolean',
   [[[[2, 1, 3]], True], [[[5, 1, 4, None, None, 3, 6]], False], [[[5, 4, 6, None, None, 3, 7]], False], [[[1]], True], [[[]], True]],
   ['Each node must lie inside a range (low, high) that comes from ALL its ancestors.', 'Going left, the node\'s value becomes the new high; going right, it becomes the new low.', 'def ok(n, lo, hi): if not n: True; if not lo < n.val < hi: False; return ok(n.left, lo, n.val) and ok(n.right, n.val, hi).'],
   'In [5,4,6,null,null,3,7] the 3 is fine next to its parent 6 but sits in 5\'s right subtree, so it must be > 5. Passing bounds down catches that; checking only parent and child does not.',
   'O(n) time, O(h) space.',
   'def valid_index(root):\n    def ok(n, lo, hi):\n        if not n:\n            return True\n        if not (lo < n.val < hi):\n            return False\n        return ok(n.left, lo, n.val) and ok(n.right, n.val, hi)\n    return ok(root, float("-inf"), float("inf"))',
   'function validIndex(root) {\n  const ok = (n, lo, hi) => {\n    if (!n) return true;\n    if (!(lo < n.val && n.val < hi)) return false;\n    return ok(n.left, lo, n.val) && ok(n.right, n.val, hi);\n  };\n  return ok(root, -Infinity, Infinity);\n}',
   'static boolean validIndex(TreeNode root) {\n    return ok(root, Long.MIN_VALUE, Long.MAX_VALUE);\n}\nstatic boolean ok(TreeNode n, long lo, long hi) {\n    if (n == null) return true;\n    if (n.val <= lo || n.val >= hi) return false;\n    return ok(n.left, lo, n.val) && ok(n.right, n.val, hi);\n}'),
 Q('bst2', 'The k-th cheapest product', 'Medium',
   'Products are stored in a BST by price. A "budget picks" widget wants the k-th cheapest price.',
   'Return the k-th smallest value (1-based) in the BST.',
   ['TreeNode', 'int'], 'int',
   [[[[3, 1, 4, None, 2], 1], 1], [[[5, 3, 6, 2, 4, None, None, 1], 3], 3], [[[2, 1, 3], 3], 3], [[[1], 1], 1]],
   ['In-order on a BST gives sorted values.', 'Stop as soon as you have visited k nodes; no need to visit everything.', 'Iterative in-order: go left pushing nodes; pop one, k −= 1, if k == 0 return it; go right.'],
   'In-order visits values in increasing order, so the k-th visited node is the answer. Using an explicit stack lets us stop early after k steps.',
   'O(h + k) time, O(h) space.',
   'def kth_cheapest(root, k):\n    st, node = [], root\n    while st or node:\n        while node:\n            st.append(node)\n            node = node.left\n        node = st.pop()\n        k -= 1\n        if k == 0:\n            return node.val\n        node = node.right',
   'function kthCheapest(root, k) {\n  const st = [];\n  let node = root;\n  while (st.length || node) {\n    while (node) { st.push(node); node = node.left; }\n    node = st.pop();\n    if (--k === 0) return node.val;\n    node = node.right;\n  }\n}',
   'static int kthCheapest(TreeNode root, int k) {\n    Deque<TreeNode> st = new ArrayDeque<>();\n    TreeNode node = root;\n    while (!st.isEmpty() || node != null) {\n        while (node != null) { st.push(node); node = node.left; }\n        node = st.pop();\n        if (--k == 0) return node.val;\n        node = node.right;\n    }\n    return -1;\n}'),
 Q('bst3', 'Common manager of two employees', 'Medium',
   'Employee IDs are stored in a BST. For two IDs p and q, HR wants the lowest manager that both report to (a person can be their own "manager" here).',
   'Return the value of the lowest common ancestor of p and q in the BST (both exist).',
   ['TreeNode', 'int', 'int'], 'int',
   [[[[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8], 6], [[[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4], 2], [[[2, 1], 2, 1], 2], [[[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5], 4]],
   ['If both values are smaller than the node, the answer is in the left subtree; if both are bigger, in the right.', 'Otherwise they split here (or one equals the node): this node is the answer.', 'while node: if p < v and q < v: left; elif p > v and q > v: right; else return v.'],
   'The BST order tells us which side each target is on. The first node where they are not on the same side is the lowest node that has both below it.',
   'O(h) time, O(1) space.',
   'def common_manager(root, p, q):\n    node = root\n    while node:\n        if p < node.val and q < node.val:\n            node = node.left\n        elif p > node.val and q > node.val:\n            node = node.right\n        else:\n            return node.val',
   'function commonManager(root, p, q) {\n  let node = root;\n  while (node) {\n    if (p < node.val && q < node.val) node = node.left;\n    else if (p > node.val && q > node.val) node = node.right;\n    else return node.val;\n  }\n}',
   'static int commonManager(TreeNode root, int p, int q) {\n    TreeNode node = root;\n    while (node != null) {\n        if (p < node.val && q < node.val) node = node.left;\n        else if (p > node.val && q > node.val) node = node.right;\n        else return node.val;\n    }\n    return -1;\n}'),
 Q('bst4', 'Sales in a price band', 'Easy',
   'A BST holds the prices of items sold today. The owner asks: what is the total of all sales priced between lo and hi (inclusive)?',
   'Return the sum of values in the BST that lie in [lo, hi].',
   ['TreeNode', 'int', 'int'], 'int',
   [[[[10, 5, 15, 3, 7, None, 18], 7, 15], 32], [[[10, 5, 15, 3, 7, 13, 18, 1, None, 6], 6, 10], 23], [[[], 1, 2], 0], [[[5], 5, 5], 5]],
   ['Use the BST order to skip whole subtrees.', 'If node.val < lo, nothing on its left can be in range: only go right. If node.val > hi, only go left.', 'f(n): if not n: 0; if n.val < lo: f(n.right); if n.val > hi: f(n.left); else n.val + f(left) + f(right).'],
   'Plain DFS would visit every node. The BST property lets us prune: values left of a too-small node are even smaller, so that subtree is skipped.',
   'O(n) worst case, much less when the range is narrow.',
   'def band_sales(n, lo, hi):\n    if not n:\n        return 0\n    if n.val < lo:\n        return band_sales(n.right, lo, hi)\n    if n.val > hi:\n        return band_sales(n.left, lo, hi)\n    return n.val + band_sales(n.left, lo, hi) + band_sales(n.right, lo, hi)',
   'function bandSales(n, lo, hi) {\n  if (!n) return 0;\n  if (n.val < lo) return bandSales(n.right, lo, hi);\n  if (n.val > hi) return bandSales(n.left, lo, hi);\n  return n.val + bandSales(n.left, lo, hi) + bandSales(n.right, lo, hi);\n}',
   'static int bandSales(TreeNode n, int lo, int hi) {\n    if (n == null) return 0;\n    if (n.val < lo) return bandSales(n.right, lo, hi);\n    if (n.val > hi) return bandSales(n.left, lo, hi);\n    return n.val + bandSales(n.left, lo, hi) + bandSales(n.right, lo, hi);\n}'),
 ]),
# ------------------------------------------------------------------ 18
PAT('tk', 'Heap: top K', '🏆', 'Heaps',
 'A heap (priority queue) always gives you the smallest (or largest) item in O(log n). To keep the top K items, keep a MIN-heap of size K: whenever it grows past K, pop the smallest. What remains are the K biggest. Also great for "always combine the two smallest".',
 'A leaderboard that only shows the top 10: a new score enters only if it beats the weakest score on the board, which is then kicked off.',
 ['"k largest / k smallest / k-th largest"', '"top k frequent", "k closest"', '"always take the smallest / largest next"', 'Streaming data where sorting everything is wasteful'],
 [('Heap', 'A tree stored in an array where the parent is always ≤ its children (min-heap). The minimum is at index 0.'),
  ('Push / pop', 'Add an item or remove the min, both O(log n).'),
  ('Min-heap of size k', 'Keeps the k LARGEST items; its top is the k-th largest.'),
  ('Max-heap', 'Python has only min-heaps: push −x to fake a max-heap.'),
  ('Priority queue', 'Java\'s name for a heap: PriorityQueue.')],
 ['Create an empty min-heap.', 'For each item: push it; if size > k: pop.', 'The heap now holds the k largest; heap[0] is the k-th largest.'],
 'O(n log k) time, O(k) space.',
 [('Make a heap', 'import heapq; h = []', 'const h = new Heap((a, b) => a < b);   // no built-in: small class included', 'PriorityQueue<Integer> h = new PriorityQueue<>();'),
  ('Push', 'heapq.heappush(h, x)', 'h.push(x);', 'h.add(x);'),
  ('Pop smallest', 'heapq.heappop(h)', 'h.pop()', 'h.poll()'),
  ('Peek smallest', 'h[0]', 'h.peek()', 'h.peek()'),
  ('Max-heap', 'push -x', 'new Heap((a, b) => a > b)', 'new PriorityQueue<>(Collections.reverseOrder())'),
  ('Heap of pairs', 'heappush(h, (dist, x, y))', 'new Heap((a, b) => a[0] < b[0])', 'new PriorityQueue<>((a, b) -> a[0] - b[0])')],
 ('''import heapq
def top_k(a, k):
    h = []
    for x in a:
        heapq.heappush(h, x)
        if len(h) > k:
            heapq.heappop(h)     # drop the smallest
    return h                     # k largest; h[0] = k-th largest''',
  H + '''function topK(a, k) {
  const h = new Heap((x, y) => x < y);   // min-heap
  for (const x of a) {
    h.push(x);
    if (h.size > k) h.pop();             // drop the smallest
  }
  return h.a;                            // k largest; h.peek() = k-th largest
}''',
  '''static List<Integer> topK(int[] a, int k) {
    PriorityQueue<Integer> h = new PriorityQueue<>();   // min-heap
    for (int x : a) {
        h.add(x);
        if (h.size() > k) h.poll();                     // drop the smallest
    }
    return new ArrayList<>(h);                          // k largest
}'''),
 ['Using a max-heap of all n items for top-k: works, but O(n log n) and O(n) memory.', 'Forgetting that Python heapq is a MIN-heap.'],
 [
 Q('tk1', 'Score of the k-th topper', 'Medium',
   'A coaching institute wants the k-th highest score in a mock test to set the cutoff for its top batch. Scores can repeat.',
   'Return the k-th largest element (counting duplicates).',
   ['int[]', 'int'], 'int',
   [[[[3, 2, 1, 5, 6, 4], 2], 5], [[[3, 2, 3, 1, 2, 4, 5, 5, 6], 4], 4], [[[1], 1], 1], [[[7, 7, 7], 2], 7]],
   ['Keep only the k biggest scores seen so far.', 'A min-heap of size k: its top is the smallest of the top k, i.e. the k-th largest.', 'push each; if size > k: pop; return heap[0].'],
   'Sorting is O(n log n). The heap of size k keeps the work at O(n log k), and the smallest of the k kept scores is the cutoff.',
   'O(n log k) time, O(k) space.',
   'import heapq\ndef kth_topper(scores, k):\n    h = []\n    for s in scores:\n        heapq.heappush(h, s)\n        if len(h) > k:\n            heapq.heappop(h)\n    return h[0]',
   H + 'function kthTopper(scores, k) {\n  const h = new Heap();\n  for (const s of scores) {\n    h.push(s);\n    if (h.size > k) h.pop();\n  }\n  return h.peek();\n}',
   'static int kthTopper(int[] scores, int k) {\n    PriorityQueue<Integer> h = new PriorityQueue<>();\n    for (int s : scores) {\n        h.add(s);\n        if (h.size() > k) h.poll();\n    }\n    return h.peek();\n}'),
 Q('tk2', 'Top k trending hashtags', 'Medium',
   'From today\'s posts you have a list of hashtags (with repeats). Show the k most used hashtags.',
   'Return the k most frequent strings in any order (the answer is unique).',
   ['String[]', 'int'], 'List<String>',
   [[[['dhoom', 'cricket', 'dhoom', 'exam', 'cricket', 'dhoom'], 2], ['dhoom', 'cricket']], [[['a'], 1], ['a']], [[['x', 'y', 'y', 'z', 'z', 'z'], 1], ['z']], [[['p', 'q', 'q', 'r', 'r', 'r', 's', 's', 's', 's'], 3], ['s', 'r', 'q']]],
   ['First count each hashtag (hash map).', 'Then keep the top k by count with a min-heap of (count, tag) of size k.', 'for tag, c in counts: push (c, tag); if size > k: pop. Return the tags in the heap.'],
   'Two patterns combined: counting with a map, then top-k with a heap ordered by count. The heap evicts the least used tag whenever it holds more than k.',
   'O(n + m log k) for m distinct tags.',
   'import heapq\nfrom collections import Counter\ndef trending(tags, k):\n    h = []\n    for tag, c in Counter(tags).items():\n        heapq.heappush(h, (c, tag))\n        if len(h) > k:\n            heapq.heappop(h)\n    return [tag for c, tag in h]',
   H + 'function trending(tags, k) {\n  const cnt = new Map();\n  for (const t of tags) cnt.set(t, (cnt.get(t) || 0) + 1);\n  const h = new Heap((a, b) => a[0] < b[0]);\n  for (const [tag, c] of cnt) {\n    h.push([c, tag]);\n    if (h.size > k) h.pop();\n  }\n  return h.a.map(x => x[1]);\n}',
   'static List<String> trending(String[] tags, int k) {\n    Map<String, Integer> cnt = new HashMap<>();\n    for (String t : tags) cnt.merge(t, 1, Integer::sum);\n    PriorityQueue<String> h = new PriorityQueue<>((a, b) -> cnt.get(a) - cnt.get(b));\n    for (String tag : cnt.keySet()) {\n        h.add(tag);\n        if (h.size() > k) h.poll();\n    }\n    return new ArrayList<>(h);\n}', uo=1),
 Q('tk3', 'k nearest restaurants', 'Medium',
   'A food app has restaurant coordinates relative to you at (0, 0). Show the k closest ones (straight-line distance).',
   'Return the k points closest to the origin, in any order (the answer is unique).',
   ['int[][]', 'int'], 'int[][]',
   [[[[[1, 3], [-2, 2]], 1], [[-2, 2]]], [[[[3, 3], [5, -1], [-2, 4]], 2], [[3, 3], [-2, 4]]], [[[[0, 1], [1, 0]], 2], [[0, 1], [1, 0]]], [[[[1, 1], [2, 2], [3, 3], [0, 0]], 2], [[0, 0], [1, 1]]]],
   ['Compare squared distances x² + y² (no square root needed).', 'Keep the k closest with a MAX-heap of size k: pop the farthest when it grows past k.', 'Python: push (−dist, x, y). Java: PriorityQueue ordered by −dist.'],
   'To keep the k SMALLEST we evict the largest, so this time we need a max-heap. Square roots are unnecessary because squaring keeps the order of distances.',
   'O(n log k) time, O(k) space.',
   'import heapq\ndef nearest_restaurants(pts, k):\n    h = []\n    for x, y in pts:\n        heapq.heappush(h, (-(x * x + y * y), x, y))\n        if len(h) > k:\n            heapq.heappop(h)\n    return [[x, y] for d, x, y in h]',
   H + 'function nearestRestaurants(pts, k) {\n  const d = p => p[0] * p[0] + p[1] * p[1];\n  const h = new Heap((a, b) => d(a) > d(b));   // max-heap by distance\n  for (const p of pts) {\n    h.push(p);\n    if (h.size > k) h.pop();\n  }\n  return h.a;\n}',
   'static int[][] nearestRestaurants(int[][] pts, int k) {\n    PriorityQueue<int[]> h = new PriorityQueue<>((a, b) -> (b[0] * b[0] + b[1] * b[1]) - (a[0] * a[0] + a[1] * a[1]));\n    for (int[] p : pts) {\n        h.add(p);\n        if (h.size() > k) h.poll();\n    }\n    return h.toArray(new int[0][]);\n}', uo=1),
 Q('tk4', 'Cheapest way to join video clips', 'Medium',
   'A video editor joins clips two at a time; joining clips of length a and b costs a + b and makes one clip of length a + b. All clips must end up as one video.',
   'Return the minimum total cost to join all clips into one.',
   ['int[]'], 'int',
   [[[[2, 4, 3]], 14], [[[1, 8, 3, 5]], 30], [[[5]], 0], [[[1, 1, 1, 1]], 8]],
   ['Long clips get re-added every time they are part of a join, so join the SHORT ones first.', 'Always take the two smallest: a min-heap gives them in O(log n).', 'heapify; while len > 1: a = pop, b = pop; cost += a + b; push a + b.'],
   'This is the Huffman-coding idea. Each join adds the merged length to the cost again later, so keeping big numbers out of early merges minimises the total. The heap always hands us the two smallest.',
   'O(n log n) time, O(n) space.',
   'import heapq\ndef join_cost(clips):\n    h = list(clips)\n    heapq.heapify(h)\n    cost = 0\n    while len(h) > 1:\n        a = heapq.heappop(h)\n        b = heapq.heappop(h)\n        cost += a + b\n        heapq.heappush(h, a + b)\n    return cost',
   H + 'function joinCost(clips) {\n  const h = new Heap();\n  clips.forEach(c => h.push(c));\n  let cost = 0;\n  while (h.size > 1) {\n    const s = h.pop() + h.pop();\n    cost += s;\n    h.push(s);\n  }\n  return cost;\n}',
   'static int joinCost(int[] clips) {\n    PriorityQueue<Integer> h = new PriorityQueue<>();\n    for (int c : clips) h.add(c);\n    int cost = 0;\n    while (h.size() > 1) {\n        int s = h.poll() + h.poll();\n        cost += s;\n        h.add(s);\n    }\n    return cost;\n}'),
 ]),
# ------------------------------------------------------------------ 19
PAT('km', 'Heap: K-way merge', '🔀', 'Heaps',
 'You have K sorted lists and need one sorted output (or the k-th item of it). Put the FIRST item of each list in a min-heap. Repeatedly pop the smallest, output it, and push the next item from the same list.',
 'K cashier queues merging into one exit: whoever is at the front of any queue with the earliest token goes next.',
 ['"merge k sorted lists / arrays / files"', '"k-th smallest in a sorted matrix"', '"smallest range that covers one item from each list"', 'Several sorted inputs, one combined order'],
 [('K-way merge', 'Merging K sorted sequences at once instead of two at a time.'),
  ('Heap entry', 'A tuple (value, which list, index in that list) so you know what to push next.'),
  ('Frontier', 'The current smallest unused item of each list: exactly what sits in the heap.'),
  ('Two-list merge', 'The K = 2 case needs no heap: just compare the two fronts.')],
 ['Push (list[i][0], i, 0) for every non-empty list.', 'While the heap is not empty: pop (v, i, j); output v.', 'If list i has an item j + 1, push (list[i][j + 1], i, j + 1).'],
 'O(N log K) for N total items, O(K) space.',
 [('Push a tuple', 'heappush(h, (v, i, j))', 'h.push([v, i, j]);   // Heap compares [0]', 'h.add(new int[]{v, i, j});'),
  ('Pop a tuple', 'v, i, j = heappop(h)', 'const [v, i, j] = h.pop();', 'int[] t = h.poll();'),
  ('Compare by first item', 'tuples compare by first item', 'new Heap((a, b) => a[0] < b[0])', 'new PriorityQueue<>((a, b) -> a[0] - b[0])'),
  ('Linked list tail append', 'tail.next = node; tail = node', 'tail.next = node; tail = node;', 'tail.next = node; tail = node;')],
 ('''import heapq
def merge_k(lists):
    h = [(l[0], i, 0) for i, l in enumerate(lists) if l]
    heapq.heapify(h)
    out = []
    while h:
        v, i, j = heapq.heappop(h)
        out.append(v)
        if j + 1 < len(lists[i]):
            heapq.heappush(h, (lists[i][j + 1], i, j + 1))
    return out''',
  H + '''function mergeK(lists) {
  const h = new Heap((a, b) => a[0] < b[0]);
  lists.forEach((l, i) => { if (l.length) h.push([l[0], i, 0]); });
  const out = [];
  while (h.size) {
    const [v, i, j] = h.pop();
    out.push(v);
    if (j + 1 < lists[i].length) h.push([lists[i][j + 1], i, j + 1]);
  }
  return out;
}''',
  '''static List<Integer> mergeK(int[][] lists) {
    PriorityQueue<int[]> h = new PriorityQueue<>((a, b) -> a[0] - b[0]);
    for (int i = 0; i < lists.length; i++)
        if (lists[i].length > 0) h.add(new int[]{lists[i][0], i, 0});
    List<Integer> out = new ArrayList<>();
    while (!h.isEmpty()) {
        int[] t = h.poll();
        out.add(t[0]);
        int i = t[1], j = t[2] + 1;
        if (j < lists[i].length) h.add(new int[]{lists[i][j], i, j});
    }
    return out;
}'''),
 ['Pushing whole lists into the heap (O(N log N)) instead of only the fronts.', 'Python: equal values make heapq compare the next tuple element; include the list index so it never compares nodes or lists.'],
 [
 Q('km1', 'Merge two sorted attendance lists', 'Easy',
   'Two lab sessions produced attendance lists, each a linked list sorted by roll number. Merge them into one sorted list for the register.',
   'Merge the two sorted linked lists into one sorted list and return its head.',
   ['ListNode', 'ListNode'], 'ListNode',
   [[[[1, 2, 4], [1, 3, 4]], [1, 1, 2, 3, 4, 4]], [[[], []], []], [[[], [0]], [0]], [[[5, 10], [1, 2, 3]], [1, 2, 3, 5, 10]]],
   ['K = 2: no heap needed, just compare the two fronts.', 'Use a dummy node and a tail pointer to build the result.', 'while a and b: attach the smaller, advance it; tail.next = a or b (the leftover).'],
   'Each step takes the smaller front item, which keeps the result sorted. When one list runs out, the rest of the other is already sorted and is attached in one step.',
   'O(n + m) time, O(1) space.',
   'def merge_lists(a, b):\n    dummy = tail = ListNode()\n    while a and b:\n        if a.val <= b.val:\n            tail.next, a = a, a.next\n        else:\n            tail.next, b = b, b.next\n        tail = tail.next\n    tail.next = a or b\n    return dummy.next',
   'function mergeLists(a, b) {\n  const dummy = new ListNode();\n  let tail = dummy;\n  while (a && b) {\n    if (a.val <= b.val) { tail.next = a; a = a.next; }\n    else { tail.next = b; b = b.next; }\n    tail = tail.next;\n  }\n  tail.next = a || b;\n  return dummy.next;\n}',
   'static ListNode mergeLists(ListNode a, ListNode b) {\n    ListNode dummy = new ListNode(0), tail = dummy;\n    while (a != null && b != null) {\n        if (a.val <= b.val) { tail.next = a; a = a.next; }\n        else { tail.next = b; b = b.next; }\n        tail = tail.next;\n    }\n    tail.next = a != null ? a : b;\n    return dummy.next;\n}'),
 Q('km2', 'Merge logs from k servers', 'Medium',
   'Each of k servers wrote its log timestamps in sorted order. Build one combined sorted timeline.',
   'Merge k sorted arrays into one sorted list.',
   ['int[][]'], 'List<Integer>',
   [[[[[1, 4, 5], [1, 3, 4], [2, 6]]], [1, 1, 2, 3, 4, 4, 5, 6]], [[[]], []], [[[[], [1]]], [1]], [[[[5], [1, 9], [3, 4, 10]]], [1, 3, 4, 5, 9, 10]]],
   ['The next smallest timestamp is always the front of some server\'s log.', 'Keep one entry per server in a min-heap: (value, server, index).', 'push fronts; pop smallest → output; push the next item from that server.'],
   'The heap only ever holds k items (one per server), so each of the N pops and pushes costs O(log k). That beats merging pairs one after another.',
   'O(N log k) time, O(k) space.',
   'import heapq\ndef merge_logs(logs):\n    h = [(l[0], i, 0) for i, l in enumerate(logs) if l]\n    heapq.heapify(h)\n    out = []\n    while h:\n        v, i, j = heapq.heappop(h)\n        out.append(v)\n        if j + 1 < len(logs[i]):\n            heapq.heappush(h, (logs[i][j + 1], i, j + 1))\n    return out',
   H + 'function mergeLogs(logs) {\n  const h = new Heap((a, b) => a[0] < b[0]);\n  logs.forEach((l, i) => { if (l.length) h.push([l[0], i, 0]); });\n  const out = [];\n  while (h.size) {\n    const [v, i, j] = h.pop();\n    out.push(v);\n    if (j + 1 < logs[i].length) h.push([logs[i][j + 1], i, j + 1]);\n  }\n  return out;\n}',
   'static List<Integer> mergeLogs(int[][] logs) {\n    PriorityQueue<int[]> h = new PriorityQueue<>((a, b) -> a[0] - b[0]);\n    for (int i = 0; i < logs.length; i++) if (logs[i].length > 0) h.add(new int[]{logs[i][0], i, 0});\n    List<Integer> out = new ArrayList<>();\n    while (!h.isEmpty()) {\n        int[] t = h.poll();\n        out.add(t[0]);\n        if (t[2] + 1 < logs[t[1]].length) h.add(new int[]{logs[t[1]][t[2] + 1], t[1], t[2] + 1});\n    }\n    return out;\n}'),
 Q('km3', 'k-th cheapest seat in the price grid', 'Medium',
   'A stadium\'s seat prices form an n × n grid where every row and every column is sorted ascending. Find the k-th cheapest seat price.',
   'Return the k-th smallest element in the row- and column-sorted matrix.',
   ['int[][]', 'int'], 'int',
   [[[[[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8], 13], [[[[-5]], 1], -5], [[[[1, 2], [1, 3]], 2], 1], [[[[1, 2], [3, 4]], 3], 3]],
   ['Each row is a sorted list: this is a K-way merge of n rows.', 'You only need to pop k times; the k-th pop is the answer.', 'push (row[0], r, 0) for each row; pop k−1 times pushing the next in that row; the next pop / top is the answer.'],
   'Treat rows as sorted lists and merge them lazily. We stop after k pops instead of merging everything. (A binary search on the value range also works.)',
   'O(k log n) time, O(n) space.',
   'import heapq\ndef kth_seat(m, k):\n    h = [(row[0], r, 0) for r, row in enumerate(m)]\n    heapq.heapify(h)\n    for _ in range(k - 1):\n        v, r, c = heapq.heappop(h)\n        if c + 1 < len(m[r]):\n            heapq.heappush(h, (m[r][c + 1], r, c + 1))\n    return h[0][0]',
   H + 'function kthSeat(m, k) {\n  const h = new Heap((a, b) => a[0] < b[0]);\n  m.forEach((row, r) => h.push([row[0], r, 0]));\n  for (let i = 1; i < k; i++) {\n    const [, r, c] = h.pop();\n    if (c + 1 < m[r].length) h.push([m[r][c + 1], r, c + 1]);\n  }\n  return h.peek()[0];\n}',
   'static int kthSeat(int[][] m, int k) {\n    PriorityQueue<int[]> h = new PriorityQueue<>((a, b) -> a[0] - b[0]);\n    for (int r = 0; r < m.length; r++) h.add(new int[]{m[r][0], r, 0});\n    for (int i = 1; i < k; i++) {\n        int[] t = h.poll();\n        if (t[2] + 1 < m[t[1]].length) h.add(new int[]{m[t[1]][t[2] + 1], t[1], t[2] + 1});\n    }\n    return h.peek()[0];\n}'),
 Q('km4', 'One meeting time that suits every team', 'Hard',
   'Each team has a sorted list of time slots (minutes) when they are free. You want the smallest window [a, b] that contains at least one free slot from EVERY team. Ties: the window with the smaller start wins.',
   'Given k sorted lists, return the smallest range [a, b] that includes at least one number from each list.',
   ['int[][]'], 'int[]',
   [[[[[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]], [20, 24]], [[[[1, 2, 3], [1, 2, 3], [1, 2, 3]]], [1, 1]], [[[[10, 20], [15]]], [10, 15]], [[[[1, 5], [2, 6], [3, 7]]], [1, 3]]],
   ['Keep exactly one slot per team in a min-heap, and track the current maximum of those slots.', 'The current window is [heap min, current max]. To shrink it, advance the team that holds the minimum.', 'pop (v, i, j); update best with [v, mx]; if team i has no more slots stop; push its next slot and update mx.'],
   'At every step the heap holds one candidate per team, so [min, max] always covers all teams. Only moving the minimum forward can make the window smaller; when the team with the minimum runs out, no better window exists.',
   'O(N log k) time, O(k) space.',
   'import heapq\ndef meeting_window(lists):\n    h = [(l[0], i, 0) for i, l in enumerate(lists)]\n    heapq.heapify(h)\n    mx = max(l[0] for l in lists)\n    best = [h[0][0], mx]\n    while True:\n        v, i, j = heapq.heappop(h)\n        if mx - v < best[1] - best[0]:\n            best = [v, mx]\n        if j + 1 == len(lists[i]):\n            return best\n        nxt = lists[i][j + 1]\n        mx = max(mx, nxt)\n        heapq.heappush(h, (nxt, i, j + 1))',
   H + 'function meetingWindow(lists) {\n  const h = new Heap((a, b) => a[0] < b[0]);\n  let mx = -Infinity;\n  lists.forEach((l, i) => { h.push([l[0], i, 0]); mx = Math.max(mx, l[0]); });\n  let best = [h.peek()[0], mx];\n  for (;;) {\n    const [v, i, j] = h.pop();\n    if (mx - v < best[1] - best[0]) best = [v, mx];\n    if (j + 1 === lists[i].length) return best;\n    const nxt = lists[i][j + 1];\n    mx = Math.max(mx, nxt);\n    h.push([nxt, i, j + 1]);\n  }\n}',
   'static int[] meetingWindow(int[][] lists) {\n    PriorityQueue<int[]> h = new PriorityQueue<>((a, b) -> a[0] - b[0]);\n    int mx = Integer.MIN_VALUE;\n    for (int i = 0; i < lists.length; i++) { h.add(new int[]{lists[i][0], i, 0}); mx = Math.max(mx, lists[i][0]); }\n    int[] best = {h.peek()[0], mx};\n    while (true) {\n        int[] t = h.poll();\n        if (mx - t[0] < best[1] - best[0]) best = new int[]{t[0], mx};\n        if (t[2] + 1 == lists[t[1]].length) return best;\n        int nxt = lists[t[1]][t[2] + 1];\n        mx = Math.max(mx, nxt);\n        h.add(new int[]{nxt, t[1], t[2] + 1});\n    }\n}'),
 ]),
# ------------------------------------------------------------------ 20
PAT('gd', 'DFS: grids & connected parts', '🗺️', 'Graphs',
 'A grid is a graph where each cell connects to its 4 neighbours. To find "regions" (islands, areas, groups), start a DFS from an unvisited cell and spread to every connected cell of the same kind, marking them visited. Each fresh start is a new region.',
 'Paint bucket in MS Paint: click one pixel and the colour spreads to every touching pixel of the same colour.',
 ['Grid / matrix of land-water, colours, 0-1', '"number of islands / regions / groups / provinces"', '"flood fill", "paint", "area of the largest…"', '"connected", "reachable", "spread"'],
 [('Graph', 'Things (nodes) and connections (edges). A grid cell is a node; touching cells are edges.'),
  ('DFS', 'Depth-first search: go as deep as possible along one path before backtracking.'),
  ('Visited', 'Mark cells already explored so you never loop forever.'),
  ('Connected component', 'A group of nodes all reachable from each other.'),
  ('Directions', 'The 4 moves (up, down, left, right) as (dr, dc) pairs.')],
 ['For every cell: if it is the right kind and not visited → count += 1 and DFS from it.', 'DFS(r, c): if out of the grid, wrong kind, or visited → return.', 'Mark visited, then DFS the 4 neighbours.'],
 'O(rows × cols) time and space.',
 [('4 directions', 'for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):', 'for (const [dr, dc] of [[1,0],[-1,0],[0,1],[0,-1]])', 'int[][] D = {{1,0},{-1,0},{0,1},{0,-1}};'),
  ('Inside the grid?', '0 <= r < R and 0 <= c < C', 'r >= 0 && r < R && c >= 0 && c < C', 'r >= 0 && r < R && c >= 0 && c < C'),
  ('Visited grid', 'seen = [[False] * C for _ in range(R)]', 'const seen = grid.map(row => row.map(() => false));', 'boolean[][] seen = new boolean[R][C];'),
  ('Char of a row string', 'grid[r][c]', 'grid[r][c]', 'grid[r].charAt(c)'),
  ('Copy a 2D grid', '[row[:] for row in g]', 'g.map(row => [...row])', 'Arrays.stream(g).map(int[]::clone).toArray(int[][]::new)')],
 ('''def count_regions(grid):
    R, C = len(grid), len(grid[0])
    seen = [[False] * C for _ in range(R)]
    def dfs(r, c):
        if not (0 <= r < R and 0 <= c < C) or seen[r][c] or grid[r][c] != "1":
            return
        seen[r][c] = True
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            dfs(r + dr, c + dc)
    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == "1" and not seen[r][c]:
                count += 1
                dfs(r, c)
    return count''',
  '''function countRegions(grid) {
  const R = grid.length, C = grid[0].length;
  const seen = Array.from({ length: R }, () => new Array(C).fill(false));
  const dfs = (r, c) => {
    if (r < 0 || r >= R || c < 0 || c >= C || seen[r][c] || grid[r][c] !== "1") return;
    seen[r][c] = true;
    dfs(r + 1, c); dfs(r - 1, c); dfs(r, c + 1); dfs(r, c - 1);
  };
  let count = 0;
  for (let r = 0; r < R; r++)
    for (let c = 0; c < C; c++)
      if (grid[r][c] === "1" && !seen[r][c]) { count++; dfs(r, c); }
  return count;
}''',
  '''static int countRegions(String[] grid) {
    int R = grid.length, C = grid[0].length(), count = 0;
    boolean[][] seen = new boolean[R][C];
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++)
            if (grid[r].charAt(c) == '1' && !seen[r][c]) { count++; dfs(grid, seen, r, c); }
    return count;
}
static void dfs(String[] g, boolean[][] seen, int r, int c) {
    if (r < 0 || r >= g.length || c < 0 || c >= g[0].length() || seen[r][c] || g[r].charAt(c) != '1') return;
    seen[r][c] = true;
    dfs(g, seen, r + 1, c); dfs(g, seen, r - 1, c); dfs(g, seen, r, c + 1); dfs(g, seen, r, c - 1);
}'''),
 ['Checking bounds AFTER reading grid[r][c] → index error.', 'Marking visited after the recursive calls → infinite recursion.'],
 [
 Q('gd1', 'Count the islands on the map', 'Medium',
   'A satellite image of a coast is a grid of "1" (land) and "0" (water). Land cells touching up, down, left or right form one island. Count the islands.',
   'Each row is a string of "0"/"1". Return the number of islands.',
   ['String[]'], 'int',
   [[[['11110', '11010', '11000', '00000']], 1], [[['11000', '11000', '00100', '00011']], 3], [[['0']], 0], [[['101', '010', '101']], 5]],
   ['Each unvisited land cell you find starts a NEW island.', 'From it, DFS marks the whole island visited so it is not counted again.', 'for every cell: if "1" and not seen: count += 1; dfs(r, c) marking all connected land.'],
   'The outer loop finds island starts; the DFS "sinks" the rest of that island. Diagonal cells do not connect, which is why the 3×3 checkerboard has 5 islands.',
   'O(R × C) time and space.',
   'def count_islands(grid):\n    R, C = len(grid), len(grid[0])\n    seen = [[False] * C for _ in range(R)]\n    def dfs(r, c):\n        if not (0 <= r < R and 0 <= c < C) or seen[r][c] or grid[r][c] != "1":\n            return\n        seen[r][c] = True\n        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n            dfs(r + dr, c + dc)\n    count = 0\n    for r in range(R):\n        for c in range(C):\n            if grid[r][c] == "1" and not seen[r][c]:\n                count += 1\n                dfs(r, c)\n    return count',
   'function countIslands(grid) {\n  const R = grid.length, C = grid[0].length;\n  const seen = Array.from({ length: R }, () => new Array(C).fill(false));\n  const dfs = (r, c) => {\n    if (r < 0 || r >= R || c < 0 || c >= C || seen[r][c] || grid[r][c] !== "1") return;\n    seen[r][c] = true;\n    dfs(r + 1, c); dfs(r - 1, c); dfs(r, c + 1); dfs(r, c - 1);\n  };\n  let count = 0;\n  for (let r = 0; r < R; r++)\n    for (let c = 0; c < C; c++)\n      if (grid[r][c] === "1" && !seen[r][c]) { count++; dfs(r, c); }\n  return count;\n}',
   'static int countIslands(String[] grid) {\n    int R = grid.length, C = grid[0].length(), count = 0;\n    boolean[][] seen = new boolean[R][C];\n    for (int r = 0; r < R; r++)\n        for (int c = 0; c < C; c++)\n            if (grid[r].charAt(c) == \'1\' && !seen[r][c]) { count++; sink(grid, seen, r, c); }\n    return count;\n}\nstatic void sink(String[] g, boolean[][] seen, int r, int c) {\n    if (r < 0 || r >= g.length || c < 0 || c >= g[0].length() || seen[r][c] || g[r].charAt(c) != \'1\') return;\n    seen[r][c] = true;\n    sink(g, seen, r + 1, c); sink(g, seen, r - 1, c); sink(g, seen, r, c + 1); sink(g, seen, r, c - 1);\n}'),
 Q('gd2', 'Paint bucket tool', 'Easy',
   'You are coding the paint bucket in a drawing app. Clicking pixel (r, c) recolours it and every pixel connected to it (4 directions) that had the same original colour.',
   'Return the image after flood-filling from (r, c) with newColor.',
   ['int[][]', 'int', 'int', 'int'], 'int[][]',
   [[[[[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2], [[2, 2, 2], [2, 2, 0], [2, 0, 1]]], [[[[0, 0, 0], [0, 0, 0]], 0, 0, 0], [[0, 0, 0], [0, 0, 0]]], [[[[0, 1], [1, 0]], 0, 0, 5], [[5, 1], [1, 0]]], [[[[3]], 0, 0, 7], [[7]]]],
   ['Remember the original colour of the clicked pixel.', 'DFS to neighbours that still have the original colour, recolouring as you go.', 'If old == new, return at once (otherwise the DFS never stops: recoloured cells still look "old").'],
   'Recolouring a pixel also marks it as visited, because it no longer matches the old colour. The only trap is old == new, where nothing would change and the recursion would loop.',
   'O(R × C) time and space.',
   'def paint_bucket(img, r, c, new):\n    old = img[r][c]\n    if old == new:\n        return img\n    R, C = len(img), len(img[0])\n    def dfs(r, c):\n        if 0 <= r < R and 0 <= c < C and img[r][c] == old:\n            img[r][c] = new\n            dfs(r + 1, c); dfs(r - 1, c); dfs(r, c + 1); dfs(r, c - 1)\n    dfs(r, c)\n    return img',
   'function paintBucket(img, r, c, nw) {\n  const old = img[r][c];\n  if (old === nw) return img;\n  const dfs = (r, c) => {\n    if (r < 0 || r >= img.length || c < 0 || c >= img[0].length || img[r][c] !== old) return;\n    img[r][c] = nw;\n    dfs(r + 1, c); dfs(r - 1, c); dfs(r, c + 1); dfs(r, c - 1);\n  };\n  dfs(r, c);\n  return img;\n}',
   'static int[][] paintBucket(int[][] img, int r, int c, int nw) {\n    int old = img[r][c];\n    if (old != nw) fill(img, r, c, old, nw);\n    return img;\n}\nstatic void fill(int[][] img, int r, int c, int old, int nw) {\n    if (r < 0 || r >= img.length || c < 0 || c >= img[0].length || img[r][c] != old) return;\n    img[r][c] = nw;\n    fill(img, r + 1, c, old, nw); fill(img, r - 1, c, old, nw); fill(img, r, c + 1, old, nw); fill(img, r, c - 1, old, nw);\n}'),
 Q('gd3', 'Biggest plot of farmland', 'Medium',
   'A land survey grid marks 1 for farmland and 0 for rock. Connected farmland (4 directions) forms one plot. A buyer wants the area of the largest plot.',
   'Return the size of the largest connected group of 1s (0 if none).',
   ['int[][]'], 'int',
   [[[[[0, 0, 1, 0, 0], [0, 1, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 1]]], 4], [[[[0, 0, 0]]], 0], [[[[1, 1], [1, 1]]], 4], [[[[1, 0, 1], [0, 1, 0]]], 1]],
   ['Same as counting islands, but each DFS RETURNS the size of what it explored.', 'size = 1 + the sizes returned by the 4 neighbours.', 'best = max(best, dfs(r, c)) for each unvisited land cell. Set visited cells to 0 to avoid a seen grid.'],
   'The DFS now combines answers (like tree DFS): a cell\'s region size is itself plus what each neighbour adds. Setting cells to 0 marks them visited so nothing is counted twice.',
   'O(R × C) time and space.',
   'def biggest_plot(g):\n    R, C = len(g), len(g[0])\n    def dfs(r, c):\n        if not (0 <= r < R and 0 <= c < C) or g[r][c] != 1:\n            return 0\n        g[r][c] = 0\n        return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)\n    return max(dfs(r, c) for r in range(R) for c in range(C))',
   'function biggestPlot(g) {\n  const R = g.length, C = g[0].length;\n  const dfs = (r, c) => {\n    if (r < 0 || r >= R || c < 0 || c >= C || g[r][c] !== 1) return 0;\n    g[r][c] = 0;\n    return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1);\n  };\n  let best = 0;\n  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) best = Math.max(best, dfs(r, c));\n  return best;\n}',
   'static int biggestPlot(int[][] g) {\n    int best = 0;\n    for (int r = 0; r < g.length; r++)\n        for (int c = 0; c < g[0].length; c++) best = Math.max(best, area(g, r, c));\n    return best;\n}\nstatic int area(int[][] g, int r, int c) {\n    if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] != 1) return 0;\n    g[r][c] = 0;\n    return 1 + area(g, r + 1, c) + area(g, r - 1, c) + area(g, r, c + 1) + area(g, r, c - 1);\n}'),
 Q('gd4', 'Friend circles in the hostel', 'Medium',
   'In a hostel of n students, know[i][j] = 1 if students i and j know each other directly. Friends of friends are in the same circle. How many separate friend circles are there?',
   'Given an n × n adjacency matrix, return the number of connected components.',
   ['int[][]'], 'int',
   [[[[[1, 1, 0], [1, 1, 0], [0, 0, 1]]], 2], [[[[1, 0, 0], [0, 1, 0], [0, 0, 1]]], 3], [[[[1]]], 1], [[[[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 1], [1, 0, 1, 1]]], 1]],
   ['This is islands on a general graph: students are nodes, know[i][j] = 1 are edges.', 'For each unvisited student, start a DFS that visits everyone reachable; count the starts.', 'dfs(i): seen[i] = True; for j in range(n): if know[i][j] and not seen[j]: dfs(j).'],
   'Grids are just one kind of graph. Here neighbours come from the matrix row instead of 4 directions, but the "count how many times a fresh DFS starts" idea is identical. (Union-Find also solves it.)',
   'O(n²) time, O(n) space.',
   'def friend_circles(know):\n    n = len(know)\n    seen = [False] * n\n    def dfs(i):\n        seen[i] = True\n        for j in range(n):\n            if know[i][j] and not seen[j]:\n                dfs(j)\n    count = 0\n    for i in range(n):\n        if not seen[i]:\n            count += 1\n            dfs(i)\n    return count',
   'function friendCircles(know) {\n  const n = know.length, seen = new Array(n).fill(false);\n  const dfs = i => {\n    seen[i] = true;\n    for (let j = 0; j < n; j++) if (know[i][j] && !seen[j]) dfs(j);\n  };\n  let count = 0;\n  for (let i = 0; i < n; i++) if (!seen[i]) { count++; dfs(i); }\n  return count;\n}',
   'static int friendCircles(int[][] know) {\n    boolean[] seen = new boolean[know.length];\n    int count = 0;\n    for (int i = 0; i < know.length; i++) if (!seen[i]) { count++; visit(know, seen, i); }\n    return count;\n}\nstatic void visit(int[][] know, boolean[] seen, int i) {\n    seen[i] = true;\n    for (int j = 0; j < know.length; j++) if (know[i][j] == 1 && !seen[j]) visit(know, seen, j);\n}'),
 ]),
]
