"""Gargey Codes: 🔮 Tarot Trials of the Code Sect (v1.23).

Branching, cultivation-novel style. Each trial is one problem (two sum, duplicates, reversing, k-th largest, palindrome,
search). It is laid out as a spread of tarot cards, and every card is a different approach (array brute force, hashmap,
sort + two pointers, BST, set, stack, linked list, recursion, heap, deque, binary search…). Drawing a card branches into
that approach's own steps (mcq / msq / out / code, same format as content16) and its own program. The program solves the
example, then a big input, and prints the "qi spent", an honest count of the basic operations, so the cards can be
compared. Mastering cards raises Gargey's cultivation realm. verify12.py runs everything."""
from content16 import M, MS, O, C

TRIALS = []

REALMS = [(0, '🪨 Mortal'), (2, '💨 Qi Condensation'), (5, '🏯 Foundation Establishment'), (9, '🟡 Golden Core'),
          (13, '👶 Nascent Soul'), (17, '⚡ Soul Transformation'), (21, '☁️ Immortal Coder')]


def TR(id, title, emoji, problem, scene, footer, cards):
    for c in cards:
        c['id'] = '%s_%s' % (id, c['key'])
        for i, s in enumerate(c['steps']):
            s['id'] = '%s_s%d' % (c['id'], i + 1)
        c['program'] = c['program'].strip('\n') + '\n' + footer.strip('\n')
    TRIALS.append({'id': id, 'title': title, 'emoji': emoji, 'problem': problem, 'scene': scene, 'cards': cards})


def K(key, arcana, art, name, ds, time, space, flavor, program, steps):
    return {'key': key, 'arcana': arcana, 'art': art, 'name': name, 'ds': ds, 'time': time, 'space': space,
            'flavor': flavor, 'program': program, 'steps': steps}


CMP = '''from functools import cmp_to_key
ops = 0
def cmp(a, b):
    global ops
    ops += 1
    return (a > b) - (a < b)
'''

# ======================================================================================================
TR('tr1', 'The Sect Entrance Exam', '💎', 'Two Sum: find the positions of two numbers that add up to the target.',
   'Gargey kneels at the gate of the Code Sect. The Elder throws spirit stones on the floor, [11, 2, 15, 7, 4, 9], and says: "Find two stones whose power adds up to 9. Then do it again with 2000 stones. Your technique decides your rank." Four tarot cards float in front of him. Each is a different path to the same answer.',
'''stones = [11, 2, 15, 7, 4, 9]
print("pair for 9:", two_sum(stones, 9)[0])
big = list(range(1, 4000, 2))
pair, spent = two_sum(big, 7996)
print("big test, 2000 stones:", pair, "| qi spent:", spent)''',
[K('fool', '0 · The Fool', '🃏', 'Hundred-Pair Brute Force Palm', 'Array, two nested loops', 'O(n²)', 'O(1)',
   'The Fool tries every pair, one by one. It always works, never needs memory, and is slow enough to make the Elder fall asleep.',
'''def two_sum(nums, target):
    ops = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            ops += 1
            if nums[i] + nums[j] == target:
                return (i, j), ops
    return None, ops''',
 [M('With 2000 stones, roughly how many pairs can brute force check in the worst case?',
    ['About 2,000,000 (n × (n − 1) / 2)', 'About 2000', 'About 4000', 'About 11 (log₂ 2000)'], 0,
    '2000 × 1999 / 2 = 1,999,000 pairs. That is the O(n²) wall: double the stones and the work goes up 4 times.'),
  C('The inner loop', 'Write the inner loop so each pair is checked once and a stone never pairs with itself.',
    'def two_sum(nums, target):\n    for i in range(len(nums)):\n        @@\n            if nums[i] + nums[j] == target:\n                return (i, j)\nprint(two_sum([11, 2, 15, 7], 9))',
    'Loop j from i + 1 to the end of nums.', 'for j in range(i + 1, len(nums)):',
    [(r'^for j in range\(i\+1,len\(nums\)\):$', 'for j in range(i + 1, len(nums)):')],
    'Starting at i + 1 skips the pairs you already checked and stone i itself. Output: (1, 3).',
    wrong=['for j in range(len(nums)):', 'for j in range(i, len(nums)):'])]),
 K('magician', 'I · The Magician', '🪄', 'Memory Palace of Complements', 'Hashmap (dict)', 'O(n)', 'O(n)',
   'The Magician remembers every stone in a hashmap. For each new stone he asks: "Have I already seen the one I need?" One pass. Instant answers. The interviewers\' favourite card.',
'''def two_sum(nums, target):
    seen = {}
    ops = 0
    for i, x in enumerate(nums):
        ops += 1
        if target - x in seen:
            return (seen[target - x], i), ops
        seen[x] = i
    return None, ops''',
 [MS('Which statements about the hashmap approach are true? (Select all that apply.)',
     ['It makes one pass over the stones: O(n)', 'It uses O(n) extra memory for the dict', 'The input must be sorted first', 'Checking before storing stops a stone from pairing with itself', 'It needs two nested loops'], [0, 1, 3],
     'Memory is traded for speed: each lookup is O(1) on average. If you stored x first, then 4 + 4 = 8 could wrongly use the same stone twice.'),
  C('Ask the memory palace', 'Check whether the stone we need is already in seen.',
    'def two_sum(nums, target):\n    seen = {}\n    for i, x in enumerate(nums):\n        @@\n            return (seen[target - x], i)\n        seen[x] = i\nprint(two_sum([11, 2, 15, 7], 9))',
    'Write the if line: is target - x a key in seen?', 'if target - x in seen:',
    [(r'^if target-x in seen:$', 'if target - x in seen:')],
    'The complement (target − x) is the partner stone. Output: (1, 3).', wrong=['if x in seen:', 'if target in seen:'])]),
 K('lovers', 'VI · The Lovers', '💞', 'Twin Pointer Convergence', 'Sort + two pointers', 'O(n log n)', 'O(n)',
   'The Lovers line the stones up by power, then walk towards each other from both ends. Too weak? The left one steps forward. Too strong? The right one steps back. (The qi count includes the sort.)',
CMP + '''def two_sum(nums, target):
    global ops
    ops = 0
    pairs = sorted([(x, i) for i, x in enumerate(nums)], key=cmp_to_key(cmp))
    lo, hi = 0, len(pairs) - 1
    while lo < hi:
        ops += 1
        s = pairs[lo][0] + pairs[hi][0]
        if s == target:
            return tuple(sorted((pairs[lo][1], pairs[hi][1]))), ops
        if s < target:
            lo += 1
        else:
            hi -= 1
    return None, ops''',
 [O('Trace the two pointers. What does this print?', '''nums = [1, 3, 4, 6, 9]
lo, hi, target, moves = 0, len(nums) - 1, 13, []
while lo < hi:
    s = nums[lo] + nums[hi]
    if s == target:
        break
    if s < target:
        lo += 1
        moves.append("lo")
    else:
        hi -= 1
        moves.append("hi")
print(nums[lo], nums[hi], moves)''',
    ["4 9 ['lo', 'lo']", "3 9 ['lo']", "4 9 ['hi', 'lo']", "6 9 ['lo', 'lo', 'lo']"], 0,
    '1+9=10 is too small, so lo moves. 3+9=12 is too small, so lo moves again. 4+9=13 is the target.'),
  C('Too weak? Step forward', 'Write the branch that moves the left pointer when the sum is too small.',
    'def has_pair(nums, target):\n    nums = sorted(nums)\n    lo, hi = 0, len(nums) - 1\n    while lo < hi:\n        s = nums[lo] + nums[hi]\n        if s == target:\n            return True\n        @@\n        else:\n            hi -= 1\n    return False\nprint(has_pair([11, 2, 15, 7], 9), has_pair([1, 2], 9))',
    'Two lines: if s is less than target, add 1 to lo.', 'if s < target:\n    lo += 1',
    [(r'^if s<target:lo\+=1$', 'if s < target: then lo += 1 on the next line')],
    'A bigger sum needs a bigger left number, and the list is sorted, so move right. Output: True False.',
    wrong=['if s > target:\n    lo += 1', 'if s < target:\n    hi -= 1'])]),
 K('tower', 'XVI · The Tower', '🗼', 'Binary Search Tree Pagoda', 'Binary search tree', 'O(n log n) if balanced, O(n²) if not', 'O(n)',
   'The Tower stacks stones into a binary search tree and searches it for each partner. On random stones it is fast. But the big test is already sorted, so the tree grows into one tall chain and the Tower collapses. Watch the qi.',
'''class Node:
    def __init__(self, v, i):
        self.v, self.i, self.left, self.right = v, i, None, None
def two_sum(nums, target):
    root, ops = None, 0
    for i, x in enumerate(nums):
        node, need = root, target - x
        while node:
            ops += 1
            if node.v == need:
                return (node.i, i), ops
            node = node.left if need < node.v else node.right
        new = Node(x, i)
        if root is None:
            root = new
            continue
        cur = root
        while True:
            ops += 1
            if x < cur.v:
                if cur.left is None:
                    cur.left = new
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = new
                    break
                cur = cur.right
    return None, ops''',
 [M('The big test feeds the tree stones that are already sorted (1, 3, 5, 7…). What happens to the tree?',
    ['Every stone goes to the right: it becomes a chain like a linked list, so each search is O(n)', 'It stays perfectly balanced: O(log n) per search', 'It sorts itself into a heap', 'Python raises an error'], 0,
    'A plain BST is only fast when it is balanced. Self-balancing trees (AVL, red-black: Java\'s TreeMap, C++\'s std::map) fix this.'),
  C('Go left', 'Insert v into the tree. Smaller values go to the left subtree.',
    'class Node:\n    def __init__(self, v):\n        self.v, self.left, self.right = v, None, None\ndef insert(root, v):\n    if root is None:\n        return Node(v)\n    if v < root.v:\n        @@\n    else:\n        root.right = insert(root.right, v)\n    return root\nroot = None\nfor x in [7, 2, 11]:\n    root = insert(root, x)\nprint(root.v, root.left.v, root.right.v)',
    'Set root.left to the result of inserting v into root.left.', 'root.left = insert(root.left, v)',
    [(r'^root\.left=insert\(root\.left,v\)$', 'root.left = insert(root.left, v)')],
    'Recursion returns the (possibly new) subtree, so you must store it. Output: 7 2 11.',
    wrong=['insert(root.left, v)', 'root.left = Node(v)'])])])

# ======================================================================================================
TR('tr2', 'The Clone Disciple', '🥷', 'Find the duplicate: one ID appears twice.',
   'Night falls on the sect. A demon has disguised itself as a disciple, so one disciple ID now appears twice: [4, 8, 15, 16, 23, 8]. The Elder hands Gargey the full register of 3001 disciples. "Find the impostor before sunrise." The cards turn over.',
'''ids = [4, 8, 15, 16, 23, 8]
print("impostor id:", find_dup(ids)[0])
big = list(range(3000)) + [2999]
dup, spent = find_dup(big)
print("big test, 3001 disciples:", dup, "| qi spent:", spent)''',
[K('fool', '0 · The Fool', '🃏', 'Face-to-Face Interrogation', 'Array, two nested loops', 'O(n²)', 'O(1)',
   'The Fool makes every disciple stare at every other disciple until two identical faces are found. No memory needed. All night needed.',
'''def find_dup(nums):
    ops = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            ops += 1
            if nums[i] == nums[j]:
                return nums[i], ops
    return None, ops''',
 [M('The impostor is the very LAST ID in the big register. Why is that the worst case for the Fool?',
    ['Every earlier pair is checked first, about n²/2 comparisons', 'Python lists are slower at the end', 'The last item cannot be compared', 'It is not the worst case: the Fool checks the end first'], 0,
    'The Fool finds a duplicate only when the loops reach it. With the pair at the end, almost every pair gets checked first.'),
  C('The stare-down', 'Write the comparison inside the two loops.',
    'def find_dup(nums):\n    for i in range(len(nums)):\n        for j in range(i + 1, len(nums)):\n            @@\n                return nums[i]\nprint(find_dup([4, 8, 15, 8]))',
    'Write the if line that checks whether nums[i] equals nums[j].', 'if nums[i] == nums[j]:',
    [(r'^if nums\[i\]==nums\[j\]:$', 'if nums[i] == nums[j]:')],
    '== compares; a single = would be a syntax error. Output: 8.', wrong=['if nums[i] = nums[j]:', 'if i == j:'])]),
 K('hermit', 'IX · The Hermit', '🏮', 'Lantern of Sorted Neighbours', 'Sort, then compare neighbours', 'O(n log n)', 'O(n) (O(1) if sorted in place)',
   'The Hermit lines everyone up by ID. After sorting, twins must stand side by side, so he only checks neighbours. (The qi count includes the sort.)',
CMP + '''def find_dup(nums):
    global ops
    ops = 0
    s = sorted(nums, key=cmp_to_key(cmp))
    for k in range(1, len(s)):
        ops += 1
        if s[k] == s[k - 1]:
            return s[k], ops
    return None, ops''',
 [O('What does this print?', '''s = sorted([4, 8, 15, 8, 4])
print([s[k] for k in range(1, len(s)) if s[k] == s[k - 1]])''',
    ['[4, 8]', '[8, 4]', '[4, 4, 8, 8]', '[8]'], 0,
    'Sorted: [4, 4, 8, 8, 15]. The neighbours that match are the 4s and the 8s, in sorted order.'),
  C('Check the neighbour', 'After sorting, compare each disciple with the one just before them.',
    'def find_dup(nums):\n    s = sorted(nums)\n    for k in range(1, len(s)):\n        @@\n            return s[k]\nprint(find_dup([23, 8, 15, 8]))',
    'Write the if line comparing s[k] with s[k - 1].', 'if s[k] == s[k - 1]:',
    [(r'^if s\[k\]==s\[k-1\]:$', 'if s[k] == s[k - 1]:')],
    'The loop starts at 1, so s[k - 1] always exists. Output: 8.', wrong=['if s[k] == s[k + 1]:', 'if s[k] == k:'])]),
 K('star', 'XVII · The Star', '⭐', 'Starlight Set of Seen Souls', 'Hash set', 'O(n)', 'O(n)',
   'The Star remembers every soul it has seen. The moment a soul appears a second time, it shines. One pass, done before midnight.',
'''def find_dup(nums):
    seen = set()
    ops = 0
    for x in nums:
        ops += 1
        if x in seen:
            return x, ops
        seen.add(x)
    return None, ops''',
 [MS('Which statements about the set approach are true? (Select all that apply.)',
     ['It is one pass: O(n) time', 'It uses O(n) extra memory', 'It changes the order of the original list', 'It stops as soon as the first repeat appears', 'It needs the IDs to be small numbers'], [0, 1, 3],
     'The set never touches the original list, and it works for any hashable IDs: strings, huge numbers, tuples.'),
  C('Remember the soul', 'Not seen before? Remember it.',
    'def find_dup(nums):\n    seen = set()\n    for x in nums:\n        if x in seen:\n            return x\n        @@\nprint(find_dup([4, 8, 15, 8]))',
    'Add x to the set seen.', 'seen.add(x)',
    [(r'^seen\.add\(x\)$', 'seen.add(x)')],
    'Sets use add (lists use append). Output: 8.', wrong=['seen.append(x)', 'seen = {x}'])]),
 K('wheel', 'X · Wheel of Fortune', '🎡', 'Wheel of Numbered Slots', 'Counting array (direct addressing)', 'O(n + k)', 'O(k), k = largest ID',
   'The Wheel has one slot for every possible ID. It flips a slot the first time an ID appears, and if the slot is already flipped, that is the impostor. Lightning fast, but only while the IDs are small.',
'''def find_dup(nums):
    ops = len(nums)
    seen = [False] * (max(nums) + 1)
    for x in nums:
        ops += 1
        if seen[x]:
            return x, ops
        seen[x] = True
    return None, ops''',
 [M('When does the counting-array card break down?',
    ['When IDs are huge, like 10¹², because the array would need a slot for every number up to the max', 'When the list has a duplicate', 'When there are more than 100 IDs', 'Never: it is always the best card'], 0,
    'Its memory is O(max ID), not O(n). For huge or non-number IDs, the Star (hash set) is the right card.'),
  C('Flip the slot', 'First time this ID appears: flip its slot.',
    'def find_dup(nums):\n    seen = [False] * (max(nums) + 1)\n    for x in nums:\n        if seen[x]:\n            return x\n        @@\nprint(find_dup([4, 8, 15, 8]))',
    'Mark slot x as seen (one line).', 'seen[x] = True',
    [(r'^seen\[x\]=true$', 'seen[x] = True')],
    'The ID itself is the index: that is direct addressing. Output: 8.', wrong=['seen.append(x)', 'seen[x] == True'])])])

# ======================================================================================================
TR('tr3', 'The Backwards Scroll', '📜', 'Reverse a sequence.',
   'In the forbidden library Gargey finds a scroll written backwards: ["dao", "the", "is", "rizz"]. Legend says reading it the right way round grants a technique. There is also a 500-word version. Four cards glow: four ways to turn a sequence around.',
'''scroll = ["dao", "the", "is", "rizz"]
print("decoded:", reverse(scroll)[0])
big = list(range(500))
out, spent = reverse(big)
print("big test, 500 words:", out[:3], "| qi spent:", spent)''',
[K('emperor', 'IV · The Emperor', '👑', 'Imperial Stack of Command', 'Stack', 'O(n)', 'O(n)',
   'The Emperor piles every word onto a stack, then takes them off from the top. Last in, first out, so the order flips by itself.',
'''def reverse(words):
    stack, out, ops = [], [], 0
    for w in words:
        stack.append(w)
        ops += 1
    while stack:
        out.append(stack.pop())
        ops += 1
    return out, ops''',
 [M('Why does pushing everything onto a stack and popping it all off reverse the order?',
    ['A stack is LIFO: the last word in is the first word out', 'A stack sorts its items', 'pop() takes from the bottom', 'It does not reverse; it keeps the order'], 0,
    'The first word goes in at the bottom and comes out last. That is why stacks power undo and the browser back button.'),
  C('Unstack', 'Move the top of the stack into out.',
    'def reverse(words):\n    stack = list(words)\n    out = []\n    while stack:\n        @@\n    return out\nprint(reverse(["dao", "the", "is", "rizz"]))',
    'Pop from stack and append the result to out (one line).', 'out.append(stack.pop())',
    [(r'^out\.append\(stack\.pop\(\)\)$', 'out.append(stack.pop())')],
    'pop() takes the last word, so out fills in reverse: ["rizz", "is", "the", "dao"].', wrong=['out.append(stack.pop(0))', 'out.append(stack)'])]),
 K('justice', 'XI · Justice', '⚖️', 'Balanced Twin Blades', 'Two pointers, swap in place', 'O(n)', 'O(1)',
   'Justice stands one blade at each end and swaps the two words, then both blades step inward. Half the steps, zero extra memory. (It changes the scroll itself, in place.)',
'''def reverse(words):
    lo, hi, ops = 0, len(words) - 1, 0
    while lo < hi:
        words[lo], words[hi] = words[hi], words[lo]
        lo += 1
        hi -= 1
        ops += 1
    return words, ops''',
 [O('What does this print?', '''a = [1, 2, 3, 4, 5]
lo, hi, swaps = 0, len(a) - 1, 0
while lo < hi:
    a[lo], a[hi] = a[hi], a[lo]
    lo, hi, swaps = lo + 1, hi - 1, swaps + 1
print(a, swaps)''',
    ['[5, 4, 3, 2, 1] 2', '[5, 4, 3, 2, 1] 5', '[5, 2, 3, 4, 1] 1', '[5, 4, 3, 2, 1] 3'], 0,
    'Swap 1↔5, then 2↔4. The middle 3 stays where it is, so it takes only n // 2 = 2 swaps.'),
  C('Swap the ends', 'Swap the two words at lo and hi in one line.',
    'def reverse(a):\n    lo, hi = 0, len(a) - 1\n    while lo < hi:\n        @@\n        lo += 1\n        hi -= 1\n    return a\nprint(reverse(["dao", "the", "is", "rizz"]))',
    'Swap a[lo] and a[hi] using tuple unpacking.', 'a[lo], a[hi] = a[hi], a[lo]',
    [(r'^a\[lo\],a\[hi\]=a\[hi\],a\[lo\]$', 'a[lo], a[hi] = a[hi], a[lo]')],
    'Python evaluates the right side first, so no temporary variable is needed. Output: ["rizz", "is", "the", "dao"].',
    wrong=['a[lo] = a[hi]\na[hi] = a[lo]', 'a[lo], a[hi] = a[lo], a[hi]'])]),
 K('hanged', 'XII · The Hanged Man', '🙃', 'Inverted Chain Technique', 'Linked list reversal', 'O(n)', 'O(1)',
   'The Hanged Man sees the world upside down. The scroll\'s words are chained, each pointing to the next, and he flips every arrow without moving a single word.',
'''class Node:
    def __init__(self, v, nxt=None):
        self.v, self.next = v, nxt
def reverse(words):
    head = None
    for w in reversed(words):
        head = Node(w, head)
    prev, cur, ops = None, head, 0
    while cur:
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
        ops += 1
    out = []
    while prev:
        out.append(prev.v)
        prev = prev.next
    return out, ops''',
 [MS('Which statements about reversing a linked list are true? (Select all that apply.)',
     ['Only the next pointers change; the words stay where they are in memory', 'You must save cur.next before you overwrite it', 'It needs a second list of the same size', 'At the end, prev is the new head', 'It takes O(n) time'], [0, 1, 3, 4],
     'Three pointers (prev, cur, nxt) are all the memory it needs. Forget to save nxt and the rest of the chain is lost.'),
  C('Save the path first', 'Before flipping cur\'s arrow, remember where it was going.',
    'class Node:\n    def __init__(self, v, nxt=None):\n        self.v, self.next = v, nxt\nprev, cur = None, Node("dao", Node("the", Node("is")))\nwhile cur:\n    @@\n    cur.next = prev\n    prev, cur = cur, nxt\nprint(prev.v, prev.next.v, prev.next.next.v)',
    'Store cur.next in nxt (one line).', 'nxt = cur.next',
    [(r'^nxt=cur\.next$', 'nxt = cur.next')],
    'Once cur.next = prev runs, the old next is gone unless you saved it. Output: is the dao.', wrong=['cur.next = nxt', 'nxt = prev'])]),
 K('death', 'XIII · Death', '💀', 'Cycle of Rebirth Recursion', 'Recursion (call stack)', 'O(n)', 'O(n) call stack',
   'Death swaps the outermost pair and hands the inner scroll to its next reincarnation, a smaller copy of the same problem. It is elegant, but each rebirth costs a frame on the call stack.',
'''import sys
sys.setrecursionlimit(5000)
def reverse(words):
    ops = 0
    def go(lo, hi):
        nonlocal ops
        if lo >= hi:
            return
        words[lo], words[hi] = words[hi], words[lo]
        ops += 1
        go(lo + 1, hi - 1)
    go(0, len(words) - 1)
    return words, ops''',
 [M('In Python, what happens if Death recurses once per pair on a 100,000-word scroll with the default settings?',
    ['RecursionError: the default limit is about 1000 nested calls', 'It is faster than the loop', 'Python turns it into a loop automatically', 'Nothing special'], 0,
    'Python does not optimise tail calls, and each call uses a stack frame. For big inputs, use the loop version (Justice).'),
  C('Know when to stop', 'Write the base case: stop when the two ends meet or cross.',
    'def go(a, lo, hi):\n    @@\n        return a\n    a[lo], a[hi] = a[hi], a[lo]\n    return go(a, lo + 1, hi - 1)\nprint(go([1, 2, 3, 4], 0, 3))',
    'Write the if line for the base case (lo has reached or passed hi).', 'if lo >= hi:',
    [(r'^if lo>=hi:$', 'if lo >= hi:')],
    'Without a base case, recursion never stops (RecursionError). Output: [4, 3, 2, 1].', wrong=['if lo > hi + 1:', 'if lo == 0:'])])])

# ======================================================================================================
TR('tr4', 'The Tournament of Ten Thousand Sects', '🏆', 'K-th largest: find the k-th strongest fighter.',
   'The great tournament. Fighter powers: [50, 90, 20, 70, 99, 10]. The Elder wants the 3rd strongest for the sect team, then the 10th strongest out of 5000 fighters. Here the qi counts every comparison between two fighters, sorting included.',
'''powers = [50, 90, 20, 70, 99, 10]
print("3rd strongest:", kth(powers, 3))
big = [(i * 7919) % 5003 for i in range(5000)]
OPS = 0
print("big test, 5000 fighters, k = 10:", kth(big, 10), "| qi spent:", OPS)''',
[K('fool', '0 · The Fool', '🃏', 'Repeat-the-Champion Fist', 'Array: find the max k times', 'O(n·k)', 'O(n)',
   'The Fool finds the strongest fighter, sends them home, and repeats k times. Fine for k = 3. Terrible for k = 2500.',
'''OPS = 0
class P:
    def __init__(self, v): self.v = v
    def __lt__(self, o):
        global OPS; OPS += 1; return self.v < o.v
    def __gt__(self, o):
        global OPS; OPS += 1; return self.v > o.v
    def __eq__(self, o):
        global OPS; OPS += 1; return self.v == o.v
def kth(nums, k):
    ps = [P(x) for x in nums]
    for _ in range(k):
        best = max(ps)
        ps.remove(best)
    return best.v''',
 [M('What is the time complexity of finding the max k times?',
    ['O(n · k): each round scans all the remaining fighters', 'O(log n)', 'O(n log n) no matter what k is', 'O(k)'], 0,
    'Each max() and remove() is O(n), done k times. When k is close to n, that becomes O(n²).'),
  C('Send the champion home', 'After finding the strongest, remove them from the list.',
    'def kth(nums, k):\n    ps = list(nums)\n    for _ in range(k):\n        best = max(ps)\n        @@\n    return best\nprint(kth([50, 90, 20, 70, 99, 10], 3))',
    'Remove best from ps (one line).', 'ps.remove(best)',
    [(r'^ps\.remove\(best\)$', 'ps.remove(best)')],
    'remove deletes the first matching value. Output: 70.', wrong=['ps.pop(best)', 'del best'])]),
 K('chariot', 'VII · The Chariot', '🐎', 'Grand Ranking Charge', 'Sort', 'O(n log n)', 'O(n)',
   'The Chariot ranks everyone from strongest to weakest and reads off position k. Simple, and it ranks far more fighters than needed.',
'''OPS = 0
class P:
    def __init__(self, v): self.v = v
    def __lt__(self, o):
        global OPS; OPS += 1; return self.v < o.v
def kth(nums, k):
    return sorted([P(x) for x in nums], reverse=True)[k - 1].v''',
 [MS('Which statements about the sorting approach are true? (Select all that apply.)',
     ['It costs O(n log n) whatever k is', 'After sorting in reverse, the k-th largest is at index k - 1', 'It is the best choice when you need the k largest values, in order, for many different k', 'It is O(n) because sorting is linear', 'sorted() does not change the original list'], [0, 1, 2, 4],
     'Sorting once and asking many questions is a fair deal. Python\'s sort (Timsort) is O(n log n) and returns a new list.'),
  C('Rank and pick', 'Return the k-th largest value.',
    'def kth(nums, k):\n    @@\nprint(kth([50, 90, 20, 70, 99, 10], 3))',
    'Sort nums from largest to smallest and return the item at index k - 1 (one line).', 'return sorted(nums, reverse=True)[k - 1]',
    [(r'^return sorted\(nums,reverse=true\)\[k-1\]$', 'return sorted(nums, reverse=True)[k - 1]')],
    'Index k - 1, because lists start at 0. Output: 70.', alts=[], wrong=['return sorted(nums)[k - 1]', 'return sorted(nums, reverse=True)[k]'])]),
 K('priestess', 'II · The High Priestess', '🌙', 'Inner Circle of K Guardians', 'Min-heap of size k', 'O(n log k)', 'O(k)',
   'The High Priestess keeps only the k strongest in her inner circle (a min-heap). When a newcomer pushes the circle past k, the weakest member is thrown out. In the end, the weakest of the circle is the k-th strongest.',
'''import heapq
OPS = 0
class P:
    def __init__(self, v): self.v = v
    def __lt__(self, o):
        global OPS; OPS += 1; return self.v < o.v
def kth(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, P(x))
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0].v''',
 [O('What does this print?', '''import heapq
heap = []
for x in [50, 90, 20, 70, 99]:
    heapq.heappush(heap, x)
    if len(heap) > 2:
        heapq.heappop(heap)
print(sorted(heap), heap[0])''',
    ['[90, 99] 90', '[20, 50] 20', '[70, 90] 70', '[90, 99] 99'], 0,
    'The circle keeps only the 2 strongest: 90 and 99. Its smallest member, heap[0] = 90, is the 2nd largest.'),
  C('Guard the circle size', 'Throw out the weakest when the circle grows past k.',
    'import heapq\ndef kth(nums, k):\n    heap = []\n    for x in nums:\n        heapq.heappush(heap, x)\n        @@\n            heapq.heappop(heap)\n    return heap[0]\nprint(kth([50, 90, 20, 70, 99, 10], 3))',
    'Write the if line: the heap has more than k items.', 'if len(heap) > k:',
    [(r'^if len\(heap\)>k:$', 'if len(heap) > k:')],
    'The heap never holds more than k items, so each push and pop is O(log k). Output: 70.', wrong=['if len(heap) >= k:', 'if heap[0] > k:'])])])

# ======================================================================================================
TR('tr5', 'The Mirror Formation', '🪞', 'Palindrome: does it read the same both ways?',
   'The sect\'s protective formation only opens for words that read the same forwards and backwards. "racecar" works. "sigma" does not. Then the Elder writes a 3001-letter formation on the gate. Three cards answer the call.',
'''print("racecar:", is_pal("racecar")[0], "| sigma:", is_pal("sigma")[0])
big = "a" * 1500 + "b" + "a" * 1500
ok, spent = is_pal(big)
print("big test, 3001 letters:", ok, "| qi spent:", spent)''',
[K('sun', 'XIX · The Sun', '☀️', 'Blazing Mirror Copy', 'Reversed copy (string slicing)', 'O(n)', 'O(n)',
   'The Sun makes a complete reflected copy and compares the two, letter by letter. It reads clearly, but it needs memory for the whole copy.',
'''def is_pal(s):
    ops = 0
    rev = []
    for ch in reversed(s):
        rev.append(ch)
        ops += 1
    for a, b in zip(s, rev):
        ops += 1
        if a != b:
            return False, ops
    return True, ops''',
 [M('What is the Python one-liner for the Sun\'s technique?', ['s == s[::-1]', 's == s.reverse()', 's == sorted(s)', 's[0] == s[-1]'], 0,
    's[::-1] builds a reversed copy. Strings have no .reverse() method, and checking only the ends is not enough.'),
  C('One-line mirror', 'Return whether s is a palindrome.',
    'def is_pal(s):\n    @@\nprint(is_pal("racecar"), is_pal("sigma"))',
    'Return whether s equals its reverse (use slicing).', 'return s == s[::-1]',
    [(r'^return s==s\[::-1\]$', 'return s == s[::-1]')],
    'Short and clear, but O(n) extra memory for the copy. Output: True False.', wrong=['return s == s.reverse()', 'return s[0] == s[-1]'])]),
 K('temperance', 'XIV · Temperance', '🏺', 'Two Rivers Meeting', 'Two pointers', 'O(n)', 'O(1)',
   'Temperance pours from both ends towards the middle, comparing as it goes. No copy at all, and it stops the moment two letters disagree.',
'''def is_pal(s):
    lo, hi, ops = 0, len(s) - 1, 0
    while lo < hi:
        ops += 1
        if s[lo] != s[hi]:
            return False, ops
        lo += 1
        hi -= 1
    return True, ops''',
 [O('What does this print?', '''s = "rizzir"
lo, hi, checks = 0, len(s) - 1, 0
while lo < hi:
    checks += 1
    if s[lo] != s[hi]:
        break
    lo, hi = lo + 1, hi - 1
print(checks, lo, hi)''',
    ['3 3 2', '3 2 3', '6 3 2', '2 2 3'], 0,
    'r=r, i=i, z=z: "rizzir" is a palindrome, so there is no break. After 3 checks the pointers cross (lo = 3, hi = 2) and the loop ends. Only n // 2 checks were needed.'),
  C('Compare the rivers', 'Stop as soon as the two ends disagree.',
    'def is_pal(s):\n    lo, hi = 0, len(s) - 1\n    while lo < hi:\n        @@\n            return False\n        lo += 1\n        hi -= 1\n    return True\nprint(is_pal("racecar"), is_pal("sigma"))',
    'Write the if line: the letters at lo and hi are different.', 'if s[lo] != s[hi]:',
    [(r'^if s\[lo\]!=s\[hi\]:$', 'if s[lo] != s[hi]:')],
    'This is O(1) extra memory and it exits early. Output: True False.', wrong=['if s[lo] == s[hi]:', 'if lo != hi:'])]),
 K('empress', 'III · The Empress', '🌸', 'Double-Gate Deque Garden', 'Deque (pop from both ends)', 'O(n)', 'O(n)',
   'The Empress loads every letter into a deque, a queue with two gates, then pulls one letter from each gate and compares them. It is the same idea as Temperance, with a data structure doing the bookkeeping.',
'''from collections import deque
def is_pal(s):
    d, ops = deque(), 0
    for ch in s:
        d.append(ch)
        ops += 1
    while len(d) > 1:
        ops += 1
        if d.popleft() != d.pop():
            return False, ops
    return True, ops''',
 [MS('Which statements about the deque card are true? (Select all that apply.)',
     ['popleft() and pop() are both O(1)', 'It uses O(n) extra memory for the deque', 'list.pop(0) would be just as fast', 'It works for any sequence, such as a list of words', 'It needs the letters to be sorted'], [0, 1, 3],
     'list.pop(0) shifts every other item (O(n)). A deque is built for fast removal at both ends.'),
  C('Two gates at once', 'Compare one letter from each end of the deque.',
    'from collections import deque\ndef is_pal(s):\n    d = deque(s)\n    while len(d) > 1:\n        @@\n            return False\n    return True\nprint(is_pal("racecar"), is_pal("sigma"))',
    'Write the if line: the letter popped from the left differs from the letter popped from the right.', 'if d.popleft() != d.pop():',
    [(r'^if d\.(popleft\(\)!=d\.pop|pop\(\)!=d\.popleft)\(\):$', 'if d.popleft() != d.pop():')],
    'Each check removes both end letters, so the loop always progresses. Output: True False.',
    alts=['if d.pop() != d.popleft():'], wrong=['if d.pop() != d.pop():', 'if d[0] != d[-1]:'])])])

# ======================================================================================================
TR('tr6', 'The Endless Library', '📚', 'Search: find the position of a value in a sorted list.',
   'The sect library holds 100,000 scrolls, numbered 0, 2, 4, … 199998, in order. The Elder wants scroll 199998, the very last one, and wants to know who can reach it with the least qi. A small shelf comes first: [3, 8, 15, 23, 42, 57].',
'''shelf = [3, 8, 15, 23, 42, 57]
print("index of 42:", find(shelf, 42)[0])
big = list(range(0, 200000, 2))
idx, spent = find(big, 199998)
print("big test, 100000 scrolls:", idx, "| qi spent:", spent)''',
[K('fool', '0 · The Fool', '🃏', 'Walk-Every-Shelf Steps', 'Linear scan', 'O(n)', 'O(1)',
   'The Fool walks shelf by shelf from the door. He ignores the fact that the scrolls are sorted. For the last scroll, that is 100,000 steps.',
'''def find(arr, target):
    for i, x in enumerate(arr):
        if x == target:
            return i, i + 1
    return -1, len(arr)''',
 [M('When is a linear scan actually the right card?',
    ['When the data is unsorted and you search it only once', 'When the data is sorted and huge', 'Never', 'When you search the same list a million times'], 0,
    'Sorting first costs O(n log n), and building a dict costs O(n) plus memory. For one search in unsorted data, O(n) is already the best you can do.'),
  C('Found it?', 'Return the index when the scroll matches.',
    'def find(arr, target):\n    for i, x in enumerate(arr):\n        @@\n            return i\n    return -1\nprint(find([3, 8, 15, 23, 42, 57], 42), find([3, 8], 5))',
    'Write the if line: x equals target.', 'if x == target:',
    [(r'^if x==target:$', 'if x == target:')],
    'Output: 4 -1 (-1 means "not found").', wrong=['if i == target:', 'if x = target:'])]),
 K('world', 'XXI · The World', '🌍', 'Halving Heavens Divination', 'Binary search', 'O(log n)', 'O(1)',
   'The World opens the library in the middle. Too small? The whole left half vanishes. Too big? The right half does. 100,000 scrolls fall in about 17 halvings.',
'''def find(arr, target):
    lo, hi, ops = 0, len(arr) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        ops += 1
        if arr[mid] == target:
            return mid, ops
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, ops''',
 [O('Trace the halvings. What does this print?', '''arr = [3, 8, 15, 23, 42, 57, 61]
lo, hi, mids = 0, len(arr) - 1, []
while lo <= hi:
    mid = (lo + hi) // 2
    mids.append(arr[mid])
    if arr[mid] == 57:
        break
    if arr[mid] < 57:
        lo = mid + 1
    else:
        hi = mid - 1
print(mids)''',
    ['[23, 57]', '[23, 42, 57]', '[3, 8, 15, 23, 42, 57]', '[42, 57]'], 0,
    'mid = 3 (23 is too small, so search the right half), then mid = (4 + 6) // 2 = 5, which is 57. Found in 2 looks.'),
  C('Find the middle', 'Pick the middle index between lo and hi.',
    'def find(arr, target):\n    lo, hi = 0, len(arr) - 1\n    while lo <= hi:\n        @@\n        if arr[mid] == target:\n            return mid\n        if arr[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\nprint(find([3, 8, 15, 23, 42, 57], 42))',
    'Set mid to the integer average of lo and hi (use //).', 'mid = (lo + hi) // 2',
    [(r'^mid=(\(lo\+hi\)//2|lo\+\(hi-lo\)//2)$', 'mid = (lo + hi) // 2')],
    '// is integer division, so mid is always a valid index. In Java or C++, write lo + (hi - lo) / 2 to avoid overflow. Output: 4.',
    alts=['mid = lo + (hi - lo) // 2'], wrong=['mid = (lo + hi) / 2', 'mid = hi // 2'])]),
 K('judgement', 'XX · Judgement', '📯', 'Final Index Judgement', 'Hashmap: value → position', 'O(n) to build, then O(1) per search', 'O(n)',
   'Judgement writes down where every scroll lives before anyone asks. Building that index costs a full pass. After that, every question is answered instantly, so it is worth it when the questions never stop.',
'''def find(arr, target):
    pos = {}
    ops = 0
    for i, x in enumerate(arr):
        pos[x] = i
        ops += 1
    ops += 1
    return pos.get(target, -1), ops''',
 [MS('When is building a value → index dict worth it? (Select all that apply.)',
     ['When you will search the same data many, many times', 'When the data is not sorted and you cannot sort it', 'When memory is extremely tight', 'When you search only once', 'When values must be found in O(1) each, after one setup pass'], [0, 1, 4],
     'Pay O(n) time and memory once, then every search is O(1). For a single search, the setup costs more than it saves.'),
  C('Write the index', 'Build a dict that maps each scroll number to its position.',
    'shelf = [3, 8, 15, 23, 42, 57]\n@@\nprint(pos[42], pos.get(5, -1))',
    'Build pos with a dict comprehension over enumerate(shelf), mapping x → i (one line).', 'pos = {x: i for i, x in enumerate(shelf)}',
    [(r'^pos=\{x:i for i,x in enumerate\(shelf\)\}$', 'pos = {x: i for i, x in enumerate(shelf)}')],
    'enumerate gives (index, value) pairs, so the dict maps value → index. Output: 4 -1.',
    wrong=['pos = {i: x for i, x in enumerate(shelf)}', 'pos = list(enumerate(shelf))'])])])

# ======================================================================================================
# v1.24: six more trials. A card may be 'cursed': a tempting approach that gives a WRONG answer on some input, kept to
# teach why it fails (verify12.py skips the same-answer check for cursed cards).
def cursed(card, why):
    card['cursed'] = why
    return card


TR('tr7', 'The Talisman Seals', '🧿', 'Valid brackets: is every opening seal closed by the right kind, in the right order?',
   'The sect\'s talismans are sealed with brackets. "({[]})" is a valid seal; "([)]" is a broken one that will explode. Then comes a talisman with 3000 seals. Three cards appear, and one of them glows a suspicious red.',
'''print("({[]}):", valid("({[]})")[0], "| ([)]:", valid("([)]")[0])
big = "(" * 1500 + ")" * 1500
ok, spent = valid(big)
print("big test, 3000 seals:", ok, "| qi spent:", spent)''',
[K('emperor', 'IV · The Emperor', '👑', 'Seal-Stack Command', 'Stack', 'O(n)', 'O(n)',
   'The Emperor pushes every opening seal onto a stack. Each closing seal must match the one on top, or the talisman is rejected on the spot.',
'''def valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack, ops = [], 0
    for ch in s:
        ops += 1
        if ch in "([{":
            stack.append(ch)
        elif not stack or stack.pop() != pairs[ch]:
            return False, ops
    return not stack, ops''',
 [O('What does this print?', '''stack = []
for ch in "([{}":
    if ch in "([{":
        stack.append(ch)
    else:
        stack.pop()
print(stack, len(stack) == 0)''',
    ["['(', '['] False", "[] True", "['(', '[', '{'] False", "['{'] False"], 0,
    '"}" pops the "{", so "(" and "[" are still waiting to be closed. A non-empty stack at the end means the seals are not valid.'),
  C('Nothing left open', 'After the loop, the seals are valid only if nothing is still open.',
    'def valid(s):\n    pairs = {")": "(", "]": "["}\n    stack = []\n    for ch in s:\n        if ch in "([":\n            stack.append(ch)\n        elif not stack or stack.pop() != pairs[ch]:\n            return False\n    @@\nprint(valid("([])"), valid("(("))',
    'Return True only if the stack is empty (one line).', 'return not stack',
    [(r'^return (not stack|len\(stack\)==0)$', 'return not stack')],
    'Without this, "((" would count as valid. Output: True False.', alts=['return len(stack) == 0'], wrong=['return True', 'return stack'])]),
 K('fool', '0 · The Fool', '🃏', 'Endless Erasure Ritual', 'Repeated string replace', 'O(n²)', 'O(n)',
   'The Fool keeps erasing "()", "[]" and "{}" pairs until nothing changes. If the talisman ends up blank, it was valid. It is correct, but each pass rereads the whole talisman.',
'''def valid(s):
    ops = 0
    while True:
        new = s.replace("()", "").replace("[]", "").replace("{}", "")
        ops += 3 * len(s)
        if new == s:
            return s == "", ops
        s = new''',
 [M('Why does the Fool burn so much qi on "((((…))))"?',
    ['Each pass removes only the innermost pair, so there are about n/2 passes and each one rereads the whole string: O(n²)', 'replace() is O(1), so the cost is fine', 'Python strings are slow at brackets', 'It only needs one pass'], 0,
    'Nested seals reveal one new pair per pass. n/2 passes × n characters = O(n²).'),
  C('Erase the pairs', 'Erase every "()" and "[]" pair from s.',
    'def valid(s):\n    while "()" in s or "[]" in s:\n        @@\n    return s == ""\nprint(valid("([])"), valid("([)]"))',
    'Set s to s with all "()" and then all "[]" removed (one line, chain two replace calls).', 's = s.replace("()", "").replace("[]", "")',
    [(r'^s=s(\.replace\("\(\)",""\)\.replace\("\[\]",""\)|\.replace\("\[\]",""\)\.replace\("\(\)",""\))$', 's = s.replace("()", "").replace("[]", "")')],
    'Strings cannot be changed in place, so you must store the new string back in s, or the loop never ends. Output: True False.',
    alts=['s = s.replace("[]", "").replace("()", "")'], wrong=['s.replace("()", "").replace("[]", "")', 's = s.replace("()", "")'])]),
 cursed(K('devil', 'XV · The Devil', '😈', 'Forbidden Depth Counter', 'One integer counter', 'O(n)', 'O(1)',
   'The Devil offers a deal: "Why use a stack? Just count +1 for every opener and -1 for every closer." It is fast and uses no memory, but it cannot tell ( from [. Watch what it says about "([)]".',
'''def valid(s):
    depth, ops = 0, 0
    for ch in s:
        ops += 1
        if ch in "([{":
            depth += 1
        else:
            depth -= 1
        if depth < 0:
            return False, ops
    return depth == 0, ops''',
 [M('The Devil says "([)]" is valid. Why is it wrong?',
    ['It only counts how many seals are open, not which kind, so it cannot see that ) closes a [', 'Integers overflow', 'It forgets to check the length', 'It is not wrong: "([)]" is valid'], 0,
    'For ONE kind of bracket, a counter is correct and O(1) space. For several kinds, you need a stack to remember the order.'),
  C('Closed too early', 'With a single bracket type, the counter works. But a closer before any opener must fail at once.',
    'def valid(s):\n    depth = 0\n    for ch in s:\n        depth += 1 if ch == "(" else -1\n        @@\n            return False\n    return depth == 0\nprint(valid("(())"), valid("())("))',
    'Write the if line: depth has gone below 0.', 'if depth < 0:',
    [(r'^if depth<0:$', 'if depth < 0:')],
    'In "())(" the third character closes something that was never opened, even though the totals balance at the end. Output: True False.',
    wrong=['if depth == 0:', 'if depth > 0:'])]),
   'It answers True for "([)]", which is a broken seal. A counter only works for one kind of bracket.')])

# ======================================================================================================
TR('tr8', 'The Thousand Stairs', '🪜', 'Climbing stairs: how many ways to climb n stairs taking 1 or 2 steps at a time?',
   'The sect\'s mountain has 25 stone stairs. A disciple may climb one or two stairs per step. The Elder asks: "In how many different ways can you reach the top?" (With 5 stairs, the answer is 8.) This is dynamic programming in disguise.',
'''print("ways to climb 5 stairs:", ways(5)[0])
total, spent = ways(25)
print("big test, 25 stairs:", total, "| qi spent:", spent)''',
[K('fool', '0 · The Fool', '🃏', 'Splitting Paths Recursion', 'Plain recursion', 'O(2ⁿ)', 'O(n) call stack',
   'The Fool says: "To reach stair n, I came from n−1 or n−2," and recurses into both, every time. He solves the same small stairs over and over.',
'''def ways(n):
    ops = 0
    def go(k):
        nonlocal ops
        ops += 1
        if k <= 1:
            return 1
        return go(k - 1) + go(k - 2)
    return go(n), ops''',
 [M('Why does the plain recursion burn so much qi?',
    ['It recomputes the same stairs again and again: the call tree doubles at every level (about 2ⁿ calls)', 'Recursion is always slow in Python', 'Adding numbers is expensive', 'It uses a hashmap'], 0,
    'go(23) is computed from both go(25)→go(24)→go(23) and go(25)→go(23), and the duplication compounds. 25 stairs take about 2.4 lakh calls.'),
  C('Two ways to arrive', 'Write the recursive step.',
    'def go(k):\n    if k <= 1:\n        return 1\n    @@\nprint(go(5))',
    'Return the ways from one stair below plus the ways from two stairs below.', 'return go(k - 1) + go(k - 2)',
    [(r'^return go\(k-1\)\+go\(k-2\)$', 'return go(k - 1) + go(k - 2)')],
    'Every climb ends with a 1-step or a 2-step, so the counts add up. These are the Fibonacci numbers: 8.',
    alts=['return go(k - 2) + go(k - 1)'.replace('go(k - 2) + go(k - 1)', 'go(k - 1) + go(k - 2)')], wrong=['return go(k - 1) * 2', 'return go(k - 1) + 1'])]),
 K('magician', 'I · The Magician', '🪄', 'Memory Scroll of Solved Stairs', 'Recursion + memo (hashmap)', 'O(n)', 'O(n)',
   'The Magician recurses like the Fool, but he writes every answer into a memo. The second time a stair comes up, he reads the answer instead of climbing again.',
'''def ways(n):
    memo, ops = {}, 0
    def go(k):
        nonlocal ops
        ops += 1
        if k <= 1:
            return 1
        if k not in memo:
            memo[k] = go(k - 1) + go(k - 2)
        return memo[k]
    return go(n), ops''',
 [O('How many calls does the memo version make for 4 stairs? What does this print?', '''memo, calls = {}, []
def go(k):
    calls.append(k)
    if k <= 1:
        return 1
    if k not in memo:
        memo[k] = go(k - 1) + go(k - 2)
    return memo[k]
print(go(4), calls.count(2), len(calls))''',
    ['5 2 7', '5 2 9', '5 1 5', '8 2 7'], 0,
    'Calls: 4, 3, 2, 1, 0, 1, 2. The second go(2) is a memo hit and returns at once. Without the memo there would be 9 calls.'),
  C('Check the memo', 'Only compute stair k if it has not been solved before.',
    'memo = {}\ndef go(k):\n    if k <= 1:\n        return 1\n    @@\n        memo[k] = go(k - 1) + go(k - 2)\n    return memo[k]\nprint(go(30))',
    'Write the if line: k is not in memo yet.', 'if k not in memo:',
    [(r'^if k not in memo:$', 'if k not in memo:')],
    'Each stair is computed once, so the work is O(n). The plain version would take about 27 lakh calls here. Output: 1346269.',
    wrong=['if k in memo:', 'if memo:'])]),
 K('strength', 'VIII · Strength', '🦁', 'Foundation-Up Stair Table', 'Bottom-up DP array', 'O(n)', 'O(n)',
   'Strength climbs from the ground: stair 0, stair 1, stair 2… writing each answer in a table from the two answers just below. No recursion at all.',
'''def ways(n):
    dp = [1] * (n + 1)
    ops = 0
    for k in range(2, n + 1):
        dp[k] = dp[k - 1] + dp[k - 2]
        ops += 1
    return dp[n], ops''',
 [MS('Which statements about the bottom-up table are true? (Select all that apply.)',
     ['There is no recursion, so it cannot hit RecursionError', 'It fills the smallest stairs first', 'dp[k] only needs dp[k - 1] and dp[k - 2]', 'It is O(2ⁿ)', 'It needs a hashmap'], [0, 1, 2],
     'Filling the table in order means every value it needs is already there. It is the same O(n) as the memo, without call-stack overhead.'),
  C('Fill the table', 'Compute stair k from the two stairs below it.',
    'n = 5\ndp = [1] * (n + 1)\nfor k in range(2, n + 1):\n    @@\nprint(dp)',
    'Set dp[k] to dp[k - 1] plus dp[k - 2].', 'dp[k] = dp[k - 1] + dp[k - 2]',
    [(r'^dp\[k\]=dp\[k-1\]\+dp\[k-2\]$', 'dp[k] = dp[k - 1] + dp[k - 2]')],
    'Output: [1, 1, 2, 3, 5, 8]: the Fibonacci numbers again.', wrong=['dp[k] = dp[k - 1] * 2', 'dp[k] = dp[k] + dp[k - 1]'])]),
 K('moon', 'XVIII · The Moon', '🌙', 'Two Shadows Technique', 'Two variables', 'O(n)', 'O(1)',
   'The Moon notices that each stair only needs the two stairs below it. Why keep the whole table? Two shadows (a and b) slide up the mountain together.',
'''def ways(n):
    a, b, ops = 1, 1, 0
    for _ in range(n - 1):
        a, b = b, a + b
        ops += 1
    return b, ops''',
 [M('Why can the Moon throw the whole dp table away?',
    ['Each new value depends only on the last two, so two variables are enough: O(1) space', 'Tables are not allowed in Python', 'It uses recursion instead', 'It cannot: the answer would be wrong'], 0,
    'This is the most common space optimisation in DP: keep only the window of values the recurrence still needs.'),
  C('Slide the shadows up', 'Move both variables one stair up, at the same time.',
    'a, b = 1, 1\nfor _ in range(4):\n    @@\nprint(b)',
    'In one line, set a to b and b to a + b (tuple assignment).', 'a, b = b, a + b',
    [(r'^a,b=b,a\+b$', 'a, b = b, a + b')],
    'Both right-hand values are computed before anything changes. Two separate lines would use the NEW a. Output: 8.',
    alts=['a, b = b, b + a'.replace('b + a', 'a + b')], wrong=['a = b\nb = a + b', 'a, b = a + b, b'])])])

# ======================================================================================================
TR('tr9', 'The Spirit Vein', '⛏️', 'Maximum subarray: the contiguous stretch with the largest sum.',
   'Under the sect runs a spirit vein: a row of segments, some charged with qi and some cursed (negative). Gargey may mine ONE unbroken stretch. For [-2, 1, -3, 4, -1, 2, 1, -5, 4], the best stretch is [4, -1, 2, 1] = 6. Then the real vein has 2000 segments.',
'''vein = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print("strongest vein:", best_sum(vein)[0])
big = [(i * 37) % 101 - 50 for i in range(2000)]
best, spent = best_sum(big)
print("big test, 2000 segments:", best, "| qi spent:", spent)''',
[K('fool', '0 · The Fool', '🃏', 'Every-Stretch Excavation', 'Array, all subarrays', 'O(n²)', 'O(1)',
   'The Fool mines every possible stretch: start here, extend one by one, remember the best. He keeps a running total so each extension is a single addition.',
'''def best_sum(nums):
    best, ops = nums[0], 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            ops += 1
            best = max(best, total)
    return best, ops''',
 [M('How many contiguous stretches (subarrays) does a row of n segments have?',
    ['n(n + 1) / 2', 'n', '2ⁿ', 'log n'], 0,
    'Pick a start and an end with start ≤ end. For 2000 segments that is 20,01,000 stretches. (2ⁿ counts subsets, which do not have to be contiguous.)'),
  C('Extend the stretch', 'Add the next segment to the running total.',
    'def best_sum(nums):\n    best = nums[0]\n    for i in range(len(nums)):\n        total = 0\n        for j in range(i, len(nums)):\n            @@\n            best = max(best, total)\n    return best\nprint(best_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))',
    'Add nums[j] to total (one line).', 'total += nums[j]',
    [(r'^total(\+=nums\[j\]|=total\+nums\[j\])$', 'total += nums[j]')],
    'Reusing the running total avoids re-adding the whole stretch, which would make it O(n³). Output: 6.',
    alts=['total = total + nums[j]'], wrong=['total = nums[j]', 'total += nums[i]'])]),
 K('hierophant', 'V · The Hierophant', '📿', 'Ancestral Prefix Scripture', 'Prefix sums', 'O(n)', 'O(n)',
   'The Hierophant records the total qi from the start to every point (the prefix sums). The sum of any stretch is then just a difference of two records, and the best stretch ends wherever the record minus the lowest earlier record is biggest.',
'''def best_sum(nums):
    prefix, ops = [0], 0
    for x in nums:
        prefix.append(prefix[-1] + x)
        ops += 1
    best, low = nums[0], prefix[0]
    for p in prefix[1:]:
        best = max(best, p - low)
        low = min(low, p)
        ops += 1
    return best, ops''',
 [O('What does this print?', '''nums = [3, -1, 4]
prefix = [0]
for x in nums:
    prefix.append(prefix[-1] + x)
print(prefix, prefix[3] - prefix[1])''',
    ['[0, 3, 2, 6] 3', '[3, 2, 6] 3', '[0, 3, 2, 6] 6', '[0, 3, -1, 4] 5'], 0,
    'prefix[k] is the sum of the first k items. prefix[3] − prefix[1] = 6 − 3 = 3 = −1 + 4, the sum of items 1 to 2.'),
  C('Write the scripture', 'Build the prefix sums.',
    'nums = [3, -1, 4]\nprefix = [0]\nfor x in nums:\n    @@\nprint(prefix)',
    'Append the last prefix sum plus x (one line).', 'prefix.append(prefix[-1] + x)',
    [(r'^prefix\.append\(prefix\[-1\]\+x\)$', 'prefix.append(prefix[-1] + x)')],
    'Each record builds on the one before. Output: [0, 3, 2, 6]. Prefix sums also answer "sum from i to j?" in O(1).',
    alts=['prefix.append(x + prefix[-1])'.replace('x + prefix[-1]', 'prefix[-1] + x')], wrong=['prefix.append(x)', 'prefix.append(prefix[0] + x)'])]),
 K('wheel', 'X · Wheel of Fortune', '🎡', 'Kadane\'s Turning Wheel', 'Kadane\'s algorithm', 'O(n)', 'O(1)',
   'The Wheel carries a running stretch forward. The moment carrying it becomes worse than starting fresh at the current segment, the wheel turns: drop the past and begin again. One pass, two variables. A legendary interview card.',
'''def best_sum(nums):
    cur = best = nums[0]
    ops = 1
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
        ops += 1
    return best, ops''',
 [MS('Which statements about Kadane\'s algorithm are true? (Select all that apply.)',
     ['It is one pass: O(n)', 'It uses O(1) extra space', 'It restarts when carrying the old stretch would be worse than starting at x', 'It only works when every number is positive', 'It needs the array sorted'], [0, 1, 2],
     'It handles negatives fine. If every number is negative, it returns the largest single number, which is correct.'),
  C('Turn the wheel', 'Decide: extend the current stretch, or start fresh at x?',
    'def best_sum(nums):\n    cur = best = nums[0]\n    for x in nums[1:]:\n        @@\n        best = max(best, cur)\n    return best\nprint(best_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]), best_sum([-3, -1, -2]))',
    'Set cur to the larger of x and cur + x.', 'cur = max(x, cur + x)',
    [(r'^cur=max\((x,cur\+x|cur\+x,x)\)$', 'cur = max(x, cur + x)')],
    'cur is the best stretch that ENDS at x. Output: 6 -1.', alts=['cur = max(cur + x, x)'], wrong=['cur = cur + x', 'cur = max(cur, x)'])])])

# ======================================================================================================
TR('tr10', 'The Twin Talismans', '🔤', 'Anagram: do two words use exactly the same letters?',
   'Two talismans must carry the same letters, in any order, to fuse: "listen" and "silent" fuse; "rizz" and "rizzz" do not. The real test has two 3000-letter talismans. Four cards offer four ways to compare letters.',
'''print("listen/silent:", anagram("listen", "silent")[0], "| rizz/rizzz:", anagram("rizz", "rizzz")[0])
ok, spent = anagram("a" * 1500 + "b" * 1500, "b" * 1500 + "a" * 1500)
print("big test, 3000 letters:", ok, "| qi spent:", spent)''',
[K('fool', '0 · The Fool', '🃏', 'Letter-by-Letter Search', 'Array search and remove', 'O(n²)', 'O(n)',
   'For every letter in the first talisman, the Fool searches the second talisman until he finds a match and crosses it out. (Crossing out with pop also shifts the list, which costs even more.)',
'''def anagram(s, t):
    if len(s) != len(t):
        return False, 1
    pool, ops = list(t), 0
    for ch in s:
        for k in range(len(pool)):
            ops += 1
            if pool[k] == ch:
                pool.pop(k)
                break
        else:
            return False, ops
    return True, ops''',
 [M('Why check len(s) != len(t) before anything else?',
    ['Words of different lengths can never be anagrams: an O(1) early exit', 'Python needs it to compare strings', 'It sorts the words', 'It is not needed at all'], 0,
    'A cheap check first can skip all the expensive work. Every card in this trial can use it.'),
  C('The quick rejection', 'Reject talismans of different lengths straight away.',
    'def anagram(s, t):\n    @@\n        return False\n    return sorted(s) == sorted(t)\nprint(anagram("rizz", "rizzz"), anagram("listen", "silent"))',
    'Write the if line: the lengths of s and t are different.', 'if len(s) != len(t):',
    [(r'^if len\(s\)!=len\(t\):$', 'if len(s) != len(t):')],
    'Output: False True.', alts=['if len(t) != len(s):'.replace('len(t) != len(s)', 'len(s) != len(t)')], wrong=['if s != t:', 'if len(s) == len(t):'])]),
 K('chariot', 'VII · The Chariot', '🐎', 'Ranked Letter Formation', 'Sort both', 'O(n log n)', 'O(n)',
   'The Chariot lines up both talismans\' letters in alphabetical order. Anagrams become identical lines. (The qi count includes both sorts.)',
CMP + '''def anagram(s, t):
    global ops
    ops = 0
    if len(s) != len(t):
        return False, 1
    a = sorted(s, key=cmp_to_key(cmp))
    b = sorted(t, key=cmp_to_key(cmp))
    ops += len(a)
    return a == b, ops''',
 [O('What does this print?', '''print(sorted("silent"), "".join(sorted("listen")))''',
    ["['e', 'i', 'l', 'n', 's', 't'] eilnst", "silent listen", "['s', 'i', 'l', 'e', 'n', 't'] eilnst", "eilnst eilnst"], 0,
    'sorted() on a string returns a list of its characters in order. "".join turns a list back into a string.'),
  C('Line them up', 'Return whether the sorted letters of s and t are the same.',
    'def anagram(s, t):\n    @@\nprint(anagram("listen", "silent"), anagram("rizz", "rizy"))',
    'Compare sorted(s) with sorted(t) and return the result (one line).', 'return sorted(s) == sorted(t)',
    [(r'^return sorted\((s\)==sorted\(t|t\)==sorted\(s)\)$', 'return sorted(s) == sorted(t)')],
    'Short and readable: a good first answer in an interview. Then mention the O(n) counting approach. Output: True False.',
    alts=['return sorted(t) == sorted(s)'], wrong=['return s == t', 'return set(s) == set(t)'])]),
 K('magician', 'I · The Magician', '🪄', 'Letter Ledger Spell', 'Hashmap of counts', 'O(n)', 'O(k), k = different letters',
   'The Magician counts each letter of the first talisman in a ledger, then crosses them off with the second. If a letter is missing or runs out, there is no fusion.',
'''def anagram(s, t):
    if len(s) != len(t):
        return False, 1
    count, ops = {}, 0
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
        ops += 1
    for ch in t:
        ops += 1
        if count.get(ch, 0) == 0:
            return False, ops
        count[ch] -= 1
    return True, ops''',
 [MS('Which statements about the counting ledger are true? (Select all that apply.)',
     ['It runs in O(n) time', 'collections.Counter(s) == Counter(t) does the same in one line', 'It works for any characters, even emoji', 'set(s) == set(t) would be just as correct', 'It needs the words sorted'], [0, 1, 2],
     'A set forgets how many times a letter appears, so "rizz" and "riz" would wrongly match. Counts keep the multiplicity.'),
  C('Count a letter', 'Add one to ch\'s count in the ledger.',
    'count = {}\nfor ch in "rizz":\n    @@\nprint(count)',
    'Set count[ch] to its current count (0 if missing) plus 1.', 'count[ch] = count.get(ch, 0) + 1',
    [(r'^count\[ch\]=count\.get\(ch,0\)\+1$', 'count[ch] = count.get(ch, 0) + 1')],
    'The counting pattern from the Aura Ledger again. Output: {"r": 1, "i": 1, "z": 2}.', wrong=['count[ch] += 1', 'count[ch] = 1'])]),
 K('wheel', 'X · Wheel of Fortune', '🎡', 'Twenty-Six Slot Wheel', 'Fixed array of 26 counts', 'O(n)', 'O(1)',
   'For lowercase a–z, the Wheel uses exactly 26 slots. It goes up for letters in the first talisman and down for the second. If every slot ends at zero, the talismans fuse. The memory never grows, whatever the length.',
'''def anagram(s, t):
    if len(s) != len(t):
        return False, 1
    counts, ops = [0] * 26, 0
    for a, b in zip(s, t):
        counts[ord(a) - ord("a")] += 1
        counts[ord(b) - ord("a")] -= 1
        ops += 1
    ops += 26
    return all(c == 0 for c in counts), ops''',
 [M('What is ord("c") - ord("a")?', ['2', '3', '99', '"c"'], 0,
    'ord gives the character code (a = 97, c = 99). Subtracting ord("a") maps a–z to slots 0–25.'),
  C('Spin the wheel up', 'Count one more of ch in its slot.',
    'def anagram(s, t):\n    counts = [0] * 26\n    for ch in s:\n        @@\n    for ch in t:\n        counts[ord(ch) - ord("a")] -= 1\n    return all(c == 0 for c in counts)\nprint(anagram("listen", "silent"), anagram("rizz", "rizy"))',
    'Add 1 to the slot for ch (use ord).', 'counts[ord(ch) - ord("a")] += 1',
    [(r'^counts\[ord\(ch\)-ord\("a"\)\]\+=1$', 'counts[ord(ch) - ord("a")] += 1')],
    'O(1) space, because there are always 26 slots. It only works for a known small alphabet. Output: True False.',
    wrong=['counts[ch] += 1', 'counts[ord(ch)] += 1'])])])

# ======================================================================================================
TR('tr11', 'The Floating Islands', '🏝️', 'Number of islands: count groups of land cells joined up, down, left or right.',
   'Above the sect float islands of land (1) in the sky (0). Cells only belong to the same island if they touch up, down, left or right. The small map has 3 islands. The real sky is 60 × 60. Three cards: dive deep, spread wide, or unite the clans.',
'''sky = ["11000", "11000", "00100", "00011"]
print("islands in the sky:", islands(sky)[0])
big = ["".join("1" if (r // 3 + c // 3) % 2 == 0 else "0" for c in range(60)) for r in range(60)]
count, spent = islands(big)
print("big test, 60x60 sky:", count, "| qi spent:", spent)''',
[K('moon', 'XVIII · The Moon', '🌙', 'Abyssal Dive Flood-Fill', 'DFS (recursion)', 'O(R·C)', 'O(R·C) call stack worst case',
   'The Moon scans the sky. On finding land, it counts one island and dives through every connected land cell, sinking each one (1 → 0) so it is never counted again.',
'''def islands(grid):
    g = [list(row) for row in grid]
    R, C, ops = len(g), len(g[0]), 0
    def sink(r, c):
        nonlocal ops
        if r < 0 or c < 0 or r >= R or c >= C or g[r][c] != "1":
            return
        g[r][c] = "0"
        ops += 1
        sink(r + 1, c)
        sink(r - 1, c)
        sink(r, c + 1)
        sink(r, c - 1)
    count = 0
    for r in range(R):
        for c in range(C):
            ops += 1
            if g[r][c] == "1":
                count += 1
                sink(r, c)
    return count, ops''',
 [M('Why does the dive turn every visited land cell into "0"?',
    ['So each cell is visited once: no island is counted twice and the recursion cannot loop forever', 'To make the grid smaller', 'Because Python strings must be changed', 'It does not matter'], 0,
    'Sinking is the "visited" mark. Without it, two neighbouring cells would keep calling each other forever.'),
  C('Stop at the edge or water', 'Write the guard that stops the dive.',
    'g = [list("110"), list("010"), list("001")]\nR, C = 3, 3\ndef sink(r, c):\n    @@\n        return\n    g[r][c] = "0"\n    sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1)\nsink(0, 0)\nprint(["".join(row) for row in g])',
    'Write the if line: r or c is outside the grid, or g[r][c] is not "1". Check the bounds first.', 'if r < 0 or c < 0 or r >= R or c >= C or g[r][c] != "1":',
    [(r'^if ', 'Start with if'), (r'r<0', 'r < 0'), (r'c<0', 'c < 0'), (r'r>=r', 'r >= R'), (r'c>=c', 'c >= C'), (r'or g\[r\]\[c\]!="1":$', 'end with: or g[r][c] != "1":')],
    'Bounds come first, so g[r][c] is never read outside the grid. Output: ["000", "000", "001"]: the corner cell only touches diagonally, so it is a separate island.',
    wrong=['if g[r][c] != "1":'])]),
 K('star', 'XVII · The Star', '⭐', 'Starlight Ripple Search', 'BFS (queue)', 'O(R·C)', 'O(R·C)',
   'The Star does not dive. It ripples outwards: from the first land cell, its light spreads to all neighbours, then their neighbours, using a queue. No recursion, so even a giant island is safe.',
'''from collections import deque
def islands(grid):
    g = [list(row) for row in grid]
    R, C, ops, count = len(g), len(g[0]), 0, 0
    for r in range(R):
        for c in range(C):
            ops += 1
            if g[r][c] != "1":
                continue
            count += 1
            g[r][c] = "0"
            q = deque([(r, c)])
            while q:
                y, x = q.popleft()
                ops += 1
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < R and 0 <= nx < C and g[ny][nx] == "1":
                        g[ny][nx] = "0"
                        q.append((ny, nx))
    return count, ops''',
 [MS('Which statements about the BFS card are true? (Select all that apply.)',
     ['It uses a queue instead of recursion', 'A huge island cannot cause a RecursionError', 'Marking a cell when it is ADDED to the queue stops it being added twice', 'It can count a different number of islands than DFS', 'It needs the grid sorted first'], [0, 1, 2],
     'DFS and BFS visit the same cells in a different order, so the island count is the same. BFS just avoids deep recursion.'),
  C('Take the next cell', 'Get the next cell from the front of the queue.',
    'from collections import deque\nq = deque([(0, 0), (0, 1)])\nseen = []\nwhile q:\n    @@\n    seen.append((y, x))\nprint(seen)',
    'Pop from the left of q, unpacking the pair into y and x.', 'y, x = q.popleft()',
    [(r'^y,x=q\.popleft\(\)$', 'y, x = q.popleft()')],
    'popleft keeps first-in, first-out order: the ripple spreads evenly. Output: [(0, 0), (0, 1)].', wrong=['y, x = q.pop()', 'y, x = q[0]'])]),
 K('lovers', 'VI · The Lovers', '💞', 'Union of Clans', 'Union-Find (disjoint set)', 'O(R·C · α) ≈ O(R·C)', 'O(R·C)',
   'The Lovers start with every land cell as its own clan. Neighbouring land cells marry, joining their clans. Each marriage between two different clans removes one island from the count. Union-Find also shines when cells arrive one at a time.',
'''def islands(grid):
    R, C = len(grid), len(grid[0])
    parent, ops = {}, 0
    def find(a):
        nonlocal ops
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
            ops += 1
        return a
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
            return 1
        return 0
    count = 0
    for r in range(R):
        for c in range(C):
            ops += 1
            if grid[r][c] == "1":
                parent[(r, c)] = (r, c)
                count += 1
                if r > 0 and grid[r - 1][c] == "1":
                    count -= union((r, c), (r - 1, c))
                if c > 0 and grid[r][c - 1] == "1":
                    count -= union((r, c), (r, c - 1))
    return count, ops''',
 [M('In Union-Find, what does find(a) return?',
    ['The root (leader) of the clan that a belongs to', 'The number of cells in the clan', 'a\'s direct neighbour', 'Whether a is land'], 0,
    'Two cells are in the same clan exactly when they have the same root. "Path compression" (parent[a] = parent[parent[a]]) keeps the trees flat.'),
  C('Marry the clans', 'If a and b lead different clans, join them.',
    'parent = {"a": "a", "b": "b", "c": "c"}\ndef find(x):\n    while parent[x] != x:\n        x = parent[x]\n    return x\ndef union(a, b):\n    ra, rb = find(a), find(b)\n    if ra != rb:\n        @@\nunion("a", "b")\nunion("b", "c")\nprint(find("a") == find("c"))',
    'Point one root at the other (one line).', 'parent[ra] = rb',
    [(r'^parent\[(ra\]=rb|rb\]=ra)$', 'parent[ra] = rb')],
    'Join ROOTS, not the cells themselves, or a clan gets split. Output: True.', alts=['parent[rb] = ra'], wrong=['parent[a] = b', 'ra = rb'])])])

# ======================================================================================================
TR('tr12', 'The Sect Leader Election', '🗳️', 'Majority element: find the value that appears more than n / 2 times.',
   'The sect votes for a new leader, and one candidate is guaranteed more than half the votes. Small vote: [Gargey, Bhindi, Gargey, Momo, Gargey]. The big election has 3000 votes. Count them, sort them, or let the votes fight each other.',
'''votes = ["Gargey", "Bhindi", "Gargey", "Momo", "Gargey"]
print("sect leader:", leader(votes)[0])
big = ["Gargey" if i % 3 else "Momo" for i in range(3000)]
who, spent = leader(big)
print("big test, 3000 votes:", who, "| qi spent:", spent)''',
[K('magician', 'I · The Magician', '🪄', 'Ballot Ledger Spell', 'Hashmap of counts', 'O(n)', 'O(k), k = candidates',
   'The Magician tallies every vote in a ledger and announces the winner the instant someone passes half.',
'''def leader(votes):
    count, ops = {}, 0
    for v in votes:
        count[v] = count.get(v, 0) + 1
        ops += 1
        if count[v] > len(votes) // 2:
            return v, ops
    return None, ops''',
 [O('What does this print?', '''count = {}
for v in ["a", "b", "a", "c", "a"]:
    count[v] = count.get(v, 0) + 1
print(max(count, key=count.get), count["a"] > 5 // 2)''',
    ['a True', 'a False', 'c True', '3 True'], 0,
    'max with key=count.get picks the key with the highest count: a (3 votes). 3 > 5 // 2 = 2, so a is a majority.'),
  C('Past half?', 'Announce the winner as soon as their count passes half of all votes.',
    'def leader(votes):\n    count = {}\n    for v in votes:\n        count[v] = count.get(v, 0) + 1\n        @@\n            return v\nprint(leader(["Gargey", "Bhindi", "Gargey", "Momo", "Gargey"]))',
    'Write the if line: count[v] is more than len(votes) // 2.', 'if count[v] > len(votes) // 2:',
    [(r'^if count\[v\]>len\(votes\)//2:$', 'if count[v] > len(votes) // 2:')],
    '"More than half" is strictly greater than n // 2. Output: Gargey.', wrong=['if count[v] >= len(votes) // 2:', 'if count[v] > 2:'])]),
 K('hermit', 'IX · The Hermit', '🏮', 'Middle Lantern Revelation', 'Sort, take the middle', 'O(n log n)', 'O(n)',
   'The Hermit sorts the ballots. The majority fills more than half the line, so it must cover the middle seat, whatever the names are. (The qi count includes the sort.)',
CMP + '''def leader(votes):
    global ops
    ops = 0
    s = sorted(votes, key=cmp_to_key(cmp))
    return s[len(s) // 2], ops''',
 [M('Why is the middle of the sorted ballots always the majority?',
    ['The majority takes up more than half of the line, so its block must cross the middle position', 'Sorting puts the most common item in the middle', 'Because the list has an odd length', 'It is only true by luck'], 0,
    'A block longer than n/2 cannot fit entirely in either half, so it always covers index n // 2.'),
  C('Read the middle seat', 'Return the ballot in the middle seat.',
    'def leader(votes):\n    s = sorted(votes)\n    @@\nprint(leader(["Gargey", "Bhindi", "Gargey", "Momo", "Gargey"]))',
    'Return s at index len(s) // 2.', 'return s[len(s) // 2]',
    [(r'^return s\[len\(s\)//2\]$', 'return s[len(s) // 2]')],
    'Sorted: Bhindi, Gargey, Gargey, Gargey, Momo. The middle is index 2: Gargey.', wrong=['return s[len(s) / 2]', 'return s[0]'])]),
 K('justice', 'XI · Justice', '⚖️', 'Mutual Annihilation Vote', 'Boyer–Moore voting', 'O(n)', 'O(1)',
   'Justice lets the votes fight: every vote for someone else cancels one vote for the current candidate. When the count hits zero, the next voter becomes the new candidate. The majority has more votes than everyone else combined, so it always survives. One pass, two variables.',
'''def leader(votes):
    cand, count, ops = None, 0, 0
    for v in votes:
        ops += 1
        if count == 0:
            cand = v
        count += 1 if v == cand else -1
    return cand, ops''',
 [MS('Which statements about Boyer–Moore voting are true? (Select all that apply.)',
     ['It runs in O(n) time with O(1) extra space', 'It is only guaranteed correct when a majority (> n/2) exists; otherwise, check the candidate with a second pass', 'It sorts the votes', 'Each vote for someone else cancels one vote for the candidate', 'It needs a hashmap'], [0, 1, 3],
     'With no true majority it still returns someone, so a second counting pass confirms it. That is a classic follow-up question.'),
  C('Crown a new candidate', 'When all the cancelling leaves nobody standing, the current voter becomes the candidate.',
    'def leader(votes):\n    cand, count = None, 0\n    for v in votes:\n        @@\n            cand = v\n        count += 1 if v == cand else -1\n    return cand\nprint(leader(["Gargey", "Bhindi", "Gargey", "Momo", "Gargey"]))',
    'Write the if line: count is 0.', 'if count == 0:',
    [(r'^if (count==0|not count):$', 'if count == 0:')],
    'Trace: Gargey 1, Bhindi 0, Gargey 1, Momo 0, Gargey 1. Output: Gargey.', alts=['if not count:'], wrong=['if count < 0:', 'if count == 1:'])])])

REALMS[:] = [(0, '🪨 Mortal'), (3, '💨 Qi Condensation'), (8, '🏯 Foundation Establishment'), (14, '🟡 Golden Core'),
             (20, '👶 Nascent Soul'), (26, '⚡ Soul Transformation'), (32, '🌌 Void Refinement'), (41, '☁️ Immortal Coder')]
