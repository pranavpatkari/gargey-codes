# 🧰 Level 0 prerequisites + ✅ system-design MCQs (v1.53) for Build Gargey Codes.
# Level 0 teaches the JavaScript syntax the later levels need, through short notes and MCQ/MSQ steps (stepUI format).
# Every question that asks what code PRODUCES carries chk: a JS expression; verify28.py runs it in Node and checks the
# marked option equals what JavaScript really returns (strings shown as-is, everything else as JSON).
# System-design MCQs: SDQ[level] for each level's notes, SDQ['sys'] for the whole-app guide.

def Q(id, q, opts, a, e, code='', chk=None, typ=None):
    t = typ or ('msq' if isinstance(a, list) else 'mcq')
    d = {'id': id, 'type': t, 'q': q, 'opts': opts, 'a': a, 'e': e}
    if code: d['code'] = code
    if chk: d['chk'] = chk
    return d


PARTS = [
 {'id': 'p1', 'title': '📦 Values & variables', 'note': [
   'A program stores values in variables. const makes a name you cannot reassign; let makes one you can. (var is the old way; avoid it.)',
   'Types you will meet: number (5, 2.5), string ("text"), boolean (true/false), null, undefined, array ([1, 2]), object ({x: 1}) and function. typeof tells you the type.',
   'Template literals use backticks and ${…} to put values inside text: `Hi ${name}`. Gargey builds every screen this way.'],
  'qs': [
   Q('z1', 'Which line creates a value that can NOT be reassigned later?', ['const n = 5;', 'let n = 5;', 'var n = 5;', 'n = 5;'], 0, 'const fixes the binding: n = 6 afterwards throws an error. let and var can be reassigned.'),
   Q('z2', 'What does this produce?', ['Hi Mo, you have 3', 'Hi ${name}, you have ${n}', 'Hi name, you have n', 'An error'], 0, 'Backtick strings replace each ${…} with the value inside.', 'const name = "Mo", n = 3;\n`Hi ${name}, you have ${n}`', chk='(()=>{const name="Mo",n=3;return `Hi ${name}, you have ${n}`})()'),
   Q('z3', 'What does typeof [1, 2] give?', ['object', 'array', 'list', 'number'], 0, 'Arrays are objects in JavaScript; use Array.isArray(x) to test for an array.', 'typeof [1, 2]', chk='typeof [1,2]'),
   Q('z4', 'Select ALL values that count as false in an if (falsy).', ['0', '""', 'null', '"0"', '[]'], [0, 1, 2], 'Falsy values: false, 0, "", null, undefined, NaN. "0" is a non-empty string and [] is an object, so both are truthy.'),
   Q('z5', 'What does "5" + 3 give?', ['53', '8', 'NaN', 'An error'], 0, '+ with a string joins text: the number 3 becomes "3". Use Number("5") + 3 for 8.', '"5" + 3', chk='"5"+3'),
  ]},
 {'id': 'p2', 'title': '➕ Operators & comparisons', 'note': [
   'Use === and !== to compare: they check value AND type. == converts types first ("5" == 5 is true), which causes bugs.',
   '&& is AND, || is OR, ! is NOT. They short-circuit: a && b only looks at b if a is truthy, and a || b gives a if it is truthy. Gargey writes S.gym = S.gym || {…} to create something only if it is missing.',
   'cond ? x : y picks x or y. % is the remainder: 7 % 3 is 1.'],
  'qs': [
   Q('z6', 'What does "5" === 5 give?', ['false', 'true', 'undefined', 'An error'], 0, '=== also compares types: a string is never equal to a number.', '"5" === 5', chk='"5"===5'),
   Q('z7', 'What does null || "default" give?', ['default', 'null', 'true', 'false'], 0, '|| returns the first truthy value, so it is a handy way to give defaults.', 'null || "default"', chk='null||"default"'),
   Q('z8', 'What does 17 % 5 give?', ['2', '3', '3.4', '12'], 0, '17 = 3 × 5 + 2, so the remainder is 2.', '17 % 5', chk='17%5'),
   Q('z9', 'What does this give?', ['even', 'odd', 'true', 'undefined'], 0, 'n % 2 === 0 is true for 8, so the ternary picks "even".', 'const n = 8;\nn % 2 === 0 ? "even" : "odd"', chk='(()=>{const n=8;return n%2===0?"even":"odd"})()'),
   Q('z10', 'Select ALL expressions that are true.', ['3 > 2 && 2 > 1', '!false', '0 || false', '"a" !== "b"'], [0, 1, 3], '0 || false is false (both falsy); the other three are true.'),
  ]},
 {'id': 'p3', 'title': '🧩 Functions', 'note': [
   'A function packages steps and RETURNS a result. Two ways to write one:',
   'function add(a, b) { return a + b; }    and the arrow form    const add = (a, b) => a + b;',
   'An arrow function with a single expression returns it automatically; with braces { } you must write return. A function without return gives undefined. Parameters can have defaults: function f(x = 1) {…}.'],
  'qs': [
   Q('z11', 'What does this give?', ['7', 'undefined', '34', 'An error'], 0, 'The arrow function returns a + b.', 'const add = (a, b) => a + b;\nadd(3, 4)', chk='((a,b)=>a+b)(3,4)'),
   Q('z12', 'What does f() give?', ['undefined', '5', 'null', 'An error'], 0, 'With braces, an arrow function needs an explicit return; without it the result is undefined.', 'const f = () => { 5; };\nf()', chk='(()=>{5;})()'),
   Q('z13', 'What does greet() give?', ['Hi friend', 'Hi undefined', 'Hi ', 'An error'], 0, 'The default parameter is used when the argument is missing.', 'function greet(name = "friend") {\n  return "Hi " + name;\n}\ngreet()', chk='(function greet(name="friend"){return "Hi "+name})()'),
   Q('z14', 'Select ALL correct ways to define a function that doubles x.', ['function d(x) { return x * 2; }', 'const d = x => x * 2;', 'const d = (x) => { x * 2 };', 'const d = function (x) { return x * 2; };'], [0, 1, 3], 'The third has braces but no return, so it returns undefined.'),
   Q('z15', 'In Gargey, screens are functions that return what?', ['A string of HTML', 'A number', 'Nothing', 'A database row'], 0, 'Every screen function builds an HTML string; the router puts it on the page.'),
  ]},
 {'id': 'p4', 'title': '📚 Arrays', 'note': [
   'An array is an ordered list: const a = [10, 20, 30]. Indexes start at 0, so a[0] is 10 and a.length is 3.',
   'push adds to the end; slice copies a part without changing the original; includes checks membership.',
   'map makes a new array by transforming each item; filter keeps items that pass a test; join glues items into one string. These three build almost every Gargey screen.'],
  'qs': [
   Q('z16', 'What does [10, 20, 30][1] give?', ['20', '10', '30', 'undefined'], 0, 'Indexes start at 0, so index 1 is the second item.', '[10, 20, 30][1]', chk='[10,20,30][1]'),
   Q('z17', 'What does this give?', ['[2,4,6]', '[1,2,3]', '12', '[2,4,6,1,2,3]'], 0, 'map returns a new array with each item doubled.', '[1, 2, 3].map(x => x * 2)', chk='[1,2,3].map(x=>x*2)'),
   Q('z18', 'What does this give?', ['a-b-c', 'a,b,c', 'abc', '["a","b","c"]'], 0, 'join puts the separator between items.', '["a", "b", "c"].join("-")', chk='["a","b","c"].join("-")'),
   Q('z19', 'What does this give?', ['[3,4]', '[1,2]', '[3,4,5]', '[2,3]'], 0, 'filter keeps items for which the test is true.', '[1, 2, 3, 4].filter(x => x > 2)', chk='[1,2,3,4].filter(x=>x>2)'),
   Q('z20', 'Select ALL methods that do NOT change the original array.', ['map', 'filter', 'slice', 'push', 'sort'], [0, 1, 2], 'push and sort change the array in place; map, filter and slice return new arrays.'),
  ]},
 {'id': 'p5', 'title': '🗂️ Objects', 'note': [
   'An object groups named values: const S = { xp: 5, streak: 2 }. Read with S.xp or S["xp"] (brackets let you use a variable as the key).',
   'Object.keys(o) lists the keys. Object.assign({}, a, b) makes a new object with a\'s keys, then b\'s on top. The spread form {...a, ...b} does the same.',
   'Gargey\'s whole saved progress is one object S; progress per item is stored as done[id] = 1.'],
  'qs': [
   Q('z21', 'What does this give?', ['5', 'undefined', 'xp', 'An error'], 0, 'Brackets with a variable read the property named by its value.', 'const S = { xp: 5 };\nconst k = "xp";\nS[k]', chk='(()=>{const S={xp:5};const k="xp";return S[k]})()'),
   Q('z22', 'What does this give?', ['["a","b"]', '[1,2]', '2', '{"a":1,"b":2}'], 0, 'Object.keys returns the keys as an array of strings.', 'Object.keys({ a: 1, b: 2 })', chk='Object.keys({a:1,b:2})'),
   Q('z23', 'What does this give?', ['{"xp":9,"dc":1}', '{"xp":5,"dc":1}', '{"xp":9}', '{"dc":1,"xp":5}'], 0, 'Later objects win: xp from the second object replaces 5.', 'Object.assign({}, { xp: 5, dc: 1 }, { xp: 9 })', chk='Object.assign({},{xp:5,dc:1},{xp:9})'),
   Q('z24', 'What does reading a missing property give?', ['undefined', 'null', '0', 'An error'], 0, 'Missing properties are undefined (not an error), which is why S.gym || {...} works for creating defaults.', 'const S = {};\nS.gym', chk='(()=>{const S={};return S.gym})()'),
   Q('z25', 'Select ALL ways to read the xp field of S.', ['S.xp', 'S["xp"]', 'S[xp] (with no variable named xp)', 'S.get("xp")'], [0, 1], 'S[xp] uses a variable xp (an error if it does not exist); plain objects have no get method.'),
  ]},
 {'id': 'p6', 'title': '🔁 Control flow', 'note': [
   'if / else if / else choose a branch. for (let i = 0; i < n; i++) counts; for (const x of arr) walks an array\'s VALUES; for (const k in obj) walks an object\'s KEYS.',
   'while (cond) repeats while the condition is true. break leaves a loop; continue skips to the next round.',
   'return inside a function leaves the function immediately, a common way to handle special cases first ("guard clauses").'],
  'qs': [
   Q('z26', 'What does this give?', ['6', '3', '0', '123'], 0, 'for…of walks the values 1, 2, 3 and adds them.', 'let s = 0;\nfor (const x of [1, 2, 3]) s += x;\ns', chk='(()=>{let s=0;for(const x of [1,2,3])s+=x;return s})()'),
   Q('z27', 'What does this give?', ['ab', '01', 'a1b2', '[a,b]'], 0, 'for…in walks an object\'s keys.', 'let s = "";\nfor (const k in { a: 1, b: 2 }) s += k;\ns', chk='(()=>{let s="";for(const k in {a:1,b:2})s+=k;return s})()'),
   Q('z28', 'How many times does the body run?', ['3', '4', '2', 'Forever'], 0, 'i takes 0, 1, 2; at 3 the condition i < 3 is false.', 'for (let i = 0; i < 3; i++) { /* body */ }', chk='(()=>{let c=0;for(let i=0;i<3;i++)c++;return c})()'),
   Q('z29', 'What does this give?', ['3', '5', '4', '10'], 0, 'break stops the loop when i reaches 3.', 'let i = 0;\nwhile (true) { if (i === 3) break; i++; }\ni', chk='(()=>{let i=0;while(true){if(i===3)break;i++}return i})()'),
   Q('z30', 'Select ALL statements that are true.', ['for…of gives array values', 'for…in gives object keys', 'continue leaves the loop completely', 'return inside a loop in a function leaves the function'], [0, 1, 3], 'continue only skips the rest of the current round; break leaves the loop.'),
  ]},
 {'id': 'p7', 'title': '🔤 Strings & regex', 'note': [
   'Strings have methods that return NEW strings: toUpperCase, trim, slice, padStart, replace. indexOf finds a position (−1 if missing).',
   'A regular expression describes a text pattern: /\\d+/ is one or more digits, ^ is the start, $ is the end, \\s is any space. The g flag means "every match".',
   'regex.test(text) answers yes/no; text.replace(regex, x) substitutes. The C++ gym checks your typed lines with exactly these.'],
  'qs': [
   Q('z31', 'What does this give?', ['a+b+c', 'a+b-c', 'a-b-c', 'abc'], 0, 'With /g, every "-" is replaced.', '"a-b-c".replace(/-/g, "+")', chk='"a-b-c".replace(/-/g,"+")'),
   Q('z32', 'What does this give?', ['a+b-c', 'a+b+c', 'a-b-c', 'a+-b-c'], 0, 'Without /g, only the first match is replaced.', '"a-b-c".replace(/-/, "+")', chk='"a-b-c".replace(/-/,"+")'),
   Q('z33', 'What does this give?', ['true', 'false', '0', 'null'], 0, '^cin>> requires the text to START with cin>>.', '/^cin>>/.test("cin>>n;")', chk='/^cin>>/.test("cin>>n;")'),
   Q('z34', 'What does this give?', ['3', '2', '-1', '4'], 0, 'indexOf gives the first position (counting from 0) where ":" appears.', '"gsy:pds".indexOf(":")', chk='"gsy:pds".indexOf(":")'),
   Q('z35', 'Select ALL texts that /^\\d+$/ matches.', ['"42"', '"007"', '"4 2"', '"x9"'], [0, 1], 'It needs digits only, from start to end: a space or letter breaks it.'),
  ]},
 {'id': 'p8', 'title': '🌐 JSON, errors & the page', 'note': [
   'JSON is text that looks like objects: JSON.stringify(obj) makes text, JSON.parse(text) makes the object again. localStorage only stores text, so Gargey saves JSON.',
   'try { risky } catch (e) { fallback } stops an error from crashing the app: JSON.parse of broken text throws.',
   'The page: element.innerHTML = "<b>…</b>" replaces what is inside an element; addEventListener("click", fn) runs fn on clicks; el.dataset.go reads a data-go attribute; e.target.closest("[data-go]") finds the nearest such element.'],
  'qs': [
   Q('z36', 'What does this give?', ['{"xp":5}', '{xp:5}', '[object Object]', 'xp=5'], 0, 'JSON puts quotes around keys and strings.', 'JSON.stringify({ xp: 5 })', chk='JSON.stringify({xp:5})'),
   Q('z37', 'What does this give?', ['fallback', 'undefined', '{broken', 'An uncaught error'], 0, 'JSON.parse throws on invalid text; catch returns the fallback.', 'let v;\ntry { v = JSON.parse("{broken"); }\ncatch (e) { v = "fallback"; }\nv', chk='(()=>{let v;try{v=JSON.parse("{broken")}catch(e){v="fallback"}return v})()'),
   Q('z38', 'What does el.dataset.go give for <button data-go="gym">?', ['gym', 'data-go', 'button', 'undefined'], 0, 'dataset exposes data-* attributes without the data- prefix.'),
   Q('z39', 'Why does Gargey use one click listener on the whole document instead of one per button?', ['Buttons are redrawn all the time; one delegated listener handles every button ever drawn', 'Browsers allow only one listener', 'It makes clicks faster to type', 'Buttons cannot have listeners'], 0, 'This is event delegation: the listener lives on a parent that never changes.'),
   Q('z40', 'Select ALL that are true about innerHTML.', ['Setting it replaces the element\'s contents', 'Untrusted text must be escaped before going into it', 'It runs any <script> tag you insert, always', 'Old event listeners on replaced children are gone'], [0, 1, 3], 'Scripts inserted via innerHTML do not run (but other tricks like onerror do, hence escaping).'),
  ]},
]

SDQ = {
 1: [Q('s1a', 'Why does Gargey escape text right before putting it into HTML?', ['To stop data from being run as HTML or script (XSS)', 'To make text load faster', 'To save storage space', 'To translate it'], 0, 'Escaping turns < > & " \' into harmless entities, so text is shown, never executed.'),
     Q('s1b', 'Where should escaping happen?', ['When building the HTML string, for every value', 'Only when saving to storage', 'Only for text typed by the user today', 'Nowhere, browsers do it automatically'], 0, 'Escape at output time, for every value, so nothing slips through.'),
     Q('s1c', 'Why store days as "YYYY-MM-DD" strings?', ['They compare with === and sort correctly', 'They use less memory than numbers', 'Browsers require it', 'They include the time zone'], 0, 'Fixed-width year-month-day strings sort in date order and are easy to compare.')],
 2: [Q('s2a', 'What does "UI = f(state)" mean?', ['The screen is computed from the data; change the data and draw again', 'The UI is a mathematical formula', 'Each button keeps its own state', 'The UI never changes'], 0, 'Data-driven rendering: screens are functions of state, like React.'),
     Q('s2b', 'Adding 33 GATE lessons needed no new screens. Which design made that possible?', ['Content is data rendered by generic screen functions', 'Each lesson has its own HTML file', 'A server generates pages', 'Lessons are images'], 0, 'Data-driven UI: one renderer, many lessons.'),
     Q('s2c', 'What is the main cost of re-drawing the whole screen on every change?', ['Focus and scroll position are lost unless restored', 'It needs a server', 'It breaks localStorage', 'It cannot show images'], 0, 'Frameworks use DOM diffing to avoid exactly this.')],
 3: [Q('s3a', 'Where does Gargey keep your progress?', ['In one state object saved to localStorage as JSON', 'On a server database', 'In cookies sent to Google', 'In the APK file'], 0, 'Client-side state: one object, one storage key.'),
     Q('s3b', 'A new version adds S.gym. How do old saves keep working?', ['Defaults are merged under saved data and missing parts are created lazily', 'Old saves are deleted', 'Users must reinstall', 'A server migrates them'], 0, 'Schema evolution without migrations.'),
     Q('s3c', 'Which is a real limit of localStorage?', ['About 5 MB per site, one device, cleared with browser data', 'It can store only numbers', 'It works only online', 'It is shared by every website'], 0, 'That is why the notebook is capped at 400 entries.')],
 4: [Q('s4a', 'What makes Gargey a single-page app?', ['Screens are functions swapped by a router; no new page is loaded', 'It has only one screen', 'It is one line of code', 'It uses one font'], 0, 'SPA: navigation happens inside one loaded page.'),
     Q('s4b', 'Why one click listener on the document?', ['Event delegation: it handles buttons drawn later, too', 'It is required by Android', 'It blocks double taps', 'It saves battery by sleeping'], 0, 'Buttons come and go; the document stays.'),
     Q('s4c', 'How does the Android Back key reach the app?', ['A history guard entry is popped; popstate presses the screen\'s own Back', 'Android sends an email', 'The app polls the key every second', 'It cannot; Back always exits'], 0, 'Plus onBackPressed calling webView.goBack().')],
 5: [Q('s5a', 'Why is arr.sort(() => Math.random() - 0.5) a bad shuffle?', ['Some orders come out more often than others (biased)', 'It is too slow for 4 items', 'It changes the array type', 'It only works on numbers'], 0, 'Fisher–Yates gives every order equal probability.'),
     Q('s5b', 'The gym cannot run C++ on the phone. How are its checks trusted?', ['g++ compiles every accepted answer and mistake at build time', 'Users vote on answers', 'The checks are random', 'A server runs each answer'], 0, 'Move expensive checking to build time.'),
     Q('s5c', 'One quiz engine serves lessons, PYQs, interview cards and the gym. What principle is this?', ['Reuse through a shared data format (steps)', 'Copy-paste for each section', 'One screen per question', 'Hard-coded questions'], 0, 'New question banks are just data.')],
 6: [Q('s6a', 'In the Mistake Notebook, after which reviews does an item become mastered?', ['Three correct reviews in a row (1, 3, 7 days)', 'One correct review', 'Ten wrong answers', 'After a week, automatically'], 0, 'Leitner boxes: each success moves it further; a miss sends it back.'),
     Q('s6b', 'Why are notebook days stored as integers?', ['"Due" becomes a number comparison and sorting is trivial', 'Strings are not allowed in JSON', 'To hide them from users', 'Integers never overflow'], 0, 'Days since a fixed date make arithmetic easy.'),
     Q('s6c', 'Why cap the notebook at 400 entries?', ['So localStorage never fills up; mastered items are dropped first', 'Phones cannot count past 400', 'To make reviews harder', 'Google requires it'], 0, 'Design for the storage limit.')],
 7: [Q('s7a', 'Keyboard, touch and controller all drive the same menu. Which design allows that?', ['Map every device to the same actions (up/down/ok/back)', 'Write the menu three times', 'Only support one device', 'Use a server'], 0, 'Separate input from intent.'),
     Q('s7b', 'Why is the controller read by polling instead of events?', ['The Gamepad API gives state, not events; you read it every frame', 'Events are slower', 'Polling saves battery', 'Controllers cannot be read otherwise in C++'], 0, 'Compare frames to detect new presses.'),
     Q('s7c', 'Holding A for half a second should press once. How?', ['Act only when a button is down now and was up in the previous frame', 'Ignore A completely', 'Wait 5 seconds', 'Count to 30'], 0, 'Edge detection.')],
 8: [Q('s8a', 'Why compute dry-run traces and g++ results at build time?', ['The phone only displays them; no compiler is needed on the device', 'Build time is free on phones', 'It makes the file smaller', 'Users prefer it'], 0, 'Build time vs run time.'),
     Q('s8b', 'What does a verify script failing do?', ['Stops the release until it is fixed (0 fails required)', 'Nothing', 'Deletes the content', 'Sends an email to users'], 0, 'A release gate, like CI.'),
     Q('s8c', 'What is the main trade-off of shipping one 5 MB HTML file?', ['Works fully offline, but every update ships the whole file', 'Needs fast internet always', 'Cannot run on Android', 'Cannot store progress'], 0, 'Offline-first at the cost of update size.')],
 'sys': [
     Q('g1', 'Gargey Codes has no backend. Which is a consequence?', ['Progress does not sync between devices', 'It cannot work offline', 'It needs a login', 'Lessons load from a server'], 0, 'Client-only means private and offline, but no sync.'),
     Q('g2', 'Data flows action → state → view. What is this called?', ['Unidirectional data flow', 'Two-way binding', 'Polling', 'Sharding'], 0, 'The loop React, Redux, Vue and Elm formalise.'),
     Q('g3', 'To add accounts and sync for a million users, what keeps API servers easy to scale?', ['Make them stateless; keep state in the database and cache', 'Store sessions in each server\'s memory', 'Use one big server', 'Store progress in the HTML file'], 0, 'Stateless servers behind a load balancer scale horizontally.'),
     Q('g4', 'Leaderboards are read constantly and change rarely. Where should they live?', ['In a cache like Redis, in front of the database', 'Only in localStorage', 'In emails', 'In the CDN as images'], 0, 'Cache hot, read-heavy data.'),
     Q('g5', 'Sending a weekly email to every user should not slow down the app. What do you use?', ['A queue processed by background workers', 'The load balancer', 'localStorage', 'The CDN'], 0, 'Queues decouple slow work from user requests.'),
     Q('g6', 'Select ALL that a CDN is good for.', ['Serving the static app files close to users', 'Caching lesson content', 'Storing each user\'s private progress', 'Running the quiz logic'], [0, 1], 'CDNs serve static, shareable files; private progress belongs in the database.'),
     Q('g7', 'One database machine is full. Splitting users across machines by user id is called…', ['Sharding', 'Caching', 'Polling', 'Escaping'], 0, 'Shard by a key that spreads load evenly.'),
     Q('g8', 'Which keeps working when the network drops?', ['An offline-first client that syncs later', 'A server-rendered page', 'A login screen', 'A WebSocket'], 0, 'Treat the network as optional.')],
}
