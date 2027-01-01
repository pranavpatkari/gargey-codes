"""Gargey Codes: 📖 Brainrot Story mode (v1.23).

10 chapters of a school-day story. Each chapter is about one data structure: list, dict, deque, stack, linked list,
reversing a linked list, set, graph BFS, heap and LRU cache. The player makes a story choice; the chapter's program runs
with that choice and its printed output is the consequence. Between the choice and the consequence come the steps:
'mcq' (pick one), 'msq' (select all that apply), 'out' (predict the printed output) and 'code' (write the missing
line(s), checked by rules like the Real tasks). verify11.py runs every program for every choice, checks every 'out'
answer against the real output, and runs every code step with its model answer."""
from content9 import T

CHAPTERS = []


def M(q, opts, a, e, code=None):
    return {'type': 'mcq', 'q': q, 'opts': opts, 'a': a, 'e': e, 'code': code}


def MS(q, opts, a, e, code=None):
    return {'type': 'msq', 'q': q, 'opts': opts, 'a': sorted(a), 'e': e, 'code': code}


def O(q, code, opts, a, e):
    return {'type': 'out', 'q': q, 'code': code, 'opts': opts, 'a': a, 'e': e}


def C(title, context, code, task, sol, checks, why, alts=(), wrong=()):
    t = T('st', title, context, code, task, sol, checks, why, alts, wrong, 'py')
    t['type'] = 'code'
    return t


def CH(id, title, emoji, ds, scene, prompt, choices, program, steps):
    """choices: (label, aura, code put in place of {C}, reaction)"""
    for i, s in enumerate(steps):
        s['id'] = '%s_s%d' % (id, i + 1)
    CHAPTERS.append({'id': id, 'title': title, 'emoji': emoji, 'ds': ds, 'scene': scene, 'prompt': prompt,
                     'choices': [{'label': l, 'aura': a, 'code': c, 'react': r} for l, a, c, r in choices],
                     'program': program, 'steps': steps})


ENDINGS = [
    (450, '🗿 Sigma ending', 'Gargey walks out of the exam hall in slow motion. Every data structure answered, every choice based. The canteen uncle gives him a free samosa. Aura: immeasurable.'),
    (250, '🌟 Main character ending', 'Not perfect, but the plot armour held. Gargey passes, the squad is (mostly) still talking to him, and the notes survived. Solid W.'),
    (-10 ** 9, '🧍 NPC ending', 'Gargey is cooked. The rumor spread, the notes got forgotten and the samosas sold out. But every NPC can respawn: replay a chapter and take the other path.'),
]

# ======================================================================================================
CH('st1', 'The Backpack of Doom', '🎒', 'List (array)',
   'Monday, 7:59 AM. Gargey wakes up with 1% battery and 100% brainrot. The bus leaves in 60 seconds. His backpack has numbered slots: slot 0, slot 1, slot 2… and whatever he packs last goes in the next free slot. There is room for exactly one more thing.',
   'One slot left. What does Gargey grab?',
   [('Grab the "rizz manual" 📕', 30, 'bag.append("rizz manual")', 'Priorities: questionable. Confidence: maxed.'),
    ('Finish the homework on the bus ✍️', 60, 'bag.append("homework (done)")', 'Locked in on a moving vehicle. Respect.')],
'''bag = ["charger", "energy drink", "homework (not done)"]
{C}
print("slots used:", len(bag))
print("last slot:", bag[-1])
if "homework (done)" in bag:
    print("consequence: Sir Kadak is shook. +aura")
else:
    print("consequence: Sir Kadak says \\"see me after class\\" 💀")''',
[M('Gargey wants his items kept in order and wants to grab "slot 2" instantly. Where should this data go?',
   ['A list (array): items in order, any slot by index in O(1)', 'A dict: name → item', 'A set: no duplicates', 'A linked list: walk from the first item'], 0,
   'Numbered slots in a fixed order = a list. bag[2] jumps straight to slot 2 in O(1). A linked list would walk 0 → 1 → 2.'),
 MS('Which Python list operations are O(1), no matter how big the bag gets? (Select all that apply.)',
    ['bag.append(x)', 'bag[2]', 'bag.pop()', 'bag.insert(0, x)', '"charger" in bag'], [0, 1, 2],
    'append, indexing and pop() from the end are O(1). insert(0, x) shifts every item right (O(n)), and "in" checks items one by one (O(n)).'),
 O('What does this print?', '''bag = ["charger", "energy drink", "homework (not done)"]
bag.append("rizz manual")
bag.pop(0)
print(bag[0], "|", len(bag))''',
   ['energy drink | 3', 'charger | 3', 'energy drink | 4', 'rizz manual | 3'], 0,
   'append makes 4 items, pop(0) removes "charger", so slot 0 is now "energy drink" and there are 3 items.'),
 C('Pack the snacks', 'Gargey also needs snacks, in the next free slot at the end.',
   'bag = ["charger", "energy drink"]\n@@\nprint(bag)',
   'Add "snacks" to the end of bag.', 'bag.append("snacks")',
   [(r'^bag\.append\("snacks"\)$', 'Use bag.append("snacks").')],
   'append adds to the end in O(1): ["charger", "energy drink", "snacks"].',
   wrong=['bag = "snacks"', 'bag.insert(0, "snacks")']),
 C('The last slot', 'Gargey never knows how many things are in the bag. Print the last item anyway.',
   'bag = ["charger", "energy drink", "snacks", "rizz manual"]\n@@',
   'Print the last item of bag without writing the number 3.', 'print(bag[-1])',
   [(r'^print\(bag\[(-1|len\(bag\)-1)\]\)$', 'print(bag[-1]): negative indexes count from the end.')],
   'bag[-1] is always the last item, whatever the length: rizz manual.',
   alts=['print(bag[len(bag) - 1])'], wrong=['print(bag[3])', 'print(bag[len(bag)])'])])

# ======================================================================================================
CH('st2', 'The Aura Ledger', '✨', 'Dict (hashmap)',
   'First period. The whole class runs on aura points, and Gargey keeps a secret ledger: every name next to their aura score. Bhindi (his bro) is at 250. Sir Kadak, the strictest teacher alive, is at 9000. Gargey is at a humble 100. Someone has to make a move.',
   'Class is silent. What does Gargey do?',
   [('Hype up Bhindi\'s answer in front of everyone 📣', 50, 'change("Gargey", 50)\nchange("Bhindi", 100)', 'Lifting your bro up. Aura is shared, apparently.'),
    ('Roast Sir Kadak\'s tie 👔🔥', -50, 'change("Gargey", -500)\nchange("Sir Kadak", 1)', 'The class gasped. Sir Kadak did not even blink.')],
'''aura = {"Gargey": 100, "Bhindi": 250, "Sir Kadak": 9000}
def change(name, pts):
    aura[name] = aura.get(name, 0) + pts
{C}
for name, pts in aura.items():
    print(f"{name}: {pts}")
print("consequence:", "you are in the negatives. NPC behaviour" if aura["Gargey"] < 0 else "aura climbing. W")''',
[M('Gargey wants to look up anyone\'s aura by their name, instantly. Where should this data go?',
   ['A dict (hashmap): name → aura, O(1) lookup', 'A list of numbers', 'A stack', 'A linked list of names'], 0,
   'Key → value lookups are what a hashmap is for: aura["Bhindi"] finds 250 in O(1) on average, without searching.'),
 MS('Which of these can be dictionary keys? (Select all that apply.)',
    ['"Gargey" (a string)', '42 (an int)', '("Bhindi", 2) (a tuple)', '["Momo"] (a list)', '{"a": 1} (a dict)'], [0, 1, 2],
    'Keys must be hashable (unchangeable): strings, numbers and tuples work. Lists and dicts can change, so Python refuses them as keys.'),
 O('What does this print?', '''aura = {}
for name in ["Momo", "Tofu", "Momo", "Momo"]:
    aura[name] = aura.get(name, 0) + 10
print(aura)''',
   ["{'Momo': 30, 'Tofu': 10}", "{'Momo': 10, 'Tofu': 10}", "{'Tofu': 10, 'Momo': 30}", 'KeyError: \'Momo\''], 0,
   'get(name, 0) gives 0 the first time, so there is no KeyError. Momo is counted 3 times. Dicts keep the order keys were first added: Momo first.'),
 C('Safe lookup', 'Zara just joined the class and is not in the ledger yet.',
   'aura = {"Gargey": 100, "Bhindi": 250}\n@@',
   'Print Zara\'s aura, or 0 if she is not in the dict (no KeyError).', 'print(aura.get("Zara", 0))',
   [(r'^print\(aura\.get\("zara",0\)\)$', 'print(aura.get("Zara", 0))')],
   'get returns the default instead of crashing: 0. aura["Zara"] would raise KeyError.',
   wrong=['print(aura["Zara"])', 'print(aura.get("Zara"))']),
 C('Give aura', 'Give Gargey 50 aura, even if he is not in the dict yet.',
   'aura = {"Bhindi": 250}\n@@\nprint(aura)',
   'Set aura["Gargey"] to its current value (0 if missing) plus 50, in one line.', 'aura["Gargey"] = aura.get("Gargey", 0) + 50',
   [(r'^aura\["gargey"\]=aura\.get\("gargey",0\)\+50$', 'aura["Gargey"] = aura.get("Gargey", 0) + 50')],
   'This is the classic counting pattern. aura["Gargey"] += 50 would crash, because Gargey is not a key yet.',
   wrong=['aura["Gargey"] += 50', 'aura["Gargey"] = 50'])])

# ======================================================================================================
CH('st3', 'The Samosa Line', '🥟', 'Queue (deque)',
   'Lunch break. The canteen has only 2 samosas left and a line has already formed: Momo, then Tofu, then Bhindi. Canteen uncle serves strictly from the front. Gargey arrives late. The gap at the front of the line is looking very cuttable.',
   'Cut the line or wait at the back?',
   [('Cut to the front 😈', -40, 'line.appendleft("Gargey")', 'Bold. Everyone saw. Everyone.'),
    ('Wait at the back like a legend 🧍', 40, 'line.append("Gargey")', 'Patience is aura. Probably.')],
'''from collections import deque
line = deque(["Momo", "Tofu", "Bhindi"])
{C}
served = []
for _ in range(2):
    served.append(line.popleft())
print("got samosas:", served)
print("still waiting:", list(line))
if served[0] == "Gargey":
    print("consequence: samosa secured, but everyone saw you cut 💀")
else:
    print("consequence: samosas sold out before your turn. respect +1 though")''',
[M('First come, first served: the person who joined first leaves first. Which structure is this?',
   ['Queue (FIFO), like collections.deque', 'Stack (LIFO)', 'Set', 'Dict'], 0,
   'FIFO = first in, first out = a queue. In Python use deque: append() at the back, popleft() from the front.'),
 MS('Which statements are true? (Select all that apply.)',
    ['deque.popleft() is O(1)', 'deque.appendleft(x) is O(1)', 'list.pop(0) is O(n) because every item shifts left', 'deque[i] for an item in the middle is O(1)', 'a deque keeps the order items were added'], [0, 1, 2, 4],
    'A deque is fast at both ends. The middle is slow (O(n)), and list.pop(0) has to shift every other item.'),
 O('What does this print?', '''from collections import deque
q = deque([1, 2, 3])
q.append(4)
q.popleft()
q.appendleft(9)
print(list(q))''',
   ['[9, 2, 3, 4]', '[9, 1, 2, 3]', '[2, 3, 4, 9]', '[9, 2, 3]'], 0,
   '[1,2,3] → append 4 → [1,2,3,4] → popleft removes 1 → [2,3,4] → appendleft 9 → [9,2,3,4].'),
 C('Serve the next person', 'Canteen uncle serves whoever is at the front.',
   'from collections import deque\nline = deque(["Momo", "Tofu"])\n@@\nprint(first, list(line))',
   'Remove the person at the front of line and store them in first.', 'first = line.popleft()',
   [(r'^first=line\.popleft\(\)$', 'first = line.popleft()')],
   'popleft removes from the front (FIFO): Momo ["Tofu"]. pop() would serve the person who came LAST.',
   wrong=['first = line.pop()', 'first = line[0]']),
 C('Join the line properly', 'Gargey joins the line the honest way.',
   'from collections import deque\nline = deque(["Momo", "Tofu"])\n@@\nprint(list(line))',
   'Add "Gargey" at the back of line.', 'line.append("Gargey")',
   [(r'^line\.append\("gargey"\)$', 'line.append("Gargey")')],
   'append adds at the back: ["Momo", "Tofu", "Gargey"].', wrong=['line.appendleft("Gargey")'])])

# ======================================================================================================
CH('st4', 'Ctrl+Z Your Life', '↩️', 'Stack',
   '4 PM. Gargey opens his phone with zero thoughts. The chat app has a magic undo button: it can unsend only the LAST message sent, then the one before that, and so on. He has already sent "gm" and "bro what is the homework". His thumb is moving on its own.',
   'Who does Gargey text?',
   [('Text the crush: "u up?" 🌸', 30, 'sent.append("u up?")', 'It is 4 PM. Why would anyone be "up"?'),
    ('Text the bro: "gm king" 👑', 10, 'sent.append("gm king")', 'Wholesome. Mildly confusing at 4 PM.')],
'''sent = []
sent.append("gm")
sent.append("bro what is the homework")
{C}
print("chat before undo:", sent)
regret = sent.pop()
print("unsent:", regret)
print("chat now:", sent)
print("consequence:", "crisis avoided 😮‍💨" if regret == "u up?" else "you unsent a W message. bro never saw it")''',
[M('Undo always removes the most recent thing first. Which structure is this?',
   ['Stack (LIFO): push on top, pop from the top', 'Queue (FIFO)', 'Hashmap', 'Sorted array'], 0,
   'Last in, first out. In Python a list is a stack: append() pushes and pop() takes the top.'),
 MS('Which of these work like a stack? (Select all that apply.)',
    ['The browser back button', 'Ctrl+Z undo', 'Function calls (the call stack)', 'The canteen line', 'Checking if brackets are balanced'], [0, 1, 2, 4],
    'Back, undo, the call stack and bracket matching all deal with the newest item first. The canteen line is a queue.'),
 O('What does this print?', '''s = []
for ch in "ABC":
    s.append(ch)
s.pop()
s.append("D")
print("".join(s), s[-1])''',
   ['ABD D', 'ABCD D', 'BCD D', 'ABD A'], 0,
   'Push A, B, C → pop removes C → push D → ["A","B","D"]. The top (s[-1]) is D.'),
 C('Unsend', 'Undo the last message.',
   'sent = ["gm", "bro what is the homework", "u up?"]\n@@\nprint(regret, sent)',
   'Remove the most recent message from sent and store it in regret.', 'regret = sent.pop()',
   [(r'^regret=sent\.pop\(\)$', 'regret = sent.pop()')],
   'pop() with no index takes the top of the stack: u up? ["gm", "bro what is the homework"].',
   wrong=['regret = sent.pop(0)', 'regret = sent[-1]']),
 C('Balanced brackets', 'Gargey\'s messages are full of brackets. Check they are balanced, using a stack.',
   'def balanced(text):\n    stack = []\n    pairs = {")": "(", "]": "["}\n    for ch in text:\n        if ch in "([":\n            stack.append(ch)\n        elif ch in pairs:\n            @@\n                return False\n    return not stack\nprint(balanced("(rizz[aura])"), balanced("(cooked]"))',
   'Write the if line: return False when the stack is empty OR the popped opener does not match pairs[ch].', 'if not stack or stack.pop() != pairs[ch]:',
   [(r'^if (not stack|len\(stack\)==0) or ', 'First check the stack is not empty: if not stack or ...'), (r'stack\.pop\(\)!=pairs\[ch\]:$', '... stack.pop() != pairs[ch]:')],
   'Check "empty" first: "or" stops early, so pop() never runs on an empty stack. Output: True False.',
   alts=['if len(stack) == 0 or stack.pop() != pairs[ch]:'], wrong=['if stack.pop() != pairs[ch]:', 'if not stack and stack.pop() != pairs[ch]:'])])

# ======================================================================================================
CH('st5', 'The NPC Conga Line', '🚂', 'Linked list',
   'The school fest. Gargey starts a conga line. Each person only holds the shoulders of the one in front, so each only knows who is directly next. Right now it is Gargey → Bhindi → Momo. Tofu wants in, and Bhindi has been stepping on everyone\'s shoes.',
   'What happens to the conga line?',
   [('Let Tofu in right behind you 🤝', 40, 'tofu = NPC("Tofu")\ntofu.next = head.next\nhead.next = tofu\nprint("consequence: Tofu joins. squad grows")', 'The squad grows. The conga is unstoppable.'),
    ('Skip Bhindi out of the line 🚫', -40, 'head.next = head.next.next\nprint("consequence: Bhindi got skipped. he will remember this")', 'Bhindi is no longer connected. Emotionally or in memory.')],
'''class NPC:
    def __init__(self, name):
        self.name = name
        self.next = None
def show(node):
    names = []
    while node:
        names.append(node.name)
        node = node.next
    print(" -> ".join(names))
head = NPC("Gargey")
head.next = NPC("Bhindi")
head.next.next = NPC("Momo")
show(head)
{C}
show(head)''',
[M('Each person only knows who is next, and people keep joining and leaving in the middle without everyone shifting. Which structure fits?',
   ['Linked list: nodes with a next pointer', 'Array: shift everyone on every insert', 'Set', 'Heap'], 0,
   'In a linked list, inserting or removing after a node you already hold is just changing pointers: O(1), nobody shifts.'),
 MS('Which statements about a singly linked list are true? (Select all that apply.)',
    ['Inserting after a node you already have is O(1)', 'Getting the 1000th node is O(1)', 'Each node stores data and a pointer to the next node', 'You can easily walk backwards from the tail', 'The last node\'s next is None'], [0, 2, 4],
    'There is no index jump: reaching node k means walking k steps (O(n)). Singly linked = only forward pointers, so no walking back.'),
 O('What does this print?', '''class N:
    def __init__(self, v, nxt=None):
        self.v, self.next = v, nxt
head = N(1, N(2, N(3)))
head.next = head.next.next
node, out = head, []
while node:
    out.append(node.v)
    node = node.next
print(out)''',
   ['[1, 3]', '[1, 2, 3]', '[2, 3]', '[1]'], 0,
   'head.next = head.next.next skips node 2: 1 now points straight at 3. Nothing points to 2, so it is out of the list.'),
 C('Let Tofu in', 'Insert tofu right after head, without losing the rest of the line.',
   'class NPC:\n    def __init__(self, name):\n        self.name, self.next = name, None\nhead = NPC("Gargey")\nhead.next = NPC("Bhindi")\ntofu = NPC("Tofu")\n@@\nprint(head.name, head.next.name, head.next.next.name)',
   'Two lines: first point tofu.next at head.next, then point head.next at tofu.', 'tofu.next = head.next\nhead.next = tofu',
   [(r'tofu\.next=head\.next', 'tofu.next = head.next (grab the rest of the line first)'), (r'tofu\.next=head\.next.*head\.next=tofu', 'then head.next = tofu (order matters!)')],
   'If you set head.next = tofu first, you lose Bhindi forever. Output: Gargey Tofu Bhindi.',
   wrong=['head.next = tofu\ntofu.next = head.next', 'head.next = tofu']),
 C('Count the conga', 'Count how many people are in the line.',
   'class NPC:\n    def __init__(self, name, nxt=None):\n        self.name, self.next = name, nxt\ndef length(node):\n    count = 0\n    while node:\n        count += 1\n        @@\n    return count\nprint(length(NPC("Gargey", NPC("Tofu", NPC("Momo")))))',
   'Move node to the next person (one line).', 'node = node.next',
   [(r'^node=node\.next$', 'node = node.next')],
   'Forget this and the loop never ends (infinite conga). Output: 3.', wrong=['node.next = node', 'node = next'])])

# ======================================================================================================
CH('st6', 'Rewind the Timeline', '⏪', 'Reverse a linked list',
   'Behind the stage Gargey finds a time machine (it is a microwave with a sticker on it). Pressing REWIND reverses the conga line: the last person becomes the leader and every arrow flips. The line is Gargey → Tofu → Bhindi → Momo.',
   'What does Gargey press?',
   [('REWIND once ⏪', 40, 'line = reverse(line)\nprint("after:", show(line))\nprint("consequence: Momo leads now. Gargey is last. humbling.")', 'Character development: being last for once.'),
    ('REWIND twice ⏪⏪', 20, 'line = reverse(reverse(line))\nprint("after:", show(line))\nprint("consequence: you rewound the rewind. nothing changed except your drip")', 'Peak brainrot: undoing your own time travel.')],
'''class NPC:
    def __init__(self, name):
        self.name = name
        self.next = None
def build(names):
    head = None
    for name in reversed(names):
        node = NPC(name)
        node.next = head
        head = node
    return head
def reverse(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
def show(node):
    names = []
    while node:
        names.append(node.name)
        node = node.next
    return " -> ".join(names)
line = build(["Gargey", "Tofu", "Bhindi", "Momo"])
print("before:", show(line))
{C}''',
[M('How do you reverse a singly linked list in one pass, using only O(1) extra memory?',
   ['Walk it with three pointers: prev, cur and next, flipping each arrow', 'Copy every name into a new list and sort it', 'Use a hashmap from name to node', 'Swap the first and last node only'], 0,
   'At each node: save next, point cur back at prev, then move prev and cur forward. No new nodes, no extra list.'),
 MS('After reverse(head) returns, which statements are true? (Select all that apply.)',
    ['The old head\'s next is now None', 'It returns the old tail as the new head', 'It runs in O(n) time', 'It created new nodes', 'Every node now points to the node that was before it'], [0, 1, 2, 4],
    'Only the arrows change, so no new nodes are made. The old head becomes the tail (next = None), and the old tail is returned.'),
 O('This traces the reversal on a mini list A → B → C. What does it print?', '''prev, cur = None, "A"
links = {"A": "B", "B": "C", "C": None}
new = {}
while cur:
    nxt = links[cur]
    new[cur] = prev
    prev = cur
    cur = nxt
print(prev, new)''',
   ["C {'A': None, 'B': 'A', 'C': 'B'}", "A {'A': 'B', 'B': 'C', 'C': None}", "C {'A': 'B', 'B': 'C', 'C': None}", "None {'A': None, 'B': 'A', 'C': 'B'}"], 0,
   'Each node now points back: A→None, B→A, C→B. When the loop ends, cur is None and prev is C, the new head.'),
 C('Flip the arrow', 'This is the most-asked linked list interview question. Write its key line.',
   'class N:\n    def __init__(self, v, nxt=None):\n        self.v, self.next = v, nxt\ndef reverse(head):\n    prev, cur = None, head\n    while cur:\n        nxt = cur.next\n        @@\n        prev = cur\n        cur = nxt\n    return prev\nnode, out = reverse(N(1, N(2, N(3)))), []\nwhile node:\n    out.append(node.v)\n    node = node.next\nprint(out)',
   'Point the current node back at the previous one (one line).', 'cur.next = prev',
   [(r'^cur\.next=prev$', 'cur.next = prev')],
   'That one line flips an arrow. nxt was saved first, so the rest of the list is not lost. Output: [3, 2, 1].',
   wrong=['prev.next = cur', 'cur = prev']),
 C('Return the new head', 'The loop has finished. What does reverse return?',
   'class N:\n    def __init__(self, v, nxt=None):\n        self.v, self.next = v, nxt\ndef reverse(head):\n    prev, cur = None, head\n    while cur:\n        nxt = cur.next\n        cur.next = prev\n        prev = cur\n        cur = nxt\n    @@\nprint(reverse(N("Gargey", N("Momo"))).v)',
   'Return the new head of the reversed list.', 'return prev',
   [(r'^return prev$', 'return prev')],
   'When the loop ends, cur is None and prev is the old tail, which is the new head: Momo.',
   wrong=['return head', 'return cur'])])

# ======================================================================================================
CH('st7', 'No Repeat Rizz', '💘', 'Set',
   'The fest party. Gargey has a strict rule: never use the same pickup line twice, because a repeat is maximum cringe. He keeps track of every line he has already used. He has used "are you wifi? i feel a connection" and "is your name google?". Zara walks by.',
   'Which line does Gargey use on Zara?',
   [('Reuse the wifi line 📶', -50, '"are you wifi? i feel a connection"', 'The connection was not, in fact, felt.'),
    ('Try a fresh one: math 📐', 50, '"do you like math? cause you add up"', 'Zara laughed. Not at him. Probably.')],
'''used = set()
lines = ["are you wifi? i feel a connection", "is your name google?", {C}]
for line in lines:
    if line in used:
        print("REPEAT:", line, "-> cringe, -100 aura")
    else:
        used.add(line)
        print("new line:", line)
print(len(used), "unique lines used")''',
[M('Gargey needs to check "have I already used this line?" instantly, among 10,000 lines. Where should the lines go?',
   ['A set: membership check in O(1) on average', 'A list: check every line one by one', 'A stack', 'A linked list'], 0,
   '"x in a_set" hashes x and jumps to its spot. "x in a_list" compares against every item: O(n).'),
 MS('Which statements about Python sets are true? (Select all that apply.)',
    ['a & b gives the items in both', 'a | b gives the items in either', 'Sets remember the order items were added', '"x in s" is O(1) on average', 'Sets can hold the same item twice'], [0, 1, 3],
    'Sets are unordered and store each item once. & is intersection, | is union, - is difference.'),
 O('What does this print?', '''a = {"rizz", "aura", "sigma"}
b = {"aura", "npc"}
print(sorted(a & b), sorted(a - b), len(a | b))''',
   ["['aura'] ['rizz', 'sigma'] 4", "['aura'] ['npc'] 5", "['aura', 'npc'] ['rizz', 'sigma'] 4", "['aura'] ['rizz', 'sigma'] 5"], 0,
   'Common: aura. In a but not b: rizz, sigma. The union has 4 different words (aura is counted once).'),
 C('Spot the repeat', 'Find the first line Gargey has already used.',
   'def first_repeat(items):\n    seen = set()\n    for x in items:\n        @@\n            return x\n        seen.add(x)\n    return None\nprint(first_repeat(["L", "W", "mid", "W"]))',
   'Write the if line that checks whether x is already in seen.', 'if x in seen:',
   [(r'^if x in seen:$', 'if x in seen:')],
   'The first item that is already in the set is the first repeat: W. With a list instead of a set, this would be O(n²).',
   wrong=['if x not in seen:', 'if seen in x:']),
 C('Count unique lines', 'Print how many different lines are in the list.',
   'lines = ["wifi", "google", "wifi", "math", "google"]\n@@',
   'Print the number of unique lines in one line (use set).', 'print(len(set(lines)))',
   [(r'^print\(len\(set\(lines\)\)\)$', 'print(len(set(lines)))')],
   'set(lines) drops the duplicates: 3.', wrong=['print(len(lines))', 'print(set(len(lines)))'])])

# ======================================================================================================
CH('st8', 'The Group Chat Rumor', '📱', 'Graph (BFS)',
   'Someone saw Gargey trip on stage. He can tell ONE friend his side of the story first, and stories spread friend to friend. Bhindi tells everyone. Momo is a monk: he hears everything and tells nobody. The person Gargey must never let hear it: Zara.',
   'Who does Gargey tell first?',
   [('Bhindi, the group chat admin 🗣️', -60, '"Bhindi"', 'Bhindi has already typed "guys you won\'t believe this".'),
    ('Momo, the monk 🧘', 60, '"Momo"', 'Momo nodded. The secret is safe in the vault.')],
'''from collections import deque
friends = {
    "Gargey": ["Bhindi", "Momo"],
    "Bhindi": ["Gargey", "Tofu", "Chotu"],
    "Momo": ["Gargey"],
    "Tofu": ["Bhindi", "Zara"],
    "Chotu": ["Bhindi"],
    "Zara": ["Tofu"],
}
start = {C}
seen = {start: 0}
q = deque([start])
while q:
    person = q.popleft()
    if person == "Momo":
        continue
    for f in friends[person]:
        if f not in seen:
            seen[f] = seen[person] + 1
            q.append(f)
print("knows the rumor (hops):", seen)
print("consequence:", f"Zara heard it after {seen['Zara']} hops. it's over" if "Zara" in seen else "Momo kept it. rumor contained, W friend")''',
[M('Who hears the rumor first, second, third…, in order of fewest hops?',
   ['Breadth-first search (BFS) with a queue on an adjacency list', 'Depth-first search with a stack', 'Sorting the names', 'Binary search'], 0,
   'BFS visits everyone 1 hop away, then 2 hops, and so on: exactly how a rumor spreads. The queue keeps that order.'),
 MS('How can the friendships be stored? (Select all that apply.)',
    ['An adjacency list: dict of name → list of friends', 'An adjacency matrix: a 2D table of True/False', 'One long string', 'A list of (a, b) friendship pairs (an edge list)', 'A single integer'], [0, 1, 3],
    'Adjacency list, matrix and edge list are the three standard ways to store a graph. Lists are best when most people have few friends.'),
 O('What does this print?', '''from collections import deque
g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
q, seen, order = deque(["A"]), {"A"}, []
while q:
    x = q.popleft()
    order.append(x)
    for y in g[x]:
        if y not in seen:
            seen.add(y)
            q.append(y)
print(order)''',
   ["['A', 'B', 'C', 'D']", "['A', 'B', 'D', 'C']", "['A', 'C', 'B', 'D']", "['A', 'B', 'C', 'D', 'D']"], 0,
   'BFS finishes hop 1 (B, C) before hop 2 (D). D is added only once because of the seen check. A DFS would give A, B, D, C.'),
 C('Count the hops', 'When f hears the rumor from person, record f\'s hop count.',
   'friends = {"Gargey": ["Bhindi"], "Bhindi": ["Tofu"], "Tofu": []}\nseen = {"Gargey": 0}\nfor person in ["Gargey", "Bhindi"]:\n    for f in friends[person]:\n        @@\nprint(seen)',
   'Set seen[f] to one more than seen[person].', 'seen[f] = seen[person] + 1',
   [(r'^seen\[f\]=seen\[person\]\+1$', 'seen[f] = seen[person] + 1')],
   'Each friend is one hop further than the person who told them: {"Gargey": 0, "Bhindi": 1, "Tofu": 2}.',
   wrong=['seen[f] = 1', 'seen[person] = seen[f] + 1']),
 C('Don\'t tell anyone twice', 'Without this check, people in a friend circle would hear it forever.',
   'from collections import deque\ng = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}\nq, seen = deque(["A"]), {"A"}\nwhile q:\n    x = q.popleft()\n    for y in g[x]:\n        @@\n            seen.add(y)\n            q.append(y)\nprint(sorted(seen))',
   'Write the if line: only continue when y has not been seen yet.', 'if y not in seen:',
   [(r'^if y not in seen:$', 'if y not in seen:')],
   'Without it A → B → A → B… loops forever. Output: ["A", "B", "C"].', wrong=['if y in seen:'])])

# ======================================================================================================
CH('st9', 'Deadline Boss Fight', '⏰', 'Heap (priority queue)',
   'Exam week. Three deadlines: the OS lab file is due on day 1, the aptitude mock on day 2, the DBMS assignment on day 3. Gargey does one task per day, always the one due soonest. His phone is buzzing with reels.',
   'What does Gargey do before starting?',
   [('Just one reel first… 📱', -70, 'heapq.heappush(tasks, (0, "doomscroll reels"))', '"Just one reel" (it was not just one).'),
    ('Phone in the drawer. Lock in. 🔒', 70, 'print("phone in the drawer. locked in.")', 'The aura of someone who will actually submit on time.')],
'''import heapq
tasks = []
heapq.heappush(tasks, (3, "DBMS assignment"))
heapq.heappush(tasks, (1, "OS lab file"))
heapq.heappush(tasks, (2, "aptitude mock"))
{C}
day = 1
while tasks:
    due, name = heapq.heappop(tasks)
    status = "on time" if day <= due else "LATE"
    print(f"day {day}: {name} (due day {due}) -> {status}")
    day += 1''',
[M('New tasks keep arriving and Gargey always takes the one due soonest. Which structure fits best?',
   ['Min-heap (priority queue): push and pop the smallest in O(log n)', 'Sort the whole list again after every new task', 'Stack', 'Queue'], 0,
   'A heap always keeps the smallest item at the top, and push/pop cost O(log n). Sorting again every time would be O(n log n).'),
 MS('Which statements about Python\'s heapq are true? (Select all that apply.)',
    ['heappush is O(log n)', 'heappop returns the smallest item', 'h[0] is always the smallest item', 'The heap list is fully sorted', 'Tuples are compared by their first item first'], [0, 1, 2, 4],
    'A heap is only partly ordered: each parent is smaller than its children. That is enough to always find the minimum at h[0].'),
 O('What does this print?', '''import heapq
h = []
for x in [5, 1, 4, 2]:
    heapq.heappush(h, x)
print(heapq.heappop(h), heapq.heappop(h), h[0])''',
   ['1 2 4', '5 1 4', '1 2 5', '1 4 2'], 0,
   'Pop gives the smallest: 1, then 2. What is left is {4, 5}, and h[0] is the smallest of those: 4.'),
 C('Take the most urgent task', 'Get the task with the nearest deadline.',
   'import heapq\ntasks = [(1, "OS lab file"), (3, "DBMS assignment"), (2, "aptitude mock")]\nheapq.heapify(tasks)\n@@\nprint(due, name)',
   'Pop the smallest task off the heap, unpacking it into due and name.', 'due, name = heapq.heappop(tasks)',
   [(r'^due,name=heapq\.heappop\(tasks\)$', 'due, name = heapq.heappop(tasks)')],
   'heappop removes and returns the smallest tuple: 1 OS lab file.', wrong=['due, name = tasks.pop()', 'due, name = tasks[0]']),
 C('Add a new deadline', 'The resume is due on day 2.',
   'import heapq\ntasks = [(1, "OS lab file"), (3, "DBMS assignment")]\n@@\nprint([heapq.heappop(tasks)[1] for _ in range(3)])',
   'Push the tuple (2, "resume") onto the heap.', 'heapq.heappush(tasks, (2, "resume"))',
   [(r'^heapq\.heappush\(tasks,\(2,"resume"\)\)$', 'heapq.heappush(tasks, (2, "resume"))')],
   'heappush keeps the heap valid. tasks.append would break the order. Output: ["OS lab file", "resume", "DBMS assignment"].',
   wrong=['tasks.append((2, "resume"))', 'heapq.heappush(tasks, 2, "resume")'])])

# ======================================================================================================
CH('st10', 'FINAL LEVEL: The Brainrot Boss', '🧠', 'LRU cache (hashmap + doubly linked list)',
   'The night before the final. The Algorithm (the final boss) floods Gargey\'s feed. His brain can hold only 3 things at once, and when a 4th arrives, whatever he looked at longest ago is forgotten. Right now his brain holds: a dancing cat, a sad hamster and his data structures notes. A screaming goat video is coming next, no matter what.',
   'Last move before the goat hits. What does Gargey do?',
   [('Revise the notes one more time 📒', 100, '"data structures notes"', 'Refreshing the notes makes them the newest memory. Big brain.'),
    ('Watch two more reels 🎞️', -100, '"one more reel", "and another reel"', 'The Algorithm smiles. It knows.')],
'''from collections import OrderedDict
class Brain:
    def __init__(self, size):
        self.size = size
        self.memes = OrderedDict()
    def see(self, meme):
        if meme in self.memes:
            self.memes.move_to_end(meme)
            print("rewatched:", meme)
            return
        self.memes[meme] = True
        if len(self.memes) > self.size:
            gone = self.memes.popitem(last=False)[0]
            print("forgot:", gone)
brain = Brain(3)
for meme in ["dancing cat", "sad hamster", "data structures notes", {C}, "screaming goat"]:
    brain.see(meme)
print("brain now:", list(brain.memes))
print("final exam:", "PASSED. sigma ending unlocked" if "data structures notes" in brain.memes else "the notes got forgotten. cooked")''',
[M('Gargey\'s brain must find a memory instantly AND know which one is the least recently used, both in O(1). Which combination?',
   ['A hashmap plus a doubly linked list (this is an LRU cache)', 'A plain list only', 'A stack only', 'A sorted array'], 0,
   'The hashmap finds the node in O(1). The doubly linked list keeps usage order and can unlink or move any node in O(1). Python\'s OrderedDict is exactly this.'),
 MS('Which statements about this LRU brain are true? (Select all that apply.)',
    ['move_to_end(meme) marks it as the most recently used', 'popitem(last=False) removes the least recently used', 'A plain list could do both in O(1)', 'OrderedDict is a hashmap with a doubly linked list inside', 'With size 3, there are at most 3 memes after each see()'], [0, 1, 3, 4],
    'A plain list would need O(n) to find or move an item. The cache size is checked after every insert.'),
 O('What does this print?', '''from collections import OrderedDict
c = OrderedDict()
for k in ["a", "b", "c"]:
    c[k] = 1
c.move_to_end("a")
c["d"] = 1
c.popitem(last=False)
print(list(c))''',
   ["['c', 'a', 'd']", "['b', 'c', 'd']", "['a', 'c', 'd']", "['b', 'c', 'a']"], 0,
   'a,b,c → move a to the end: b,c,a → add d: b,c,a,d → remove the oldest (b): c,a,d.'),
 C('Forget the oldest', 'The brain is over capacity. Forget the least recently used meme.',
   'from collections import OrderedDict\nmemes = OrderedDict([("cat", 1), ("hamster", 1), ("goat", 1), ("notes", 1)])\n@@\nprint(list(memes))',
   'Remove the oldest item from memes (one line).', 'memes.popitem(last=False)',
   [(r'^memes\.popitem\(last=false\)$', 'memes.popitem(last=False)')],
   'last=False pops from the front, the least recent: ["hamster", "goat", "notes"]. popitem() alone would forget the NEWEST.',
   wrong=['memes.popitem()', 'memes.pop()']),
 C('Refresh a memory', 'Gargey rewatches the cat video, so it is now his freshest memory.',
   'from collections import OrderedDict\nmemes = OrderedDict([("cat", 1), ("hamster", 1), ("notes", 1)])\n@@\nprint(list(memes))',
   'Mark "cat" as the most recently used (one line).', 'memes.move_to_end("cat")',
   [(r'^memes\.move_to_end\("cat"\)$', 'memes.move_to_end("cat")')],
   'The cat moves to the back (newest), so the hamster is now the next to be forgotten: ["hamster", "notes", "cat"].',
   wrong=['memes["cat"] = 1', 'memes.move_to_end("cat", last=False)'])])
