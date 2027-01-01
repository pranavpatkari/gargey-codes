// C++ for patterns 37–43 (dsa8.py), the most-asked classics.

// @@ syn mq 0
deque<int> dq;
// @@ syn mq 1
a[dq.back()], a[dq.front()]
// @@ syn mq 2
dq.pop_back(); dq.pop_front();
// @@ syn mq 3
dq.push_back(i);
// @@ tpl mq
vector<int> windowMax(vector<int>& a, int k) {
    deque<int> dq;                           // indexes, values decreasing
    vector<int> out;
    for (int i = 0; i < (int)a.size(); i++) {
        while (!dq.empty() && a[dq.back()] <= a[i]) dq.pop_back();   // weaker items can never win
        dq.push_back(i);
        if (dq.front() <= i - k) dq.pop_front();                     // front slid out of the window
        if (i >= k - 1) out.push_back(a[dq.front()]);
    }
    return out;
}
// @@ q mq1
vector<int> coldestHours(vector<int>& a, int k) {
    deque<int> dq;
    vector<int> out;
    for (int i = 0; i < (int)a.size(); i++) {
        while (!dq.empty() && a[dq.back()] >= a[i]) dq.pop_back();
        dq.push_back(i);
        if (dq.front() <= i - k) dq.pop_front();
        if (i >= k - 1) out.push_back(a[dq.front()]);
    }
    return out;
}
// @@ q mq2
int steadyStretch(vector<int>& a, int limit) {
    deque<int> mx, mn;
    int left = 0, best = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        while (!mx.empty() && a[mx.back()] <= a[i]) mx.pop_back();
        mx.push_back(i);
        while (!mn.empty() && a[mn.back()] >= a[i]) mn.pop_back();
        mn.push_back(i);
        while (a[mx.front()] - a[mn.front()] > limit) {
            if (mx.front() == left) mx.pop_front();
            if (mn.front() == left) mn.pop_front();
            left++;
        }
        best = max(best, i - left + 1);
    }
    return best;
}
// @@ q mq3
int shortestBurst(vector<int>& a, int k) {
    int n = a.size();
    vector<long long> p(n + 1);
    for (int i = 0; i < n; i++) p[i + 1] = p[i] + a[i];
    deque<int> dq;
    int best = n + 1;
    for (int j = 0; j <= n; j++) {
        while (!dq.empty() && p[j] - p[dq.front()] >= k) { best = min(best, j - dq.front()); dq.pop_front(); }
        while (!dq.empty() && p[dq.back()] >= p[j]) dq.pop_back();
        dq.push_back(j);
    }
    return best <= n ? best : -1;
}
// @@ q mq4
int bestCrossing(vector<int>& a, int k) {
    int n = a.size();
    vector<int> best(n);
    best[0] = a[0];
    deque<int> dq{0};
    for (int i = 1; i < n; i++) {
        if (dq.front() < i - k) dq.pop_front();
        best[i] = a[i] + best[dq.front()];
        while (!dq.empty() && best[dq.back()] <= best[i]) dq.pop_back();
        dq.push_back(i);
    }
    return best[n - 1];
}

// @@ syn th 0
priority_queue<int> lo;   // max-heap is the default
// @@ syn th 1
priority_queue<int, vector<int>, greater<int>> hi;
// @@ syn th 2
hi.push(lo.top()); lo.pop();
// @@ syn th 3
lo.size(), hi.size()
// @@ tpl th
vector<double> runningMedians(vector<int>& nums) {
    priority_queue<int> lo;                                // smaller half, max on top
    priority_queue<int, vector<int>, greater<int>> hi;     // larger half, min on top
    vector<double> out;
    for (int x : nums) {
        if (lo.empty() || x <= lo.top()) lo.push(x); else hi.push(x);
        if (lo.size() > hi.size() + 1) { hi.push(lo.top()); lo.pop(); }
        else if (hi.size() > lo.size()) { lo.push(hi.top()); hi.pop(); }
        out.push_back(lo.size() > hi.size() ? lo.top() : (lo.top() + (double)hi.top()) / 2);
    }
    return out;
}
// @@ q th1
vector<string> liveMedians(vector<int>& nums) {
    priority_queue<int> lo;
    priority_queue<int, vector<int>, greater<int>> hi;
    vector<string> out;
    for (int x : nums) {
        if (lo.empty() || x <= lo.top()) lo.push(x); else hi.push(x);
        if (lo.size() > hi.size() + 1) { hi.push(lo.top()); lo.pop(); }
        else if (hi.size() > lo.size()) { lo.push(hi.top()); hi.pop(); }
        int s = lo.size() > hi.size() ? lo.top() * 2 : lo.top() + hi.top();
        out.push_back(to_string(s / 2) + (s % 2 ? ".5" : ""));
    }
    return out;
}
// @@ q th2
int growStudio(int k, int w, vector<int>& profits, vector<int>& capital) {
    vector<int> order(profits.size());
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) { return capital[a] < capital[b]; });
    priority_queue<int> best;
    size_t i = 0;
    for (int t = 0; t < k; t++) {
        while (i < order.size() && capital[order[i]] <= w) best.push(profits[order[i++]]);
        if (best.empty()) break;
        w += best.top(); best.pop();
    }
    return w;
}
// @@ q th3
vector<string> windowMedians(vector<int>& a, int k) {
    multiset<int> lo, hi;   // sorted halves; multisets can remove any value
    vector<string> out;
    auto balance = [&]() {
        if (lo.size() > hi.size() + 1) { hi.insert(*prev(lo.end())); lo.erase(prev(lo.end())); }
        else if (hi.size() > lo.size()) { lo.insert(*hi.begin()); hi.erase(hi.begin()); }
    };
    for (int i = 0; i < (int)a.size(); i++) {
        if (lo.empty() || a[i] <= *prev(lo.end())) lo.insert(a[i]); else hi.insert(a[i]);
        balance();
        if (i >= k) {
            int old = a[i - k];
            if (old <= *prev(lo.end())) lo.erase(lo.find(old)); else hi.erase(hi.find(old));
            balance();
        }
        if (i >= k - 1) {
            long long s = lo.size() > hi.size() ? 2LL * *prev(lo.end()) : (long long)*prev(lo.end()) + *hi.begin();
            out.push_back((s < 0 ? "-" : "") + to_string(llabs(s) / 2) + (s % 2 ? ".5" : ""));
        }
    }
    return out;
}
// @@ q th4
vector<int> nextSlot(vector<vector<int>>& iv) {
    priority_queue<pair<int, int>> starts, ends;   // max-heaps of (value, index)
    for (int i = 0; i < (int)iv.size(); i++) { starts.push({iv[i][0], i}); ends.push({iv[i][1], i}); }
    vector<int> ans(iv.size(), -1);
    while (!ends.empty()) {
        auto [e, i] = ends.top(); ends.pop();
        if (!starts.empty() && starts.top().first >= e) {
            auto top = starts.top(); starts.pop();
            while (!starts.empty() && starts.top().first >= e) { top = starts.top(); starts.pop(); }
            ans[i] = top.second;
            starts.push(top);
        }
    }
    return ans;
}

// @@ syn dp3 0
vector<int> dp(n + 1);
// @@ syn dp3 1
int t = max(b, a + x); a = b; b = t;
// @@ syn dp3 2
for (int t = 1; t <= T; t++) for (int x : nums) ...
// @@ tpl dp3
int houseRobber(vector<int>& a) {
    int take = 0, skip = 0;              // best so far if we robbed / skipped the last house
    for (int x : a) { int t = skip + x; skip = max(take, skip); take = t; }
    return max(take, skip);
}
// @@ q dp3a
int decodeWays(string s) {
    int prev = 1, cur = s[0] != '0' ? 1 : 0;
    for (int i = 2; i <= (int)s.size(); i++) {
        int nxt = 0;
        if (s[i - 1] != '0') nxt += cur;
        int two = stoi(s.substr(i - 2, 2));
        if (two >= 10 && two <= 26) nxt += prev;
        prev = cur;
        cur = nxt;
    }
    return cur;
}
// @@ q dp3b
int line(vector<int>& a, int lo, int hi) {
    int take = 0, skip = 0;
    for (int i = lo; i <= hi; i++) { int t = skip + a[i]; skip = max(take, skip); take = t; }
    return max(take, skip);
}
int ringRoad(vector<int>& a) {
    int n = a.size();
    if (n == 1) return a[0];
    return max(line(a, 0, n - 2), line(a, 1, n - 1));
}
// @@ q dp3c
int bestProduct(vector<int>& a) {
    int hi = a[0], lo = a[0], best = a[0];
    for (int i = 1; i < (int)a.size(); i++) {
        int x = a[i];
        int h = max({x, x * hi, x * lo});
        lo = min({x, x * hi, x * lo});
        hi = h;
        best = max(best, hi);
    }
    return best;
}
// @@ q dp3d
int orderedWays(vector<int>& nums, int target) {
    vector<long long> dp(target + 1);
    dp[0] = 1;
    for (int t = 1; t <= target; t++) for (int x : nums) if (x <= t) dp[t] += dp[t - x];
    return dp[target];
}
// @@ q dp3e
int cheapestClimb(vector<int>& cost) {
    int a = 0, b = 0;
    for (int i = 2; i <= (int)cost.size(); i++) { int t = min(b + cost[i - 1], a + cost[i - 2]); a = b; b = t; }
    return b;
}
// @@ q dp3f
int cooldownProfit(vector<int>& prices) {
    int hold = INT_MIN / 2, sold = 0, free = 0;
    for (int p : prices) {
        int h = max(hold, free - p), s = hold + p, f = max(free, sold);
        hold = h; sold = s; free = f;
    }
    return max(sold, free);
}
// @@ q dp3g
int signWays(vector<int>& nums, int target) {
    int total = accumulate(nums.begin(), nums.end(), 0);
    if (abs(target) > total || (total + target) % 2 != 0) return 0;
    int p = (total + target) / 2;
    vector<int> dp(p + 1);
    dp[0] = 1;
    for (int x : nums) for (int s = p; s >= x; s--) dp[s] += dp[s - x];
    return dp[p];
}

// @@ syn bt2 0
out.push_back(path);   // copies the vector
// @@ syn bt2 1
path.push_back(x); dfs(...); path.pop_back();
// @@ syn bt2 2
if (i > start && a[i] == a[i - 1]) continue;
// @@ tpl bt2
void dfs(vector<int>& a, int start, vector<int>& path, vector<vector<int>>& out) {
    out.push_back(path);
    for (int i = start; i < (int)a.size(); i++) {
        if (i > start && a[i] == a[i - 1]) continue;   // same value at the same depth
        path.push_back(a[i]); dfs(a, i + 1, path, out); path.pop_back();
    }
}
vector<vector<int>> subsetsNoDups(vector<int> a) {
    sort(a.begin(), a.end());
    vector<vector<int>> out;
    vector<int> path;
    dfs(a, 0, path, out);
    return out;
}
// @@ q bt2a
void dfs(const string& d, int i, string& path, const vector<string>& keys, vector<string>& out) {
    if (i == (int)d.size()) { out.push_back(path); return; }
    for (char ch : keys[d[i] - '0']) { path.push_back(ch); dfs(d, i + 1, path, keys, out); path.pop_back(); }
}
vector<string> keypadWords(string digits) {
    vector<string> out;
    if (digits.empty()) return out;
    vector<string> keys{"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    string path;
    dfs(digits, 0, path, keys, out);
    return out;
}
// @@ q bt2b
void dfs(string& path, int op, int cl, int n, vector<string>& out) {
    if ((int)path.size() == 2 * n) { out.push_back(path); return; }
    if (op < n) { path.push_back('('); dfs(path, op + 1, cl, n, out); path.pop_back(); }
    if (cl < op) { path.push_back(')'); dfs(path, op, cl + 1, n, out); path.pop_back(); }
}
vector<string> bracketDesigns(int n) {
    vector<string> out;
    string path;
    dfs(path, 0, 0, n, out);
    return out;
}
// @@ q bt2c
void dfs(vector<int>& a, int start, vector<int>& path, vector<vector<int>>& out) {
    out.push_back(path);
    for (int i = start; i < (int)a.size(); i++) {
        if (i > start && a[i] == a[i - 1]) continue;
        path.push_back(a[i]);
        dfs(a, i + 1, path, out);
        path.pop_back();
    }
}
vector<vector<int>> toppingSets(vector<int> nums) {
    sort(nums.begin(), nums.end());
    vector<vector<int>> out;
    vector<int> path;
    dfs(nums, 0, path, out);
    return out;
}
// @@ q bt2d
void dfs(vector<int>& a, int start, int left, vector<int>& path, vector<vector<int>>& out) {
    if (left == 0) { out.push_back(path); return; }
    for (int i = start; i < (int)a.size(); i++) {
        if (a[i] > left) break;
        if (i > start && a[i] == a[i - 1]) continue;
        path.push_back(a[i]);
        dfs(a, i + 1, left - a[i], path, out);
        path.pop_back();
    }
}
vector<vector<int>> coinSets(vector<int> candidates, int target) {
    sort(candidates.begin(), candidates.end());
    vector<vector<int>> out;
    vector<int> path;
    dfs(candidates, 0, target, path, out);
    return out;
}
// @@ q bt2e
bool isPal(const string& s, int i, int j) {
    while (i < j) if (s[i++] != s[j--]) return false;
    return true;
}
void dfs(const string& s, int start, vector<string>& path, vector<vector<string>>& out) {
    if (start == (int)s.size()) { out.push_back(path); return; }
    for (int end = start; end < (int)s.size(); end++) {
        if (isPal(s, start, end)) {
            path.push_back(s.substr(start, end - start + 1));
            dfs(s, end + 1, path, out);
            path.pop_back();
        }
    }
}
vector<vector<string>> mirrorCuts(string s) {
    vector<vector<string>> out;
    vector<string> path;
    dfs(s, 0, path, out);
    return out;
}

// @@ syn tr2 0
if (!node) return 0;
// @@ syn tr2 1
int l = f(node->left), r = f(node->right);
// @@ syn tr2 2
1 + max(l, r)
// @@ tpl tr2
int height(TreeNode* node) {
    if (!node) return 0;
    return 1 + max(height(node->left), height(node->right));
}
// @@ q tr2a
bool sameChart(TreeNode* p, TreeNode* q) {
    if (!p && !q) return true;
    if (!p || !q || p->val != q->val) return false;
    return sameChart(p->left, q->left) && sameChart(p->right, q->right);
}
// @@ q tr2b
bool same(TreeNode* p, TreeNode* q) {
    if (!p && !q) return true;
    if (!p || !q || p->val != q->val) return false;
    return same(p->left, q->left) && same(p->right, q->right);
}
bool insideCompany(TreeNode* root, TreeNode* sub) {
    if (!root) return !sub;
    return same(root, sub) || insideCompany(root->left, sub) || insideCompany(root->right, sub);
}
// @@ q tr2c
int h(TreeNode* node) {
    if (!node) return 0;
    int l = h(node->left), r = h(node->right);
    if (l < 0 || r < 0 || abs(l - r) > 1) return -1;
    return 1 + max(l, r);
}
bool balancedTree(TreeNode* root) {
    return h(root) >= 0;
}
// @@ q tr2d
int dfs(TreeNode* node, int best) {
    if (!node) return 0;
    int good = node->val >= best ? 1 : 0;
    best = max(best, node->val);
    return good + dfs(node->left, best) + dfs(node->right, best);
}
int goodEmployees(TreeNode* root) {
    return dfs(root, INT_MIN);
}
// @@ q tr2e
void dfs(TreeNode* node, vector<string>& out) {
    if (!node) { out.push_back("#"); return; }
    out.push_back(to_string(node->val));
    dfs(node->left, out);
    dfs(node->right, out);
}
string packTree(TreeNode* root) {
    vector<string> out;
    dfs(root, out);
    string s;
    for (size_t i = 0; i < out.size(); i++) s += (i ? "," : "") + out[i];
    return s;
}
// @@ q tr2f
TreeNode* build(stringstream& ss) {
    string tok;
    getline(ss, tok, ',');
    if (tok == "#") return nullptr;
    TreeNode* node = new TreeNode(stoi(tok));
    node->left = build(ss);
    node->right = build(ss);
    return node;
}
TreeNode* unpackTree(string data) {
    stringstream ss(data);
    return build(ss);
}

// @@ syn gx 0
vector<vector<int>> g(n); for (auto& e : edges) { g[e[0]].push_back(e[1]); g[e[1]].push_back(e[0]); }
// @@ syn gx 1
int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
// @@ syn gx 2
vector<int> color(n);
// @@ tpl gx
bool isTwoGroups(vector<vector<int>>& graph) {
    vector<int> color(graph.size());        // 0 = none, 1 / -1 = the two groups
    for (int s = 0; s < (int)graph.size(); s++) {
        if (color[s]) continue;
        color[s] = 1;
        stack<int> st; st.push(s);
        while (!st.empty()) {
            int u = st.top(); st.pop();
            for (int v : graph[u]) {
                if (color[v] == color[u]) return false;
                if (!color[v]) { color[v] = -color[u]; st.push(v); }
            }
        }
    }
    return true;
}
// @@ q gxa
void walk(vector<vector<int>>& h, int r, int c, vector<vector<bool>>& seen) {
    if (seen[r][c]) return;
    seen[r][c] = true;
    int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    for (auto& d : D) {
        int nr = r + d[0], nc = c + d[1];
        if (nr >= 0 && nr < (int)h.size() && nc >= 0 && nc < (int)h[0].size() && h[nr][nc] >= h[r][c]) walk(h, nr, nc, seen);
    }
}
vector<vector<int>> bothOceans(vector<vector<int>>& h) {
    int R = h.size(), C = h[0].size();
    vector<vector<bool>> pac(R, vector<bool>(C)), atl(R, vector<bool>(C));
    for (int c = 0; c < C; c++) { walk(h, 0, c, pac); walk(h, R - 1, c, atl); }
    for (int r = 0; r < R; r++) { walk(h, r, 0, pac); walk(h, r, C - 1, atl); }
    vector<vector<int>> out;
    for (int r = 0; r < R; r++) for (int c = 0; c < C; c++) if (pac[r][c] && atl[r][c]) out.push_back({r, c});
    return out;
}
// @@ q gxb
void mark(vector<string>& g, int r, int c) {
    if (r < 0 || r >= (int)g.size() || c < 0 || c >= (int)g[0].size() || g[r][c] != 'O') return;
    g[r][c] = 'S';
    mark(g, r + 1, c); mark(g, r - 1, c); mark(g, r, c + 1); mark(g, r, c - 1);
}
vector<string> captureZones(vector<string> g) {
    int R = g.size(), C = g[0].size();
    for (int r = 0; r < R; r++) for (int c = 0; c < C; c++)
        if ((r == 0 || r == R - 1 || c == 0 || c == C - 1) && g[r][c] == 'O') mark(g, r, c);
    for (auto& row : g) for (char& ch : row) ch = ch == 'S' ? 'O' : 'X';
    return g;
}
// @@ q gxc
bool oneTree(int n, vector<vector<int>>& edges) {
    if ((int)edges.size() != n - 1) return false;
    vector<vector<int>> g(n);
    for (auto& e : edges) { g[e[0]].push_back(e[1]); g[e[1]].push_back(e[0]); }
    vector<bool> seen(n);
    stack<int> st;
    st.push(0); seen[0] = true;
    int count = 1;
    while (!st.empty()) {
        int u = st.top(); st.pop();
        for (int v : g[u]) if (!seen[v]) { seen[v] = true; count++; st.push(v); }
    }
    return count == n;
}
// @@ q gxd
bool twoTeams(vector<vector<int>>& graph) {
    vector<int> color(graph.size());
    for (int s = 0; s < (int)graph.size(); s++) {
        if (color[s]) continue;
        color[s] = 1;
        stack<int> st; st.push(s);
        while (!st.empty()) {
            int u = st.top(); st.pop();
            for (int v : graph[u]) {
                if (color[v] == color[u]) return false;
                if (!color[v]) { color[v] = -color[u]; st.push(v); }
            }
        }
    }
    return true;
}
// @@ q gxe
bool safe(vector<vector<int>>& graph, int u, vector<int>& color) {
    if (color[u]) return color[u] == 2;
    color[u] = 1;
    for (int v : graph[u]) if (!safe(graph, v, color)) return false;
    color[u] = 2;
    return true;
}
vector<int> safeRooms(vector<vector<int>>& graph) {
    vector<int> color(graph.size()), out;
    for (int u = 0; u < (int)graph.size(); u++) if (safe(graph, u, color)) out.push_back(u);
    return out;
}

// @@ syn sx 0
s[i] - '0'
// @@ syn sx 1
s.find('#', i)
// @@ syn sx 2
string out; out += x;
// @@ tpl sx
vector<int> prefixFunction(string s) {
    vector<int> pi(s.size());
    for (int i = 1, k = 0; i < (int)s.size(); i++) {
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];   // fall back to a shorter border
        if (s[i] == s[k]) k++;
        pi[i] = k;
    }
    return pi;
}
// @@ q sxa
string packMessages(vector<string>& msgs) {
    string out;
    for (const string& m : msgs) out += to_string(m.size()) + "#" + m;
    return out;
}
// @@ q sxb
vector<string> unpackMessages(string s) {
    vector<string> out;
    size_t i = 0;
    while (i < s.size()) {
        size_t j = s.find('#', i);
        int n = stoi(s.substr(i, j - i));
        out.push_back(s.substr(j + 1, n));
        i = j + 1 + n;
    }
    return out;
}
// @@ q sxc
string multiplyPrices(string a, string b) {
    vector<int> res(a.size() + b.size());
    for (int i = a.size() - 1; i >= 0; i--) {
        for (int j = b.size() - 1; j >= 0; j--) {
            int total = (a[i] - '0') * (b[j] - '0') + res[i + j + 1];
            res[i + j + 1] = total % 10;
            res[i + j] += total / 10;
        }
    }
    string s;
    for (int d : res) if (!(s.empty() && d == 0)) s += char('0' + d);
    return s.empty() ? "0" : s;
}
// @@ q sxd
int mirrorSnippets(string s) {
    int count = 0, n = s.size();
    for (int c = 0; c < 2 * n - 1; c++) {
        int i = c / 2, j = i + c % 2;
        while (i >= 0 && j < n && s[i] == s[j]) { count++; i--; j++; }
    }
    return count;
}
// @@ q sxe
bool starBrackets(string s) {
    int lo = 0, hi = 0;
    for (char ch : s) {
        if (ch == '(') { lo++; hi++; }
        else if (ch == ')') { lo--; hi--; }
        else { lo--; hi++; }
        if (hi < 0) return false;
        lo = max(lo, 0);
    }
    return lo == 0;
}
// @@ q sxf
string longestEcho(string s) {
    vector<int> pi(s.size());
    for (int i = 1, k = 0; i < (int)s.size(); i++) {
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];
        if (s[i] == s[k]) k++;
        pi[i] = k;
    }
    return s.substr(0, pi.back());
}
