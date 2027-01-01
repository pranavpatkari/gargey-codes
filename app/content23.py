"""⚙️ Systems Sect (v1.26): six C++ tarot trials about how code meets hardware: CPU caches, memory allocation, data
layout, bits, ring buffers and threads. Cache misses and lock contention don't show up in an operation count, so here
the "qi" is MEASURED TIME (ms, best of 3 runs on the test machine, g++ -O2). Every card program prints the same result
line plus its time. verify15.py compiles and runs everything and checks every step."""
from content9 import T
from content16 import M, MS
from langkit import HDR

SYS = []


def CC(title, context, code, task, sol, checks, why, alts=(), wrong=()):
    t = T('sx', title, context, HDR + '\n' + code, task, sol, checks, why, list(alts), list(wrong), 'cpp')
    t['type'] = 'code'
    return t


def OC(q, code, opts, e, a=0):
    return {'type': 'out', 'q': q, 'code': code, 'opts': opts, 'a': a, 'e': e, 'lang': 'cpp'}


def prog(*parts):
    return HDR + '\n' + '\n\n'.join(p.strip('\n') for p in parts)


def SK(key, arcana, art, name, ds, time, space, flavor, body, steps, cursed=None):
    c = {'key': key, 'arcana': arcana, 'art': art, 'name': name, 'ds': ds, 'time': time, 'space': space, 'flavor': flavor, 'body': body, 'steps': steps}
    if cursed: c['cursed'] = cursed
    return c


def STR(id, title, emoji, problem, scene, main, cards, levels):
    for c in cards:
        c['id'] = '%s_%s' % (id, c['key'])
        c['program'] = prog(c.pop('body'), main)
        for i, s in enumerate(c['steps']):
            s['id'] = '%s_s%d' % (c['id'], i + 1)
    lv = []
    for n, (kind, title_, scene_, steps) in enumerate(levels):
        lid = '%s_l%d' % (id, n + 2)
        for i, s in enumerate(steps):
            s['id'] = '%s_s%d' % (lid, i + 1)
        lv.append({'id': lid, 'trial': id, 'lv': n + 2, 'kind': kind, 'title': title_, 'scene': scene_, 'steps': steps})
    SYS.append({'id': id, 'title': title, 'emoji': emoji, 'problem': problem, 'scene': scene, 'cards': cards, 'levels': lv, 'sect': 'sys', 'only': 'cpp', 'metric': 'ms'})


def timed(setup, call, result_fmt, result_expr):
    return 'int main() {\n' + '\n'.join('    ' + l for l in setup.strip('\n').split('\n')) + '''
    auto t0 = chrono::steady_clock::now();
    ''' + call + '''
    double ms = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count();
    printf("''' + result_fmt + '''\\n", ''' + result_expr + ''');
    printf("time: %.1f ms\\n", ms);
}'''


MAIN1 = timed('''const int n = 4096;
vector<int> g((size_t)n * n);
for (size_t i = 0; i < g.size(); i++) g[i] = i % 7;''', 'long long s = sum_grid(g, n);', 'sum: %lld', 's')
MAIN2 = timed('const int n = 1000000;', 'long long s = build_and_sum(n);', 'sum: %lld', 's')
MAIN3 = timed('const int n = 1000000, frames = 20;', 'double s = simulate(n, frames);', 'sum of x: %.1f', 's')
MAIN4 = timed('const unsigned N = 10000000;\nlong long total = 0;', 'for (unsigned v = 1; v <= N; v++) total += bits(v);', 'set bits in 1..10000000: %lld', 'total')
MAIN5 = timed('const int ops = 200000, keep = 2000;', 'long long check = run(ops, keep);', 'checksum: %lld', 'check')
MAIN6 = timed('const long long N = 4000000;', 'long long s = parallel_sum(N);', 'sum 1..N: %lld', 's')

# ======================================================================================================
STR('sx1', 'The Cache Labyrinth', '🧊', 'Sum a 4096 × 4096 grid of ints (64 MB). Same additions, different walking order.',
    'The Systems Sect\'s first trial. A labyrinth of 16.7 million numbers is stored row by row in memory. Every card adds up exactly the same numbers, but the CPU fetches memory in 64-byte cache lines, so the ORDER of the walk decides everything.',
    MAIN1,
    [SK('row', 'XIX · The Sun', '☀️', 'Row Walker', 'Row-major traversal', 'O(n²)', 'O(1)', 'The Sun walks each row from left to right, exactly the order the numbers sit in memory. Every cache line it loads is used completely.',
        '''long long sum_grid(const vector<int>& g, int n) {
    long long s = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            s += g[(size_t)i * n + j];
    return s;
}''',
        [M('A cache line is 64 bytes and an int is 4 bytes. How many ints does the row walk get from each cache line it loads?', ['16', '1', '4', '64'], 0,
           'One memory fetch brings 16 neighbouring ints, and the row walk uses all of them. The hardware prefetcher also spots the sequential pattern and fetches ahead.'),
         CC('Row-major indexing', 'The grid is one flat vector, stored row after row.',
            'int at(const vector<int>& g, int cols, int r, int c) {\n    @@\n}\n\nint main() {\n    vector<int> g = {1, 2, 3, 4, 5, 6};   // 2 rows, 3 columns\n    printf("%d %d\\n", at(g, 3, 1, 2), at(g, 3, 0, 1));\n}',
            'Return the element at row r, column c (row-major: skip r full rows, then c more).', 'return g[r * cols + c];',
            [(r'^return g\[(r\*cols\+c|c\+r\*cols)\];$', 'return g[r * cols + c];')], 'Row r starts at r × cols. Output: 6 2.', alts=['return g[c + r * cols];'], wrong=['return g[c * cols + r];', 'return g[r * c];']),
         M('🔬 Deep dive: besides the 64-byte lines, what else makes the row walk fast?', ['The hardware prefetcher detects the sequential pattern and loads the next lines before they are needed, and the compiler can vectorise the loop (SIMD)', 'The CPU skips additions', 'The OS caches the vector', 'Nothing else'], 0,
           'Predictable access lets the hardware work ahead of you. Random or strided access defeats both prefetching and SIMD.')]),
     SK('column', '0 · The Fool', '🃏', 'Column Diver', 'Column-major traversal', 'O(n²)', 'O(1)', 'The Fool walks DOWN each column. Every step jumps 16 KB ahead, a new cache line every single time, and by the time he comes back for the next column, those lines are long gone.',
        '''long long sum_grid(const vector<int>& g, int n) {
    long long s = 0;
    for (int j = 0; j < n; j++)
        for (int i = 0; i < n; i++)
            s += g[(size_t)i * n + j];
    return s;
}''',
        [M('With n = 4096 ints per row, how far apart in memory are two consecutive accesses of the column walk?', ['16,384 bytes (4096 × 4), so a different cache line every time', '4 bytes', '64 bytes', '4096 bytes'], 0,
           'Each access drags in 64 bytes and uses 4 of them. One column touches 4096 lines (256 KB), more than a typical L1/L2 cache keeps, so they are evicted before the next column could reuse them.'),
         CC('Walk the row instead', 'Fix the Fool: the outer loop is over rows, so the inner loop must go along the row.',
            'int main() {\n    const int n = 3;\n    vector<int> g = {1, 2, 3, 4, 5, 6, 7, 8, 9};\n    for (int i = 0; i < n; i++)\n        @@\n            printf("%d ", g[i * n + j]);\n    printf("\\n");\n}',
            'Write the inner loop header for j from 0 to n - 1 (no braces).', 'for (int j = 0; j < n; j++)',
            [(r'^for\(int j=0;j<n;(j\+\+|\+\+j)\)$', 'for (int j = 0; j < n; j++)')], 'Memory order and loop order now agree. Output: 1 2 3 4 5 6 7 8 9.', wrong=['for (int i = 0; i < n; i++)']),
         MS('🔬 Deep dive: the memory hierarchy (rough numbers for a modern desktop). Which are true? (Select all that apply.)',
            ['L1 cache: tens of KB per core, about 4 cycles', 'L2: hundreds of KB to a few MB, about 12 cycles; L3: shared, several MB, about 40 cycles', 'Main memory (RAM): about 100 ns, which is hundreds of cycles', 'RAM is about as fast as L1'], [0, 1, 2],
            'A cache miss all the way to RAM costs as much as hundreds of additions. That is the gap this trial measures.')]),
     SK('tiled', 'VIII · Strength', '🧱', 'Tiled Strip Walk', 'Blocking (tiling)', 'O(n²)', 'O(1)', 'Strength must walk the grid column-strip by column-strip, but she takes 64 columns at a time, so the few cache lines of each row stay hot while she uses them.',
        '''long long sum_grid(const vector<int>& g, int n) {
    const int B = 64;   // strip width: 64 ints = 256 bytes = 4 cache lines per row
    long long s = 0;
    for (int jj = 0; jj < n; jj += B)
        for (int i = 0; i < n; i++)
            for (int j = jj; j < min(jj + B, n); j++)
                s += g[(size_t)i * n + j];
    return s;
}''',
        [M('Where does tiling (blocking) matter most in real code?', ['Matrix multiplication, matrix transpose and image filters: work on a block small enough to stay in cache while it is reused', 'Linked lists', 'Hash tables', 'String formatting'], 0,
           'Optimised maths libraries (BLAS) tile at several levels: registers, L1, L2, L3.'),
         CC('The strip boundary', 'The last strip may be narrower than B.',
            'int main() {\n    const int n = 5, B = 2;\n    for (int jj = 0; jj < n; jj += B) {\n        @@\n            printf("%d", j);\n        printf("|");\n    }\n    printf("\\n");\n}',
            'Write the inner loop header: j from jj up to (not including) the smaller of jj + B and n.', 'for (int j = jj; j < min(jj + B, n); j++)',
            [(r'^for\(int j=jj;j<(std::)?min\((jj\+b,n|n,jj\+b)\);(j\+\+|\+\+j)\)$', 'for (int j = jj; j < min(jj + B, n); j++)')], 'Without min, the last strip would run past the edge. Output: 01|23|4|.', wrong=['for (int j = jj; j < jj + B; j++)']),
         M('🔬 Deep dive: how do you pick a tile size?', ['Small enough that the working set fits in the target cache (L1 or L2), and usually a multiple of the cache line', 'As large as possible', 'Always exactly 7', 'It never matters'], 0,
           '"Cache-oblivious" algorithms (recursive splitting) get good behaviour without knowing the cache size at all.')])],
    [('universe', 'The Matrix Realm', 'C = A × B with the textbook i-j-k loops: the innermost loop walks B DOWN a column.',
      [M('Which change rules this universe?', ['Reorder to i-k-j (or transpose B first), so the inner loop walks rows of B and C sequentially', 'Use a bigger int type', 'Add more threads first', 'Nothing can help'], 0,
         'Same O(n³) arithmetic, often several times faster just by loop order. Interchanging loops is the cheapest optimisation there is.')]),
     ('sanctum', 'The Three Misses', 'The Sun explains why a cache can still miss.',
      [MS('Which are real kinds of cache misses? (Select all that apply.)', ['Compulsory: the first touch of a line, which must come from memory', 'Capacity: the working set is bigger than the cache', 'Conflict: lines that map to the same cache set evict each other', 'Polite: the cache declines the request'], [0, 1, 2],
          'Strided walks with power-of-two strides (like 16 KB here) also cause conflict misses, which is why padding rows to n + 16 sometimes helps.')]),
     ('boss', 'FINAL BOSS: The Matrix Demon', 'Multiply 2 × 2 matrices with the cache-friendly i-k-j order.',
      [CC('The i-k-j inner line', 'a = A[i][k] is loaded once; the inner loop sweeps along row k of B and row i of C.',
          'int main() {\n    const int n = 2;\n    vector<int> A = {1, 2, 3, 4}, B = {5, 6, 7, 8}, C(4, 0);\n    for (int i = 0; i < n; i++)\n        for (int k = 0; k < n; k++) {\n            int a = A[i * n + k];\n            for (int j = 0; j < n; j++)\n                @@\n        }\n    printf("%d %d %d %d\\n", C[0], C[1], C[2], C[3]);\n}',
          'Add a times B[k][j] to C[i][j] (flat, row-major indexes).', 'C[i * n + j] += a * B[k * n + j];',
          [(r'^c\[i\*n\+j\](\+=a\*b\[k\*n\+j\]|\+=b\[k\*n\+j\]\*a|=c\[i\*n\+j\]\+a\*b\[k\*n\+j\]);$', 'C[i * n + j] += a * B[k * n + j];')],
          'Both B and C are walked along rows (sequential). Output: 19 22 43 50.', wrong=['C[i * n + j] += a * B[j * n + k];'])])])

# ======================================================================================================
STR('sx2', 'The Allocation Swamp', '🫧', 'Store 1,000,000 numbers and add them up. Same data, three ways to get memory.',
    'The swamp swallows every byte you ask for, slowly. Each card builds the same million values and sums them, but asks the memory allocator for space in a different way.',
    MAIN2,
    [SK('new', '0 · The Fool', '🃏', 'A Bubble Per Node', 'Linked list, new per node', 'O(n)', 'O(n) + allocator overhead', 'The Fool asks the allocator for a fresh bubble a million times, then pops them one by one. Every call is a trip into the swamp.',
        '''struct Node {
    int v;
    Node* next;
};

long long build_and_sum(int n) {
    Node* head = nullptr;
    for (int i = 0; i < n; i++) head = new Node{i, head};
    long long s = 0;
    for (Node* p = head; p; p = p->next) s += p->v;
    while (head) {
        Node* next = head->next;
        delete head;
        head = next;
    }
    return s;
}''',
        [MS('What does every new / delete pair cost? (Select all that apply.)', ['A call into the allocator, which manages free lists and size classes', 'Hidden bookkeeping bytes next to each block', 'Nodes can end up scattered, so walking them misses the cache', 'Nothing: new compiles to one CPU instruction'], [0, 1, 2],
            'Modern allocators (like glibc\'s tcache) are fast, but a million calls still add up, and pointer-chasing hurts locality.'),
         CC('Free safely', 'Free the list node by node.',
            'struct Node {\n    int v;\n    Node* next;\n};\n\nint main() {\n    Node* head = new Node{1, new Node{2, new Node{3, nullptr}}};\n    int freed = 0;\n    while (head) {\n        @@\n        delete head;\n        head = next;\n        freed++;\n    }\n    printf("freed %d\\n", freed);\n}',
            'Save the next pointer BEFORE deleting head (one line).', 'Node* next = head->next;', [(r'^(node\*|node \*|auto) ?next=head->next;$', 'Node* next = head->next;')],
            'Reading head->next after delete head would be use-after-free: undefined behaviour. Output: freed 3.', alts=['auto next = head->next;'], wrong=['Node* next = head;']),
         M('🔬 Deep dive: after delete p, the code reads p->v. What is that?', ['Use-after-free: undefined behaviour. It may "work", crash, or quietly read another object\'s data, and it is a classic security hole', 'Fine, the value is still there', 'A compile error', 'A memory leak'], 0,
           'Tools like AddressSanitizer (g++ -fsanitize=address) catch it. Smart pointers (unique_ptr) remove most of these bugs.')]),
     SK('vector', 'IV · The Emperor', '👑', 'One Growing Fortress', 'std::vector (contiguous)', 'O(n) amortized', 'O(n)', 'The Emperor keeps everything in one contiguous block. When it is full, he moves into a fortress twice the size, which is rare enough to be almost free.',
        '''long long build_and_sum(int n) {
    vector<int> v;
    for (int i = 0; i < n; i++) v.push_back(i);
    long long s = 0;
    for (int x : v) s += x;
    return s;
}''',
        [OC('What does this print with GCC\'s standard library? (It prints the capacity each time it changes.)',
            prog(r'''int main() {
    vector<int> v;
    size_t last = 0;
    string out;
    for (int i = 0; i < 20; i++) {
        v.push_back(i);
        if (v.capacity() != last) {
            last = v.capacity();
            out += (out.empty() ? "" : " ") + to_string(last);
        }
    }
    printf("%s\n", out.c_str());
}'''), ['1 2 4 8 16 32', '1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20', '10 20', '1 2 4 8 16 20'],
            'libstdc++ doubles the capacity, so 20 pushes cause only 6 reallocations. (MSVC grows by 1.5×.)'),
         CC('Reserve up front', 'You know you will push n items.',
            'int main() {\n    const int n = 1000;\n    vector<int> v;\n    @@\n    size_t cap = v.capacity();\n    for (int i = 0; i < n; i++) v.push_back(i);\n    printf("%s\\n", v.capacity() == cap ? "no reallocations" : "reallocated");\n}',
            'Ask the vector for room for n items before the loop.', 'v.reserve(n);', [(r'^v\.reserve\(n\);$', 'v.reserve(n);')],
            'reserve allocates once, with no copies while pushing. (resize would also ADD n zeros.) Output: no reallocations.', wrong=['v.resize(n);']),
         M('🔬 Deep dive: with doubling, how many element copies do n push_backs cause in total, counting every reallocation?', ['Fewer than 2n, so amortized O(1) per push', 'About n²/2', 'Exactly n log n', 'Zero'], 0,
           'The copies are 1 + 2 + 4 + … < 2n. This geometric argument is the classic proof of amortized analysis.')]),
     SK('arena', 'XVII · The Star', '⭐', 'Arena of Bumping', 'Arena (bump) allocator', 'O(n)', 'O(n), freed all at once', 'The Star claims one huge block up front. Allocating is just moving a pointer forward ("bumping"), and freeing is throwing the whole arena away at the end.',
        '''struct Node {
    int v;
    Node* next;
};

struct Arena {
    vector<char> buf;
    size_t used = 0;
    explicit Arena(size_t cap) : buf(cap) {}
    void* alloc(size_t size) {
        size = (size + 15) & ~size_t(15);   // keep every block 16-byte aligned
        void* p = buf.data() + used;
        used += size;
        return p;
    }
};

long long build_and_sum(int n) {
    Arena arena((size_t)n * 16);
    Node* head = nullptr;
    for (int i = 0; i < n; i++) head = new (arena.alloc(sizeof(Node))) Node{i, head};
    long long s = 0;
    for (Node* p = head; p; p = p->next) s += p->v;
    return s;   // the arena's buffer is freed in one go when it goes out of scope
}''',
        [M('When is an arena the WRONG tool?', ['When objects need to be freed individually at different times: an arena can only free everything at once', 'When you allocate many small objects', 'When speed matters', 'Never'], 0,
           'Arenas shine for per-frame data in games, per-request data in servers, and compiler ASTs: things that all die together.'),
         CC('Bump the pointer', 'Hand out the block at used, then move used past it.',
            'struct Arena {\n    vector<char> buf;\n    size_t used = 0;\n    explicit Arena(size_t cap) : buf(cap) {}\n    void* alloc(size_t size) {\n        void* p = buf.data() + used;\n        @@\n        return p;\n    }\n};\n\nint main() {\n    Arena a(64);\n    char* x = (char*)a.alloc(16);\n    char* y = (char*)a.alloc(8);\n    printf("%ld %zu\\n", (long)(y - x), a.used);\n}',
            'Advance used by size.', 'used += size;', [(r'^(used\+=size|used=used\+size);$', 'used += size;')],
            'That is the whole allocator: one addition. Output: 16 24.', alts=['used = used + size;'], wrong=['used = size;']),
         M('🔬 Deep dive: why round every size up to a multiple of 16?', ['Each type has an alignment (alignof); misaligned objects are slower, and on some CPUs (or with SIMD) they crash. 16 covers every normal type.', 'To waste memory on purpose', 'Because 16 is lucky', 'The OS requires it'], 0,
           '(size + 15) & ~15 rounds up using bit tricks, which only works because 16 is a power of two. The next trial is all about such tricks.')])],
    [('universe', 'The Bullet Storm', 'A game creates and destroys thousands of bullets EVERY frame, at different times.',
      [M('Which approach rules this universe?', ['An object pool with a free list: reuse dead bullets\' slots in O(1), with no allocator calls (see the 🎮 Game code pack)', 'new / delete for every bullet', 'One arena per bullet', 'A bigger vector each frame'], 0,
         'Bullets die individually, so a plain arena does not fit, but a pool of fixed-size slots does.')]),
     ('sanctum', 'Stack vs Heap', 'The swamp has two shores.',
      [MS('Which are true? (Select all that apply.)', ['Stack allocation just moves the stack pointer: almost free', 'The stack is small (often 1–8 MB), so huge arrays belong on the heap', 'Returning a pointer to a local variable creates a dangling pointer', 'Heap memory is freed automatically when the function returns'], [0, 1, 2],
          'In C++, unique_ptr and vector free heap memory automatically when they go out of scope (RAII). The raw heap does not.')]),
     ('boss', 'FINAL BOSS: The Free-List Hydra', 'Write release() for a fixed-size pool: push the dead node onto the free list.',
      [CC('Return the slot', 'free_list points to the first free node, and each free node links to the next.',
          'struct Node {\n    int v;\n    Node* next;\n};\n\nNode slots[3];\nNode* free_list = nullptr;\n\nvoid release(Node* n) {\n    @@\n}\n\nNode* acquire() {\n    Node* n = free_list;\n    free_list = n->next;\n    return n;\n}\n\nint main() {\n    for (Node& s : slots) release(&s);\n    Node* a = acquire();\n    release(a);\n    Node* b = acquire();\n    printf("%s\\n", a == b ? "slot reused" : "new slot");\n}',
          'Two statements: point n->next at the current free_list, then make n the new free_list.', 'n->next = free_list;\nfree_list = n;',
          [(r'^n->next=free_list;free_list=n;$', 'n->next = free_list; then free_list = n;')], 'A stack of free slots: O(1) acquire and release, zero allocator calls. Output: slot reused.', wrong=['free_list = n;\nn->next = free_list;'])])])

# ======================================================================================================
STR('sx3', 'The Particle Ocean', '🌊', 'Move 1,000,000 particles for 20 frames: x += vx × 0.5. Same maths, three memory layouts.',
    'An ocean of particles, each with 8 fields: x, y, z, vx, vy, vz, mass and charge (64 bytes). The update only touches x and vx. How you LAY OUT the data decides how many useless bytes the CPU drags through the cache.',
    MAIN3,
    [SK('aos', 'IV · The Emperor', '👑', 'Array of Structs', 'AoS: vector<Particle>', 'O(n·frames)', 'O(n)', 'The Emperor keeps each particle as one 64-byte record. Natural to write, but to update x he loads all 8 fields every time.',
        '''struct Particle { double x, y, z, vx, vy, vz, mass, charge; };   // 64 bytes

double simulate(int n, int frames) {
    vector<Particle> ps(n);
    for (int i = 0; i < n; i++) ps[i] = {0, 0, 0, double(i % 10), 0, 0, 1, 0};
    for (int f = 0; f < frames; f++)
        for (auto& p : ps) p.x += p.vx * 0.5;
    double s = 0;
    for (auto& p : ps) s += p.x;
    return s;
}''',
        [M('The update reads x and vx (16 bytes) out of each 64-byte particle. What fraction of every loaded cache line is useful?', ['1/4', 'All of it', '1/2', '1/64'], 0,
           'Three quarters of the memory traffic is wasted. With bigger structs (games often have 200+ byte entities) it gets much worse.'),
         CC('The AoS update', 'p is a reference to one particle.',
            'struct Particle { double x, vx; };\n\nint main() {\n    vector<Particle> ps = {{0, 2}, {1, 4}};\n    for (auto& p : ps)\n        @@\n    printf("%.1f %.1f\\n", ps[0].x, ps[1].x);\n}',
            'Add vx × 0.5 to x for particle p.', 'p.x += p.vx * 0.5;', [(r'^p\.x(\+=p\.vx\*0\.5|\+=0\.5\*p\.vx|=p\.x\+p\.vx\*0\.5);$', 'p.x += p.vx * 0.5;')], 'Output: 1.0 3.0.', wrong=['p.x = p.vx * 0.5;']),
         OC('🔬 Deep dive: struct padding. What does this print on a typical 64-bit system?',
            prog(r'''struct A { char c; double d; int i; };
struct B { double d; int i; char c; };

int main() {
    printf("%zu %zu\n", sizeof(A), sizeof(B));
}'''), ['24 16', '13 13', '16 16', '24 24'],
            'A double must start at a multiple of 8, so A pads 7 bytes after c and 4 at the end. Ordering fields from largest to smallest wastes less.')]),
     SK('soa', 'XIV · Temperance', '🏺', 'Struct of Arrays', 'SoA: one vector per field', 'O(n·frames)', 'O(n)', 'Temperance pours each field into its own river: all x values together, all vx values together. The update reads only the two rivers it needs, packed tight.',
        '''double simulate(int n, int frames) {
    vector<double> x(n), y(n), z(n), vx(n), vy(n), vz(n), mass(n, 1), charge(n);
    for (int i = 0; i < n; i++) vx[i] = i % 10;
    for (int f = 0; f < frames; f++)
        for (int i = 0; i < n; i++) x[i] += vx[i] * 0.5;
    double s = 0;
    for (int i = 0; i < n; i++) s += x[i];
    return s;
}''',
        [M('Why can the compiler easily vectorise (SIMD) the SoA loop?', ['The x values are consecutive and get the same operation, so 2–8 can be loaded, multiplied and stored by one instruction', 'SoA uses floats', 'SIMD needs structs', 'It cannot'], 0,
           'With AoS, the x values are 64 bytes apart, so they need "gather" loads (slow) or the loop stays scalar.'),
         CC('The SoA update', 'x and vx are separate vectors.',
            'int main() {\n    vector<double> x = {0, 1}, vx = {2, 4};\n    for (size_t i = 0; i < x.size(); i++)\n        @@\n    printf("%.1f %.1f\\n", x[0], x[1]);\n}',
            'Add vx[i] × 0.5 to x[i].', 'x[i] += vx[i] * 0.5;', [(r'^x\[i\](\+=vx\[i\]\*0\.5|\+=0\.5\*vx\[i\]|=x\[i\]\+vx\[i\]\*0\.5);$', 'x[i] += vx[i] * 0.5;')], 'Output: 1.0 3.0.', wrong=['x[i] = vx[i] * 0.5;']),
         M('🔬 Deep dive: where have you seen SoA before in this app?', ['The 🎮 Game code pack: data-oriented particles and ECS component arrays are SoA', 'Nowhere', 'Linked lists', 'Recursion'], 0,
           'Game engines (Unity DOTS, Bevy, EnTT) store components SoA-style for exactly this reason.')]),
     SK('hotcold', 'XI · Justice', '⚖️', 'Hot / Cold Split', 'Split the struct: hot fields vs cold fields', 'O(n·frames)', 'O(n)', 'Justice divides fairly: fields used every frame (hot) live together in a small struct, and rarely used fields (cold) live elsewhere. The code still reads like AoS.',
        '''struct Hot { double x, vx; };                          // 16 bytes: 4 per cache line
struct Cold { double y, z, vy, vz, mass, charge; };

double simulate(int n, int frames) {
    vector<Hot> hot(n);
    vector<Cold> cold(n, Cold{0, 0, 0, 0, 1, 0});
    for (int i = 0; i < n; i++) hot[i] = {0, double(i % 10)};
    for (int f = 0; f < frames; f++)
        for (auto& h : hot) h.x += h.vx * 0.5;
    double s = 0;
    for (auto& h : hot) s += h.x;
    return s;
}''',
        [MS('Which are true about the hot/cold split? (Select all that apply.)', ['The hot loop streams only 16 bytes per particle', 'Code that needs every field must look in two places', 'It keeps the readable "one struct per thing" style for the hot data', 'It makes the particles smaller in total memory'], [0, 1, 2],
            'Total memory is the same (or slightly more); what changes is what the hot loop touches.'),
         CC('Define the hot struct', 'Only x and vx are used every frame.',
            '@@\n\nint main() {\n    Hot h{1, 2};\n    printf("%zu %.1f\\n", sizeof(Hot), h.x + h.vx);\n}',
            'Declare struct Hot with two double fields, x and vx (one line).', 'struct Hot { double x, vx; };',
            [(r'^struct hot\{double x,vx;\};$', 'struct Hot { double x, vx; };')], 'Output: 16 3.0.', alts=[], wrong=['struct Hot { float x, vx; };']),
         M('🔬 Deep dive: sizeof(Hot) is 16. How many Hot records fit in one 64-byte cache line?', ['4', '1', '16', '64'], 0, 'Versus 1 Particle per line for AoS: four times less memory traffic in the hot loop.')])],
    [('universe', 'The Save-File Realm', 'Now the program SAVES every particle to disk: all 8 fields of each particle, one particle at a time.',
      [M('Which layout rules this universe?', ['IV · The Emperor (AoS): each particle\'s 8 fields sit together, ready to write out as one record', 'XIV · Temperance (SoA)', 'XI · Justice (split)', 'All are equal'], 0,
         'The best layout depends on the ACCESS PATTERN. "Use what reads together, store together."')]),
     ('sanctum', 'The Padding Sanctum', 'Bytes appear inside your structs out of nowhere.',
      [MS('Which are true? (Select all that apply.)', ['alignof(double) is usually 8', 'Ordering fields from largest to smallest usually minimises padding', '#pragma pack can remove padding but may make accesses slower or unaligned', 'The compiler never adds padding'], [0, 1, 2],
          'Use sizeof and offsetof to check. In C++, static_assert(sizeof(X) == 16) guards a layout.')]),
     ('boss', 'FINAL BOSS: The Bloated Struct', 'struct Bad { char a; double b; char c; } is 24 bytes. Reorder it.',
      [CC('Reorder the fields', 'Same three fields, smallest padding.',
          '@@\n\nint main() {\n    printf("%zu\\n", sizeof(Good));\n}',
          'Declare struct Good with the double b first, then char a and char c (one line).', 'struct Good { double b; char a; char c; };',
          [(r'^struct good\{double b;char (a;char c|c;char a);\};$', 'struct Good { double b; char a; char c; };')], '8 + 1 + 1, padded to a multiple of 8: 16 bytes instead of 24. Output: 16.',
          alts=['struct Good { double b; char c; char a; };'], wrong=['struct Good { char a; double b; char c; };'])])])

# ======================================================================================================
STR('sx4', 'The Bit Sorcery Tower', '🔢', 'Count the set bits (1s) in every number from 1 to 10,000,000. Same answer, four spells.',
    'Every integer is a row of 32 tiny switches. The tower asks: how many switches are ON across ten million numbers? Four sorcerers answer with four spells.',
    MAIN4,
    [SK('loop', '0 · The Fool', '🃏', 'Check All 32 Switches', 'Loop over every bit', 'O(32) per number', 'O(1)', 'The Fool checks all 32 switches of every number, even when most are off.',
        '''int bits(unsigned n) {
    int c = 0;
    for (int i = 0; i < 32; i++) c += (n >> i) & 1;
    return c;
}''',
        [M('What does (n >> i) & 1 give?', ['Bit number i of n (0 or 1)', 'n divided by i', 'The lowest i bits', 'n with bit i cleared'], 0, 'Shift the wanted bit down to position 0, then mask everything else away with & 1.'),
         CC('Read one switch', 'Add bit i of n to c.',
            'int main() {\n    unsigned n = 13;   // 1101 in binary\n    int c = 0;\n    for (int i = 0; i < 32; i++)\n        @@\n    printf("%d\\n", c);\n}',
            'Add bit i of n to c (one line).', 'c += (n >> i) & 1;', [(r'^c\+=\(n>>i\)&1;$', 'c += (n >> i) & 1;')], 'Output: 3.', wrong=['c += n & i;', 'c += n >> i;']),
         M('🔬 Deep dive: at -O2, GCC sometimes recognises popcount loops and replaces them with a single popcount. What does that tell you?', ['Compilers pattern-match common idioms, so always MEASURE, because the code you wrote is not always the code that runs', 'Compilers are wrong', 'Loops are banned', 'Nothing'], 0,
           'Tools like Compiler Explorer (godbolt.org) show the assembly your code turns into.')]),
     SK('kernighan', 'I · The Magician', '🪄', 'Kernighan\'s Vanishing Trick', 'n &= n − 1', 'O(set bits)', 'O(1)', 'The Magician makes the LOWEST set bit vanish in one move: n & (n − 1). He loops only as many times as there are 1s.',
        '''int bits(unsigned n) {
    int c = 0;
    while (n) {
        n &= n - 1;
        c++;
    }
    return c;
}''',
        [OC('What does this print?', prog(r'''int main() {
    unsigned n = 12;   // 1100
    int steps = 0;
    while (n) {
        printf("%u ", n);
        n &= n - 1;
        steps++;
    }
    printf("-> %d\n", steps);
}'''), ['12 8 -> 2', '12 11 10 9 -> 4', '12 6 3 1 -> 4', '12 4 -> 2'],
            '12 = 1100; 12 & 11 = 1000 = 8; 8 & 7 = 0. Two set bits, two steps.'),
         CC('The vanishing spell', 'Clear the lowest set bit of n.',
            'int main() {\n    unsigned n = 13;\n    int c = 0;\n    while (n) {\n        @@\n        c++;\n    }\n    printf("%d\\n", c);\n}',
            'Clear the lowest set bit of n (one line).', 'n &= n - 1;', [(r'^n(&=n-1|=n&\(n-1\)|=n&n-1);$', 'n &= n - 1;')], 'n − 1 flips the lowest 1 and every 0 below it. Output: 3.',
            alts=['n = n & (n - 1);'], wrong=['n &= n + 1;', 'n >>= 1;']),
         M('🔬 Deep dive: what does x & -x give (for unsigned x, or with two\'s complement)?', ['Only the lowest set bit of x (for 12 = 1100, it gives 4 = 100)', 'Always 0', 'x squared', 'The highest set bit'], 0,
           '-x is ~x + 1, which flips everything above the lowest 1. Fenwick trees (BITs) are built on this trick.')]),
     SK('table', 'X · Wheel of Fortune', '🎡', 'Byte Fortune Table', '256-entry lookup table', 'O(4) per number', 'O(256)', 'The Wheel precomputes the answer for every byte (0–255) once, then adds 4 lookups per number.',
        '''int table[256];

int bits(unsigned n) {
    static bool ready = false;
    if (!ready) {
        for (int i = 1; i < 256; i++) table[i] = (i & 1) + table[i >> 1];
        ready = true;
    }
    return table[n & 255] + table[(n >> 8) & 255] + table[(n >> 16) & 255] + table[n >> 24];
}''',
        [M('How is the 256-entry table filled in one pass?', ['table[i] = (i & 1) + table[i >> 1]: the bits of i are its lowest bit plus the bits of i without it, so it is a tiny DP', 'By counting each byte\'s bits with a loop', 'By hand', 'Randomly'], 0, 'table[i >> 1] is already computed because i >> 1 < i.'),
         CC('Fill the fortune table', 'Use the DP rule.',
            'int main() {\n    int table[16] = {0};\n    for (int i = 1; i < 16; i++)\n        @@\n    printf("%d %d %d\\n", table[7], table[8], table[15]);\n}',
            'Set table[i] to its lowest bit plus table[i >> 1].', 'table[i] = (i & 1) + table[i >> 1];',
            [(r'^table\[i\]=(\(i&1\)\+table\[i>>1\]|table\[i>>1\]\+\(i&1\)|\(i%2\)\+table\[i/2\]|table\[i/2\]\+\(i%2\));$', 'table[i] = (i & 1) + table[i >> 1];')], 'Output: 3 1 4.',
            alts=['table[i] = table[i >> 1] + (i & 1);'], wrong=['table[i] = table[i - 1] + 1;']),
         M('🔬 Deep dive: lookup tables trade memory for speed. When can a table be SLOWER than computing?', ['When it is big enough to miss the cache: a 64K-entry table can lose to a few arithmetic instructions', 'Never', 'When the CPU is new', 'When n is even'], 0,
           'A 256-int table is 1 KB, comfortably L1. Always weigh table size against cache size.')]),
     SK('builtin', 'XXI · The World', '🌍', 'The Hardware Oracle', '__builtin_popcount / std::popcount', 'O(1)', 'O(1)', 'The World asks the CPU itself. Modern x86 and ARM chips have an instruction that counts bits in one go (POPCNT).',
        '''int bits(unsigned n) {
    return __builtin_popcount(n);
}''',
        [M('In standard C++20, what is the portable way to count bits?', ['std::popcount(x) from <bit>', 'std::count_bits(x)', 'x.popcount()', 'There is none'], 0,
           'GCC and Clang also have __builtin_popcount. To get the single POPCNT instruction on x86, compile with -mpopcnt or -march=native; otherwise a fast bit-trick sequence is used.'),
         CC('Ask the oracle', 'Use the GCC/Clang builtin.',
            'int main() {\n    unsigned n = 255;\n    @@\n    printf("%d\\n", c);\n}',
            'Declare int c as the set-bit count of n using __builtin_popcount (one line).', 'int c = __builtin_popcount(n);',
            [(r'^(int|auto) c=(__builtin_popcount\(n\)|std::popcount\(n\)|popcount\(n\));$', 'int c = __builtin_popcount(n);')], 'Output: 8.', wrong=['int c = n;']),
         MS('🔬 Deep dive: which are true about portable vs fast code? (Select all that apply.)', ['-march=native lets the compiler use every instruction your CPU has, but the binary may not run on older CPUs', 'Builtins are compiler-specific (GCC/Clang), while std::popcount is standard', 'The fastest version can depend on compiler flags, not just source code', 'Builtins work on every compiler, including MSVC'], [0, 1, 2],
            'MSVC has its own intrinsics (__popcnt). This is why low-level code often wraps these in small helper functions.')])],
    [('universe', 'The Power-of-Two Realm', 'The tower only accepts sizes that are powers of two (1, 2, 4, 8…).',
      [M('Which one-line test rules this universe?', ['n > 0 && (n & (n - 1)) == 0: a power of two has exactly one set bit', 'n % 2 == 0', 'n < 1024', '__builtin_popcount(n) > 1'], 0, 'Kernighan\'s trick again: clearing the only set bit leaves 0. Ring buffers rely on this.')]),
     ('sanctum', 'Undefined Shadows', 'Bit operations have dark corners in C and C++.',
      [MS('Which are true? (Select all that apply.)', ['Unsigned arithmetic wraps around modulo 2ⁿ (well-defined)', 'Signed integer overflow is undefined behaviour', 'Shifting by the bit width or more (like x << 32 on a 32-bit int) is undefined', 'For negative ints, x >> 1 always equals x / 2'], [0, 1, 2],
          'For negatives, >> rounds down (towards −∞) and / rounds towards 0: -3 >> 1 is -2, but -3 / 2 is -1. Use unsigned types for bit tricks.')]),
     ('boss', 'FINAL BOSS: The Lonely Number', 'Every number appears twice, except one. Find it in O(n) time and O(1) space.',
      [CC('XOR them all', 'x ^ x = 0 and x ^ 0 = x, so the pairs cancel out.',
          'int main() {\n    vector<int> nums = {4, 7, 2, 7, 4};\n    int x = 0;\n    for (int v : nums)\n        @@\n    printf("%d\\n", x);\n}',
          'XOR v into x (one line).', 'x ^= v;', [(r'^x( ?\^= ?v|=x ?\^ ?v);$', 'x ^= v;')], 'XOR is its own inverse and order does not matter. Output: 2.', alts=['x = x ^ v;'], wrong=['x += v;', 'x |= v;'])])])

# ======================================================================================================
STR('sx5', 'The Ring of Eternity', '💍', 'A queue of 2,000 items: push one, pop one, 200,000 times. Three ways to build the queue.',
    'Messages flow through a queue forever: one in at the back, one out at the front. The ring asks how much work it takes to keep the line moving.',
    MAIN5,
    [SK('shift', '0 · The Fool', '🃏', 'Shifting Vector', 'vector + erase(begin())', 'O(n) per pop', 'O(n)', 'The Fool pops the front of a vector, and every one of the remaining 2,000 items slides one place left. Every. Single. Time.',
        '''long long run(int ops, int keep) {
    vector<int> q;
    for (int i = 0; i < keep; i++) q.push_back(i);
    long long check = 0;
    for (int i = keep; i < keep + ops; i++) {
        q.push_back(i);
        check += q.front();
        q.erase(q.begin());
    }
    return check;
}''',
        [M('About how many int moves does the Fool make in total? (200,000 pops, about 2,000 items each time)', ['About 400,000,000', 'About 200,000', 'About 2,000', 'Zero'], 0,
           'memmove is very fast per byte, but O(n) per pop is still O(n) per pop. Double the queue length and the time doubles.'),
         CC('Pop the front of a vector', 'Remove the first element.',
            'int main() {\n    vector<int> q = {5, 6, 7};\n    @@\n    printf("%d %zu\\n", q.front(), q.size());\n}',
            'Erase the first element of q (one line).', 'q.erase(q.begin());', [(r'^q\.erase\(q\.begin\(\)\);$', 'q.erase(q.begin());')], 'Correct, but O(n). Output: 6 2.', wrong=['q.pop_back();']),
         M('🔬 Deep dive: why isn\'t the Fool even slower than it is?', ['The shift is one memmove of a contiguous block, which the CPU does with wide SIMD copies at many GB/s', 'Vectors cheat', 'The compiler removes the shift', 'It is O(1)'], 0,
           'Contiguous memory makes even "bad" algorithms surprisingly fast. Big-O still wins as n grows.')]),
     SK('deque', 'III · The Empress', '🌸', 'The Royal Queue', 'std::queue (on std::deque)', 'O(1) per op', 'O(n)', 'The Empress uses the standard queue. Underneath is a deque: a chain of fixed-size blocks that grows at both ends without shifting anything.',
        '''long long run(int ops, int keep) {
    queue<int> q;
    for (int i = 0; i < keep; i++) q.push(i);
    long long check = 0;
    for (int i = keep; i < keep + ops; i++) {
        q.push(i);
        check += q.front();
        q.pop();
    }
    return check;
}''',
        [MS('Which are true about std::queue? (Select all that apply.)', ['It is a container ADAPTER: by default it wraps a std::deque', 'push, front and pop are O(1)', 'You can pick the underlying container, like queue<int, list<int>>', 'It allows indexing with q[i]'], [0, 1, 2], 'An adapter restricts an existing container to queue operations only.'),
         CC('Choose the container', 'Declare a queue of ints that uses std::list underneath.',
            'int main() {\n    @@\n    q.push(1);\n    q.push(2);\n    q.pop();\n    printf("%d\\n", q.front());\n}',
            'Declare q as a queue<int> backed by list<int> (one line).', 'queue<int, list<int>> q;', [(r'^(std::)?queue<int,(std::)?list<int>> ?q;$', 'queue<int, list<int>> q;')],
            'The second template parameter picks the container. Output: 2.', wrong=['queue<int> q;', 'list<int> q;']),
         M('🔬 Deep dive: a deque never shifts, but it is not a ring. What is the cost it pays instead?', ['It allocates and frees fixed-size blocks as the front and back move, and there is an extra indirection through its block map', 'O(n) per pop', 'It cannot grow', 'Nothing'], 0,
           'A ring buffer with a fixed capacity avoids even those allocations, which is next.')]),
     SK('ring', 'X · Wheel of Fortune', '🎡', 'Ring of Eternity', 'Ring (circular) buffer', 'O(1) per op', 'O(capacity), fixed', 'The Wheel uses one fixed array bent into a circle. head chases tail around it; nothing moves and nothing is allocated after the start.',
        '''long long run(int ops, int keep) {
    const int cap = 4096, mask = cap - 1;   // a power of two, bigger than the queue ever gets
    vector<int> buf(cap);
    int head = 0, tail = 0;
    auto push = [&](int x) { buf[tail] = x; tail = (tail + 1) & mask; };
    auto pop = [&]() { int x = buf[head]; head = (head + 1) & mask; return x; };
    for (int i = 0; i < keep; i++) push(i);
    long long check = 0;
    for (int i = keep; i < keep + ops; i++) {
        push(i);
        check += pop();
    }
    return check;
}''',
        [OC('A ring of capacity 4. What does this print?', prog(r'''int main() {
    const int mask = 3;
    int buf[4] = {0}, head = 0, tail = 0;
    for (int x : {1, 2, 3}) { buf[tail] = x; tail = (tail + 1) & mask; }
    head = (head + 1) & mask;                            // pop one
    for (int x : {4, 5}) { buf[tail] = x; tail = (tail + 1) & mask; }
    printf("head=%d tail=%d buf=%d %d %d %d\n", head, tail, buf[0], buf[1], buf[2], buf[3]);
}'''), ['head=1 tail=1 buf=5 2 3 4', 'head=1 tail=5 buf=1 2 3 4', 'head=0 tail=0 buf=5 2 3 4', 'head=1 tail=1 buf=1 2 3 4'],
            'tail wrapped around to 1. Now head == tail, which looks EMPTY, but the ring holds 4 items! Real ring buffers keep a size counter, or always leave one slot free.'),
         CC('Advance the tail', 'cap is a power of two, so & mask wraps for free.',
            'int main() {\n    const int mask = 3;\n    int tail = 0;\n    for (int i = 0; i < 5; i++)\n        @@\n    printf("%d\\n", tail);\n}',
            'Move tail one step forward, wrapping with & mask (one line).', 'tail = (tail + 1) & mask;', [(r'^tail=\(tail\+1\)(&mask| ?% ?4| ?% ?\(mask\+1\));$', 'tail = (tail + 1) & mask;')],
            '5 steps on a ring of 4 lands on 1. Output: 1.', alts=['tail = (tail + 1) % 4;'], wrong=['tail = tail + 1;']),
         M('🔬 Deep dive: why make the capacity a power of two?', ['Then (i + 1) % cap becomes (i + 1) & (cap − 1): an AND is much cheaper than a division', 'Memory only comes in powers of two', 'It is required by C++', 'It doubles the capacity'], 0,
           'Integer division costs tens of cycles; AND costs one. Compilers do this automatically only when cap is a compile-time constant.')])],
    [('universe', 'The Audio Realm', 'One thread produces audio samples and another plays them, in real time. No allocation and no locks are allowed in the audio thread.',
      [M('Which card rules this universe?', ['X · Wheel of Fortune: a single-producer single-consumer (SPSC) ring buffer, which can be made lock-free with atomic head and tail', 'std::queue behind a mutex', 'A vector with erase', 'A linked list with new per sample'], 0,
         'Allocation and locks can stall for unpredictable time, which means an audible glitch. Fixed rings are the standard in audio, networking and logging.')]),
     ('sanctum', 'The Ring\'s Riddle', 'head == tail. Is the ring empty or full?',
      [MS('Which ways solve the full-vs-empty ambiguity? (Select all that apply.)', ['Keep a separate size counter', 'Always leave one slot unused, so "full" means (tail + 1) & mask == head', 'Let head and tail grow forever and use tail − head as the size, masking only to index', 'Make the buffer bigger'], [0, 1, 2],
          'A bigger buffer only delays the problem. The third trick (free-running counters) is used by the Linux kernel\'s kfifo.')]),
     ('boss', 'FINAL BOSS: Count the Ring', 'With head and tail wrapping in a ring of capacity cap (a full ring is never allowed), compute how many items are inside.',
      [CC('Ring size', 'Handle the case where tail has wrapped behind head.',
          'int main() {\n    const int cap = 8;\n    int pairs[3][2] = {{2, 5}, {6, 1}, {3, 3}};   // {head, tail}\n    for (auto& p : pairs) {\n        int head = p[0], tail = p[1];\n        @@\n        printf("%d ", size);\n    }\n    printf("\\n");\n}',
          'Declare int size as the number of items: (tail - head + cap) % cap.', 'int size = (tail - head + cap) % cap;',
          [(r'^int size=\((tail-head\+cap|cap\+tail-head)\)( ?% ?cap|&\(cap-1\));$', 'int size = (tail - head + cap) % cap;')],
          'Adding cap stops the % from seeing a negative number (in C++, -5 % 8 is -5). Output: 3 3 0.', alts=['int size = (tail - head + cap) & (cap - 1);'], wrong=['int size = tail - head;'])])])

# ======================================================================================================
STR('sx6', 'The Thread Council', '🧵', 'Add up 1..4,000,000 with 4 threads. Same answer, five councils, and one of them is cursed.',
    'Four monks share one ledger. How they take turns writing in it decides whether they are faster than one monk, slower than one monk, or just WRONG.',
    MAIN6,
    [SK('lone', 'IX · The Hermit', '🏮', 'The Lone Monk', 'Single thread', 'O(n)', 'O(1)', 'The Hermit works alone. No coordination, no waiting, and one surprise: the compiler is smarter than the whole council. (Look at the time.)',
        '''long long parallel_sum(long long N) {
    long long s = 0;
    for (long long i = 1; i <= N; i++) s += i;
    return s;
}''',
        [M('Before parallelising, what should you ALWAYS do?', ['Measure the single-threaded baseline, because parallel code can easily be slower', 'Add as many threads as possible', 'Remove all loops', 'Use recursion'], 0, 'Threads have costs (creation, synchronisation, cache traffic). Only measurement tells you whether they pay off. Here the baseline wins outright.'),
         CC('The sorcerer needs no loop', 'Gauss\'s formula: 1 + 2 + … + n = n(n + 1) / 2.',
            'long long sum_to(long long n) {\n    @@\n}\n\nint main() {\n    printf("%lld\\n", sum_to(4000000));\n}',
            'Return n × (n + 1) / 2.', 'return n * (n + 1) / 2;', [(r'^return (n\*\(n\+1\)/2|\(n\*\(n\+1\)\)/2|n\*\(n\+1\)>>1);$', 'return n * (n + 1) / 2;')],
            'The best optimisation is a better algorithm: O(1) beats any number of threads. Output: 8000002000000.', wrong=['return n * n / 2;']),
         M('🔬 Deep dive: the Lone Monk\'s 4,000,000 additions took about 0.0 ms. How?', ['At -O2, GCC recognised the summing loop and replaced it with the closed formula, so the loop never runs', 'The CPU did 4 million additions in a nanosecond', 'The timer is broken', 'Threads helped secretly'], 0,
           'Compilers do induction-variable and "scalar evolution" analysis. Benchmarks must use inputs the compiler cannot precompute, or you measure nothing. (Starting a thread also costs tens of microseconds, which is why tiny jobs do not deserve threads.)')]),
     SK('mutex', 'IV · The Emperor', '👑', 'The Mutex Mob', '4 threads + mutex per add', 'O(n), serialised', 'O(1)', 'The Emperor demands order: every single addition must lock the royal ledger. The answer is correct, but the four monks spend their lives waiting in line.',
        '''long long parallel_sum(long long N) {
    long long total = 0;
    mutex m;
    vector<thread> pool;
    for (int t = 0; t < 4; t++)
        pool.emplace_back([&, t] {
            for (long long i = t + 1; i <= N; i += 4) {
                lock_guard<mutex> lock(m);
                total += i;
            }
        });
    for (auto& th : pool) th.join();
    return total;
}''',
        [MS('Which are true about this council? (Select all that apply.)', ['lock_guard locks in its constructor and unlocks when it goes out of scope (RAII)', 'Only one thread can add at a time, so the work is effectively serial', 'Each lock and unlock costs atomic operations and possibly sleeping threads', 'Mutexes make code faster'], [0, 1, 2],
            'Locks protect correctness; they do not create speed. Lock less often and for less time.'),
         CC('Guard the ledger', 'Take the lock for the rest of this block.',
            'mutex m;\nlong long total = 0;\n\nvoid add(long long x) {\n    @@\n    total += x;\n}\n\nint main() {\n    thread a(add, 5), b(add, 7);\n    a.join();\n    b.join();\n    printf("%lld\\n", total);\n}',
            'Create a lock_guard named lock on the mutex m (one line).', 'lock_guard<mutex> lock(m);',
            [(r'^((std::)?lock_guard<(std::)?mutex>|(std::)?lock_guard|(std::)?scoped_lock|(std::)?unique_lock<(std::)?mutex>) ?lock\(m\);$', 'lock_guard<mutex> lock(m);')],
            'RAII: even if the function throws, the destructor unlocks. Output: 12.', alts=['scoped_lock lock(m);'], wrong=['m.lock();']),
         M('🔬 Deep dive: two threads each lock mutex A then B, and B then A, in opposite orders. What can happen?', ['Deadlock: each holds one lock and waits forever for the other. Fix it by always locking in the same order, or with std::scoped_lock(a, b)', 'Nothing', 'They run faster', 'The OS cancels one lock'], 0,
           'This is the classic deadlock from OS theory (a circular wait). The GATE Abyss covers the four conditions.')]),
     SK('atomic', 'XVI · The Tower', '🗼', 'The Atomic Crowd', '4 threads + atomic fetch_add', 'O(n)', 'O(1)', 'The Tower lets everyone add at once with atomic instructions. No sleeping, but the ledger\'s cache line is yanked from core to core millions of times.',
        '''long long parallel_sum(long long N) {
    atomic<long long> total{0};
    vector<thread> pool;
    for (int t = 0; t < 4; t++)
        pool.emplace_back([&, t] {
            for (long long i = t + 1; i <= N; i += 4) total.fetch_add(i, memory_order_relaxed);
        });
    for (auto& th : pool) th.join();
    return total;
}''',
        [M('Why is the atomic version still slow?', ['Every fetch_add needs exclusive ownership of the same cache line, so it bounces between cores ("cache-line ping-pong")', 'Atomics use the hard disk', 'Atomics are always slower than mutexes', 'The compiler removes them'], 0,
           'Atomics are cheap when uncontended. Shared hot counters are the textbook scalability killer.'),
         CC('Add atomically', 'total is an atomic<long long>.',
            'atomic<long long> total{0};\n\nvoid add(long long x) {\n    @@\n}\n\nint main() {\n    thread a(add, 5), b(add, 7);\n    a.join();\n    b.join();\n    printf("%lld\\n", total.load());\n}',
            'Atomically add x to total (one line: fetch_add, or += on the atomic).', 'total.fetch_add(x);',
            [(r'^total(\.fetch_add\(x(,(std::)?memory_order_\w+)?\)|\+=x);$', 'total.fetch_add(x);')], 'On an atomic, += is also a single atomic read-modify-write. Output: 12.', alts=['total += x;', 'total.fetch_add(x, memory_order_relaxed);'], wrong=['total = total + x;']),
         M('🔬 Deep dive: what does memory_order_relaxed promise?', ['The addition itself is atomic, but there are no ordering guarantees for OTHER memory operations around it, which is fine for a plain counter', 'Nothing at all', 'It makes the code single-threaded', 'It is the strongest ordering'], 0,
           'The default is memory_order_seq_cst (strongest and slowest). Weaker orders are expert territory.')]),
     SK('local', 'XIV · Temperance', '🏺', 'Local Ledgers', 'Per-thread partial sums', 'O(n / threads)', 'O(threads)', 'Temperance gives each monk a private notebook. They add on their own, then write ONE total each at the very end. Almost no sharing at all.',
        '''long long parallel_sum(long long N) {
    vector<long long> part(4, 0);
    vector<thread> pool;
    for (int t = 0; t < 4; t++)
        pool.emplace_back([&, t] {
            long long local = 0;   // lives in a register, not in shared memory
            for (long long i = t + 1; i <= N; i += 4) local += i;
            part[t] = local;
        });
    for (auto& th : pool) th.join();
    return part[0] + part[1] + part[2] + part[3];
}''',
        [M('Why is this the fast council?', ['Threads share nothing while working: each sums privately and writes once, so there is no locking and no cache-line ping-pong', 'It uses fewer additions', 'It skips numbers', 'It locks faster'], 0, 'This is the map-reduce pattern in miniature. std::reduce with an execution policy can do it for you.'),
         CC('Wait for the council', 'Before reading part[], every thread must have finished.',
            'int main() {\n    vector<long long> part(2, 0);\n    vector<thread> pool;\n    for (int t = 0; t < 2; t++)\n        pool.emplace_back([&, t] { part[t] = (t + 1) * 10; });\n    @@\n    printf("%lld\\n", part[0] + part[1]);\n}',
            'Join every thread in pool (one line, range-for).', 'for (auto& th : pool) th.join();', [(r'^for\((auto ?&|thread ?&) ?(\w+):pool\)\2\.join\(\);$', 'for (auto& th : pool) th.join();')],
            'Without join, you would read part[] while threads are still writing (a data race), and destroying a joinable std::thread calls std::terminate. Output: 30.', wrong=['pool[0].join();']),
         M('🔬 Deep dive: what if each thread wrote part[t] += i on EVERY iteration instead of using a local variable?', ['False sharing: part[0..3] sit on the same cache line, so the cores fight over it even though they write different elements', 'It would be faster', 'Nothing changes', 'It would be a data race'], 0,
           'Different variables, same cache line: still ping-pong. Fix it with a local variable (as here) or by padding each slot to 64 bytes (alignas(64)).')]),
     SK('devil', 'XV · The Devil', '😈', 'The Reckless Mob', '4 threads, NO synchronisation', 'O(n)', 'O(1)', 'The Devil whispers: "Why lock at all? Just let everyone add." Fast, simple, and WRONG: updates silently vanish. (volatile forces every add to really load and store memory, which makes the race visible.)',
        '''long long parallel_sum(long long N) {
    volatile long long total = 0;   // NOT atomic: a data race (undefined behaviour)
    vector<thread> pool;
    for (int t = 0; t < 4; t++)
        pool.emplace_back([&, t] {
            for (long long i = t + 1; i <= N; i += 4) total = total + i;
        });
    for (auto& th : pool) th.join();
    return total;
}''',
        [M('How do updates get lost?', ['Two threads read the same old total, each adds its own number, and both write back, so one addition vanishes (read-modify-write interleaving)', 'The CPU forgets numbers', 'Threads skip iterations', 'They do not: the answer is always right'], 0,
           'A data race is undefined behaviour in C++. volatile does NOT make code thread-safe; it only stops the compiler from optimising the accesses away.'),
         CC('Break the curse', 'Make the shared total safe with the smallest change.',
            '@@\n\nint main() {\n    vector<thread> pool;\n    for (int t = 0; t < 4; t++)\n        pool.emplace_back([] { for (int i = 0; i < 100000; i++) total += 1; });\n    for (auto& th : pool) th.join();\n    printf("%lld\\n", total.load());\n}',
            'Declare total as an atomic long long starting at 0 (one line).', 'atomic<long long> total{0};',
            [(r'^(std::)?atomic<long long> ?total(\{0\}|=0|\(0\));$', 'atomic<long long> total{0};')], 'Now every += is one indivisible operation. Output: 400000.', alts=['atomic<long long> total(0);'], wrong=['volatile long long total = 0;', 'long long total = 0;']),
         M('🔬 Deep dive: how do professionals FIND data races?', ['ThreadSanitizer (g++ -fsanitize=thread -g) reports races with both stack traces when they happen', 'By reading the code once', 'Races are always visible', 'With printf'], 0,
           'Races may show up once in a million runs, which is exactly why tools (and designs that share nothing, like Temperance) matter.')],
        cursed='It returns a different WRONG total on most runs: a data race.')],
    [('universe', 'The False-Sharing Realm', 'A clever monk writes his running total into part[t] on EVERY iteration, with the four slots side by side.',
      [M('Which change rules this universe?', ['Pad each slot to its own cache line (struct alignas(64)) or keep the running total in a local variable', 'Use more threads', 'Use a mutex', 'Make part[] global'], 0,
         'False sharing looks innocent in code: different variables, but the hardware moves whole 64-byte lines. This trial\'s Final Boss builds the padding.')]),
     ('sanctum', 'Amdahl\'s Oracle', 'A program is 90% parallel and 10% strictly serial.',
      [M('By Amdahl\'s law, what is the MAXIMUM speedup with infinitely many cores?', ['10×: the serial 10% always remains', '90×', 'Infinite', '9×'], 0,
         'Speedup = 1 / (s + p / N) → 1 / s as N → ∞. Shrinking the serial part matters more than adding cores.')]),
     ('boss', 'FINAL BOSS: The Padded Cells', 'Give each counter its own cache line.',
      [CC('Align to a cache line', 'Declare a struct whose objects always start on (and fill) a 64-byte line.',
          '@@\n\nint main() {\n    Padded slots[4];\n    printf("%zu %zu\\n", sizeof(Padded), alignof(Padded));\n    (void)slots;\n}',
          'Declare struct Padded, aligned to 64 bytes, with one long long v (one line).', 'struct alignas(64) Padded { long long v; };',
          [(r'^struct alignas\(64\) ?padded\{long long v;\};$', 'struct alignas(64) Padded { long long v; };')],
          'sizeof becomes 64 too, because arrays of it must keep every element aligned. (C++17 also offers std::hardware_destructive_interference_size.) Output: 64 64.', wrong=['struct Padded { long long v; };'])])])
