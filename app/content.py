"""Gargey Codes curriculum: Python + full-stack web (FastAPI), ordered by the 80/20 rule.
Each unit: a lesson (key points, example code with one explanation per line, a cram line, traps)
and 5 drills. A drill has a task, a snippet, the KEY line to learn, a WORD and a PHRASE inside it,
3 wrong options for the tap stage, and an explanation."""
import json, re

def D(p, code, key, word, phrase, opts, e):
    return {'p': p, 'code': code, 'key': key, 'word': word, 'phrase': phrase, 'opts': opts, 'e': e}

def U(id, track, title, why, points, code, lines, memo, traps, drills, run='py'):
    return {'id': id, 'track': track, 'title': title, 'why': why, 'points': points, 'code': code,
            'lines': lines, 'memo': memo, 'traps': traps, 'drills': drills, 'run': run}

TRACKS = [
    {'id': 'py', 'name': 'Python core', 'emoji': '🐍', 'about': 'The 20% of Python you use 80% of the time.'},
    {'id': 'web', 'name': 'Frontend web', 'emoji': '🖥', 'about': 'HTML, CSS, JavaScript and React: what users see.'},
    {'id': 'api', 'name': 'Backend: FastAPI + SQL', 'emoji': '⚙', 'about': 'APIs, databases and auth in Python.'},
    {'id': 'ship', 'name': 'Ship it', 'emoji': '🚀', 'about': 'Git, dependencies, servers and Docker.'},
]

UNITS = [
# ======================= PYTHON CORE =======================
U('p1', 'py', 'Variables, types & f-strings', 'Every program stores values and prints results. This is line 1 of everything.',
  ['A variable is a name pointing at a value: no type declaration needed.',
   'Core types: int, float, str, bool, None. type(x) tells you which.',
   'Convert with int(), float(), str(). input() always gives a str.',
   'f-strings put values inside text: f"Hi {name}".'],
  'name = "Gargey"\nage = 21\nprice = 199.5\nis_student = True\nprint(type(age))\nnext_year = age + 1\nprint(f"{name} is {age}, next year {next_year}")\nprint(f"Ticket: ₹{price:.2f}")',
  ['Creates a variable name holding the string "Gargey".', 'An int (whole number).', 'A float (decimal number).', 'A bool: only True or False (capital letters).',
   'type() reports the type: prints <class \'int\'>.', 'Arithmetic makes a new value; age itself is unchanged.',
   'f-string: anything inside { } is evaluated and inserted.', ':.2f formats the number with exactly 2 decimals → ₹199.50.'],
  'name = value · int() float() str() convert · input() is always str · f"{x}" · f"{x:.2f}"',
  ['input() returns text: "5" + 1 is an error. Use int(input()).', 'True/False/None are capitalised.', 'Forgetting the f before the quotes prints {name} literally.'],
  [D('Store the number of seats, 120, in a variable called seats.', 'seats = 120\nprint(seats)', 'seats = 120', '=', 'seats = 120', ['==', ':', '->'],
     'A single = assigns. == compares (that comes in conditions).'),
   D('Print the name inside a sentence using an f-string.', 'name = "Izumi"\nprint(f"Hello {name}")', 'print(f"Hello {name}")', 'f', 'f"Hello {name}"', ['s', 'r', 'b'],
     'The f prefix turns on {} substitution. Without it you get the braces printed.'),
   D('Read a number from the user and turn it into an int.', 'age = int(input("Age: "))\nprint(age + 1)', 'age = int(input("Age: "))', 'int', 'int(input("Age: "))', ['str', 'float', 'num'],
     'input() always returns a string, so wrap it in int() before doing maths.'),
   D('Show the price with 2 decimal places.', 'price = 99.5\nprint(f"₹{price:.2f}")', 'print(f"₹{price:.2f}")', '.2f', '{price:.2f}', ['.2d', '2f', ':2'],
     'Inside the braces, :.2f means "float with 2 digits after the point": 99.50.'),
   D('Check what type a value has.', 'x = 3.0\nprint(type(x))', 'print(type(x))', 'type', 'type(x)', ['typeof', 'class', 'kind'],
     'type(x) gives <class \'float\'>. (typeof is JavaScript, not Python.)')]),

U('p2', 'py', 'if / elif / else', 'Programs make decisions. Every API checks conditions before doing work.',
  ['if condition: then an indented block. Indentation (4 spaces) IS the syntax.',
   'elif checks the next condition only if earlier ones were False; else catches the rest.',
   'Compare with == != < > <= >=; combine with and, or, not.',
   'Empty things are False: 0, "", [], {}, None. So "if items:" means "if not empty".'],
  'marks = 72\nif marks >= 90:\n    grade = "A"\nelif marks >= 60:\n    grade = "B"\nelse:\n    grade = "C"\nprint(grade)\nitems = []\nif not items:\n    print("Cart is empty")',
  ['A number to test.', 'First check. The colon starts a block.', 'Runs only when marks ≥ 90. Notice the 4-space indent.',
   'Checked only if the first test failed.', 'Runs for 60–89: here, 72 → "B".', 'Everything else.', 'Runs when nothing above matched.',
   'Prints B.', 'An empty list.', 'Empty list is falsy, so not items is True.', 'Runs: the cart is empty.'],
  'if x: / elif y: / else: · == compares · and or not · empty = False',
  ['= inside if is an error; use ==.', 'Missing colon or wrong indent → SyntaxError / IndentationError.', 'Use is only for None: if x is None.'],
  [D('Check whether age is at least 18.', 'age = 20\nif age >= 18:\n    print("Adult")', 'if age >= 18:', '>=', 'age >= 18', ['=>', '>', '=='],
     '>= means "greater than or equal". => is not valid in Python.'),
   D('Add a second condition that runs only if the first was False.', 'n = 0\nif n > 0:\n    print("positive")\nelif n == 0:\n    print("zero")', 'elif n == 0:', 'elif', 'elif n == 0', ['else if', 'elseif', 'or'],
     'Python spells it elif. "else if" is JavaScript/C.'),
   D('Run a block only when both conditions are true.', 'age = 20\nhas_ticket = True\nif age >= 18 and has_ticket:\n    print("Enter")', 'if age >= 18 and has_ticket:', 'and', 'age >= 18 and has_ticket', ['&&', '&', 'plus'],
     'Python uses the words and, or, not. && is JavaScript.'),
   D('Print a message when the list is empty (use truthiness).', 'cart = []\nif not cart:\n    print("Empty")', 'if not cart:', 'not', 'not cart', ['!', 'no', 'empty'],
     'An empty list is falsy, so not cart is True. Shorter than len(cart) == 0.'),
   D('Check that a value is None the Pythonic way.', 'user = None\nif user is None:\n    print("Please log in")', 'if user is None:', 'is', 'user is None', ['==', 'equals', 'in'],
     'None is a single object, so compare identity with is. PEP 8 recommends it.')]),

U('p3', 'py', 'Loops: for, range, while', 'Loops process lists of users, rows from a database, lines of a file…',
  ['for x in collection: runs once per item.', 'range(n) gives 0..n−1; range(a, b, step) too.',
   'enumerate gives (index, item); zip walks two lists together.', 'while runs while a condition is True; break exits, continue skips to the next round.'],
  'movies = ["Misal Mission", "Zopun Za"]\nfor i, m in enumerate(movies, start=1):\n    print(i, m)\nfor n in range(3):\n    print(n)\ncount = 3\nwhile count > 0:\n    count -= 1\nprices = [180, 200]\nfor m, p in zip(movies, prices):\n    print(m, p)',
  ['A list of two titles.', 'enumerate gives a counter (starting at 1 here) and the item.', 'Prints 1 Misal Mission, then 2 Zopun Za.',
   'range(3) produces 0, 1, 2 (3 is not included).', 'Prints each number.', 'A counter for the while loop.', 'Repeats while the condition is True.',
   'Shorthand for count = count − 1; without it the loop never ends.', 'A second list.', 'zip pairs items by position: ("Misal Mission", 180)…', 'Prints each pair.'],
  'for x in xs · range(n) = 0..n−1 · enumerate(xs) → i, x · zip(a, b) · while cond: · break / continue',
  ['range(1, 5) stops at 4.', 'Changing a list while looping over it skips items; loop over a copy.', 'A while loop with no change to its condition runs forever.'],
  [D('Loop over every name in the list.', 'names = ["a", "b"]\nfor name in names:\n    print(name)', 'for name in names:', 'in', 'name in names', ['of', 'at', 'from'],
     'Python\'s for loop is "for item in collection". (for … of is JavaScript.)'),
   D('Print 0 to 4.', 'for i in range(5):\n    print(i)', 'for i in range(5):', 'range', 'range(5)', ['len', 'list', 'count'],
     'range(5) gives 0, 1, 2, 3, 4: five numbers starting at 0.'),
   D('Get both the index and the item.', 'xs = ["x", "y"]\nfor i, x in enumerate(xs):\n    print(i, x)', 'for i, x in enumerate(xs):', 'enumerate', 'enumerate(xs)', ['index', 'range', 'zip'],
     'enumerate gives (index, value) pairs. Avoid range(len(xs)) for this.'),
   D('Walk two lists side by side.', 'a = [1, 2]\nb = [3, 4]\nfor x, y in zip(a, b):\n    print(x + y)', 'for x, y in zip(a, b):', 'zip', 'zip(a, b)', ['pair', 'join', 'merge'],
     'zip stops at the shorter list.'),
   D('Stop the loop as soon as you find a negative number.', 'for n in [3, -1, 5]:\n    if n < 0:\n        break\n    print(n)', '        break', 'break', 'break', ['stop', 'continue', 'exit'],
     'break leaves the loop at once. continue would skip only this round.')]),

U('p4', 'py', 'Lists & slicing', 'Lists are the default container: API results, rows, queues.',
  ['Index from 0; negative indexes count from the end (xs[-1] is last).', 'Slicing xs[a:b] takes a up to but not including b. xs[::-1] reverses.',
   'append adds one item; extend adds many; pop removes (default: last).', 'sorted(xs) returns a new list; xs.sort() sorts in place and returns None.', 'len(xs), x in xs, xs.index(x), xs.count(x).'],
  'nums = [5, 3, 8]\nnums.append(1)\nprint(nums[0], nums[-1])\nprint(nums[1:3])\nlast = nums.pop()\nprint(sorted(nums))\nnums.sort(reverse=True)\nprint(nums[::-1])\nprint(8 in nums, len(nums))',
  ['A list of three ints.', 'Adds 1 at the end: [5, 3, 8, 1].', 'First and last item: 5 1.', 'Index 1 up to 3 (not included): [3, 8].',
   'Removes and returns the last item (1).', 'New sorted list [3, 5, 8]; nums is unchanged.', 'Sorts nums itself, largest first: [8, 5, 3].',
   'A reversed copy: [3, 5, 8].', 'Membership and length: True 3.'],
  'xs[0] xs[-1] xs[a:b] xs[::-1] · append extend pop · sorted(xs) new / xs.sort() in place',
  ['xs = xs.sort() makes xs None.', 'b in xs[a:b] is excluded.', 'ys = xs does not copy; use xs.copy() or xs[:].'],
  [D('Add "popcorn" to the end of the list.', 'cart = ["chai"]\ncart.append("popcorn")', 'cart.append("popcorn")', 'append', 'append("popcorn")', ['push', 'add', 'insert'],
     'Python lists use append. push is JavaScript.'),
   D('Get the last item.', 'xs = [10, 20, 30]\nlast = xs[-1]', 'last = xs[-1]', '-1', 'xs[-1]', ['len', '0', 'last'],
     'Negative indexes count from the end: -1 is the last item.'),
   D('Take the first three items.', 'xs = [1, 2, 3, 4, 5]\ntop3 = xs[:3]', 'top3 = xs[:3]', ':3', 'xs[:3]', ['0:2', '3:', '1:3'],
     'xs[:3] means index 0, 1, 2. The end index is not included.'),
   D('Get a sorted copy without changing the original.', 'scores = [70, 90, 85]\nranked = sorted(scores, reverse=True)', 'ranked = sorted(scores, reverse=True)', 'sorted', 'sorted(scores, reverse=True)', ['sort', 'order', 'rank'],
     'sorted() returns a new list. scores.sort() would change scores and return None.'),
   D('Reverse a list with slicing.', 'xs = [1, 2, 3]\nrev = xs[::-1]', 'rev = xs[::-1]', '::-1', 'xs[::-1]', [':-1', '-1:', '::1'],
     'A step of -1 walks backwards through the whole list.')]),

U('p5', 'py', 'Comprehensions', 'One line replaces a 3-line loop. Interviewers and real code use them everywhere.',
  ['[expr for x in xs] builds a list.', 'Add a filter: [expr for x in xs if cond].', '{k: v for …} builds a dict; {x for …} a set.', 'Keep them short; use a normal loop if it needs more than one condition.'],
  'nums = [1, 2, 3, 4, 5]\nsquares = [n * n for n in nums]\nevens = [n for n in nums if n % 2 == 0]\nnames = ["ana", "raj"]\ncaps = [s.title() for s in names]\nlengths = {s: len(s) for s in names}\nprint(squares, evens, caps, lengths)',
  ['Input list.', 'Each n becomes n*n: [1, 4, 9, 16, 25].', 'Keeps only even numbers: [2, 4].', 'Some strings.', 'Transforms each: ["Ana", "Raj"].',
   'A dict comprehension: {"ana": 3, "raj": 3}.', 'Prints all four results.'],
  '[f(x) for x in xs if cond] · {k: v for …} · {x for …}',
  ['The if filter goes at the end; an if/else that transforms goes at the front: [a if c else b for x in xs].', 'Do not use a comprehension only for side effects like print.'],
  [D('Double every number.', 'nums = [1, 2, 3]\ndoubled = [n * 2 for n in nums]', 'doubled = [n * 2 for n in nums]', 'for', '[n * 2 for n in nums]', ['in', 'map', 'each'],
     'Shape: [what for item in list].'),
   D('Keep only names longer than 3 letters.', 'names = ["ab", "gargey"]\nlong = [n for n in names if len(n) > 3]', 'long = [n for n in names if len(n) > 3]', 'if', 'if len(n) > 3', ['where', 'when', 'and'],
     'The filter goes at the end of the comprehension.'),
   D('Build a dict mapping each word to its length.', 'words = ["hi", "hello"]\nlens = {w: len(w) for w in words}', 'lens = {w: len(w) for w in words}', ':', '{w: len(w) for w in words}', ['=', ',', '->'],
     'Curly braces with key: value make a dict comprehension.'),
   D('Get the unique first letters (a set).', 'words = ["apple", "ant", "bee"]\nfirst = {w[0] for w in words}', 'first = {w[0] for w in words}', '{', '{w[0] for w in words}', ['[', '(', '<'],
     'Curly braces without a colon build a set: {"a", "b"}.'),
   D('Label numbers "even" or "odd".', 'nums = [1, 2]\nlabels = ["even" if n % 2 == 0 else "odd" for n in nums]', 'labels = ["even" if n % 2 == 0 else "odd" for n in nums]', 'else', '"even" if n % 2 == 0 else "odd"', ['elif', 'or', ':'],
     'A transforming if/else goes before the for: value_if_true if cond else value_if_false.')]),

U('p6', 'py', 'Dictionaries', 'JSON is dicts. APIs send and receive them all day.',
  ['d[key] reads (KeyError if missing); d.get(key, default) is safe.', 'd[key] = value adds or updates.',
   'Loop with for k, v in d.items().', 'Counting pattern: counts[x] = counts.get(x, 0) + 1.', 'key in d checks keys, not values.'],
  'movie = {"title": "Misal Mission", "price": 200}\nprint(movie["title"])\nprint(movie.get("rating", "N/A"))\nmovie["price"] = 180\nfor key, value in movie.items():\n    print(key, value)\nwords = ["a", "b", "a"]\ncounts = {}\nfor w in words:\n    counts[w] = counts.get(w, 0) + 1\nprint(counts)',
  ['A dict: keys map to values.', 'Read by key: Misal Mission.', 'get returns the default when the key is missing: N/A.', 'Update a value (or add a new key).',
   'items() gives (key, value) pairs.', 'Prints each pair.', 'Words to count.', 'Empty dict for counts.', 'For each word…',
   'Start from 0 if unseen, then add 1.', '{"a": 2, "b": 1}.'],
  'd[k] · d.get(k, default) · d[k] = v · for k, v in d.items() · counts[x] = counts.get(x, 0) + 1',
  ['d["missing"] raises KeyError.', 'Keys must be hashable (str, int, tuple), not lists.', 'Looping over d gives keys only.'],
  [D('Read the "price" safely, defaulting to 0.', 'movie = {"title": "X"}\nprice = movie.get("price", 0)', 'price = movie.get("price", 0)', 'get', 'movie.get("price", 0)', ['find', 'read', 'fetch'],
     'get never raises KeyError; it returns the default instead.'),
   D('Set the "rating" key to 4.5.', 'movie = {}\nmovie["rating"] = 4.5', 'movie["rating"] = 4.5', '[', 'movie["rating"]', ['.', '(', '{'],
     'Square brackets with a key assign or update.'),
   D('Loop over keys and values together.', 'd = {"a": 1}\nfor k, v in d.items():\n    print(k, v)', 'for k, v in d.items():', 'items', 'd.items()', ['keys', 'values', 'pairs'],
     'items() gives pairs; keys() and values() give one side each.'),
   D('Count how many times each letter appears.', 'counts = {}\nfor ch in "banana":\n    counts[ch] = counts.get(ch, 0) + 1', '    counts[ch] = counts.get(ch, 0) + 1', '0', 'counts.get(ch, 0) + 1', ['1', 'None', '""'],
     'The default 0 starts a new letter\'s count. (collections.Counter does this too.)'),
   D('Check whether the key "id" exists.', 'user = {"id": 7}\nif "id" in user:\n    print("has id")', 'if "id" in user:', 'in', '"id" in user', ['has', 'contains', 'is'],
     'in on a dict checks its keys.')]),

U('p7', 'py', 'Tuples, sets & unpacking', 'Unpacking makes code short; sets remove duplicates in one call.',
  ['A tuple (a, b) is like a list you cannot change.', 'Unpack: x, y = point. Swap: a, b = b, a.', 'A set holds unique items: set(xs) removes duplicates.', 'Set maths: a | b union, a & b intersection, a - b difference.', 'Functions can return several values as a tuple.'],
  'point = (3, 4)\nx, y = point\na, b = 1, 2\na, b = b, a\nemails = ["x@a.com", "y@a.com", "x@a.com"]\nunique = set(emails)\nprint(len(unique))\nseen = {"py", "js"}\nneed = {"py", "sql"}\nprint(need - seen)\ndef min_max(xs):\n    return min(xs), max(xs)\nlo, hi = min_max([4, 9, 1])',
  ['A tuple of two numbers.', 'Unpacking: x = 3, y = 4.', 'Two assignments at once.', 'Swap without a temporary variable.', 'A list with a duplicate.',
   'set() keeps unique items.', 'Prints 2.', 'A set literal.', 'Another set.', 'Difference: in need but not seen → {"sql"}.',
   'A function…', '…returning two values (really one tuple).', 'Unpacks the result: lo = 1, hi = 9.'],
  'x, y = pair · a, b = b, a · set(xs) dedupes · | & - · return a, b',
  ['{} is an empty dict; use set() for an empty set.', 'Sets have no order and no indexing.', 'A one-item tuple needs a comma: (5,).'],
  [D('Unpack a pair into two variables.', 'pair = ("Izumi", 21)\nname, age = pair', 'name, age = pair', ',', 'name, age', [';', '+', ':'],
     'Comma-separated names on the left unpack the tuple.'),
   D('Swap a and b in one line.', 'a, b = 1, 2\na, b = b, a', 'a, b = b, a', 'b, a', 'a, b = b, a', ['a, b', 'b = a', 'tmp'],
     'The right side is built first, then unpacked into the left side.'),
   D('Remove duplicates from a list.', 'ids = [1, 2, 2, 3]\nunique = set(ids)', 'unique = set(ids)', 'set', 'set(ids)', ['dict', 'unique', 'list'],
     'A set cannot hold duplicates. Wrap with list(...) if you need a list back.'),
   D('Find skills that are in both sets.', 'a = {"py", "js"}\nb = {"py", "sql"}\ncommon = a & b', 'common = a & b', '&', 'a & b', ['|', '+', '-'],
     '& is intersection; | union; - difference.'),
   D('Return two values from a function.', 'def stats(xs):\n    return min(xs), max(xs)', '    return min(xs), max(xs)', ',', 'min(xs), max(xs)', [';', 'and', '+'],
     'return a, b returns a tuple, which the caller can unpack.')]),

U('p8', 'py', 'Strings', 'Cleaning input, building messages and parsing data are string work.',
  ['Strings are immutable: methods return new strings.', 'split() breaks into a list; "sep".join(list) glues back.',
   'strip() trims spaces; lower()/upper(); replace(a, b).', 'Slicing works like lists: s[:3], s[::-1].', 'startswith / endswith / in to search.'],
  'raw = "  Misal Mission,200  "\nclean = raw.strip()\ntitle, price = clean.split(",")\nprint(title.lower())\nwords = ["chai", "and", "misal"]\nprint(" ".join(words))\nprint(title.replace("Misal", "Vada"))\nprint(title.startswith("Mis"))\nprint(title[::-1])',
  ['Messy input with spaces.', 'Removes leading/trailing spaces.', 'Split on the comma and unpack: "Misal Mission" and "200" (still a str).',
   'misal mission.', 'A list of words.', 'Joins with spaces: "chai and misal".', 'Returns a new string: Vada Mission.', 'True.', 'Reversed: noissiM lasiM.'],
  's.strip() · s.split(",") · ",".join(xs) · s.lower() · s.replace(a, b) · s.startswith(p) · s[::-1]',
  ['join is called on the separator, not the list: ", ".join(xs).', 's.replace() does not change s; reassign it.', 'split() with no argument splits on any whitespace.'],
  [D('Split a CSV line into fields.', 'line = "a,b,c"\nparts = line.split(",")', 'parts = line.split(",")', 'split', 'line.split(",")', ['explode', 'cut', 'divide'],
     'split returns a list of strings.'),
   D('Join words with a dash.', 'words = ["a", "b"]\nslug = "-".join(words)', 'slug = "-".join(words)', 'join', '"-".join(words)', ['concat', 'merge', 'glue'],
     'The separator string calls join and receives the list.'),
   D('Trim spaces from user input.', 'name = "  izumi "\nname = name.strip()', 'name = name.strip()', 'strip', 'name.strip()', ['trim', 'clean', 'chop'],
     'Python calls it strip (trim is JavaScript). Reassign because strings never change in place.'),
   D('Make an email lowercase.', 'email = "Gargey@Mail.com"\nemail = email.lower()', 'email = email.lower()', 'lower', 'email.lower()', ['lowercase', 'down', 'small'],
     'lower() returns a new lowercase string.'),
   D('Check whether a filename ends with .py.', 'f = "app.py"\nif f.endswith(".py"):\n    print("python")', 'if f.endswith(".py"):', 'endswith', 'f.endswith(".py")', ['ends', 'hasSuffix', 'last'],
     'startswith/endswith are cleaner than slicing.')]),

U('p9', 'py', 'Functions', 'Functions are the unit of reuse; FastAPI endpoints are just functions.',
  ['def name(params): then return a value. No return means None.', 'Default values: def f(x, y=10). Call with keywords: f(1, y=2).',
   '*args collects extra positional args (tuple); **kwargs extra keyword args (dict).', 'lambda x: x * 2 is a tiny unnamed function, mostly for key= in sorted/min/max.'],
  'def price_after_discount(price, pct=10):\n    return price - price * pct / 100\nprint(price_after_discount(200))\nprint(price_after_discount(200, pct=25))\ndef total(*amounts):\n    return sum(amounts)\nprint(total(10, 20, 30))\nmovies = [("Misal", 4.2), ("Zopun", 4.5)]\nbest = max(movies, key=lambda m: m[1])\nprint(best)',
  ['Defines a function with a default pct of 10.', 'Returns the computed value to the caller.', 'Uses the default: 180.0.', 'Overrides by keyword: 150.0.',
   '*amounts gathers all positional args into a tuple.', 'sum adds them up.', 'Prints 60.', 'A list of (title, rating) tuples.',
   'key tells max what to compare: the rating at index 1.', '("Zopun", 4.5).'],
  'def f(a, b=1): return … · f(1, b=2) · *args / **kwargs · key=lambda x: x[1]',
  ['Never use a mutable default like def f(xs=[]): the same list is shared between calls. Use None.', 'print() inside a function is not the same as return.'],
  [D('Define a function add that takes a and b.', 'def add(a, b):\n    return a + b', 'def add(a, b):', 'def', 'def add(a, b)', ['function', 'fn', 'func'],
     'Python uses def. Do not forget the colon.'),
   D('Give the parameter tax a default of 18.', 'def bill(amount, tax=18):\n    return amount * (1 + tax / 100)', 'def bill(amount, tax=18):', 'tax=18', 'amount, tax=18', ['tax:18', 'tax==18', '18=tax'],
     'Parameters with defaults must come after those without.'),
   D('Send the result back to the caller.', 'def square(n):\n    return n * n', '    return n * n', 'return', 'return n * n', ['print', 'yield', 'give'],
     'return hands the value back; print only shows it.'),
   D('Sort users by age using a lambda.', 'users = [{"n": "a", "age": 30}, {"n": "b", "age": 20}]\nusers.sort(key=lambda u: u["age"])', 'users.sort(key=lambda u: u["age"])', 'lambda', 'key=lambda u: u["age"]', ['def', 'fn', '=>'],
     'key= takes a function that returns what to sort by.'),
   D('Accept any number of keyword arguments.', 'def show(**info):\n    for k, v in info.items():\n        print(k, v)', 'def show(**info):', '**', '**info', ['*', '&', '...'],
     '**info collects keyword arguments into a dict.')]),

U('p10', 'py', 'Errors: try / except / raise', 'Real programs meet bad input and network failures. APIs turn errors into clean responses.',
  ['Wrap risky code in try:, handle in except SomeError as e:.', 'Catch specific errors (ValueError, KeyError…), not everything.',
   'else runs if no error; finally runs always (cleanup).', 'raise ValueError("msg") signals an error yourself.'],
  'def parse_age(text):\n    try:\n        age = int(text)\n    except ValueError:\n        return None\n    if age < 0:\n        raise ValueError("age must be positive")\n    return age\nprint(parse_age("21"))\nprint(parse_age("abc"))\ntry:\n    parse_age("-5")\nexcept ValueError as e:\n    print("Error:", e)\nfinally:\n    print("done")',
  ['A function that may fail.', 'Start of the risky part.', 'int("abc") raises ValueError.', 'Catch only that error type.', 'Handle it: return None.',
   'Our own rule…', '…raising an error with a message.', 'Normal path.', '21.', 'None (the error was handled).', 'Calling code can catch too.',
   'This call raises our ValueError.', 'as e gives the error object.', 'Prints Error: age must be positive.', 'finally always runs.', 'Prints done.'],
  'try: … except ValueError as e: … else: … finally: … · raise ValueError("msg")',
  ['A bare except: hides bugs; catch specific errors.', 'Errors bubble up until something catches them.'],
  [D('Catch a failed int conversion.', 'try:\n    n = int("x")\nexcept ValueError:\n    n = 0', 'except ValueError:', 'except', 'except ValueError', ['catch', 'error', 'rescue'],
     'Python uses except (catch is JavaScript/Java).'),
   D('Keep the error object to print its message.', 'try:\n    {}["k"]\nexcept KeyError as e:\n    print(e)', 'except KeyError as e:', 'as', 'KeyError as e', ['=', 'in', 'to'],
     'as e binds the exception instance.'),
   D('Signal an error when the amount is negative.', 'def pay(amount):\n    if amount < 0:\n        raise ValueError("negative")', '        raise ValueError("negative")', 'raise', 'raise ValueError("negative")', ['throw', 'error', 'except'],
     'raise (not throw) creates the error.'),
   D('Run cleanup whether or not an error happened.', 'try:\n    x = 1 / 1\nfinally:\n    print("cleanup")', 'finally:', 'finally', 'finally', ['always', 'ensure', 'end'],
     'finally runs on success, error and return.'),
   D('Run code only if no error happened.', 'try:\n    n = int("5")\nexcept ValueError:\n    print("bad")\nelse:\n    print(n * 2)', 'else:', 'else', 'else', ['then', 'success', 'ok'],
     'try/else runs only when the try block raised nothing.')]),

U('p11', 'py', 'Files, with & JSON', 'Config files, logs and data exports. JSON is how the web talks.',
  ['with open(path, mode) as f: closes the file automatically.', 'Modes: "r" read, "w" overwrite, "a" append. Add encoding="utf-8".',
   'f.read() whole text; for line in f: line by line.', 'json.dumps(obj) → str, json.loads(str) → obj; json.dump/json.load work with files.'],
  'import json\nbooking = {"movie": "Misal Mission", "seats": ["C4", "C5"]}\nwith open("booking.json", "w", encoding="utf-8") as f:\n    json.dump(booking, f, indent=2)\nwith open("booking.json", encoding="utf-8") as f:\n    data = json.load(f)\nprint(data["seats"])\ntext = json.dumps(data)\nprint(type(text))',
  ['The json module is built in.', 'A Python dict.', 'Open for writing; with closes it automatically.', 'Write the dict as pretty JSON.',
   'Open for reading (the default mode).', 'Read JSON back into a dict.', '["C4", "C5"].', 'dumps = dump to string.', '<class \'str\'>.'],
  'with open(p, "w") as f · json.dump(obj, f) · json.load(f) · json.dumps(obj) · json.loads(s)',
  ['"w" erases the file first.', 'The s in dumps/loads means string.', 'JSON needs double quotes; True becomes true.'],
  [D('Open a file for reading with automatic closing.', 'with open("notes.txt") as f:\n    text = f.read()', 'with open("notes.txt") as f:', 'with', 'with open("notes.txt") as f', ['using', 'open', 'try'],
     'with guarantees the file is closed, even on errors.'),
   D('Add a line to the end of a log file.', 'with open("app.log", "a") as f:\n    f.write("started\\n")', 'with open("app.log", "a") as f:', '"a"', 'open("app.log", "a")', ['"w"', '"r"', '"+"'],
     '"a" appends; "w" would erase the existing log.'),
   D('Turn a dict into a JSON string.', 'import json\ns = json.dumps({"ok": True})', 's = json.dumps({"ok": True})', 'dumps', 'json.dumps({"ok": True})', ['dump', 'loads', 'stringify'],
     'dumps returns a string. (JSON.stringify is the JavaScript version.)'),
   D('Parse a JSON string into a dict.', 'import json\nd = json.loads(\'{"a": 1}\')', 'd = json.loads(\'{"a": 1}\')', 'loads', 'json.loads(\'{"a": 1}\')', ['load', 'parse', 'dumps'],
     'loads = load from string.'),
   D('Read a file line by line.', 'with open("data.txt") as f:\n    for line in f:\n        print(line.strip())', '    for line in f:', 'f', 'line in f', ['f.lines', 'f.read', 'lines'],
     'A file object is iterable, one line at a time (memory-friendly).')], run='py-files'),

U('p12', 'py', 'Classes & dataclasses', 'Models, services and Pydantic schemas are classes.',
  ['class Name: groups data and behaviour.', '__init__(self, …) sets up each object; self is the object itself.',
   'Methods are functions inside the class that take self.', '@dataclass writes __init__ and __repr__ for you.', 'Inheritance: class Child(Parent): reuses and overrides methods.'],
  'from dataclasses import dataclass\nclass Ticket:\n    def __init__(self, movie, price):\n        self.movie = movie\n        self.price = price\n    def with_tax(self):\n        return self.price * 1.18\nt = Ticket("Misal Mission", 200)\nprint(t.with_tax())\n@dataclass\nclass Seat:\n    row: str\n    number: int\n    booked: bool = False\ns = Seat("C", 4)\nprint(s)',
  ['Import the dataclass decorator.', 'Define a class.', 'The constructor; runs on Ticket(...).', 'Store data on the object.', '…', 'A method uses self to reach the data.',
   'Returns 236.0.', 'Create an object.', 'Call a method.', 'The decorator generates __init__ for the fields below.', 'A dataclass.', 'Field with a type hint.', '…', 'Field with a default.',
   'Create one: Seat("C", 4).', 'Prints Seat(row=\'C\', number=4, booked=False).'],
  'class C: def __init__(self, x): self.x = x · obj.method() · @dataclass with typed fields · class B(A):',
  ['Forgetting self as the first parameter of a method.', 'Assigning x = … instead of self.x = … in __init__ makes a local variable.'],
  [D('Write the constructor taking name.', 'class User:\n    def __init__(self, name):\n        self.name = name', '    def __init__(self, name):', '__init__', 'def __init__(self, name)', ['init', 'constructor', '__new__'],
     '__init__ (two underscores each side) runs when you create an object.'),
   D('Store the value on the object.', 'class User:\n    def __init__(self, name):\n        self.name = name', '        self.name = name', 'self', 'self.name = name', ['this', 'me', 'cls'],
     'self is Python\'s name for the current object (this in JS/Java).'),
   D('Generate __init__ automatically.', 'from dataclasses import dataclass\n@dataclass\nclass Point:\n    x: int\n    y: int', '@dataclass', '@dataclass', '@dataclass', ['@data', '@model', '@record'],
     'The decorator reads the typed fields and writes __init__, __repr__ and __eq__.'),
   D('Make Admin inherit from User.', 'class User:\n    pass\nclass Admin(User):\n    pass', 'class Admin(User):', 'User', 'Admin(User)', ['extends User', 'User:', '<User>'],
     'Put the parent class in parentheses.'),
   D('Call the parent\'s constructor from the child.', 'class User:\n    def __init__(self, name):\n        self.name = name\nclass Admin(User):\n    def __init__(self, name):\n        super().__init__(name)', '        super().__init__(name)', 'super', 'super().__init__(name)', ['parent', 'base', 'this'],
     'super() reaches the parent class so its setup runs too.')]),

U('p13', 'py', 'Modules, pip & venv', 'Every real project imports libraries and isolates them per project.',
  ['import module / from module import name.', 'pip install fastapi installs packages; pip freeze > requirements.txt records versions.',
   'python -m venv .venv makes an isolated environment; activate it before installing.', 'if __name__ == "__main__": runs code only when the file is run directly.'],
  'import math\nfrom datetime import date\nfrom collections import Counter\nprint(math.sqrt(16))\nprint(date.today().year >= 2024)\nprint(Counter("banana").most_common(1))\ndef main():\n    print("running directly")\nif __name__ == "__main__":\n    main()',
  ['Import a whole module.', 'Import one name from a module.', 'Counter counts things for you.', 'Use module.function: 4.0.', 'True.', '[(\'a\', 3)].',
   'A main function.', '…', 'True only when this file is run, not imported.', 'Calls main.'],
  'import x · from x import y · pip install pkg · python -m venv .venv · if __name__ == "__main__":',
  ['Naming your file json.py or fastapi.py hides the real module.', 'Installing globally instead of in a venv mixes up project versions.'],
  [D('Import just the date class from datetime.', 'from datetime import date\nprint(date.today())', 'from datetime import date', 'from', 'from datetime import date', ['import', 'require', 'using'],
     'from module import name lets you write date instead of datetime.date.'),
   D('Count items quickly with the standard library.', 'from collections import Counter\nc = Counter(["a", "b", "a"])', 'c = Counter(["a", "b", "a"])', 'Counter', 'Counter(["a", "b", "a"])', ['Count', 'Tally', 'dict'],
     'Counter is a dict subclass made for counting.'),
   D('Run main() only when the file is executed directly.', 'def main():\n    pass\nif __name__ == "__main__":\n    main()', 'if __name__ == "__main__":', '__main__', '__name__ == "__main__"', ['main', '__init__', '"main"'],
     'When imported, __name__ is the module name, so main() does not run.'),
   D('Create a virtual environment named .venv (shell).', '# shell\n# python -m venv .venv', '# python -m venv .venv', 'venv', 'python -m venv .venv', ['virtualenv', 'env', 'pip'],
     '-m venv runs the built-in venv module.'),
   D('Save installed package versions (shell).', '# shell\n# pip freeze > requirements.txt', '# pip freeze > requirements.txt', 'freeze', 'pip freeze > requirements.txt', ['list', 'save', 'export'],
     'pip freeze prints exact versions; > writes them to the file.')]),

U('p14', 'py', 'Type hints & async/await', 'FastAPI reads your type hints to validate data, and uses async for speed.',
  ['Hints: def f(name: str, age: int = 0) -> str. Python does not enforce them; tools like FastAPI do.',
   'list[int], dict[str, int], str | None (or Optional[str]).', 'async def defines a coroutine; await pauses it until another coroutine finishes.',
   'asyncio.run(main()) starts the event loop; asyncio.gather runs coroutines concurrently.'],
  'import asyncio\ndef greet(name: str, times: int = 1) -> str:\n    return ("Hi " + name + "! ") * times\ndef find(ids: list[int], target: int) -> int | None:\n    return target if target in ids else None\nasync def fetch(n: int) -> int:\n    await asyncio.sleep(0.01)\n    return n * 2\nasync def main():\n    results = await asyncio.gather(fetch(1), fetch(2))\n    print(results)\nasyncio.run(main())',
  ['asyncio is the built-in async library.', 'Hinted parameters and return type.', 'Hints do not change behaviour.', 'int | None: may return nothing.', '…',
   'async def: a coroutine function.', 'await pauses without blocking other tasks.', '…', 'Another coroutine.', 'gather runs both at the same time.', '[2, 4].', 'Starts the event loop.'],
  'x: int · -> str · list[int] · str | None · async def · await · asyncio.gather · asyncio.run',
  ['Calling an async function without await gives a coroutine object, not the result.', 'You can only use await inside async def.'],
  [D('Hint that name is a string.', 'def hello(name: str) -> str:\n    return "Hi " + name', 'def hello(name: str) -> str:', 'str', 'name: str', ['String', 'text', 'char'],
     'Hints use the real type names: str, int, float, bool.'),
   D('Hint the return type as an int.', 'def add(a: int, b: int) -> int:\n    return a + b', 'def add(a: int, b: int) -> int:', '->', '-> int', [':', '=>', '='],
     '-> after the parentheses gives the return type.'),
   D('Allow a value to be a string or None.', 'def find(q: str | None = None):\n    return q', 'def find(q: str | None = None):', '|', 'str | None', ['or', '||', '?'],
     'X | None (Python 3.10+) is the same as Optional[X].'),
   D('Define an asynchronous function.', 'import asyncio\nasync def load():\n    await asyncio.sleep(0)', 'async def load():', 'async', 'async def load()', ['await', 'defer', 'sync'],
     'async def makes a coroutine function.'),
   D('Wait for a coroutine inside an async function.', 'import asyncio\nasync def main():\n    await asyncio.sleep(0.01)', '    await asyncio.sleep(0.01)', 'await', 'await asyncio.sleep(0.01)', ['async', 'yield', 'wait'],
     'await pauses this coroutine and lets others run meanwhile.')]),

# ======================= FRONTEND =======================
U('w1', 'web', 'HTML structure & forms', 'Every website starts as HTML. Forms are how users send data to your API.',
  ['Skeleton: <!doctype html>, <html>, <head> (title, meta), <body>.', 'Use semantic tags: header, nav, main, section, article, footer.',
   'Links <a href>, images <img src alt>, lists <ul><li>.', 'Forms: <form>, <label for>, <input name type required>, <button type="submit">.'],
  '<!doctype html>\n<html lang="en">\n<head>\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>Dhoomby Cinema</title>\n</head>\n<body>\n  <h1>Dhoomby Cinema</h1>\n  <form action="/bookings" method="post">\n    <label for="email">Email</label>\n    <input id="email" name="email" type="email" required>\n    <button type="submit">Book</button>\n  </form>\n</body>\n</html>',
  ['Tells the browser this is modern HTML5.', 'Root element; lang helps screen readers.', 'Metadata goes in head.', 'Makes the page fit phone screens.', 'Text in the browser tab.', '…',
   'Visible content goes in body.', 'Main heading.', 'A form sending a POST to /bookings.', 'A label tied to the input by for/id.', 'type="email" validates format; required blocks empty submit.',
   'Submits the form.', '…', '…', '…'],
  '<!doctype html> · head/body · header nav main footer · <form method="post"> · <label for> + <input id name required>',
  ['Every <img> needs alt text.', 'Without name, an input is not sent with the form.', 'Use <button> for actions, <a> for navigation.'],
  [D('Link the label to the input.', '<label for="email">Email</label>\n<input id="email" name="email">', '<label for="email">Email</label>', 'for', 'for="email"', ['id', 'name', 'to'],
     'for must match the input\'s id; tapping the label then focuses the input.'),
   D('Make the field mandatory.', '<input name="phone" required>', '<input name="phone" required>', 'required', 'name="phone" required', ['needed', 'must', 'mandatory'],
     'required is a boolean attribute: the browser blocks submit if empty.'),
   D('Send the form with POST.', '<form action="/login" method="post">\n</form>', '<form action="/login" method="post">', 'method', 'method="post"', ['type', 'verb', 'action'],
     'method chooses the HTTP verb; action chooses the URL.'),
   D('Add a picture with alternative text.', '<img src="poster.jpg" alt="Misal Mission poster">', '<img src="poster.jpg" alt="Misal Mission poster">', 'alt', 'alt="Misal Mission poster"', ['title', 'text', 'desc'],
     'alt is read by screen readers and shown if the image fails.'),
   D('Use the semantic tag for the main content.', '<main>\n  <h2>Now showing</h2>\n</main>', '<main>', 'main', '<main>', ['div', 'body', 'content'],
     'One <main> per page marks the primary content.')], run='html'),

U('w2', 'web', 'CSS: box model, flexbox, grid', 'Layout is 80% flexbox and grid. Learn these two and most designs follow.',
  ['Box model: content + padding + border + margin. box-sizing: border-box keeps widths sane.',
   'Flexbox (1 direction): display:flex; justify-content (main axis); align-items (cross axis); gap.',
   'Grid (2 directions): display:grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)).',
   'Media queries adapt to screen size: @media (max-width: 600px) { … }.'],
  '* { box-sizing: border-box; }\nheader {\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n  padding: 12px 16px;\n}\n.movies {\n  display: grid;\n  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));\n  gap: 12px;\n}\n@media (max-width: 400px) {\n  nav { display: none; }\n}',
  ['Padding and border count inside the width.', 'Style the header…', 'Children in a row.', 'Pushes logo and nav to opposite ends.', 'Centres vertically.', 'Inner space: 12px top/bottom, 16px sides.', '…',
   'The movie list…', 'Becomes a grid.', 'As many 150px+ columns as fit, sharing leftover space.', 'Space between cards.', '…', 'Only on screens ≤ 400px…', 'Hide the nav.', '…'],
  'border-box · flex: justify-content / align-items / gap · grid: repeat(auto-fill, minmax(150px, 1fr)) · @media (max-width)',
  ['justify-content works on the main axis; with flex-direction: column it becomes vertical.', 'margin is outside the border; padding is inside.'],
  [D('Put children in a row.', '.bar {\n  display: flex;\n}', '  display: flex;', 'flex', 'display: flex', ['row', 'inline', 'grid'],
     'display: flex makes children flex items laid out in a row.'),
   D('Spread items to both ends of the row.', '.bar {\n  display: flex;\n  justify-content: space-between;\n}', '  justify-content: space-between;', 'space-between', 'justify-content: space-between', ['center', 'stretch', 'between'],
     'space-between puts the first item at the start and the last at the end.'),
   D('Centre items vertically in a flex row.', '.bar {\n  display: flex;\n  align-items: center;\n}', '  align-items: center;', 'align-items', 'align-items: center', ['justify-content', 'vertical-align', 'text-align'],
     'align-items controls the cross axis (vertical for a row).'),
   D('Make responsive card columns.', '.grid {\n  display: grid;\n  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));\n}', '  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));', 'minmax', 'minmax(150px, 1fr)', ['min', 'clamp', 'max'],
     'Each column is at least 150px and grows to share space; auto-fill decides how many fit.'),
   D('Apply styles only on small screens.', '@media (max-width: 400px) {\n  nav { display: none; }\n}', '@media (max-width: 400px) {', '@media', '@media (max-width: 400px)', ['@screen', '@if', '@query'],
     'Media queries wrap rules that apply under a condition.')], run='css'),

U('w3', 'web', 'JavaScript essentials', 'The browser speaks JavaScript. React and fetch build on these basics.',
  ['const by default, let if it changes; avoid var.', 'Arrow functions: const add = (a, b) => a + b.',
   'Arrays: map (transform), filter (keep), find, reduce. They return new arrays.', 'Objects and destructuring: const { name } = user; spread: { ...user, age: 22 }.', 'Template literals: `Hi ${name}`; === compares without type tricks.'],
  'const movies = [\n  { title: "Misal Mission", price: 200 },\n  { title: "Zopun Za", price: 180 },\n];\nconst titles = movies.map(m => m.title);\nconst cheap = movies.filter(m => m.price < 190);\nconst total = movies.reduce((sum, m) => sum + m.price, 0);\nconst { title, price } = movies[0];\nconst updated = { ...movies[0], price: 150 };\nconsole.log(`${title} costs ₹${price}`, titles, cheap, total, updated);',
  ['An array of objects (like JSON from an API).', '…', '…', '…', 'map: a new array of titles.', 'filter: only items under 190.', 'reduce: fold into one total (380), starting at 0.',
   'Destructuring pulls fields into variables.', 'Spread copies the object, then overrides price.', 'Template literal with ${ } and console output.'],
  'const/let · (a) => a * 2 · map filter reduce · const { x } = obj · { ...obj, k: v } · `${x}` · ===',
  ['== converts types ("1" == 1 is true); always use ===.', 'map returns a new array; forgetting return inside { } gives undefined.'],
  [D('Declare a value that never gets reassigned.', 'const API = "/api/movies";', 'const API = "/api/movies";', 'const', 'const API', ['let', 'var', 'final'],
     'const blocks reassignment. Use let only when the value changes.'),
   D('Get an array of titles.', 'const titles = movies.map(m => m.title);', 'const titles = movies.map(m => m.title);', 'map', 'movies.map(m => m.title)', ['filter', 'forEach', 'reduce'],
     'map transforms every item and returns a new array of the same length.'),
   D('Keep only movies under ₹200.', 'const cheap = movies.filter(m => m.price < 200);', 'const cheap = movies.filter(m => m.price < 200);', 'filter', 'movies.filter(m => m.price < 200)', ['map', 'find', 'where'],
     'filter keeps items for which the function returns true.'),
   D('Pull name and email out of user.', 'const { name, email } = user;', 'const { name, email } = user;', '{', '{ name, email }', ['[', '(', '<'],
     'Curly braces destructure object properties by name.'),
   D('Copy an object and change one field.', 'const next = { ...user, age: 22 };', 'const next = { ...user, age: 22 };', '...', '{ ...user, age: 22 }', ['**', '&', '+'],
     'Spread copies all fields; later keys override. React state updates use this all the time.')], run='js'),

U('w4', 'web', 'DOM, events & fetch', 'This is how a page reacts to clicks and talks to your FastAPI backend.',
  ['document.querySelector(css) finds an element.', 'el.addEventListener("click", fn) reacts to events.',
   'Change the page: el.textContent = …, el.classList.add("on").', 'fetch(url) returns a Promise; use async/await and check res.ok; res.json() parses the body.'],
  'const list = document.querySelector("#movies");\nconst btn = document.querySelector("#load");\nbtn.addEventListener("click", async () => {\n  const res = await fetch("/api/movies");\n  if (!res.ok) {\n    list.textContent = "Failed to load";\n    return;\n  }\n  const movies = await res.json();\n  list.innerHTML = movies.map(m => `<li>${m.title}</li>`).join("");\n});',
  ['Find the list element by id.', 'Find the button.', 'Run this async function on every click.', 'Send GET /api/movies and wait for the response.', 'ok is true for 200–299.',
   'Show an error message.', 'Stop here.', '…', 'Parse the JSON body.', 'Build <li> items and put them on the page.', '…'],
  'querySelector · addEventListener("click", fn) · textContent / classList · await fetch(url) · res.ok · await res.json()',
  ['fetch does not throw on 404/500: check res.ok.', 'innerHTML with user input is an XSS risk; prefer textContent.'],
  [D('Find the element with id "total".', 'const total = document.querySelector("#total");', 'const total = document.querySelector("#total");', 'querySelector', 'document.querySelector("#total")', ['getElement', 'find', 'select'],
     'querySelector takes any CSS selector: #id, .class, tag.'),
   D('Run a function when the button is clicked.', 'btn.addEventListener("click", onBook);', 'btn.addEventListener("click", onBook);', 'addEventListener', 'btn.addEventListener("click", onBook)', ['on', 'listen', 'bind'],
     'Pass the function itself (onBook), not onBook().'),
   D('Request the movies from the API.', 'const res = await fetch("/api/movies");', 'const res = await fetch("/api/movies");', 'fetch', 'await fetch("/api/movies")', ['get', 'axios', 'request'],
     'fetch is built into browsers; await waits for the response.'),
   D('Read the JSON body of the response.', 'const data = await res.json();', 'const data = await res.json();', 'json', 'await res.json()', ['body', 'parse', 'text'],
     'res.json() is also async, so it needs await.'),
   D('Send JSON with a POST request.', 'await fetch("/api/bookings", {\n  method: "POST",\n  headers: { "Content-Type": "application/json" },\n  body: JSON.stringify(booking),\n});', '  body: JSON.stringify(booking),', 'stringify', 'JSON.stringify(booking)', ['parse', 'dumps', 'toString'],
     'The body must be a string; JSON.stringify turns the object into JSON text.')], run='js'),

U('w5', 'web', 'React: components & hooks', 'Most frontend jobs use React. Components + state + effects cover 80% of it.',
  ['A component is a function returning JSX (HTML-like syntax).', 'Props pass data in: function Card({ title }).',
   'useState gives [value, setValue]; calling the setter re-renders.', 'useEffect(fn, [deps]) runs side effects like fetching; [] means once after first render.', 'Lists need a unique key: items.map(i => <li key={i.id}>…)'],
  'import { useState, useEffect } from "react";\nfunction MovieCard({ title, price }) {\n  return <li>{title}: ₹{price}</li>;\n}\nexport default function App() {\n  const [movies, setMovies] = useState([]);\n  const [count, setCount] = useState(0);\n  useEffect(() => {\n    fetch("/api/movies").then(r => r.json()).then(setMovies);\n  }, []);\n  return (\n    <main>\n      <button onClick={() => setCount(count + 1)}>Seats: {count}</button>\n      <ul>{movies.map(m => <MovieCard key={m.id} {...m} />)}</ul>\n    </main>\n  );\n}',
  ['Import the two most-used hooks.', 'A component receiving props by destructuring.', 'JSX: { } inserts JavaScript values.', '…', 'The main component.',
   'State: movies starts as an empty list.', 'Another piece of state.', 'Effect: runs after render…', '…fetches and stores the movies.', '[] → run once, not on every render.',
   'Return the UI.', '…', 'Clicking updates state → React re-renders.', 'Render a card per movie, each with a unique key.', '…', '…', '…'],
  'function C({ prop }) { return <jsx/> } · const [x, setX] = useState(init) · useEffect(fn, []) · key={id} · onClick={() => …}',
  ['Never change state directly (movies.push); call the setter with a new value.', 'onClick={doThing()} calls it immediately; pass () => doThing().', 'Missing key → React warnings and buggy lists.'],
  [D('Create a count state starting at 0.', 'const [count, setCount] = useState(0);', 'const [count, setCount] = useState(0);', 'useState', 'useState(0)', ['useEffect', 'useRef', 'state'],
     'useState returns the value and its setter as an array.'),
   D('Fetch data once after the first render.', 'useEffect(() => {\n  load();\n}, []);', '}, []);', '[]', '}, [])', ['{}', '()', 'null'],
     'An empty dependency array means "run once". Leaving it out runs after every render.'),
   D('Give each list item a unique key.', 'items.map(i => <li key={i.id}>{i.name}</li>)', 'items.map(i => <li key={i.id}>{i.name}</li>)', 'key', 'key={i.id}', ['id', 'ref', 'index'],
     'key helps React match items between renders. Use a stable id.'),
   D('Increase count on click.', '<button onClick={() => setCount(count + 1)}>+</button>', '<button onClick={() => setCount(count + 1)}>+</button>', 'setCount', 'setCount(count + 1)', ['count++', 'count', 'useState'],
     'Always use the setter; it schedules a re-render.'),
   D('Receive the title prop.', 'function Card({ title }) {\n  return <h3>{title}</h3>;\n}', 'function Card({ title }) {', '{ title }', 'Card({ title })', ['(title)', '[title]', 'props.title'],
     'Destructure props in the parameter list.')], run='jsx'),

# ======================= BACKEND =======================
U('b1', 'api', 'HTTP & REST', 'Every API conversation is HTTP. Interviewers always ask about methods and status codes.',
  ['Methods: GET read, POST create, PUT replace, PATCH update part, DELETE remove.',
   'Status codes: 200 OK, 201 Created, 204 No Content, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 422 validation error, 500 server error.',
   'REST: resources as nouns in URLs (/movies, /movies/3), actions as methods.', 'Headers carry metadata: Content-Type: application/json, Authorization: Bearer <token>.'],
  '# REST design for the cinema API\n# GET    /movies          -> 200, list of movies\n# GET    /movies/3        -> 200 movie, or 404\n# POST   /bookings        -> 201 Created\n# PATCH  /bookings/42     -> 200 updated\n# DELETE /bookings/42     -> 204 No Content\n# POST   /bookings (bad)  -> 422 validation error\n# GET    /me (no token)   -> 401 Unauthorized',
  ['A comment block describing the API.', 'Reading a collection: GET on a plural noun.', 'One item by id; 404 if it does not exist.', 'Creating returns 201.', 'Partial update.', 'Deleting usually returns 204 with no body.', 'FastAPI returns 422 when the body fails validation.', '401 = not logged in (403 = logged in but not allowed).'],
  'GET read · POST create · PUT/PATCH update · DELETE remove · 200 201 204 · 400 401 403 404 422 500',
  ['Do not put verbs in URLs (/getMovies); use GET /movies.', '401 means not authenticated; 403 means authenticated but forbidden.'],
  [D('Which method creates a new booking?', '# POST /bookings -> 201 Created', '# POST /bookings -> 201 Created', 'POST', 'POST /bookings', ['GET', 'PUT', 'DELETE'],
     'POST creates a new resource; the server returns 201.'),
   D('Status code for "created successfully".', '# POST /bookings -> 201 Created', '# POST /bookings -> 201 Created', '201', '201 Created', ['200', '204', '202'],
     '201 Created; 200 is a generic success.'),
   D('Status code when the movie id does not exist.', '# GET /movies/99 -> 404 Not Found', '# GET /movies/99 -> 404 Not Found', '404', '404 Not Found', ['400', '500', '410'],
     '404 = the resource was not found.'),
   D('Status code when no login token is sent.', '# GET /me (no token) -> 401 Unauthorized', '# GET /me (no token) -> 401 Unauthorized', '401', '401 Unauthorized', ['403', '400', '407'],
     '401 = who are you? 403 = I know who you are, but no.'),
   D('Header that says the body is JSON.', '# Content-Type: application/json', '# Content-Type: application/json', 'Content-Type', 'Content-Type: application/json', ['Accept', 'Body-Type', 'Format'],
     'Content-Type describes the body being sent; Accept says what you want back.')], run='none'),

U('b2', 'api', 'FastAPI: routes & parameters', 'FastAPI is the fastest way from a Python function to a documented API.',
  ['app = FastAPI(); decorate functions with @app.get("/path"), @app.post(...).',
   'Path parameters: @app.get("/movies/{movie_id}") with movie_id: int (validated automatically).',
   'Query parameters: any other function argument, e.g. limit: int = 10 → /movies?limit=5.',
   'Raise HTTPException(status_code=404, detail="…") for errors. Run with: uvicorn main:app --reload; docs at /docs.'],
  'from fastapi import FastAPI, HTTPException\napp = FastAPI()\nMOVIES = {1: {"id": 1, "title": "Misal Mission", "price": 200}}\n@app.get("/movies")\ndef list_movies(limit: int = 10):\n    return list(MOVIES.values())[:limit]\n@app.get("/movies/{movie_id}")\ndef get_movie(movie_id: int):\n    if movie_id not in MOVIES:\n        raise HTTPException(status_code=404, detail="Movie not found")\n    return MOVIES[movie_id]',
  ['Import the app class and the error helper.', 'Create the application object.', 'Fake data for now.', 'Register GET /movies.', 'limit is a query parameter with a default: /movies?limit=5.',
   'Returning a list or dict → FastAPI sends JSON.', 'Path parameter in braces.', 'Type hint int: "abc" gets a 422 automatically.', 'Check existence.', 'Return a clean 404 JSON error.', 'Found: return it.'],
  'app = FastAPI() · @app.get("/x/{id}") · def f(id: int, limit: int = 10) · raise HTTPException(404, "…") · uvicorn main:app --reload',
  ['The {name} in the path must match the parameter name.', 'Returning a value is enough; do not call json.dumps yourself.'],
  [D('Create the FastAPI application.', 'from fastapi import FastAPI\napp = FastAPI()', 'app = FastAPI()', 'FastAPI', 'FastAPI()', ['Flask', 'App', 'API'],
     'This object collects all your routes; uvicorn runs it.'),
   D('Register a GET route at /health.', 'from fastapi import FastAPI\napp = FastAPI()\n@app.get("/health")\ndef health():\n    return {"status": "ok"}', '@app.get("/health")', 'get', '@app.get("/health")', ['route', 'post', 'path'],
     'The decorator\'s method name is the HTTP verb.'),
   D('Declare a path parameter movie_id.', 'from fastapi import FastAPI\napp = FastAPI()\n@app.get("/movies/{movie_id}")\ndef get_movie(movie_id: int):\n    return {"id": movie_id}', '@app.get("/movies/{movie_id}")', '{movie_id}', '"/movies/{movie_id}"', ['<movie_id>', ':movie_id', '$movie_id'],
     'FastAPI uses {braces}. (:id is Express, <id> is Flask.)'),
   D('Add an optional query parameter limit defaulting to 10.', 'from fastapi import FastAPI\napp = FastAPI()\n@app.get("/movies")\ndef list_movies(limit: int = 10):\n    return {"limit": limit}', 'def list_movies(limit: int = 10):', 'limit: int = 10', 'list_movies(limit: int = 10)', ['limit=10: int', 'int limit = 10', 'limit = int(10)'],
     'Parameters not in the path become query parameters: /movies?limit=3.'),
   D('Return a 404 error.', 'from fastapi import HTTPException\ndef check(found):\n    if not found:\n        raise HTTPException(status_code=404, detail="Not found")', '        raise HTTPException(status_code=404, detail="Not found")', 'HTTPException', 'HTTPException(status_code=404, detail="Not found")', ['Exception', 'HTTPError', 'abort'],
     'FastAPI turns HTTPException into a JSON error response with that status.')], run='fastapi'),

U('b3', 'api', 'Pydantic models & POST', 'Pydantic validates every request body. No more manual if-checks.',
  ['class BookingIn(BaseModel): with typed fields defines the expected JSON.',
   'A parameter typed as a model is read from the request body and validated (bad data → 422).',
   'Field(gt=0, max_length=50) adds rules; set defaults for optional fields.',
   'response_model and status_code=201 shape the response.'],
  'from fastapi import FastAPI\nfrom pydantic import BaseModel, Field\napp = FastAPI()\nclass BookingIn(BaseModel):\n    movie_id: int\n    seats: list[str] = Field(min_length=1)\n    email: str\nclass BookingOut(BookingIn):\n    id: int\nBOOKINGS: list[BookingOut] = []\n@app.post("/bookings", response_model=BookingOut, status_code=201)\ndef create_booking(booking: BookingIn):\n    saved = BookingOut(id=len(BOOKINGS) + 1, **booking.model_dump())\n    BOOKINGS.append(saved)\n    return saved',
  ['Import FastAPI.', 'BaseModel for schemas, Field for rules.', '…', 'The shape the client must send.', 'Must be an int.', 'A non-empty list of strings.', 'A string.',
   'Output schema: everything in BookingIn plus id.', '…', 'An in-memory list (a database comes later).', 'POST route that returns 201 and BookingOut.',
   'booking is parsed from the JSON body and validated.', 'model_dump() turns the model into a dict; ** spreads it.', 'Save it.', 'FastAPI serialises it to JSON.'],
  'class M(BaseModel): x: int · Field(gt=0, min_length=1) · def f(body: M) · model_dump() · response_model=…, status_code=201',
  ['Pydantic v2 uses model_dump(); .dict() is the old v1 name.', 'Invalid bodies get 422 automatically; you do not write those checks.'],
  [D('Define a schema class for a movie.', 'from pydantic import BaseModel\nclass Movie(BaseModel):\n    title: str\n    price: int', 'class Movie(BaseModel):', 'BaseModel', 'Movie(BaseModel)', ['Model', 'Schema', 'dict'],
     'Inheriting BaseModel gives validation and JSON conversion.'),
   D('Require price to be greater than 0.', 'from pydantic import BaseModel, Field\nclass Movie(BaseModel):\n    price: int = Field(gt=0)', '    price: int = Field(gt=0)', 'gt', 'Field(gt=0)', ['min', 'ge', '>'],
     'gt = greater than; ge = greater or equal.'),
   D('Read the booking from the request body.', 'from fastapi import FastAPI\nfrom pydantic import BaseModel\napp = FastAPI()\nclass BookingIn(BaseModel):\n    movie_id: int\n@app.post("/bookings")\ndef create(booking: BookingIn):\n    return booking', 'def create(booking: BookingIn):', 'BookingIn', 'booking: BookingIn', ['dict', 'Request', 'Body'],
     'A model-typed parameter makes FastAPI read and validate the JSON body.'),
   D('Return status 201 from the route.', 'from fastapi import FastAPI\napp = FastAPI()\n@app.post("/items", status_code=201)\ndef add():\n    return {"ok": True}', '@app.post("/items", status_code=201)', 'status_code', 'status_code=201', ['status', 'code', 'response'],
     'status_code= sets the default success status.'),
   D('Convert a model to a dict.', 'from pydantic import BaseModel\nclass M(BaseModel):\n    a: int\ndata = M(a=1).model_dump()', 'data = M(a=1).model_dump()', 'model_dump', 'M(a=1).model_dump()', ['dict', 'to_dict', 'json'],
     'Pydantic v2: model_dump() for a dict, model_dump_json() for a JSON string.')], run='fastapi'),

U('b4', 'api', 'SQL essentials', 'Every backend stores data in a database. These queries are 80% of daily SQL.',
  ['SELECT cols FROM table WHERE cond ORDER BY col LIMIT n.', 'INSERT INTO t (a, b) VALUES (…); UPDATE t SET a = … WHERE …; DELETE FROM t WHERE ….',
   'JOIN combines tables on a key: FROM bookings b JOIN movies m ON m.id = b.movie_id.', 'GROUP BY with COUNT/SUM/AVG summarises; HAVING filters groups.', 'PRIMARY KEY identifies rows; FOREIGN KEY links tables.'],
  'CREATE TABLE movies (id INTEGER PRIMARY KEY, title TEXT NOT NULL, price INTEGER);\nCREATE TABLE bookings (id INTEGER PRIMARY KEY, movie_id INTEGER REFERENCES movies(id), seats INTEGER);\nINSERT INTO movies (title, price) VALUES (\'Misal Mission\', 200), (\'Zopun Za\', 180);\nINSERT INTO bookings (movie_id, seats) VALUES (1, 2), (1, 3), (2, 1);\nSELECT title, price FROM movies WHERE price < 190 ORDER BY price;\nSELECT m.title, SUM(b.seats) AS sold FROM bookings b JOIN movies m ON m.id = b.movie_id GROUP BY m.title HAVING SUM(b.seats) > 1;\nUPDATE movies SET price = 150 WHERE id = 2;',
  ['A table with a primary key and a required title.', 'bookings links to movies with a foreign key.', 'Insert two movies.', 'Insert three bookings.',
   'Filter and sort: Zopun Za 180.', 'Join, group per movie and keep groups with more than 1 seat sold: Misal Mission 5.', 'Always use WHERE with UPDATE, or every row changes.'],
  'SELECT … FROM … WHERE … ORDER BY … LIMIT · INSERT INTO t (cols) VALUES · UPDATE t SET … WHERE · JOIN … ON · GROUP BY + COUNT/SUM · HAVING',
  ['UPDATE/DELETE without WHERE hits every row.', 'WHERE filters rows before grouping; HAVING filters groups after.', 'Strings use single quotes in SQL.'],
  [D('Get all movies cheaper than 200.', 'SELECT * FROM movies WHERE price < 200;', 'SELECT * FROM movies WHERE price < 200;', 'WHERE', 'WHERE price < 200', ['HAVING', 'IF', 'FILTER'],
     'WHERE filters individual rows.'),
   D('Show the most expensive first.', 'SELECT title FROM movies ORDER BY price DESC;', 'SELECT title FROM movies ORDER BY price DESC;', 'DESC', 'ORDER BY price DESC', ['ASC', 'DOWN', 'REVERSE'],
     'DESC sorts high to low; ASC is the default.'),
   D('Add a new movie.', "INSERT INTO movies (title, price) VALUES ('Back Lagadungi', 150);", "INSERT INTO movies (title, price) VALUES ('Back Lagadungi', 150);", 'VALUES', "VALUES ('Back Lagadungi', 150)", ['SET', 'INTO', 'DATA'],
     'INSERT INTO table (columns) VALUES (values).'),
   D('Combine bookings with their movie titles.', 'SELECT m.title, b.seats FROM bookings b JOIN movies m ON m.id = b.movie_id;', 'SELECT m.title, b.seats FROM bookings b JOIN movies m ON m.id = b.movie_id;', 'ON', 'ON m.id = b.movie_id', ['WHERE', 'USING', 'WITH'],
     'JOIN … ON says which columns match between the tables.'),
   D('Count bookings per movie.', 'SELECT movie_id, COUNT(*) FROM bookings GROUP BY movie_id;', 'SELECT movie_id, COUNT(*) FROM bookings GROUP BY movie_id;', 'GROUP BY', 'COUNT(*) FROM bookings GROUP BY movie_id', ['ORDER BY', 'PARTITION', 'SPLIT BY'],
     'GROUP BY makes one row per movie_id; COUNT(*) counts rows in each group.')], run='sql'),

U('b5', 'api', 'Database in FastAPI (SQLModel)', 'Connect your API to a real database: create, read, update, delete.',
  ['SQLModel = SQLAlchemy + Pydantic: one class is both the table and the schema.',
   'create_engine(url) connects; SQLModel.metadata.create_all(engine) creates tables.',
   'A Session does the work: session.add(obj); session.commit(); session.refresh(obj).',
   'Read: session.get(Model, id) or session.exec(select(Model).where(…)).all().', 'Depends(get_session) gives each request its own session.'],
  'from fastapi import FastAPI, Depends, HTTPException\nfrom sqlmodel import SQLModel, Field, Session, create_engine, select\nclass Movie(SQLModel, table=True):\n    id: int | None = Field(default=None, primary_key=True)\n    title: str\n    price: int\nengine = create_engine("sqlite:///cinema.db")\nSQLModel.metadata.create_all(engine)\ndef get_session():\n    with Session(engine) as session:\n        yield session\napp = FastAPI()\n@app.post("/movies", status_code=201)\ndef add_movie(movie: Movie, session: Session = Depends(get_session)):\n    session.add(movie)\n    session.commit()\n    session.refresh(movie)\n    return movie\n@app.get("/movies")\ndef list_movies(session: Session = Depends(get_session)):\n    return session.exec(select(Movie).order_by(Movie.price)).all()\n@app.get("/movies/{movie_id}")\ndef get_movie(movie_id: int, session: Session = Depends(get_session)):\n    movie = session.get(Movie, movie_id)\n    if not movie:\n        raise HTTPException(status_code=404, detail="Not found")\n    return movie',
  ['FastAPI pieces.', 'SQLModel pieces.', 'table=True makes this class a database table.', 'Primary key; the database fills it in.', 'Columns…', '…',
   'Connect (SQLite file here; a PostgreSQL URL in production).', 'Create the tables if they do not exist.', 'A dependency…', '…opens a session…', '…hands it to the route, then closes it.',
   'The app.', 'Create route.', 'FastAPI injects a session.', 'Stage the new row.', 'Write it to the database.', 'Reload it to get the generated id.', 'Return it as JSON.',
   'List route.', '…', 'SELECT * FROM movie ORDER BY price.', 'Get-one route.', '…', 'Look up by primary key.', '…', 'Not found → 404.', '…'],
  'class M(SQLModel, table=True) · create_engine(url) · Session · add → commit → refresh · session.get(M, id) · select(M).where(…) · Depends(get_session)',
  ['Forgetting commit() means nothing is saved.', 'One session per request: use the dependency, not a global session.'],
  [D('Mark the class as a database table.', 'from sqlmodel import SQLModel, Field\nclass Movie(SQLModel, table=True):\n    id: int | None = Field(default=None, primary_key=True)\n    title: str', 'class Movie(SQLModel, table=True):', 'table=True', 'SQLModel, table=True', ['db=True', 'table', 'orm=True'],
     'Without table=True, SQLModel makes only a schema, no table.'),
   D('Save the new object to the database.', 'from sqlmodel import SQLModel, Field, Session, create_engine\nclass Movie(SQLModel, table=True):\n    id: int | None = Field(default=None, primary_key=True)\n    title: str\nengine = create_engine("sqlite://")\nSQLModel.metadata.create_all(engine)\nwith Session(engine) as session:\n    movie = Movie(title="X")\n    session.add(movie)\n    session.commit()', '    session.commit()', 'commit', 'session.commit()', ['save', 'flush', 'push'],
     'add() stages; commit() writes the transaction.'),
   D('Fetch a row by primary key.', 'from sqlmodel import SQLModel, Field, Session, create_engine\nclass Movie(SQLModel, table=True):\n    id: int | None = Field(default=None, primary_key=True)\n    title: str\nengine = create_engine("sqlite://")\nSQLModel.metadata.create_all(engine)\nwith Session(engine) as session:\n    movie = session.get(Movie, 1)', '    movie = session.get(Movie, 1)', 'get', 'session.get(Movie, 1)', ['find', 'fetch', 'query'],
     'session.get returns the row or None.'),
   D('Query movies cheaper than 200.', 'from sqlmodel import SQLModel, Field, Session, create_engine, select\nclass Movie(SQLModel, table=True):\n    id: int | None = Field(default=None, primary_key=True)\n    price: int\nengine = create_engine("sqlite://")\nSQLModel.metadata.create_all(engine)\nwith Session(engine) as session:\n    cheap = session.exec(select(Movie).where(Movie.price < 200)).all()', '    cheap = session.exec(select(Movie).where(Movie.price < 200)).all()', 'where', 'select(Movie).where(Movie.price < 200)', ['filter', 'having', 'if'],
     'select(Model).where(condition) builds the SQL; exec(...).all() runs it.'),
   D('Inject a database session into the route.', 'from fastapi import FastAPI, Depends\nfrom sqlmodel import Session, create_engine\nengine = create_engine("sqlite://")\ndef get_session():\n    with Session(engine) as session:\n        yield session\napp = FastAPI()\n@app.get("/ping")\ndef ping(session: Session = Depends(get_session)):\n    return {"ok": True}', 'def ping(session: Session = Depends(get_session)):', 'Depends', 'Depends(get_session)', ['Inject', 'Use', 'Provide'],
     'Depends calls get_session for each request and passes the result in.')], run='fastapi'),

U('b6', 'api', 'Auth, CORS & settings', 'Login is in every app. Hash passwords, issue JWTs and protect routes.',
  ['Never store plain passwords: hash on signup, verify on login (pwdlib / Argon2).',
   'On login, issue a JWT: jwt.encode({"sub": user, "exp": …}, SECRET, algorithm="HS256").',
   'Protected routes depend on a function that decodes the token and raises 401 if it is bad.',
   'CORS lets your React app (another origin) call the API. Secrets come from environment variables, never from code.'],
  'import os\nfrom datetime import datetime, timedelta, timezone\nimport jwt\nfrom pwdlib import PasswordHash\nfrom fastapi import FastAPI, Depends, HTTPException\nfrom fastapi.security import OAuth2PasswordBearer\nfrom fastapi.middleware.cors import CORSMiddleware\nSECRET = os.getenv("SECRET_KEY", "dev-only-secret")\nhasher = PasswordHash.recommended()\nUSERS = {"gargey": hasher.hash("zopun123")}\noauth2 = OAuth2PasswordBearer(tokenUrl="login")\napp = FastAPI()\napp.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])\n@app.post("/login")\ndef login(username: str, password: str):\n    hashed = USERS.get(username)\n    if not hashed or not hasher.verify(password, hashed):\n        raise HTTPException(status_code=401, detail="Bad credentials")\n    exp = datetime.now(timezone.utc) + timedelta(hours=1)\n    token = jwt.encode({"sub": username, "exp": exp}, SECRET, algorithm="HS256")\n    return {"access_token": token, "token_type": "bearer"}\ndef current_user(token: str = Depends(oauth2)) -> str:\n    try:\n        return jwt.decode(token, SECRET, algorithms=["HS256"])["sub"]\n    except jwt.PyJWTError:\n        raise HTTPException(status_code=401, detail="Invalid token")\n@app.get("/me")\ndef me(user: str = Depends(current_user)):\n    return {"user": user}',
  ['Read environment variables.', 'For token expiry times.', 'PyJWT.', 'Password hashing (Argon2).', 'FastAPI pieces.', 'Reads "Authorization: Bearer <token>".', 'CORS middleware.',
   'Secret from the environment, with a dev fallback.', 'A recommended hasher.', 'Store only hashes.', 'Tells FastAPI/Swagger where tokens come from.', 'The app.',
   'Allow the React dev server to call this API.', 'Login route.', '…', 'Find the stored hash.', 'Verify the password against the hash.', 'Wrong → 401.',
   'Token valid for 1 hour.', 'Sign a token whose subject is the username.', 'Return the token.', 'A dependency for protected routes.', '…', 'Decode and check signature and expiry.', 'Bad or expired token…', '…→ 401.',
   'Protected route.', 'Only runs if current_user succeeded.', '…'],
  'hasher.hash(pw) / hasher.verify(pw, h) · jwt.encode({"sub": u, "exp": t}, SECRET, algorithm="HS256") · Depends(current_user) · 401 · CORSMiddleware · os.getenv("SECRET_KEY")',
  ['Never commit secrets to git; use environment variables.', 'JWTs are signed, not encrypted: do not put secrets inside.', 'allow_origins=["*"] with credentials is unsafe in production.'],
  [D('Hash a password before saving it.', 'from pwdlib import PasswordHash\nhasher = PasswordHash.recommended()\nhashed = hasher.hash("secret123")', 'hashed = hasher.hash("secret123")', 'hash', 'hasher.hash("secret123")', ['encrypt', 'encode', 'md5'],
     'Hashing is one-way; you verify later, you never decrypt.'),
   D('Check a login password against the stored hash.', 'from pwdlib import PasswordHash\nhasher = PasswordHash.recommended()\nh = hasher.hash("pw")\nok = hasher.verify("pw", h)', 'ok = hasher.verify("pw", h)', 'verify', 'hasher.verify("pw", h)', ['check', 'compare', 'decrypt'],
     'verify(plain, hashed) re-hashes and compares safely.'),
   D('Create a signed token for user "gargey".', 'import jwt\ntoken = jwt.encode({"sub": "gargey"}, "secret", algorithm="HS256")', 'token = jwt.encode({"sub": "gargey"}, "secret", algorithm="HS256")', 'encode', 'jwt.encode({"sub": "gargey"}, "secret", algorithm="HS256")', ['sign', 'dumps', 'create'],
     'sub (subject) is the standard claim for "who this token is for".'),
   D('Protect a route with the current_user dependency.', 'from fastapi import FastAPI, Depends\napp = FastAPI()\ndef current_user():\n    return "gargey"\n@app.get("/me")\ndef me(user: str = Depends(current_user)):\n    return {"user": user}', 'def me(user: str = Depends(current_user)):', 'Depends', 'Depends(current_user)', ['Auth', 'Security', 'Protect'],
     'If current_user raises 401, the route never runs.'),
   D('Read the secret key from the environment.', 'import os\nSECRET = os.getenv("SECRET_KEY", "dev-only")', 'SECRET = os.getenv("SECRET_KEY", "dev-only")', 'getenv', 'os.getenv("SECRET_KEY", "dev-only")', ['env', 'environ', 'secret'],
     'Secrets live in the environment (or a .env file), not in source code.')], run='fastapi'),

# ======================= SHIP =======================
U('s1', 'ship', 'Git, requirements & deploy', 'Code that is not shipped does not count. This is the last 20%.',
  ['git add → git commit -m "msg" → git push. Branches: git switch -c feature.', 'requirements.txt pins dependencies; never commit .venv or secrets (.gitignore).',
   'Run in production: uvicorn main:app --host 0.0.0.0 --port 8000.', 'Docker packages app + Python into one image: build once, run anywhere.'],
  'FROM python:3.12-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\nEXPOSE 8000\nCMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]',
  ['Start from a small official Python image.', 'Work inside /app.', 'Copy only requirements first…', '…so this layer is cached when only code changes.', 'Copy the app code.', 'Document the port.', 'Start the server, listening on all interfaces.'],
  'git add . && git commit -m "…" && git push · pip install -r requirements.txt · uvicorn main:app --host 0.0.0.0 · FROM / COPY / RUN / CMD',
  ['--reload is for development only.', 'Listening on 127.0.0.1 inside Docker makes the app unreachable; use 0.0.0.0.', '.env and .venv belong in .gitignore.'],
  [D('Save staged changes with a message.', '# git commit -m "Add booking API"', '# git commit -m "Add booking API"', 'commit', 'git commit -m "Add booking API"', ['save', 'push', 'add'],
     'commit records a snapshot locally; push sends commits to GitHub.'),
   D('Install all dependencies from the file.', '# pip install -r requirements.txt', '# pip install -r requirements.txt', '-r', 'pip install -r requirements.txt', ['-f', '-i', '--file'],
     '-r reads package names (and versions) from a requirements file.'),
   D('Start the API server for production.', '# uvicorn main:app --host 0.0.0.0 --port 8000', '# uvicorn main:app --host 0.0.0.0 --port 8000', 'main:app', 'uvicorn main:app', ['main.py', 'app:main', 'main.app'],
     'module:variable → the app object inside main.py.'),
   D('Choose the base image in a Dockerfile.', 'FROM python:3.12-slim', 'FROM python:3.12-slim', 'FROM', 'FROM python:3.12-slim', ['IMAGE', 'BASE', 'USE'],
     'Every Dockerfile starts with FROM.'),
   D('Run a command while building the image.', 'RUN pip install --no-cache-dir -r requirements.txt', 'RUN pip install --no-cache-dir -r requirements.txt', 'RUN', 'RUN pip install', ['CMD', 'EXEC', 'DO'],
     'RUN executes at build time; CMD is what runs when the container starts.')], run='none'),
]

PROJECT = [
    {'need': [], 'name': 'Empty folder', 'kind': 'term', 'log': [['c', '$ python cinema.py'], ['er', "python: can't open file 'cinema.py': [Errno 2] No such file or directory"]],
     'w': 'Nothing yet. Every big project starts with one small script.'},
    {'need': ['p1', 'p2', 'p3', 'p4'], 'name': 'First Python script', 'kind': 'term',
     'log': [['c', '$ python cinema.py'], ['o', '🎬 Dhoomby Cinema: now showing'], ['o', '1. Misal Mission      ₹200.00'], ['o', '2. Zopun Za Returns   ₹180.00'], ['o', '3. Back Lagadungi 2   ₹150.00'], ['o', 'Pick a movie (1-3): 2'], ['ok', 'Great choice: Zopun Za Returns!']],
     'w': 'Variables, f-strings, if, a for loop over a list and int(input()) already make a working program.'},
    {'need': ['p5', 'p6', 'p7', 'p8'], 'name': 'Ticket calculator', 'kind': 'term',
     'log': [['c', '$ python cinema.py'], ['o', 'Seats (comma separated): c4, C5 ,c4'], ['o', 'Unique seats: C4, C5'], ['j', "{'C4': 'Zopun Za Returns', 'C5': 'Zopun Za Returns'}"], ['ok', 'Total: 2 × ₹180 = ₹360']],
     'w': 'String cleaning (strip, upper, split), a set to drop the duplicate C4, and a dict comprehension mapping seats to the movie.'},
    {'need': ['p9', 'p10', 'p11', 'p12', 'p13'], 'name': 'Bookings saved to a file', 'kind': 'term',
     'log': [['c', '$ python -m cinema book --movie 2 --seats C4,C5'], ['ok', 'Booking #1 saved to bookings.json'], ['c', '$ python -m cinema book --movie 9'], ['er', 'Error: movie 9 does not exist (ValueError)'], ['c', '$ cat bookings.json'], ['j', '[\n  {"id": 1, "movie": "Zopun Za Returns", "seats": ["C4", "C5"], "total": 360}\n]']],
     'w': 'Functions, a Booking dataclass, try/except for bad input, and JSON files for saving. It is a real CLI app.'},
    {'need': ['w1', 'w2'], 'name': 'Static website', 'kind': 'page', 'fe': 5,
     'w': 'HTML gives the structure; CSS flexbox and grid make it look like a real cinema site.'},
    {'need': ['w3', 'w4', 'w5'], 'name': 'Interactive React frontend', 'kind': 'page', 'fe': 7,
     'w': 'JavaScript and React add the seat picker, live search and genre filters.'},
    {'need': ['b1', 'b2', 'b3'], 'name': 'FastAPI backend', 'kind': 'term',
     'log': [['c', '$ uvicorn main:app --reload'], ['ok', 'INFO:     Uvicorn running on http://127.0.0.1:8000'], ['c', '$ curl localhost:8000/movies?limit=2'], ['j', '[{"id": 1, "title": "Misal Mission", "price": 200}, {"id": 2, "title": "Zopun Za Returns", "price": 180}]'],
             ['c', '$ curl -X POST localhost:8000/bookings -d \'{"movie_id": 2, "seats": []}\''], ['er', '422 Unprocessable Entity: seats should have at least 1 item'], ['o', 'Swagger docs: http://127.0.0.1:8000/docs']],
     'w': 'Routes, path and query parameters, Pydantic validation and automatic docs at /docs.'},
    {'need': ['b4', 'b5'], 'name': 'Real database', 'kind': 'term',
     'log': [['o', 'INFO  sqlalchemy: CREATE TABLE movie (id INTEGER PRIMARY KEY, title VARCHAR, price INTEGER)'], ['c', '$ curl -X POST localhost:8000/movies -d \'{"title": "Misal Mission", "price": 200}\''], ['ok', '201 Created {"id": 1, "title": "Misal Mission", "price": 200}'],
             ['c', '$ sqlite3 cinema.db "SELECT m.title, SUM(b.seats) FROM booking b JOIN movie m ON m.id = b.movie_id GROUP BY m.title;"'], ['j', 'Misal Mission|5\nZopun Za Returns|2']],
     'w': 'SQL and SQLModel: data now survives restarts, and JOIN/GROUP BY answer business questions.'},
    {'need': ['b6', 's1'], 'name': 'Secure & live 🚀', 'kind': 'page', 'fe': 8,
     'log': [['c', '$ docker build -t dhoomby . && docker run -p 8000:8000 dhoomby'], ['c', '$ curl -i localhost:8000/me'], ['er', '401 Unauthorized'], ['ok', '🚀 Live at https://dhoomby.example']],
     'w': 'Hashed passwords, JWT login, CORS for the React app, and a Docker deploy. A full-stack Python web app, end to end.'},
]

if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import content2, content3, content4, content6, content10
    UNITS = UNITS + content2.NEW_UNITS + content3.SQL + content4.CERT_UNITS + content10.AI
    if not any(x['id'] == 'ai' for x in content2.PATHS): content2.PATHS.append(content10.PATH)
    ids = set()
    n = 0
    for u in UNITS:
        assert u['id'] not in ids; ids.add(u['id'])
        assert len(u['lines']) == len(u['code'].split('\n')), (u['id'], len(u['lines']), len(u['code'].split('\n')))
        assert len(u['drills']) == 5, u['id']
        for d in u['drills']:
            assert d['key'] in d['code'].split('\n'), (u['id'], d['key'])
            assert d['phrase'] in d['key'], (u['id'], d['phrase'])
            assert d['word'] in d['phrase'], (u['id'], d['word'])
            assert d['word'] not in d['opts'] and len(d['opts']) == 3, (u['id'], d['word'])
            n += 1
        for i, d in enumerate(u['drills']):
            r = content6.REF.get((u['id'], i))
            if r:
                assert len(d['key'].strip()) <= 8 or d['key'].strip() not in [l.strip() for l in r.split('\n')], (u['id'], i, 'ref gives the answer away')
                d['ref'] = r
        for q in u.get('quiz', []):
            assert len(q['opts']) == 4 and len(set(q['opts'])) == 4 and 0 <= q['a'] < 4, (u['id'], q['q'])
    import content5
    cat_ids = {c['id'] for c in content5.CATS}
    seen_iv = set()
    for c in content5.CARDS:
        assert c['id'] not in seen_iv and c['cat'] in cat_ids and c['a'], c['id']; seen_iv.add(c['id'])
    for pid, cats in content5.PATH_CATS.items():
        assert all(x in cat_ids for x in cats), pid
    SHOW = ('id', 'cat', 'q', 'a', 'tip', 'freq', 'code', 'lang', 'sol', 'title', 'learn')
    import content27, content28, content29, content30   # learn-first concept lessons, one per card
    _LEARN = {**content27.LEARN, **content28.LEARN, **content29.LEARN, **content30.LEARN}
    for c in content5.CARDS:
        assert c['id'] in _LEARN, 'no concept lesson for interview card ' + c['id']
        assert _LEARN[c['id']]['t'] and _LEARN[c['id']]['p'], c['id']
        c['learn'] = _LEARN[c['id']]
    import content31   # deep coding lessons: spec, brute force, steps, generated dry runs, edge cases, follow-ups
    _bad = content31.check(content5.CARDS)
    assert not _bad, ('deep lesson example does not match the solution', _bad)
    for c in content5.CARDS:
        if c['cat'] == 'code':
            assert c['id'] in content31.DEEP, 'no deep lesson for coding card ' + c['id']
            c['learn'] = dict(c['learn'], deep={k: v for k, v in content31.DEEP[c['id']].items()})
            for e in c['learn']['deep']['ex']:
                e.pop('call', None); e.pop('want', None)
    import cpp_iv_check   # C++ answers of the coding cards (checked with g++ by cpp_iv_check.py)
    IVCPP = cpp_iv_check.load()['q']
    for c in content5.CODING:
        assert c['id'] in IVCPP, 'no C++ for interview card ' + c['id']
        c['sol']['cpp'] = IVCPP[c['id']]
    IV = {'cats': content5.CATS, 'pathCats': content5.PATH_CATS, 'pathLang': content5.PATH_LANG,
          'cards': [{k: c[k] for k in SHOW if c.get(k)} for c in content5.CARDS]}
    print(len(IV['cards']), 'interview cards')
    import content7, content8, re as _re
    _outs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blocks_out.json')))
    BLOCKS = {}
    for pid, bl in content7.BLOCKS.items():
        assert len(bl) == 15, pid
        for blk in bl:
            ls = [l.strip() for l in blk['code'].split('\n')]
            for st in blk['steps']:
                assert ls.count(st['line'].strip()) == 1, (blk['id'], st['line'])
            ex = content8.RAW[blk['id']]
            assert len(ex) == len(blk['code'].split('\n')), (blk['id'], 'explanations')
            blk['expl'] = ex
            out = _outs.get(blk['id'])
            if out: blk['out'] = out.replace('<!-- -->', '')
        BLOCKS[pid] = bl
    import content15   # 🎮 Game code pack: 12 programs + 24 tasks, checked and run by verify10.py
    for blk in content15.BLOCKS:
        ls = [l.strip() for l in blk['code'].split('\n')]
        for st in blk['steps']:
            assert ls.count(st['line'].strip()) == 1, (blk['id'], st['line'])
        assert len(content15.EXPL[blk['id']]) == len(blk['code'].split('\n')), (blk['id'], 'explanations')
        blk['expl'] = content15.EXPL[blk['id']]
        if blk['id'] in _outs: blk['out'] = _outs[blk['id']]
    BLOCKS['game'] = content15.BLOCKS
    print(sum(len(b) for b in BLOCKS.values()), 'code blocks')
    import content9
    _touts = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tasks_out.json')))
    TASKS = {}
    for pid, tl in content9.TASKS.items():
        assert len(tl) == 15, pid
        TASKS[pid] = []
        for t in tl:
            assert t['code'].count('@@') == 1, t['id']
            c = content9.compact(t['sol'])
            for ch in t['checks']:
                assert re.search(ch['re'], c, re.I), (t['id'], ch['msg'])
            item = {k: t[k] for k in ('id', 'title', 'context', 'code', 'task', 'sol', 'checks', 'why', 'lang')}
            if t['id'] in _touts: item['out'] = _touts[t['id']]
            TASKS[pid].append(item)
    import content12, content13, content14   # practice programs: Java (from Izumi's own programs), Node.js, Oracle SQL; checked by verify9.py
    for pid, extra in (('java', content12.TASKS), ('node', content13.TASKS), ('sql', content14.TASKS)):
        for t in extra:
            assert t['code'].count('@@') == 1, t['id']
            for ch in t['checks']:
                assert re.search(ch['re'], content9.compact(t['sol']), re.I), (t['id'], ch['msg'])
            item = {k: t[k] for k in ('id', 'title', 'context', 'code', 'task', 'sol', 'checks', 'why', 'lang', 'unit')}
            if t.get('group'): item['group'] = t['group']
            if item['lang'] == 'pg': item['lang'] = 'sql'   # plain PostgreSQL: shown with SQL styling
            if t['id'] in _touts: item['out'] = _touts[t['id']]
            TASKS[pid].append(item)
    import content11   # AI & ML practice programs (3 per unit), shown as the AI path's real tasks; checked by verify8.py
    TASKS['ai'] = []
    for t in content11.TASKS:
        assert t['code'].count('@@') == 1, t['id']
        for ch in t['checks']:
            assert re.search(ch['re'], content9.compact(t['sol']), re.I), (t['id'], ch['msg'])
        item = {k: t[k] for k in ('id', 'title', 'context', 'code', 'task', 'sol', 'checks', 'why', 'lang', 'unit')}
        if t['id'] in _touts: item['out'] = _touts[t['id']]
        TASKS['ai'].append(item)
    _gt = {b['id']: b['title'] for b in content15.BLOCKS}
    TASKS['game'] = []
    for t in content15.TASKS:
        assert t['code'].count('@@') == 1 and any(l.strip() == '@@' for l in t['code'].split('\n')), t['id']
        item = {k: t[k] for k in ('id', 'title', 'context', 'code', 'task', 'sol', 'checks', 'why', 'lang')}
        item['game'], item['block'], item['group'] = True, t['group'], _gt[t['group']]
        if t['id'] in _touts: item['out'] = _touts[t['id']]
        TASKS['game'].append(item)
    print(sum(len(v) for v in TASKS.values()), 'real tasks')
    PROJECTS = dict(content2.PROJECTS, py=PROJECT, ai=content10.PROJECT)
    for proj in PROJECTS.values():
        for p in proj:
            for x in p['need']: assert x in ids, x
    for path in content2.PATHS:
        allu = [x for sec in path['sections'] for x in sec['units']]
        assert all(x in ids for x in allu), path['id']
        for p in PROJECTS[path['project']]:
            assert all(x in allu for x in p['need']), (path['id'], p['name'])
    print(len(UNITS), 'units,', n, 'drills')
    import dsa1, dsa2, dsa3, dsa4, dsa8, dsa7, dsa_nqt, dsa_kit
    DSA_P = dsa1.PATTERNS + dsa2.PATTERNS + dsa3.PATTERNS + dsa4.PATTERNS + dsa8.PATTERNS + dsa7.PATTERNS + dsa_nqt.PATTERNS
    assert len(DSA_P) == 47 and not dsa_kit.lint(DSA_P)
    # C++ lives in app/cpp/*.cpp (tested by cpp_kit.py); every challenge, template and syntax row must have it
    import cpp_kit
    CPP = cpp_kit.load()
    for pat in DSA_P:
        assert pat['id'] in CPP['tpl'], 'no C++ template for ' + pat['id']
        cells = CPP['syn'].get(pat['id'], {})
        assert sorted(cells) == list(range(len(pat['syn']))), 'C++ syntax rows of ' + pat['id']
        pat['tpl']['cpp'] = CPP['tpl'][pat['id']]
        pat['syn'] = [list(r) + [cells[i]] for i, r in enumerate(pat['syn'])]
        for q in pat['qs']:
            assert q['id'] in CPP['q'], 'no C++ for ' + q['id']
            q['sol']['cpp'] = CPP['q'][q['id']]
    for pat in DSA_P:
        for q in pat['qs']:
            js = q['sol']['js']
            m = re.search(r'^function (\w+)\(([^)]*)\)', js, re.M)
            q['fn'], q['params'] = m.group(1), [x.strip() for x in m.group(2).split(',') if x.strip()]
            heap = 'class Heap' in js
            q['stub'] = {
                'js': ('// A Heap class is ready to use: new Heap((a, b) => a < b)\n' if heap else '') + m.group(0) + ' {\n  // your code\n}',
                'py': '\n'.join(l for l in q['sol']['py'].split('\n')[:q['sol']['py'].split('\n').index(next(l for l in q['sol']['py'].split('\n') if l.startswith('def ')))] if l.startswith(('import', 'from'))) + ('\n' if q['sol']['py'].startswith(('import', 'from')) else '') + next(l for l in q['sol']['py'].split('\n') if l.startswith('def ')) + '\n    # your code\n    pass',
                'cpp': ''.join(l + '\n' for l in q['sol']['cpp'].split('\n') if l.startswith('struct ')) + re.search(r'^[^\s/][^\n]*\b' + q['fn'] + r'\([^\n]*\{\s*$', q['sol']['cpp'], re.M).group(0).rstrip() + '\n    // your code\n}',
                'java': ''.join(l + '\n' for l in q['sol']['java'].split('\n') if l.startswith('static class')) + re.search(r'^static (?!class)[^\n]*\b' + q['fn'] + r'\([^\n]*\{', q['sol']['java'], re.M).group(0) + '\n    // your code\n}',
            }
    print(len(DSA_P), 'DSA patterns,', sum(len(p['qs']) for p in DSA_P), 'challenges')
    import dsa_simple, dsa_trace
    for pat in DSA_P:
        for q in pat['qs']:
            q['simple'], q['like'] = dsa_simple.S[q['id']]
            q['dry'] = dsa_trace.trace(q)
    most = {i: name for _, items in dsa8.MOST for i, name in items}
    known = {q['id'] for pat in DSA_P for q in pat['qs']}
    assert set(most) <= known, set(most) - known
    assert len(most) == sum(len(items) for _, items in dsa8.MOST), 'a challenge is listed twice'
    for pat in DSA_P:
        for q in pat['qs']:
            if q['id'] in most: q['most'] = most[q['id']]
    import dsa_mcq, dsa_story
    dsa_mcq.build(DSA_P, dsa_story)
    for pat in DSA_P:
        for k in ('py', 'js', 'java', 'cpp'):
            pat['tpl'][k] = re.sub(r'(\S) {3,}(#|//)', r'\1  \2', pat['tpl'][k])
    DSA = {'patterns': DSA_P, 'nodes': {'py': dsa_kit.PY_NODES.strip(), 'js': dsa_kit.JS_NODES.strip(), 'java': dsa_kit.JAVA_NODES.strip(), 'cpp': cpp_kit.CPP_NODES.strip()}, 'heap': dsa2.HEAP_JS, 'most': [[g, [i for i, _ in items]] for g, items in dsa8.MOST]}
    import content16, content17, langkit, levels   # 📖 Brainrot Story + 🔮 Tarot Trials (verify11/12/13/14)
    import content18, content19, content20, content21, content22   # C++/Java versions, deep dives, levels 2–9
    _dir = os.path.dirname(os.path.abspath(__file__))
    _so, _to, _lo, _lg = (json.load(open(os.path.join(_dir, f))) for f in ('story_out.json', 'tarot_out.json', 'levels_out.json', 'lang_out.json'))
    def _step(st, pyout):
        """Python step without test-only fields, plus st['langs'][lg] = the fields that change in C++/Java."""
        st = {k: v for k, v in st.items() if k not in ('alts', 'wrong')}
        if st['type'] == 'code':
            assert st['id'] in pyout, (st['id'], 'run the verify scripts')
            st['out'] = pyout[st['id']]
        for lg in ('cpp', 'java'):
            ov = langkit.STEP.get((st['id'], lg))
            if ov is None: continue
            ov = {k: v for k, v in ov.items() if k not in ('alts', 'wrong')}
            if st['type'] == 'code':
                ov['lang'] = lg
                ov['out'] = _lg[st['id']][lg]
            st.setdefault('langs', {})[lg] = ov
        if st['type'] == 'code':
            assert set(st.get('langs', {})) == {'cpp', 'java'}, (st['id'], 'needs C++ and Java versions')
        return st
    STORY = {'chapters': [], 'endings': [{'min': m, 'title': t, 'text': x} for m, t, x in content16.ENDINGS]}
    for ch in content16.CHAPTERS:
        assert ch['id'] in _so and len(_so[ch['id']]['choices']) == len(ch['choices']), (ch['id'], 'run verify11.py')
        c2 = dict(ch, choices=[dict(c, out=o) for c, o in zip(ch['choices'], _so[ch['id']]['choices'])], steps=[_step(st, _so) for st in ch['steps']])
        c2['langs'] = {lg: {'programs': [langkit.subc(langkit.PROG[(ch['id'], lg)], cc) for cc in langkit.CHOICE[(ch['id'], lg)]],
                            'outs': _lg[ch['id']][lg]['choices']} for lg in ('cpp', 'java')}
        STORY['chapters'].append(c2)
    TAROT = {'realms': [{'min': m, 'title': t} for m, t in content17.REALMS], 'kinds': levels.KINDS, 'trials': []}
    for tr in content17.TRIALS:
        t2 = dict(tr, cards=[], levels=[])
        for cd in tr['cards']:
            assert cd['id'] in _to, (cd['id'], 'run verify12.py')
            c2 = dict(cd, out=_to[cd['id']]['out'], qi=_to[cd['id']]['qi'], steps=[_step(st, _to) for st in cd['steps']] + [_step(levels.DEEP[cd['id']], _lo)])
            c2['langs'] = {lg: {'program': langkit.PROG[(cd['id'], lg)], 'out': _lg[cd['id']][lg]['out'], 'qi': _lg[cd['id']][lg]['qi']} for lg in ('cpp', 'java')}
            t2['cards'].append(c2)
        for lv in levels.LEVELS[tr['id']]:
            t2['levels'].append(dict(lv, steps=[_step(st, _lo) for st in lv['steps']]))
        TAROT['trials'].append(t2)
    import content23   # ⚙️ Systems Sect: 6 C++ trials, measured time (verify15.py)
    _sx = json.load(open(os.path.join(_dir, 'sys_out.json')))
    def _sstep(st):
        st = {k: v for k, v in st.items() if k not in ('alts', 'wrong')}
        if st['type'] == 'code':
            assert st['id'] in _sx, (st['id'], 'run verify15.py')
            st['out'] = _sx[st['id']]
        return st
    for tr in content23.SYS:
        t2 = dict(tr, cards=[], levels=[])
        for cd in tr['cards']:
            assert cd['id'] in _sx, (cd['id'], 'run verify15.py')
            t2['cards'].append(dict(cd, out=_sx[cd['id']]['out'], qi=_sx[cd['id']]['ms'], steps=[_sstep(st) for st in cd['steps']]))
        for lv in tr['levels']:
            t2['levels'].append(dict(lv, steps=[_sstep(st) for st in lv['steps']]))
        TAROT['trials'].append(t2)
    TAROT['realms'][-1]['min'] = sum(len(t['cards']) for t in TAROT['trials'])   # Immortal Coder = every card in both sects
    STORY['tarot'] = TAROT
    import content25   # 🌱 Foundations (verify17.py)
    _fo = json.load(open(os.path.join(_dir, 'found_out.json')))
    import content26   # ⚡ Surprise Drops (verify17.py)
    FOUND = []
    def _fsteps(ch):
        steps = []
        for st in ch['steps']:
            st2 = {k: v for k, v in st.items() if k not in ('alts', 'wrong')}
            if st2['type'] == 'code': st2['out'] = _fo[st['id']]['py']
            for lg in ('cpp', 'java'):
                ov = langkit.STEP.get((st['id'], lg))
                if ov is None: continue
                ov = {k: v for k, v in ov.items() if k not in ('alts', 'wrong')}
                if st2['type'] == 'code': ov['lang'], ov['out'] = lg, _fo[st['id']][lg]
                st2.setdefault('langs', {})[lg] = ov
            steps.append(st2)
        return steps
    DROPS = [dict(d, steps=_fsteps(d)) for d in content26.DROPS]
    import content34   # 🔬 step-by-step breakdowns (verify18.py checks they join into the real output)
    import content32   # 🖨️ Output Lab (verify18.py compiles every program and writes olab_out.json)
    _oo = json.load(open(os.path.join(_dir, 'olab_out.json')))
    def _vis(x): return x.replace(' ', '␣').replace('\n', '↵')
    def _stmt(t):
        if t[0] == 'O': return f'The output contains “{_vis(t[1])}”'
        if t[0] == 'N': return f'The output is exactly {t[1]} characters long (spaces and newlines count)'
        if t[0] == 'V': return f'At the end, {t[1]} is {t[2]}'
        return t[1]
    OLAB = {'levels': content32.LEVELS, 'puz': [], 'ce': content32.CE, 'inf': content32.INF}
    for pz in content32.PUZ:
        r = _oo[pz['id']]
        assert r['out'] == pz['want'], ('output lab out of date, run verify18.py', pz['id'])
        assert len(r['truths']) == len(pz['msq'])
        OLAB['puz'].append({'id': pz['id'], 'lvl': pz['lvl'], 'title': pz['title'], 'code': pz['code'], 'stdin': pz['stdin'],
                            'e': pz['e'], 'out': r['out'], 'warn': r['warn'], 'mcq': [r['out']] + pz['wrong'],
                            'msq': [_stmt(t) for t in pz['msq']], 'msqa': [i for i, ok in enumerate(r['truths']) if ok],
                            'brk': [{'c': c_, 'e': e_, 'p': p_} for c_, e_, p_ in content34.BREAK[pz['id']]]})
        OLAB['puz'][-1]['cerr'] = r.get('cerr', '')
        if pz['id'] in content34.TRACE: OLAB['puz'][-1]['trace'] = content34.TRACE[pz['id']]
        assert r['out'] == content32.CE or ''.join(x['p'] for x in OLAB['puz'][-1]['brk']) == (r['out'][len(content32.INF):] if r['out'].startswith(content32.INF) else r['out']), pz['id']
    import content41   # 🎓 technical-terms explanations + glossary (verify24.py checks every term link)
    OLAB['gloss'] = content41.GLOSS
    for x in OLAB['puz']:
        x['tech'], x['terms'] = content41.TECH[x['id']][0], content41.TECH[x['id']][1]
    print(len(OLAB['puz']), 'output lab puzzles')
    import content33   # ⚡ FastAPI Registration course (verify19.py runs the real project's tests and writes fapi_out.json)
    _fa = json.load(open(os.path.join(_dir, 'fapi_out.json')))
    assert _fa['tests'] >= 12, 'FastAPI project tests did not pass, run verify19.py'
    FAPI = {'tests': _fa['tests'], 'chapters': []}
    for ch in content33.COURSE:
        files = [{'path': f['path'], 'code': _fa['excerpts'][ch['id'] + ':' + f['path']], 'part': f['start'] is not None or f['end'] is not None} for f in ch['files']]
        FAPI['chapters'].append({'id': ch['id'], 'title': ch['title'], 'emoji': ch['emoji'], 'points': ch['points'], 'files': files,
                                 'steps': [{k: v for k, v in st.items() if k not in ('alts', 'wrong', 'file')} for st in ch['steps']]})
    print(len(FAPI['chapters']), 'FastAPI chapters')
    import content40   # 🛠️ C++ Syntax Gym (verify23.py compiles every answer with g++ and records the real mistake behaviour)
    _gy = json.load(open(os.path.join(_dir, 'gym_out.json')))
    assert set(_gy) == {d['id'] for d in content40.DRILLS}, 'gym_out.json is stale: run verify23.py'
    GYM = {'units': [{'id': u, 'name': n, 'desc': ds} for u, n, ds in content40.UNITS],
           'drills': [dict({k: d[k] for k in ('id', 'unit', 'title', 'learn', 'simple', 'code', 'task', 'sol', 'bad', 'why', 'alts')},
                           checks=[{'re': rx, 'msg': m} for rx, m in d['checks']], err=_gy[d['id']]) for d in content40.DRILLS]}
    print(len(GYM['drills']), 'C++ gym drills')
    import content48   # ⌨️ Syntax Racer (v1.57): verify29.py compiles and runs every snippet and every "another way" with g++
    import hashlib
    _ro = json.load(open(os.path.join(_dir, 'race_out.json')))
    assert _ro == {r['id']: hashlib.sha1(json.dumps([r['code'], r['alt'], r['want'], r.get('bug')], ensure_ascii=False).encode()).hexdigest() for r in content48.RACES}, 'race_out.json is stale: run verify29.py'
    RACE = {'tiers': [{'n': n, 'name': nm, 'desc': ds} for n, nm, ds in content48.TIERS],
            'races': [{k: r[k] for k in ('id', 'tier', 'title', 'way', 'code', 'lines', 'alt', 'alt_note', 'want', 'bug')} for r in content48.RACES]}
    print(len(RACE['races']), 'racer snippets')
    import content35   # 📚 NQT syllabus lessons (verify20.py checks coverage and every worked answer)
    _clean = lambda L: {'idea': L['idea'], 'rules': L['rules'], 'traps': L['traps'],
                        'ex': [{'q': e['q'], 'steps': e['steps'], 'ans': e['ans']} for e in L['ex']]}
    _vprac = {'v_rc': 'v:Reading comprehension', 'v_sc': 'v:Fill in the blank', 'v_err': 'v:Error spotting', 'v_pj': 'v:Para jumbles'}
    import content39   # 🏯 simpler explanations (Heavenly Library story), checked by verify20.py
    _simp = lambda k: {x: content39.SIMPLE[k][x] for x in ('story', 'plain', 'q', 'steps', 'ans')}
    _clean0 = _clean
    _clean = lambda L, k=None: dict(_clean0(L), simple=_simp(k)) if k else _clean0(L)
    NQLEARN = {'world': content39.WORLD, 'lessons': {k: _clean(L, k) for k, L in content35.LESSONS.items()},
               'verbal': [dict(_clean(L, k), key=k, name=n, prac=_vprac[k]) for k, n, L in content35.VERBAL]}
    import content43   # ➕ extra NQT topics with their own practice sets (verify25.py)
    NQLEARN['extra'] = [dict(_clean0(L), key=k, name=n, sec=sc, simple={x: Zs[x] for x in ('story', 'plain', 'q', 'steps', 'ans')}, prac='x:' + k,
                             qs=[{'id': f'nx_{k}_{i}', 'type': 'mcq', 'q': q['q'], 'opts': q['opts'], 'a': q['a'], 'e': q['e']} for i, q in enumerate(qs)])
                        for k, n, sc, L, Zs, qs in content43.EXTRA]
    print(len(NQLEARN['lessons']) + len(NQLEARN['verbal']) + len(NQLEARN['extra']), 'NQT lessons')
    for ch in content25.FOUND:
        steps = _fsteps(ch)
        ex = {'py': {'code': ch['example'], 'out': _fo[ch['id']]['py']}}
        for lg in ('cpp', 'java'): ex[lg] = {'code': langkit.PROG[(ch['id'] + '_ex', lg)], 'out': _fo[ch['id']][lg]}
        FOUND.append({k: v for k, v in ch.items() if k != 'example'} | {'steps': steps, 'examples': ex})
    print(len(FOUND), 'foundation chapters,', sum(len(c['steps']) for c in FOUND), 'steps')
    import content24   # 🎓 GATE Abyss (verify16.py)
    GATE = {'subjects': [dict(sb, levels=[dict(lv, steps=[{k: v for k, v in q.items() if k != 'calc'} for q in lv['steps']]) for lv in sb['levels']]) for sb in content24.SUBJECTS]}
    import content36   # 📜 GATE PYQs from Gargey the Boss (CS subjects only)
    _py = content36.build()
    GATE['pyq'] = {'subjects': [{'id': k, 'name': n, 'emoji': e, 'qs': _py[k]} for k, n, e in content36.SUBJECTS]}
    print(sum(len(v) for v in _py.values()), 'GATE PYQs')
    import content38   # ♟️ Code Chess (verify22.py checks every line with python-chess and compiles every C++ answer)
    _ch = json.load(open(os.path.join(_dir, 'chess_out.json')))
    CHESS = {'tasks': {k: {'title': t['title'], 'learn': t['learn'], 'code': t['code'], 'task': t['task'], 'sol': t['sol'],
                           'checks': [{'re': rx, 'msg': m} for rx, m in t['checks']],
                           'skel': content38.EXPLAIN[k]['skel'], 'parts': [{'p': pc, 't': tx} for pc, tx in content38.EXPLAIN[k]['parts']]} for k, t in content38.TASKS.items()},
             'puzzles': [{'id': P['id'], 'name': P['name'], 'fen': P['fen'], 'goal': P['goal'], 'idea': P['idea'],
                          'turns': [dict(_ch[P['id']][i], cands=c, good=g, tasks=tk, why=w) for i, (c, g, tk, r, w) in enumerate(P['turns'])]}
                         for P in content38.PUZZLES]}
    assert all(len(_ch[P['id']]) == len(P['turns']) for P in content38.PUZZLES), 'run verify22.py'
    import content37   # 🗓️ GATE 2027 last-39-days plan + full syllabus checklist
    GATE['plan'] = content37.build()
    import content42   # 📖 GATE Tier 1 teaching lessons (verify25.py checks coverage and every worked answer)
    _Lc = lambda L: {'idea': L['idea'], 'rules': L['rules'], 'traps': L['traps'], 'ex': [{'q': e['q'], 'steps': e['steps'], 'ans': e['ans']} for e in L['ex']]}
    _Zc = lambda z: {x: z[x] for x in ('story', 'plain', 'q', 'steps', 'ans')}
    GATE['lessons'] = {re.sub(r'(\d+)$', r'_\1', k): dict(_Lc(d['lesson']), simple=_Zc(d['simple']), links=[{'l': l, 'r': r} for l, r in d['links']]) for k, d in content42.L.items()}
    _tids = {t['id'] for sb in GATE['plan']['syllabus'] for t in sb['topics']}
    assert set(GATE['lessons']) <= _tids, 'GATE lesson keys do not match syllabus topic ids'
    print(len(GATE['lessons']), 'GATE lessons')
    print(len(content23.SYS), 'systems trials,', len(GATE['subjects']), 'GATE subjects,', sum(len(lv['steps']) for sb in GATE['subjects'] for lv in sb['levels']), 'GATE questions')
    print(sum(len(t['levels']) for t in TAROT['trials']), 'tarot levels,', len(levels.DEEP), 'deep dives,', len(langkit.PROG), 'C++/Java programs,', len(langkit.STEP), 'C++/Java steps')
    print(len(TAROT['trials']), 'tarot trials,', sum(len(t['cards']) for t in TAROT['trials']), 'cards')
    print(len(STORY['chapters']), 'story chapters,', sum(len(c['steps']) for c in STORY['chapters']), 'story steps')
    import content44   # 🏗️ Build Gargey Codes: problems from the app's own code (verify26.py runs them with Node)
    BGC = {'levels': content44.LEVELS, 'problems': [dict(q, special=q['id'] in ('b9', 'b25')) for q in content44.PROBLEMS],
           'core': open(os.path.join(_dir, 'bgc_core.js')).read(), 'app': open(os.path.join(_dir, 'bgc_app.html')).read()}
    assert '/*USER*/' in BGC['app']
    import content45   # 📖 level notes + 🏛️ system design diagrams (verify27.py)
    BGC['notes'] = content45.LEVEL_NOTES; BGC['sys'] = content45.SYSDESIGN
    import content46   # 🧰 Level 0 syntax MCQ/MSQ + ✅ system-design MCQs (verify28.py runs every output answer in Node)
    _nochk = lambda q: {k: v for k, v in q.items() if k != 'chk'}
    import content47   # ➕ more optional prerequisites: 6 syntax parts + 12 warm-up coding exercises
    BGC['pre'] = [dict(P, qs=[_nochk(q) for q in P['qs']]) for P in content46.PARTS + content47.PARTS2]
    BGC['warm'] = [dict(q, special=False) for q in content47.WARM]
    BGC['sdq'] = {str(k): [_nochk(q) for q in v] for k, v in content46.SDQ.items()}
    print(len(BGC['problems']), 'Build Gargey Codes problems')
    json.dump({'race': RACE, 'bgc': BGC, 'gym': GYM, 'chess': CHESS, 'nqlearn': NQLEARN, 'fapi': FAPI, 'olab': OLAB, 'drops': DROPS, 'found': FOUND, 'gate': GATE, 'story': STORY, 'tracks': TRACKS, 'units': UNITS, 'project': PROJECT, 'paths': content2.PATHS, 'projects': PROJECTS, 'interview': IV, 'blocks': BLOCKS, 'tasks': TASKS, 'dsa': DSA}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content.json'), 'w'), ensure_ascii=False)
