"""Deep dives and levels 2–9 for Tarot Trials 1–6 (v1.25), with C++ and Java versions of every code level."""
from content16 import M, MS, O, C
from langkit import cpp, cmain, java, code
from levels import level, deep

# ======================================================================================================
# tr1 Two Sum
deep('tr1_fool', M('🔬 Deep dive: the Fool\'s 2 million comparisons take a few milliseconds in C++ but around 0.1–0.3 s in Python. What does that tell you?',
    ['Big-O is the same, O(n²), but each step is cheaper in compiled code: constant factors are real', 'C++ has a better Big-O', 'Python skips comparisons', 'The timings must be wrong'], 0,
    'Big-O tells you how the work GROWS. The language decides how much each unit of work costs. A 30–100× constant factor is normal between CPython and optimised C++.'))
deep('tr1_magician', MS('🔬 Deep dive: two keys land in the same hashmap bucket (a collision). What really happens? (Select all that apply.)',
    ['Python\'s dict uses open addressing: it probes other slots', 'Java\'s HashMap chains the entries and turns a long chain (8+) into a red-black tree', 'If EVERY key collides, lookups degrade towards O(n)', 'The second key silently overwrites the first', 'C++\'s unordered_map keeps its keys sorted'], [0, 1, 2],
    'Collisions are normal and handled: keys are still compared with ==/equals. The O(1) promise is for the AVERAGE case. C++ unordered_map uses buckets with chaining and no ordering.'))
deep('tr1_lovers', M('🔬 Deep dive: on the big test (already sorted) the Lovers\' sort costs about 4,000 comparisons in Python and Java, but about 26,000 in C++. Why?',
    ['TimSort (Python, and Java for objects) spots runs that are already sorted and finishes in about n comparisons; C++\'s std::sort (introsort) never looks for runs', 'C++ is a slower language', 'Java skips the sort', 'The C++ data is different'], 0,
    'Switch the language and compare the qi! Adaptive sorts love nearly-sorted real-world data. std::stable_sort is a merge sort and also benefits a bit.'))
deep('tr1_tower', M('🔬 Deep dive: how do real libraries stop the Tower collapsing on sorted input?',
    ['Self-balancing trees (red-black in C++\'s std::map and Java\'s TreeMap) rotate after inserts to keep the height O(log n)', 'They shuffle the input first', 'They use recursion instead', 'They don\'t: std::map is O(n) on sorted input'], 0,
    'A red-black tree keeps its longest path at most 2× its shortest, so every search, insert and delete is O(log n), whatever the order of the input.'))
level('tr1', 2, 'universe', 'The Sorted Realm', 'In this universe the stones arrive ALREADY SORTED, and a curse forbids extra memory: O(1) extra space only.',
      M('Which card rules this universe?', ['VI · The Lovers: two pointers, and with sorted input no sort is needed: O(n) time, O(1) space', 'I · The Magician: a hashmap', 'XVI · The Tower: a BST', '0 · The Fool: brute force'], 0,
        'Sorted input removes the Lovers\' only cost. The Fool also fits O(1) space but is O(n²); the hashmap and the tree need O(n) memory.'))
level('tr1', 3, 'universe', 'The Stream Realm', 'Stones arrive one at a time, forever. After EACH stone you must say whether any two stones seen so far add up to the target.',
      M('Which card rules this universe?', ['I · The Magician: keep every stone in a hashmap; each new stone checks its complement in O(1)', 'VI · The Lovers: re-sort everything each time', '0 · The Fool: recheck every pair each time', 'XVI · The Tower: rebuild the tree each time'], 0,
        'The hashmap card is naturally "online": it never needs the whole input. Re-sorting after every stone would cost O(n log n) per stone.'))
level('tr1', 4, 'universe', 'The Tiny Realm', 'Only 8 stones, ever. The code must be written in 60 seconds and be obviously correct.',
      M('Which card rules this universe?', ['0 · The Fool: for n = 8 there are 28 pairs; the simplest correct code wins', 'I · The Magician', 'VI · The Lovers', 'XVI · The Tower'], 0,
        'Big-O describes growth. At n = 8 every card is instant, so clarity and correctness matter more. Knowing when NOT to optimise is a senior skill.'))
level('tr1', 5, 'edge', 'Edge-case Hell', 'The Elder throws cursed inputs at your solution.',
      MS('Which edge cases must a Two Sum solution handle? (Select all that apply.)',
         ['The pair uses two EQUAL values, like [3, 3] with target 6', 'Negative numbers', 'No pair exists, so return a clear "not found"', 'An empty list', 'The numbers are always sorted'], [0, 1, 2, 3],
         'Equal values are exactly why the Magician checks BEFORE storing. Sorted input is an assumption, not an edge case: never assume it unless you are told.'))
level('tr1', 6, 'variant', 'Variant: Count Every Pair', 'The Elder changes the rules: count HOW MANY pairs add up to the target (equal values count separately).',
      C('Count the pairs', 'For each stone, every earlier stone equal to target - x makes one more pair.',
        'def count_pairs(nums, target):\n    seen, pairs = {}, 0\n    for x in nums:\n        @@\n        seen[x] = seen.get(x, 0) + 1\n    return pairs\nprint(count_pairs([1, 5, 7, -1, 5], 6))',
        'Add the number of times target - x was seen before (0 if never) to pairs.', 'pairs += seen.get(target - x, 0)',
        [(r'^pairs(\+=seen\.get\(target-x,0\)|=pairs\+seen\.get\(target-x,0\))$', 'pairs += seen.get(target - x, 0)')],
        'The dict now stores COUNTS, not positions. Pairs: (1, 5), (1, 5), (7, -1). Output: 3.', wrong=['pairs += 1', 'pairs += seen[target - x]']))
code('tr1_l6_s1', 'cpp', cpp('''int count_pairs(const vector<int>& nums, int target) {
    unordered_map<int, int> seen;
    int pairs = 0;
    for (int x : nums) {
        @@
        seen[x]++;
    }
    return pairs;
}''', cmain('printf("%d\\n", count_pairs({1, 5, 7, -1, 5}, 6));')), 'pairs += seen[target - x];',
     [(r'^pairs\+=(seen\[target-x\]|seen\.count\(target-x\)\?seen\[target-x\]:0|seen\.contains\(target-x\)\?seen\[target-x\]:0);$', 'pairs += seen[target - x];')],
     task='Add how many times target - x was seen before to pairs (one line).', why='operator[] gives 0 for unseen values (it also inserts them, which is harmless here). Output: 3.',
     alts=['pairs += seen.count(target - x) ? seen[target - x] : 0;'], wrong=['pairs++;', 'pairs += seen[x];'])
code('tr1_l6_s1', 'java', java('''static int countPairs(int[] nums, int target) {
    Map<Integer, Integer> seen = new HashMap<>();
    int pairs = 0;
    for (int x : nums) {
        @@
        seen.merge(x, 1, Integer::sum);
    }
    return pairs;
}''', 'System.out.println(countPairs(new int[]{1, 5, 7, -1, 5}, 6));'), 'pairs += seen.getOrDefault(target - x, 0);',
     [(r'^pairs(\+=|=pairs\+)seen\.getordefault\(target-x,0\);$', 'pairs += seen.getOrDefault(target - x, 0);')], task='Add how many times target - x was seen before to pairs (one line).',
     why='get would return null for unseen values, and unboxing null throws. Output: 3.', wrong=['pairs += seen.get(target - x);', 'pairs++;'])
level('tr1', 7, 'sanctum', 'Inner Sanctum: The Growing Table', 'Deep inside the Magician\'s palace, the hash table runs out of room and rebuilds itself.',
      MS('A hashmap grows its table when it gets too full. Which statements are true? (Select all that apply.)',
         ['The one insert that triggers a resize costs O(n), because every entry is placed again', 'Averaged over many inserts it is still O(1) (amortized)', 'Java\'s HashMap resizes when it is 75% full (load factor 0.75)', 'Resizing changes each key\'s hash value', 'Reserving space up front (reserve in C++, an initial capacity in Java) avoids repeated resizing'], [0, 1, 2, 4],
         'Hash VALUES stay the same; only their bucket positions change (hash mod the table size). Doubling the size makes the total copy work about 2n over n inserts.'))
level('tr1', 8, 'interview', 'Interview Chamber', 'The interviewer smiles: "Your hashmap solution is O(n) time and O(n) space. Can you do it in O(1) space?"',
      M('What is the best answer?', ['"If I may sort the input, sort plus two pointers uses O(1) extra space but O(n log n) time. Without sorting, O(1) space pushes me back to O(n²) brute force."', '"No, impossible."', '"Yes: use a smaller hashmap."', '"Use recursion, which uses no memory."'], 0,
        'Interviewers want the TRADE-OFF, said out loud: time vs memory vs modifying the input. Also mention that sorting loses the original indexes unless you keep them.'))
level('tr1', 9, 'boss', 'FINAL BOSS: The Three-Stone Demon', 'The demon demands THREE stones that add up to zero: 3Sum.',
      C('Hunt the triple', 'Sort, fix one stone i, then run the Lovers\' two pointers on the rest.',
        'def three_sum(nums):\n    nums = sorted(nums)\n    for i in range(len(nums) - 2):\n        lo, hi = i + 1, len(nums) - 1\n        while lo < hi:\n            s = nums[i] + nums[lo] + nums[hi]\n            if s == 0:\n                return (nums[i], nums[lo], nums[hi])\n            @@\n            else:\n                hi -= 1\n    return None\nprint(three_sum([-1, 0, 1, 2, -1, -4]), three_sum([1, 2, 3]))',
        'Two lines: if s is below 0, move lo one step right.', 'if s < 0:\n    lo += 1', [(r'^if s<0:lo\+=1$', 'if s < 0: then lo += 1')],
        'Sorted: -4 -1 -1 0 1 2. With i on the first -1: -1 + -1 + 2 = 0. Output: (-1, -1, 2) None.', wrong=['if s > 0:\n    lo += 1']),
      M('What is the time complexity of sort + "fix one, two pointers" for 3Sum?', ['O(n²)', 'O(n log n)', 'O(n³)', 'O(n)'], 0,
        'There are n choices of i, each followed by an O(n) two-pointer sweep. The O(n log n) sort is smaller. Brute force would be O(n³).'))
code('tr1_l9_s1', 'cpp', cpp('''vector<int> three_sum(vector<int> nums) {
    sort(nums.begin(), nums.end());
    for (int i = 0; i + 2 < (int)nums.size(); i++) {
        int lo = i + 1, hi = (int)nums.size() - 1;
        while (lo < hi) {
            int s = nums[i] + nums[lo] + nums[hi];
            if (s == 0) return {nums[i], nums[lo], nums[hi]};
            @@
            else hi--;
        }
    }
    return {};
}''', cmain('''for (int x : three_sum({-1, 0, 1, 2, -1, -4})) cout << x << " ";
cout << "| " << three_sum({1, 2, 3}).size() << endl;''')), 'if (s < 0) lo++;', [(r'^if\(s<0\)(lo\+\+|\+\+lo|lo\+=1);$', 'if (s < 0) lo++;')],
     task='One line: if s is below 0, move lo one step right.', why='Output: -1 -1 2 | 0.', wrong=['if (s > 0) lo++;'])
code('tr1_l9_s1', 'java', java('''static int[] threeSum(int[] nums) {
    Arrays.sort(nums);
    for (int i = 0; i + 2 < nums.length; i++) {
        int lo = i + 1, hi = nums.length - 1;
        while (lo < hi) {
            int s = nums[i] + nums[lo] + nums[hi];
            if (s == 0) return new int[]{nums[i], nums[lo], nums[hi]};
            @@
            else hi--;
        }
    }
    return new int[0];
}''', 'System.out.println(Arrays.toString(threeSum(new int[]{-1, 0, 1, 2, -1, -4})) + " " + threeSum(new int[]{1, 2, 3}).length);'), 'if (s < 0) lo++;',
     [(r'^if\(s<0\)(lo\+\+|\+\+lo|lo\+=1);$', 'if (s < 0) lo++;')], task='One line: if s is below 0, move lo one step right.', why='Output: [-1, -1, 2] 0.', wrong=['if (s > 0) lo++;'])

# ======================================================================================================
# tr2 duplicates
deep('tr2_fool', M('🔬 Deep dive: why does the inner loop start at i + 1 instead of 0?',
    ['Pairs (i, j) and (j, i) are the same comparison, and i == j would compare a disciple with themselves', 'Starting at 0 would crash', 'It makes the algorithm O(n)', 'Arrays start at 1'], 0,
    'It halves the work (n²/2 instead of n²) and removes self-matches. Same Big-O, half the qi.'))
deep('tr2_hermit', MS('🔬 Deep dive: sorting to find duplicates has side effects. Which are true? (Select all that apply.)',
    ['Sorting in place destroys the original order', 'Sorting a copy keeps the original safe but costs O(n) extra memory', 'After sorting, all copies of a value sit next to each other', 'Sorting needs a hashmap', 'Sorting is O(n) for any input'], [0, 1, 2],
    'Interviewers often ask "can I modify the input?". Saying the trade-off out loud earns points.'))
deep('tr2_star', M('🔬 Deep dive: what makes a hash set\'s average O(1) lookup possible?',
    ['A good hash function spreads keys evenly over many buckets, so each bucket holds about one key', 'It keeps the keys sorted', 'It stores keys in a linked list', 'It checks every key, but very fast'], 0,
    'Lookup = hash the key, jump to its bucket, compare the few keys there. A bad hash that sends everything to one bucket makes it O(n).'))
deep('tr2_wheel', M('🔬 Deep dive: the Wheel uses vector<bool> in C++ and boolean[] in Java. What is special about C++\'s vector<bool>?',
    ['It packs 8 flags into each byte (a bitset), while Java\'s boolean[] uses about a byte per flag', 'It is identical to boolean[]', 'It stores ints', 'It cannot be indexed'], 0,
    'vector<bool> is a space-saving specialisation: it is 8× smaller, but its elements are not real bool& references. Python lists of True/False cost much more per item.'))
level('tr2', 2, 'universe', 'The Read-Only Realm', 'The register is engraved in stone: you may NOT modify or copy it (O(1) extra memory). IDs are 1..n, stored in n + 1 slots, with exactly one ID repeated.',
      M('Which card rules this universe?', ['A NEW card: Floyd\'s tortoise and hare. Treat each value as a pointer to the next index; the duplicate is where the cycle begins.', 'XVII · The Star (it needs O(n) memory)', 'IX · The Hermit (sorting modifies the register)', 'X · Wheel of Fortune (it needs O(n) memory)'], 0,
        'The 1..n range turns the array into a linked list with a cycle, and Floyd finds the cycle start in O(n) time and O(1) space. This is a famous interview puzzle.'))
level('tr2', 3, 'universe', 'The Huge-ID Realm', 'Disciple IDs are now 64-bit numbers like 9,007,199,254,740,993.',
      M('Which card rules this universe?', ['XVII · The Star: a hash set does not care how big the values are', 'X · Wheel of Fortune: an array with one slot per possible ID', '0 · The Fool', 'Nothing works'], 0,
        'The Wheel would need an array of 9 quadrillion slots. Its memory depends on the VALUES, the Star\'s on the COUNT.'))
level('tr2', 4, 'universe', 'The Sorted Realm', 'The register is already sorted by ID.',
      M('Which card rules this universe?', ['IX · The Hermit, minus the sort: just compare neighbours, O(n) time and O(1) space', 'XVII · The Star', '0 · The Fool', 'X · Wheel of Fortune'], 0, 'Recognising that a precondition is already met is half of optimisation.'))
level('tr2', 5, 'edge', 'Edge-case Hell', 'Cursed registers arrive.',
      MS('Which inputs must your duplicate finder survive? (Select all that apply.)',
         ['Several different IDs repeat (report the first one found)', 'The repeated ID is 0 (careful with code that treats 0 as "false" or "empty")', 'No duplicate at all, so return a clear "none"', 'Negative IDs (the Wheel breaks)', 'IDs are always unique'], [0, 1, 2, 3],
         'In C++ an index of -1 is undefined behaviour; in Java it throws ArrayIndexOutOfBoundsException. Edge cases are where these differences bite.'))
level('tr2', 6, 'variant', 'Variant: Near Twins', 'Now the Elder only cares about twins standing within k places of each other.',
      C('Twins within k', 'last remembers the latest position of every ID.',
        'def near_dup(nums, k):\n    last = {}\n    for i, x in enumerate(nums):\n        @@\n            return True\n        last[x] = i\n    return False\nprint(near_dup([1, 2, 3, 1], 3), near_dup([1, 2, 3, 1], 2))',
        'Write the if line: x was seen before AND its last position is at most k places back.', 'if x in last and i - last[x] <= k:',
        [(r'^if x in last and i-last\[x\]<=k:$', 'if x in last and i - last[x] <= k:')],
        'Check "in" first, or last[x] raises KeyError. Output: True False.', wrong=['if i - last[x] <= k:', 'if x in last:']))
code('tr2_l6_s1', 'cpp', cpp('''bool near_dup(const vector<int>& nums, int k) {
    unordered_map<int, int> last;
    for (int i = 0; i < (int)nums.size(); i++) {
        int x = nums[i];
        @@
            return true;
        last[x] = i;
    }
    return false;
}''', cmain('cout << boolalpha << near_dup({1, 2, 3, 1}, 3) << " " << near_dup({1, 2, 3, 1}, 2) << endl;')), 'if (last.count(x) && i - last[x] <= k)',
     [(r'^if\(last\.(count\(x\)|contains\(x\))&&i-last\[x\]<=k\)$', 'if (last.count(x) && i - last[x] <= k)')], task='Write the if line: x was seen AND i - last[x] <= k (no braces).',
     why='Without the count check, last[x] would insert 0 for a new x, and i - 0 <= k could wrongly be true! Output: true false.', wrong=['if (i - last[x] <= k)'])
code('tr2_l6_s1', 'java', java('''static boolean nearDup(int[] nums, int k) {
    Map<Integer, Integer> last = new HashMap<>();
    for (int i = 0; i < nums.length; i++) {
        int x = nums[i];
        @@
            return true;
        last.put(x, i);
    }
    return false;
}''', 'System.out.println(nearDup(new int[]{1, 2, 3, 1}, 3) + " " + nearDup(new int[]{1, 2, 3, 1}, 2));'), 'if (last.containsKey(x) && i - last.get(x) <= k)',
     [(r'^if\(last\.containskey\(x\)&&i-last\.get\(x\)<=k\)$', 'if (last.containsKey(x) && i - last.get(x) <= k)')], task='Write the if line: x was seen AND i - last.get(x) <= k (no braces).',
     why='last.get(x) is null for a new x, and unboxing null throws. containsKey must come first. Output: true false.', wrong=['if (i - last.get(x) <= k)'])
level('tr2', 7, 'sanctum', 'Inner Sanctum: Hash Flooding', 'An attacker sends a request whose 100,000 keys were chosen on purpose.',
      M('Java\'s Integer.hashCode() returns the number itself, and C++\'s std::hash<int> is usually the identity too. Why can that be dangerous?',
        ['An attacker can pick keys that all land in the same bucket, turning O(1) lookups into O(n): a denial-of-service attack called hash flooding', 'Identity hashes are slower to compute', 'Negative numbers cannot be hashed', 'It is never dangerous'], 0,
        'Defences: Python randomises string hashes on every run, and Java turns long bucket chains into trees (O(log n)). Competitive programmers add a custom random hash for unordered_map.'))
level('tr2', 8, 'interview', 'Interview Chamber', 'Interviewer: "Now there are 10⁹ IDs and they do not fit in memory."',
      M('What is a strong answer?', ['"Split the data: sort chunks that fit, write them to disk, and merge (external sort), then compare neighbours. Or hash-partition IDs into files so equal IDs land in the same file, and check each file in memory."', '"Buy more RAM."', '"Use the Fool, which needs no memory."', '"Use recursion."'], 0,
        'Big-data versions of classic problems are standard follow-ups. Hash partitioning is how MapReduce-style systems find duplicates.'))
level('tr2', 9, 'boss', 'FINAL BOSS: The Clone Army', 'There is not one impostor but a whole army: list EVERY ID that appears more than once.',
      C('Expose the army', 'count already holds how often each ID appears.',
        'def dups(nums):\n    count = {}\n    for x in nums:\n        count[x] = count.get(x, 0) + 1\n    @@\nprint(dups([4, 8, 15, 8, 4, 4]))',
        'Return a sorted list of the IDs whose count is more than 1 (one line).', 'return sorted(x for x, c in count.items() if c > 1)',
        [(r'^return sorted\(', 'return sorted(...)'), (r'for (\w+),(\w+) in count\.items\(\) ?if \2>1\)$', 'for x, c in count.items() if c > 1')],
        'One counting pass plus a filter: O(n), then sorting only the duplicates. Output: [4, 8].', alts=['return sorted([x for x, c in count.items() if c > 1])'.replace('sorted([', 'sorted(').replace('1])', '1)')], wrong=['return list(count)']),
      M('What is the time complexity of "count everything, then filter"?', ['O(n) on average, plus sorting the d duplicates (O(d log d))', 'O(n²)', 'O(log n)', 'O(n³)'], 0, 'Counting is one pass with O(1) average map updates.'))
code('tr2_l9_s1', 'cpp', cpp('''vector<int> dups(const vector<int>& nums) {
    map<int, int> count;
    for (int x : nums) count[x]++;
    vector<int> res;
    @@
    return res;
}''', cmain('''for (int x : dups({4, 8, 15, 8, 4, 4})) cout << x << " ";
cout << endl;''')), 'for (auto& [x, c] : count) if (c > 1) res.push_back(x);',
     [(r'^for\((const )?auto ?&? ?\[(\w+),(\w+)\]:count\)', 'for (auto& [x, c] : count)'), (r'if\((\w+)>1\)res\.(push_back|emplace_back)\(\w+\);$', 'if (c > 1) res.push_back(x);')],
     task='One line: loop over count with a structured binding [x, c] and push_back x when c > 1.', why='std::map iterates in key order, so res is already sorted. Output: 4 8.', wrong=['for (auto& [x, c] : count) res.push_back(x);'])
code('tr2_l9_s1', 'java', java('''static List<Integer> dups(int[] nums) {
    Map<Integer, Integer> count = new TreeMap<>();
    for (int x : nums) count.merge(x, 1, Integer::sum);
    List<Integer> res = new ArrayList<>();
    @@
    return res;
}''', 'System.out.println(dups(new int[]{4, 8, 15, 8, 4, 4}));'), 'for (var e : count.entrySet()) if (e.getValue() > 1) res.add(e.getKey());',
     [(r'^for\((var|map\.entry<integer,integer>) (\w+):count\.entryset\(\)\)', 'for (var e : count.entrySet())'), (r'if\((\w+)\.getvalue\(\)>1\)res\.add\(\1\.getkey\(\)\);$', 'if (e.getValue() > 1) res.add(e.getKey());')],
     task='One line: loop over count.entrySet() and add the key when its value is more than 1.', why='TreeMap iterates in key order. Output: [4, 8].', wrong=['for (var e : count.entrySet()) res.add(e.getKey());'])

# ======================================================================================================
# tr3 reverse
deep('tr3_emperor', M('🔬 Deep dive: Python\'s list, C++\'s std::stack (a deque by default) and Java\'s ArrayDeque all keep items in arrays or blocks. Why does that beat a stack made of linked nodes in practice?',
    ['Cache locality: neighbouring items sit next to each other in memory, so the CPU reads them in fast batches', 'Arrays have better Big-O', 'Linked nodes cannot be popped', 'There is no difference'], 0,
    'Both are O(1) per push and pop. The CPU cache makes the array version several times faster. That is why "O(1)" does not mean "equally fast".'))
deep('tr3_justice', MS('🔬 Deep dive: the built-in reverses. Which are true? (Select all that apply.)',
    ['Python\'s list.reverse(), C++\'s std::reverse and Java\'s Collections.reverse all reverse IN PLACE', 'Python\'s reversed(a) and a[::-1] give a new view or copy instead', 'std::reverse allocates a new vector', 'Collections.reverse returns a new list', 'In place, they all swap pairs from both ends inwards, like Justice'], [0, 1, 4],
    'Under the hood they are the same Justice card. Know which calls copy and which mutate: it changes the memory cost and who else sees the change.'))
deep('tr3_hanged', M('🔬 Deep dive: inserting into a linked list is O(1), yet arrays usually win real benchmarks. Why?',
    ['Nodes are scattered in memory, so walking them misses the CPU cache, and every node needs its own allocation', 'Linked lists have worse Big-O for everything', 'Arrays never shift elements', 'Compilers do not support pointers well'], 0,
    'Bjarne Stroustrup famously showed vectors beating lists even for many middle insertions, because finding the spot (a walk) dominates. Linked lists shine when you already hold the node.'))
deep('tr3_death', MS('🔬 Deep dive: tail recursion. Which are true? (Select all that apply.)',
    ['go(lo + 1, hi - 1) is the last thing the function does: a tail call', 'CPython never optimises tail calls', 'The JVM does not optimise tail calls either', 'C++ compilers often turn this into a loop at -O2, but the language does not promise it', 'Recursion is always faster than a loop'], [0, 1, 2, 3],
    'Some languages (Scheme, Scala with @tailrec) guarantee it. In Python, Java and C++, prefer the loop for big inputs.'))
level('tr3', 2, 'universe', 'The Streaming Realm', 'The scroll arrives word by word over a magic wire. You do not know its length until the end, and then you must output it reversed.',
      M('Which card rules this universe?', ['IV · The Emperor: push each word as it arrives, pop them all at the end', 'XI · Justice: swap the two ends', 'XIII · Death: recurse from both ends', 'Reverse it before it arrives'], 0,
        'Justice needs random access to both ends. A stream only gives you the next item, and the stack is built for exactly this.'))
level('tr3', 3, 'universe', 'The Shared Scroll Realm', 'Twenty disciples are reading the ORIGINAL scroll at the same time. You need to read it backwards without disturbing anyone.',
      M('Which card rules this universe?', ['A NEW card: just walk it backwards (reverse iterators, range(len - 1, -1, -1), a for loop from the end). No copy, no changes.', 'XI · Justice: swap in place', 'XII · The Hanged Man: relink the nodes', 'Sort it'], 0,
        'Justice and the Hanged Man MUTATE shared data, which is a classic bug when others are reading it. Often the best reverse is not reversing at all.'))
level('tr3', 4, 'universe', 'The Ten-Million-Link Realm', 'The scroll is a singly linked list of 10,000,000 nodes.',
      M('Which card rules this universe?', ['XII · The Hanged Man: iterative relinking, O(1) extra memory', 'XIII · Death: recursion, one call per node', 'IV · The Emperor: push 10M nodes on a stack', 'XI · Justice: index from both ends'], 0,
        'Death would overflow the call stack. Justice cannot index a linked list in O(1). The Emperor works but needs O(n) memory.'))
level('tr3', 5, 'edge', 'Edge-case Hell', 'Strange scrolls appear.',
      MS('Which inputs must your reverse handle correctly? (Select all that apply.)',
         ['An empty scroll', 'A one-word scroll', 'Odd length (the middle stays where it is) and even length', 'Skip the work if it is a palindrome, because reversing it is wrong', 'A linked list whose head is null / nullptr / None'], [0, 1, 2, 4],
         'A palindrome reversed is itself. The work is still correct, just unchanged. Null heads crash careless pointer code.'))
level('tr3', 6, 'variant', 'Variant: Reverse the Words', 'The scroll is one sentence. Reverse the ORDER of the words, not their letters.',
      C('Reverse the words', 's holds the sentence.', 's = "dao the is rizz"\n@@\nprint(out)',
        'Store in out the words of s in reverse order, joined by single spaces (one line).', 'out = " ".join(s.split()[::-1])',
        [(r'^out=" "\.join\((s\.split\(\)\[::-1\]|reversed\(s\.split\(\)\))\)$', 'out = " ".join(s.split()[::-1])')],
        'split → list of words, [::-1] reverses the list, join glues them back. Output: rizz is the dao.', alts=['out = " ".join(reversed(s.split()))'], wrong=['out = s[::-1]']))
code('tr3_l6_s1', 'cpp', cpp(cmain('''string s = "dao the is rizz";
istringstream in(s);
vector<string> words;
string w;
while (in >> w) words.push_back(w);
@@
for (size_t i = 0; i < words.size(); i++) cout << (i ? " " : "") << words[i];
cout << endl;''')), 'reverse(words.begin(), words.end());', [(r'^(std::)?reverse\(words\.begin\(\),words\.end\(\)\);$', 'reverse(words.begin(), words.end());')],
     task='Reverse the order of the words vector in place (one line).', why='istringstream >> splits on whitespace, and std::reverse flips the vector. Output: rizz is the dao.', wrong=['reverse(s.begin(), s.end());'])
code('tr3_l6_s1', 'java', java('', '''String s = "dao the is rizz";
List<String> words = new ArrayList<>(Arrays.asList(s.split(" ")));
@@
System.out.println(String.join(" ", words));'''), 'Collections.reverse(words);', [(r'^collections\.reverse\(words\);$', 'Collections.reverse(words);')],
     task='Reverse the order of the words list in place (one line).', why='Output: rizz is the dao. (Arrays.asList alone gives a fixed-size list, which is why it is wrapped in an ArrayList.)', wrong=['words.reverse();'])
level('tr3', 7, 'sanctum', 'Inner Sanctum: The Immortal String', 'Deep in the library you find a loop that builds the reversed scroll with result = result + ch.',
      M('Strings are immutable in Java and Python. What does building a 100,000-character string with result = result + ch in a loop cost?',
        ['Up to O(n²): every + copies the whole string so far. Use StringBuilder in Java, or "".join(...) in Python.', 'O(n), always', 'O(1)', 'It is a compile error'], 0,
        'CPython sometimes optimises += on strings in place, but do not rely on it. C++ std::string += is amortized O(1) because C++ strings are mutable.'))
level('tr3', 8, 'interview', 'Interview Chamber', 'Interviewer: "Reverse a linked list. Recursive or iterative?"',
      M('What do you say?', ['"Iterative uses O(1) extra space. Recursive is elegant but uses O(n) call stack and can overflow on long lists, so in production I would use iterative."', '"Recursive is always better."', '"It does not matter."', '"Copy it into an array first."'], 0, 'Name both, compare their space, and pick one with a reason.'))
level('tr3', 9, 'boss', 'FINAL BOSS: The Rotating Seal', 'Rotate an array right by k places using O(1) extra memory. The trick is to cast Justice three times.',
      C('Three reversals', 'rev(lo, hi) reverses a[lo..hi] in place. Reverse everything, then the first k, then the rest.',
        'def rotate(a, k):\n    k %= len(a)\n    def rev(lo, hi):\n        while lo < hi:\n            a[lo], a[hi] = a[hi], a[lo]\n            lo, hi = lo + 1, hi - 1\n    rev(0, len(a) - 1)\n    @@\n    rev(k, len(a) - 1)\n    return a\nprint(rotate([1, 2, 3, 4, 5, 6, 7], 3))',
        'Reverse the first k items (indexes 0 to k - 1).', 'rev(0, k - 1)', [(r'^rev\(0,k-1\)$', 'rev(0, k - 1)')],
        'Reverse all: 7 6 5 4 3 2 1 → first 3: 5 6 7 4 3 2 1 → rest: 5 6 7 1 2 3 4. Output: [5, 6, 7, 1, 2, 3, 4].', wrong=['rev(0, k)', 'rev(1, k)']),
      M('Why reduce k with k %= len(a) first?', ['Rotating by k = len(a) changes nothing, so a larger k is the same as k mod n, and it keeps the indexes valid', 'To make it faster', 'Python requires it', 'It does not matter'], 0, 'Without it, k = 10 on 7 items would index out of range.'))
code('tr3_l9_s1', 'cpp', cpp('''void rotate_right(vector<int>& a, int k) {
    k %= a.size();
    reverse(a.begin(), a.end());
    @@
    reverse(a.begin() + k, a.end());
}''', cmain('''vector<int> a = {1, 2, 3, 4, 5, 6, 7};
rotate_right(a, 3);
for (int x : a) cout << x << " ";
cout << endl;''')), 'reverse(a.begin(), a.begin() + k);', [(r'^(std::)?reverse\(a\.begin\(\),a\.begin\(\)\+k\);$', 'reverse(a.begin(), a.begin() + k);')],
     task='Reverse the first k elements (the range a.begin() to a.begin() + k).', why='Iterator ranges are half-open: [begin, begin + k). (std::rotate also exists!) Output: 5 6 7 1 2 3 4.', wrong=['reverse(a.begin(), a.begin() + k - 1);'])
code('tr3_l9_s1', 'java', java('''static void rev(int[] a, int lo, int hi) {
    for (; lo < hi; lo++, hi--) { int t = a[lo]; a[lo] = a[hi]; a[hi] = t; }
}

static void rotate(int[] a, int k) {
    k %= a.length;
    rev(a, 0, a.length - 1);
    @@
    rev(a, k, a.length - 1);
}''', '''int[] a = {1, 2, 3, 4, 5, 6, 7};
rotate(a, 3);
System.out.println(Arrays.toString(a));'''), 'rev(a, 0, k - 1);', [(r'^rev\(a,0,k-1\);$', 'rev(a, 0, k - 1);')], task='Reverse the first k elements (indexes 0 to k - 1).', why='Output: [5, 6, 7, 1, 2, 3, 4].', wrong=['rev(a, 0, k);'])

# ======================================================================================================
# tr4 k-th largest
deep('tr4_fool', M('🔬 Deep dive: when is the Fool (find the max k times) actually a fine choice?',
    ['When k is tiny, like 1 or 2: it is O(n·k), so just one or two scans', 'When k is n/2', 'Never', 'Only in C++'], 0, 'For k = 1 it is literally max(). For the median (k = n/2) it becomes O(n²).'))
deep('tr4_chariot', M('🔬 Deep dive: quickselect (C++\'s std::nth_element) finds the k-th largest in O(n) on average without sorting everything. How?',
    ['It partitions like quicksort, but then recurses into only the ONE side that contains position k', 'It sorts with a faster algorithm', 'It uses a heap of size k', 'It guesses'], 0,
    'Work is about n + n/2 + n/4 + … ≈ 2n. With a bad pivot the worst case is O(n²); median-of-medians makes it O(n) guaranteed, but it is slower in practice.'))
deep('tr4_priestess', MS('🔬 Deep dive: inside a binary heap. Which are true? (Select all that apply.)',
    ['It is stored in a plain array: the children of index i are at 2i + 1 and 2i + 2', 'In a min-heap the smallest item is at index 0', 'Building a heap from n items at once (heapify) is O(n), not O(n log n)', 'A heap is a binary search tree', 'Popping the top is O(1)'], [0, 1, 2],
    'No pointers needed, which is very cache-friendly. Popping is O(log n): the last item moves to the top and sinks down.'))
level('tr4', 2, 'universe', 'The Live Tournament Realm', 'Fighters keep arriving all day. After EACH arrival, the Elder wants the current 10th strongest.',
      M('Which card rules this universe?', ['II · The High Priestess: keep a min-heap of the 10 strongest; each arrival costs O(log 10)', 'VII · The Chariot: re-sort after every arrival', '0 · The Fool: rescan 10 times per arrival', 'Wait until the end of the day'], 0, 'This is LeetCode 703, Kth Largest Element in a Stream. The heap of size k is the textbook answer.'))
level('tr4', 3, 'universe', 'The Median Realm', 'One single question: the median fighter (k = n/2) among 10 million. Plenty of memory.',
      M('Which card rules this universe?', ['A NEW card: quickselect (std::nth_element), O(n) on average', 'II · The High Priestess: a heap of size n/2, O(n log n)', '0 · The Fool: O(n²)', 'VII · The Chariot: O(n log n)'], 0,
        'Quickselect beats both: it only partitions what it needs. In Python you would usually sort, or use statistics.median, which sorts.'))
level('tr4', 4, 'universe', 'The Thousand-Questions Realm', 'The same fighters, but the Elder asks for k = 1, 5, 17, 300… thousands of different times.',
      M('Which card rules this universe?', ['VII · The Chariot: sort once in O(n log n), then answer every question in O(1)', 'II · The High Priestess: rebuild a heap per question', '0 · The Fool', 'Quickselect per question'], 0, 'Amortise: pay the sort once, and each question becomes an index lookup.'))
level('tr4', 5, 'edge', 'Edge-case Hell', 'The tournament has cursed brackets.',
      MS('What must a k-th-largest function handle? (Select all that apply.)',
         ['k larger than the number of fighters', 'Ties: does a repeated power count as two places?', 'k = 1 and k = n', 'Negative powers', 'Sorted input is an error'], [0, 1, 2, 3],
         'Ask about duplicates up front: "3rd largest distinct value" and "3rd largest position" are different problems.'))
level('tr4', 6, 'variant', 'Variant: The k-th WEAKEST', 'Now find the k-th SMALLEST. You need a heap that throws out the strongest, but Python\'s heapq is only a min-heap.',
      C('Fake a max-heap', 'Store negated powers: the "smallest" negative is the strongest fighter.',
        'import heapq\ndef kth_smallest(nums, k):\n    heap = []\n    for x in nums:\n        @@\n        if len(heap) > k:\n            heapq.heappop(heap)\n    return -heap[0]\nprint(kth_smallest([50, 90, 20, 70, 99, 10], 2))',
        'Push -x onto heap.', 'heapq.heappush(heap, -x)', [(r'^heapq\.heappush\(heap,-x\)$', 'heapq.heappush(heap, -x)')],
        'Negating flips the order, so heap[0] is the most negative = the strongest of the k kept, and it gets popped first. Output: 20.', wrong=['heapq.heappush(heap, x)']))
code('tr4_l6_s1', 'cpp', cpp('''int kth_smallest(const vector<int>& nums, int k) {
    @@
    for (int x : nums) {
        heap.push(x);
        if ((int)heap.size() > k) heap.pop();
    }
    return heap.top();
}''', cmain('printf("%d\\n", kth_smallest({50, 90, 20, 70, 99, 10}, 2));')), 'priority_queue<int> heap;', [(r'^(std::)?priority_queue<int> ?heap;$', 'priority_queue<int> heap;')],
     task='Declare heap as a MAX-heap of ints (it must throw out the strongest).', why='In C++ the plain priority_queue<int> is already a max-heap, the opposite of Python. Output: 20.', wrong=['priority_queue<int, vector<int>, greater<int>> heap;'])
code('tr4_l6_s1', 'java', java('''static int kthSmallest(int[] nums, int k) {
    @@
    for (int x : nums) {
        heap.add(x);
        if (heap.size() > k) heap.poll();
    }
    return heap.peek();
}''', 'System.out.println(kthSmallest(new int[]{50, 90, 20, 70, 99, 10}, 2));'), 'PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());',
     [(r'^(priorityqueue<integer> ?|var )heap=new priorityqueue<(integer)?>\((collections\.reverseorder\(\)|comparator\.reverseorder\(\)|\(a,b\)->b-a|\(a,b\)->integer\.compare\(b,a\))\);$', 'PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());')],
     task='Declare heap as a MAX-heap of Integers (Java\'s default is a min-heap).', why='Collections.reverseOrder() flips the comparator. Output: 20.',
     alts=['PriorityQueue<Integer> heap = new PriorityQueue<>((a, b) -> b - a);'], wrong=['PriorityQueue<Integer> heap = new PriorityQueue<>();'])
level('tr4', 7, 'sanctum', 'Inner Sanctum: Three Heaps, Three Defaults', 'The High Priestess shows you the same heap in three languages.',
      MS('Which statements about heap defaults are true? (Select all that apply.)',
         ['Python\'s heapq is a min-heap; for a max-heap, push negated values', 'C++\'s priority_queue<int> is a MAX-heap by default', 'Java\'s PriorityQueue is a MIN-heap by default', 'All three default to a max-heap', 'heapq has a reverse=True option'], [0, 1, 2],
         'This difference causes many interview bugs. Say out loud which way your heap points.'))
level('tr4', 8, 'interview', 'Interview Chamber', 'Interviewer: "Your stream solution keeps a heap of size k. What does each new number cost?"',
      M('What do you answer?', ['O(log k) per number: one push and at most one pop on a heap of size k, with O(k) memory', 'O(n log n) per number', 'O(1) per number', 'O(k²) per number'], 0, 'Then add: "for n numbers in total that is O(n log k), better than sorting when k is much smaller than n."'))
level('tr4', 9, 'boss', 'FINAL BOSS: The Most-Feared Names', 'Return the k most frequent words. Count them, then rank them.',
      C('Top-k frequent', 'count is a collections.Counter of the words.',
        'from collections import Counter\ndef top_k(words, k):\n    count = Counter(words)\n    @@\nprint(top_k(["rizz", "aura", "rizz", "sigma", "aura", "rizz"], 2))',
        'Return a list of the k most common words, in order (use most_common).', 'return [w for w, c in count.most_common(k)]',
        [(r'^return ?\[(\w+) for \1,(\w+) in count\.most_common\(k\)\]$', 'return [w for w, c in count.most_common(k)]')],
        'most_common(k) uses a heap internally (heapq.nlargest) when k is given. Output: ["rizz", "aura"].', wrong=['return count.most_common(k)']),
      M('Counting n words and then picking the top k with a heap costs…', ['O(n + d log k), where d is the number of distinct words', 'O(n²)', 'O(k)', 'O(log n)'], 0, 'Counting is O(n). Then each of the d distinct words passes through a size-k heap.'))
code('tr4_l9_s1', 'cpp', cpp('''vector<string> top_k(const vector<string>& words, int k) {
    map<string, int> count;
    for (const string& w : words) count[w]++;
    vector<pair<int, string>> v;
    for (auto& [w, c] : count) v.push_back({c, w});
    @@
    vector<string> out;
    for (int i = 0; i < k; i++) out.push_back(v[i].second);
    return out;
}''', cmain('''for (auto& w : top_k({"rizz", "aura", "rizz", "sigma", "aura", "rizz"}, 2)) cout << w << " ";
cout << endl;''')), 'sort(v.begin(), v.end(), greater<>());',
     [(r'^(std::)?sort\(v\.(begin\(\),v\.end\(\),(std::)?greater<(pair<int,(std::)?string>)?>\(\)|rbegin\(\),v\.rend\(\))\);$', 'sort(v.begin(), v.end(), greater<>());')],
     task='Sort v so that the highest counts come first (one line).', why='pairs compare by .first (the count) first. Output: rizz aura.', alts=['sort(v.rbegin(), v.rend());'], wrong=['sort(v.begin(), v.end());'])
code('tr4_l9_s1', 'java', java('''static List<String> topK(List<String> words, int k) {
    Map<String, Integer> count = new HashMap<>();
    for (String w : words) count.merge(w, 1, Integer::sum);
    List<Map.Entry<String, Integer>> entries = new ArrayList<>(count.entrySet());
    @@
    List<String> out = new ArrayList<>();
    for (int i = 0; i < k; i++) out.add(entries.get(i).getKey());
    return out;
}''', 'System.out.println(topK(List.of("rizz", "aura", "rizz", "sigma", "aura", "rizz"), 2));'), 'entries.sort((a, b) -> b.getValue() - a.getValue());',
     [(r'^entries\.sort\((\(a,b\)->(b\.getvalue\(\)-a\.getvalue\(\)|integer\.compare\(b\.getvalue\(\),a\.getvalue\(\)\)|b\.getvalue\(\)\.compareto\(a\.getvalue\(\)\))|map\.entry\.<string,integer>comparingbyvalue\(\)\.reversed\(\)|collections\.reverseorder\(map\.entry\.comparingbyvalue\(\)\))\);$', 'entries.sort((a, b) -> b.getValue() - a.getValue());')],
     task='Sort entries so that the highest counts come first (one line, with a lambda comparator).', why='Output: [rizz, aura].', alts=['entries.sort((a, b) -> Integer.compare(b.getValue(), a.getValue()));'],
     wrong=['entries.sort((a, b) -> a.getValue() - b.getValue());'])

# ======================================================================================================
# tr5 palindrome
deep('tr5_sun', M('🔬 Deep dive: Python\'s s == s[::-1] makes a full copy, yet it is usually the FASTEST palindrome check in Python. Why?',
    ['The slice and the comparison run inside C (memcpy- and memcmp-like loops), while a Python-level two-pointer loop pays interpreter overhead per character', 'Slicing is O(1)', 'Python caches reversed strings', 'It isn\'t faster'], 0,
    'In C++ and Java, the two-pointer loop wins because there is no interpreter overhead. The best technique can depend on the language.'))
deep('tr5_temperance', M('🔬 Deep dive: comparing "characters" by index. What can go wrong with emoji and many non-English letters?',
    ['C++ std::string indexes BYTES (UTF-8) and a Java char is a UTF-16 unit, so one visible character can span several positions and get split', 'Nothing: every character is one position', 'Python cannot store emoji', 'Emoji are always palindromes'], 0,
    'Python 3 strings index by code point, which is safer, but combined characters (like flags) can still span several code points. Real text needs Unicode-aware handling.'))
deep('tr5_empress', M('🔬 Deep dive: how are deques stored?',
    ['C++\'s std::deque uses a map of fixed-size blocks; Java\'s ArrayDeque and Python\'s collections.deque use a circular array and linked blocks', 'All are linked lists of single items', 'All are plain arrays that shift', 'They are hash tables'], 0,
    'Both designs give O(1) at both ends without shifting. Only std::deque also offers O(1) indexing.'))
level('tr5', 2, 'universe', 'The Noisy Realm', '"A man, a plan, a canal: Panama" must count as a palindrome: ignore case and everything that is not a letter or digit.',
      M('Which card rules this universe?', ['XIV · Temperance, with skips: move a pointer past non-alphanumeric characters and compare in lowercase. O(1) extra space.', 'XIX · The Sun: copy and reverse the raw string', 'III · The Empress', 'Sort the letters'], 0,
        'Cleaning first (filter + lowercase + compare) is also fine but needs O(n) memory. This is LeetCode 125.'))
level('tr5', 3, 'universe', 'The Endless Stream Realm', 'Letters arrive one by one, too many to store. After each letter, say whether the text so far MIGHT be a palindrome.',
      M('Which card rules this universe?', ['A NEW card: rolling hashes. Keep a forward and a backward polynomial hash; if they match, it is (almost certainly) a palindrome.', 'XIX · The Sun', 'XIV · Temperance', 'III · The Empress'], 0,
        'Hashes compress the whole text into one number, with a tiny chance of collisions. This is the idea behind Rabin–Karp.'))
level('tr5', 4, 'universe', 'The Linked Realm', 'The letters are stored in a singly linked list, and you may use only O(1) extra memory.',
      M('Which card rules this universe?', ['Combine cards: slow and fast pointers find the middle, then the Hanged Man reverses the second half, then compare the halves', 'XIV · Temperance (needs indexing from the end)', 'XIX · The Sun (needs a copy)', 'III · The Empress (needs a deque copy)'], 0,
        'LeetCode 234. Restoring the list afterwards is a polite bonus in interviews.'))
level('tr5', 5, 'edge', 'Edge-case Hell', 'Mirror traps.',
      MS('Which inputs must a palindrome check handle? (Select all that apply.)', ['The empty string', 'A single character', 'Even length, like "abba"', 'Case differences, like "Aa" (decide the rule!)', 'A string of only spaces, which must be False'], [0, 1, 2, 3],
         'The empty string and a string of only spaces both read the same backwards, so they are palindromes.'))
level('tr5', 6, 'variant', 'Variant: The Noisy Mirror', 'Implement the Noisy Realm check.',
      C('Compare, ignoring case', 'Pointers already skip non-alphanumeric characters.',
        'def is_pal(s):\n    lo, hi = 0, len(s) - 1\n    while lo < hi:\n        if not s[lo].isalnum():\n            lo += 1\n        elif not s[hi].isalnum():\n            hi -= 1\n        else:\n            @@\n                return False\n            lo, hi = lo + 1, hi - 1\n    return True\nprint(is_pal("A man, a plan, a canal: Panama"), is_pal("race a car"))',
        'Write the if line: the two characters differ when lowercased.', 'if s[lo].lower() != s[hi].lower():',
        [(r'^if s\[lo\]\.lower\(\)!=s\[hi\]\.lower\(\):$', 'if s[lo].lower() != s[hi].lower():')], 'Output: True False.', wrong=['if s[lo] != s[hi]:']))
code('tr5_l6_s1', 'cpp', cpp('''bool is_pal(const string& s) {
    int lo = 0, hi = (int)s.size() - 1;
    while (lo < hi) {
        if (!isalnum((unsigned char)s[lo])) lo++;
        else if (!isalnum((unsigned char)s[hi])) hi--;
        else {
            @@
                return false;
            lo++;
            hi--;
        }
    }
    return true;
}''', cmain('cout << boolalpha << is_pal("A man, a plan, a canal: Panama") << " " << is_pal("race a car") << endl;')), 'if (tolower(s[lo]) != tolower(s[hi]))',
     [(r'^if\((std::)?tolower\((\(unsigned char\))?s\[lo\]\)!=(std::)?tolower\((\(unsigned char\))?s\[hi\]\)\)$', 'if (tolower(s[lo]) != tolower(s[hi]))')],
     task='Write the if line: the two characters differ after tolower (no braces).', why='Strictly, cast to unsigned char before tolower or isalnum: negative chars are undefined behaviour. Output: true false.', wrong=['if (s[lo] != s[hi])'])
code('tr5_l6_s1', 'java', java('''static boolean isPal(String s) {
    int lo = 0, hi = s.length() - 1;
    while (lo < hi) {
        if (!Character.isLetterOrDigit(s.charAt(lo))) lo++;
        else if (!Character.isLetterOrDigit(s.charAt(hi))) hi--;
        else {
            @@
                return false;
            lo++;
            hi--;
        }
    }
    return true;
}''', 'System.out.println(isPal("A man, a plan, a canal: Panama") + " " + isPal("race a car"));'), 'if (Character.toLowerCase(s.charAt(lo)) != Character.toLowerCase(s.charAt(hi)))',
     [(r'^if\(character\.tolowercase\(s\.charat\(lo\)\)!=character\.tolowercase\(s\.charat\(hi\)\)\)$', 'if (Character.toLowerCase(s.charAt(lo)) != Character.toLowerCase(s.charAt(hi)))')],
     task='Write the if line: the two characters differ after Character.toLowerCase (no braces).', why='Output: true false.', wrong=['if (s.charAt(lo) != s.charAt(hi))'])
level('tr5', 7, 'sanctum', 'Inner Sanctum: Hashing Substrings', 'The Sun whispers: comparing two strings costs O(n)… unless you hash them.',
      M('How can you compare ANY two substrings in O(1), after O(n) preparation?', ['Prefix polynomial hashes: hash(s[l..r]) comes from two prefix values, like prefix sums. Equal hashes mean almost certainly equal, so verify if you must be sure.', 'Sort the substrings', 'Use a stack', 'It is impossible'], 0,
        'Rabin–Karp string search, duplicate-substring detection and fast palindrome queries are built on this. Collisions are rare with a large prime modulus.'))
level('tr5', 8, 'interview', 'Interview Chamber', 'Interviewer: "Find the LONGEST palindromic substring. Brute force checks every substring, which is O(n³)."',
      M('What is the classic improvement?', ['Expand around each of the 2n − 1 centres (every letter and every gap) while the ends match: O(n²) time, O(1) space', 'Sort the string', 'Use a hashmap of letters', 'Binary search the answer'], 0,
        'Manacher\'s algorithm does it in O(n), but expand-around-centre is what interviewers expect you to write.'))
level('tr5', 9, 'boss', 'FINAL BOSS: The Longest Mirror', 'Implement expand-around-centre.',
      C('Expand the mirror', 'From each centre, grow while both ends match.',
        'def longest_pal(s):\n    best = ""\n    for c in range(len(s)):\n        for lo, hi in ((c, c), (c, c + 1)):\n            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:\n                @@\n            if hi - lo - 1 > len(best):\n                best = s[lo + 1:hi]\n    return best\nprint(longest_pal("rizzaracecarnpc"))',
        'Move lo one step left and hi one step right (one line).', 'lo, hi = lo - 1, hi + 1', [(r'^lo,hi=lo-1,hi\+1$', 'lo, hi = lo - 1, hi + 1')],
        'When the loop stops, the palindrome is s[lo + 1 : hi]. The (c, c + 1) centres handle even lengths. Output: racecar.', wrong=['lo, hi = lo + 1, hi - 1']),
      M('Why try both (c, c) and (c, c + 1) as centres?', ['Odd-length palindromes centre on a letter, even-length ones on the gap between two letters', 'To double-check', 'Python needs pairs', 'It is unnecessary'], 0, '"racecar" centres on "e"; "abba" centres between the two b\'s.'))
code('tr5_l9_s1', 'cpp', cpp('''string longest_pal(const string& s) {
    string best;
    for (int c = 0; c < (int)s.size(); c++)
        for (int w = 0; w < 2; w++) {
            int lo = c, hi = c + w;
            while (lo >= 0 && hi < (int)s.size() && s[lo] == s[hi]) {
                @@
            }
            if (hi - lo - 1 > (int)best.size()) best = s.substr(lo + 1, hi - lo - 1);
        }
    return best;
}''', cmain('cout << longest_pal("rizzaracecarnpc") << endl;')), 'lo--;\nhi++;',
     [(r'^(lo--|--lo|lo-=1)[;,] ?(hi\+\+|\+\+hi|hi\+=1);$', 'lo--; hi++;')], task='Move lo one step left and hi one step right.',
     why='substr takes (start, LENGTH), not an end index, which is a classic C++/Python mix-up. Output: racecar.', alts=['lo--, hi++;'], wrong=['lo++;\nhi--;'])
code('tr5_l9_s1', 'java', java('''static String longestPal(String s) {
    String best = "";
    for (int c = 0; c < s.length(); c++)
        for (int w = 0; w < 2; w++) {
            int lo = c, hi = c + w;
            while (lo >= 0 && hi < s.length() && s.charAt(lo) == s.charAt(hi)) {
                @@
            }
            if (hi - lo - 1 > best.length()) best = s.substring(lo + 1, hi);
        }
    return best;
}''', 'System.out.println(longestPal("rizzaracecarnpc"));'), 'lo--;\nhi++;',
     [(r'^(lo--|--lo|lo-=1);(hi\+\+|\+\+hi|hi\+=1);$', 'lo--; hi++;')], task='Move lo one step left and hi one step right.',
     why='Java\'s substring takes (start, END), like Python slices. Output: racecar.', wrong=['lo++;\nhi--;'])

# ======================================================================================================
# tr6 search
deep('tr6_fool', M('🔬 Deep dive: for an array of about 64 sorted ints, a simple linear scan often beats binary search in C++ or Java. Why?',
    ['Scanning is branch-predictable and cache-friendly (often vectorised), while binary search jumps around and mispredicts branches; at tiny n, constant factors win', 'Linear search is O(log n)', 'Binary search does not work on small arrays', 'It never does'], 0,
    'Real libraries switch strategies by size. For example, sorting algorithms use insertion sort for small chunks for the same reason.'))
deep('tr6_world', M('🔬 Deep dive: Python\'s bisect_left, C++\'s lower_bound and Java\'s Arrays.binarySearch. What does lower_bound return when the value is NOT present?',
    ['The first position where it could be inserted while keeping the order', '-1', 'The last element', 'It throws'], 0,
    'Java\'s Arrays.binarySearch returns -(insertionPoint) - 1 when missing. Same idea, different encoding.'))
deep('tr6_judgement', MS('🔬 Deep dive: memory. Which are true? (Select all that apply.)',
    ['A hashmap entry stores the key, the value and some overhead; Java also boxes each int into an Integer object', 'A sorted int array plus binary search uses far less memory than a hashmap of the same values', 'A hashmap gives O(1) average lookups', 'Hashmaps keep keys sorted', 'Building the map costs O(n)'], [0, 1, 2, 4],
    'A Java HashMap<Integer, Integer> uses roughly 40–60 bytes per entry, versus 4 bytes per int in an int[]. Memory is a cost too.'))
level('tr6', 2, 'universe', 'The Chaos Library', 'The scrolls are NOT sorted, and the Elder asks for exactly ONE scroll, once.',
      M('Which card rules this universe?', ['0 · The Fool: one O(n) scan. Sorting (O(n log n)) or building a map (O(n) plus memory) costs more than it saves.', 'XXI · The World', 'XX · Judgement', 'Sort first, then binary search'], 0, 'Match the tool to the number of questions.'))
level('tr6', 3, 'universe', 'The Million Questions Realm', 'The library is sorted, there are a million questions, and memory is cursed (no extra structures).',
      M('Which card rules this universe?', ['XXI · The World: O(log n) per question and zero extra memory', 'XX · Judgement: an O(n) memory map', '0 · The Fool: O(n) per question', 'Re-sort per question'], 0, 'Sorted data + many questions + tight memory = binary search.'))
level('tr6', 4, 'universe', 'The Endless Library', 'The library is sorted but has NO known end: you can only ask "what is on shelf i?", and past the end it says "nothing".',
      M('Which card rules this universe?', ['A NEW card: exponential (galloping) search. Check shelves 1, 2, 4, 8… until you pass the target, then binary search inside that range: O(log i).', 'XXI · The World (it needs hi)', '0 · The Fool', 'XX · Judgement'], 0,
        'Galloping is also used inside TimSort when merging runs.'))
level('tr6', 5, 'edge', 'Edge-case Hell', 'Off-by-one demons appear.',
      MS('Which cases must a binary search handle? (Select all that apply.)', ['The target is smaller than everything', 'The target is bigger than everything', 'An empty shelf', 'Duplicate values: which index do you return?', 'Binary search works on unsorted data if you are lucky'], [0, 1, 2, 3],
         'Most binary-search bugs come from lo <= hi vs lo < hi, and hi = mid vs mid - 1. Pick one convention and test the edges.'))
level('tr6', 6, 'variant', 'Variant: The First Position', 'Return the FIRST index whose value is ≥ target (lower_bound), even when the value repeats or is missing.',
      C('Lower bound', 'The search range is [lo, hi), with hi exclusive.',
        'def lower_bound(arr, target):\n    lo, hi = 0, len(arr)\n    while lo < hi:\n        mid = (lo + hi) // 2\n        @@\n            lo = mid + 1\n        else:\n            hi = mid\n    return lo\nprint(lower_bound([3, 8, 8, 8, 15], 8), lower_bound([3, 8], 100))',
        'Write the if line: arr[mid] is strictly less than target.', 'if arr[mid] < target:', [(r'^if arr\[mid\]<target:$', 'if arr[mid] < target:')],
        'If mid is too small, the answer is to the right; otherwise mid itself might be it (hi = mid). Output: 1 2.', wrong=['if arr[mid] <= target:']))
for lg in ('cpp', 'java'):
    sig = 'int lower_bound_(const vector<int>& arr, int target) {\n    int lo = 0, hi = arr.size();' if lg == 'cpp' else 'static int lowerBound(int[] arr, int target) {\n    int lo = 0, hi = arr.length;'
    body = sig + '''
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        @@
            lo = mid + 1;
        else
            hi = mid;
    }
    return lo;
}'''
    src = cpp(body, cmain('printf("%d %d\\n", lower_bound_({3, 8, 8, 8, 15}, 8), lower_bound_({3, 8}, 100));')) if lg == 'cpp' else java(body, 'System.out.println(lowerBound(new int[]{3, 8, 8, 8, 15}, 8) + " " + lowerBound(new int[]{3, 8}, 100));')
    code('tr6_l6_s1', lg, src, 'if (arr[mid] < target)', [(r'^if\(arr\[mid\]<target\)$', 'if (arr[mid] < target)')], task='Write the if line: arr[mid] is strictly less than target (no braces).',
         why=('This is exactly std::lower_bound. Output: 1 2.' if lg == 'cpp' else 'Output: 1 2.'), wrong=['if (arr[mid] <= target)'])
level('tr6', 7, 'sanctum', 'Inner Sanctum: Searching the Answer', 'The World reveals a secret: binary search is not only for arrays.',
      M('"Binary search on the answer" means…', ['Searching a RANGE of possible answers (a speed, a capacity, a time) with a yes/no test that flips only once, like "can we finish by day d?"', 'Searching an array of answers', 'Guessing randomly', 'Sorting the answers'], 0,
        'Koko eating bananas, shipping capacity and square roots are all solved this way in O(log range × test cost).'))
level('tr6', 8, 'interview', 'Interview Chamber', 'Interviewer: "The sorted array was rotated: [15, 23, 42, 3, 8]. Find 8 in O(log n)."',
      M('What is the key insight?', ['At every mid, at least one half is still sorted; check whether the target lies in that sorted half, then discard the other half', 'Sort it again first', 'Use linear search', 'It cannot be done'], 0, 'LeetCode 33. Draw the two halves on the whiteboard.'))
level('tr6', 9, 'boss', 'FINAL BOSS: The Root Oracle', 'Find the integer square root of n (the largest r with r² ≤ n) without any sqrt function, by binary searching the answer.',
      C('Is mid small enough?', 'The search range of possible answers is [0, n].',
        'def isqrt(n):\n    lo, hi = 0, n\n    while lo < hi:\n        mid = (lo + hi + 1) // 2\n        @@\n            lo = mid\n        else:\n            hi = mid - 1\n    return lo\nprint(isqrt(50), isqrt(81))',
        'Write the if line: mid squared is at most n.', 'if mid * mid <= n:', [(r'^if (mid\*mid|mid\*\*2)<=n:$', 'if mid * mid <= n:')],
        'The +1 in mid stops an infinite loop when lo = mid. Output: 7 9.', alts=['if mid ** 2 <= n:'], wrong=['if mid * mid < n:']),
      M('Why does the C++/Java version cast mid to a 64-bit type before squaring?', ['mid × mid overflows a 32-bit int when mid is above 46,340', 'Casting makes it faster', 'Squares must be long', 'It does not need to'], 0, 'Python ints never overflow; C++ and Java ints wrap silently (and in C++ signed overflow is undefined behaviour).'))
code('tr6_l9_s1', 'cpp', cpp('''int isqrt(int n) {
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = lo + (hi - lo + 1) / 2;
        @@
            lo = mid;
        else
            hi = mid - 1;
    }
    return lo;
}''', cmain('printf("%d %d %d\\n", isqrt(50), isqrt(81), isqrt(2147395600));')), 'if ((long long)mid * mid <= n)',
     [(r'^if\((\(long long\)mid\*mid|1ll\*mid\*mid|\(long long\)mid\*\(long long\)mid|static_cast<long long>\(mid\)\*mid)<=n\)$', 'if ((long long)mid * mid <= n)')],
     task='Write the if line: mid squared is at most n, computed in 64 bits (no braces).', why='Output: 7 9 46340. Without the cast, the last case overflows.', alts=['if (1LL * mid * mid <= n)'], wrong=['if (mid * mid <= n)'])
code('tr6_l9_s1', 'java', java('''static int isqrt(int n) {
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = lo + (hi - lo + 1) / 2;
        @@
            lo = mid;
        else
            hi = mid - 1;
    }
    return lo;
}''', 'System.out.println(isqrt(50) + " " + isqrt(81) + " " + isqrt(2147395600));'), 'if ((long) mid * mid <= n)',
     [(r'^if\((\(long\) ?mid\*mid|1l\*mid\*mid|\(long\) ?mid\*\(long\) ?mid)<=n\)$', 'if ((long) mid * mid <= n)')],
     task='Write the if line: mid squared is at most n, computed as a long (no braces).', why='Output: 7 9 46340. Without the cast, the last case overflows.', alts=['if (1L * mid * mid <= n)'], wrong=['if (mid * mid <= n)'])
