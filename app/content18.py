"""C++ and Java versions of Tarot Trials 1–6 (v1.25): every card program, plus language-specific code, output and
question steps. Programs keep the same algorithm and the same qi counting as the Python cards. Checked by verify13.py."""
from langkit import cpp, cmain, java, prog, step, code, out

# ======================================================================================================
# tr1 Two Sum
M1C = cmain('''vector<int> stones = {11, 2, 15, 7, 4, 9};
long long ops = 0;
auto p = two_sum(stones, 9, ops);
printf("pair for 9: (%d, %d)\\n", p.first, p.second);
vector<int> big;
for (int x = 1; x < 4000; x += 2) big.push_back(x);
ops = 0;
p = two_sum(big, 7996, ops);
printf("big test, 2000 stones: (%d, %d) | qi spent: %lld\\n", p.first, p.second, ops);''')
M1J = '''int[] stones = {11, 2, 15, 7, 4, 9};
int[] p = twoSum(stones, 9);
System.out.println("pair for 9: (" + p[0] + ", " + p[1] + ")");
int[] big = new int[2000];
for (int k = 0; k < 2000; k++) big[k] = 2 * k + 1;
ops = 0;
p = twoSum(big, 7996);
System.out.println("big test, 2000 stones: (" + p[0] + ", " + p[1] + ") | qi spent: " + ops);'''

prog('tr1_fool', 'cpp', cpp('''pair<int, int> two_sum(const vector<int>& nums, int target, long long& ops) {
    for (int i = 0; i < (int)nums.size(); i++)
        for (int j = i + 1; j < (int)nums.size(); j++) {
            ops++;
            if (nums[i] + nums[j] == target) return {i, j};
        }
    return {-1, -1};
}''', M1C))
prog('tr1_fool', 'java', java('''static long ops = 0;

static int[] twoSum(int[] nums, int target) {
    for (int i = 0; i < nums.length; i++)
        for (int j = i + 1; j < nums.length; j++) {
            ops++;
            if (nums[i] + nums[j] == target) return new int[]{i, j};
        }
    return new int[]{-1, -1};
}''', M1J))
prog('tr1_magician', 'cpp', cpp('''pair<int, int> two_sum(const vector<int>& nums, int target, long long& ops) {
    unordered_map<int, int> seen;
    for (int i = 0; i < (int)nums.size(); i++) {
        ops++;
        auto it = seen.find(target - nums[i]);
        if (it != seen.end()) return {it->second, i};
        seen[nums[i]] = i;
    }
    return {-1, -1};
}''', M1C))
prog('tr1_magician', 'java', java('''static long ops = 0;

static int[] twoSum(int[] nums, int target) {
    Map<Integer, Integer> seen = new HashMap<>();
    for (int i = 0; i < nums.length; i++) {
        ops++;
        Integer j = seen.get(target - nums[i]);
        if (j != null) return new int[]{j, i};
        seen.put(nums[i], i);
    }
    return new int[]{-1, -1};
}''', M1J))
prog('tr1_lovers', 'cpp', cpp('''pair<int, int> two_sum(const vector<int>& nums, int target, long long& ops) {
    vector<pair<int, int>> v;
    for (int i = 0; i < (int)nums.size(); i++) v.push_back({nums[i], i});
    sort(v.begin(), v.end(), [&](const pair<int, int>& a, const pair<int, int>& b) { ops++; return a < b; });
    int lo = 0, hi = (int)v.size() - 1;
    while (lo < hi) {
        ops++;
        int s = v[lo].first + v[hi].first;
        if (s == target) return {min(v[lo].second, v[hi].second), max(v[lo].second, v[hi].second)};
        if (s < target) lo++;
        else hi--;
    }
    return {-1, -1};
}''', M1C))
prog('tr1_lovers', 'java', java('''static long ops = 0;

static int[] twoSum(int[] nums, int target) {
    Integer[] idx = new Integer[nums.length];
    for (int i = 0; i < nums.length; i++) idx[i] = i;
    Arrays.sort(idx, (a, b) -> { ops++; return Integer.compare(nums[a], nums[b]); });
    int lo = 0, hi = nums.length - 1;
    while (lo < hi) {
        ops++;
        int s = nums[idx[lo]] + nums[idx[hi]];
        if (s == target) return new int[]{Math.min(idx[lo], idx[hi]), Math.max(idx[lo], idx[hi])};
        if (s < target) lo++;
        else hi--;
    }
    return new int[]{-1, -1};
}''', M1J))
prog('tr1_tower', 'cpp', cpp('''struct Node {
    int v, i;
    Node *left = nullptr, *right = nullptr;
    Node(int v, int i) : v(v), i(i) {}
};

pair<int, int> two_sum(const vector<int>& nums, int target, long long& ops) {
    Node* root = nullptr;  // nodes are never freed: fine for a short program
    for (int i = 0; i < (int)nums.size(); i++) {
        int x = nums[i], need = target - x;
        for (Node* n = root; n; n = need < n->v ? n->left : n->right) {
            ops++;
            if (n->v == need) return {n->i, i};
        }
        Node* fresh = new Node(x, i);
        if (!root) { root = fresh; continue; }
        for (Node* cur = root;;) {
            ops++;
            Node*& next = x < cur->v ? cur->left : cur->right;
            if (!next) { next = fresh; break; }
            cur = next;
        }
    }
    return {-1, -1};
}''', M1C))
prog('tr1_tower', 'java', java('''static long ops = 0;

static class Node {
    int v, i;
    Node left, right;
    Node(int v, int i) { this.v = v; this.i = i; }
}

static int[] twoSum(int[] nums, int target) {
    Node root = null;
    for (int i = 0; i < nums.length; i++) {
        int x = nums[i], need = target - x;
        for (Node n = root; n != null; n = need < n.v ? n.left : n.right) {
            ops++;
            if (n.v == need) return new int[]{n.i, i};
        }
        Node fresh = new Node(x, i);
        if (root == null) { root = fresh; continue; }
        Node cur = root;
        while (true) {
            ops++;
            if (x < cur.v) {
                if (cur.left == null) { cur.left = fresh; break; }
                cur = cur.left;
            } else {
                if (cur.right == null) { cur.right = fresh; break; }
                cur = cur.right;
            }
        }
    }
    return new int[]{-1, -1};
}''', M1J))

code('tr1_fool_s2', 'cpp', cpp('''pair<int, int> two_sum(const vector<int>& nums, int target) {
    for (int i = 0; i < (int)nums.size(); i++) {
        @@
            if (nums[i] + nums[j] == target) return {i, j};
        }
    }
    return {-1, -1};
}''', cmain('''auto p = two_sum({11, 2, 15, 7}, 9);
printf("(%d, %d)\\n", p.first, p.second);''')),
     'for (int j = i + 1; j < (int)nums.size(); j++) {',
     [(r'^for\(int j=i\+1;j<(\(int\))?nums\.size\(\);(j\+\+|\+\+j)\)\{$', 'for (int j = i + 1; j < (int)nums.size(); j++) {')],
     task='Write the inner for loop header: j from i + 1 while j < nums.size(), ending with {.',
     alts=['for (int j = i + 1; j < nums.size(); ++j) {'], wrong=['for (int j = 0; j < (int)nums.size(); j++) {', 'for (int j = i; j < (int)nums.size(); j++) {'])
code('tr1_fool_s2', 'java', java('''static int[] twoSum(int[] nums, int target) {
    for (int i = 0; i < nums.length; i++) {
        @@
            if (nums[i] + nums[j] == target) return new int[]{i, j};
        }
    }
    return new int[]{-1, -1};
}''', '''int[] p = twoSum(new int[]{11, 2, 15, 7}, 9);
System.out.println("(" + p[0] + ", " + p[1] + ")");'''),
     'for (int j = i + 1; j < nums.length; j++) {',
     [(r'^for\(int j=i\+1;j<nums\.length;(j\+\+|\+\+j)\)\{$', 'for (int j = i + 1; j < nums.length; j++) {')],
     task='Write the inner for loop header: j from i + 1 while j < nums.length, ending with {.',
     wrong=['for (int j = 0; j < nums.length; j++) {'])
code('tr1_magician_s2', 'cpp', cpp('''pair<int, int> two_sum(const vector<int>& nums, int target) {
    unordered_map<int, int> seen;
    for (int i = 0; i < (int)nums.size(); i++) {
        @@
            return {seen[target - nums[i]], i};
        seen[nums[i]] = i;
    }
    return {-1, -1};
}''', cmain('''auto p = two_sum({11, 2, 15, 7}, 9);
printf("(%d, %d)\\n", p.first, p.second);''')),
     'if (seen.count(target - nums[i]))',
     [(r'^if\(seen\.(count\(target-nums\[i\]\)(>0)?|contains\(target-nums\[i\]\)|find\(target-nums\[i\]\)!=seen\.end\(\))\)$', 'if (seen.count(target - nums[i]))')],
     task='Write the if line: is target - nums[i] already a key in seen? (no braces)',
     alts=['if (seen.find(target - nums[i]) != seen.end())', 'if (seen.contains(target - nums[i]))'], wrong=['if (seen.count(nums[i]))', 'if (seen[target - nums[i]])'])
code('tr1_magician_s2', 'java', java('''static int[] twoSum(int[] nums, int target) {
    Map<Integer, Integer> seen = new HashMap<>();
    for (int i = 0; i < nums.length; i++) {
        @@
            return new int[]{seen.get(target - nums[i]), i};
        seen.put(nums[i], i);
    }
    return new int[]{-1, -1};
}''', '''int[] p = twoSum(new int[]{11, 2, 15, 7}, 9);
System.out.println("(" + p[0] + ", " + p[1] + ")");'''),
     'if (seen.containsKey(target - nums[i]))',
     [(r'^if\(seen\.containskey\(target-nums\[i\]\)\)$', 'if (seen.containsKey(target - nums[i]))')],
     task='Write the if line: is target - nums[i] already a key in seen? (no braces)', wrong=['if (seen.containsKey(nums[i]))', 'if (seen.contains(target - nums[i]))'])
out('tr1_lovers_s1', 'cpp', cpp(cmain('''vector<int> nums = {1, 3, 4, 6, 9};
int lo = 0, hi = nums.size() - 1, target = 13;
string moves;
while (lo < hi) {
    int s = nums[lo] + nums[hi];
    if (s == target) break;
    if (s < target) { lo++; moves += " lo"; }
    else { hi--; moves += " hi"; }
}
cout << nums[lo] << " " << nums[hi] << " |" << moves << endl;''')),
    ['4 9 | lo lo', '3 9 | lo', '4 9 | hi lo', '6 9 | lo lo lo'])
out('tr1_lovers_s1', 'java', java('', '''int[] nums = {1, 3, 4, 6, 9};
int lo = 0, hi = nums.length - 1, target = 13;
String moves = "";
while (lo < hi) {
    int s = nums[lo] + nums[hi];
    if (s == target) break;
    if (s < target) { lo++; moves += " lo"; }
    else { hi--; moves += " hi"; }
}
System.out.println(nums[lo] + " " + nums[hi] + " |" + moves);'''),
    ['4 9 | lo lo', '3 9 | lo', '4 9 | hi lo', '6 9 | lo lo lo'])
code('tr1_lovers_s2', 'cpp', cpp('''bool has_pair(vector<int> nums, int target) {
    sort(nums.begin(), nums.end());
    int lo = 0, hi = (int)nums.size() - 1;
    while (lo < hi) {
        int s = nums[lo] + nums[hi];
        if (s == target) return true;
        @@
        else hi--;
    }
    return false;
}''', cmain('''cout << boolalpha << has_pair({11, 2, 15, 7}, 9) << " " << has_pair({1, 2}, 9) << endl;''')),
     'if (s < target) lo++;', [(r'^if\(s<target\)(lo\+\+|\+\+lo|lo\+=1);$', 'if (s < target) lo++;')],
     task='One line: if s is less than target, move lo one step right.', alts=['if (s < target) ++lo;'], wrong=['if (s > target) lo++;', 'if (s < target) hi--;'])
code('tr1_lovers_s2', 'java', java('''static boolean hasPair(int[] nums, int target) {
    Arrays.sort(nums);
    int lo = 0, hi = nums.length - 1;
    while (lo < hi) {
        int s = nums[lo] + nums[hi];
        if (s == target) return true;
        @@
        else hi--;
    }
    return false;
}''', 'System.out.println(hasPair(new int[]{11, 2, 15, 7}, 9) + " " + hasPair(new int[]{1, 2}, 9));'),
     'if (s < target) lo++;', [(r'^if\(s<target\)(lo\+\+|\+\+lo|lo\+=1);$', 'if (s < target) lo++;')],
     task='One line: if s is less than target, move lo one step right.', wrong=['if (s > target) lo++;'])
code('tr1_tower_s2', 'cpp', cpp('''struct Node {
    int v;
    Node *left = nullptr, *right = nullptr;
    Node(int v) : v(v) {}
};

Node* insert(Node* root, int v) {
    if (!root) return new Node(v);
    if (v < root->v)
        @@
    else
        root->right = insert(root->right, v);
    return root;
}''', cmain('''Node* root = nullptr;
for (int x : {7, 2, 11}) root = insert(root, x);
printf("%d %d %d\\n", root->v, root->left->v, root->right->v);''')),
     'root->left = insert(root->left, v);', [(r'^root->left=insert\(root->left,v\);$', 'root->left = insert(root->left, v);')],
     task='Set root->left to the result of inserting v into root->left.', wrong=['insert(root->left, v);', 'root->left = new Node(v);'])
code('tr1_tower_s2', 'java', java('''static class Node {
    int v;
    Node left, right;
    Node(int v) { this.v = v; }
}

static Node insert(Node root, int v) {
    if (root == null) return new Node(v);
    if (v < root.v)
        @@
    else
        root.right = insert(root.right, v);
    return root;
}''', '''Node root = null;
for (int x : new int[]{7, 2, 11}) root = insert(root, x);
System.out.println(root.v + " " + root.left.v + " " + root.right.v);'''),
     'root.left = insert(root.left, v);', [(r'^root\.left=insert\(root\.left,v\);$', 'root.left = insert(root.left, v);')],
     task='Set root.left to the result of inserting v into root.left.', wrong=['insert(root.left, v);'])

# ======================================================================================================
# tr2 duplicates
M2C = cmain('''vector<int> ids = {4, 8, 15, 16, 23, 8};
long long ops = 0;
printf("impostor id: %d\\n", find_dup(ids, ops));
vector<int> big(3000);
iota(big.begin(), big.end(), 0);
big.push_back(2999);
ops = 0;
int d = find_dup(big, ops);
printf("big test, 3001 disciples: %d | qi spent: %lld\\n", d, ops);''')
M2J = '''int[] ids = {4, 8, 15, 16, 23, 8};
System.out.println("impostor id: " + findDup(ids));
int[] big = new int[3001];
for (int k = 0; k < 3000; k++) big[k] = k;
big[3000] = 2999;
ops = 0;
int d = findDup(big);
System.out.println("big test, 3001 disciples: " + d + " | qi spent: " + ops);'''
prog('tr2_fool', 'cpp', cpp('''int find_dup(const vector<int>& nums, long long& ops) {
    for (int i = 0; i < (int)nums.size(); i++)
        for (int j = i + 1; j < (int)nums.size(); j++) {
            ops++;
            if (nums[i] == nums[j]) return nums[i];
        }
    return -1;
}''', M2C))
prog('tr2_fool', 'java', java('''static long ops = 0;

static int findDup(int[] nums) {
    for (int i = 0; i < nums.length; i++)
        for (int j = i + 1; j < nums.length; j++) {
            ops++;
            if (nums[i] == nums[j]) return nums[i];
        }
    return -1;
}''', M2J))
prog('tr2_hermit', 'cpp', cpp('''int find_dup(vector<int> s, long long& ops) {
    sort(s.begin(), s.end(), [&](int a, int b) { ops++; return a < b; });
    for (int k = 1; k < (int)s.size(); k++) {
        ops++;
        if (s[k] == s[k - 1]) return s[k];
    }
    return -1;
}''', M2C))
prog('tr2_hermit', 'java', java('''static long ops = 0;

static int findDup(int[] nums) {
    Integer[] s = new Integer[nums.length];
    for (int i = 0; i < nums.length; i++) s[i] = nums[i];
    Arrays.sort(s, (a, b) -> { ops++; return Integer.compare(a, b); });
    for (int k = 1; k < s.length; k++) {
        ops++;
        if (s[k].equals(s[k - 1])) return s[k];
    }
    return -1;
}''', M2J))
prog('tr2_star', 'cpp', cpp('''int find_dup(const vector<int>& nums, long long& ops) {
    unordered_set<int> seen;
    for (int x : nums) {
        ops++;
        if (seen.count(x)) return x;
        seen.insert(x);
    }
    return -1;
}''', M2C))
prog('tr2_star', 'java', java('''static long ops = 0;

static int findDup(int[] nums) {
    Set<Integer> seen = new HashSet<>();
    for (int x : nums) {
        ops++;
        if (seen.contains(x)) return x;
        seen.add(x);
    }
    return -1;
}''', M2J))
prog('tr2_wheel', 'cpp', cpp('''int find_dup(const vector<int>& nums, long long& ops) {
    ops += nums.size();
    vector<bool> seen(*max_element(nums.begin(), nums.end()) + 1, false);
    for (int x : nums) {
        ops++;
        if (seen[x]) return x;
        seen[x] = true;
    }
    return -1;
}''', M2C))
prog('tr2_wheel', 'java', java('''static long ops = 0;

static int findDup(int[] nums) {
    ops += nums.length;
    int max = Arrays.stream(nums).max().getAsInt();
    boolean[] seen = new boolean[max + 1];
    for (int x : nums) {
        ops++;
        if (seen[x]) return x;
        seen[x] = true;
    }
    return -1;
}''', M2J))
code('tr2_fool_s2', 'cpp', cpp('''int find_dup(const vector<int>& nums) {
    for (int i = 0; i < (int)nums.size(); i++)
        for (int j = i + 1; j < (int)nums.size(); j++)
            @@
                return nums[i];
    return -1;
}''', cmain('printf("%d\\n", find_dup({4, 8, 15, 8}));')),
     'if (nums[i] == nums[j])', [(r'^if\(nums\[i\]==nums\[j\]\)$', 'if (nums[i] == nums[j])')],
     task='Write the if line comparing nums[i] with nums[j] (no braces).', wrong=['if (nums[i] = nums[j])', 'if (i == j)'])
code('tr2_fool_s2', 'java', java('''static int findDup(int[] nums) {
    for (int i = 0; i < nums.length; i++)
        for (int j = i + 1; j < nums.length; j++)
            @@
                return nums[i];
    return -1;
}''', 'System.out.println(findDup(new int[]{4, 8, 15, 8}));'),
     'if (nums[i] == nums[j])', [(r'^if\(nums\[i\]==nums\[j\]\)$', 'if (nums[i] == nums[j])')],
     task='Write the if line comparing nums[i] with nums[j] (no braces).', wrong=['if (nums[i] = nums[j])'])
out('tr2_hermit_s1', 'cpp', cpp(cmain('''vector<int> s = {4, 8, 15, 8, 4};
sort(s.begin(), s.end());
for (int k = 1; k < (int)s.size(); k++)
    if (s[k] == s[k - 1]) cout << s[k] << " ";
cout << "| first: " << s[0] << endl;''')),
    ['4 8 | first: 4', '8 4 | first: 4', '4 4 8 8 | first: 4', '4 8 | first: 15'],
    e='Sorted: 4 4 8 8 15. The neighbour pairs that match are the 4s and then the 8s.')
out('tr2_hermit_s1', 'java', java('', '''int[] s = {4, 8, 15, 8, 4};
Arrays.sort(s);
StringBuilder dup = new StringBuilder();
for (int k = 1; k < s.length; k++)
    if (s[k] == s[k - 1]) dup.append(s[k]).append(" ");
System.out.println(dup + "| first: " + s[0]);'''),
    ['4 8 | first: 4', '8 4 | first: 4', '4 4 8 8 | first: 4', '4 8 | first: 15'],
    e='Sorted: 4 4 8 8 15. The neighbour pairs that match are the 4s and then the 8s.')
code('tr2_hermit_s2', 'cpp', cpp('''int find_dup(vector<int> s) {
    sort(s.begin(), s.end());
    for (int k = 1; k < (int)s.size(); k++)
        @@
            return s[k];
    return -1;
}''', cmain('printf("%d\\n", find_dup({23, 8, 15, 8}));')),
     'if (s[k] == s[k - 1])', [(r'^if\(s\[k\]==s\[k-1\]\)$', 'if (s[k] == s[k - 1])')],
     task='Write the if line comparing s[k] with s[k - 1] (no braces).', wrong=['if (s[k] == s[k + 1])'])
code('tr2_hermit_s2', 'java', java('''static int findDup(int[] s) {
    Arrays.sort(s);
    for (int k = 1; k < s.length; k++)
        @@
            return s[k];
    return -1;
}''', 'System.out.println(findDup(new int[]{23, 8, 15, 8}));'),
     'if (s[k] == s[k - 1])', [(r'^if\(s\[k\]==s\[k-1\]\)$', 'if (s[k] == s[k - 1])')],
     task='Write the if line comparing s[k] with s[k - 1] (no braces).', wrong=['if (s[k] == s[k + 1])'])
code('tr2_star_s2', 'cpp', cpp('''int find_dup(const vector<int>& nums) {
    unordered_set<int> seen;
    for (int x : nums) {
        if (seen.count(x)) return x;
        @@
    }
    return -1;
}''', cmain('printf("%d\\n", find_dup({4, 8, 15, 8}));')),
     'seen.insert(x);', [(r'^seen\.(insert|emplace)\(x\);$', 'seen.insert(x);')],
     task='Add x to the set seen.', why='C++ sets use insert. Output: 8.', alts=['seen.emplace(x);'], wrong=['seen.push_back(x);', 'seen.add(x);'])
code('tr2_star_s2', 'java', java('''static int findDup(int[] nums) {
    Set<Integer> seen = new HashSet<>();
    for (int x : nums) {
        if (seen.contains(x)) return x;
        @@
    }
    return -1;
}''', 'System.out.println(findDup(new int[]{4, 8, 15, 8}));'),
     'seen.add(x);', [(r'^seen\.add\(x\);$', 'seen.add(x);')],
     task='Add x to the set seen.', why='Java sets use add (and add returns false if x was already there, which is another way to spot the repeat). Output: 8.', wrong=['seen.put(x);', 'seen.insert(x);'])
code('tr2_wheel_s2', 'cpp', cpp('''int find_dup(const vector<int>& nums) {
    vector<bool> seen(*max_element(nums.begin(), nums.end()) + 1, false);
    for (int x : nums) {
        if (seen[x]) return x;
        @@
    }
    return -1;
}''', cmain('printf("%d\\n", find_dup({4, 8, 15, 8}));')),
     'seen[x] = true;', [(r'^seen\[x\]=true;$', 'seen[x] = true;')], task='Mark slot x as seen.', wrong=['seen.push_back(x);', 'seen[x] == true;'])
code('tr2_wheel_s2', 'java', java('''static int findDup(int[] nums) {
    boolean[] seen = new boolean[Arrays.stream(nums).max().getAsInt() + 1];
    for (int x : nums) {
        if (seen[x]) return x;
        @@
    }
    return -1;
}''', 'System.out.println(findDup(new int[]{4, 8, 15, 8}));'),
     'seen[x] = true;', [(r'^seen\[x\]=true;$', 'seen[x] = true;')], task='Mark slot x as seen.', wrong=['seen[x] == true;'])

# ======================================================================================================
# tr3 reverse
PRINTV = '''template <typename T>
void show(const string& label, const vector<T>& v, int n) {
    cout << label << "[";
    for (int i = 0; i < n && i < (int)v.size(); i++) cout << (i ? ", " : "") << v[i];
    cout << "]";
}'''
M3C = cmain('''vector<string> scroll = {"dao", "the", "is", "rizz"};
long long ops = 0;
show("decoded: ", reverse_seq(scroll, ops), 4);
cout << endl;
vector<int> big(500);
iota(big.begin(), big.end(), 0);
ops = 0;
show("big test, 500 words: ", reverse_seq(big, ops), 3);
cout << " | qi spent: " << ops << endl;''')
M3J = '''List<String> scroll = new ArrayList<>(List.of("dao", "the", "is", "rizz"));
System.out.println("decoded: " + reverse(scroll));
List<Integer> big = new ArrayList<>();
for (int k = 0; k < 500; k++) big.add(k);
ops = 0;
List<Integer> out = reverse(big);
System.out.println("big test, 500 words: " + out.subList(0, 3) + " | qi spent: " + ops);'''
prog('tr3_emperor', 'cpp', cpp(PRINTV, '''template <typename T>
vector<T> reverse_seq(const vector<T>& words, long long& ops) {
    stack<T> st;
    vector<T> out;
    for (const T& w : words) { st.push(w); ops++; }
    while (!st.empty()) { out.push_back(st.top()); st.pop(); ops++; }
    return out;
}''', M3C))
prog('tr3_emperor', 'java', java('''static long ops = 0;

static <T> List<T> reverse(List<T> words) {
    Deque<T> stack = new ArrayDeque<>();
    List<T> out = new ArrayList<>();
    for (T w : words) { stack.push(w); ops++; }
    while (!stack.isEmpty()) { out.add(stack.pop()); ops++; }
    return out;
}''', M3J))
prog('tr3_justice', 'cpp', cpp(PRINTV, '''template <typename T>
vector<T> reverse_seq(vector<T> words, long long& ops) {
    int lo = 0, hi = (int)words.size() - 1;
    while (lo < hi) {
        swap(words[lo], words[hi]);
        lo++;
        hi--;
        ops++;
    }
    return words;
}''', M3C))
prog('tr3_justice', 'java', java('''static long ops = 0;

static <T> List<T> reverse(List<T> words) {
    int lo = 0, hi = words.size() - 1;
    while (lo < hi) {
        T tmp = words.get(lo);
        words.set(lo, words.get(hi));
        words.set(hi, tmp);
        lo++;
        hi--;
        ops++;
    }
    return words;
}''', M3J))
prog('tr3_hanged', 'cpp', cpp(PRINTV, '''template <typename T>
struct Node {
    T v;
    Node* next;
};

template <typename T>
vector<T> reverse_seq(const vector<T>& words, long long& ops) {
    Node<T>* head = nullptr;
    for (int i = (int)words.size() - 1; i >= 0; i--) head = new Node<T>{words[i], head};
    Node<T>*prev = nullptr, *cur = head;
    while (cur) {
        Node<T>* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
        ops++;
    }
    vector<T> out;
    while (prev) {
        out.push_back(prev->v);
        Node<T>* dead = prev;
        prev = prev->next;
        delete dead;
    }
    return out;
}''', M3C))
prog('tr3_hanged', 'java', java('''static long ops = 0;

static class Node<T> {
    T v;
    Node<T> next;
    Node(T v, Node<T> next) { this.v = v; this.next = next; }
}

static <T> List<T> reverse(List<T> words) {
    Node<T> head = null;
    for (int i = words.size() - 1; i >= 0; i--) head = new Node<>(words.get(i), head);
    Node<T> prev = null, cur = head;
    while (cur != null) {
        Node<T> nxt = cur.next;
        cur.next = prev;
        prev = cur;
        cur = nxt;
        ops++;
    }
    List<T> out = new ArrayList<>();
    for (Node<T> n = prev; n != null; n = n.next) out.add(n.v);
    return out;
}''', M3J))
prog('tr3_death', 'cpp', cpp(PRINTV, '''template <typename T>
void go(vector<T>& words, int lo, int hi, long long& ops) {
    if (lo >= hi) return;
    swap(words[lo], words[hi]);
    ops++;
    go(words, lo + 1, hi - 1, ops);
}

template <typename T>
vector<T> reverse_seq(vector<T> words, long long& ops) {
    go(words, 0, (int)words.size() - 1, ops);
    return words;
}''', M3C))
prog('tr3_death', 'java', java('''static long ops = 0;

static <T> void go(List<T> words, int lo, int hi) {
    if (lo >= hi) return;
    T tmp = words.get(lo);
    words.set(lo, words.get(hi));
    words.set(hi, tmp);
    ops++;
    go(words, lo + 1, hi - 1);
}

static <T> List<T> reverse(List<T> words) {
    go(words, 0, words.size() - 1);
    return words;
}''', M3J))
code('tr3_emperor_s2', 'cpp', cpp('''vector<string> reverse_words(vector<string> words) {
    stack<string> st;
    for (auto& w : words) st.push(w);
    vector<string> out;
    while (!st.empty()) {
        @@
        st.pop();
    }
    return out;
}''', cmain('''for (auto& w : reverse_words({"dao", "the", "is", "rizz"})) cout << w << " ";
cout << endl;''')),
     'out.push_back(st.top());', [(r'^out\.(push_back|emplace_back)\(st\.top\(\)\);$', 'out.push_back(st.top());')],
     task='Copy the top of the stack to the end of out. (In C++, top() reads it and pop() removes it.)',
     why='C++ splits "read the top" (top) from "remove it" (pop). Output: rizz is the dao.', wrong=['out.push_back(st.pop());', 'out.push_back(st.front());'])
code('tr3_emperor_s2', 'java', java('''static List<String> reverse(List<String> words) {
    Deque<String> stack = new ArrayDeque<>();
    for (String w : words) stack.push(w);
    List<String> out = new ArrayList<>();
    while (!stack.isEmpty()) {
        @@
    }
    return out;
}''', 'System.out.println(reverse(List.of("dao", "the", "is", "rizz")));'),
     'out.add(stack.pop());', [(r'^out\.add\(stack\.pop\(\)\);$', 'out.add(stack.pop());')],
     task='Pop from the stack and add the word to out (one line).', why='ArrayDeque used as a stack: push and pop work at the same end. Output: [rizz, is, the, dao].', wrong=['out.add(stack.poll());'.replace('poll', 'peek'), 'out.add(stack);'])
out('tr3_justice_s1', 'cpp', cpp(cmain('''vector<int> a = {1, 2, 3, 4, 5};
int lo = 0, hi = a.size() - 1, swaps = 0;
while (lo < hi) {
    swap(a[lo], a[hi]);
    lo++, hi--, swaps++;
}
for (int x : a) cout << x << " ";
cout << swaps << endl;''')),
    ['5 4 3 2 1 2', '5 4 3 2 1 5', '5 2 3 4 1 1', '5 4 3 2 1 3'])
out('tr3_justice_s1', 'java', java('', '''int[] a = {1, 2, 3, 4, 5};
int lo = 0, hi = a.length - 1, swaps = 0;
while (lo < hi) {
    int t = a[lo]; a[lo] = a[hi]; a[hi] = t;
    lo++; hi--; swaps++;
}
System.out.println(Arrays.toString(a) + " " + swaps);'''),
    ['[5, 4, 3, 2, 1] 2', '[5, 4, 3, 2, 1] 5', '[5, 2, 3, 4, 1] 1', '[5, 4, 3, 2, 1] 3'])
code('tr3_justice_s2', 'cpp', cpp('''void reverse_words(vector<string>& a) {
    int lo = 0, hi = (int)a.size() - 1;
    while (lo < hi) {
        @@
        lo++;
        hi--;
    }
}''', cmain('''vector<string> a = {"dao", "the", "is", "rizz"};
reverse_words(a);
for (auto& w : a) cout << w << " ";
cout << endl;''')),
     'swap(a[lo], a[hi]);', [(r'^(std::)?swap\(a\[(lo\],a\[hi|hi\],a\[lo)\]\);$', 'swap(a[lo], a[hi]);')],
     task='Swap a[lo] and a[hi] (one line, use std::swap).', why='std::swap exchanges two values in place. Output: rizz is the dao.',
     alts=['std::swap(a[lo], a[hi]);'], wrong=['a[lo] = a[hi];', 'swap(a[lo], a[lo]);'])
code('tr3_justice_s2', 'java', java('''static void reverse(String[] a) {
    int lo = 0, hi = a.length - 1;
    while (lo < hi) {
        @@
        lo++;
        hi--;
    }
}''', '''String[] a = {"dao", "the", "is", "rizz"};
reverse(a);
System.out.println(String.join(" ", a));'''),
     'String t = a[lo];\na[lo] = a[hi];\na[hi] = t;',
     [(r'string (\w+)=a\[lo\];', 'First save a[lo] in a temporary: String t = a[lo];'), (r'a\[lo\]=a\[hi\];', 'then a[lo] = a[hi];'), (r'string (\w+)=a\[lo\];.*a\[lo\]=a\[hi\];.*a\[hi\]=\1;$', 'then a[hi] = t; (using the same temporary)')],
     task='Java has no tuple swap: swap a[lo] and a[hi] with a temporary variable (three statements).',
     why='Without the temporary, a[lo] would be overwritten before you copy it. Output: rizz is the dao.', wrong=['a[lo] = a[hi];\na[hi] = a[lo];'])
code('tr3_hanged_s2', 'cpp', cpp('''struct Node {
    string v;
    Node* next;
};''', cmain('''Node* cur = new Node{"dao", new Node{"the", new Node{"is", nullptr}}};
Node* prev = nullptr;
while (cur) {
    @@
    cur->next = prev;
    prev = cur;
    cur = nxt;
}
cout << prev->v << " " << prev->next->v << " " << prev->next->next->v << endl;''')),
     'Node* nxt = cur->next;', [(r'^(node\*|node \*|auto) ?nxt=cur->next;$', 'Node* nxt = cur->next;')],
     task='Save cur->next in a new pointer nxt (one line).', alts=['auto nxt = cur->next;'], wrong=['cur->next = nxt;', 'Node* nxt = prev;'])
code('tr3_hanged_s2', 'java', java('''static class Node {
    String v;
    Node next;
    Node(String v, Node next) { this.v = v; this.next = next; }
}''', '''Node cur = new Node("dao", new Node("the", new Node("is", null)));
Node prev = null;
while (cur != null) {
    @@
    cur.next = prev;
    prev = cur;
    cur = nxt;
}
System.out.println(prev.v + " " + prev.next.v + " " + prev.next.next.v);'''),
     'Node nxt = cur.next;', [(r'^(node|var) nxt=cur\.next;$', 'Node nxt = cur.next;')],
     task='Save cur.next in a new variable nxt (one line).', alts=['var nxt = cur.next;'], wrong=['cur.next = nxt;'])
step('tr3_death_s1', 'cpp', q='In C++, what usually happens if Death recurses once per pair on a scroll of 10,000,000 words?',
     opts=['The call stack overflows and the program crashes (often a segmentation fault)', 'It is faster than the loop', 'The compiler always turns it into a loop', 'Nothing special'], a=0,
     e='The stack is usually a few MB, and every call uses some of it. With optimisation (-O2), compilers OFTEN turn this tail call into a loop, but the language does not promise it. A loop is the safe choice.')
step('tr3_death_s1', 'java', q='In Java, what happens if Death recurses once per pair on a scroll of 10,000,000 words?',
     opts=['java.lang.StackOverflowError', 'It is faster than the loop', 'The JVM turns it into a loop automatically', 'Nothing special'], a=0,
     e='The JVM does not optimise tail calls, and each call takes a stack frame. Deep recursion throws StackOverflowError, so use the loop (Justice) for big inputs.')
code('tr3_death_s2', 'cpp', cpp('''void go(vector<int>& a, int lo, int hi) {
    @@
        return;
    swap(a[lo], a[hi]);
    go(a, lo + 1, hi - 1);
}''', cmain('''vector<int> a = {1, 2, 3, 4};
go(a, 0, 3);
for (int x : a) cout << x << " ";
cout << endl;''')),
     'if (lo >= hi)', [(r'^if\(lo>=hi\)$', 'if (lo >= hi)')], task='Write the base case if line (lo has reached or passed hi), no braces.', wrong=['if (lo == 0)', 'if (lo > hi + 1)'])
code('tr3_death_s2', 'java', java('''static void go(int[] a, int lo, int hi) {
    @@
        return;
    int t = a[lo]; a[lo] = a[hi]; a[hi] = t;
    go(a, lo + 1, hi - 1);
}''', '''int[] a = {1, 2, 3, 4};
go(a, 0, 3);
System.out.println(Arrays.toString(a));'''),
     'if (lo >= hi)', [(r'^if\(lo>=hi\)$', 'if (lo >= hi)')], task='Write the base case if line (lo has reached or passed hi), no braces.', wrong=['if (lo == 0)'])

# ======================================================================================================
# tr4 k-th largest (qi = comparisons between fighters)
M4C = cmain('''vector<int> powers = {50, 90, 20, 70, 99, 10};
long long ops = 0;
printf("3rd strongest: %d\\n", kth(powers, 3, ops));
vector<int> big;
for (int i = 0; i < 5000; i++) big.push_back((i * 7919) % 5003);
ops = 0;
int r = kth(big, 10, ops);
printf("big test, 5000 fighters, k = 10: %d | qi spent: %lld\\n", r, ops);''')
M4J = '''int[] powers = {50, 90, 20, 70, 99, 10};
System.out.println("3rd strongest: " + kth(powers, 3));
int[] big = new int[5000];
for (int i = 0; i < 5000; i++) big[i] = (i * 7919) % 5003;
ops = 0;
int r = kth(big, 10);
System.out.println("big test, 5000 fighters, k = 10: " + r + " | qi spent: " + ops);'''
prog('tr4_fool', 'cpp', cpp('''int kth(vector<int> ps, int k, long long& ops) {
    int best = 0;
    for (int round = 0; round < k; round++) {
        auto it = max_element(ps.begin(), ps.end(), [&](int a, int b) { ops++; return a < b; });
        best = *it;
        ps.erase(it);
    }
    return best;
}''', M4C))
prog('tr4_fool', 'java', java('''static long ops = 0;

static int kth(int[] nums, int k) {
    List<Integer> ps = new ArrayList<>();
    for (int x : nums) ps.add(x);
    int best = 0;
    for (int round = 0; round < k; round++) {
        int bi = 0;
        for (int i = 1; i < ps.size(); i++) {
            ops++;
            if (ps.get(i) > ps.get(bi)) bi = i;
        }
        best = ps.remove(bi);
    }
    return best;
}''', M4J))
prog('tr4_chariot', 'cpp', cpp('''int kth(vector<int> ps, int k, long long& ops) {
    sort(ps.begin(), ps.end(), [&](int a, int b) { ops++; return a > b; });
    return ps[k - 1];
}''', M4C))
prog('tr4_chariot', 'java', java('''static long ops = 0;

static int kth(int[] nums, int k) {
    Integer[] ps = new Integer[nums.length];
    for (int i = 0; i < nums.length; i++) ps[i] = nums[i];
    Arrays.sort(ps, (a, b) -> { ops++; return Integer.compare(b, a); });
    return ps[k - 1];
}''', M4J))
prog('tr4_priestess', 'cpp', cpp('''int kth(const vector<int>& nums, int k, long long& ops) {
    auto cmp = [&](int a, int b) { ops++; return a > b; };   // min-heap: the weakest on top
    priority_queue<int, vector<int>, decltype(cmp)> heap(cmp);
    for (int x : nums) {
        heap.push(x);
        if ((int)heap.size() > k) heap.pop();
    }
    return heap.top();
}''', M4C))
prog('tr4_priestess', 'java', java('''static long ops = 0;

static int kth(int[] nums, int k) {
    PriorityQueue<Integer> heap = new PriorityQueue<>((a, b) -> { ops++; return Integer.compare(a, b); });
    for (int x : nums) {
        heap.add(x);
        if (heap.size() > k) heap.poll();
    }
    return heap.peek();
}''', M4J))
code('tr4_fool_s2', 'cpp', cpp('''int kth(vector<int> ps, int k) {
    int best = 0;
    for (int round = 0; round < k; round++) {
        auto it = max_element(ps.begin(), ps.end());
        best = *it;
        @@
    }
    return best;
}''', cmain('printf("%d\\n", kth({50, 90, 20, 70, 99, 10}, 3));')),
     'ps.erase(it);', [(r'^ps\.erase\(it\);$', 'ps.erase(it);')], task='Remove the champion (the element the iterator it points to) from ps.',
     why='erase takes an iterator, and it shifts the later elements left: O(n). Output: 70.', wrong=['ps.pop_back();', 'ps.remove(it);'])
code('tr4_fool_s2', 'java', java('''static int kth(List<Integer> ps, int k) {
    int best = 0;
    for (int round = 0; round < k; round++) {
        best = Collections.max(ps);
        @@
    }
    return best;
}''', 'System.out.println(kth(new ArrayList<>(List.of(50, 90, 20, 70, 99, 10)), 3));'),
     'ps.remove(Integer.valueOf(best));', [(r'^ps\.remove\((integer\.valueof\(best\)|\(integer\)best|\(object\)best)\);$', 'ps.remove(Integer.valueOf(best));')],
     task='Remove the VALUE best from the list ps. (Careful: ps.remove(int) removes by index!)',
     why='List<Integer>.remove(int) removes by POSITION. Boxing the value with Integer.valueOf picks remove(Object). Output: 70.',
     alts=['ps.remove((Integer) best);'], wrong=['ps.remove(best);'])
step('tr4_chariot_s1', 'cpp', q='Which statements about the sorting approach are true? (Select all that apply.)',
     opts=['It costs O(n log n) whatever k is', 'After sorting in descending order, the k-th largest is at index k - 1', 'std::nth_element can find the k-th largest in O(n) on average without sorting everything', 'std::sort is stable', 'Passing the vector by value means the caller\'s vector is not changed'], a=[0, 1, 2, 4],
     e='std::sort is NOT stable (use std::stable_sort for that). nth_element is the C++ tool built for exactly this problem.')
step('tr4_chariot_s1', 'java', q='Which statements about the sorting approach are true? (Select all that apply.)',
     opts=['It costs O(n log n) whatever k is', 'After sorting in descending order, the k-th largest is at index k - 1', 'Sorting objects (Integer[]) with Arrays.sort is stable', 'Arrays.sort(int[]) accepts a custom comparator', 'Arrays.sort changes the array it is given'], a=[0, 1, 2, 4],
     e='A comparator needs an object array (Integer[]), not int[]. Object sorting uses a stable merge sort (TimSort); primitive sorting uses a dual-pivot quicksort.')
code('tr4_chariot_s2', 'cpp', cpp('''int kth(vector<int> nums, int k) {
    @@
    return nums[k - 1];
}''', cmain('printf("%d\\n", kth({50, 90, 20, 70, 99, 10}, 3));')),
     'sort(nums.begin(), nums.end(), greater<int>());', [(r'^(std::)?sort\(nums\.begin\(\),nums\.end\(\),(std::)?greater<(int)?>\(\)\);$', 'sort(nums.begin(), nums.end(), greater<int>());')],
     task='Sort nums from largest to smallest (one line, use greater<int>()).', why='greater<int>() flips the order. Output: 70.',
     alts=['sort(nums.begin(), nums.end(), greater<>());'], wrong=['sort(nums.begin(), nums.end());'])
code('tr4_chariot_s2', 'java', java('''static int kth(Integer[] nums, int k) {
    @@
    return nums[k - 1];
}''', 'System.out.println(kth(new Integer[]{50, 90, 20, 70, 99, 10}, 3));'),
     'Arrays.sort(nums, Collections.reverseOrder());', [(r'^arrays\.sort\(nums,(collections\.reverseorder\(\)|comparator\.reverseorder\(\)|\(a,b\)->b-a|\(a,b\)->integer\.compare\(b,a\))\);$', 'Arrays.sort(nums, Collections.reverseOrder());')],
     task='Sort the Integer array nums from largest to smallest (one line).', why='reverseOrder works on Integer[] (not int[]). Output: 70.',
     alts=['Arrays.sort(nums, (a, b) -> b - a);'], wrong=['Arrays.sort(nums);'])
out('tr4_priestess_s1', 'cpp', cpp(cmain('''priority_queue<int, vector<int>, greater<int>> heap;
for (int x : {50, 90, 20, 70, 99}) {
    heap.push(x);
    if (heap.size() > 2) heap.pop();
}
cout << heap.top() << " " << heap.size() << endl;''')),
    ['90 2', '20 2', '99 2', '90 5'], e='The circle keeps only the 2 strongest (90 and 99). The top of a min-heap is the weakest of them: 90.')
out('tr4_priestess_s1', 'java', java('', '''PriorityQueue<Integer> heap = new PriorityQueue<>();
for (int x : new int[]{50, 90, 20, 70, 99}) {
    heap.add(x);
    if (heap.size() > 2) heap.poll();
}
System.out.println(heap.peek() + " " + heap.size());'''),
    ['90 2', '20 2', '99 2', '90 5'], e='Java\'s PriorityQueue is a min-heap by default. It keeps 90 and 99, and peek() shows the smallest: 90.')
code('tr4_priestess_s2', 'cpp', cpp('''int kth(const vector<int>& nums, int k) {
    priority_queue<int, vector<int>, greater<int>> heap;
    for (int x : nums) {
        heap.push(x);
        @@
            heap.pop();
    }
    return heap.top();
}''', cmain('printf("%d\\n", kth({50, 90, 20, 70, 99, 10}, 3));')),
     'if ((int)heap.size() > k)', [(r'^if\((\(int\))?heap\.size\(\)>k\)$', 'if ((int)heap.size() > k)')], task='Write the if line: the heap holds more than k items (no braces).',
     alts=['if (heap.size() > k)'], wrong=['if (heap.size() >= k)', 'if (heap.top() > k)'])
code('tr4_priestess_s2', 'java', java('''static int kth(int[] nums, int k) {
    PriorityQueue<Integer> heap = new PriorityQueue<>();
    for (int x : nums) {
        heap.add(x);
        @@
            heap.poll();
    }
    return heap.peek();
}''', 'System.out.println(kth(new int[]{50, 90, 20, 70, 99, 10}, 3));'),
     'if (heap.size() > k)', [(r'^if\(heap\.size\(\)>k\)$', 'if (heap.size() > k)')], task='Write the if line: the heap holds more than k items (no braces).', wrong=['if (heap.size() >= k)'])

# ======================================================================================================
# tr5 palindrome
M5C = cmain('''long long ops = 0;
bool a = is_pal("racecar", ops), b = is_pal("sigma", ops);
cout << boolalpha << "racecar: " << a << " | sigma: " << b << endl;
string big = string(1500, 'a') + "b" + string(1500, 'a');
ops = 0;
bool ok = is_pal(big, ops);
cout << "big test, 3001 letters: " << ok << " | qi spent: " << ops << endl;''')
M5J = '''System.out.println("racecar: " + isPal("racecar") + " | sigma: " + isPal("sigma"));
String big = "a".repeat(1500) + "b" + "a".repeat(1500);
ops = 0;
boolean ok = isPal(big);
System.out.println("big test, 3001 letters: " + ok + " | qi spent: " + ops);'''
prog('tr5_sun', 'cpp', cpp('''bool is_pal(const string& s, long long& ops) {
    string rev;
    for (int i = (int)s.size() - 1; i >= 0; i--) { rev += s[i]; ops++; }
    for (size_t i = 0; i < s.size(); i++) {
        ops++;
        if (s[i] != rev[i]) return false;
    }
    return true;
}''', M5C))
prog('tr5_sun', 'java', java('''static long ops = 0;

static boolean isPal(String s) {
    StringBuilder rev = new StringBuilder();
    for (int i = s.length() - 1; i >= 0; i--) { rev.append(s.charAt(i)); ops++; }
    for (int i = 0; i < s.length(); i++) {
        ops++;
        if (s.charAt(i) != rev.charAt(i)) return false;
    }
    return true;
}''', M5J))
prog('tr5_temperance', 'cpp', cpp('''bool is_pal(const string& s, long long& ops) {
    int lo = 0, hi = (int)s.size() - 1;
    while (lo < hi) {
        ops++;
        if (s[lo] != s[hi]) return false;
        lo++;
        hi--;
    }
    return true;
}''', M5C))
prog('tr5_temperance', 'java', java('''static long ops = 0;

static boolean isPal(String s) {
    int lo = 0, hi = s.length() - 1;
    while (lo < hi) {
        ops++;
        if (s.charAt(lo) != s.charAt(hi)) return false;
        lo++;
        hi--;
    }
    return true;
}''', M5J))
prog('tr5_empress', 'cpp', cpp('''bool is_pal(const string& s, long long& ops) {
    deque<char> d;
    for (char ch : s) { d.push_back(ch); ops++; }
    while (d.size() > 1) {
        ops++;
        char a = d.front(), b = d.back();
        d.pop_front();
        d.pop_back();
        if (a != b) return false;
    }
    return true;
}''', M5C))
prog('tr5_empress', 'java', java('''static long ops = 0;

static boolean isPal(String s) {
    Deque<Character> d = new ArrayDeque<>();
    for (char ch : s.toCharArray()) { d.addLast(ch); ops++; }
    while (d.size() > 1) {
        ops++;
        if (!d.pollFirst().equals(d.pollLast())) return false;
    }
    return true;
}''', M5J))
step('tr5_sun_s1', 'cpp', q='What is the short C++ way to build a reversed copy of a string s?',
     opts=['string(s.rbegin(), s.rend())', 's.reverse()', 'sort(s.rbegin(), s.rend())', 's[::-1]'], a=0,
     e='rbegin/rend walk the string backwards, and the string constructor copies that range. std::string has no reverse() member (std::reverse(s.begin(), s.end()) reverses in place).')
step('tr5_sun_s1', 'java', q='What is the short Java way to build a reversed copy of a String s?',
     opts=['new StringBuilder(s).reverse().toString()', 's.reverse()', 'Collections.reverse(s)', 's[::-1]'], a=0,
     e='String is immutable and has no reverse(). StringBuilder does, and toString() turns it back into a String.')
code('tr5_sun_s2', 'cpp', cpp('''bool is_pal(const string& s) {
    @@
}''', cmain('cout << boolalpha << is_pal("racecar") << " " << is_pal("sigma") << endl;')),
     'return s == string(s.rbegin(), s.rend());', [(r'^return s==(std::)?string\(s\.rbegin\(\),s\.rend\(\)\);$', 'return s == string(s.rbegin(), s.rend());')],
     task='Return whether s equals its reversed copy (one line, use rbegin/rend).', why='Clear, but it makes an O(n) copy. Output: true false.',
     wrong=['return s == s;', 'return s[0] == s[s.size() - 1];'])
code('tr5_sun_s2', 'java', java('''static boolean isPal(String s) {
    @@
}''', 'System.out.println(isPal("racecar") + " " + isPal("sigma"));'),
     'return s.equals(new StringBuilder(s).reverse().toString());',
     [(r'^return (s\.equals\(new stringbuilder\(s\)\.reverse\(\)\.tostring\(\)\)|new stringbuilder\(s\)\.reverse\(\)\.tostring\(\)\.equals\(s\));$', 'return s.equals(new StringBuilder(s).reverse().toString());')],
     task='Return whether s equals its reverse (one line, use StringBuilder and equals).',
     why='Compare Strings with equals, never ==, which compares references. Output: true false.',
     alts=['return new StringBuilder(s).reverse().toString().equals(s);'], wrong=['return s == new StringBuilder(s).reverse().toString();'])
out('tr5_temperance_s1', 'cpp', cpp(cmain('''string s = "rizzir";
int lo = 0, hi = s.size() - 1, checks = 0;
while (lo < hi) {
    checks++;
    if (s[lo] != s[hi]) break;
    lo++, hi--;
}
cout << checks << " " << lo << " " << hi << endl;''')),
    ['3 3 2', '3 2 3', '6 3 2', '2 2 3'])
out('tr5_temperance_s1', 'java', java('', '''String s = "rizzir";
int lo = 0, hi = s.length() - 1, checks = 0;
while (lo < hi) {
    checks++;
    if (s.charAt(lo) != s.charAt(hi)) break;
    lo++; hi--;
}
System.out.println(checks + " " + lo + " " + hi);'''),
    ['3 3 2', '3 2 3', '6 3 2', '2 2 3'])
code('tr5_temperance_s2', 'cpp', cpp('''bool is_pal(const string& s) {
    int lo = 0, hi = (int)s.size() - 1;
    while (lo < hi) {
        @@
            return false;
        lo++;
        hi--;
    }
    return true;
}''', cmain('cout << boolalpha << is_pal("racecar") << " " << is_pal("sigma") << endl;')),
     'if (s[lo] != s[hi])', [(r'^if\(s\[lo\]!=s\[hi\]\)$', 'if (s[lo] != s[hi])')], task='Write the if line: the characters at lo and hi differ (no braces).', wrong=['if (s[lo] == s[hi])'])
code('tr5_temperance_s2', 'java', java('''static boolean isPal(String s) {
    int lo = 0, hi = s.length() - 1;
    while (lo < hi) {
        @@
            return false;
        lo++;
        hi--;
    }
    return true;
}''', 'System.out.println(isPal("racecar") + " " + isPal("sigma"));'),
     'if (s.charAt(lo) != s.charAt(hi))', [(r'^if\(s\.charat\(lo\)!=s\.charat\(hi\)\)$', 'if (s.charAt(lo) != s.charAt(hi))')],
     task='Write the if line: the characters at lo and hi differ (use charAt, no braces).', why='chars are primitives, so != compares them correctly. Output: true false.', wrong=['if (s[lo] != s[hi])'])
step('tr5_empress_s1', 'cpp', q='Which statements about the deque card in C++ are true? (Select all that apply.)',
     opts=['pop_front() and pop_back() on std::deque are O(1)', 'It uses O(n) extra memory', 'vector::erase(v.begin()) would be just as fast', 'front() reads the first element; pop_front() removes it', 'pop_front() returns the removed value'], a=[0, 1, 3],
     e='In C++, pop functions return void, so you read front()/back() first. Erasing the first element of a vector shifts everything: O(n).')
step('tr5_empress_s1', 'java', q='Which statements about the deque card in Java are true? (Select all that apply.)',
     opts=['pollFirst() and pollLast() on ArrayDeque are O(1)', 'It uses O(n) extra memory', 'ArrayList.remove(0) would be just as fast', 'Character objects should be compared with equals(), or unboxed first', 'ArrayDeque can store null'], a=[0, 1, 3],
     e='remove(0) on an ArrayList shifts everything (O(n)). ArrayDeque refuses null. == on two Character objects compares references, which only works by luck for small cached values.')
code('tr5_empress_s2', 'cpp', cpp('''bool is_pal(const string& s) {
    deque<char> d(s.begin(), s.end());
    while (d.size() > 1) {
        @@
            return false;
        d.pop_front();
        d.pop_back();
    }
    return true;
}''', cmain('cout << boolalpha << is_pal("racecar") << " " << is_pal("sigma") << endl;')),
     'if (d.front() != d.back())', [(r'^if\(d\.(front\(\)!=d\.back|back\(\)!=d\.front)\(\)\)$', 'if (d.front() != d.back())')],
     task='Write the if line: the first and last characters of d differ (no braces).', alts=['if (d.back() != d.front())'], wrong=['if (d.front() != d.front())', 'if (d.pop_front() != d.pop_back())'])
code('tr5_empress_s2', 'java', java('''static boolean isPal(String s) {
    Deque<Character> d = new ArrayDeque<>();
    for (char ch : s.toCharArray()) d.addLast(ch);
    while (d.size() > 1) {
        @@
            return false;
    }
    return true;
}''', 'System.out.println(isPal("racecar") + " " + isPal("sigma"));'),
     'if (!d.pollFirst().equals(d.pollLast()))', [(r'^if\(!d\.(pollfirst\(\)\.equals\(d\.polllast|polllast\(\)\.equals\(d\.pollfirst)\(\)\)\)$', 'if (!d.pollFirst().equals(d.pollLast()))')],
     task='Write the if line: remove one character from each end and check they are NOT equal (use equals, no braces).',
     alts=['if (!d.pollLast().equals(d.pollFirst()))'], wrong=['if (d.pollFirst() != d.pollLast())', 'if (!d.peekFirst().equals(d.peekLast()))'])

# ======================================================================================================
# tr6 search
M6C = cmain('''vector<int> shelf = {3, 8, 15, 23, 42, 57};
long long ops = 0;
printf("index of 42: %d\\n", find_scroll(shelf, 42, ops));
vector<int> big;
for (int x = 0; x < 200000; x += 2) big.push_back(x);
ops = 0;
int idx = find_scroll(big, 199998, ops);
printf("big test, 100000 scrolls: %d | qi spent: %lld\\n", idx, ops);''')
M6J = '''int[] shelf = {3, 8, 15, 23, 42, 57};
System.out.println("index of 42: " + find(shelf, 42));
int[] big = new int[100000];
for (int k = 0; k < 100000; k++) big[k] = 2 * k;
ops = 0;
int idx = find(big, 199998);
System.out.println("big test, 100000 scrolls: " + idx + " | qi spent: " + ops);'''
prog('tr6_fool', 'cpp', cpp('''int find_scroll(const vector<int>& arr, int target, long long& ops) {
    for (int i = 0; i < (int)arr.size(); i++) {
        ops++;
        if (arr[i] == target) return i;
    }
    return -1;
}''', M6C))
prog('tr6_fool', 'java', java('''static long ops = 0;

static int find(int[] arr, int target) {
    for (int i = 0; i < arr.length; i++) {
        ops++;
        if (arr[i] == target) return i;
    }
    return -1;
}''', M6J))
prog('tr6_world', 'cpp', cpp('''int find_scroll(const vector<int>& arr, int target, long long& ops) {
    int lo = 0, hi = (int)arr.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        ops++;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}''', M6C))
prog('tr6_world', 'java', java('''static long ops = 0;

static int find(int[] arr, int target) {
    int lo = 0, hi = arr.length - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        ops++;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}''', M6J))
prog('tr6_judgement', 'cpp', cpp('''int find_scroll(const vector<int>& arr, int target, long long& ops) {
    unordered_map<int, int> pos;
    for (int i = 0; i < (int)arr.size(); i++) { pos[arr[i]] = i; ops++; }
    ops++;
    auto it = pos.find(target);
    return it == pos.end() ? -1 : it->second;
}''', M6C))
prog('tr6_judgement', 'java', java('''static long ops = 0;

static int find(int[] arr, int target) {
    Map<Integer, Integer> pos = new HashMap<>();
    for (int i = 0; i < arr.length; i++) { pos.put(arr[i], i); ops++; }
    ops++;
    return pos.getOrDefault(target, -1);
}''', M6J))
code('tr6_fool_s2', 'cpp', cpp('''int find_scroll(const vector<int>& arr, int target) {
    for (int i = 0; i < (int)arr.size(); i++)
        @@
            return i;
    return -1;
}''', cmain('printf("%d %d\\n", find_scroll({3, 8, 15, 23, 42, 57}, 42), find_scroll({3, 8}, 5));')),
     'if (arr[i] == target)', [(r'^if\(arr\[i\]==target\)$', 'if (arr[i] == target)')], task='Write the if line: arr[i] equals target (no braces).', wrong=['if (i == target)', 'if (arr[i] = target)'])
code('tr6_fool_s2', 'java', java('''static int find(int[] arr, int target) {
    for (int i = 0; i < arr.length; i++)
        @@
            return i;
    return -1;
}''', 'System.out.println(find(new int[]{3, 8, 15, 23, 42, 57}, 42) + " " + find(new int[]{3, 8}, 5));'),
     'if (arr[i] == target)', [(r'^if\(arr\[i\]==target\)$', 'if (arr[i] == target)')], task='Write the if line: arr[i] equals target (no braces).', wrong=['if (i == target)'])
out('tr6_world_s1', 'cpp', cpp(cmain('''vector<int> arr = {3, 8, 15, 23, 42, 57, 61};
int lo = 0, hi = arr.size() - 1;
bool first = true;
while (lo <= hi) {
    int mid = (lo + hi) / 2;
    cout << (first ? "" : " ") << arr[mid];
    first = false;
    if (arr[mid] == 57) break;
    if (arr[mid] < 57) lo = mid + 1;
    else hi = mid - 1;
}
cout << endl;''')),
    ['23 57', '23 42 57', '3 8 15 23 42 57', '42 57'])
out('tr6_world_s1', 'java', java('', '''int[] arr = {3, 8, 15, 23, 42, 57, 61};
int lo = 0, hi = arr.length - 1;
StringBuilder mids = new StringBuilder();
while (lo <= hi) {
    int mid = (lo + hi) / 2;
    mids.append(arr[mid]).append(" ");
    if (arr[mid] == 57) break;
    if (arr[mid] < 57) lo = mid + 1;
    else hi = mid - 1;
}
System.out.println(mids.toString().trim());'''),
    ['23 57', '23 42 57', '3 8 15 23 42 57', '42 57'])
code('tr6_world_s2', 'cpp', cpp('''int find_scroll(const vector<int>& arr, int target) {
    int lo = 0, hi = (int)arr.size() - 1;
    while (lo <= hi) {
        @@
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}''', cmain('printf("%d\\n", find_scroll({3, 8, 15, 23, 42, 57}, 42));')),
     'int mid = lo + (hi - lo) / 2;', [(r'^int mid=lo\+\(hi-lo\)/2;$', 'int mid = lo + (hi - lo) / 2;')],
     task='Declare mid as the middle of lo and hi, written so that lo + hi can never overflow an int.',
     why='(lo + hi) / 2 overflows when lo + hi passes about 2.1 billion. This was a famous real bug in Java\'s own binarySearch. Output: 4.',
     wrong=['int mid = (lo + hi) / 2;', 'int mid = hi / 2;'])
code('tr6_world_s2', 'java', java('''static int find(int[] arr, int target) {
    int lo = 0, hi = arr.length - 1;
    while (lo <= hi) {
        @@
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}''', 'System.out.println(find(new int[]{3, 8, 15, 23, 42, 57}, 42));'),
     'int mid = lo + (hi - lo) / 2;', [(r'^int mid=(lo\+\(hi-lo\)/2|\(lo\+hi\)>>>1);$', 'int mid = lo + (hi - lo) / 2;')],
     task='Declare mid as the middle of lo and hi, written so that lo + hi can never overflow an int.',
     why='(lo + hi) / 2 overflows for huge arrays. This exact bug sat in Java\'s Arrays.binarySearch for about 9 years. (lo + hi) >>> 1 also works. Output: 4.',
     alts=['int mid = (lo + hi) >>> 1;'], wrong=['int mid = (lo + hi) / 2;'])
code('tr6_judgement_s2', 'cpp', cpp(cmain('''vector<int> shelf = {3, 8, 15, 23, 42, 57};
unordered_map<int, int> pos;
for (int i = 0; i < (int)shelf.size(); i++)
    @@
printf("%d %d\\n", pos[42], pos.count(5) ? pos[5] : -1);''')),
     'pos[shelf[i]] = i;', [(r'^pos\[shelf\[i\]\]=i;$', 'pos[shelf[i]] = i;')], task='Inside the loop, map the value shelf[i] to its index i (one line).',
     why='The VALUE is the key and the index is the value. Output: 4 -1.', wrong=['pos[i] = shelf[i];'])
code('tr6_judgement_s2', 'java', java('', '''int[] shelf = {3, 8, 15, 23, 42, 57};
Map<Integer, Integer> pos = new HashMap<>();
for (int i = 0; i < shelf.length; i++)
    @@
System.out.println(pos.get(42) + " " + pos.getOrDefault(5, -1));'''),
     'pos.put(shelf[i], i);', [(r'^pos\.put\(shelf\[i\],i\);$', 'pos.put(shelf[i], i);')], task='Inside the loop, map the value shelf[i] to its index i (one line).',
     why='The VALUE is the key and the index is the value. Output: 4 -1.', wrong=['pos.put(i, shelf[i]);'])
