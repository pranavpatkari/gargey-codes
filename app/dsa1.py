"""DSA patterns 1-10: arrays and strings."""
from dsa_kit import PAT, Q

PATTERNS = [
# ------------------------------------------------------------------ 1
PAT('hash', 'Hashing & counting', '#️⃣', 'Arrays & strings',
 'Store what you have already seen in a hash map or set, so "have I seen this before?" takes O(1) instead of another loop. Counting how often each thing appears is the same idea with a number stored next to each key.',
 'A security guard with a guest register: instead of walking the whole hall to check if someone already came in, he looks the name up in the register.',
 ['"find duplicates", "first repeated", "already seen"', '"pair that adds up to"', '"group by", "anagram", "frequency", "most common"', 'You wrote two nested loops and need O(n)'],
 [('Hash map', 'Key → value store with O(1) average lookup. dict in Python, Map in JS, HashMap in Java.'),
  ('Hash set', 'Only keys, no values: answers "is it there?" fast. set / Set / HashSet.'),
  ('Frequency map', 'A map from item to how many times it appeared.'),
  ('Complement', 'The other number you still need: target − current.'),
  ('Canonical key', 'A normalised form so equal things get the same key, e.g. sorted letters for anagrams.')],
 ['Make an empty map or set before the loop.', 'For each item, first ASK the map (seen? count? complement?).', 'Then UPDATE the map with the current item.', 'Return as soon as the answer is known.'],
 'O(n) time, O(n) extra space.',
 [('Empty map / set', 'seen = {}  /  s = set()', 'const m = new Map(); const s = new Set();', 'Map<Integer,Integer> m = new HashMap<>(); Set<Integer> s = new HashSet<>();'),
  ('Is key there?', 'if x in seen:', 'if (m.has(x))', 'if (m.containsKey(x))'),
  ('Count up', 'cnt[x] = cnt.get(x, 0) + 1', 'm.set(x, (m.get(x) || 0) + 1);', 'm.merge(x, 1, Integer::sum);'),
  ('Counter in one line', 'from collections import Counter; c = Counter(arr)', 'arr.forEach(x => m.set(x, (m.get(x) || 0) + 1));', 'for (int x : arr) m.merge(x, 1, Integer::sum);'),
  ('Loop over pairs', 'for k, v in m.items():', 'for (const [k, v] of m)', 'for (var e : m.entrySet()) { e.getKey(); e.getValue(); }')],
 ('''def solve(items):
    seen = {}                      # item -> what we remember (index / count)
    for i, x in enumerate(items):
        if x in seen:              # 1. ask first
            return seen[x], i
        seen[x] = i                # 2. then remember
    return None''',
  '''function solve(items) {
  const seen = new Map();          // item -> what we remember
  for (let i = 0; i < items.length; i++) {
    const x = items[i];
    if (seen.has(x)) return [seen.get(x), i];   // 1. ask first
    seen.set(x, i);                              // 2. then remember
  }
  return null;
}''',
  '''static int[] solve(int[] items) {
    Map<Integer, Integer> seen = new HashMap<>();   // item -> index
    for (int i = 0; i < items.length; i++) {
        if (seen.containsKey(items[i]))              // 1. ask first
            return new int[]{seen.get(items[i]), i};
        seen.put(items[i], i);                       // 2. then remember
    }
    return null;
}'''),
 ['Updating the map BEFORE checking it, so an item matches itself.', 'Using a list instead of a set for lookups: "x in list" is O(n).'],
 [
 Q('h1', 'Double registration at the fest', 'Easy',
   'Your college fest form saves roll numbers in the order people submit. Some students submitted twice and the organisers want to call the first such person.',
   'Return the first roll number that appears a second time (the one whose repeat comes earliest). Return -1 if nobody registered twice.',
   ['int[]'], 'int',
   [[[[3, 1, 4, 1, 3]], 1], [[[1, 2, 3]], -1], [[[7, 7]], 7], [[[5, 2, 2, 5]], 2], [[[]], -1]],
   ['"Seen before?" is the whole question, so a set is the tool.', 'Walk left to right. The first number you meet that is already in the set is the answer.', 'for x in rolls: if x in seen → return x; else add x. After the loop return -1.'],
   'We read the list once. A set remembers every roll number so far. The moment we read a number that is already in the set, that is the earliest repeat, because no earlier position had a repeat.',
   'O(n) time, O(n) space.',
   'def first_repeat(rolls):\n    seen = set()\n    for x in rolls:\n        if x in seen:\n            return x\n        seen.add(x)\n    return -1',
   'function firstRepeat(rolls) {\n  const seen = new Set();\n  for (const x of rolls) {\n    if (seen.has(x)) return x;\n    seen.add(x);\n  }\n  return -1;\n}',
   'static int firstRepeat(int[] rolls) {\n    Set<Integer> seen = new HashSet<>();\n    for (int x : rolls) {\n        if (!seen.add(x)) return x;   // add returns false if already there\n    }\n    return -1;\n}'),
 Q('h2', 'Two orders for one voucher', 'Easy',
   'A food app gives a ₹500 voucher that only works if two orders in the cart add up to exactly its value. The cart is a list of order amounts.',
   'Return the indices [i, j] (i < j) of the two orders whose amounts add up to the voucher value. Exactly one answer exists.',
   ['int[]', 'int'], 'int[]',
   [[[[200, 150, 300, 350], 500], [0, 2]], [[[120, 380, 90], 500], [0, 1]], [[[250, 250], 500], [0, 1]], [[[10, 490, 5, 495], 500], [0, 1]]],
   ['For each amount you NEED one specific other amount: voucher − amount.', 'Store amount → index in a map as you go and check whether the needed amount is already stored.', 'need = v − x; if need in map → [map[need], i]; then map[x] = i.'],
   'Two nested loops check every pair (O(n²)). Instead, for each order we know exactly which amount would complete it. A map from amount to index tells us in O(1) whether we have already seen that amount, so one pass is enough.',
   'O(n) time, O(n) space.',
   'def voucher_pair(amounts, v):\n    where = {}\n    for i, x in enumerate(amounts):\n        if v - x in where:\n            return [where[v - x], i]\n        where[x] = i\n    return []',
   'function voucherPair(amounts, v) {\n  const where = new Map();\n  for (let i = 0; i < amounts.length; i++) {\n    const need = v - amounts[i];\n    if (where.has(need)) return [where.get(need), i];\n    where.set(amounts[i], i);\n  }\n  return [];\n}',
   'static int[] voucherPair(int[] amounts, int v) {\n    Map<Integer, Integer> where = new HashMap<>();\n    for (int i = 0; i < amounts.length; i++) {\n        Integer j = where.get(v - amounts[i]);\n        if (j != null) return new int[]{j, i};\n        where.put(amounts[i], i);\n    }\n    return new int[0];\n}'),
 Q('h3', 'Group the anagram hashtags', 'Medium',
   'A social media intern found that people post the same hashtag with letters jumbled ("listen", "silent", "enlist"). The team wants them grouped.',
   'Group the words that are anagrams of each other. Return the groups in any order; words inside a group in any order.',
   ['String[]'], 'List<List<String>>',
   [[[['eat', 'tea', 'tan', 'ate', 'nat', 'bat']], [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']]], [[['listen', 'silent', 'enlist', 'google']], [['enlist', 'listen', 'silent'], ['google']]], [[['a']], [['a']]]],
   ['Anagrams have the same letters, so they need the same "key".', 'Sort the letters of each word: "tea" → "aet". Use that as the map key.', 'map: key → list of words; append each word to map[sorted(word)]; return the map values.'],
   'Two words are anagrams exactly when their sorted letters are equal. So the sorted word is a canonical key. A map from key to a list collects each group in one pass.',
   'O(n · k log k) for n words of length k.',
   'def group_anagrams(words):\n    groups = {}\n    for w in words:\n        key = "".join(sorted(w))\n        groups.setdefault(key, []).append(w)\n    return list(groups.values())',
   'function groupAnagrams(words) {\n  const groups = new Map();\n  for (const w of words) {\n    const key = [...w].sort().join("");\n    if (!groups.has(key)) groups.set(key, []);\n    groups.get(key).push(w);\n  }\n  return [...groups.values()];\n}',
   'static List<List<String>> groupAnagrams(String[] words) {\n    Map<String, List<String>> groups = new HashMap<>();\n    for (String w : words) {\n        char[] c = w.toCharArray();\n        Arrays.sort(c);\n        groups.computeIfAbsent(new String(c), k -> new ArrayList<>()).add(w);\n    }\n    return new ArrayList<>(groups.values());\n}', uo=2),
 Q('h4', 'Longest run of seats sold', 'Medium',
   'A cinema exports the seat numbers sold for a show, in random order. The manager wants the longest block of consecutive seat numbers sold, to offer it to a group.',
   'Return the length of the longest sequence of consecutive numbers in the list (order in the list does not matter). Must be O(n), so no sorting.',
   ['int[]'], 'int',
   [[[[100, 4, 200, 1, 3, 2]], 4], [[[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]], 9], [[[]], 0], [[[5]], 1], [[[10, 12, 11, 11]], 3]],
   ['Put everything in a set so "is seat x+1 sold?" is O(1).', 'Only START counting from a seat whose left neighbour (x−1) is NOT sold: that is the start of a block.', 'for x in set: if x−1 not in set: walk y = x while y in set, count; keep the best.'],
   'A set gives constant-time membership checks. If we started counting from every seat we would recount the same block many times. Starting only at block beginnings (x−1 missing) means each seat is visited at most twice, so the whole thing is O(n).',
   'O(n) time, O(n) space.',
   'def longest_block(seats):\n    s = set(seats)\n    best = 0\n    for x in s:\n        if x - 1 not in s:          # x starts a block\n            y = x\n            while y + 1 in s:\n                y += 1\n            best = max(best, y - x + 1)\n    return best',
   'function longestBlock(seats) {\n  const s = new Set(seats);\n  let best = 0;\n  for (const x of s) {\n    if (!s.has(x - 1)) {\n      let y = x;\n      while (s.has(y + 1)) y++;\n      best = Math.max(best, y - x + 1);\n    }\n  }\n  return best;\n}',
   'static int longestBlock(int[] seats) {\n    Set<Integer> s = new HashSet<>();\n    for (int x : seats) s.add(x);\n    int best = 0;\n    for (int x : s) {\n        if (!s.contains(x - 1)) {\n            int y = x;\n            while (s.contains(y + 1)) y++;\n            best = Math.max(best, y - x + 1);\n        }\n    }\n    return best;\n}'),
 ]),
# ------------------------------------------------------------------ 2
PAT('tp', 'Two pointers: from both ends', '👉👈', 'Arrays & strings',
 'Put one pointer at the start and one at the end, look at the pair, then move ONE of them inward based on a rule. Each step throws away options that can never be the answer, so one pass is enough.',
 'Two people reading a word from both ends towards the middle to check if it is a palindrome.',
 ['Array is SORTED (or you can sort it)', '"pair", "triplet" with a target sum', '"palindrome", "reverse"', '"container", "most water", "maximise area between two"'],
 [('Pointer', 'Just an index variable (left, right) into the array.'),
  ('Converge', 'Pointers move towards each other until they meet.'),
  ('Invariant', 'A fact that stays true every step, e.g. "the answer is never outside left..right".'),
  ('Skip duplicates', 'After using a value, move past equal values so you do not output the same triplet twice.')],
 ['left = 0, right = n − 1.', 'While left < right: look at a[left] and a[right].', 'Decide which side cannot be part of a better answer and move that pointer.', 'Stop when they meet.'],
 'O(n) after sorting (O(n log n) if you need to sort), O(1) extra space.',
 [('Two indexes', 'l, r = 0, len(a) - 1', 'let l = 0, r = a.length - 1;', 'int l = 0, r = a.length - 1;'),
  ('Loop until they meet', 'while l < r:', 'while (l < r) {', 'while (l < r) {'),
  ('Sort first', 'a.sort()', 'a.sort((x, y) => x - y);   // numbers need the compare!', 'Arrays.sort(a);'),
  ('Letter or digit?', 'c.isalnum()', '/[a-z0-9]/i.test(c)', 'Character.isLetterOrDigit(c)'),
  ('Lower-case a char', 'c.lower()', 'c.toLowerCase()', 'Character.toLowerCase(c)')],
 ('''def solve(a, target):
    l, r = 0, len(a) - 1
    while l < r:
        s = a[l] + a[r]
        if s == target:
            return [l, r]
        if s < target:
            l += 1        # need bigger -> move left up
        else:
            r -= 1        # need smaller -> move right down
    return []''',
  '''function solve(a, target) {
  let l = 0, r = a.length - 1;
  while (l < r) {
    const s = a[l] + a[r];
    if (s === target) return [l, r];
    if (s < target) l++;    // need bigger
    else r--;               // need smaller
  }
  return [];
}''',
  '''static int[] solve(int[] a, int target) {
    int l = 0, r = a.length - 1;
    while (l < r) {
        int s = a[l] + a[r];
        if (s == target) return new int[]{l, r};
        if (s < target) l++;   // need bigger
        else r--;              // need smaller
    }
    return new int[0];
}'''),
 ['Using it on an UNSORTED array when the move rule depends on order.', 'In JS, a.sort() sorts numbers as strings: [10, 9].sort() gives [10, 9]. Always pass (x, y) => x - y.'],
 [
 Q('tp1', 'Palindrome coupon code', 'Easy',
   'A brand runs a contest: a coupon code wins if it reads the same forwards and backwards, ignoring spaces, punctuation and capital letters.',
   'Return true if the code is a palindrome after keeping only letters and digits and ignoring case.',
   ['String'], 'boolean',
   [[['A man, a plan, a canal: Panama'], True], [['race a car'], False], [[' '], True], [['No 1on'], True], [['ab'], False]],
   ['Compare from both ends moving inward.', 'Skip characters that are not letters or digits on either side before comparing.', 'while l < r: move l right past junk, move r left past junk, compare lower-case, then l += 1, r -= 1.'],
   'Two pointers start at both ends. Each pointer jumps over characters we must ignore. If the two letters (lower-cased) ever differ, it is not a palindrome. If the pointers meet, it is.',
   'O(n) time, O(1) space.',
   'def is_lucky(code):\n    l, r = 0, len(code) - 1\n    while l < r:\n        if not code[l].isalnum():\n            l += 1\n        elif not code[r].isalnum():\n            r -= 1\n        elif code[l].lower() != code[r].lower():\n            return False\n        else:\n            l += 1\n            r -= 1\n    return True',
   'function isLucky(code) {\n  const ok = c => /[a-z0-9]/i.test(c);\n  let l = 0, r = code.length - 1;\n  while (l < r) {\n    if (!ok(code[l])) l++;\n    else if (!ok(code[r])) r--;\n    else if (code[l].toLowerCase() !== code[r].toLowerCase()) return false;\n    else { l++; r--; }\n  }\n  return true;\n}',
   'static boolean isLucky(String code) {\n    int l = 0, r = code.length() - 1;\n    while (l < r) {\n        char a = code.charAt(l), b = code.charAt(r);\n        if (!Character.isLetterOrDigit(a)) l++;\n        else if (!Character.isLetterOrDigit(b)) r--;\n        else if (Character.toLowerCase(a) != Character.toLowerCase(b)) return false;\n        else { l++; r--; }\n    }\n    return true;\n}'),
 Q('tp2', 'Two gifts that use the whole budget', 'Easy',
   'A gift site lists prices sorted from cheapest to costliest. You have a gift card and want two different gifts whose prices use it up exactly.',
   'The prices are sorted ascending. Return [i, j] (i < j) of two prices that add up to the card value, or [] if none. Use O(1) extra space.',
   ['int[]', 'int'], 'int[]',
   [[[[100, 250, 400, 600, 900], 850], [1, 3]], [[[50, 60, 70], 200], []], [[[1, 2, 3, 4, 6], 6], [1, 3]], [[[300, 300], 600], [0, 1]]],
   ['Sorted + pair + target = two pointers from both ends.', 'If the sum is too small, only moving left up can make it bigger. If too big, move right down.', 'l = 0, r = n−1; while l < r: s = p[l] + p[r]; equal → return; s < card → l++; else r−−.'],
   'Because the list is sorted, the sum a[l] + a[r] tells us which pointer is useless. When the sum is too small, a[l] can not pair with anything (a[r] is already the biggest left), so we drop it. Same logic on the right when the sum is too big.',
   'O(n) time, O(1) space.',
   'def gift_pair(prices, card):\n    l, r = 0, len(prices) - 1\n    while l < r:\n        s = prices[l] + prices[r]\n        if s == card:\n            return [l, r]\n        if s < card:\n            l += 1\n        else:\n            r -= 1\n    return []',
   'function giftPair(prices, card) {\n  let l = 0, r = prices.length - 1;\n  while (l < r) {\n    const s = prices[l] + prices[r];\n    if (s === card) return [l, r];\n    if (s < card) l++;\n    else r--;\n  }\n  return [];\n}',
   'static int[] giftPair(int[] prices, int card) {\n    int l = 0, r = prices.length - 1;\n    while (l < r) {\n        int s = prices[l] + prices[r];\n        if (s == card) return new int[]{l, r};\n        if (s < card) l++;\n        else r--;\n    }\n    return new int[0];\n}'),
 Q('tp3', 'Two poles for the biggest banner', 'Medium',
   'Poles of different heights stand in a row, 1 metre apart. A banner is tied between two poles; its height is limited by the shorter pole. You want the largest banner area.',
   'heights[i] is the height of pole i. Return the maximum area = (j − i) × min(heights[i], heights[j]).',
   ['int[]'], 'int',
   [[[[1, 8, 6, 2, 5, 4, 8, 3, 7]], 49], [[[1, 1]], 1], [[[4, 3, 2, 1, 4]], 16], [[[1, 2, 1]], 2]],
   ['Start with the widest pair: first and last pole.', 'The shorter pole limits the area. Moving the TALLER one inward can never help, so move the shorter one.', 'best = max(best, (r−l) × min(h[l], h[r])); if h[l] < h[r]: l++ else r−−.'],
   'Width shrinks every step, so the only hope for a bigger area is a taller limiting pole. The shorter pole is the limit, and with it any narrower pair is worse, so we can safely discard it. This checks only n pairs instead of n².',
   'O(n) time, O(1) space.',
   'def biggest_banner(heights):\n    l, r = 0, len(heights) - 1\n    best = 0\n    while l < r:\n        best = max(best, (r - l) * min(heights[l], heights[r]))\n        if heights[l] < heights[r]:\n            l += 1\n        else:\n            r -= 1\n    return best',
   'function biggestBanner(heights) {\n  let l = 0, r = heights.length - 1, best = 0;\n  while (l < r) {\n    best = Math.max(best, (r - l) * Math.min(heights[l], heights[r]));\n    if (heights[l] < heights[r]) l++;\n    else r--;\n  }\n  return best;\n}',
   'static int biggestBanner(int[] heights) {\n    int l = 0, r = heights.length - 1, best = 0;\n    while (l < r) {\n        best = Math.max(best, (r - l) * Math.min(heights[l], heights[r]));\n        if (heights[l] < heights[r]) l++;\n        else r--;\n    }\n    return best;\n}'),
 Q('tp4', 'Three adjustments that cancel out', 'Medium',
   'An accountant has a list of ledger adjustments (positive and negative). Auditors want every set of three adjustments that cancel each other (sum to zero).',
   'Return all unique triplets [a, b, c] with a + b + c = 0. No duplicate triplets. Any order.',
   ['int[]'], 'List<List<Integer>>',
   [[[[-1, 0, 1, 2, -1, -4]], [[-1, -1, 2], [-1, 0, 1]]], [[[0, 1, 1]], []], [[[0, 0, 0, 0]], [[0, 0, 0]]], [[[-2, 0, 1, 1, 2]], [[-2, 0, 2], [-2, 1, 1]]]],
   ['Sort first. Then fix one number and the problem becomes "two numbers that add up to −fixed".', 'For the other two use two pointers from both ends of the rest of the array.', 'for i: skip if a[i] == a[i−1]; l = i+1, r = n−1; on a hit, save, move both and skip equal values.'],
   'Sorting lets us fix a[i] and then run the two-pointer pair search on the part to its right. Duplicates are avoided by skipping equal values for i and, after each hit, for l and r. That is O(n) per fixed number, O(n²) in total instead of O(n³).',
   'O(n²) time, O(1) extra space (besides the output).',
   'def zero_triplets(a):\n    a = sorted(a)\n    out = []\n    for i in range(len(a) - 2):\n        if i > 0 and a[i] == a[i - 1]:\n            continue\n        l, r = i + 1, len(a) - 1\n        while l < r:\n            s = a[i] + a[l] + a[r]\n            if s < 0:\n                l += 1\n            elif s > 0:\n                r -= 1\n            else:\n                out.append([a[i], a[l], a[r]])\n                l += 1\n                r -= 1\n                while l < r and a[l] == a[l - 1]:\n                    l += 1\n    return out',
   'function zeroTriplets(a) {\n  a = [...a].sort((x, y) => x - y);\n  const out = [];\n  for (let i = 0; i < a.length - 2; i++) {\n    if (i > 0 && a[i] === a[i - 1]) continue;\n    let l = i + 1, r = a.length - 1;\n    while (l < r) {\n      const s = a[i] + a[l] + a[r];\n      if (s < 0) l++;\n      else if (s > 0) r--;\n      else {\n        out.push([a[i], a[l], a[r]]);\n        l++; r--;\n        while (l < r && a[l] === a[l - 1]) l++;\n      }\n    }\n  }\n  return out;\n}',
   'static List<List<Integer>> zeroTriplets(int[] a) {\n    a = a.clone();\n    Arrays.sort(a);\n    List<List<Integer>> out = new ArrayList<>();\n    for (int i = 0; i < a.length - 2; i++) {\n        if (i > 0 && a[i] == a[i - 1]) continue;\n        int l = i + 1, r = a.length - 1;\n        while (l < r) {\n            int s = a[i] + a[l] + a[r];\n            if (s < 0) l++;\n            else if (s > 0) r--;\n            else {\n                out.add(List.of(a[i], a[l], a[r]));\n                l++; r--;\n                while (l < r && a[l] == a[l - 1]) l++;\n            }\n        }\n    }\n    return out;\n}', uo=1),
 ]),
# ------------------------------------------------------------------ 3
PAT('rw', 'Two pointers: read & write', '✍️', 'Arrays & strings',
 'Both pointers move in the SAME direction. A fast "read" pointer looks at every item; a slow "write" pointer marks where the next kept item goes. You filter or rearrange an array in place without a second array.',
 'Packing a suitcase from a pile: you look at every item (read), but only the ones you keep go into the next free slot in the case (write).',
 ['"in place", "O(1) extra space"', '"remove duplicates / remove value"', '"move zeros to the end", "keep the order"', '"partition", "sort 0s, 1s and 2s"'],
 [('Read pointer', 'Visits every element once, left to right.'),
  ('Write pointer', 'Index of the next free slot for an element we keep. Everything before it is the answer so far.'),
  ('In place', 'Change the given array instead of building a new one; O(1) extra memory.'),
  ('Stable', 'Kept elements stay in their original relative order.'),
  ('Partition', 'Rearrange so items of one kind come before items of another.')],
 ['write = 0.', 'For read from 0 to n − 1: if a[read] should be kept, copy it to a[write] and write += 1.', 'At the end a[0:write] is the answer.'],
 'O(n) time, O(1) extra space.',
 [('Swap two items', 'a[i], a[j] = a[j], a[i]', '[a[i], a[j]] = [a[j], a[i]];', 'int t = a[i]; a[i] = a[j]; a[j] = t;'),
  ('First k items', 'a[:k]', 'a.slice(0, k)', 'Arrays.copyOf(a, k)'),
  ('Copy an array', 'b = a[:]', 'const b = [...a];', 'int[] b = a.clone();'),
  ('Loop with index', 'for i in range(len(a)):', 'for (let i = 0; i < a.length; i++)', 'for (int i = 0; i < a.length; i++)')],
 ('''def solve(a):
    w = 0                       # next free slot
    for r in range(len(a)):     # r reads every item
        if keep(a[r]):
            a[w] = a[r]
            w += 1
    return a[:w]''',
  '''function solve(a) {
  let w = 0;                          // next free slot
  for (let r = 0; r < a.length; r++) {
    if (keep(a[r])) a[w++] = a[r];
  }
  return a.slice(0, w);
}''',
  '''static int[] solve(int[] a) {
    int w = 0;                          // next free slot
    for (int r = 0; r < a.length; r++) {
        if (keep(a[r])) a[w++] = a[r];
    }
    return Arrays.copyOf(a, w);
}'''),
 ['Forgetting that only a[0:write] is meaningful at the end.', 'In the 3-way partition, NOT moving mid after swapping with high (the swapped-in value is unchecked).'],
 [
 Q('rw1', 'Clean repeated sensor readings', 'Easy',
   'A temperature sensor logs readings already sorted, but it often logs the same value many times in a row. Storage is tight, so you clean the log in place.',
   'The list is sorted. Remove repeated values in place so each value appears once, and return the cleaned list.',
   ['int[]'], 'int[]',
   [[[[1, 1, 2]], [1, 2]], [[[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]], [0, 1, 2, 3, 4]], [[[]], []], [[[5, 5, 5]], [5]]],
   ['Sorted means repeats are next to each other.', 'Keep a[r] only if it differs from the last value you wrote.', 'w = 0; for r: if w == 0 or a[r] != a[w−1]: a[w] = a[r]; w += 1. Return a[:w].'],
   'The write pointer holds the cleaned log. Because the input is sorted, a value is new exactly when it differs from the last kept value a[w−1]. Each element is read once.',
   'O(n) time, O(1) space.',
   'def clean_log(a):\n    w = 0\n    for r in range(len(a)):\n        if w == 0 or a[r] != a[w - 1]:\n            a[w] = a[r]\n            w += 1\n    return a[:w]',
   'function cleanLog(a) {\n  let w = 0;\n  for (let r = 0; r < a.length; r++) {\n    if (w === 0 || a[r] !== a[w - 1]) a[w++] = a[r];\n  }\n  return a.slice(0, w);\n}',
   'static int[] cleanLog(int[] a) {\n    int w = 0;\n    for (int r = 0; r < a.length; r++) {\n        if (w == 0 || a[r] != a[w - 1]) a[w++] = a[r];\n    }\n    return Arrays.copyOf(a, w);\n}'),
 Q('rw2', 'Out-of-stock items to the bottom', 'Easy',
   'A shop app shows products with their stock count. Products with 0 stock should go to the end of the list, but the order of the in-stock products must not change.',
   'Move all 0s to the end in place, keeping the order of the non-zero values. Return the array.',
   ['int[]'], 'int[]',
   [[[[0, 1, 0, 3, 12]], [1, 3, 12, 0, 0]], [[[0]], [0]], [[[4, 2, 0, 0, 7]], [4, 2, 7, 0, 0]], [[[1, 2]], [1, 2]]],
   ['Write every non-zero to the next free slot.', 'After that, every slot from w to the end must become 0.', 'w = 0; for x in a: if x != 0: a[w] = x; w += 1. Then fill a[w:] with 0.'],
   'First pass: compact all non-zero values to the front in order (read/write pointers). Then whatever is left at the end is exactly where the zeros belong.',
   'O(n) time, O(1) space.',
   'def sink_zeros(a):\n    w = 0\n    for x in a:\n        if x != 0:\n            a[w] = x\n            w += 1\n    for i in range(w, len(a)):\n        a[i] = 0\n    return a',
   'function sinkZeros(a) {\n  let w = 0;\n  for (const x of a) if (x !== 0) a[w++] = x;\n  for (let i = w; i < a.length; i++) a[i] = 0;\n  return a;\n}',
   'static int[] sinkZeros(int[] a) {\n    int w = 0;\n    for (int x : a) if (x != 0) a[w++] = x;\n    while (w < a.length) a[w++] = 0;\n    return a;\n}'),
 Q('rw3', 'Filter out a banned product ID', 'Easy',
   'A product ID was recalled. You must remove every occurrence of that ID from the warehouse list, in place, keeping the rest in order.',
   'Return the list with every occurrence of banned removed, order kept.',
   ['int[]', 'int'], 'int[]',
   [[[[3, 2, 2, 3], 3], [2, 2]], [[[0, 1, 2, 2, 3, 0, 4, 2], 2], [0, 1, 3, 0, 4]], [[[], 1], []], [[[7, 7], 7], []]],
   ['This is the basic read/write filter.', 'The "keep" rule is simply: x != banned.', 'w = 0; for x in a: if x != banned: a[w] = x; w += 1; return a[:w].'],
   'Every element is read once. Kept elements are copied to the write position, so they stay in order and no extra list is needed.',
   'O(n) time, O(1) space.',
   'def drop_banned(a, banned):\n    w = 0\n    for x in a:\n        if x != banned:\n            a[w] = x\n            w += 1\n    return a[:w]',
   'function dropBanned(a, banned) {\n  let w = 0;\n  for (const x of a) if (x !== banned) a[w++] = x;\n  return a.slice(0, w);\n}',
   'static int[] dropBanned(int[] a, int banned) {\n    int w = 0;\n    for (int x : a) if (x != banned) a[w++] = x;\n    return Arrays.copyOf(a, w);\n}'),
 Q('rw4', 'Sort the traffic signals', 'Medium',
   'A traffic dashboard stores signal states as 0 = red, 1 = yellow, 2 = green. The display needs all reds, then yellows, then greens, sorted in ONE pass without counting.',
   'Sort the array of 0s, 1s and 2s in place in one pass (Dutch national flag). Return it.',
   ['int[]'], 'int[]',
   [[[[2, 0, 2, 1, 1, 0]], [0, 0, 1, 1, 2, 2]], [[[2, 0, 1]], [0, 1, 2]], [[[1]], [1]], [[[2, 2, 0]], [0, 2, 2]]],
   ['Three pointers: low (next place for 0), mid (reader), high (next place for 2, from the end).', 'a[mid] == 0 → swap with low, move both. == 1 → just mid++. == 2 → swap with high, high−− but DON\'T move mid.', 'while mid <= high: … as above.'],
   'Everything before low is 0, between low and mid is 1, after high is 2. The middle part (mid..high) is unknown and shrinks every step. When we swap in a value from high we have not looked at it yet, so mid stays put.',
   'O(n) time, O(1) space.',
   'def sort_signals(a):\n    low, mid, high = 0, 0, len(a) - 1\n    while mid <= high:\n        if a[mid] == 0:\n            a[low], a[mid] = a[mid], a[low]\n            low += 1\n            mid += 1\n        elif a[mid] == 1:\n            mid += 1\n        else:\n            a[mid], a[high] = a[high], a[mid]\n            high -= 1\n    return a',
   'function sortSignals(a) {\n  let low = 0, mid = 0, high = a.length - 1;\n  while (mid <= high) {\n    if (a[mid] === 0) { [a[low], a[mid]] = [a[mid], a[low]]; low++; mid++; }\n    else if (a[mid] === 1) mid++;\n    else { [a[mid], a[high]] = [a[high], a[mid]]; high--; }\n  }\n  return a;\n}',
   'static int[] sortSignals(int[] a) {\n    int low = 0, mid = 0, high = a.length - 1;\n    while (mid <= high) {\n        if (a[mid] == 0) { int t = a[low]; a[low++] = a[mid]; a[mid++] = t; }\n        else if (a[mid] == 1) mid++;\n        else { int t = a[high]; a[high--] = a[mid]; a[mid] = t; }\n    }\n    return a;\n}'),
 ]),
# ------------------------------------------------------------------ 4
PAT('fw', 'Sliding window: fixed size', '🪟', 'Arrays & strings',
 'When the question is about every block of exactly k consecutive items, do not re-add the whole block each time. Slide a window of size k: add the item entering on the right and remove the one leaving on the left.',
 'A 7-day moving average of sales: each new day you add today and drop the day that is now 8 days old.',
 ['"subarray / substring of size k"', '"every k consecutive days / hours"', '"moving average", "max sum of k"', '"anagram of p inside s" (window = len(p))'],
 [('Window', 'The current block of k consecutive items, a[i−k+1..i].'),
  ('Slide', 'Move the window one step: add the new right item, remove the old left item.'),
  ('Running sum', 'The window\'s total kept up to date in O(1) per step.'),
  ('Contiguous', 'Items that are next to each other, no gaps.')],
 ['Build the first window (first k items).', 'Record its answer.', 'For i from k to n − 1: add a[i], remove a[i − k], record the answer.'],
 'O(n) time, O(1) space (O(alphabet) for letter counts).',
 [('Sum of first k', 'win = sum(a[:k])', 'let win = a.slice(0, k).reduce((s, x) => s + x, 0);', 'int win = 0; for (int i = 0; i < k; i++) win += a[i];'),
  ('Slide one step', 'win += a[i] - a[i - k]', 'win += a[i] - a[i - k];', 'win += a[i] - a[i - k];'),
  ('Letter → 0..25', 'ord(c) - ord("a")', 'c.charCodeAt(0) - 97', 'c - \'a\''),
  ('Count array of 26', 'cnt = [0] * 26', 'const cnt = new Array(26).fill(0);', 'int[] cnt = new int[26];'),
  ('Compare two count arrays', 'cnt1 == cnt2', 'cnt1.join() === cnt2.join()', 'Arrays.equals(cnt1, cnt2)')],
 ('''def solve(a, k):
    win = sum(a[:k])              # first window
    best = win
    for i in range(k, len(a)):
        win += a[i] - a[i - k]    # add new, drop old
        best = max(best, win)
    return best''',
  '''function solve(a, k) {
  let win = 0;
  for (let i = 0; i < k; i++) win += a[i];   // first window
  let best = win;
  for (let i = k; i < a.length; i++) {
    win += a[i] - a[i - k];                   // add new, drop old
    best = Math.max(best, win);
  }
  return best;
}''',
  '''static int solve(int[] a, int k) {
    int win = 0;
    for (int i = 0; i < k; i++) win += a[i];   // first window
    int best = win;
    for (int i = k; i < a.length; i++) {
        win += a[i] - a[i - k];                 // add new, drop old
        best = Math.max(best, win);
    }
    return best;
}'''),
 ['Off-by-one: the item leaving is a[i − k], not a[i − k + 1].', 'Recomputing the whole window each step (that is the O(n·k) brute force).'],
 [
 Q('fw1', 'Best 3-day sales streak', 'Easy',
   'A juice stall wants to know its best run of k consecutive days to plan a festival offer.',
   'Return the maximum sum of any k consecutive values (k ≤ length).',
   ['int[]', 'int'], 'int',
   [[[[2, 1, 5, 1, 3, 2], 3], 9], [[[2, 3, 4, 1, 5], 2], 7], [[[5], 1], 5], [[[-1, -2, -3], 2], -3]],
   ['Every block has exactly k days: fixed window.', 'Keep the window sum; each step add the new day and subtract the day that left.', 'win = sum(a[:k]); for i in k..n−1: win += a[i] − a[i−k]; best = max(best, win).'],
   'Recomputing each block costs k additions. Sliding reuses the previous total: one addition and one subtraction per step.',
   'O(n) time, O(1) space.',
   'def best_streak(sales, k):\n    win = sum(sales[:k])\n    best = win\n    for i in range(k, len(sales)):\n        win += sales[i] - sales[i - k]\n        best = max(best, win)\n    return best',
   'function bestStreak(sales, k) {\n  let win = 0;\n  for (let i = 0; i < k; i++) win += sales[i];\n  let best = win;\n  for (let i = k; i < sales.length; i++) {\n    win += sales[i] - sales[i - k];\n    best = Math.max(best, win);\n  }\n  return best;\n}',
   'static int bestStreak(int[] sales, int k) {\n    int win = 0;\n    for (int i = 0; i < k; i++) win += sales[i];\n    int best = win;\n    for (int i = k; i < sales.length; i++) {\n        win += sales[i] - sales[i - k];\n        best = Math.max(best, win);\n    }\n    return best;\n}'),
 Q('fw2', 'Overloaded server hours', 'Easy',
   'A server records requests per hour. Ops wants to count how many k-hour periods had an AVERAGE load of at least the threshold.',
   'Return the number of windows of size k whose average is ≥ threshold.',
   ['int[]', 'int', 'int'], 'int',
   [[[[2, 2, 2, 2, 5, 5, 5, 8], 3, 4], 3], [[[11, 13, 17, 23, 29, 31, 7, 5, 2, 3], 3, 5], 6], [[[1, 1, 1], 1, 1], 3], [[[1, 2], 2, 5], 0]],
   ['Average ≥ t is the same as sum ≥ t × k. No division needed.', 'Slide a k-sized window and test its sum.', 'need = t*k; win = first k sum; count if win >= need; slide and count again.'],
   'Comparing sums avoids floating point. Each window is checked in O(1) after the first one, using the sliding running sum.',
   'O(n) time, O(1) space.',
   'def busy_windows(load, k, t):\n    need = t * k\n    win = sum(load[:k])\n    count = 1 if win >= need else 0\n    for i in range(k, len(load)):\n        win += load[i] - load[i - k]\n        if win >= need:\n            count += 1\n    return count',
   'function busyWindows(load, k, t) {\n  const need = t * k;\n  let win = 0;\n  for (let i = 0; i < k; i++) win += load[i];\n  let count = win >= need ? 1 : 0;\n  for (let i = k; i < load.length; i++) {\n    win += load[i] - load[i - k];\n    if (win >= need) count++;\n  }\n  return count;\n}',
   'static int busyWindows(int[] load, int k, int t) {\n    int need = t * k, win = 0;\n    for (int i = 0; i < k; i++) win += load[i];\n    int count = win >= need ? 1 : 0;\n    for (int i = k; i < load.length; i++) {\n        win += load[i] - load[i - k];\n        if (win >= need) count++;\n    }\n    return count;\n}'),
 Q('fw3', 'Find the hidden coupon anagrams', 'Medium',
   'A promo says: "find the letters of COUPON jumbled anywhere in this paragraph". You want every starting position where a jumbled copy of the code appears.',
   'Return all start indices i where s[i : i + len(p)] is an anagram of p, in increasing order.',
   ['String', 'String'], 'List<Integer>',
   [[['cbaebabacd', 'abc'], [0, 6]], [['abab', 'ab'], [0, 1, 2]], [['aaa', 'aaaa'], []], [['baa', 'aa'], [1]]],
   ['Window size is fixed: len(p).', 'Keep letter counts for p and for the current window; compare them.', 'cnt arrays of 26; add s[i], remove s[i−m] once i ≥ m; if counts equal → record i−m+1.'],
   'Two strings are anagrams when their letter counts match. We keep a count array for the window and update it in O(1) per slide (one letter in, one out). Comparing two 26-length arrays is constant work.',
   'O(26 · n) = O(n) time, O(1) space.',
   'def coupon_spots(s, p):\n    m = len(p)\n    need = [0] * 26\n    win = [0] * 26\n    for c in p:\n        need[ord(c) - 97] += 1\n    out = []\n    for i, c in enumerate(s):\n        win[ord(c) - 97] += 1\n        if i >= m:\n            win[ord(s[i - m]) - 97] -= 1\n        if i >= m - 1 and win == need:\n            out.append(i - m + 1)\n    return out',
   'function couponSpots(s, p) {\n  const m = p.length, need = new Array(26).fill(0), win = new Array(26).fill(0);\n  for (const c of p) need[c.charCodeAt(0) - 97]++;\n  const out = [];\n  for (let i = 0; i < s.length; i++) {\n    win[s.charCodeAt(i) - 97]++;\n    if (i >= m) win[s.charCodeAt(i - m) - 97]--;\n    if (i >= m - 1 && win.join() === need.join()) out.push(i - m + 1);\n  }\n  return out;\n}',
   'static List<Integer> couponSpots(String s, String p) {\n    int m = p.length();\n    int[] need = new int[26], win = new int[26];\n    for (char c : p.toCharArray()) need[c - \'a\']++;\n    List<Integer> out = new ArrayList<>();\n    for (int i = 0; i < s.length(); i++) {\n        win[s.charAt(i) - \'a\']++;\n        if (i >= m) win[s.charAt(i - m) - \'a\']--;\n        if (i >= m - 1 && Arrays.equals(win, need)) out.add(i - m + 1);\n    }\n    return out;\n}'),
 Q('fw4', 'Most vowels on a k-letter banner', 'Medium',
   'A designer can print only k consecutive letters of a slogan on a banner. Vowels look best, so she wants the stretch with the most vowels.',
   'Return the maximum number of vowels (a, e, i, o, u) in any substring of length k.',
   ['String', 'int'], 'int',
   [[['abciiidef', 3], 3], [['aeiou', 2], 2], [['leetcode', 3], 2], [['rhythms', 4], 0]],
   ['Fixed window of k letters; keep a vowel counter.', 'Add 1 if the entering letter is a vowel, subtract 1 if the leaving letter is.', 'for i: cnt += isV(s[i]); if i >= k: cnt −= isV(s[i−k]); best = max(best, cnt).'],
   'Instead of a sum we keep a count, but the sliding logic is the same: update with the entering and leaving letters only.',
   'O(n) time, O(1) space.',
   'def most_vowels(s, k):\n    vow = set("aeiou")\n    cnt = best = 0\n    for i, c in enumerate(s):\n        cnt += c in vow\n        if i >= k:\n            cnt -= s[i - k] in vow\n        best = max(best, cnt)\n    return best',
   'function mostVowels(s, k) {\n  const v = c => "aeiou".includes(c) ? 1 : 0;\n  let cnt = 0, best = 0;\n  for (let i = 0; i < s.length; i++) {\n    cnt += v(s[i]);\n    if (i >= k) cnt -= v(s[i - k]);\n    best = Math.max(best, cnt);\n  }\n  return best;\n}',
   'static int mostVowels(String s, int k) {\n    int cnt = 0, best = 0;\n    for (int i = 0; i < s.length(); i++) {\n        if ("aeiou".indexOf(s.charAt(i)) >= 0) cnt++;\n        if (i >= k && "aeiou".indexOf(s.charAt(i - k)) >= 0) cnt--;\n        best = Math.max(best, cnt);\n    }\n    return best;\n}'),
 ]),
# ------------------------------------------------------------------ 5
PAT('vw', 'Sliding window: variable size', '🐛', 'Arrays & strings',
 'The window grows on the right one item at a time. When it breaks a rule (repeat letter, too many kinds, sum too big), shrink it from the left until it is valid again. Track the best valid window seen.',
 'A caterpillar crawling: the head stretches forward, and when it is too stretched the tail catches up.',
 ['"longest / shortest substring or subarray such that…"', '"at most k distinct", "without repeating"', '"smallest subarray with sum ≥ target"', 'All numbers positive (so shrinking always lowers the sum)'],
 [('Expand', 'Move right forward and add a[right] to the window state.'),
  ('Shrink', 'Move left forward, removing a[left], while the window is invalid (or still valid, for "shortest").'),
  ('Window state', 'Whatever you need to test the rule: a sum, a count map, a set.'),
  ('Valid window', 'A window that satisfies the condition in the question.')],
 ['left = 0. For right in range(n): add a[right] to the state.', 'While the window is invalid: remove a[left], left += 1.', 'Now it is valid: update the best answer with right − left + 1.'],
 'O(n) time: each item enters once and leaves once.',
 [('Last index of a char', 'last = {}; last[c] = i', 'const last = new Map(); last.set(c, i);', 'Map<Character,Integer> last = new HashMap<>();'),
  ('Decrease / delete count', 'cnt[x] -= 1\nif cnt[x] == 0: del cnt[x]', 'm.set(x, m.get(x) - 1); if (m.get(x) === 0) m.delete(x);', 'm.merge(x, -1, Integer::sum); if (m.get(x) == 0) m.remove(x);'),
  ('Number of distinct keys', 'len(cnt)', 'm.size', 'm.size()'),
  ('Infinity as "no answer yet"', 'best = float("inf")', 'let best = Infinity;', 'int best = Integer.MAX_VALUE;')],
 ('''def solve(a):
    state = {}
    left = best = 0
    for right, x in enumerate(a):
        state[x] = state.get(x, 0) + 1          # expand
        while not valid(state):                 # shrink
            state[a[left]] -= 1
            if state[a[left]] == 0: del state[a[left]]
            left += 1
        best = max(best, right - left + 1)      # record
    return best''',
  '''function solve(a) {
  const state = new Map();
  let left = 0, best = 0;
  for (let right = 0; right < a.length; right++) {
    state.set(a[right], (state.get(a[right]) || 0) + 1);   // expand
    while (!valid(state)) {                                 // shrink
      state.set(a[left], state.get(a[left]) - 1);
      if (state.get(a[left]) === 0) state.delete(a[left]);
      left++;
    }
    best = Math.max(best, right - left + 1);                // record
  }
  return best;
}''',
  '''static int solve(int[] a) {
    Map<Integer, Integer> state = new HashMap<>();
    int left = 0, best = 0;
    for (int right = 0; right < a.length; right++) {
        state.merge(a[right], 1, Integer::sum);            // expand
        while (!valid(state)) {                             // shrink
            state.merge(a[left], -1, Integer::sum);
            if (state.get(a[left]) == 0) state.remove(a[left]);
            left++;
        }
        best = Math.max(best, right - left + 1);            // record
    }
    return best;
}'''),
 ['Using it when numbers can be negative and the rule is about sums (shrinking may not help). Use prefix sums then.', 'Recording the answer before the window is made valid again.'],
 [
 Q('vw1', 'Longest playlist without a repeat', 'Medium',
   'Your music app plays songs in queue order; each letter in the string is a song ID. You want the longest stretch you can listen to without hearing any song twice.',
   'Return the length of the longest substring without repeating characters.',
   ['String'], 'int',
   [[['abcabcbb'], 3], [['bbbbb'], 1], [['pwwkew'], 3], [[''], 0], [['dvdf'], 3]],
   ['Grow right; a repeat makes the window invalid.', 'Remember the last index of each song. On a repeat inside the window, jump left to last[c] + 1.', 'for i, c: if c in last and last[c] >= left: left = last[c] + 1; last[c] = i; best = max(best, i − left + 1).'],
   'The window always holds distinct songs. When the new song already appears inside the window, everything up to its previous position must go, so left jumps past it. Each index moves forward only.',
   'O(n) time, O(alphabet) space.',
   'def longest_playlist(s):\n    last = {}\n    left = best = 0\n    for i, c in enumerate(s):\n        if c in last and last[c] >= left:\n            left = last[c] + 1\n        last[c] = i\n        best = max(best, i - left + 1)\n    return best',
   'function longestPlaylist(s) {\n  const last = new Map();\n  let left = 0, best = 0;\n  for (let i = 0; i < s.length; i++) {\n    const c = s[i];\n    if (last.has(c) && last.get(c) >= left) left = last.get(c) + 1;\n    last.set(c, i);\n    best = Math.max(best, i - left + 1);\n  }\n  return best;\n}',
   'static int longestPlaylist(String s) {\n    Map<Character, Integer> last = new HashMap<>();\n    int left = 0, best = 0;\n    for (int i = 0; i < s.length(); i++) {\n        char c = s.charAt(i);\n        if (last.containsKey(c) && last.get(c) >= left) left = last.get(c) + 1;\n        last.put(c, i);\n        best = Math.max(best, i - left + 1);\n    }\n    return best;\n}'),
 Q('vw2', 'Shortest burst to hit the goal', 'Medium',
   'A fundraiser shows donations per minute (all positive). The team wants the shortest run of consecutive minutes that together reached the goal.',
   'Return the minimum length of a contiguous subarray with sum ≥ goal, or 0 if none.',
   ['int', 'int[]'], 'int',
   [[[7, [2, 3, 1, 2, 4, 3]], 2], [[4, [1, 4, 4]], 1], [[11, [1, 1, 1, 1, 1, 1, 1, 1]], 0], [[15, [1, 2, 3, 4, 5]], 5]],
   ['All positive: adding grows the sum, removing shrinks it.', 'Expand right; WHILE the sum is ≥ goal, record the length and shrink from the left.', 'for r: s += a[r]; while s >= goal: best = min(best, r−l+1); s −= a[l]; l += 1.'],
   'For "shortest" we shrink while the window is still valid, trying to make it smaller. Because values are positive, once the sum drops below the goal we must expand again.',
   'O(n) time, O(1) space.',
   'def shortest_burst(goal, a):\n    left = s = 0\n    best = float("inf")\n    for right, x in enumerate(a):\n        s += x\n        while s >= goal:\n            best = min(best, right - left + 1)\n            s -= a[left]\n            left += 1\n    return 0 if best == float("inf") else best',
   'function shortestBurst(goal, a) {\n  let left = 0, s = 0, best = Infinity;\n  for (let right = 0; right < a.length; right++) {\n    s += a[right];\n    while (s >= goal) {\n      best = Math.min(best, right - left + 1);\n      s -= a[left++];\n    }\n  }\n  return best === Infinity ? 0 : best;\n}',
   'static int shortestBurst(int goal, int[] a) {\n    int left = 0, s = 0, best = Integer.MAX_VALUE;\n    for (int right = 0; right < a.length; right++) {\n        s += a[right];\n        while (s >= goal) {\n            best = Math.min(best, right - left + 1);\n            s -= a[left++];\n        }\n    }\n    return best == Integer.MAX_VALUE ? 0 : best;\n}'),
 Q('vw3', 'Two baskets in the orchard', 'Medium',
   'Walking along a row of fruit trees, you pick one fruit from each tree. You have only two baskets and each basket holds one kind of fruit. Once you start you cannot skip a tree.',
   'trees[i] is the fruit type of tree i. Return the most fruits you can pick from a run of consecutive trees with at most 2 types.',
   ['int[]'], 'int',
   [[[[1, 2, 1]], 3], [[[0, 1, 2, 2]], 3], [[[1, 2, 3, 2, 2]], 4], [[[3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]], 5]],
   ['"Longest run with at most 2 distinct" = variable window with a count map.', 'Invalid when the map has more than 2 keys.', 'add trees[r]; while len(cnt) > 2: remove trees[l], delete at 0, l += 1; best = max(best, r−l+1).'],
   'The count map tells us how many types are in the window (its size). When a third type appears we shrink from the left until one type disappears completely.',
   'O(n) time, O(1) space (at most 3 keys).',
   'def two_baskets(trees):\n    cnt = {}\n    left = best = 0\n    for right, t in enumerate(trees):\n        cnt[t] = cnt.get(t, 0) + 1\n        while len(cnt) > 2:\n            cnt[trees[left]] -= 1\n            if cnt[trees[left]] == 0:\n                del cnt[trees[left]]\n            left += 1\n        best = max(best, right - left + 1)\n    return best',
   'function twoBaskets(trees) {\n  const cnt = new Map();\n  let left = 0, best = 0;\n  for (let right = 0; right < trees.length; right++) {\n    cnt.set(trees[right], (cnt.get(trees[right]) || 0) + 1);\n    while (cnt.size > 2) {\n      const t = trees[left++];\n      cnt.set(t, cnt.get(t) - 1);\n      if (cnt.get(t) === 0) cnt.delete(t);\n    }\n    best = Math.max(best, right - left + 1);\n  }\n  return best;\n}',
   'static int twoBaskets(int[] trees) {\n    Map<Integer, Integer> cnt = new HashMap<>();\n    int left = 0, best = 0;\n    for (int right = 0; right < trees.length; right++) {\n        cnt.merge(trees[right], 1, Integer::sum);\n        while (cnt.size() > 2) {\n            int t = trees[left++];\n            cnt.merge(t, -1, Integer::sum);\n            if (cnt.get(t) == 0) cnt.remove(t);\n        }\n        best = Math.max(best, right - left + 1);\n    }\n    return best;\n}'),
 Q('vw4', 'Repaint k seats for the longest block', 'Medium',
   'A stadium row has seats painted in team letters ("AABABBA"). You may repaint at most k seats. You want the longest block of one colour.',
   'Return the length of the longest substring that can be made of one repeated letter after changing at most k letters (upper-case A–Z).',
   ['String', 'int'], 'int',
   [[['ABAB', 2], 4], [['AABABBA', 1], 4], [['AAAA', 0], 4], [['ABCDE', 1], 2]],
   ['A window is fixable when (window length − count of its most common letter) ≤ k.', 'Keep counts and the highest count seen (maxf). Shrink when the window needs more than k repaints.', 'cnt[s[r]]++; maxf = max(maxf, cnt[s[r]]); if (r−l+1) − maxf > k: cnt[s[l]]−−; l++. best = max(best, r−l+1).'],
   'Keep the most common letter and repaint the others. The number of repaints needed is length − maxf. maxf never needs to decrease: a smaller maxf can never give a longer answer than one we already recorded.',
   'O(n) time, O(26) space.',
   'def longest_repaint(s, k):\n    cnt = {}\n    left = maxf = best = 0\n    for right, c in enumerate(s):\n        cnt[c] = cnt.get(c, 0) + 1\n        maxf = max(maxf, cnt[c])\n        if right - left + 1 - maxf > k:\n            cnt[s[left]] -= 1\n            left += 1\n        best = max(best, right - left + 1)\n    return best',
   'function longestRepaint(s, k) {\n  const cnt = {};\n  let left = 0, maxf = 0, best = 0;\n  for (let right = 0; right < s.length; right++) {\n    cnt[s[right]] = (cnt[s[right]] || 0) + 1;\n    maxf = Math.max(maxf, cnt[s[right]]);\n    if (right - left + 1 - maxf > k) cnt[s[left++]]--;\n    best = Math.max(best, right - left + 1);\n  }\n  return best;\n}',
   'static int longestRepaint(String s, int k) {\n    int[] cnt = new int[26];\n    int left = 0, maxf = 0, best = 0;\n    for (int right = 0; right < s.length(); right++) {\n        maxf = Math.max(maxf, ++cnt[s.charAt(right) - \'A\']);\n        if (right - left + 1 - maxf > k) cnt[s.charAt(left++) - \'A\']--;\n        best = Math.max(best, right - left + 1);\n    }\n    return best;\n}'),
 ]),
# ------------------------------------------------------------------ 6
PAT('ps', 'Prefix sums', '➕', 'Arrays & strings',
 'Precompute running totals once: pre[i] = sum of the first i items. Then the sum of any range a[l..r] is pre[r + 1] − pre[l] in O(1). Combined with a hash map it also counts subarrays with a given sum, even with negative numbers.',
 'A bank passbook\'s balance column: to know what you spent between two dates you subtract the two balances, you do not re-add every entry.',
 ['"sum of range l..r", many queries', '"number of subarrays with sum = k" (negatives allowed)', '"left side equals right side", "pivot"', '"product of all except self" (prefix + suffix)'],
 [('Prefix sum', 'pre[i] = a[0] + … + a[i−1]; pre[0] = 0.'),
  ('Range sum', 'sum(a[l..r]) = pre[r+1] − pre[l].'),
  ('Suffix', 'The same idea from the right end.'),
  ('Seen-sums map', 'How many times each prefix sum has appeared so far: used to count subarrays.')],
 ['Build pre with n + 1 entries, pre[0] = 0.', 'For each query use pre[r + 1] − pre[l].', 'For "count subarrays with sum k": walk once, keep running sum s and count how many earlier prefixes equal s − k.'],
 'O(n) to build, O(1) per range query.',
 [('Build prefix array', 'pre = [0]\nfor x in a: pre.append(pre[-1] + x)', 'const pre = [0]; for (const x of a) pre.push(pre[pre.length - 1] + x);', 'int[] pre = new int[n + 1]; for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + a[i];'),
  ('Ready-made', 'from itertools import accumulate\npre = [0, *accumulate(a)]', '—', '—'),
  ('Range sum l..r', 'pre[r + 1] - pre[l]', 'pre[r + 1] - pre[l]', 'pre[r + 1] - pre[l]'),
  ('Map with default 0', 'seen = {0: 1}; seen.get(s - k, 0)', 'const seen = new Map([[0, 1]]); seen.get(s - k) || 0', 'Map<Integer,Integer> seen = new HashMap<>(Map.of(0, 1)); seen.getOrDefault(s - k, 0)')],
 ('''def build(a):
    pre = [0] * (len(a) + 1)
    for i, x in enumerate(a):
        pre[i + 1] = pre[i] + x
    return pre

def range_sum(pre, l, r):      # inclusive l..r
    return pre[r + 1] - pre[l]''',
  '''function build(a) {
  const pre = new Array(a.length + 1).fill(0);
  for (let i = 0; i < a.length; i++) pre[i + 1] = pre[i] + a[i];
  return pre;
}
const rangeSum = (pre, l, r) => pre[r + 1] - pre[l];   // inclusive''',
  '''static int[] build(int[] a) {
    int[] pre = new int[a.length + 1];
    for (int i = 0; i < a.length; i++) pre[i + 1] = pre[i] + a[i];
    return pre;
}
static int rangeSum(int[] pre, int l, int r) {   // inclusive
    return pre[r + 1] - pre[l];
}'''),
 ['Making pre the same length as a and then needing a special case for l = 0. Use n + 1 entries with pre[0] = 0.', 'Forgetting to seed the map with {0: 1} (a subarray that starts at index 0).'],
 [
 Q('ps1', 'Monthly spend between two dates', 'Easy',
   'An expense tracker stores daily spends. Users keep asking "how much did I spend from day l to day r?". You must answer many such questions fast.',
   'Given daily spends and a list of queries [l, r] (inclusive, 0-based), return the sum for each query.',
   ['int[]', 'int[][]'], 'int[]',
   [[[[3, 1, 4, 1, 5, 9], [[0, 2], [1, 4], [5, 5]]], [8, 11, 9]], [[[10, -2, 7], [[0, 2], [1, 1]]], [15, -2]], [[[5], [[0, 0]]], [5]]],
   ['Many range queries on fixed data → precompute prefix sums once.', 'sum(l..r) = pre[r+1] − pre[l].', 'Build pre with n+1 entries, then map each query to pre[r+1] − pre[l].'],
   'Building the prefix array costs O(n) once. Each query is then a single subtraction, so q queries cost O(q) instead of O(q·n).',
   'O(n + q) time, O(n) space.',
   'def range_spends(spend, queries):\n    pre = [0]\n    for x in spend:\n        pre.append(pre[-1] + x)\n    return [pre[r + 1] - pre[l] for l, r in queries]',
   'function rangeSpends(spend, queries) {\n  const pre = [0];\n  for (const x of spend) pre.push(pre[pre.length - 1] + x);\n  return queries.map(([l, r]) => pre[r + 1] - pre[l]);\n}',
   'static int[] rangeSpends(int[] spend, int[][] queries) {\n    int[] pre = new int[spend.length + 1];\n    for (int i = 0; i < spend.length; i++) pre[i + 1] = pre[i] + spend[i];\n    int[] out = new int[queries.length];\n    for (int i = 0; i < queries.length; i++) out[i] = pre[queries[i][1] + 1] - pre[queries[i][0]];\n    return out;\n}'),
 Q('ps2', 'Stretches where profit was exactly k', 'Medium',
   'A trader logs daily profit and loss (can be negative). He wants to know how many stretches of consecutive days ended with a total of exactly k.',
   'Return the number of contiguous subarrays whose sum equals k.',
   ['int[]', 'int'], 'int',
   [[[[1, 1, 1], 2], 2], [[[1, 2, 3], 3], 2], [[[3, -1, 1, 0, 2], 3], 4], [[[0, 0], 0], 3], [[[-1, -1, 1], 0], 1]],
   ['Negatives break the sliding window, so use prefix sums.', 'A subarray ending here sums to k when some earlier prefix equals (current prefix − k).', 'seen = {0: 1}; s = 0; for x: s += x; count += seen[s−k]; seen[s] += 1.'],
   'sum(i..j) = pre[j+1] − pre[i]. Setting this to k means pre[i] = pre[j+1] − k. So for each position we just count how many earlier prefixes had that value, using a map. Seeding {0: 1} counts subarrays that start at index 0.',
   'O(n) time, O(n) space.',
   'def exact_stretches(a, k):\n    seen = {0: 1}\n    s = count = 0\n    for x in a:\n        s += x\n        count += seen.get(s - k, 0)\n        seen[s] = seen.get(s, 0) + 1\n    return count',
   'function exactStretches(a, k) {\n  const seen = new Map([[0, 1]]);\n  let s = 0, count = 0;\n  for (const x of a) {\n    s += x;\n    count += seen.get(s - k) || 0;\n    seen.set(s, (seen.get(s) || 0) + 1);\n  }\n  return count;\n}',
   'static int exactStretches(int[] a, int k) {\n    Map<Integer, Integer> seen = new HashMap<>();\n    seen.put(0, 1);\n    int s = 0, count = 0;\n    for (int x : a) {\n        s += x;\n        count += seen.getOrDefault(s - k, 0);\n        seen.merge(s, 1, Integer::sum);\n    }\n    return count;\n}'),
 Q('ps3', 'The balance day', 'Easy',
   'A team splits a sprint at one day: work done before that day should equal the work done after it (the day itself is not counted on either side).',
   'Return the leftmost index i where sum(a[0..i−1]) == sum(a[i+1..n−1]), or -1.',
   ['int[]'], 'int',
   [[[[1, 7, 3, 6, 5, 6]], 3], [[[1, 2, 3]], -1], [[[2, 1, -1]], 0], [[[0]], 0]],
   ['Know the total first. Then the right side = total − left − a[i].', 'Walk once with a running left sum.', 'total = sum(a); left = 0; for i: if left == total − left − a[i]: return i; left += a[i].'],
   'With the total known, the right sum at each index is total − left − a[i]. So one running sum is enough: no need for a full prefix array.',
   'O(n) time, O(1) space.',
   'def balance_day(a):\n    total = sum(a)\n    left = 0\n    for i, x in enumerate(a):\n        if left == total - left - x:\n            return i\n        left += x\n    return -1',
   'function balanceDay(a) {\n  const total = a.reduce((s, x) => s + x, 0);\n  let left = 0;\n  for (let i = 0; i < a.length; i++) {\n    if (left === total - left - a[i]) return i;\n    left += a[i];\n  }\n  return -1;\n}',
   'static int balanceDay(int[] a) {\n    int total = 0, left = 0;\n    for (int x : a) total += x;\n    for (int i = 0; i < a.length; i++) {\n        if (left == total - left - a[i]) return i;\n        left += a[i];\n    }\n    return -1;\n}'),
 Q('ps4', 'Everyone else\'s output', 'Medium',
   'In a factory line each station\'s output multiplies the product. For each station, the manager wants the combined output of ALL OTHER stations. Division is not allowed (a station may output 0).',
   'Return out where out[i] = product of all a[j] with j ≠ i, without using division.',
   ['int[]'], 'int[]',
   [[[[1, 2, 3, 4]], [24, 12, 8, 6]], [[[-1, 1, 0, -3, 3]], [0, 0, 9, 0, 0]], [[[2, 3]], [3, 2]], [[[0, 0]], [0, 0]]],
   ['out[i] = (product of everything left of i) × (product of everything right of i).', 'First pass left→right fills the left products; second pass right→left multiplies in the right products.', 'out[i] = left; left *= a[i]. Then right = 1; from the end: out[i] *= right; right *= a[i].'],
   'This is prefix sums with multiplication. A prefix product pass and a suffix product pass give each position everything except itself, and zeros cause no trouble because we never divide.',
   'O(n) time, O(1) extra space besides the output.',
   'def others_output(a):\n    n = len(a)\n    out = [1] * n\n    left = 1\n    for i in range(n):\n        out[i] = left\n        left *= a[i]\n    right = 1\n    for i in range(n - 1, -1, -1):\n        out[i] *= right\n        right *= a[i]\n    return out',
   'function othersOutput(a) {\n  const n = a.length, out = new Array(n).fill(1);\n  let left = 1;\n  for (let i = 0; i < n; i++) { out[i] = left; left *= a[i]; }\n  let right = 1;\n  for (let i = n - 1; i >= 0; i--) { out[i] *= right; right *= a[i]; }\n  return out.map(x => x + 0);   // turns -0 into 0\n}',
   'static int[] othersOutput(int[] a) {\n    int n = a.length;\n    int[] out = new int[n];\n    int left = 1;\n    for (int i = 0; i < n; i++) { out[i] = left; left *= a[i]; }\n    int right = 1;\n    for (int i = n - 1; i >= 0; i--) { out[i] *= right; right *= a[i]; }\n    return out;\n}'),
 ]),
# ------------------------------------------------------------------ 7
PAT('bs', 'Binary search', '🔎', 'Searching',
 'In sorted data, look at the middle item. Its value tells you which half can still hold the answer, so you throw the other half away. Halving each step finds anything among a million items in about 20 looks.',
 'Finding a word in a paper dictionary: open the middle, see if your word comes before or after, repeat on that half.',
 ['Input is SORTED (or rotated sorted)', '"find position", "insert position", "first / last occurrence"', '"O(log n)" is demanded', 'Searching in a huge range of numbers'],
 [('lo / hi', 'Bounds of the part that can still contain the answer.'),
  ('mid', 'lo + (hi − lo) // 2. The middle; written this way to avoid overflow in Java.'),
  ('Lower bound', 'First index whose value is ≥ target. Also the insert position.'),
  ('Monotonic', 'Only goes one way (never down then up). Binary search needs this.'),
  ('Rotated array', 'A sorted array cut at some point and the pieces swapped, e.g. [4,5,6,1,2,3].')],
 ['lo = 0, hi = n − 1.', 'While lo <= hi: mid = (lo + hi) // 2.', 'If a[mid] == target return mid; if a[mid] < target: lo = mid + 1; else hi = mid − 1.', 'If the loop ends, the target is absent and lo is where it would go.'],
 'O(log n) time, O(1) space.',
 [('Middle index', 'mid = (lo + hi) // 2', 'const mid = (lo + hi) >> 1;', 'int mid = lo + (hi - lo) / 2;'),
  ('Library lower bound', 'import bisect; bisect.bisect_left(a, x)', '— (write it yourself)', 'Arrays.binarySearch(a, x)  // -(insert)-1 if absent'),
  ('Library upper bound', 'bisect.bisect_right(a, x)', '—', '—'),
  ('Integer division', '7 // 2 == 3', 'Math.floor(7 / 2) or 7 >> 1', '7 / 2 == 3 (ints)')],
 ('''def search(a, target):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        if a[mid] < target:
            lo = mid + 1      # answer is to the right
        else:
            hi = mid - 1      # answer is to the left
    return -1                 # lo = insert position''',
  '''function search(a, target) {
  let lo = 0, hi = a.length - 1;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (a[mid] === target) return mid;
    if (a[mid] < target) lo = mid + 1;   // go right
    else hi = mid - 1;                   // go left
  }
  return -1;                             // lo = insert position
}''',
  '''static int search(int[] a, int target) {
    int lo = 0, hi = a.length - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) lo = mid + 1;   // go right
        else hi = mid - 1;                   // go left
    }
    return -1;                               // lo = insert position
}'''),
 ['lo < hi vs lo <= hi and mid vs mid ± 1 mixed up → infinite loop. Pick one template and stick to it.', '(lo + hi) / 2 can overflow for big ints in Java; use lo + (hi − lo) / 2.'],
 [
 Q('bs1', 'Find the roll number', 'Easy',
   'The exam cell has 50,000 roll numbers sorted in a list. A student asks where her roll number is.',
   'Return the index of target in the sorted list, or -1 if it is missing. Must be O(log n).',
   ['int[]', 'int'], 'int',
   [[[[-1, 0, 3, 5, 9, 12], 9], 4], [[[-1, 0, 3, 5, 9, 12], 2], -1], [[[5], 5], 0], [[[], 3], -1]],
   ['Sorted + find = binary search.', 'Compare with the middle; discard the half that cannot contain it.', 'lo, hi = 0, n−1; while lo <= hi: mid; equal → return; smaller → lo = mid+1; else hi = mid−1.'],
   'Each comparison halves the remaining range, so at most about log₂(n) comparisons are needed (≈16 for 50,000).',
   'O(log n) time, O(1) space.',
   'def find_roll(rolls, target):\n    lo, hi = 0, len(rolls) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if rolls[mid] == target:\n            return mid\n        if rolls[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1',
   'function findRoll(rolls, target) {\n  let lo = 0, hi = rolls.length - 1;\n  while (lo <= hi) {\n    const mid = (lo + hi) >> 1;\n    if (rolls[mid] === target) return mid;\n    if (rolls[mid] < target) lo = mid + 1;\n    else hi = mid - 1;\n  }\n  return -1;\n}',
   'static int findRoll(int[] rolls, int target) {\n    int lo = 0, hi = rolls.length - 1;\n    while (lo <= hi) {\n        int mid = lo + (hi - lo) / 2;\n        if (rolls[mid] == target) return mid;\n        if (rolls[mid] < target) lo = mid + 1;\n        else hi = mid - 1;\n    }\n    return -1;\n}'),
 Q('bs2', 'Where does the new price go?', 'Easy',
   'An e-commerce page keeps prices sorted. When a new product arrives you need the index where its price should be inserted to keep the order.',
   'Return the index of target if present, else the index where it would be inserted.',
   ['int[]', 'int'], 'int',
   [[[[1, 3, 5, 6], 5], 2], [[[1, 3, 5, 6], 2], 1], [[[1, 3, 5, 6], 7], 4], [[[1, 3, 5, 6], 0], 0]],
   ['Plain binary search, but when the target is missing return lo instead of −1.', 'When the loop ends, lo is the first index whose value is bigger than the target.', 'Same loop as normal search; after it, return lo.'],
   'During the loop everything left of lo is smaller than the target and everything right of hi is bigger. When lo passes hi, lo is exactly the first slot with a bigger value: the insert position.',
   'O(log n) time, O(1) space.',
   'def insert_at(prices, target):\n    lo, hi = 0, len(prices) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if prices[mid] == target:\n            return mid\n        if prices[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return lo',
   'function insertAt(prices, target) {\n  let lo = 0, hi = prices.length - 1;\n  while (lo <= hi) {\n    const mid = (lo + hi) >> 1;\n    if (prices[mid] === target) return mid;\n    if (prices[mid] < target) lo = mid + 1;\n    else hi = mid - 1;\n  }\n  return lo;\n}',
   'static int insertAt(int[] prices, int target) {\n    int lo = 0, hi = prices.length - 1;\n    while (lo <= hi) {\n        int mid = lo + (hi - lo) / 2;\n        if (prices[mid] == target) return mid;\n        if (prices[mid] < target) lo = mid + 1;\n        else hi = mid - 1;\n    }\n    return lo;\n}'),
 Q('bs3', 'First and last booking of a date', 'Medium',
   'A hotel stores bookings sorted by date number. For a given date, the front desk wants the first and the last booking index of that date.',
   'Return [first, last] index of target in the sorted array, or [-1, -1].',
   ['int[]', 'int'], 'int[]',
   [[[[5, 7, 7, 8, 8, 10], 8], [3, 4]], [[[5, 7, 7, 8, 8, 10], 6], [-1, -1]], [[[], 0], [-1, -1]], [[[2, 2, 2], 2], [0, 2]]],
   ['Run binary search twice: once for the leftmost, once for the rightmost match.', 'On a match do NOT stop: save mid, then keep searching left (for first) or right (for last).', 'found = −1; if a[mid] == t: found = mid; hi = mid−1 (first) / lo = mid+1 (last).'],
   'A normal search stops at any match. To find the edge we record the match and continue into the half where an earlier (or later) match could be. Two O(log n) searches.',
   'O(log n) time, O(1) space.',
   'def booking_range(a, t):\n    def edge(first):\n        lo, hi, found = 0, len(a) - 1, -1\n        while lo <= hi:\n            mid = (lo + hi) // 2\n            if a[mid] == t:\n                found = mid\n                if first:\n                    hi = mid - 1\n                else:\n                    lo = mid + 1\n            elif a[mid] < t:\n                lo = mid + 1\n            else:\n                hi = mid - 1\n        return found\n    return [edge(True), edge(False)]',
   'function bookingRange(a, t) {\n  const edge = first => {\n    let lo = 0, hi = a.length - 1, found = -1;\n    while (lo <= hi) {\n      const mid = (lo + hi) >> 1;\n      if (a[mid] === t) { found = mid; if (first) hi = mid - 1; else lo = mid + 1; }\n      else if (a[mid] < t) lo = mid + 1;\n      else hi = mid - 1;\n    }\n    return found;\n  };\n  return [edge(true), edge(false)];\n}',
   'static int[] bookingRange(int[] a, int t) {\n    return new int[]{edge(a, t, true), edge(a, t, false)};\n}\nstatic int edge(int[] a, int t, boolean first) {\n    int lo = 0, hi = a.length - 1, found = -1;\n    while (lo <= hi) {\n        int mid = lo + (hi - lo) / 2;\n        if (a[mid] == t) { found = mid; if (first) hi = mid - 1; else lo = mid + 1; }\n        else if (a[mid] < t) lo = mid + 1;\n        else hi = mid - 1;\n    }\n    return found;\n}'),
 Q('bs4', 'Search the rotated shift log', 'Medium',
   'A shift log was sorted by time, but after a midnight reset the later half got moved to the front, e.g. [4, 5, 6, 7, 0, 1, 2]. Values are distinct.',
   'Return the index of target in the rotated sorted array, or -1, in O(log n).',
   ['int[]', 'int'], 'int',
   [[[[4, 5, 6, 7, 0, 1, 2], 0], 4], [[[4, 5, 6, 7, 0, 1, 2], 3], -1], [[[1], 0], -1], [[[3, 1], 1], 1], [[[5, 1, 3], 5], 0]],
   ['At any mid, at least ONE half (lo..mid or mid..hi) is normally sorted.', 'Check if the target lies inside the sorted half. If yes go there, otherwise go to the other half.', 'if a[lo] <= a[mid]: (left sorted) if a[lo] <= t < a[mid]: hi = mid−1 else lo = mid+1; else: (right sorted) if a[mid] < t <= a[hi]: lo = mid+1 else hi = mid−1.'],
   'Rotation breaks the order in only one place, so one side of mid is a clean sorted range. For a sorted range we can test "is the target inside?" with two comparisons and discard half as usual.',
   'O(log n) time, O(1) space.',
   'def search_rotated(a, t):\n    lo, hi = 0, len(a) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if a[mid] == t:\n            return mid\n        if a[lo] <= a[mid]:\n            if a[lo] <= t < a[mid]:\n                hi = mid - 1\n            else:\n                lo = mid + 1\n        else:\n            if a[mid] < t <= a[hi]:\n                lo = mid + 1\n            else:\n                hi = mid - 1\n    return -1',
   'function searchRotated(a, t) {\n  let lo = 0, hi = a.length - 1;\n  while (lo <= hi) {\n    const mid = (lo + hi) >> 1;\n    if (a[mid] === t) return mid;\n    if (a[lo] <= a[mid]) {\n      if (a[lo] <= t && t < a[mid]) hi = mid - 1; else lo = mid + 1;\n    } else {\n      if (a[mid] < t && t <= a[hi]) lo = mid + 1; else hi = mid - 1;\n    }\n  }\n  return -1;\n}',
   'static int searchRotated(int[] a, int t) {\n    int lo = 0, hi = a.length - 1;\n    while (lo <= hi) {\n        int mid = lo + (hi - lo) / 2;\n        if (a[mid] == t) return mid;\n        if (a[lo] <= a[mid]) {\n            if (a[lo] <= t && t < a[mid]) hi = mid - 1; else lo = mid + 1;\n        } else {\n            if (a[mid] < t && t <= a[hi]) lo = mid + 1; else hi = mid - 1;\n        }\n    }\n    return -1;\n}'),
 ]),
# ------------------------------------------------------------------ 8
PAT('bsa', 'Binary search on the answer', '🎯', 'Searching',
 'Sometimes you are not searching an array but a range of possible ANSWERS (a speed, a capacity, a size). If you can quickly check "does answer x work?" and the checks go fail, fail, …, pass, pass, binary search finds the smallest x that works.',
 'Guessing the smallest shoe size that fits: if 8 fits, every bigger size fits too, so you only need to try sizes in the lower half.',
 ['"minimum speed / capacity / days so that…"', '"maximise the minimum" or "minimise the maximum"', 'The answer is a number in a known range', 'A greedy "can we do it with x?" check is easy to write'],
 [('Search space', 'The range of candidate answers [lo, hi], not array indexes.'),
  ('Feasible(x)', 'A yes/no check: can the job be done with value x?'),
  ('Monotonic check', 'If x works, every larger x also works (or every smaller, depending on the problem).'),
  ('Ceil division', 'Rounding up: ceil(a / b) = (a + b − 1) // b for positive ints.')],
 ['Pick lo = smallest possible answer, hi = largest possible.', 'While lo < hi: mid = (lo + hi) // 2.', 'If feasible(mid): hi = mid (mid works, maybe smaller works too). Else lo = mid + 1.', 'Return lo.'],
 'O(log(range) × cost of one check).',
 [('Round up a / b', 'math.ceil(a / b)  or  (a + b - 1) // b', 'Math.ceil(a / b)', '(a + b - 1) / b'),
  ('Max of array', 'max(a)', 'Math.max(...a)', 'Arrays.stream(a).max().getAsInt()'),
  ('Sum of array', 'sum(a)', 'a.reduce((s, x) => s + x, 0)', 'Arrays.stream(a).sum()'),
  ('Search for smallest true', 'while lo < hi: … hi = mid / lo = mid + 1', 'while (lo < hi) { … }', 'while (lo < hi) { … }')],
 ('''def smallest_that_works(lo, hi):
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid          # mid works; try smaller
        else:
            lo = mid + 1      # too small
    return lo''',
  '''function smallestThatWorks(lo, hi) {
  while (lo < hi) {
    const mid = Math.floor((lo + hi) / 2);
    if (feasible(mid)) hi = mid;   // works; try smaller
    else lo = mid + 1;             // too small
  }
  return lo;
}''',
  '''static int smallestThatWorks(int lo, int hi) {
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (feasible(mid)) hi = mid;   // works; try smaller
        else lo = mid + 1;             // too small
    }
    return lo;
}'''),
 ['Wrong bounds: lo must be a value that could be the answer, hi must surely work.', 'Writing hi = mid − 1 when mid works: you may skip the answer.'],
 [
 Q('bsa1', 'Square tiles for a square room', 'Easy',
   'A tiler has x tiles and wants to lay the biggest possible square floor of k × k tiles without breaking any.',
   'Return the largest integer k with k × k ≤ x (integer square root). No built-in sqrt.',
   ['int'], 'int',
   [[[8], 2], [[4], 2], [[0], 0], [[1], 1], [[2147395599], 46339]],
   ['Search the answer k in [0, x]. k works if k × k ≤ x.', 'Here we want the LARGEST k that works, so keep the last k that passed.', 'lo, hi = 0, x; while lo <= hi: mid; if mid*mid <= x: ans = mid; lo = mid+1; else hi = mid−1.'],
   '"k × k ≤ x" is true for small k and false after some point, so binary search on k works. We remember the last passing mid. In Java use long so mid × mid does not overflow.',
   'O(log x) time, O(1) space.',
   'def tile_side(x):\n    lo, hi, ans = 0, x, 0\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if mid * mid <= x:\n            ans = mid\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return ans',
   'function tileSide(x) {\n  let lo = 0, hi = x, ans = 0;\n  while (lo <= hi) {\n    const mid = Math.floor((lo + hi) / 2);\n    if (mid * mid <= x) { ans = mid; lo = mid + 1; }\n    else hi = mid - 1;\n  }\n  return ans;\n}',
   'static int tileSide(int x) {\n    long lo = 0, hi = x, ans = 0;\n    while (lo <= hi) {\n        long mid = (lo + hi) / 2;\n        if (mid * mid <= x) { ans = mid; lo = mid + 1; }\n        else hi = mid - 1;\n    }\n    return (int) ans;\n}'),
 Q('bsa2', 'Gargey\'s banana speed', 'Medium',
   'Gargey has piles of bananas and h hours before the guard returns. Each hour he picks one pile and eats up to k bananas from it (if the pile has fewer, he finishes it and waits). He wants to eat slowly but finish in time.',
   'Return the minimum integer speed k (bananas per hour) so that all piles are finished within h hours.',
   ['int[]', 'int'], 'int',
   [[[[3, 6, 7, 11], 8], 4], [[[30, 11, 23, 4, 20], 5], 30], [[[30, 11, 23, 4, 20], 6], 23], [[[1, 1, 1], 3], 1]],
   ['The answer is a speed between 1 and max(piles). Faster always works if slower works.', 'Check(k): hours = sum of ceil(pile / k). It works if hours ≤ h.', 'lo, hi = 1, max(piles); while lo < hi: mid; if hours(mid) <= h: hi = mid else lo = mid+1.'],
   'Speed max(piles) always finishes in n ≤ h hours, and higher speeds never take longer. That monotonic yes/no makes binary search on k valid. Each check is one O(n) pass.',
   'O(n log max) time, O(1) space.',
   'def banana_speed(piles, h):\n    lo, hi = 1, max(piles)\n    while lo < hi:\n        k = (lo + hi) // 2\n        hours = sum((p + k - 1) // k for p in piles)\n        if hours <= h:\n            hi = k\n        else:\n            lo = k + 1\n    return lo',
   'function bananaSpeed(piles, h) {\n  let lo = 1, hi = Math.max(...piles);\n  while (lo < hi) {\n    const k = Math.floor((lo + hi) / 2);\n    let hours = 0;\n    for (const p of piles) hours += Math.ceil(p / k);\n    if (hours <= h) hi = k;\n    else lo = k + 1;\n  }\n  return lo;\n}',
   'static int bananaSpeed(int[] piles, int h) {\n    int lo = 1, hi = 0;\n    for (int p : piles) hi = Math.max(hi, p);\n    while (lo < hi) {\n        int k = lo + (hi - lo) / 2;\n        long hours = 0;\n        for (int p : piles) hours += (p + k - 1) / k;\n        if (hours <= h) hi = k;\n        else lo = k + 1;\n    }\n    return lo;\n}'),
 Q('bsa3', 'Smallest truck for the week', 'Medium',
   'A courier must ship packages in the given order within d days. Each day the truck is loaded with the next packages until adding one more would exceed its capacity.',
   'Return the minimum truck capacity that ships all packages (in order) within d days.',
   ['int[]', 'int'], 'int',
   [[[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5], 15], [[[3, 2, 2, 4, 1, 4], 3], 6], [[[1, 2, 3, 1, 1], 4], 3], [[[10], 1], 10]],
   ['Capacity is between max(weights) (must fit the heaviest) and sum(weights) (one day).', 'Check(cap): greedily fill each day; count the days needed.', 'days = 1, load = 0; for w: if load + w > cap: days += 1; load = 0; load += w. Works if days ≤ d.'],
   'A bigger truck never needs more days, so feasibility is monotonic in capacity. The greedy fill is the best way to load for a fixed capacity, so it is a correct check.',
   'O(n log(sum)) time, O(1) space.',
   'def truck_capacity(weights, d):\n    lo, hi = max(weights), sum(weights)\n    while lo < hi:\n        cap = (lo + hi) // 2\n        days, load = 1, 0\n        for w in weights:\n            if load + w > cap:\n                days += 1\n                load = 0\n            load += w\n        if days <= d:\n            hi = cap\n        else:\n            lo = cap + 1\n    return lo',
   'function truckCapacity(weights, d) {\n  let lo = Math.max(...weights), hi = weights.reduce((s, x) => s + x, 0);\n  while (lo < hi) {\n    const cap = Math.floor((lo + hi) / 2);\n    let days = 1, load = 0;\n    for (const w of weights) {\n      if (load + w > cap) { days++; load = 0; }\n      load += w;\n    }\n    if (days <= d) hi = cap;\n    else lo = cap + 1;\n  }\n  return lo;\n}',
   'static int truckCapacity(int[] weights, int d) {\n    int lo = 0, hi = 0;\n    for (int w : weights) { lo = Math.max(lo, w); hi += w; }\n    while (lo < hi) {\n        int cap = lo + (hi - lo) / 2, days = 1, load = 0;\n        for (int w : weights) {\n            if (load + w > cap) { days++; load = 0; }\n            load += w;\n        }\n        if (days <= d) hi = cap;\n        else lo = cap + 1;\n    }\n    return lo;\n}'),
 Q('bsa4', 'Split chapters among k writers', 'Hard',
   'A textbook has chapters with page counts, in order. k writers each take a run of consecutive chapters. The book is ready when the busiest writer finishes, so you want the busiest writer to have as few pages as possible.',
   'Split the array into k non-empty contiguous parts; return the minimum possible largest part sum.',
   ['int[]', 'int'], 'int',
   [[[[7, 2, 5, 10, 8], 2], 18], [[[1, 2, 3, 4, 5], 2], 9], [[[1, 4, 4], 3], 4], [[[5, 5, 5], 1], 15]],
   ['"Minimise the maximum" → binary search on that maximum.', 'Check(limit): greedily give chapters to a writer until the next one would exceed the limit; count writers.', 'Same as the truck problem: lo = max(a), hi = sum(a); feasible if writers needed ≤ k.'],
   'If the busiest writer may have "limit" pages, greedy packing uses the fewest writers. A larger limit never needs more writers, so binary search finds the smallest limit with ≤ k writers. It is the truck problem in disguise.',
   'O(n log(sum)) time, O(1) space.',
   'def min_busiest(pages, k):\n    lo, hi = max(pages), sum(pages)\n    while lo < hi:\n        limit = (lo + hi) // 2\n        writers, cur = 1, 0\n        for p in pages:\n            if cur + p > limit:\n                writers += 1\n                cur = 0\n            cur += p\n        if writers <= k:\n            hi = limit\n        else:\n            lo = limit + 1\n    return lo',
   'function minBusiest(pages, k) {\n  let lo = Math.max(...pages), hi = pages.reduce((s, x) => s + x, 0);\n  while (lo < hi) {\n    const limit = Math.floor((lo + hi) / 2);\n    let writers = 1, cur = 0;\n    for (const p of pages) {\n      if (cur + p > limit) { writers++; cur = 0; }\n      cur += p;\n    }\n    if (writers <= k) hi = limit;\n    else lo = limit + 1;\n  }\n  return lo;\n}',
   'static int minBusiest(int[] pages, int k) {\n    int lo = 0, hi = 0;\n    for (int p : pages) { lo = Math.max(lo, p); hi += p; }\n    while (lo < hi) {\n        int limit = lo + (hi - lo) / 2, writers = 1, cur = 0;\n        for (int p : pages) {\n            if (cur + p > limit) { writers++; cur = 0; }\n            cur += p;\n        }\n        if (writers <= k) hi = limit;\n        else lo = limit + 1;\n    }\n    return lo;\n}'),
 ]),
# ------------------------------------------------------------------ 9
PAT('mi', 'Merge intervals', '📅', 'Arrays & strings',
 'Problems about time slots, ranges or bookings. Sort the intervals by start time; then any overlap is only with the previous interval, so one left-to-right pass can merge, insert or count.',
 'Combining a messy calendar: lay meetings in order of start time and join any meeting that starts before the previous one ends.',
 ['"intervals", "meetings", "bookings", "time slots", "ranges"', '"overlap", "merge", "conflict", "free time"', '"minimum rooms / platforms / servers needed"'],
 [('Interval', 'A pair [start, end].'),
  ('Overlap', 'Two intervals overlap when the next start ≤ the current end.'),
  ('Sort by start', 'After sorting, overlaps can only happen between neighbours in the merged list.'),
  ('Sweep line', 'Walk through all start and end events in time order, counting what is "open".')],
 ['Sort by start.', 'Put the first interval in the result.', 'For each next interval: if it starts ≤ last.end, extend last.end = max(last.end, end); else append it.'],
 'O(n log n) for the sort, O(n) for the pass.',
 [('Sort by first value', 'iv.sort(key=lambda x: x[0])', 'iv.sort((a, b) => a[0] - b[0]);', 'Arrays.sort(iv, (a, b) -> Integer.compare(a[0], b[0]));'),
  ('Last item of a list', 'out[-1]', 'out[out.length - 1]', 'out.get(out.size() - 1)'),
  ('List of int[] → int[][]', 'list is fine', 'array is fine', 'out.toArray(new int[0][])'),
  ('Unpack a pair', 's, e = iv[i]', 'const [s, e] = iv[i];', 'int s = iv[i][0], e = iv[i][1];')],
 ('''def merge(iv):
    iv.sort(key=lambda x: x[0])
    out = [iv[0][:]]
    for s, e in iv[1:]:
        if s <= out[-1][1]:                  # overlaps the last one
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out''',
  '''function merge(iv) {
  iv.sort((a, b) => a[0] - b[0]);
  const out = [[...iv[0]]];
  for (const [s, e] of iv.slice(1)) {
    const last = out[out.length - 1];
    if (s <= last[1]) last[1] = Math.max(last[1], e);   // overlap
    else out.push([s, e]);
  }
  return out;
}''',
  '''static int[][] merge(int[][] iv) {
    Arrays.sort(iv, (a, b) -> Integer.compare(a[0], b[0]));
    List<int[]> out = new ArrayList<>();
    for (int[] cur : iv) {
        if (!out.isEmpty() && cur[0] <= out.get(out.size() - 1)[1])
            out.get(out.size() - 1)[1] = Math.max(out.get(out.size() - 1)[1], cur[1]);
        else out.add(new int[]{cur[0], cur[1]});
    }
    return out.toArray(new int[0][]);
}'''),
 ['Forgetting max() when extending: [1, 10] then [2, 3] must stay [1, 10].', 'Not sorting first.'],
 [
 Q('mi1', 'Clean up the meeting calendar', 'Medium',
   'Your calendar export has overlapping meetings like [9, 11] and [10, 12]. You want to show busy blocks instead.',
   'Merge all overlapping intervals and return them sorted by start. Touching intervals ([1, 4] and [4, 5]) also merge.',
   ['int[][]'], 'int[][]',
   [[[[[1, 3], [2, 6], [8, 10], [15, 18]]], [[1, 6], [8, 10], [15, 18]]], [[[[1, 4], [4, 5]]], [[1, 5]]], [[[[1, 10], [2, 3], [4, 5]]], [[1, 10]]], [[[[5, 6], [1, 2]]], [[1, 2], [5, 6]]]],
   ['Sort by start time first.', 'Compare each meeting only with the last busy block.', 'if s <= last.end: last.end = max(last.end, e) else append.'],
   'After sorting, a meeting can only overlap the most recent block, because every earlier block ended before that one began. The max() keeps a long block from being shortened by a short meeting inside it.',
   'O(n log n) time, O(n) space.',
   'def busy_blocks(iv):\n    iv = sorted(iv, key=lambda x: x[0])\n    out = []\n    for s, e in iv:\n        if out and s <= out[-1][1]:\n            out[-1][1] = max(out[-1][1], e)\n        else:\n            out.append([s, e])\n    return out',
   'function busyBlocks(iv) {\n  iv = [...iv].sort((a, b) => a[0] - b[0]);\n  const out = [];\n  for (const [s, e] of iv) {\n    if (out.length && s <= out[out.length - 1][1]) out[out.length - 1][1] = Math.max(out[out.length - 1][1], e);\n    else out.push([s, e]);\n  }\n  return out;\n}',
   'static int[][] busyBlocks(int[][] iv) {\n    Arrays.sort(iv, (a, b) -> Integer.compare(a[0], b[0]));\n    List<int[]> out = new ArrayList<>();\n    for (int[] c : iv) {\n        if (!out.isEmpty() && c[0] <= out.get(out.size() - 1)[1])\n            out.get(out.size() - 1)[1] = Math.max(out.get(out.size() - 1)[1], c[1]);\n        else out.add(new int[]{c[0], c[1]});\n    }\n    return out.toArray(new int[0][]);\n}'),
 Q('mi2', 'Squeeze in a new booking', 'Medium',
   'A turf ground has bookings sorted by start and not overlapping. A new booking arrives; if it overlaps existing ones they become one long booking.',
   'Insert newIv into the sorted, non-overlapping list, merging where needed. Return the new list.',
   ['int[][]', 'int[]'], 'int[][]',
   [[[[[1, 3], [6, 9]], [2, 5]], [[1, 5], [6, 9]]], [[[[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]], [[1, 2], [3, 10], [12, 16]]], [[[], [5, 7]], [[5, 7]]], [[[[1, 5]], [6, 8]], [[1, 5], [6, 8]]]],
   ['Three phases: bookings that end before the new one starts, bookings that overlap it, and the rest.', 'While overlapping, grow the new booking: start = min, end = max.', 'add all with end < ns; merge all with start <= ne; add merged; add the rest.'],
   'Because the list is already sorted and clean, we do not need to sort. Everything before the overlap is copied, the overlapping ones fold into one interval, and the remainder is copied.',
   'O(n) time, O(n) space.',
   'def add_booking(iv, new):\n    out, i, n = [], 0, len(iv)\n    s, e = new\n    while i < n and iv[i][1] < s:\n        out.append(iv[i]); i += 1\n    while i < n and iv[i][0] <= e:\n        s = min(s, iv[i][0])\n        e = max(e, iv[i][1])\n        i += 1\n    out.append([s, e])\n    out.extend(iv[i:])\n    return out',
   'function addBooking(iv, nw) {\n  const out = [];\n  let i = 0, [s, e] = nw;\n  while (i < iv.length && iv[i][1] < s) out.push(iv[i++]);\n  while (i < iv.length && iv[i][0] <= e) {\n    s = Math.min(s, iv[i][0]);\n    e = Math.max(e, iv[i][1]);\n    i++;\n  }\n  out.push([s, e]);\n  while (i < iv.length) out.push(iv[i++]);\n  return out;\n}',
   'static int[][] addBooking(int[][] iv, int[] nw) {\n    List<int[]> out = new ArrayList<>();\n    int i = 0, s = nw[0], e = nw[1];\n    while (i < iv.length && iv[i][1] < s) out.add(iv[i++]);\n    while (i < iv.length && iv[i][0] <= e) {\n        s = Math.min(s, iv[i][0]);\n        e = Math.max(e, iv[i][1]);\n        i++;\n    }\n    out.add(new int[]{s, e});\n    while (i < iv.length) out.add(iv[i++]);\n    return out.toArray(new int[0][]);\n}'),
 Q('mi3', 'Can you attend every lecture?', 'Easy',
   'Your timetable lists lectures as [start, end). One lecture may end at 10 and the next start at 10; that is fine. You want to know if any two clash.',
   'Return true if no two intervals overlap (end == next start is allowed).',
   ['int[][]'], 'boolean',
   [[[[[0, 30], [5, 10], [15, 20]]], False], [[[[7, 10], [2, 4]]], True], [[[]], True], [[[[1, 5], [5, 8]]], True]],
   ['Sort by start; any clash must be between neighbours.', 'A clash is next.start < previous.end.', 'sort; for i in 1..n−1: if iv[i][0] < iv[i−1][1]: return False; return True.'],
   'After sorting by start, if lecture i does not clash with lecture i−1, it cannot clash with any earlier one either, since those ended even earlier.',
   'O(n log n) time, O(1) extra space.',
   'def can_attend(iv):\n    iv = sorted(iv)\n    for i in range(1, len(iv)):\n        if iv[i][0] < iv[i - 1][1]:\n            return False\n    return True',
   'function canAttend(iv) {\n  iv = [...iv].sort((a, b) => a[0] - b[0]);\n  for (let i = 1; i < iv.length; i++) if (iv[i][0] < iv[i - 1][1]) return false;\n  return true;\n}',
   'static boolean canAttend(int[][] iv) {\n    Arrays.sort(iv, (a, b) -> Integer.compare(a[0], b[0]));\n    for (int i = 1; i < iv.length; i++) if (iv[i][0] < iv[i - 1][1]) return false;\n    return true;\n}'),
 Q('mi4', 'How many meeting rooms?', 'Medium',
   'An office manager has all of tomorrow\'s meetings as [start, end). Rooms are freed exactly at the end time. How many rooms must be booked?',
   'Return the minimum number of rooms so that no two meetings in the same room overlap.',
   ['int[][]'], 'int',
   [[[[[0, 30], [5, 10], [15, 20]]], 2], [[[[7, 10], [2, 4]]], 1], [[[[1, 5], [5, 8], [2, 6], [3, 9]]], 3], [[[]], 0]],
   ['Rooms needed = the most meetings happening at the same moment.', 'Sort starts and ends separately; sweep through starts, freeing rooms whose meetings ended.', 'i over starts, j over ends: if start[i] >= end[j]: j++ (a room frees) else rooms++. Answer = rooms.'],
   'Think of time as a line: each start opens a room, each end frees one. Walking through the sorted starts, any meeting that ended by now has freed its room, so we only add a new room when none has freed up.',
   'O(n log n) time, O(n) space.',
   'def rooms_needed(iv):\n    starts = sorted(s for s, e in iv)\n    ends = sorted(e for s, e in iv)\n    rooms = j = 0\n    for s in starts:\n        if s >= ends[j]:\n            j += 1          # reuse a freed room\n        else:\n            rooms += 1\n    return rooms',
   'function roomsNeeded(iv) {\n  const starts = iv.map(x => x[0]).sort((a, b) => a - b);\n  const ends = iv.map(x => x[1]).sort((a, b) => a - b);\n  let rooms = 0, j = 0;\n  for (const s of starts) {\n    if (s >= ends[j]) j++;\n    else rooms++;\n  }\n  return rooms;\n}',
   'static int roomsNeeded(int[][] iv) {\n    int n = iv.length;\n    int[] st = new int[n], en = new int[n];\n    for (int i = 0; i < n; i++) { st[i] = iv[i][0]; en[i] = iv[i][1]; }\n    Arrays.sort(st);\n    Arrays.sort(en);\n    int rooms = 0, j = 0;\n    for (int s : st) {\n        if (s >= en[j]) j++;\n        else rooms++;\n    }\n    return rooms;\n}'),
 ]),
# ------------------------------------------------------------------ 10
PAT('cy', 'Cyclic sort (index as a home)', '🏠', 'Arrays & strings',
 'When the values are numbers in a known range like 1..n or 0..n, every value has a "home" index (value v lives at index v − 1). Put each number in its home by swapping. After that, any index whose value is wrong reveals a missing or duplicate number, with O(1) extra space.',
 'Hostel keys numbered 1..n: hang each key on its own numbered hook. Empty hooks are the missing keys; a key with no free hook is a duplicate.',
 ['Numbers in range 1..n or 0..n', '"missing number", "duplicate number", "first missing positive"', '"O(n) time and O(1) extra space"'],
 [('Home index', 'Where a value belongs: v − 1 for range 1..n.'),
  ('Swap into place', 'Swap a[i] with a[a[i] − 1] until a[i] is home or can not move.'),
  ('XOR trick', 'x ^ x = 0 and x ^ 0 = x, so XOR of all indexes and values leaves the missing one.'),
  ('Gauss sum', '0 + 1 + … + n = n(n + 1) / 2.')],
 ['i = 0. While i < n: let home = a[i] − 1.', 'If a[i] is in range and a[home] != a[i]: swap them (do not move i).', 'Else i += 1.', 'Finally scan: index i with a[i] != i + 1 tells you what is missing.'],
 'O(n) time (each swap puts one number home for good), O(1) space.',
 [('Swap a[i] and a[j]', 'a[i], a[j] = a[j], a[i]', '[a[i], a[j]] = [a[j], a[i]];', 'int t = a[i]; a[i] = a[j]; a[j] = t;'),
  ('XOR', 'x ^ y', 'x ^ y', 'x ^ y'),
  ('Sum 0..n', 'n * (n + 1) // 2', 'n * (n + 1) / 2', 'n * (n + 1) / 2'),
  ('Empty list', 'out = []', 'const out = [];', 'List<Integer> out = new ArrayList<>();')],
 ('''def cyclic_sort(a):              # values 1..n
    i = 0
    while i < len(a):
        home = a[i] - 1
        if 0 <= home < len(a) and a[home] != a[i]:
            a[i], a[home] = a[home], a[i]   # send a[i] home
        else:
            i += 1
    return a''',
  '''function cyclicSort(a) {            // values 1..n
  let i = 0;
  while (i < a.length) {
    const home = a[i] - 1;
    if (home >= 0 && home < a.length && a[home] !== a[i]) [a[i], a[home]] = [a[home], a[i]];
    else i++;
  }
  return a;
}''',
  '''static int[] cyclicSort(int[] a) {   // values 1..n
    int i = 0;
    while (i < a.length) {
        int home = a[i] - 1;
        if (home >= 0 && home < a.length && a[home] != a[i]) {
            int t = a[i]; a[i] = a[home]; a[home] = t;
        } else i++;
    }
    return a;
}'''),
 ['Incrementing i after a swap: the number swapped in has not been placed yet.', 'Swapping when a[home] already equals a[i] (duplicates) → infinite loop.'],
 [
 Q('cy1', 'The missing ticket', 'Easy',
   'A raffle printed tickets 0 to n. Exactly one ticket was lost and the other n are in a box in random order.',
   'Given n distinct numbers from 0..n, return the one missing number. O(1) extra space.',
   ['int[]'], 'int',
   [[[[3, 0, 1]], 2], [[[0, 1]], 2], [[[9, 6, 4, 2, 3, 5, 7, 0, 1]], 8], [[[1]], 0]],
   ['You know what the full set 0..n should add up to.', 'Expected sum − actual sum = the missing number. (XOR works too and never overflows.)', 'n = len(a); return n*(n+1)//2 − sum(a).'],
   'The numbers 0..n add up to n(n+1)/2. Exactly one is missing, so the difference between that and the real sum is the missing ticket. One pass, two variables.',
   'O(n) time, O(1) space.',
   'def missing_ticket(a):\n    n = len(a)\n    return n * (n + 1) // 2 - sum(a)',
   'function missingTicket(a) {\n  const n = a.length;\n  return n * (n + 1) / 2 - a.reduce((s, x) => s + x, 0);\n}',
   'static int missingTicket(int[] a) {\n    int n = a.length, x = n;\n    for (int i = 0; i < n; i++) x ^= i ^ a[i];   // XOR never overflows\n    return x;\n}'),
 Q('cy2', 'Absent roll numbers', 'Easy',
   'A class has roll numbers 1..n. The attendance list has n entries, but some students scanned twice, so some roll numbers are missing.',
   'Values are in 1..n (length n). Return all numbers in 1..n that do not appear, in increasing order.',
   ['int[]'], 'List<Integer>',
   [[[[4, 3, 2, 7, 8, 2, 3, 1]], [5, 6]], [[[1, 1]], [2]], [[[1, 2, 3]], []], [[[2, 2, 2]], [1, 3]]],
   ['Put every value at its home index v − 1 by swapping.', 'Skip the swap if the home already holds that value (a duplicate).', 'After cyclic sort, every i with a[i] != i+1 means i+1 is absent.'],
   'Cyclic sort places each present number at index v − 1. Duplicates have nowhere to go and sit in the slots of missing numbers. A final scan finds those slots.',
   'O(n) time, O(1) extra space (besides the output).',
   'def absent_rolls(a):\n    i = 0\n    while i < len(a):\n        home = a[i] - 1\n        if a[home] != a[i]:\n            a[i], a[home] = a[home], a[i]\n        else:\n            i += 1\n    return [i + 1 for i in range(len(a)) if a[i] != i + 1]',
   'function absentRolls(a) {\n  let i = 0;\n  while (i < a.length) {\n    const home = a[i] - 1;\n    if (a[home] !== a[i]) [a[i], a[home]] = [a[home], a[i]];\n    else i++;\n  }\n  const out = [];\n  for (let j = 0; j < a.length; j++) if (a[j] !== j + 1) out.push(j + 1);\n  return out;\n}',
   'static List<Integer> absentRolls(int[] a) {\n    int i = 0;\n    while (i < a.length) {\n        int home = a[i] - 1;\n        if (a[home] != a[i]) { int t = a[i]; a[i] = a[home]; a[home] = t; }\n        else i++;\n    }\n    List<Integer> out = new ArrayList<>();\n    for (int j = 0; j < a.length; j++) if (a[j] != j + 1) out.add(j + 1);\n    return out;\n}'),
 Q('cy3', 'The duplicated token', 'Medium',
   'A canteen hands out tokens 1..n, but the machine printed n + 1 tokens, so exactly one number appears more than once (maybe several times).',
   'Array of length n + 1 with values in 1..n. Return the repeated number.',
   ['int[]'], 'int',
   [[[[1, 3, 4, 2, 2]], 2], [[[3, 1, 3, 4, 2]], 3], [[[1, 1]], 1], [[[2, 2, 2, 2]], 2]],
   ['Try to send each value home (index v − 1).', 'When the home already holds the same value, that value is the duplicate.', 'while True style: home = a[i]−1; if a[home] == a[i] and home != i: return a[i]; swap or move i.'],
   'With n + 1 tokens and only n homes, some token finds its home already occupied by an equal token. Cyclic sort detects that moment directly. (Another famous solution uses Floyd\'s cycle detection without changing the array.)',
   'O(n) time, O(1) space.',
   'def duplicate_token(a):\n    i = 0\n    while i < len(a):\n        home = a[i] - 1\n        if home != i:\n            if a[home] == a[i]:\n                return a[i]\n            a[i], a[home] = a[home], a[i]\n        else:\n            i += 1\n    return -1',
   'function duplicateToken(a) {\n  let i = 0;\n  while (i < a.length) {\n    const home = a[i] - 1;\n    if (home !== i) {\n      if (a[home] === a[i]) return a[i];\n      [a[i], a[home]] = [a[home], a[i]];\n    } else i++;\n  }\n  return -1;\n}',
   'static int duplicateToken(int[] a) {\n    int i = 0;\n    while (i < a.length) {\n        int home = a[i] - 1;\n        if (home != i) {\n            if (a[home] == a[i]) return a[i];\n            int t = a[i]; a[i] = a[home]; a[home] = t;\n        } else i++;\n    }\n    return -1;\n}'),
 Q('cy4', 'First free locker number', 'Hard',
   'A gym\'s system has a messy list of locker numbers already taken (it even contains junk like 0 and negatives). A new member should get the smallest positive number that is free.',
   'Return the smallest positive integer not in the array, in O(n) time and O(1) extra space.',
   ['int[]'], 'int',
   [[[[1, 2, 0]], 3], [[[3, 4, -1, 1]], 2], [[[7, 8, 9, 11, 12]], 1], [[[1]], 2], [[[2, 1]], 3]],
   ['The answer is in 1..n+1. Only values 1..n matter; ignore the rest.', 'Cyclic sort values in 1..n to their home; skip junk and duplicates.', 'Then the first index i with a[i] != i+1 gives i+1; if none, n+1.'],
   'With n slots, if every number 1..n is present the answer is n + 1; otherwise the first gap is the answer. Cyclic sort puts the useful numbers home, and a scan finds the first empty home.',
   'O(n) time, O(1) space.',
   'def first_free(a):\n    n, i = len(a), 0\n    while i < n:\n        home = a[i] - 1\n        if 0 <= home < n and a[home] != a[i]:\n            a[i], a[home] = a[home], a[i]\n        else:\n            i += 1\n    for i in range(n):\n        if a[i] != i + 1:\n            return i + 1\n    return n + 1',
   'function firstFree(a) {\n  const n = a.length;\n  let i = 0;\n  while (i < n) {\n    const home = a[i] - 1;\n    if (home >= 0 && home < n && a[home] !== a[i]) [a[i], a[home]] = [a[home], a[i]];\n    else i++;\n  }\n  for (let j = 0; j < n; j++) if (a[j] !== j + 1) return j + 1;\n  return n + 1;\n}',
   'static int firstFree(int[] a) {\n    int n = a.length, i = 0;\n    while (i < n) {\n        int home = a[i] - 1;\n        if (home >= 0 && home < n && a[home] != a[i]) { int t = a[i]; a[i] = a[home]; a[home] = t; }\n        else i++;\n    }\n    for (int j = 0; j < n; j++) if (a[j] != j + 1) return j + 1;\n    return n + 1;\n}'),
 ]),
]
