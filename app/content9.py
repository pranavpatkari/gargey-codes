"""Gargey Codes: real work-style tasks, 15 per path.
Each task gives a situation, the existing code (with a ✍ spot), and a plain request such as
"add a phone column" or "add a hook for this data". The learner writes the code; it is checked
with requirement rules (each with its own feedback message), not by exact text.
Rules are matched against compact(answer): straight quotes, ' turned into ", whitespace collapsed,
and no spaces around ( ) [ ] { } , ; = + - * / < > : ! ? & | .
verify6.py runs every model answer inside its code, checks every rule accepts the model answer
and the listed alternatives, and rejects the listed wrong answers."""
import re


def compact(s):
    s = s.replace('\u2018', "'").replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').replace("'", '"')
    s = re.sub(r'\s+', ' ', s).strip()
    return re.sub(r'\s*([()\[\]{},;=+\-*/<>:!?&|.])\s*', r'\1', s)


def T(id, title, context, code, task, sol, checks, why, alts=(), wrong=(), lang='py'):
    """code: existing code; the line '@@' (with indentation) marks where the answer goes.
    checks: [(regex, message)] all must match compact(answer), case-insensitive."""
    return {'id': id, 'title': title, 'context': context, 'code': code, 'task': task, 'sol': sol,
            'checks': [{'re': r, 'msg': m} for r, m in checks], 'why': why, 'alts': list(alts), 'wrong': list(wrong), 'lang': lang}


PY = [
T('tp1', 'Revenue for the day', 'You are building a small shop dashboard. The orders for today are already loaded as a list of dicts.',
'''orders = [
    {"item": "Misal pav", "price": 80, "qty": 3},
    {"item": "Chai", "price": 20, "qty": 10},
    {"item": "Vada pav", "price": 25, "qty": 20},
]
@@
print("Total:", total)''',
'Store the total revenue of all orders (price × qty for each order, added up) in a variable called total, in one line.',
'total = sum(o["price"] * o["qty"] for o in orders)',
[(r'^total=', 'Store the result in a variable named total.'), (r'sum\(', 'Use sum() to add the values up.'),
 (r'\["price"\]\*\w+\["qty"\]|\["qty"\]\*\w+\["price"\]', 'Multiply each order\'s "price" by its "qty".'), (r'for \w+ in orders', 'Loop over orders inside sum(): for o in orders.')],
'sum() with a generator expression walks the list once and adds price × qty for every order: 240 + 200 + 500 = 940.',
alts=['total = sum(order["qty"] * order["price"] for order in orders)'], wrong=['total = sum(orders)', 'total = len(orders)']),
T('tp2', 'Emails of active users', 'The marketing team wants to email only active users.',
'''users = [
    {"name": "Gargey", "email": "g@dhoomby.in", "active": True},
    {"name": "Raju", "email": "raju@dhoomby.in", "active": False},
    {"name": "Izumi", "email": "izumi@dhoomby.in", "active": True},
]
@@
print(emails)''',
'Make a list called emails with the email of every user whose "active" is True. Use a list comprehension.',
'emails = [u["email"] for u in users if u["active"]]',
[(r'^emails=\[', 'Create emails with a list comprehension [ ... ].'), (r'\w+\["email"\]for ', 'The value to keep is each user\'s "email".'),
 (r'for \w+ in users', 'Loop with for u in users.'), (r'if \w+\["active"\](==True)?\]$', 'Keep only users where u["active"] is True (add an if at the end).')],
'A list comprehension is [value for item in list if condition]. Result: [\'g@dhoomby.in\', \'izumi@dhoomby.in\'].',
alts=['emails = [user["email"] for user in users if user["active"] == True]'], wrong=['emails = [u["email"] for u in users]']),
T('tp3', 'Add a phone number to Customer', 'Customers can now give a phone number, but it is optional: old code creates customers without one.',
'''class Customer:
    @@

    def card(self):
        return f"{self.name} <{self.email}> {self.phone or 'no phone'}"

print(Customer("Gargey", "g@dhoomby.in").card())
print(Customer("Izumi", "i@dhoomby.in", "9876543210").card())''',
'Write the __init__ method (2–4 lines) that takes name, email and an optional phone (default None) and stores all three on the object.',
'def __init__(self, name, email, phone=None):\n    self.name = name\n    self.email = email\n    self.phone = phone',
[(r'def __init__\(self,name,email,phone=None\):', 'Signature: def __init__(self, name, email, phone=None):'), (r'self\.name=name', 'Store name: self.name = name'),
 (r'self\.email=email', 'Store email: self.email = email'), (r'self\.phone=phone', 'Store phone: self.phone = phone')],
'phone=None makes the argument optional, so Customer("Gargey", "g@…") still works. Every value is saved on self so card() can read it.',
wrong=['def __init__(self, name, email, phone):\n    self.phone = phone']),
T('tp4', 'Orders per city', 'Your manager asks how many orders came from each city. Counter is already imported.',
'''from collections import Counter
orders = [{"id": 1, "city": "Pune"}, {"id": 2, "city": "Mumbai"}, {"id": 3, "city": "Pune"}]
@@
print(per_city["Pune"], per_city["Mumbai"])''',
'Create per_city: a Counter of the "city" of every order, in one line.',
'per_city = Counter(o["city"] for o in orders)',
[(r'^per_city=Counter\(', 'Build per_city with Counter( ... ).'), (r'\["city"\]', 'Count each order\'s "city".'), (r'for \w+ in orders', 'Go through every order: for o in orders.')],
'Counter counts how many times each value appears: Pune 2, Mumbai 1.',
alts=['per_city = Counter([order["city"] for order in orders])'], wrong=['per_city = Counter(orders)']),
T('tp5', 'Most expensive first', 'The product page must list the most expensive products first.',
'''products = [{"name": "Tea", "price": 20}, {"name": "Thali", "price": 180}, {"name": "Samosa", "price": 15}]
@@
print([p["name"] for p in products])''',
'Sort products in place by "price", highest first.',
'products.sort(key=lambda p: p["price"], reverse=True)',
[(r'products\.sort\(|products=sorted\(products', 'Sort the products list (products.sort(...) or products = sorted(products, ...)).'), (r'key=lambda \w+:\w+\["price"\]', 'Sort by price: key=lambda p: p["price"]'), (r'reverse=true', 'Highest first: reverse=True')],
'key tells sort what to compare; reverse=True flips the order. Result: Thali, Tea, Samosa.',
alts=['products = sorted(products, key=lambda x: x["price"], reverse=True)'], wrong=['products.sort(reverse=True)', 'products.sort(key=lambda p: p["price"])']),
T('tp6', 'Load settings from a JSON file', 'Settings live in settings.json (the test below creates it). json is imported.',
'''import json
with open("settings.json", "w") as f:
    f.write('{"theme": "dark", "currency": "INR"}')
@@
print(settings["currency"])''',
'Open settings.json with a with block and load it into a dict called settings (2 lines).',
'with open("settings.json") as f:\n    settings = json.load(f)',
[(r'with open\("settings\.json"(,"r")?\)as \w+:', 'Open the file with: with open("settings.json") as f:'), (r'settings=json\.load\(\w+\)', 'Read it with settings = json.load(f)')],
'with closes the file automatically; json.load reads JSON from a file object (json.loads is for strings).',
wrong=['settings = json.loads("settings.json")']),
T('tp7', 'Price list with a fallback', 'Some menu items have no price yet. The bill must use 0 for those instead of crashing.',
'''prices = {"chai": 20, "samosa": 15}
for item in ["chai", "misal", "samosa"]:
    @@
    print(item, price)''',
'Set price for the current item, using 0 when the item is missing from prices. One line, no if.',
'price = prices.get(item, 0)',
[(r'^price=prices\.get\(item,0\)$', 'Use prices.get(item, 0): it returns 0 when the key is missing.')],
'dict.get(key, default) never raises KeyError; prices[item] would crash on "misal".',
wrong=['price = prices[item]']),
T('tp8', 'Reject bad emails', 'The signup form sends an email string. Anything without @ must be rejected.',
'''def register(email):
    @@
    return f"registered {email}"

print(register("g@dhoomby.in"))
try:
    register("gargey")
except ValueError as e:
    print("error:", e)''',
'If email has no "@" in it, raise a ValueError with the message "invalid email" (one line).',
'if "@" not in email: raise ValueError("invalid email")',
[(r'if "@" ?not in email:', 'Check with: if "@" not in email:'), (r'raise ValueError\("invalid email"\)', 'Then raise ValueError("invalid email")')],
'not in checks that a substring is missing; raise stops the function and hands the error to the caller.',
alts=['if "@" not in email:\n        raise ValueError("invalid email")'], wrong=['if "@" in email: raise ValueError("invalid email")']),
T('tp9', 'FastAPI: get one user', 'Your FastAPI app already has an in-memory users dict. The frontend needs GET /users/{user_id}.',
'''from fastapi import FastAPI
from fastapi.testclient import TestClient
app = FastAPI()
users = {1: {"name": "Gargey"}, 2: {"name": "Izumi"}}

@@

print(TestClient(app).get("/users/2").json())''',
'Add the endpoint: decorator for GET /users/{user_id}, a function that takes user_id as an int, returning users[user_id] (3 lines).',
'@app.get("/users/{user_id}")\ndef get_user(user_id: int):\n    return users[user_id]',
[(r'@app\.get\("/users/\{user_id\}"\)', 'Decorator: @app.get("/users/{user_id}")'), (r'def \w+\(user_id:int\):', 'The function takes user_id: int'), (r'return users\[user_id\]', 'Return users[user_id]')],
'{user_id} in the path becomes the function argument; the int type hint makes FastAPI convert and validate it.',
wrong=['@app.post("/users/{user_id}")\ndef get_user(user_id: int):\n    return users[user_id]']),
T('tp10', 'FastAPI: 404 for unknown users', 'Calling /users/99 crashes with a KeyError (500). It should answer 404 instead.',
'''from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
app = FastAPI()
users = {1: {"name": "Gargey"}}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    @@
    return users[user_id]

print(TestClient(app).get("/users/99").status_code)''',
'Before the return, if user_id is not in users, raise HTTPException with status 404 and detail "User not found".',
'if user_id not in users: raise HTTPException(status_code=404, detail="User not found")',
[(r'if user_id not in users:', 'Check: if user_id not in users:'), (r'raise HTTPException\(', 'raise HTTPException(...)'), (r'status_code=404', 'Use status_code=404'), (r'detail="user not found"', 'Add detail="User not found"')],
'Raising HTTPException makes FastAPI send that status code with {"detail": ...} as JSON.',
alts=['if user_id not in users:\n        raise HTTPException(detail="User not found", status_code=404)']),
T('tp11', 'Optional phone in the request body', 'The signup API body is a Pydantic model. Phone must be optional.',
'''from pydantic import BaseModel

class Signup(BaseModel):
    name: str
    email: str
    @@

print(Signup(name="Gargey", email="g@x.in").phone, Signup(name="Izumi", email="i@x.in", phone="9876543210").phone)''',
'Add a phone field that is a string or None, defaulting to None.',
'phone: str | None = None',
[(r'^phone:', 'Name the field phone.'), (r'(str\|none|none\|str|optional\[str\])', 'Type it as str | None (or Optional[str]).'), (r'=none$', 'Give it the default = None')],
'A default makes the field optional in the JSON body; str | None allows null.',
alts=['phone: Optional[str] = None'], wrong=['phone: str']),
T('tp12', 'SQLite: add a phone column', 'The users table already exists in production. You cannot recreate it; you must change it.',
'''import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
@@
db.execute("INSERT INTO users (name, phone) VALUES (?, ?)", ("Gargey", "9876543210"))
print(db.execute("SELECT name, phone FROM users").fetchall())''',
'Run the SQL that adds a phone column of type TEXT to users (one db.execute line).',
'db.execute("ALTER TABLE users ADD COLUMN phone TEXT")',
[(r'db\.execute\(', 'Run it with db.execute("...")'), (r'alter table users add (column )?phone', 'SQL: ALTER TABLE users ADD COLUMN phone'), (r'phone text', 'Type: TEXT')],
'ALTER TABLE changes an existing table without losing its rows.',
wrong=['db.execute("CREATE TABLE users (phone TEXT)")']),
T('tp13', 'SQLite: users in one city (safely)', 'The city comes from a search box, so it must never be pasted into the SQL text.',
'''import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, city TEXT)")
db.executemany("INSERT INTO users VALUES (?, ?)", [("Gargey", "Pune"), ("Raju", "Mumbai"), ("Izumi", "Pune")])
city = "Pune"
@@
print(rows)''',
'Store in rows all names of users in city, using a ? placeholder and fetchall().',
'rows = db.execute("SELECT name FROM users WHERE city = ?", (city,)).fetchall()',
[(r'^rows=db\.execute\(', 'rows = db.execute(...)'), (r'select name from users where city=\?', 'SQL: SELECT name FROM users WHERE city = ?'), (r'\(city,\)|\[city\]', 'Pass the value separately: (city,)'), (r'\.fetchall\(\)$', 'Finish with .fetchall()')],
'The ? placeholder keeps user input out of the SQL text, which prevents SQL injection. (city,) is a one-item tuple.',
wrong=['rows = db.execute(f"SELECT name FROM users WHERE city = {city}").fetchall()']),
T('tp14', 'Make a slow function fast', 'fib(35) takes seconds because it recomputes the same values again and again.',
'''from functools import lru_cache

@@
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))''',
'Add the decorator that caches fib\'s results.',
'@lru_cache(maxsize=None)',
[(r'^@(functools\.)?(lru_cache|cache)', 'Use @lru_cache (or @cache) on the line above def.')],
'lru_cache remembers results by argument, turning exponential time into linear.',
alts=['@lru_cache'], wrong=['@staticmethod']),
T('tp15', 'Read the API key from the environment', 'Secrets must not be hard-coded. Locally there may be no key, so use "dev-key" then.',
'''import os
@@
print(api_key)''',
'Store in api_key the environment variable API_KEY, or "dev-key" if it is not set.',
'api_key = os.environ.get("API_KEY", "dev-key")',
[(r'^api_key=', 'Store it in api_key'), (r'os\.(environ\.get|getenv)\("API_KEY","dev-key"\)', 'Use os.environ.get("API_KEY", "dev-key") (or os.getenv)')],
'os.environ.get returns the default instead of raising KeyError when the variable is missing.',
alts=['api_key = os.getenv("API_KEY", "dev-key")'], wrong=['api_key = os.environ["API_KEY"]']),
]

JS = [
T('tj1', 'Cart total', 'A shopping cart in the browser holds items with price and qty.',
'''const cart = [
  { name: "Misal pav", price: 80, qty: 2 },
  { name: "Chai", price: 20, qty: 3 },
];
@@
console.log(total);''',
'Store in total the sum of price × qty for every item, using reduce (start at 0).',
'const total = cart.reduce((sum, item) => sum + item.price * item.qty, 0);',
[(r'(const|let) total=cart\.reduce\(', 'const total = cart.reduce(...)'), (r'\.price\*\w+\.qty|\.qty\*\w+\.price', 'Multiply item.price by item.qty'), (r',0\);?$', 'Start the sum at 0: reduce(..., 0)')],
'reduce carries a running sum through the array: 160 + 60 = 220.',
lang='js', alts=['let total = cart.reduce((acc, i) => acc + i.qty * i.price, 0)'], wrong=['const total = cart.length;']),
T('tj2', 'Names of active users', 'Show only active users in a sidebar.',
'''const users = [
  { name: "Gargey", active: true },
  { name: "Raju", active: false },
  { name: "Izumi", active: true },
];
@@
console.log(names.join(", "));''',
'Make names: the names of active users, using filter then map.',
'const names = users.filter(u => u.active).map(u => u.name);',
[(r'(const|let) names=users\.filter\(', 'Start with users.filter(...)'), (r'\.active', 'Keep users where u.active is true'), (r'\.map\(\(?\w+\)?=>\w+\.name\)', 'Then .map(u => u.name)')],
'filter keeps matching items; map transforms each one. Gargey, Izumi.',
lang='js', wrong=['const names = users.map(u => u.name);']),
T('tj3', 'Show the phone with the country code', 'Phone numbers are stored as 10 digits; the UI must show +91-XXXXXXXXXX.',
'''const phone = "9876543210";
@@
console.log(pretty);''',
'Create pretty using a template literal so it looks like +91-9876543210.',
'const pretty = `+91-${phone}`;',
[(r'(const|let) pretty=', 'Store it in pretty'), (r'`\+91-\$\{phone\}`', 'Use a template literal: `+91-${phone}`')],
'Backticks allow ${…} to insert a value into text.',
lang='js', wrong=['const pretty = "+91-" + "phone";']),
T('tj4', 'Load users from the API', 'Inside an async function you must load users from GET /api/users (fetch is mocked in this example).',
'''globalThis.fetch = async (url) => ({ json: async () => [{ id: 1, name: "Gargey" }], url });
async function loadUsers() {
  @@
  return users;
}
loadUsers().then(u => console.log(u[0].name));''',
'Two lines: await fetch("/api/users") into res, then await res.json() into users.',
'const res = await fetch("/api/users");\nconst users = await res.json();',
[(r'(const|let) (\w+)=await fetch\("/api/users"\)', 'const res = await fetch("/api/users");'), (r'(const|let) users=await \w+\.json\(\)', 'const users = await res.json();')],
'fetch returns a Promise of a Response; .json() returns another Promise with the parsed data, so both need await.',
lang='js', wrong=['const users = fetch("/api/users");']),
T('tj5', 'Count users per city', 'You are building a "users by city" chart.',
'''const users = [{ city: "Pune" }, { city: "Mumbai" }, { city: "Pune" }];
const counts = {};
for (const u of users) {
  @@
}
console.log(counts);''',
'Inside the loop, add 1 to counts[u.city], treating a missing count as 0 (one line).',
'counts[u.city] = (counts[u.city] || 0) + 1;',
[(r'counts\[u\.city\]=\(counts\[u\.city\](\|\||\?\?)0\)\+1', 'counts[u.city] = (counts[u.city] || 0) + 1')],
'counts[u.city] is undefined the first time; || 0 turns that into 0 before adding 1.',
lang='js', alts=['counts[u.city] = (counts[u.city] ?? 0) + 1'], wrong=['counts[u.city]++;']),
T('tj6', 'Update a user without mutating', 'In React state you must never change an object in place. The user just added a phone.',
'''const user = { name: "Gargey", email: "g@dhoomby.in" };
@@
console.log(user.phone, updated.phone, updated.name);''',
'Create updated: a copy of user with phone "9876543210" added. Use spread.',
'const updated = { ...user, phone: "9876543210" };',
[(r'(const|let) updated=\{\.\.\.user,', 'Copy with { ...user, ... }'), (r'phone:"9876543210"\}', 'Add phone: "9876543210"')],
'Spread copies every property into a new object; user itself is unchanged (undefined phone).',
lang='js', wrong=['user.phone = "9876543210"; const updated = user;']),
T('tr1', 'Add a state hook for this data', 'A to-do component must remember its list. It starts with one item: "Buy milk".',
'''import { useState } from "react";
import { renderToString } from "react-dom/server";

function Todos() {
  @@
  return <ul>{todos.map(t => <li key={t}>{t}</li>)}</ul>;
}
console.log(renderToString(<Todos />));''',
'Add the state hook: todos and setTodos, starting as ["Buy milk"].',
'const [todos, setTodos] = useState(["Buy milk"]);',
[(r'(const|let) ?\[todos,setTodos\]=useState\(', 'const [todos, setTodos] = useState(...)'), (r'useState\(\["Buy milk"\]\)', 'Initial value: ["Buy milk"]')],
'useState returns the current value and a setter; calling the setter re-renders the component.',
lang='react', wrong=['let todos = ["Buy milk"];']),
T('tr2', 'Load data when the page opens', 'The Users component must fetch /api/users once when it first appears and store the result with setUsers.',
'''import { useState, useEffect } from "react";
import { renderToString } from "react-dom/server";

function Users() {
  const [users, setUsers] = useState([]);
  @@
  return <p>{users.length} users</p>;
}
console.log(renderToString(<Users />));''',
'Add a useEffect that fetches "/api/users", parses JSON, calls setUsers, and runs only once (empty dependency array).',
'useEffect(() => {\n  fetch("/api/users").then(r => r.json()).then(setUsers);\n}, []);',
[(r'useEffect\(\(\)=>\{?', 'Start with useEffect(() => { ... })'), (r'fetch\("/api/users"\)', 'Call fetch("/api/users")'), (r'\.json\(\)', 'Parse the response with .json()'), (r'setUsers', 'Save the data with setUsers'), (r'\},?\[\]\);?$|\),\[\]\);?$', 'End with an empty dependency array: }, []);')],
'An effect with [] runs once after the first render: the right place for loading data.',
lang='react', alts=['useEffect(() => {\n  async function load() {\n    const res = await fetch("/api/users");\n    setUsers(await res.json());\n  }\n  load();\n}, []);'], wrong=['useEffect(() => {\n  fetch("/api/users").then(r => r.json()).then(setUsers);\n});']),
T('tr3', 'Render this data as a list', 'The API returned this users array. Show each name in a list item.',
'''import { renderToString } from "react-dom/server";
const users = [{ id: 1, name: "Gargey" }, { id: 2, name: "Izumi" }];

function UserList() {
  return (
    @@
  );
}
console.log(renderToString(<UserList />));''',
'Return a <ul> with one <li> per user showing u.name, with key={u.id}.',
'<ul>{users.map(u => <li key={u.id}>{u.name}</li>)}</ul>',
[(r'<ul>\{users\.map\(', 'Inside <ul>, use {users.map(...)}'), (r'<li key=\{\w+\.id\}>', 'Each <li> needs key={u.id}'), (r'\{\w+\.name\}</li>', 'Show {u.name} inside the <li>')],
'map turns each object into an element; key lets React track items between renders.',
lang='react', wrong=['<ul>{users.map(u => <li>{u.name}</li>)}</ul>']),
T('tr4', 'Add a phone input', 'The profile form needs a phone field. The phone state already exists.',
'''import { useState } from "react";
import { renderToString } from "react-dom/server";

function Profile() {
  const [phone, setPhone] = useState("98765");
  return (
    <form>
      @@
    </form>
  );
}
console.log(renderToString(<Profile />));''',
'Add a controlled <input> whose value is phone and whose onChange calls setPhone with e.target.value.',
'<input value={phone} onChange={e => setPhone(e.target.value)} />',
[(r'<input ', 'Write an <input ... />'), (r'value=\{phone\}', 'value={phone}'), (r'onChange=\{\(?\w+\)?=>setPhone\(\w+\.target\.value\)\}', 'onChange={e => setPhone(e.target.value)}')],
'A controlled input shows the state value and updates it on every keystroke.',
lang='react', alts=['<input type="tel" onChange={(event) => setPhone(event.target.value)} value={phone} />'], wrong=['<input value={phone} />']),
T('tr5', 'Remember a setting in localStorage', 'Your useLocalStorage hook must start with the saved value, or the initial value if nothing is saved. Reading localStorage on every render is wasteful, so use a function.',
'''import { useState } from "react";
globalThis.localStorage = { getItem: () => null, setItem() {} };
function useLocalStorage(key, initial) {
  @@
  return [value, setValue];
}
function App() { const [theme] = useLocalStorage("theme", "dark"); return theme; }
import { renderToString } from "react-dom/server";
console.log(renderToString(<App />));''',
'Write the useState line: value and setValue, initialised lazily with () => localStorage.getItem(key) ?? initial.',
'const [value, setValue] = useState(() => localStorage.getItem(key) ?? initial);',
[(r'(const|let) ?\[value,setValue\]=useState\(', 'const [value, setValue] = useState(...)'), (r'useState\(\(\)=>', 'Pass a function: useState(() => ...)'), (r'localStorage\.getItem\(key\)', 'Read localStorage.getItem(key)'), (r'(\?\?|\|\|)initial', 'Fall back to initial with ?? initial')],
'A function passed to useState runs only on the first render (lazy initialisation).',
lang='react'),
T('tr6', 'Empty state message', 'When a search finds nothing, users see a blank screen. Show "No results" instead.',
'''import { renderToString } from "react-dom/server";
function Results({ items }) {
  return (
    <div>
      @@
      {items.map(i => <p key={i}>{i}</p>)}
    </div>
  );
}
console.log(renderToString(<Results items={[]} />));''',
'Show <p>No results</p> only when items is empty, using && in JSX.',
'{items.length === 0 && <p>No results</p>}',
[(r'^\{(items\.length(===0|==0|<1)|!items\.length)&&', 'Condition: items.length === 0 &&'), (r'<p>No results</p>\}$', 'Then <p>No results</p> inside the braces')],
'Use items.length === 0 &&, not items.length &&, because 0 itself would be rendered.',
lang='react', alts=['{!items.length && <p>No results</p>}'], wrong=['{items.length && <p>No results</p>}']),
T('tr7', 'Add a to-do on click', 'The Add button must append the typed text to the todos state without mutating it.',
'''import { useState } from "react";
import { renderToString } from "react-dom/server";
function Todos() {
  const [todos, setTodos] = useState(["Buy milk"]);
  const [text, setText] = useState("Call Raju");
  return (
    <div>
      @@
      <p>{todos.length}</p>
    </div>
  );
}
console.log(renderToString(<Todos />));''',
'Write a <button> labelled Add whose onClick sets todos to a new array: the old todos plus text.',
'<button onClick={() => setTodos([...todos, text])}>Add</button>',
[(r'<button onClick=\{\(\)=>', 'A <button> with onClick={() => ...}'), (r'setTodos\(\[\.\.\.todos,text\]\)|setTodos\(\(?\w+\)?=>\[\.\.\.\w+,text\]\)', 'setTodos([...todos, text])'), (r'>Add</button>$', 'Label it Add')],
'Spreading the old array into a new one lets React see the change; todos.push(text) would not re-render.',
lang='react', alts=['<button onClick={() => setTodos(prev => [...prev, text])}>Add</button>'], wrong=['<button onClick={() => todos.push(text)}>Add</button>']),
T('tr8', 'Filter only when needed', 'Filtering 10,000 todos on every render is slow. Recompute only when todos or query change.',
'''import { useMemo } from "react";
import { renderToString } from "react-dom/server";
function Search({ todos, query }) {
  @@
  return <p>{visible.length} match</p>;
}
console.log(renderToString(<Search todos={["milk", "chai", "milkshake"]} query="milk" />));''',
'Create visible with useMemo: todos that include query, with [todos, query] as dependencies.',
'const visible = useMemo(() => todos.filter(t => t.includes(query)), [todos, query]);',
[(r'(const|let) visible=useMemo\(\(\)=>', 'const visible = useMemo(() => ...'), (r'todos\.filter\(\(?\w+\)?=>\w+\.includes\(query\)\)', 'todos.filter(t => t.includes(query))'), (r',\[todos,query\]\);?$', 'Dependencies: [todos, query]')],
'useMemo caches the value until a dependency changes. Result: 2 match.',
lang='react'),
T('tr9', 'Pass data to a child component', 'UserCard already renders name and phone props. Give it the data.',
'''import { renderToString } from "react-dom/server";
function UserCard({ name, phone }) { return <p>{name}: {phone}</p>; }
const user = { name: "Gargey", phone: "9876543210" };
function App() {
  return (
    @@
  );
}
console.log(renderToString(<App />));''',
'Render <UserCard /> with name and phone props taken from user.',
'<UserCard name={user.name} phone={user.phone} />',
[(r'<UserCard ', 'Render <UserCard ... />'), (r'name=\{user\.name\}', 'name={user.name}'), (r'phone=\{user\.phone\}', 'phone={user.phone}')],
'Props are like function arguments for components. {...user} would also work.',
lang='react', alts=['<UserCard phone={user.phone} name={user.name} />'], wrong=['<UserCard name="user.name" phone="user.phone" />']),
]

NODE = [
T('tn1', 'Port from the environment', 'In production the host sets PORT. Locally it is missing, so use 3000.',
'''process.env.PORT = "8080";
@@
console.log(port + 1);''',
'Create port: Number(process.env.PORT) or 3000 if it is missing.',
'const port = Number(process.env.PORT) || 3000;',
[(r'(const|let) port=', 'const port = ...'), (r'Number\(process\.env\.PORT\)|parseInt\(process\.env\.PORT', 'Convert with Number(process.env.PORT)'), (r'(\|\||\?\?)3000', 'Fall back to 3000')],
'Environment variables are strings: Number turns "8080" into 8080 (so + 1 gives 8081).',
lang='node', alts=['const port = parseInt(process.env.PORT, 10) || 3000;'], wrong=['const port = process.env.PORT || 3000;']),
T('tn2', 'Health check route', 'The load balancer calls GET /health every few seconds and expects {"status":"ok"}.',
'''const express = require("express");
const app = express();
@@
const server = app.listen(0, async () => {
  console.log(await (await fetch(`http://localhost:${server.address().port}/health`)).json());
  server.close();
});''',
'Add a GET /health route that responds with JSON { status: "ok" } (one line).',
'app.get("/health", (req, res) => res.json({ status: "ok" }));',
[(r'app\.get\("/health",', 'app.get("/health", ...)'), (r'\(req,res\)=>', 'Handler (req, res) => ...'), (r'res(\.status\(200\))?\.json\(\{status:"ok"\}\)', 'res.json({ status: "ok" })')],
'res.json sets the JSON content type and sends the body with status 200.',
lang='node', alts=['app.get("/health", (req, res) => {\n  res.status(200).json({ status: "ok" });\n});'], wrong=['app.post("/health", (req, res) => res.json({ status: "ok" }));']),
T('tn3', 'Find the user from the URL', 'GET /users/:id must look up the user. Ids in the array are numbers; URL params are strings.',
'''const express = require("express");
const app = express();
const users = [{ id: 1, name: "Gargey" }, { id: 2, name: "Izumi" }];
app.get("/users/:id", (req, res) => {
  @@
  res.json(user);
});
const server = app.listen(0, async () => {
  console.log(await (await fetch(`http://localhost:${server.address().port}/users/2`)).json());
  server.close();
});''',
'Store in user the item of users whose id equals the :id parameter converted to a number.',
'const user = users.find(u => u.id === Number(req.params.id));',
[(r'(const|let) user=users\.find\(', 'const user = users.find(...)'), (r'req\.params\.id', 'Read req.params.id'), (r'Number\(req\.params\.id\)|parseInt\(req\.params\.id|\+req\.params\.id', 'Convert it with Number(...)'), (r'\w+\.id===', 'Compare with === against u.id')],
'"2" === 2 is false, which is why the param must be converted first.',
lang='node', wrong=['const user = users.find(u => u.id === req.params.id);']),
T('tn4', '404 when the user does not exist', 'Right now /users/9 answers 200 with an empty body. Answer 404 with a JSON error.',
'''const express = require("express");
const app = express();
const users = [{ id: 1, name: "Gargey" }];
app.get("/users/:id", (req, res) => {
  const user = users.find(u => u.id === Number(req.params.id));
  @@
  res.json(user);
});
const server = app.listen(0, async () => {
  const r = await fetch(`http://localhost:${server.address().port}/users/9`);
  console.log(r.status, await r.json());
  server.close();
});''',
'If there is no user, return a 404 response with JSON { error: "User not found" } (one line).',
'if (!user) return res.status(404).json({ error: "User not found" });',
[(r'if\(!user\)', 'Check if (!user)'), (r'return res\.status\(404\)', 'return res.status(404)'), (r'\.json\(\{error:"User not found"\}\)', '.json({ error: "User not found" })')],
'return matters: without it, Express would also try to send res.json(user) and throw "headers already sent".',
lang='node', wrong=['if (!user) res.status(404).json({ error: "User not found" });']),
T('tn5', 'Read JSON request bodies', 'POST /users receives JSON, but req.body is undefined.',
'''const express = require("express");
const app = express();
@@
app.post("/users", (req, res) => res.status(201).json({ got: req.body.name }));
const server = app.listen(0, async () => {
  const r = await fetch(`http://localhost:${server.address().port}/users`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ name: "Izumi" }) });
  console.log(r.status, await r.json());
  server.close();
});''',
'Add the built-in middleware that parses JSON bodies.',
'app.use(express.json());',
[(r'^app\.use\(express\.json\(\)\);?$', 'app.use(express.json());')],
'Middleware runs before routes; express.json() fills req.body.',
lang='node'),
T('tn6', 'Validate a phone number', 'POST /contact must reject phone numbers that are not exactly 10 digits.',
'''const express = require("express");
const app = express();
app.use(express.json());
app.post("/contact", (req, res) => {
  const { phone } = req.body;
  @@
  res.status(201).json({ ok: true });
});
const server = app.listen(0, async () => {
  const url = `http://localhost:${server.address().port}/contact`;
  const send = (phone) => fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ phone }) });
  console.log((await send("12ab")).status, (await send("9876543210")).status);
  server.close();
});''',
'If phone does not match /^\\d{10}$/, return status 400 with JSON { error: "Invalid phone" }.',
'if (!/^\\d{10}$/.test(phone)) return res.status(400).json({ error: "Invalid phone" });',
[(r'if\(!/\^\\d\{10\}\$/\.test\(phone\)\)', 'Test with if (!/^\\d{10}$/.test(phone))'), (r'return res\.status\(400\)', 'return res.status(400)'), (r'\.json\(\{error:"Invalid phone"\}\)', '.json({ error: "Invalid phone" })')],
'^ and $ anchor the pattern so the whole string must be exactly 10 digits.',
lang='node', wrong=['if (phone.length !== 10) return res.status(400).json({ error: "Invalid phone" });']),
T('tn7', 'Let the React app call the API', 'The React dev server runs on http://localhost:5173 and its requests are blocked by CORS.',
'''const express = require("express");
const cors = require("cors");
const app = express();
@@
app.get("/ping", (req, res) => res.json({ pong: true }));
const server = app.listen(0, async () => {
  const r = await fetch(`http://localhost:${server.address().port}/ping`, { headers: { Origin: "http://localhost:5173" } });
  console.log(r.headers.get("access-control-allow-origin"));
  server.close();
});''',
'Add the cors middleware allowing only the origin http://localhost:5173.',
'app.use(cors({ origin: "http://localhost:5173" }));',
[(r'app\.use\(cors\(', 'app.use(cors(...))'), (r'origin:"http://localhost:5173"', 'origin: "http://localhost:5173"')],
'Allowing one origin is safer than allowing every site with cors().',
lang='node', wrong=['app.use(cors());']),
T('tn8', 'Log every request', 'You need a log line like "GET /ping" for every request.',
'''const express = require("express");
const app = express();
@@
app.get("/ping", (req, res) => res.send("pong"));
const server = app.listen(0, async () => {
  await fetch(`http://localhost:${server.address().port}/ping`);
  server.close();
});''',
'Add a middleware with (req, res, next) that logs req.method and req.url and then calls next().',
'app.use((req, res, next) => {\n  console.log(req.method, req.url);\n  next();\n});',
[(r'app\.use\(\(req,res,next\)=>', 'app.use((req, res, next) => ...)'), (r'console\.log\(req\.method,req\.url\)', 'console.log(req.method, req.url)'), (r'next\(\)', 'Call next() so the request continues')],
'Without next() the request would hang forever.',
lang='node', wrong=['app.use((req, res) => console.log(req.method, req.url));']),
T('tn9', 'Hash the password before saving', 'Never store plain passwords. bcryptjs is installed.',
'''const bcrypt = require("bcryptjs");
async function signup(password) {
  @@
  return hash.startsWith("$2");
}
signup("secret123").then(console.log);''',
'Store in hash the bcrypt hash of password with cost 10 (await it).',
'const hash = await bcrypt.hash(password, 10);',
[(r'(const|let) hash=await bcrypt\.hash\(password,10\)', 'const hash = await bcrypt.hash(password, 10);')],
'bcrypt adds a salt and is slow on purpose, so stolen hashes are hard to crack.',
lang='node', wrong=['const hash = password;']),
T('tn10', 'Issue a login token', 'After a successful login the API returns a JWT that expires in 1 hour.',
'''const jwt = require("jsonwebtoken");
process.env.JWT_SECRET = "s3cret";
const user = { id: 7 };
@@
console.log(jwt.verify(token, process.env.JWT_SECRET).sub);''',
'Create token: jwt.sign with { sub: user.id }, process.env.JWT_SECRET and { expiresIn: "1h" }.',
'const token = jwt.sign({ sub: user.id }, process.env.JWT_SECRET, { expiresIn: "1h" });',
[(r'(const|let) token=jwt\.sign\(', 'const token = jwt.sign(...)'), (r'\{sub:user\.id\}', 'Payload { sub: user.id }'), (r'process\.env\.JWT_SECRET', 'Secret: process.env.JWT_SECRET'), (r'\{expiresIn:"1h"\}', 'Options { expiresIn: "1h" }')],
'The secret signs the token; verify later checks both the signature and the expiry.',
lang='node'),
T('tn11', 'Save a user in PostgreSQL', 'A pg pool is ready (mocked here). Insert the name and phone safely.',
'''const pool = { query: async (sql, params) => console.log(sql, params) };
async function addUser(name, phone) {
  @@
}
addUser("Izumi", "9876543210");''',
'Run INSERT INTO users (name, phone) VALUES ($1, $2) with [name, phone] as parameters (await it).',
'await pool.query("INSERT INTO users (name, phone) VALUES ($1, $2)", [name, phone]);',
[(r'await pool\.query\(', 'await pool.query(...)'), (r'insert into users\(name,phone\)values\(\$1,\$2\)', 'SQL: INSERT INTO users (name, phone) VALUES ($1, $2)'), (r',\[name,phone\]\)', 'Parameters: [name, phone]')],
'$1 and $2 are filled from the array by the driver, which prevents SQL injection.',
lang='node', wrong=['await pool.query(`INSERT INTO users (name, phone) VALUES (\'${name}\', \'${phone}\')`);']),
T('tn12', 'Read users from a JSON file', 'Until the database is ready, users live in users.json (created below).',
'''const fs = require("node:fs/promises");
(async () => {
  await fs.writeFile("users.json", JSON.stringify([{ name: "Gargey" }]));
  @@
  console.log(users[0].name);
})();''',
'Read users.json as UTF-8 text and parse it into users (one line).',
'const users = JSON.parse(await fs.readFile("users.json", "utf8"));',
[(r'(const|let) users=JSON\.parse\(', 'const users = JSON.parse(...)'), (r'await fs\.readFile\("users\.json","utf-?8"\)', 'await fs.readFile("users.json", "utf8")')],
'readFile gives text when you pass "utf8"; JSON.parse turns it into objects.',
lang='node'),
T('tn13', 'Catch every error in one place', 'Routes throw errors in many places. All of them should become a JSON 500.',
'''const express = require("express");
const app = express();
app.get("/boom", () => { throw new Error("projector broke"); });
@@
const server = app.listen(0, async () => {
  const r = await fetch(`http://localhost:${server.address().port}/boom`);
  console.log(r.status, await r.json());
  server.close();
});''',
'Add error-handling middleware (4 parameters) that responds with status 500 and JSON { error: err.message }.',
'app.use((err, req, res, next) => res.status(500).json({ error: err.message }));',
[(r'app\.use\(\(err,req,res,next\)=>', 'Four parameters: (err, req, res, next)'), (r'res\.status\(500\)', 'res.status(500)'), (r'\.json\(\{error:err\.message\}\)', '.json({ error: err.message })')],
'Express recognises error handlers by their four parameters; register them after the routes.',
lang='node', wrong=['app.use((req, res, next) => res.status(500).json({ error: "x" }));']),
T('tn14', 'Mount the users router', 'All user routes live in usersRouter. They must be under /api/users.',
'''const express = require("express");
const app = express();
const usersRouter = express.Router();
usersRouter.get("/", (req, res) => res.json(["Gargey"]));
@@
const server = app.listen(0, async () => {
  console.log(await (await fetch(`http://localhost:${server.address().port}/api/users`)).json());
  server.close();
});''',
'Mount usersRouter at /api/users.',
'app.use("/api/users", usersRouter);',
[(r'^app\.use\("/api/users",usersRouter\);?$', 'app.use("/api/users", usersRouter);')],
'Routes inside the router are relative: "/" becomes /api/users.',
lang='node'),
T('tn15', 'Announce new signups', 'Other parts of the app (welcome email, analytics) listen for a "signup" event.',
'''const { EventEmitter } = require("node:events");
const emitter = new EventEmitter();
emitter.on("signup", (u) => console.log("welcome email to", u.email));
const user = { email: "g@dhoomby.in" };
@@''',
'Emit the "signup" event with user as its data.',
'emitter.emit("signup", user);',
[(r'^emitter\.emit\("signup",user\);?$', 'emitter.emit("signup", user);')],
'emit calls every listener for that event, in order, with the arguments you pass.',
lang='node'),
]

JMAIN = lambda body, extra='': 'import java.util.*;\n\npublic class Main {\n' + extra + '    public static void main(String[] args) {\n' + body + '\n    }\n}'

JAVA = [
T('tv1', 'Total of order prices', 'An order screen must show the total of all item prices.',
JMAIN('        List<Integer> prices = List.of(80, 20, 25);\n        @@\n        System.out.println("Total: " + total);'),
'Store in an int total the sum of prices using a stream (mapToInt then sum).',
'int total = prices.stream().mapToInt(Integer::intValue).sum();',
[(r'int total=prices\.stream\(\)', 'int total = prices.stream()...'), (r'\.mapToInt\(', 'Convert with .mapToInt(...)'), (r'\.sum\(\);?$', 'Finish with .sum()')],
'mapToInt turns Integer objects into an IntStream, which has sum(). Total: 125.',
lang='java', alts=['int total = prices.stream().mapToInt(p -> p).sum();']),
T('tv2', 'Add a phone field', 'The Customer class needs to store a phone number, hidden from other classes.',
'''public class Main {
    static class Customer {
        private final String name;
        @@

        Customer(String name, String phone) {
            this.name = name;
            this.phone = phone;
        }
        String card() { return name + " " + phone; }
    }
    public static void main(String[] args) {
        System.out.println(new Customer("Gargey", "9876543210").card());
    }
}''',
'Declare a private String field named phone.',
'private String phone;',
[(r'^private (final )?String phone;$', 'private String phone;')],
'private keeps the field inside the class (encapsulation).',
lang='java', alts=['private final String phone;'], wrong=['public String phone;']),
T('tv3', 'Store the phone in the constructor', 'The constructor receives phone but never saves it, so it prints null.',
'''public class Main {
    static class Customer {
        private String name, phone;
        Customer(String name, String phone) {
            this.name = name;
            @@
        }
        String card() { return name + " " + phone; }
    }
    public static void main(String[] args) {
        System.out.println(new Customer("Izumi", "9876543210").card());
    }
}''',
'Assign the phone parameter to the phone field.',
'this.phone = phone;',
[(r'^this\.phone=phone;?$', 'this.phone = phone;')],
'Without this., phone = phone would assign the parameter to itself.',
lang='java', wrong=['phone = phone;']),
T('tv4', 'Getter for phone', 'Other classes need to read the phone but not change it.',
'''public class Main {
    static class Customer {
        private final String phone = "9876543210";
        @@
    }
    public static void main(String[] args) {
        System.out.println(new Customer().getPhone());
    }
}''',
'Write a public method getPhone() that returns phone (one line).',
'public String getPhone() { return phone; }',
[(r'public String getPhone\(\)\{', 'public String getPhone() { ... }'), (r'return (this\.)?phone;\}$', 'return phone;')],
'A getter exposes a value read-only; there is no setter, so nobody outside can change it.',
lang='java'),
T('tv5', 'Reject wrong phone numbers', 'A phone number must have exactly 10 characters.',
JMAIN('        try {\n            System.out.println(save("12345"));\n        } catch (IllegalArgumentException e) {\n            System.out.println("Error: " + e.getMessage());\n        }', '    static String save(String phone) {\n        @@\n        return "saved " + phone;\n    }\n'),
'If phone.length() is not 10, throw an IllegalArgumentException with message "Phone must have 10 digits".',
'if (phone.length() != 10) throw new IllegalArgumentException("Phone must have 10 digits");',
[(r'if\(phone\.length\(\)!=10\)', 'Check if (phone.length() != 10)'), (r'throw new IllegalArgumentException\("Phone must have 10 digits"\)', 'throw new IllegalArgumentException("Phone must have 10 digits")')],
'length() (with brackets) for Strings; throw stops the method and the caller\'s catch handles it.',
lang='java', alts=['if (phone.length() != 10) {\n            throw new IllegalArgumentException("Phone must have 10 digits");\n        }']),
T('tv6', 'Count words', 'A feedback screen counts how often each word appears.',
JMAIN('        Map<String, Integer> counts = new TreeMap<>();\n        for (String word : "good food good service".split(" ")) {\n            @@\n        }\n        System.out.println(counts);'),
'Add 1 to the count of word (starting from 0 for new words), using merge or getOrDefault.',
'counts.merge(word, 1, Integer::sum);',
[(r'counts\.merge\(word,1,Integer::sum\)|counts\.put\(word,counts\.getOrDefault\(word,0\)\+1\)', 'Use counts.merge(word, 1, Integer::sum) or counts.put(word, counts.getOrDefault(word, 0) + 1)')],
'merge inserts 1 for a new key or adds 1 to the existing value: {food=1, good=2, service=1}.',
lang='java', alts=['counts.put(word, counts.getOrDefault(word, 0) + 1);'], wrong=['counts.put(word, 1);']),
T('tv7', 'Names of adults', 'Only adults can book an A-rated movie.',
JMAIN('        List<Person> people = List.of(new Person("Gargey", 21), new Person("Chotu", 12), new Person("Izumi", 22));\n        @@\n        System.out.println(adults);', '    record Person(String name, int age) {}\n'),
'Create List<String> adults: names of people aged 18 or more, using a stream with filter, map and toList.',
'List<String> adults = people.stream().filter(p -> p.age() >= 18).map(Person::name).toList();',
[(r'List<String>adults=people\.stream\(\)', 'List<String> adults = people.stream()...'), (r'\.filter\(\(?\w+\)?->\w+\.age\(\)>=18\)', '.filter(p -> p.age() >= 18)'), (r'\.map\((Person::name|\(?\w+\)?->\w+\.name\(\))\)', '.map(Person::name)'), (r'\.(toList\(\)|collect\(Collectors\.toList\(\)\));?$', 'Finish with .toList()')],
'Record accessors are name() and age(). Result: [Gargey, Izumi].',
lang='java'),
T('tv8', 'Cheapest products first', 'The product list must be sorted by price, lowest first.',
JMAIN('        List<Product> products = new ArrayList<>(List.of(new Product("Thali", 180), new Product("Tea", 20)));\n        @@\n        System.out.println(products.get(0).name());', '    record Product(String name, int price) {}\n'),
'Sort products in place by price using Comparator.comparing.',
'products.sort(Comparator.comparing(Product::price));',
[(r'products\.sort\(Comparator\.comparing(Int)?\((Product::price|\(?\w+\)?->\w+\.price\(\))\)\);?$', 'products.sort(Comparator.comparing(Product::price));')],
'Comparator.comparing builds a comparator from a key; add .reversed() for highest first.',
lang='java', alts=['products.sort(Comparator.comparingInt(Product::price));']),
T('tv9', 'Default when the city is unknown', 'findCity returns an Optional<String> because some users have no city.',
JMAIN('        @@\n        System.out.println(city);', '    static Optional<String> findCity(int id) { return id == 1 ? Optional.of("Pune") : Optional.empty(); }\n'),
'Store in a String city the result of findCity(2), or "Unknown" if it is empty.',
'String city = findCity(2).orElse("Unknown");',
[(r'String city=findCity\(2\)\.orElse(Get)?\(', 'String city = findCity(2).orElse(...)'), (r'"Unknown"', 'Use "Unknown" as the fallback')],
'orElse unwraps the Optional safely; get() would throw on an empty one.',
lang='java', wrong=['String city = findCity(2).get();']),
T('tv10', 'A DTO for the API response', 'The API must return only name and phone, never the password. Use a record.',
'''public class Main {
    @@
    public static void main(String[] args) {
        System.out.println(new UserDto("Gargey", "9876543210"));
    }
}''',
'Declare a record UserDto with String name and String phone.',
'record UserDto(String name, String phone) {}',
[(r'^(public )?(static )?record UserDto\(String name,String phone\)\{\}$', 'record UserDto(String name, String phone) {}')],
'A record gives you the constructor, accessors, equals and toString for free.',
lang='java'),
T('tv11', 'A new payment method', 'Every payment type implements the Payable interface. Add UPI.',
'''public class Main {
    interface Payable { double amount(); }
    @@
        public double amount() { return 499; }
    }
    public static void main(String[] args) {
        Payable p = new UpiPayment();
        System.out.println(p.amount());
    }
}''',
'Write the first line of a static class UpiPayment that implements Payable (ending with {).',
'static class UpiPayment implements Payable {',
[(r'class UpiPayment implements Payable\{$', 'class UpiPayment implements Payable {')],
'implements promises that the class provides every method of the interface.',
lang='java', wrong=['static class UpiPayment extends Payable {']),
T('tv12', 'Readable printing', 'Printing a Customer shows Main$Customer@1b6d3586. It should show "Gargey (9876543210)".',
'''public class Main {
    static class Customer {
        String name = "Gargey", phone = "9876543210";
        @Override
        public String toString() {
            @@
        }
    }
    public static void main(String[] args) {
        System.out.println(new Customer());
    }
}''',
'Return name, a space, then phone in brackets.',
'return name + " (" + phone + ")";',
[(r'^return name\+" ?\("\+phone\+"\)";?$|^return String\.format\("%s ?\(%s\)",name,phone\);?$', 'return name + " (" + phone + ")";')],
'toString is called automatically by println and string concatenation.',
lang='java', alts=['return String.format("%s (%s)", name, phone);']),
T('tv13', 'Handle a bad number', 'The quantity box sometimes contains text, and the app crashes.',
'''public class Main {
    public static void main(String[] args) {
        String qty = "two";
        try {
            System.out.println(Integer.parseInt(qty) * 20);
        @@
            System.out.println("Please type a number");
        }
    }
}''',
'Write the catch line for NumberFormatException (named e).',
'} catch (NumberFormatException e) {',
[(r'^\}catch\(NumberFormatException \w+\)\{$', '} catch (NumberFormatException e) {')],
'Catch the specific exception that parseInt throws, not the general Exception.',
lang='java', wrong=['} catch (Exception e) {']),
T('tv14', 'Spring Boot: GET one user', 'In a Spring Boot REST controller, add an endpoint for GET /users/{id}. (The annotations are stubbed so this example compiles without Spring.)',
'''public class Main {
    @interface GetMapping { String value(); }
    @interface PathVariable {}
    record User(long id, String name) {}
    static class UserController {
        @@
            return new User(id, "Gargey");
        }
    }
    public static void main(String[] args) {
        System.out.println(new UserController().getUser(1L));
    }
}''',
'Write the annotation and method signature: @GetMapping("/users/{id}") then public User getUser(@PathVariable Long id) {',
'@GetMapping("/users/{id}")\n        public User getUser(@PathVariable Long id) {',
[(r'@GetMapping\("/users/\{id\}"\)', '@GetMapping("/users/{id}")'), (r'public User getUser\(@PathVariable (Long|long) id\)\{$', 'public User getUser(@PathVariable Long id) {')],
'@PathVariable binds {id} from the URL to the parameter; the returned object is sent as JSON.',
lang='java'),
T('tv15', 'Spring Boot: constructor injection', 'UserController needs a UserService. Spring will pass it in through the constructor.',
'''public class Main {
    static class UserService { String hello() { return "hi from service"; } }
    static class UserController {
        private final UserService service;
        @@
        String hello() { return service.hello(); }
    }
    public static void main(String[] args) {
        System.out.println(new UserController(new UserService()).hello());
    }
}''',
'Write the constructor that takes a UserService and assigns it to service (one line).',
'UserController(UserService service) { this.service = service; }',
[(r'(public )?UserController\(UserService \w+\)\{', 'UserController(UserService service) { ... }'), (r'this\.service=\w+;\}$', 'this.service = service;')],
'Constructor injection makes the dependency final and easy to replace with a mock in tests.',
lang='java', alts=['public UserController(UserService userService) { this.service = userService; }']),
]

SHOP_NOTE = ('Tables: users(user_id, name, email, city, phone) · orders(order_id, user_id, amount, order_date). '
             'Users: 1 Gargey (Pune, has phone), 2 Izumi (Pune), 3 Raju (Mumbai). Orders: 101 Gargey 1200, 102 Gargey 300, 103 Izumi 900, 104 Izumi 450.')

SQL = [
T('ts1', 'Add a phone column', 'A new feature needs phone numbers on users. The table already has data. ' + SHOP_NOTE.split(' · ')[0],
'-- users already exists\n@@',
'Add a phone column to users that holds up to 15 characters (Oracle).',
'ALTER TABLE users ADD phone VARCHAR2(15);',
[(r'^alter table users add ?\(?phone ', 'ALTER TABLE users ADD phone ...'), (r'varchar2?\(15\)', 'Type: VARCHAR2(15)')],
'ALTER TABLE ... ADD keeps the existing rows; the new column is NULL for them.',
lang='sql', alts=['ALTER TABLE users ADD (phone VARCHAR2(15));'], wrong=['CREATE TABLE users (phone VARCHAR2(15));']),
T('ts2', 'No duplicate emails', 'Two accounts were created with the same email. Stop that from happening again.',
'-- users(user_id, name, email, city, phone)\n@@',
'Add a constraint named users_email_uk that makes email unique.',
'ALTER TABLE users ADD CONSTRAINT users_email_uk UNIQUE (email);',
[(r'^alter table users add constraint users_email_uk ', 'ALTER TABLE users ADD CONSTRAINT users_email_uk ...'), (r'unique\(email\);?$', 'UNIQUE (email)')],
'A named constraint gives readable error messages and is easy to drop later.',
lang='sql'),
T('ts3', 'Create the orders table', 'You are designing the database for the shop. Every order belongs to a user.',
'-- users(user_id NUMBER PRIMARY KEY, ...) already exists\n@@',
'Create orders with order_id (NUMBER, primary key), user_id (NUMBER, foreign key to users.user_id), amount (NUMBER(10,2), not null) and order_date (DATE, default SYSDATE).',
'CREATE TABLE orders (\n  order_id NUMBER PRIMARY KEY,\n  user_id NUMBER REFERENCES users (user_id),\n  amount NUMBER(10,2) NOT NULL,\n  order_date DATE DEFAULT SYSDATE\n);',
[(r'^create table orders\(', 'CREATE TABLE orders ( ... )'), (r'order_id number primary key', 'order_id NUMBER PRIMARY KEY'), (r'user_id number (constraint \w+ )?references users\(user_id\)|foreign key\(user_id\)references users\(user_id\)', 'user_id NUMBER REFERENCES users (user_id)'),
 (r'amount number\(10,2\)not null', 'amount NUMBER(10,2) NOT NULL'), (r'order_date date default sysdate', 'order_date DATE DEFAULT SYSDATE')],
'REFERENCES makes the database reject orders for users that do not exist.',
lang='sql'),
T('ts4', 'Register a new user', 'A new customer, Pia from Delhi, signed up with phone 9876543210 and email pia@dhoomby.in. Her id is 4.',
'-- users(user_id, name, email, city, phone)\n@@',
'Insert Pia naming every column.',
"INSERT INTO users (user_id, name, email, city, phone) VALUES (4, 'Pia', 'pia@dhoomby.in', 'Delhi', '9876543210');",
[(r'^insert into users\(user_id,name,email,city,phone\)', 'INSERT INTO users (user_id, name, email, city, phone)'), (r'values\(4,"Pia","pia@dhoomby\.in","Delhi","9876543210"\);?$', "VALUES (4, 'Pia', 'pia@dhoomby.in', 'Delhi', '9876543210')")],
'Naming the columns keeps the insert working even if someone adds a column later.',
lang='sql'),
T('ts5', 'Update a phone number', 'Izumi (user_id 2) changed her number to 9123456780.',
'-- users(user_id, name, email, city, phone)\n@@',
'Update only Izumi\'s phone.',
"UPDATE users SET phone = '9123456780' WHERE user_id = 2;",
[(r'^update users set phone="9123456780"', "UPDATE users SET phone = '9123456780'"), (r'where user_id=2;?$', 'WHERE user_id = 2 (otherwise every row changes!)')],
'Always check the WHERE clause before running an UPDATE.',
lang='sql', wrong=["UPDATE users SET phone = '9123456780';"]),
T('ts6', 'Who has no phone?', 'Support wants to call users, but some have no phone saved.',
'-- users(user_id, name, email, city, phone)\n@@',
'List the names of users whose phone is missing.',
'SELECT name FROM users WHERE phone IS NULL;',
[(r'^select name from users', 'SELECT name FROM users'), (r'where phone is null;?$', 'WHERE phone IS NULL (= NULL never matches)')],
'NULL means "unknown", so it can only be tested with IS NULL. Result: Izumi, Raju.',
lang='sql', wrong=['SELECT name FROM users WHERE phone = NULL;']),
T('ts7', 'Orders per user, including users with none', 'The report must show every user and their number of orders, even 0.',
'-- ' + SHOP_NOTE + '\n@@',
'Show each user\'s name and COUNT of their orders (LEFT JOIN users to orders, group by name).',
'SELECT u.name, COUNT(o.order_id) AS orders\nFROM users u\nLEFT JOIN orders o ON o.user_id = u.user_id\nGROUP BY u.name;',
[(r'select u\.name,count\(o\.order_id\)', 'SELECT u.name, COUNT(o.order_id) (COUNT(*) would count Raju as 1)'), (r'from users u left (outer )?join orders o', 'FROM users u LEFT JOIN orders o'), (r'on o\.user_id=u\.user_id|on u\.user_id=o\.user_id', 'ON o.user_id = u.user_id'), (r'group by u\.name', 'GROUP BY u.name')],
'Starting FROM users with a LEFT JOIN keeps Raju, with 0 orders.',
lang='sql'),
T('ts8', 'Top 3 orders', 'The home page shows the three biggest orders.',
'-- orders(order_id, user_id, amount, order_date)\n@@',
'Show order_id and amount of the 3 largest orders (Oracle top-N syntax).',
'SELECT order_id, amount FROM orders ORDER BY amount DESC FETCH FIRST 3 ROWS ONLY;',
[(r'^select order_id,amount from orders', 'SELECT order_id, amount FROM orders'), (r'order by amount desc', 'ORDER BY amount DESC'), (r'fetch first 3 rows only;?$', 'FETCH FIRST 3 ROWS ONLY')],
'ORDER BY runs before FETCH, so you get the real top 3 (unlike WHERE ROWNUM <= 3).',
lang='sql'),
T('ts9', 'Big spenders', 'Marketing wants users who spent more than 1000 in total.',
'-- ' + SHOP_NOTE + '\n@@',
'Show user_id and SUM(amount) for users whose total is above 1000.',
'SELECT user_id, SUM(amount) AS total FROM orders GROUP BY user_id HAVING SUM(amount) > 1000;',
[(r'^select user_id,sum\(amount\)', 'SELECT user_id, SUM(amount)'), (r'from orders group by user_id', 'FROM orders GROUP BY user_id'), (r'having sum\(amount\)>1000;?$', 'HAVING SUM(amount) > 1000 (WHERE cannot use SUM)')],
'Gargey 1500 and Izumi 1350 qualify.',
lang='sql', wrong=['SELECT user_id, SUM(amount) FROM orders WHERE SUM(amount) > 1000 GROUP BY user_id;']),
T('ts10', 'Second biggest order', 'A classic interview question, now for real data.',
'-- orders(order_id, user_id, amount, order_date)\n@@',
'Find the second highest amount using a subquery with MAX.',
'SELECT MAX(amount) FROM orders WHERE amount < (SELECT MAX(amount) FROM orders);',
[(r'^select max\(amount\)from orders', 'SELECT MAX(amount) FROM orders'), (r'where amount<\(select max\(amount\)from orders\);?$', 'WHERE amount < (SELECT MAX(amount) FROM orders)')],
'Everything below the maximum, then its maximum: 900.',
lang='sql'),
T('ts11', 'Speed up order lookups', 'Loading a user\'s orders is slow because orders is huge.',
'-- orders(order_id, user_id, amount, order_date)\n@@',
'Create an index named orders_user_idx on orders(user_id).',
'CREATE INDEX orders_user_idx ON orders (user_id);',
[(r'^create index orders_user_idx on orders\(user_id\);?$', 'CREATE INDEX orders_user_idx ON orders (user_id);')],
'Foreign key columns used in joins and WHERE are the first candidates for an index.',
lang='sql'),
T('ts12', 'Monthly revenue', 'Finance wants revenue per month.',
'-- orders(order_id, user_id, amount, order_date)\n@@',
"Show TO_CHAR(order_date, 'YYYY-MM') as month and SUM(amount), grouped by that month, sorted by month.",
"SELECT TO_CHAR(order_date, 'YYYY-MM') AS month, SUM(amount) AS revenue\nFROM orders\nGROUP BY TO_CHAR(order_date, 'YYYY-MM')\nORDER BY month;",
[(r'select to_char\(order_date,"YYYY-MM"\)(as )?month,sum\(amount\)', "SELECT TO_CHAR(order_date, 'YYYY-MM') AS month, SUM(amount)"), (r'group by to_char\(order_date,"YYYY-MM"\)', "GROUP BY TO_CHAR(order_date, 'YYYY-MM')"), (r'order by (month|1)', 'ORDER BY month')],
'GROUP BY repeats the expression; the alias month can be used in ORDER BY but not in GROUP BY.',
lang='sql'),
T('ts13', 'Show N/A for missing phones', 'The users screen shows empty cells for missing phones. Show N/A instead.',
'-- users(user_id, name, email, city, phone)\n@@',
"Show name and NVL(phone, 'N/A') as phone.",
"SELECT name, NVL(phone, 'N/A') AS phone FROM users;",
[(r'^select name,(nvl|coalesce)\(phone,"N/A"\)', "SELECT name, NVL(phone, 'N/A')"), (r'(as )?phone from users;?$', 'AS phone FROM users')],
'NVL replaces NULL with the second value; COALESCE does the same in standard SQL.',
lang='sql', alts=["SELECT name, COALESCE(phone, 'N/A') phone FROM users;", "SELECT name, NVL(phone, 'N/A') phone FROM users;"]),
T('ts14', 'A view for the sales team', 'Sales may see names and totals, but not emails or phones.',
'-- ' + SHOP_NOTE + '\n@@',
'Create a view user_totals with u.name and SUM(o.amount) AS total (join users and orders, group by u.name).',
'CREATE VIEW user_totals AS\nSELECT u.name, SUM(o.amount) AS total\nFROM users u JOIN orders o ON o.user_id = u.user_id\nGROUP BY u.name;',
[(r'^create (or replace )?view user_totals as', 'CREATE VIEW user_totals AS'), (r'select u\.name,sum\(o\.amount\)(as )?total', 'SELECT u.name, SUM(o.amount) AS total'), (r'join orders o on (o\.user_id=u\.user_id|u\.user_id=o\.user_id)', 'JOIN orders o ON o.user_id = u.user_id'), (r'group by u\.name;?$', 'GROUP BY u.name')],
'A view hides columns: grant SELECT on the view instead of the tables.',
lang='sql'),
T('ts15', 'Rank customers by spending', 'The loyalty program ranks customers: highest total spending = rank 1.',
'-- orders(order_id, user_id, amount, order_date)\n@@',
'Show user_id, SUM(amount) AS total and DENSE_RANK() OVER (ORDER BY SUM(amount) DESC) AS rnk, grouped by user_id.',
'SELECT user_id, SUM(amount) AS total,\n       DENSE_RANK() OVER (ORDER BY SUM(amount) DESC) AS rnk\nFROM orders\nGROUP BY user_id;',
[(r'^select user_id,sum\(amount\)(as )?total,', 'SELECT user_id, SUM(amount) AS total, ...'), (r'dense_rank\(\)over\(order by sum\(amount\)desc\)(as )?rnk', 'DENSE_RANK() OVER (ORDER BY SUM(amount) DESC) AS rnk'), (r'from orders group by user_id;?$', 'FROM orders GROUP BY user_id')],
'Window functions run after GROUP BY, so they can rank by an aggregate.',
lang='sql'),
]

TASKS = {'py': PY, 'js': JS, 'node': NODE, 'java': JAVA, 'sql': SQL}
