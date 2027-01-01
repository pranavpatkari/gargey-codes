// C++ for patterns 1–10 (dsa1.py). Sections are read by cpp_kit.py.

// @@ syn hash 0
unordered_map<int, int> m;  unordered_set<int> s;
// @@ syn hash 1
if (m.count(x))
// @@ syn hash 2
m[x]++;   // a missing key starts at 0
// @@ syn hash 3
for (int x : arr) cnt[x]++;
// @@ syn hash 4
for (auto& [k, v] : m) { ... }
// @@ tpl hash
vector<int> solve(vector<int>& items) {
    unordered_map<int, int> seen;              // item -> index
    for (int i = 0; i < (int)items.size(); i++) {
        if (seen.count(items[i]))              // 1. ask first
            return {seen[items[i]], i};
        seen[items[i]] = i;                    // 2. then remember
    }
    return {};
}
// @@ q h1
int firstRepeat(vector<int>& rolls) {
    unordered_set<int> seen;
    for (int x : rolls) {
        if (!seen.insert(x).second) return x;   // insert fails if already there
    }
    return -1;
}
// @@ q h2
vector<int> voucherPair(vector<int>& amounts, int v) {
    unordered_map<int, int> where;
    for (int i = 0; i < (int)amounts.size(); i++) {
        auto it = where.find(v - amounts[i]);
        if (it != where.end()) return {it->second, i};
        where[amounts[i]] = i;
    }
    return {};
}
// @@ q h3
vector<vector<string>> groupAnagrams(vector<string>& words) {
    unordered_map<string, vector<string>> groups;
    for (const string& w : words) {
        string key = w;
        sort(key.begin(), key.end());
        groups[key].push_back(w);
    }
    vector<vector<string>> out;
    for (auto& [key, g] : groups) out.push_back(g);
    return out;
}
// @@ q h4
int longestBlock(vector<int>& seats) {
    unordered_set<int> s(seats.begin(), seats.end());
    int best = 0;
    for (int x : s) {
        if (!s.count(x - 1)) {
            int y = x;
            while (s.count(y + 1)) y++;
            best = max(best, y - x + 1);
        }
    }
    return best;
}

// @@ syn tp 0
int l = 0, r = a.size() - 1;
// @@ syn tp 1
while (l < r) {
// @@ syn tp 2
sort(a.begin(), a.end());
// @@ syn tp 3
isalnum(c)
// @@ syn tp 4
tolower(c)
// @@ tpl tp
vector<int> solve(vector<int>& a, int target) {
    int l = 0, r = a.size() - 1;
    while (l < r) {
        int s = a[l] + a[r];
        if (s == target) return {l, r};
        if (s < target) l++;   // need bigger
        else r--;              // need smaller
    }
    return {};
}
// @@ q tp1
bool isLucky(string code) {
    int l = 0, r = code.size() - 1;
    while (l < r) {
        char a = code[l], b = code[r];
        if (!isalnum(a)) l++;
        else if (!isalnum(b)) r--;
        else if (tolower(a) != tolower(b)) return false;
        else { l++; r--; }
    }
    return true;
}
// @@ q tp2
vector<int> giftPair(vector<int>& prices, int card) {
    int l = 0, r = prices.size() - 1;
    while (l < r) {
        int s = prices[l] + prices[r];
        if (s == card) return {l, r};
        if (s < card) l++;
        else r--;
    }
    return {};
}
// @@ q tp3
int biggestBanner(vector<int>& heights) {
    int l = 0, r = heights.size() - 1, best = 0;
    while (l < r) {
        best = max(best, (r - l) * min(heights[l], heights[r]));
        if (heights[l] < heights[r]) l++;
        else r--;
    }
    return best;
}
// @@ q tp4
vector<vector<int>> zeroTriplets(vector<int> a) {
    sort(a.begin(), a.end());
    vector<vector<int>> out;
    for (int i = 0; i + 2 < (int)a.size(); i++) {
        if (i > 0 && a[i] == a[i - 1]) continue;
        int l = i + 1, r = a.size() - 1;
        while (l < r) {
            int s = a[i] + a[l] + a[r];
            if (s < 0) l++;
            else if (s > 0) r--;
            else {
                out.push_back({a[i], a[l], a[r]});
                l++; r--;
                while (l < r && a[l] == a[l - 1]) l++;
            }
        }
    }
    return out;
}

// @@ syn rw 0
swap(a[i], a[j]);
// @@ syn rw 1
a.resize(k);   // keep the first k
// @@ syn rw 2
vector<int> b = a;   // vectors copy on assignment
// @@ syn rw 3
for (int i = 0; i < (int)a.size(); i++)
// @@ tpl rw
vector<int> solve(vector<int> a) {
    int w = 0;                          // next free slot
    for (int r = 0; r < (int)a.size(); r++) {
        if (keep(a[r])) a[w++] = a[r];
    }
    a.resize(w);
    return a;
}
// @@ q rw1
vector<int> cleanLog(vector<int> a) {
    int w = 0;
    for (int r = 0; r < (int)a.size(); r++) {
        if (w == 0 || a[r] != a[w - 1]) a[w++] = a[r];
    }
    a.resize(w);
    return a;
}
// @@ q rw2
vector<int> sinkZeros(vector<int> a) {
    int w = 0;
    for (int x : a) if (x != 0) a[w++] = x;
    while (w < (int)a.size()) a[w++] = 0;
    return a;
}
// @@ q rw3
vector<int> dropBanned(vector<int> a, int banned) {
    int w = 0;
    for (int x : a) if (x != banned) a[w++] = x;
    a.resize(w);
    return a;
}
// @@ q rw4
vector<int> sortSignals(vector<int> a) {
    int low = 0, mid = 0, high = a.size() - 1;
    while (mid <= high) {
        if (a[mid] == 0) swap(a[low++], a[mid++]);
        else if (a[mid] == 1) mid++;
        else swap(a[high--], a[mid]);
    }
    return a;
}

// @@ syn fw 0
int win = 0; for (int i = 0; i < k; i++) win += a[i];
// @@ syn fw 1
win += a[i] - a[i - k];
// @@ syn fw 2
c - 'a'
// @@ syn fw 3
vector<int> cnt(26);   // or: int cnt[26] = {};
// @@ syn fw 4
cnt1 == cnt2   // vectors compare element by element
// @@ tpl fw
int solve(vector<int>& a, int k) {
    int win = 0;
    for (int i = 0; i < k; i++) win += a[i];   // first window
    int best = win;
    for (int i = k; i < (int)a.size(); i++) {
        win += a[i] - a[i - k];                 // add new, drop old
        best = max(best, win);
    }
    return best;
}
// @@ q fw1
int bestStreak(vector<int>& sales, int k) {
    int win = 0;
    for (int i = 0; i < k; i++) win += sales[i];
    int best = win;
    for (int i = k; i < (int)sales.size(); i++) {
        win += sales[i] - sales[i - k];
        best = max(best, win);
    }
    return best;
}
// @@ q fw2
int busyWindows(vector<int>& load, int k, int t) {
    int need = t * k, win = 0;
    for (int i = 0; i < k; i++) win += load[i];
    int count = win >= need ? 1 : 0;
    for (int i = k; i < (int)load.size(); i++) {
        win += load[i] - load[i - k];
        if (win >= need) count++;
    }
    return count;
}
// @@ q fw3
vector<int> couponSpots(string s, string p) {
    int m = p.size();
    vector<int> need(26), win(26), out;
    for (char c : p) need[c - 'a']++;
    for (int i = 0; i < (int)s.size(); i++) {
        win[s[i] - 'a']++;
        if (i >= m) win[s[i - m] - 'a']--;
        if (i >= m - 1 && win == need) out.push_back(i - m + 1);
    }
    return out;
}
// @@ q fw4
int mostVowels(string s, int k) {
    auto vowel = [](char c) { return string("aeiou").find(c) != string::npos; };
    int cnt = 0, best = 0;
    for (int i = 0; i < (int)s.size(); i++) {
        if (vowel(s[i])) cnt++;
        if (i >= k && vowel(s[i - k])) cnt--;
        best = max(best, cnt);
    }
    return best;
}

// @@ syn vw 0
unordered_map<char, int> last;  last[c] = i;
// @@ syn vw 1
if (--m[x] == 0) m.erase(x);
// @@ syn vw 2
m.size()
// @@ syn vw 3
int best = INT_MAX;
// @@ tpl vw
int solve(vector<int>& a) {
    unordered_map<int, int> state;
    int left = 0, best = 0;
    for (int right = 0; right < (int)a.size(); right++) {
        state[a[right]]++;                                  // expand
        while (!valid(state)) {                             // shrink
            if (--state[a[left]] == 0) state.erase(a[left]);
            left++;
        }
        best = max(best, right - left + 1);                 // record
    }
    return best;
}
// @@ q vw1
int longestPlaylist(string s) {
    unordered_map<char, int> last;
    int left = 0, best = 0;
    for (int i = 0; i < (int)s.size(); i++) {
        char c = s[i];
        if (last.count(c) && last[c] >= left) left = last[c] + 1;
        last[c] = i;
        best = max(best, i - left + 1);
    }
    return best;
}
// @@ q vw2
int shortestBurst(int goal, vector<int>& a) {
    int left = 0, s = 0, best = INT_MAX;
    for (int right = 0; right < (int)a.size(); right++) {
        s += a[right];
        while (s >= goal) {
            best = min(best, right - left + 1);
            s -= a[left++];
        }
    }
    return best == INT_MAX ? 0 : best;
}
// @@ q vw3
int twoBaskets(vector<int>& trees) {
    unordered_map<int, int> cnt;
    int left = 0, best = 0;
    for (int right = 0; right < (int)trees.size(); right++) {
        cnt[trees[right]]++;
        while (cnt.size() > 2) {
            int t = trees[left++];
            if (--cnt[t] == 0) cnt.erase(t);
        }
        best = max(best, right - left + 1);
    }
    return best;
}
// @@ q vw4
int longestRepaint(string s, int k) {
    int cnt[26] = {};
    int left = 0, maxf = 0, best = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        maxf = max(maxf, ++cnt[s[right] - 'A']);
        if (right - left + 1 - maxf > k) cnt[s[left++] - 'A']--;
        best = max(best, right - left + 1);
    }
    return best;
}

// @@ syn ps 0
vector<int> pre(n + 1); for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + a[i];
// @@ syn ps 1
vector<int> pre(n + 1); partial_sum(a.begin(), a.end(), pre.begin() + 1);
// @@ syn ps 2
pre[r + 1] - pre[l]
// @@ syn ps 3
unordered_map<int, int> seen{{0, 1}};  seen.count(s - k) ? seen[s - k] : 0
// @@ tpl ps
vector<int> build(vector<int>& a) {
    vector<int> pre(a.size() + 1);
    for (int i = 0; i < (int)a.size(); i++) pre[i + 1] = pre[i] + a[i];
    return pre;
}
int rangeSum(vector<int>& pre, int l, int r) {   // inclusive
    return pre[r + 1] - pre[l];
}
// @@ q ps1
vector<int> rangeSpends(vector<int>& spend, vector<vector<int>>& queries) {
    vector<int> pre(spend.size() + 1);
    for (int i = 0; i < (int)spend.size(); i++) pre[i + 1] = pre[i] + spend[i];
    vector<int> out;
    for (auto& q : queries) out.push_back(pre[q[1] + 1] - pre[q[0]]);
    return out;
}
// @@ q ps2
int exactStretches(vector<int>& a, int k) {
    unordered_map<int, int> seen{{0, 1}};
    int s = 0, count = 0;
    for (int x : a) {
        s += x;
        auto it = seen.find(s - k);
        if (it != seen.end()) count += it->second;
        seen[s]++;
    }
    return count;
}
// @@ q ps3
int balanceDay(vector<int>& a) {
    int total = accumulate(a.begin(), a.end(), 0), left = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        if (left == total - left - a[i]) return i;
        left += a[i];
    }
    return -1;
}
// @@ q ps4
vector<int> othersOutput(vector<int>& a) {
    int n = a.size();
    vector<int> out(n);
    int left = 1;
    for (int i = 0; i < n; i++) { out[i] = left; left *= a[i]; }
    int right = 1;
    for (int i = n - 1; i >= 0; i--) { out[i] *= right; right *= a[i]; }
    return out;
}

// @@ syn bs 0
int mid = lo + (hi - lo) / 2;
// @@ syn bs 1
lower_bound(a.begin(), a.end(), x) - a.begin()
// @@ syn bs 2
upper_bound(a.begin(), a.end(), x) - a.begin()
// @@ syn bs 3
7 / 2 == 3   // ints divide down (toward zero)
// @@ tpl bs
int search(vector<int>& a, int target) {
    int lo = 0, hi = a.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) lo = mid + 1;   // go right
        else hi = mid - 1;                   // go left
    }
    return -1;                               // lo = insert position
}
// @@ q bs1
int findRoll(vector<int>& rolls, int target) {
    int lo = 0, hi = rolls.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (rolls[mid] == target) return mid;
        if (rolls[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}
// @@ q bs2
int insertAt(vector<int>& prices, int target) {
    int lo = 0, hi = prices.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (prices[mid] == target) return mid;
        if (prices[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return lo;
}
// @@ q bs3
int edge(vector<int>& a, int t, bool first) {
    int lo = 0, hi = a.size() - 1, found = -1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] == t) { found = mid; if (first) hi = mid - 1; else lo = mid + 1; }
        else if (a[mid] < t) lo = mid + 1;
        else hi = mid - 1;
    }
    return found;
}
vector<int> bookingRange(vector<int>& a, int t) {
    return {edge(a, t, true), edge(a, t, false)};
}
// @@ q bs4
int searchRotated(vector<int>& a, int t) {
    int lo = 0, hi = a.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] == t) return mid;
        if (a[lo] <= a[mid]) {
            if (a[lo] <= t && t < a[mid]) hi = mid - 1; else lo = mid + 1;
        } else {
            if (a[mid] < t && t <= a[hi]) lo = mid + 1; else hi = mid - 1;
        }
    }
    return -1;
}

// @@ syn bsa 0
(a + b - 1) / b
// @@ syn bsa 1
*max_element(a.begin(), a.end())
// @@ syn bsa 2
accumulate(a.begin(), a.end(), 0LL)
// @@ syn bsa 3
while (lo < hi) { … }
// @@ tpl bsa
int smallestThatWorks(int lo, int hi) {
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (feasible(mid)) hi = mid;   // works; try smaller
        else lo = mid + 1;             // too small
    }
    return lo;
}
// @@ q bsa1
int tileSide(int x) {
    long long lo = 0, hi = x, ans = 0;
    while (lo <= hi) {
        long long mid = (lo + hi) / 2;
        if (mid * mid <= x) { ans = mid; lo = mid + 1; }
        else hi = mid - 1;
    }
    return ans;
}
// @@ q bsa2
int bananaSpeed(vector<int>& piles, int h) {
    int lo = 1, hi = *max_element(piles.begin(), piles.end());
    while (lo < hi) {
        int k = lo + (hi - lo) / 2;
        long long hours = 0;
        for (int p : piles) hours += (p + k - 1) / k;
        if (hours <= h) hi = k;
        else lo = k + 1;
    }
    return lo;
}
// @@ q bsa3
int truckCapacity(vector<int>& weights, int d) {
    int lo = *max_element(weights.begin(), weights.end());
    int hi = accumulate(weights.begin(), weights.end(), 0);
    while (lo < hi) {
        int cap = lo + (hi - lo) / 2, days = 1, load = 0;
        for (int w : weights) {
            if (load + w > cap) { days++; load = 0; }
            load += w;
        }
        if (days <= d) hi = cap;
        else lo = cap + 1;
    }
    return lo;
}
// @@ q bsa4
int minBusiest(vector<int>& pages, int k) {
    int lo = *max_element(pages.begin(), pages.end());
    int hi = accumulate(pages.begin(), pages.end(), 0);
    while (lo < hi) {
        int limit = lo + (hi - lo) / 2, writers = 1, cur = 0;
        for (int p : pages) {
            if (cur + p > limit) { writers++; cur = 0; }
            cur += p;
        }
        if (writers <= k) hi = limit;
        else lo = limit + 1;
    }
    return lo;
}

// @@ syn mi 0
sort(iv.begin(), iv.end());   // vectors sort by first value, then second
// @@ syn mi 1
out.back()
// @@ syn mi 2
vector<vector<int>> out;   // already the answer type
// @@ syn mi 3
int s = iv[i][0], e = iv[i][1];
// @@ tpl mi
vector<vector<int>> merge(vector<vector<int>> iv) {
    sort(iv.begin(), iv.end());
    vector<vector<int>> out;
    for (auto& cur : iv) {
        if (!out.empty() && cur[0] <= out.back()[1])
            out.back()[1] = max(out.back()[1], cur[1]);
        else out.push_back(cur);
    }
    return out;
}
// @@ q mi1
vector<vector<int>> busyBlocks(vector<vector<int>> iv) {
    sort(iv.begin(), iv.end());
    vector<vector<int>> out;
    for (auto& c : iv) {
        if (!out.empty() && c[0] <= out.back()[1])
            out.back()[1] = max(out.back()[1], c[1]);
        else out.push_back(c);
    }
    return out;
}
// @@ q mi2
vector<vector<int>> addBooking(vector<vector<int>>& iv, vector<int>& nw) {
    vector<vector<int>> out;
    int i = 0, n = iv.size(), s = nw[0], e = nw[1];
    while (i < n && iv[i][1] < s) out.push_back(iv[i++]);
    while (i < n && iv[i][0] <= e) {
        s = min(s, iv[i][0]);
        e = max(e, iv[i][1]);
        i++;
    }
    out.push_back({s, e});
    while (i < n) out.push_back(iv[i++]);
    return out;
}
// @@ q mi3
bool canAttend(vector<vector<int>> iv) {
    sort(iv.begin(), iv.end());
    for (int i = 1; i < (int)iv.size(); i++) if (iv[i][0] < iv[i - 1][1]) return false;
    return true;
}
// @@ q mi4
int roomsNeeded(vector<vector<int>>& iv) {
    vector<int> st, en;
    for (auto& x : iv) { st.push_back(x[0]); en.push_back(x[1]); }
    sort(st.begin(), st.end());
    sort(en.begin(), en.end());
    int rooms = 0, j = 0;
    for (int s : st) {
        if (s >= en[j]) j++;
        else rooms++;
    }
    return rooms;
}

// @@ syn cy 0
swap(a[i], a[j]);
// @@ syn cy 1
x ^ y
// @@ syn cy 2
n * (n + 1) / 2
// @@ syn cy 3
vector<int> out;
// @@ tpl cy
vector<int> cyclicSort(vector<int> a) {   // values 1..n
    int i = 0, n = a.size();
    while (i < n) {
        int home = a[i] - 1;
        if (home >= 0 && home < n && a[home] != a[i]) swap(a[i], a[home]);
        else i++;
    }
    return a;
}
// @@ q cy1
int missingTicket(vector<int>& a) {
    int n = a.size(), x = n;
    for (int i = 0; i < n; i++) x ^= i ^ a[i];   // XOR never overflows
    return x;
}
// @@ q cy2
vector<int> absentRolls(vector<int> a) {
    int i = 0, n = a.size();
    while (i < n) {
        int home = a[i] - 1;
        if (a[home] != a[i]) swap(a[i], a[home]);
        else i++;
    }
    vector<int> out;
    for (int j = 0; j < n; j++) if (a[j] != j + 1) out.push_back(j + 1);
    return out;
}
// @@ q cy3
int duplicateToken(vector<int> a) {
    int i = 0, n = a.size();
    while (i < n) {
        int home = a[i] - 1;
        if (home != i) {
            if (a[home] == a[i]) return a[i];
            swap(a[i], a[home]);
        } else i++;
    }
    return -1;
}
// @@ q cy4
int firstFree(vector<int> a) {
    int n = a.size(), i = 0;
    while (i < n) {
        int home = a[i] - 1;
        if (home >= 0 && home < n && a[home] != a[i]) swap(a[i], a[home]);
        else i++;
    }
    for (int j = 0; j < n; j++) if (a[j] != j + 1) return j + 1;
    return n + 1;
}
