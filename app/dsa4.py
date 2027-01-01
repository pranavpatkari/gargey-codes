"""DSA patterns 31-36: bits, maths, matrices, sorting, strings, designing data structures (5 challenges each)."""
from dsa_kit import PAT, Q

PATTERNS = [
# ------------------------------------------------------------------ 31
PAT('bit', 'Bit manipulation', '💡', 'Maths & bits',
 'Numbers are stored as bits (0s and 1s). Operators like AND (&), OR (|), XOR (^) and shifts (<<, >>) work on all the bits at once, so some problems become one-liners: XOR cancels pairs, n & (n − 1) removes the lowest 1-bit, and a bitmask can stand for a whole set of choices.',
 'A row of light switches: each switch is one bit, and flipping or checking a switch is a single, instant action.',
 ['"appears twice except one", "find the odd one out"', '"power of two", "count 1 bits", "hamming distance"', '"all subsets" of a small set (bitmask)', '"without extra space", "using bits"'],
 [('Bit', 'A single 0 or 1. 13 in binary is 1101.'),
  ('XOR (^)', '1 if the two bits differ. x ^ x = 0 and x ^ 0 = x, so pairs cancel.'),
  ('AND (&)', '1 only if both bits are 1. Used to test or clear bits.'),
  ('Shift (<<, >>)', 'x << 1 doubles x, x >> 1 halves it. 1 << k is a number with only bit k set.'),
  ('Bitmask', 'An integer whose bits say which items are chosen: bit i set = item i chosen.')],
 ['Write the numbers in binary on paper for a tiny example.', 'Pick the operator that does what you need: ^ to cancel, & to test, | to set, >> to walk bits.', 'Loop over bits with x >>= 1, or over masks from 0 to 2ⁿ − 1.'],
 'Usually O(n) or O(number of bits); O(1) extra space.',
 [('XOR / AND / OR', 'a ^ b, a & b, a | b', 'a ^ b, a & b, a | b', 'a ^ b, a & b, a | b'),
  ('Is bit k set?', '(x >> k) & 1', '(x >> k) & 1', '(x >> k) & 1'),
  ('Drop lowest 1-bit', 'x & (x - 1)', 'x & (x - 1)', 'x & (x - 1)'),
  ('Count 1-bits', 'bin(x).count("1")', 'x.toString(2).split("1").length - 1', 'Integer.bitCount(x)'),
  ('2 to the power n', '1 << n', '1 << n', '1 << n')],
 ('''def single(nums):
    x = 0
    for n in nums:
        x ^= n          # pairs cancel: a ^ a = 0
    return x            # what is left appears once''',
  '''function single(nums) {
  let x = 0;
  for (const n of nums) x ^= n;   // pairs cancel
  return x;                       // the lonely one
}''',
  '''static int single(int[] nums) {
    int x = 0;
    for (int n : nums) x ^= n;   // pairs cancel
    return x;                    // the lonely one
}'''),
 ['Operator precedence: in Python and Java, x & 1 == 0 means x & (1 == 0). Always use brackets: (x & 1) == 0.', 'Negative numbers: >> keeps the sign; Java has >>> for an unsigned shift.'],
 [
 Q('bit1', 'The lonely sock', 'Easy',
   'After laundry day every sock in the hostel has a matching pair except one. Each sock has a pattern number.',
   'Every number appears exactly twice except one. Return the one that appears once, using O(1) extra space.',
   ['int[]'], 'int',
   [[[[2, 2, 1]], 1], [[[4, 1, 2, 1, 2]], 4], [[[7]], 7], [[[0, 5, 5]], 0]],
   ['XOR of a number with itself is 0.', 'XOR is order-independent, so all pairs cancel no matter where they are.', 'x = 0; for n: x ^= n; return x.'],
   'XOR every number together. Each pair becomes 0, and 0 XOR the lonely number is the lonely number. No set needed, so the space is O(1).',
   'O(n) time, O(1) space.',
   'def lonely_sock(nums):\n    x = 0\n    for n in nums:\n        x ^= n\n    return x',
   'function lonelySock(nums) {\n  let x = 0;\n  for (const n of nums) x ^= n;\n  return x;\n}',
   'static int lonelySock(int[] nums) {\n    int x = 0;\n    for (int n : nums) x ^= n;\n    return x;\n}'),
 Q('bit2', 'Lights on in every room number', 'Easy',
   'A smart building shows each room number 0..n in binary on LED strips; a 1 is a lit LED. For power planning, list how many LEDs are lit for every room.',
   'Return an array where ans[i] is the number of 1-bits in i, for i = 0..n, in O(n).',
   ['int'], 'int[]',
   [[[2], [0, 1, 1]], [[5], [0, 1, 1, 2, 1, 2]], [[0], [0]], [[8], [0, 1, 1, 2, 1, 2, 2, 3, 1]]],
   ['i >> 1 is i without its last bit, and you already know its count.', 'The last bit is i & 1.', 'ans[i] = ans[i >> 1] + (i & 1).'],
   'Shifting right drops the last bit, giving a smaller number already in the table. Add 1 if the dropped bit was 1. This is tiny DP using bits.',
   'O(n) time, O(n) space.',
   'def lit_leds(n):\n    ans = [0] * (n + 1)\n    for i in range(1, n + 1):\n        ans[i] = ans[i >> 1] + (i & 1)\n    return ans',
   'function litLeds(n) {\n  const ans = new Array(n + 1).fill(0);\n  for (let i = 1; i <= n; i++) ans[i] = ans[i >> 1] + (i & 1);\n  return ans;\n}',
   'static int[] litLeds(int n) {\n    int[] ans = new int[n + 1];\n    for (int i = 1; i <= n; i++) ans[i] = ans[i >> 1] + (i & 1);\n    return ans;\n}'),
 Q('bit3', 'Is it a valid memory block size?', 'Easy',
   'An operating system only hands out memory blocks whose size is a power of two (1, 2, 4, 8 …). Check a requested size.',
   'Return true if n is a power of two (n > 0).',
   ['int'], 'boolean',
   [[[1], True], [[16], True], [[3], False], [[0], False], [[-8], False], [[1024], True]],
   ['A power of two has exactly one 1-bit: 8 = 1000.', 'n & (n − 1) removes the lowest 1-bit. If nothing is left, there was only one.', 'return n > 0 and (n & (n − 1)) == 0.'],
   'Subtracting 1 flips the lowest 1-bit and all zeros after it, so n & (n − 1) clears exactly that bit. A power of two has only that one bit, so the result is 0.',
   'O(1) time and space.',
   'def valid_block(n):\n    return n > 0 and (n & (n - 1)) == 0',
   'function validBlock(n) {\n  return n > 0 && (n & (n - 1)) === 0;\n}',
   'static boolean validBlock(int n) {\n    return n > 0 && (n & (n - 1)) == 0;\n}'),
 Q('bit4', 'How different are two permission sets?', 'Easy',
   'A cloud app stores user permissions as bits in one number (bit 0 = read, bit 1 = write, …). Count how many permissions differ between two users.',
   'Return the number of bit positions where x and y differ (Hamming distance).',
   ['int', 'int'], 'int',
   [[[1, 4], 2], [[3, 1], 1], [[0, 0], 0], [[15, 0], 4], [[255, 128], 7]],
   ['XOR gives 1 exactly where the bits differ.', 'Then count the 1-bits of the XOR.', 'd = x ^ y; while d: count += d & 1; d >>= 1.'],
   'XOR turns "different" into 1 and "same" into 0. Counting the 1s gives the number of differing permissions. You can also count with d &= d − 1, one step per 1-bit.',
   'O(number of bits) time, O(1) space.',
   'def perm_diff(x, y):\n    d = x ^ y\n    count = 0\n    while d:\n        count += d & 1\n        d >>= 1\n    return count',
   'function permDiff(x, y) {\n  let d = x ^ y, count = 0;\n  while (d) { count += d & 1; d >>= 1; }\n  return count;\n}',
   'static int permDiff(int x, int y) {\n    int d = x ^ y, count = 0;\n    while (d != 0) { count += d & 1; d >>= 1; }\n    return count;\n}'),
 Q('bit5', 'Every add-on combination', 'Medium',
   'A phone plan has a few add-ons (IDs in a list). The pricing page needs every combination of add-ons. Use a bitmask: mask bit i = add-on i chosen.',
   'Return all subsets of nums (any order) by looping masks from 0 to 2ⁿ − 1.',
   ['int[]'], 'List<List<Integer>>',
   [[[[1, 2, 3]], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]], [[[9]], [[], [9]]], [[[4, 6]], [[], [4], [6], [4, 6]]]],
   ['n items have 2ⁿ subsets, numbered 0 .. 2ⁿ − 1.', 'For each mask, item i is in the subset if bit i of the mask is 1.', 'for mask in range(1 << n): [nums[i] for i in range(n) if mask >> i & 1].'],
   'Every number from 0 to 2ⁿ − 1 has a different pattern of n bits, so each mask is a different subset. No recursion needed.',
   'O(2ⁿ · n) time.',
   'def addon_combos(nums):\n    n = len(nums)\n    out = []\n    for mask in range(1 << n):\n        out.append([nums[i] for i in range(n) if (mask >> i) & 1])\n    return out',
   'function addonCombos(nums) {\n  const n = nums.length, out = [];\n  for (let mask = 0; mask < (1 << n); mask++) {\n    const s = [];\n    for (let i = 0; i < n; i++) if ((mask >> i) & 1) s.push(nums[i]);\n    out.push(s);\n  }\n  return out;\n}',
   'static List<List<Integer>> addonCombos(int[] nums) {\n    int n = nums.length;\n    List<List<Integer>> out = new ArrayList<>();\n    for (int mask = 0; mask < (1 << n); mask++) {\n        List<Integer> s = new ArrayList<>();\n        for (int i = 0; i < n; i++) if (((mask >> i) & 1) == 1) s.add(nums[i]);\n        out.add(s);\n    }\n    return out;\n}', uo=2),
 ]),
# ------------------------------------------------------------------ 32
PAT('math', 'Maths & number theory', '🔢', 'Maths & bits',
 'A few maths tools appear again and again: GCD (Euclid), primes (sieve), fast power with modulo, and doing arithmetic digit by digit. Knowing them turns "impossible" brute force into a few lines.',
 'Splitting a 12 × 18 wall into the biggest equal square tiles: that is the GCD (6), found by Euclid in a couple of steps, not by trying every tile size.',
 ['"greatest common divisor", "largest equal pieces", "simplify a fraction"', '"count primes", "is prime"', '"a^b mod 10⁹+7", huge powers', '"numbers too big for int", "add digit by digit"'],
 [('GCD', 'Greatest common divisor: biggest number dividing both. gcd(a, b) = gcd(b, a % b).'),
  ('Modulo (%)', 'Remainder after division. Keeps numbers small: (a·b) % m = ((a % m)·(b % m)) % m.'),
  ('Sieve of Eratosthenes', 'Cross out multiples of each prime; what stays uncrossed is prime.'),
  ('Fast power', 'aᵇ by squaring: halve b each step, so only log₂(b) multiplications.'),
  ('Carry', 'In digit-by-digit addition, the 1 moved to the next column when a column sums to 10 or more.')],
 ['Spot which tool the problem needs (GCD, sieve, power, digits).', 'Write the tool once (it is short).', 'Watch for overflow: use modulo, long or BigInt.'],
 'GCD O(log n), sieve O(n log log n), fast power O(log b).',
 [('GCD', 'import math; math.gcd(a, b)', 'const g = (a, b) => b ? g(b, a % b) : a;', 'BigInteger.valueOf(a).gcd(…) or write Euclid'),
  ('Integer division / remainder', 'a // b, a % b', 'Math.floor(a / b), a % b', 'a / b, a % b'),
  ('Built-in modular power', 'pow(a, b, m)', '— (BigInt: a ** b % m is slow)', 'BigInteger.valueOf(a).modPow(…)'),
  ('Big integers', 'Python ints never overflow', 'BigInt(x), 10n', 'long, or BigInteger'),
  ('Digit of a char', 'int(c)', 'Number(c)', "c - '0'")],
 ('''def gcd(a, b):
    while b:
        a, b = b, a % b      # Euclid
    return a

def power(a, b, m):
    res, a = 1, a % m
    while b:
        if b & 1:            # this bit of b is set
            res = res * a % m
        a = a * a % m        # square
        b >>= 1
    return res''',
  '''function gcd(a, b) {
  while (b) [a, b] = [b, a % b];    // Euclid
  return a;
}
function power(a, b, m) {            // BigInt keeps a*a exact
  let res = 1n, x = BigInt(a) % BigInt(m), M = BigInt(m);
  for (; b > 0; b >>= 1) {
    if (b & 1) res = res * x % M;
    x = x * x % M;
  }
  return Number(res);
}''',
  '''static int gcd(int a, int b) {
    while (b != 0) { int t = a % b; a = b; b = t; }   // Euclid
    return a;
}
static int power(long a, long b, int m) {
    long res = 1; a %= m;
    while (b > 0) {
        if ((b & 1) == 1) res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return (int) res;
}'''),
 ['Overflow when multiplying two numbers near 10⁹ in Java int or JS Number: use long / BigInt.', 'Sieve up to n but loop i only while i * i < n.'],
 [
 Q('m1', 'Biggest square tiles for the floor', 'Easy',
   'A contractor wants to cover an a × b metre floor with equal square tiles, no cutting, as few tiles as possible. What side length should the tiles have?',
   'Return gcd(a, b) using Euclid\'s algorithm.',
   ['int', 'int'], 'int',
   [[[12, 18], 6], [[7, 5], 1], [[100, 75], 25], [[9, 9], 9], [[0, 4], 4]],
   ['A tile size must divide both a and b; you want the biggest such number.', 'Euclid: gcd(a, b) = gcd(b, a % b), and gcd(a, 0) = a.', 'while b: a, b = b, a % b; return a.'],
   'Any number dividing a and b also divides a % b, so the problem shrinks quickly to smaller numbers with the same GCD. When b reaches 0, a is the answer.',
   'O(log min(a, b)) time, O(1) space.',
   'def tile_size(a, b):\n    while b:\n        a, b = b, a % b\n    return a',
   'function tileSize(a, b) {\n  while (b) [a, b] = [b, a % b];\n  return a;\n}',
   'static int tileSize(int a, int b) {\n    while (b != 0) { int t = a % b; a = b; b = t; }\n    return a;\n}'),
 Q('m2', 'Prime-numbered lockers', 'Medium',
   'A gym gives a free month to members whose locker number is prime. Lockers are numbered below n. How many lockers win?',
   'Return the number of primes strictly less than n, using the sieve of Eratosthenes.',
   ['int'], 'int',
   [[[10], 4], [[0], 0], [[2], 0], [[3], 1], [[100], 25], [[1000], 168]],
   ['Start assuming every number ≥ 2 is prime.', 'For each prime p, cross out p·p, p·p + p, … (smaller multiples were crossed earlier).', 'Only p with p·p < n need to cross anything. Count what stays.'],
   'Every composite number has a prime factor ≤ its square root, so crossing out multiples of small primes removes all composites. Starting at p·p avoids repeating work.',
   'O(n log log n) time, O(n) space.',
   'def prime_lockers(n):\n    if n < 3:\n        return 0\n    is_p = [True] * n\n    is_p[0] = is_p[1] = False\n    p = 2\n    while p * p < n:\n        if is_p[p]:\n            for m in range(p * p, n, p):\n                is_p[m] = False\n        p += 1\n    return sum(is_p)',
   'function primeLockers(n) {\n  if (n < 3) return 0;\n  const isP = new Array(n).fill(true);\n  isP[0] = isP[1] = false;\n  for (let p = 2; p * p < n; p++)\n    if (isP[p]) for (let m = p * p; m < n; m += p) isP[m] = false;\n  return isP.filter(Boolean).length;\n}',
   'static int primeLockers(int n) {\n    if (n < 3) return 0;\n    boolean[] comp = new boolean[n];\n    int count = 0;\n    for (int p = 2; p < n; p++) {\n        if (comp[p]) continue;\n        count++;\n        for (long m = (long) p * p; m < n; m += p) comp[(int) m] = true;\n    }\n    return count;\n}'),
 Q('m3', 'Viral growth modulo a big prime', 'Medium',
   'A meme is shared: every day each share makes a new shares. After b days there are a^b shares, a gigantic number, so the analytics page shows it modulo 1,000,000,007.',
   'Return a^b mod 1,000,000,007 using fast power (b can be up to 10⁹).',
   ['int', 'int'], 'int',
   [[[2, 10], 1024], [[3, 0], 1], [[2, 1000000000], 140625001], [[10, 9], 1000000000], [[123456789, 987654321], 652541198]],
   ['Multiplying b times is too slow. Square instead: a⁸ = ((a²)²)².', 'Walk the bits of b: when a bit is 1, multiply the result by the current square.', 'Take % MOD after every multiplication (use long / BigInt).'],
   'Each step halves b and squares a, so only about 30 steps are needed for b = 10⁹. Taking the remainder after every multiplication keeps the numbers small.',
   'O(log b) time, O(1) space.',
   'def viral_growth(a, b):\n    MOD = 1_000_000_007\n    res, a = 1, a % MOD\n    while b:\n        if b & 1:\n            res = res * a % MOD\n        a = a * a % MOD\n        b >>= 1\n    return res',
   'function viralGrowth(a, b) {\n  const MOD = 1000000007n;\n  let res = 1n, x = BigInt(a) % MOD;\n  while (b > 0) {\n    if (b % 2 === 1) res = res * x % MOD;\n    x = x * x % MOD;\n    b = Math.floor(b / 2);\n  }\n  return Number(res);\n}',
   'static int viralGrowth(int a, int b) {\n    final long MOD = 1_000_000_007L;\n    long res = 1, x = a % MOD;\n    while (b > 0) {\n        if ((b & 1) == 1) res = res * x % MOD;\n        x = x * x % MOD;\n        b >>= 1;\n    }\n    return (int) res;\n}'),
 Q('m4', 'Palindrome vehicle number', 'Easy',
   'An RTO auctions "fancy" number plates. A number is fancy if it reads the same backwards (like 12321). Check it without turning the number into a string.',
   'Return true if the integer x is a palindrome (negative numbers are not).',
   ['int'], 'boolean',
   [[[121], True], [[-121], False], [[10], False], [[0], True], [[12321], True], [[1221], True]],
   ['Build the reverse of the number digit by digit: rev = rev * 10 + x % 10.', 'You only need to reverse HALF: stop when the reversed half is ≥ what is left.', 'Numbers ending in 0 (except 0) are never palindromes.'],
   'Take digits off the end of x and push them onto rev. When rev catches up with x, compare: equal (even length) or equal after dropping rev\'s middle digit (odd length).',
   'O(number of digits) time, O(1) space.',
   'def fancy_plate(x):\n    if x < 0 or (x % 10 == 0 and x != 0):\n        return False\n    rev = 0\n    while x > rev:\n        rev = rev * 10 + x % 10\n        x //= 10\n    return x == rev or x == rev // 10',
   'function fancyPlate(x) {\n  if (x < 0 || (x % 10 === 0 && x !== 0)) return false;\n  let rev = 0;\n  while (x > rev) {\n    rev = rev * 10 + x % 10;\n    x = Math.floor(x / 10);\n  }\n  return x === rev || x === Math.floor(rev / 10);\n}',
   'static boolean fancyPlate(int x) {\n    if (x < 0 || (x % 10 == 0 && x != 0)) return false;\n    int rev = 0;\n    while (x > rev) {\n        rev = rev * 10 + x % 10;\n        x /= 10;\n    }\n    return x == rev || x == rev / 10;\n}'),
 Q('m5', 'Add two huge bank balances', 'Easy',
   'A bank stores balances as digit strings because they can be longer than any integer type. Add two balances the way you learnt in school.',
   'Given two non-negative integers as strings, return their sum as a string without converting them to numbers.',
   ['String', 'String'], 'String',
   [[['11', '123'], '134'], [['456', '77'], '533'], [['0', '0'], '0'], [['999', '1'], '1000'], [['12345678901234567890', '98765432109876543210'], '111111111011111111100']],
   ['Add from the last digit, like column addition in school.', 'Keep a carry; a column total is digit_a + digit_b + carry.', 'Write total % 10, carry = total // 10. At the end, add a leftover carry and reverse.'],
   'Two pointers walk both strings from the right. Each column produces one digit and maybe a carry for the next column. Building backwards and reversing at the end avoids inserting at the front.',
   'O(max(n, m)) time and space.',
   'def add_balances(a, b):\n    i, j, carry = len(a) - 1, len(b) - 1, 0\n    out = []\n    while i >= 0 or j >= 0 or carry:\n        total = carry\n        if i >= 0:\n            total += int(a[i]); i -= 1\n        if j >= 0:\n            total += int(b[j]); j -= 1\n        out.append(str(total % 10))\n        carry = total // 10\n    return "".join(reversed(out))',
   'function addBalances(a, b) {\n  let i = a.length - 1, j = b.length - 1, carry = 0, out = [];\n  while (i >= 0 || j >= 0 || carry) {\n    let total = carry;\n    if (i >= 0) total += Number(a[i--]);\n    if (j >= 0) total += Number(b[j--]);\n    out.push(total % 10);\n    carry = Math.floor(total / 10);\n  }\n  return out.reverse().join("");\n}',
   'static String addBalances(String a, String b) {\n    int i = a.length() - 1, j = b.length() - 1, carry = 0;\n    StringBuilder out = new StringBuilder();\n    while (i >= 0 || j >= 0 || carry > 0) {\n        int total = carry;\n        if (i >= 0) total += a.charAt(i--) - \'0\';\n        if (j >= 0) total += b.charAt(j--) - \'0\';\n        out.append(total % 10);\n        carry = total / 10;\n    }\n    return out.reverse().toString();\n}'),
 ]),
# ------------------------------------------------------------------ 33
PAT('mx', 'Matrix traversal', '▦', 'Arrays & strings',
 'A 2D grid is an array of rows. Many questions are about walking it in a special order (spiral, diagonal), transforming it in place (rotate, mark rows), or using its sorted order. Keep clear names for row (r) and column (c) and for the four boundaries.',
 'Reading a cinema seat chart: you can go row by row, column by column, or around the edges like a security guard.',
 ['"matrix", "grid", "2D array", "image"', '"spiral", "rotate 90°", "transpose"', '"set the whole row and column"', '"rows and columns are sorted"'],
 [('m[r][c]', 'Row r, column c. Rows go down, columns go across.'),
  ('Transpose', 'Swap m[r][c] with m[c][r]: rows become columns.'),
  ('Boundaries', 'top, bottom, left, right: the edges of the part not yet visited.'),
  ('In place', 'Change the given grid without making a second grid.'),
  ('Staircase search', 'Start at the top-right corner; go left if too big, down if too small.')],
 ['Write R = rows, C = cols.', 'Decide the visiting order or the transformation.', 'Move boundaries / indexes carefully and stop when they cross.'],
 'O(R × C) time; O(1) extra space for in-place tricks.',
 [('Rows / cols', 'R, C = len(m), len(m[0])', 'const R = m.length, C = m[0].length;', 'int R = m.length, C = m[0].length;'),
  ('Swap two cells', 'm[a][b], m[b][a] = m[b][a], m[a][b]', '[m[a][b], m[b][a]] = [m[b][a], m[a][b]];', 'int t = m[a][b]; m[a][b] = m[b][a]; m[b][a] = t;'),
  ('Reverse a row', 'row.reverse()', 'row.reverse();', 'for (int l = 0, r = n - 1; l < r; l++, r--) { swap }'),
  ('Column as a list', '[row[c] for row in m]', 'm.map(row => row[c])', 'loop over rows')],
 ('''def spiral(m):
    out = []
    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1): out.append(m[top][c])
        top += 1
        for r in range(top, bottom + 1): out.append(m[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1): out.append(m[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1): out.append(m[r][left])
            left += 1
    return out''',
  '''function spiral(m) {
  const out = [];
  let top = 0, bottom = m.length - 1, left = 0, right = m[0].length - 1;
  while (top <= bottom && left <= right) {
    for (let c = left; c <= right; c++) out.push(m[top][c]);
    top++;
    for (let r = top; r <= bottom; r++) out.push(m[r][right]);
    right--;
    if (top <= bottom) { for (let c = right; c >= left; c--) out.push(m[bottom][c]); bottom--; }
    if (left <= right) { for (let r = bottom; r >= top; r--) out.push(m[r][left]); left++; }
  }
  return out;
}''',
  '''static List<Integer> spiral(int[][] m) {
    List<Integer> out = new ArrayList<>();
    int top = 0, bottom = m.length - 1, left = 0, right = m[0].length - 1;
    while (top <= bottom && left <= right) {
        for (int c = left; c <= right; c++) out.add(m[top][c]);
        top++;
        for (int r = top; r <= bottom; r++) out.add(m[r][right]);
        right--;
        if (top <= bottom) { for (int c = right; c >= left; c--) out.add(m[bottom][c]); bottom--; }
        if (left <= right) { for (int r = bottom; r >= top; r--) out.add(m[r][left]); left++; }
    }
    return out;
}'''),
 ['Mixing up r and c (m[c][r]) on non-square grids.', 'In spiral, forgetting the top <= bottom / left <= right checks before the last two sides.'],
 [
 Q('mx1', 'Security guard\'s spiral round', 'Medium',
   'A guard checks a hall of seats starting at the top-left corner, walking clockwise around the edge, then the next ring inside, until every seat is checked.',
   'Return all elements of the matrix in spiral order.',
   ['int[][]'], 'List<Integer>',
   [[[[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [1, 2, 3, 6, 9, 8, 7, 4, 5]], [[[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]], [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]], [[[[7]]], [7]], [[[[1], [2], [3]]], [1, 2, 3]]],
   ['Keep four boundaries: top, bottom, left, right.', 'Walk the top row, right column, bottom row (backwards) and left column (upwards), shrinking a boundary after each.', 'Check top <= bottom and left <= right before the last two walks, or single rows/columns get repeated.'],
   'Each pass around the ring visits its four sides and moves the boundaries inward. The extra checks matter when only one row or one column is left.',
   'O(R × C) time, O(1) extra space.',
   'def guard_round(m):\n    out = []\n    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1\n    while top <= bottom and left <= right:\n        for c in range(left, right + 1):\n            out.append(m[top][c])\n        top += 1\n        for r in range(top, bottom + 1):\n            out.append(m[r][right])\n        right -= 1\n        if top <= bottom:\n            for c in range(right, left - 1, -1):\n                out.append(m[bottom][c])\n            bottom -= 1\n        if left <= right:\n            for r in range(bottom, top - 1, -1):\n                out.append(m[r][left])\n            left += 1\n    return out',
   'function guardRound(m) {\n  const out = [];\n  let top = 0, bottom = m.length - 1, left = 0, right = m[0].length - 1;\n  while (top <= bottom && left <= right) {\n    for (let c = left; c <= right; c++) out.push(m[top][c]);\n    top++;\n    for (let r = top; r <= bottom; r++) out.push(m[r][right]);\n    right--;\n    if (top <= bottom) { for (let c = right; c >= left; c--) out.push(m[bottom][c]); bottom--; }\n    if (left <= right) { for (let r = bottom; r >= top; r--) out.push(m[r][left]); left++; }\n  }\n  return out;\n}',
   'static List<Integer> guardRound(int[][] m) {\n    List<Integer> out = new ArrayList<>();\n    int top = 0, bottom = m.length - 1, left = 0, right = m[0].length - 1;\n    while (top <= bottom && left <= right) {\n        for (int c = left; c <= right; c++) out.add(m[top][c]);\n        top++;\n        for (int r = top; r <= bottom; r++) out.add(m[r][right]);\n        right--;\n        if (top <= bottom) { for (int c = right; c >= left; c--) out.add(m[bottom][c]); bottom--; }\n        if (left <= right) { for (int r = bottom; r >= top; r--) out.add(m[r][left]); left++; }\n    }\n    return out;\n}'),
 Q('mx2', 'Rotate the photo', 'Medium',
   'A photo editor stores a square image as a grid of pixel values. The "rotate right" button must turn it 90° clockwise in place.',
   'Rotate the n × n matrix 90° clockwise in place and return it.',
   ['int[][]'], 'int[][]',
   [[[[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]], [[[[1, 2], [3, 4]]], [[3, 1], [4, 2]]], [[[[5]]], [[5]]]],
   ['A 90° clockwise turn = transpose, then reverse every row.', 'Transpose: swap m[r][c] with m[c][r] for c > r only (otherwise you swap twice).', 'Then reverse each row.'],
   'Transposing flips the image over its main diagonal; reversing rows then mirrors it left-right. Together that is exactly a quarter turn clockwise, done in place.',
   'O(n²) time, O(1) space.',
   'def rotate_photo(m):\n    n = len(m)\n    for r in range(n):\n        for c in range(r + 1, n):\n            m[r][c], m[c][r] = m[c][r], m[r][c]\n    for row in m:\n        row.reverse()\n    return m',
   'function rotatePhoto(m) {\n  const n = m.length;\n  for (let r = 0; r < n; r++)\n    for (let c = r + 1; c < n; c++) [m[r][c], m[c][r]] = [m[c][r], m[r][c]];\n  for (const row of m) row.reverse();\n  return m;\n}',
   'static int[][] rotatePhoto(int[][] m) {\n    int n = m.length;\n    for (int r = 0; r < n; r++)\n        for (int c = r + 1; c < n; c++) { int t = m[r][c]; m[r][c] = m[c][r]; m[c][r] = t; }\n    for (int[] row : m)\n        for (int l = 0, r = n - 1; l < r; l++, r--) { int t = row[l]; row[l] = row[r]; row[r] = t; }\n    return m;\n}'),
 Q('mx3', 'A faulty sensor blanks its row and column', 'Medium',
   'In a factory sensor grid, a reading of 0 means a sensor failed, which makes every reading in its row and column unreliable. Set them all to 0.',
   'If an element is 0, set its whole row and column to 0. Return the matrix.',
   ['int[][]'], 'int[][]',
   [[[[[1, 1, 1], [1, 0, 1], [1, 1, 1]]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]]], [[[[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]], [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]], [[[[1, 2], [3, 4]]], [[1, 2], [3, 4]]]],
   ['Do not zero cells while scanning, or new zeros will spread further.', 'First pass: remember which rows and which columns contain a 0.', 'Second pass: a cell becomes 0 if its row or its column was marked.'],
   'Separating "find" from "change" stops fresh zeros from triggering more zeros. Two sets of indexes are enough. (A trick with the first row and column gets this to O(1) space.)',
   'O(R × C) time, O(R + C) space.',
   'def blank_faulty(m):\n    rows, cols = set(), set()\n    for r in range(len(m)):\n        for c in range(len(m[0])):\n            if m[r][c] == 0:\n                rows.add(r)\n                cols.add(c)\n    for r in range(len(m)):\n        for c in range(len(m[0])):\n            if r in rows or c in cols:\n                m[r][c] = 0\n    return m',
   'function blankFaulty(m) {\n  const rows = new Set(), cols = new Set();\n  m.forEach((row, r) => row.forEach((v, c) => { if (v === 0) { rows.add(r); cols.add(c); } }));\n  m.forEach((row, r) => row.forEach((_, c) => { if (rows.has(r) || cols.has(c)) row[c] = 0; }));\n  return m;\n}',
   'static int[][] blankFaulty(int[][] m) {\n    boolean[] rows = new boolean[m.length], cols = new boolean[m[0].length];\n    for (int r = 0; r < m.length; r++)\n        for (int c = 0; c < m[0].length; c++)\n            if (m[r][c] == 0) { rows[r] = true; cols[c] = true; }\n    for (int r = 0; r < m.length; r++)\n        for (int c = 0; c < m[0].length; c++)\n            if (rows[r] || cols[c]) m[r][c] = 0;\n    return m;\n}'),
 Q('mx4', 'Find a price in the sorted price board', 'Medium',
   'A mall\'s price board is a grid where every row is sorted left to right and every column is sorted top to bottom. Is a given price on the board?',
   'Return true if target is in the matrix (rows and columns sorted ascending), in O(R + C).',
   ['int[][]', 'int'], 'boolean',
   [[[[[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]], 5], True], [[[[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]], 15], False], [[[[1]], 1], True], [[[[1, 3]], 2], False]],
   ['Start at the TOP-RIGHT corner: left is smaller, down is bigger.', 'Too big → move left (this whole column is too big). Too small → move down (this whole row is too small).', 'r = 0, c = C − 1; while inside: compare and move.'],
   'From the top-right, every comparison removes a whole row or a whole column, like a staircase walk. At most R + C moves.',
   'O(R + C) time, O(1) space.',
   'def on_board(m, target):\n    r, c = 0, len(m[0]) - 1\n    while r < len(m) and c >= 0:\n        if m[r][c] == target:\n            return True\n        if m[r][c] > target:\n            c -= 1\n        else:\n            r += 1\n    return False',
   'function onBoard(m, target) {\n  let r = 0, c = m[0].length - 1;\n  while (r < m.length && c >= 0) {\n    if (m[r][c] === target) return true;\n    if (m[r][c] > target) c--;\n    else r++;\n  }\n  return false;\n}',
   'static boolean onBoard(int[][] m, int target) {\n    int r = 0, c = m[0].length - 1;\n    while (r < m.length && c >= 0) {\n        if (m[r][c] == target) return true;\n        if (m[r][c] > target) c--;\n        else r++;\n    }\n    return false;\n}'),
 Q('mx5', 'Check the Sudoku entry', 'Medium',
   'A puzzle app checks a user\'s partially filled Sudoku: no digit may repeat in any row, any column, or any of the nine 3 × 3 boxes ("." means empty).',
   'Each of the 9 rows is a 9-character string. Return true if the filled cells are valid.',
   ['String[]'], 'boolean',
   [[[['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79']], True],
    [[['83..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79']], False],
    [[['.........', '.........', '.........', '.........', '.........', '.........', '.........', '.........', '.........']], True],
    [[['1........', '.1.......', '.........', '.........', '.........', '.........', '.........', '.........', '.........']], False]],
   ['Keep a "seen" set for every row, every column and every box.', 'The box of cell (r, c) is (r // 3) * 3 + c // 3.', 'For each digit: if it is already in its row, column or box set → False; else add it to all three.'],
   'One pass over the 81 cells with 27 sets. The box formula turns (r, c) into a box number 0..8, so the three rules are checked the same way.',
   'O(81) time and space, i.e. O(1).',
   'def sudoku_ok(board):\n    rows = [set() for _ in range(9)]\n    cols = [set() for _ in range(9)]\n    boxes = [set() for _ in range(9)]\n    for r in range(9):\n        for c in range(9):\n            d = board[r][c]\n            if d == ".":\n                continue\n            b = (r // 3) * 3 + c // 3\n            if d in rows[r] or d in cols[c] or d in boxes[b]:\n                return False\n            rows[r].add(d)\n            cols[c].add(d)\n            boxes[b].add(d)\n    return True',
   'function sudokuOk(board) {\n  const seen = new Set();\n  for (let r = 0; r < 9; r++)\n    for (let c = 0; c < 9; c++) {\n      const d = board[r][c];\n      if (d === ".") continue;\n      const keys = [`r${r}:${d}`, `c${c}:${d}`, `b${Math.floor(r / 3) * 3 + Math.floor(c / 3)}:${d}`];\n      if (keys.some(k => seen.has(k))) return false;\n      keys.forEach(k => seen.add(k));\n    }\n  return true;\n}',
   'static boolean sudokuOk(String[] board) {\n    boolean[][] rows = new boolean[9][10], cols = new boolean[9][10], boxes = new boolean[9][10];\n    for (int r = 0; r < 9; r++)\n        for (int c = 0; c < 9; c++) {\n            char ch = board[r].charAt(c);\n            if (ch == \'.\') continue;\n            int d = ch - \'0\', b = (r / 3) * 3 + c / 3;\n            if (rows[r][d] || cols[c][d] || boxes[b][d]) return false;\n            rows[r][d] = cols[c][d] = boxes[b][d] = true;\n        }\n    return true;\n}'),
 ]),
# ------------------------------------------------------------------ 34
PAT('srt', 'Sorting algorithms', '📶', 'Searching',
 'Built-in sort is fine most of the time, but interviews check that you know HOW sorting works (merge sort: split, sort halves, merge) and how to sort by your own rule (a comparator). Merge sort\'s merge step also solves other problems, like counting inversions.',
 'Sorting a pile of answer sheets with a friend: each sorts half, then you merge the two sorted piles by always taking the smaller top sheet.',
 ['"sort without built-in sort", "implement merge sort"', '"merge two sorted arrays"', '"arrange by a custom rule", "largest number"', '"how many pairs are out of order" (inversions)'],
 [('Merge sort', 'Split in half, sort each half (recursively), merge. Always O(n log n), stable.'),
  ('Merge', 'Combine two sorted lists by repeatedly taking the smaller front item.'),
  ('Comparator', 'A function telling which of two items comes first; returns negative, zero or positive.'),
  ('Stable sort', 'Equal items keep their original order.'),
  ('Inversion', 'A pair i < j with a[i] > a[j]: a measure of how unsorted a list is.')],
 ['Divide: split the array in the middle.', 'Conquer: sort both halves with the same function.', 'Combine: merge the two sorted halves with two pointers.'],
 'O(n log n) time, O(n) extra space for merge sort.',
 [('Sort with a key', 'a.sort(key=lambda x: (x[1], x[0]))', 'a.sort((x, y) => x[1] - y[1] || x[0] - y[0]);', 'a.sort(Comparator.comparingInt(x -> x[1]));'),
  ('Compare function', 'from functools import cmp_to_key\na.sort(key=cmp_to_key(cmp))', 'a.sort(cmp);', 'Collections.sort(list, cmp);'),
  ('Split in half', 'mid = len(a) // 2; a[:mid], a[mid:]', 'a.slice(0, mid), a.slice(mid)', 'Arrays.copyOfRange(a, 0, mid)'),
  ('Append the rest', 'out += a[i:] + b[j:]', 'out.push(...a.slice(i), ...b.slice(j));', 'while (i < a.length) out[k++] = a[i++];')],
 ('''def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):     # merge
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]''',
  '''function mergeSort(a) {
  if (a.length <= 1) return a;
  const mid = a.length >> 1;
  const left = mergeSort(a.slice(0, mid)), right = mergeSort(a.slice(mid));
  const out = [];
  let i = 0, j = 0;
  while (i < left.length && j < right.length)          // merge
    out.push(left[i] <= right[j] ? left[i++] : right[j++]);
  return out.concat(left.slice(i), right.slice(j));
}''',
  '''static int[] mergeSort(int[] a) {
    if (a.length <= 1) return a;
    int mid = a.length / 2;
    int[] left = mergeSort(Arrays.copyOfRange(a, 0, mid)), right = mergeSort(Arrays.copyOfRange(a, mid, a.length));
    int[] out = new int[a.length];
    int i = 0, j = 0, k = 0;
    while (i < left.length && j < right.length)        // merge
        out[k++] = left[i] <= right[j] ? left[i++] : right[j++];
    while (i < left.length) out[k++] = left[i++];
    while (j < right.length) out[k++] = right[j++];
    return out;
}'''),
 ['Forgetting to copy the leftovers after the merge loop.', 'Comparator overflow in Java: a - b can overflow for big values; use Integer.compare(a, b).'],
 [
 Q('srt1', 'Sort the marks without sort()', 'Medium',
   'Your university\'s old result system has no sort function. Write merge sort to arrange students\' marks in increasing order.',
   'Return the array sorted ascending using merge sort.',
   ['int[]'], 'int[]',
   [[[[5, 2, 3, 1]], [1, 2, 3, 5]], [[[5, 1, 1, 2, 0, 0]], [0, 0, 1, 1, 2, 5]], [[[]], []], [[[3]], [3]], [[[-2, 7, -5, 7]], [-5, -2, 7, 7]]],
   ['A list of 0 or 1 items is already sorted (base case).', 'Sort the left half and the right half with the same function.', 'Merge: compare the fronts, take the smaller, then add whatever is left.'],
   'The list is halved about log n times, and each level of halving does O(n) merging work. That gives O(n log n) for any input, unlike quicksort\'s worst case.',
   'O(n log n) time, O(n) space.',
   'def sort_marks(a):\n    if len(a) <= 1:\n        return a\n    mid = len(a) // 2\n    left, right = sort_marks(a[:mid]), sort_marks(a[mid:])\n    out, i, j = [], 0, 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]:\n            out.append(left[i]); i += 1\n        else:\n            out.append(right[j]); j += 1\n    return out + left[i:] + right[j:]',
   'function sortMarks(a) {\n  if (a.length <= 1) return a;\n  const mid = a.length >> 1;\n  const left = sortMarks(a.slice(0, mid)), right = sortMarks(a.slice(mid));\n  const out = [];\n  let i = 0, j = 0;\n  while (i < left.length && j < right.length) out.push(left[i] <= right[j] ? left[i++] : right[j++]);\n  return out.concat(left.slice(i), right.slice(j));\n}',
   'static int[] sortMarks(int[] a) {\n    if (a.length <= 1) return a;\n    int mid = a.length / 2;\n    int[] left = sortMarks(Arrays.copyOfRange(a, 0, mid)), right = sortMarks(Arrays.copyOfRange(a, mid, a.length));\n    int[] out = new int[a.length];\n    int i = 0, j = 0, k = 0;\n    while (i < left.length && j < right.length) out[k++] = left[i] <= right[j] ? left[i++] : right[j++];\n    while (i < left.length) out[k++] = left[i++];\n    while (j < right.length) out[k++] = right[j++];\n    return out;\n}'),
 Q('srt2', 'Merge two sorted waitlists', 'Easy',
   'Two branches of a clinic each keep a waitlist sorted by token number. Head office wants one combined sorted list.',
   'Merge two sorted arrays into one sorted array.',
   ['int[]', 'int[]'], 'int[]',
   [[[[1, 2, 3], [2, 5, 6]], [1, 2, 2, 3, 5, 6]], [[[1], []], [1]], [[[], []], []], [[[4, 8], [1, 2, 9]], [1, 2, 4, 8, 9]]],
   ['Two pointers, one at the front of each list.', 'Take the smaller front item each time.', 'When one list runs out, copy the rest of the other.'],
   'This is exactly merge sort\'s merge step. Every item is moved once, so it is linear.',
   'O(n + m) time, O(n + m) space.',
   'def merge_waitlists(a, b):\n    out, i, j = [], 0, 0\n    while i < len(a) and j < len(b):\n        if a[i] <= b[j]:\n            out.append(a[i]); i += 1\n        else:\n            out.append(b[j]); j += 1\n    return out + a[i:] + b[j:]',
   'function mergeWaitlists(a, b) {\n  const out = [];\n  let i = 0, j = 0;\n  while (i < a.length && j < b.length) out.push(a[i] <= b[j] ? a[i++] : b[j++]);\n  return out.concat(a.slice(i), b.slice(j));\n}',
   'static int[] mergeWaitlists(int[] a, int[] b) {\n    int[] out = new int[a.length + b.length];\n    int i = 0, j = 0, k = 0;\n    while (i < a.length && j < b.length) out[k++] = a[i] <= b[j] ? a[i++] : b[j++];\n    while (i < a.length) out[k++] = a[i++];\n    while (j < b.length) out[k++] = b[j++];\n    return out;\n}'),
 Q('srt3', 'Biggest number from the lucky draw', 'Medium',
   'In a lucky draw, you get number cards and can arrange them side by side to form one big number. Arrange them to make the largest number possible.',
   'Return the largest number (as a string) formed by concatenating the integers in some order. No leading zeros ("0" for all zeros).',
   ['int[]'], 'String',
   [[[[10, 2]], '210'], [[[3, 30, 34, 5, 9]], '9534330'], [[[0, 0]], '0'], [[[1]], '1'], [[[121, 12]], '12121']],
   ['Plain numeric or alphabetical sorting fails (3 vs 30).', 'Custom rule: a goes before b if a + b > b + a as strings ("3"+"30" = "330" > "303").', 'Sort with that comparator, join, and return "0" if the first is "0".'],
   'Comparing the two possible joins decides the order of any pair directly. That rule is consistent, so sorting with it gives the best overall order.',
   'O(n log n · k) time for numbers of k digits.',
   'from functools import cmp_to_key\ndef biggest_number(nums):\n    s = [str(x) for x in nums]\n    s.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else (1 if a + b < b + a else 0)))\n    out = "".join(s)\n    return "0" if out[0] == "0" else out',
   'function biggestNumber(nums) {\n  const s = nums.map(String).sort((a, b) => (b + a).localeCompare(a + b));\n  const out = s.join("");\n  return out[0] === "0" ? "0" : out;\n}',
   'static String biggestNumber(int[] nums) {\n    String[] s = new String[nums.length];\n    for (int i = 0; i < nums.length; i++) s[i] = String.valueOf(nums[i]);\n    Arrays.sort(s, (a, b) -> (b + a).compareTo(a + b));\n    String out = String.join("", s);\n    return out.charAt(0) == \'0\' ? "0" : out;\n}'),
 Q('srt4', 'Arrange shelves by brand priority', 'Easy',
   'A supermarket arranges products by a brand priority list: products of the first brand first, then the second brand, and so on. Products of brands not on the list go at the end in increasing order.',
   'Sort arr1 so that elements follow the order of arr2 (distinct), and the rest come after in ascending order.',
   ['int[]', 'int[]'], 'int[]',
   [[[[2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]], [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]], [[[28, 6, 22, 8, 44, 17], [22, 28, 8, 6]], [22, 28, 8, 6, 17, 44]], [[[5, 4], []], [4, 5]]],
   ['Give every brand on the list its rank: rank[arr2[i]] = i.', 'Sort by a key: (rank, value) for listed brands; brands not listed get a rank after all of them.', 'key = (rank.get(x, len(arr2)), x).'],
   'A sort key that is a pair sorts by the first item, then by the second. Unlisted items share one big rank, so among themselves they are ordered by value.',
   'O(n log n) time, O(m) space.',
   'def brand_order(arr1, arr2):\n    rank = {x: i for i, x in enumerate(arr2)}\n    return sorted(arr1, key=lambda x: (rank.get(x, len(arr2)), x))',
   'function brandOrder(arr1, arr2) {\n  const rank = new Map(arr2.map((x, i) => [x, i]));\n  const r = x => rank.has(x) ? rank.get(x) : arr2.length;\n  return [...arr1].sort((a, b) => r(a) - r(b) || a - b);\n}',
   'static int[] brandOrder(int[] arr1, int[] arr2) {\n    Map<Integer, Integer> rank = new HashMap<>();\n    for (int i = 0; i < arr2.length; i++) rank.put(arr2[i], i);\n    return Arrays.stream(arr1).boxed()\n        .sorted(Comparator.<Integer>comparingInt(x -> rank.getOrDefault(x, arr2.length)).thenComparingInt(x -> x))\n        .mapToInt(Integer::intValue).toArray();\n}'),
 Q('srt5', 'How unfair is the leaderboard?', 'Hard',
   'A game\'s leaderboard should list players by rank, but a bug shuffled it. Measure the damage: count the pairs of players that appear in the wrong order.',
   'Return the number of inversions: pairs i < j with a[i] > a[j]. Must be O(n log n).',
   ['int[]'], 'long',
   [[[[2, 4, 1, 3, 5]], 3], [[[1, 2, 3]], 0], [[[3, 2, 1]], 3], [[[5, 4, 3, 2, 1]], 10], [[[1, 20, 6, 4, 5]], 5]],
   ['Merge sort, and count while merging.', 'When you take an item from the RIGHT half, it is smaller than every item still waiting in the left half.', 'So add (len(left) − i) at that moment.'],
   'Inside one half, inversions are counted by the recursive calls. Across the two halves, the merge sees them: every left item still waiting when a right item is taken forms an inversion with it.',
   'O(n log n) time, O(n) space.',
   'def unfair_pairs(a):\n    def sort(a):\n        if len(a) <= 1:\n            return a, 0\n        mid = len(a) // 2\n        left, x = sort(a[:mid])\n        right, y = sort(a[mid:])\n        out, i, j, inv = [], 0, 0, x + y\n        while i < len(left) and j < len(right):\n            if left[i] <= right[j]:\n                out.append(left[i]); i += 1\n            else:\n                out.append(right[j]); j += 1\n                inv += len(left) - i\n        return out + left[i:] + right[j:], inv\n    return sort(a)[1]',
   'function unfairPairs(a) {\n  const sort = a => {\n    if (a.length <= 1) return [a, 0];\n    const mid = a.length >> 1;\n    const [left, x] = sort(a.slice(0, mid)), [right, y] = sort(a.slice(mid));\n    const out = [];\n    let i = 0, j = 0, inv = x + y;\n    while (i < left.length && j < right.length) {\n      if (left[i] <= right[j]) out.push(left[i++]);\n      else { out.push(right[j++]); inv += left.length - i; }\n    }\n    return [out.concat(left.slice(i), right.slice(j)), inv];\n  };\n  return sort(a)[1];\n}',
   'static long unfairPairs(int[] a) {\n    return count(a.clone(), 0, a.length);\n}\nstatic long count(int[] a, int lo, int hi) {\n    if (hi - lo <= 1) return 0;\n    int mid = (lo + hi) / 2;\n    long inv = count(a, lo, mid) + count(a, mid, hi);\n    int[] out = new int[hi - lo];\n    int i = lo, j = mid, k = 0;\n    while (i < mid && j < hi) {\n        if (a[i] <= a[j]) out[k++] = a[i++];\n        else { out[k++] = a[j++]; inv += mid - i; }\n    }\n    while (i < mid) out[k++] = a[i++];\n    while (j < hi) out[k++] = a[j++];\n    System.arraycopy(out, 0, a, lo, out.length);\n    return inv;\n}'),
 ]),
# ------------------------------------------------------------------ 35
PAT('sm', 'String manipulation', '🔤', 'Strings',
 'Strings are arrays of characters, but most languages do not let you change them in place, so you build new ones with a list / StringBuilder. Common jobs: split and join words, count characters, convert between formats, and search for a pattern efficiently (KMP).',
 'Editing a WhatsApp message: you cannot change letters on the sent bubble, you type a new message built from pieces.',
 ['"reverse words", "compress", "format"', '"anagram", "count characters"', '"roman numerals", "convert"', '"find the first occurrence of a pattern" (KMP)'],
 [('Immutable', 'Cannot be changed after creation (Python, JS and Java strings). s += "x" makes a new string.'),
  ('StringBuilder / list', 'A growable buffer to build a string efficiently, joined at the end.'),
  ('split / join', 'Break a string into words / glue words with a separator.'),
  ('Character count', 'Map or 26-array of how often each letter appears.'),
  ('LPS array (KMP)', 'For each position, the length of the longest proper prefix of the pattern that is also a suffix ending there.')],
 ['Decide if you are splitting, counting, converting or searching.', 'Build output in a list / StringBuilder, not with repeated +.', 'Watch the edges: empty strings, extra spaces, last group.'],
 'Usually O(n) time and space.',
 [('Split on spaces', 's.split()', 's.trim().split(/\\s+/)', 's.trim().split("\\\\s+")'),
  ('Join with a space', '" ".join(words)', 'words.join(" ")', 'String.join(" ", words)'),
  ('Build a string', 'parts = []; parts.append(x); "".join(parts)', 'const parts = []; parts.push(x); parts.join("")', 'StringBuilder sb = new StringBuilder(); sb.append(x); sb.toString()'),
  ('Char at i', 's[i]', 's[i]', 's.charAt(i)'),
  ('Reverse a list', 'words[::-1]', 'words.reverse()', 'Collections.reverse(list)')],
 ('''def compress(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1                     # j = end of this group
        out.append(s[i] + (str(j - i) if j - i > 1 else ""))
        i = j
    return "".join(out)''',
  '''function compress(s) {
  const out = [];
  for (let i = 0; i < s.length;) {
    let j = i;
    while (j < s.length && s[j] === s[i]) j++;     // end of group
    out.push(s[i] + (j - i > 1 ? j - i : ""));
    i = j;
  }
  return out.join("");
}''',
  '''static String compress(String s) {
    StringBuilder out = new StringBuilder();
    for (int i = 0; i < s.length();) {
        int j = i;
        while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;   // end of group
        out.append(s.charAt(i));
        if (j - i > 1) out.append(j - i);
        i = j;
    }
    return out.toString();
}'''),
 ['Building strings with += in a loop (O(n²)).', 'Java: comparing strings with == instead of .equals().'],
 [
 Q('sm1', 'Reverse the order of words', 'Medium',
   'A news ticker received a headline with words in reverse order and messy spaces. Fix it: words in the opposite order, single spaces, no spaces at the ends.',
   'Return the words of s in reverse order, joined by single spaces.',
   ['String'], 'String',
   [[['the sky is blue'], 'blue is sky the'], [['  hello world  '], 'world hello'], [['a good   example'], 'example good a'], [['one'], 'one']],
   ['Split into words, ignoring repeated spaces.', 'Reverse the list of words.', 'Join with single spaces.'],
   'Splitting on whitespace drops empty pieces, which removes the messy spaces for free. The rest is reversing a list and joining it.',
   'O(n) time and space.',
   'def fix_headline(s):\n    return " ".join(s.split()[::-1])',
   'function fixHeadline(s) {\n  return s.trim().split(/\\s+/).reverse().join(" ");\n}',
   'static String fixHeadline(String s) {\n    List<String> words = Arrays.asList(s.trim().split("\\\\s+"));\n    Collections.reverse(words);\n    return String.join(" ", words);\n}'),
 Q('sm2', 'Compress the sensor log', 'Easy',
   'A sensor sends a long string of status letters like "aaabbc". To save bandwidth, send each run as the letter followed by its count, leaving single letters as they are.',
   'Return the run-length encoding: each group of repeated characters becomes char + count (count omitted when 1).',
   ['String'], 'String',
   [[['aabcccccaaa'], 'a2bc5a3'], [['abc'], 'abc'], [[''], ''], [['zzzzzzzzzzzz'], 'z12'], [['aab'], 'a2b']],
   ['Walk the string group by group.', 'For a group starting at i, move j forward while s[j] == s[i]; the group length is j − i.', 'Append the letter, and the length if it is more than 1; then jump i = j.'],
   'Each character is visited once. Building the output in a list (or StringBuilder) avoids slow repeated string concatenation.',
   'O(n) time and space.',
   'def compress_log(s):\n    out, i = [], 0\n    while i < len(s):\n        j = i\n        while j < len(s) and s[j] == s[i]:\n            j += 1\n        out.append(s[i] + (str(j - i) if j - i > 1 else ""))\n        i = j\n    return "".join(out)',
   'function compressLog(s) {\n  const out = [];\n  for (let i = 0; i < s.length;) {\n    let j = i;\n    while (j < s.length && s[j] === s[i]) j++;\n    out.push(s[i] + (j - i > 1 ? j - i : ""));\n    i = j;\n  }\n  return out.join("");\n}',
   'static String compressLog(String s) {\n    StringBuilder out = new StringBuilder();\n    for (int i = 0; i < s.length();) {\n        int j = i;\n        while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;\n        out.append(s.charAt(i));\n        if (j - i > 1) out.append(j - i);\n        i = j;\n    }\n    return out.toString();\n}'),
 Q('sm3', 'Same letters, different word?', 'Easy',
   'A word game accepts a guess if it uses exactly the same letters as the hidden word, in any order ("listen" vs "silent").',
   'Return true if t is an anagram of s (lower-case letters).',
   ['String', 'String'], 'boolean',
   [[['anagram', 'nagaram'], True], [['rat', 'car'], False], [['a', 'ab'], False], [['', ''], True], [['aacc', 'ccac'], False]],
   ['Different lengths → not an anagram.', 'Count letters: +1 for each letter of s, −1 for each letter of t.', 'All counts must end at 0.'],
   'Anagrams have the same count of every letter. One 26-slot array of counts checks this in a single pass, faster than sorting both strings.',
   'O(n) time, O(1) space.',
   'def same_letters(s, t):\n    if len(s) != len(t):\n        return False\n    cnt = [0] * 26\n    for a, b in zip(s, t):\n        cnt[ord(a) - 97] += 1\n        cnt[ord(b) - 97] -= 1\n    return all(c == 0 for c in cnt)',
   'function sameLetters(s, t) {\n  if (s.length !== t.length) return false;\n  const cnt = new Array(26).fill(0);\n  for (let i = 0; i < s.length; i++) {\n    cnt[s.charCodeAt(i) - 97]++;\n    cnt[t.charCodeAt(i) - 97]--;\n  }\n  return cnt.every(c => c === 0);\n}',
   'static boolean sameLetters(String s, String t) {\n    if (s.length() != t.length()) return false;\n    int[] cnt = new int[26];\n    for (int i = 0; i < s.length(); i++) {\n        cnt[s.charAt(i) - \'a\']++;\n        cnt[t.charAt(i) - \'a\']--;\n    }\n    for (int c : cnt) if (c != 0) return false;\n    return true;\n}'),
 Q('sm4', 'Read the chapter number in Roman', 'Easy',
   'An old textbook numbers chapters in Roman numerals (XIV, MCMXCIV). An e-book converter needs them as normal numbers.',
   'Convert a Roman numeral (I V X L C D M) to an integer.',
   ['String'], 'int',
   [[['III'], 3], [['LVIII'], 58], [['MCMXCIV'], 1994], [['IV'], 4], [['XLIX'], 49]],
   ['Map each letter to its value.', 'Normally add. But if a letter is smaller than the one after it (IV, CM), subtract it instead.', 'for i: v = val[s[i]]; if next is bigger: total −= v else total += v.'],
   'Roman numerals are written biggest first, except for the six "subtract" pairs. Looking one letter ahead tells you which case you are in.',
   'O(n) time, O(1) space.',
   'def roman_value(s):\n    val = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}\n    total = 0\n    for i, c in enumerate(s):\n        if i + 1 < len(s) and val[c] < val[s[i + 1]]:\n            total -= val[c]\n        else:\n            total += val[c]\n    return total',
   'function romanValue(s) {\n  const val = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 };\n  let total = 0;\n  for (let i = 0; i < s.length; i++) {\n    if (i + 1 < s.length && val[s[i]] < val[s[i + 1]]) total -= val[s[i]];\n    else total += val[s[i]];\n  }\n  return total;\n}',
   'static int romanValue(String s) {\n    Map<Character, Integer> val = Map.of(\'I\', 1, \'V\', 5, \'X\', 10, \'L\', 50, \'C\', 100, \'D\', 500, \'M\', 1000);\n    int total = 0;\n    for (int i = 0; i < s.length(); i++) {\n        int v = val.get(s.charAt(i));\n        if (i + 1 < s.length() && v < val.get(s.charAt(i + 1))) total -= v;\n        else total += v;\n    }\n    return total;\n}'),
 Q('sm5', 'Find the keyword in the server log', 'Hard',
   'A log search tool must find the first position of a keyword in a huge log quickly. The naive way re-checks the same characters again and again; KMP never moves backwards in the log.',
   'Return the index of the first occurrence of needle in haystack, or −1, using KMP.',
   ['String', 'String'], 'int',
   [[['sadbutsad', 'sad'], 0], [['leetcode', 'leeto'], -1], [['aaaaab', 'aab'], 3], [['abc', 'c'], 2], [['ababcabcabababd', 'ababd'], 10]],
   ['First build lps: lps[i] = length of the longest prefix of needle that is also a suffix of needle[0..i].', 'While matching, on a mismatch do not restart: jump j = lps[j − 1] (keep the part that still matches).', 'When j reaches len(needle), the match starts at i − j + 1.'],
   'The lps table remembers how much of the pattern is still matched after a mismatch, so the log pointer never goes backwards. Both the table and the search are linear.',
   'O(n + m) time, O(m) space.',
   'def find_keyword(hay, needle):\n    m = len(needle)\n    lps = [0] * m\n    k = 0\n    for i in range(1, m):\n        while k and needle[i] != needle[k]:\n            k = lps[k - 1]\n        if needle[i] == needle[k]:\n            k += 1\n        lps[i] = k\n    j = 0\n    for i, c in enumerate(hay):\n        while j and c != needle[j]:\n            j = lps[j - 1]\n        if c == needle[j]:\n            j += 1\n        if j == m:\n            return i - m + 1\n    return -1',
   'function findKeyword(hay, needle) {\n  const m = needle.length, lps = new Array(m).fill(0);\n  for (let i = 1, k = 0; i < m; i++) {\n    while (k && needle[i] !== needle[k]) k = lps[k - 1];\n    if (needle[i] === needle[k]) k++;\n    lps[i] = k;\n  }\n  for (let i = 0, j = 0; i < hay.length; i++) {\n    while (j && hay[i] !== needle[j]) j = lps[j - 1];\n    if (hay[i] === needle[j]) j++;\n    if (j === m) return i - m + 1;\n  }\n  return -1;\n}',
   'static int findKeyword(String hay, String needle) {\n    int m = needle.length();\n    int[] lps = new int[m];\n    for (int i = 1, k = 0; i < m; i++) {\n        while (k > 0 && needle.charAt(i) != needle.charAt(k)) k = lps[k - 1];\n        if (needle.charAt(i) == needle.charAt(k)) k++;\n        lps[i] = k;\n    }\n    for (int i = 0, j = 0; i < hay.length(); i++) {\n        while (j > 0 && hay.charAt(i) != needle.charAt(j)) j = lps[j - 1];\n        if (hay.charAt(i) == needle.charAt(j)) j++;\n        if (j == m) return i - m + 1;\n    }\n    return -1;\n}'),
 ]),
# ------------------------------------------------------------------ 36
PAT('dsg', 'Design a data structure', '🏗️', 'Stacks & queues',
 '"Design" questions ask you to build a small class (cache, stack, queue, history) where every operation is fast. The trick is choosing the right inner structures: often two of them working together, like a hash map plus a list, or two stacks. Here each challenge gives you a list of operations to simulate and you return the outputs.',
 'A library desk: a register (hash map) to find any book instantly, plus a "recently returned" shelf (list) kept in order.',
 ['"design", "implement a class", "supports operations"', '"in O(1) time"', '"least recently used", "cache", "capacity"', '"undo / back / forward", "last k seconds"'],
 [('Operation', 'One method call, e.g. push(5), get(2), back(1).'),
  ('Amortised O(1)', 'Usually O(1); occasionally slower, but averaged over many calls it is O(1).'),
  ('LRU', 'Least Recently Used: when full, throw out the item untouched for the longest.'),
  ('Ordered dict / LinkedHashMap', 'A map that also remembers order, so the oldest key is easy to find.'),
  ('Simulation', 'Run the operations one by one and record what each returns.')],
 ['List the operations and the speed each must have.', 'Pick structures that make each operation fast (often map + list, or two stacks).', 'Write each operation, then simulate the given list of operations.'],
 'Each operation O(1) or amortised O(1).',
 [('Ordered map', 'from collections import OrderedDict\nd.move_to_end(k); d.popitem(last=False)', 'Map keeps insertion order: m.delete(k); m.set(k, v); m.keys().next().value', 'new LinkedHashMap<>(16, 0.75f, true)  // access order'),
  ('Queue', 'deque(); q.append(x); q.popleft()', 'array + head index', 'ArrayDeque: offer / poll'),
  ('Stack', 'list: append / pop / [-1]', 'array: push / pop / [len - 1]', 'ArrayDeque: push / pop / peek'),
  ('Loop over operations', 'for op, x in zip(ops, vals):', 'ops.forEach((op, i) => …)', 'for (int i = 0; i < ops.length; i++)')],
 ('''from collections import OrderedDict
def lru(capacity, ops, args):
    cache, out = OrderedDict(), []
    for op, a in zip(ops, args):
        if op == "get":
            if a[0] in cache:
                cache.move_to_end(a[0])        # now most recent
                out.append(cache[a[0]])
            else:
                out.append(-1)
        else:                                  # put
            cache[a[0]] = a[1]
            cache.move_to_end(a[0])
            if len(cache) > capacity:
                cache.popitem(last=False)      # drop least recent
    return out''',
  '''function lru(capacity, ops, args) {
  const cache = new Map(), out = [];       // Map remembers insertion order
  ops.forEach((op, i) => {
    const [k, v] = args[i];
    if (op === "get") {
      if (!cache.has(k)) return out.push(-1);
      const val = cache.get(k);
      cache.delete(k); cache.set(k, val);  // move to the newest end
      out.push(val);
    } else {
      cache.delete(k); cache.set(k, v);
      if (cache.size > capacity) cache.delete(cache.keys().next().value);   // oldest
    }
  });
  return out;
}''',
  '''static List<Integer> lru(int capacity, String[] ops, int[][] args) {
    LinkedHashMap<Integer, Integer> cache = new LinkedHashMap<>(16, 0.75f, true) {   // access order
        protected boolean removeEldestEntry(Map.Entry<Integer, Integer> e) { return size() > capacity; }
    };
    List<Integer> out = new ArrayList<>();
    for (int i = 0; i < ops.length; i++) {
        if (ops[i].equals("get")) out.add(cache.getOrDefault(args[i][0], -1));
        else cache.put(args[i][0], args[i][1]);
    }
    return out;
}'''),
 ['Making one operation O(n) (e.g. searching a list for the oldest item) when O(1) was asked.', 'Forgetting that a "get" also counts as using the item in an LRU cache.'],
 [
 Q('dsg1', 'Stack that knows its minimum', 'Medium',
   'A trading app keeps a stack of today\'s prices and must show the lowest price currently in the stack instantly, even after pops.',
   'Simulate ops ("push", "pop", "top", "getMin") with vals[i] used by push. Return the outputs of top and getMin in order. Every operation must be O(1).',
   ['String[]', 'int[]'], 'List<Integer>',
   [[[['push', 'push', 'push', 'getMin', 'pop', 'top', 'getMin'], [-2, 0, -3, 0, 0, 0, 0]], [-3, 0, -2]],
    [[['push', 'getMin', 'push', 'getMin', 'push', 'getMin', 'pop', 'getMin'], [5, 0, 3, 0, 7, 0, 0, 0]], [5, 3, 3, 3]],
    [[['push', 'push', 'getMin', 'pop', 'getMin'], [1, 1, 0, 0, 0]], [1, 1]]],
   ['Searching the stack for the minimum is O(n). Store it instead.', 'Push pairs (value, minimum so far) onto the stack.', 'getMin is just the top pair\'s second number; popping automatically restores the old minimum.'],
   'Each stack entry remembers the minimum of everything below it, including itself. When you pop, the entry below still knows its own minimum, so nothing needs recomputing.',
   'O(1) per operation, O(n) space.',
   'def min_stack(ops, vals):\n    st, out = [], []\n    for op, v in zip(ops, vals):\n        if op == "push":\n            st.append((v, min(v, st[-1][1]) if st else v))\n        elif op == "pop":\n            st.pop()\n        elif op == "top":\n            out.append(st[-1][0])\n        else:\n            out.append(st[-1][1])\n    return out',
   'function minStack(ops, vals) {\n  const st = [], out = [];\n  ops.forEach((op, i) => {\n    if (op === "push") st.push([vals[i], st.length ? Math.min(vals[i], st[st.length - 1][1]) : vals[i]]);\n    else if (op === "pop") st.pop();\n    else if (op === "top") out.push(st[st.length - 1][0]);\n    else out.push(st[st.length - 1][1]);\n  });\n  return out;\n}',
   'static List<Integer> minStack(String[] ops, int[] vals) {\n    Deque<int[]> st = new ArrayDeque<>();\n    List<Integer> out = new ArrayList<>();\n    for (int i = 0; i < ops.length; i++) {\n        switch (ops[i]) {\n            case "push" -> st.push(new int[]{vals[i], st.isEmpty() ? vals[i] : Math.min(vals[i], st.peek()[1])});\n            case "pop" -> st.pop();\n            case "top" -> out.add(st.peek()[0]);\n            default -> out.add(st.peek()[1]);\n        }\n    }\n    return out;\n}'),
 Q('dsg2', 'Queue built from two stacks', 'Easy',
   'An old embedded device only offers stacks, but the print spooler needs first-in, first-out order. Build a queue out of two stacks.',
   'Simulate ops ("push", "pop", "peek") with vals for push. Return the outputs of pop and peek. Amortised O(1) per operation.',
   ['String[]', 'int[]'], 'List<Integer>',
   [[[['push', 'push', 'peek', 'pop', 'push', 'pop', 'pop'], [1, 2, 0, 0, 3, 0, 0]], [1, 1, 2, 3]],
    [[['push', 'pop'], [7, 0]], [7]],
    [[['push', 'push', 'push', 'pop', 'push', 'peek', 'pop', 'pop'], [1, 2, 3, 0, 4, 0, 0, 0]], [1, 2, 2, 3]]],
   ['Push always goes onto an "in" stack.', 'For pop/peek, use an "out" stack. If it is empty, pour everything from "in" into "out", which reverses the order.', 'Only pour when "out" is empty, so each item moves at most once.'],
   'Pouring a stack into another reverses it, turning last-in-first-out into first-in-first-out. Each item is pushed and popped at most twice in total, so the average cost per operation is O(1).',
   'Amortised O(1) per operation.',
   'def two_stack_queue(ops, vals):\n    inn, out_st, res = [], [], []\n    for op, v in zip(ops, vals):\n        if op == "push":\n            inn.append(v)\n            continue\n        if not out_st:\n            while inn:\n                out_st.append(inn.pop())\n        res.append(out_st.pop() if op == "pop" else out_st[-1])\n    return res',
   'function twoStackQueue(ops, vals) {\n  const inn = [], outSt = [], res = [];\n  ops.forEach((op, i) => {\n    if (op === "push") { inn.push(vals[i]); return; }\n    if (!outSt.length) while (inn.length) outSt.push(inn.pop());\n    res.push(op === "pop" ? outSt.pop() : outSt[outSt.length - 1]);\n  });\n  return res;\n}',
   'static List<Integer> twoStackQueue(String[] ops, int[] vals) {\n    Deque<Integer> in = new ArrayDeque<>(), out = new ArrayDeque<>();\n    List<Integer> res = new ArrayList<>();\n    for (int i = 0; i < ops.length; i++) {\n        if (ops[i].equals("push")) { in.push(vals[i]); continue; }\n        if (out.isEmpty()) while (!in.isEmpty()) out.push(in.pop());\n        res.add(ops[i].equals("pop") ? out.pop() : out.peek());\n    }\n    return res;\n}'),
 Q('dsg3', 'The image cache (LRU)', 'Medium',
   'A photo app caches thumbnails in limited memory. When the cache is full and a new thumbnail arrives, it throws out the one that was used least recently.',
   'Simulate an LRU cache of the given capacity. ops are "put" (args [key, value]) and "get" (args [key]; returns the value or −1). Return the get outputs. O(1) per operation.',
   ['int', 'String[]', 'int[][]'], 'List<Integer>',
   [[[2, ['put', 'put', 'get', 'put', 'get', 'put', 'get', 'get', 'get'], [[1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]], [1, -1, -1, 3, 4]],
    [[1, ['put', 'get', 'put', 'get', 'get'], [[2, 1], [2], [3, 2], [2], [3]]], [1, -1, 2]],
    [[2, ['put', 'put', 'put', 'get', 'get'], [[1, 1], [1, 5], [2, 2], [1], [2]]], [5, 2]]],
   ['You need fast lookup by key (hash map) AND fast "who is the oldest?" (an order).', 'Use an ordered map: on get or put, move the key to the newest end.', 'If size > capacity after a put, remove the oldest key (the first one).'],
   'An ordered map keeps keys in usage order, so the least recently used key is always at the front. Moving a key to the end on every use and dropping the front when full are both O(1).',
   'O(1) per operation, O(capacity) space.',
   'from collections import OrderedDict\ndef image_cache(capacity, ops, args):\n    cache, out = OrderedDict(), []\n    for op, a in zip(ops, args):\n        if op == "get":\n            if a[0] in cache:\n                cache.move_to_end(a[0])\n                out.append(cache[a[0]])\n            else:\n                out.append(-1)\n        else:\n            cache[a[0]] = a[1]\n            cache.move_to_end(a[0])\n            if len(cache) > capacity:\n                cache.popitem(last=False)\n    return out',
   'function imageCache(capacity, ops, args) {\n  const cache = new Map(), out = [];\n  ops.forEach((op, i) => {\n    const [k, v] = args[i];\n    if (op === "get") {\n      if (!cache.has(k)) { out.push(-1); return; }\n      const val = cache.get(k);\n      cache.delete(k); cache.set(k, val);\n      out.push(val);\n    } else {\n      cache.delete(k); cache.set(k, v);\n      if (cache.size > capacity) cache.delete(cache.keys().next().value);\n    }\n  });\n  return out;\n}',
   'static List<Integer> imageCache(int capacity, String[] ops, int[][] args) {\n    LinkedHashMap<Integer, Integer> cache = new LinkedHashMap<>(16, 0.75f, true) {\n        protected boolean removeEldestEntry(Map.Entry<Integer, Integer> e) { return size() > capacity; }\n    };\n    List<Integer> out = new ArrayList<>();\n    for (int i = 0; i < ops.length; i++) {\n        if (ops[i].equals("get")) out.add(cache.getOrDefault(args[i][0], -1));\n        else cache.put(args[i][0], args[i][1]);\n    }\n    return out;\n}'),
 Q('dsg4', 'Requests in the last 3 seconds', 'Easy',
   'A rate limiter receives requests with increasing timestamps (in ms). For each new request it reports how many requests happened in the last 3000 ms, including this one.',
   'For each ping time t (strictly increasing), return the number of pings in [t − 3000, t].',
   ['int[]'], 'int[]',
   [[[[1, 100, 3001, 3002]], [1, 2, 3, 3]], [[[5]], [1]], [[[1, 2, 3, 6000, 9000]], [1, 2, 3, 1, 2]], [[[0, 3000, 3001]], [1, 2, 2]]],
   ['Times only grow, so old pings can be thrown away forever.', 'Keep pings in a queue; add the new one, then pop from the front while front < t − 3000.', 'The queue size is the answer.'],
   'A queue keeps pings in time order. Each ping enters once and leaves once, so the total work is linear even though one call may remove several old pings.',
   'Amortised O(1) per ping, O(window) space.',
   'from collections import deque\ndef recent_requests(pings):\n    q, out = deque(), []\n    for t in pings:\n        q.append(t)\n        while q[0] < t - 3000:\n            q.popleft()\n        out.append(len(q))\n    return out',
   'function recentRequests(pings) {\n  const q = [], out = [];\n  let head = 0;\n  for (const t of pings) {\n    q.push(t);\n    while (q[head] < t - 3000) head++;\n    out.push(q.length - head);\n  }\n  return out;\n}',
   'static int[] recentRequests(int[] pings) {\n    Deque<Integer> q = new ArrayDeque<>();\n    int[] out = new int[pings.length];\n    for (int i = 0; i < pings.length; i++) {\n        q.offer(pings[i]);\n        while (q.peek() < pings[i] - 3000) q.poll();\n        out[i] = q.size();\n    }\n    return out;\n}'),
 Q('dsg5', 'Browser back and forward buttons', 'Medium',
   'You are building a mini browser. It starts on a home page. "visit" opens a URL (and clears the forward history), "back" and "forward" move up to n steps and show the current page.',
   'Simulate ops ("visit", "back", "forward") where args[i] is the URL for visit or the number of steps (as text) for back/forward. Return the page shown after every back and forward.',
   ['String', 'String[]', 'String[]'], 'List<String>',
   [[['leetcode.com', ['visit', 'visit', 'visit', 'back', 'back', 'forward', 'visit', 'forward', 'back', 'back'], ['google.com', 'facebook.com', 'youtube.com', '1', '1', '1', 'linkedin.com', '2', '2', '7']], ['facebook.com', 'google.com', 'facebook.com', 'linkedin.com', 'google.com', 'leetcode.com']],
    [['home', ['back', 'forward'], ['3', '3']], ['home', 'home']],
    [['a', ['visit', 'back', 'visit', 'forward'], ['b', '1', 'c', '1']], ['a', 'c']]],
   ['Keep all pages in one list and an index cur for where you are.', 'visit: cut the list after cur, append the URL, cur moves to it.', 'back n: cur = max(0, cur − n). forward n: cur = min(last, cur + n). Show pages[cur].'],
   'One list plus a pointer is enough: everything left of cur is "back" history and everything right of it is "forward" history. Visiting a new page throws away the forward part.',
   'visit O(1) amortised (O(n) worst for cutting), back/forward O(1).',
   'def browser(home, ops, args):\n    pages, cur, out = [home], 0, []\n    for op, a in zip(ops, args):\n        if op == "visit":\n            del pages[cur + 1:]\n            pages.append(a)\n            cur += 1\n        elif op == "back":\n            cur = max(0, cur - int(a))\n            out.append(pages[cur])\n        else:\n            cur = min(len(pages) - 1, cur + int(a))\n            out.append(pages[cur])\n    return out',
   'function browser(home, ops, args) {\n  const pages = [home], out = [];\n  let cur = 0;\n  ops.forEach((op, i) => {\n    if (op === "visit") { pages.length = cur + 1; pages.push(args[i]); cur++; }\n    else if (op === "back") { cur = Math.max(0, cur - Number(args[i])); out.push(pages[cur]); }\n    else { cur = Math.min(pages.length - 1, cur + Number(args[i])); out.push(pages[cur]); }\n  });\n  return out;\n}',
   'static List<String> browser(String home, String[] ops, String[] args) {\n    List<String> pages = new ArrayList<>(List.of(home)), out = new ArrayList<>();\n    int cur = 0;\n    for (int i = 0; i < ops.length; i++) {\n        if (ops[i].equals("visit")) {\n            while (pages.size() > cur + 1) pages.remove(pages.size() - 1);\n            pages.add(args[i]);\n            cur++;\n        } else if (ops[i].equals("back")) {\n            cur = Math.max(0, cur - Integer.parseInt(args[i]));\n            out.add(pages.get(cur));\n        } else {\n            cur = Math.min(pages.size() - 1, cur + Integer.parseInt(args[i]));\n            out.add(pages.get(cur));\n        }\n    }\n    return out;\n}'),
 ]),
]
