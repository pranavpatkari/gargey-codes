// C++ for the advanced arena, Summit Trials a1–a30 (dsa7.py).

// @@ syn sum 0
sort(a.begin(), a.end(), [](auto& x, auto& y) { return x[1] != y[1] ? x[1] > y[1] : x[0] < y[0]; });
// @@ syn sum 1
lower_bound(a.begin(), a.end(), x) - a.begin()
// @@ syn sum 2
priority_queue<int> h;   // max-heap; add greater<int> for a min-heap
// @@ syn sum 3
map<pair<int, int>, int> memo;   // or a vector<vector<int>> filled with -1
// @@ syn sum 4
INT_MIN, INT_MAX
// @@ tpl sum
// How to attack a hard problem
int solve(vector<int>& data) {
    // 1. Restate it: inputs, output, constraints (n up to?)
    // 2. Brute force first: what is the slow, obviously-correct way?
    // 3. Spot the waste: what does brute force recompute?
    // 4. Pick the pattern(s) that remove that waste
    // 5. List edge cases: empty, one item, duplicates, negatives, overflow
    // 6. Code it, then dry-run the smallest example by hand
    return 0;
}
// @@ q a1
int rainWater(vector<int>& h) {
    int l = 0, r = h.size() - 1, lmax = 0, rmax = 0, water = 0;
    while (l < r) {
        lmax = max(lmax, h[l]);
        rmax = max(rmax, h[r]);
        if (lmax <= rmax) water += lmax - h[l++];
        else water += rmax - h[r--];
    }
    return water;
}
// @@ q a2
vector<int> windowPeaks(vector<int>& a, int k) {
    deque<int> dq;
    vector<int> out;
    for (int i = 0; i < (int)a.size(); i++) {
        while (!dq.empty() && a[dq.back()] <= a[i]) dq.pop_back();
        dq.push_back(i);
        if (dq.front() <= i - k) dq.pop_front();
        if (i >= k - 1) out.push_back(a[dq.front()]);
    }
    return out;
}
// @@ q a3
string smallestClip(string s, string t) {
    int need[128] = {};
    for (char c : t) need[c]++;
    int missing = t.size(), l = 0, bl = 0, bestLen = INT_MAX;
    for (int r = 0; r < (int)s.size(); r++) {
        if (need[s[r]]-- > 0) missing--;
        while (missing == 0) {
            if (r - l + 1 < bestLen) { bestLen = r - l + 1; bl = l; }
            if (++need[s[l++]] > 0) missing++;
        }
    }
    return bestLen == INT_MAX ? "" : s.substr(bl, bestLen);
}
// @@ q a4
int risingStreak(vector<int>& a) {
    vector<int> tails;   // tails[k] = smallest tail of a rising run of length k + 1
    for (int x : a) {
        auto it = lower_bound(tails.begin(), tails.end(), x);
        if (it == tails.end()) tails.push_back(x);
        else *it = x;
    }
    return tails.size();
}
// @@ q a5
string decodeMsg(string s) {
    stack<string> texts;
    stack<int> nums;
    string cur;
    int num = 0;
    for (char c : s) {
        if (isdigit(c)) num = num * 10 + (c - '0');
        else if (c == '[') { texts.push(cur); nums.push(num); cur = ""; num = 0; }
        else if (c == ']') {
            string rep;
            for (int i = 0; i < nums.top(); i++) rep += cur;
            cur = texts.top() + rep;
            texts.pop(); nums.pop();
        }
        else cur += c;
    }
    return cur;
}
// @@ q a6
vector<int> asteroidBelt(vector<int>& a) {
    vector<int> st;   // a vector used as a stack, so it can be returned as is
    for (int x : a) {
        bool alive = true;
        while (alive && x < 0 && !st.empty() && st.back() > 0) {
            int top = st.back();
            if (top < -x) st.pop_back();
            else { if (top == -x) st.pop_back(); alive = false; }
        }
        if (alive) st.push_back(x);
    }
    return st;
}
// @@ q a7
int cleanBatches(vector<int>& a, int k) {
    vector<int> seen(k);
    seen[0] = 1;
    int s = 0, count = 0;
    for (int x : a) {
        s += x;
        int r = ((s % k) + k) % k;   // % can be negative in C++
        count += seen[r]++;
    }
    return count;
}
// @@ q a8
int mirroredMelody(string s) {
    int n = s.size();
    vector<vector<int>> dp(n, vector<int>(n));
    for (int i = n - 1; i >= 0; i--) {
        dp[i][i] = 1;
        for (int j = i + 1; j < n; j++)
            dp[i][j] = s[i] == s[j] ? 2 + dp[i + 1][j - 1] : max(dp[i + 1][j], dp[i][j - 1]);
    }
    return dp[0][n - 1];
}
// @@ q a9
int balloonCoins(vector<int>& nums) {
    vector<int> a{1};
    a.insert(a.end(), nums.begin(), nums.end());
    a.push_back(1);
    int n = a.size();
    vector<vector<int>> dp(n, vector<int>(n));
    for (int gap = 2; gap < n; gap++)
        for (int l = 0; l + gap < n; l++) {
            int r = l + gap;
            for (int k = l + 1; k < r; k++) dp[l][r] = max(dp[l][r], dp[l][k] + a[l] * a[k] * a[r] + dp[k][r]);
        }
    return dp[0][n - 1];
}
// @@ q a10
bool wildcard(string s, string p) {
    int n = s.size(), m = p.size();
    vector<vector<bool>> dp(n + 1, vector<bool>(m + 1));
    dp[0][0] = true;
    for (int j = 1; j <= m; j++) dp[0][j] = dp[0][j - 1] && p[j - 1] == '*';
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) {
            char c = p[j - 1];
            if (c == '*') dp[i][j] = dp[i][j - 1] || dp[i - 1][j];
            else if (c == '?' || c == s[i - 1]) dp[i][j] = dp[i - 1][j - 1];
        }
    return dp[n][m];
}
// @@ q a11
bool canInterleave(string s1, string s2, string s3) {
    int n = s1.size(), m = s2.size();
    if (n + m != (int)s3.size()) return false;
    vector<vector<bool>> dp(n + 1, vector<bool>(m + 1));
    for (int i = 0; i <= n; i++)
        for (int j = 0; j <= m; j++) {
            if (i == 0 && j == 0) { dp[i][j] = true; continue; }
            char c = s3[i + j - 1];
            dp[i][j] = (i > 0 && dp[i - 1][j] && s1[i - 1] == c) || (j > 0 && dp[i][j - 1] && s2[j - 1] == c);
        }
    return dp[n][m];
}
// @@ q a12
string alienOrder(vector<string>& words) {
    map<char, set<char>> adj;
    map<char, int> indeg;
    for (auto& w : words) for (char c : w) { adj[c]; indeg[c]; }   // [] creates empty entries
    for (int i = 0; i + 1 < (int)words.size(); i++) {
        const string &a = words[i], &b = words[i + 1];
        size_t j = 0;
        while (j < a.size() && j < b.size() && a[j] == b[j]) j++;
        if (j < a.size() && j < b.size()) { if (adj[a[j]].insert(b[j]).second) indeg[b[j]]++; }
        else if (a.size() > b.size()) return "";
    }
    priority_queue<char, vector<char>, greater<char>> h;
    for (auto& [c, d] : indeg) if (d == 0) h.push(c);
    string out;
    while (!h.empty()) {
        char c = h.top(); h.pop();
        out += c;
        for (char d : adj[c]) if (--indeg[d] == 0) h.push(d);
    }
    return out.size() == indeg.size() ? out : "";
}
// @@ q a13
int timer;
void bridge(int u, int parent, vector<vector<int>>& adj, vector<int>& disc, vector<int>& low, vector<vector<int>>& out) {
    disc[u] = low[u] = timer++;
    for (int v : adj[u]) {
        if (v == parent) continue;
        if (disc[v] == -1) {
            bridge(v, u, adj, disc, low, out);
            low[u] = min(low[u], low[v]);
            if (low[v] > disc[u]) out.push_back({min(u, v), max(u, v)});
        } else low[u] = min(low[u], disc[v]);
    }
}
vector<vector<int>> criticalCables(int n, vector<vector<int>>& edges) {
    vector<vector<int>> adj(n), out;
    for (auto& e : edges) { adj[e[0]].push_back(e[1]); adj[e[1]].push_back(e[0]); }
    vector<int> disc(n, -1), low(n);
    timer = 0;
    for (int i = 0; i < n; i++) if (disc[i] == -1) bridge(i, -1, adj, disc, low, out);
    return out;
}
// @@ q a14
int swimTime(vector<vector<int>>& g) {
    int n = g.size();
    vector<vector<bool>> seen(n, vector<bool>(n));
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> h;   // (time, row, col)
    h.push({g[0][0], 0, 0});
    seen[0][0] = true;
    int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    while (!h.empty()) {
        auto [t, r, c] = h.top(); h.pop();
        if (r == n - 1 && c == n - 1) return t;
        for (auto& d : D) {
            int nr = r + d[0], nc = c + d[1];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n || seen[nr][nc]) continue;
            seen[nr][nc] = true;
            h.push({max(t, g[nr][nc]), nr, nc});
        }
    }
    return -1;
}
// @@ q a15
struct Node { Node* next[26] = {}; string word; };
void hunt(vector<string>& g, int r, int c, Node* node, vector<string>& out) {
    char ch = g[r][c];
    if (ch == '#' || !node->next[ch - 'a']) return;
    Node* nxt = node->next[ch - 'a'];
    if (!nxt->word.empty()) { out.push_back(nxt->word); nxt->word.clear(); }
    g[r][c] = '#';
    int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    for (auto& d : D) {
        int nr = r + d[0], nc = c + d[1];
        if (nr >= 0 && nr < (int)g.size() && nc >= 0 && nc < (int)g[0].size()) hunt(g, nr, nc, nxt, out);
    }
    g[r][c] = ch;
}
vector<string> boardWords(vector<string> board, vector<string>& words) {
    Node* root = new Node();
    for (const string& w : words) {
        Node* node = root;
        for (char c : w) { if (!node->next[c - 'a']) node->next[c - 'a'] = new Node(); node = node->next[c - 'a']; }
        node->word = w;
    }
    vector<string> out;
    for (int r = 0; r < (int)board.size(); r++) for (int c = 0; c < (int)board[0].size(); c++) hunt(board, r, c, root, out);
    return out;
}
// @@ q a16
int place(int r, int n, vector<bool>& cols, vector<bool>& d1, vector<bool>& d2) {
    if (r == n) return 1;
    int count = 0;
    for (int c = 0; c < n; c++) {
        if (cols[c] || d1[r - c + n] || d2[r + c]) continue;
        cols[c] = d1[r - c + n] = d2[r + c] = true;
        count += place(r + 1, n, cols, d1, d2);
        cols[c] = d1[r - c + n] = d2[r + c] = false;
    }
    return count;
}
int guardLayouts(int n) {
    vector<bool> cols(n), d1(2 * n), d2(2 * n);
    return place(0, n, cols, d1, d2);
}
// @@ q a17
int nxt;
TreeNode* build(vector<int>& pre, unordered_map<int, int>& where, int lo, int hi) {
    if (lo > hi) return nullptr;
    int v = pre[nxt++];
    TreeNode* node = new TreeNode(v);
    node->left = build(pre, where, lo, where[v] - 1);
    node->right = build(pre, where, where[v] + 1, hi);
    return node;
}
TreeNode* rebuildChart(vector<int>& pre, vector<int>& ino) {
    unordered_map<int, int> where;
    for (int i = 0; i < (int)ino.size(); i++) where[ino[i]] = i;
    nxt = 0;
    return build(pre, where, 0, ino.size() - 1);
}
// @@ q a18
int gain(TreeNode* n, int& best) {
    if (!n) return 0;
    int l = max(0, gain(n->left, best)), r = max(0, gain(n->right, best));
    best = max(best, n->val + l + r);
    return n->val + max(l, r);
}
int bestTrail(TreeNode* root) {
    int best = INT_MIN;
    gain(root, best);
    return best;
}
// @@ q a19
TreeNode* find(TreeNode* n, int p, int q) {
    if (!n || n->val == p || n->val == q) return n;
    TreeNode *l = find(n->left, p, q), *r = find(n->right, p, q);
    return l && r ? n : l ? l : r;
}
int familyLca(TreeNode* root, int p, int q) {
    return find(root, p, q)->val;
}
// @@ q a20
int cpuTime(vector<string>& tasks, int n) {
    int cnt[26] = {};
    for (auto& t : tasks) cnt[t[0] - 'A']++;
    int top = *max_element(cnt, cnt + 26), ties = 0;
    for (int c : cnt) if (c == top) ties++;
    return max((int)tasks.size(), (top - 1) * (n + 1) + ties);
}
// @@ q a21
vector<int> splitParcels(string s) {
    int last[26] = {};
    for (int i = 0; i < (int)s.size(); i++) last[s[i] - 'a'] = i;
    vector<int> out;
    int start = 0, end = 0;
    for (int i = 0; i < (int)s.size(); i++) {
        end = max(end, last[s[i] - 'a']);
        if (i == end) { out.push_back(end - start + 1); start = i + 1; }
    }
    return out;
}
// @@ q a22
int cheapBundles(vector<int>& a, int k) {
    if (k <= 1) return 0;
    long long prod = 1;
    int l = 0, count = 0;
    for (int r = 0; r < (int)a.size(); r++) {
        prod *= a[r];
        while (prod >= k) prod /= a[l++];
        count += r - l + 1;
    }
    return count;
}
// @@ q a23
void msort(vector<int>& a, vector<int>& idx, int lo, int hi, vector<int>& ans) {
    if (hi - lo <= 1) return;
    int mid = (lo + hi) / 2;
    msort(a, idx, lo, mid, ans);
    msort(a, idx, mid, hi, ans);
    vector<int> out;
    int j = mid;
    for (int i = lo; i < mid; i++) {
        while (j < hi && a[idx[j]] < a[idx[i]]) out.push_back(idx[j++]);
        ans[idx[i]] += j - mid;
        out.push_back(idx[i]);
    }
    while (j < hi) out.push_back(idx[j++]);
    copy(out.begin(), out.end(), idx.begin() + lo);
}
vector<int> rivalsBehind(vector<int>& a) {
    int n = a.size();
    vector<int> ans(n), idx(n);
    iota(idx.begin(), idx.end(), 0);
    msort(a, idx, 0, n, ans);
    return ans;
}
// @@ q a24
int bestGigs(vector<int>& start, vector<int>& end, vector<int>& profit) {
    int n = start.size();
    vector<int> ord(n);
    iota(ord.begin(), ord.end(), 0);
    sort(ord.begin(), ord.end(), [&](int a, int b) { return end[a] < end[b]; });
    vector<int> best(n + 1);
    for (int i = 0; i < n; i++) {
        int s = start[ord[i]], lo = 0, hi = i;
        while (lo < hi) { int mid = (lo + hi) / 2; if (end[ord[mid]] <= s) lo = mid + 1; else hi = mid; }
        best[i + 1] = max(best[i], best[lo] + profit[ord[i]]);
    }
    return best[n];
}
// @@ q a25
int fewestArrows(vector<vector<int>> points) {
    sort(points.begin(), points.end(), [](auto& a, auto& b) { return a[1] < b[1]; });
    int arrows = 0;
    long long pos = LLONG_MIN;
    for (auto& p : points) if (p[0] > pos) { arrows++; pos = p[1]; }
    return arrows;
}
// @@ q a26
int fareWays(int amount, vector<int>& coins) {
    vector<int> ways(amount + 1);
    ways[0] = 1;
    for (int c : coins) for (int x = c; x <= amount; x++) ways[x] += ways[x - c];
    return ways[amount];
}
// @@ q a27
int mirrorCuts(string s) {
    int n = s.size();
    vector<int> cuts(n);
    iota(cuts.begin(), cuts.end(), 0);
    for (int mid = 0; mid < n; mid++)
        for (int k = 0; k < 2; k++) {
            int l = mid, r = mid + k;
            while (l >= 0 && r < n && s[l] == s[r]) {
                cuts[r] = min(cuts[r], l == 0 ? 0 : cuts[l - 1] + 1);
                l--; r++;
            }
        }
    return cuts[n - 1];
}
// @@ q a28
int solarPanel(vector<string>& rows) {
    int C = rows[0].size(), best = 0;
    vector<int> h(C);
    for (auto& row : rows) {
        for (int c = 0; c < C; c++) h[c] = row[c] == '1' ? h[c] + 1 : 0;
        stack<int> st;
        for (int i = 0; i <= C; i++) {
            int x = i == C ? 0 : h[i];
            while (!st.empty() && h[st.top()] > x) {
                int height = h[st.top()]; st.pop();
                int width = st.empty() ? i : i - st.top() - 1;
                best = max(best, height * width);
            }
            st.push(i);
        }
    }
    return best;
}
// @@ q a29
int fewestRolls(vector<vector<int>>& board) {
    int n = board.size();
    vector<bool> seen(n * n + 1);
    queue<int> q; q.push(1);
    seen[1] = true;
    for (int rolls = 0; !q.empty(); rolls++) {
        for (int k = q.size(); k > 0; k--) {
            int s = q.front(); q.pop();
            if (s == n * n) return rolls;
            for (int t = s + 1; t <= min(s + 6, n * n); t++) {
                int r = (t - 1) / n, c = (t - 1) % n;
                int d = board[n - 1 - r][r % 2 == 0 ? c : n - 1 - c];
                int dest = d == -1 ? t : d;
                if (!seen[dest]) { seen[dest] = true; q.push(dest); }
            }
        }
    }
    return -1;
}
// @@ q a30
unordered_map<string, string> par;
string top(string x) {
    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }
    return x;
}
vector<vector<string>> mergeAccounts(vector<vector<string>>& accounts) {
    par.clear();
    unordered_map<string, string> owner;
    for (auto& acc : accounts)
        for (size_t i = 1; i < acc.size(); i++) {
            const string& e = acc[i];
            if (!par.count(e)) par[e] = e;
            owner[e] = acc[0];
            par[top(e)] = top(acc[1]);
        }
    unordered_map<string, set<string>> groups;   // set keeps emails sorted
    for (auto& [e, p] : par) groups[top(e)].insert(e);
    vector<vector<string>> out;
    for (auto& [root, emails] : groups) {
        vector<string> row{owner[root]};
        row.insert(row.end(), emails.begin(), emails.end());
        out.push_back(row);
    }
    return out;
}
