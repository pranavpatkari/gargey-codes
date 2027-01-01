"""🌱 Foundations (v1.27): 14 chapters on how a programming language really works, for Python, C++ and Java.
Each chapter = a lesson scroll (key points + an example program that really runs, in the chosen language) and 4–5
practice steps: predict the output, concept questions (MCQ / MSQ), write the code, and 🐞 fix-the-bug. Python steps are
the base; C++ and Java versions are registered with langkit. verify17.py runs everything (with stdin where a step reads
input)."""
from content16 import M, MS, O, C
from langkit import cpp, cmain, java, prog, code, out, step

FOUND = []


def CH(id, title, emoji, points, examples, *steps):
    """examples: (python, c++, java) programs, run to show their output."""
    for i, s in enumerate(steps):
        s['id'] = '%s_s%d' % (id, i + 1)
    prog(id + '_ex', 'cpp', examples[1])
    prog(id + '_ex', 'java', examples[2])
    FOUND.append({'id': id, 'title': title, 'emoji': emoji, 'points': points, 'example': examples[0], 'steps': list(steps)})


def BUG(context, code_, task, sol, checks, why, alts=(), wrong=()):
    return C('🐞 Fix the bug', context, code_, task, sol, checks, why, alts, wrong)


def stdin(s, text):
    s['stdin'] = text
    return s


# ======================================================================================================
CH('fd1', 'How a Program Runs', '🚀',
   ['You write SOURCE code. A compiler (C, C++, and Java into bytecode) or an interpreter (Python) turns it into something the CPU can run.',
    'Execution starts at main() in C, C++ and Java, or at the top of the file in Python, and runs line by line, top to bottom, unless an if, a loop or a function call jumps somewhere else.',
    'Compile (syntax) errors: the program does not even start, like a missing bracket or semicolon.',
    'Runtime errors: the program crashes while running, like dividing by zero or reading outside an array.',
    'Logic errors: it runs and prints an answer, but the WRONG one. These are the hardest, because nothing warns you.'],
   ('print("Hello")\nprint("Gargey is learning to code")',
    cpp(cmain('cout << "Hello" << endl;\ncout << "Gargey is learning to code" << endl;')),
    java('', 'System.out.println("Hello");\nSystem.out.println("Gargey is learning to code");')),
   O('Lines run top to bottom, and a variable holds its LATEST value. What does this print?', 'print("A")\nx = 2\nprint("B", x)\nx = x + 3\nprint("C", x)',
     ['A\nB 2\nC 5', 'A\nB 5\nC 5', 'B 2\nC 5\nA', 'A\nB 2\nC 2'], 0, 'x is 2 when "B" is printed and becomes 5 before "C" is printed. Order matters.'),
   M('Your program runs without crashing and prints 7, but the correct answer is 8. What kind of error is this?', ['A logic error', 'A compile (syntax) error', 'A runtime error', 'A hardware error'], 0,
     'The computer did exactly what you wrote; you wrote the wrong thing. Only testing with known answers catches these.'),
   MS('Which of these are RUNTIME errors (they happen while the program runs)? (Select all that apply.)', ['Dividing an integer by zero', 'Reading an array index that does not exist', 'Forgetting a closing bracket )', 'Printing the result of the wrong formula'], [0, 1],
      'A missing bracket stops the program from compiling or starting; a wrong formula is a logic error. Careful: in C++, a bad index is "undefined behaviour" and may not crash at all, while Python and Java raise an error.'),
   BUG('This line has a syntax error: print("Hello", name', 'name = "Gargey"\n@@', 'Rewrite the line so it runs.', 'print("Hello", name)', [(r'^print\("hello",name\)$', 'print("Hello", name) — close the bracket')],
       'Every ( needs a matching ). Output: Hello Gargey.', wrong=['print("Hello", name']))
code('fd1_s4', 'cpp', cpp(cmain('string name = "Gargey";\n@@')), 'cout << "Hello " << name << endl;', [(r'^cout<<"hello "<<name<<endl;$', 'cout << "Hello " << name << endl; — every statement ends with ;')],
     task='This line has a syntax error: cout << "Hello " << name << endl (it is missing something at the end). Rewrite it.', why='In C, C++ and Java every statement ends with a semicolon. Output: Hello Gargey.', wrong=['cout << "Hello " << name << endl'])
code('fd1_s4', 'java', java('', 'String name = "Gargey";\n@@'), 'System.out.println("Hello " + name);', [(r'^system\.out\.println\("hello "\+name\);$', 'System.out.println("Hello " + name); — end with ;')],
     task='This line has a syntax error: System.out.println("Hello " + name) (it is missing something at the end). Rewrite it.', why='Output: Hello Gargey.', wrong=['System.out.println("Hello " + name)'])
out('fd1_s1', 'cpp', cpp(cmain('cout << "A" << endl;\nint x = 2;\ncout << "B " << x << endl;\nx = x + 3;\ncout << "C " << x << endl;')))
out('fd1_s1', 'java', java('', 'System.out.println("A");\nint x = 2;\nSystem.out.println("B " + x);\nx = x + 3;\nSystem.out.println("C " + x);'))

# ======================================================================================================
CH('fd2', 'What Is a Variable?', '📦',
   ['A variable is a NAME for a place in memory that holds a value. In C, C++ and Java it also has a fixed TYPE, which decides its size and what it can hold.',
    'Declaration creates it (int score;), initialisation gives it a first value (int score = 0;), and assignment changes it later (score = 10;).',
    'Python has no declarations: score = 0 creates the name, and the same name can later refer to a value of another type.',
    'Scope: a variable only exists where it was declared. One declared inside { } (or inside a function) disappears at the end of it.',
    '= means "store into" (assignment), NOT "is equal to". x = x + 1 is perfectly normal.'],
   ('score = 0          # create and initialise\nscore = score + 10  # assign a new value\nprint("score:", score)',
    cpp(cmain('int score = 0;        // declare + initialise\nscore = score + 10;   // assign\ncout << "score: " << score << endl;')),
    java('', 'int score = 0;        // declare + initialise\nscore = score + 10;   // assign\nSystem.out.println("score: " + score);')),
   O('Swapping two variables needs a temporary. What does this print?', 'a = 5\nb = 9\nt = a\na = b\nb = t\nprint(a, b)', ['9 5', '5 9', '9 9', '5 5'], 0,
     'Without t, a = b would destroy 5 before you could copy it into b. (Python can also do a, b = b, a.)'),
   M('What happens if you READ a local variable before giving it a value?', ['Python: NameError · C++: a garbage value (undefined behaviour) · Java: a compile error', 'It is always 0 in every language', 'All three crash with the same error', 'It is always null'], 0,
     'Java refuses to compile it. C++ compiles and reads whatever bytes happen to be there: one of the most common C++ bugs. Always initialise.'),
   C('Declare and use', 'Create a variable called score holding 100.', '@@\nprint(score * 2)', 'Create score with the value 100 (one line).', 'score = 100',
     [(r'^score=100$', 'score = 100')], 'Output: 200.', wrong=['100 = score', 'score == 100']),
   BUG('The total is wrong: the line inside the loop OVERWRITES total instead of adding to it. (Buggy line: total = i)', 'total = 0\nfor i in range(1, 4):\n    @@\nprint(total)',
       'Rewrite the line so total becomes 1 + 2 + 3.', 'total += i', [(r'^total(\+=i|=total\+i)$', 'total += i')], 'Accumulate: total = total + i. Output: 6.', alts=['total = total + i'], wrong=['total = i']),
   MS('Which statements about scope are true? (Select all that apply.)', ['In C++ and Java, a variable declared inside { } exists only inside that block', 'In Python, a variable assigned inside a function is local to that function (unless it is declared global)', 'Making every variable global is best practice', 'Two different functions can each have their own variable called x'], [0, 1, 3],
      'Small scopes make bugs easier to find: fewer places can change a variable.'))
out('fd2_s1', 'cpp', cpp(cmain('int a = 5, b = 9;\nint t = a;\na = b;\nb = t;\ncout << a << " " << b << endl;')))
out('fd2_s1', 'java', java('', 'int a = 5, b = 9;\nint t = a;\na = b;\nb = t;\nSystem.out.println(a + " " + b);'))
code('fd2_s3', 'cpp', cpp(cmain('@@\ncout << score * 2 << endl;')), 'int score = 100;', [(r'^int score=100;$', 'int score = 100;')], task='Declare an int called score holding 100 (one line).', why='Type, name, value, semicolon. Output: 200.', wrong=['score = 100;', 'int score == 100;'])
code('fd2_s3', 'java', java('', '@@\nSystem.out.println(score * 2);'), 'int score = 100;', [(r'^int score=100;$', 'int score = 100;')], task='Declare an int called score holding 100 (one line).', why='Output: 200.', wrong=['score = 100;'])
code('fd2_s4', 'cpp', cpp(cmain('int total = 0;\nfor (int i = 1; i <= 3; i++)\n    @@\ncout << total << endl;')), 'total += i;', [(r'^total(\+=i|=total\+i);$', 'total += i;')],
     task='The total is wrong: the loop body OVERWRITES total (buggy line: total = i;). Rewrite it so total becomes 1 + 2 + 3.', why='Output: 6.', alts=['total = total + i;'], wrong=['total = i;'])
code('fd2_s4', 'java', java('', 'int total = 0;\nfor (int i = 1; i <= 3; i++)\n    @@\nSystem.out.println(total);'), 'total += i;', [(r'^total(\+=i|=total\+i);$', 'total += i;')],
     task='The total is wrong: the loop body OVERWRITES total (buggy line: total = i;). Rewrite it so total becomes 1 + 2 + 3.', why='Output: 6.', alts=['total = total + i;'], wrong=['total = i;'])

# ======================================================================================================
CH('fd3', 'Data Types', '🔢',
   ['Whole numbers: int (usually 32 bits, about ±2.1 billion) and long long (C++) or long (Java) for 64 bits. Python ints grow as big as needed.',
    'Decimals: double (64-bit, about 15 significant digits) and float (32-bit, about 7). They are approximations: 0.1 + 0.2 is not exactly 0.3.',
    'char holds one character, which is really a small number (\'A\' is 65). bool / boolean holds true or false. Strings are sequences of characters.',
    'Integer division throws away the fraction: in C++ and Java 7 / 2 is 3. Python uses // for that, and / always gives a decimal.',
    'Fixed-size integers can OVERFLOW. In Java and with unsigned types they wrap around; signed overflow in C++ is undefined behaviour.'],
   ('print(type(42), type(3.14), type("hi"), type(True))\nprint(0.1 + 0.2)',
    cpp(cmain('cout << sizeof(int) << " " << sizeof(long long) << " " << sizeof(double) << " " << sizeof(char) << endl;\ncout << (0.1 + 0.2 == 0.3 ? "equal" : "not equal") << endl;')),
    java('', 'System.out.println(Integer.MAX_VALUE + " " + Long.MAX_VALUE);\nSystem.out.println(0.1 + 0.2);')),
   O('What does this print?', 'print(7 / 2, 7 // 2, 7 % 2)', ['3.5 3 1', '3 3 1', '3.5 3.5 1', '3.5 3 0'], 0, '/ gives a decimal, // is floor division, and % is the remainder.'),
   M('What is the largest value a 32-bit signed int can hold?', ['2,147,483,647 (2³¹ − 1)', '4,294,967,295', '65,535', 'There is no limit'], 0,
     'One bit is used for the sign. (Python ints have no limit, but C++ and Java ints do.)'),
   O('What happens past the largest 32-bit int? In Python:', 'x = 2 ** 31 - 1\nprint(x + 1)', ['2147483648', '-2147483648', 'OverflowError', '0'], 0,
     'Python integers grow automatically: no overflow. Switch to C++ or Java and compare.'),
   C('Characters are numbers', 'Print the number code of the character A.', '@@', 'Print the character code of "A" (one line).', 'print(ord("A"))', [(r'^print\(ord\("a"\)\)$', 'print(ord("A"))')],
     'ord gives the code and chr goes back. Output: 65.', wrong=['print("A")']),
   BUG('The average should be 2.5, but integer maths loses the .5. (Buggy line: avg = total // count)', 'total, count = 5, 2\n@@\nprint(avg)', 'Rewrite the line so avg is the true average.', 'avg = total / count',
       [(r'^avg=total/count$', 'avg = total / count')], 'In Python, / is true division. Output: 2.5.', wrong=['avg = total // count']))
out('fd3_s1', 'cpp', cpp(cmain('cout << 7 / 2 << " " << 7.0 / 2 << " " << 7 % 2 << endl;')), ['3 3.5 1', '3.5 3.5 1', '3 3 1', '4 3.5 1'],
    e='Two ints divide as ints in C++ (the fraction is thrown away). Make one operand a double (7.0) to get 3.5.')
out('fd3_s1', 'java', java('', 'System.out.println(7 / 2 + " " + 7.0 / 2 + " " + 7 % 2);'), ['3 3.5 1', '3.5 3.5 1', '3 3 1', '4 3.5 1'],
    e='Two ints divide as ints in Java (the fraction is thrown away). Make one operand a double (7.0) to get 3.5.')
step('fd3_s3', 'cpp', q='What happens past the largest value? In C++ with an UNSIGNED int:', opts=['4294967295', '-1', '0', 'A crash'],
     e='Unsigned arithmetic wraps around modulo 2³²: 0 − 1 becomes the maximum. (Signed int overflow in C++ is undefined behaviour, so never rely on it.)')
out('fd3_s3', 'cpp', cpp(cmain('unsigned int u = 0;\nu = u - 1;\ncout << u << endl;')))
step('fd3_s3', 'java', q='What happens past the largest int? In Java:', opts=['-2147483648', '2147483648', 'An exception', '0'],
     e='Java ints wrap around silently (two\'s complement): MAX_VALUE + 1 becomes MIN_VALUE. Use long, or Math.addExact to get an exception instead.')
out('fd3_s3', 'java', java('', 'int x = Integer.MAX_VALUE;\nx = x + 1;\nSystem.out.println(x);'))
code('fd3_s4', 'cpp', cpp(cmain('@@')), "cout << (int)'A' << endl;", [(r'^cout<<(\(int\)|int\(|static_cast<int>\()"a"\)?<<(endl|"\\n");$', "cout << (int)'A' << endl;")],
     task="Print the number code of the character 'A' by casting it to int (one line).", why="A char is a small integer, and the cast makes cout print the number. Output: 65.", alts=["cout << int('A') << endl;"], wrong=["cout << 'A' << endl;"])
code('fd3_s4', 'java', java('', '@@'), "System.out.println((int) 'A');", [(r'^system\.out\.println\(\(int\) ?"a"\);$', "System.out.println((int) 'A');")],
     task="Print the number code of the character 'A' by casting it to int (one line).", why='Output: 65.', wrong=["System.out.println('A');"])
code('fd3_s5', 'cpp', cpp(cmain('int total = 5, count = 2;\n@@\ncout << avg << endl;')), 'double avg = (double) total / count;',
     [(r'^double avg=(\(double\) ?total/count|static_cast<double>\(total\)/count|total/\(double\) ?count|1\.0\*total/count);$', 'double avg = (double) total / count;')],
     task='The average should be 2.5, but the buggy line double avg = total / count; prints 2. Rewrite it (cast before dividing).', why='total / count is computed as an int FIRST and only then stored in the double. Output: 2.5.',
     alts=['double avg = static_cast<double>(total) / count;'], wrong=['double avg = total / count;', 'double avg = (double)(total / count);'])
code('fd3_s5', 'java', java('', 'int total = 5, count = 2;\n@@\nSystem.out.println(avg);'), 'double avg = (double) total / count;',
     [(r'^double avg=(\(double\) ?total/count|total/\(double\) ?count|1\.0\*total/count);$', 'double avg = (double) total / count;')],
     task='The average should be 2.5, but the buggy line double avg = total / count; prints 2.0. Rewrite it (cast before dividing).', why='The division happens in int first. Output: 2.5.', wrong=['double avg = total / count;', 'double avg = (double)(total / count);'])

# ======================================================================================================
CH('fd4', 'Input & Output: print, printf, scanf', '⌨️',
   ['Output: print() in Python; printf() (from C) or cout in C++; System.out.println() / printf() in Java.',
    'printf uses FORMAT SPECIFIERS: %d for int, %lld for long long, %f for double, %.2f for 2 decimals, %c for a char, %s for a string, \\n for a new line.',
    'Input: input() in Python always returns a STRING, so convert it with int() or float(). C uses scanf("%d", &x); C++ also has cin >> x; Java uses a Scanner.',
    'scanf needs &x (the ADDRESS of x) because it must write into your variable. Forgetting the & is a classic crash. scanf also RETURNS how many values it read: check it (GCC even warns when you ignore it).',
    'Mixing "read a number" and "read a whole line" can leave a leftover newline behind (cin then getline, nextInt then nextLine). Read it away first.'],
   ('name = "Gargey"\nscore = 91.456\nprint(f"{name} scored {score:.2f}")',
    cpp(cmain('const char* name = "Gargey";\ndouble score = 91.456;\nprintf("%s scored %.2f\\n", name, score);\nint marks = 87;\nprintf("marks: %d, grade: %c\\n", marks, \'A\');')),
    java('', 'String name = "Gargey";\ndouble score = 91.456;\nSystem.out.printf("%s scored %.2f%n", name, score);')),
   stdin(O('The user types: 4 5. What does the program print?', 'a, b = map(int, input().split())\nprint(a * b)', ['20', '45', '9', '4 5'], 0, 'split() cuts the line into "4" and "5", and map(int, …) converts both.'), '4 5'),
   M('Why does scanf("%d", &x) need the & before x?', ['scanf must WRITE into x, so it needs x\'s memory address, not its current value', 'It is decoration', '& means "and"', 'It makes the number positive'], 0,
     'C passes arguments by value. Giving the address lets scanf reach your variable. (In C++, cin >> x uses a reference instead.)'),
   C('Two decimals', 'pi holds 3.14159.', 'pi = 3.14159\n@@', 'Print pi with exactly 2 decimals using an f-string (one line).', 'print(f"{pi:.2f}")', [(r'^print\(f"\{pi:\.2f\}"\)$', 'print(f"{pi:.2f}")')],
     'Output: 3.14.', alts=[], wrong=['print(pi)', 'print(round(pi))']),
   stdin(BUG('input() returns a string, so age + 1 crashes. (Buggy line: age = input())', '@@\nprint(age + 1)', 'Rewrite the line so age is an integer read from input.', 'age = int(input())',
             [(r'^age=int\(input\(\)\)$', 'age = int(input())')], 'With input 20, the output is 21.', wrong=['age = input()']), '20'),
   MS('Which printf format specifiers are correct? (Select all that apply.)', ['%d for an int', '%f for a double', '%c for a single char', '%s for an int', '%lld for a long long'], [0, 1, 2, 4],
      'A wrong specifier is undefined behaviour in C/C++ and prints garbage. Compile with -Wall and GCC warns you.'))
out('fd4_s1', 'cpp', cpp(cmain('int a, b;\nscanf("%d %d", &a, &b);\nprintf("%d\\n", a * b);')))
out('fd4_s1', 'java', java('', 'Scanner sc = new Scanner(System.in);\nint a = sc.nextInt(), b = sc.nextInt();\nSystem.out.println(a * b);'))
code('fd4_s3', 'cpp', cpp(cmain('double pi = 3.14159;\n@@')), 'printf("%.2f\\n", pi);', [(r'^printf\("%\.2f(\\n)?",pi\);$', 'printf("%.2f\\n", pi);')], task='Print pi with exactly 2 decimals using printf (one line).', why='Output: 3.14.', wrong=['printf("%d\\n", pi);'])
code('fd4_s3', 'java', java('', 'double pi = 3.14159;\n@@'), 'System.out.printf("%.2f%n", pi);', [(r'^system\.out\.printf\("%\.2f(%n|\\n)?",pi\);$', 'System.out.printf("%.2f%n", pi);')], task='Print pi with exactly 2 decimals using System.out.printf (one line).', why='%n is a portable newline. Output: 3.14.', wrong=['System.out.println(pi);'])
code('fd4_s4', 'cpp', cpp(cmain('int age;\n@@\nprintf("%d\\n", age + 1);')), 'scanf("%d", &age);', [(r'^scanf\("%d",&age\);$', 'scanf("%d", &age);')],
     task='The buggy line scanf("%d", age); passes the VALUE of age instead of its address (it crashes or writes to a random place). Rewrite it.', why='With input 20, the output is 21. GCC warns about this with -Wall.', wrong=['scanf("%d", age);'])
code('fd4_s4', 'java', java('', 'Scanner sc = new Scanner(System.in);\n@@\nSystem.out.println(age + 1);'), 'int age = sc.nextInt();', [(r'^int age=sc\.nextint\(\);$', 'int age = sc.nextInt();')],
     task='The buggy line int age = sc.nextLine(); does not compile (nextLine returns a String). Rewrite it to read an int.', why='With input 20, the output is 21.', wrong=['int age = sc.nextLine();'])

# ======================================================================================================
CH('fd5', 'Operators & Expressions', '➗',
   ['Arithmetic: + − * / and % (remainder). * / % bind tighter than + −, and operators of equal rank go left to right. Use brackets when in doubt.',
    'Comparison: == != < > <= >= give true/false. Do not confuse = (store) with == (compare).',
    'Logical: && || ! in C++/Java, and / or / not in Python. They SHORT-CIRCUIT: in a && b, b is skipped when a is false.',
    'i++ and ++i both add 1. As an expression, i++ gives the OLD value and ++i the NEW one. Python has neither: use i += 1.',
    'Bitwise operators (& | ^ << >>) work on the individual bits, which is what the Systems Sect\'s Bit Sorcery Tower is about.'],
   ('x = 10\nprint(x % 3, x > 5 and x < 20, not x == 10)',
    cpp(cmain('int x = 10;\ncout << x % 3 << " " << (x > 5 && x < 20) << " " << !(x == 10) << endl;')),
    java('', 'int x = 10;\nSystem.out.println(x % 3 + " " + (x > 5 && x < 20) + " " + !(x == 10));')),
   O('Precedence. What does this print?', 'print(2 + 3 * 4, (2 + 3) * 4, 10 - 4 - 3, 2 ** 3)', ['14 20 3 8', '20 20 3 8', '14 20 9 8', '14 20 3 6'], 0, '* before +; brackets first; − goes left to right: (10 − 4) − 3 = 3; ** is a power.'),
   O('Python has no ++. This program does the same steps as "a = i++; b = ++i" in C++/Java. What does it print?', 'i = 5\na = i      # like a = i++: use the old value...\ni += 1     # ...then add 1\ni += 1     # like ++i: add 1 first...\nb = i      # ...then use the new value\nprint(a, b, i)',
     ['5 7 7', '6 7 7', '5 6 7', '6 6 7'], 0, 'Switch to C++ or Java to see the real ++ operators.'),
   MS('Which statements about && / and are true? (Select all that apply.)', ['In a && b, b is not evaluated when a is false', 'x != 0 && 10 / x > 1 is safe even when x is 0', '|| stops at the first true operand', 'In C++, & and && always behave the same'], [0, 1, 2],
      '& is bitwise and always evaluates both sides, so the short-circuit guard is lost.'),
   C('Even or odd', 'n is a whole number.', 'n = 14\n@@\n    print("even")\nelse:\n    print("odd")', 'Write the if line: n leaves remainder 0 when divided by 2.', 'if n % 2 == 0:',
     [(r'^if n ?% ?2==0:$', 'if n % 2 == 0:')], 'Output: even.', wrong=['if n / 2 == 0:', 'if n % 2 = 0:']),
   BUG('This line uses = (assignment) where it should compare. In Python it is a syntax error. (Buggy line: if x = 5:)', 'x = 5\n@@\n    print("five")', 'Rewrite the if line so it compares x with 5.', 'if x == 5:',
       [(r'^if x==5:$', 'if x == 5:')], 'Output: five.', wrong=['if x = 5:']))
out('fd5_s1', 'cpp', cpp(cmain('cout << 2 + 3 * 4 << " " << (2 + 3) * 4 << " " << 10 - 4 - 3 << " " << (1 << 3) << endl;')),
    e='* before +; brackets first; − goes left to right. C++ has no power operator: 1 << 3 shifts the bits, giving 8 (pow(2, 3) returns a double).')
out('fd5_s1', 'java', java('', 'System.out.println((2 + 3 * 4) + " " + ((2 + 3) * 4) + " " + (10 - 4 - 3) + " " + (1 << 3));'),
    e='* before +; brackets first; − goes left to right. Java has no power operator: 1 << 3 gives 8 (Math.pow returns a double). Note the brackets: "" + 2 + 3 would glue the text "23"!')
step('fd5_s2', 'cpp', q='i++ gives the OLD value; ++i adds first and gives the NEW one. What does this print?')
out('fd5_s2', 'cpp', cpp(cmain('int i = 5;\nint a = i++;\nint b = ++i;\ncout << a << " " << b << " " << i << endl;')), e='a = 5 (old value, then i becomes 6); ++i makes 7 first, so b = 7. Never use i++ twice in one expression: that is undefined behaviour.')
step('fd5_s2', 'java', q='i++ gives the OLD value; ++i adds first and gives the NEW one. What does this print?')
out('fd5_s2', 'java', java('', 'int i = 5;\nint a = i++;\nint b = ++i;\nSystem.out.println(a + " " + b + " " + i);'), e='a = 5 (old value, then i becomes 6); ++i makes 7 first, so b = 7.')
code('fd5_s4', 'cpp', cpp(cmain('int n = 14;\n@@\n    cout << "even" << endl;\nelse\n    cout << "odd" << endl;')), 'if (n % 2 == 0)', [(r'^if\(n ?% ?2==0\)$', 'if (n % 2 == 0)')], task='Write the if line (no braces): n leaves remainder 0 when divided by 2.', why='Output: even.', wrong=['if (n % 2 = 0)', 'if (n / 2 == 0)'])
code('fd5_s4', 'java', java('', 'int n = 14;\n@@\n    System.out.println("even");\nelse\n    System.out.println("odd");'), 'if (n % 2 == 0)', [(r'^if\(n ?% ?2==0\)$', 'if (n % 2 == 0)')], task='Write the if line (no braces): n leaves remainder 0 when divided by 2.', why='Output: even.', wrong=['if (n % 2 = 0)'])
code('fd5_s5', 'cpp', cpp(cmain('int x = 3;\n@@\n    cout << "five" << endl;\nelse\n    cout << "not five" << endl;')), 'if (x == 5)', [(r'^if\(x==5\)$', 'if (x == 5)')],
     task='The buggy line if (x = 5) compiles in C++, STORES 5 into x, and is always true. Rewrite it to compare.', why='-Wall warns: "suggest parentheses around assignment used as truth value". Output: not five.', wrong=['if (x = 5)'])
code('fd5_s5', 'java', java('', 'int x = 3;\n@@\n    System.out.println("five");\nelse\n    System.out.println("not five");'), 'if (x == 5)', [(r'^if\(x==5\)$', 'if (x == 5)')],
     task='The buggy line if (x = 5) does not compile in Java (an int is not a boolean). Rewrite it to compare.', why='Output: not five.', wrong=['if (x = 5)'])

# ======================================================================================================
CH('fd6', 'Conditions: if, else, switch', '🔀',
   ['if (condition) runs a block only when the condition is true; else runs otherwise; else if / elif checks the next condition.',
    'Order matters: the FIRST true branch wins, and the rest are skipped. Put the most specific checks first.',
    'switch (C++/Java) jumps to a matching case. Without break, execution FALLS THROUGH into the next case. Python 3.10+ has match, which never falls through.',
    'The ternary operator picks a value: c ? a : b in C++/Java, a if c else b in Python.',
    'Boundaries are classic bug spots: is it > or >=? Test exactly ON the boundary value.'],
   ('marks = 72\nif marks >= 90:\n    print("A")\nelif marks >= 75:\n    print("B")\nelif marks >= 60:\n    print("C")\nelse:\n    print("D")',
    cpp(cmain('int marks = 72;\nif (marks >= 90) cout << "A" << endl;\nelse if (marks >= 75) cout << "B" << endl;\nelse if (marks >= 60) cout << "C" << endl;\nelse cout << "D" << endl;')),
    java('', 'int marks = 72;\nif (marks >= 90) System.out.println("A");\nelse if (marks >= 75) System.out.println("B");\nelse if (marks >= 60) System.out.println("C");\nelse System.out.println("D");')),
   O('What does this print?', 'n = 15\nif n % 3 == 0 and n % 5 == 0:\n    print("FizzBuzz")\nelif n % 3 == 0:\n    print("Fizz")\nelif n % 5 == 0:\n    print("Buzz")\nelse:\n    print(n)',
     ['FizzBuzz', 'Fizz', 'Buzz', 'Fizz\nBuzz'], 0, 'The most specific check comes first. Only ONE branch of an if/elif chain runs.'),
   O('Python\'s match never falls through. What does this print?', 'x = 2\nmatch x:\n    case 1:\n        print("one")\n    case 2:\n        print("two")\n    case 3:\n        print("three")',
     ['two', 'twothree', 'two\nthree', 'one'], 0, 'Only the matching case runs. Switch to C++ or Java to see fall-through.'),
   M('a = 7, b = 4. What does a > b ? a : b (C++/Java), or a if a > b else b (Python), give?', ['7, the larger one', '4', 'true', '11'], 0, 'The ternary chooses between two VALUES, so it is perfect for max/min in one line.'),
   C('Leap year', 'A year is a leap year if it is divisible by 4 but not by 100, OR if it is divisible by 400.',
     'for y in [2024, 1900, 2000]:\n    @@\n        print(y, "leap")\n    else:\n        print(y, "not leap")',
     'Write the if line for the leap-year rule.', 'if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:',
     [(r'^if', 'if ...:'), (r'y ?% ?4==0', 'y % 4 == 0'), (r'y ?% ?100!=0', 'y % 100 != 0'), (r'y ?% ?400==0', 'y % 400 == 0'), (r'\bor\b', 'join the 400 rule with or')],
     'Output: 2024 leap, 1900 not leap, 2000 leap.', wrong=['if y % 4 == 0:']),
   BUG('A score of exactly 90 should get a distinction, but the boundary is wrong. (Buggy line: if score > 90:)', 'score = 90\n@@\n    print("distinction")\nelse:\n    print("pass")',
       'Rewrite the if line so 90 itself counts.', 'if score >= 90:', [(r'^if score>=90:$', 'if score >= 90:')], 'Off-by-one in a condition. Output: distinction.', wrong=['if score > 90:']))
for lg, mk in (('cpp', lambda b: cpp(cmain(b))), ('java', lambda b: java('', b.replace('cout << ', 'System.out.println(').replace(' << endl;', ');')))):
    out('fd6_s1', lg, mk('int n = 15;\nif (n % 3 == 0 && n % 5 == 0) cout << "FizzBuzz" << endl;\nelse if (n % 3 == 0) cout << "Fizz" << endl;\nelse if (n % 5 == 0) cout << "Buzz" << endl;\nelse cout << n << endl;'))
step('fd6_s2', 'cpp', q='C++ switch FALLS THROUGH without break. What does this print?', opts=['twothree', 'two', 'two\nthree', 'twothreedefault'],
     e='case 2 matches, prints "two", and with no break it keeps running into case 3 until the break. Forgetting break is a classic bug.')
out('fd6_s2', 'cpp', cpp(cmain('int x = 2;\nswitch (x) {\n    case 1: cout << "one";\n    case 2: cout << "two";\n    case 3: cout << "three"; break;\n    default: cout << "default";\n}\ncout << endl;')))
step('fd6_s2', 'java', q='Java\'s classic switch FALLS THROUGH without break. What does this print?', opts=['twothree', 'two', 'two\nthree', 'twothreedefault'],
     e='case 2 matches and execution continues into case 3 until break. Java 14+ "arrow" cases (case 2 -> ...) never fall through.')
out('fd6_s2', 'java', java('', 'int x = 2;\nswitch (x) {\n    case 1: System.out.print("one");\n    case 2: System.out.print("two");\n    case 3: System.out.print("three"); break;\n    default: System.out.print("default");\n}\nSystem.out.println();'))
LEAP = [(r'^if\(', 'if (...)'), (r'y ?% ?4==0', 'y % 4 == 0'), (r'y ?% ?100!=0', 'y % 100 != 0'), (r'y ?% ?400==0', 'y % 400 == 0'), (r'\|\|', 'join the 400 rule with ||')]
code('fd6_s4', 'cpp', cpp(cmain('for (int y : {2024, 1900, 2000}) {\n    @@\n        cout << y << " leap" << endl;\n    else\n        cout << y << " not leap" << endl;\n}')), 'if ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0)', LEAP, task='Write the if line for the leap-year rule (no braces).', why='Output: 2024 leap, 1900 not leap, 2000 leap.', wrong=['if (y % 4 == 0)'])
code('fd6_s4', 'java', java('', 'for (int y : new int[]{2024, 1900, 2000}) {\n    @@\n        System.out.println(y + " leap");\n    else\n        System.out.println(y + " not leap");\n}'), 'if ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0)', LEAP, task='Write the if line for the leap-year rule (no braces).', why='Output: 2024 leap, 1900 not leap, 2000 leap.', wrong=['if (y % 4 == 0)'])
code('fd6_s5', 'cpp', cpp(cmain('int score = 90;\n@@\n    cout << "distinction" << endl;\nelse\n    cout << "pass" << endl;')), 'if (score >= 90)', [(r'^if\(score>=90\)$', 'if (score >= 90)')], task='A score of exactly 90 should get a distinction (buggy line: if (score > 90)). Rewrite it.', why='Output: distinction.', wrong=['if (score > 90)'])
code('fd6_s5', 'java', java('', 'int score = 90;\n@@\n    System.out.println("distinction");\nelse\n    System.out.println("pass");'), 'if (score >= 90)', [(r'^if\(score>=90\)$', 'if (score >= 90)')], task='A score of exactly 90 should get a distinction (buggy line: if (score > 90)). Rewrite it.', why='Output: distinction.', wrong=['if (score > 90)'])

# ======================================================================================================
CH('fd7', 'Loops & Reverse Loops', '🔁',
   ['for loops when you know how many times; while loops while a condition stays true; do-while (C++/Java) always runs at least once.',
    'A for loop has three parts: start (int i = 0), condition (i < n) and step (i++). Python writes it as for i in range(start, stop, step).',
    'REVERSE loops count down: for (int i = n - 1; i >= 0; i--) in C++/Java, or range(n - 1, -1, -1) in Python (the stop value is excluded).',
    'break leaves the loop immediately; continue skips to the next iteration.',
    'Off-by-one errors (< vs <=, starting at 0 vs 1) are the most common loop bugs. Check the first and last iteration by hand.'],
   ('for i in range(1, 4):\n    print("up", i)\nfor i in range(3, 0, -1):\n    print("down", i)',
    cpp(cmain('for (int i = 1; i <= 3; i++) cout << "up " << i << endl;\nfor (int i = 3; i >= 1; i--) cout << "down " << i << endl;')),
    java('', 'for (int i = 1; i <= 3; i++) System.out.println("up " + i);\nfor (int i = 3; i >= 1; i--) System.out.println("down " + i);')),
   O('A reverse range. What does this print?', 'print(list(range(5, 0, -1)))', ['[5, 4, 3, 2, 1]', '[5, 4, 3, 2, 1, 0]', '[4, 3, 2, 1, 0]', '[]'], 0, 'range stops BEFORE the stop value, and the step −1 counts down.'),
   O('break and continue. What does this print?', 'for i in range(1, 10):\n    if i % 2 == 0:\n        continue\n    if i > 6:\n        break\n    print(i)', ['1\n3\n5', '1\n3\n5\n7', '2\n4\n6', '1\n2\n3\n4\n5\n6'], 0,
     'Even numbers are skipped by continue; at i = 7 the loop breaks before printing.'),
   C('Walk backwards', 'Print the items of a from the last one to the first.', 'a = ["dao", "the", "is", "rizz"]\nn = len(a)\n@@\n    print(a[i])', 'Write the for line: i from n - 1 down to 0 (use range).', 'for i in range(n - 1, -1, -1):',
     [(r'^for i in range\(n-1,-1,-1\):$', 'for i in range(n - 1, -1, -1):')], 'The stop value is −1, so that 0 is included. Output: rizz, is, the, dao.', alts=[], wrong=['for i in range(n, 0, -1):', 'for i in range(n - 1, 0, -1):']),
   BUG('This loop reads one item past the end and crashes. (Buggy line: for i in range(len(a) + 1):)', 'a = [3, 1, 4]\ntotal = 0\n@@\n    total += a[i]\nprint(total)', 'Rewrite the for line so i covers exactly the valid indexes.', 'for i in range(len(a)):',
       [(r'^for i in range\(len\(a\)\):$', 'for i in range(len(a)):')], 'Valid indexes are 0 to len − 1. Output: 8.', wrong=['for i in range(len(a) + 1):', 'for i in range(1, len(a)):']),
   M('What is special about a do-while loop (C++/Java)?', ['Its body always runs at least once, because the condition is checked AFTER each pass', 'It runs forever', 'It cannot use break', 'It checks the condition twice'], 0, 'Good for "ask the user until the input is valid". Python has no do-while; use while True with break.'))
out('fd7_s1', 'cpp', cpp(cmain('for (int i = 5; i >= 1; i--) cout << i << (i > 1 ? " " : "\\n");')), ['5 4 3 2 1', '5 4 3 2 1 0', '4 3 2 1 0', '1 2 3 4 5'], e='Start at 5 and step i-- while i >= 1.')
out('fd7_s1', 'java', java('', 'for (int i = 5; i >= 1; i--) System.out.print(i + (i > 1 ? " " : "\\n"));'), ['5 4 3 2 1', '5 4 3 2 1 0', '4 3 2 1 0', '1 2 3 4 5'], e='Start at 5 and step i-- while i >= 1.')
out('fd7_s2', 'cpp', cpp(cmain('for (int i = 1; i < 10; i++) {\n    if (i % 2 == 0) continue;\n    if (i > 6) break;\n    cout << i << endl;\n}')))
out('fd7_s2', 'java', java('', 'for (int i = 1; i < 10; i++) {\n    if (i % 2 == 0) continue;\n    if (i > 6) break;\n    System.out.println(i);\n}'))
code('fd7_s3', 'cpp', cpp(cmain('vector<string> a = {"dao", "the", "is", "rizz"};\nint n = a.size();\n@@\n    cout << a[i] << endl;')), 'for (int i = n - 1; i >= 0; i--)',
     [(r'^for\(int i=n-1;i>=0;(i--|--i|i-=1)\)$', 'for (int i = n - 1; i >= 0; i--)')], task='Write the for line (no braces): i from n - 1 down to 0.', why='Careful: with an unsigned type (size_t), i >= 0 is ALWAYS true and the loop never ends. Output: rizz, is, the, dao.', wrong=['for (int i = n; i > 0; i--)', 'for (int i = n - 1; i > 0; i--)'])
code('fd7_s3', 'java', java('', 'String[] a = {"dao", "the", "is", "rizz"};\nint n = a.length;\n@@\n    System.out.println(a[i]);'), 'for (int i = n - 1; i >= 0; i--)',
     [(r'^for\(int i=n-1;i>=0;(i--|--i|i-=1)\)$', 'for (int i = n - 1; i >= 0; i--)')], task='Write the for line (no braces): i from n - 1 down to 0.', why='Output: rizz, is, the, dao.', wrong=['for (int i = n; i > 0; i--)'])
code('fd7_s4', 'cpp', cpp(cmain('vector<int> a = {3, 1, 4};\nint total = 0;\n@@\n    total += a[i];\ncout << total << endl;')), 'for (int i = 0; i < (int)a.size(); i++)',
     [(r'^for\(int i=0;i<(\(int\))?a\.size\(\);(i\+\+|\+\+i)\)$', 'for (int i = 0; i < (int)a.size(); i++)')], task='The buggy line for (int i = 0; i <= (int)a.size(); i++) reads a[3], past the end (undefined behaviour: no crash guaranteed!). Rewrite it.', why='Output: 8.', wrong=['for (int i = 0; i <= (int)a.size(); i++)'])
code('fd7_s4', 'java', java('', 'int[] a = {3, 1, 4};\nint total = 0;\n@@\n    total += a[i];\nSystem.out.println(total);'), 'for (int i = 0; i < a.length; i++)',
     [(r'^for\(int i=0;i<a\.length;(i\+\+|\+\+i)\)$', 'for (int i = 0; i < a.length; i++)')], task='The buggy line for (int i = 0; i <= a.length; i++) throws ArrayIndexOutOfBoundsException. Rewrite it.', why='Output: 8.', wrong=['for (int i = 0; i <= a.length; i++)'])

# ======================================================================================================
CH('fd8', 'Functions', '🧩',
   ['A function is a named, reusable block: it takes PARAMETERS, does one job, and can RETURN a value.',
    'Parameters are the names in the definition; arguments are the values you pass when calling it.',
    'Pass by VALUE: the function gets a copy, so changing it does not affect the caller (ints in C++, Java and Python).',
    'Pass by REFERENCE / sharing: C++ int& x, or any array/object in Java and any list in Python, lets the function change the caller\'s data.',
    'A function that should return something but forgets to: Python returns None, Java does not compile, and C++ gives undefined behaviour (GCC warns with -Wall).'],
   ('def area(w, h):\n    return w * h\n\nprint(area(3, 4))',
    cpp('int area(int w, int h) {\n    return w * h;\n}', cmain('cout << area(3, 4) << endl;')),
    java('static int area(int w, int h) {\n    return w * h;\n}', 'System.out.println(area(3, 4));')),
   O('Pass by value. What does this print?', 'def change(x):\n    x = 10\n\na = 5\nchange(a)\nprint(a)', ['5', '10', 'None', 'Error'], 0, 'x is a local name inside change. Re-binding it does not touch the caller\'s a.'),
   O('Sharing a list. What does this print?', 'def change(arr):\n    arr[0] = 10\n\na = [5, 6]\nchange(a)\nprint(a[0])', ['10', '5', 'None', 'Error'], 0, 'arr and a are the SAME list object, so changing an element is visible to the caller.'),
   C('Return the result', 'Finish the function.', 'def area(w, h):\n    @@\n\nprint(area(3, 4))', 'Return w times h.', 'return w * h', [(r'^return (w\*h|h\*w)$', 'return w * h')], 'Output: 12.', alts=['return h * w'], wrong=['print(w * h)']),
   BUG('The function computes the total but never gives it back, so the caller prints None. (The last line of the function is missing.)', 'def total(nums):\n    s = 0\n    for x in nums:\n        s += x\n    @@\n\nprint(total([1, 2, 3]))',
       'Add the missing line.', 'return s', [(r'^return s$', 'return s')], 'print inside a function is not the same as return. Output: 6.', wrong=['print(s)']),
   MS('Which statements about functions are true? (Select all that apply.)', ['A good function does one clear job', 'Parameters are the names in the definition; arguments are the values passed in a call', 'A function can call itself (recursion)', 'Every function must have at least one parameter'], [0, 1, 2], 'Functions with zero parameters are common, like main() itself.'))
out('fd8_s1', 'cpp', cpp('void change(int x) {\n    x = 10;\n}', cmain('int a = 5;\nchange(a);\ncout << a << endl;')))
out('fd8_s1', 'java', java('static void change(int x) {\n    x = 10;\n}', 'int a = 5;\nchange(a);\nSystem.out.println(a);'))
step('fd8_s2', 'cpp', q='Pass by REFERENCE (int& x). What does this print?', e='int& x is another name for the caller\'s a, so x = 10 changes a itself.')
out('fd8_s2', 'cpp', cpp('void change(int& x) {\n    x = 10;\n}', cmain('int a = 5;\nchange(a);\ncout << a << endl;')))
step('fd8_s2', 'java', q='Arrays are objects, so the method gets a reference to the SAME array. What does this print?', e='Java passes the reference by value: both names point to one array, so setting an element is visible outside.')
out('fd8_s2', 'java', java('static void change(int[] arr) {\n    arr[0] = 10;\n}', 'int[] a = {5, 6};\nchange(a);\nSystem.out.println(a[0]);'))
code('fd8_s3', 'cpp', cpp('int area(int w, int h) {\n    @@\n}', cmain('cout << area(3, 4) << endl;')), 'return w * h;', [(r'^return (w\*h|h\*w);$', 'return w * h;')], task='Return w times h.', why='Output: 12.', wrong=['cout << w * h;'])
code('fd8_s3', 'java', java('static int area(int w, int h) {\n    @@\n}', 'System.out.println(area(3, 4));'), 'return w * h;', [(r'^return (w\*h|h\*w);$', 'return w * h;')], task='Return w times h.', why='Output: 12.', wrong=['System.out.println(w * h);'])
code('fd8_s4', 'cpp', cpp('int total(const vector<int>& nums) {\n    int s = 0;\n    for (int x : nums) s += x;\n    @@\n}', cmain('cout << total({1, 2, 3}) << endl;')), 'return s;', [(r'^return s;$', 'return s;')],
     task='Without its last line this function has NO return: undefined behaviour in C++ (GCC -Wall warns: "no return statement"). Add the missing line.', why='Output: 6.', wrong=['cout << s;'])
code('fd8_s4', 'java', java('static int total(int[] nums) {\n    int s = 0;\n    for (int x : nums) s += x;\n    @@\n}', 'System.out.println(total(new int[]{1, 2, 3}));'), 'return s;', [(r'^return s;$', 'return s;')],
     task='Without its last line this method does not compile ("missing return statement"). Add the missing line.', why='Output: 6.', wrong=['System.out.println(s);'])

# ======================================================================================================
CH('fd9', 'Recursion & the Call Stack', '🪆',
   ['A recursive function calls itself on a SMALLER version of the problem.',
    'It needs a BASE CASE that stops the recursion (like n == 0), and a recursive case that moves towards it (like n − 1).',
    'Every call gets its own STACK FRAME (its own copies of the local variables). Frames pile up on the call stack and are removed as calls return: last in, first out.',
    'No base case (or never reaching it) means infinite recursion: a stack overflow. Python raises RecursionError, Java throws StackOverflowError, and C++ usually crashes.',
    'Anything recursive can also be written with a loop (or your own stack). Recursion shines for trees and divide-and-conquer.'],
   ('def fact(n):\n    if n == 0:          # base case\n        return 1\n    return n * fact(n - 1)\n\nprint(fact(5))',
    cpp('long long fact(int n) {\n    if (n == 0) return 1;   // base case\n    return n * fact(n - 1);\n}', cmain('cout << fact(5) << endl;')),
    java('static long fact(int n) {\n    if (n == 0) return 1;   // base case\n    return n * fact(n - 1);\n}', 'System.out.println(fact(5));')),
   O('Watch the call stack grow and shrink. What does this print?', 'def f(n):\n    if n == 0:\n        return 1\n    print("in", n)\n    r = n * f(n - 1)\n    print("out", n)\n    return r\n\nprint(f(3))',
     ['in 3\nin 2\nin 1\nout 1\nout 2\nout 3\n6', 'in 3\nout 3\nin 2\nout 2\nin 1\nout 1\n6', 'in 1\nin 2\nin 3\nout 3\nout 2\nout 1\n6', 'in 3\nin 2\nin 1\n6'], 0,
     'Every "in" happens on the way down; the "out" lines happen as the frames return, in REVERSE order (last in, first out).'),
   M('A recursive function has no base case. What happens?', ['It calls itself until the call stack runs out: RecursionError (Python), StackOverflowError (Java), a crash (C++)', 'It returns 0', 'It runs once', 'The compiler adds a base case'], 0, 'The stack has a fixed size (often 1–8 MB, or 1000 frames by default in Python).'),
   C('The base case', 'power(b, e) = b × power(b, e − 1), and anything to the power 0 is 1.', 'def power(b, e):\n    @@\n        return 1\n    return b * power(b, e - 1)\n\nprint(power(2, 10))',
     'Write the base-case if line.', 'if e == 0:', [(r'^if e(==0|<=0|<1):$', 'if e == 0:')], 'Output: 1024.', alts=['if e <= 0:'], wrong=['if b == 0:']),
   BUG('This recursion never gets smaller, so it never reaches the base case. (Buggy line: return n * fact(n))', 'def fact(n):\n    if n == 0:\n        return 1\n    @@\n\nprint(fact(4))', 'Rewrite the line so each call works on a smaller problem.', 'return n * fact(n - 1)',
       [(r'^return n\*fact\(n-1\)$', 'return n * fact(n - 1)')], 'Output: 24.', wrong=['return n * fact(n)', 'return fact(n - 1)']))
out('fd9_s1', 'cpp', cpp('int f(int n) {\n    if (n == 0) return 1;\n    cout << "in " << n << endl;\n    int r = n * f(n - 1);\n    cout << "out " << n << endl;\n    return r;\n}', cmain('int r = f(3);\ncout << r << endl;')))
out('fd9_s1', 'java', java('static int f(int n) {\n    if (n == 0) return 1;\n    System.out.println("in " + n);\n    int r = n * f(n - 1);\n    System.out.println("out " + n);\n    return r;\n}', 'int r = f(3);\nSystem.out.println(r);'))
code('fd9_s3', 'cpp', cpp('long long power(long long b, int e) {\n    @@\n        return 1;\n    return b * power(b, e - 1);\n}', cmain('cout << power(2, 10) << endl;')), 'if (e == 0)', [(r'^if\(e(==0|<=0|<1)\)$', 'if (e == 0)')], task='Write the base-case if line (no braces).', why='Output: 1024.', alts=['if (e <= 0)'], wrong=['if (b == 0)'])
code('fd9_s3', 'java', java('static long power(long b, int e) {\n    @@\n        return 1;\n    return b * power(b, e - 1);\n}', 'System.out.println(power(2, 10));'), 'if (e == 0)', [(r'^if\(e(==0|<=0|<1)\)$', 'if (e == 0)')], task='Write the base-case if line (no braces).', why='Output: 1024.', alts=['if (e <= 0)'], wrong=['if (b == 0)'])
code('fd9_s4', 'cpp', cpp('long long fact(int n) {\n    if (n == 0) return 1;\n    @@\n}', cmain('cout << fact(4) << endl;')), 'return n * fact(n - 1);', [(r'^return n\*fact\(n-1\);$', 'return n * fact(n - 1);')], task='Buggy line: return n * fact(n); (it never gets smaller). Rewrite it.', why='Output: 24.', wrong=['return n * fact(n);'])
code('fd9_s4', 'java', java('static long fact(int n) {\n    if (n == 0) return 1;\n    @@\n}', 'System.out.println(fact(4));'), 'return n * fact(n - 1);', [(r'^return n\*fact\(n-1\);$', 'return n * fact(n - 1);')], task='Buggy line: return n * fact(n); (it never gets smaller). Rewrite it.', why='Output: 24.', wrong=['return n * fact(n);'])

# ======================================================================================================
CH('fd10', 'Arrays & Strings', '🧵',
   ['An array (Python list, C++ vector, Java array) stores items in order. Indexes start at 0, so the last index is length − 1.',
    'C++ arrays and vectors do not check indexes with []: going past the end is undefined behaviour. Use .at(i) for a checked access. Python and Java always check.',
    'A C string is a char array ending with a hidden \'\\0\', so "hi" needs 3 bytes. Prefer std::string in C++.',
    'Strings are IMMUTABLE in Python and Java: "changing" one builds a new string. C++ std::string can be changed in place.',
    'Compare string CONTENTS with == in Python and C++ (std::string), but with .equals() in Java (== compares references).'],
   ('a = [10, 20, 30]\na.append(40)\nprint(a, len(a), a[0], a[-1])\ns = "rizz"\nprint(s.upper(), s[::-1])',
    cpp(cmain('vector<int> a = {10, 20, 30};\na.push_back(40);\ncout << a.size() << " " << a[0] << " " << a.back() << endl;\nstring s = "rizz";\ns[0] = \'R\';\ncout << s << " " << s.size() << endl;')),
    java('', 'int[] a = {10, 20, 30};\nSystem.out.println(a.length + " " + a[0] + " " + a[a.length - 1]);\nString s = "rizz";\nSystem.out.println(s.toUpperCase() + " " + new StringBuilder(s).reverse());')),
   O('What does this print?', 'a = [10, 20, 30]\nprint(a[0], a[-1], len(a))', ['10 30 3', '10 20 3', '10 30 2', '20 30 3'], 0, 'Python\'s a[-1] is the last element. In C++ use a.back() or a[a.size() - 1]; in Java a[a.length - 1].'),
   M('How many bytes does the C string "hi" occupy in a char array?', ['3: \'h\', \'i\' and the terminating \'\\0\'', '2', '4', '1'], 0, 'C functions like strlen and printf("%s") walk until \'\\0\'. Without it they read garbage.'),
   C('Sum an array', 'Add every item to total.', 'nums = [4, 8, 15]\ntotal = 0\nfor x in nums:\n    @@\nprint(total)', 'Add x to total.', 'total += x', [(r'^total(\+=x|=total\+x)$', 'total += x')], 'Output: 27.', alts=['total = total + x'], wrong=['total = x']),
   BUG('Python strings are immutable, so s[0] = "J" raises TypeError. (Buggy line: s[0] = "J")', 's = "rizz"\n@@\nprint(s)', 'Rewrite the line to build a NEW string with J at the front.', 's = "J" + s[1:]',
       [(r'^s="j"\+s\[1:\]$', 's = "J" + s[1:]')], 'Slicing plus concatenation builds a new string. Output: Jizz.', wrong=['s[0] = "J"']))
out('fd10_s1', 'cpp', cpp(cmain('vector<int> a = {10, 20, 30};\ncout << a[0] << " " << a.back() << " " << a.size() << endl;')))
out('fd10_s1', 'java', java('', 'int[] a = {10, 20, 30};\nSystem.out.println(a[0] + " " + a[a.length - 1] + " " + a.length);'))
code('fd10_s3', 'cpp', cpp(cmain('vector<int> nums = {4, 8, 15};\nint total = 0;\nfor (int x : nums)\n    @@\ncout << total << endl;')), 'total += x;', [(r'^total(\+=x|=total\+x);$', 'total += x;')], task='Add x to total.', why='Output: 27.', alts=['total = total + x;'], wrong=['total = x;'])
code('fd10_s3', 'java', java('', 'int[] nums = {4, 8, 15};\nint total = 0;\nfor (int x : nums)\n    @@\nSystem.out.println(total);'), 'total += x;', [(r'^total(\+=x|=total\+x);$', 'total += x;')], task='Add x to total.', why='Output: 27.', alts=['total = total + x;'], wrong=['total = x;'])
code('fd10_s4', 'cpp', cpp(cmain('@@\nprintf("%s %zu\\n", s, strlen(s));')), 'char s[6] = "hello";', [(r'^char s\[(6|)\]="hello";$', 'char s[6] = "hello";')],
     task='Buggy line: char s[5] = "hello"; leaves no room for the hidden \'\\0\' (C++ refuses to compile it). Rewrite it.', why='5 letters + \'\\0\' = 6 bytes. (char s[] = "hello"; lets the compiler count.) Output: hello 5.', alts=['char s[] = "hello";'], wrong=['char s[5] = "hello";'])
code('fd10_s4', 'java', java('', 'String a = "rizz";\nString b = new String("rizz");\n@@\n    System.out.println("same text");\nelse\n    System.out.println("different");'), 'if (a.equals(b))',
     [(r'^if\((a\.equals\(b\)|b\.equals\(a\))\)$', 'if (a.equals(b))')], task='Buggy line: if (a == b) compares REFERENCES (two different objects), so it says "different". Rewrite it to compare the text.', why='Output: same text.', alts=['if (b.equals(a))'], wrong=['if (a == b)'])

# ======================================================================================================
CH('fd11', 'Memory: References, Pointers, Stack & Heap', '🧠',
   ['Local variables live on the STACK: fast, automatic, and gone when the function returns.',
    'Objects created with new (C++/Java), and every Python object, live on the HEAP: they last until they are freed (C++ delete / smart pointers) or garbage-collected (Java, Python).',
    'Python names and Java object variables are REFERENCES: b = a makes two names for ONE object (aliasing). Copy explicitly when you need independence.',
    'C++ pointers hold addresses: int* p = &x; *p reads or writes x. C++ references (int& r = x) are aliases that cannot be null.',
    'Using something that does not exist yet (or any more) crashes: None / null / nullptr dereferences, dangling pointers.'],
   ('a = [1, 2]\nb = a            # same list (alias)\nc = a.copy()     # new list\nb.append(3)\nprint(a, c)',
    cpp(cmain('int x = 5;\nint* p = &x;   // p holds the address of x\n*p = 9;        // write through the pointer\nint& r = x;    // r is another name for x\nr += 1;\ncout << x << endl;')),
    java('', 'int[] a = {1, 2};\nint[] b = a;            // same array (alias)\nint[] c = a.clone();    // new array\nb[0] = 99;\nSystem.out.println(a[0] + " " + c[0]);')),
   O('Two names, one object. What does this print?', 'a = [5]\nb = a\nb[0] = 9\nprint(a[0])', ['9', '5', 'None', 'Error'], 0, 'b = a copies the REFERENCE, not the list.'),
   MS('Which statements about stack and heap are true? (Select all that apply.)', ['Local variables live on the stack and vanish when the function returns', 'new (C++ and Java) creates objects on the heap', 'Java and Python free unreachable heap objects automatically (garbage collection); C++ needs delete or smart pointers', 'The stack can grow without limit'], [0, 1, 2],
      'Deep recursion overflows the stack because it is small and fixed.'),
   C('Make a real copy', 'Change b without touching a.', 'a = [5, 6]\n@@\nb[0] = 9\nprint(a[0], b[0])', 'Create b as an independent COPY of a (one line).', 'b = a.copy()',
     [(r'^b=(a\.copy\(\)|list\(a\)|a\[:\]|copy\.copy\(a\))$', 'b = a.copy()')], 'Output: 5 9.', alts=['b = list(a)', 'b = a[:]'], wrong=['b = a']),
   BUG('items is None, so items.append crashes with AttributeError. (Buggy line: items = None)', '@@\nitems.append(1)\nprint(items)', 'Rewrite the line so items is an empty list.', 'items = []',
       [(r'^items=(\[\]|list\(\))$', 'items = []')], 'Create the object before using it. Output: [1].', alts=['items = list()'], wrong=['items = None']))
step('fd11_s1', 'cpp', q='A pointer writes through to the variable it points at. What does this print?')
out('fd11_s1', 'cpp', cpp(cmain('int x = 5;\nint* p = &x;\n*p = 9;\ncout << x << endl;')), e='p holds x\'s address, and *p = 9 writes into x itself.')
out('fd11_s1', 'java', java('', 'int[] a = {5};\nint[] b = a;\nb[0] = 9;\nSystem.out.println(a[0]);'), e='b = a copies the reference, so both names point at one array.')
step('fd11_s3', 'cpp', context='In C++, assigning a vector COPIES all its elements (unlike Python and Java).')
code('fd11_s3', 'cpp', cpp(cmain('vector<int> a = {5, 6};\n@@\nb[0] = 9;\ncout << a[0] << " " << b[0] << endl;')), 'vector<int> b = a;', [(r'^(vector<int>|auto) ?b(=a|\(a\)|\{a\});$', 'vector<int> b = a;')],
     task='Create b as a copy of a (one line).', why='C++ containers have VALUE semantics: = copies. (To alias, write vector<int>& b = a;.) Output: 5 9.', alts=['auto b = a;'], wrong=['vector<int>& b = a;'])
code('fd11_s3', 'java', java('', 'int[] a = {5, 6};\n@@\nb[0] = 9;\nSystem.out.println(a[0] + " " + b[0]);'), 'int[] b = a.clone();', [(r'^int\[\] ?b=(a\.clone\(\)|arrays\.copyof\(a,a\.length\));$', 'int[] b = a.clone();')],
     task='Create b as an independent copy of a (one line).', why='Output: 5 9.', alts=['int[] b = Arrays.copyOf(a, a.length);'], wrong=['int[] b = a;'])
code('fd11_s4', 'cpp', cpp(cmain('@@\nitems->push_back(1);\ncout << items->size() << endl;\ndelete items;')), 'vector<int>* items = new vector<int>();',
     [(r'^vector<int>\* ?items=new vector<int>(\(\)|\{\})?;$', 'vector<int>* items = new vector<int>();')], task='Buggy line: vector<int>* items = nullptr; (the next line dereferences a null pointer and crashes). Rewrite it so items points to a new vector.',
     why='(In real C++, prefer a plain vector<int> items; or unique_ptr, so nobody can forget the delete.) Output: 1.', wrong=['vector<int>* items = nullptr;'])
code('fd11_s4', 'java', java('', '@@\nitems.add(1);\nSystem.out.println(items);'), 'List<Integer> items = new ArrayList<>();',
     [(r'^(list<integer>|arraylist<integer>|var) ?items=new arraylist<(integer)?>\(\);$', 'List<Integer> items = new ArrayList<>();')], task='Buggy line: List<Integer> items = null; (NullPointerException on the next line). Rewrite it so items is a new empty list.', why='Output: [1].', wrong=['List<Integer> items = null;'])

# ======================================================================================================
CH('fd12', 'Stacks', '🥞',
   ['A stack is "last in, first out" (LIFO): like a pile of plates, you add (PUSH) and remove (POP) only at the TOP.',
    'Python: a list with append() and pop(). C++: std::stack (push, top, pop) or a vector. Java: ArrayDeque (push, pop, peek).',
    'Popping an EMPTY stack is an error: IndexError in Python, an exception in Java, undefined behaviour in C++. Check first.',
    'Stacks power undo, the browser back button, bracket matching, expression evaluation and the call stack itself.'],
   ('stack = []\nstack.append("plate1")\nstack.append("plate2")\nprint(stack.pop(), stack)',
    cpp(cmain('stack<string> st;\nst.push("plate1");\nst.push("plate2");\ncout << st.top() << " " << st.size() << endl;\nst.pop();\ncout << st.top() << endl;')),
    java('', 'Deque<String> st = new ArrayDeque<>();\nst.push("plate1");\nst.push("plate2");\nSystem.out.println(st.pop() + " " + st);')),
   O('What does this print?', 's = []\nfor x in [1, 2, 3]:\n    s.append(x)\ns.pop()\ns.append(4)\nprint(s[-1], len(s))', ['4 3', '3 3', '4 4', '1 3'], 0, 'Push 1, 2, 3 → pop removes 3 → push 4 → the top is 4 and there are 3 items.'),
   C('Push', 'Put x on top of the stack.', 's = [1, 2]\nx = 7\n@@\nprint(s)', 'Push x onto s (one line).', 's.append(x)', [(r'^s\.append\(x\)$', 's.append(x)')], 'Output: [1, 2, 7].', wrong=['s.insert(0, x)']),
   BUG('Popping an empty stack crashes. Guard the pop. (Buggy line: if True:)', 's = []\n@@\n    print(s.pop())\nelse:\n    print("empty")', 'Rewrite the if line so it pops only when s is not empty.', 'if s:',
       [(r'^if (s|len\(s\)>0|len\(s\)!=0|not len\(s\)==0):$', 'if s:')], 'An empty list is falsy in Python. Output: empty.', alts=['if len(s) > 0:'], wrong=['if True:']),
   MS('Where are stacks used? (Select all that apply.)', ['Undo (Ctrl+Z)', 'The browser back button', 'Function calls (the call stack)', 'A printer queue that is first come, first served'], [0, 1, 2], 'First come, first served is a QUEUE (FIFO).'))
out('fd12_s1', 'cpp', cpp(cmain('stack<int> s;\nfor (int x : {1, 2, 3}) s.push(x);\ns.pop();\ns.push(4);\ncout << s.top() << " " << s.size() << endl;')))
out('fd12_s1', 'java', java('', 'Deque<Integer> s = new ArrayDeque<>();\nfor (int x : new int[]{1, 2, 3}) s.push(x);\ns.pop();\ns.push(4);\nSystem.out.println(s.peek() + " " + s.size());'))
code('fd12_s2', 'cpp', cpp(cmain('stack<int> s;\ns.push(1);\nint x = 7;\n@@\ncout << s.top() << " " << s.size() << endl;')), 's.push(x);', [(r'^s\.(push|emplace)\(x\);$', 's.push(x);')], task='Push x onto the stack s.', why='Output: 7 2.', wrong=['s.pop();'])
code('fd12_s2', 'java', java('', 'Deque<Integer> s = new ArrayDeque<>();\ns.push(1);\nint x = 7;\n@@\nSystem.out.println(s.peek() + " " + s.size());'), 's.push(x);', [(r'^s\.(push|addfirst)\(x\);$', 's.push(x);')], task='Push x onto the stack s.', why='Output: 7 2.', wrong=['s.add(x);'])
code('fd12_s3', 'cpp', cpp(cmain('stack<int> s;\n@@\n    cout << s.top() << endl;\nelse\n    cout << "empty" << endl;')), 'if (!s.empty())', [(r'^if\((!s\.empty\(\)|s\.size\(\)>0|s\.size\(\)!=0)\)$', 'if (!s.empty())')],
     task='Calling top() on an empty std::stack is undefined behaviour. Guard it (buggy line: if (true)). Rewrite the if line.', why='Output: empty.', alts=['if (s.size() > 0)'], wrong=['if (true)', 'if (s.empty())'])
code('fd12_s3', 'java', java('', 'Deque<Integer> s = new ArrayDeque<>();\n@@\n    System.out.println(s.pop());\nelse\n    System.out.println("empty");'), 'if (!s.isEmpty())', [(r'^if\((!s\.isempty\(\)|s\.size\(\)>0)\)$', 'if (!s.isEmpty())')],
     task='pop() on an empty ArrayDeque throws NoSuchElementException. Guard it (buggy line: if (true)). Rewrite the if line.', why='Output: empty.', alts=['if (s.size() > 0)'], wrong=['if (true)'])

# ======================================================================================================
CH('fd13', 'Trees', '🌳',
   ['A tree is made of NODES connected parent → child, starting from one ROOT. Nodes with no children are LEAVES.',
    'In a BINARY tree each node has at most two children: left and right. Height = the number of edges on the longest root-to-leaf path.',
    'In a binary SEARCH tree (BST), everything in the left subtree is smaller than the node and everything on the right is larger, so searching halves the work, like binary search.',
    'Traversals: in-order (left, node, right; sorted for a BST), pre-order (node, left, right), post-order (left, right, node), and level-order (breadth-first, with a queue).',
    'Trees are everywhere: file systems, HTML (the DOM), databases (B+ trees), compilers (syntax trees) and game AI.'],
   ('class Node:\n    def __init__(self, v):\n        self.v, self.left, self.right = v, None, None\n\nroot = Node(5)\nroot.left, root.right = Node(3), Node(8)\nprint(root.v, root.left.v, root.right.v)',
    cpp('struct Node {\n    int v;\n    Node *left = nullptr, *right = nullptr;\n    Node(int v) : v(v) {}\n};', cmain('Node* root = new Node(5);\nroot->left = new Node(3);\nroot->right = new Node(8);\ncout << root->v << " " << root->left->v << " " << root->right->v << endl;')),
    java('static class Node {\n    int v;\n    Node left, right;\n    Node(int v) { this.v = v; }\n}', 'Node root = new Node(5);\nroot.left = new Node(3);\nroot.right = new Node(8);\nSystem.out.println(root.v + " " + root.left.v + " " + root.right.v);')),
   O('A BST built from 5, 3, 8, 1, 4. What does the IN-ORDER traversal print?',
     'class Node:\n    def __init__(self, v):\n        self.v, self.left, self.right = v, None, None\n\ndef insert(root, v):\n    if root is None:\n        return Node(v)\n    if v < root.v:\n        root.left = insert(root.left, v)\n    else:\n        root.right = insert(root.right, v)\n    return root\n\ndef inorder(n, out):\n    if n:\n        inorder(n.left, out)\n        out.append(n.v)\n        inorder(n.right, out)\n\nroot = None\nfor v in [5, 3, 8, 1, 4]:\n    root = insert(root, v)\nout = []\ninorder(root, out)\nprint(out)',
     ['[1, 3, 4, 5, 8]', '[5, 3, 1, 4, 8]', '[1, 4, 3, 8, 5]', '[5, 3, 8, 1, 4]'], 0, 'In-order on a BST visits values in SORTED order. That is a quick way to check a BST is valid.'),
   M('In a BST, where is the SMALLEST value?', ['At the leftmost node: keep going left from the root', 'At the root', 'At the rightmost node', 'In a random leaf'], 0, 'Every step left goes to a smaller value. The largest is the rightmost node.'),
   C('In-order, step 1', 'In-order visits left, then the node, then right.', 'class Node:\n    def __init__(self, v, left=None, right=None):\n        self.v, self.left, self.right = v, left, right\n\ndef inorder(n):\n    if n is None:\n        return\n    @@\n    print(n.v)\n    inorder(n.right)\n\ninorder(Node(5, Node(3), Node(8)))',
     'Write the first line of the body: visit the left subtree.', 'inorder(n.left)', [(r'^inorder\(n\.left\)$', 'inorder(n.left)')], 'Output: 3, 5, 8.', wrong=['inorder(n.right)', 'print(n.left)']),
   MS('Which statements about traversals are true? (Select all that apply.)', ['Pre-order visits a node before its children', 'Post-order visits a node after both children (useful for deleting a tree)', 'Level-order (BFS) uses a queue', 'In-order visits the root first'], [0, 1, 2], 'In-order visits the root BETWEEN the left and right subtrees.'),
   O('Same BST (5, 3, 8, 1, 4). What is the PRE-ORDER (node, left, right)?', 'tree = {5: (3, 8), 3: (1, 4), 8: (None, None), 1: (None, None), 4: (None, None)}\n\ndef pre(v, out):\n    if v is None:\n        return\n    out.append(v)\n    pre(tree[v][0], out)\n    pre(tree[v][1], out)\n\nout = []\npre(5, out)\nprint(out)',
     ['[5, 3, 1, 4, 8]', '[1, 3, 4, 5, 8]', '[5, 8, 3, 4, 1]', '[1, 4, 3, 8, 5]'], 0, 'Node first: 5, then the whole left subtree (3, 1, 4), then the right (8).'))
BSTC = '''struct Node {
    int v;
    Node *left = nullptr, *right = nullptr;
    Node(int v) : v(v) {}
};

Node* insert(Node* root, int v) {
    if (!root) return new Node(v);
    if (v < root->v) root->left = insert(root->left, v);
    else root->right = insert(root->right, v);
    return root;
}'''
BSTJ = '''static class Node {
    int v;
    Node left, right;
    Node(int v) { this.v = v; }
}

static Node insert(Node root, int v) {
    if (root == null) return new Node(v);
    if (v < root.v) root.left = insert(root.left, v);
    else root.right = insert(root.right, v);
    return root;
}'''
out('fd13_s1', 'cpp', cpp(BSTC, 'void inorder(Node* n) {\n    if (!n) return;\n    inorder(n->left);\n    cout << n->v << " ";\n    inorder(n->right);\n}', cmain('Node* root = nullptr;\nfor (int v : {5, 3, 8, 1, 4}) root = insert(root, v);\ninorder(root);\ncout << endl;')),
    ['1 3 4 5 8 ', '5 3 1 4 8 ', '1 4 3 8 5 ', '5 3 8 1 4 '])
out('fd13_s1', 'java', java(BSTJ + '\n\nstatic void inorder(Node n, List<Integer> out) {\n    if (n == null) return;\n    inorder(n.left, out);\n    out.add(n.v);\n    inorder(n.right, out);\n}', 'Node root = null;\nfor (int v : new int[]{5, 3, 8, 1, 4}) root = insert(root, v);\nList<Integer> out = new ArrayList<>();\ninorder(root, out);\nSystem.out.println(out);'),
    ['[1, 3, 4, 5, 8]', '[5, 3, 1, 4, 8]', '[1, 4, 3, 8, 5]', '[5, 3, 8, 1, 4]'])
code('fd13_s3', 'cpp', cpp('struct Node {\n    int v;\n    Node *left, *right;\n};\n\nvoid inorder(Node* n) {\n    if (!n) return;\n    @@\n    cout << n->v << " ";\n    inorder(n->right);\n}', cmain('Node* root = new Node{5, new Node{3, nullptr, nullptr}, new Node{8, nullptr, nullptr}};\ninorder(root);\ncout << endl;')),
     'inorder(n->left);', [(r'^inorder\(n->left\);$', 'inorder(n->left);')], task='Write the first line of the body: visit the left subtree.', why='Output: 3 5 8.', wrong=['inorder(n->right);'])
code('fd13_s3', 'java', java('static class Node {\n    int v;\n    Node left, right;\n    Node(int v, Node l, Node r) { this.v = v; left = l; right = r; }\n}\n\nstatic void inorder(Node n) {\n    if (n == null) return;\n    @@\n    System.out.print(n.v + " ");\n    inorder(n.right);\n}', 'inorder(new Node(5, new Node(3, null, null), new Node(8, null, null)));\nSystem.out.println();'),
     'inorder(n.left);', [(r'^inorder\(n\.left\);$', 'inorder(n.left);')], task='Write the first line of the body: visit the left subtree.', why='Output: 3 5 8.', wrong=['inorder(n.right);'])
out('fd13_s5', 'cpp', cpp(BSTC, 'void pre(Node* n) {\n    if (!n) return;\n    cout << n->v << " ";\n    pre(n->left);\n    pre(n->right);\n}', cmain('Node* root = nullptr;\nfor (int v : {5, 3, 8, 1, 4}) root = insert(root, v);\npre(root);\ncout << endl;')),
    ['5 3 1 4 8 ', '1 3 4 5 8 ', '5 8 3 4 1 ', '1 4 3 8 5 '])
out('fd13_s5', 'java', java(BSTJ + '\n\nstatic void pre(Node n, List<Integer> out) {\n    if (n == null) return;\n    out.add(n.v);\n    pre(n.left, out);\n    pre(n.right, out);\n}', 'Node root = null;\nfor (int v : new int[]{5, 3, 8, 1, 4}) root = insert(root, v);\nList<Integer> out = new ArrayList<>();\npre(root, out);\nSystem.out.println(out);'),
    ['[5, 3, 1, 4, 8]', '[1, 3, 4, 5, 8]', '[5, 8, 3, 4, 1]', '[1, 4, 3, 8, 5]'])

# ======================================================================================================
CH('fd14', 'Debugging', '🐞',
   ['READ the error message. It names the error type, the file and the LINE. In a Python traceback, read the last line first, then the line numbers above it.',
    'Reproduce it, then shrink it: find the smallest input that still fails.',
    'DRY RUN: trace the variables by hand, line by line, in a small table. It catches most logic errors.',
    'Print debugging: print the variables at key points. A DEBUGGER is better: set a breakpoint, step line by line and watch the variables (gdb, VS Code, IntelliJ, PyCharm).',
    'Test the EDGE CASES: an empty input, 0, 1, negative numbers, the largest values, duplicates. Explaining the code out loud to someone (or a rubber duck 🦆) works surprisingly often.'],
   ('def average(nums):\n    total = sum(nums)\n    print("debug: total =", total, "count =", len(nums))   # print debugging\n    return total / len(nums)\n\nprint(average([4, 8, 9]))',
    cpp('double average(const vector<int>& v) {\n    int total = 0;\n    for (int x : v) total += x;\n    cout << "debug: total = " << total << " count = " << v.size() << endl;   // print debugging\n    return (double) total / v.size();\n}', cmain('cout << average({4, 8, 9}) << endl;')),
    java('static double average(int[] v) {\n    int total = 0;\n    for (int x : v) total += x;\n    System.out.println("debug: total = " + total + " count = " + v.length);\n    return (double) total / v.length;\n}', 'System.out.println(average(new int[]{4, 8, 9}));')),
   M('A Python traceback is several lines long. Where is the most useful information usually found first?', ['The LAST line (the error type and message), then the line number just above it in your own code', 'The first line', 'There is none', 'Only in the documentation'], 0,
     'For example: ZeroDivisionError: division by zero, at File "app.py", line 12. C++ compiler errors are the opposite: fix the FIRST error, because later ones are often side effects.'),
   O('Dry-run it on paper first (x after each pass: 2, then 5, then …). What does it print?', 'x = 1\nfor i in range(3):\n    x = x * 2 + i\nprint(x)', ['12', '10', '9', '13'], 0, 'i = 0: 1·2 + 0 = 2 · i = 1: 2·2 + 1 = 5 · i = 2: 5·2 + 2 = 12.'),
   MS('Which are good debugging techniques? (Select all that apply.)', ['Print variables at key points', 'Set breakpoints and step through in a debugger (gdb, VS Code)', 'Test edge cases: empty, 0, negative, very large', 'Change random lines until it works'], [0, 1, 2], 'Random changes hide the real bug. Form a hypothesis, test it, repeat.'),
   BUG('This "maximum" works for [3, 9, 4] but prints 0 for [-5, -2, -9]: an edge case! (Buggy line: best = 0)', 'nums = [-5, -2, -9]\n@@\nfor x in nums:\n    if x > best:\n        best = x\nprint(best)', 'Rewrite the line so best starts from a real element of the list.', 'best = nums[0]',
       [(r'^best=(nums\[0\]|float\("-inf"\)|-math\.inf)$', 'best = nums[0]')], 'Start from the first element (or −∞). Output: -2.', alts=['best = float("-inf")'], wrong=['best = 0']),
   M('In gdb, which command stops the program when it reaches line 12?', ['break 12', 'stop 12', 'goto 12', 'print 12'], 0,
     'Then: run to start, next / step to move, print x to inspect, continue to resume. Compile with g++ -g so gdb can see your source lines.'))
out('fd14_s2', 'cpp', cpp(cmain('int x = 1;\nfor (int i = 0; i < 3; i++) x = x * 2 + i;\ncout << x << endl;')))
out('fd14_s2', 'java', java('', 'int x = 1;\nfor (int i = 0; i < 3; i++) x = x * 2 + i;\nSystem.out.println(x);'))
code('fd14_s4', 'cpp', cpp(cmain('vector<int> nums = {-5, -2, -9};\n@@\nfor (int x : nums)\n    if (x > best) best = x;\ncout << best << endl;')), 'int best = nums[0];',
     [(r'^int best=(nums\[0\]|nums\.front\(\)|int_min|numeric_limits<int>::min\(\));$', 'int best = nums[0];')], task='This maximum prints 0 for [-5, -2, -9] (buggy line: int best = 0;). Rewrite it so best starts from a real element.', why='Output: -2.', alts=['int best = INT_MIN;'], wrong=['int best = 0;'])
code('fd14_s4', 'java', java('', 'int[] nums = {-5, -2, -9};\n@@\nfor (int x : nums)\n    if (x > best) best = x;\nSystem.out.println(best);'), 'int best = nums[0];',
     [(r'^int best=(nums\[0\]|integer\.min_value);$', 'int best = nums[0];')], task='This maximum prints 0 for [-5, -2, -9] (buggy line: int best = 0;). Rewrite it so best starts from a real element.', why='Output: -2.', alts=['int best = Integer.MIN_VALUE;'], wrong=['int best = 0;'])


# ======================================================================================================
CH('fd15', 'String Extraction: Slice, Find, Split', '✂️',
   ['Substring: Python s[start:end] (end excluded; negative indexes count from the back). C++ s.substr(start, LENGTH). Java s.substring(start, END). Mixing these up is a classic bug.',
    'Find: Python s.find("@") returns -1 if missing; C++ s.find(\'@\') returns string::npos; Java s.indexOf(\'@\') returns -1. ALWAYS handle "not found".',
    'Split and join: Python s.split(",") and ",".join(parts); C++ reads pieces with getline(stream, piece, \',\'); Java s.split(",") (its argument is a regex!) and String.join(",", parts).',
    'Trim spaces: Python s.strip(); Java s.strip() or trim(); C++ with find_first_not_of / find_last_not_of.',
    'Character tests: isdigit / isalpha / isspace (C++: isdigit((unsigned char)c)), Character.isDigit in Java, ch.isdigit() in Python; plus upper/lower case conversion.'],
   ('email = "gargey@sect.dev"\nat = email.find("@")\nprint("user:", email[:at])\nprint("domain:", email[at + 1:])\nprint("  padded  ".strip(), "|", "a-b-c".split("-"))',
    cpp(cmain('string email = "gargey@sect.dev";\nsize_t at = email.find(\'@\');\ncout << "user: " << email.substr(0, at) << endl;\ncout << "domain: " << email.substr(at + 1) << endl;')),
    java('', 'String email = "gargey@sect.dev";\nint at = email.indexOf(\'@\');\nSystem.out.println("user: " + email.substring(0, at));\nSystem.out.println("domain: " + email.substring(at + 1));\nSystem.out.println("  padded  ".strip() + " | " + String.join("+", "a-b-c".split("-")));')),
   O('Slicing. What does this print?', 's = "GargeyCodes"\nprint(s[0:6], s[6:], s[-5:])', ['Gargey Codes Codes', 'Gargey Codes Code', 'Gargeyc Codes Codes', 'Gargey odes Codes'], 0,
     's[0:6] takes indexes 0–5; s[6:] goes to the end; s[-5:] takes the last 5 characters.'),
   M('On the string "rizzler", what do C++ s.substr(2, 3) and Java s.substring(2, 3) return?', ['"zzl" and "z": C++ takes a LENGTH, Java takes an END index', 'Both return "zzl"', 'Both return "z"', '"z" and "zzl"'], 0,
     'C++: start at 2, take 3 characters. Java (and Python s[2:3]): from index 2 up to, but not including, 3.'),
   C('Extract the domain', 'Everything after the @.', 'email = "gargey@sect.dev"\n@@\nprint(domain)', 'Set domain to the part of email after the "@" (one line, find + slicing).', 'domain = email[email.find("@") + 1:]',
     [(r'^domain=email\[email\.(find|index)\("@"\)\+1:\]$', 'domain = email[email.find("@") + 1:]')], '+ 1 skips the @ itself. Output: sect.dev.', alts=['domain = email[email.index("@") + 1:]'], wrong=['domain = email[email.find("@"):]']),
   O('Splitting keeps empty pieces. What does this print?', 'print("a,b,,c".split(","))', ["['a', 'b', '', 'c']", "['a', 'b', 'c']", "['a,b,,c']", "['a', 'b', ',', 'c']"], 0,
     'Two commas in a row mean an EMPTY field between them. CSV data is full of these.'),
   BUG('We want the first 3 letters, but the slice stops one short. (Buggy line: code = name[0:2])', 'name = "Gargey"\n@@\nprint(code)', 'Rewrite the line so code is the first 3 letters.', 'code = name[0:3]',
       [(r'^code=name\[0?:3\]$', 'code = name[0:3]')], 'The end index is EXCLUDED, so 3 letters means [0:3]. Output: Gar.', alts=['code = name[:3]'], wrong=['code = name[0:2]']),
   MS('What happens when the text is NOT found? (Select all that apply.)', ['Python s.find returns -1, and s[:-1] would then silently drop the last character, which is a sneaky bug', 'C++ s.find returns string::npos (a huge number)', 'Java s.indexOf returns -1', 'All three throw an exception'], [0, 1, 2],
      'Python\'s s.index DOES throw (ValueError). Check for the "not found" value before you slice with it.'))
out('fd15_s1', 'cpp', cpp(cmain('string s = "GargeyCodes";\ncout << s.substr(0, 6) << " " << s.substr(6) << " " << s.substr(s.size() - 5) << endl;')),
    e='substr(0, 6) takes 6 characters from index 0; substr(6) goes to the end; s.size() − 5 starts the last 5.')
out('fd15_s1', 'java', java('', 'String s = "GargeyCodes";\nSystem.out.println(s.substring(0, 6) + " " + s.substring(6) + " " + s.substring(s.length() - 5));'),
    e='substring(0, 6) is indexes 0–5; substring(6) goes to the end; length() − 5 starts the last 5.')
code('fd15_s3', 'cpp', cpp(cmain('string email = "gargey@sect.dev";\n@@\ncout << domain << endl;')), "string domain = email.substr(email.find('@') + 1);",
     [(r'^(string|auto) domain=email\.substr\(email\.find\(("@"|"@")\)\+1\);$', "string domain = email.substr(email.find('@') + 1);")], task='Declare string domain = the part of email after the @ (one line, find + substr).', why='substr with one argument goes to the end. Output: sect.dev.', wrong=["string domain = email.substr(email.find('@'));"])
code('fd15_s3', 'java', java('', 'String email = "gargey@sect.dev";\n@@\nSystem.out.println(domain);'), "String domain = email.substring(email.indexOf('@') + 1);",
     [(r'^(string|var) domain=email\.substring\(email\.indexof\("@"\)\+1\);$', "String domain = email.substring(email.indexOf('@') + 1);")], task='Declare String domain = the part of email after the @ (one line, indexOf + substring).', why='Output: sect.dev.', wrong=["String domain = email.substring(email.indexOf('@'));"])
step('fd15_s4', 'cpp', q='C++ has no split(): read pieces with getline and a delimiter. What does this print?', opts=['4 [a][b][][c]', '3 [a][b][c]', '1 [a,b,,c]', '4 [a][b][,][c]'],
     e='getline(ss, piece, \',\') reads up to each comma, so the empty field between ",," becomes an empty piece.')
out('fd15_s4', 'cpp', cpp(cmain('stringstream ss("a,b,,c");\nstring piece;\nvector<string> parts;\nwhile (getline(ss, piece, \',\')) parts.push_back(piece);\ncout << parts.size() << " ";\nfor (auto& p : parts) cout << "[" << p << "]";\ncout << endl;')))
step('fd15_s4', 'java', q='Java\'s split keeps empty pieces in the middle. What does this print?', opts=['4 [a, b, , c]', '3 [a, b, c]', '1 [a,b,,c]', '4 [a, b, ,, c]'],
     e='The empty field between ",," is kept. (Careful: Java DROPS empty pieces at the very END unless you call split(",", -1).)')
out('fd15_s4', 'java', java('', 'String[] parts = "a,b,,c".split(",");\nSystem.out.println(parts.length + " " + Arrays.toString(parts));'))
code('fd15_s5', 'cpp', cpp(cmain('string name = "Gargey";\n@@\ncout << code << endl;')), 'string code = name.substr(0, 3);', [(r'^(string|auto) code=name\.substr\(0,3\);$', 'string code = name.substr(0, 3);')],
     task='We want the first 3 letters (buggy line: string code = name.substr(0, 2);). Rewrite it.', why='The second argument is the LENGTH. Output: Gar.', wrong=['string code = name.substr(0, 2);'])
code('fd15_s5', 'java', java('', 'String name = "Gargey";\n@@\nSystem.out.println(code);'), 'String code = name.substring(0, 3);', [(r'^(string|var) code=name\.substring\(0,3\);$', 'String code = name.substring(0, 3);')],
     task='We want the first 3 letters (buggy line: String code = name.substring(0, 2);). Rewrite it.', why='The END index is excluded. Output: Gar.', wrong=['String code = name.substring(0, 2);'])

# ======================================================================================================
CH('fd16', 'Parsing Text: Numbers & Fields', '🔎',
   ['Text → number: int("42") / float("8.5") in Python, stoi / stod in C++, Integer.parseInt / Double.parseDouble in Java. Bad text raises ValueError, invalid_argument or NumberFormatException.',
    'Number → text: str(42) / f-strings, to_string(42), String.valueOf(42). In Python, "Level " + 9 is an ERROR; in Java it works; in C++ it compiles and does POINTER arithmetic (garbage)!',
    'Extract digits from messy text by testing every character with isdigit, or grab whole numbers with a regex: re.findall(r"\\d+", s), std::regex, Pattern/Matcher.',
    'Fields: split a line like "Gargey,21,8.5" into parts, then convert each part to its type.',
    'Patterns: C/C++ sscanf(text, "%d-%d-%d", &y, &m, &d) parses with a format, and stringstream >> reads space-separated values.'],
   ('line = "Gargey,21,8.5"\nname, age, cgpa = line.split(",")\nprint(name, int(age) + 1, float(cgpa) * 2)\ny, m, d = map(int, "2026-12-21".split("-"))\nprint(d, m, y)',
    cpp(cmain('int y, m, d;\nif (sscanf("2026-12-21", "%d-%d-%d", &y, &m, &d) == 3)\n    printf("%d/%d/%d\\n", d, m, y);\nstringstream ss("10 20 30");\nint a, b, c;\nss >> a >> b >> c;\ncout << a + b + c << " " << stoi("42") + 1 << " " << to_string(7) + "!" << endl;')),
    java('', 'String line = "Gargey,21,8.5";\nString[] p = line.split(",");\nSystem.out.println(p[0] + " " + (Integer.parseInt(p[1]) + 1) + " " + Double.parseDouble(p[2]) * 2);')),
   O('Pull the digits out of messy text. What does this print?', 's = "a1b22c3"\nprint(sum(int(ch) for ch in s if ch.isdigit()))', ['8', '26', '6', '1223'], 0, 'Each digit CHARACTER is added separately: 1 + 2 + 2 + 3 = 8. (To read 22 as one number, use a regex.)'),
   O('Regex grabs whole numbers. What does this print?', 'import re\nprint(re.findall(r"\\d+", "lvl 9 has 120 hp and 7 souls"))', ["['9', '120', '7']", '[9, 120, 7]', "['9', '1', '2', '0', '7']", "['9120 7']"], 0,
     '\\d+ means "one or more digits in a row". findall returns STRINGS; convert them with int().'),
   C('Convert a field', 'parts came from splitting "Gargey,21,8.5" on commas.', 'parts = "Gargey,21,8.5".split(",")\n@@\nprint(age + 1)', 'Set age to the second field converted to an int (one line).', 'age = int(parts[1])',
     [(r'^age=int\(parts\[1\]\)$', 'age = int(parts[1])')], 'Fields arrive as text; "21" + 1 would be an error. Output: 22.', wrong=['age = parts[1]']),
   C('Parse a date', 'date holds "2026-12-21".', 'date = "2026-12-21"\n@@\nprint(f"{d}/{m}/{y}")', 'In one line, split date on "-" and convert the three parts to ints y, m, d (use map).', 'y, m, d = map(int, date.split("-"))',
     [(r'^y,m,d=map\(int,date\.split\("-"\)\)$', 'y, m, d = map(int, date.split("-"))')], 'Output: 21/12/2026.', wrong=['y, m, d = date.split("-")']),
   BUG('Python refuses to add text and a number: TypeError. (Buggy line: msg = "Level " + 9)', '@@\nprint(msg)', 'Rewrite the line to build the text "Level 9".', 'msg = "Level " + str(9)',
       [(r'^msg=("level "\+str\(9\)|f"level ?\{9\}"|"level 9")$', 'msg = "Level " + str(9)')], 'Convert explicitly. Output: Level 9.', alts=['msg = f"Level {9}"'], wrong=['msg = "Level " + 9']),
   MS('What happens with the text "12a"? (Select all that apply.)', ['Python int("12a") raises ValueError', 'C++ stoi("12a") returns 12: it stops at the first non-digit', 'Java Integer.parseInt("12a") throws NumberFormatException', 'All three return 0'], [0, 1, 2],
      'C++ is the lenient one. Check stoi\'s second argument (how many characters it used) if you need strict parsing.'))
out('fd16_s1', 'cpp', cpp(cmain('string s = "a1b22c3";\nint sum = 0;\nfor (char ch : s)\n    if (isdigit((unsigned char)ch)) sum += ch - \'0\';\ncout << sum << endl;')), e="ch - '0' turns a digit character into its value: '7' - '0' = 7.")
out('fd16_s1', 'java', java('', 'String s = "a1b22c3";\nint sum = 0;\nfor (char ch : s.toCharArray())\n    if (Character.isDigit(ch)) sum += ch - \'0\';\nSystem.out.println(sum);'), e="ch - '0' turns a digit character into its value.")
out('fd16_s2', 'cpp', cpp(cmain('string s = "lvl 9 has 120 hp and 7 souls";\nregex num("\\\\d+");\nfor (sregex_iterator it(s.begin(), s.end(), num), end; it != end; ++it)\n    cout << it->str() << " ";\ncout << "|" << endl;')), ['9 120 7 |', '9 1 2 0 7 |', '9120 7 |', '|'],
    e='std::regex with an iterator walks every match. (In C++ source, "\\\\d+" is written with a doubled backslash.)')
out('fd16_s2', 'java', java('', 'java.util.regex.Matcher m = java.util.regex.Pattern.compile("\\\\d+").matcher("lvl 9 has 120 hp and 7 souls");\nList<String> found = new ArrayList<>();\nwhile (m.find()) found.add(m.group());\nSystem.out.println(found);'), ['[9, 120, 7]', '[9, 1, 2, 0, 7]', '[9120, 7]', '[]'],
    e='Pattern.compile + Matcher.find walks every match; group() is the matched text.')
code('fd16_s3', 'cpp', cpp(cmain('vector<string> parts = {"Gargey", "21", "8.5"};\n@@\ncout << age + 1 << endl;')), 'int age = stoi(parts[1]);', [(r'^(int|auto) age=(std::)?stoi\(parts\[1\]\);$', 'int age = stoi(parts[1]);')], task='Declare int age = the second field converted to an int (stoi).', why='Output: 22.', wrong=['int age = parts[1];'])
code('fd16_s3', 'java', java('', 'String[] parts = "Gargey,21,8.5".split(",");\n@@\nSystem.out.println(age + 1);'), 'int age = Integer.parseInt(parts[1]);', [(r'^int age=integer\.(parseint|valueof)\(parts\[1\]\);$', 'int age = Integer.parseInt(parts[1]);')], task='Declare int age = the second field converted to an int (Integer.parseInt).', why='Output: 22.', wrong=['int age = parts[1];'])
code('fd16_s4', 'cpp', cpp(cmain('const char* date = "2026-12-21";\nint y = 0, m = 0, d = 0;\n@@\nprintf("%d/%d/%d\\n", d, m, y);')), 'sscanf(date, "%d-%d-%d", &y, &m, &d);', [(r'^sscanf\(date,"%d-%d-%d",&y,&m,&d\);$', 'sscanf(date, "%d-%d-%d", &y, &m, &d);')],
     task='Parse date into y, m and d with sscanf and the pattern "%d-%d-%d" (one line).', why='The dashes in the pattern must appear in the text. (Real code checks that sscanf returned 3.) Output: 21/12/2026.', wrong=['sscanf(date, "%d-%d-%d", y, m, d);'])
code('fd16_s4', 'java', java('', 'String date = "2026-12-21";\n@@\nint y = Integer.parseInt(p[0]), m = Integer.parseInt(p[1]), d = Integer.parseInt(p[2]);\nSystem.out.println(d + "/" + m + "/" + y);'), 'String[] p = date.split("-");',
     [(r'^(string\[\] ?|var )p=date\.split\("-"\);$', 'String[] p = date.split("-");')], task='Split date on "-" into a String array called p (one line).', why='Output: 21/12/2026.', wrong=['String p = date.split("-");'])
code('fd16_s5', 'cpp', cpp(cmain('@@\ncout << msg << endl;')), 'string msg = "Level " + to_string(9);', [(r'^(string|auto) msg=("level "\+(std::)?to_string\(9\)|(std::)?string\("level "\)\+"9"|"level 9");$', 'string msg = "Level " + to_string(9);')],
     task='Buggy line: string msg = "Level " + 9; compiles, but "Level " is a char pointer, so + 9 jumps 9 characters PAST it: garbage or a crash. Rewrite it with to_string.', why='Output: Level 9.', wrong=['string msg = "Level " + 9;'])
code('fd16_s5', 'java', java('', '@@\nSystem.out.println(msg);'), 'String msg = "Total: " + (2 + 3);', [(r'^(string|var) msg="total: ?"\+\(2\+3\);$', 'String msg = "Total: " + (2 + 3);')],
     task='Buggy line: String msg = "Total: " + 2 + 3; prints "Total: 23", because once a String is on the left, + glues text. Rewrite it so it prints Total: 5.', why='The brackets make the addition happen first. Output: Total: 5.', wrong=['String msg = "Total: " + 2 + 3;'])
