// C++ for the 22 coding interview cards (content5.py CODING). Read by content.py and checked by cpp_iv_check.py.
// "// @@ q <id>" is the solution shown in the app; "// @@ test <id>" is hidden test code (CHECK(got, want)).

// @@ q k1
vector<int> twoSum(vector<int>& nums, int target) {
    unordered_map<int, int> seen;   // value -> index
    for (int i = 0; i < (int)nums.size(); i++) {
        auto it = seen.find(target - nums[i]);
        if (it != seen.end()) return {it->second, i};
        seen[nums[i]] = i;
    }
    return {};
}
// @@ test k1
{ vector<int> a{2, 7, 11, 15}; CHECK(twoSum(a, 9), (vector<int>{0, 1})); }
{ vector<int> a{3, 2, 4}; CHECK(twoSum(a, 6), (vector<int>{1, 2})); }
{ vector<int> a{3, 3}; CHECK(twoSum(a, 6), (vector<int>{0, 1})); }
// @@ q k2
bool isValid(string s) {
    stack<char> st;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') st.push(c);
        else {
            if (st.empty()) return false;
            char o = st.top(); st.pop();
            if ((c == ')' && o != '(') || (c == ']' && o != '[') || (c == '}' && o != '{')) return false;
        }
    }
    return st.empty();
}
// @@ test k2
CHECK(isValid("()[]{}"), true); CHECK(isValid("(]"), false); CHECK(isValid("([{}])"), true); CHECK(isValid("(("), false); CHECK(isValid("]"), false);
// @@ q k3
int maxSubarray(vector<int>& nums) {
    int best = nums[0], cur = nums[0];
    for (int i = 1; i < (int)nums.size(); i++) {
        cur = max(nums[i], cur + nums[i]);
        best = max(best, cur);
    }
    return best;
}
// @@ test k3
{ vector<int> a{-2, 1, -3, 4, -1, 2, 1, -5, 4}; CHECK(maxSubarray(a), 6); }
{ vector<int> a{-3, -1, -2}; CHECK(maxSubarray(a), -1); }
{ vector<int> a{5}; CHECK(maxSubarray(a), 5); }
// @@ q k4
int maxProfit(vector<int>& prices) {
    int low = INT_MAX, best = 0;
    for (int p : prices) {
        low = min(low, p);
        best = max(best, p - low);
    }
    return best;
}
// @@ test k4
{ vector<int> a{7, 1, 5, 3, 6, 4}; CHECK(maxProfit(a), 5); }
{ vector<int> a{7, 6, 4, 3, 1}; CHECK(maxProfit(a), 0); }
// @@ q k5
int longestUnique(string s) {
    unordered_map<char, int> last;
    int left = 0, best = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        char c = s[right];
        auto it = last.find(c);
        if (it != last.end() && it->second >= left) left = it->second + 1;
        last[c] = right;
        best = max(best, right - left + 1);
    }
    return best;
}
// @@ test k5
CHECK(longestUnique("abcabcbb"), 3); CHECK(longestUnique("bbbbb"), 1); CHECK(longestUnique("pwwkew"), 3); CHECK(longestUnique(""), 0); CHECK(longestUnique("abba"), 2);
// @@ q k6
bool isAnagram(string s, string t) {
    if (s.size() != t.size()) return false;
    int count[26] = {};
    for (size_t i = 0; i < s.size(); i++) {
        count[s[i] - 'a']++;
        count[t[i] - 'a']--;
    }
    for (int c : count) if (c != 0) return false;
    return true;
}
// @@ test k6
CHECK(isAnagram("anagram", "nagaram"), true); CHECK(isAnagram("rat", "car"), false); CHECK(isAnagram("ab", "a"), false);
// @@ q k7
vector<int> productExceptSelf(vector<int>& nums) {
    int n = nums.size();
    vector<int> out(n, 1);
    for (int i = 1; i < n; i++) out[i] = out[i - 1] * nums[i - 1];
    int right = 1;
    for (int i = n - 1; i >= 0; i--) {
        out[i] *= right;
        right *= nums[i];
    }
    return out;
}
// @@ test k7
{ vector<int> a{1, 2, 3, 4}; CHECK(productExceptSelf(a), (vector<int>{24, 12, 8, 6})); }
{ vector<int> a{2, 3}; CHECK(productExceptSelf(a), (vector<int>{3, 2})); }
// @@ q k8
int binarySearch(vector<int>& nums, int target) {
    int lo = 0, hi = nums.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return mid;
        if (nums[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}
// @@ test k8
{ vector<int> a{-1, 0, 3, 5, 9, 12}; CHECK(binarySearch(a, 9), 4); CHECK(binarySearch(a, 2), -1); }
{ vector<int> a{5}; CHECK(binarySearch(a, 5), 0); }
// @@ q k9
struct ListNode {
    int val; ListNode* next;
    ListNode(int v, ListNode* n = nullptr) : val(v), next(n) {}
};
ListNode* reverseList(ListNode* head) {
    ListNode* prev = nullptr;
    while (head) {
        ListNode* next = head->next;
        head->next = prev;
        prev = head;
        head = next;
    }
    return prev;
}
// @@ test k9
{ ListNode* h = reverseList(new ListNode(1, new ListNode(2, new ListNode(3))));
  vector<int> got; for (; h; h = h->next) got.push_back(h->val); CHECK(got, (vector<int>{3, 2, 1})); }
CHECK(reverseList(nullptr) == nullptr, true);
// @@ q k10
struct TreeNode {
    int val; TreeNode* left; TreeNode* right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};
int maxDepth(TreeNode* root) {
    if (!root) return 0;
    return 1 + max(maxDepth(root->left), maxDepth(root->right));
}
// @@ test k10
CHECK(maxDepth(new TreeNode(3, new TreeNode(9), new TreeNode(20, new TreeNode(15), new TreeNode(7)))), 3);
CHECK(maxDepth(nullptr), 0);
CHECK(maxDepth(new TreeNode(1, nullptr, new TreeNode(2))), 2);
// @@ q k11
vector<vector<int>> merge(vector<vector<int>> intervals) {
    sort(intervals.begin(), intervals.end());   // by start, then end
    vector<vector<int>> out;
    for (auto& iv : intervals) {
        if (!out.empty() && iv[0] <= out.back()[1]) out.back()[1] = max(out.back()[1], iv[1]);
        else out.push_back(iv);
    }
    return out;
}
// @@ test k11
CHECK(merge({{1, 3}, {2, 6}, {8, 10}, {15, 18}}), (vector<vector<int>>{{1, 6}, {8, 10}, {15, 18}}));
CHECK(merge({{1, 4}, {4, 5}}), (vector<vector<int>>{{1, 5}}));
CHECK(merge({{4, 5}, {1, 2}}), (vector<vector<int>>{{1, 2}, {4, 5}}));
// @@ q k12
int climbStairs(int n) {
    int a = 1, b = 1;
    for (int i = 0; i < n; i++) {
        int t = a + b;
        a = b;
        b = t;
    }
    return a;
}
// @@ test k12
CHECK(climbStairs(1), 1); CHECK(climbStairs(2), 2); CHECK(climbStairs(3), 3); CHECK(climbStairs(5), 8);
// @@ q k13
int coinChange(vector<int>& coins, int amount) {
    const int INF = amount + 1;
    vector<int> dp(amount + 1, INF);
    dp[0] = 0;
    for (int a = 1; a <= amount; a++)
        for (int c : coins)
            if (c <= a) dp[a] = min(dp[a], dp[a - c] + 1);
    return dp[amount] < INF ? dp[amount] : -1;
}
// @@ test k13
{ vector<int> c{1, 2, 5}; CHECK(coinChange(c, 11), 3); }
{ vector<int> c{2}; CHECK(coinChange(c, 3), -1); }
{ vector<int> c{1, 3, 4}; CHECK(coinChange(c, 6), 2); }
{ vector<int> c{1}; CHECK(coinChange(c, 0), 0); }
// @@ q k14
void sink(vector<vector<char>>& g, int r, int c) {
    if (r < 0 || c < 0 || r >= (int)g.size() || c >= (int)g[0].size() || g[r][c] != '1') return;
    g[r][c] = '0';
    sink(g, r + 1, c); sink(g, r - 1, c); sink(g, r, c + 1); sink(g, r, c - 1);
}
int numIslands(vector<vector<char>>& grid) {
    int count = 0;
    for (int r = 0; r < (int)grid.size(); r++)
        for (int c = 0; c < (int)grid[0].size(); c++)
            if (grid[r][c] == '1') { count++; sink(grid, r, c); }
    return count;
}
// @@ test k14
{ vector<vector<char>> g{{'1', '1', '0', '0', '0'}, {'1', '1', '0', '0', '0'}, {'0', '0', '1', '0', '0'}, {'0', '0', '0', '1', '1'}}; CHECK(numIslands(g), 3); }
{ vector<vector<char>> g{{'0'}}; CHECK(numIslands(g), 0); }
// @@ q k15
int kthLargest(vector<int>& nums, int k) {
    priority_queue<int, vector<int>, greater<int>> heap;   // min-heap of the k largest
    for (int x : nums) {
        heap.push(x);
        if ((int)heap.size() > k) heap.pop();
    }
    return heap.top();
}
// @@ test k15
{ vector<int> a{3, 2, 1, 5, 6, 4}; CHECK(kthLargest(a, 2), 5); }
{ vector<int> a{3, 2, 3, 1, 2, 4, 5, 5, 6}; CHECK(kthLargest(a, 4), 4); }
// @@ q k16
void moveZeroes(vector<int>& nums) {
    int w = 0;
    for (int x : nums) if (x != 0) nums[w++] = x;
    while (w < (int)nums.size()) nums[w++] = 0;
}
// @@ test k16
{ vector<int> a{0, 1, 0, 3, 12}; moveZeroes(a); CHECK(a, (vector<int>{1, 3, 12, 0, 0})); }
{ vector<int> a{0}; moveZeroes(a); CHECK(a, (vector<int>{0})); }
// @@ q k17
bool isPalindrome(string s) {
    int i = 0, j = s.size() - 1;
    while (i < j) {
        char a = s[i], b = s[j];
        if (!isalnum(a)) i++;
        else if (!isalnum(b)) j--;
        else if (tolower(a) != tolower(b)) return false;
        else { i++; j--; }
    }
    return true;
}
// @@ test k17
CHECK(isPalindrome("A man, a plan, a canal: Panama"), true); CHECK(isPalindrome("race a car"), false); CHECK(isPalindrome(" "), true);
// @@ q k18
int majorityElement(vector<int>& nums) {
    int cand = 0, count = 0;
    for (int x : nums) {
        if (count == 0) cand = x;
        count += x == cand ? 1 : -1;
    }
    return cand;
}
// @@ test k18
{ vector<int> a{3, 2, 3}; CHECK(majorityElement(a), 3); }
{ vector<int> a{2, 2, 1, 1, 1, 2, 2}; CHECK(majorityElement(a), 2); }
// @@ q k19
int missingNumber(vector<int>& nums) {
    int x = nums.size();
    for (int i = 0; i < (int)nums.size(); i++) x ^= i ^ nums[i];
    return x;
}
// @@ test k19
{ vector<int> a{3, 0, 1}; CHECK(missingNumber(a), 2); }
{ vector<int> a{9, 6, 4, 2, 3, 5, 7, 0, 1}; CHECK(missingNumber(a), 8); }
{ vector<int> a{0}; CHECK(missingNumber(a), 1); }
// @@ q k20
int maxArea(vector<int>& height) {
    int i = 0, j = height.size() - 1, best = 0;
    while (i < j) {
        best = max(best, (j - i) * min(height[i], height[j]));
        if (height[i] < height[j]) i++; else j--;
    }
    return best;
}
// @@ test k20
{ vector<int> a{1, 8, 6, 2, 5, 4, 8, 3, 7}; CHECK(maxArea(a), 49); }
{ vector<int> a{1, 1}; CHECK(maxArea(a), 1); }
// @@ q k21
class LRUCache {
    int cap;
    list<pair<int, int>> order;                                 // most recent first
    unordered_map<int, list<pair<int, int>>::iterator> where;   // key -> its node in the list
public:
    LRUCache(int capacity) : cap(capacity) {}
    int get(int key) {
        auto it = where.find(key);
        if (it == where.end()) return -1;
        order.splice(order.begin(), order, it->second);        // move to the front, O(1)
        return it->second->second;
    }
    void put(int key, int value) {
        auto it = where.find(key);
        if (it != where.end()) order.erase(it->second);
        order.push_front({key, value});
        where[key] = order.begin();
        if ((int)order.size() > cap) {                          // evict the least recent
            where.erase(order.back().first);
            order.pop_back();
        }
    }
};
// @@ test k21
{ LRUCache c(2); c.put(1, 1); c.put(2, 2); CHECK(c.get(1), 1); c.put(3, 3); CHECK(c.get(2), -1);
  c.put(4, 4); CHECK(c.get(1), -1); CHECK(c.get(3), 3); CHECK(c.get(4), 4); }
{ LRUCache c(1); c.put(1, 1); c.put(1, 5); CHECK(c.get(1), 5); c.put(2, 2); CHECK(c.get(1), -1); }
// @@ q k22
vector<int> topKFrequent(vector<int>& nums, int k) {
    unordered_map<int, int> count;
    for (int x : nums) count[x]++;
    vector<vector<int>> buckets(nums.size() + 1);   // buckets[c] = numbers seen c times
    for (auto& [x, c] : count) buckets[c].push_back(x);
    vector<int> out;
    for (int c = nums.size(); c > 0 && (int)out.size() < k; c--)
        for (int x : buckets[c]) if ((int)out.size() < k) out.push_back(x);
    return out;
}
// @@ test k22
{ vector<int> a{1, 1, 1, 2, 2, 3}; CHECK(topKFrequent(a, 2), (vector<int>{1, 2})); }
{ vector<int> a{1}; CHECK(topKFrequent(a, 1), (vector<int>{1})); }
