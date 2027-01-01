// C++ for patterns 21–30 (dsa3.py).

// @@ syn gb 0
queue<pair<int, int>> q; q.push({r, c});
// @@ syn gb 1
unordered_set<string> seen{start};
// @@ syn gb 2
for (int dr = -1; dr <= 1; dr++) for (int dc = -1; dc <= 1; dc++)
// @@ syn gb 3
string t = s; t[i] = ch;   // strings are mutable in C++
// @@ tpl gb
int shortest(string start, string target) {
    queue<string> q; q.push(start);
    unordered_set<string> seen{start};
    for (int steps = 0; !q.empty(); steps++) {
        for (int s = q.size(); s > 0; s--) {
            string node = q.front(); q.pop();
            if (node == target) return steps;
            for (const string& nb : neighbours(node))
                if (seen.insert(nb).second) q.push(nb);
        }
    }
    return -1;
}
// @@ q gb1
int rotMinutes(vector<vector<int>> g) {
    int R = g.size(), C = g[0].size(), fresh = 0, minutes = 0;
    queue<pair<int, int>> q;
    for (int r = 0; r < R; r++) for (int c = 0; c < C; c++) {
        if (g[r][c] == 2) q.push({r, c});
        else if (g[r][c] == 1) fresh++;
    }
    int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    while (!q.empty() && fresh > 0) {
        for (int s = q.size(); s > 0; s--) {
            auto [r, c] = q.front(); q.pop();
            for (auto& d : D) {
                int nr = r + d[0], nc = c + d[1];
                if (nr >= 0 && nr < R && nc >= 0 && nc < C && g[nr][nc] == 1) { g[nr][nc] = 2; fresh--; q.push({nr, nc}); }
            }
        }
        minutes++;
    }
    return fresh == 0 ? minutes : -1;
}
// @@ q gb2
int robotPath(vector<vector<int>> g) {
    int n = g.size();
    if (g[0][0] == 1 || g[n - 1][n - 1] == 1) return -1;
    queue<array<int, 3>> q;   // (row, col, cells so far)
    q.push({0, 0, 1});
    g[0][0] = 1;
    while (!q.empty()) {
        auto [r, c, d] = q.front(); q.pop();
        if (r == n - 1 && c == n - 1) return d;
        for (int dr = -1; dr <= 1; dr++) for (int dc = -1; dc <= 1; dc++) {
            int nr = r + dr, nc = c + dc;
            if (nr >= 0 && nr < n && nc >= 0 && nc < n && g[nr][nc] == 0) { g[nr][nc] = 1; q.push({nr, nc, d + 1}); }
        }
    }
    return -1;
}
// @@ q gb3
int crackLock(vector<string>& deadends, string target) {
    unordered_set<string> seen(deadends.begin(), deadends.end());
    if (!seen.insert("0000").second) return -1;
    queue<string> q; q.push("0000");
    for (int moves = 0; !q.empty(); moves++) {
        for (int s = q.size(); s > 0; s--) {
            string cur = q.front(); q.pop();
            if (cur == target) return moves;
            for (int i = 0; i < 4; i++) {
                int d = cur[i] - '0';
                for (int nd : {(d + 1) % 10, (d + 9) % 10}) {
                    string t = cur;
                    t[i] = '0' + nd;
                    if (seen.insert(t).second) q.push(t);
                }
            }
        }
    }
    return -1;
}
// @@ q gb4
int ladder(string begin, string end, vector<string>& words) {
    unordered_set<string> left(words.begin(), words.end());
    if (!left.count(end)) return 0;
    queue<string> q; q.push(begin);
    for (int steps = 1; !q.empty(); steps++) {
        for (int s = q.size(); s > 0; s--) {
            string w = q.front(); q.pop();
            if (w == end) return steps;
            for (int i = 0; i < (int)w.size(); i++) {
                char old = w[i];
                for (char ch = 'a'; ch <= 'z'; ch++) {
                    w[i] = ch;
                    if (left.erase(w)) q.push(w);
                }
                w[i] = old;
            }
        }
    }
    return 0;
}

// @@ syn ts 0
vector<vector<int>> adj(n);
// @@ syn ts 1
adj[a].push_back(b); indeg[b]++;
// @@ syn ts 2
for (int i = 0; i < n; i++) if (indeg[i] == 0) q.push(i);
// @@ syn ts 3
unordered_map<string, vector<string>> m;  m[key].push_back(x);
// @@ tpl ts
vector<int> topo(int n, vector<vector<int>>& edges) {   // [a, b]: a before b
    vector<vector<int>> adj(n);
    vector<int> indeg(n);
    for (auto& e : edges) { adj[e[0]].push_back(e[1]); indeg[e[1]]++; }
    queue<int> q;
    for (int i = 0; i < n; i++) if (indeg[i] == 0) q.push(i);
    vector<int> order;
    while (!q.empty()) {
        int x = q.front(); q.pop();
        order.push_back(x);
        for (int y : adj[x]) if (--indeg[y] == 0) q.push(y);
    }
    return (int)order.size() == n ? order : vector<int>{};   // empty = cycle
}
// @@ q ts1
bool canFinish(int n, vector<vector<int>>& pre) {
    vector<vector<int>> adj(n);
    vector<int> indeg(n);
    for (auto& p : pre) { adj[p[1]].push_back(p[0]); indeg[p[0]]++; }
    queue<int> q;
    for (int i = 0; i < n; i++) if (indeg[i] == 0) q.push(i);
    int taken = 0;
    while (!q.empty()) {
        int x = q.front(); q.pop();
        taken++;
        for (int y : adj[x]) if (--indeg[y] == 0) q.push(y);
    }
    return taken == n;
}
// @@ q ts2
vector<int> buildOrder(int n, vector<vector<int>>& deps) {
    vector<vector<int>> adj(n);
    vector<int> indeg(n);
    for (auto& d : deps) { adj[d[1]].push_back(d[0]); indeg[d[0]]++; }
    priority_queue<int, vector<int>, greater<int>> h;
    for (int i = 0; i < n; i++) if (indeg[i] == 0) h.push(i);
    vector<int> order;
    while (!h.empty()) {
        int x = h.top(); h.pop();
        order.push_back(x);
        for (int y : adj[x]) if (--indeg[y] == 0) h.push(y);
    }
    return (int)order.size() == n ? order : vector<int>{};
}
// @@ q ts3
int semesters(int n, vector<vector<int>>& rel) {
    vector<vector<int>> adj(n + 1);
    vector<int> indeg(n + 1);
    for (auto& r : rel) { adj[r[0]].push_back(r[1]); indeg[r[1]]++; }
    queue<int> q;
    for (int i = 1; i <= n; i++) if (indeg[i] == 0) q.push(i);
    int sems = 0, taken = 0;
    while (!q.empty()) {
        sems++;
        for (int s = q.size(); s > 0; s--) {
            int x = q.front(); q.pop();
            taken++;
            for (int y : adj[x]) if (--indeg[y] == 0) q.push(y);
        }
    }
    return taken == n ? sems : -1;
}
// @@ q ts4
vector<string> cookable(vector<string>& recipes, vector<vector<string>>& ingredients, vector<string>& supplies) {
    unordered_map<string, vector<string>> usedBy;
    unordered_map<string, int> missing;
    for (int i = 0; i < (int)recipes.size(); i++) {
        missing[recipes[i]] = ingredients[i].size();
        for (const string& x : ingredients[i]) usedBy[x].push_back(recipes[i]);
    }
    queue<string> q;
    for (const string& s : supplies) q.push(s);
    vector<string> out;
    while (!q.empty()) {
        string have = q.front(); q.pop();
        for (const string& r : usedBy[have]) {
            if (--missing[r] == 0) { out.push_back(r); q.push(r); }
        }
    }
    return out;
}

// @@ syn uf 0
vector<int> parent(n); iota(parent.begin(), parent.end(), 0);
// @@ syn uf 1
while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }
// @@ syn uf 2
sort(edges.begin(), edges.end(), [](auto& a, auto& b) { return a[2] < b[2]; });
// @@ syn uf 3
c - 'a'
// @@ tpl uf
vector<int> parent;
int find(int x) {
    while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
    return x;
}
bool unite(int a, int b) {               // "union" is a keyword in C++
    int ra = find(a), rb = find(b);
    if (ra == rb) return false;          // already together
    parent[ra] = rb;
    return true;
}
// @@ q uf1
int root(vector<int>& p, int x) {
    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }
    return x;
}
int networks(int n, vector<vector<int>>& edges) {
    vector<int> p(n);
    iota(p.begin(), p.end(), 0);
    int count = n;
    for (auto& e : edges) {
        int ra = root(p, e[0]), rb = root(p, e[1]);
        if (ra != rb) { p[ra] = rb; count--; }
    }
    return count;
}
// @@ q uf2
int top(vector<int>& p, int x) {
    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }
    return x;
}
vector<int> extraCable(vector<vector<int>>& edges) {
    vector<int> p(edges.size() + 1);
    iota(p.begin(), p.end(), 0);
    for (auto& e : edges) {
        int ra = top(p, e[0]), rb = top(p, e[1]);
        if (ra == rb) return e;
        p[ra] = rb;
    }
    return {};
}
// @@ q uf3
int lead(vector<int>& p, int x) {
    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }
    return x;
}
bool statementsOk(vector<string>& eqs) {
    vector<int> p(26);
    iota(p.begin(), p.end(), 0);
    for (auto& e : eqs) if (e[1] == '=') p[lead(p, e[0] - 'a')] = lead(p, e[3] - 'a');
    for (auto& e : eqs) if (e[1] == '!' && lead(p, e[0] - 'a') == lead(p, e[3] - 'a')) return false;
    return true;
}
// @@ q uf4
int chief(vector<int>& p, int x) {
    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }
    return x;
}
int connectVillages(int n, vector<vector<int>> roads) {
    vector<int> p(n + 1);
    iota(p.begin(), p.end(), 0);
    sort(roads.begin(), roads.end(), [](auto& x, auto& y) { return x[2] < y[2]; });
    int total = 0, used = 0;
    for (auto& r : roads) {
        int ra = chief(p, r[0]), rb = chief(p, r[1]);
        if (ra != rb) { p[ra] = rb; total += r[2]; used++; }
    }
    return used == n - 1 ? total : -1;
}

// @@ syn dj 0
const int INF = INT_MAX;
// @@ syn dj 1
pq.push({d, v});   // pq of pair<int, int>, min-heap with greater<>
// @@ syn dj 2
adj[u].push_back({v, w});
// @@ syn dj 3
if (d > dist[u]) continue;
// @@ tpl dj
vector<int> dijkstra(int n, vector<vector<int>>& edges, int src) {   // edges: [u, v, w]
    vector<vector<pair<int, int>>> adj(n);
    for (auto& e : edges) adj[e[0]].push_back({e[1], e[2]});
    vector<int> dist(n, INT_MAX);
    dist[src] = 0;
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;   // (cost, node)
    pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (d > dist[u]) continue;                                           // stale
        for (auto [v, w] : adj[u])
            if (d + w < dist[v]) { dist[v] = d + w; pq.push({dist[v], v}); }
    }
    return dist;
}
// @@ q dj1
int broadcastTime(vector<vector<int>>& times, int n, int k) {
    vector<vector<pair<int, int>>> adj(n + 1);
    for (auto& t : times) adj[t[0]].push_back({t[1], t[2]});
    vector<int> dist(n + 1, INT_MAX);
    dist[k] = 0;
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
    pq.push({0, k});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (d > dist[u]) continue;
        for (auto [v, w] : adj[u])
            if (d + w < dist[v]) { dist[v] = d + w; pq.push({dist[v], v}); }
    }
    int best = *max_element(dist.begin() + 1, dist.end());
    return best == INT_MAX ? -1 : best;
}
// @@ q dj2
int cheapestRide(int n, vector<vector<int>>& roads, int src, int dst) {
    vector<vector<pair<int, int>>> adj(n);
    for (auto& r : roads) { adj[r[0]].push_back({r[1], r[2]}); adj[r[1]].push_back({r[0], r[2]}); }
    vector<int> dist(n, INT_MAX);
    dist[src] = 0;
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (u == dst) return d;
        if (d > dist[u]) continue;
        for (auto [v, w] : adj[u])
            if (d + w < dist[v]) { dist[v] = d + w; pq.push({dist[v], v}); }
    }
    return -1;
}
// @@ q dj3
int easiestHike(vector<vector<int>>& h) {
    int R = h.size(), C = h[0].size();
    vector<vector<int>> best(R, vector<int>(C, INT_MAX));
    best[0][0] = 0;
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> pq;   // (effort, row, col)
    pq.push({0, 0, 0});
    int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    while (!pq.empty()) {
        auto [d, r, c] = pq.top(); pq.pop();
        if (r == R - 1 && c == C - 1) return d;
        if (d > best[r][c]) continue;
        for (auto& dd : D) {
            int nr = r + dd[0], nc = c + dd[1];
            if (nr < 0 || nr >= R || nc < 0 || nc >= C) continue;
            int nd = max(d, abs(h[nr][nc] - h[r][c]));
            if (nd < best[nr][nc]) { best[nr][nc] = nd; pq.push({nd, nr, nc}); }
        }
    }
    return -1;
}
// @@ q dj4
int cheapestFlight(int n, vector<vector<int>>& flights, int src, int dst, int k) {
    const int INF = INT_MAX;
    vector<int> prices(n, INF);
    prices[src] = 0;
    for (int i = 0; i <= k; i++) {
        vector<int> tmp = prices;
        for (auto& f : flights)
            if (prices[f[0]] != INF && prices[f[0]] + f[2] < tmp[f[1]]) tmp[f[1]] = prices[f[0]] + f[2];
        prices = tmp;
    }
    return prices[dst] == INF ? -1 : prices[dst];
}

// @@ syn bt 0
out.push_back(path);   // push_back copies the vector
// @@ syn bt 1
path.push_back(x); … path.pop_back();
// @@ syn bt 2
vector<bool> used(n);
// @@ syn bt 3
a helper function taking the vectors by reference (&)
// @@ tpl bt
void go(vector<int>& a, int i, vector<int>& path, vector<vector<int>>& out) {
    if (i == (int)a.size()) { out.push_back(path); return; }   // push_back saves a copy
    path.push_back(a[i]); go(a, i + 1, path, out); path.pop_back();   // take, undo
    go(a, i + 1, path, out);                                    // skip
}
vector<vector<int>> allSubsets(vector<int>& a) {
    vector<vector<int>> out;
    vector<int> path;
    go(a, 0, path, out);
    return out;
}
// @@ q bt1
void pick(vector<int>& a, int i, vector<int>& path, vector<vector<int>>& out) {
    if (i == (int)a.size()) { out.push_back(path); return; }
    path.push_back(a[i]);
    pick(a, i + 1, path, out);
    path.pop_back();
    pick(a, i + 1, path, out);
}
vector<vector<int>> toppingCombos(vector<int>& a) {
    vector<vector<int>> out;
    vector<int> path;
    pick(a, 0, path, out);
    return out;
}
// @@ q bt2
void perm(vector<int>& a, vector<bool>& used, vector<int>& path, vector<vector<int>>& out) {
    if (path.size() == a.size()) { out.push_back(path); return; }
    for (int i = 0; i < (int)a.size(); i++) {
        if (used[i]) continue;
        used[i] = true; path.push_back(a[i]);
        perm(a, used, path, out);
        path.pop_back(); used[i] = false;
    }
}
vector<vector<int>> seatOrders(vector<int>& a) {
    vector<vector<int>> out;
    vector<int> path;
    vector<bool> used(a.size());
    perm(a, used, path, out);
    return out;
}
// @@ q bt3
void combo(vector<int>& c, int start, int rem, vector<int>& path, vector<vector<int>>& out) {
    if (rem == 0) { out.push_back(path); return; }
    for (int i = start; i < (int)c.size(); i++) {
        if (c[i] > rem) continue;
        path.push_back(c[i]);
        combo(c, i, rem - c[i], path, out);
        path.pop_back();
    }
}
vector<vector<int>> payWays(vector<int>& coins, int target) {
    vector<vector<int>> out;
    vector<int> path;
    combo(coins, 0, target, path, out);
    return out;
}
// @@ q bt4
bool trace(vector<string>& b, const string& w, vector<vector<bool>>& used, int r, int c, int i) {
    if (i == (int)w.size()) return true;
    if (r < 0 || r >= (int)b.size() || c < 0 || c >= (int)b[0].size() || used[r][c] || b[r][c] != w[i]) return false;
    used[r][c] = true;
    bool ok = trace(b, w, used, r + 1, c, i + 1) || trace(b, w, used, r - 1, c, i + 1) || trace(b, w, used, r, c + 1, i + 1) || trace(b, w, used, r, c - 1, i + 1);
    used[r][c] = false;
    return ok;
}
bool findWord(vector<string>& board, string word) {
    vector<vector<bool>> used(board.size(), vector<bool>(board[0].size()));
    for (int r = 0; r < (int)board.size(); r++)
        for (int c = 0; c < (int)board[0].size(); c++)
            if (trace(board, word, used, r, c, 0)) return true;
    return false;
}

// @@ syn gr 0
lo = min(lo, x);
// @@ syn gr 1
sort(iv.begin(), iv.end(), [](auto& a, auto& b) { return a[1] < b[1]; });
// @@ syn gr 2
max(a, b)
// @@ syn gr 3
accumulate(a.begin(), a.end(), 0)
// @@ tpl gr
int greedy(vector<vector<int>> items) {
    sort(items.begin(), items.end(), [](auto& a, auto& b) { return key(a) < key(b); });   // sort by the right thing
    int answer = 0;
    for (auto& x : items) if (canTake(x)) { take(x); answer++; }
    return answer;
}
// @@ q gr1
int goldProfit(vector<int>& prices) {
    int lo = INT_MAX, best = 0;
    for (int p : prices) {
        lo = min(lo, p);
        best = max(best, p - lo);
    }
    return best;
}
// @@ q gr2
bool canCross(vector<int>& a) {
    int far = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        if (i > far) return false;
        far = max(far, i + a[i]);
    }
    return true;
}
// @@ q gr3
int ringStart(vector<int>& gas, vector<int>& cost) {
    int total = 0, tank = 0, start = 0;
    for (int i = 0; i < (int)gas.size(); i++) {
        total += gas[i] - cost[i];
        tank += gas[i] - cost[i];
        if (tank < 0) { start = i + 1; tank = 0; }
    }
    return total < 0 ? -1 : start;
}
// @@ q gr4
int cancelFewest(vector<vector<int>> iv) {
    sort(iv.begin(), iv.end(), [](auto& a, auto& b) { return a[1] < b[1]; });
    long long end = LLONG_MIN;
    int removed = 0;
    for (auto& x : iv) {
        if (x[0] >= end) end = x[1];
        else removed++;
    }
    return removed;
}

// @@ syn dp1 0
vector<int> dp(n + 1);
// @@ syn dp1 1
vector<int> dp(n + 1, INT_MAX);
// @@ syn dp1 2
unordered_map<int, int> memo;   // or vector<int> memo(n + 1, -1)
// @@ syn dp1 3
int t = a + b; a = b; b = t;
// @@ tpl dp1
int ways(int n) {
    vector<int> dp(n + 1);
    dp[0] = 1;                                       // base case
    for (int i = 1; i <= n; i++)
        dp[i] = dp[i - 1] + (i >= 2 ? dp[i - 2] : 0);  // transition
    return dp[n];
}
// @@ q dp1a
int climbWays(int n) {
    int a = 1, b = 1;
    for (int i = 1; i < n; i++) { int t = a + b; a = b; b = t; }
    return b;
}
// @@ q dp1b
int bestStalls(vector<int>& a) {
    int prev2 = 0, prev1 = 0;
    for (int x : a) { int cur = max(prev1, prev2 + x); prev2 = prev1; prev1 = cur; }
    return prev1;
}
// @@ q dp1c
int fewestCoins(vector<int>& coins, int amount) {
    vector<int> dp(amount + 1, amount + 1);   // "infinity": more than any real answer
    dp[0] = 0;
    for (int x = 1; x <= amount; x++)
        for (int c : coins) if (c <= x) dp[x] = min(dp[x], dp[x - c] + 1);
    return dp[amount] > amount ? -1 : dp[amount];
}
// @@ q dp1d
int bestStretch(vector<int>& a) {
    int cur = a[0], best = a[0];
    for (int i = 1; i < (int)a.size(); i++) {
        cur = max(a[i], cur + a[i]);
        best = max(best, cur);
    }
    return best;
}

// @@ syn dp2 0
vector<vector<int>> dp(R, vector<int>(C));
// @@ syn dp2 1
—
// @@ syn dp2 2
for (int w = W; w >= wt; w--)
// @@ syn dp2 3
vector<bool> can(T + 1);
// @@ tpl dp2
int knapsack(vector<int>& wt, vector<int>& val, int W) {
    vector<int> best(W + 1);                  // best[w] = best value with capacity w
    for (int i = 0; i < (int)wt.size(); i++)
        for (int w = W; w >= wt[i]; w--)      // downward: item used once
            best[w] = max(best[w], best[w - wt[i]] + val[i]);
    return best[W];
}
// @@ q dp2a
int cityRoutes(int m, int n) {
    vector<int> row(n, 1);
    for (int r = 1; r < m; r++)
        for (int c = 1; c < n; c++) row[c] += row[c - 1];
    return row[n - 1];
}
// @@ q dp2b
int cheapestTolls(vector<vector<int>>& g) {
    int R = g.size(), C = g[0].size();
    vector<vector<int>> dp(R, vector<int>(C));
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++) {
            if (r == 0 && c == 0) dp[r][c] = g[r][c];
            else if (r == 0) dp[r][c] = dp[r][c - 1] + g[r][c];
            else if (c == 0) dp[r][c] = dp[r - 1][c] + g[r][c];
            else dp[r][c] = g[r][c] + min(dp[r - 1][c], dp[r][c - 1]);
        }
    return dp[R - 1][C - 1];
}
// @@ q dp2c
int packBag(vector<int>& wt, vector<int>& val, int W) {
    vector<int> best(W + 1);
    for (int i = 0; i < (int)wt.size(); i++)
        for (int w = W; w >= wt[i]; w--) best[w] = max(best[w], best[w - wt[i]] + val[i]);
    return best[W];
}
// @@ q dp2d
bool evenSplit(vector<int>& a) {
    int total = accumulate(a.begin(), a.end(), 0);
    if (total % 2 == 1) return false;
    int half = total / 2;
    vector<bool> can(half + 1);
    can[0] = true;
    for (int x : a)
        for (int s = half; s >= x; s--) can[s] = can[s] || can[s - x];
    return can[half];
}

// @@ syn dps 0
vector<vector<int>> dp(n + 1, vector<int>(m + 1));
// @@ syn dps 1
a[i - 1]   // row i = the first i letters
// @@ syn dps 2
min({x, y, z})
// @@ syn dps 3
s.substr(i, j - i)   // start and LENGTH, not end
// @@ syn dps 4
unordered_set<string> words(list.begin(), list.end());
// @@ tpl dps
int lcs(string a, string b) {
    int n = a.size(), m = b.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            dp[i][j] = a[i - 1] == b[j - 1] ? dp[i - 1][j - 1] + 1   // match
                                            : max(dp[i - 1][j], dp[i][j - 1]);
    return dp[n][m];
}
// @@ q dps1
int samePart(string a, string b) {
    int n = a.size(), m = b.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            dp[i][j] = a[i - 1] == b[j - 1] ? dp[i - 1][j - 1] + 1 : max(dp[i - 1][j], dp[i][j - 1]);
    return dp[n][m];
}
// @@ q dps2
int editDistance(string a, string b) {
    int n = a.size(), m = b.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1));
    for (int i = 0; i <= n; i++) dp[i][0] = i;
    for (int j = 0; j <= m; j++) dp[0][j] = j;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            dp[i][j] = a[i - 1] == b[j - 1] ? dp[i - 1][j - 1]
                     : 1 + min({dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]});
    return dp[n][m];
}
// @@ q dps3
string longestPalindrome(string s) {
    string best = s.substr(0, min<size_t>(1, s.size()));
    int n = s.size();
    for (int i = 0; i < n; i++)
        for (int k = 0; k < 2; k++) {
            int l = i, r = i + k;
            while (l >= 0 && r < n && s[l] == s[r]) { l--; r++; }
            if (r - l - 1 > (int)best.size()) best = s.substr(l + 1, r - l - 1);
        }
    return best;
}
// @@ q dps4
bool canSplit(string s, vector<string>& words) {
    unordered_set<string> ws(words.begin(), words.end());
    int n = s.size();
    vector<bool> ok(n + 1);
    ok[0] = true;
    for (int i = 1; i <= n; i++)
        for (int j = 0; j < i; j++)
            if (ok[j] && ws.count(s.substr(j, i - j))) { ok[i] = true; break; }
    return ok[n];
}

// @@ syn trie 0
struct Node { Node* next[26] = {}; bool end = false; };
// @@ syn trie 1
node->end = true;
// @@ syn trie 2
if (node->next[c - 'a'])
// @@ syn trie 3
for (int k = 0; k < 26; k++)
// @@ tpl trie
struct Node { Node* next[26] = {}; bool end = false; int count = 0; };
Node* build(vector<string>& words) {
    Node* root = new Node();
    for (const string& w : words) {
        Node* node = root;
        for (char c : w) {
            if (!node->next[c - 'a']) node->next[c - 'a'] = new Node();   // create
            node = node->next[c - 'a'];                                    // walk
        }
        node->end = true;                                                  // word ends here
    }
    return root;
}
// @@ q trie1
struct Node { Node* next[26] = {}; int count = 0; };
vector<int> prefixCounts(vector<string>& words, vector<string>& queries) {
    Node* root = new Node();
    for (const string& w : words) {
        Node* node = root;
        for (char c : w) {
            if (!node->next[c - 'a']) node->next[c - 'a'] = new Node();
            node = node->next[c - 'a'];
            node->count++;
        }
    }
    vector<int> out;
    for (const string& q : queries) {
        Node* node = root;
        for (char c : q) { node = node->next[c - 'a']; if (!node) break; }
        out.push_back(node ? node->count : 0);
    }
    return out;
}
// @@ q trie2
struct Node { Node* next[26] = {}; bool end = false; };
string toRoots(vector<string>& roots, string sentence) {
    Node* trie = new Node();
    for (const string& r : roots) {
        Node* node = trie;
        for (char c : r) {
            if (!node->next[c - 'a']) node->next[c - 'a'] = new Node();
            node = node->next[c - 'a'];
        }
        node->end = true;
    }
    stringstream ss(sentence);
    string w, out;
    while (ss >> w) {
        Node* node = trie;
        string rep = w;
        for (int i = 0; i < (int)w.size(); i++) {
            node = node->next[w[i] - 'a'];
            if (!node) break;
            if (node->end) { rep = w.substr(0, i + 1); break; }
        }
        out += (out.empty() ? "" : " ") + rep;
    }
    return out;
}
// @@ q trie3
struct Node { Node* next[26] = {}; vector<string> top; };
vector<vector<string>> suggestions(vector<string> products, string word) {
    sort(products.begin(), products.end());
    Node* root = new Node();
    for (const string& p : products) {
        Node* node = root;
        for (char c : p) {
            if (!node->next[c - 'a']) node->next[c - 'a'] = new Node();
            node = node->next[c - 'a'];
            if (node->top.size() < 3) node->top.push_back(p);
        }
    }
    vector<vector<string>> out;
    Node* node = root;
    for (char c : word) {
        node = node ? node->next[c - 'a'] : nullptr;
        out.push_back(node ? node->top : vector<string>{});
    }
    return out;
}
// @@ q trie4
struct Node { Node* next[26] = {}; string word; };
void walk(Node* node, string& best) {
    for (Node* child : node->next) {
        if (!child || child->word.empty()) continue;
        if (child->word.size() > best.size()) best = child->word;
        walk(child, best);
    }
}
string longestBuilt(vector<string>& words) {
    Node* root = new Node();
    for (const string& w : words) {
        Node* node = root;
        for (char c : w) {
            if (!node->next[c - 'a']) node->next[c - 'a'] = new Node();
            node = node->next[c - 'a'];
        }
        node->word = w;
    }
    string best;
    walk(root, best);
    return best;
}
