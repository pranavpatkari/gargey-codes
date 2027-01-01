"""⚡ Surprise Drops (v1.28): string-extraction challenges solved with different data structures (arrays, hashmaps,
sets, stacks, two pointers, sliding windows). In Foundations they interrupt a chapter at a random step: a short concept
card, then one challenge that must be solved before the chapter continues, so students cannot skim. Python steps are the
base; C++ and Java versions go through langkit. Checked by verify17.py."""
from content16 import O, C
from langkit import cpp, cmain, java, code, out

DROPS = []


def D(id, title, ds, emoji, points, s):
    s['id'] = id + '_s1'
    DROPS.append({'id': id, 'title': title, 'ds': ds, 'emoji': emoji, 'points': points, 'steps': [s]})


# ------------------------------------------------------------------------------------------------ arrays
D('dr1', 'Extract the digits with an ARRAY', 'Array / list', '📚',
  ['Walk the string one character at a time and COLLECT the ones you want into an array (Python list, C++ vector, Java ArrayList).',
   'Test characters with ch.isdigit() (Python), isdigit((unsigned char)ch) (C++), Character.isDigit(ch) (Java).',
   'Collecting first and processing later keeps the steps separate and easy to debug.'],
  C('Collect the digits', 'Keep every digit of the text in the list digits.', 's = "lvl9gargey42"\ndigits = []\nfor ch in s:\n    if ch.isdigit():\n        @@\nprint("".join(digits))',
    'Add ch to the end of digits.', 'digits.append(ch)', [(r'^digits\.append\(ch\)$', 'digits.append(ch)')], 'Output: 942.', wrong=['digits = ch']))
code('dr1_s1', 'cpp', cpp(cmain('string s = "lvl9gargey42";\nvector<char> digits;\nfor (char ch : s)\n    if (isdigit((unsigned char)ch))\n        @@\nfor (char d : digits) cout << d;\ncout << endl;')), 'digits.push_back(ch);',
     [(r'^digits\.(push_back|emplace_back)\(ch\);$', 'digits.push_back(ch);')], task='Add ch to the end of digits.', why='Output: 942.', wrong=['digits = ch;'])
code('dr1_s1', 'java', java('', 'String s = "lvl9gargey42";\nList<Character> digits = new ArrayList<>();\nfor (char ch : s.toCharArray())\n    if (Character.isDigit(ch))\n        @@\nSystem.out.println(digits);'), 'digits.add(ch);',
     [(r'^digits\.add\(ch\);$', 'digits.add(ch);')], task='Add ch to the end of digits.', why='Output: [9, 4, 2].', wrong=['digits = ch;'])

D('dr2', 'Extract the LAST word with an ARRAY', 'Split into an array', '🔪',
  ['Splitting turns one string into an ARRAY of words: s.split() in Python, istringstream >> in C++, s.split(" ") in Java.',
   'Once it is an array, extraction is just indexing: the first word is [0], the last is [-1] in Python, back() in C++, [length - 1] in Java.'],
  C('The last word', 'words holds every word of the sentence.', 's = "learn code daily"\nwords = s.split()\n@@\nprint(last)', 'Set last to the final word (one line).', 'last = words[-1]',
    [(r'^last=words\[(-1|len\(words\)-1)\]$', 'last = words[-1]')], 'Output: daily.', alts=['last = words[len(words) - 1]'], wrong=['last = words[0]']))
code('dr2_s1', 'cpp', cpp(cmain('string s = "learn code daily", w;\nistringstream in(s);\nvector<string> words;\nwhile (in >> w) words.push_back(w);\n@@\ncout << last << endl;')), 'string last = words.back();',
     [(r'^(string|auto) last=words(\.back\(\)|\[words\.size\(\)-1\]);$', 'string last = words.back();')], task='Declare string last = the final word.', why='Output: daily.', alts=['string last = words[words.size() - 1];'], wrong=['string last = words[0];'])
code('dr2_s1', 'java', java('', 'String s = "learn code daily";\nString[] words = s.split(" ");\n@@\nSystem.out.println(last);'), 'String last = words[words.length - 1];',
     [(r'^(string|var) last=words\[words\.length-1\];$', 'String last = words[words.length - 1];')], task='Declare String last = the final word.', why='Output: daily.', wrong=['String last = words[words.length];'])

D('dr3', 'Extract the INITIALS with an ARRAY of words', 'Array of words', '🔠',
  ['Split into words, then take the first character of each word: w[0] (Python, C++) or w.charAt(0) (Java).',
   'Build the result piece by piece: initials += … works on strings in all three languages (Java: use StringBuilder in big loops).',
   'Upper case: c.upper() in Python, toupper(c) in C++ (it returns an int, so cast it to char), Character.toUpperCase(c) in Java.'],
  C('Grab the initials', 'Add the upper-cased first letter of each word.', 'initials = ""\nfor w in "learn every day".split():\n    @@\nprint(initials)', 'Add the upper-case first letter of w to initials.', 'initials += w[0].upper()',
    [(r'^initials(\+=|=initials\+)w\[0\]\.upper\(\)$', 'initials += w[0].upper()')], 'Output: LED.', wrong=['initials = w[0]']))
code('dr3_s1', 'cpp', cpp(cmain('string initials, w;\nistringstream in("learn every day");\nwhile (in >> w)\n    @@\ncout << initials << endl;')), 'initials += (char)toupper(w[0]);',
     [(r'^initials\+=(\(char\) ?|char\(|static_cast<char>\()(std::)?toupper\(w\[0\]\)\)?;$', 'initials += (char)toupper(w[0]);')], task='Add the upper-case first letter of w to initials (cast toupper\'s int result to char).',
     why='Without the cast you would append the NUMBER\'s character code in some contexts, which is a classic surprise. Output: LED.', wrong=['initials += w[0];'])
code('dr3_s1', 'java', java('', 'String initials = "";\nfor (String w : "learn every day".split(" "))\n    @@\nSystem.out.println(initials);'), 'initials += Character.toUpperCase(w.charAt(0));',
     [(r'^initials(\+=|=initials\+)character\.touppercase\(w\.charat\(0\)\);$', 'initials += Character.toUpperCase(w.charAt(0));')], task='Add the upper-case first letter of w to initials.', why='Output: LED.', wrong=['initials += w;'])

D('dr4', 'Extract the HASHTAGS with an ARRAY filter', 'Filter into an array', '#️⃣',
  ['Filtering = keep only the items that pass a test: w.startswith("#") (Python), w[0] == \'#\' (C++), w.startsWith("#") (Java).',
   'Python can do it in one line with a list comprehension: [w for w in words if test]. C++ and Java use a loop plus push_back / add.'],
  C('Keep the hashtags', 'Keep only the words that start with #.', 's = "#gate prep #dsa grind #sigma"\n@@\nprint(tags)', 'Build tags with a list comprehension over s.split() keeping words that start with "#".', 'tags = [w for w in s.split() if w.startswith("#")]',
    [(r'^tags=\[(\w+) for \1 in s\.split\(\) ?if \1(\.startswith\("#"\)|\[0\]=="#")\]$', 'tags = [w for w in s.split() if w.startswith("#")]')], "Output: ['#gate', '#dsa', '#sigma'].", wrong=['tags = s.split()']))
code('dr4_s1', 'cpp', cpp(cmain('istringstream in("#gate prep #dsa grind #sigma");\nvector<string> tags;\nstring w;\nwhile (in >> w)\n    @@\nfor (auto& t : tags) cout << t << " ";\ncout << endl;')), "if (w[0] == '#') tags.push_back(w);",
     [(r'^if\((w\[0\]=="#"|w\.front\(\)=="#"|w\.rfind\("#",0\)==0|w\.starts_with\("#"\))\)tags\.(push_back|emplace_back)\(w\);$', "if (w[0] == '#') tags.push_back(w);")], task="One line: if w starts with '#', push it onto tags.", why='Output: #gate #dsa #sigma.', wrong=['tags.push_back(w);'])
code('dr4_s1', 'java', java('', 'List<String> tags = new ArrayList<>();\nfor (String w : "#gate prep #dsa grind #sigma".split(" "))\n    @@\nSystem.out.println(tags);'), 'if (w.startsWith("#")) tags.add(w);',
     [(r'^if\((w\.startswith\("#"\)|w\.charat\(0\)=="#")\)tags\.add\(w\);$', 'if (w.startsWith("#")) tags.add(w);')], task='One line: if w starts with "#", add it to tags.', why='Output: [#gate, #dsa, #sigma].', wrong=['tags.add(w);'])

# ------------------------------------------------------------------------------------------------ hashmaps
D('dr5', 'Extract character COUNTS with a HASHMAP', 'Hashmap: char → count', '🗺️',
  ['A hashmap stores key → value pairs with O(1) average lookups: dict in Python, unordered_map / map in C++, HashMap / TreeMap in Java.',
   'Counting pattern: count[ch] = count.get(ch, 0) + 1 (Python); count[ch]++ (C++, where a missing key starts at 0); count.merge(ch, 1, Integer::sum) (Java).',
   'Ordered maps (C++ map, Java TreeMap) print keys in sorted order; Python dicts keep insertion order.'],
  O('What does this print?', 'count = {}\nfor ch in "banana":\n    count[ch] = count.get(ch, 0) + 1\nprint(count)', ["{'b': 1, 'a': 3, 'n': 2}", "{'a': 3, 'b': 1, 'n': 2}", "{'b': 1, 'a': 1, 'n': 1}", "{'banana': 1}"], 0,
    'Python dicts remember insertion order: b first, then a, then n.'))
out('dr5_s1', 'cpp', cpp(cmain('map<char, int> count;\nfor (char ch : string("banana")) count[ch]++;\nfor (auto& [k, v] : count) cout << k << v << " ";\ncout << endl;')), ['a3 b1 n2 ', 'b1 a3 n2 ', 'a1 b1 n1 ', 'a3 n2 b1 '],
    e='std::map keeps its keys sorted: a, b, n.')
out('dr5_s1', 'java', java('', 'Map<Character, Integer> count = new TreeMap<>();\nfor (char ch : "banana".toCharArray()) count.merge(ch, 1, Integer::sum);\nSystem.out.println(count);'), ['{a=3, b=1, n=2}', '{b=1, a=3, n=2}', '{a=1, b=1, n=1}', '{banana=1}'],
    e='TreeMap keeps its keys sorted: a, b, n.')

D('dr6', 'Extract the FIRST UNIQUE character with a HASHMAP', 'Hashmap, two passes', '🦄',
  ['Pass 1: count every character in a hashmap. Pass 2: walk the string again and return the first character whose count is 1.',
   'Two O(n) passes is still O(n). Checking each character against all the others would be O(n²).'],
  C('Spot the unique one', 'count already holds how often each character appears.', 'from collections import Counter\ns = "swiss"\ncount = Counter(s)\nfor ch in s:\n    @@\n        print(ch)\n        break',
    'Write the if line: ch appears exactly once.', 'if count[ch] == 1:', [(r'^if count\[ch\]==1:$', 'if count[ch] == 1:')], 'Output: w.', wrong=['if count[ch] > 1:']))
code('dr6_s1', 'cpp', cpp(cmain('string s = "swiss";\nunordered_map<char, int> count;\nfor (char ch : s) count[ch]++;\nfor (char ch : s)\n    @@ {\n        cout << ch << endl;\n        break;\n    }'.replace('    @@ {', '    @@'))), 'if (count[ch] == 1) {',
     [(r'^if\(count\[ch\]==1\)\{$', 'if (count[ch] == 1) {')], task='Write the if line, ending with {: ch appears exactly once.', why='Output: w.', wrong=['if (count[ch] > 1) {'])
code('dr6_s1', 'java', java('', 'String s = "swiss";\nMap<Character, Integer> count = new HashMap<>();\nfor (char ch : s.toCharArray()) count.merge(ch, 1, Integer::sum);\nfor (char ch : s.toCharArray())\n    @@\n        System.out.println(ch);\n        break;\n    }'), 'if (count.get(ch) == 1) {',
     [(r'^if\(count\.get\(ch\)==1\)\{$', 'if (count.get(ch) == 1) {')], task='Write the if line, ending with {: ch appears exactly once.', why='Integer == 1 unboxes and compares the value. Output: w.', wrong=['if (count.get(ch) > 1) {'])

D('dr7', 'Extract KEY=VALUE pairs into a HASHMAP', 'Hashmap: parse settings', '⚙️',
  ['Text like "name=Gargey;lvl=9" is a list of pairs: split on ";" to get the pairs, then split each pair on "=" into a key and a value.',
   'Store them in a hashmap so any setting can be extracted instantly by name: info["lvl"], info.at("lvl") or info.get("lvl").'],
  C('Store the pair', 'k and v come from splitting one pair on "=".', 'info = {}\nfor pair in "name=Gargey;lvl=9;class=sigma".split(";"):\n    k, v = pair.split("=")\n    @@\nprint(info["lvl"], info["class"])',
    'Store v under the key k.', 'info[k] = v', [(r'^info\[k\]=v$', 'info[k] = v')], 'Output: 9 sigma.', wrong=['info[v] = k']))
code('dr7_s1', 'cpp', cpp(cmain('map<string, string> info;\nstringstream ss("name=Gargey;lvl=9;class=sigma");\nstring pair;\nwhile (getline(ss, pair, \';\')) {\n    size_t eq = pair.find(\'=\');\n    string k = pair.substr(0, eq), v = pair.substr(eq + 1);\n    @@\n}\ncout << info["lvl"] << " " << info["class"] << endl;')), 'info[k] = v;',
     [(r'^(info\[k\]=v|info\.insert\(\{k,v\}\)|info\.emplace\(k,v\));$', 'info[k] = v;')], task='Store v under the key k.', why='Output: 9 sigma.', alts=['info.emplace(k, v);'], wrong=['info[v] = k;'])
code('dr7_s1', 'java', java('', 'Map<String, String> info = new HashMap<>();\nfor (String pair : "name=Gargey;lvl=9;class=sigma".split(";")) {\n    String[] kv = pair.split("=");\n    @@\n}\nSystem.out.println(info.get("lvl") + " " + info.get("class"));'), 'info.put(kv[0], kv[1]);',
     [(r'^info\.put\(kv\[0\],kv\[1\]\);$', 'info.put(kv[0], kv[1]);')], task='Store kv[1] under the key kv[0].', why='Output: 9 sigma.', wrong=['info.put(kv[1], kv[0]);'])

D('dr8', 'Extract the MOST FREQUENT word with a HASHMAP', 'Hashmap: word → count', '🏆',
  ['Split the text into words, count each word in a hashmap, then pick the key with the largest count.',
   'Python: max(freq, key=freq.get). C++: loop over the map keeping the best. Java: Collections.max(freq.entrySet(), Map.Entry.comparingByValue()).'],
  C('Count a word', 'freq maps each word to how often it appears.', 'freq = {}\nfor w in "rizz is rizz and aura is aura rizz".split():\n    @@\nprint(max(freq, key=freq.get), freq["rizz"])',
    'Add one to w\'s count (0 if new).', 'freq[w] = freq.get(w, 0) + 1', [(r'^freq\[w\]=freq\.get\(w,0\)\+1$', 'freq[w] = freq.get(w, 0) + 1')], 'Output: rizz 3.', wrong=['freq[w] = 1']))
code('dr8_s1', 'cpp', cpp(cmain('map<string, int> freq;\nistringstream in("rizz is rizz and aura is aura rizz");\nstring w, best;\nwhile (in >> w)\n    @@\nfor (auto& [k, v] : freq) if (best.empty() || v > freq[best]) best = k;\ncout << best << " " << freq["rizz"] << endl;')), 'freq[w]++;',
     [(r'^(freq\[w\]\+\+|\+\+freq\[w\]|freq\[w\]\+=1);$', 'freq[w]++;')], task="Add one to w's count.", why='Output: rizz 3.', alts=['++freq[w];'], wrong=['freq[w] = 1;'])
code('dr8_s1', 'java', java('', 'Map<String, Integer> freq = new HashMap<>();\nfor (String w : "rizz is rizz and aura is aura rizz".split(" "))\n    @@\nString best = Collections.max(freq.entrySet(), Map.Entry.comparingByValue()).getKey();\nSystem.out.println(best + " " + freq.get("rizz"));'), 'freq.merge(w, 1, Integer::sum);',
     [(r'^freq\.(merge\(w,1,integer::sum\)|put\(w,freq\.getordefault\(w,0\)\+1\));$', 'freq.merge(w, 1, Integer::sum);')], task="Add one to w's count.", why='Output: rizz 3.', alts=['freq.put(w, freq.getOrDefault(w, 0) + 1);'], wrong=['freq.put(w, 1);'])

D('dr9', 'Extract GROUPS of words with a HASHMAP of lists', 'Hashmap: key → list', '🧺',
  ['The value in a hashmap can be a whole LIST. Group words by a key (here their first letter) by appending each word to its key\'s list.',
   'Create the list the first time: setdefault(key, []).append(w) in Python; groups[key].push_back(w) in C++ (operator[] creates an empty vector); computeIfAbsent(key, k -> new ArrayList<>()).add(w) in Java.'],
  C('Group by first letter', 'Put w in the list for its first letter.', 'groups = {}\nfor w in "apple avocado banana blueberry cherry".split():\n    @@\nprint(groups)', 'Append w to the list stored under w[0], creating it if needed (one line).', 'groups.setdefault(w[0], []).append(w)',
    [(r'^groups\.setdefault\(w\[0\],\[\]\)\.append\(w\)$', 'groups.setdefault(w[0], []).append(w)')], "Output: {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}.", wrong=['groups[w[0]] = w']))
code('dr9_s1', 'cpp', cpp(cmain('map<char, vector<string>> groups;\nistringstream in("apple avocado banana blueberry cherry");\nstring w;\nwhile (in >> w)\n    @@\nfor (auto& [k, ws] : groups) {\n    cout << k << ":";\n    for (auto& x : ws) cout << " " << x;\n    cout << endl;\n}')), 'groups[w[0]].push_back(w);',
     [(r'^groups\[w\[0\]\]\.(push_back|emplace_back)\(w\);$', 'groups[w[0]].push_back(w);')], task='Append w to the vector stored under w[0] (operator[] creates it if missing).', why='Output: a: apple avocado / b: banana blueberry / c: cherry.', wrong=['groups[w[0]] = w;'])
code('dr9_s1', 'java', java('', 'Map<Character, List<String>> groups = new TreeMap<>();\nfor (String w : "apple avocado banana blueberry cherry".split(" "))\n    @@\nSystem.out.println(groups);'), 'groups.computeIfAbsent(w.charAt(0), k -> new ArrayList<>()).add(w);',
     [(r'^groups\.computeifabsent\(w\.charat\(0\),(\w+)->new arraylist<>\(\)\)\.add\(w\);$', 'groups.computeIfAbsent(w.charAt(0), k -> new ArrayList<>()).add(w);')], task='Append w to the list stored under w.charAt(0), creating it if needed (computeIfAbsent).',
     why='Output: {a=[apple, avocado], b=[banana, blueberry], c=[cherry]}.', wrong=['groups.put(w.charAt(0), List.of(w));'])

# ------------------------------------------------------------------------------------------------ sets, stacks, pointers, windows
D('dr10', 'Extract UNIQUE characters with a SET', 'Set', '🎯',
  ['A set remembers what you have already seen and answers "seen before?" in O(1) on average.',
   'To keep the ORIGINAL order, walk the string and keep a character only the first time you see it (add it to the set at the same time).',
   'Python set / C++ unordered_set / Java HashSet. (Java\'s add returns false when the item was already there.)'],
  C('Keep first appearances', 'seen holds characters already kept.', 's = "programming"\nseen, out = set(), ""\nfor ch in s:\n    @@\n        seen.add(ch)\n        out += ch\nprint(out)',
    'Write the if line: ch has NOT been seen yet.', 'if ch not in seen:', [(r'^if ch not in seen:$', 'if ch not in seen:')], 'Output: progamin.', wrong=['if ch in seen:']))
code('dr10_s1', 'cpp', cpp(cmain('string s = "programming", out;\nunordered_set<char> seen;\nfor (char ch : s)\n    @@\n        seen.insert(ch);\n        out += ch;\n    }\ncout << out << endl;')), 'if (!seen.count(ch)) {',
     [(r'^if\((!seen\.count\(ch\)|seen\.count\(ch\)==0|seen\.find\(ch\)==seen\.end\(\))\)\{$', 'if (!seen.count(ch)) {')], task='Write the if line, ending with {: ch has NOT been seen yet.', why='Output: progamin.', wrong=['if (seen.count(ch)) {'])
code('dr10_s1', 'java', java('', 'String s = "programming";\nSet<Character> seen = new HashSet<>();\nStringBuilder out = new StringBuilder();\nfor (char ch : s.toCharArray())\n    @@\n        seen.add(ch);\n        out.append(ch);\n    }\nSystem.out.println(out);'), 'if (!seen.contains(ch)) {',
     [(r'^if\(!seen\.contains\(ch\)\)\{$', 'if (!seen.contains(ch)) {')], task='Write the if line, ending with {: ch has NOT been seen yet.', why='Output: progamin.', wrong=['if (seen.contains(ch)) {'])

D('dr11', 'Extract text INSIDE brackets with a STACK', 'Stack of positions', '🥞',
  ['Push the POSITION of every "(" onto a stack. At each ")", pop the matching "(" position and the text between them is one bracket group.',
   'The innermost group closes first, so groups come out from the inside out. That is LIFO doing the work for you.'],
  O('What does this print?', 's = "x(1(22)3)y"\nstack, groups = [], []\nfor i, ch in enumerate(s):\n    if ch == "(":\n        stack.append(i)\n    elif ch == ")":\n        start = stack.pop()\n        groups.append(s[start + 1:i])\nprint(groups)',
    ["['22', '1(22)3']", "['1(22)3', '22']", "['22', '13']", "['x', 'y']"], 0, 'The inner ")" comes first and pops the inner "(" position, so "22" is extracted before the outer group.'))
out('dr11_s1', 'cpp', cpp(cmain('string s = "x(1(22)3)y";\nvector<int> st;\nvector<string> groups;\nfor (int i = 0; i < (int)s.size(); i++) {\n    if (s[i] == \'(\') st.push_back(i);\n    else if (s[i] == \')\') {\n        int start = st.back();\n        st.pop_back();\n        groups.push_back(s.substr(start + 1, i - start - 1));\n    }\n}\nfor (auto& g : groups) cout << "[" << g << "]";\ncout << endl;')),
    ['[22][1(22)3]', '[1(22)3][22]', '[22][13]', '[x][y]'], e='substr takes a LENGTH: i − start − 1 characters between the brackets.')
out('dr11_s1', 'java', java('', 'String s = "x(1(22)3)y";\nDeque<Integer> st = new ArrayDeque<>();\nList<String> groups = new ArrayList<>();\nfor (int i = 0; i < s.length(); i++) {\n    if (s.charAt(i) == \'(\') st.push(i);\n    else if (s.charAt(i) == \')\') groups.add(s.substring(st.pop() + 1, i));\n}\nSystem.out.println(groups);'),
    ['[22, 1(22)3]', '[1(22)3, 22]', '[22, 13]', '[x, y]'])

D('dr12', 'Extract the trimmed text with TWO POINTERS', 'Two pointers', '👉',
  ['Put one pointer at each end. Move lo right while it sits on a space, and hi left while it sits on a space. What is between them is the trimmed text.',
   'This is exactly what strip() / trim() do inside, with no extra memory: O(n) time, O(1) space.'],
  O('What does this print?', 's = "   sigma grind  "\nlo, hi = 0, len(s) - 1\nwhile lo <= hi and s[lo] == " ":\n    lo += 1\nwhile hi >= lo and s[hi] == " ":\n    hi -= 1\nprint("[" + s[lo:hi + 1] + "]", lo, hi)',
    ['[sigma grind] 3 13', '[sigma grind ] 3 14', '[ sigma grind] 2 13', '[sigmagrind] 3 13'], 0, 'lo stops on "s" (index 3) and hi on "d" (index 13). The space INSIDE the text is kept. s[lo:hi + 1] includes hi.'))
out('dr12_s1', 'cpp', cpp(cmain('string s = "   sigma grind  ";\nint lo = 0, hi = (int)s.size() - 1;\nwhile (lo <= hi && s[lo] == \' \') lo++;\nwhile (hi >= lo && s[hi] == \' \') hi--;\ncout << "[" << s.substr(lo, hi - lo + 1) << "] " << lo << " " << hi << endl;')))
out('dr12_s1', 'java', java('', 'String s = "   sigma grind  ";\nint lo = 0, hi = s.length() - 1;\nwhile (lo <= hi && s.charAt(lo) == \' \') lo++;\nwhile (hi >= lo && s.charAt(hi) == \' \') hi--;\nSystem.out.println("[" + s.substring(lo, hi + 1) + "] " + lo + " " + hi);'))

D('dr13', 'Extract the longest REPEAT-FREE piece with a SLIDING WINDOW + HASHMAP', 'Sliding window + hashmap', '🪟',
  ['A sliding window is a [left, right] range that grows on the right and shrinks from the left. It is used for "longest / shortest substring such that …".',
   'A hashmap remembers the LAST position of each character. When a repeat shows up inside the window, jump left past its previous position.',
   'Each character enters and leaves the window at most once, so it is O(n) instead of checking every substring (O(n³)).'],
  O('Longest substring without repeating characters. What does this print?', 's = "abcabcbb"\nlast, left, best, start = {}, 0, 0, 0\nfor right, ch in enumerate(s):\n    if ch in last and last[ch] >= left:\n        left = last[ch] + 1\n    last[ch] = right\n    if right - left + 1 > best:\n        best, start = right - left + 1, left\nprint(best, s[start:start + best])',
    ['3 abc', '2 ab', '3 bca', '8 abcabcbb'], 0, 'The window never holds a repeat; "abc" is the first window of length 3, and later windows only tie it.'))
out('dr13_s1', 'cpp', cpp(cmain('string s = "abcabcbb";\nunordered_map<char, int> last;\nint left = 0, best = 0, start = 0;\nfor (int right = 0; right < (int)s.size(); right++) {\n    char ch = s[right];\n    if (last.count(ch) && last[ch] >= left) left = last[ch] + 1;\n    last[ch] = right;\n    if (right - left + 1 > best) { best = right - left + 1; start = left; }\n}\ncout << best << " " << s.substr(start, best) << endl;')))
out('dr13_s1', 'java', java('', 'String s = "abcabcbb";\nMap<Character, Integer> last = new HashMap<>();\nint left = 0, best = 0, start = 0;\nfor (int right = 0; right < s.length(); right++) {\n    char ch = s.charAt(right);\n    if (last.containsKey(ch) && last.get(ch) >= left) left = last.get(ch) + 1;\n    last.put(ch, right);\n    if (right - left + 1 > best) { best = right - left + 1; start = left; }\n}\nSystem.out.println(best + " " + s.substring(start, start + best));'))

D('dr14', 'Extract the MISSING letters with a 26-slot ARRAY', 'Array as a counter', '🔤',
  ['For lowercase letters, an array of 26 slots can replace a hashmap: slot = ch − \'a\' (C++/Java) or ord(ch) − ord("a") (Python).',
   'Mark every letter you see, then the slots still at 0 are the letters that are missing. It is faster and smaller than a hashmap for a fixed alphabet.'],
  O('How many of the 26 letters are MISSING from "hello world"?', 'seen = [False] * 26\nfor ch in "hello world":\n    if ch.isalpha():\n        seen[ord(ch) - ord("a")] = True\nprint(seen.count(False))',
    ['19', '7', '16', '26'], 0, '"hello world" uses only 7 different letters (h, e, l, o, w, r, d), so 26 − 7 = 19 are missing.'))
out('dr14_s1', 'cpp', cpp(cmain('bool seen[26] = {false};\nfor (char ch : string("hello world"))\n    if (isalpha((unsigned char)ch)) seen[ch - \'a\'] = true;\nint missing = 0;\nfor (bool b : seen) missing += !b;\ncout << missing << endl;')))
out('dr14_s1', 'java', java('', 'boolean[] seen = new boolean[26];\nfor (char ch : "hello world".toCharArray())\n    if (Character.isLetter(ch)) seen[ch - \'a\'] = true;\nint missing = 0;\nfor (boolean b : seen) if (!b) missing++;\nSystem.out.println(missing);'))
