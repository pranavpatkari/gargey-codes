"""C++ and Java versions of Tarot Trials 7–12 (v1.25). Checked by verify13.py."""
from langkit import cpp, cmain, java, prog, step, code, out

# ======================================================================================================
# tr7 brackets
M7C = cmain('''long long ops = 0;
bool a = valid("({[]})", ops), b = valid("([)]", ops);
cout << boolalpha << "({[]}): " << a << " | ([)]: " << b << endl;
string big = string(1500, '(') + string(1500, ')');
ops = 0;
bool ok = valid(big, ops);
cout << "big test, 3000 seals: " << ok << " | qi spent: " << ops << endl;''')
M7J = '''System.out.println("({[]}): " + valid("({[]})") + " | ([)]: " + valid("([)]"));
String big = "(".repeat(1500) + ")".repeat(1500);
ops = 0;
boolean ok = valid(big);
System.out.println("big test, 3000 seals: " + ok + " | qi spent: " + ops);'''
prog('tr7_emperor', 'cpp', cpp('''bool valid(const string& s, long long& ops) {
    map<char, char> pairs = {{')', '('}, {']', '['}, {'}', '{'}};
    vector<char> st;
    for (char ch : s) {
        ops++;
        if (ch == '(' || ch == '[' || ch == '{') st.push_back(ch);
        else {
            if (st.empty() || st.back() != pairs[ch]) return false;
            st.pop_back();
        }
    }
    return st.empty();
}''', M7C))
prog('tr7_emperor', 'java', java('''static long ops = 0;

static boolean valid(String s) {
    Map<Character, Character> pairs = Map.of(')', '(', ']', '[', '}', '{');
    Deque<Character> stack = new ArrayDeque<>();
    for (char ch : s.toCharArray()) {
        ops++;
        if (ch == '(' || ch == '[' || ch == '{') stack.push(ch);
        else if (stack.isEmpty() || stack.pop() != pairs.get(ch)) return false;
    }
    return stack.isEmpty();
}''', M7J))
prog('tr7_fool', 'cpp', cpp('''string erase_all(const string& s, const string& pair, long long& ops) {
    string out;
    ops += s.size();
    for (size_t i = 0; i < s.size(); i++) {
        if (i + 1 < s.size() && s[i] == pair[0] && s[i + 1] == pair[1]) i++;
        else out += s[i];
    }
    return out;
}

bool valid(string s, long long& ops) {
    while (true) {
        string t = erase_all(erase_all(erase_all(s, "()", ops), "[]", ops), "{}", ops);
        if (t == s) return s.empty();
        s = t;
    }
}''', M7C))
prog('tr7_fool', 'java', java('''static long ops = 0;

static boolean valid(String s) {
    while (true) {
        String t = s.replace("()", "").replace("[]", "").replace("{}", "");
        ops += 3L * s.length();
        if (t.equals(s)) return s.isEmpty();
        s = t;
    }
}''', M7J))
prog('tr7_devil', 'cpp', cpp('''bool valid(const string& s, long long& ops) {
    int depth = 0;
    for (char ch : s) {
        ops++;
        if (ch == '(' || ch == '[' || ch == '{') depth++;
        else depth--;
        if (depth < 0) return false;
    }
    return depth == 0;
}''', M7C))
prog('tr7_devil', 'java', java('''static long ops = 0;

static boolean valid(String s) {
    int depth = 0;
    for (char ch : s.toCharArray()) {
        ops++;
        if (ch == '(' || ch == '[' || ch == '{') depth++;
        else depth--;
        if (depth < 0) return false;
    }
    return depth == 0;
}''', M7J))
out('tr7_emperor_s1', 'cpp', cpp(cmain('''string st;
for (char ch : string("([{}")) {
    if (ch == '(' || ch == '[' || ch == '{') st.push_back(ch);
    else st.pop_back();
}
cout << st << " " << boolalpha << st.empty() << endl;''')),
    ['([ false', '( false', '([{ false', '{ false'], e='"}" pops the "{", leaving "(" and "[" still open, so the stack is not empty and the seals are not valid.')
out('tr7_emperor_s1', 'java', java('', '''StringBuilder st = new StringBuilder();
for (char ch : "([{}".toCharArray()) {
    if (ch == '(' || ch == '[' || ch == '{') st.append(ch);
    else st.deleteCharAt(st.length() - 1);
}
System.out.println(st + " " + (st.length() == 0));'''),
    ['([ false', '( false', '([{ false', '{ false'], e='"}" pops the "{", leaving "(" and "[" still open, so the stack is not empty and the seals are not valid.')
code('tr7_emperor_s2', 'cpp', cpp('''bool valid(const string& s) {
    vector<char> st;
    for (char ch : s) {
        if (ch == '(' || ch == '[') st.push_back(ch);
        else {
            char want = ch == ')' ? '(' : '[';
            if (st.empty() || st.back() != want) return false;
            st.pop_back();
        }
    }
    @@
}''', cmain('cout << boolalpha << valid("([])") << " " << valid("((") << endl;')),
     'return st.empty();', [(r'^return (st\.empty\(\)|st\.size\(\)==0);$', 'return st.empty();')], task='Return true only if nothing is left open.',
     alts=['return st.size() == 0;'], wrong=['return true;', 'return !st.empty();'])
code('tr7_emperor_s2', 'java', java('''static boolean valid(String s) {
    Deque<Character> stack = new ArrayDeque<>();
    for (char ch : s.toCharArray()) {
        if (ch == '(' || ch == '[') stack.push(ch);
        else if (stack.isEmpty() || stack.pop() != (ch == ')' ? '(' : '[')) return false;
    }
    @@
}''', 'System.out.println(valid("([])") + " " + valid("(("));'),
     'return stack.isEmpty();', [(r'^return (stack\.isempty\(\)|stack\.size\(\)==0);$', 'return stack.isEmpty();')], task='Return true only if nothing is left open.',
     alts=['return stack.size() == 0;'], wrong=['return true;', 'return !stack.isEmpty();'])
code('tr7_fool_s2', 'cpp', cpp('''string erase_all(const string& s, const string& pair) {
    string out;
    for (size_t i = 0; i < s.size(); i++) {
        if (i + 1 < s.size() && s[i] == pair[0] && s[i + 1] == pair[1]) i++;
        else out += s[i];
    }
    return out;
}

bool valid(string s) {
    while (s.find("()") != string::npos || s.find("[]") != string::npos)
        @@
    return s.empty();
}''', cmain('cout << boolalpha << valid("([])") << " " << valid("([)]") << endl;')),
     's = erase_all(erase_all(s, "()"), "[]");',
     [(r'^s=erase_all\((erase_all\(s,"\(\)"\),"\[\]"|erase_all\(s,"\[\]"\),"\(\)")\);$', 's = erase_all(erase_all(s, "()"), "[]");')],
     task='Set s to s with every "()" and then every "[]" erased, using the erase_all helper (one line).',
     why='C++ strings have no replace-all, so a helper does it. You must store the result back in s. Output: true false.',
     alts=['s = erase_all(erase_all(s, "[]"), "()");'], wrong=['erase_all(erase_all(s, "()"), "[]");', 's = erase_all(s, "()");'])
code('tr7_fool_s2', 'java', java('''static boolean valid(String s) {
    while (s.contains("()") || s.contains("[]"))
        @@
    return s.isEmpty();
}''', 'System.out.println(valid("([])") + " " + valid("([)]"));'),
     's = s.replace("()", "").replace("[]", "");',
     [(r'^s=s(\.replace\("\(\)",""\)\.replace\("\[\]",""\)|\.replace\("\[\]",""\)\.replace\("\(\)",""\));$', 's = s.replace("()", "").replace("[]", "");')],
     task='Set s to s with all "()" and then all "[]" removed (chain two replace calls).',
     why='Java Strings are immutable: replace returns a NEW string. Output: true false.', alts=['s = s.replace("[]", "").replace("()", "");'],
     wrong=['s.replace("()", "").replace("[]", "");'])
for lg, wrap, main in (('cpp', None, 'cout << boolalpha << valid("(())") << " " << valid("())(") << endl;'),
                       ('java', None, 'System.out.println(valid("(())") + " " + valid("())("));')):
    fn = '''bool valid(const string& s) {
    int depth = 0;
    for (char ch : s) {
        depth += ch == '(' ? 1 : -1;
        @@
            return false;
    }
    return depth == 0;
}''' if lg == 'cpp' else '''static boolean valid(String s) {
    int depth = 0;
    for (char ch : s.toCharArray()) {
        depth += ch == '(' ? 1 : -1;
        @@
            return false;
    }
    return depth == 0;
}'''
    code('tr7_devil_s2', lg, cpp(fn, cmain(main)) if lg == 'cpp' else java(fn, main), 'if (depth < 0)',
         [(r'^if\(depth<0\)$', 'if (depth < 0)')], task='Write the if line: depth has gone below 0 (no braces).', wrong=['if (depth == 0)', 'if (depth > 0)'])

# ======================================================================================================
# tr8 stairs
M8C = cmain('''long long ops = 0;
printf("ways to climb 5 stairs: %lld\\n", ways(5, ops));
ops = 0;
long long total = ways(25, ops);
printf("big test, 25 stairs: %lld | qi spent: %lld\\n", total, ops);''')
M8J = '''System.out.println("ways to climb 5 stairs: " + ways(5));
ops = 0;
long total = ways(25);
System.out.println("big test, 25 stairs: " + total + " | qi spent: " + ops);'''
prog('tr8_fool', 'cpp', cpp('''long long go(int k, long long& ops) {
    ops++;
    if (k <= 1) return 1;
    return go(k - 1, ops) + go(k - 2, ops);
}

long long ways(int n, long long& ops) { return go(n, ops); }''', M8C))
prog('tr8_fool', 'java', java('''static long ops = 0;

static long go(int k) {
    ops++;
    if (k <= 1) return 1;
    return go(k - 1) + go(k - 2);
}

static long ways(int n) { return go(n); }''', M8J))
prog('tr8_magician', 'cpp', cpp('''long long go(int k, unordered_map<int, long long>& memo, long long& ops) {
    ops++;
    if (k <= 1) return 1;
    if (!memo.count(k)) memo[k] = go(k - 1, memo, ops) + go(k - 2, memo, ops);
    return memo[k];
}

long long ways(int n, long long& ops) {
    unordered_map<int, long long> memo;
    return go(n, memo, ops);
}''', M8C))
prog('tr8_magician', 'java', java('''static long ops = 0;

static long go(int k, Map<Integer, Long> memo) {
    ops++;
    if (k <= 1) return 1;
    if (!memo.containsKey(k)) memo.put(k, go(k - 1, memo) + go(k - 2, memo));
    return memo.get(k);
}

static long ways(int n) { return go(n, new HashMap<>()); }''', M8J))
prog('tr8_strength', 'cpp', cpp('''long long ways(int n, long long& ops) {
    vector<long long> dp(n + 1, 1);
    for (int k = 2; k <= n; k++) {
        dp[k] = dp[k - 1] + dp[k - 2];
        ops++;
    }
    return dp[n];
}''', M8C))
prog('tr8_strength', 'java', java('''static long ops = 0;

static long ways(int n) {
    long[] dp = new long[n + 1];
    Arrays.fill(dp, 1);
    for (int k = 2; k <= n; k++) {
        dp[k] = dp[k - 1] + dp[k - 2];
        ops++;
    }
    return dp[n];
}''', M8J))
prog('tr8_moon', 'cpp', cpp('''long long ways(int n, long long& ops) {
    long long a = 1, b = 1;
    for (int i = 0; i < n - 1; i++) {
        long long c = a + b;
        a = b;
        b = c;
        ops++;
    }
    return b;
}''', M8C))
prog('tr8_moon', 'java', java('''static long ops = 0;

static long ways(int n) {
    long a = 1, b = 1;
    for (int i = 0; i < n - 1; i++) {
        long c = a + b;
        a = b;
        b = c;
        ops++;
    }
    return b;
}''', M8J))
code('tr8_fool_s2', 'cpp', cpp('''long long go(int k) {
    if (k <= 1) return 1;
    @@
}''', cmain('printf("%lld\\n", go(5));')), 'return go(k - 1) + go(k - 2);',
     [(r'^return go\(k-1\)\+go\(k-2\);$', 'return go(k - 1) + go(k - 2);')], task='Return the ways from one stair below plus the ways from two stairs below.', wrong=['return go(k - 1) * 2;'])
code('tr8_fool_s2', 'java', java('''static long go(int k) {
    if (k <= 1) return 1;
    @@
}''', 'System.out.println(go(5));'), 'return go(k - 1) + go(k - 2);',
     [(r'^return go\(k-1\)\+go\(k-2\);$', 'return go(k - 1) + go(k - 2);')], task='Return the ways from one stair below plus the ways from two stairs below.', wrong=['return go(k - 1) * 2;'])
out('tr8_magician_s1', 'cpp', cpp('''unordered_map<int, int> memo;
vector<int> calls;

int go(int k) {
    calls.push_back(k);
    if (k <= 1) return 1;
    if (!memo.count(k)) memo[k] = go(k - 1) + go(k - 2);
    return memo[k];
}''', cmain('''int r = go(4);
cout << r << " " << count(calls.begin(), calls.end(), 2) << " " << calls.size() << endl;''')), ['5 2 7', '5 2 9', '5 1 5', '8 2 7'])
out('tr8_magician_s1', 'java', java('''static Map<Integer, Integer> memo = new HashMap<>();
static List<Integer> calls = new ArrayList<>();

static int go(int k) {
    calls.add(k);
    if (k <= 1) return 1;
    if (!memo.containsKey(k)) memo.put(k, go(k - 1) + go(k - 2));
    return memo.get(k);
}''', '''int r = go(4);
System.out.println(r + " " + Collections.frequency(calls, 2) + " " + calls.size());'''), ['5 2 7', '5 2 9', '5 1 5', '8 2 7'])
code('tr8_magician_s2', 'cpp', cpp('''unordered_map<int, long long> memo;

long long go(int k) {
    if (k <= 1) return 1;
    @@
        memo[k] = go(k - 1) + go(k - 2);
    return memo[k];
}''', cmain('printf("%lld\\n", go(30));')), 'if (!memo.count(k))',
     [(r'^if\((!memo\.count\(k\)|memo\.count\(k\)==0|memo\.find\(k\)==memo\.end\(\)|!memo\.contains\(k\))\)$', 'if (!memo.count(k))')],
     task='Write the if line: k is not in memo yet (no braces).', alts=['if (memo.find(k) == memo.end())'], wrong=['if (memo.count(k))', 'if (memo[k] == 0)'])
code('tr8_magician_s2', 'java', java('''static Map<Integer, Long> memo = new HashMap<>();

static long go(int k) {
    if (k <= 1) return 1;
    @@
        memo.put(k, go(k - 1) + go(k - 2));
    return memo.get(k);
}''', 'System.out.println(go(30));'), 'if (!memo.containsKey(k))',
     [(r'^if\(!memo\.containskey\(k\)\)$', 'if (!memo.containsKey(k))')], task='Write the if line: k is not in memo yet (no braces).', wrong=['if (memo.containsKey(k))'])
for lg in ('cpp', 'java'):
    step('tr8_strength_s1', lg, opts=['There is no recursion, so it cannot overflow the call stack', 'It fills the smallest stairs first', 'dp[k] only needs dp[k - 1] and dp[k - 2]', 'It is O(2ⁿ)', 'It needs a hashmap'])
code('tr8_strength_s2', 'cpp', cpp(cmain('''int n = 5;
vector<long long> dp(n + 1, 1);
for (int k = 2; k <= n; k++)
    @@
for (long long x : dp) cout << x << " ";
cout << endl;''')), 'dp[k] = dp[k - 1] + dp[k - 2];', [(r'^dp\[k\]=dp\[k-1\]\+dp\[k-2\];$', 'dp[k] = dp[k - 1] + dp[k - 2];')],
     task='Set dp[k] to dp[k - 1] plus dp[k - 2].', why='Output: 1 1 2 3 5 8.', wrong=['dp[k] = dp[k - 1] * 2;'])
code('tr8_strength_s2', 'java', java('', '''int n = 5;
long[] dp = new long[n + 1];
Arrays.fill(dp, 1);
for (int k = 2; k <= n; k++)
    @@
System.out.println(Arrays.toString(dp));'''), 'dp[k] = dp[k - 1] + dp[k - 2];', [(r'^dp\[k\]=dp\[k-1\]\+dp\[k-2\];$', 'dp[k] = dp[k - 1] + dp[k - 2];')],
     task='Set dp[k] to dp[k - 1] plus dp[k - 2].', why='Output: [1, 1, 2, 3, 5, 8].', wrong=['dp[k] = dp[k - 1] * 2;'])
code('tr8_moon_s2', 'cpp', cpp(cmain('''long long a = 1, b = 1;
for (int i = 0; i < 4; i++) {
    @@
}
printf("%lld\\n", b);''')), 'long long c = a + b;\na = b;\nb = c;',
     [(r'^(long long|long|int|auto) (\w+)=a\+b;a=b;b=\2;$', 'long long c = a + b; then a = b; then b = c;')],
     task='Slide both up one stair: save a + b in a new variable c, then a = b, then b = c (three statements).',
     why='Without c, b = a + b would use the NEW a. (C++17 can also write tie(a, b) = make_pair(b, a + b);.) Output: 8.', wrong=['a = b;\nb = a + b;'])
code('tr8_moon_s2', 'java', java('', '''long a = 1, b = 1;
for (int i = 0; i < 4; i++) {
    @@
}
System.out.println(b);'''), 'long c = a + b;\na = b;\nb = c;',
     [(r'^(long|int|var) (\w+)=a\+b;a=b;b=\2;$', 'long c = a + b; then a = b; then b = c;')],
     task='Slide both up one stair: save a + b in a new variable c, then a = b, then b = c (three statements).',
     why='Java has no tuple assignment, so a temporary is needed. Output: 8.', wrong=['a = b;\nb = a + b;'])

# ======================================================================================================
# tr9 max subarray
M9C = cmain('''vector<int> vein = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
long long ops = 0;
printf("strongest vein: %d\\n", best_sum(vein, ops));
vector<int> big;
for (int i = 0; i < 2000; i++) big.push_back((i * 37) % 101 - 50);
ops = 0;
int best = best_sum(big, ops);
printf("big test, 2000 segments: %d | qi spent: %lld\\n", best, ops);''')
M9J = '''int[] vein = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
System.out.println("strongest vein: " + bestSum(vein));
int[] big = new int[2000];
for (int i = 0; i < 2000; i++) big[i] = (i * 37) % 101 - 50;
ops = 0;
int best = bestSum(big);
System.out.println("big test, 2000 segments: " + best + " | qi spent: " + ops);'''
prog('tr9_fool', 'cpp', cpp('''int best_sum(const vector<int>& nums, long long& ops) {
    int best = nums[0];
    for (size_t i = 0; i < nums.size(); i++) {
        int total = 0;
        for (size_t j = i; j < nums.size(); j++) {
            total += nums[j];
            ops++;
            best = max(best, total);
        }
    }
    return best;
}''', M9C))
prog('tr9_fool', 'java', java('''static long ops = 0;

static int bestSum(int[] nums) {
    int best = nums[0];
    for (int i = 0; i < nums.length; i++) {
        int total = 0;
        for (int j = i; j < nums.length; j++) {
            total += nums[j];
            ops++;
            best = Math.max(best, total);
        }
    }
    return best;
}''', M9J))
prog('tr9_hierophant', 'cpp', cpp('''int best_sum(const vector<int>& nums, long long& ops) {
    vector<int> prefix = {0};
    for (int x : nums) { prefix.push_back(prefix.back() + x); ops++; }
    int best = nums[0], low = prefix[0];
    for (size_t k = 1; k < prefix.size(); k++) {
        best = max(best, prefix[k] - low);
        low = min(low, prefix[k]);
        ops++;
    }
    return best;
}''', M9C))
prog('tr9_hierophant', 'java', java('''static long ops = 0;

static int bestSum(int[] nums) {
    int[] prefix = new int[nums.length + 1];
    for (int i = 0; i < nums.length; i++) { prefix[i + 1] = prefix[i] + nums[i]; ops++; }
    int best = nums[0], low = prefix[0];
    for (int k = 1; k < prefix.length; k++) {
        best = Math.max(best, prefix[k] - low);
        low = Math.min(low, prefix[k]);
        ops++;
    }
    return best;
}''', M9J))
prog('tr9_wheel', 'cpp', cpp('''int best_sum(const vector<int>& nums, long long& ops) {
    int cur = nums[0], best = nums[0];
    ops++;
    for (size_t i = 1; i < nums.size(); i++) {
        cur = max(nums[i], cur + nums[i]);
        best = max(best, cur);
        ops++;
    }
    return best;
}''', M9C))
prog('tr9_wheel', 'java', java('''static long ops = 0;

static int bestSum(int[] nums) {
    int cur = nums[0], best = nums[0];
    ops++;
    for (int i = 1; i < nums.length; i++) {
        cur = Math.max(nums[i], cur + nums[i]);
        best = Math.max(best, cur);
        ops++;
    }
    return best;
}''', M9J))
code('tr9_fool_s2', 'cpp', cpp('''int best_sum(const vector<int>& nums) {
    int best = nums[0];
    for (size_t i = 0; i < nums.size(); i++) {
        int total = 0;
        for (size_t j = i; j < nums.size(); j++) {
            @@
            best = max(best, total);
        }
    }
    return best;
}''', cmain('printf("%d\\n", best_sum({-2, 1, -3, 4, -1, 2, 1, -5, 4}));')), 'total += nums[j];',
     [(r'^total(\+=nums\[j\]|=total\+nums\[j\]);$', 'total += nums[j];')], task='Add nums[j] to total.', alts=['total = total + nums[j];'], wrong=['total = nums[j];', 'total += nums[i];'])
code('tr9_fool_s2', 'java', java('''static int bestSum(int[] nums) {
    int best = nums[0];
    for (int i = 0; i < nums.length; i++) {
        int total = 0;
        for (int j = i; j < nums.length; j++) {
            @@
            best = Math.max(best, total);
        }
    }
    return best;
}''', 'System.out.println(bestSum(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4}));'), 'total += nums[j];',
     [(r'^total(\+=nums\[j\]|=total\+nums\[j\]);$', 'total += nums[j];')], task='Add nums[j] to total.', alts=['total = total + nums[j];'], wrong=['total = nums[j];'])
out('tr9_hierophant_s1', 'cpp', cpp(cmain('''vector<int> nums = {3, -1, 4}, prefix = {0};
for (int x : nums) prefix.push_back(prefix.back() + x);
for (int p : prefix) cout << p << " ";
cout << "| " << prefix[3] - prefix[1] << endl;''')), ['0 3 2 6 | 3', '3 2 6 | 3', '0 3 2 6 | 6', '0 3 -1 4 | 5'])
out('tr9_hierophant_s1', 'java', java('', '''int[] nums = {3, -1, 4};
int[] prefix = new int[nums.length + 1];
for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
System.out.println(Arrays.toString(prefix) + " " + (prefix[3] - prefix[1]));'''), ['[0, 3, 2, 6] 3', '[3, 2, 6] 3', '[0, 3, 2, 6] 6', '[0, 3, -1, 4] 5'])
code('tr9_hierophant_s2', 'cpp', cpp(cmain('''vector<int> nums = {3, -1, 4}, prefix = {0};
for (int x : nums)
    @@
for (int p : prefix) cout << p << " ";
cout << endl;''')), 'prefix.push_back(prefix.back() + x);', [(r'^prefix\.(push_back|emplace_back)\(prefix\.back\(\)\+x\);$', 'prefix.push_back(prefix.back() + x);')],
     task='Append the last prefix sum plus x (use back()).', why='back() reads the last element. Output: 0 3 2 6.', wrong=['prefix.push_back(x);'])
code('tr9_hierophant_s2', 'java', java('', '''int[] nums = {3, -1, 4};
int[] prefix = new int[nums.length + 1];
for (int i = 0; i < nums.length; i++)
    @@
System.out.println(Arrays.toString(prefix));'''), 'prefix[i + 1] = prefix[i] + nums[i];', [(r'^prefix\[i\+1\]=prefix\[i\]\+nums\[i\];$', 'prefix[i + 1] = prefix[i] + nums[i];')],
     task='Set prefix[i + 1] to prefix[i] plus nums[i].', why='The array is one longer than nums, because prefix[0] = 0 means "nothing yet". Output: [0, 3, 2, 6].', wrong=['prefix[i] = prefix[i] + nums[i];'])
code('tr9_wheel_s2', 'cpp', cpp('''int best_sum(const vector<int>& nums) {
    int cur = nums[0], best = nums[0];
    for (size_t i = 1; i < nums.size(); i++) {
        int x = nums[i];
        @@
        best = max(best, cur);
    }
    return best;
}''', cmain('printf("%d %d\\n", best_sum({-2, 1, -3, 4, -1, 2, 1, -5, 4}), best_sum({-3, -1, -2}));')), 'cur = max(x, cur + x);',
     [(r'^cur=(std::)?max\((x,cur\+x|cur\+x,x)\);$', 'cur = max(x, cur + x);')], task='Set cur to the larger of x and cur + x.', alts=['cur = max(cur + x, x);'], wrong=['cur = cur + x;'])
code('tr9_wheel_s2', 'java', java('''static int bestSum(int[] nums) {
    int cur = nums[0], best = nums[0];
    for (int i = 1; i < nums.length; i++) {
        int x = nums[i];
        @@
        best = Math.max(best, cur);
    }
    return best;
}''', 'System.out.println(bestSum(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4}) + " " + bestSum(new int[]{-3, -1, -2}));'), 'cur = Math.max(x, cur + x);',
     [(r'^cur=math\.max\((x,cur\+x|cur\+x,x)\);$', 'cur = Math.max(x, cur + x);')], task='Set cur to the larger of x and cur + x.', alts=['cur = Math.max(cur + x, x);'], wrong=['cur = cur + x;'])

# ======================================================================================================
# tr10 anagram
M10C = cmain('''long long ops = 0;
bool a = anagram("listen", "silent", ops), b = anagram("rizz", "rizzz", ops);
cout << boolalpha << "listen/silent: " << a << " | rizz/rizzz: " << b << endl;
ops = 0;
bool ok = anagram(string(1500, 'a') + string(1500, 'b'), string(1500, 'b') + string(1500, 'a'), ops);
cout << "big test, 3000 letters: " << ok << " | qi spent: " << ops << endl;''')
M10J = '''System.out.println("listen/silent: " + anagram("listen", "silent") + " | rizz/rizzz: " + anagram("rizz", "rizzz"));
ops = 0;
boolean ok = anagram("a".repeat(1500) + "b".repeat(1500), "b".repeat(1500) + "a".repeat(1500));
System.out.println("big test, 3000 letters: " + ok + " | qi spent: " + ops);'''
prog('tr10_fool', 'cpp', cpp('''bool anagram(const string& s, const string& t, long long& ops) {
    if (s.size() != t.size()) { ops++; return false; }
    string pool = t;
    for (char ch : s) {
        bool found = false;
        for (size_t k = 0; k < pool.size(); k++) {
            ops++;
            if (pool[k] == ch) { pool.erase(k, 1); found = true; break; }
        }
        if (!found) return false;
    }
    return true;
}''', M10C))
prog('tr10_fool', 'java', java('''static long ops = 0;

static boolean anagram(String s, String t) {
    if (s.length() != t.length()) { ops++; return false; }
    StringBuilder pool = new StringBuilder(t);
    for (char ch : s.toCharArray()) {
        boolean found = false;
        for (int k = 0; k < pool.length(); k++) {
            ops++;
            if (pool.charAt(k) == ch) { pool.deleteCharAt(k); found = true; break; }
        }
        if (!found) return false;
    }
    return true;
}''', M10J))
prog('tr10_chariot', 'cpp', cpp('''bool anagram(string s, string t, long long& ops) {
    if (s.size() != t.size()) { ops++; return false; }
    auto cmp = [&](char a, char b) { ops++; return a < b; };
    sort(s.begin(), s.end(), cmp);
    sort(t.begin(), t.end(), cmp);
    ops += s.size();
    return s == t;
}''', M10C))
prog('tr10_chariot', 'java', java('''static long ops = 0;

static boolean anagram(String s, String t) {
    if (s.length() != t.length()) { ops++; return false; }
    Character[] a = s.chars().mapToObj(c -> (char) c).toArray(Character[]::new);
    Character[] b = t.chars().mapToObj(c -> (char) c).toArray(Character[]::new);
    Comparator<Character> cmp = (x, y) -> { ops++; return Character.compare(x, y); };
    Arrays.sort(a, cmp);
    Arrays.sort(b, cmp);
    ops += a.length;
    return Arrays.equals(a, b);
}''', M10J))
prog('tr10_magician', 'cpp', cpp('''bool anagram(const string& s, const string& t, long long& ops) {
    if (s.size() != t.size()) { ops++; return false; }
    unordered_map<char, int> count;
    for (char ch : s) { count[ch]++; ops++; }
    for (char ch : t) {
        ops++;
        if (count[ch] == 0) return false;
        count[ch]--;
    }
    return true;
}''', M10C))
prog('tr10_magician', 'java', java('''static long ops = 0;

static boolean anagram(String s, String t) {
    if (s.length() != t.length()) { ops++; return false; }
    Map<Character, Integer> count = new HashMap<>();
    for (char ch : s.toCharArray()) { count.merge(ch, 1, Integer::sum); ops++; }
    for (char ch : t.toCharArray()) {
        ops++;
        if (count.getOrDefault(ch, 0) == 0) return false;
        count.merge(ch, -1, Integer::sum);
    }
    return true;
}''', M10J))
prog('tr10_wheel', 'cpp', cpp('''bool anagram(const string& s, const string& t, long long& ops) {
    if (s.size() != t.size()) { ops++; return false; }
    int counts[26] = {0};
    for (size_t i = 0; i < s.size(); i++) {
        counts[s[i] - 'a']++;
        counts[t[i] - 'a']--;
        ops++;
    }
    ops += 26;
    for (int c : counts) if (c != 0) return false;
    return true;
}''', M10C))
prog('tr10_wheel', 'java', java('''static long ops = 0;

static boolean anagram(String s, String t) {
    if (s.length() != t.length()) { ops++; return false; }
    int[] counts = new int[26];
    for (int i = 0; i < s.length(); i++) {
        counts[s.charAt(i) - 'a']++;
        counts[t.charAt(i) - 'a']--;
        ops++;
    }
    ops += 26;
    for (int c : counts) if (c != 0) return false;
    return true;
}''', M10J))
code('tr10_fool_s2', 'cpp', cpp('''bool anagram(string s, string t) {
    @@
        return false;
    sort(s.begin(), s.end());
    sort(t.begin(), t.end());
    return s == t;
}''', cmain('cout << boolalpha << anagram("rizz", "rizzz") << " " << anagram("listen", "silent") << endl;')), 'if (s.size() != t.size())',
     [(r'^if\(s\.(size\(\)!=t\.size|length\(\)!=t\.length)\(\)\)$', 'if (s.size() != t.size())')], task='Write the if line: the lengths differ (no braces).', alts=['if (s.length() != t.length())'], wrong=['if (s != t)'])
code('tr10_fool_s2', 'java', java('''static boolean anagram(String s, String t) {
    @@
        return false;
    char[] a = s.toCharArray(), b = t.toCharArray();
    Arrays.sort(a);
    Arrays.sort(b);
    return Arrays.equals(a, b);
}''', 'System.out.println(anagram("rizz", "rizzz") + " " + anagram("listen", "silent"));'), 'if (s.length() != t.length())',
     [(r'^if\(s\.length\(\)!=t\.length\(\)\)$', 'if (s.length() != t.length())')], task='Write the if line: the lengths differ (no braces).', wrong=['if (s != t)', 'if (s.length != t.length)'])
out('tr10_chariot_s1', 'cpp', cpp(cmain('''string a = "silent", b = "listen";
sort(a.begin(), a.end());
sort(b.begin(), b.end());
cout << a << " " << boolalpha << (a == b) << endl;''')), ['eilnst true', 'silent false', 'eilnst false', 'tnslie true'],
    e='std::sort on a string sorts its characters in place. == compares string CONTENTS in C++.')
out('tr10_chariot_s1', 'java', java('', '''char[] a = "silent".toCharArray(), b = "listen".toCharArray();
Arrays.sort(a);
Arrays.sort(b);
System.out.println(new String(a) + " " + Arrays.equals(a, b) + " " + (a == b));'''), ['eilnst true false', 'eilnst true true', 'silent false false', 'eilnst false false'],
    e='Arrays.equals compares contents (true). == compares whether they are the SAME array object (false). That is a classic Java trap.')
code('tr10_chariot_s2', 'cpp', cpp('''bool anagram(string s, string t) {
    sort(s.begin(), s.end());
    @@
    return s == t;
}''', cmain('cout << boolalpha << anagram("listen", "silent") << " " << anagram("rizz", "rizy") << endl;')), 'sort(t.begin(), t.end());',
     [(r'^(std::)?sort\(t\.begin\(\),t\.end\(\)\);$', 'sort(t.begin(), t.end());')], task='Sort the letters of t too.', wrong=['sort(s.begin(), s.end());', 't.sort();'])
code('tr10_chariot_s2', 'java', java('''static boolean anagram(String s, String t) {
    char[] a = s.toCharArray(), b = t.toCharArray();
    Arrays.sort(a);
    Arrays.sort(b);
    @@
}''', 'System.out.println(anagram("listen", "silent") + " " + anagram("rizz", "rizy"));'), 'return Arrays.equals(a, b);',
     [(r'^return arrays\.equals\((a,b|b,a)\);$', 'return Arrays.equals(a, b);')], task='Return whether the two sorted char arrays have the same contents.',
     why='a == b would compare object identity and always be false here. Output: true false.', wrong=['return a == b;', 'return a.equals(b);'])
step('tr10_magician_s1', 'cpp', opts=['It runs in O(n) time', 'count[ch]++ works on a missing key, because operator[] first inserts 0', 'It works for any char values', 'Comparing two std::set<char> would be just as correct', 'It needs the words sorted'],
     e='A set forgets how many times a letter appears, so "rizz" and "riz" would wrongly match. Watch out: operator[] inserts missing keys, even on a read.')
step('tr10_magician_s1', 'java', opts=['It runs in O(n) time', 'count.merge(ch, 1, Integer::sum) adds one in a single call', 'It works for any char values', 'new HashSet<>(...) equality would be just as correct', 'It needs the words sorted'],
     e='A set forgets how many times a letter appears. merge puts 1 for a new key, or applies Integer::sum to the old value.')
code('tr10_magician_s2', 'cpp', cpp(cmain('''unordered_map<char, int> count;
for (char ch : string("rizz"))
    @@
cout << count['r'] << count['i'] << count['z'] << endl;''')), 'count[ch]++;', [(r'^(count\[ch\]\+\+|\+\+count\[ch\]|count\[ch\]\+=1);$', 'count[ch]++;')],
     task='Add one to ch\'s count.', why='operator[] creates the key with 0 first, so no get-with-default is needed. Output: 112.', alts=['++count[ch];', 'count[ch] += 1;'], wrong=['count[ch] = 1;'])
code('tr10_magician_s2', 'java', java('', '''Map<Character, Integer> count = new TreeMap<>();
for (char ch : "rizz".toCharArray())
    @@
System.out.println(count);'''), 'count.merge(ch, 1, Integer::sum);',
     [(r'^count\.(merge\(ch,1,integer::sum\)|put\(ch,count\.getordefault\(ch,0\)\+1\));$', 'count.merge(ch, 1, Integer::sum);')],
     task='Add one to ch\'s count (merge, or put with getOrDefault).', why='Output: {i=1, r=1, z=2}. (TreeMap keeps the keys sorted.)',
     alts=['count.put(ch, count.getOrDefault(ch, 0) + 1);'], wrong=['count.put(ch, 1);', 'count.get(ch)++;'])
for lg in ('cpp', 'java'):
    step('tr10_wheel_s1', lg, q="What is 'c' - 'a'?", opts=['2', '3', '99', "'b'"], a=0,
         e="chars are small integers ('a' = 97, 'c' = 99), so subtracting 'a' maps a–z to slots 0–25.")
code('tr10_wheel_s2', 'cpp', cpp('''bool anagram(const string& s, const string& t) {
    int counts[26] = {0};
    for (char ch : s)
        @@
    for (char ch : t) counts[ch - 'a']--;
    for (int c : counts) if (c != 0) return false;
    return true;
}''', cmain('cout << boolalpha << anagram("listen", "silent") << " " << anagram("rizz", "rizy") << endl;')), "counts[ch - 'a']++;",
     [(r'^(counts\[ch-"a"\]\+\+|\+\+counts\[ch-"a"\]|counts\[ch-"a"\]\+=1);$', "counts[ch - 'a']++;")], task="Add 1 to the slot for ch (subtract 'a').",
     alts=["++counts[ch - 'a'];"], wrong=['counts[ch]++;'])
code('tr10_wheel_s2', 'java', java('''static boolean anagram(String s, String t) {
    int[] counts = new int[26];
    for (char ch : s.toCharArray())
        @@
    for (char ch : t.toCharArray()) counts[ch - 'a']--;
    for (int c : counts) if (c != 0) return false;
    return true;
}''', 'System.out.println(anagram("listen", "silent") + " " + anagram("rizz", "rizy"));'), "counts[ch - 'a']++;",
     [(r'^(counts\[ch-"a"\]\+\+|\+\+counts\[ch-"a"\]|counts\[ch-"a"\]\+=1);$', "counts[ch - 'a']++;")], task="Add 1 to the slot for ch (subtract 'a').", wrong=['counts[ch]++;'])

# ======================================================================================================
# tr11 islands
M11C = cmain('''vector<string> sky = {"11000", "11000", "00100", "00011"};
long long ops = 0;
printf("islands in the sky: %d\\n", islands(sky, ops));
vector<string> big(60, string(60, '0'));
for (int r = 0; r < 60; r++)
    for (int c = 0; c < 60; c++)
        if ((r / 3 + c / 3) % 2 == 0) big[r][c] = '1';
ops = 0;
int count = islands(big, ops);
printf("big test, 60x60 sky: %d | qi spent: %lld\\n", count, ops);''')
M11J = '''String[] sky = {"11000", "11000", "00100", "00011"};
System.out.println("islands in the sky: " + islands(sky));
String[] big = new String[60];
for (int r = 0; r < 60; r++) {
    StringBuilder row = new StringBuilder();
    for (int c = 0; c < 60; c++) row.append((r / 3 + c / 3) % 2 == 0 ? '1' : '0');
    big[r] = row.toString();
}
ops = 0;
int count = islands(big);
System.out.println("big test, 60x60 sky: " + count + " | qi spent: " + ops);'''
prog('tr11_moon', 'cpp', cpp('''void sink(vector<string>& g, int r, int c, long long& ops) {
    if (r < 0 || c < 0 || r >= (int)g.size() || c >= (int)g[0].size() || g[r][c] != '1') return;
    g[r][c] = '0';
    ops++;
    sink(g, r + 1, c, ops);
    sink(g, r - 1, c, ops);
    sink(g, r, c + 1, ops);
    sink(g, r, c - 1, ops);
}

int islands(vector<string> g, long long& ops) {
    int count = 0;
    for (int r = 0; r < (int)g.size(); r++)
        for (int c = 0; c < (int)g[0].size(); c++) {
            ops++;
            if (g[r][c] == '1') { count++; sink(g, r, c, ops); }
        }
    return count;
}''', M11C))
prog('tr11_moon', 'java', java('''static long ops = 0;

static void sink(char[][] g, int r, int c) {
    if (r < 0 || c < 0 || r >= g.length || c >= g[0].length || g[r][c] != '1') return;
    g[r][c] = '0';
    ops++;
    sink(g, r + 1, c);
    sink(g, r - 1, c);
    sink(g, r, c + 1);
    sink(g, r, c - 1);
}

static int islands(String[] grid) {
    char[][] g = new char[grid.length][];
    for (int r = 0; r < grid.length; r++) g[r] = grid[r].toCharArray();
    int count = 0;
    for (int r = 0; r < g.length; r++)
        for (int c = 0; c < g[0].length; c++) {
            ops++;
            if (g[r][c] == '1') { count++; sink(g, r, c); }
        }
    return count;
}''', M11J))
prog('tr11_star', 'cpp', cpp('''int islands(vector<string> g, long long& ops) {
    int R = g.size(), C = g[0].size(), count = 0;
    int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++) {
            ops++;
            if (g[r][c] != '1') continue;
            count++;
            g[r][c] = '0';
            queue<pair<int, int>> q;
            q.push({r, c});
            while (!q.empty()) {
                auto [y, x] = q.front();
                q.pop();
                ops++;
                for (int d = 0; d < 4; d++) {
                    int ny = y + dr[d], nx = x + dc[d];
                    if (ny >= 0 && ny < R && nx >= 0 && nx < C && g[ny][nx] == '1') {
                        g[ny][nx] = '0';
                        q.push({ny, nx});
                    }
                }
            }
        }
    return count;
}''', M11C))
prog('tr11_star', 'java', java('''static long ops = 0;

static int islands(String[] grid) {
    int R = grid.length, C = grid[0].length(), count = 0;
    char[][] g = new char[R][];
    for (int r = 0; r < R; r++) g[r] = grid[r].toCharArray();
    int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++) {
            ops++;
            if (g[r][c] != '1') continue;
            count++;
            g[r][c] = '0';
            ArrayDeque<int[]> q = new ArrayDeque<>();
            q.add(new int[]{r, c});
            while (!q.isEmpty()) {
                int[] cell = q.poll();
                ops++;
                for (int d = 0; d < 4; d++) {
                    int ny = cell[0] + dr[d], nx = cell[1] + dc[d];
                    if (ny >= 0 && ny < R && nx >= 0 && nx < C && g[ny][nx] == '1') {
                        g[ny][nx] = '0';
                        q.add(new int[]{ny, nx});
                    }
                }
            }
        }
    return count;
}''', M11J))
prog('tr11_lovers', 'cpp', cpp('''int find_root(vector<int>& parent, int a, long long& ops) {
    while (parent[a] != a) {
        parent[a] = parent[parent[a]];
        a = parent[a];
        ops++;
    }
    return a;
}

int islands(const vector<string>& g, long long& ops) {
    int R = g.size(), C = g[0].size(), count = 0;
    vector<int> parent(R * C);
    auto unite = [&](int a, int b) {
        int ra = find_root(parent, a, ops), rb = find_root(parent, b, ops);
        if (ra != rb) { parent[ra] = rb; return 1; }
        return 0;
    };
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++) {
            ops++;
            if (g[r][c] != '1') continue;
            int id = r * C + c;
            parent[id] = id;
            count++;
            if (r > 0 && g[r - 1][c] == '1') count -= unite(id, id - C);
            if (c > 0 && g[r][c - 1] == '1') count -= unite(id, id - 1);
        }
    return count;
}''', M11C))
prog('tr11_lovers', 'java', java('''static long ops = 0;
static int[] parent;

static int find(int a) {
    while (parent[a] != a) {
        parent[a] = parent[parent[a]];
        a = parent[a];
        ops++;
    }
    return a;
}

static int unite(int a, int b) {
    int ra = find(a), rb = find(b);
    if (ra != rb) { parent[ra] = rb; return 1; }
    return 0;
}

static int islands(String[] g) {
    int R = g.length, C = g[0].length(), count = 0;
    parent = new int[R * C];
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++) {
            ops++;
            if (g[r].charAt(c) != '1') continue;
            int id = r * C + c;
            parent[id] = id;
            count++;
            if (r > 0 && g[r - 1].charAt(c) == '1') count -= unite(id, id - C);
            if (c > 0 && g[r].charAt(c - 1) == '1') count -= unite(id, id - 1);
        }
    return count;
}''', M11J))
GUARD = [(r'^if\(', 'Start with if ('), (r'r<0', 'r < 0'), (r'c<0', 'c < 0'), (r'r>=r', 'r >= R'), (r'c>=c', 'c >= C'), (r'\|\|g\[r\]\[c\]!="1"\)$', "end with: || g[r][c] != '1')")]
code('tr11_moon_s2', 'cpp', cpp('''vector<string> g = {"110", "010", "001"};
int R = 3, C = 3;

void sink(int r, int c) {
    @@
        return;
    g[r][c] = '0';
    sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1);
}''', cmain('''sink(0, 0);
for (auto& row : g) cout << row << " ";
cout << endl;''')), "if (r < 0 || c < 0 || r >= R || c >= C || g[r][c] != '1')", GUARD,
     task="Write the if line: r or c outside the grid, or g[r][c] is not '1'. Bounds first. (no braces)", wrong=["if (g[r][c] != '1')"])
code('tr11_moon_s2', 'java', java('''static char[][] g = {"110".toCharArray(), "010".toCharArray(), "001".toCharArray()};
static int R = 3, C = 3;

static void sink(int r, int c) {
    @@
        return;
    g[r][c] = '0';
    sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1);
}''', '''sink(0, 0);
for (char[] row : g) System.out.print(new String(row) + " ");
System.out.println();'''), "if (r < 0 || c < 0 || r >= R || c >= C || g[r][c] != '1')", GUARD,
     task="Write the if line: r or c outside the grid, or g[r][c] is not '1'. Bounds first. (no braces)", wrong=["if (g[r][c] != '1')"])
code('tr11_star_s2', 'cpp', cpp(cmain('''queue<pair<int, int>> q;
q.push({0, 0});
q.push({0, 1});
while (!q.empty()) {
    @@
    q.pop();
    cout << "(" << y << ", " << x << ") ";
}
cout << endl;''')), 'auto [y, x] = q.front();', [(r'^auto(&)? ?\[y,x\]=q\.front\(\);$', 'auto [y, x] = q.front();')],
     task='Read the front cell of the queue into y and x (C++17 structured binding: auto [y, x] = ...).',
     why='In C++, front() reads and pop() removes. Copy the pair before popping, or a reference would dangle. Output: (0, 0) (0, 1).', wrong=['auto [y, x] = q.back();', 'auto [y, x] = q.pop();'])
code('tr11_star_s2', 'java', java('', '''ArrayDeque<int[]> q = new ArrayDeque<>();
q.add(new int[]{0, 0});
q.add(new int[]{0, 1});
while (!q.isEmpty()) {
    @@
    System.out.print("(" + cell[0] + ", " + cell[1] + ") ");
}
System.out.println();'''), 'int[] cell = q.poll();', [(r'^int\[\] ?cell=q\.(poll|remove|pollfirst|removefirst)\(\);$', 'int[] cell = q.poll();')],
     task='Remove the front cell of the queue into an int[] called cell.', why='poll() removes from the head: first in, first out. Output: (0, 0) (0, 1).', alts=['int[] cell = q.remove();'], wrong=['int[] cell = q.pollLast();', 'int[] cell = q.peek();'])
code('tr11_lovers_s2', 'cpp', cpp('''vector<int> parent = {0, 1, 2};

int find_root(int x) {
    while (parent[x] != x) x = parent[x];
    return x;
}

void unite(int a, int b) {
    int ra = find_root(a), rb = find_root(b);
    if (ra != rb)
        @@
}''', cmain('''unite(0, 1);
unite(1, 2);
cout << boolalpha << (find_root(0) == find_root(2)) << endl;''')), 'parent[ra] = rb;', [(r'^parent\[(ra\]=rb|rb\]=ra);$', 'parent[ra] = rb;')],
     task='Point one root at the other (one line).', alts=['parent[rb] = ra;'], wrong=['parent[a] = b;', 'ra = rb;'])
code('tr11_lovers_s2', 'java', java('''static int[] parent = {0, 1, 2};

static int find(int x) {
    while (parent[x] != x) x = parent[x];
    return x;
}

static void unite(int a, int b) {
    int ra = find(a), rb = find(b);
    if (ra != rb)
        @@
}''', '''unite(0, 1);
unite(1, 2);
System.out.println(find(0) == find(2));'''), 'parent[ra] = rb;', [(r'^parent\[(ra\]=rb|rb\]=ra);$', 'parent[ra] = rb;')],
     task='Point one root at the other (one line).', alts=['parent[rb] = ra;'], wrong=['parent[a] = b;'])

# ======================================================================================================
# tr12 majority
M12C = cmain('''vector<string> votes = {"Gargey", "Bhindi", "Gargey", "Momo", "Gargey"};
long long ops = 0;
cout << "sect leader: " << leader(votes, ops) << endl;
vector<string> big;
for (int i = 0; i < 3000; i++) big.push_back(i % 3 ? "Gargey" : "Momo");
ops = 0;
string who = leader(big, ops);
cout << "big test, 3000 votes: " << who << " | qi spent: " << ops << endl;''')
M12J = '''List<String> votes = List.of("Gargey", "Bhindi", "Gargey", "Momo", "Gargey");
System.out.println("sect leader: " + leader(votes));
List<String> big = new ArrayList<>();
for (int i = 0; i < 3000; i++) big.add(i % 3 != 0 ? "Gargey" : "Momo");
ops = 0;
String who = leader(big);
System.out.println("big test, 3000 votes: " + who + " | qi spent: " + ops);'''
prog('tr12_magician', 'cpp', cpp('''string leader(const vector<string>& votes, long long& ops) {
    unordered_map<string, int> count;
    for (const string& v : votes) {
        count[v]++;
        ops++;
        if (count[v] > (int)votes.size() / 2) return v;
    }
    return "";
}''', M12C))
prog('tr12_magician', 'java', java('''static long ops = 0;

static String leader(List<String> votes) {
    Map<String, Integer> count = new HashMap<>();
    for (String v : votes) {
        count.merge(v, 1, Integer::sum);
        ops++;
        if (count.get(v) > votes.size() / 2) return v;
    }
    return null;
}''', M12J))
prog('tr12_hermit', 'cpp', cpp('''string leader(vector<string> s, long long& ops) {
    sort(s.begin(), s.end(), [&](const string& a, const string& b) { ops++; return a < b; });
    return s[s.size() / 2];
}''', M12C))
prog('tr12_hermit', 'java', java('''static long ops = 0;

static String leader(List<String> votes) {
    List<String> s = new ArrayList<>(votes);
    s.sort((a, b) -> { ops++; return a.compareTo(b); });
    return s.get(s.size() / 2);
}''', M12J))
prog('tr12_justice', 'cpp', cpp('''string leader(const vector<string>& votes, long long& ops) {
    string cand;
    int count = 0;
    for (const string& v : votes) {
        ops++;
        if (count == 0) cand = v;
        count += (v == cand) ? 1 : -1;
    }
    return cand;
}''', M12C))
prog('tr12_justice', 'java', java('''static long ops = 0;

static String leader(List<String> votes) {
    String cand = null;
    int count = 0;
    for (String v : votes) {
        ops++;
        if (count == 0) cand = v;
        count += v.equals(cand) ? 1 : -1;
    }
    return cand;
}''', M12J))
out('tr12_magician_s1', 'cpp', cpp(cmain('''map<string, int> count;
for (string v : {"a", "b", "a", "c", "a"}) count[v]++;
auto best = max_element(count.begin(), count.end(), [](auto& x, auto& y) { return x.second < y.second; });
cout << best->first << " " << boolalpha << (count["a"] > 5 / 2) << endl;''')), ['a true', 'a false', 'c true', '3 true'],
    e='max_element with a comparator on .second finds the entry with the highest count: a (3 votes). 3 > 5 / 2 = 2 (integer division).')
out('tr12_magician_s1', 'java', java('', '''Map<String, Integer> count = new HashMap<>();
for (String v : new String[]{"a", "b", "a", "c", "a"}) count.merge(v, 1, Integer::sum);
String best = Collections.max(count.entrySet(), Map.Entry.comparingByValue()).getKey();
System.out.println(best + " " + (count.get("a") > 5 / 2));'''), ['a true', 'a false', 'c true', '3 true'],
    e='Collections.max over entries compared by value finds a (3 votes). 3 > 5 / 2 = 2 (integer division).')
code('tr12_magician_s2', 'cpp', cpp('''string leader(const vector<string>& votes) {
    unordered_map<string, int> count;
    for (const string& v : votes) {
        count[v]++;
        @@
            return v;
    }
    return "";
}''', cmain('cout << leader({"Gargey", "Bhindi", "Gargey", "Momo", "Gargey"}) << endl;')), 'if (count[v] > (int)votes.size() / 2)',
     [(r'^if\(count\[v\]>(\(int\))?votes\.size\(\)/2\)$', 'if (count[v] > (int)votes.size() / 2)')], task='Write the if line: count[v] is more than half of votes.size() (no braces).',
     why='The (int) cast avoids a signed/unsigned comparison warning, because size() is unsigned. Output: Gargey.', alts=['if (count[v] > votes.size() / 2)'], wrong=['if (count[v] >= (int)votes.size() / 2)'])
code('tr12_magician_s2', 'java', java('''static String leader(List<String> votes) {
    Map<String, Integer> count = new HashMap<>();
    for (String v : votes) {
        count.merge(v, 1, Integer::sum);
        @@
            return v;
    }
    return null;
}''', 'System.out.println(leader(List.of("Gargey", "Bhindi", "Gargey", "Momo", "Gargey")));'), 'if (count.get(v) > votes.size() / 2)',
     [(r'^if\(count\.get\(v\)>votes\.size\(\)/2\)$', 'if (count.get(v) > votes.size() / 2)')], task='Write the if line: v\'s count is more than half of votes.size() (no braces).', wrong=['if (count.get(v) >= votes.size() / 2)'])
code('tr12_hermit_s2', 'cpp', cpp('''string leader(vector<string> s) {
    sort(s.begin(), s.end());
    @@
}''', cmain('cout << leader({"Gargey", "Bhindi", "Gargey", "Momo", "Gargey"}) << endl;')), 'return s[s.size() / 2];',
     [(r'^return s(\[s\.size\(\)/2\]|\.at\(s\.size\(\)/2\));$', 'return s[s.size() / 2];')], task='Return the vote in the middle seat.', wrong=['return s[0];'])
code('tr12_hermit_s2', 'java', java('''static String leader(List<String> votes) {
    List<String> s = new ArrayList<>(votes);
    Collections.sort(s);
    @@
}''', 'System.out.println(leader(List.of("Gargey", "Bhindi", "Gargey", "Momo", "Gargey")));'), 'return s.get(s.size() / 2);',
     [(r'^return s\.get\(s\.size\(\)/2\);$', 'return s.get(s.size() / 2);')], task='Return the vote in the middle seat.', wrong=['return s.get(0);', 'return s[s.size() / 2];'])
code('tr12_justice_s2', 'cpp', cpp('''string leader(const vector<string>& votes) {
    string cand;
    int count = 0;
    for (const string& v : votes) {
        @@
            cand = v;
        count += (v == cand) ? 1 : -1;
    }
    return cand;
}''', cmain('cout << leader({"Gargey", "Bhindi", "Gargey", "Momo", "Gargey"}) << endl;')), 'if (count == 0)',
     [(r'^if\((count==0|!count)\)$', 'if (count == 0)')], task='Write the if line: count is 0 (no braces).', alts=['if (!count)'], wrong=['if (count < 0)'])
code('tr12_justice_s2', 'java', java('''static String leader(List<String> votes) {
    String cand = null;
    int count = 0;
    for (String v : votes) {
        @@
            cand = v;
        count += v.equals(cand) ? 1 : -1;
    }
    return cand;
}''', 'System.out.println(leader(List.of("Gargey", "Bhindi", "Gargey", "Momo", "Gargey")));'), 'if (count == 0)',
     [(r'^if\(count==0\)$', 'if (count == 0)')], task='Write the if line: count is 0 (no braces).', why='Java compares Strings with equals (used below). Output: Gargey.', wrong=['if (count < 0)'])
