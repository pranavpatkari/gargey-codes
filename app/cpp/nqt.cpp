// C++ for the TCS NQT chapter (dsa_nqt.py).

// @@ syn nqt 0
int n; cin >> n;
// @@ syn nqt 1
for (int i = 0; i < n; i++) cin >> a[i];
// @@ syn nqt 2
string s; getline(cin, s);
// @@ syn nqt 3
ios::sync_with_stdio(false); cin.tie(nullptr);
// @@ syn nqt 4
scanf("%d", &n);  /  cin >> n;
// @@ tpl nqt
#include <bits/stdc++.h>
using namespace std;

int solve(vector<int>& a) {
    int s = 0;                       // your logic here
    for (int x : a) s += x;
    return s;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    cout << solve(a) << "\n";
    return 0;
}
// @@ q n1
int luckyDigit(int n) {
    while (n >= 10) {
        int s = 0;
        for (int x = n; x > 0; x /= 10) s += x % 10;
        n = s;
    }
    return n;
}
// @@ q n2
int runnerUp(vector<int>& a) {
    long long first = LLONG_MIN, second = LLONG_MIN;   // LLONG_MIN = "not found yet"
    for (int x : a) {
        if (x > first) { second = first; first = x; }
        else if (x != first && x > second) second = x;
    }
    return second == LLONG_MIN ? -1 : second;
}
// @@ q n3
vector<int> rotateBoard(vector<int>& a, int k) {
    int n = a.size();
    k %= n;
    vector<int> out(n);
    for (int i = 0; i < n; i++) out[(i + k) % n] = a[i];
    return out;
}
// @@ q n4
bool armstrongCode(int n) {
    int k = to_string(n).size(), t = 0;
    for (int x = n; x > 0; x /= 10) {
        int p = 1;
        for (int i = 0; i < k; i++) p *= x % 10;   // integer power: pow() works in doubles
        t += p;
    }
    return t == n;
}
// @@ q n5
vector<int> marketLeaders(vector<int>& a) {
    vector<int> out;
    long long best = LLONG_MIN;
    for (int i = a.size() - 1; i >= 0; i--) if (a[i] > best) { out.push_back(a[i]); best = a[i]; }
    reverse(out.begin(), out.end());
    return out;
}
// @@ q n6
string cleanUsername(string s) {
    bool seen[256] = {};
    string out;
    for (unsigned char c : s) if (!seen[c]) { seen[c] = true; out += c; }
    return out;
}
// @@ q n7
vector<vector<int>> attendanceReport(vector<int>& ids) {
    map<int, int> cnt;   // map keeps keys sorted
    for (int x : ids) cnt[x]++;
    vector<vector<int>> out;
    for (auto& [id, c] : cnt) out.push_back({id, c});
    return out;
}
// @@ q n8
string toBinary(int n) {
    if (n == 0) return "0";
    string bits;
    while (n > 0) { bits += char('0' + n % 2); n /= 2; }
    reverse(bits.begin(), bits.end());
    return bits;
}
// @@ q n9
vector<int> luckySeats(int a, int b) {
    vector<bool> comp(b + 1);
    vector<int> out;
    for (int p = 2; p <= b; p++) {
        if (comp[p]) continue;
        if (p >= a) out.push_back(p);
        for (long long m = (long long)p * p; m <= b; m += p) comp[m] = true;
    }
    return out;
}
// @@ q n10
int flipPanel(int n) {
    if (n == 0) return 1;
    int bits = 32 - __builtin_clz(n);   // length of n in binary
    int mask = (int)((1LL << bits) - 1);
    return n ^ mask;
}
// @@ q n11
string jumbleWords(string s) {
    string out, w;
    stringstream ss(s);
    bool first = true;
    while (getline(ss, w, ' ')) {
        reverse(w.begin(), w.end());
        out += (first ? "" : " ") + w;
        first = false;
    }
    return out;
}
// @@ q n12
string secretNote(string s, int k) {
    string out;
    for (char c : s) {
        if (isupper(c)) out += char((c - 'A' + k) % 26 + 'A');
        else if (islower(c)) out += char((c - 'a' + k) % 26 + 'a');
        else out += c;
    }
    return out;
}
// @@ q n13
int targetPairs(vector<int>& a, int t) {
    unordered_map<int, int> seen;
    int count = 0;
    for (int x : a) {
        auto it = seen.find(t - x);
        if (it != seen.end()) count += it->second;
        seen[x]++;
    }
    return count;
}
// @@ q n14
int atmNotes(int amount) {
    int count = 0;
    for (int note : {2000, 500, 200, 100, 50, 20, 10, 5, 2, 1}) {
        count += amount / note;
        amount %= note;
    }
    return count;
}
// @@ q n15
vector<int> factoryCount(int v, int w) {
    if (w % 2 != 0 || w < 2 * v || w > 4 * v) return {-1};
    int f = (w - 2 * v) / 2;
    return {v - f, f};
}
// @@ q n16
long long base17(string s) {
    long long v = 0;
    for (char c : s) {
        c = toupper(c);
        v = v * 17 + (isdigit(c) ? c - '0' : c - 'A' + 10);
    }
    return v;
}
// @@ q n17
int oddlyEven(string s) {
    int odd = 0, even = 0;
    for (int i = 0; i < (int)s.size(); i++) {
        if (i % 2 == 0) odd += s[i] - '0';
        else even += s[i] - '0';
    }
    return abs(odd - even);
}
// @@ q n18
int uniqueRooms(int n1, int n2) {
    int c = 0;
    for (int x = n1; x <= n2; x++) {
        bool seen[10] = {}, ok = true;
        for (int y = x; y > 0; y /= 10) { if (seen[y % 10]) { ok = false; break; } seen[y % 10] = true; }
        if (ok) c++;
    }
    return c;
}
// @@ q n19
bool palindromeTicket(int n) {
    long long orig = n, rev = 0;
    while (n > 0) { rev = rev * 10 + n % 10; n /= 10; }
    return rev == orig;
}
// @@ q n20
vector<int> sloganLetters(string s) {
    int v = 0, c = 0;
    for (char ch : s) {
        ch = tolower(ch);
        if (ch >= 'a' && ch <= 'z') { if (string("aeiou").find(ch) != string::npos) v++; else c++; }
    }
    return {v, c};
}
// @@ q n21
int twoTrack(int n) {
    if (n % 2 == 1) {
        int k = (n + 1) / 2, a = 1, b = 1;
        for (int i = 1; i < k; i++) { int t = a + b; a = b; b = t; }
        return a;
    }
    int k = n / 2, count = 0, x = 1;
    while (count < k) {
        x++;
        bool prime = true;
        for (int d = 2; d * d <= x; d++) if (x % d == 0) { prime = false; break; }
        if (prime) count++;
    }
    return x;
}
// @@ q n22
vector<int> zerosToBack(vector<int>& a) {
    vector<int> b(a.size());   // starts as all zeros
    int w = 0;
    for (int x : a) if (x != 0) b[w++] = x;
    return b;
}
// @@ q n23
int missingRoll(vector<int>& a) {
    long long n = a.size() + 1, s = 0;
    for (int x : a) s += x;
    return n * (n + 1) / 2 - s;
}
// @@ q n24
int bestStreak(vector<int>& a) {
    int cur = a[0], best = a[0];
    for (int i = 1; i < (int)a.size(); i++) { cur = max(a[i], cur + a[i]); best = max(best, cur); }
    return best;
}
// @@ q n25
string candyJar(int n, int k) {
    if (k < 1 || k > 5 || k > n) return "INVALID INPUT";
    return to_string(n - k);
}
// @@ q n26
int largestTile(vector<int>& a) {
    int g = a[0];
    for (int i = 1; i < (int)a.size(); i++) {
        int x = g, y = a[i];
        while (y != 0) { int t = x % y; x = y; y = t; }
        g = x;
    }
    return g;   // or: g = gcd(g, a[i]) from <numeric>
}
// @@ q n27
string normal(const string& s) {
    string t;
    for (char c : s) if (c != ' ') t += tolower(c);
    sort(t.begin(), t.end());
    return t;
}
bool anagramPass(string a, string b) {
    return normal(a) == normal(b);
}
// @@ q n28
string compressLog(string s) {
    string out;
    for (int i = 0, n = s.size(); i < n;) {
        int j = i;
        while (j < n && s[j] == s[i]) j++;
        out += s[i] + to_string(j - i);
        i = j;
    }
    return out;
}
