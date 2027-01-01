// C++ for the advanced arena, Twin-Stance Duels b1–b10 and Hall of Traps e1–e10 (dsa7.py).

// @@ syn duo 0
sort(a.begin(), a.end(), [](auto& x, auto& y) { return x[1] != y[1] ? x[1] > y[1] : x[0] < y[0]; });
// @@ syn duo 1
lower_bound(a.begin(), a.end(), x) - a.begin()
// @@ syn duo 2
priority_queue<int> h;   // max-heap; add greater<int> for a min-heap
// @@ syn duo 3
map<pair<int, int>, int> memo;   // or a vector<vector<int>> filled with -1
// @@ syn duo 4
INT_MIN, INT_MAX
// @@ tpl duo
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
// @@ syn trap 0
sort(a.begin(), a.end(), [](auto& x, auto& y) { return x[1] != y[1] ? x[1] > y[1] : x[0] < y[0]; });
// @@ syn trap 1
lower_bound(a.begin(), a.end(), x) - a.begin()
// @@ syn trap 2
priority_queue<int> h;   // max-heap; add greater<int> for a min-heap
// @@ syn trap 3
map<pair<int, int>, int> memo;   // or a vector<vector<int>> filled with -1
// @@ syn trap 4
INT_MIN, INT_MAX
// @@ tpl trap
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
// @@ q b1
vector<string> trendingWords(vector<string>& words, int k) {
    unordered_map<string, int> cnt;
    for (auto& w : words) cnt[w]++;
    vector<string> keys;
    for (auto& [w, c] : cnt) keys.push_back(w);
    sort(keys.begin(), keys.end(), [&](const string& a, const string& b) {
        return cnt[a] != cnt[b] ? cnt[a] > cnt[b] : a < b;
    });
    keys.resize(k);
    return keys;
}
// @@ q b2
int kthPairGap(vector<int> a, int k) {
    sort(a.begin(), a.end());
    int lo = 0, hi = a.back() - a[0];
    while (lo < hi) {
        int mid = (lo + hi) / 2, count = 0, l = 0;
        for (int r = 0; r < (int)a.size(); r++) {
            while (a[r] - a[l] > mid) l++;
            count += r - l;
        }
        if (count >= k) hi = mid; else lo = mid + 1;
    }
    return lo;
}
// @@ q b3
void mark(vector<vector<int>>& g, int r, int c, queue<pair<int, int>>& q) {
    if (r < 0 || r >= (int)g.size() || c < 0 || c >= (int)g[0].size() || g[r][c] != 1) return;
    g[r][c] = 2;
    q.push({r, c});
    mark(g, r + 1, c, q); mark(g, r - 1, c, q); mark(g, r, c + 1, q); mark(g, r, c - 1, q);
}
int shortestBridge(vector<vector<int>> g) {
    int R = g.size(), C = g[0].size();
    queue<pair<int, int>> q;
    bool found = false;
    for (int r = 0; r < R && !found; r++) for (int c = 0; c < C && !found; c++)
        if (g[r][c] == 1) { mark(g, r, c, q); found = true; }
    int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    for (int steps = 0; !q.empty(); steps++) {
        for (int k = q.size(); k > 0; k--) {
            auto [r, c] = q.front(); q.pop();
            for (auto& d : D) {
                int nr = r + d[0], nc = c + d[1];
                if (nr < 0 || nr >= R || nc < 0 || nc >= C) continue;
                if (g[nr][nc] == 1) return steps;
                if (g[nr][nc] == 0) { g[nr][nc] = 2; q.push({nr, nc}); }
            }
        }
    }
    return -1;
}
// @@ q b4
int root(vector<int>& p, int x) {
    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }
    return x;
}
vector<int> risingIslands(int m, int n, vector<vector<int>>& positions) {
    vector<int> parent(m * n, -1), out;
    int count = 0;
    int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    for (auto& pos : positions) {
        int r = pos[0], c = pos[1], i = r * n + c;
        if (parent[i] != -1) { out.push_back(count); continue; }
        parent[i] = i;
        count++;
        for (auto& d : D) {
            int nr = r + d[0], nc = c + d[1], j = nr * n + nc;
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || parent[j] == -1) continue;
            int a = root(parent, i), b = root(parent, j);
            if (a != b) { parent[a] = b; count--; }
        }
        out.push_back(count);
    }
    return out;
}
// @@ q b5
vector<vector<int>> teamFree(vector<vector<vector<int>>>& schedules) {
    vector<vector<int>> iv, out;
    for (auto& emp : schedules) iv.insert(iv.end(), emp.begin(), emp.end());
    sort(iv.begin(), iv.end());
    int end = iv[0][1];
    for (auto& x : iv) {
        if (x[0] > end) out.push_back({end, x[0]});
        end = max(end, x[1]);
    }
    return out;
}
// @@ q b6
void visit(const string& a, unordered_map<string, priority_queue<string, vector<string>, greater<string>>>& adj, vector<string>& route) {
    auto& q = adj[a];
    while (!q.empty()) {
        string nxt = q.top(); q.pop();
        visit(nxt, adj, route);
    }
    route.push_back(a);   // added on the way back, so reverse at the end
}
vector<string> itinerary(vector<vector<string>>& tickets) {
    unordered_map<string, priority_queue<string, vector<string>, greater<string>>> adj;
    for (auto& t : tickets) adj[t[0]].push(t[1]);
    vector<string> route;
    visit("JFK", adj, route);
    reverse(route.begin(), route.end());
    return route;
}
// @@ q b7
int climb(vector<vector<int>>& m, vector<vector<int>>& memo, int r, int c) {
    if (memo[r][c] > 0) return memo[r][c];
    int b = 1;
    int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    for (auto& d : D) {
        int nr = r + d[0], nc = c + d[1];
        if (nr >= 0 && nr < (int)m.size() && nc >= 0 && nc < (int)m[0].size() && m[nr][nc] > m[r][c]) b = max(b, 1 + climb(m, memo, nr, nc));
    }
    return memo[r][c] = b;
}
int longestUphill(vector<vector<int>>& m) {
    vector<vector<int>> memo(m.size(), vector<int>(m[0].size()));
    int ans = 0;
    for (int r = 0; r < (int)m.size(); r++) for (int c = 0; c < (int)m[0].size(); c++) ans = max(ans, climb(m, memo, r, c));
    return ans;
}
// @@ q b8
int degreeTime(int n, vector<vector<int>>& rel, vector<int>& time) {
    vector<vector<int>> adj(n + 1);
    vector<int> indeg(n + 1), start(n + 1);
    for (auto& r : rel) { adj[r[0]].push_back(r[1]); indeg[r[1]]++; }
    queue<int> q;
    for (int i = 1; i <= n; i++) if (indeg[i] == 0) q.push(i);
    int best = 0;
    while (!q.empty()) {
        int x = q.front(); q.pop();
        int fin = start[x] + time[x - 1];
        best = max(best, fin);
        for (int y : adj[x]) { start[y] = max(start[y], fin); if (--indeg[y] == 0) q.push(y); }
    }
    return best;
}
// @@ q b9
int fewestBuses(vector<vector<int>>& routes, int source, int target) {
    if (source == target) return 0;
    unordered_map<int, vector<int>> at;
    for (int b = 0; b < (int)routes.size(); b++) for (int s : routes[b]) at[s].push_back(b);
    unordered_set<int> usedBus, usedStop{source};
    queue<int> q; q.push(source);
    for (int buses = 1; !q.empty(); buses++) {
        for (int k = q.size(); k > 0; k--) {
            int s = q.front(); q.pop();
            for (int b : at[s]) {
                if (!usedBus.insert(b).second) continue;
                for (int t : routes[b]) {
                    if (t == target) return buses;
                    if (usedStop.insert(t).second) q.push(t);
                }
            }
        }
    }
    return -1;
}
// @@ q b10
vector<int> popularDishes(vector<string>& ops, vector<int>& vals) {
    unordered_map<int, int> cnt;
    unordered_map<int, stack<int>> group;   // frequency -> dishes pushed at that frequency
    int maxf = 0;
    vector<int> out;
    for (int i = 0; i < (int)ops.size(); i++) {
        if (ops[i] == "push") {
            int f = ++cnt[vals[i]];
            group[f].push(vals[i]);
            maxf = max(maxf, f);
        } else {
            int x = group[maxf].top(); group[maxf].pop();
            cnt[x]--;
            if (group[maxf].empty()) maxf--;
            out.push_back(x);
        }
    }
    return out;
}

// @@ q e1
int reverseReading(int x) {
    long long rev = 0;
    while (x != 0) { rev = rev * 10 + x % 10; x /= 10; }
    return rev < INT_MIN || rev > INT_MAX ? 0 : rev;
}
// @@ q e2
int readNumber(string s) {
    int i = 0, n = s.size(), sign = 1;
    while (i < n && s[i] == ' ') i++;
    if (i < n && (s[i] == '+' || s[i] == '-')) { sign = s[i] == '-' ? -1 : 1; i++; }
    long long num = 0;
    while (i < n && isdigit(s[i])) {
        num = num * 10 + (s[i++] - '0');
        if (num > INT_MAX + 1LL) break;
    }
    num *= sign;
    return max<long long>(INT_MIN, min<long long>(INT_MAX, num));
}
// @@ q e3
int dividePrize(int a, int b) {
    if (a == INT_MIN && b == -1) return INT_MAX;
    bool neg = (a < 0) != (b < 0);
    long long x = llabs((long long)a), y = llabs((long long)b), q = 0;
    while (x >= y) {
        int k = 0;
        while (x >= (y << (k + 1))) k++;
        x -= y << k;
        q += 1LL << k;
    }
    return neg ? -q : q;
}
// @@ q e4
int minReading(vector<int>& a) {
    int lo = 0, hi = a.size() - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] > a[hi]) lo = mid + 1;
        else if (a[mid] < a[hi]) hi = mid;
        else hi--;
    }
    return a[lo];
}
// @@ q e5
ListNode* addLists(ListNode* a, ListNode* b) {
    ListNode dummy(0);
    ListNode* tail = &dummy;
    int carry = 0;
    while (a || b || carry) {
        int s = carry + (a ? a->val : 0) + (b ? b->val : 0);
        carry = s / 10;
        tail = tail->next = new ListNode(s % 10);
        a = a ? a->next : nullptr;
        b = b ? b->next : nullptr;
    }
    return dummy.next;
}
// @@ q e6
string commonStart(vector<string>& words) {
    if (words.empty()) return "";
    string prefix = words[0];
    for (auto& w : words) while (w.compare(0, prefix.size(), prefix) != 0) prefix.pop_back();
    return prefix;
}
// @@ q e7
bool pal(const string& s, int l, int r) {
    while (l < r) if (s[l++] != s[r--]) return false;
    return true;
}
bool oneTypoPalindrome(string s) {
    for (int l = 0, r = s.size() - 1; l < r; l++, r--)
        if (s[l] != s[r]) return pal(s, l + 1, r) || pal(s, l, r - 1);
    return true;
}
// @@ q e8
const vector<string> ONES{"One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve",
                          "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
const vector<string> TENS{"Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
void small(int n, vector<string>& w) {
    if (n >= 100) { w.push_back(ONES[n / 100 - 1]); w.push_back("Hundred"); n %= 100; }
    if (n >= 20) { w.push_back(TENS[n / 10 - 2]); n %= 10; }
    if (n > 0) w.push_back(ONES[n - 1]);
}
string chequeWords(int num) {
    if (num == 0) return "Zero";
    vector<string> out;
    int values[] = {1'000'000'000, 1'000'000, 1000, 1};
    string names[] = {"Billion", "Million", "Thousand", ""};
    for (int i = 0; i < 4; i++)
        if (num >= values[i]) {
            small(num / values[i], out);
            if (!names[i].empty()) out.push_back(names[i]);
            num %= values[i];
        }
    string s;
    for (size_t i = 0; i < out.size(); i++) s += (i ? " " : "") + out[i];
    return s;
}
// @@ q e9
vector<int> nextPin(vector<int> a) {
    int i = a.size() - 2;
    while (i >= 0 && a[i] >= a[i + 1]) i--;
    if (i >= 0) {
        int j = a.size() - 1;
        while (a[j] <= a[i]) j--;
        swap(a[i], a[j]);
    }
    reverse(a.begin() + i + 1, a.end());
    return a;   // the library does all this: next_permutation(a.begin(), a.end())
}
// @@ q e10
int quickCalc(string s) {
    vector<int> st;
    int num = 0;
    char op = '+';
    for (int i = 0; i < (int)s.size(); i++) {
        char c = s[i];
        if (isdigit(c)) num = num * 10 + (c - '0');
        if ((!isdigit(c) && c != ' ') || i == (int)s.size() - 1) {
            if (op == '+') st.push_back(num);
            else if (op == '-') st.push_back(-num);
            else if (op == '*') st.back() *= num;
            else st.back() /= num;
            op = c;
            num = 0;
        }
    }
    return accumulate(st.begin(), st.end(), 0);
}
