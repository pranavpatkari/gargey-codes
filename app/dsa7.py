"""Advanced arena: chapters 37-39 (Summit Trials, Twin-Stance Duels, Hall of Traps), their story text,
plain-words explanations and bosses."""
from dsa_kit import PAT
from dsa5a import QS_A
from dsa5b import QS_B
from dsa6 import QS_M, QS_E

ATTACK_PY = '''# How to attack a hard problem
def solve(data):
    # 1. Restate it: inputs, output, constraints (n up to?)
    # 2. Brute force first: what is the slow, obviously-correct way?
    # 3. Spot the waste: what does brute force recompute?
    # 4. Pick the pattern(s) that remove that waste
    # 5. List edge cases: empty, one item, duplicates, negatives, overflow
    # 6. Code it, then dry-run the smallest example by hand
    pass'''
ATTACK_JS = ATTACK_PY.replace('#', '//').replace('def solve(data):', 'function solve(data) {').replace('    pass', '}')
ATTACK_JAVA = ATTACK_JS.replace('function solve(data) {', 'static int solve(int[] data) {').replace('\n}', '\n    return 0;\n}')
SYN = [('Sort with a custom key', 'a.sort(key=lambda x: (-x[1], x[0]))', 'a.sort((x, y) => y[1] - x[1] || x[0] - y[0]);', 'a.sort((x, y) -> y[1] != x[1] ? y[1] - x[1] : x[0] - y[0]);'),
       ('Binary search helper', 'import bisect; bisect.bisect_left(a, x)', 'write lo/hi loop', 'Collections.binarySearch(list, x)'),
       ('Heap', 'import heapq; heapq.heappush(h, x)', 'class Heap (provided)', 'new PriorityQueue<>()'),
       ('Memoised recursion', 'from functools import cache\n@cache\ndef f(i, j): ...', 'const memo = new Map();', 'Map<String,Integer> memo = new HashMap<>();'),
       ('32-bit limits', '-2**31, 2**31 - 1', '-(2 ** 31), 2 ** 31 - 1', 'Integer.MIN_VALUE, Integer.MAX_VALUE')]

PATTERNS = [
PAT('sum', 'Summit Trials: medium & hard', '🏔️', 'Advanced arena',
 'Thirty interview-grade problems that are harder versions of the stances you learnt: monotonic deques, interval DP, Tarjan\'s bridges, trie + backtracking, DP with binary search. Each says which stances it needs.',
 'Like a final exam after the chapter tests: same ideas, but you must decide which idea fits and combine it with care.',
 ['n up to 10⁵: you need O(n log n) or better', '"minimum / maximum … over all ways" (DP)', '"every window", "every pair" (sliding window / two pointers)', 'Graphs with "critical", "must", "cheapest"'],
 [('Brute force', 'The slow, obviously correct solution. Write it in your head first.'),
  ('Constraints', 'Limits like n ≤ 10⁵ that tell you how fast the solution must be.'),
  ('Interval DP', 'dp[l][r] over ranges, filled by growing range length (burst balloons).'),
  ('Monotonic deque', 'A queue that keeps values in order so the front is always the max/min of a window.'),
  ('Memoisation', 'Caching results of recursive calls so each state is solved once.')],
 ['Restate the problem and the constraints.', 'Think of the brute force and what it repeats.', 'Choose the stance(s) that remove the repetition.', 'List edge cases, code, dry-run.'],
 'Target: O(n log n) or O(n²) for n ≤ 10⁴, O(n) for n ≤ 10⁶.', SYN, (ATTACK_PY, ATTACK_JS, ATTACK_JAVA),
 ['Coding before you know the brute force: you will not know what to optimise.', 'Ignoring constraints: an O(n²) idea fails at n = 10⁵.'],
 QS_A + QS_B),
PAT('duo', 'Twin-Stance Duels: multi-pattern', '⚔️', 'Advanced arena',
 'Real interview problems rarely use one pattern. These ten each need two or three stances working together: count with a map then pick with a heap, binary search on the answer with a two-pointer check, DFS to find an island then BFS to reach the next.',
 'Cooking a full thali: rice, dal and sabzi each have their own method, and dinner is ready only when they come together.',
 ['One step "finds" or "groups", another step "measures" or "chooses"', '"k-th smallest" over pairs or a huge space', 'Find something first, then compute distances from it', 'A class whose operations need two structures'],
 [('Pipeline', 'Pattern A produces something that pattern B consumes (count → sort).'),
  ('Check function', 'A fast "is this answer possible?" test, used inside binary search.'),
  ('Multi-source BFS', 'BFS that starts from many cells at once.'),
  ('Hierholzer', 'An algorithm for a path that uses every edge exactly once.'),
  ('Composite structure', 'Two data structures kept in sync (map + stacks).')],
 ['Split the problem into stages.', 'Name the stance for each stage.', 'Make sure the output of one stage is exactly what the next needs.', 'Check the total complexity.'],
 'Usually the slowest stage decides the total, e.g. O(n log n) sort + O(n) scan = O(n log n).', SYN, (ATTACK_PY, ATTACK_JS, ATTACK_JAVA),
 ['Forcing a single pattern onto a two-stage problem.', 'Recomputing stage 1 inside stage 2 (e.g. re-counting inside a loop).'],
 QS_M),
PAT('trap', 'Hall of Traps: tricky edge cases', '🪤', 'Advanced arena',
 'These problems look easy, but each hides edge cases that interviewers love: 32-bit overflow, empty input, duplicates, a final carry, signs and spaces. The tests include every trap, and each boss lists its traps after you try.',
 'Like proofreading a cheque before signing it: the amount looks right, but a missing zero or an extra space can cost a lot.',
 ['"32-bit integer", "overflow", "clamp"', '"may contain duplicates", "may be empty"', 'Parsing user input (spaces, signs, letters)', 'Numbers as digits or strings with carries'],
 [('Edge case', 'An unusual input at the limits: empty, single item, maximum value, duplicates.'),
  ('Overflow', 'A result too big for its type (Java int: −2³¹ … 2³¹ − 1).'),
  ('Clamp', 'Force a value into a range: max(lo, min(hi, x)).'),
  ('Truncate toward zero', 'Drop the fraction: −7 / 2 → −3 (Python // gives −4!).'),
  ('Sentinel / dummy', 'A fake value or node that removes special cases.')],
 ['Solve the normal case.', 'Before coding, list edge cases out loud: empty, one, two equal, negative, max/min, overflow.', 'Make the code handle each one, ideally without special-case spaghetti.', 'Test the traps first.'],
 'Usually O(n); the difficulty is correctness, not speed.', SYN, (ATTACK_PY, ATTACK_JS, ATTACK_JAVA),
 ['Python // floors (−7 // 2 = −4) while Java and C truncate (−3).', 'Math.abs(Integer.MIN_VALUE) is still negative in Java.'],
 QS_E),
]

CH = {
'sum': ('The Summit Trials', 'Above the clouds, the mountain\'s strongest demons wait. Each one needs a stance Gargey already knows, but sharper and faster than before.', 'Summit Focus'),
'duo': ('The Twin-Stance Duels', 'In the dojo at the peak, every opponent switches styles mid-fight. Gargey must chain two or three stances without a pause.', 'Stance Chain'),
'trap': ('The Hall of Traps', 'A hall that looks empty. One wrong step (an empty list, an overflow, a stray space) and the floor gives way.', 'Careful Step'),
}

BOSS = {
'a1': ('Monsoon Naga', 'It hides water between the rooftops.'), 'a2': ('Peak Phantom', 'It recomputes every window\'s max.'),
'a3': ('Keyword Kraken', 'It buries the keywords in a long transcript.'), 'a4': ('Rising Wyrm', 'Its streaks hide among falling prices.'),
'a5': ('Nesting Nue', 'Brackets inside brackets inside brackets.'), 'a6': ('Asteroid Asura', 'Rocks flying both ways.'),
'a7': ('Crate Kobold', 'Returns make the totals negative.'), 'a8': ('Mirror Muse', 'A melody with a hidden mirror.'),
'a9': ('Balloon Bakeneko', 'The popping order changes everything.'), 'a10': ('Wildcard Wraith', 'Stars that match anything.'),
'a11': ('Stream Siren', 'Two chats tangled into one.'), 'a12': ('Alien Archivist', 'An alphabet nobody knows.'),
'a13': ('Cable Cutter', 'One snip and the network splits.'), 'a14': ('Flood Leviathan', 'The city sinks a little more every hour.'),
'a15': ('Puzzle Hydra', 'Many words, one board.'), 'a16': ('Royal Revenant', 'Guards who argue on every line.'),
'a17': ('Chart Shredder', 'It tore up the org chart.'), 'a18': ('Trail Troll', 'Muddy patches on the best trail.'),
'a19': ('Ancestor Shade', 'It hides the family\'s roots.'), 'a20': ('Cooldown Cyclops', 'Jobs that must rest between runs.'),
'a21': ('Belt Bandit', 'Destinations mixed on one belt.'), 'a22': ('Price-Cap Pishacha', 'Products that multiply too fast.'),
'a23': ('Rival Rakshasa', 'Rivals hiding behind you.'), 'a24': ('Gig Goblin', 'Overlapping offers everywhere.'),
'a25': ('Balloon Banshee', 'A wall full of balloons.'), 'a26': ('Fare Fiend', 'Many ways to pay the same fare.'),
'a27': ('Cut Kitsune', 'Too many cuts, too few mirrors.'), 'a28': ('Roof Rakshasa', 'Blocked cells all over the roof.'),
'a29': ('Snake Sovereign', 'Snakes and ladders, twisted board.'), 'a30': ('Clone Conjurer', 'One customer, many accounts.'),
'b1': ('Tie-Break Tengu', 'Equal counts, unfair order.'), 'b2': ('Pair Pishacha', 'Millions of house pairs.'),
'b3': ('Bridge Breaker', 'Two islands, no bridge.'), 'b4': ('Volcano Vetala', 'Land rises cell by cell.'),
'b5': ('Calendar Kraken', 'Everyone busy at different times.'), 'b6': ('Ticket Trickster', 'Tickets with no order.'),
'b7': ('Uphill Ogre', 'Slopes that only go up.'), 'b8': ('Degree Daemon', 'Courses that wait on courses.'),
'b9': ('Route Rakshasa', 'Buses that loop forever.'), 'b10': ('Rush-Hour Rakshasa', 'The most popular dish jumps the queue.'),
'e1': ('Overflow Oni', 'Digits that burst out of 32 bits.'), 'e2': ('Typo Trickster', 'Spaces, signs and letters in the input.'),
'e3': ('Divider Djinn', 'No calculator, and one number that overflows.'), 'e4': ('Duplicate Doppelgänger', 'Copies that hide the rotation.'),
'e5': ('Carry Kappa', 'A carry that sneaks past the last digit.'), 'e6': ('Prefix Poltergeist', 'Empty codes and empty lists.'),
'e7': ('One-Typo Tengu', 'Which side was the typo on?'), 'e8': ('Cheque Chimera', 'Zeros that must stay silent.'),
'e9': ('Permutation Phantom', 'The last arrangement must wrap around.'), 'e10': ('Calculator Kraken', 'Spaces and precedence everywhere.'),
}

SIMPLE = {
'a1': ('Water at a spot = the shorter of the tallest walls on its left and right, minus its height. Two pointers find it from both ends in one pass.', 'Like filling a bathtub that has walls of different heights.'),
'a2': ('Keep a queue of indexes whose values decrease. Drop smaller ones from the back when a bigger value comes, and drop expired ones from the front. The front is the window max.', 'Like a queue where short people leave as soon as someone taller joins behind them.'),
'a3': ('Grow the window until it contains every needed letter, then shrink from the left while it still does, noting the shortest.', 'Like stretching your arms to catch every item, then pulling in as far as you can without dropping any.'),
'a4': ('Keep the smallest possible ending value for every streak length. Each new price replaces the first ending that is ≥ it (binary search).', 'Like keeping the cheapest "last card" for each length of rising card pile.'),
'a5': ('A stack remembers the outer text and the repeat count. When a bracket closes, repeat the inner text and glue it to the outer text.', 'Like Russian dolls: open the inner doll, then put it back into the outer one.'),
'a6': ('A stack holds the survivors. A left-moving asteroid fights the right-movers on top until it dies or none are left.', 'Like a tug of war line where each new player challenges whoever faces them.'),
'a7': ('Two running totals with the same remainder mod k enclose a stretch divisible by k. Count remainders as you go.', 'Like two clocks showing the same time: the hours between them are a whole number of days.'),
'a8': ('dp over ranges: matching ends add 2 to the best inside; otherwise drop one end.', 'Like folding a ribbon from both ends and keeping only matching beads.'),
'a9': ('Think about which balloon pops LAST in a range: its neighbours are the range borders, and the two sides become independent.', 'Like deciding the last piece removed in a game of Jenga.'),
'a10': ('Table of "does the first i letters match the first j pattern characters?". A star either matches nothing or one more letter.', 'Like a search box where * is a stretchable blank.'),
'a11': ('Table of "can the first i of s1 and j of s2 make the first i + j of s3?". The last letter came from s1 or s2.', 'Like checking if a mixed deck could come from shuffling two ordered decks together.'),
'a12': ('Neighbouring words reveal one letter order each. Build a graph from them and take letters with nothing before them, smallest first.', 'Like working out a family\'s birth order from who said "I am older than…".'),
'a13': ('DFS remembers when each server was reached and the earliest server its subtree can climb back to. If a child cannot climb back past its parent, that cable is critical.', 'Like finding the bridges in a city whose loss would cut off a neighbourhood.'),
'a14': ('Always expand the reachable cell with the lowest height; the time needed is the highest cell on the path so far.', 'Like waiting for the flood to rise just enough to swim the easiest route.'),
'a15': ('Put all words in a letter tree. DFS on the board while walking the tree; stop as soon as no word continues.', 'Like one search party looking for all the names at once instead of one party per name.'),
'a16': ('Place one guard per row. Keep sets of used columns and diagonals, and undo when you backtrack.', 'Like seating guests who quarrel along rows, columns and diagonals.'),
'a17': ('The first preorder ID is the root. Its position in the inorder list splits the left and right teams. Repeat for each team.', 'Like rebuilding a family tree from a list of "parents first" and a list of "left to right".'),
'a18': ('At each viewpoint, the best trail bending there = its score + best non-negative branch on each side. Pass up only one branch.', 'Like choosing the best mountain ridge walk: you can only go down one side when continuing.'),
'a19': ('Search both sides. If p and q are found on different sides, this person is the common ancestor; otherwise pass up what was found.', 'Like two relatives tracing their families upward until the branches meet.'),
'a20': ('The most frequent job builds the frame (with n gaps between copies); other jobs fill the gaps. If they overflow, no idle time is needed.', 'Like a busy cook who must let one oven rest between batches.'),
'a21': ('Note where each letter appears last. Extend the current piece to cover the last appearance of every letter seen, and cut when you reach that end.', 'Like closing a box only after the last item for that box has passed.'),
'a22': ('Keep a running product in a window; shrink while it is too big. Every valid window adds (right − left + 1) bundles ending here.', 'Like a shopping basket that must stay under budget as you slide along the shelf.'),
'a23': ('Merge sort the runners. While merging, every right-side runner placed before a left-side runner was smaller and behind them.', 'Like counting how many slower runners you lapped as the groups merge.'),
'a24': ('Sort gigs by end time. For each gig, take it (its pay + best before it starts, found by binary search) or skip it.', 'Like planning a weekend of paid events, never two at once.'),
'a25': ('Sort balloons by end. Shoot at the end of the first balloon; shoot again only when a balloon starts after the last arrow.', 'Like a photographer timing one flash to catch as many people as possible.'),
'a26': ('ways[x] counts combinations for amount x. Add one coin type at a time so each combination is counted once.', 'Like counting outfits by adding one type of clothing at a time.'),
'a27': ('Grow palindromes from every centre; each one lets the cut count at its right end be "cuts before its start + 1".', 'Like cutting a ribbon into mirror-image pieces with the fewest snips.'),
'a28': ('Each row becomes a histogram of stacked 1s; find the biggest rectangle in each histogram with a stack.', 'Like stacking boxes column by column and finding the biggest flat block.'),
'a29': ('Each square is a node; one roll reaches up to 6 squares (then follow snakes/ladders). BFS counts rolls.', 'Like asking "where can I be after 1 roll, 2 rolls…?" until you reach the end.'),
'a30': ('Treat emails as nodes and join all emails of an account. Each final group is one person; sort its emails.', 'Like merging contact cards that share a phone number.'),
'b1': ('Count the words, then sort by (higher count first, then alphabetical) and take the first k.', 'Like a leaderboard where equal scores are listed alphabetically.'),
'b2': ('Sort, then guess a distance d with binary search. Two pointers count pairs within d; the smallest d with at least k pairs wins.', 'Like guessing a radius and counting neighbours inside it.'),
'b3': ('DFS marks the first island. BFS from all its cells at once spreads over water; the first ring touching land is the bridge length.', 'Like ink spreading from one island until it touches the other.'),
'b4': ('Each new land cell is a new island, then merges with land neighbours using union-find; each merge removes one island.', 'Like puddles joining into lakes as rain falls.'),
'b5': ('Put everyone\'s busy intervals together, sort and merge them. The gaps between merged blocks are free for everyone.', 'Like overlaying everyone\'s calendars and looking for blank spaces.'),
'b6': ('From each airport always fly to the alphabetically smallest unused destination; add an airport to the route when it runs out of tickets, then reverse.', 'Like retracing a trip from a shoebox of tickets.'),
'b7': ('From each cell, the longest uphill path = 1 + the best uphill path of any higher neighbour. Cache each cell\'s answer.', 'Like remembering the longest climb from every viewpoint so you never re-walk it.'),
'b8': ('Process courses in topological order. A course finishes at (latest finish of its prerequisites) + its own time.', 'Like a project plan where a task starts when its slowest predecessor ends.'),
'b9': ('Map each stop to its buses, then BFS over buses: each level is one more bus boarded.', 'Like counting how many changes you need on a metro map.'),
'b10': ('Count each dish and keep one stack per count. Pop from the stack of the highest count.', 'Like a kitchen board grouping orders by how popular they are.'),
'e1': ('Reverse the digits of the absolute value, put the sign back, and return 0 if it no longer fits 32 bits.', 'Like reading a meter backwards and checking the display has enough digits.'),
'e2': ('Skip spaces, read one optional sign, read digits until something else appears, then clamp to the 32-bit range.', 'Like reading a cheque amount and ignoring junk after the number.'),
'e3': ('Subtract the biggest doubled divisor that fits, again and again, counting how many divisors you removed. Handle the sign and the one overflow case.', 'Like paying a bill with the biggest notes first.'),
'e4': ('Binary search comparing middle with the right end; when they are equal you cannot tell, so shrink the right end by one.', 'Like searching a rotated shelf where some books look identical.'),
'e5': ('Add digit by digit from the front of both lists (ones first), carrying as needed, and keep going while there is any carry.', 'Like column addition starting from the ones column.'),
'e6': ('Start with the first code as the prefix and shorten it until every code starts with it.', 'Like trimming a label until it fits every box in the batch.'),
'e7': ('Compare from both ends. At the first mismatch, try skipping the left letter or the right letter and check the rest is a palindrome.', 'Like finding the one misprinted letter in a mirrored word.'),
'e8': ('Split the number into groups of three digits. Write each group in words and add Thousand / Million / Billion, skipping empty groups.', 'Like reading 1,234,567 aloud in chunks.'),
'e9': ('From the right, find the first digit smaller than the one after it. Swap it with the smallest bigger digit to its right, then reverse the tail.', 'Like an odometer clicking to the very next reading.'),
'e10': ('Read numbers and remember the previous operator. + and − push signed numbers; * and / combine with the last number immediately. Add everything at the end.', 'Like a cashier who multiplies quantities first and adds the totals last.'),
}
