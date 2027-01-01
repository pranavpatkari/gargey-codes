"""Line-by-line teaching for every code block: one explanation per code line, in order.
'~' means "nothing new here" (blank lines, closing brackets): the app shows that line together
with the one before it. content.py checks the counts match the code exactly."""

RAW = {}
def E(id, text):
    RAW[id] = [('' if l.strip() == '~' else l.strip()) for l in text.strip('\n').split('\n')]

# ---------------- Python ----------------
E('py1', '''
A variable is a named box. movie now holds the text "Misal Mission" (text goes in quotes).
price holds the whole number 200 (no quotes for numbers).
seats holds 3.
gst holds 0.18, a decimal number (18%).
* multiplies: 200 × 3 = 600 is stored in subtotal.
Add the tax: 600 + 600 × 0.18 = 708.0.
print shows text. An f-string (f"…") puts variables inside {…}.
Same idea: ₹ is just a character inside the text.
{total:.2f} formats the number with exactly 2 decimals: 708.00.
''')
E('py2', '''
A list holds several values in order, inside [ ].
for … in … repeats the indented lines once for each item; age takes each value in turn.
if checks a condition; its block runs only when the condition is True. The colon and indentation matter.
Runs for ages under 12.
elif ("else if") is checked only when the earlier conditions were False.
Runs for 12 to 17.
Another elif: 60 and over.
Runs for seniors.
else catches every case left over.
Runs for adults.
Back at loop level (one indent): print runs for every age.
''')
E('py3', '''
A list of seat states.
A counter starting at 0.
Loop over every seat.
== compares; = would assign. True when the seat is "free".
+= 1 adds one to the counter.
print can take several values separated by commas.
Another variable for a countdown.
while repeats as long as the condition stays True.
Prints the current number.
-= 1 lowers it; without this the loop would never end.
After the loop finishes.
''')
E('py4', '''
A list of two snacks.
append adds to the end.
insert(0, …) puts an item at position 0, the front.
remove deletes the first item equal to the value.
Show the whole list.
A slice [:2] takes items 0 and 1 (the end index is not included).
Index -1 means "last item".
len gives how many items.
sort puts the list in alphabetical order (it changes the list itself).
Show the sorted list.
''')
E('py5', '''
A dict maps keys to values: title → rating, inside { }.
Assigning to a new key adds it.
Assigning to an existing key replaces the value.
max with key=ratings.get compares the values and returns the best key.
.items() gives (key, value) pairs; the loop unpacks them into title and score.
Print each pair.
Print the winner.
in checks whether a key exists: False.
.get(key, default) returns the default instead of crashing for a missing key.
''')
E('py6', '''
def creates a function. tax=18 is a default: used when the caller does not pass tax.
return sends a value back: amount plus tax, rounded to 2 decimals.
~
*cast collects any extra arguments into a tuple; rating=0 after it must be passed by name.
", ".join joins the names with a comma and space.
Return a sentence built with an f-string.
~
Call with only the amount: tax is 18 → 236.0.
Pass tax by name: 210.0.
"Gargey", "Izumi" go into cast; rating=4 is a keyword argument.
''')
E('py7', '''
Messy input with extra spaces and odd capitals.
split(",") cuts at the comma into two parts; we unpack them into two variables.
strip() removes spaces at both ends; title() capitalises each word.
upper() makes everything capital.
lower() then replace(" ", "_") makes gargey_boss.
Print the three cleaned values.
startswith checks the beginning of the text: True.
Remove spaces, then count characters: 10.
''')
E('py8', '''
A list of prices.
List comprehension: [value for item in list if condition] → only prices under 190.
Transform every item: price × 1.18, rounded.
A conditional expression inside: "deal" if cheap, else "full".
Dict comprehension {key: value …}; enumerate gives (number, item), start=1 numbers from 1.
~
~
~
Look up one key: 320.
''')
E('py9', '''
class defines a new type, a blueprint for objects.
__init__ runs when you create an object; self is the new object itself.
Store the movie on the object as an attribute.
Store the price too.
~
A method: a function that belongs to the class.
Uses the object's own price.
~
__str__ decides what print(object) shows.
Return the text, e.g. Zopun Za @ ₹180.
~
VipTicket(Ticket) inherits everything from Ticket.
Its own constructor takes a base price.
super().__init__ runs the parent's constructor, adding ₹100.
~
Create a Ticket object by calling the class.
Create a VipTicket: its price becomes 280.
print uses __str__ for both.
total() works on both objects: 360 and 560.
''')
E('py10', '''
A function that turns text into a seat count.
try: run code that might fail.
int() raises ValueError for text like "abc".
Our own rule…
raise creates an error on purpose.
except catches a ValueError; as e gives access to the error message.
Explain what went wrong.
None means "no valid result".
else runs only when try had no error.
Return the good number.
finally runs every time, error or not.
So "checked …" is always printed.
~
Valid input: prints checked 3, then 3.
Not a number: caught by except.
Negative: our own raise is caught too.
''')
E('py11', '''
json converts between Python objects and JSON text.
os helps with file paths.
tempfile gives the system's temporary folder.
~
os.path.join builds a path with the right separator for your OS.
A list containing one dict.
with open(…, "w") opens for writing and closes the file automatically afterwards.
json.dump writes the data as JSON; indent=2 makes it readable.
Open again; reading is the default mode.
json.load reads the JSON back into Python objects.
Add another booking to the list in memory.
loaded[0]["seats"][1]: first booking → seats list → second seat (C5).
json.dumps (with s) gives a JSON string instead of writing a file.
''')
E('py12', '''
A list of dicts, written over several lines.
~
~
~
Closing bracket of the list.
sorted returns a new sorted list; key=lambda m: m["price"] says what to sort by.
reverse=True sorts from biggest to smallest.
Pick out just the titles in price order.
by_rating[0] is the top-rated movie.
sum with a generator expression adds every price.
Print the titles.
Print the results.
''')
E('py13', '''
Counter counts how many times each value appears.
~
A list with repeats.
set() keeps each value once.
Counter(...) builds {"C4": 3, "A1": 2, "C5": 1}.
most_common(1) gives [("C4", 3)]; [0] takes the pair and we unpack it.
A set literal of VIP seats.
sorted turns the set into a sorted list for printing.
C4 3.
& is intersection: seats in both sets.
- is difference: booked seats that are not VIP.
''')
E('py14', '''
sqlite3 is a small database built into Python.
~
":memory:" creates a temporary database in RAM.
execute runs SQL: here, create a table.
A list of tuples to insert.
executemany runs the INSERT once per tuple; ? placeholders keep the values safe (no SQL injection).
commit saves the changes.
SQL that adds seats per movie and sorts by the 2nd column, largest first.
execute returns rows; each row unpacks into movie and total.
Print each row.
The value (2,) fills the ?; fetchone() gets one row; [0] its first column.
Print the count.
''')
E('py15', '''
FastAPI makes the API; HTTPException sends error responses.
TestClient lets us call the API without running a server.
BaseModel describes and validates request bodies.
~
Create the app.
A dict acting as our database.
~
A Pydantic model: JSON bodies must have these fields with these types.
movie_id must be an integer.
seats too.
~
A decorator: this function answers GET /movies/<id>.
movie_id: int → FastAPI converts the path part to int (or answers 422).
If the id is unknown…
…stop with a 404 and a message.
Returning a dict sends JSON.
~
POST /bookings; status_code=201 means "created".
b: Booking → FastAPI validates the JSON body into a Booking object.
Use the validated fields.
~
Create a test client for the app.
GET movie 2 and print the JSON.
Movie 9 does not exist: 404.
POST a JSON body: 201 with the booking.
''')

# ---------------- JavaScript ----------------
E('js1', '''
const: a value that will not be reassigned.
A number.
let: a variable you can change later.
+= 1 adds one: seats is now 3.
Multiply: 600.
Add 18% GST.
Backtick strings (template literals) insert values with ${…}.
toFixed(2) formats with 2 decimals: 708.00.
typeof tells the type; Number("42") turns text into a number.
''')
E('js2', '''
An array of ages.
for…of gives each value of the array.
Declare kind without a value yet.
if with a one-line body.
else if is checked only when the first condition was false.
The ternary cond ? a : b picks one of two values.
Print age and kind.
Closing brace of the loop.
A day name.
switch compares one value against several cases.
case "SAT": with no code falls through to the next case…
…so SAT and SUN share this code.
Print.
break stops the switch here.
default runs when no case matched.
~
~
''')
E('js3', '''
An array of objects (written over several lines).
~
~
~
~
map makes a new array by transforming each item: here, just the titles.
filter keeps items where the function returns true.
find returns the first matching item (or undefined).
reduce folds the array into one value, starting at 0.
[...movies] copies the array (sort changes the array it is called on), then sort by price.
join makes one string from the titles.
2 deals, 180, 530 in total, cheapest is Back Lagadungi.
''')
E('js4', '''
A function with a default parameter value.
Math.round rounds to a whole number.
~
An arrow function; ...nums collects all arguments into an array.
A function that builds another function…
…count lives inside it…
…and the returned arrow keeps access to count. That is a closure.
~
nextTicket is the inner function.
Call it: count = 1.
Again: count = 2.
236 and 210.
6, and the third call gives 3.
''')
E('js5', '''
An object with a nested array.
Destructuring: take title, and take price but name it cost.
Array destructuring: first item into lead, the rest into others.
Spread copies all properties, then price is overridden.
Another object.
?. stops safely if address is missing; ?? supplies a fallback.
Object.entries gives [key, value] pairs to loop over.
Skip the cast key and print the others.
~
Print several values at once.
''')
E('js6', '''
A function that reads booking JSON.
Declare data outside try so it can be used later.
try: code that might throw.
JSON.parse turns JSON text into an object (throws on bad JSON).
catch receives the thrown error.
Return a message instead of crashing.
~
Validate: seats must be a non-empty array.
throw stops the function with an error.
~
Build the result with a template literal.
~
Valid JSON with seats.
Invalid JSON: caught inside the function.
try around a call that will throw…
…empty seats.
catch the thrown error…
…and print its message.
~
''')
E('js7', '''
class defines a blueprint.
#code is a private field: only code inside the class can read it.
constructor runs on new.
this is the new object.
~
First 3 letters, uppercase, stored privately.
~
A getter: read it like a property (v.code), no ().
Return the private value.
~
A normal method.
Price times seats.
~
~
extends makes VipTicket a child of Ticket.
Its own constructor.
super(...) calls the parent constructor (required before using this).
~
~
new creates the object: price becomes 300.
MIS, 600, and true (a VipTicket is also a Ticket).
''')
E('js8', '''
A helper that returns a Promise which resolves after ms milliseconds.
async functions always return a Promise.
await pauses this function until the promise resolves (without blocking others).
Throwing inside an async function rejects its promise.
The returned value becomes the promise's result.
~
The main flow.
Wait for one result.
Promise.all runs both at the same time and waits for both.
Print the three titles.
try/catch works with await.
This call rejects…
~
…so catch runs.
~
~
Start it.
''')
E('js9', '''
An IIFE: a function that runs immediately and returns an object (like a small module).
An arrow function formatting a price.
Lowercase, trim spaces, replace spaces with dashes.
Return both functions (shorthand for { formatPrice: formatPrice, ... }).
~
Destructuring pulls both functions out (like import { a, b } from "./utils.js").
Two titles, one with spaces.
map calls slugify on each title.
[ 'misal-mission', 'zopun-za' ].
₹199.50.
''')
E('r1', '''
Only for this demo: renderToString turns a component into HTML text.
~
A component is a function whose name starts with a capital letter; props are destructured.
It returns JSX (HTML-like syntax inside JavaScript).
className instead of class.
{ } puts JavaScript values into JSX.
&& renders the <small> only when the condition is true.
~
~
~
~
MovieList receives a movies prop.
An early return for the empty case.
map turns each movie into a <MovieCard>; key helps React track items; {...m} passes title and price.
~
~
Sample data.
Render and print the HTML.
''')
E('r2', '''
useState is a React hook for values that change.
Demo-only import.
~
A component receiving a seats prop.
useState returns [value, setter]; picked starts as ["C4"].
Another piece of state for the name input.
toggle adds or removes a seat…
…using the previous value and building a NEW array (filter or spread), never mutating.
JSX output.
~
A controlled input: value from state, onChange updates state.
One button per seat.
onClick gets a function; () => toggle(s) passes the seat.
~
Text computed from state.
~
~
~
Render and print the initial HTML.
''')
E('r3', '''
useEffect runs code after render (data loading, timers).
Demo-only import.
~
Component with a city prop.
State for the data.
State for loading.
State for an error message.
The effect starts…
…with a flag to ignore stale responses.
Fetch from the API with the city in the URL.
Parse the response as JSON.
Store data unless the effect was cleaned up.
Remember any error.
Stop loading either way.
Cleanup: runs before the next effect or when the component disappears.
[city]: re-run the effect whenever city changes.
Early return while loading.
Early return on error.
Otherwise list the shows.
~
On the server effects do not run, so this prints the loading message.
''')
E('r4', '''
Import useState.
Demo-only import.
~
A custom hook: a function starting with use that calls other hooks.
Its own state.
Returns props ready to spread onto an input.
~
~
The form component.
One field…
…and another, from the same hook.
Submit handler.
preventDefault stops the browser from reloading the page.
Pass the values to the parent.
~
JSX.
onSubmit goes on the form.
{...email} adds value and onChange to the input.
Same for the password.
type="submit" triggers onSubmit.
~
~
~
Render and print.
''')
E('r5', '''
createContext and useContext share data without passing props down every level.
Demo-only import.
~
Create a context (null if no provider is found).
~
A component deep in the tree.
useContext reads the nearest provider's value.
Greet the user or guest.
~
~
A middle component.
It renders Navbar but passes no props: context does the work.
~
~
The root component.
The logged-in user.
Return JSX.
Provider makes value available to everything inside it.
Page and everything inside it (Navbar) can now read the user.
~
~
~
Render and print.
''')
E('r6', '''
useMemo caches a computed value.
Demo-only import.
~
Component with a movies prop.
The search text, starting as "mis".
shown is recomputed…
…as the movies whose name contains the query (case-insensitive)…
…only when movies or query change.
~
JSX.
~
Controlled input for the query.
Show how many matched.
List them with keys.
~
~
~
Render and print.
''')

# ---------------- Node ----------------
E('n1', '''
require loads a module (CommonJS); node: marks a built-in one.
process.argv is [node, script, ...your args]; slice(2) keeps only your args.
First argument, or "guest" if none (?? = use the right side when the left is null/undefined).
process.env holds environment variables (always strings), so convert with Number.
A normal function…
…returning a template literal.
~
Prints Hi Gargey! when run as node app.js Gargey.
Use a built-in module.
module.exports is what other files receive from require.
''')
E('n2', '''
The promise-based file API.
path joins file paths safely on every OS.
os gives the temp folder.
~
async lets us use await inside.
Build the full file path.
writeFile saves text; JSON.stringify(…, null, 2) makes pretty JSON.
readFile with "utf8" gives a string; JSON.parse turns it into an array.
Add a booking in memory.
Save it back.
2 and the file name.
Delete the file (clean up).
~
Run main; catch logs any error instead of crashing.
''')
E('n3', '''
EventEmitter lets objects send named events to listeners.
~
Our class gets on/emit from EventEmitter.
A method…
emit calls every "booked" listener with the seat.
And a second event in one case.
~
~
Create an emitter.
on registers a listener for "booked".
once listens only the first time.
An "error" listener stops the process from crashing on error events.
Emits "booked".
Emits "booked" and "full".
Emit an error: handled by the listener.
listenerCount: how many listeners an event has.
''')
E('n4', '''
Import Express.
Create the app.
In-memory data.
~
app.get registers a handler for GET /movies; req is the request, res the response.
req.query holds ?limit=1 as a string, so convert it.
res.json sends JSON (status 200).
~
:id in the path becomes req.params.id (a string).
Compare as numbers to find the movie.
Not found: return so we do not send a second response.
Found: send it.
~
~
listen(0) picks any free port; the callback runs when the server is ready.
Build the base URL from the actual port.
fetch the list with a query string.
fetch one movie.
An unknown id gives 404.
Stop the server so the program ends.
~
''')
E('n5', '''
Import Express.
Create the app.
express.json() middleware parses JSON bodies into req.body.
In-memory store.
~
Handle POST /bookings.
Destructure the body.
Validate types: integer id and a non-empty array.
400 = the client sent bad data.
~
Build the new record.
Save it.
201 = created, with the new booking as JSON.
~
~
Start on a free port.
The endpoint URL.
A helper that POSTs JSON.
Invalid body.
Valid body.
400 201 and the booking.
Stop the server.
~
''')
E('n6', '''
Import Express.
Create the app.
A Router groups related routes.
~
app.use registers middleware for every request…
…here it logs the method and URL…
…and next() passes control on (without it the request would hang).
~
A route on the router.
A route that throws…
…an error.
~
Mount the router at /api, so routes become /api/ping and /api/boom.
Error middleware has 4 parameters and is registered last.
Turn any error into a JSON 500.
~
~
Start on a free port.
Base URL.
Normal request.
This one fails…
…500 with the message.
Stop the server.
~
''')
E('n7', '''
Import Express.
bcryptjs hashes passwords.
jsonwebtoken creates and checks tokens.
The secret comes from the environment (with a dev fallback).
Create the app.
Parse JSON bodies.
A Map acting as the user table: email → hash.
~
Sign-up route (async because hashing is slow on purpose).
Store only the hash, never the password (10 = cost).
201 with no body.
~
Login route.
Find the stored hash.
Wrong email or wrong password → the same 401 message.
Sign a token with the user's email inside; it expires in 1 hour.
~
Auth middleware.
try because verify throws on a bad token.
Take "Bearer <token>", verify it, and keep the payload on req.
Continue to the route.
~
No or bad token → 401.
~
~
Listing auth before the handler protects the route.
~
Start on a free port.
Base URL.
A helper that POSTs JSON.
Create a user.
Log in and take the token.
Without a token: 401.
With the token in the Authorization header: the user.
Stop the server.
~
''')
E('n8', '''
Pool manages database connections (npm install pg).
Create one pool for the whole app from DATABASE_URL.
~
Read one movie.
$1 is a placeholder; the value comes from the array, so it is safe from SQL injection.
First row or null.
~
Insert a booking.
Start the query call…
…RETURNING * gives back the inserted row (with its new id)…
…values for $1 and $2.
~
Return it.
~
Export the functions.
Show they exist (no database needed for this line).
Close the pool so the program can exit.
''')
E('n9', '''
Stream classes.
pipeline connects streams and handles errors and cleanup.
~
A Buffer holds raw bytes.
6 bytes, base64 text, and ₹ takes 3 bytes in UTF-8.
A Transform stream changes data as it flows through.
transform is called for each chunk…
…cb(error, output) passes the changed chunk on.
~
~
Collect the results here.
An async IIFE so we can await.
Wait for the pipeline to finish:
the source (a stream from an array),
the transform,
and the destination, an async generator that reads every chunk.
~
MISAL PAV.
~
''')
E('n10', '''
Record the order things run in.
A timer callback (timers phase).
A check-phase callback.
nextTick runs right after the current code.
Promise callbacks run after nextTick.
Synchronous code runs first of all.
Wait a bit, then print the order.
The first three are always sync → nextTick → promise.
timeout vs immediate order can vary in the main module, so we sort them.
~
~
~
''')
E('n11', '''
execFile runs a program directly (no shell, so it is safe with input).
promisify turns a callback API into one that returns a Promise.
Now run(...) returns a promise.
~
An async IIFE.
Run "node -e ..." and take what it printed.
child said 42.
A child that exits with code 3…
…rejects the promise…
~
…so catch runs.
~
~
''')
E('n12', '''
Pretend environment variables (they are always strings).
A function that builds the config.
Read PORT with a default, as a number.
Validate it.
A secret is required.
Object.freeze makes the config read-only.
Shorthand for port: port.
~
"true" (text) → true (boolean).
~
~
Load it.
4000 true true.
An empty source throws: we print the message.
''')
E('n13', '''
Import Express.
Create the app.
Remember request times per client IP.
~
A function that builds middleware with settings (a middleware factory).
Return the middleware itself.
Now in milliseconds.
Keep only this client's requests from inside the time window.
Too many → 429 Too Many Requests.
Record this request.
Save the updated list.
Let the request continue.
~
~
Use it only on this route: 2 requests per minute.
~
Start on a free port.
The URL.
Collect status codes.
Three requests in a row.
200, 200, 429.
Stop the server.
~
''')
E('n14', '''
A cache where entries expire.
constructor runs on new.
How long entries live.
A Map holds the entries.
~
set stores a value…
…with its expiry time.
~
get looks up a value…
Find the entry.
Missing → undefined.
Expired?
Remove it…
…and report a miss.
~
Fresh → return the value.
~
~
Entries live 30 ms.
Store a value.
Immediately: a hit.
After 50 ms: expired, undefined.
''')
E('n15', '''
Node's built-in HTTP module.
createServer takes a handler for every request.
writeHead sets the status and headers.
end sends the body and finishes the response.
~
A shutdown function.
Log the signal.
server.close stops new connections and calls back when open ones finish.
~
Gentle exit code (no forced exit).
~
~
Run shutdown once when the process gets SIGTERM (e.g. from Docker or Kubernetes).
Listen on a free port.
Make one request…
…and print the JSON.
Simulate the SIGTERM signal.
~
''')

# ---------------- Java ----------------
E('jv1', '''
All Java code lives in a class; this file must be named Main.java.
main is where the program starts. static: no object needed. void: returns nothing.
String (capital S) holds text in double quotes. Every statement ends with ;.
int holds whole numbers.
Another int: the number of seats.
double holds decimals.
int × int = int: 600.
The total is a double: 708.0.
println prints a line; + joins strings and numbers.
printf formats: %.2f = 2 decimals, %n = new line.
7 / 2 is 3 (integer division); 7 / 2.0 is 3.5.
Closes main.
Closes the class.
''')
E('jv2', '''
The class.
main.
An array literal of ints.
Enhanced for loop: age takes each value.
Declare kind; it is assigned below.
if with a single statement.
else if.
Ternary: condition ? value1 : value2.
Print.
Closes the loop.
A text value.
A switch expression returns a value.
case with two labels and an arrow: no break needed.
default covers everything else.
The switch expression ends with };.
Print the price.
~
~
''')
E('jv3', '''
Import the Arrays helper class.
~
The class.
main.
A 2D array: 3 rows × 5 columns, all false at first.
Mark row 1, seat 2 as booked.
And seat 3.
A counter.
Outer loop over rows; .length is the number of rows.
Inner loop over the columns of this row.
If booked, add one.
~
~
An int array.
Sorts the array in place.
Total seats = rows × columns.
Arrays.toString prints [150, 180, 200].
~
~
''')
E('jv4', '''
The class.
main.
Messy input.
trim() removes outer spaces; split(",") gives a String array.
The first part.
Integer.parseInt turns "200" into the int 200.
StringBuilder builds text efficiently.
Loop over each word of the title.
charAt(0) is the first letter; append adds it.
~
append returns the builder, so calls can be chained.
MISAL MISSION MM-200.
Compare text ignoring case (never use == for Strings).
~
~
''')
E('jv5', '''
The class.
A method with one parameter…
…that calls the two-parameter version with a default tax (Java has no default parameters).
~
~
Overloading: same name, different parameters.
Return price plus tax.
~
~
A method returning a boolean.
|| means OR; equals compares String contents.
~
~
main.
236.0.
210.0.
true false.
~
~
''')
E('jv6', '''
The class.
A nested class (in real projects it would be its own file).
private: only this class can touch it; final: set once.
A normal private field.
~
The constructor: same name as the class, no return type.
this.movie is the field; movie is the parameter.
Store seats.
~
~
A getter: the safe way to read a private field.
~
A method that changes state.
~
@Override asks the compiler to check that we really override a parent method.
toString decides what printing the object shows.
Return the text.
~
~
~
main.
new creates an object and runs the constructor.
3 seats now.
Prints Zopun Za x3 (3).
~
~
''')
E('jv7', '''
Import List.
~
The class.
An interface is a contract: what a type can do.
Every Payable must have amount().
~
~
A record is a compact data class; it implements the interface.
It provides amount(); interface methods must be public.
~
~
Another implementation with different pricing.
1.5× plus 50.
~
~
main.
One list holding both types as Payable.
A running total.
Loop over them as Payable…
…each object runs its own amount() (polymorphism).
~
Total 500.0.
~
~
''')
E('jv8', '''
java.util.* imports the collection classes.
~
The class.
main.
List is the interface; ArrayList is the resizable implementation; <> infers the type.
add appends.
~
A duplicate.
TreeMap keeps keys sorted.
For each booking…
…getOrDefault returns 0 for a new key; put stores count + 1.
~
A HashSet keeps only unique values.
entrySet gives key/value pairs.
getKey and getValue.
~
size() of the list and the set.
~
~
''')
E('jv9', '''
The class.
A method that validates input.
parseInt throws NumberFormatException for "abc".
throw our own unchecked exception for bad values.
Return the good value.
~
~
main.
Loop over three test inputs.
try: code that may throw.
Prints ok 2 for the valid input.
Catch the most specific exception first.
~
A more general one (NumberFormatException is a subclass of it).
getMessage() gives the text we threw.
finally always runs.
~
~
~
~
~
''')
E('jv10', '''
Collections.
Streams and collectors.
~
The class.
A record: fields, constructor, accessors (title()) and toString in one line.
~
main.
List.of makes an immutable list…
…of three movies…
~
~
Start a stream to find Action titles:
filter keeps items where the lambda is true;
map turns Movie into its title (a method reference);
toList collects the results.
mapToInt + sum adds the prices: 620.
Group by genre…
…into a sorted map, counting each group.
Print everything.
~
~
''')
E('jv11', '''
Collections.
~
The class.
A record for a show.
~
main.
A mutable ArrayList copied from List.of (List.of itself cannot be sorted).
~
~
~
Sort by price, then by title for ties.
The two cheapest.
Sort by rating, highest first.
Best: Zopun Za.
~
~
''')
E('jv12', '''
Collections and Optional.
~
The class.
An enum: a fixed set of named values.
A record using the enum.
~
A method returning Optional: "maybe a Movie".
findFirst returns an Optional.
~
~
main.
Two movies.
map works on the value if present; orElse gives a fallback.
Switch over the enum (no need to write Genre.ACTION).
~
~
~
~
not found 🤣.
~
~
''')
E('jv13', '''
The class.
abstract: cannot be created directly, only extended.
protected: visible to subclasses.
Constructor.
An abstract method has no body; subclasses must write it.
A normal method using price() (which version runs depends on the object).
~
~
A subclass.
super(180) calls the parent constructor.
Implement price().
~
~
Another subclass.
~
@Override checks that we really override.
Double the base.
~
~
main.
An array of the parent type holding both kinds.
Each prints with its own price.
~
~
''')
E('jv14', '''
NIO.2 file classes.
List.
~
The class.
throws Exception: file methods can throw checked exceptions.
Create a temporary file.
Write a string with three lines (\\n is a line break).
Read every line into a List.
Stream the lines and count those ending with "Misal Mission".
3 bookings, 2 for Misal Mission.
Delete the file.
~
~
''')
E('jv15', '''
Executors and Future.
A thread-safe counter class.
~
The class.
main.
AtomicInteger: increments are safe across threads.
try-with-resources closes the executor, which waits for all tasks.
Submit 500 tasks…
…each on its own virtual thread…
~
~
A single-thread executor running a task that returns a value: a Future.
get() waits for the result: Sold 500, answer 42.
Exit (this executor's thread would keep the program alive).
~
~
''')

# ---------------- SQL ----------------
E('sq1', '''
SELECT lists what to show; || joins text; AS names the column.
Arithmetic on a column: yearly pay.
FROM says which table.
WHERE filters rows; NULL is tested with IS NULL / IS NOT NULL.
ORDER BY … DESC sorts from highest.
Top 3, and WITH TIES adds anyone tied with the 3rd.
''')
E('sq2', '''
Columns to show.
The table.
BETWEEN includes both ends.
IN matches any value in the list.
LIKE pattern: _ is one character, % is anything: second letter a.
Sort by salary, then name for ties.
''')
E('sq3', '''
INITCAP capitalises the first letter of each word.
SUBSTR(text, start, length): first 3 letters, then UPPER.
TO_CHAR formats a date with a format model.
MONTHS_BETWEEN today and hiring, ÷ 12, rounded = years.
NVL replaces NULL with 0.
The table.
Oldest hires first.
''')
E('sq4', '''
Start the SELECT.
CASE checks conditions top to bottom…
…the first true one wins…
…ELSE for the rest, END closes it.
DECODE: compare with each value in pairs, last argument is the default.
NVL2: second argument if not NULL, third if NULL.
The table.
''')
E('sq5', '''
department_id can be shown because we group by it.
COUNT(*) counts rows in each group.
AVG ignores NULLs; ROUND to whole numbers.
Highest salary in the group.
The table.
WHERE filters rows before grouping.
One result row per department.
HAVING filters groups after grouping (it can use COUNT).
Sort groups by the average, highest first.
''')
E('sq6', '''
Columns from both tables, prefixed by alias.
employees with alias e.
JOIN combines rows with departments (alias d)…
…where this condition is true.
Filter on a joined column.
Sort.
''')
E('sq7', '''
NVL shows a label instead of NULL.
Start from employees.
LEFT JOIN keeps every employee even without a match.
The join condition.
Sort by name.
Second query: departments with nobody.
Start from departments.
LEFT JOIN keeps every department.
No matching employee = NULL employee_id.
''')
E('sq8', '''
w is the worker…
…m is the manager (the same table again).
Difference between their salaries.
First copy of the table.
Second copy: a self join.
Link each worker to their manager.
Sort.
''')
E('sq9', '''
Outer query.
Alias e so the subquery can refer to the outer row.
Compare each salary with a subquery result: the average…
…over employees…
…of THEIR department (a correlated subquery).
Sort.
Second query.
A subquery returning several ids needs IN.
''')
E('sq10', '''
Department ids…
MINUS keeps rows from the first query not in the second: 40.
…minus ids used by employees.
Department ids…
INTERSECT keeps rows found in both.
…that also appear in employees.
Locations…
UNION combines both lists without duplicates (column types must match).
…plus job ids.
One ORDER BY at the very end; 1 means first column.
''')
E('sq11', '''
Normal columns.
DENSE_RANK numbers by salary with no gaps after ties.
PARTITION BY restarts the numbering for each department.
A running total in hiring order.
The table.
Sort by the overall rank.
''')
E('sq12', '''
Outer query.
Read from an inline view (a subquery in FROM).
Rank salaries inside each department.
From employees.
Skip people without a department.
Name the inline view.
Keep rank 2 = second highest.
Sort.
''')
E('sq13', '''
INSERT INTO table (columns)…
…VALUES in the same order.
UPDATE changes existing rows…
…SET col = expression…
…only for department 30.
A savepoint: a bookmark inside the transaction.
MERGE: update if the row exists, insert if not.
USING gives the source rows (here one row from dual).
ON matches source to target.
Matched → update the salary.
Undo only the work after the savepoint.
COMMIT makes the remaining changes permanent.
''')
E('sq14', '''
CREATE TABLE name (columns…).
A named PRIMARY KEY: unique and not null.
A FOREIGN KEY; ON DELETE CASCADE deletes bookings when the employee is deleted.
DEFAULT, NOT NULL and CHECK on one column.
UNIQUE: no two bookings with the same code.
Defaults to the current timestamp.
~
An index speeds up lookups by employee_id.
A sequence generates numbers: use bk_seq.NEXTVAL.
''')
E('sq15', '''
A view is a saved query you can SELECT from.
The columns it shows…
…from employees…
…only department 30.
WITH CHECK OPTION blocks inserts/updates that would leave department 30.
A role groups privileges.
Object privilege: SELECT on the view.
Give the role to a user.
The data dictionary lists your views (names are stored in UPPERCASE).
''')
