// C++ for patterns 11–20 (dsa2.py).

// @@ syn fs 0
struct ListNode { int val; ListNode* next; };
// @@ syn fs 1
node = node->next;
// @@ syn fs 2
while (fast && fast->next)
// @@ syn fs 3
slow == fast   // same address = same node
// @@ syn fs 4
ListNode dummy(0, head);   // &dummy is the node before head
// @@ tpl fs
bool hasCycle(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;          // 1 step
        fast = fast->next->next;    // 2 steps
        if (slow == fast) return true;
    }
    return false;                   // slow is at the middle here
}
// @@ q fs1
ListNode* middleStop(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow;
}
// @@ q fs2
int nxt(int x) {
    int s = 0;
    for (; x > 0; x /= 10) s += (x % 10) * (x % 10);
    return s;
}
bool isLuckyNumber(int n) {
    int slow = n, fast = nxt(n);
    while (fast != 1 && slow != fast) {
        slow = nxt(slow);
        fast = nxt(nxt(fast));
    }
    return fast == 1;
}
// @@ q fs3
bool isPalindromeList(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) { slow = slow->next; fast = fast->next->next; }
    ListNode* prev = nullptr;
    while (slow) { ListNode* nx = slow->next; slow->next = prev; prev = slow; slow = nx; }
    for (ListNode *a = head, *b = prev; b; a = a->next, b = b->next) if (a->val != b->val) return false;
    return true;
}
// @@ q fs4
ListNode* cancelKthLast(ListNode* head, int k) {
    ListNode dummy(0, head);
    ListNode *fast = &dummy, *slow = &dummy;
    for (int i = 0; i <= k; i++) fast = fast->next;
    while (fast) { fast = fast->next; slow = slow->next; }
    slow->next = slow->next->next;
    return dummy.next;
}

// @@ syn rv 0
ListNode* nxt = cur->next; cur->next = prev; prev = cur; cur = nxt;
// @@ syn rv 1
—
// @@ syn rv 2
for (int i = 0; i < k; i++) node = node->next;
// @@ syn rv 3
ListNode dummy(0, head);
// @@ tpl rv
ListNode* reverse(ListNode* head) {
    ListNode *prev = nullptr, *cur = head;
    while (cur) {
        ListNode* nxt = cur->next;   // save the way forward
        cur->next = prev;            // flip the link
        prev = cur;
        cur = nxt;
    }
    return prev;                     // new head
}
// @@ q rv1
ListNode* turnTrain(ListNode* head) {
    ListNode *prev = nullptr, *cur = head;
    while (cur) {
        ListNode* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
    }
    return prev;
}
// @@ q rv2
ListNode* flipSection(ListNode* head, int left, int right) {
    ListNode dummy(0, head);
    ListNode* before = &dummy;
    for (int i = 1; i < left; i++) before = before->next;
    ListNode *tail = before->next, *cur = tail, *prev = nullptr;
    for (int i = 0; i <= right - left; i++) {
        ListNode* nxt = cur->next; cur->next = prev; prev = cur; cur = nxt;
    }
    before->next = prev;
    tail->next = cur;
    return dummy.next;
}
// @@ q rv3
ListNode* panelOrder(ListNode* head) {
    if (!head) return head;
    ListNode *slow = head, *fast = head;
    while (fast->next && fast->next->next) { slow = slow->next; fast = fast->next->next; }
    ListNode *prev = nullptr, *cur = slow->next;
    slow->next = nullptr;
    while (cur) { ListNode* nx = cur->next; cur->next = prev; prev = cur; cur = nx; }
    ListNode *a = head, *b = prev;
    while (b) {
        ListNode *an = a->next, *bn = b->next;
        a->next = b; b->next = an;
        a = an; b = bn;
    }
    return head;
}
// @@ q rv4
ListNode* reverseBatches(ListNode* head, int k) {
    ListNode dummy(0, head);
    ListNode* groupPrev = &dummy;
    while (true) {
        ListNode* kth = groupPrev;
        for (int i = 0; i < k; i++) { kth = kth->next; if (!kth) return dummy.next; }
        ListNode *after = kth->next, *prev = after, *cur = groupPrev->next;
        while (cur != after) { ListNode* nx = cur->next; cur->next = prev; prev = cur; cur = nx; }
        ListNode* first = groupPrev->next;
        groupPrev->next = kth;
        groupPrev = first;
    }
}

// @@ syn st 0
stack<int> st;
// @@ syn st 1
st.push(x);
// @@ syn st 2
st.pop();   // returns nothing: read st.top() first
// @@ syn st 3
st.top()
// @@ syn st 4
st.empty()
// @@ tpl st
bool solve(string items) {
    stack<char> st;
    for (char x : items) {
        if (opens(x)) st.push(x);
        else {
            if (st.empty() || !matches(st.top(), x)) return false;
            st.pop();
        }
    }
    return st.empty();
}
// @@ q st1
bool formulaOk(string s) {
    unordered_map<char, char> pairs{{')', '('}, {']', '['}, {'}', '{'}};
    stack<char> st;
    for (char c : s) {
        if (pairs.count(c)) {
            if (st.empty() || st.top() != pairs[c]) return false;
            st.pop();
        } else st.push(c);
    }
    return st.empty();
}
// @@ q st2
string typed(const string& s) {
    string st;   // a string works as a stack of chars
    for (char c : s) {
        if (c == '#') { if (!st.empty()) st.pop_back(); }
        else st.push_back(c);
    }
    return st;
}
bool sameChat(string a, string b) {
    return typed(a) == typed(b);
}
// @@ q st3
int postfixCalc(vector<string>& tokens) {
    stack<int> st;
    for (const string& t : tokens) {
        if (t == "+" || t == "-" || t == "*" || t == "/") {
            int b = st.top(); st.pop();
            int a = st.top(); st.pop();
            if (t == "+") st.push(a + b);
            else if (t == "-") st.push(a - b);
            else if (t == "*") st.push(a * b);
            else st.push(a / b);
        } else st.push(stoi(t));
    }
    return st.top();
}
// @@ q st4
string cleanPath(string path) {
    vector<string> st;
    stringstream ss(path);
    string part;
    while (getline(ss, part, '/')) {
        if (part == "..") { if (!st.empty()) st.pop_back(); }
        else if (!part.empty() && part != ".") st.push_back(part);
    }
    string out;
    for (const string& p : st) out += "/" + p;
    return out.empty() ? "/" : out;
}

// @@ syn ms 0
vector<int> ans(n, -1);
// @@ syn ms 1
st.top()
// @@ syn ms 2
while (!st.empty() && a[st.top()] < a[i])
// @@ syn ms 3
int j = st.top(); st.pop();
// @@ tpl ms
vector<int> nextGreater(vector<int>& a) {
    vector<int> ans(a.size(), -1);
    stack<int> st;                            // waiting indexes
    for (int i = 0; i < (int)a.size(); i++) {
        while (!st.empty() && a[st.top()] < a[i]) { ans[st.top()] = a[i]; st.pop(); }
        st.push(i);
    }
    return ans;
}
// @@ q ms1
vector<int> waitForWarmer(vector<int>& t) {
    vector<int> ans(t.size());
    stack<int> st;
    for (int i = 0; i < (int)t.size(); i++) {
        while (!st.empty() && t[st.top()] < t[i]) {
            int j = st.top(); st.pop();
            ans[j] = i - j;
        }
        st.push(i);
    }
    return ans;
}
// @@ q ms2
vector<int> nextHigher(vector<int>& a) {
    vector<int> ans(a.size(), -1);
    stack<int> st;
    for (int i = 0; i < (int)a.size(); i++) {
        while (!st.empty() && a[st.top()] < a[i]) { ans[st.top()] = a[i]; st.pop(); }
        st.push(i);
    }
    return ans;
}
// @@ q ms3
vector<int> priceSpan(vector<int>& p) {
    vector<int> ans(p.size());
    stack<int> st;
    for (int i = 0; i < (int)p.size(); i++) {
        while (!st.empty() && p[st.top()] <= p[i]) st.pop();
        ans[i] = i - (st.empty() ? -1 : st.top());
        st.push(i);
    }
    return ans;
}
// @@ q ms4
int biggestBillboard(vector<int>& h) {
    stack<int> st;
    int best = 0, n = h.size();
    for (int i = 0; i <= n; i++) {
        int x = i == n ? 0 : h[i];
        while (!st.empty() && h[st.top()] > x) {
            int height = h[st.top()]; st.pop();
            int width = st.empty() ? i : i - st.top() - 1;
            best = max(best, height * width);
        }
        st.push(i);
    }
    return best;
}

// @@ syn tb 0
queue<TreeNode*> q; q.push(root);
// @@ syn tb 1
TreeNode* node = q.front(); q.pop();
// @@ syn tb 2
q.push(child);
// @@ syn tb 3
for (int s = q.size(); s > 0; s--)
// @@ syn tb 4
node->val, node->left, node->right
// @@ tpl tb
vector<vector<int>> levels(TreeNode* root) {
    vector<vector<int>> out;
    if (!root) return out;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        vector<int> level;
        for (int s = q.size(); s > 0; s--) {   // exactly this level
            TreeNode* n = q.front(); q.pop();
            level.push_back(n->val);
            if (n->left) q.push(n->left);
            if (n->right) q.push(n->right);
        }
        out.push_back(level);
    }
    return out;
}
// @@ q tb1
vector<vector<int>> orgLevels(TreeNode* root) {
    vector<vector<int>> out;
    if (!root) return out;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        vector<int> level;
        for (int s = q.size(); s > 0; s--) {
            TreeNode* n = q.front(); q.pop();
            level.push_back(n->val);
            if (n->left) q.push(n->left);
            if (n->right) q.push(n->right);
        }
        out.push_back(level);
    }
    return out;
}
// @@ q tb2
vector<int> rightView(TreeNode* root) {
    vector<int> out;
    if (!root) return out;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* n = nullptr;
        for (int s = q.size(); s > 0; s--) {
            n = q.front(); q.pop();
            if (n->left) q.push(n->left);
            if (n->right) q.push(n->right);
        }
        out.push_back(n->val);
    }
    return out;
}
// @@ q tb3
int nearestExit(TreeNode* root) {
    if (!root) return 0;
    queue<TreeNode*> q;
    q.push(root);
    for (int depth = 1; ; depth++) {
        for (int s = q.size(); s > 0; s--) {
            TreeNode* n = q.front(); q.pop();
            if (!n->left && !n->right) return depth;
            if (n->left) q.push(n->left);
            if (n->right) q.push(n->right);
        }
    }
}
// @@ q tb4
vector<vector<int>> zigzag(TreeNode* root) {
    vector<vector<int>> out;
    if (!root) return out;
    queue<TreeNode*> q;
    q.push(root);
    bool rev = false;
    while (!q.empty()) {
        vector<int> level;
        for (int s = q.size(); s > 0; s--) {
            TreeNode* n = q.front(); q.pop();
            level.push_back(n->val);
            if (n->left) q.push(n->left);
            if (n->right) q.push(n->right);
        }
        if (rev) reverse(level.begin(), level.end());
        out.push_back(level);
        rev = !rev;
    }
    return out;
}

// @@ syn td 0
if (!node) return 0;
// @@ syn td 1
int l = f(node->left);
// @@ syn td 2
int best = 0;   // pass it by reference: void h(TreeNode* n, int& best)
// @@ syn td 3
!node->left && !node->right
// @@ tpl td
int height(TreeNode* node) {
    if (!node) return 0;               // base case
    int l = height(node->left);        // solve left
    int r = height(node->right);       // solve right
    return 1 + max(l, r);              // combine
}
// @@ q td1
int orgDepth(TreeNode* root) {
    if (!root) return 0;
    return 1 + max(orgDepth(root->left), orgDepth(root->right));
}
// @@ q td2
bool exactRoute(TreeNode* node, int t) {
    if (!node) return false;
    t -= node->val;
    if (!node->left && !node->right) return t == 0;
    return exactRoute(node->left, t) || exactRoute(node->right, t);
}
// @@ q td3
TreeNode* mirror(TreeNode* node) {
    if (!node) return nullptr;
    TreeNode* l = mirror(node->left);
    node->left = mirror(node->right);
    node->right = l;
    return node;
}
// @@ q td4
int h(TreeNode* n, int& best) {
    if (!n) return 0;
    int l = h(n->left, best), r = h(n->right, best);
    best = max(best, l + r);
    return 1 + max(l, r);
}
int longestCable(TreeNode* root) {
    int best = 0;
    h(root, best);
    return best;
}

// @@ syn bst 0
while (node && node->val != x) node = x < node->val ? node->left : node->right;
// @@ syn bst 1
LLONG_MIN, LLONG_MAX
// @@ syn bst 2
stack<TreeNode*> st;
// @@ syn bst 3
go(n->left); visit(n); go(n->right);
// @@ tpl bst
void inorder(TreeNode* node, vector<int>& out) {
    if (!node) return;
    inorder(node->left, out);
    out.push_back(node->val);   // values come out sorted
    inorder(node->right, out);
}
TreeNode* search(TreeNode* node, int x) {
    while (node && node->val != x) node = x < node->val ? node->left : node->right;
    return node;
}
// @@ q bst1
bool ok(TreeNode* n, long long lo, long long hi) {
    if (!n) return true;
    if (n->val <= lo || n->val >= hi) return false;
    return ok(n->left, lo, n->val) && ok(n->right, n->val, hi);
}
bool validIndex(TreeNode* root) {
    return ok(root, LLONG_MIN, LLONG_MAX);
}
// @@ q bst2
int kthCheapest(TreeNode* root, int k) {
    stack<TreeNode*> st;
    TreeNode* node = root;
    while (!st.empty() || node) {
        while (node) { st.push(node); node = node->left; }
        node = st.top(); st.pop();
        if (--k == 0) return node->val;
        node = node->right;
    }
    return -1;
}
// @@ q bst3
int commonManager(TreeNode* root, int p, int q) {
    TreeNode* node = root;
    while (node) {
        if (p < node->val && q < node->val) node = node->left;
        else if (p > node->val && q > node->val) node = node->right;
        else return node->val;
    }
    return -1;
}
// @@ q bst4
int bandSales(TreeNode* n, int lo, int hi) {
    if (!n) return 0;
    if (n->val < lo) return bandSales(n->right, lo, hi);
    if (n->val > hi) return bandSales(n->left, lo, hi);
    return n->val + bandSales(n->left, lo, hi) + bandSales(n->right, lo, hi);
}

// @@ syn tk 0
priority_queue<int, vector<int>, greater<int>> h;   // min-heap
// @@ syn tk 1
h.push(x);
// @@ syn tk 2
h.pop();   // read h.top() first
// @@ syn tk 3
h.top()
// @@ syn tk 4
priority_queue<int> h;   // the default is a max-heap
// @@ syn tk 5
priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> h;
// @@ tpl tk
vector<int> topK(vector<int>& a, int k) {
    priority_queue<int, vector<int>, greater<int>> h;   // min-heap
    for (int x : a) {
        h.push(x);
        if ((int)h.size() > k) h.pop();                 // drop the smallest
    }
    vector<int> out;
    while (!h.empty()) { out.push_back(h.top()); h.pop(); }
    return out;                                         // k largest
}
// @@ q tk1
int kthTopper(vector<int>& scores, int k) {
    priority_queue<int, vector<int>, greater<int>> h;
    for (int s : scores) {
        h.push(s);
        if ((int)h.size() > k) h.pop();
    }
    return h.top();
}
// @@ q tk2
vector<string> trending(vector<string>& tags, int k) {
    unordered_map<string, int> cnt;
    for (const string& t : tags) cnt[t]++;
    priority_queue<pair<int, string>, vector<pair<int, string>>, greater<>> h;   // (count, tag), smallest first
    for (auto& [tag, c] : cnt) {
        h.push({c, tag});
        if ((int)h.size() > k) h.pop();
    }
    vector<string> out;
    while (!h.empty()) { out.push_back(h.top().second); h.pop(); }
    return out;
}
// @@ q tk3
vector<vector<int>> nearestRestaurants(vector<vector<int>>& pts, int k) {
    priority_queue<pair<int, int>> h;   // (distance², index), farthest on top
    for (int i = 0; i < (int)pts.size(); i++) {
        h.push({pts[i][0] * pts[i][0] + pts[i][1] * pts[i][1], i});
        if ((int)h.size() > k) h.pop();
    }
    vector<vector<int>> out;
    while (!h.empty()) { out.push_back(pts[h.top().second]); h.pop(); }
    return out;
}
// @@ q tk4
int joinCost(vector<int>& clips) {
    priority_queue<int, vector<int>, greater<int>> h(clips.begin(), clips.end());
    int cost = 0;
    while (h.size() > 1) {
        int a = h.top(); h.pop();
        int b = h.top(); h.pop();
        cost += a + b;
        h.push(a + b);
    }
    return cost;
}

// @@ syn km 0
h.push({v, i, j});   // h holds array<int, 3>
// @@ syn km 1
auto [v, i, j] = h.top(); h.pop();
// @@ syn km 2
priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> h;   // compares by first item
// @@ syn km 3
tail->next = node; tail = node;
// @@ tpl km
vector<int> mergeK(vector<vector<int>>& lists) {
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> h;   // (value, list, index)
    for (int i = 0; i < (int)lists.size(); i++)
        if (!lists[i].empty()) h.push({lists[i][0], i, 0});
    vector<int> out;
    while (!h.empty()) {
        auto [v, i, j] = h.top(); h.pop();
        out.push_back(v);
        if (j + 1 < (int)lists[i].size()) h.push({lists[i][j + 1], i, j + 1});
    }
    return out;
}
// @@ q km1
ListNode* mergeLists(ListNode* a, ListNode* b) {
    ListNode dummy(0);
    ListNode* tail = &dummy;
    while (a && b) {
        if (a->val <= b->val) { tail->next = a; a = a->next; }
        else { tail->next = b; b = b->next; }
        tail = tail->next;
    }
    tail->next = a ? a : b;
    return dummy.next;
}
// @@ q km2
vector<int> mergeLogs(vector<vector<int>>& logs) {
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> h;
    for (int i = 0; i < (int)logs.size(); i++) if (!logs[i].empty()) h.push({logs[i][0], i, 0});
    vector<int> out;
    while (!h.empty()) {
        auto [v, i, j] = h.top(); h.pop();
        out.push_back(v);
        if (j + 1 < (int)logs[i].size()) h.push({logs[i][j + 1], i, j + 1});
    }
    return out;
}
// @@ q km3
int kthSeat(vector<vector<int>>& m, int k) {
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> h;
    for (int r = 0; r < (int)m.size(); r++) h.push({m[r][0], r, 0});
    for (int i = 1; i < k; i++) {
        auto [v, r, c] = h.top(); h.pop();
        if (c + 1 < (int)m[r].size()) h.push({m[r][c + 1], r, c + 1});
    }
    return h.top()[0];
}
// @@ q km4
vector<int> meetingWindow(vector<vector<int>>& lists) {
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> h;
    int mx = INT_MIN;
    for (int i = 0; i < (int)lists.size(); i++) { h.push({lists[i][0], i, 0}); mx = max(mx, lists[i][0]); }
    vector<int> best = {h.top()[0], mx};
    while (true) {
        auto [v, i, j] = h.top(); h.pop();
        if (mx - v < best[1] - best[0]) best = {v, mx};
        if (j + 1 == (int)lists[i].size()) return best;
        int nxt = lists[i][j + 1];
        mx = max(mx, nxt);
        h.push({nxt, i, j + 1});
    }
}

// @@ syn gd 0
int D[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
// @@ syn gd 1
r >= 0 && r < R && c >= 0 && c < C
// @@ syn gd 2
vector<vector<bool>> seen(R, vector<bool>(C));
// @@ syn gd 3
grid[r][c]
// @@ syn gd 4
auto copy = g;   // vectors copy deeply
// @@ tpl gd
void dfs(vector<string>& g, vector<vector<bool>>& seen, int r, int c) {
    if (r < 0 || r >= (int)g.size() || c < 0 || c >= (int)g[0].size() || seen[r][c] || g[r][c] != '1') return;
    seen[r][c] = true;
    dfs(g, seen, r + 1, c); dfs(g, seen, r - 1, c); dfs(g, seen, r, c + 1); dfs(g, seen, r, c - 1);
}
int countRegions(vector<string>& grid) {
    int R = grid.size(), C = grid[0].size(), count = 0;
    vector<vector<bool>> seen(R, vector<bool>(C));
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++)
            if (grid[r][c] == '1' && !seen[r][c]) { count++; dfs(grid, seen, r, c); }
    return count;
}
// @@ q gd1
void sink(vector<string>& g, vector<vector<bool>>& seen, int r, int c) {
    if (r < 0 || r >= (int)g.size() || c < 0 || c >= (int)g[0].size() || seen[r][c] || g[r][c] != '1') return;
    seen[r][c] = true;
    sink(g, seen, r + 1, c); sink(g, seen, r - 1, c); sink(g, seen, r, c + 1); sink(g, seen, r, c - 1);
}
int countIslands(vector<string>& grid) {
    int R = grid.size(), C = grid[0].size(), count = 0;
    vector<vector<bool>> seen(R, vector<bool>(C));
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++)
            if (grid[r][c] == '1' && !seen[r][c]) { count++; sink(grid, seen, r, c); }
    return count;
}
// @@ q gd2
void fill(vector<vector<int>>& img, int r, int c, int old, int nw) {
    if (r < 0 || r >= (int)img.size() || c < 0 || c >= (int)img[0].size() || img[r][c] != old) return;
    img[r][c] = nw;
    fill(img, r + 1, c, old, nw); fill(img, r - 1, c, old, nw); fill(img, r, c + 1, old, nw); fill(img, r, c - 1, old, nw);
}
vector<vector<int>> paintBucket(vector<vector<int>> img, int r, int c, int nw) {
    int old = img[r][c];
    if (old != nw) fill(img, r, c, old, nw);
    return img;
}
// @@ q gd3
int area(vector<vector<int>>& g, int r, int c) {
    if (r < 0 || r >= (int)g.size() || c < 0 || c >= (int)g[0].size() || g[r][c] != 1) return 0;
    g[r][c] = 0;
    return 1 + area(g, r + 1, c) + area(g, r - 1, c) + area(g, r, c + 1) + area(g, r, c - 1);
}
int biggestPlot(vector<vector<int>> g) {
    int best = 0;
    for (int r = 0; r < (int)g.size(); r++)
        for (int c = 0; c < (int)g[0].size(); c++) best = max(best, area(g, r, c));
    return best;
}
// @@ q gd4
void visit(vector<vector<int>>& know, vector<bool>& seen, int i) {
    seen[i] = true;
    for (int j = 0; j < (int)know.size(); j++) if (know[i][j] == 1 && !seen[j]) visit(know, seen, j);
}
int friendCircles(vector<vector<int>>& know) {
    vector<bool> seen(know.size());
    int count = 0;
    for (int i = 0; i < (int)know.size(); i++) if (!seen[i]) { count++; visit(know, seen, i); }
    return count;
}
