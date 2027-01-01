# 🖨️ Output Lab: predict the output of C programs (whiteboard-style, then harder).
# Each puzzle can be solved three ways in the app: ✍️ type the exact output, 🔘 MCQ, ☑️ MSQ.
# `want` is checked against the REAL output by verify18.py (gcc, stdin fed), which writes olab_out.json.
# MSQ statements: ('O', s) "output contains s", ('N', n) "output is exactly n characters",
# ('V', var, val) "at the end, var is val" (checked by printing var before the final return),
# ('T', text, truth) a concept statement with a hand-set truth value.

H = '#include <stdio.h>\n'


def P(id, lvl, title, code, want, wrong, msq, e, stdin='', hdr=H):
    return {'id': id, 'lvl': lvl, 'title': title, 'code': hdr + code.strip('\n'), 'want': want,
            'wrong': wrong, 'msq': msq, 'e': e, 'stdin': stdin}


LEVELS = [
    {'n': 1, 'name': 'Whiteboard warm-up', 'emoji': '🧑‍🏫', 'about': 'The six classroom programs: printf widths, scanf widths, ++x vs x++, printf\'s return value, precedence.'},
    {'n': 2, 'name': 'printf formatting', 'emoji': '🖨️', 'about': 'Width, precision, flags, %x %o %c %e %s %% and the * width.'},
    {'n': 3, 'name': '++, -- and loops', 'emoji': '🔁', 'about': 'Pre/post increment inside expressions and loop conditions, compound assignment, break/continue.'},
    {'n': 4, 'name': 'Operators & types', 'emoji': '🧮', 'about': 'Integer division, negative modulo, casts, char arithmetic, short-circuit, ternary, unsigned, bitwise.'},
    {'n': 5, 'name': 'scanf traps & return values', 'emoji': '⌨️', 'about': 'What scanf and printf return, the leftover newline, field widths, the comma operator.'},
    {'n': 6, 'name': 'switch, functions, static, recursion', 'emoji': '🧩', 'about': 'Fall-through, call by value vs pointer, static locals, recursion order.'},
    {'n': 7, 'name': 'Pointers, arrays, strings, macros', 'emoji': '🧷', 'about': '*p++ vs ++*p, sizeof vs strlen, macro traps, 2D arrays, double pointers.'},
]

PUZ = [
# ---------------- Level 1: the whiteboard ----------------
P('o1', 1, 'Four ways to print 50', r'''
int main() {
    int a = 50;
    printf("%d", a);
    printf("%5d", a);
    printf("%-5d", a);
    printf("%05d", a);
    return 0;
}''', '50   5050   00050',
  ['5050505050', '50   50   5000050', '50  5050  00050'],
  [('O', '00050'), ('O', '   50'), ('N', 17), ('N', 14), ('T', '%-5d pads with spaces on the LEFT', False), ('T', 'No newline is printed, so all four results run together', True)],
  '%d prints 50. %5d prints 50 in a field 5 wide, right-aligned: 3 spaces then 50. %-5d is left-aligned: 50 then 3 spaces. %05d pads with zeros instead of spaces: 00050. There is no \\n anywhere, so it all runs together: "50" + "   50" + "50   " + "00050". Total length 2 + 5 + 5 + 5 = 17. (The board writes void main(); standard C uses int main.)'),

P('o2', 1, 'scanf with a field width', r'''
int main() {
    int x = 5;
    scanf("%d", &x);
    printf("%d", x);
    scanf("%2d", &x);
    printf("%d", x);
    return 0;
}''', '3030', ['30300', '30 300', '305'],
  [('O', '300'), ('V', 'x', 30), ('V', 'x', 300), ('T', '%2d reads at most 2 digits, leaving the 0 of 300 unread in the input', True), ('T', 'The initial value 5 is printed first', False)],
  'The first scanf("%d") reads 30, so x = 30 and 30 is printed (the 5 is overwritten before any print). The second scanf("%2d") reads AT MOST 2 characters of the number: from "300" it takes "30" and leaves "0" waiting in the input. So 30 is printed again: "3030".', stdin='30\n300\n'),

P('o3', 1, 'x++ vs ++x, four prints', r'''
int main() {
    int x = 5;
    x++;
    printf("%d", x);
    ++x;
    printf("%d", x);
    printf("%d", x++);
    printf("%d", ++x);
    return 0;
}''', '6779', ['6789', '6678', '5779'],
  [('V', 'x', 9), ('V', 'x', 8), ('O', '77'), ('T', 'printf("%d", x++) prints the OLD value, then increments', True), ('T', 'As a statement on its own, x++; and ++x; behave the same', True)],
  'On their own lines, x++; and ++x; both just add 1: x becomes 6 (printed), then 7 (printed). printf("%d", x++) uses the old value 7, then x becomes 8. printf("%d", ++x) increments first, so x becomes 9 and 9 is printed. Output "6779", and x ends at 9.'),

P('o4', 1, 'b = printf(...)', r'''
int main() {
    int a = 10, b;
    b = printf("%d", a);
    printf("%d", b);
    return 0;
}''', '102', ['1010', '10', '101'],
  [('V', 'b', 2), ('V', 'b', 10), ('T', 'printf returns the number of characters it printed', True), ('N', 3)],
  'printf prints "10" and RETURNS how many characters it printed: 2. So b = 2, and the second printf prints 2 right after "10": "102".'),

P('o5', 1, 'Precedence: a + b * a + b', r'''
int main() {
    int a = 5, b = 10;
    int c = a + b * a + b;
    printf("%d", c);
    c = a / b - b * b + c;
    printf("%d", c);
    return 0;
}''', '65-35', ['225-35', '65-34.5', '75-25'],
  [('V', 'c', -35), ('O', '225'), ('T', 'a / b is 0 because both are int', True), ('T', 'c = a + b * a + b is evaluated left to right as ((a + b) * a) + b', False)],
  '* and / bind tighter than + and -. a + b * a + b = 5 + (10 × 5) + 10 = 65. Then a / b − b * b + c = (5 / 10) − (10 × 10) + 65. 5 / 10 is integer division = 0, so 0 − 100 + 65 = −35. Output "65-35" (the minus sign comes from the number).'),

P('o6', 1, 'printf inside printf (+ a bracket twist)', r'''
int main() {
    int x;
    printf("%d", printf("%d", x = 10));
    printf("\n%d", (x = 5, x = 10));
    return 0;
}''', '102\n10', ['1010\n5', '210\n10', '102\n5'],
  [('O', '102'), ('V', 'x', 10), ('T', 'The inner printf runs first because its result is an argument of the outer one', True), ('T', 'The comma operator returns its LEFT operand', False), ('T', 'The brackets in (x = 5, x = 10) make it ONE argument', True)],
  'Line 1: the outer printf needs its argument, so the inner printf runs first: x = 10, it prints "10" and returns 2 (two characters). The outer printf then prints 2 → "102". Line 2 is NOT the same as the whiteboard: notice the extra brackets. printf("%d", (x = 5, x = 10)) passes ONE argument, a comma-operator expression: it does x = 5, then x = 10, and its value is the last one, 10. The whiteboard version printf("%d", x = 5, x = 10) has no brackets, so it passes TWO arguments that both change x with no defined order: that is undefined behaviour. GCC usually prints 5 there (the first argument), which is likely the answer your teacher expects, but a different compiler may print 10.'),

# ---------------- Level 2: printf formatting ----------------
P('o7', 2, 'Floats: precision and width', r'''
int main() {
    float f = 3.14159;
    printf("%.2f|%8.3f|%-8.1f|%e", f, f, f, f);
    return 0;
}''', '3.14|   3.142|3.1     |3.141590e+00',
  ['3.14|3.142   |   3.1|3.14159e+00', '3.14|   3.141|3.1     |3.141590e+00', '3.141|   3.142|3.1     |3.141590e+00'],
  [('O', '3.142'), ('O', '3.141|'), ('T', '%.2f rounds, it does not truncate', True), ('T', 'In %8.3f, the 8 counts the decimal point and digits', True), ('N', 31)],
  '%.2f → 2 decimals: 3.14. %8.3f → 3 decimals (3.14159 rounds to 3.142) in a field 8 wide including the point: 3 spaces + "3.142". %-8.1f → "3.1" left-aligned in 8: "3.1" + 5 spaces. %e → scientific with 6 decimals: 3.141590e+00.'),

P('o8', 2, 'Hex, octal, char', r'''
int main() {
    printf("%x %X %o %#x %c %d", 255, 255, 8, 255, 65, 'A');
    return 0;
}''', 'ff FF 10 0xff A 65', ['FF ff 8 0xFF A A', 'ff FF 10 ff 65 A', 'ff FF 010 0xff A 65'],
  [('O', '0xff'), ('O', '010'), ('T', '%o prints 8 in octal as 10', True), ('T', "'A' is stored as the number 65", True), ('T', '%c prints 65 as the digits 6 and 5', False)],
  '255 in hexadecimal is ff (%x lower-case, %X upper-case). 8 in octal is 10. The # flag adds the 0x prefix: 0xff. %c prints the character with code 65: A. %d of \'A\' prints its code: 65.'),

P('o9', 2, 'Strings with width and precision', r'''
int main() {
    printf("%5.2s|%-6s|%.3s|%%", "hello", "hi", "world");
    return 0;
}''', '   he|hi    |wor|%', ['hello|hi    |wor|%%', '   he|    hi|wor|%', 'he   |hi    |wor|%'],
  [('O', '%%'), ('O', 'wor|'), ('N', 18), ('T', 'For %s, the precision is the maximum number of characters printed', True)],
  'For strings, .N is a MAXIMUM length. %5.2s takes "he" and right-aligns it in 5: 3 spaces + "he". %-6s left-aligns "hi" in 6: "hi" + 4 spaces. %.3s prints "wor". %% prints a single %.'),

P('o10', 2, 'The * width and sign flags', r'''
int main() {
    printf("%*d|%-*d|%+d|% d", 4, 7, 4, 7, 5, 5);
    return 0;
}''', '   7|7   |+5| 5', ['4   7|7   4|+5|5', '   7|7   |5|5', '7   |   7|+5| 5'],
  [('O', '+5'), ('O', '|7   |'), ('T', '* takes the width from the next argument', True), ('T', 'The space flag prints a space where the + sign would go', True), ('T', 'The number 4 is printed', False)],
  '%*d reads the width from the argument list: width 4, value 7 → "   7". %-*d: width 4, left-aligned → "7   ". %+d always shows the sign: +5. "% d" puts a space where a + would be: " 5".'),

P('o11', 2, 'printf returns a count, including \\n', r'''
int main() {
    int n = printf("Hello\n");
    printf("%d", n);
    return 0;
}''', 'Hello\n6', ['Hello\n5', 'Hello6', 'Hello\n7'],
  [('V', 'n', 6), ('V', 'n', 5), ('T', 'The newline counts as one character', True), ('N', 7)],
  '"Hello\\n" is 5 letters plus 1 newline = 6 characters, so printf returns 6. The second printf prints 6 on the next line.'),

P('o12', 2, 'Width smaller than the number', r'''
int main() {
    printf("%3d|%-3d|%03d|%7.3d", 12345, 12345, 12345, 42);
    return 0;
}''', '12345|12345|12345|    042', ['123|123|123|    042', '12345|12345|00012345|042', '345|345|345|0000042'],
  [('O', '    042'), ('O', '123|'), ('T', 'A width never cuts a number short', True), ('T', 'For integers, .3 means at least 3 digits', True)],
  'A width is a MINIMUM: 12345 needs 5 characters, so %3d, %-3d and %03d all print the full 12345. For integers, precision means minimum digits: %7.3d makes 42 into 042, then right-aligns it in a field of 7: 4 spaces + "042".'),

# ---------------- Level 3: ++, -- and loops ----------------
P('o13', 3, 'Post and pre increment in expressions', r'''
int main() {
    int a = 5;
    int b = a++ + 10;
    int c = ++a + 10;
    printf("%d %d %d", a, b, c);
    return 0;
}''', '7 15 17', ['7 16 17', '6 15 16', '7 15 18'],
  [('V', 'a', 7), ('V', 'b', 16), ('V', 'c', 17), ('T', 'b uses a\'s value from before the increment', True)],
  'b = a++ + 10 uses the old a (5): b = 15, then a becomes 6. c = ++a + 10 increments first: a = 7, c = 17. Output "7 15 17".'),

P('o14', 3, 'while (i++ < 3)', r'''
int main() {
    int i = 0;
    while (i++ < 3)
        printf("%d ", i);
    printf("| %d", i);
    return 0;
}''', '1 2 3 | 4', ['0 1 2 | 3', '1 2 3 | 3', '0 1 2 3 | 4'],
  [('V', 'i', 4), ('V', 'i', 3), ('O', '0 '), ('T', 'The comparison uses i before it is incremented', True)],
  'Each test compares the OLD i, then increments it. 0 < 3 (i becomes 1, print 1), 1 < 3 (print 2), 2 < 3 (print 3), 3 < 3 is false, but i is still incremented to 4. So "1 2 3 " then "| 4".'),

P('o15', 3, 'while (--i)', r'''
int main() {
    int i = 5;
    while (--i)
        printf("%d", i);
    printf(" end %d", i);
    return 0;
}''', '4321 end 0', ['54321 end 0', '43210 end 0', '4321 end 1'],
  [('V', 'i', 0), ('O', '0 end'), ('T', 'A loop condition of 0 means false in C', True), ('N', 10)],
  '--i decrements before the test: 4, 3, 2, 1 are non-zero (true) and printed. When i becomes 0 the condition is false and the loop stops without printing it. Then " end 0".'),

P('o16', 3, 'Compound assignment chain', r'''
int main() {
    int a = 10;
    a += 5;  printf("%d ", a);
    a *= 2;  printf("%d ", a);
    a -= 3;  printf("%d ", a);
    a /= 4;  printf("%d ", a);
    a %= 4;  printf("%d", a);
    return 0;
}''', '15 30 27 6 2', ['15 30 27 6.75 2', '15 30 27 7 3', '15 30 27 6 1'],
  [('V', 'a', 2), ('O', '6.75'), ('T', '27 / 4 is 6 for int variables', True), ('T', 'a %= 4 gives the remainder of a divided by 4', True)],
  'a += 5 → 15. a *= 2 → 30. a −= 3 → 27. a /= 4 → 27 / 4 = 6 (integer division drops .75). a %= 4 → 6 % 4 = 2.'),

P('o17', 3, 'Using x twice, safely', r'''
int main() {
    int x = 5;
    int y = x++ * 2;
    int z = --x * 2;
    printf("%d %d %d", x, y, z);
    return 0;
}''', '5 10 10', ['6 10 12', '5 12 10', '4 10 8'],
  [('V', 'x', 5), ('V', 'y', 12), ('V', 'z', 10), ('T', 'Each statement changes x only once, so the result is well defined', True)],
  'y = x++ * 2 uses 5 (y = 10), then x = 6. z = --x * 2 decrements first: x = 5, z = 10. Changing x once per statement is safe; something like x++ * x++ in ONE expression would be undefined behaviour.'),

P('o18', 3, 'continue and break', r'''
int main() {
    for (int i = 0; i < 6; i++) {
        if (i == 2) continue;
        if (i == 4) break;
        printf("%d", i);
    }
    return 0;
}''', '013', ['01345', '0134', '01'],
  [('O', '2'), ('O', '3'), ('T', 'continue skips to the next iteration', True), ('T', 'break ends the loop, so 5 is never reached', True)],
  'i = 0, 1 are printed. i = 2 hits continue (skip the print). i = 3 is printed. i = 4 hits break and the loop ends. Output "013".'),

# ---------------- Level 4: operators & types ----------------
P('o19', 4, 'Integer division and negative modulo', r'''
int main() {
    printf("%d %d %.1f %d %d", 7 / 2, -7 / 2, 7 / 2.0, 7 % 3, -7 % 3);
    return 0;
}''', '3 -3 3.5 1 -1', ['3 -4 3.5 1 2', '3.5 -3.5 3.5 1 -1', '3 -3 3.0 1 1'],
  [('O', '-4'), ('O', '3.5'), ('T', 'Integer division in C rounds toward zero', True), ('T', 'The sign of a % b follows a (the left operand)', True)],
  'int / int truncates toward zero: 7/2 = 3 and −7/2 = −3 (not −4). One double operand makes it a real division: 7/2.0 = 3.5. 7 % 3 = 1. Since C99, (a/b)*b + a%b == a, so −7 % 3 = −7 − (−3 × 3) = −1.'),

P('o20', 4, 'Casting before vs after division', r'''
int main() {
    int a = 5, b = 2;
    float r = a / b;
    printf("%.2f %.2f %.2f", r, (float)a / b, (float)(a / b));
    return 0;
}''', '2.00 2.50 2.00', ['2.50 2.50 2.50', '2.00 2.50 2.50', '2.50 2.50 2.00'],
  [('O', '2.50'), ('T', 'float r = a / b; divides as integers first', True), ('T', '(float)(a / b) is 2.50', False)],
  'a / b is int / int = 2, and only then converted to 2.00. (float)a / b converts a first, so it is 5.0 / 2 = 2.50. (float)(a / b) divides first (2), then converts: 2.00.'),

P('o21', 4, 'Characters are numbers', r'''
int main() {
    char c = 'A';
    printf("%c %d %c %d", c + 2, c + 2, c + 32, '9' - '0');
    return 0;
}''', 'C 67 a 9', ['C C a 9', 'A2 67 a 57', 'C 67 A 9'],
  [('O', '67'), ('O', 'A2'), ('T', "'9' - '0' converts a digit character to its number", True), ('T', 'Adding 32 to an upper-case ASCII letter gives its lower-case version', True)],
  "'A' is 65. 65 + 2 = 67: as %c that is 'C', as %d it is 67. 65 + 32 = 97 = 'a'. '9' − '0' = 57 − 48 = 9: the standard trick to turn a digit character into its value."),

P('o22', 4, 'Precedence puzzle', r'''
int main() {
    int x = 2 + 3 * 4 - 8 / 2 % 3;
    int y = (2 + 3) * 4;
    printf("%d %d", x, y);
    return 0;
}''', '13 20', ['14 20', '17 20', '18 14'],
  [('V', 'x', 13), ('V', 'x', 14), ('T', '/ and % have the same precedence and are evaluated left to right', True)],
  '* / % first, left to right: 3 × 4 = 12, then 8 / 2 = 4, then 4 % 3 = 1. So x = 2 + 12 − 1 = 13. Parentheses force (2 + 3) × 4 = 20.'),

P('o23', 4, 'Truth values are 1 and 0', r'''
int main() {
    printf("%d %d %d %d %d", 5 > 3, 5 == 3, !5, !!5, 3 > 2 > 1);
    return 0;
}''', '1 0 0 1 0', ['1 0 0 1 1', 'true false 0 5 1', '1 0 -5 5 0'],
  [('O', '1 0 0 1'), ('T', '3 > 2 > 1 is evaluated as (3 > 2) > 1, which is 1 > 1', True), ('T', '!!5 is 5', False)],
  'Comparisons give 1 (true) or 0 (false). !5 = 0 and !!5 = 1. 3 > 2 > 1 is NOT a maths chain: (3 > 2) is 1, then 1 > 1 is 0. GCC even warns about it.'),

P('o24', 4, 'Short-circuit evaluation', r'''
int main() {
    int a = 0, b = 5;
    if (a && ++b) printf("X");
    printf("%d ", b);
    if (a || ++b) printf("Y");
    printf("%d", b);
    return 0;
}''', '5 Y6', ['6 Y7', '5 6', 'X6 Y7'],
  [('V', 'b', 6), ('V', 'b', 7), ('O', 'X'), ('T', 'In a && b, b is not evaluated when a is false', True)],
  'a && ++b: a is 0 (false), so the result is already false and ++b never runs; b stays 5. a || ++b: a is false, so ++b must run to decide: b = 6, true, "Y" is printed. Output "5 Y6".'),

P('o25', 4, 'Nested ternary', r'''
int main() {
    int a = 7;
    printf("%s ", a > 5 ? (a > 10 ? "big" : "mid") : "small");
    int m = a % 2 == 0 ? a / 2 : 3 * a + 1;
    printf("%d", m);
    return 0;
}''', 'mid 22', ['big 22', 'mid 3', 'small 22'],
  [('V', 'm', 22), ('V', 'm', 3), ('O', 'mid'), ('T', 'a % 2 == 0 is evaluated as (a % 2) == 0', True)],
  'a = 7 > 5, so look inside: 7 > 10 is false → "mid". a % 2 is 1, so the condition is false and m = 3 × 7 + 1 = 22.'),

P('o26', 4, 'The unsigned trap', r'''
int main() {
    unsigned int u = -1;
    int i = -1;
    printf("%u ", u);
    if (i < sizeof(int)) printf("yes");
    else printf("no");
    return 0;
}''', '4294967295 no', ['-1 yes', '4294967295 yes', '-1 no'],
  [('O', 'yes'), ('T', 'sizeof gives an unsigned type, so i is converted to unsigned before comparing', True), ('T', '-1 stored in a 32-bit unsigned int becomes 4294967295', True)],
  'Unsigned numbers cannot be negative: −1 wraps to the largest 32-bit value, 4294967295. sizeof(int) has type size_t (unsigned), so in i < sizeof(int), i = −1 is converted to a huge unsigned value, which is NOT less than 4. So "no". Compilers warn about this signed/unsigned comparison for exactly this reason.'),

P('o27', 4, 'Bitwise operators', r'''
int main() {
    printf("%d %d %d %d %d %d", 5 & 3, 5 | 3, 5 ^ 3, ~5, 1 << 4, 20 >> 2);
    return 0;
}''', '1 7 6 -6 16 5', ['1 7 6 -5 16 5', '0 8 2 -6 8 10', '1 7 6 250 16 5'],
  [('O', '-5'), ('O', '-6'), ('T', '~x equals -x - 1 for two\'s complement integers', True), ('T', 'x << n multiplies x by 2 to the power n (while it fits)', True)],
  '5 = 101, 3 = 011. AND = 001 = 1, OR = 111 = 7, XOR = 110 = 6. ~5 flips every bit; in two\'s complement that is −5 − 1 = −6. 1 << 4 = 16. 20 >> 2 = 20 / 4 = 5.'),

# ---------------- Level 5: scanf traps & return values ----------------
P('o28', 5, 'What scanf returns', r'''
int main() {
    int a = 0, b = 0;
    int r = scanf("%d %d", &a, &b);
    printf("%d %d %d", r, a, b);
    return 0;
}''', '1 4 0', ['2 4 0', '1 4 x', '0 0 0'],
  [('V', 'r', 1), ('V', 'r', 2), ('T', 'scanf returns how many values it successfully stored', True), ('T', 'b keeps its old value because "x" is not a number', True)],
  'scanf returns the number of items it successfully read. It reads 4 into a, then fails on "x", which is not an int, stops and returns 1. b keeps its initial 0. Always check scanf\'s return value.', stdin='4 x\n'),

P('o29', 5, 'The comma operator', r'''
int main() {
    int x = (1, 2, 3);
    int y;
    y = 4, 5;
    printf("%d %d", x, y);
    return 0;
}''', '3 4', ['1 4', '3 5', '1 5'],
  [('V', 'y', 4), ('V', 'x', 3), ('T', 'y is 5 because the last value of a comma expression wins', False), ('T', 'Assignment has higher precedence than the comma operator', True)],
  '(1, 2, 3) evaluates each part and keeps the last: x = 3. In y = 4, 5; assignment binds tighter than the comma, so it means (y = 4), 5; and the 5 is thrown away. (GCC warns that the extra values are unused.)'),

P('o30', 5, 'Three nested printfs', r'''
int main() {
    printf("%d", printf("%d", printf("abc")));
    return 0;
}''', 'abc31', ['abc33', '13abc', 'abc3'],
  [('O', 'abc3'), ('O', 'abc33'), ('N', 5), ('T', 'The innermost printf runs first', True), ('T', 'The middle printf prints 3 and returns 1', True)],
  'Innermost first: printf("abc") prints abc and returns 3. The middle one prints "3" (1 character) and returns 1. The outer one prints 1. Output "abc31".'),

P('o31', 5, 'The leftover newline', r'''
int main() {
    int n;
    char c;
    scanf("%d", &n);
    scanf("%c", &c);
    printf("%d [%c] ", n, c);
    scanf(" %c", &c);
    printf("[%c]", c);
    return 0;
}''', '5 [\n] [Z]', ['5 [Z] [Z]', '5 [] [Z]', '5 [\n] [\n]'],
  [('O', '[Z]'), ('O', '[Z] [Z]'), ('T', '%d leaves the Enter key\'s newline in the input', True), ('T', 'A space before %c skips any whitespace, including newlines', True)],
  'After you type 5 and press Enter, scanf("%d") reads 5 but leaves the newline "\\n" in the input. scanf("%c") then reads that newline as the character! So the first brackets contain a line break. scanf(" %c") with a space first skips whitespace and reads Z.', stdin='5\nZ\n'),

P('o32', 5, 'Widths split one number', r'''
int main() {
    int a, b;
    scanf("%3d%d", &a, &b);
    printf("%d %d", a, b);
    return 0;
}''', '123 45', ['12345 6', '123 456', '123 6'],
  [('V', 'a', 123), ('V', 'b', 6), ('T', '%3d stops after 3 digits even without a space', True)],
  '%3d reads at most 3 characters: 123. %d continues right where it stopped and reads the rest of the number: 45. The 6 stays unread.', stdin='12345 6\n'),

# ---------------- Level 6: switch, functions, static, recursion ----------------
P('o33', 6, 'switch fall-through', r'''
int main() {
    int x = 2;
    switch (x) {
        case 1: printf("one ");
        case 2: printf("two ");
        case 3: printf("three ");
                break;
        default: printf("other");
    }
    return 0;
}''', 'two three ', ['two ', 'two three other', 'one two three '],
  [('O', 'other'), ('O', 'three'), ('T', 'Without break, execution falls into the next case', True), ('N', 10)],
  'switch jumps to case 2 and prints "two ". There is no break, so it falls through into case 3 and prints "three ". That break exits the switch, so default never runs. Note the trailing space.'),

P('o34', 6, 'Nested loop triangle', r'''
int main() {
    for (int i = 1; i <= 3; i++) {
        for (int j = 1; j <= i; j++)
            printf("%d", j);
        printf("\n");
    }
    return 0;
}''', '1\n12\n123\n', ['1\n22\n333\n', '123\n12\n1\n', '1\n12\n123'],
  [('O', '12\n'), ('O', '22'), ('T', 'The inner loop runs i times on row i', True), ('N', 9)],
  'Row i prints 1 to i, then a newline: "1", "12", "123", each followed by \\n. 1 + 2 + 3 digits + 3 newlines = 9 characters.'),

P('o35', 6, 'static vs normal local', r'''
void f(void) {
    static int c = 0;
    int d = 0;
    c++; d++;
    printf("%d%d ", c, d);
}
int main() {
    f(); f(); f();
    return 0;
}''', '11 21 31 ', ['11 11 11 ', '11 22 33 ', '01 11 21 '],
  [('O', '21'), ('O', '22'), ('T', 'A static local keeps its value between calls', True), ('T', 'The static variable is set to 0 on every call', False)],
  'static int c = 0 is initialised ONCE and remembers its value between calls: 1, 2, 3. int d = 0 is created fresh on every call, so it is always 1 after d++. Output "11 21 31 ".'),

P('o36', 6, 'Recursion prints on the way down', r'''
int f(int n) {
    if (n == 0) return 0;
    printf("%d", n);
    return n + f(n - 1);
}
int main() {
    printf(" %d", f(4));
    return 0;
}''', '4321 10', [' 104321', '1234 10', '4321 4'],
  [('T', 'The digits come out as 1234 because the recursion returns before printing', False), ('O', '4321'), ('T', 'f(4) runs completely before the outer printf prints anything', True), ('T', 'f(4) returns 4 + 3 + 2 + 1 + 0', True)],
  'printf(" %d", f(4)) must evaluate f(4) first. f prints n BEFORE recursing, so it prints 4, 3, 2, 1 on the way down, then returns 4 + 3 + 2 + 1 + 0 = 10. Only then does the outer printf print " 10".'),

P('o37', 6, 'Call by value vs by pointer', r'''
void change(int x) { x = 100; }
void changep(int *x) { *x = 100; }
int main() {
    int a = 5;
    change(a);
    printf("%d ", a);
    changep(&a);
    printf("%d", a);
    return 0;
}''', '5 100', ['100 100', '5 5', '100 5'],
  [('V', 'a', 100), ('T', 'change() modifies only its own copy of a', True), ('T', 'C passes arguments by reference by default', False)],
  'C passes arguments BY VALUE: change() gets a copy, so a stays 5. changep() gets a\'s address and writes through it, so a really becomes 100.'),

# ---------------- Level 7: pointers, arrays, strings, macros ----------------
P('o38', 7, '*p++ vs ++*p', r'''
int main() {
    int a[] = {10, 20, 30, 40};
    int *p = a;
    printf("%d ", *p++);
    printf("%d ", *p);
    printf("%d ", ++*p);
    printf("%d", *(p + 2));
    return 0;
}''', '10 20 21 40', ['11 20 21 40', '20 20 21 30', '10 20 21 30'],
  [('O', '21'), ('V', 'a[1]', 21), ('T', '*p++ reads the value, then moves the pointer', True), ('T', '++*p moves the pointer to the next element', False)],
  '*p++ means *(p++): read a[0] = 10, then p moves to a[1]. *p is now 20. ++*p means ++(*p): increments a[1] to 21 and prints it. p still points at a[1], so *(p + 2) is a[3] = 40.'),

P('o39', 7, 'sizeof vs strlen', r'''
#include <string.h>
int main() {
    char s[] = "hello";
    char *t = "hello";
    printf("%zu %zu %zu", sizeof(s), strlen(s), sizeof(t));
    return 0;
}''', '6 5 8', ['5 5 5', '6 5 6', '5 5 8'],
  [('T', 'strlen(s) counts the \\0 terminator', False), ('O', '6 5'), ('T', 'sizeof(s) counts the hidden \\0 at the end of the array', True), ('T', 'sizeof(t) is the size of a pointer, not of the string', True)],
  'char s[] = "hello" is an array of 6 bytes: 5 letters + the \'\\0\' terminator, so sizeof(s) = 6. strlen stops before \\0: 5. t is a pointer, and sizeof(t) is the pointer size: 8 on a 64-bit system (4 on 32-bit).'),

P('o40', 7, 'Macro trap', r'''
#define SQ(x) x * x
#define SQ2(x) ((x) * (x))
int main() {
    printf("%d %d %d", SQ(3), SQ(2 + 3), SQ2(2 + 3));
    return 0;
}''', '9 11 25', ['9 25 25', '9 11 11', '6 11 25'],
  [('T', 'SQ(2 + 3) evaluates to 25', False), ('O', '25'), ('O', '11'), ('T', 'Macros paste text; they do not evaluate the argument first', True)],
  'The preprocessor pastes text. SQ(2 + 3) becomes 2 + 3 * 2 + 3 = 2 + 6 + 3 = 11, not 25. Wrapping every use of the parameter and the whole body in parentheses, like SQ2, fixes it: ((2 + 3) * (2 + 3)) = 25.'),

P('o41', 7, 'Partly initialised array', r'''
int main() {
    int a[5] = {1, 2};
    printf("%zu %zu %d %d", sizeof(a), sizeof(a) / sizeof(a[0]), a[1], a[4]);
    return 0;
}''', '20 5 2 0', ['5 5 2 0', '20 2 2 0', '20 5 2 garbage'],
  [('T', 'a[4] holds a garbage value', False), ('O', '20 5'), ('T', 'Elements not listed in the initialiser are set to 0', True), ('T', 'sizeof(a) / sizeof(a[0]) gives the number of elements', True)],
  'An int is 4 bytes, so an array of 5 ints is 20 bytes, and 20 / 4 = 5 elements. When an initialiser lists fewer values, the rest are zero: a[4] = 0.'),

P('o42', 7, 'Walking a string', r'''
int main() {
    char s[] = "GATE";
    for (int i = 0; s[i]; i++)
        printf("%c", s[i] + 1);
    printf(" %s", s + 2);
    return 0;
}''', 'HBUF TE', ['HBUF GATE', 'GATE TE', 'HBUF ATE'],
  [('O', 'GATE'), ('O', 'TE'), ('T', 'The loop stops at the \\0 because its value is 0 (false)', True), ('T', 's + 2 points at the third character', True)],
  'The loop runs until s[i] is \'\\0\' (0 = false). Each letter + 1 is the next letter: G→H, A→B, T→U, E→F. s + 2 points at "TE", so %s prints from there.'),

P('o43', 7, '2D array with pointer arithmetic', r'''
int main() {
    int m[2][3] = {{1, 2, 3}, {4, 5, 6}};
    printf("%d %d %d", m[1][0], *(*(m + 1) + 2), **m);
    return 0;
}''', '4 6 1', ['4 5 1', '2 6 1', '4 6 4'],
  [('T', 'm + 1 points to the element m[0][1]', False), ('O', '6'), ('T', '*(*(m + 1) + 2) is the same as m[1][2]', True), ('T', '**m is m[0][0]', True)],
  'm[1][0] = 4. *(m + 1) is row 1; adding 2 and dereferencing gives m[1][2] = 6. **m is m[0][0] = 1.'),

P('o44', 7, 'Pointer to a pointer', r'''
int main() {
    int x = 10;
    int *p = &x;
    int **q = &p;
    **q = 20;
    printf("%d %d %d", x, *p, **q);
    return 0;
}''', '20 20 20', ['10 20 20', '10 10 20', '20 10 10'],
  [('V', 'x', 20), ('T', 'q stores the address of p', True), ('T', '**q = 20 changes the pointer p', False)],
  'q points to p, and p points to x. **q follows both arrows and lands on x, so x becomes 20. All three expressions name the same int.'),
]

# ---------------- Level 8: GATE-style C (original questions on the patterns GATE repeats) ----------------
LEVELS.append({'n': 8, 'name': 'GATE-style C', 'emoji': '🎓', 'about': 'Original questions on the C patterns GATE asks again and again: static + recursion, pointer swaps, string pointer arithmetic, call counting, scope, macros, char **, sizeof on parameters. Typing the output is NAT practice.'})
PUZ += [
P('g1', 8, 'static variable inside recursion', r'''
int f(int n) {
    static int r = 0;
    if (n <= 0) return 1;
    if (n > 4) {
        r = n;
        return f(n - 3) + 3;
    }
    return f(n - 1) + r;
}
int main() {
    printf("%d", f(7));
    return 0;
}''', '32', ['11', '29', '35'],
  [('O', '29'), ('T', 'r is set to 7 once and every later call sees 7', True), ('T', 'Each call of f gets its own r starting at 0', False), ('N', 2)],
  'A static local is shared by every call. f(7): 7 > 4, so r = 7 and the result is f(4) + 3. From f(4) down, n ≤ 4, so each level adds r (still 7): f(0) = 1, f(1) = 1 + 7 = 8, f(2) = 15, f(3) = 22, f(4) = 29. So f(7) = 29 + 3 = 32. If r were an ordinary local, every call would see 0 and the answer would be 4.'),

P('g2', 8, 'The swap that swaps nothing', r'''
void swap(int *a, int *b) {
    int *t = a;
    a = b;
    b = t;
}
int main() {
    int x = 3, y = 7;
    swap(&x, &y);
    printf("%d %d", x, y);
    return 0;
}''', '3 7', ['7 3', '3 3', '7 7'],
  [('V', 'x', 3), ('V', 'x', 7), ('T', 'The function swaps its local copies of the pointers, not the ints they point to', True), ('T', 'Passing &x always lets the function change x', False)],
  'The pointers a and b are copies. Swapping the copies changes where a and b point inside swap, but x and y are never written. A real swap writes through the pointers: int t = *a; *a = *b; *b = t;'),

P('g3', 8, 'String pointer arithmetic', r'''
int main() {
    char s[] = "GATECSIT2026";
    char *p = s;
    printf("%s", p + p[3] - p[1]);
    return 0;
}''', 'CSIT2026', ['ECSIT2026', 'SIT2026', 'TECSIT2026'],
  [('O', 'CSIT'), ('T', "p[3] is 'E' (69) and p[1] is 'A' (65)", True), ('T', 'The expression moves p forward by 4 characters', True), ('T', 'printf prints a single character', False)],
  "Characters are small integers: p[3] = 'E' = 69, p[1] = 'A' = 65, and 69 − 65 = 4. So p + 4 points at the 5th character, 'C', and %s prints from there to the end: CSIT2026."),

P('g4', 8, 'Counting recursive calls', r'''
int count = 0;
int fib(int n) {
    count++;
    if (n < 2) return n;
    return fib(n - 1) + fib(n - 2);
}
int main() {
    int v = fib(5);
    printf("%d %d", v, count);
    return 0;
}''', '5 15', ['5 5', '8 15', '5 9'],
  [('V', 'count', 15), ('V', 'count', 9), ('T', 'calls(n) = 1 + calls(n − 1) + calls(n − 2)', True), ('T', 'Naive recursive Fibonacci makes O(n) calls', False)],
  'fib(5) = 5. Calls: C(0) = C(1) = 1 and C(n) = 1 + C(n − 1) + C(n − 2), so C(2) = 3, C(3) = 5, C(4) = 9, C(5) = 15. The count grows exponentially, which is why memoisation matters.'),

P('g5', 8, 'printf returns the length', r'''
int main() {
    printf("%d", printf("%s", "GATE2026"));
    return 0;
}''', 'GATE20268', ['8GATE2026', 'GATE2026', 'GATE20264'],
  [('N', 9), ('O', '8GATE'), ('T', 'The inner printf runs first', True)],
  'The inner printf prints GATE2026 (8 characters) and returns 8, which the outer printf prints right after it: GATE20268.'),

P('g6', 8, 'Pointer into the middle of an array', r'''
int main() {
    int a[] = {2, 4, 6, 8, 10};
    int *p = a + 1;
    printf("%d %d %d %d", *p + 2, *(p + 2), p[-1], (int)(&a[4] - p));
    return 0;
}''', '6 8 2 3', ['6 8 2 12', '4 6 2 3', '8 8 4 3'],
  [('O', '12'), ('T', 'p[-1] is a valid way to reach a[0] here', True), ('T', 'Subtracting two pointers gives the number of elements between them, not bytes', True)],
  'p points at a[1] = 4. *p + 2 = 6 (dereference first, then add). *(p + 2) = a[3] = 8. p[-1] = a[0] = 2. &a[4] − p = 4 − 1 = 3 elements (not 12 bytes).'),

P('g7', 8, '2D array, row pointers, sizeof', r'''
int main() {
    int a[3][4];
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 4; j++)
            a[i][j] = i * 4 + j;
    printf("%d %d %zu", *(*(a + 2) + 1), *(a[1] + 3), sizeof(a[0]));
    return 0;
}''', '9 7 16', ['9 7 4', '6 7 16', '9 4 48'],
  [('O', '16'), ('T', 'a[0] is a whole row of 4 ints', True), ('T', '*(a + 2) moves 2 ints forward', False)],
  'a[i][j] = i × 4 + j. *(*(a + 2) + 1) is a[2][1] = 9; a + 2 jumps 2 whole ROWS. *(a[1] + 3) is a[1][3] = 7. a[0] is a row of 4 ints = 16 bytes.'),

P('g8', 8, 'Global vs local scope', r'''
int x = 10;
void f(void) { x += 5; }
int g(void) { return x; }
int main() {
    int x = 1;
    f();
    {
        int x = 3;
        x++;
        printf("%d ", x);
    }
    printf("%d %d", x, g());
    return 0;
}''', '4 1 15', ['4 4 15', '4 1 10', '16 1 15'],
  [('O', '15'), ('T', 'f() changes the global x, not main\'s local x', True), ('T', 'The inner block\'s x hides main\'s x only inside that block', True), ('T', 'g() returns main\'s local x', False)],
  'Three different variables are called x. f() and g() only see the global, which becomes 15. Inside the block, its own x goes 3 → 4. After the block, main\'s x is still 1.'),

P('g9', 8, 'unsigned char wraps around', r'''
int main() {
    unsigned char c = 250;
    c += 10;
    int i = 300;
    unsigned char d = i;
    printf("%d %d", c, d);
    return 0;
}''', '4 44', ['260 300', '4 300', '-6 44'],
  [('O', '260'), ('T', 'unsigned char arithmetic is done modulo 256', True), ('T', '300 stored in an unsigned char keeps only 300 % 256', True)],
  'An unsigned char holds 0–255 and wraps modulo 256. 250 + 10 = 260 → 260 − 256 = 4. 300 → 300 − 256 = 44.'),

P('g10', 8, 'Bit tricks', r'''
int main() {
    int n = 29, c = 0;
    while (n) {
        n &= n - 1;
        c++;
    }
    int x = 12;
    printf("%d %d %d", c, x & -x, (x & (x - 1)) == 0);
    return 0;
}''', '4 4 0', ['5 4 0', '4 12 1', '4 8 0'],
  [('V', 'c', 4), ('T', 'n &= n - 1 clears the lowest set bit', True), ('T', 'x & -x keeps only the lowest set bit', True), ('T', '12 is a power of two', False)],
  '29 = 11101 has four 1-bits; each n &= n − 1 removes one, so the loop runs 4 times. 12 = 1100: x & −x = 100 = 4 (the lowest set bit). x & (x − 1) = 1000 ≠ 0, so 12 is not a power of two: 0.'),

P('g11', 8, 'Macros without brackets', r'''
#define MUL(a, b) a * b
#define SQ(x) x * x
int main() {
    printf("%d %d", MUL(2 + 3, 4 - 1), 36 / SQ(6));
    return 0;
}''', '13 36', ['15 1', '13 1', '15 36'],
  [('O', '15'), ('T', 'MUL(2 + 3, 4 - 1) expands to 2 + 3 * 4 - 1', True), ('T', '36 / SQ(6) becomes 36 / 6 * 6', True)],
  'Macros paste text. 2 + 3 * 4 − 1 = 13 (not 5 × 3 = 15). 36 / 6 * 6 is evaluated left to right: 6 * 6 = 36 (not 36 / 36 = 1). Full brackets, #define SQ(x) ((x) * (x)), would give 15 and 1.'),

P('g12', 8, 'default in the middle of a switch', r'''
int main() {
    int v[] = {3, 7};
    for (int k = 0; k < 2; k++) {
        switch (v[k]) {
            default: printf("D");
            case 1:  printf("1"); break;
            case 3:  printf("3");
            case 4:  printf("4");
        }
        printf(" ");
    }
    return 0;
}''', '34 D1 ', ['3 D ', '34 D ', '341 D1 '],
  [('O', 'D1'), ('O', '341'), ('T', 'default is only used when no case matches, wherever it is written', True), ('T', 'After default, execution falls through into case 1', True)],
  'For 3: jump to case 3, print 3, fall through to case 4, print 4, reach the end. For 7: no case matches, so jump to default (it can be anywhere), print D, fall into case 1, print 1, break.'),

P('g13', 8, 'Printing before and after the recursive call', r'''
void f(int n) {
    if (n == 0) return;
    printf("%d", n);
    f(n - 1);
    printf("%d", n);
}
int main() {
    f(3);
    return 0;
}''', '321123', ['321', '123321', '3211'],
  [('N', 6), ('O', '11'), ('O', '123321'), ('T', 'The second printf runs while the recursion unwinds', True)],
  'Going down, each call prints before recursing: 3 2 1. At n = 0 it returns, and the calls finish in reverse order, each printing again: 1 2 3. Together: 321123.'),

P('g14', 8, 'for loop with comma updates and no body', r'''
int main() {
    int i, j;
    for (i = 0, j = 10; i < j; i += 3, j -= 2);
    printf("%d %d", i, j);
    return 0;
}''', '6 6', ['9 4', '3 8', '6 8'],
  [('V', 'i', 6), ('T', 'The semicolon right after the for makes the loop body empty', True), ('T', 'The loop runs 3 times', False)],
  '(i, j) goes (0, 10) → (3, 8) → (6, 6). At (6, 6), i < j is false, so the loop stops after 2 updates. The ; ends the for with an empty body, so printf runs once, after the loop.'),

P('g15', 8, 'Array of strings and char **', r'''
int main() {
    char *c[] = {"GATE", "CODE", "TEST", "QUIZ"};
    char **cp = c;
    printf("%s ", *++cp);
    printf("%s ", *cp + 2);
    printf("%c", **(cp + 2));
    return 0;
}''', 'CODE DE Q', ['GATE TE T', 'CODE TEST Q', 'CODE DE T'],
  [('O', 'DE'), ('T', '++cp moves cp to the second string and the change persists', True), ('T', '*cp + 2 moves to the next-next string', False)],
  '*++cp: cp moves to c[1], printing CODE. *cp + 2: *cp is "CODE", + 2 skips 2 CHARACTERS → "DE". cp + 2 is c[3] = "QUIZ", and ** gives its first character, Q.'),

P('g16', 8, 'Shifts and a ternary', r'''
int main() {
    int a = 7;
    printf("%d %d", a >> 1 << 1, a & 1 ? a * 2 : a / 2);
    return 0;
}''', '6 14', ['7 3', '6 3', '3 14'],
  [('O', '14'), ('T', 'The condition is a & (1 ? a * 2 : a / 2)', False), ('T', 'a >> 1 << 1 clears the lowest bit', True), ('T', '& binds tighter than ?:, so the condition is (a & 1)', True)],
  'Shifts go left to right: 7 >> 1 = 3, then 3 << 1 = 6. In a & 1 ? ... : ..., the condition is (a & 1) = 1 (true, 7 is odd), so the result is a × 2 = 14.'),

P('g17', 8, 'Recursive digit sum', r'''
int f(int n) {
    return n < 10 ? n : f(n / 10) + n % 10;
}
int main() {
    printf("%d %d", f(98765), f(f(98765)));
    return 0;
}''', '35 8', ['35 35', '5 5', '9 8'],
  [('O', '35'), ('T', 'f(98765) keeps only the last digit, 5', False), ('T', 'n % 10 is the last digit and n / 10 drops it', True), ('T', 'f(35) = 3 + 5', True)],
  'f adds the last digit to f of the rest: 9 + 8 + 7 + 6 + 5 = 35. Then f(35) = 3 + 5 = 8.'),

P('g18', 8, 'while (x-- > 2)', r'''
int main() {
    int x = 5, y = 0;
    while (x-- > 2)
        y += x;
    printf("%d %d", x, y);
    return 0;
}''', '1 9', ['2 9', '1 12', '2 12'],
  [('V', 'y', 9), ('V', 'x', 2), ('T', 'x is decremented even on the final, failing comparison', True)],
  'Each test compares the old x, then decrements. 5 > 2 (x = 4, y = 4), 4 > 2 (x = 3, y = 7), 3 > 2 (x = 2, y = 9), 2 > 2 is false but x still becomes 1. Output "1 9".'),

P('g19', 8, 'sizeof on an array parameter', r'''
void f(int a[]) {
    printf("%zu ", sizeof(a) / sizeof(a[0]));
}
int main() {
    int a[10];
    printf("%zu ", sizeof(a) / sizeof(a[0]));
    f(a);
    return 0;
}''', '10 2 ', ['10 10 ', '10 1 ', '40 8 '],
  [('O', '10 10'), ('T', 'Inside f, a is really an int *, not an array', True), ('T', 'The array length travels with the array into the function', False)],
  'In main, a is a real array: 40 bytes / 4 = 10. A parameter written int a[] is actually a pointer (int *a), so sizeof(a) is the pointer size, 8 on 64-bit, and 8 / 4 = 2. This is why C functions take the length as a separate argument. GCC even warns about it.'),

P('g20', 8, 'Passing a pointer by value vs by address', r'''
#include <stdlib.h>
void grow(int *p) { p = malloc(sizeof(int)); *p = 99; free(p); }
void set(int **pp, int *target) { *pp = target; }
int main() {
    int a = 1, b = 2;
    int *p = &a;
    grow(p);
    printf("%d ", *p);
    set(&p, &b);
    printf("%d", *p);
    return 0;
}''', '1 2', ['99 2', '1 1', '99 99'],
  [('O', '99'), ('T', 'grow() changes only its own copy of the pointer', True), ('T', 'To change main\'s pointer, the function needs its address (int **)', True)],
  'grow receives a COPY of p and points the copy at new memory, so main\'s p still points at a (1), and a is unchanged. set receives &p (an int **), so *pp = target really changes main\'s p, which now points at b (2).'),
]

# ---------------- if / else (from the second whiteboard) ----------------
CE = '⛔ compile error'   # sentinel output for programs that must NOT compile (verify18 checks gcc rejects them)
LEVELS.insert(1, {'n': 9, 'name': 'if / else', 'emoji': '🔀', 'about': 'The classroom if/else programs: zero is false and non-zero is true, missing braces, = vs ==, an else with no if, then harder traps: a stray semicolon, the dangling else, else-if ladders, short-circuit inside conditions, float comparison.'})
_IF = [
P('c1', 9, 'if (i == 10) when i is 10', r'''
int main() {
    int i = 10;
    if (i == 10) {
        printf("A");
    } else {
        printf("B");
    }
    return 0;
}''', 'A', ['B', 'AB', '1'],
  [('O', 'B'), ('T', '== compares and gives 1 (true) here', True), ('T', 'Both branches of an if/else can run', False)],
  'i == 10 is true, so the if block runs and prints A. In an if/else, exactly one of the two blocks runs, never both.'),

P('c2', 9, 'if (i == 10) when i is 100', r'''
int main() {
    int i = 100;
    if (i == 10) {
        printf("A");
    } else {
        printf("B");
    }
    return 0;
}''', 'B', ['A', 'AB', '100'],
  [('O', 'A'), ('T', '100 == 10 is false, so the else block runs', True)],
  'i == 10 compares 100 with 10: false (0). So the if block is skipped and the else block prints B.'),

P('c3', 9, 'if (x) with x = 0', r'''
int main() {
    int x = 0;
    if (x)
        printf("A");
    else
        printf("B");
    return 0;
}''', 'B', ['A', 'AB', '0'],
  [('O', 'A'), ('T', 'In C, a condition of 0 is false', True), ('T', 'if (x) means the same as if (x != 0)', True), ('T', 'if (x) is a compile error because x is not a comparison', False)],
  'A condition does not need a comparison. C treats 0 as false and ANY non-zero value as true, so if (x) means "if x is not 0". x is 0, so the else prints B.'),

P('c4', 9, 'if (100)', r'''
int main() {
    if (100)
        printf("A");
    else
        printf("B");
    return 0;
}''', 'A', ['B', 'AB', '100'],
  [('O', 'B'), ('T', 'Any non-zero number is true', True), ('T', 'Only 1 counts as true', False)],
  '100 is not zero, so it counts as true and A is printed. 1, 100, −5: all non-zero, all true.'),

P('c5', 9, 'No braces: only one statement belongs to the if', r'''
int main() {
    if (100)
        printf("A");
        printf("B");
    return 0;
}''', 'AB', ['A', 'B', 'BA'],
  [('O', 'AB'), ('T', 'printf("B") is outside the if, despite the indentation', True), ('T', 'With if (0), the output would be B', True), ('T', 'Indentation decides what belongs to the if in C', False)],
  'Without braces, an if controls exactly ONE statement: printf("A"). printf("B") is a separate statement that always runs, whatever its indentation (indentation means nothing to C). The condition 100 is true, so A, then B. With if (0) you would get just B. GCC even warns that the indentation is misleading.'),

P('c6', 9, 'An else with nothing before it', r'''
int main() {
    int x = 0;
    if (x == 0)
    else
        printf("A");
    return 0;
}''', CE, ['A', '', 'B'],
  [('O', 'A'), ('T', 'An if must be followed by a statement before else', True), ('T', 'C treats the missing statement as empty and prints nothing', False), ('T', 'Writing if (x == 0) ; else ... or if (x == 0) { } else ... would compile', True)],
  'An if needs a statement to run when the condition is true. Here else comes straight after the condition, so the compiler stops with "expected expression before \'else\'". No program is built, so nothing runs at all. To say "do nothing", write an empty statement (;) or empty braces { }, as in the next program.'),

P('c7', 9, 'Empty if block', r'''
int main() {
    int x = 0;
    if (x == 0) {
    } else {
        printf("A");
    }
    return 0;
}''', '', ['A', CE, '0'],
  [('O', 'A'), ('N', 0), ('T', 'Empty braces are a valid (empty) statement', True), ('T', 'The else block runs because the if block is empty', False)],
  'x == 0 is true, so the if block runs, and it is empty: nothing happens. The else block is skipped. The program compiles and runs fine, but prints NOTHING. Compare with the previous program: { } is a statement, a bare else is not.'),

P('c8', 9, '= instead of ==', r'''
int main() {
    int x = 10;
    if (x = 5)
        x++;
    if (x == 5)
        printf("%d", x++);
    else
        printf("%d", ++x);
    return 0;
}''', '7', ['5', '6', '11'],
  [('V', 'x', 7), ('V', 'x', 12), ('T', 'if (x = 5) assigns 5 to x, and 5 is true', True), ('T', 'if (x = 5) checks whether x equals 5', False)],
  'x = 5 is an ASSIGNMENT, not a comparison: x becomes 5, and the value of the condition is 5 (true). So x++ runs: x = 6. Next, x == 5 is a real comparison: 6 == 5 is false, so the else runs: ++x makes x 7 and prints 7. GCC warns "suggest parentheses around assignment used as truth value", because this is usually a bug.'),

P('c9', 9, 'if (x = 0)', r'''
int main() {
    int x = 5;
    if (x = 0)
        printf("A");
    else
        printf("B");
    printf("%d", x);
    return 0;
}''', 'B0', ['A5', 'B5', 'A0'],
  [('V', 'x', 0), ('V', 'x', 5), ('T', 'The assignment makes the condition 0, which is false', True)],
  'x = 0 assigns 0 to x, and the condition\'s value is 0: false. So B is printed, and x has been changed to 0 by the condition itself. Output "B0".'),

P('c10', 9, 'A semicolon right after if', r'''
int main() {
    int x = 3;
    if (x > 5);
        printf("A");
    printf("B");
    return 0;
}''', 'AB', ['B', 'A', ''],
  [('O', 'A'), ('T', 'The ; after the condition is the whole body of the if', True), ('T', 'printf("A") only runs when x > 5', False)],
  'The ; right after if (x > 5) is an empty statement, and THAT is the if\'s body. So the if does nothing either way, and printf("A") is just the next statement, which always runs. 3 > 5 is false, but A and B are both printed.'),

P('c11', 9, 'The dangling else', r'''
int main() {
    int a = 5, b = 10;
    if (a > 10)
        if (b > 5)
            printf("A");
    else
        printf("B");
    printf("C");
    return 0;
}''', 'C', ['BC', 'AC', 'ABC'],
  [('O', 'B'), ('T', 'An else belongs to the nearest unmatched if', True), ('T', 'The else belongs to if (a > 10) because of its indentation', False)],
  'The else is indented under the outer if, but C ignores indentation: an else always pairs with the NEAREST if that has no else yet, which is if (b > 5). So the whole inner if/else sits inside if (a > 10). Since a > 10 is false, none of it runs, and only C is printed. Use braces to say what you mean.'),

P('c12', 9, 'else-if ladder: only one branch runs', r'''
int main() {
    int m = 75;
    if (m >= 90)
        printf("A");
    else if (m >= 75)
        printf("B");
    else if (m >= 50)
        printf("C");
    else
        printf("D");
    return 0;
}''', 'B', ['BC', 'C', 'BCD'],
  [('O', 'C'), ('T', 'The ladder stops at the first true condition', True), ('T', 'm >= 50 is also true, so C is printed too', False)],
  'An else-if ladder checks the conditions top to bottom and runs ONLY the first true one. 75 >= 90 is false; 75 >= 75 is true → B, and the rest of the ladder is skipped, even though 75 >= 50 is also true.'),

P('c13', 9, 'Separate ifs: every true one runs', r'''
int main() {
    int m = 95;
    if (m >= 90) printf("A");
    if (m >= 75) printf("B");
    if (m >= 50) printf("C");
    return 0;
}''', 'ABC', ['A', 'C', 'CBA'],
  [('N', 3), ('T', 'These are three independent if statements', True), ('T', 'Only the first true if runs', False)],
  'Without else, each if is checked on its own. 95 passes all three tests, so A, B and C are all printed. Compare with the else-if ladder, which stops at the first true condition.'),

P('c14', 9, 'Which values are true?', r'''
int main() {
    if (-1)   printf("1");
    if ('0')  printf("2");
    if ('\0') printf("3");
    if (0.5)  printf("4");
    return 0;
}''', '124', ['14', '1234', '24'],
  [('O', '3'), ('T', "'0' is the character zero, whose code is 48, so it is true", True), ('T', "'\\0' has the value 0, so it is false", True), ('T', 'Negative numbers are false', False)],
  "Only an exact 0 is false. −1 is non-zero: true. '0' is the CHARACTER zero, code 48: true. '\\0' is the null character, value 0: false. 0.5 is not zero: true."),

P('c15', 9, 'Side effects inside the condition', r'''
int main() {
    int a = 0, b = 0;
    if (a++ && b++)
        printf("X");
    printf("%d %d", a, b);
    return 0;
}''', '1 0', ['1 1', 'X1 1', '0 0'],
  [('V', 'a', 1), ('V', 'b', 1), ('T', 'b++ never runs because a++ gave 0', True), ('T', 'a++ is still applied even though the condition is false', True)],
  'a++ gives the OLD value 0 (false) to &&, then a becomes 1. A false left side means && is already false, so b++ is never evaluated: b stays 0. X is not printed. Output "1 0".'),

P('c16', 9, '|| stops early too', r'''
int main() {
    int x = 5;
    if (x == 5 || x++)
        printf("Y");
    printf("%d", x);
    return 0;
}''', 'Y5', ['Y6', '5', '6'],
  [('V', 'x', 5), ('V', 'x', 6), ('T', 'Once the left side of || is true, the right side is skipped', True)],
  'x == 5 is true, so || already knows the answer is true and never evaluates x++. Y is printed and x is still 5.'),

P('c17', 9, 'Comparing a float with 0.1', r'''
int main() {
    float f = 0.1;
    if (f == 0.1)
        printf("equal");
    else
        printf("not equal");
    return 0;
}''', 'not equal', ['equal', 'compile error', 'equalnot equal'],
  [('O', 'not'), ('T', '0.1 cannot be stored exactly in binary', True), ('T', 'f is a float but 0.1 is a double, so they are rounded differently', True), ('T', 'Floats should be compared with ==', False)],
  '0.1 has no exact binary form, so it is rounded. A float keeps about 7 digits, a double about 16, so the float 0.1 and the double 0.1 are slightly different numbers, and == is false. Compare floats with a tolerance: fabs(f − 0.1) < 1e-6. (With 0.5, which is exact in binary, they would be equal.)'),

P('c18', 9, 'if (a = b)', r'''
int main() {
    int a = 0, b = 0;
    if (a = b)
        printf("same");
    else
        printf("diff");
    return 0;
}''', 'diff', ['same', 'samediff', '0'],
  [('O', 'same'), ('T', 'a = b copies 0 into a, and the condition is 0 (false)', True), ('T', 'a and b are equal, so "same" is printed', False)],
  'a and b ARE equal, but the code never compares them: a = b assigns b (0) to a, and the condition\'s value is that 0, which is false. So "diff". With ==, it would print "same". Some programmers write the constant first (if (0 == a)) so a missing = becomes a compile error.'),

P('c19', 9, 'Nested if/else with braces', r'''
int main() {
    int x = 15;
    if (x > 10) {
        if (x > 20)
            printf("A");
        else
            printf("B");
    } else {
        printf("C");
    }
    printf("D");
    return 0;
}''', 'BD', ['D', 'CD', 'AD'],
  [('O', 'C'), ('T', 'The braces make the inner else belong to if (x > 20)', True), ('T', 'D is printed whatever x is', True), ('N', 3)],
  'x > 10 is true, so we enter the outer block. Inside, x > 20 is false, so the inner else prints B. The outer else is skipped. printf("D") is after the whole if/else, so it always runs: "BD".'),
]
_i = next(i for i, p in enumerate(PUZ) if p['id'] == 'o6') + 1
PUZ[_i:_i] = _IF

# ---------------- Level 10: whiteboard 3 (v1.55) — printf's return value inside if, %2d vs %5d, chars as numbers ----------------
LEVELS.insert(2, {'n': 10, 'name': 'Whiteboard 3: printf returns', 'emoji': '🧑‍🏫', 'about': 'The third classroom board: printf inside printf with %2d and %5d, printf as an if condition, chars as numbers (\'a\' is 97, \'z\' is 122), i = printf(...) + printf(...), a = b with an uninitialised b, and printf with an extra argument.'})
_WB3 = [
P('o45', 10, 'printf inside printf: %2d and %5d', r'''
int main() {
    int i = 2345;
    printf("%d", printf("%2d", i));
    printf("%d", printf("%5d", i));
    return 0;
}''', '23454 23455', ['234552345', '23 4 23455', '2345423455'],
  [('O', ' 2345'), ('N', 11), ('T', '%2d cuts 2345 down to 2 digits', False), ('T', 'The inner printf runs first, and its return value is printed after it', True)],
  'The outer printf needs its argument first, so the inner one runs first. %2d is a MINIMUM width: 2345 already has 4 digits, so it prints 2345 unchanged and returns 4; the outer prints 4 → "23454". %5d needs 5 characters, so it prints one space then 2345 (" 2345") and returns 5; the outer prints 5 → " 23455". No \\n anywhere: "23454 23455".'),
P('o46', 10, "if (x) with x = 'z'", r'''
int main() {
    int x = 'z';
    if (x)
        printf("A");
    else
        printf("B");
    return 0;
}''', 'A', ['B', '122', 'z'],
  [('O', 'B'), ('T', "'z' is stored as the number 122", True), ('T', 'Only 0 is false in an if', True)],
  "A char in single quotes is just a number: 'z' is 122 in ASCII, so x = 122. An if is false only for 0, so 122 is true and A is printed."),
P('o47', 10, 'a = b, then if (a == b)', r'''
int main() {
    int a, b;
    a = b;
    if (a == b)
        printf("A");
    else
        printf("B");
    return 0;
}''', 'A', ['B', '0', 'Garbage value'],
  [('O', 'B'), ('T', 'a and b hold the same value after a = b', True), ('T', 'Reading an uninitialised variable is guaranteed to give 0', False)],
  'b is never initialised, so it holds whatever was in memory (a "garbage" value). a = b copies that same value into a, so a == b is true and A is printed. Strictly, reading an uninitialised local is undefined behaviour in C (GCC warns about it), but on GCC and most compilers the copy makes them equal and the answer expected in class is A.'),
P('o48', 10, 'printf as the if condition', r'''
int main() {
    if (printf("%d", 2))
        printf("%d", 'a');
    else
        printf("%d", 'A');
    return 0;
}''', '297', ['265', '2a', '97'],
  [('O', '65'), ('N', 3), ('T', "printf returns 1 here, so the condition is true", True), ('T', "'a' printed with %d shows 97", True)],
  "The condition is the call printf(\"%d\", 2): it prints 2 and returns 1 (one character). 1 is true, so the if branch runs: 'a' printed with %d is its ASCII code 97. Output: \"297\". The else ('A' = 65) never runs."),
P('o49', 10, 'i = printf("RS") + printf("Pune")', r'''
int main() {
    int i;
    i = printf("RS") + printf("Pune");
    i = printf("%d", i);
    printf("%d", i);
    return 0;
}''', 'RSPune61', ['RSPune6', 'RSPune66', 'PuneRS61'],
  [('O', '6'), ('N', 8), ('T', 'i ends up as 1', True), ('T', 'C guarantees that "RS" is printed before "Pune"', False)],
  'printf("RS") prints RS and returns 2; printf("Pune") prints Pune and returns 4, so i = 6. Then i = printf("%d", i) prints 6 and returns 1 (one character), so i = 1, and the last printf prints 1: "RSPune61". Careful: C does NOT fix which side of + is evaluated first, so another compiler could print "PuneRS61"; GCC evaluates left to right here.'),
P('o50', 10, 'printf("%d", x, x = 5)', r'''
int main() {
    int x;
    scanf("%d", &x);
    printf("%d", x, x = 5);
    return 0;
}''', '5', ['100', '1005', '105'],
  [('O', '100'), ('T', 'The format has one %d, so only one value is printed', True), ('T', 'Reading x and assigning x = 5 in the same call is well defined', False)],
  'The format string has a single %d, so only the first argument after it (x) is printed; the extra argument is ignored. But the arguments x and x = 5 are evaluated in an UNSPECIFIED order, and reading x while another argument changes it is undefined behaviour. GCC evaluates the arguments right to left here: x = 5 happens first, so it prints 5 even though you typed 100. Expect GCC\'s 5 in a class answer, and say "undefined behaviour" in an interview.', stdin='100'),
]
PUZ += _WB3


# ---------------------------------------------------------------- v1.59: Whiteboard 4 (for loops) + ♾ infinite-loop answers
INF = '♾ '   # sentinel prefix: want = INF + the first characters it prints; verify18 checks it never stops and starts like that
LEVELS.insert(3, {'n': 11, 'name': 'Whiteboard 4: for loops', 'emoji': '🧑‍🏫', 'about': 'The fourth classroom board: for loops with missing parts. for(;;) with no condition, a condition that is 0 from the start, the comma operator in a condition, printf as the condition (it returns how many characters it printed), and two values per lap. The board writes void main(); here it is int main() so it compiles cleanly.'})
_WB4 = [
P('o51', 11, 'for (x = 1; x < 6; x++)', r"""
int main() {
    int x = 0;
    for (x = 1; x < 6; x++) {
        printf("%d", x);
    }
    return 0;
}""", '12345', ['123456', '012345', '1 2 3 4 5'],
  [('O', '6'), ('N', 5), ('V', 'x', 6), ('T', 'The x = 0 at the top changes what is printed', False)],
  'The loop overwrites x with 1 straight away, so the 0 never matters. It prints 1 to 5 with no spaces; at x = 6 the condition x < 6 is false and the loop ends, leaving x = 6.'),
P('o52', 11, 'Two values per lap: i and i*i', r"""
int main() {
    int i;
    for (i = 0; i < 5; i++) {
        printf("%d%d", i, i * i);
    }
    return 0;
}""", '00112439416', ['00112439', '0011243916', '01234014916'],
  [('N', 11), ('O', '416'), ('V', 'i', 5), ('T', '%d%d puts a space between the two numbers', False)],
  'Each lap prints i and then i squared, glued together: 0 0, 1 1, 2 4, 3 9, 4 16 → "00" "11" "24" "39" "416" = 00112439416 (11 characters: 16 has two digits).'),
P('o53', 11, 'Empty first part: for (; i < 5; i++)', r"""
int main() {
    int i = 0;
    for (; i < 5; i++) {
        printf("%d", i + i);
    }
    return 0;
}""", '02468', ['01234', '2468', '0246810'],
  [('O', '8'), ('O', '10'), ('V', 'i', 5), ('T', 'A for loop may leave its first part empty', True)],
  'i was already set to 0 before the loop, so the first part can stay empty. i + i doubles each value: 0, 2, 4, 6, 8. At i = 5 the loop stops before printing 10.'),
P('o54', 11, 'for (;;) with nothing inside', r"""
int main() {
    for (;;) {
        printf("RS");
    }
    return 0;
}""", INF + 'RSRSRSRS', ['RS', '', CE],
  [('O', 'RSRS'), ('T', 'for (;;) does not compile because the condition is missing', False), ('T', 'A missing condition counts as true', True)],
  'All three parts of a for loop are optional. A missing condition is treated as always true, so for (;;) is the classic infinite loop: RS is printed again and again until you stop the program (Ctrl+C).'),
P('o55', 11, 'Condition is x, and x = 0', r"""
int main() {
    int x = 0;
    for (; x; x++) {
        printf("%d", x * x);
    }
    return 0;
}""", '', ['0', '0149', INF + '0'],
  [('N', 0), ('V', 'x', 0), ('T', 'The body runs once before the condition is checked', False)],
  'The condition is just x. x is 0, and 0 means false, so the condition fails on the very first check: the body never runs, x++ never runs, and nothing is printed.'),
P('o56', 11, 'Comma in the condition: i < 2, i', r"""
int main() {
    int i = 0;
    for (; i < 2, i; i++) {
        printf("%d", i);
    }
    return 0;
}""", '', ['01', '0', '1'],
  [('N', 0), ('T', 'The comma operator gives the value of its RIGHT operand', True), ('T', 'i < 2, i means the same as i < 2 && i', False)],
  'The comma operator works out i < 2, throws that away, and uses the value of i. i is 0, so the condition is false at once and nothing is printed. GCC even warns that the left side has no effect.'),
P('o57', 11, 'printf as the loop condition', r"""
int main() {
    int n = 0;
    for (n = 1; printf("%d", n); n++) {
        printf("%d", n++);
    }
    return 0;
}""", INF + '11335577991111', ['1133557799', '12345', CE],
  [('O', '1133'), ('T', 'printf returns the number of characters it printed', True), ('T', 'The loop stops when n reaches 10', False)],
  'The condition is a printf call. It prints n and returns how many characters it printed (1 or more), which is never 0, so the condition is always true. Each lap: the condition prints n, the body prints n and n++ adds 1, then the step n++ adds 1 again. So 1 1, 3 3, 5 5, … 11 11 … forever.'),
]
PUZ += _WB4
