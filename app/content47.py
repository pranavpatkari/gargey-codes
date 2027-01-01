# 🧰 More (optional) prerequisites for Build Gargey Codes (v1.54): six more syntax parts aimed at exactly what Levels
# 1–4 use, plus 12 warm-up coding exercises that run in the same test runner as the real problems.
# Quiz format = content46.Q (chk answers are run in Node by verify28.py); warm-ups = content44.P (verify26.py runs them).
from content46 import Q
from content44 import P

PARTS2 = [
 {'id': 'p9', 'title': '🔧 String tools for Level 1', 'note': [
   'String(x) turns any value into text (String(5) is "5", String(null) is "null"). padStart(n, ch) pads on the left until the length is n.',
   'replace can take a FUNCTION instead of text: for each match it is called with the matched text, and whatever it returns is put in its place. That is how esc() maps each special character to its entity in one pass.',
   'Methods can be chained because each returns a new string: s.trim().toLowerCase().replace(…).'],
  'qs': [
   Q('y1', 'What does this give?', ['007', '7', '700', '0 0 7'], 0, 'padStart adds "0" on the left until the length is 3.', 'String(7).padStart(3, "0")', chk='String(7).padStart(3,"0")'),
   Q('y2', 'What does this give?', ['a&lt;b', 'a<b', 'a&b', 'alt;b'], 0, 'The replace callback receives "<" and returns "&lt;".', '"a<b".replace(/</g, c => "&lt;")', chk='"a<b".replace(/</g,c=>"&lt;")'),
   Q('y3', 'What does this give?', ['hi there', 'HI THERE', 'HI there', 'Hi There'], 0, 'trim removes the outer spaces, then toLowerCase makes every letter small ("HI there" would be trim alone).', '"  HI there ".trim().toLowerCase()', chk='"  HI there ".trim().toLowerCase()'),
   Q('y4', 'What does this give?', ['null', '', 'undefined', 'An error'], 0, 'String(null) is the text "null" (no error).', 'String(null)', chk='String(null)'),
   Q('y5', 'What does this give?', ['X-X', 'XbX', 'b', 'a-a'], 0, 'The callback maps "a"→"X" and "b"→"-".', '"aba".replace(/[ab]/g, c => ({ a: "X", b: "-" })[c])', chk='"aba".replace(/[ab]/g,c=>({a:"X",b:"-"})[c])'),
  ]},
 {'id': 'p10', 'title': '🔍 Regex in depth', 'note': [
   '[abc] matches one of a, b, c; [^abc] anything else; [a-z] a range. \\d digit, \\w letter/digit/_, \\s whitespace. A dot . matches ANY character, so write \\. for a real dot.',
   '+ means one or more, * zero or more, ? optional. ( ) captures a group; in replace, $1 refers to it. Flags: g = all matches, i = ignore case.',
   'In a character class, - between characters means a range, so put a literal - first or last, or escape it.'],
  'qs': [
   Q('y6', 'What does this give?', ['true', 'false', 'null', '1'], 0, 'The i flag ignores case.', '/hello/i.test("HeLLo")', chk='/hello/i.test("HeLLo")'),
   Q('y7', 'What does this give?', ['a,b,c', 'a.b.c', 'abc', ',,,'], 0, '\\. is a real dot (without the backslash it would match every character).', '"a.b.c".replace(/\\./g, ",")', chk='"a.b.c".replace(/\\./g,",")'),
   Q('y8', 'What does this give?', ['(a)(b)', 'ab', 'a b', '$1$2'], 0, '$1 is the captured character; each match is wrapped in brackets.', '"ab".replace(/(\\w)/g, "($1)")', chk='"ab".replace(/(\\w)/g,"($1)")'),
   Q('y9', 'What does this give?', ['cout<<x;', 'cout << x ;', 'cout<< x;', 'coutx'], 0, '\\s* removes spaces on both sides of each punctuation character, like the gym normaliser.', '"cout << x ;".replace(/\\s*([<;])\\s*/g, "$1")', chk='"cout << x ;".replace(/\\s*([<;])\\s*/g,"$1")'),
   Q('y10', 'Select ALL strings matched by /^[a-z]+\\d?$/.', ['"abc"', '"abc7"', '"abc77"', '"Abc"'], [0, 1], 'Lowercase letters, then at most one digit; capital A is not in [a-z].'),
  ]},
 {'id': 'p11', 'title': '📚 Arrays II', 'note': [
   'includes(x) is true if x is in the array; indexOf(x) gives its position or −1. some(test) is true if ANY item passes; every(test) if ALL do.',
   'reduce((acc, x) => …, start) folds the array into one value. sort() compares as TEXT by default ([10, 9, 1].sort() gives [1, 10, 9]); for numbers pass (a, b) => a - b.',
   'Spread copies: [...a]. Destructuring swaps in one line: [a[i], a[j]] = [a[j], a[i]], the heart of the shuffle in Level 5.'],
  'qs': [
   Q('y11', 'What does this give?', ['[1,10,9]', '[1,9,10]', '[10,9,1]', '[9,10,1]'], 0, 'Default sort compares as strings: "1" < "10" < "9".', '[10, 9, 1].sort()', chk='[10,9,1].sort()'),
   Q('y12', 'What does this give?', ['[1,9,10]', '[1,10,9]', '[10,9,1]', '[9,1,10]'], 0, 'A numeric compare function sorts by value.', '[10, 9, 1].sort((a, b) => a - b)', chk='[10,9,1].sort((a,b)=>a-b)'),
   Q('y13', 'What does this give?', ['10', '[1,2,3,4]', '4', '1234'], 0, 'reduce adds each item to the running total, starting at 0.', '[1, 2, 3, 4].reduce((s, x) => s + x, 0)', chk='[1,2,3,4].reduce((s,x)=>s+x,0)'),
   Q('y14', 'What does this give?', ['[3,2,1]', '[1,2,3]', '[1,3,2]', '[2,1,3]'], 0, 'Destructuring swaps the first and last items.', 'const a = [1, 2, 3];\n[a[0], a[2]] = [a[2], a[0]];\na', chk='(()=>{const a=[1,2,3];[a[0],a[2]]=[a[2],a[0]];return a})()'),
   Q('y15', 'Select ALL expressions that are true.', ['[1, 2].includes(2)', '[1, 2].some(x => x > 1)', '[1, 2].every(x => x > 1)', '[1, 2].indexOf(5) === -1'], [0, 1, 3], 'every needs ALL items to pass; 1 > 1 is false.'),
  ]},
 {'id': 'p12', 'title': '🗂️ Objects II: copies & references', 'note': [
   'Objects and arrays are passed by REFERENCE: const b = a does not copy, both names point to the same object, so changing b changes a.',
   'Copy with {...a} or Object.assign({}, a). These are SHALLOW: nested objects are still shared.',
   '"key" in obj checks for a key. Object.entries(o) gives [key, value] pairs; Object.fromEntries turns pairs back into an object.'],
  'qs': [
   Q('y16', 'What does this give?', ['2', '1', 'undefined', 'An error'], 0, 'b is the same object as a, so a.x changes too.', 'const a = { x: 1 };\nconst b = a;\nb.x = 2;\na.x', chk='(()=>{const a={x:1};const b=a;b.x=2;return a.x})()'),
   Q('y17', 'What does this give?', ['1', '2', 'undefined', 'An error'], 0, '{...a} makes a new object, so a is unchanged.', 'const a = { x: 1 };\nconst b = { ...a };\nb.x = 2;\na.x', chk='(()=>{const a={x:1};const b={...a};b.x=2;return a.x})()'),
   Q('y18', 'What does this give?', ['[["a",1],["b",2]]', '["a","b"]', '[1,2]', '{"a":1,"b":2}'], 0, 'entries gives [key, value] pairs.', 'Object.entries({ a: 1, b: 2 })', chk='Object.entries({a:1,b:2})'),
   Q('y19', 'What does this give?', ['true', 'false', '0', 'undefined'], 0, '"in" checks whether the key exists, even if its value is 0.', '"xp" in { xp: 0 }', chk='"xp" in {xp:0}'),
   Q('y20', 'Select ALL ways to make a NEW object with S\'s keys plus xp: 9.', ['{ ...S, xp: 9 }', 'Object.assign({}, S, { xp: 9 })', 'Object.assign(S, { xp: 9 })', 'S.xp = 9'], [0, 1], 'Object.assign(S, …) and S.xp = 9 change S itself instead of making a new object.'),
  ]},
 {'id': 'p13', 'title': '⚠️ Edge cases JavaScript will throw at you', 'note': [
   'Division by zero does not crash: 1 / 0 is Infinity and 0 / 0 is NaN ("not a number"). NaN is not equal to anything, even itself; test with Number.isNaN(x).',
   'null means "deliberately empty", undefined means "never set". a ?? b gives b only when a is null or undefined (unlike ||, which also replaces 0 and "").',
   'a?.b reads b only if a exists, so missing data does not throw. Always handle empty arrays, zero totals and missing saves; tests love those.'],
  'qs': [
   Q('y21', 'What does this give?', ['Infinity', '0', 'NaN', 'An error'], 0, 'Dividing a positive number by 0 gives Infinity.', '5 / 0', chk='5/0'),
   Q('y22', 'What does this give?', ['false', 'true', 'NaN', 'undefined'], 0, 'NaN is never equal to anything, including NaN.', 'NaN === NaN', chk='NaN===NaN'),
   Q('y23', 'What does this give?', ['0', '10', 'null', 'false'], 0, '?? keeps 0 (it only replaces null/undefined); || would give 10.', '0 ?? 10', chk='0??10'),
   Q('y24', 'What does this give?', ['undefined', 'An error', 'null', '""'], 0, '?. stops safely when S.gym is missing.', 'const S = {};\nS.gym?.done', chk='(()=>{const S={};return S.gym?.done})()'),
   Q('y25', 'Which check avoids dividing by zero for a progress percent?', ['total ? done / total : 0', 'done / total || 0 (always safe)', 'done / (total + 0)', 'Math.round(done / total)'], 0, 'Check total first. (0 / 0 is NaN, and NaN || 0 does give 0, but 1 / 0 is Infinity, which || keeps.)'),
  ]},
 {'id': 'p14', 'title': '🧪 How the problems are judged', 'note': [
   'Every Build problem asks for ONE function with a fixed name. The judge calls it with the test arguments and compares what it RETURNS with the expected value.',
   'return is not console.log: printing a value does not hand it back. A function without return gives undefined, and every test fails.',
   'Results are compared as data: arrays and objects must have the same contents (key order does not matter), strings must match exactly, including spaces and capital letters.'],
  'qs': [
   Q('y26', 'The task says "return the sum". Your function prints it with console.log and returns nothing. What does the judge see?', ['undefined, so the tests fail', 'The sum, so the tests pass', 'An error message', 'Half marks'], 0, 'The judge only sees the return value.'),
   Q('y27', 'Expected "12/66 · 18%" but you return "12/66 - 18%". Pass or fail?', ['Fail: strings must match exactly', 'Pass: close enough', 'Pass if the numbers match', 'The judge fixes it'], 0, 'Every character counts, including the separator.'),
   Q('y28', 'Expected {"xp":5,"dc":1} and you return {dc: 1, xp: 5}. Pass or fail?', ['Pass: key order does not matter', 'Fail: different order', 'Fail: no quotes', 'Only on Android'], 0, 'Objects are compared by their keys and values, not their order.'),
   Q('y29', 'The starter is "function esc(s) { … }". Which change breaks the judge?', ['Renaming it to escape(s)', 'Adding a helper function above it', 'Using a regex inside', 'Adding comments'], 0, 'The judge looks for the exact name esc.'),
   Q('y30', 'Select ALL good habits before pressing Run.', ['Read every test, especially empty inputs', 'Make sure every path returns a value', 'Delete the function name to be safe', 'Try one test case by hand'], [0, 1, 3], 'Keep the function name; the judge needs it.'),
  ]},
]

WARM = [
P('w1', 0, 'Double it', 'double', 'Warm-up for every level: a function that takes a value and returns a result.', 'Return n × 2.',
  'function double(n) {\n  // your code\n}', 'function double(n) {\n  return n * 2;\n}', [[[4], 8], [[0], 0], [[-3], -6]], ['Use return, not console.log.'], 'Every Build problem has this shape: inputs in, one value returned.'),
P('w2', 0, 'Say hello', 'hello', 'Warm-up for Level 1: building text with a template literal.', 'Return "Hello, NAME!" using the given name.',
  'function hello(name) {\n  // your code\n}', 'function hello(name) {\n  return `Hello, ${name}!`;\n}', [[['Mo'], 'Hello, Mo!'], [['Yan'], 'Hello, Yan!']], ['Backticks and ${name}.', 'Mind the comma, the space and the "!".'], 'Gargey builds every screen with template literals like this.'),
P('w3', 0, 'Even or odd', 'parity', 'Warm-up for Level 2: a condition and the remainder operator.', 'Return "even" if n is even, otherwise "odd".',
  'function parity(n) {\n  // your code\n}', 'function parity(n) {\n  return n % 2 === 0 ? "even" : "odd";\n}', [[[4], 'even'], [[7], 'odd'], [[0], 'even']], ['n % 2 is 0 for even numbers.', 'cond ? a : b.'], 'Same idea as the C++ gym\'s first if drill.'),
P('w4', 0, 'Last item', 'last', 'Warm-up for Level 2: array indexes and length.', 'Return the last item of the array, or null if it is empty.',
  'function last(arr) {\n  // your code\n}', 'function last(arr) {\n  return arr.length ? arr[arr.length - 1] : null;\n}', [[[[1, 2, 3]], 3], [[['a']], 'a'], [[[]], None]], ['The last index is length − 1.', 'Handle the empty array first.'], 'Edge cases like empty arrays appear in almost every test set.'),
P('w5', 0, 'Add them up', 'total', 'Warm-up for Level 2: looping over an array (or reduce).', 'Return the sum of the numbers (0 for an empty array).',
  'function total(nums) {\n  // your code\n}', 'function total(nums) {\n  return nums.reduce((s, x) => s + x, 0);\n}', [[[[1, 2, 3]], 6], [[[]], 0], [[[5]], 5]], ['Start the total at 0.', 'reduce((s, x) => s + x, 0) or a for…of loop.'], 'countDone and progress in Level 2 use the same habits.'),
P('w6', 0, 'Count the vowels', 'vowels', 'Warm-up for Levels 1 and 5: walking a string and testing characters.', 'Return how many of a, e, i, o, u (lowercase) the text contains.',
  'function vowels(s) {\n  // your code\n}', 'function vowels(s) {\n  let n = 0;\n  for (const c of s) if ("aeiou".includes(c)) n++;\n  return n;\n}', [[['education'], 5], [['nqt'], 0], [[''], 0]], ['for (const c of s) walks the characters.', '"aeiou".includes(c) tests one character.'], 'The C++ gym has the same drill, with the classic || mistake.'),
P('w7', 0, 'Capitalise', 'cap', 'Warm-up for Level 1: string indexes and methods.', 'Return the text with its first letter in upper case ("" stays "").',
  'function cap(s) {\n  // your code\n}', 'function cap(s) {\n  return s ? s[0].toUpperCase() + s.slice(1) : "";\n}', [[['gargey'], 'Gargey'], [['a'], 'A'], [[''], '']], ['s[0] is the first character; s.slice(1) is the rest.', 'Check the empty string first.'], 'Small string helpers like this fill index.html.'),
P('w8', 0, 'How many keys', 'keyCount', 'Warm-up for Level 3: working with objects.', 'Return how many keys the object has.',
  'function keyCount(obj) {\n  // your code\n}', 'function keyCount(obj) {\n  return Object.keys(obj).length;\n}', [[[{'a': 1, 'b': 2}], 2], [[{}], 0]], ['Object.keys gives an array of keys.'], 'Gargey counts solved problems with Object.keys(S.bgc.ok).length.'),
P('w9', 0, 'Keep it in range', 'clamp', 'Warm-up for Level 7: clamping, used by every menu so you cannot scroll past the ends.', 'Return n limited to the range lo…hi.',
  'function clamp(n, lo, hi) {\n  // your code\n}', 'function clamp(n, lo, hi) {\n  return Math.max(lo, Math.min(hi, n));\n}', [[[5, 0, 3], 3], [[-2, 0, 3], 0], [[2, 0, 3], 2]], ['Math.min caps the top, Math.max the bottom.'], 'The PS3 menu uses Math.min(len - 1, i + 1) and Math.max(0, i - 1).'),
P('w10', 0, 'Safe number', 'toNumber', 'Warm-up for Level 3: protecting against bad input.', 'Return Number(text) if it is a real number, otherwise the fallback.',
  'function toNumber(text, fallback) {\n  // your code\n}', 'function toNumber(text, fallback) {\n  const n = Number(text);\n  return Number.isNaN(n) ? fallback : n;\n}', [[['42', 0], 42], [['abc', 0], 0], [['3.5', -1], 3.5]], ['Number("abc") is NaN.', 'Number.isNaN tests for NaN.'], 'loadState in Level 3 does the same with JSON.parse and try/catch.'),
P('w11', 0, 'Before the colon', 'beforeColon', 'Warm-up for Level 4: indexOf and slice, the core of the router.', 'Return the text before the first ":" (the whole text if there is none).',
  'function beforeColon(s) {\n  // your code\n}', 'function beforeColon(s) {\n  const i = s.indexOf(":");\n  return i < 0 ? s : s.slice(0, i);\n}', [[['gsy:pds'], 'gsy'], [['home'], 'home'], [['a:b:c'], 'a']], ['indexOf gives −1 when the colon is missing.', 'slice(0, i) takes everything before position i.'], 'Level 4\'s parseRoute builds on exactly this.'),
P('w12', 0, 'Remove duplicates', 'unique', 'Warm-up for Levels 5–6: sets and order.', 'Return the items without duplicates, keeping the first appearance order.',
  'function unique(arr) {\n  // your code\n}', 'function unique(arr) {\n  return [...new Set(arr)];\n}', [[[[3, 1, 3, 2, 1]], [3, 1, 2]], [[[]], []], [[['a', 'a']], ['a']]], ['A Set keeps one copy of each value, in insertion order.', '[...set] turns it back into an array.'], 'Gargey collects the tasks a chess level uses with [...new Set(...)].'),
]
