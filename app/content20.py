"""C++ and Java versions of the 📖 Brainrot Story (v1.25): each chapter's program with '@@C' where the story choice
goes, the choices' code, and the language-specific steps. Checked by verify13.py."""
from langkit import cpp, cmain, java, story, step, code, out

JOIN = '''string join(const vector<string>& v, const string& sep) {
    string out;
    for (size_t i = 0; i < v.size(); i++) out += (i ? sep : "") + v[i];
    return out;
}'''

# ---------------------------------------------------------------------------------------------- st1 list
story('st1', 'cpp', cpp(cmain('''vector<string> bag = {"charger", "energy drink", "homework (not done)"};
@@C
cout << "slots used: " << bag.size() << endl;
cout << "last slot: " << bag.back() << endl;
if (find(bag.begin(), bag.end(), "homework (done)") != bag.end())
    cout << "consequence: Sir Kadak is shook. +aura" << endl;
else
    cout << "consequence: Sir Kadak says \\"see me after class\\" 💀" << endl;''')),
      ['bag.push_back("rizz manual");', 'bag.push_back("homework (done)");'])
story('st1', 'java', java('', '''List<String> bag = new ArrayList<>(List.of("charger", "energy drink", "homework (not done)"));
@@C
System.out.println("slots used: " + bag.size());
System.out.println("last slot: " + bag.get(bag.size() - 1));
if (bag.contains("homework (done)"))
    System.out.println("consequence: Sir Kadak is shook. +aura");
else
    System.out.println("consequence: Sir Kadak says \\"see me after class\\" 💀");'''),
      ['bag.add("rizz manual");', 'bag.add("homework (done)");'])
step('st1_s2', 'cpp', q='Which std::vector operations are O(1), no matter how big the bag gets? (Select all that apply.)',
     opts=['bag.push_back(x) (amortized O(1))', 'bag[2]', 'bag.pop_back()', 'bag.insert(bag.begin(), x)', 'find(bag.begin(), bag.end(), x)'], a=[0, 1, 2],
     e='push_back is amortized O(1): the vector sometimes doubles its capacity and copies, but on average each push is constant. insert at the front shifts every item, and find checks items one by one.')
step('st1_s2', 'java', q='Which ArrayList operations are O(1), no matter how big the bag gets? (Select all that apply.)',
     opts=['bag.add(x) (amortized O(1))', 'bag.get(2)', 'bag.remove(bag.size() - 1)', 'bag.add(0, x)', 'bag.contains(x)'], a=[0, 1, 2],
     e='add at the end is amortized O(1) (the backing array grows by about 1.5×). add(0, x) shifts everything, and contains checks items one by one with equals.')
out('st1_s3', 'cpp', cpp(cmain('''vector<string> bag = {"charger", "energy drink", "homework (not done)"};
bag.push_back("rizz manual");
bag.erase(bag.begin());
cout << bag[0] << " | " << bag.size() << endl;''')), e='push_back makes 4 items. erase(begin()) removes "charger", so slot 0 is now "energy drink" and there are 3 items.')
out('st1_s3', 'java', java('', '''List<String> bag = new ArrayList<>(List.of("charger", "energy drink", "homework (not done)"));
bag.add("rizz manual");
bag.remove(0);
System.out.println(bag.get(0) + " | " + bag.size());'''), e='add makes 4 items. remove(0) removes "charger", so index 0 is now "energy drink" and there are 3 items.')
code('st1_s4', 'cpp', cpp(cmain('''vector<string> bag = {"charger", "energy drink"};
@@
for (auto& item : bag) cout << "[" << item << "]";
cout << endl;''')), 'bag.push_back("snacks");', [(r'^bag\.(push_back|emplace_back)\("snacks"\);$', 'bag.push_back("snacks");')],
     task='Add "snacks" to the end of bag.', why='push_back appends in amortized O(1). Output: [charger][energy drink][snacks].', alts=['bag.emplace_back("snacks");'], wrong=['bag.insert(bag.begin(), "snacks");', 'bag = "snacks";'])
code('st1_s4', 'java', java('', '''List<String> bag = new ArrayList<>(List.of("charger", "energy drink"));
@@
System.out.println(bag);'''), 'bag.add("snacks");', [(r'^bag\.(add|addlast)\("snacks"\);$', 'bag.add("snacks");')],
     task='Add "snacks" to the end of bag.', why='add appends at the end. Output: [charger, energy drink, snacks].', alts=['bag.addLast("snacks");'], wrong=['bag.add(0, "snacks");'])
code('st1_s5', 'cpp', cpp(cmain('''vector<string> bag = {"charger", "energy drink", "snacks", "rizz manual"};
@@''')), 'cout << bag.back() << endl;', [(r'^cout<<bag(\.back\(\)|\[bag\.size\(\)-1\])<<(endl|"\\n");$', 'cout << bag.back() << endl;')],
     task='Print the last item of bag without writing the number 3.', why='back() is the last element (never call it on an empty vector!). Output: rizz manual.',
     alts=['cout << bag[bag.size() - 1] << endl;'], wrong=['cout << bag[3] << endl;', 'cout << bag[bag.size()] << endl;'])
code('st1_s5', 'java', java('', '''List<String> bag = new ArrayList<>(List.of("charger", "energy drink", "snacks", "rizz manual"));
@@'''), 'System.out.println(bag.get(bag.size() - 1));', [(r'^system\.out\.println\(bag\.(get\(bag\.size\(\)-1\)|getlast\(\))\);$', 'System.out.println(bag.get(bag.size() - 1));')],
     task='Print the last item of bag without writing the number 3.', why='Java has no negative indexes. Java 21 also added bag.getLast(). Output: rizz manual.',
     alts=['System.out.println(bag.getLast());'], wrong=['System.out.println(bag.get(-1));', 'System.out.println(bag.get(bag.size()));'])

# ---------------------------------------------------------------------------------------------- st2 dict
story('st2', 'cpp', cpp('''map<string, int> aura;

void change(const string& name, int pts) { aura[name] += pts; }''', cmain('''aura = {{"Gargey", 100}, {"Bhindi", 250}, {"Sir Kadak", 9000}};
@@C
for (auto& [name, pts] : aura) cout << name << ": " << pts << endl;
cout << "consequence: " << (aura["Gargey"] < 0 ? "you are in the negatives. NPC behaviour" : "aura climbing. W") << endl;''')),
      ['change("Gargey", 50);\nchange("Bhindi", 100);', 'change("Gargey", -500);\nchange("Sir Kadak", 1);'])
story('st2', 'java', java('''static Map<String, Integer> aura = new LinkedHashMap<>();

static void change(String name, int pts) { aura.merge(name, pts, Integer::sum); }''', '''aura.put("Gargey", 100);
aura.put("Bhindi", 250);
aura.put("Sir Kadak", 9000);
@@C
for (var e : aura.entrySet()) System.out.println(e.getKey() + ": " + e.getValue());
System.out.println("consequence: " + (aura.get("Gargey") < 0 ? "you are in the negatives. NPC behaviour" : "aura climbing. W"));'''),
      ['change("Gargey", 50);\nchange("Bhindi", 100);', 'change("Gargey", -500);\nchange("Sir Kadak", 1);'])
step('st2_s1', 'cpp', opts=['A hashmap (std::unordered_map) or std::map: name → aura', 'A vector of numbers', 'A stack', 'A linked list of names'],
     e='unordered_map gives O(1) average lookups. std::map is a balanced tree: O(log n), but it keeps keys sorted (that is why the program prints names alphabetically).')
step('st2_s1', 'java', opts=['A HashMap / LinkedHashMap: name → aura', 'An ArrayList of numbers', 'A stack', 'A linked list of names'],
     e='HashMap gives O(1) average lookups. LinkedHashMap also remembers insertion order, and TreeMap keeps keys sorted (O(log n)).')
step('st2_s2', 'cpp', q='Which types can be std::unordered_map keys out of the box? (Select all that apply.)',
     opts=['std::string', 'int', 'long long', 'std::vector<int> (the standard library has no hash for it)', 'your own struct, with no hash function written'], a=[0, 1, 2],
     e='unordered_map needs std::hash<Key> plus ==. For a vector or your own struct, write a hash, or use std::map, which only needs operator<.')
step('st2_s2', 'java', q='Which make SAFE HashMap keys? (Select all that apply.)',
     opts=['String', 'Integer', 'a record, like record Point(int x, int y) {}', 'an ArrayList that you keep changing after putting it in', 'a class that overrides equals but not hashCode'], a=[0, 1, 2],
     e='Keys must be effectively immutable and have matching equals and hashCode. A mutated key lands in the wrong bucket and "disappears". Records generate both methods for you.')
out('st2_s3', 'cpp', cpp(cmain('''map<string, int> aura;
for (string name : {"Momo", "Tofu", "Momo", "Momo"}) aura[name] += 10;
cout << aura["Momo"] << " " << aura["Tofu"] << " " << aura.size() << endl;''')), ['30 10 2', '10 10 2', '30 10 4', '40 10 2'],
    e='operator[] creates a missing key with value 0 first, so += 10 just works. Momo is counted 3 times and there are 2 keys.')
out('st2_s3', 'java', java('', '''Map<String, Integer> aura = new LinkedHashMap<>();
for (String name : new String[]{"Momo", "Tofu", "Momo", "Momo"}) aura.merge(name, 10, Integer::sum);
System.out.println(aura);'''), ['{Momo=30, Tofu=10}', '{Momo=10, Tofu=10}', '{Tofu=10, Momo=30}', 'NullPointerException'],
    e='merge puts 10 for a new key or adds to the old value, so there is no null problem. LinkedHashMap keeps insertion order: Momo first.')
code('st2_s4', 'cpp', cpp(cmain('''map<string, int> aura = {{"Gargey", 100}, {"Bhindi", 250}};
@@
cout << "keys: " << aura.size() << endl;''')), 'cout << (aura.count("Zara") ? aura.at("Zara") : 0) << endl;',
     [(r'^cout<<', 'Print it with cout <<'), (r'aura\.(count|find|contains)\("zara"\)', 'Check for the key with aura.count("Zara") (or find / contains)'), (r':0\)', '... and use 0 when Zara is missing')],
     task='Print Zara\'s aura, or 0 if she is missing, WITHOUT adding Zara to the map. (Hint: aura["Zara"] would insert her.)',
     why='In C++, even READING aura["Zara"] inserts Zara with 0. count or find only looks. Output: 0, then keys: 2.',
     alts=['cout << (aura.find("Zara") != aura.end() ? aura.at("Zara") : 0) << endl;'], wrong=['cout << aura["Zara"] << endl;'])
code('st2_s4', 'java', java('', '''Map<String, Integer> aura = new HashMap<>(Map.of("Gargey", 100, "Bhindi", 250));
@@'''), 'System.out.println(aura.getOrDefault("Zara", 0));', [(r'^system\.out\.println\(aura\.getordefault\("zara",0\)\);$', 'System.out.println(aura.getOrDefault("Zara", 0));')],
     task='Print Zara\'s aura, or 0 if she is not in the map.', why='aura.get("Zara") would return null, and doing maths with it throws a NullPointerException. Output: 0.',
     wrong=['System.out.println(aura.get("Zara"));'])
code('st2_s5', 'cpp', cpp(cmain('''map<string, int> aura = {{"Bhindi", 250}};
@@
for (auto& [k, v] : aura) cout << k << "=" << v << " ";
cout << endl;''')), 'aura["Gargey"] += 50;', [(r'^aura\["gargey"\](\+=50|=aura\["gargey"\]\+50);$', 'aura["Gargey"] += 50;')],
     task='Give Gargey 50 aura, even though he is not in the map yet (one line).',
     why='Here the C++ habit helps: operator[] inserts 0 for a missing key, so += 50 works. Output: Bhindi=250 Gargey=50.', wrong=['aura["Gargey"] = 50 + 50;', 'aura.at("Gargey") += 50;'])
code('st2_s5', 'java', java('', '''Map<String, Integer> aura = new TreeMap<>(Map.of("Bhindi", 250));
@@
System.out.println(aura);'''), 'aura.merge("Gargey", 50, Integer::sum);',
     [(r'^aura\.(merge\("gargey",50,integer::sum\)|put\("gargey",aura\.getordefault\("gargey",0\)\+50\));$', 'aura.merge("Gargey", 50, Integer::sum);')],
     task='Give Gargey 50 aura, even though he is not in the map yet (one line: merge, or put with getOrDefault).',
     why='aura.put("Gargey", aura.get("Gargey") + 50) would throw a NullPointerException. Output: {Bhindi=250, Gargey=50}.',
     alts=['aura.put("Gargey", aura.getOrDefault("Gargey", 0) + 50);'], wrong=['aura.put("Gargey", aura.get("Gargey") + 50);'])

# ---------------------------------------------------------------------------------------------- st3 queue
story('st3', 'cpp', cpp(JOIN, cmain('''deque<string> line = {"Momo", "Tofu", "Bhindi"};
@@C
vector<string> served;
for (int k = 0; k < 2; k++) {
    served.push_back(line.front());
    line.pop_front();
}
cout << "got samosas: " << join(served, ", ") << endl;
cout << "still waiting: " << join(vector<string>(line.begin(), line.end()), ", ") << endl;
if (served[0] == "Gargey")
    cout << "consequence: samosa secured, but everyone saw you cut 💀" << endl;
else
    cout << "consequence: samosas sold out before your turn. respect +1 though" << endl;''')),
      ['line.push_front("Gargey");', 'line.push_back("Gargey");'])
story('st3', 'java', java('', '''Deque<String> line = new ArrayDeque<>(List.of("Momo", "Tofu", "Bhindi"));
@@C
List<String> served = new ArrayList<>();
for (int k = 0; k < 2; k++) served.add(line.pollFirst());
System.out.println("got samosas: " + served);
System.out.println("still waiting: " + line);
if (served.get(0).equals("Gargey"))
    System.out.println("consequence: samosa secured, but everyone saw you cut 💀");
else
    System.out.println("consequence: samosas sold out before your turn. respect +1 though");'''),
      ['line.addFirst("Gargey");', 'line.addLast("Gargey");'])
step('st3_s1', 'cpp', opts=['Queue (FIFO), like std::queue or std::deque', 'Stack (LIFO)', 'Set', 'Map'], e='FIFO = first in, first out = a queue. std::deque: push_back at the back, front() + pop_front() at the front.')
step('st3_s1', 'java', opts=['Queue (FIFO), like ArrayDeque', 'Stack (LIFO)', 'Set', 'Map'], e='FIFO = first in, first out = a queue. ArrayDeque: addLast at the back, pollFirst from the front.')
step('st3_s2', 'cpp', q='Which statements are true? (Select all that apply.)',
     opts=['std::deque::pop_front() is O(1)', 'push_front(x) is O(1)', 'v.erase(v.begin()) on a vector is O(n), because every item shifts left', 'std::queue lets you read an item in the middle', 'std::queue is an adapter that uses a std::deque inside by default'], a=[0, 1, 2, 4],
     e='std::queue only offers push, front, back and pop. For indexing, use std::deque directly (its operator[] is O(1)).')
step('st3_s2', 'java', q='Which statements are true? (Select all that apply.)',
     opts=['ArrayDeque.pollFirst() is O(1)', 'addFirst(x) is O(1)', 'ArrayList.remove(0) is O(n), because every item shifts left', 'ArrayDeque.get(i) reads the middle in O(1)', 'Queue<String> q = new ArrayDeque<>(); is a common way to declare a queue'], a=[0, 1, 2, 4],
     e='ArrayDeque is a circular array that is fast at both ends, but it has no get(i) at all.')
out('st3_s3', 'cpp', cpp(cmain('''deque<int> q = {1, 2, 3};
q.push_back(4);
q.pop_front();
q.push_front(9);
for (size_t i = 0; i < q.size(); i++) cout << (i ? " " : "") << q[i];
cout << endl;''')), ['9 2 3 4', '9 1 2 3', '2 3 4 9', '9 2 3'])
out('st3_s3', 'java', java('', '''Deque<Integer> q = new ArrayDeque<>(List.of(1, 2, 3));
q.addLast(4);
q.pollFirst();
q.addFirst(9);
System.out.println(q);'''), ['[9, 2, 3, 4]', '[9, 1, 2, 3]', '[2, 3, 4, 9]', '[9, 2, 3]'])
code('st3_s4', 'cpp', cpp(cmain('''deque<string> line = {"Momo", "Tofu"};
@@
line.pop_front();
cout << first << " " << line.size() << endl;''')), 'string first = line.front();', [(r'^(string|auto|std::string) first=line\.front\(\);$', 'string first = line.front();')],
     task='Copy the person at the front of line into a new string called first. (The next line removes them.)',
     why='C++ splits it: front() reads, pop_front() removes (and returns nothing). Output: Momo 1.', alts=['auto first = line.front();'], wrong=['string first = line.back();', 'string first = line.pop_front();'])
code('st3_s4', 'java', java('', '''Deque<String> line = new ArrayDeque<>(List.of("Momo", "Tofu"));
@@
System.out.println(first + " " + line);'''), 'String first = line.pollFirst();', [(r'^(string|var) first=line\.(pollfirst|poll|removefirst|remove)\(\);$', 'String first = line.pollFirst();')],
     task='Remove the person at the front of line and store them in first (one line).', why='pollFirst removes and returns the head (null if empty, instead of throwing). Output: Momo [Tofu].',
     alts=['String first = line.poll();'], wrong=['String first = line.pollLast();', 'String first = line.peekFirst();'])
code('st3_s5', 'cpp', cpp(cmain('''deque<string> line = {"Momo", "Tofu"};
@@
cout << line.back() << " " << line.size() << endl;''')), 'line.push_back("Gargey");', [(r'^line\.(push_back|emplace_back)\("gargey"\);$', 'line.push_back("Gargey");')],
     task='Add "Gargey" at the back of line.', why='Output: Gargey 3.', wrong=['line.push_front("Gargey");'])
code('st3_s5', 'java', java('', '''Deque<String> line = new ArrayDeque<>(List.of("Momo", "Tofu"));
@@
System.out.println(line);'''), 'line.addLast("Gargey");', [(r'^line\.(addlast|add|offer|offerlast)\("gargey"\);$', 'line.addLast("Gargey");')],
     task='Add "Gargey" at the back of line.', why='Output: [Momo, Tofu, Gargey].', alts=['line.add("Gargey");', 'line.offer("Gargey");'], wrong=['line.addFirst("Gargey");', 'line.push("Gargey");'])

# ---------------------------------------------------------------------------------------------- st4 stack
story('st4', 'cpp', cpp(cmain('''vector<string> sent;
sent.push_back("gm");
sent.push_back("bro what is the homework");
@@C
cout << "chat before undo: " << sent.size() << " messages" << endl;
string regret = sent.back();
sent.pop_back();
cout << "unsent: " << regret << endl;
cout << "chat now: " << sent.size() << " messages, last = " << sent.back() << endl;
cout << "consequence: " << (regret == "u up?" ? "crisis avoided 😮‍💨" : "you unsent a W message. bro never saw it") << endl;''')),
      ['sent.push_back("u up?");', 'sent.push_back("gm king");'])
story('st4', 'java', java('', '''Deque<String> sent = new ArrayDeque<>();
sent.push("gm");
sent.push("bro what is the homework");
@@C
System.out.println("chat before undo (top first): " + sent);
String regret = sent.pop();
System.out.println("unsent: " + regret);
System.out.println("chat now: " + sent);
System.out.println("consequence: " + (regret.equals("u up?") ? "crisis avoided 😮‍💨" : "you unsent a W message. bro never saw it"));'''),
      ['sent.push("u up?");', 'sent.push("gm king");'])
step('st4_s1', 'cpp', e='Last in, first out. In C++ use std::stack, or a vector with push_back / back / pop_back.')
step('st4_s1', 'java', e='Last in, first out. In Java use ArrayDeque with push / pop / peek. (The old Stack class is synchronized and slower.)')
out('st4_s3', 'cpp', cpp(cmain('''string s;
for (char ch : string("ABC")) s.push_back(ch);
s.pop_back();
s.push_back('D');
cout << s << " " << s.back() << endl;''')), ['ABD D', 'ABCD D', 'BCD D', 'ABD A'])
out('st4_s3', 'java', java('', '''Deque<Character> s = new ArrayDeque<>();
for (char ch : "ABC".toCharArray()) s.push(ch);
s.pop();
s.push('D');
System.out.println(s + " " + s.peek());'''), ['[D, B, A] D', '[A, B, D] D', '[D, C, B, A] D', '[D, B, A] A'],
    e='push adds at the FRONT of an ArrayDeque, so printing shows the top first: [D, B, A]. peek reads the top, D.')
code('st4_s4', 'cpp', cpp(cmain('''vector<string> sent = {"gm", "bro what is the homework", "u up?"};
@@
sent.pop_back();
cout << regret << " | " << sent.size() << endl;''')), 'string regret = sent.back();', [(r'^(string|auto|std::string) regret=sent\.back\(\);$', 'string regret = sent.back();')],
     task='Copy the most recent message into a new string regret. (The next line removes it.)', why='Output: u up? | 2.', alts=['auto regret = sent.back();'], wrong=['string regret = sent.front();', 'string regret = sent.pop_back();'])
code('st4_s4', 'java', java('', '''Deque<String> sent = new ArrayDeque<>();
for (String m : new String[]{"gm", "bro what is the homework", "u up?"}) sent.push(m);
@@
System.out.println(regret + " | " + sent.size());'''), 'String regret = sent.pop();', [(r'^(string|var) regret=sent\.(pop|pollfirst|removefirst)\(\);$', 'String regret = sent.pop();')],
     task='Remove the most recent message and store it in regret (one line).', why='Output: u up? | 2.', wrong=['String regret = sent.pollLast();', 'String regret = sent.peek();'])
code('st4_s5', 'cpp', cpp('''bool balanced(const string& text) {
    vector<char> st;
    for (char ch : text) {
        if (ch == '(' || ch == '[') st.push_back(ch);
        else if (ch == ')' || ch == ']') {
            char want = ch == ')' ? '(' : '[';
            @@
                return false;
            st.pop_back();
        }
    }
    return st.empty();
}''', cmain('cout << boolalpha << balanced("(rizz[aura])") << " " << balanced("(cooked]") << endl;')), 'if (st.empty() || st.back() != want)',
     [(r'^if\(st\.empty\(\)\|\|', 'Check the stack is not empty FIRST: if (st.empty() || ...'), (r'st\.back\(\)!=want\)$', '... st.back() != want)')],
     task='Write the if line: the stack is empty OR its top is not the opener we want (no braces).',
     why='|| stops early, so back() is never called on an empty vector (that would be undefined behaviour). Output: true false.', wrong=['if (st.back() != want)', 'if (st.empty() && st.back() != want)'])
code('st4_s5', 'java', java('''static boolean balanced(String text) {
    Deque<Character> stack = new ArrayDeque<>();
    for (char ch : text.toCharArray()) {
        if (ch == '(' || ch == '[') stack.push(ch);
        else if (ch == ')' || ch == ']') {
            char want = ch == ')' ? '(' : '[';
            @@
                return false;
        }
    }
    return stack.isEmpty();
}''', 'System.out.println(balanced("(rizz[aura])") + " " + balanced("(cooked]"));'), 'if (stack.isEmpty() || stack.pop() != want)',
     [(r'^if\(stack\.isempty\(\)\|\|', 'Check the stack is not empty FIRST: if (stack.isEmpty() || ...'), (r'stack\.pop\(\)!=want\)$', '... stack.pop() != want)')],
     task='Write the if line: the stack is empty OR the popped opener is not want (no braces).',
     why='want is a primitive char, so the popped Character is unboxed and compared by value. Output: true false.', wrong=['if (stack.pop() != want)'])

# ---------------------------------------------------------------------------------------------- st5 linked list
story('st5', 'cpp', cpp('''struct NPC {
    string name;
    NPC* next = nullptr;
    NPC(string n) : name(n) {}
};

void show(NPC* node) {
    string out;
    for (; node; node = node->next) out += (out.empty() ? "" : " -> ") + node->name;
    cout << out << endl;
}''', cmain('''NPC* head = new NPC("Gargey");
head->next = new NPC("Bhindi");
head->next->next = new NPC("Momo");
show(head);
@@C
show(head);''')),
      ['NPC* tofu = new NPC("Tofu");\ntofu->next = head->next;\nhead->next = tofu;\ncout << "consequence: Tofu joins. squad grows" << endl;',
       'head->next = head->next->next;  // (a real program would also delete Bhindi\'s node)\ncout << "consequence: Bhindi got skipped. he will remember this" << endl;'])
story('st5', 'java', java('''static class NPC {
    String name;
    NPC next;
    NPC(String name) { this.name = name; }
}

static void show(NPC node) {
    StringBuilder out = new StringBuilder();
    for (; node != null; node = node.next) out.append(out.length() == 0 ? "" : " -> ").append(node.name);
    System.out.println(out);
}''', '''NPC head = new NPC("Gargey");
head.next = new NPC("Bhindi");
head.next.next = new NPC("Momo");
show(head);
@@C
show(head);'''),
      ['NPC tofu = new NPC("Tofu");\ntofu.next = head.next;\nhead.next = tofu;\nSystem.out.println("consequence: Tofu joins. squad grows");',
       'head.next = head.next.next;  // the garbage collector frees Bhindi\'s node\nSystem.out.println("consequence: Bhindi got skipped. he will remember this");'])
out('st5_s3', 'cpp', cpp('''struct N {
    int v;
    N* next;
};''', cmain('''N* head = new N{1, new N{2, new N{3, nullptr}}};
head->next = head->next->next;
for (N* n = head; n; n = n->next) cout << n->v << (n->next ? " " : "\\n");''')), ['1 3', '1 2 3', '2 3', '1'])
out('st5_s3', 'java', java('''record N(int v, N next) {}''', '''N head = new N(1, new N(2, new N(3, null)));
head = new N(head.v(), head.next().next());
List<Integer> out = new ArrayList<>();
for (N n = head; n != null; n = n.next()) out.add(n.v());
System.out.println(out);'''), ['[1, 3]', '[1, 2, 3]', '[2, 3]', '[1]'],
    e='Records are immutable, so instead of changing head.next we build a new head that points past node 2. Node 2 is no longer reachable.')
code('st5_s4', 'cpp', cpp('''struct NPC {
    string name;
    NPC* next = nullptr;
    NPC(string n) : name(n) {}
};''', cmain('''NPC* head = new NPC("Gargey");
head->next = new NPC("Bhindi");
NPC* tofu = new NPC("Tofu");
@@
cout << head->name << " " << head->next->name << " " << head->next->next->name << endl;''')), 'tofu->next = head->next;\nhead->next = tofu;',
     [(r'tofu->next=head->next;', 'tofu->next = head->next; (grab the rest of the line first)'), (r'tofu->next=head->next;.*head->next=tofu;$', 'then head->next = tofu; (order matters!)')],
     task='Two lines: point tofu->next at head->next, then point head->next at tofu.', why='Output: Gargey Tofu Bhindi.', wrong=['head->next = tofu;\ntofu->next = head->next;'])
code('st5_s4', 'java', java('''static class NPC {
    String name;
    NPC next;
    NPC(String name) { this.name = name; }
}''', '''NPC head = new NPC("Gargey");
head.next = new NPC("Bhindi");
NPC tofu = new NPC("Tofu");
@@
System.out.println(head.name + " " + head.next.name + " " + head.next.next.name);'''), 'tofu.next = head.next;\nhead.next = tofu;',
     [(r'tofu\.next=head\.next;', 'tofu.next = head.next; (grab the rest of the line first)'), (r'tofu\.next=head\.next;.*head\.next=tofu;$', 'then head.next = tofu; (order matters!)')],
     task='Two lines: point tofu.next at head.next, then point head.next at tofu.', why='Output: Gargey Tofu Bhindi.', wrong=['head.next = tofu;\ntofu.next = head.next;'])
code('st5_s5', 'cpp', cpp('''struct NPC {
    string name;
    NPC* next;
};

int length(NPC* node) {
    int count = 0;
    while (node) {
        count++;
        @@
    }
    return count;
}''', cmain('printf("%d\\n", length(new NPC{"Gargey", new NPC{"Tofu", new NPC{"Momo", nullptr}}}));')), 'node = node->next;', [(r'^node=node->next;$', 'node = node->next;')],
     task='Move node to the next person.', why='Output: 3.', wrong=['node->next = node;', 'node++;'])
code('st5_s5', 'java', java('''record NPC(String name, NPC next) {}

static int length(NPC node) {
    int count = 0;
    while (node != null) {
        count++;
        @@
    }
    return count;
}''', 'System.out.println(length(new NPC("Gargey", new NPC("Tofu", new NPC("Momo", null)))));'), 'node = node.next();', [(r'^node=node\.next\(\);$', 'node = node.next(); (record fields are read with ())')],
     task='Move node to the next person (NPC is a record, so its accessor is next()).', why='Output: 3.', wrong=['node = node.next;', 'node.next = node;'])

# ---------------------------------------------------------------------------------------------- st6 reverse
REV_C = '''struct NPC {
    string name;
    NPC* next;
};

NPC* build(const vector<string>& names) {
    NPC* head = nullptr;
    for (int i = (int)names.size() - 1; i >= 0; i--) head = new NPC{names[i], head};
    return head;
}

NPC* reverse(NPC* head) {
    NPC* prev = nullptr;
    NPC* cur = head;
    while (cur) {
        NPC* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
    }
    return prev;
}

string show(NPC* node) {
    string out;
    for (; node; node = node->next) out += (out.empty() ? "" : " -> ") + node->name;
    return out;
}'''
story('st6', 'cpp', cpp(REV_C, cmain('''NPC* line = build({"Gargey", "Tofu", "Bhindi", "Momo"});
cout << "before: " << show(line) << endl;
@@C''')),
      ['line = reverse(line);\ncout << "after: " << show(line) << endl;\ncout << "consequence: Momo leads now. Gargey is last. humbling." << endl;',
       'line = reverse(reverse(line));\ncout << "after: " << show(line) << endl;\ncout << "consequence: you rewound the rewind. nothing changed except your drip" << endl;'])
story('st6', 'java', java('''static class NPC {
    String name;
    NPC next;
    NPC(String name, NPC next) { this.name = name; this.next = next; }
}

static NPC build(String... names) {
    NPC head = null;
    for (int i = names.length - 1; i >= 0; i--) head = new NPC(names[i], head);
    return head;
}

static NPC reverse(NPC head) {
    NPC prev = null, cur = head;
    while (cur != null) {
        NPC nxt = cur.next;
        cur.next = prev;
        prev = cur;
        cur = nxt;
    }
    return prev;
}

static String show(NPC node) {
    StringBuilder out = new StringBuilder();
    for (; node != null; node = node.next) out.append(out.length() == 0 ? "" : " -> ").append(node.name);
    return out.toString();
}''', '''NPC line = build("Gargey", "Tofu", "Bhindi", "Momo");
System.out.println("before: " + show(line));
@@C'''),
      ['line = reverse(line);\nSystem.out.println("after: " + show(line));\nSystem.out.println("consequence: Momo leads now. Gargey is last. humbling.");',
       'line = reverse(reverse(line));\nSystem.out.println("after: " + show(line));\nSystem.out.println("consequence: you rewound the rewind. nothing changed except your drip");'])
out('st6_s3', 'cpp', cpp(cmain('''map<char, char> links = {{'A', 'B'}, {'B', 'C'}, {'C', '-'}}, flipped;
char prev = '-', cur = 'A';
while (cur != '-') {
    char nxt = links[cur];
    flipped[cur] = prev;
    prev = cur;
    cur = nxt;
}
cout << prev << " A->" << flipped['A'] << " B->" << flipped['B'] << " C->" << flipped['C'] << endl;''')),
    ['C A->- B->A C->B', 'A A->B B->C C->-', 'C A->B B->C C->-', '- A->- B->A C->B'], e='Each node now points back: A→nothing (-), B→A, C→B. The loop ends with prev = C, the new head.')
out('st6_s3', 'java', java('', '''Map<Character, Character> links = Map.of('A', 'B', 'B', 'C', 'C', '-');
Map<Character, Character> flipped = new TreeMap<>();
char prev = '-', cur = 'A';
while (cur != '-') {
    char nxt = links.get(cur);
    flipped.put(cur, prev);
    prev = cur;
    cur = nxt;
}
System.out.println(prev + " " + flipped);'''), ['C {A=-, B=A, C=B}', 'A {A=B, B=C, C=-}', 'C {A=B, B=C, C=-}', '- {A=-, B=A, C=B}'],
    e='Each node now points back: A→nothing (-), B→A, C→B. The loop ends with prev = C, the new head.')
code('st6_s4', 'cpp', cpp('''struct N {
    int v;
    N* next;
};

N* reverse(N* head) {
    N *prev = nullptr, *cur = head;
    while (cur) {
        N* nxt = cur->next;
        @@
        prev = cur;
        cur = nxt;
    }
    return prev;
}''', cmain('''for (N* n = reverse(new N{1, new N{2, new N{3, nullptr}}}); n; n = n->next) cout << n->v << " ";
cout << endl;''')), 'cur->next = prev;', [(r'^cur->next=prev;$', 'cur->next = prev;')], task='Point the current node back at the previous one.', why='Output: 3 2 1.', wrong=['prev->next = cur;', 'cur = prev;'])
code('st6_s4', 'java', java('''static class N {
    int v;
    N next;
    N(int v, N next) { this.v = v; this.next = next; }
}

static N reverse(N head) {
    N prev = null, cur = head;
    while (cur != null) {
        N nxt = cur.next;
        @@
        prev = cur;
        cur = nxt;
    }
    return prev;
}''', '''StringBuilder out = new StringBuilder();
for (N n = reverse(new N(1, new N(2, new N(3, null)))); n != null; n = n.next) out.append(n.v).append(" ");
System.out.println(out.toString().trim());'''), 'cur.next = prev;', [(r'^cur\.next=prev;$', 'cur.next = prev;')], task='Point the current node back at the previous one.', why='Output: 3 2 1.', wrong=['prev.next = cur;'])
code('st6_s5', 'cpp', cpp('''struct N {
    string v;
    N* next;
};

N* reverse(N* head) {
    N *prev = nullptr, *cur = head;
    while (cur) {
        N* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
    }
    @@
}''', cmain('cout << reverse(new N{"Gargey", new N{"Momo", nullptr}})->v << endl;')), 'return prev;', [(r'^return prev;$', 'return prev;')],
     task='Return the new head of the reversed list.', why='cur is nullptr at the end, and returning it would crash the caller. Output: Momo.', wrong=['return head;', 'return cur;'])
code('st6_s5', 'java', java('''static class N {
    String v;
    N next;
    N(String v, N next) { this.v = v; this.next = next; }
}

static N reverse(N head) {
    N prev = null, cur = head;
    while (cur != null) {
        N nxt = cur.next;
        cur.next = prev;
        prev = cur;
        cur = nxt;
    }
    @@
}''', 'System.out.println(reverse(new N("Gargey", new N("Momo", null))).v);'), 'return prev;', [(r'^return prev;$', 'return prev;')],
     task='Return the new head of the reversed list.', why='cur is null at the end, and using it would throw a NullPointerException. Output: Momo.', wrong=['return head;', 'return cur;'])

# ---------------------------------------------------------------------------------------------- st7 set
story('st7', 'cpp', cpp(cmain('''unordered_set<string> used;
vector<string> lines = {"are you wifi? i feel a connection", "is your name google?", @@C};
for (const string& line : lines) {
    if (used.count(line)) cout << "REPEAT: " << line << " -> cringe, -100 aura" << endl;
    else {
        used.insert(line);
        cout << "new line: " << line << endl;
    }
}
cout << used.size() << " unique lines used" << endl;''')),
      ['"are you wifi? i feel a connection"', '"do you like math? cause you add up"'])
story('st7', 'java', java('', '''Set<String> used = new HashSet<>();
List<String> lines = List.of("are you wifi? i feel a connection", "is your name google?", @@C);
for (String line : lines) {
    if (!used.add(line)) System.out.println("REPEAT: " + line + " -> cringe, -100 aura");
    else System.out.println("new line: " + line);
}
System.out.println(used.size() + " unique lines used");'''),
      ['"are you wifi? i feel a connection"', '"do you like math? cause you add up"'])
step('st7_s2', 'cpp', q='Which statements about C++ sets are true? (Select all that apply.)',
     opts=['set_intersection on two sorted ranges gives the items in both', 'std::set keeps its items sorted (it is a balanced tree)', 'std::unordered_set keeps insertion order', 'unordered_set::count(x) is O(1) on average', 'a std::set can hold the same item twice'], a=[0, 1, 3],
     e='std::set is ordered and O(log n). std::unordered_set is a hash set, O(1) on average, with no order. For duplicates, use multiset.')
step('st7_s2', 'java', q='Which statements about Java sets are true? (Select all that apply.)',
     opts=['a.retainAll(b) keeps only the items that are also in b', 'a.addAll(b) turns a into the union', 'HashSet keeps insertion order', 'contains(x) on a HashSet is O(1) on average', 'a Set can hold the same item twice'], a=[0, 1, 3],
     e='HashSet has no order (LinkedHashSet keeps insertion order; TreeSet keeps items sorted). add returns false when the item is already there.')
out('st7_s3', 'cpp', cpp(cmain('''set<string> a = {"rizz", "aura", "sigma"}, b = {"aura", "npc"}, both, onlyA, all;
set_intersection(a.begin(), a.end(), b.begin(), b.end(), inserter(both, both.begin()));
set_difference(a.begin(), a.end(), b.begin(), b.end(), inserter(onlyA, onlyA.begin()));
set_union(a.begin(), a.end(), b.begin(), b.end(), inserter(all, all.begin()));
cout << *both.begin() << " | " << onlyA.size() << " | " << all.size() << endl;''')), ['aura | 2 | 4', 'npc | 2 | 5', 'aura | 3 | 4', 'aura | 2 | 5'],
    e='Common: aura. Only in a: rizz, sigma (2). Union: 4 different words.')
out('st7_s3', 'java', java('', '''Set<String> a = new TreeSet<>(List.of("rizz", "aura", "sigma")), b = new TreeSet<>(List.of("aura", "npc"));
Set<String> both = new TreeSet<>(a), onlyA = new TreeSet<>(a), all = new TreeSet<>(a);
both.retainAll(b);
onlyA.removeAll(b);
all.addAll(b);
System.out.println(both + " " + onlyA + " " + all.size());'''), ['[aura] [rizz, sigma] 4', '[aura] [npc] 5', '[aura, npc] [rizz, sigma] 4', '[aura] [rizz, sigma] 5'],
    e='retainAll = intersection, removeAll = difference, addAll = union. Copy first, because they change the set they are called on.')
code('st7_s4', 'cpp', cpp('''string first_repeat(const vector<string>& items) {
    unordered_set<string> seen;
    for (const string& x : items) {
        @@
            return x;
        seen.insert(x);
    }
    return "none";
}''', cmain('cout << first_repeat({"L", "W", "mid", "W"}) << endl;')), 'if (seen.count(x))',
     [(r'^if\(seen\.(count\(x\)(>0)?|contains\(x\)|find\(x\)!=seen\.end\(\))\)$', 'if (seen.count(x))')], task='Write the if line: x is already in seen (no braces).',
     alts=['if (seen.find(x) != seen.end())'], wrong=['if (!seen.count(x))'])
code('st7_s4', 'java', java('''static String firstRepeat(List<String> items) {
    Set<String> seen = new HashSet<>();
    for (String x : items) {
        @@
            return x;
        seen.add(x);
    }
    return "none";
}''', 'System.out.println(firstRepeat(List.of("L", "W", "mid", "W")));'), 'if (seen.contains(x))',
     [(r'^if\(seen\.contains\(x\)\)$', 'if (seen.contains(x))')], task='Write the if line: x is already in seen (no braces).', wrong=['if (!seen.contains(x))'])
code('st7_s5', 'cpp', cpp(cmain('''vector<string> lines = {"wifi", "google", "wifi", "math", "google"};
@@''')), 'cout << set<string>(lines.begin(), lines.end()).size() << endl;',
     [(r'^cout<<(std::)?(unordered_)?set<(std::)?string>\(lines\.begin\(\),lines\.end\(\)\)\.size\(\)<<(endl|"\\n");$', 'cout << set<string>(lines.begin(), lines.end()).size() << endl;')],
     task='Print the number of different lines in one line (build a set from the vector\'s range).', why='The set constructor drops the duplicates. Output: 3.',
     alts=['cout << unordered_set<string>(lines.begin(), lines.end()).size() << endl;'], wrong=['cout << lines.size() << endl;'])
code('st7_s5', 'java', java('', '''List<String> lines = List.of("wifi", "google", "wifi", "math", "google");
@@'''), 'System.out.println(new HashSet<>(lines).size());',
     [(r'^system\.out\.println\((new (hash|tree|linkedhash)set<(string)?>\(lines\)\.size\(\)|lines\.stream\(\)\.distinct\(\)\.count\(\))\);$', 'System.out.println(new HashSet<>(lines).size());')],
     task='Print the number of different lines in one line.', why='Output: 3. (lines.stream().distinct().count() works too.)', alts=['System.out.println(lines.stream().distinct().count());'], wrong=['System.out.println(lines.size());'])

# ---------------------------------------------------------------------------------------------- st8 BFS
story('st8', 'cpp', cpp(cmain('''map<string, vector<string>> friends = {
    {"Gargey", {"Bhindi", "Momo"}},
    {"Bhindi", {"Gargey", "Tofu", "Chotu"}},
    {"Momo", {"Gargey"}},
    {"Tofu", {"Bhindi", "Zara"}},
    {"Chotu", {"Bhindi"}},
    {"Zara", {"Tofu"}},
};
string start = @@C;
map<string, int> seen = {{start, 0}};
queue<string> q;
q.push(start);
while (!q.empty()) {
    string person = q.front();
    q.pop();
    if (person == "Momo") continue;
    for (const string& f : friends[person])
        if (!seen.count(f)) {
            seen[f] = seen[person] + 1;
            q.push(f);
        }
}
cout << "knows the rumor (hops):";
for (auto& [name, hops] : seen) cout << " " << name << "=" << hops;
cout << endl;
if (seen.count("Zara")) cout << "consequence: Zara heard it after " << seen["Zara"] << " hops. it's over" << endl;
else cout << "consequence: Momo kept it. rumor contained, W friend" << endl;''')), ['"Bhindi"', '"Momo"'])
story('st8', 'java', java('', '''Map<String, List<String>> friends = Map.of(
    "Gargey", List.of("Bhindi", "Momo"),
    "Bhindi", List.of("Gargey", "Tofu", "Chotu"),
    "Momo", List.of("Gargey"),
    "Tofu", List.of("Bhindi", "Zara"),
    "Chotu", List.of("Bhindi"),
    "Zara", List.of("Tofu"));
String start = @@C;
Map<String, Integer> seen = new LinkedHashMap<>();
seen.put(start, 0);
Deque<String> q = new ArrayDeque<>(List.of(start));
while (!q.isEmpty()) {
    String person = q.pollFirst();
    if (person.equals("Momo")) continue;
    for (String f : friends.get(person))
        if (!seen.containsKey(f)) {
            seen.put(f, seen.get(person) + 1);
            q.addLast(f);
        }
}
System.out.println("knows the rumor (hops): " + seen);
System.out.println("consequence: " + (seen.containsKey("Zara") ? "Zara heard it after " + seen.get("Zara") + " hops. it's over" : "Momo kept it. rumor contained, W friend"));'''), ['"Bhindi"', '"Momo"'])
out('st8_s3', 'cpp', cpp(cmain('''map<string, vector<string>> g = {{"A", {"B", "C"}}, {"B", {"D"}}, {"C", {"D"}}, {"D", {}}};
queue<string> q;
q.push("A");
set<string> seen = {"A"};
string order;
while (!q.empty()) {
    string x = q.front();
    q.pop();
    order += x;
    for (auto& y : g[x])
        if (!seen.count(y)) {
            seen.insert(y);
            q.push(y);
        }
}
cout << order << endl;''')), ['ABCD', 'ABDC', 'ACBD', 'ABCDD'])
out('st8_s3', 'java', java('', '''Map<String, List<String>> g = Map.of("A", List.of("B", "C"), "B", List.of("D"), "C", List.of("D"), "D", List.of());
Deque<String> q = new ArrayDeque<>(List.of("A"));
Set<String> seen = new HashSet<>(Set.of("A"));
List<String> order = new ArrayList<>();
while (!q.isEmpty()) {
    String x = q.poll();
    order.add(x);
    for (String y : g.get(x))
        if (seen.add(y)) q.add(y);
}
System.out.println(order);'''), ['[A, B, C, D]', '[A, B, D, C]', '[A, C, B, D]', '[A, B, C, D, D]'],
    e='BFS finishes hop 1 (B, C) before hop 2 (D). seen.add(y) returns false the second time D shows up, so D is queued only once.')
code('st8_s4', 'cpp', cpp(cmain('''map<string, vector<string>> friends = {{"Gargey", {"Bhindi"}}, {"Bhindi", {"Tofu"}}, {"Tofu", {}}};
map<string, int> seen = {{"Gargey", 0}};
for (string person : {"Gargey", "Bhindi"})
    for (const string& f : friends[person])
        @@
for (auto& [k, v] : seen) cout << k << "=" << v << " ";
cout << endl;''')), 'seen[f] = seen[person] + 1;', [(r'^seen\[f\]=seen\[person\]\+1;$', 'seen[f] = seen[person] + 1;')],
     task='Set seen[f] to one more than seen[person].', why='Output: Bhindi=1 Gargey=0 Tofu=2 (std::map prints in sorted order).', wrong=['seen[f] = 1;'])
code('st8_s4', 'java', java('', '''Map<String, List<String>> friends = Map.of("Gargey", List.of("Bhindi"), "Bhindi", List.of("Tofu"), "Tofu", List.of());
Map<String, Integer> seen = new LinkedHashMap<>(Map.of("Gargey", 0));
for (String person : List.of("Gargey", "Bhindi"))
    for (String f : friends.get(person))
        @@
System.out.println(seen);'''), 'seen.put(f, seen.get(person) + 1);', [(r'^seen\.put\(f,seen\.get\(person\)\+1\);$', 'seen.put(f, seen.get(person) + 1);')],
     task='Record f\'s hop count: one more than person\'s.', why='Output: {Gargey=0, Bhindi=1, Tofu=2}.', wrong=['seen.put(f, 1);', 'seen.put(person, seen.get(f) + 1);'])
code('st8_s5', 'cpp', cpp(cmain('''map<string, vector<string>> g = {{"A", {"B"}}, {"B", {"A", "C"}}, {"C", {"B"}}};
queue<string> q;
q.push("A");
set<string> seen = {"A"};
while (!q.empty()) {
    string x = q.front();
    q.pop();
    for (auto& y : g[x])
        @@
            seen.insert(y);
            q.push(y);
        }
}
for (auto& s : seen) cout << s;
cout << endl;''')), 'if (!seen.count(y)) {',
     [(r'^if\((!seen\.count\(y\)|seen\.count\(y\)==0|seen\.find\(y\)==seen\.end\(\)|!seen\.contains\(y\))\)\{$', 'if (!seen.count(y)) {')], task='Write the if line: y has not been seen yet, ending with {.', wrong=['if (seen.count(y)) {'])
code('st8_s5', 'java', java('', '''Map<String, List<String>> g = Map.of("A", List.of("B"), "B", List.of("A", "C"), "C", List.of("B"));
Deque<String> q = new ArrayDeque<>(List.of("A"));
Set<String> seen = new TreeSet<>(Set.of("A"));
while (!q.isEmpty()) {
    String x = q.poll();
    for (String y : g.get(x))
        @@
            seen.add(y);
            q.add(y);
        }
}
System.out.println(seen);'''), 'if (!seen.contains(y)) {', [(r'^if\(!seen\.contains\(y\)\)\{$', 'if (!seen.contains(y)) {')], task='Write the if line: y has not been seen yet, ending with {.', wrong=['if (seen.contains(y)) {'])

# ---------------------------------------------------------------------------------------------- st9 heap
story('st9', 'cpp', cpp(cmain('''priority_queue<pair<int, string>, vector<pair<int, string>>, greater<>> tasks;
tasks.push({3, "DBMS assignment"});
tasks.push({1, "OS lab file"});
tasks.push({2, "aptitude mock"});
@@C
int day = 1;
while (!tasks.empty()) {
    auto [due, name] = tasks.top();
    tasks.pop();
    cout << "day " << day << ": " << name << " (due day " << due << ") -> " << (day <= due ? "on time" : "LATE") << endl;
    day++;
}''')), ['tasks.push({0, "doomscroll reels"});', 'cout << "phone in the drawer. locked in." << endl;'])
story('st9', 'java', java('''record Task(int due, String name) {}''', '''PriorityQueue<Task> tasks = new PriorityQueue<>(Comparator.comparingInt(Task::due));
tasks.add(new Task(3, "DBMS assignment"));
tasks.add(new Task(1, "OS lab file"));
tasks.add(new Task(2, "aptitude mock"));
@@C
int day = 1;
while (!tasks.isEmpty()) {
    Task t = tasks.poll();
    System.out.println("day " + day + ": " + t.name() + " (due day " + t.due() + ") -> " + (day <= t.due() ? "on time" : "LATE"));
    day++;
}'''), ['tasks.add(new Task(0, "doomscroll reels"));', 'System.out.println("phone in the drawer. locked in.");'])
step('st9_s2', 'cpp', q='Which statements about std::priority_queue are true? (Select all that apply.)',
     opts=['push is O(log n)', 'By default top() is the LARGEST item (a max-heap)', 'greater<> as the comparator turns it into a min-heap', 'Its items are stored fully sorted', 'pairs compare by .first first, then .second'], a=[0, 1, 2, 4],
     e='C++ defaults to a max-heap, the opposite of Python and Java. A heap is only partly ordered; it just guarantees the top.')
step('st9_s2', 'java', q='Which statements about Java\'s PriorityQueue are true? (Select all that apply.)',
     opts=['add (offer) is O(log n)', 'By default poll() returns the SMALLEST item (a min-heap)', 'new PriorityQueue<>(Collections.reverseOrder()) makes a max-heap', 'Iterating over a PriorityQueue gives sorted order', 'Comparator.comparingInt(Task::due) orders tasks by due date'], a=[0, 1, 2, 4],
     e='Iteration order is just the internal array order, which is not sorted. Only poll() gives the items in order.')
out('st9_s3', 'cpp', cpp(cmain('''priority_queue<int, vector<int>, greater<int>> h;
for (int x : {5, 1, 4, 2}) h.push(x);
int a = h.top(); h.pop();
int b = h.top(); h.pop();
cout << a << " " << b << " " << h.top() << endl;''')), ['1 2 4', '5 1 4', '1 2 5', '1 4 2'], e='With greater<int> it is a min-heap: pop 1, then 2. The smallest left is 4.')
out('st9_s3', 'java', java('', '''PriorityQueue<Integer> h = new PriorityQueue<>(List.of(5, 1, 4, 2));
System.out.println(h.poll() + " " + h.poll() + " " + h.peek());'''), ['1 2 4', '5 1 4', '1 2 5', '1 4 2'], e='A min-heap by default: poll 1, then 2. The smallest left is 4.')
code('st9_s4', 'cpp', cpp(cmain('''priority_queue<pair<int, string>, vector<pair<int, string>>, greater<>> tasks;
tasks.push({1, "OS lab file"});
tasks.push({3, "DBMS assignment"});
tasks.push({2, "aptitude mock"});
@@
tasks.pop();
cout << due << " " << name << endl;''')), 'auto [due, name] = tasks.top();', [(r'^auto ?\[due,name\]=tasks\.top\(\);$', 'auto [due, name] = tasks.top();')],
     task='Read the most urgent task into due and name with a structured binding. (The next line pops it.)', why='Output: 1 OS lab file.', wrong=['auto [due, name] = tasks.pop();', 'auto [due, name] = tasks.front();'])
code('st9_s4', 'java', java('''record Task(int due, String name) {}''', '''PriorityQueue<Task> tasks = new PriorityQueue<>(Comparator.comparingInt(Task::due));
tasks.add(new Task(1, "OS lab file"));
tasks.add(new Task(3, "DBMS assignment"));
tasks.add(new Task(2, "aptitude mock"));
@@
System.out.println(t.due() + " " + t.name());'''), 'Task t = tasks.poll();', [(r'^(task|var) t=tasks\.(poll|remove)\(\);$', 'Task t = tasks.poll();')],
     task='Remove the most urgent task and store it in t.', why='Output: 1 OS lab file.', wrong=['Task t = tasks.peek();'])
code('st9_s5', 'cpp', cpp(cmain('''priority_queue<pair<int, string>, vector<pair<int, string>>, greater<>> tasks;
tasks.push({1, "OS lab file"});
tasks.push({3, "DBMS assignment"});
@@
while (!tasks.empty()) {
    cout << tasks.top().second << "; ";
    tasks.pop();
}
cout << endl;''')), 'tasks.push({2, "resume"});', [(r'^tasks\.(push\(\{2,"resume"\}\)|emplace\(2,"resume"\));$', 'tasks.push({2, "resume"});')],
     task='Push the task (2, "resume") onto the heap.', why='Output: OS lab file; resume; DBMS assignment;', alts=['tasks.emplace(2, "resume");'], wrong=['tasks.push(2, "resume");'])
code('st9_s5', 'java', java('''record Task(int due, String name) {}''', '''PriorityQueue<Task> tasks = new PriorityQueue<>(Comparator.comparingInt(Task::due));
tasks.add(new Task(1, "OS lab file"));
tasks.add(new Task(3, "DBMS assignment"));
@@
while (!tasks.isEmpty()) System.out.print(tasks.poll().name() + "; ");
System.out.println();'''), 'tasks.add(new Task(2, "resume"));', [(r'^tasks\.(add|offer)\(new task\(2,"resume"\)\);$', 'tasks.add(new Task(2, "resume"));')],
     task='Add the task due on day 2 called "resume".', why='Output: OS lab file; resume; DBMS assignment;', alts=['tasks.offer(new Task(2, "resume"));'], wrong=['tasks.add(2, "resume");'])

# ---------------------------------------------------------------------------------------------- st10 LRU
story('st10', 'cpp', cpp('''struct Brain {
    size_t size;
    list<string> order;                                     // front = oldest, back = newest
    unordered_map<string, list<string>::iterator> where;    // meme -> its node in order

    void see(const string& meme) {
        auto it = where.find(meme);
        if (it != where.end()) {
            order.splice(order.end(), order, it->second);   // move to the back in O(1)
            cout << "rewatched: " << meme << endl;
            return;
        }
        order.push_back(meme);
        where[meme] = prev(order.end());
        if (order.size() > size) {
            cout << "forgot: " << order.front() << endl;
            where.erase(order.front());
            order.pop_front();
        }
    }
};''', cmain('''Brain brain{3, {}, {}};
vector<string> feed = {"dancing cat", "sad hamster", "data structures notes", @@C, "screaming goat"};
for (const string& m : feed) brain.see(m);
cout << "brain now:";
for (const string& m : brain.order) cout << " [" << m << "]";
cout << endl;
cout << "final exam: " << (brain.where.count("data structures notes") ? "PASSED. sigma ending unlocked" : "the notes got forgotten. cooked") << endl;''')),
      ['"data structures notes"', '"one more reel", "and another reel"'])
story('st10', 'java', java('''static class Brain extends LinkedHashMap<String, Boolean> {
    final int size;

    Brain(int size) {
        super(16, 0.75f, true);   // true = access order: get() moves an entry to the newest end
        this.size = size;
    }

    @Override
    protected boolean removeEldestEntry(Map.Entry<String, Boolean> eldest) {
        if (size() <= size) return false;
        System.out.println("forgot: " + eldest.getKey());
        return true;
    }

    void see(String meme) {
        if (containsKey(meme)) {
            get(meme);
            System.out.println("rewatched: " + meme);
        } else put(meme, true);
    }
}''', '''Brain brain = new Brain(3);
for (String m : List.of("dancing cat", "sad hamster", "data structures notes", @@C, "screaming goat")) brain.see(m);
System.out.println("brain now: " + brain.keySet());
System.out.println("final exam: " + (brain.containsKey("data structures notes") ? "PASSED. sigma ending unlocked" : "the notes got forgotten. cooked"));'''),
      ['"data structures notes"', '"one more reel", "and another reel"'])
step('st10_s1', 'cpp', e='The unordered_map finds the node in O(1). The std::list keeps usage order, and splice moves any node to the back in O(1). This is the textbook LRU cache, and a classic interview design question.')
step('st10_s1', 'java', e='Java ships this combination as LinkedHashMap: a hashmap with a doubly linked list through its entries. With accessOrder = true plus removeEldestEntry, it is an LRU cache in a few lines.')
step('st10_s2', 'cpp', q='Which statements about this C++ LRU brain are true? (Select all that apply.)',
     opts=['order.splice(order.end(), order, it) moves a node to the back in O(1)', 'where maps each meme to its list node, so it is found in O(1)', 'A std::vector could do both in O(1)', 'std::list iterators stay valid when OTHER nodes are added or removed', 'With size 3, there are at most 3 memes after each see()'], a=[0, 1, 3, 4],
     e='Storing iterators only works because list iterators are stable. Vector iterators break when the vector grows or shifts.')
step('st10_s2', 'java', q='Which statements about this Java LRU brain are true? (Select all that apply.)',
     opts=['With accessOrder = true, get() moves an entry to the newest end', 'removeEldestEntry runs after each put and can drop the oldest entry', 'An ArrayList could do both in O(1)', 'LinkedHashMap is a hashmap with a doubly linked list through its entries', 'With size 3, there are at most 3 memes after each see()'], a=[0, 1, 3, 4],
     e='containsKey does NOT count as an access, which is why see() calls get() to refresh the meme.')
out('st10_s3', 'cpp', cpp(cmain('''list<string> c = {"a", "b", "c"};
c.splice(c.end(), c, c.begin());   // move "a" to the back
c.push_back("d");
c.pop_front();
for (const string& k : c) cout << k;
cout << endl;''')), ['cad', 'bcd', 'acd', 'bca'], e='a,b,c → move a to the back: b,c,a → push d: b,c,a,d → pop the oldest (b): c,a,d.')
out('st10_s3', 'java', java('', '''LinkedHashMap<String, Integer> c = new LinkedHashMap<>(16, 0.75f, true);
for (String k : new String[]{"a", "b", "c"}) c.put(k, 1);
c.get("a");
c.put("d", 1);
c.pollFirstEntry();
System.out.println(c.keySet());'''), ['[c, a, d]', '[b, c, d]', '[a, c, d]', '[b, c, a]'],
    e='get("a") moves a to the newest end: b,c,a. put d: b,c,a,d. pollFirstEntry (Java 21) removes the oldest, b: c,a,d.')
code('st10_s4', 'cpp', cpp(JOIN, cmain('''list<string> memes = {"cat", "hamster", "goat", "notes"};
@@
cout << join(vector<string>(memes.begin(), memes.end()), " ") << endl;''')), 'memes.pop_front();', [(r'^memes\.pop_front\(\);$', 'memes.pop_front();')],
     task='Forget the oldest meme (the front of the list).', why='Output: hamster goat notes. pop_back would forget the NEWEST.', wrong=['memes.pop_back();', 'memes.erase(memes.end());'])
code('st10_s4', 'java', java('', '''LinkedHashMap<String, Integer> memes = new LinkedHashMap<>();
for (String m : new String[]{"cat", "hamster", "goat", "notes"}) memes.put(m, 1);
@@
System.out.println(memes.keySet());'''), 'memes.pollFirstEntry();',
     [(r'^memes\.(pollfirstentry\(\)|remove\(memes\.keyset\(\)\.iterator\(\)\.next\(\)\)|remove\(memes\.firstentry\(\)\.getkey\(\)\));$', 'memes.pollFirstEntry();')],
     task='Forget the oldest meme (the first entry).', why='Java 21 added SequencedMap methods like pollFirstEntry to LinkedHashMap. Output: [hamster, goat, notes].',
     alts=['memes.remove(memes.keySet().iterator().next());'], wrong=['memes.pollLastEntry();', 'memes.remove(0);'])
code('st10_s5', 'cpp', cpp(JOIN, cmain('''list<string> memes = {"cat", "hamster", "notes"};
auto it = find(memes.begin(), memes.end(), "cat");
@@
cout << join(vector<string>(memes.begin(), memes.end()), " ") << endl;''')), 'memes.splice(memes.end(), memes, it);', [(r'^memes\.splice\(memes\.end\(\),memes,it\);$', 'memes.splice(memes.end(), memes, it);')],
     task='Move the node it points to to the back of the list (the newest end) with splice.', why='splice relinks the node, with no copying and no invalidated iterators. Output: hamster notes cat.', wrong=['memes.push_back("cat");', 'memes.splice(memes.begin(), memes, it);'])
code('st10_s5', 'java', java('', '''LinkedHashMap<String, Integer> memes = new LinkedHashMap<>(16, 0.75f, true);
for (String m : new String[]{"cat", "hamster", "notes"}) memes.put(m, 1);
@@
System.out.println(memes.keySet());'''), 'memes.get("cat");', [(r'^memes\.(get\("cat"\)|putlast\("cat",1\)|getordefault\("cat",0\));$', 'memes.get("cat");')],
     task='This map is in access order. Refresh "cat" so it becomes the newest (one call).', why='In access-order mode, reading an entry IS what moves it. Output: [hamster, notes, cat].',
     alts=['memes.putLast("cat", 1);'], wrong=['memes.containsKey("cat");', 'memes.put("dog", 1);'])
