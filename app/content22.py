"""Deep dives and levels 2–9 for Tarot Trials 7–12 (v1.25), with C++ and Java versions of every code level."""
from content16 import M, MS, O, C
from langkit import cpp, cmain, java, code
from levels import level, deep

# ======================================================================================================
# tr7 brackets
deep('tr7_emperor', M('🔬 Deep dive: your compiler checks brackets with the same Emperor card. What else in a compiler or browser runs on a stack?',
    ['Parsing nested expressions (like the shunting-yard algorithm), matching HTML/XML tags, and the call stack itself', 'Nothing else', 'Only sorting', 'Only hashing'], 0,
    'Anything nested ("last opened, first closed") is a stack problem: undo, recursion, nested JSON, tags.'))
deep('tr7_fool', M('🔬 Deep dive: each replace in Java or Python builds a brand-new string. Why does that matter here?',
    ['Every pass allocates and copies O(n) characters, so the O(n²) shows up as both time AND garbage memory', 'It doesn\'t matter: strings are free', 'replace changes the string in place', 'It makes the algorithm O(log n)'], 0,
    'C++ strings are mutable, but our erase_all still builds a new string each pass. Algorithms that allocate inside loops pay for it.'))
deep('tr7_devil', M('🔬 Deep dive: when is the Devil\'s counter actually the RIGHT tool?',
    ['When there is only ONE kind of bracket: then it is correct and needs only O(1) memory, even for a huge stream', 'Never', 'When there are three kinds of brackets', 'When the string is short'], 0,
    'Every cursed card has a universe where it rules. Knowing the precondition is the skill.'))
level('tr7', 2, 'universe', 'The One-Bracket Ocean', 'A 10 GB log file contains only ( and ). It is streamed byte by byte, and you have kilobytes of memory.',
      M('Which card rules this universe?', ['XV · The Devil: with one bracket type the counter is correct, and it is O(1) memory', 'IV · The Emperor: a stack of up to 10 GB', '0 · The Fool: load it all and replace', 'Sort the brackets'], 0,
        'The cursed card is the hero here. A stack would only hold "(" characters, so its size IS the counter.'))
level('tr7', 3, 'universe', 'The Editor Realm', 'You are building a code editor. After every keystroke, highlight the bracket that matches the one under the cursor.',
      M('Which card rules this universe?', ['IV · The Emperor, storing POSITIONS on the stack, so each ) learns exactly which ( it closes', 'XV · The Devil', '0 · The Fool', 'Binary search'], 0,
        'Pushing indexes instead of characters turns validation into matching, which is how editors pair brackets.'))
level('tr7', 4, 'universe', 'The Repair Realm', 'The talisman is broken. Find the MINIMUM number of seals to remove to make it valid.',
      M('Which card rules this universe?', ['IV · The Emperor (or its counter form): count closers with nothing to match, plus openers left over at the end', 'Try removing every subset', 'XV · The Devil, only checking the final depth', 'Sort the seals'], 0,
        'Every unmatched seal must go, and nothing else needs to. LeetCode 921 / 1249.'))
level('tr7', 5, 'edge', 'Edge-case Hell', 'Cursed talismans.',
      MS('Which inputs must a bracket validator handle? (Select all that apply.)', ['The empty string (valid)', 'Only closers: ")))"', 'Only openers: "((("', 'Wrong nesting: "([)]"', 'Odd length, which is automatically valid'], [0, 1, 2, 3],
         'Odd length is automatically INVALID. That is a cheap early exit, not a pass.'))
level('tr7', 6, 'variant', 'Variant: Minimum Repairs', 'Implement the Repair Realm for ( and ) only.',
      C('Count the bad closer', 'opens counts unmatched "(". A ")" with nothing to match is bad.',
        'def min_remove(s):\n    opens, bad = 0, 0\n    for ch in s:\n        if ch == "(":\n            opens += 1\n        elif opens > 0:\n            opens -= 1\n        else:\n            @@\n    return bad + opens\nprint(min_remove("())("), min_remove("(()"))',
        'Count one more bad closer.', 'bad += 1', [(r'^bad(\+=1|=bad\+1)$', 'bad += 1')],
        'Leftover opens also need removing, hence bad + opens. Output: 2 1.', wrong=['opens += 1', 'bad = 1']))
for lg in ('cpp', 'java'):
    fn = ('int min_remove(const string& s) {\n    int opens = 0, bad = 0;\n    for (char ch : s) {' if lg == 'cpp' else 'static int minRemove(String s) {\n    int opens = 0, bad = 0;\n    for (char ch : s.toCharArray()) {') + '''
        if (ch == '(') opens++;
        else if (opens > 0) opens--;
        else
            @@
    }
    return bad + opens;
}'''
    src = cpp(fn, cmain('printf("%d %d\\n", min_remove("())("), min_remove("(()"));')) if lg == 'cpp' else java(fn, 'System.out.println(minRemove("())(") + " " + minRemove("(()"));')
    code('tr7_l6_s1', lg, src, 'bad++;', [(r'^(bad\+\+|\+\+bad|bad\+=1);$', 'bad++;')], task='Count one more bad closer.', why='Output: 2 1.', alts=['bad += 1;'], wrong=['opens++;'])
level('tr7', 7, 'sanctum', 'Inner Sanctum: Two Kinds of Stack', 'The Emperor\'s stack and the program\'s call stack share a name. Are they the same?',
      M('What is a "stack overflow" error?', ['The program\'s CALL stack (one frame per active function call, with a fixed size of a few MB) ran out, usually from very deep recursion', 'Your std::stack, ArrayDeque or list got too big', 'Too many brackets', 'A website'], 0,
        'Your data-structure stack lives on the heap and can grow until memory runs out. The call stack is small and fixed, which is why deep recursion crashes first.'))
level('tr7', 8, 'interview', 'Interview Chamber', 'Interviewer: "With three bracket types, can you validate in O(1) extra memory?"',
      M('What is the honest answer?', ['"Not in one left-to-right pass: I must remember the ORDER of the open types, and a stack is exactly that memory, O(n) in the worst case. With one type, a counter is enough."', '"Yes: use three counters."', '"Yes: sort first."', '"No algorithm exists for this."'], 0,
        'Three counters fail on "([)]", just like the Devil. Explaining WHY an approach fails shows real understanding.'))
level('tr7', 9, 'boss', 'FINAL BOSS: The Seal Generator', 'Generate EVERY valid arrangement of n pairs of seals, using backtracking.',
      C('Close only when it is safe', 'You may add "(" while opened < n, and ")" only while it closes something.',
        'def gen(n):\n    out = []\n    def go(s, opened, closed):\n        if len(s) == 2 * n:\n            out.append(s)\n            return\n        if opened < n:\n            go(s + "(", opened + 1, closed)\n        @@\n            go(s + ")", opened, closed + 1)\n    go("", 0, 0)\n    return out\nprint(gen(3))',
        'Write the if line: a closer is allowed only while closed is less than opened.', 'if closed < opened:', [(r'^if (closed<opened|opened>closed):$', 'if closed < opened:')],
        'These two rules never build an invalid prefix, so no checking is needed afterwards. 5 results for n = 3 (the Catalan number).', alts=['if opened > closed:'], wrong=['if closed < n:']),
      M('How many valid arrangements are there for n pairs?', ['The n-th Catalan number: 1, 2, 5, 14, 42, … (it grows roughly like 4ⁿ)', 'n!', '2ⁿ', 'n²'], 0, 'Catalan numbers also count binary tree shapes and many other nested structures.'))
for lg in ('cpp', 'java'):
    if lg == 'cpp':
        src = cpp('''void go(int n, const string& s, int opened, int closed, vector<string>& out) {
    if ((int)s.size() == 2 * n) { out.push_back(s); return; }
    if (opened < n) go(n, s + "(", opened + 1, closed, out);
    @@
        go(n, s + ")", opened, closed + 1, out);
}''', cmain('''vector<string> out;
go(3, "", 0, 0, out);
for (auto& s : out) cout << s << " ";
cout << endl;'''))
    else:
        src = java('''static void go(int n, String s, int opened, int closed, List<String> out) {
    if (s.length() == 2 * n) { out.add(s); return; }
    if (opened < n) go(n, s + "(", opened + 1, closed, out);
    @@
        go(n, s + ")", opened, closed + 1, out);
}''', '''List<String> out = new ArrayList<>();
go(3, "", 0, 0, out);
System.out.println(out);''')
    code('tr7_l9_s1', lg, src, 'if (closed < opened)', [(r'^if\((closed<opened|opened>closed)\)$', 'if (closed < opened)')], task='Write the if line: a closer is allowed only while closed < opened (no braces).',
         alts=['if (opened > closed)'], wrong=['if (closed < n)'])

# ======================================================================================================
# tr8 stairs
deep('tr8_fool', M('🔬 Deep dive: the plain recursion makes about 2.4 lakh calls for 25 stairs. Roughly how fast does the call count grow per extra stair?',
    ['About ×1.618 per stair: the golden ratio φ, so the work is about φⁿ', 'Exactly ×2 per stair', '+1 per stair', '×10 per stair'], 0,
    'The calls follow the Fibonacci numbers themselves. 50 stairs would take about 4 × 10¹⁰ calls.'))
deep('tr8_magician', M('🔬 Deep dive: in Python, writing @functools.cache above the plain recursive function…',
    ['…turns it into the Magician automatically: it remembers results by their arguments', '…makes it a loop', '…does nothing for recursion', '…sorts the results'], 0,
    'C++ and Java have no built-in decorator, so you write the memo map yourself, as in this card. In Python, mind the recursion limit for large n.'))
deep('tr8_strength', MS('🔬 Deep dive: big numbers. ways(100) = 573147844013817084101. Which are true? (Select all that apply.)',
    ['It does NOT fit in a 64-bit long long / long (max ≈ 9.2 × 10¹⁸)', 'Python ints grow without limit, so Python just works', 'Java has BigInteger for this', 'C++ unsigned long long can hold it', 'Contest problems usually ask for the answer modulo 1,000,000,007'], [0, 1, 2, 4],
    'In C++ and Java the overflow is silent (and undefined behaviour for signed ints in C++). Taking "% MOD" at every step keeps numbers small.'))
deep('tr8_moon', M('🔬 Deep dive: can you do better than O(n) for this recurrence?',
    ['Yes: write it as a 2×2 matrix power and use fast exponentiation (square-and-multiply): O(log n) matrix multiplications', 'No, O(n) is optimal', 'Only with a GPU', 'Yes, with a hashmap'], 0,
    '[[1, 1], [1, 0]]ⁿ contains Fibonacci numbers. Fast exponentiation is also how RSA computes huge powers.'))
level('tr8', 2, 'universe', 'The Triple-Step Realm', 'Disciples may now climb 1, 2 OR 3 stairs per step.',
      M('Which card rules this universe?', ['VIII · Strength (or the Moon with three variables): dp[k] = dp[k−1] + dp[k−2] + dp[k−3]', 'The same Fibonacci table, unchanged', '0 · The Fool, unchanged', 'Sorting'], 0, 'DP cards adapt to the new rule: change the recurrence, keep the method.'))
level('tr8', 3, 'universe', 'The Cursed Stairs Realm', 'Some stairs are cursed: stepping on one is forbidden.',
      M('Which card rules this universe?', ['VIII · Strength: fill the table as usual, but set dp[cursed stair] = 0', 'XVIII · The Moon, unchanged', 'Matrix exponentiation, unchanged', 'Count all paths, then subtract'], 0,
        'A table can encode per-stair rules. The O(log n) matrix trick breaks when the rule changes from stair to stair.'))
level('tr8', 4, 'universe', 'The Infinite Mountain', 'n = 10¹⁸ stairs. Answer modulo 1,000,000,007.',
      M('Which card rules this universe?', ['A NEW card: matrix exponentiation, O(log n) ≈ 60 squarings', 'XVIII · The Moon: 10¹⁸ loop steps', 'VIII · Strength: a table of 10¹⁸ entries', 'I · The Magician'], 0, 'Even the O(n) loop would take about 30 years at 10⁹ steps per second.'))
level('tr8', 5, 'edge', 'Edge-case Hell', 'Trick staircases.',
      MS('Which cases must ways(n) handle? (Select all that apply.)', ['n = 0 (1 way: stand still)', 'n = 1', 'Large n overflowing fixed-size integers', 'Negative n (return 0 or reject it)', 'n = 2 has 3 ways'], [0, 1, 2, 3], 'n = 2 has 2 ways: 1+1 or 2.'))
level('tr8', 6, 'variant', 'Variant: The Toll Stairs', 'Each stair has a toll (cost[i]). Start on stair 0 or 1, climb 1 or 2 at a time, and reach the top (past the last stair) paying the minimum.',
      C('Slide the cheapest shadows', 'a and b are the cheapest totals for standing on the last two stairs.',
        'def min_cost(cost):\n    a, b = 0, 0\n    for c in cost:\n        @@\n    return min(a, b)\nprint(min_cost([10, 15, 20]), min_cost([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]))',
        'In one line: a becomes b, and b becomes c plus the smaller of a and b.', 'a, b = b, c + min(a, b)', [(r'^a,b=b,(c\+min\(a,b\)|min\(a,b\)\+c)$', 'a, b = b, c + min(a, b)')],
        'To stand on this stair, you came from one of the two before it, the cheaper one. Output: 15 6.', alts=['a, b = b, min(a, b) + c'], wrong=['a, b = b, c + max(a, b)']))
for lg in ('cpp', 'java'):
    if lg == 'cpp':
        src = cpp('''int min_cost(const vector<int>& cost) {
    int a = 0, b = 0;
    for (int c : cost) {
        @@
    }
    return min(a, b);
}''', cmain('printf("%d %d\\n", min_cost({10, 15, 20}), min_cost({1, 100, 1, 1, 1, 100, 1, 1, 100, 1}));'))
        sol, chk = 'int nb = c + min(a, b);\na = b;\nb = nb;', [(r'^(int|auto) (\w+)=(c\+min\(a,b\)|min\(a,b\)\+c);a=b;b=\2;$', 'int nb = c + min(a, b); then a = b; then b = nb;')]
    else:
        src = java('''static int minCost(int[] cost) {
    int a = 0, b = 0;
    for (int c : cost) {
        @@
    }
    return Math.min(a, b);
}''', 'System.out.println(minCost(new int[]{10, 15, 20}) + " " + minCost(new int[]{1, 100, 1, 1, 1, 100, 1, 1, 100, 1}));')
        sol, chk = 'int nb = c + Math.min(a, b);\na = b;\nb = nb;', [(r'^(int|var) (\w+)=(c\+math\.min\(a,b\)|math\.min\(a,b\)\+c);a=b;b=\2;$', 'int nb = c + Math.min(a, b); then a = b; then b = nb;')]
    code('tr8_l6_s1', lg, src, sol, chk, task='Three statements: compute the new b (c plus the cheaper of a and b) into nb, then a = b, then b = nb.', why='Output: 15 6.', wrong=['a = b;\nb = c + (a < b ? a : b);'])
level('tr8', 7, 'sanctum', 'Inner Sanctum: Top-down or Bottom-up?', 'The Magician and Strength argue about whose DP is better.',
      MS('Which statements are true? (Select all that apply.)', ['Top-down (memo) only solves the subproblems that are actually needed', 'Bottom-up (table) avoids recursion overhead and stack limits', 'Both are O(n) for the stairs', 'Memoisation always uses less memory', 'Bottom-up needs an order in which every dependency is computed first'], [0, 1, 2, 4],
         'Top-down is easier to write from the recurrence. Bottom-up is easier to space-optimise (the Moon).'))
level('tr8', 8, 'interview', 'Interview Chamber', 'Interviewer: "How did you know this was a dynamic programming problem?"',
      M('What is the textbook answer?', ['"Overlapping subproblems (the same stairs come up again and again) and optimal substructure (the answer for n is built from answers for smaller n)."', '"It had numbers in it."', '"It is recursive."', '"The input was sorted."'], 0, 'Say both properties, then name the state (stair k) and the transition (from k − 1 and k − 2).'))
level('tr8', 9, 'boss', 'FINAL BOSS: The Coin Demon', 'Count the ways to pay exactly 5 spirit coins using coins worth 1, 2 and 5 (order does not matter).',
      C('Add the ways through coin c', 'dp[x] = number of ways to pay x. Loop over coins outside, amounts inside.',
        'def coin_ways(coins, amount):\n    dp = [1] + [0] * amount\n    for c in coins:\n        for x in range(c, amount + 1):\n            @@\n    return dp[amount]\nprint(coin_ways([1, 2, 5], 5))',
        'Add the ways to pay x - c to dp[x].', 'dp[x] += dp[x - c]', [(r'^dp\[x\](\+=dp\[x-c\]|=dp\[x\]\+dp\[x-c\])$', 'dp[x] += dp[x - c]')],
        'Coins in the OUTER loop count combinations (1+2+2 once); swapping the loops would count orders (permutations). Output: 4.', wrong=['dp[x] = dp[x - c]', 'dp[x] += dp[x - 1]']),
      M('Why does the coin loop go OUTSIDE the amount loop?', ['So each combination is counted once, in coin order; amounts outside would count 1+2 and 2+1 as different', 'It is faster', 'Python requires it', 'It makes no difference'], 0, 'This loop-order detail is a favourite interview trap.'))
for lg in ('cpp', 'java'):
    if lg == 'cpp':
        src = cpp('''long long coin_ways(const vector<int>& coins, int amount) {
    vector<long long> dp(amount + 1, 0);
    dp[0] = 1;
    for (int c : coins)
        for (int x = c; x <= amount; x++)
            @@
    return dp[amount];
}''', cmain('printf("%lld\\n", coin_ways({1, 2, 5}, 5));'))
    else:
        src = java('''static long coinWays(int[] coins, int amount) {
    long[] dp = new long[amount + 1];
    dp[0] = 1;
    for (int c : coins)
        for (int x = c; x <= amount; x++)
            @@
    return dp[amount];
}''', 'System.out.println(coinWays(new int[]{1, 2, 5}, 5));')
    code('tr8_l9_s1', lg, src, 'dp[x] += dp[x - c];', [(r'^dp\[x\](\+=dp\[x-c\]|=dp\[x\]\+dp\[x-c\]);$', 'dp[x] += dp[x - c];')], task='Add the ways to pay x - c to dp[x].', why='Output: 4.', wrong=['dp[x] = dp[x - c];'])

# ======================================================================================================
# tr9 max subarray
deep('tr9_fool', M('🔬 Deep dive: without its running total, the Fool would re-add every stretch from scratch. What would that cost?',
    ['O(n³): n² stretches × up to n additions each', 'Still O(n²)', 'O(n)', 'O(n log n)'], 0, 'Reusing work from the previous step is the seed of every DP and prefix-sum idea.'))
deep('tr9_hierophant', M('🔬 Deep dive: what else are prefix sums famous for?',
    ['Answering "sum of nums[l..r]?" in O(1) after O(n) preparation, and in 2D for sums over rectangles in images and grids', 'Sorting', 'Hashing strings', 'Nothing else'], 0,
    'sum(l..r) = prefix[r + 1] − prefix[l]. The 2D version (summed-area tables) powers fast image blurs.'))
deep('tr9_wheel', M('🔬 Deep dive: Kadane is secretly DP. What does cur mean?',
    ['The best sum of a stretch that ENDS exactly at the current segment', 'The best sum seen anywhere so far', 'The sum of everything so far', 'The current index'], 0,
    'best is the maximum of cur over all positions. A tiny state with a tiny transition gives O(n) time and O(1) space.'))
level('tr9', 2, 'universe', 'The Circular Vein', 'The vein is a ring: the last segment touches the first.',
      M('Which card rules this universe?', ['X · Wheel of Fortune, twice: the answer is max(normal Kadane, total − minimum stretch), unless every value is negative', '0 · The Fool, on a doubled array', 'V · The Hierophant alone', 'Sorting'], 0,
        'A wrapping stretch is "everything except a middle stretch", so take away the smallest middle stretch. LeetCode 918.'))
level('tr9', 3, 'universe', 'The Question Flood', 'The vein never changes, but a million questions ask: "what is the sum from segment l to segment r?"',
      M('Which card rules this universe?', ['V · The Hierophant: prefix sums once, then every question costs O(1)', 'X · Wheel of Fortune per question', '0 · The Fool per question', 'A heap'], 0, 'Pre-compute once, answer forever.'))
level('tr9', 4, 'universe', 'The Treasure Map Realm', 'The Elder wants not only the best sum but WHERE the stretch begins and ends.',
      M('Which card rules this universe?', ['X · Wheel of Fortune, also remembering where the current stretch started and copying start and end whenever best improves', 'V · The Hierophant, impossible', 'Sorting', '0 · The Fool only'], 0, 'This is implemented in this trial\'s Variant level.'))
level('tr9', 5, 'edge', 'Edge-case Hell', 'Poisoned veins.',
      MS('Which inputs must a max-subarray function handle? (Select all that apply.)', ['All negative (answer = the largest single value)', 'A single segment', 'All zeros', 'Overflow of int sums in C++ or Java', 'The answer can never be negative'], [0, 1, 2, 3],
         'Starting best at 0 is the classic bug: it wrongly returns 0 for all-negative veins.'))
level('tr9', 6, 'variant', 'Variant: Mark the Treasure', 'Track where the best stretch starts and ends.',
      C('Start a fresh stretch here', 'Starting over at i is better than carrying the old stretch.',
        'def best_segment(nums):\n    cur, best, start, seg = nums[0], nums[0], 0, (0, 0)\n    for i in range(1, len(nums)):\n        if nums[i] > cur + nums[i]:\n            @@\n        else:\n            cur += nums[i]\n        if cur > best:\n            best, seg = cur, (start, i)\n    return best, seg\nprint(best_segment([-2, 1, -3, 4, -1, 2, 1, -5, 4]))',
        'In one line: set cur to nums[i] and start to i.', 'cur, start = nums[i], i', [(r'^cur,start=nums\[i\],i$', 'cur, start = nums[i], i')],
        'Output: (6, (3, 6)), the stretch [4, -1, 2, 1].', alts=[], wrong=['cur, start = cur + nums[i], i']))
for lg in ('cpp', 'java'):
    if lg == 'cpp':
        src = cpp('''void best_segment(const vector<int>& nums) {
    int cur = nums[0], best = nums[0], start = 0, from = 0, to = 0;
    for (int i = 1; i < (int)nums.size(); i++) {
        if (nums[i] > cur + nums[i]) {
            @@
        } else cur += nums[i];
        if (cur > best) { best = cur; from = start; to = i; }
    }
    printf("%d (%d, %d)\\n", best, from, to);
}''', cmain('best_segment({-2, 1, -3, 4, -1, 2, 1, -5, 4});'))
    else:
        src = java('''static void bestSegment(int[] nums) {
    int cur = nums[0], best = nums[0], start = 0, from = 0, to = 0;
    for (int i = 1; i < nums.length; i++) {
        if (nums[i] > cur + nums[i]) {
            @@
        } else cur += nums[i];
        if (cur > best) { best = cur; from = start; to = i; }
    }
    System.out.println(best + " (" + from + ", " + to + ")");
}''', 'bestSegment(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4});')
    code('tr9_l6_s1', lg, src, 'cur = nums[i];\nstart = i;', [(r'^(cur=nums\[i\];start=i;|start=i;cur=nums\[i\];)$', 'cur = nums[i]; start = i;')], task='Two statements: cur = nums[i]; and start = i;', why='Output: 6 (3, 6).',
         alts=['start = i;\ncur = nums[i];'], wrong=['cur += nums[i];\nstart = i;'])
level('tr9', 7, 'sanctum', 'Inner Sanctum: Window or Wheel?', 'A sliding window looks similar to Kadane. When does it work?',
      M('When can a simple sliding window (grow right, shrink left) find a best stretch?', ['When all values are non-negative, so a longer window never has a smaller sum and the window moves predictably', 'Always', 'Never', 'Only with negative numbers'], 0,
        'With negatives the window loses its monotonic behaviour, so you need Kadane or prefix sums. Sliding windows rule "subarray sum ≤ K with positive numbers" problems.'))
level('tr9', 8, 'interview', 'Interview Chamber', 'Interviewer: "Now find the maximum PRODUCT stretch."',
      M('Why does product need two trackers instead of one?', ['A negative times a negative becomes positive, so the SMALLEST product so far can suddenly become the largest; track both max and min', 'Products overflow', 'Kadane works unchanged', 'Products need sorting'], 0, 'This is this trial\'s Final Boss.'))
level('tr9', 9, 'boss', 'FINAL BOSS: The Product Hydra', 'Find the largest product of a contiguous stretch.',
      C('Update both heads at once', 'hi and lo are the largest and smallest products ending at the previous segment.',
        'def max_product(nums):\n    hi = lo = best = nums[0]\n    for x in nums[1:]:\n        @@\n        best = max(best, hi)\n    return best\nprint(max_product([2, 3, -2, 4]), max_product([-2, 3, -4]))',
        'In one line, set hi to max(x, hi * x, lo * x) and lo to min(x, hi * x, lo * x), both using the OLD values.', 'hi, lo = max(x, hi * x, lo * x), min(x, hi * x, lo * x)',
        [(r'^hi,lo=max\(x,hi\*x,lo\*x\),min\(x,hi\*x,lo\*x\)$', 'hi, lo = max(x, hi * x, lo * x), min(x, hi * x, lo * x)')],
        'Tuple assignment uses the old hi and lo on both sides. Output: 6 24.', wrong=['hi = max(x, hi * x)']),
      M('Why must hi and lo be updated "at the same time"?', ['lo\'s new value needs the OLD hi; updating hi first would corrupt it', 'For speed', 'Python style', 'It does not matter'], 0, 'In C++ or Java, save the old values in temporaries first.'))
for lg in ('cpp', 'java'):
    if lg == 'cpp':
        src = cpp('''int max_product(const vector<int>& nums) {
    int hi = nums[0], lo = nums[0], best = nums[0];
    for (size_t i = 1; i < nums.size(); i++) {
        int x = nums[i];
        @@
        best = max(best, hi);
    }
    return best;
}''', cmain('printf("%d %d\\n", max_product({2, 3, -2, 4}), max_product({-2, 3, -4}));'))
        sol = 'int h = max({x, hi * x, lo * x}), l = min({x, hi * x, lo * x});\nhi = h;\nlo = l;'
        chk = [(r'^int (\w+)=(std::)?max\(\{x,hi\*x,lo\*x\}\),(\w+)=(std::)?min\(\{x,hi\*x,lo\*x\}\);hi=\1;lo=\3;$', 'int h = max({...}), l = min({...}); hi = h; lo = l;')]
        task = 'Compute the new hi and lo from the OLD values into temporaries h and l (use max({...}) and min({...}) with an initializer list), then assign them.'
    else:
        src = java('''static int maxProduct(int[] nums) {
    int hi = nums[0], lo = nums[0], best = nums[0];
    for (int i = 1; i < nums.length; i++) {
        int x = nums[i];
        @@
        best = Math.max(best, hi);
    }
    return best;
}''', 'System.out.println(maxProduct(new int[]{2, 3, -2, 4}) + " " + maxProduct(new int[]{-2, 3, -4}));')
        sol = 'int h = Math.max(x, Math.max(hi * x, lo * x)), l = Math.min(x, Math.min(hi * x, lo * x));\nhi = h;\nlo = l;'
        chk = [(r'^int (\w+)=math\.max\(x,math\.max\(hi\*x,lo\*x\)\),(\w+)=math\.min\(x,math\.min\(hi\*x,lo\*x\)\);hi=\1;lo=\2;$', 'int h = Math.max(x, Math.max(hi * x, lo * x)), l = Math.min(...); hi = h; lo = l;')]
        task = 'Compute the new hi and lo from the OLD values into temporaries h and l (nested Math.max / Math.min), then assign them.'
    code('tr9_l9_s1', lg, src, sol, chk, task=task, why='Output: 6 24.', wrong=['hi = hi * x;\nlo = lo * x;'])

# ======================================================================================================
# tr10 anagram
deep('tr10_fool', M('🔬 Deep dive: removing a letter from the pool with pop(k) / erase / deleteCharAt also shifts the rest. So the Fool\'s true cost is…',
    ['Still O(n²), with roughly double the work, because both the search and the shifting are O(n) per letter', 'O(n³)', 'O(n log n)', 'O(n)'], 0, 'Hidden costs inside library calls are real. qi only counted the search.'))
deep('tr10_chariot', M('🔬 Deep dive: letters could be sorted in O(n + 26) with counting sort. Why do library sorts not do that?',
    ['Library sorts are general comparison sorts for ANY type; counting sort only works for a small, known range of keys (which is exactly the Wheel card)', 'Counting sort is slower', 'Counting sort is wrong', 'They do'], 0,
    'Comparison sorting has a proven Ω(n log n) lower bound. Beating it needs extra knowledge about the keys.'))
deep('tr10_magician', M('🔬 Deep dive: "naïve" and "naive" are not anagrams here, even though they look almost the same. Why?',
    ['"ï" is a different character, and it can even be stored as two code points ("i" + a combining mark); normalise the text first if those should match', 'The hashmap is broken', 'Accents are ignored', 'Because of uppercase'], 0, 'Unicode normalisation (NFC / NFD) matters in real search and comparison code.'))
deep('tr10_wheel', MS('🔬 Deep dive: the 26-slot Wheel. Which are true? (Select all that apply.)',
    ['It is O(1) space because 26 is a constant', 'It breaks for uppercase or non-English letters unless you extend it', 'It is often faster than a hashmap: an array index instead of hashing', 'It works for emoji', "In C++, 'A' - 'a' is negative, and indexing with it is undefined behaviour"], [0, 1, 2, 4],
    'Use 128 slots for ASCII, or a hashmap for full Unicode.'))
level('tr10', 2, 'universe', 'The Grouping Realm', '10,000 talismans must be grouped so that all anagrams end up together.',
      M('Which card rules this universe?', ['Chariot + Magician combined: use each word\'s SORTED letters as a hashmap key, and its group is the list under that key', 'Compare every pair with the Fool', 'XVII · The Star', 'Binary search'], 0, 'LeetCode 49. The sorted word is a "canonical form", which is a powerful general trick.'))
level('tr10', 3, 'universe', 'The Hidden Anagram Realm', 'Find every position in a long text where an anagram of "abc" begins.',
      M('Which card rules this universe?', ['X · Wheel of Fortune, as a SLIDING WINDOW: add the letter entering, remove the letter leaving, compare 26 counts', 'Sort every window', 'XVII · The Star', 'Recursion'], 0, 'This is this trial\'s Final Boss. O(n · 26) instead of O(n · m log m).'))
level('tr10', 4, 'universe', 'The Unicode Realm', 'The talismans are written in Hindi and Japanese, with emoji.',
      M('Which card rules this universe?', ['I · The Magician: a hashmap of characters (code points) works for any alphabet', 'X · Wheel of Fortune with 26 slots', '0 · The Fool, unchanged', 'Sorting bytes'], 0, 'The Wheel\'s speed comes from its assumption. Break the assumption and it breaks.'))
level('tr10', 5, 'edge', 'Edge-case Hell', 'Twin-talisman traps.',
      MS('Which cases must an anagram check handle? (Select all that apply.)', ['Different lengths', 'Same letters, different counts ("aab" vs "abb")', 'Uppercase vs lowercase (decide the rule)', 'Two empty strings (anagrams of each other)', 'A word is never an anagram of itself'], [0, 1, 2, 3], 'Every word is an anagram of itself.'))
level('tr10', 6, 'variant', 'Variant: Group the Twins', 'Build the grouping key for each word.',
      C('The canonical key', 'Words with the same key belong to the same group.',
        'groups = {}\nfor w in ["listen", "silent", "rizz", "enlist", "zirz"]:\n    @@\n    groups.setdefault(key, []).append(w)\nprint(list(groups.values()))',
        'Set key to the word\'s letters, sorted, joined back into a string (one line).', 'key = "".join(sorted(w))', [(r'^key="".join\(sorted\(w\)\)$', 'key = "".join(sorted(w))')],
        'Lists cannot be dict keys (unhashable), so the sorted letters are joined into a string. Output: [["listen", "silent", "enlist"], ["rizz", "zirz"]].', wrong=['key = sorted(w)']))
code('tr10_l6_s1', 'cpp', cpp(cmain('''map<string, vector<string>> groups;
for (string w : {"listen", "silent", "rizz", "enlist", "zirz"}) {
    string key = w;
    @@
    groups[key].push_back(w);
}
for (auto& [k, ws] : groups) {
    for (auto& w : ws) cout << w << " ";
    cout << "| ";
}
cout << endl;''')), 'sort(key.begin(), key.end());', [(r'^(std::)?sort\(key\.begin\(\),key\.end\(\)\);$', 'sort(key.begin(), key.end());')],
     task='key starts as a copy of the word. Sort its letters in place (one line).', why='std::map orders the groups by key: "eilnst" comes before "irzz". Output: listen silent enlist | rizz zirz |', wrong=['sort(w.begin(), w.end());'])
code('tr10_l6_s1', 'java', java('', '''Map<String, List<String>> groups = new TreeMap<>();
for (String w : List.of("listen", "silent", "rizz", "enlist", "zirz")) {
    char[] cs = w.toCharArray();
    Arrays.sort(cs);
    @@
    groups.computeIfAbsent(key, k -> new ArrayList<>()).add(w);
}
System.out.println(groups.values());'''), 'String key = new String(cs);', [(r'^(string|var) key=(new string\(cs\)|string\.valueof\(cs\));$', 'String key = new String(cs);')],
     task='Turn the sorted char array cs into a String called key (one line).', why='A char[] would be compared by identity as a map key, so a String is needed. Output: [[listen, silent, enlist], [rizz, zirz]].',
     alts=['String key = String.valueOf(cs);'], wrong=['String key = cs.toString();'])
level('tr10', 7, 'sanctum', 'Inner Sanctum: What Makes a Good Key?', 'The Magician lectures on keys.',
      M('Why can a sorted string be a map key easily, but a C++ vector<int> of 26 counts (or a Python list) cannot be an unordered_map / dict key without extra work?',
        ['Strings are hashable out of the box; vectors have no std::hash and Python lists are mutable (unhashable). Use std::map, a tuple, or encode the counts as a string.', 'Vectors are too big', 'Counts are not allowed as keys', 'They both work by default'], 0,
        'Java is the exception: List and Arrays have equals and hashCode, but a char[] does not (it uses identity), which is why the Java version converts it to a String.'))
level('tr10', 8, 'interview', 'Interview Chamber', 'Interviewer: "What is the complexity of grouping n words of length L with sorted keys?"',
      M('What do you answer?', ['O(n · L log L): each word\'s key costs a sort; with 26-count keys it becomes O(n · L)', 'O(n²)', 'O(L)', 'O(n log n)'], 0, 'Name both variables. Interviewers love it when you do not collapse everything into "n".'))
level('tr10', 9, 'boss', 'FINAL BOSS: The Hidden Twins', 'Find every start index in a text where an anagram of p begins. Slide a 26-slot window.',
      C('Let the old letter leave', 'Once the window is longer than p, the letter that falls out of the window must be removed.',
        'def find_anagrams(text, p):\n    need = [0] * 26\n    for ch in p:\n        need[ord(ch) - 97] += 1\n    window, out = [0] * 26, []\n    for i, ch in enumerate(text):\n        window[ord(ch) - 97] += 1\n        if i >= len(p):\n            @@\n        if window == need:\n            out.append(i - len(p) + 1)\n    return out\nprint(find_anagrams("cbaebabacd", "abc"))',
        'Subtract one from the slot of text[i - len(p)] (one line).', 'window[ord(text[i - len(p)]) - 97] -= 1',
        [(r'^window\[ord\(text\[i-len\(p\)\]\)-(97|ord\("a"\))\](-=1|=window\[ord\(text\[i-len\(p\)\]\)-(97|ord\("a"\))\]-1)$', 'window[ord(text[i - len(p)]) - 97] -= 1')],
        'Output: [0, 6]: "cba" at 0 and "bac" at 6.', alts=['window[ord(text[i - len(p)]) - ord("a")] -= 1'], wrong=['window[ord(ch) - 97] -= 1']),
      M('What is the time complexity for a text of length n?', ['O(n · 26) = O(n): each step changes two slots, and comparing 26 counts is constant', 'O(n²)', 'O(n log n)', 'O(26ⁿ)'], 0, 'You can even get O(1) per step by tracking how many slots match, instead of comparing all 26.'))
code('tr10_l9_s1', 'cpp', cpp('''vector<int> find_anagrams(const string& text, const string& p) {
    vector<int> need(26, 0), window(26, 0), out;
    for (char ch : p) need[ch - 'a']++;
    for (int i = 0; i < (int)text.size(); i++) {
        window[text[i] - 'a']++;
        if (i >= (int)p.size())
            @@
        if (window == need) out.push_back(i - (int)p.size() + 1);
    }
    return out;
}''', cmain('''for (int i : find_anagrams("cbaebabacd", "abc")) cout << i << " ";
cout << endl;''')), "window[text[i - p.size()] - 'a']--;", [(r'^(window\[text\[i-(\(int\))?p\.size\(\)\]-"a"\](--|-=1)|--window\[text\[i-(\(int\))?p\.size\(\)\]-"a"\]);$', "window[text[i - p.size()] - 'a']--;")],
     task="Subtract one from the slot of the letter leaving the window, text[i - p.size()] (one line).", why='vector == compares the contents. Output: 0 6.', wrong=["window[text[i] - 'a']--;"])
code('tr10_l9_s1', 'java', java('''static List<Integer> findAnagrams(String text, String p) {
    int[] need = new int[26], window = new int[26];
    List<Integer> out = new ArrayList<>();
    for (char ch : p.toCharArray()) need[ch - 'a']++;
    for (int i = 0; i < text.length(); i++) {
        window[text.charAt(i) - 'a']++;
        if (i >= p.length())
            @@
        if (Arrays.equals(window, need)) out.add(i - p.length() + 1);
    }
    return out;
}''', 'System.out.println(findAnagrams("cbaebabacd", "abc"));'), "window[text.charAt(i - p.length()) - 'a']--;",
     [(r'^(window\[text\.charat\(i-p\.length\(\)\)-"a"\](--|-=1)|--window\[text\.charat\(i-p\.length\(\)\)-"a"\]);$', "window[text.charAt(i - p.length()) - 'a']--;")],
     task='Subtract one from the slot of the letter leaving the window, text.charAt(i - p.length()) (one line).', why='Arrays.equals compares contents (== would compare references). Output: [0, 6].', wrong=["window[text.charAt(i) - 'a']--;"])

# ======================================================================================================
# tr11 islands
deep('tr11_moon', M('🔬 Deep dive: on a 1000 × 1000 sky that is ALL land, how deep can the Moon\'s recursion go?',
    ['Up to about 1,000,000 nested calls, which overflows the default call stack in Python, Java and C++ unless you go iterative or raise the limits', 'At most 4 calls', 'About 1000 calls', 'Recursion depth does not depend on the grid'], 0,
    'This is the classic reason to prefer BFS (or DFS with your own stack) on big grids.'))
deep('tr11_star', M('🔬 Deep dive: what goes wrong if the Star marks a cell when it is POPPED instead of when it is PUSHED?',
    ['The same cell can be queued several times (by up to 4 neighbours), wasting time and memory', 'Nothing', 'It finds fewer islands', 'It becomes DFS'], 0, '"Mark on push" is the standard BFS rule. It guarantees each cell enters the queue once.'))
deep('tr11_lovers', MS('🔬 Deep dive: making Union-Find fast. Which are true? (Select all that apply.)',
    ['Path compression points nodes closer to their root during find', 'Union by rank (or size) hangs the smaller tree under the bigger one', 'With both, each operation is almost O(1): O(α(n)), where α grows absurdly slowly', 'Union-Find can easily split a group apart again', 'It answers "are a and b connected?" quickly'], [0, 1, 2, 4],
    'Union-Find only merges. Splitting needs other structures. α(n) ≤ 4 for any n in the universe.'))
level('tr11', 2, 'universe', 'The Rising Islands Realm', 'The sky starts as all water. Islands rise one cell at a time, and after EACH rise the Elder wants the island count.',
      M('Which card rules this universe?', ['VI · The Lovers: each new land cell starts as its own island and unites with land neighbours. Count +1, then −1 per successful union.', 'XVIII · The Moon: re-run DFS on the whole sky each time', 'XVII · The Star: re-run BFS each time', 'Sorting'], 0,
        'LeetCode 305, Number of Islands II. Union-Find handles "online" connectivity; re-scanning would be O(R·C) per update.'))
level('tr11', 3, 'universe', 'The Giant Continent Realm', 'A 10,000 × 10,000 sky with one enormous island.',
      M('Which card rules this universe?', ['XVII · The Star: iterative BFS uses a queue on the heap, with no recursion depth problem', 'XVIII · The Moon: recursion 10⁸ deep', 'Nothing can handle it', '0 · The Fool'], 0, 'Same O(R·C) work, but only one of them survives the call-stack limit.'))
level('tr11', 4, 'universe', 'The Diagonal Realm', 'In this universe, cells touching at the CORNERS also belong to the same island.',
      M('Which card rules this universe?', ['Any of the three cards, just with 8 neighbour directions instead of 4', 'None: you need a new algorithm', 'Only Union-Find', 'Only BFS'], 0, 'Neighbour rules are data, not algorithms. Keep the directions in an array so changing them is one line.'))
level('tr11', 5, 'edge', 'Edge-case Hell', 'Strange skies.',
      MS('Which inputs must an island counter handle? (Select all that apply.)', ['An empty grid', 'All water (0 islands)', 'All land (1 island)', 'A single row or a single column', 'Diagonal cells are connected (in the normal rules)'], [0, 1, 2, 3], 'In the standard problem only up, down, left and right connect.'))
level('tr11', 6, 'variant', 'Variant: The Largest Island', 'Return the AREA of the biggest island.',
      C('Count this cell and its neighbours', 'area(r, c) sinks an island and returns how many cells it had.',
        'def max_area(grid):\n    g = [list(r) for r in grid]\n    def area(r, c):\n        if r < 0 or c < 0 or r >= len(g) or c >= len(g[0]) or g[r][c] != "1":\n            return 0\n        g[r][c] = "0"\n        @@\n    return max(area(r, c) for r in range(len(g)) for c in range(len(g[0])))\nprint(max_area(["11000", "11000", "00100", "00011"]))',
        'Return 1 plus the areas of the four neighbours (one line).', 'return 1 + area(r + 1, c) + area(r - 1, c) + area(r, c + 1) + area(r, c - 1)',
        [(r'^return 1\+', 'return 1 + ...'), (r'area\(r\+1,c\)', 'area(r + 1, c)'), (r'area\(r-1,c\)', 'area(r - 1, c)'), (r'area\(r,c\+1\)', 'area(r, c + 1)'), (r'area\(r,c-1\)', 'area(r, c - 1)')],
        'DFS can return values, not only mark cells. Output: 4.', wrong=['return area(r + 1, c) + area(r - 1, c) + area(r, c + 1) + area(r, c - 1)']))
for lg in ('cpp', 'java'):
    if lg == 'cpp':
        src = cpp('''vector<string> g = {"11000", "11000", "00100", "00011"};

int area(int r, int c) {
    if (r < 0 || c < 0 || r >= (int)g.size() || c >= (int)g[0].size() || g[r][c] != '1') return 0;
    g[r][c] = '0';
    @@
}''', cmain('''int best = 0;
for (int r = 0; r < (int)g.size(); r++)
    for (int c = 0; c < (int)g[0].size(); c++) best = max(best, area(r, c));
printf("%d\\n", best);'''))
    else:
        src = java('''static char[][] g = {"11000".toCharArray(), "11000".toCharArray(), "00100".toCharArray(), "00011".toCharArray()};

static int area(int r, int c) {
    if (r < 0 || c < 0 || r >= g.length || c >= g[0].length || g[r][c] != '1') return 0;
    g[r][c] = '0';
    @@
}''', '''int best = 0;
for (int r = 0; r < g.length; r++)
    for (int c = 0; c < g[0].length; c++) best = Math.max(best, area(r, c));
System.out.println(best);''')
    code('tr11_l6_s1', lg, src, 'return 1 + area(r + 1, c) + area(r - 1, c) + area(r, c + 1) + area(r, c - 1);',
         [(r'^return 1\+', 'return 1 + ...'), (r'area\(r\+1,c\)', 'area(r + 1, c)'), (r'area\(r-1,c\)', 'area(r - 1, c)'), (r'area\(r,c\+1\)', 'area(r, c + 1)'), (r'area\(r,c-1\);$', 'area(r, c - 1);')],
         task='Return 1 plus the areas of the four neighbours.', why='Output: 4.', wrong=['return area(r + 1, c) + area(r - 1, c) + area(r, c + 1) + area(r, c - 1);'])
level('tr11', 7, 'sanctum', 'Inner Sanctum: Grids Are Graphs', 'The Star reveals that every grid is secretly a graph.',
      M('An R × C grid where cells connect up, down, left and right has how many edges, and what does BFS cost?', ['About 2·R·C edges, so BFS/DFS is O(V + E) = O(R·C)', 'R·C² edges, so O(R·C²)', 'No edges', '(R·C)² edges'], 0,
        'Each cell has at most 4 neighbours, and each edge is shared by two cells. Thinking "graph" unlocks shortest paths, cycles and connectivity on grids.'))
level('tr11', 8, 'interview', 'Interview Chamber', 'Interviewer: "Rotten oranges: every minute, every rotten orange rots its fresh neighbours at the same time. How long until all are rotten?"',
      M('Which technique?', ['Multi-source BFS: put ALL rotten oranges in the queue at time 0; the BFS layers are the minutes', 'Run DFS from each rotten orange separately', 'Sort the oranges', 'Union-Find'], 0, 'LeetCode 994. This is the trial\'s Final Boss.'))
level('tr11', 9, 'boss', 'FINAL BOSS: The Rot Plague', 'Return the minutes until no fresh orange (1) is left, or -1 if some can never rot. 2 = rotten.',
      C('Spread to the next minute', 'Each queue item is (row, col, minute).',
        'from collections import deque\ndef minutes(grid):\n    g = [list(r) for r in grid]\n    q = deque((r, c, 0) for r in range(len(g)) for c in range(len(g[0])) if g[r][c] == "2")\n    t = 0\n    while q:\n        r, c, t = q.popleft()\n        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):\n            if 0 <= nr < len(g) and 0 <= nc < len(g[0]) and g[nr][nc] == "1":\n                g[nr][nc] = "2"\n                @@\n    return -1 if any("1" in row for row in g) else t\nprint(minutes(["211", "110", "011"]), minutes(["211", "011", "101"]))',
        'Queue the newly rotten orange with the next minute (one line).', 'q.append((nr, nc, t + 1))', [(r'^q\.append\(\(nr,nc,t\+1\)\)$', 'q.append((nr, nc, t + 1))')],
        'BFS order guarantees the minutes increase layer by layer. Output: 4 -1.', wrong=['q.append((nr, nc, t))']),
      M('Why start the BFS from ALL rotten oranges at once instead of one at a time?', ['They all spread at the same time; one multi-source BFS computes each orange\'s distance to the NEAREST rotten one in one O(R·C) pass', 'It is the same thing', 'For less code only', 'DFS would be better'], 0, 'Multi-source BFS is equivalent to adding a super-source connected to every start.'))
for lg in ('cpp', 'java'):
    if lg == 'cpp':
        src = cpp('''int minutes(vector<string> g) {
    int R = g.size(), C = g[0].size(), t = 0;
    queue<array<int, 3>> q;
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++)
            if (g[r][c] == '2') q.push({r, c, 0});
    int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
    while (!q.empty()) {
        auto [r, c, m] = q.front();
        q.pop();
        t = m;
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr >= 0 && nr < R && nc >= 0 && nc < C && g[nr][nc] == '1') {
                g[nr][nc] = '2';
                @@
            }
        }
    }
    for (auto& row : g)
        if (row.find('1') != string::npos) return -1;
    return t;
}''', cmain('printf("%d %d\\n", minutes({"211", "110", "011"}), minutes({"211", "011", "101"}));'))
        sol, chk = 'q.push({nr, nc, m + 1});', [(r'^q\.(push|emplace)\(\{nr,nc,m\+1\}\);$', 'q.push({nr, nc, m + 1});')]
    else:
        src = java('''static int minutes(String[] grid) {
    int R = grid.length, C = grid[0].length(), t = 0;
    char[][] g = new char[R][];
    for (int r = 0; r < R; r++) g[r] = grid[r].toCharArray();
    ArrayDeque<int[]> q = new ArrayDeque<>();
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++)
            if (g[r][c] == '2') q.add(new int[]{r, c, 0});
    int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
    while (!q.isEmpty()) {
        int[] cur = q.poll();
        t = cur[2];
        for (int d = 0; d < 4; d++) {
            int nr = cur[0] + dr[d], nc = cur[1] + dc[d];
            if (nr >= 0 && nr < R && nc >= 0 && nc < C && g[nr][nc] == '1') {
                g[nr][nc] = '2';
                @@
            }
        }
    }
    for (char[] row : g)
        for (char ch : row) if (ch == '1') return -1;
    return t;
}''', 'System.out.println(minutes(new String[]{"211", "110", "011"}) + " " + minutes(new String[]{"211", "011", "101"}));')
        sol, chk = 'q.add(new int[]{nr, nc, cur[2] + 1});', [(r'^q\.(add|offer|addlast)\(new int\[\]\{nr,nc,cur\[2\]\+1\}\);$', 'q.add(new int[]{nr, nc, cur[2] + 1});')]
    code('tr11_l9_s1', lg, src, sol, chk, task='Queue the newly rotten orange with the next minute (one line).', why='Output: 4 -1.', wrong=['q.push({nr, nc, m});' if lg == 'cpp' else 'q.add(new int[]{nr, nc, cur[2]});'])

# ======================================================================================================
# tr12 majority
deep('tr12_magician', M('🔬 Deep dive: the Magician stopped after 2252 of 3000 votes on the big test. When would it have to read EVERY vote?',
    ['When the leader only passes half at the very end, for example if most of their votes come last', 'Never', 'Always', 'When there is no hashmap'], 0, 'Early exit improves the typical case, not the worst case. It is still O(n).'))
deep('tr12_hermit', M('🔬 Deep dive: the Hermit sorts STRINGS. What does each comparison cost?',
    ['Up to O(L) for strings of length L, so the sort is really O(n log n · L)', 'Always O(1)', 'O(n)', 'O(log L)'], 0, 'Comparing "Gargey" with "Gargoyle" reads characters until they differ. Hashing a string also costs O(L).'))
deep('tr12_justice', M('🔬 Deep dive: Boyer–Moore can be extended to find every candidate with MORE than n/3 of the votes. How?',
    ['Keep TWO candidates and two counts; a vote for neither cancels one vote from each; then verify both with a second pass', 'Run it three times', 'Use a stack', 'It cannot be extended'], 0, 'At most k − 1 values can appear more than n/k times. This is this trial\'s Final Boss.'))
level('tr12', 2, 'universe', 'The Whisper Stream', 'Votes fly past on a stream. You have room for only a couple of numbers, and a majority is guaranteed.',
      M('Which card rules this universe?', ['XI · Justice: Boyer–Moore voting, O(1) memory, one pass', 'I · The Magician: a count for every candidate', 'IX · The Hermit: sort the stream', 'Store all the votes'], 0, 'Streaming plus a guarantee is exactly Justice\'s home ground.'))
level('tr12', 3, 'universe', 'The No-Majority Realm', 'There is NO guaranteed majority. Find the candidate with the most votes (the plurality).',
      M('Which card rules this universe?', ['I · The Magician: count everyone, take the maximum', 'XI · Justice: Boyer–Moore', 'IX · The Hermit, middle seat', 'Pick at random'], 0, 'Boyer–Moore and the middle-seat trick both rely on the > n/2 guarantee. Without it they return nonsense.'))
level('tr12', 4, 'universe', 'The Two-Thrones Realm', 'The sect now has TWO leaders: everyone with more than n/3 of the votes.',
      M('Which card rules this universe?', ['XI · Justice with two candidates, then a verification pass', 'IX · The Hermit, middle seat', 'I · The Magician only', 'It is impossible'], 0, 'This is the Final Boss of this trial.'))
level('tr12', 5, 'edge', 'Edge-case Hell', 'A rigged election.',
      MS('Which cases must a majority finder handle? (Select all that apply.)', ['A single vote', 'No majority (report "none")', 'Exactly half is NOT a majority (it must be strictly more)', 'Ties for the most votes', 'A majority always exists'], [0, 1, 2, 3], 'Ask whether a majority is guaranteed. It decides which card is legal.'))
level('tr12', 6, 'variant', 'Variant: The Recount', 'Boyer–Moore always returns SOMEONE. Add the verification pass, so "no majority" returns None.',
      C('Verify the candidate', 'cand is the survivor of the voting pass.',
        'def leader(votes):\n    cand, count = None, 0\n    for v in votes:\n        if count == 0:\n            cand = v\n        count += 1 if v == cand else -1\n    @@\nprint(leader(["a", "b", "a"]), leader(["a", "b", "c"]))',
        'Return cand if it appears more than len(votes) // 2 times, otherwise None (one line).', 'return cand if votes.count(cand) > len(votes) // 2 else None',
        [(r'^return cand if votes\.count\(cand\)>len\(votes\)//2 else none$', 'return cand if votes.count(cand) > len(votes) // 2 else None')],
        'The second pass is O(n), so it is still O(n) time and O(1) space. Output: a None.', wrong=['return cand']))
code('tr12_l6_s1', 'cpp', cpp('''string leader(const vector<string>& votes) {
    string cand;
    int cnt = 0;
    for (const string& v : votes) {
        if (cnt == 0) cand = v;
        cnt += (v == cand) ? 1 : -1;
    }
    @@
}''', cmain('cout << leader({"a", "b", "a"}) << " " << leader({"a", "b", "c"}) << endl;')), 'return count(votes.begin(), votes.end(), cand) > (int)votes.size() / 2 ? cand : "none";',
     [(r'^return (std::)?count\(votes\.begin\(\),votes\.end\(\),cand\)>(\(int\))?votes\.size\(\)/2\?cand:"none";$', 'return count(votes.begin(), votes.end(), cand) > (int)votes.size() / 2 ? cand : "none";')],
     task='Return cand if std::count finds it more than votes.size() / 2 times, otherwise "none" (one line).',
     why='The counter is called cnt because a variable named count would hide std::count. Output: a none.', wrong=['return cand;'])
code('tr12_l6_s1', 'java', java('''static String leader(List<String> votes) {
    String cand = null;
    int count = 0;
    for (String v : votes) {
        if (count == 0) cand = v;
        count += v.equals(cand) ? 1 : -1;
    }
    @@
}''', 'System.out.println(leader(List.of("a", "b", "a")) + " " + leader(List.of("a", "b", "c")));'), 'return Collections.frequency(votes, cand) > votes.size() / 2 ? cand : "none";',
     [(r'^return collections\.frequency\(votes,cand\)>votes\.size\(\)/2\?cand:"none";$', 'return Collections.frequency(votes, cand) > votes.size() / 2 ? cand : "none";')],
     task='Return cand if Collections.frequency finds it more than votes.size() / 2 times, otherwise "none" (one line).', why='Output: a none.', wrong=['return cand;'])
level('tr12', 7, 'sanctum', 'Inner Sanctum: Dice of Fate', 'A wandering monk solves it by luck: pick a random vote and check it.',
      M('With a guaranteed majority, how many random picks does the monk need on average before hitting the leader?', ['Fewer than 2: each pick hits the majority with probability above 1/2', 'n / 2', 'log n', 'n'], 0,
        'Each check costs O(n), so the expected total is O(n). Randomised algorithms often trade certainty for simplicity.'))
level('tr12', 8, 'interview', 'Interview Chamber', 'Interviewer: "The votes are SORTED, and a candidate is given. Is it a majority? Do better than O(n)."',
      M('What do you answer?', ['Binary search for the first occurrence of the candidate (lower_bound), then check whether index + n/2 still holds that candidate: O(log n)', 'Count with a loop: O(n)', 'Use a hashmap', 'It cannot beat O(n)'], 0, 'Sorted input plus a yes/no question is a binary search problem.'))
level('tr12', 9, 'boss', 'FINAL BOSS: The Two Thrones', 'Find every candidate with more than n/3 of the votes.',
      C('Cancel one from each throne', 'A vote for neither candidate cancels one vote from BOTH.',
        'def leaders(votes):\n    c1, c2, n1, n2 = None, None, 0, 0\n    for v in votes:\n        if v == c1:\n            n1 += 1\n        elif v == c2:\n            n2 += 1\n        elif n1 == 0:\n            c1, n1 = v, 1\n        elif n2 == 0:\n            c2, n2 = v, 1\n        else:\n            @@\n    return sorted(c for c in (c1, c2) if c is not None and votes.count(c) > len(votes) // 3)\nprint(leaders(["a", "b", "a", "b", "c", "a", "b"]))',
        'In one line, decrease both n1 and n2 by 1.', 'n1, n2 = n1 - 1, n2 - 1', [(r'^n1,n2=n1-1,n2-1$', 'n1, n2 = n1 - 1, n2 - 1')],
        'Each cancellation removes 3 different votes, so a value with more than n/3 votes must survive. Output: ["a", "b"].', wrong=['n1 -= 1']),
      M('At most how many different values can appear MORE than n/3 times?', ['2', '3', '1', 'n/3'], 0, 'Three such values would need more than n votes in total.'))
for lg in ('cpp', 'java'):
    if lg == 'cpp':
        src = cpp('''vector<string> leaders(const vector<string>& votes) {
    string c1, c2;
    int n1 = 0, n2 = 0;
    for (const string& v : votes) {
        if (v == c1) n1++;
        else if (v == c2) n2++;
        else if (n1 == 0) { c1 = v; n1 = 1; }
        else if (n2 == 0) { c2 = v; n2 = 1; }
        else {
            @@
        }
    }
    vector<string> out;
    for (const string& c : {c1, c2})
        if (!c.empty() && count(votes.begin(), votes.end(), c) > (int)votes.size() / 3) out.push_back(c);
    sort(out.begin(), out.end());
    return out;
}''', cmain('''for (auto& c : leaders({"a", "b", "a", "b", "c", "a", "b"})) cout << c << " ";
cout << endl;'''))
    else:
        src = java('''static List<String> leaders(List<String> votes) {
    String c1 = null, c2 = null;
    int n1 = 0, n2 = 0;
    for (String v : votes) {
        if (v.equals(c1)) n1++;
        else if (v.equals(c2)) n2++;
        else if (n1 == 0) { c1 = v; n1 = 1; }
        else if (n2 == 0) { c2 = v; n2 = 1; }
        else {
            @@
        }
    }
    List<String> out = new ArrayList<>();
    for (String c : new String[]{c1, c2})
        if (c != null && Collections.frequency(votes, c) > votes.size() / 3) out.add(c);
    Collections.sort(out);
    return out;
}''', 'System.out.println(leaders(List.of("a", "b", "a", "b", "c", "a", "b")));')
    code('tr12_l9_s1', lg, src, 'n1--;\nn2--;', [(r'^(n1--|--n1|n1-=1);(n2--|--n2|n2-=1);$', 'n1--; n2--;')], task='Decrease both n1 and n2 by 1 (two statements).', why='Output: ' + ('a b' if lg == 'cpp' else '[a, b]') + '.',
         alts=['n1 -= 1;\nn2 -= 1;'], wrong=['n1--;'])
