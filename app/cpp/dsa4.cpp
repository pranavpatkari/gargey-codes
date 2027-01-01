// C++ for patterns 31–36 (dsa4.py).

// @@ syn bit 0
a ^ b, a & b, a | b
// @@ syn bit 1
(x >> k) & 1
// @@ syn bit 2
x & (x - 1)
// @@ syn bit 3
__builtin_popcount(x)   // or bitset<32>(x).count()
// @@ syn bit 4
1 << n
// @@ tpl bit
int single(vector<int>& nums) {
    int x = 0;
    for (int n : nums) x ^= n;   // pairs cancel
    return x;                    // the lonely one
}
// @@ q bit1
int lonelySock(vector<int>& nums) {
    int x = 0;
    for (int n : nums) x ^= n;
    return x;
}
// @@ q bit2
vector<int> litLeds(int n) {
    vector<int> ans(n + 1);
    for (int i = 1; i <= n; i++) ans[i] = ans[i >> 1] + (i & 1);
    return ans;
}
// @@ q bit3
bool validBlock(int n) {
    return n > 0 && (n & (n - 1)) == 0;
}
// @@ q bit4
int permDiff(int x, int y) {
    int d = x ^ y, count = 0;
    while (d != 0) { count += d & 1; d >>= 1; }
    return count;
}
// @@ q bit5
vector<vector<int>> addonCombos(vector<int>& nums) {
    int n = nums.size();
    vector<vector<int>> out;
    for (int mask = 0; mask < (1 << n); mask++) {
        vector<int> s;
        for (int i = 0; i < n; i++) if ((mask >> i) & 1) s.push_back(nums[i]);
        out.push_back(s);
    }
    return out;
}

// @@ syn math 0
gcd(a, b)   // C++17, from <numeric>
// @@ syn math 1
a / b, a % b   // both round toward zero for negatives
// @@ syn math 2
—
// @@ syn math 3
long long (64-bit); no built-in big integers
// @@ syn math 4
c - '0'
// @@ tpl math
int gcdOf(int a, int b) {
    while (b != 0) { int t = a % b; a = b; b = t; }   // Euclid
    return a;
}
int power(long long a, long long b, int m) {
    long long res = 1; a %= m;
    while (b > 0) {
        if (b & 1) res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return res;
}
// @@ q m1
int tileSize(int a, int b) {
    while (b != 0) { int t = a % b; a = b; b = t; }
    return a;
}
// @@ q m2
int primeLockers(int n) {
    if (n < 3) return 0;
    vector<bool> comp(n);
    int count = 0;
    for (int p = 2; p < n; p++) {
        if (comp[p]) continue;
        count++;
        for (long long m = (long long)p * p; m < n; m += p) comp[m] = true;
    }
    return count;
}
// @@ q m3
int viralGrowth(int a, int b) {
    const long long MOD = 1'000'000'007;
    long long res = 1, x = a % MOD;
    while (b > 0) {
        if (b & 1) res = res * x % MOD;
        x = x * x % MOD;
        b >>= 1;
    }
    return res;
}
// @@ q m4
bool fancyPlate(int x) {
    if (x < 0 || (x % 10 == 0 && x != 0)) return false;
    int rev = 0;
    while (x > rev) {
        rev = rev * 10 + x % 10;
        x /= 10;
    }
    return x == rev || x == rev / 10;
}
// @@ q m5
string addBalances(string a, string b) {
    int i = a.size() - 1, j = b.size() - 1, carry = 0;
    string out;
    while (i >= 0 || j >= 0 || carry > 0) {
        int total = carry;
        if (i >= 0) total += a[i--] - '0';
        if (j >= 0) total += b[j--] - '0';
        out += char('0' + total % 10);
        carry = total / 10;
    }
    reverse(out.begin(), out.end());
    return out;
}

// @@ syn mx 0
int R = m.size(), C = m[0].size();
// @@ syn mx 1
swap(m[a][b], m[b][a]);
// @@ syn mx 2
reverse(row.begin(), row.end());
// @@ syn mx 3
vector<int> col; for (auto& row : m) col.push_back(row[c]);
// @@ tpl mx
vector<int> spiral(vector<vector<int>>& m) {
    vector<int> out;
    int top = 0, bottom = m.size() - 1, left = 0, right = m[0].size() - 1;
    while (top <= bottom && left <= right) {
        for (int c = left; c <= right; c++) out.push_back(m[top][c]);
        top++;
        for (int r = top; r <= bottom; r++) out.push_back(m[r][right]);
        right--;
        if (top <= bottom) { for (int c = right; c >= left; c--) out.push_back(m[bottom][c]); bottom--; }
        if (left <= right) { for (int r = bottom; r >= top; r--) out.push_back(m[r][left]); left++; }
    }
    return out;
}
// @@ q mx1
vector<int> guardRound(vector<vector<int>>& m) {
    vector<int> out;
    int top = 0, bottom = m.size() - 1, left = 0, right = m[0].size() - 1;
    while (top <= bottom && left <= right) {
        for (int c = left; c <= right; c++) out.push_back(m[top][c]);
        top++;
        for (int r = top; r <= bottom; r++) out.push_back(m[r][right]);
        right--;
        if (top <= bottom) { for (int c = right; c >= left; c--) out.push_back(m[bottom][c]); bottom--; }
        if (left <= right) { for (int r = bottom; r >= top; r--) out.push_back(m[r][left]); left++; }
    }
    return out;
}
// @@ q mx2
vector<vector<int>> rotatePhoto(vector<vector<int>> m) {
    int n = m.size();
    for (int r = 0; r < n; r++)
        for (int c = r + 1; c < n; c++) swap(m[r][c], m[c][r]);
    for (auto& row : m) reverse(row.begin(), row.end());
    return m;
}
// @@ q mx3
vector<vector<int>> blankFaulty(vector<vector<int>> m) {
    int R = m.size(), C = m[0].size();
    vector<bool> rows(R), cols(C);
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++)
            if (m[r][c] == 0) { rows[r] = true; cols[c] = true; }
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++)
            if (rows[r] || cols[c]) m[r][c] = 0;
    return m;
}
// @@ q mx4
bool onBoard(vector<vector<int>>& m, int target) {
    int r = 0, c = m[0].size() - 1;
    while (r < (int)m.size() && c >= 0) {
        if (m[r][c] == target) return true;
        if (m[r][c] > target) c--;
        else r++;
    }
    return false;
}
// @@ q mx5
bool sudokuOk(vector<string>& board) {
    bool rows[9][10] = {}, cols[9][10] = {}, boxes[9][10] = {};
    for (int r = 0; r < 9; r++)
        for (int c = 0; c < 9; c++) {
            char ch = board[r][c];
            if (ch == '.') continue;
            int d = ch - '0', b = (r / 3) * 3 + c / 3;
            if (rows[r][d] || cols[c][d] || boxes[b][d]) return false;
            rows[r][d] = cols[c][d] = boxes[b][d] = true;
        }
    return true;
}

// @@ syn srt 0
sort(a.begin(), a.end(), [](auto& x, auto& y) { return x[1] < y[1]; });
// @@ syn srt 1
sort(a.begin(), a.end(), cmp);   // cmp(x, y) is true when x goes first
// @@ syn srt 2
vector<int> left(a.begin(), a.begin() + mid), right(a.begin() + mid, a.end());
// @@ syn srt 3
while (i < (int)a.size()) out.push_back(a[i++]);
// @@ tpl srt
vector<int> mergeSort(vector<int> a) {
    if (a.size() <= 1) return a;
    int mid = a.size() / 2;
    vector<int> left = mergeSort(vector<int>(a.begin(), a.begin() + mid));
    vector<int> right = mergeSort(vector<int>(a.begin() + mid, a.end()));
    vector<int> out;
    size_t i = 0, j = 0;
    while (i < left.size() && j < right.size())        // merge
        out.push_back(left[i] <= right[j] ? left[i++] : right[j++]);
    while (i < left.size()) out.push_back(left[i++]);
    while (j < right.size()) out.push_back(right[j++]);
    return out;
}
// @@ q srt1
vector<int> sortMarks(vector<int> a) {
    if (a.size() <= 1) return a;
    int mid = a.size() / 2;
    vector<int> left = sortMarks(vector<int>(a.begin(), a.begin() + mid));
    vector<int> right = sortMarks(vector<int>(a.begin() + mid, a.end()));
    vector<int> out;
    size_t i = 0, j = 0;
    while (i < left.size() && j < right.size()) out.push_back(left[i] <= right[j] ? left[i++] : right[j++]);
    while (i < left.size()) out.push_back(left[i++]);
    while (j < right.size()) out.push_back(right[j++]);
    return out;
}
// @@ q srt2
vector<int> mergeWaitlists(vector<int>& a, vector<int>& b) {
    vector<int> out;
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) out.push_back(a[i] <= b[j] ? a[i++] : b[j++]);
    while (i < a.size()) out.push_back(a[i++]);
    while (j < b.size()) out.push_back(b[j++]);
    return out;
}
// @@ q srt3
string biggestNumber(vector<int>& nums) {
    vector<string> s;
    for (int x : nums) s.push_back(to_string(x));
    sort(s.begin(), s.end(), [](const string& a, const string& b) { return a + b > b + a; });
    string out;
    for (auto& x : s) out += x;
    return out[0] == '0' ? "0" : out;
}
// @@ q srt4
vector<int> brandOrder(vector<int> arr1, vector<int>& arr2) {
    unordered_map<int, int> rank;
    for (int i = 0; i < (int)arr2.size(); i++) rank[arr2[i]] = i;
    int last = arr2.size();
    auto key = [&](int x) { return make_pair(rank.count(x) ? rank[x] : last, x); };
    sort(arr1.begin(), arr1.end(), [&](int x, int y) { return key(x) < key(y); });
    return arr1;
}
// @@ q srt5
long long count(vector<int>& a, int lo, int hi) {
    if (hi - lo <= 1) return 0;
    int mid = (lo + hi) / 2;
    long long inv = count(a, lo, mid) + count(a, mid, hi);
    vector<int> out;
    int i = lo, j = mid;
    while (i < mid && j < hi) {
        if (a[i] <= a[j]) out.push_back(a[i++]);
        else { out.push_back(a[j++]); inv += mid - i; }
    }
    while (i < mid) out.push_back(a[i++]);
    while (j < hi) out.push_back(a[j++]);
    copy(out.begin(), out.end(), a.begin() + lo);
    return inv;
}
long long unfairPairs(vector<int> a) {
    return count(a, 0, a.size());
}

// @@ syn sm 0
stringstream ss(s); string w; while (ss >> w) words.push_back(w);
// @@ syn sm 1
for (auto& w : words) out += (out.empty() ? "" : " ") + w;
// @@ syn sm 2
string out; out += x;   // strings grow in place
// @@ syn sm 3
s[i]
// @@ syn sm 4
reverse(words.begin(), words.end());
// @@ tpl sm
string compress(string s) {
    string out;
    for (int i = 0, n = s.size(); i < n;) {
        int j = i;
        while (j < n && s[j] == s[i]) j++;   // end of group
        out += s[i];
        if (j - i > 1) out += to_string(j - i);
        i = j;
    }
    return out;
}
// @@ q sm1
string fixHeadline(string s) {
    stringstream ss(s);
    vector<string> words;
    string w, out;
    while (ss >> w) words.push_back(w);
    reverse(words.begin(), words.end());
    for (auto& x : words) out += (out.empty() ? "" : " ") + x;
    return out;
}
// @@ q sm2
string compressLog(string s) {
    string out;
    for (int i = 0, n = s.size(); i < n;) {
        int j = i;
        while (j < n && s[j] == s[i]) j++;
        out += s[i];
        if (j - i > 1) out += to_string(j - i);
        i = j;
    }
    return out;
}
// @@ q sm3
bool sameLetters(string s, string t) {
    if (s.size() != t.size()) return false;
    int cnt[26] = {};
    for (int i = 0; i < (int)s.size(); i++) {
        cnt[s[i] - 'a']++;
        cnt[t[i] - 'a']--;
    }
    for (int c : cnt) if (c != 0) return false;
    return true;
}
// @@ q sm4
int romanValue(string s) {
    unordered_map<char, int> val{{'I', 1}, {'V', 5}, {'X', 10}, {'L', 50}, {'C', 100}, {'D', 500}, {'M', 1000}};
    int total = 0;
    for (int i = 0; i < (int)s.size(); i++) {
        int v = val[s[i]];
        if (i + 1 < (int)s.size() && v < val[s[i + 1]]) total -= v;
        else total += v;
    }
    return total;
}
// @@ q sm5
int findKeyword(string hay, string needle) {
    int m = needle.size();
    vector<int> lps(m);
    for (int i = 1, k = 0; i < m; i++) {
        while (k > 0 && needle[i] != needle[k]) k = lps[k - 1];
        if (needle[i] == needle[k]) k++;
        lps[i] = k;
    }
    for (int i = 0, j = 0; i < (int)hay.size(); i++) {
        while (j > 0 && hay[i] != needle[j]) j = lps[j - 1];
        if (hay[i] == needle[j]) j++;
        if (j == m) return i - m + 1;
    }
    return -1;
}

// @@ syn dsg 0
list<pair<int, int>> order; unordered_map<int, list<pair<int, int>>::iterator> where;
// @@ syn dsg 1
queue<int> q; q.push(x); q.front(); q.pop();
// @@ syn dsg 2
stack<int> st; st.push(x); st.top(); st.pop();
// @@ syn dsg 3
for (int i = 0; i < (int)ops.size(); i++)
// @@ tpl dsg
vector<int> lru(int capacity, vector<string>& ops, vector<vector<int>>& args) {
    list<pair<int, int>> order;                                 // most recent at the front
    unordered_map<int, list<pair<int, int>>::iterator> where;   // key -> its place in the list
    vector<int> out;
    for (int i = 0; i < (int)ops.size(); i++) {
        int key = args[i][0];
        auto it = where.find(key);
        if (ops[i] == "get") {
            if (it == where.end()) { out.push_back(-1); continue; }
            order.splice(order.begin(), order, it->second);     // move to the front
            out.push_back(it->second->second);
        } else {
            if (it != where.end()) order.erase(it->second);
            order.push_front({key, args[i][1]});
            where[key] = order.begin();
            if ((int)order.size() > capacity) { where.erase(order.back().first); order.pop_back(); }
        }
    }
    return out;
}
// @@ q dsg1
vector<int> minStack(vector<string>& ops, vector<int>& vals) {
    stack<pair<int, int>> st;   // (value, minimum so far)
    vector<int> out;
    for (int i = 0; i < (int)ops.size(); i++) {
        if (ops[i] == "push") st.push({vals[i], st.empty() ? vals[i] : min(vals[i], st.top().second)});
        else if (ops[i] == "pop") st.pop();
        else if (ops[i] == "top") out.push_back(st.top().first);
        else out.push_back(st.top().second);
    }
    return out;
}
// @@ q dsg2
vector<int> twoStackQueue(vector<string>& ops, vector<int>& vals) {
    stack<int> in, out;
    vector<int> res;
    for (int i = 0; i < (int)ops.size(); i++) {
        if (ops[i] == "push") { in.push(vals[i]); continue; }
        if (out.empty()) while (!in.empty()) { out.push(in.top()); in.pop(); }
        res.push_back(out.top());
        if (ops[i] == "pop") out.pop();
    }
    return res;
}
// @@ q dsg3
vector<int> imageCache(int capacity, vector<string>& ops, vector<vector<int>>& args) {
    list<pair<int, int>> order;
    unordered_map<int, list<pair<int, int>>::iterator> where;
    vector<int> out;
    for (int i = 0; i < (int)ops.size(); i++) {
        int key = args[i][0];
        auto it = where.find(key);
        if (ops[i] == "get") {
            if (it == where.end()) { out.push_back(-1); continue; }
            order.splice(order.begin(), order, it->second);
            out.push_back(it->second->second);
        } else {
            if (it != where.end()) order.erase(it->second);
            order.push_front({key, args[i][1]});
            where[key] = order.begin();
            if ((int)order.size() > capacity) { where.erase(order.back().first); order.pop_back(); }
        }
    }
    return out;
}
// @@ q dsg4
vector<int> recentRequests(vector<int>& pings) {
    queue<int> q;
    vector<int> out;
    for (int t : pings) {
        q.push(t);
        while (q.front() < t - 3000) q.pop();
        out.push_back(q.size());
    }
    return out;
}
// @@ q dsg5
vector<string> browser(string home, vector<string>& ops, vector<string>& args) {
    vector<string> pages{home}, out;
    int cur = 0;
    for (int i = 0; i < (int)ops.size(); i++) {
        if (ops[i] == "visit") {
            pages.resize(cur + 1);
            pages.push_back(args[i]);
            cur++;
        } else if (ops[i] == "back") {
            cur = max(0, cur - stoi(args[i]));
            out.push_back(pages[cur]);
        } else {
            cur = min((int)pages.size() - 1, cur + stoi(args[i]));
            out.push_back(pages[cur]);
        }
    }
    return out;
}
