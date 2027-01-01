"""Gargey Codes: 15 code blocks per path. Each block is a complete, working program.
Round 1 hides one key line, round 2 hides two, ... the last round hides every key line.
The learner rewrites the hidden lines using the rest of the program as context.
verify5.py runs every program and stores what it prints (shown in the app)."""


def B(id, title, goal, code, steps, lang):
    return {'id': id, 'title': title, 'goal': goal, 'code': code, 'steps': [{'line': l, 'p': p} for l, p in steps], 'lang': lang}


PY = [
B('py1', 'Ticket bill', 'Work out a cinema bill with GST and print it nicely.',
'''movie = "Misal Mission"
price = 200
seats = 3
gst = 0.18
subtotal = price * seats
total = subtotal + subtotal * gst
print(f"{movie}: {seats} seats")
print(f"Subtotal: ₹{subtotal}")
print(f"Total with GST: ₹{total:.2f}")''',
[('subtotal = price * seats', 'Multiply the price by the number of seats.'),
 ('print(f"Total with GST: ₹{total:.2f}")', 'Print the total with exactly 2 decimals using an f-string.'),
 ('total = subtotal + subtotal * gst', 'Add 18% GST to the subtotal.'),
 ('print(f"{movie}: {seats} seats")', 'Print the movie name and seat count in one f-string.'),
 ('gst = 0.18', 'Store the GST rate as a decimal.')], 'py'),
B('py2', 'Age gate', 'Decide which ticket type each person gets.',
'''ages = [5, 17, 30, 70]
for age in ages:
    if age < 12:
        kind = "child"
    elif age < 18:
        kind = "teen"
    elif age >= 60:
        kind = "senior"
    else:
        kind = "adult"
    print(age, kind)''',
[('elif age < 18:', 'Second check: under 18.'),
 ('else:', 'Catch everyone left over.'),
 ('if age < 12:', 'First check: under 12.'),
 ('for age in ages:', 'Loop over every age in the list.'),
 ('print(age, kind)', 'Print the age and the ticket type.')], 'py'),
B('py3', 'Seat counter', 'Count free and booked seats with a while loop and a for loop.',
'''seats = ["free", "booked", "free", "free", "booked"]
free = 0
for s in seats:
    if s == "free":
        free += 1
print("Free seats:", free)
countdown = 3
while countdown > 0:
    print("Show starts in", countdown)
    countdown -= 1
print("Lights off!")''',
[('free += 1', 'Add one to the free counter.'),
 ('while countdown > 0:', 'Repeat while countdown is above zero.'),
 ('countdown -= 1', 'Reduce countdown by one so the loop ends.'),
 ('if s == "free":', 'Check whether this seat is free.'),
 ('for s in seats:', 'Loop over the seats list.')], 'py'),
B('py4', 'Snack list', 'Add, remove and slice items in a list.',
'''snacks = ["popcorn", "samosa"]
snacks.append("misal pav")
snacks.insert(0, "chai")
snacks.remove("samosa")
print(snacks)
print("First two:", snacks[:2])
print("Last one:", snacks[-1])
print("How many:", len(snacks))
snacks.sort()
print("Sorted:", snacks)''',
[('snacks.append("misal pav")', 'Add "misal pav" to the end.'),
 ('print("Last one:", snacks[-1])', 'Print the last item using a negative index.'),
 ('snacks.insert(0, "chai")', 'Put "chai" at the very front.'),
 ('print("First two:", snacks[:2])', 'Print the first two items with a slice.'),
 ('snacks.remove("samosa")', 'Remove "samosa" by value.')], 'py'),
B('py5', 'Movie ratings dict', 'Store ratings in a dict, update them and loop over them.',
'''ratings = {"Misal Mission": 4.2, "Zopun Za": 4.5}
ratings["Back Lagadungi"] = 3.9
ratings["Zopun Za"] = 4.7
best = max(ratings, key=ratings.get)
for title, score in ratings.items():
    print(f"{title}: {score}")
print("Best:", best)
print("Has Dhoom?", "Dhoom" in ratings)
print("Dhoom rating:", ratings.get("Dhoom", 0))''',
[('for title, score in ratings.items():', 'Loop over keys and values together.'),
 ('ratings["Back Lagadungi"] = 3.9', 'Add a new movie with rating 3.9.'),
 ('print("Dhoom rating:", ratings.get("Dhoom", 0))', 'Read a missing key safely with a default of 0.'),
 ('best = max(ratings, key=ratings.get)', 'Find the key with the highest value.'),
 ('print("Has Dhoom?", "Dhoom" in ratings)', 'Check whether a key exists.')], 'py'),
B('py6', 'Functions with defaults', 'Write reusable functions with default and keyword arguments.',
'''def price_with_tax(amount, tax=18):
    return round(amount * (1 + tax / 100), 2)

def describe(movie, *cast, rating=0):
    names = ", ".join(cast)
    return f"{movie} ({rating}★) starring {names}"

print(price_with_tax(200))
print(price_with_tax(200, tax=5))
print(describe("Misal Mission", "Gargey", "Izumi", rating=4))''',
[('def price_with_tax(amount, tax=18):', 'Define a function whose tax defaults to 18.'),
 ('return round(amount * (1 + tax / 100), 2)', 'Return the amount plus tax, rounded to 2 decimals.'),
 ('def describe(movie, *cast, rating=0):', 'Accept a movie, any number of cast names, and a keyword-only rating.'),
 ('names = ", ".join(cast)', 'Join the cast names with ", ".'),
 ('print(price_with_tax(200, tax=5))', 'Call the function with tax 5 as a keyword argument.')], 'py'),
B('py7', 'Clean up user input', 'Tidy messy text with string methods.',
'''raw = "   gargey BOSS,  Pune  "
name, city = raw.split(",")
name = name.strip().title()
city = city.strip().upper()
username = name.lower().replace(" ", "_")
print(name, "|", city, "|", username)
print("Starts with G?", name.startswith("G"))
print("Letters:", len(name.replace(" ", "")))''',
[('name, city = raw.split(",")', 'Split the text on the comma into two variables.'),
 ('name = name.strip().title()', 'Remove spaces around the name and capitalise each word.'),
 ('username = name.lower().replace(" ", "_")', 'Make a lowercase username with _ instead of spaces.'),
 ('city = city.strip().upper()', 'Remove spaces and uppercase the city.'),
 ('print("Starts with G?", name.startswith("G"))', 'Check whether the name starts with G.')], 'py'),
B('py8', 'Comprehensions', 'Build new lists and dicts in one line.',
'''prices = [200, 150, 180, 320, 90]
cheap = [p for p in prices if p < 190]
with_tax = [round(p * 1.18) for p in prices]
labels = ["deal" if p < 190 else "full" for p in prices]
price_map = {f"show{i}": p for i, p in enumerate(prices, start=1)}
print(cheap)
print(with_tax)
print(labels)
print(price_map["show4"])''',
[('cheap = [p for p in prices if p < 190]', 'Keep only prices under 190.'),
 ('price_map = {f"show{i}": p for i, p in enumerate(prices, start=1)}', 'Build a dict show1 → price… numbering from 1.'),
 ('with_tax = [round(p * 1.18) for p in prices]', 'Make a list of every price with 18% tax, rounded.'),
 ('labels = ["deal" if p < 190 else "full" for p in prices]', 'Label each price "deal" or "full".')], 'py'),
B('py9', 'Ticket class', 'Model tickets with a class and a subclass.',
'''class Ticket:
    def __init__(self, movie, price):
        self.movie = movie
        self.price = price

    def total(self, seats):
        return self.price * seats

    def __str__(self):
        return f"{self.movie} @ ₹{self.price}"

class VipTicket(Ticket):
    def __init__(self, movie, base_price):
        super().__init__(movie, base_price + 100)

t = Ticket("Zopun Za", 180)
v = VipTicket("Zopun Za", 180)
print(t, "|", v)
print(t.total(2), v.total(2))''',
[('def __init__(self, movie, price):', 'Write the constructor that takes a movie and a price.'),
 ('self.movie = movie', 'Store the movie on the object.'),
 ('class VipTicket(Ticket):', 'Make VipTicket inherit from Ticket.'),
 ('super().__init__(movie, base_price + 100)', 'Call the parent constructor with ₹100 extra.'),
 ('return f"{self.movie} @ ₹{self.price}"', 'Return the text shown when the ticket is printed.'),
 ('return self.price * seats', 'Return the price times the number of seats.')], 'py'),
B('py10', 'Safe input', 'Handle bad input with try/except/else/finally.',
'''def parse_seats(text):
    try:
        n = int(text)
        if n <= 0:
            raise ValueError("must be positive")
    except ValueError as e:
        print("Bad input:", text, "-", e)
        return None
    else:
        return n
    finally:
        print("checked", text)

print(parse_seats("3"))
print(parse_seats("abc"))
print(parse_seats("-2"))''',
[('n = int(text)', 'Convert the text to an integer.'),
 ('except ValueError as e:', 'Catch a ValueError and name it e.'),
 ('raise ValueError("must be positive")', 'Raise your own ValueError for zero or negative numbers.'),
 ('finally:', 'Add the block that always runs.'),
 ('else:', 'Add the block that runs only when no error happened.')], 'py'),
B('py11', 'Save bookings to JSON', 'Write data to a file and read it back.',
'''import json
import os
import tempfile

path = os.path.join(tempfile.gettempdir(), "bookings.json")
bookings = [{"movie": "Misal Mission", "seats": ["C4", "C5"]}]
with open(path, "w") as f:
    json.dump(bookings, f, indent=2)
with open(path) as f:
    loaded = json.load(f)
loaded.append({"movie": "Zopun Za", "seats": ["A1"]})
print(len(loaded), loaded[0]["seats"][1])
print(json.dumps(loaded[1]))''',
[('with open(path, "w") as f:', 'Open the file for writing with a with block.'),
 ('json.dump(bookings, f, indent=2)', 'Write the list to the file as pretty JSON.'),
 ('loaded = json.load(f)', 'Read the JSON from the file into a Python list.'),
 ('print(json.dumps(loaded[1]))', 'Print the second booking as a JSON string.'),
 ('path = os.path.join(tempfile.gettempdir(), "bookings.json")', 'Build the file path inside the temp folder.')], 'py'),
B('py12', 'Sort with lambdas', 'Sort records by different keys.',
'''movies = [
    {"title": "Misal Mission", "price": 200, "rating": 4.2},
    {"title": "Zopun Za", "price": 180, "rating": 4.5},
    {"title": "Back Lagadungi", "price": 150, "rating": 3.9},
]
by_price = sorted(movies, key=lambda m: m["price"])
by_rating = sorted(movies, key=lambda m: m["rating"], reverse=True)
titles = [m["title"] for m in by_price]
top = by_rating[0]["title"]
total = sum(m["price"] for m in movies)
print(titles)
print("Top rated:", top, "| Total:", total)''',
[('by_price = sorted(movies, key=lambda m: m["price"])', 'Sort by price, cheapest first.'),
 ('by_rating = sorted(movies, key=lambda m: m["rating"], reverse=True)', 'Sort by rating, best first.'),
 ('total = sum(m["price"] for m in movies)', 'Add up all prices with sum().'),
 ('titles = [m["title"] for m in by_price]', 'Pull out just the titles in price order.')], 'py'),
B('py13', 'Count with Counter and sets', 'Find unique values and the most common one.',
'''from collections import Counter

bookings = ["C4", "C5", "C4", "A1", "C4", "A1"]
unique = set(bookings)
counts = Counter(bookings)
most, times = counts.most_common(1)[0]
vip = {"A1", "A2"}
print(sorted(unique))
print(most, times)
print("VIP seats booked:", sorted(unique & vip))
print("Normal seats:", sorted(unique - vip))''',
[('counts = Counter(bookings)', 'Count how many times each seat appears.'),
 ('unique = set(bookings)', 'Make a set of the different seats.'),
 ('most, times = counts.most_common(1)[0]', 'Get the most common seat and its count.'),
 ('print("VIP seats booked:", sorted(unique & vip))', 'Print the seats that are in both sets.'),
 ('print("Normal seats:", sorted(unique - vip))', 'Print booked seats that are not VIP.')], 'py'),
B('py14', 'SQLite bookings', 'Create a table, insert rows safely and query them.',
'''import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE bookings (id INTEGER PRIMARY KEY, movie TEXT, seats INTEGER)")
rows = [("Misal Mission", 2), ("Zopun Za", 3), ("Misal Mission", 1)]
db.executemany("INSERT INTO bookings (movie, seats) VALUES (?, ?)", rows)
db.commit()
query = "SELECT movie, SUM(seats) FROM bookings GROUP BY movie ORDER BY 2 DESC"
for movie, total in db.execute(query):
    print(movie, total)
big = db.execute("SELECT COUNT(*) FROM bookings WHERE seats >= ?", (2,)).fetchone()[0]
print("Big bookings:", big)''',
[('db = sqlite3.connect(":memory:")', 'Open an in-memory SQLite database.'),
 ('db.executemany("INSERT INTO bookings (movie, seats) VALUES (?, ?)", rows)', 'Insert every row with ? placeholders.'),
 ('for movie, total in db.execute(query):', 'Loop over the query results, unpacking two columns.'),
 ('big = db.execute("SELECT COUNT(*) FROM bookings WHERE seats >= ?", (2,)).fetchone()[0]', 'Count bookings with 2+ seats using a placeholder.'),
 ('db.commit()', 'Save the inserts.')], 'py'),
B('py15', 'FastAPI movies API', 'A small API with a path parameter, a query parameter, validation and a 404.',
'''from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()
movies = {1: "Misal Mission", 2: "Zopun Za"}

class Booking(BaseModel):
    movie_id: int
    seats: int

@app.get("/movies/{movie_id}")
def get_movie(movie_id: int):
    if movie_id not in movies:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"id": movie_id, "title": movies[movie_id]}

@app.post("/bookings", status_code=201)
def book(b: Booking):
    return {"movie": movies[b.movie_id], "seats": b.seats}

client = TestClient(app)
print(client.get("/movies/2").json())
print(client.get("/movies/9").status_code)
print(client.post("/bookings", json={"movie_id": 1, "seats": 2}).json())''',
[('@app.get("/movies/{movie_id}")', 'Register a GET route with a movie_id path parameter.'),
 ('raise HTTPException(status_code=404, detail="Movie not found")', 'Stop with a 404 error.'),
 ('class Booking(BaseModel):', 'Declare the request body model.'),
 ('@app.post("/bookings", status_code=201)', 'Register a POST route that answers 201.'),
 ('def book(b: Booking):', 'Take the validated body as a Booking.'),
 ('return {"id": movie_id, "title": movies[movie_id]}', 'Return the movie as JSON.')], 'py'),
]

JS = [
B('js1', 'Ticket bill', 'Variables, template literals and number formatting.',
'''const movie = "Misal Mission";
const price = 200;
let seats = 2;
seats += 1;
const subtotal = price * seats;
const total = subtotal * 1.18;
console.log(`${movie}: ${seats} seats`);
console.log(`Total: ₹${total.toFixed(2)}`);
console.log(typeof total, Number("42") + 1);''',
[('const subtotal = price * seats;', 'Multiply price by seats into a constant.'),
 ('console.log(`Total: ₹${total.toFixed(2)}`);', 'Print the total with 2 decimals in a template literal.'),
 ('seats += 1;', 'Add one more seat.'),
 ('let seats = 2;', 'Declare seats so it can change later.'),
 ('console.log(`${movie}: ${seats} seats`);', 'Print the movie and seat count in a template literal.')], 'js'),
B('js2', 'Ticket types', 'if / else if / ternary / switch.',
'''const ages = [5, 17, 30, 70];
for (const age of ages) {
  let kind;
  if (age < 12) kind = "child";
  else if (age < 18) kind = "teen";
  else kind = age >= 60 ? "senior" : "adult";
  console.log(age, kind);
}
const day = "SUN";
switch (day) {
  case "SAT":
  case "SUN":
    console.log("Weekend price");
    break;
  default:
    console.log("Weekday price");
}''',
[('for (const age of ages) {', 'Loop over every age.'),
 ('else kind = age >= 60 ? "senior" : "adult";', 'Use a ternary for senior or adult.'),
 ('else if (age < 18) kind = "teen";', 'Second check: under 18.'),
 ('break;', 'Stop the switch from falling through.'),
 ('switch (day) {', 'Start a switch on day.')], 'js'),
B('js3', 'Array methods', 'map, filter, find, reduce and sort.',
'''const movies = [
  { title: "Misal Mission", price: 200 },
  { title: "Zopun Za", price: 180 },
  { title: "Back Lagadungi", price: 150 },
];
const titles = movies.map(m => m.title);
const deals = movies.filter(m => m.price < 190);
const zop = movies.find(m => m.title.startsWith("Zop"));
const total = movies.reduce((sum, m) => sum + m.price, 0);
const cheapest = [...movies].sort((a, b) => a.price - b.price)[0];
console.log(titles.join(", "));
console.log(deals.length, zop.price, total, cheapest.title);''',
[('const titles = movies.map(m => m.title);', 'Make a list of just the titles.'),
 ('const total = movies.reduce((sum, m) => sum + m.price, 0);', 'Add up the prices starting from 0.'),
 ('const deals = movies.filter(m => m.price < 190);', 'Keep the movies cheaper than 190.'),
 ('const cheapest = [...movies].sort((a, b) => a.price - b.price)[0];', 'Copy, sort by price and take the first.'),
 ('const zop = movies.find(m => m.title.startsWith("Zop"));', 'Find the first movie whose title starts with "Zop".')], 'js'),
B('js4', 'Functions and closures', 'Default parameters, rest parameters and a closure counter.',
'''function priceWithTax(amount, tax = 18) {
  return Math.round(amount * (1 + tax / 100));
}
const sum = (...nums) => nums.reduce((a, b) => a + b, 0);
function makeCounter() {
  let count = 0;
  return () => ++count;
}
const nextTicket = makeCounter();
nextTicket();
nextTicket();
console.log(priceWithTax(200), priceWithTax(200, 5));
console.log(sum(1, 2, 3), nextTicket());''',
[('function priceWithTax(amount, tax = 18) {', 'Define a function whose tax defaults to 18.'),
 ('const sum = (...nums) => nums.reduce((a, b) => a + b, 0);', 'Arrow function that adds any number of arguments.'),
 ('return () => ++count;', 'Return a function that increases count and returns it.'),
 ('let count = 0;', 'Start the private counter at 0.'),
 ('const nextTicket = makeCounter();', 'Create a counter function.')], 'js'),
B('js5', 'Objects and destructuring', 'Destructure, spread and optional chaining.',
'''const movie = { title: "Zopun Za", price: 180, cast: ["Gargey", "Izumi"] };
const { title, price: cost } = movie;
const [lead, ...others] = movie.cast;
const discounted = { ...movie, price: 150 };
const user = { name: "Raju" };
const city = user.address?.city ?? "no city";
for (const [key, value] of Object.entries(discounted)) {
  if (key !== "cast") console.log(key, value);
}
console.log(title, cost, lead, others.length, movie.price, city);''',
[('const { title, price: cost } = movie;', 'Pull out title, and price renamed to cost.'),
 ('const discounted = { ...movie, price: 150 };', 'Copy movie but with price 150.'),
 ('const city = user.address?.city ?? "no city";', 'Read city safely with a fallback.'),
 ('const [lead, ...others] = movie.cast;', 'Take the first cast member and the rest.'),
 ('for (const [key, value] of Object.entries(discounted)) {', 'Loop over key/value pairs.')], 'js'),
B('js6', 'JSON and errors', 'Parse JSON safely and throw your own errors.',
'''function parseBooking(text) {
  let data;
  try {
    data = JSON.parse(text);
  } catch (err) {
    return "Bad JSON: " + err.name;
  }
  if (!Array.isArray(data.seats) || data.seats.length === 0) {
    throw new Error("seats required");
  }
  return `${data.movie}: ${data.seats.join(",")}`;
}
console.log(parseBooking('{"movie":"Zopun Za","seats":["C4","C5"]}'));
console.log(parseBooking("{oops}"));
try {
  parseBooking('{"movie":"X","seats":[]}');
} catch (e) {
  console.log("Error:", e.message);
}''',
[('data = JSON.parse(text);', 'Turn the JSON text into an object.'),
 ('throw new Error("seats required");', 'Throw an error with the message "seats required".'),
 ('} catch (err) {', 'Catch the parse error as err.'),
 ('if (!Array.isArray(data.seats) || data.seats.length === 0) {', 'Check seats is a non-empty array.'),
 ('return `${data.movie}: ${data.seats.join(",")}`;', 'Return "movie: seat,seat" with a template literal.')], 'js'),
B('js7', 'Classes', 'A class with a private field, a getter and a subclass.',
'''class Ticket {
  #code;
  constructor(movie, price) {
    this.movie = movie;
    this.price = price;
    this.#code = movie.slice(0, 3).toUpperCase();
  }
  get code() {
    return this.#code;
  }
  total(seats) {
    return this.price * seats;
  }
}
class VipTicket extends Ticket {
  constructor(movie, basePrice) {
    super(movie, basePrice + 100);
  }
}
const v = new VipTicket("Misal Mission", 200);
console.log(v.code, v.total(2), v instanceof Ticket);''',
[('constructor(movie, price) {', 'Write the Ticket constructor.'),
 ('class VipTicket extends Ticket {', 'Make VipTicket inherit from Ticket.'),
 ('super(movie, basePrice + 100);', 'Call the parent constructor with ₹100 extra.'),
 ('get code() {', 'Define a getter named code.'),
 ('this.#code = movie.slice(0, 3).toUpperCase();', 'Set the private code to the first 3 letters, uppercase.')], 'js'),
B('js8', 'async / await', 'Fake API calls with promises, await and Promise.all.',
'''const wait = (ms) => new Promise(resolve => setTimeout(resolve, ms));
async function fetchMovie(id) {
  await wait(10);
  if (id < 0) throw new Error("bad id");
  return { id, title: "Movie " + id };
}
async function main() {
  const first = await fetchMovie(1);
  const [a, b] = await Promise.all([fetchMovie(2), fetchMovie(3)]);
  console.log(first.title, a.title, b.title);
  try {
    await fetchMovie(-1);
  } catch (err) {
    console.log("Failed:", err.message);
  }
}
main();''',
[('async function fetchMovie(id) {', 'Declare an async function fetchMovie.'),
 ('const first = await fetchMovie(1);', 'Wait for movie 1.'),
 ('const [a, b] = await Promise.all([fetchMovie(2), fetchMovie(3)]);', 'Fetch movies 2 and 3 at the same time.'),
 ('const wait = (ms) => new Promise(resolve => setTimeout(resolve, ms));', 'A helper that resolves after ms milliseconds.'),
 ('await fetchMovie(-1);', 'Await a call that will fail.')], 'js'),
B('js9', 'Modules (one file demo)', 'Export helpers from an object and import them by destructuring.',
'''const utils = (() => {
  const formatPrice = (p) => `₹${p.toFixed(2)}`;
  const slugify = (s) => s.toLowerCase().trim().replaceAll(" ", "-");
  return { formatPrice, slugify };
})();
const { formatPrice, slugify } = utils;
const movies = ["Misal Mission", " Zopun Za "];
const slugs = movies.map(slugify);
console.log(slugs);
console.log(formatPrice(199.5));''',
[('const slugify = (s) => s.toLowerCase().trim().replaceAll(" ", "-");', 'Lowercase, trim and replace spaces with dashes.'),
 ('const { formatPrice, slugify } = utils;', 'Take both helpers out of utils.'),
 ('return { formatPrice, slugify };', 'Return both helpers in an object (shorthand).'),
 ('const slugs = movies.map(slugify);', 'Turn every title into a slug.')], 'js'),
B('r1', 'React: Movie card list', 'Components, props, a list with keys and conditional rendering.',
'''import { renderToString } from "react-dom/server";

function MovieCard({ title, price }) {
  return (
    <li className="card">
      <b>{title}</b> ₹{price}
      {price < 190 && <small> deal!</small>}
    </li>
  );
}

function MovieList({ movies }) {
  if (movies.length === 0) return <p>No shows today</p>;
  return <ul>{movies.map(m => <MovieCard key={m.id} {...m} />)}</ul>;
}

const movies = [{ id: 1, title: "Misal Mission", price: 200 }, { id: 2, title: "Zopun Za", price: 180 }];
console.log(renderToString(<MovieList movies={movies} />));''',
[('function MovieCard({ title, price }) {', 'Define MovieCard and destructure its props.'),
 ('{price < 190 && <small> deal!</small>}', 'Show "deal!" only when price < 190.'),
 ('return <ul>{movies.map(m => <MovieCard key={m.id} {...m} />)}</ul>;', 'Render a MovieCard per movie with a key.'),
 ('if (movies.length === 0) return <p>No shows today</p>;', 'Return early when there are no movies.'),
 ('<li className="card">', 'Open an li with the CSS class card.')], 'react'),
B('r2', 'React: Seat picker state', 'useState, events and immutable updates.',
'''import { useState } from "react";
import { renderToString } from "react-dom/server";

export default function SeatPicker({ seats }) {
  const [picked, setPicked] = useState(["C4"]);
  const [name, setName] = useState("");
  const toggle = (s) =>
    setPicked(prev => (prev.includes(s) ? prev.filter(x => x !== s) : [...prev, s]));
  return (
    <div>
      <input value={name} onChange={e => setName(e.target.value)} placeholder="Your name" />
      {seats.map(s => (
        <button key={s} onClick={() => toggle(s)}>{picked.includes(s) ? "✓" : ""}{s}</button>
      ))}
      <p>{picked.length} seat(s) for {name || "guest"}</p>
    </div>
  );
}
console.log(renderToString(<SeatPicker seats={["C4", "C5"]} />));''',
[('const [picked, setPicked] = useState(["C4"]);', 'Create picked state starting with ["C4"].'),
 ('setPicked(prev => (prev.includes(s) ? prev.filter(x => x !== s) : [...prev, s]));', 'Remove the seat if picked, otherwise add it (no mutation).'),
 ('<input value={name} onChange={e => setName(e.target.value)} placeholder="Your name" />', 'A controlled input bound to name.'),
 ('<button key={s} onClick={() => toggle(s)}>{picked.includes(s) ? "✓" : ""}{s}</button>', 'A button per seat that toggles it on click.'),
 ('const [name, setName] = useState("");', 'Create name state starting empty.')], 'react'),
B('r3', 'React: Load data with useEffect', 'Loading and error states around a fetch.',
'''import { useState, useEffect } from "react";
import { renderToString } from "react-dom/server";

function Shows({ city }) {
  const [shows, setShows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  useEffect(() => {
    let cancelled = false;
    fetch(`/api/shows?city=${city}`)
      .then(r => r.json())
      .then(data => { if (!cancelled) setShows(data); })
      .catch(err => setError(err.message))
      .finally(() => setLoading(false));
    return () => { cancelled = true; };
  }, [city]);
  if (loading) return <p>Loading {city}…</p>;
  if (error) return <p>Error: {error}</p>;
  return <ul>{shows.map(s => <li key={s.id}>{s.title}</li>)}</ul>;
}
console.log(renderToString(<Shows city="Pune" />));''',
[('useEffect(() => {', 'Start an effect.'),
 ('}, [city]);', 'Re-run the effect when city changes.'),
 ('return () => { cancelled = true; };', 'Return a cleanup that marks the request as cancelled.'),
 ('if (loading) return <p>Loading {city}…</p>;', 'Show a loading message while loading.'),
 ('.then(data => { if (!cancelled) setShows(data); })', 'Save the data unless the effect was cancelled.')], 'react'),
B('r4', 'React: Form with a custom hook', 'A reusable input hook and a submit handler.',
'''import { useState } from "react";
import { renderToString } from "react-dom/server";

function useField(initial) {
  const [value, setValue] = useState(initial);
  return { value, onChange: e => setValue(e.target.value) };
}

export default function LoginForm({ onLogin }) {
  const email = useField("");
  const password = useField("");
  function handleSubmit(e) {
    e.preventDefault();
    onLogin(email.value, password.value);
  }
  return (
    <form onSubmit={handleSubmit}>
      <input type="email" {...email} />
      <input type="password" {...password} />
      <button type="submit">Login</button>
    </form>
  );
}
console.log(renderToString(<LoginForm onLogin={() => {}} />));''',
[('function useField(initial) {', 'Declare a custom hook named useField.'),
 ('return { value, onChange: e => setValue(e.target.value) };', 'Return value and an onChange that updates it.'),
 ('e.preventDefault();', 'Stop the page from reloading on submit.'),
 ('<form onSubmit={handleSubmit}>', 'Attach the submit handler to the form.'),
 ('<input type="email" {...email} />', 'Spread the email field props onto an input.')], 'react'),
B('r5', 'React: Context for the logged-in user', 'Share the user without prop drilling.',
'''import { createContext, useContext } from "react";
import { renderToString } from "react-dom/server";

const UserContext = createContext(null);

function Navbar() {
  const user = useContext(UserContext);
  return <nav>Hi, {user ? user.name : "guest"}</nav>;
}

function Page() {
  return <main><Navbar /><p>Now showing</p></main>;
}

export default function App() {
  const user = { name: "Gargey" };
  return (
    <UserContext.Provider value={user}>
      <Page />
    </UserContext.Provider>
  );
}
console.log(renderToString(<App />));''',
[('const UserContext = createContext(null);', 'Create a context with null as the default.'),
 ('const user = useContext(UserContext);', 'Read the user from context.'),
 ('<UserContext.Provider value={user}>', 'Provide the user to everything inside.'),
 ('return <nav>Hi, {user ? user.name : "guest"}</nav>;', 'Greet the user, or "guest" if none.')], 'react'),
B('r6', 'React: Derived data with useMemo', 'Filter a list from a search box without extra state.',
'''import { useState, useMemo } from "react";
import { renderToString } from "react-dom/server";

export default function Search({ movies }) {
  const [query, setQuery] = useState("mis");
  const shown = useMemo(
    () => movies.filter(m => m.toLowerCase().includes(query.toLowerCase())),
    [movies, query]
  );
  return (
    <section>
      <input value={query} onChange={e => setQuery(e.target.value)} />
      <p>{shown.length} result(s)</p>
      <ul>{shown.map(m => <li key={m}>{m}</li>)}</ul>
    </section>
  );
}
console.log(renderToString(<Search movies={["Misal Mission", "Zopun Za"]} />));''',
[('const shown = useMemo(', 'Start a memoised value called shown.'),
 ('() => movies.filter(m => m.toLowerCase().includes(query.toLowerCase())),', 'Keep movies containing the query, ignoring case.'),
 ('[movies, query]', 'Recompute only when movies or query change.'),
 ('<ul>{shown.map(m => <li key={m}>{m}</li>)}</ul>', 'List the shown movies with keys.')], 'react'),
]

NODE = [
B('n1', 'Node script with arguments', 'Read command-line arguments and environment variables.',
'''const os = require("node:os");
const args = process.argv.slice(2);
const name = args[0] ?? "guest";
const port = Number(process.env.PORT ?? 3000);
function greet(who) {
  return `Hi ${who}! Server will use port ${port}`;
}
console.log(greet(name));
console.log("Platform ok:", os.platform().length > 0);
module.exports = { greet };''',
[('const args = process.argv.slice(2);', 'Get the arguments after "node file.js".'),
 ('const port = Number(process.env.PORT ?? 3000);', 'Read PORT from the environment as a number, default 3000.'),
 ('module.exports = { greet };', 'Export greet for other files.'),
 ('const os = require("node:os");', 'Import the built-in os module.'),
 ('const name = args[0] ?? "guest";', 'Use the first argument or "guest".')], 'node'),
B('n2', 'Save bookings to a JSON file', 'fs/promises and path.',
'''const fs = require("node:fs/promises");
const path = require("node:path");
const os = require("node:os");

async function main() {
  const file = path.join(os.tmpdir(), "gc-bookings.json");
  await fs.writeFile(file, JSON.stringify([{ id: 1, seats: ["C4"] }], null, 2));
  const bookings = JSON.parse(await fs.readFile(file, "utf8"));
  bookings.push({ id: 2, seats: ["C5", "C6"] });
  await fs.writeFile(file, JSON.stringify(bookings, null, 2));
  console.log(bookings.length, path.basename(file));
  await fs.unlink(file);
}
main().catch(err => console.error("Failed:", err.message));''',
[('const fs = require("node:fs/promises");', 'Import the promise version of fs.'),
 ('const file = path.join(os.tmpdir(), "gc-bookings.json");', 'Build the file path in the temp folder.'),
 ('const bookings = JSON.parse(await fs.readFile(file, "utf8"));', 'Read the file as text and parse the JSON.'),
 ('await fs.writeFile(file, JSON.stringify(bookings, null, 2));', 'Save the updated list as pretty JSON.'),
 ('main().catch(err => console.error("Failed:", err.message));', 'Run main and log any error.')], 'node'),
B('n3', 'EventEmitter cinema', 'Listen to and emit custom events.',
'''const { EventEmitter } = require("node:events");

class Cinema extends EventEmitter {
  book(seat) {
    this.emit("booked", seat);
    if (seat === "C9") this.emit("full");
  }
}
const hall = new Cinema();
hall.on("booked", (seat) => console.log("booked", seat));
hall.once("full", () => console.log("house full!"));
hall.on("error", (err) => console.log("handled:", err.message));
hall.book("C4");
hall.book("C9");
hall.emit("error", new Error("projector broke"));
console.log("listeners:", hall.listenerCount("booked"));''',
[('class Cinema extends EventEmitter {', 'Make Cinema an EventEmitter.'),
 ('this.emit("booked", seat);', 'Emit "booked" with the seat.'),
 ('hall.on("booked", (seat) => console.log("booked", seat));', 'Listen for "booked" and log the seat.'),
 ('hall.once("full", () => console.log("house full!"));', 'Listen for "full" only once.'),
 ('hall.on("error", (err) => console.log("handled:", err.message));', 'Handle "error" events so the process does not crash.')], 'node'),
B('n4', 'Express GET routes', 'Path params, query strings and a 404.',
'''const express = require("express");
const app = express();
const movies = [{ id: 1, title: "Misal Mission" }, { id: 2, title: "Zopun Za" }];

app.get("/movies", (req, res) => {
  const limit = Number(req.query.limit ?? movies.length);
  res.json(movies.slice(0, limit));
});
app.get("/movies/:id", (req, res) => {
  const movie = movies.find(m => m.id === Number(req.params.id));
  if (!movie) return res.status(404).json({ error: "Not found" });
  res.json(movie);
});

const server = app.listen(0, async () => {
  const base = `http://localhost:${server.address().port}`;
  console.log(await (await fetch(`${base}/movies?limit=1`)).json());
  console.log(await (await fetch(`${base}/movies/2`)).json());
  console.log((await fetch(`${base}/movies/9`)).status);
  server.close();
});''',
[('const app = express();', 'Create the Express app.'),
 ('app.get("/movies/:id", (req, res) => {', 'Register GET /movies/:id.'),
 ('const movie = movies.find(m => m.id === Number(req.params.id));', 'Find the movie whose id matches the path parameter.'),
 ('if (!movie) return res.status(404).json({ error: "Not found" });', 'Send 404 with a JSON error and stop.'),
 ('const limit = Number(req.query.limit ?? movies.length);', 'Read ?limit as a number, default all.')], 'node'),
B('n5', 'Express POST with validation', 'Parse JSON bodies and answer 400 or 201.',
'''const express = require("express");
const app = express();
app.use(express.json());
const bookings = [];

app.post("/bookings", (req, res) => {
  const { movieId, seats } = req.body;
  if (!Number.isInteger(movieId) || !Array.isArray(seats) || seats.length === 0) {
    return res.status(400).json({ error: "movieId and seats required" });
  }
  const booking = { id: bookings.length + 1, movieId, seats };
  bookings.push(booking);
  res.status(201).json(booking);
});

const server = app.listen(0, async () => {
  const url = `http://localhost:${server.address().port}/bookings`;
  const post = (body) => fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  const bad = await post({ movieId: 1, seats: [] });
  const ok = await post({ movieId: 1, seats: ["C4"] });
  console.log(bad.status, ok.status, await ok.json());
  server.close();
});''',
[('app.use(express.json());', 'Parse JSON request bodies.'),
 ('const { movieId, seats } = req.body;', 'Take movieId and seats from the body.'),
 ('return res.status(400).json({ error: "movieId and seats required" });', 'Reject bad input with 400.'),
 ('res.status(201).json(booking);', 'Answer 201 with the new booking.'),
 ('app.post("/bookings", (req, res) => {', 'Register POST /bookings.')], 'node'),
B('n6', 'Middleware and error handler', 'Logging middleware, a router and a central error handler.',
'''const express = require("express");
const app = express();
const router = express.Router();

app.use((req, res, next) => {
  console.log("→", req.method, req.url);
  next();
});
router.get("/ping", (req, res) => res.json({ ok: true }));
router.get("/boom", () => {
  throw new Error("projector broke");
});
app.use("/api", router);
app.use((err, req, res, next) => {
  res.status(500).json({ error: err.message });
});

const server = app.listen(0, async () => {
  const base = `http://localhost:${server.address().port}/api`;
  console.log(await (await fetch(`${base}/ping`)).json());
  const r = await fetch(`${base}/boom`);
  console.log(r.status, await r.json());
  server.close();
});''',
[('next();', 'Pass control to the next handler.'),
 ('const router = express.Router();', 'Create a router.'),
 ('app.use("/api", router);', 'Mount the router under /api.'),
 ('app.use((err, req, res, next) => {', 'Register the error-handling middleware (4 parameters).'),
 ('res.status(500).json({ error: err.message });', 'Answer 500 with the error message.')], 'node'),
B('n7', 'Login with bcrypt and JWT', 'Hash passwords, sign a token, protect a route.',
'''const express = require("express");
const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");
const SECRET = process.env.JWT_SECRET ?? "dev-secret";
const app = express();
app.use(express.json());
const users = new Map();

app.post("/signup", async (req, res) => {
  users.set(req.body.email, await bcrypt.hash(req.body.password, 10));
  res.status(201).end();
});
app.post("/login", async (req, res) => {
  const hash = users.get(req.body.email);
  if (!hash || !(await bcrypt.compare(req.body.password, hash))) return res.status(401).json({ error: "Bad credentials" });
  res.json({ token: jwt.sign({ sub: req.body.email }, SECRET, { expiresIn: "1h" }) });
});
function auth(req, res, next) {
  try {
    req.user = jwt.verify(req.headers.authorization?.split(" ")[1], SECRET);
    next();
  } catch {
    res.status(401).json({ error: "Invalid token" });
  }
}
app.get("/me", auth, (req, res) => res.json({ user: req.user.sub }));

const server = app.listen(0, async () => {
  const base = `http://localhost:${server.address().port}`;
  const send = (p, body) => fetch(base + p, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  await send("/signup", { email: "g@x.com", password: "pw" });
  const { token } = await (await send("/login", { email: "g@x.com", password: "pw" })).json();
  console.log((await fetch(base + "/me")).status);
  console.log(await (await fetch(base + "/me", { headers: { Authorization: "Bearer " + token } })).json());
  server.close();
});''',
[('users.set(req.body.email, await bcrypt.hash(req.body.password, 10));', 'Store the bcrypt hash of the password (cost 10).'),
 ('if (!hash || !(await bcrypt.compare(req.body.password, hash))) return res.status(401).json({ error: "Bad credentials" });', 'Reject a wrong email or password with 401.'),
 ('res.json({ token: jwt.sign({ sub: req.body.email }, SECRET, { expiresIn: "1h" }) });', 'Send a token that expires in 1 hour.'),
 ('req.user = jwt.verify(req.headers.authorization?.split(" ")[1], SECRET);', 'Verify the Bearer token and store its payload.'),
 ('app.get("/me", auth, (req, res) => res.json({ user: req.user.sub }));', 'Protect GET /me with the auth middleware.')], 'node'),
B('n8', 'Postgres queries with pg', 'Parameterised queries and RETURNING (runs against a real DATABASE_URL).',
'''const { Pool } = require("pg");
const pool = new Pool({ connectionString: process.env.DATABASE_URL });

async function getMovie(id) {
  const { rows } = await pool.query("SELECT id, title, price FROM movies WHERE id = $1", [id]);
  return rows[0] ?? null;
}
async function addBooking(movieId, seats) {
  const { rows } = await pool.query(
    "INSERT INTO bookings (movie_id, seats) VALUES ($1, $2) RETURNING *",
    [movieId, seats]
  );
  return rows[0];
}
module.exports = { getMovie, addBooking, pool };
console.log(typeof getMovie, typeof addBooking);
pool.end();''',
[('const pool = new Pool({ connectionString: process.env.DATABASE_URL });', 'Create a connection pool from DATABASE_URL.'),
 ('const { rows } = await pool.query("SELECT id, title, price FROM movies WHERE id = $1", [id]);', 'Select one movie with a $1 placeholder.'),
 ('"INSERT INTO bookings (movie_id, seats) VALUES ($1, $2) RETURNING *",', 'Insert a booking and return the new row.'),
 ('return rows[0] ?? null;', 'Return the first row or null.'),
 ('const { Pool } = require("pg");', 'Import Pool from pg.')], 'node'),
B('n9', 'Streams and Buffers', 'Transform a stream with pipeline and inspect bytes.',
'''const { Readable, Transform } = require("node:stream");
const { pipeline } = require("node:stream/promises");

const buf = Buffer.from("Gargey");
console.log(buf.length, buf.toString("base64"), Buffer.byteLength("₹"));
const upper = new Transform({
  transform(chunk, enc, cb) {
    cb(null, chunk.toString().toUpperCase());
  },
});
const out = [];
(async () => {
  await pipeline(
    Readable.from(["misal ", "pav"]),
    upper,
    async function* (source) { for await (const c of source) out.push(c.toString()); }
  );
  console.log(out.join(""));
})();''',
[('const buf = Buffer.from("Gargey");', 'Turn the text into a Buffer.'),
 ('cb(null, chunk.toString().toUpperCase());', 'Pass the chunk on, uppercased.'),
 ('await pipeline(', 'Connect the streams with pipeline.'),
 ('Readable.from(["misal ", "pav"]),', 'Make a readable stream from an array.'),
 ('const { pipeline } = require("node:stream/promises");', 'Import the promise version of pipeline.')], 'node'),
B('n10', 'Event loop order', 'See the order of sync code, nextTick, promises and timers.',
'''const order = [];
setTimeout(() => order.push("timeout"), 0);
setImmediate(() => order.push("immediate"));
process.nextTick(() => order.push("nextTick"));
Promise.resolve().then(() => order.push("promise"));
order.push("sync");
setTimeout(() => {
  const first = order.slice(0, 3).join(" → ");
  const rest = order.slice(3).sort().join(", ");
  console.log(first);
  console.log("then (order may vary):", rest);
}, 20);''',
[('process.nextTick(() => order.push("nextTick"));', 'Queue a nextTick callback.'),
 ('Promise.resolve().then(() => order.push("promise"));', 'Queue a promise callback.'),
 ('setImmediate(() => order.push("immediate"));', 'Queue a check-phase callback.'),
 ('order.push("sync");', 'Record the synchronous step.')], 'node'),
B('n11', 'Run a child process', 'Run another program safely and handle failures.',
'''const { execFile } = require("node:child_process");
const { promisify } = require("node:util");
const run = promisify(execFile);

(async () => {
  const { stdout } = await run("node", ["-e", "console.log(6 * 7)"]);
  console.log("child said", stdout.trim());
  try {
    await run("node", ["-e", "process.exit(3)"]);
  } catch (err) {
    console.log("child failed with code", err.code);
  }
})();''',
[('const run = promisify(execFile);', 'Turn execFile into a promise function.'),
 ('const { stdout } = await run("node", ["-e", "console.log(6 * 7)"]);', 'Run node and take its output.'),
 ('console.log("child failed with code", err.code);', 'Log the exit code of the failed child.'),
 ('const { execFile } = require("node:child_process");', 'Import execFile.')], 'node'),
B('n12', 'Config from .env style variables', 'Load settings with defaults and validate them.',
'''const env = { PORT: "4000", JWT_SECRET: "s3cret", DEBUG: "true" };
function loadConfig(source) {
  const port = Number(source.PORT ?? 3000);
  if (!Number.isInteger(port)) throw new Error("PORT must be a number");
  if (!source.JWT_SECRET) throw new Error("JWT_SECRET missing");
  return Object.freeze({
    port,
    secret: source.JWT_SECRET,
    debug: source.DEBUG === "true",
  });
}
const config = loadConfig(env);
console.log(config.port, config.debug, Object.isFrozen(config));
try { loadConfig({}); } catch (e) { console.log(e.message); }''',
[('const port = Number(source.PORT ?? 3000);', 'Read PORT as a number with default 3000.'),
 ('if (!source.JWT_SECRET) throw new Error("JWT_SECRET missing");', 'Fail if the secret is missing.'),
 ('return Object.freeze({', 'Return a read-only config object.'),
 ('debug: source.DEBUG === "true",', 'Turn the "true" string into a boolean.')], 'node'),
B('n13', 'Rate limiter middleware', 'Allow at most 2 requests per client per minute.',
'''const express = require("express");
const app = express();
const hits = new Map();

function rateLimit(max, windowMs) {
  return (req, res, next) => {
    const now = Date.now();
    const recent = (hits.get(req.ip) ?? []).filter(t => now - t < windowMs);
    if (recent.length >= max) return res.status(429).json({ error: "Too many requests" });
    recent.push(now);
    hits.set(req.ip, recent);
    next();
  };
}
app.get("/shows", rateLimit(2, 60000), (req, res) => res.json(["Misal Mission"]));

const server = app.listen(0, async () => {
  const url = `http://localhost:${server.address().port}/shows`;
  const codes = [];
  for (let i = 0; i < 3; i++) codes.push((await fetch(url)).status);
  console.log(codes);
  server.close();
});''',
[('const recent = (hits.get(req.ip) ?? []).filter(t => now - t < windowMs);', 'Keep only this client\'s hits inside the window.'),
 ('if (recent.length >= max) return res.status(429).json({ error: "Too many requests" });', 'Answer 429 when the limit is reached.'),
 ('hits.set(req.ip, recent);', 'Save the updated hit list for this IP.'),
 ('app.get("/shows", rateLimit(2, 60000), (req, res) => res.json(["Misal Mission"]));', 'Protect GET /shows with 2 per minute.'),
 ('return (req, res, next) => {', 'Return the middleware function.')], 'node'),
B('n14', 'Cache with TTL', 'A tiny in-memory cache that expires entries.',
'''class TTLCache {
  constructor(ttlMs) {
    this.ttl = ttlMs;
    this.store = new Map();
  }
  set(key, value) {
    this.store.set(key, { value, expires: Date.now() + this.ttl });
  }
  get(key) {
    const hit = this.store.get(key);
    if (!hit) return undefined;
    if (Date.now() > hit.expires) {
      this.store.delete(key);
      return undefined;
    }
    return hit.value;
  }
}
const cache = new TTLCache(30);
cache.set("shows", ["Misal Mission"]);
console.log(cache.get("shows"));
setTimeout(() => console.log(cache.get("shows")), 50);''',
[('this.store.set(key, { value, expires: Date.now() + this.ttl });', 'Store the value with its expiry time.'),
 ('if (Date.now() > hit.expires) {', 'Check whether the entry has expired.'),
 ('this.store.delete(key);', 'Remove the expired entry.'),
 ('this.store = new Map();', 'Create the backing Map.'),
 ('const hit = this.store.get(key);', 'Look up the entry.')], 'node'),
B('n15', 'Graceful shutdown', 'Close the server cleanly on a signal.',
'''const http = require("node:http");
const server = http.createServer((req, res) => {
  res.writeHead(200, { "Content-Type": "application/json" });
  res.end(JSON.stringify({ ok: true }));
});
function shutdown(signal) {
  console.log("got", signal, "- closing");
  server.close(() => {
    console.log("closed cleanly");
    process.exitCode = 0;
  });
}
process.once("SIGTERM", shutdown);
server.listen(0, async () => {
  const r = await fetch(`http://localhost:${server.address().port}`);
  console.log(await r.json());
  process.emit("SIGTERM", "SIGTERM");
});''',
[('const server = http.createServer((req, res) => {', 'Create a plain HTTP server.'),
 ('res.end(JSON.stringify({ ok: true }));', 'Send {"ok":true} and end the response.'),
 ('server.close(() => {', 'Stop accepting connections and wait for open ones.'),
 ('process.once("SIGTERM", shutdown);', 'Run shutdown once on SIGTERM.'),
 ('res.writeHead(200, { "Content-Type": "application/json" });', 'Send status 200 with a JSON content type.')], 'node'),
]

JAVA_W = lambda body, extra='': 'public class Main {\n' + (extra + '\n' if extra else '') + '    public static void main(String[] args) {\n' + body + '\n    }\n}'

JV = [
B('jv1', 'Ticket bill', 'Types, arithmetic and printf.',
'''public class Main {
    public static void main(String[] args) {
        String movie = "Misal Mission";
        int price = 200;
        int seats = 3;
        double gst = 0.18;
        int subtotal = price * seats;
        double total = subtotal * (1 + gst);
        System.out.println(movie + ": " + seats + " seats");
        System.out.printf("Total: %.2f%n", total);
        System.out.println(7 / 2 + " " + 7 / 2.0);
    }
}''',
[('int subtotal = price * seats;', 'Multiply price by seats into an int.'),
 ('System.out.printf("Total: %.2f%n", total);', 'Print the total with 2 decimals using printf.'),
 ('double total = subtotal * (1 + gst);', 'Add GST to get the total as a double.'),
 ('String movie = "Misal Mission";', 'Declare the movie name.'),
 ('System.out.println(movie + ": " + seats + " seats");', 'Print movie and seats joined with +.')], 'java'),
B('jv2', 'Ticket types', 'if / else and a switch expression.',
'''public class Main {
    public static void main(String[] args) {
        int[] ages = {5, 17, 30, 70};
        for (int age : ages) {
            String kind;
            if (age < 12) kind = "child";
            else if (age < 18) kind = "teen";
            else kind = age >= 60 ? "senior" : "adult";
            System.out.println(age + " " + kind);
        }
        String day = "SUN";
        int price = switch (day) {
            case "SAT", "SUN" -> 250;
            default -> 180;
        };
        System.out.println("Price " + price);
    }
}''',
[('for (int age : ages) {', 'Loop over every age.'),
 ('else if (age < 18) kind = "teen";', 'Second check: under 18.'),
 ('int price = switch (day) {', 'Start a switch expression that gives the price.'),
 ('case "SAT", "SUN" -> 250;', 'Weekend days cost 250.'),
 ('else kind = age >= 60 ? "senior" : "adult";', 'Use a ternary for senior or adult.')], 'java'),
B('jv3', 'Seat map with arrays', 'A 2D array of seats and loops over it.',
'''import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        boolean[][] hall = new boolean[3][5];
        hall[1][2] = true;
        hall[1][3] = true;
        int booked = 0;
        for (int r = 0; r < hall.length; r++) {
            for (int c = 0; c < hall[r].length; c++) {
                if (hall[r][c]) booked++;
            }
        }
        int[] prices = {200, 150, 180};
        Arrays.sort(prices);
        System.out.println("Booked: " + booked + " of " + hall.length * hall[0].length);
        System.out.println(Arrays.toString(prices));
    }
}''',
[('boolean[][] hall = new boolean[3][5];', 'Create a 3 × 5 grid of booleans.'),
 ('for (int c = 0; c < hall[r].length; c++) {', 'Loop over the columns of row r.'),
 ('if (hall[r][c]) booked++;', 'Count the seat if it is booked.'),
 ('Arrays.sort(prices);', 'Sort the prices in place.'),
 ('System.out.println(Arrays.toString(prices));', 'Print the array in readable form.')], 'java'),
B('jv4', 'Strings and StringBuilder', 'Clean input and build text efficiently.',
'''public class Main {
    public static void main(String[] args) {
        String raw = "  Misal Mission,200  ";
        String[] parts = raw.trim().split(",");
        String title = parts[0];
        int price = Integer.parseInt(parts[1]);
        StringBuilder code = new StringBuilder();
        for (String word : title.split(" ")) {
            code.append(word.charAt(0));
        }
        code.append("-").append(price);
        System.out.println(title.toUpperCase() + " " + code);
        System.out.println("misal".equalsIgnoreCase("MISAL"));
    }
}''',
[('String[] parts = raw.trim().split(",");', 'Trim the text and split it on the comma.'),
 ('int price = Integer.parseInt(parts[1]);', 'Turn the second part into an int.'),
 ('code.append(word.charAt(0));', 'Add the first letter of each word.'),
 ('StringBuilder code = new StringBuilder();', 'Create an empty StringBuilder.'),
 ('System.out.println("misal".equalsIgnoreCase("MISAL"));', 'Compare two strings ignoring case.')], 'java'),
B('jv5', 'Methods and overloading', 'Static methods with overloading instead of default values.',
'''public class Main {
    static double priceWithTax(double price) {
        return priceWithTax(price, 18);
    }

    static double priceWithTax(double price, int tax) {
        return price * (100 + tax) / 100;
    }

    static boolean isWeekend(String day) {
        return day.equals("SAT") || day.equals("SUN");
    }

    public static void main(String[] args) {
        System.out.println(priceWithTax(200));
        System.out.println(priceWithTax(200, 5));
        System.out.println(isWeekend("SUN") + " " + isWeekend("MON"));
    }
}''',
[('static double priceWithTax(double price, int tax) {', 'Declare the two-parameter version.'),
 ('return priceWithTax(price, 18);', 'Call the other version with tax 18.'),
 ('return price * (100 + tax) / 100;', 'Return the price with tax added.'),
 ('return day.equals("SAT") || day.equals("SUN");', 'Return true for SAT or SUN.'),
 ('static boolean isWeekend(String day) {', 'Declare a method that returns a boolean.')], 'java'),
B('jv6', 'Ticket class', 'Fields, constructor, getter and toString.',
'''public class Main {
    static class Ticket {
        private final String movie;
        private int seats;

        Ticket(String movie, int seats) {
            this.movie = movie;
            this.seats = seats;
        }

        int getSeats() { return seats; }

        void addSeat() { seats++; }

        @Override
        public String toString() {
            return movie + " x" + seats;
        }
    }

    public static void main(String[] args) {
        Ticket t = new Ticket("Zopun Za", 2);
        t.addSeat();
        System.out.println(t + " (" + t.getSeats() + ")");
    }
}''',
[('Ticket(String movie, int seats) {', 'Write the constructor.'),
 ('this.movie = movie;', 'Store the movie parameter in the field.'),
 ('private final String movie;', 'A private field that is set once.'),
 ('public String toString() {', 'Override toString.'),
 ('Ticket t = new Ticket("Zopun Za", 2);', 'Create a ticket for 2 seats.')], 'java'),
B('jv7', 'Interface and polymorphism', 'Different ticket prices behind one interface.',
'''import java.util.List;

public class Main {
    interface Payable {
        double amount();
    }

    record Regular(int base) implements Payable {
        public double amount() { return base; }
    }

    record Vip(int base) implements Payable {
        public double amount() { return base * 1.5 + 50; }
    }

    public static void main(String[] args) {
        List<Payable> cart = List.of(new Regular(180), new Vip(180));
        double total = 0;
        for (Payable p : cart) {
            total += p.amount();
        }
        System.out.println("Total " + total);
    }
}''',
[('interface Payable {', 'Declare the Payable interface.'),
 ('double amount();', 'Declare the method every Payable must have.'),
 ('record Vip(int base) implements Payable {', 'A Vip record that implements Payable.'),
 ('for (Payable p : cart) {', 'Loop over the cart as Payables.'),
 ('total += p.amount();', 'Add each item\'s amount (polymorphism picks the right one).')], 'java'),
B('jv8', 'ArrayList and HashMap', 'Collect bookings and count them per movie.',
'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<String> bookings = new ArrayList<>();
        bookings.add("Misal Mission");
        bookings.add("Zopun Za");
        bookings.add("Misal Mission");
        Map<String, Integer> counts = new TreeMap<>();
        for (String movie : bookings) {
            counts.put(movie, counts.getOrDefault(movie, 0) + 1);
        }
        Set<String> unique = new HashSet<>(bookings);
        for (Map.Entry<String, Integer> e : counts.entrySet()) {
            System.out.println(e.getKey() + " = " + e.getValue());
        }
        System.out.println(bookings.size() + " bookings, " + unique.size() + " movies");
    }
}''',
[('List<String> bookings = new ArrayList<>();', 'Create an empty ArrayList of Strings.'),
 ('counts.put(movie, counts.getOrDefault(movie, 0) + 1);', 'Add 1 to the movie\'s count (0 if new).'),
 ('Set<String> unique = new HashSet<>(bookings);', 'Make a set of the different movies.'),
 ('for (Map.Entry<String, Integer> e : counts.entrySet()) {', 'Loop over the map entries.'),
 ('bookings.add("Zopun Za");', 'Add "Zopun Za" to the list.')], 'java'),
B('jv9', 'Exceptions', 'Validate input and handle errors with try/catch/finally.',
'''public class Main {
    static int parseSeats(String text) {
        int n = Integer.parseInt(text);
        if (n <= 0) throw new IllegalArgumentException("seats must be positive");
        return n;
    }

    public static void main(String[] args) {
        for (String input : new String[]{"2", "abc", "-1"}) {
            try {
                System.out.println("ok " + parseSeats(input));
            } catch (NumberFormatException e) {
                System.out.println("not a number: " + input);
            } catch (IllegalArgumentException e) {
                System.out.println(e.getMessage());
            } finally {
                System.out.println("checked " + input);
            }
        }
    }
}''',
[('if (n <= 0) throw new IllegalArgumentException("seats must be positive");', 'Throw for zero or negative seats.'),
 ('} catch (NumberFormatException e) {', 'Catch text that is not a number (most specific first).'),
 ('} finally {', 'Add the block that always runs.'),
 ('int n = Integer.parseInt(text);', 'Convert the text to an int.'),
 ('System.out.println(e.getMessage());', 'Print the exception message.')], 'java'),
B('jv10', 'Streams report', 'Filter, map, group and sum with streams.',
'''import java.util.*;
import java.util.stream.*;

public class Main {
    record Movie(String title, String genre, int price) {}

    public static void main(String[] args) {
        List<Movie> movies = List.of(
            new Movie("Misal Mission", "Action", 200),
            new Movie("Zopun Za", "Comedy", 180),
            new Movie("Shadow Clone", "Action", 240));
        List<String> action = movies.stream()
            .filter(m -> m.genre().equals("Action"))
            .map(Movie::title)
            .toList();
        int total = movies.stream().mapToInt(Movie::price).sum();
        Map<String, Long> perGenre = movies.stream()
            .collect(Collectors.groupingBy(Movie::genre, TreeMap::new, Collectors.counting()));
        System.out.println(action + " " + total + " " + perGenre);
    }
}''',
[('.filter(m -> m.genre().equals("Action"))', 'Keep only Action movies.'),
 ('.map(Movie::title)', 'Turn each movie into its title.'),
 ('int total = movies.stream().mapToInt(Movie::price).sum();', 'Sum all prices.'),
 ('.collect(Collectors.groupingBy(Movie::genre, TreeMap::new, Collectors.counting()));', 'Count movies per genre in a sorted map.'),
 ('record Movie(String title, String genre, int price) {}', 'Declare the Movie record.')], 'java'),
B('jv11', 'Sorting with Comparator', 'Sort by several keys.',
'''import java.util.*;

public class Main {
    record Show(String title, int price, double rating) {}

    public static void main(String[] args) {
        List<Show> shows = new ArrayList<>(List.of(
            new Show("Misal Mission", 200, 4.2),
            new Show("Zopun Za", 180, 4.5),
            new Show("Back Lagadungi", 180, 3.9)));
        shows.sort(Comparator.comparing(Show::price).thenComparing(Show::title));
        System.out.println(shows.get(0).title() + ", " + shows.get(1).title());
        shows.sort(Comparator.comparing(Show::rating).reversed());
        System.out.println("Best: " + shows.get(0).title());
    }
}''',
[('shows.sort(Comparator.comparing(Show::price).thenComparing(Show::title));', 'Sort by price, then by title.'),
 ('shows.sort(Comparator.comparing(Show::rating).reversed());', 'Sort by rating, highest first.'),
 ('List<Show> shows = new ArrayList<>(List.of(', 'Make a mutable list from List.of.'),
 ('System.out.println("Best: " + shows.get(0).title());', 'Print the first show\'s title.')], 'java'),
B('jv12', 'Enum and Optional', 'Safe lookups and a switch on an enum.',
'''import java.util.*;

public class Main {
    enum Genre { ACTION, COMEDY, DRAMA }
    record Movie(int id, String title, Genre genre) {}

    static Optional<Movie> find(List<Movie> movies, int id) {
        return movies.stream().filter(m -> m.id() == id).findFirst();
    }

    public static void main(String[] args) {
        List<Movie> movies = List.of(new Movie(1, "Misal Mission", Genre.ACTION), new Movie(2, "Zopun Za", Genre.COMEDY));
        String title = find(movies, 9).map(Movie::title).orElse("not found");
        String tag = switch (movies.get(1).genre()) {
            case ACTION -> "💥";
            case COMEDY -> "🤣";
            default -> "🎭";
        };
        System.out.println(title + " " + tag);
    }
}''',
[('enum Genre { ACTION, COMEDY, DRAMA }', 'Declare the Genre enum.'),
 ('return movies.stream().filter(m -> m.id() == id).findFirst();', 'Return the first movie with that id as an Optional.'),
 ('String title = find(movies, 9).map(Movie::title).orElse("not found");', 'Get the title, or "not found" if missing.'),
 ('case COMEDY -> "🤣";', 'Map COMEDY to the laughing emoji.'),
 ('static Optional<Movie> find(List<Movie> movies, int id) {', 'Declare a method that returns Optional<Movie>.')], 'java'),
B('jv13', 'Inheritance and abstract class', 'Shared code in an abstract parent.',
'''public class Main {
    static abstract class Ticket {
        protected final int base;
        Ticket(int base) { this.base = base; }
        abstract double price();
        String label() { return getClass().getSimpleName() + " ₹" + price(); }
    }

    static class Regular extends Ticket {
        Regular() { super(180); }
        double price() { return base; }
    }

    static class Recliner extends Ticket {
        Recliner() { super(180); }
        @Override
        double price() { return base * 2; }
    }

    public static void main(String[] args) {
        Ticket[] tickets = {new Regular(), new Recliner()};
        for (Ticket t : tickets) System.out.println(t.label());
    }
}''',
[('static abstract class Ticket {', 'Declare an abstract Ticket class.'),
 ('abstract double price();', 'Declare a method subclasses must implement.'),
 ('static class Recliner extends Ticket {', 'Make Recliner extend Ticket.'),
 ('Recliner() { super(180); }', 'Call the parent constructor with 180.'),
 ('double price() { return base * 2; }', 'Recliners cost double.')], 'java'),
B('jv14', 'Read a file with NIO', 'Write lines, read them back and count.',
'''import java.nio.file.*;
import java.util.List;

public class Main {
    public static void main(String[] args) throws Exception {
        Path file = Files.createTempFile("bookings", ".txt");
        Files.writeString(file, "C4,Misal Mission\\nC5,Zopun Za\\nC6,Misal Mission\\n");
        List<String> lines = Files.readAllLines(file);
        long misal = lines.stream().filter(l -> l.endsWith("Misal Mission")).count();
        System.out.println(lines.size() + " bookings, " + misal + " for Misal Mission");
        Files.delete(file);
    }
}''',
[('Path file = Files.createTempFile("bookings", ".txt");', 'Create a temporary file.'),
 ('List<String> lines = Files.readAllLines(file);', 'Read every line into a list.'),
 ('long misal = lines.stream().filter(l -> l.endsWith("Misal Mission")).count();', 'Count lines ending with Misal Mission.'),
 ('Files.delete(file);', 'Delete the file.'),
 ('public static void main(String[] args) throws Exception {', 'main declares that it may throw.')], 'java'),
B('jv15', 'Threads and atomic counter', 'Run tasks on virtual threads safely.',
'''import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        AtomicInteger sold = new AtomicInteger();
        try (ExecutorService pool = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 500; i++) {
                pool.submit(() -> sold.incrementAndGet());
            }
        }
        Future<Integer> answer = Executors.newSingleThreadExecutor().submit(() -> 6 * 7);
        System.out.println("Sold " + sold.get() + ", answer " + answer.get());
        System.exit(0);
    }
}''',
[('AtomicInteger sold = new AtomicInteger();', 'Create a thread-safe counter.'),
 ('try (ExecutorService pool = Executors.newVirtualThreadPerTaskExecutor()) {', 'Open a virtual-thread executor that closes itself.'),
 ('pool.submit(() -> sold.incrementAndGet());', 'Submit a task that adds 1.'),
 ('Future<Integer> answer = Executors.newSingleThreadExecutor().submit(() -> 6 * 7);', 'Submit a task that returns 42.'),
 ('System.out.println("Sold " + sold.get() + ", answer " + answer.get());', 'Print the count and wait for the answer.')], 'java'),
]

SQ = [
B('sq1', 'Top earners', 'Names and annual pay of the 3 best-paid employees (ties included).',
'''SELECT first_name || ' ' || last_name AS full_name,
       salary * 12 AS annual_pay
FROM employees
WHERE salary IS NOT NULL
ORDER BY salary DESC
FETCH FIRST 3 ROWS WITH TIES;''',
[('ORDER BY salary DESC', 'Sort from the highest salary.'),
 ('FETCH FIRST 3 ROWS WITH TIES;', 'Keep the top 3, plus anyone tied with the 3rd.'),
 ("SELECT first_name || ' ' || last_name AS full_name,", 'Join first and last name with a space.'),
 ('salary * 12 AS annual_pay', 'Yearly pay as annual_pay.'),
 ('WHERE salary IS NOT NULL', 'Skip rows with no salary.')], 'sql'),
B('sq2', 'Search and filter', 'IT or Sales staff earning 5000–10000 whose surname has a as 2nd letter.',
'''SELECT last_name, salary, department_id
FROM employees
WHERE salary BETWEEN 5000 AND 10000
  AND department_id IN (20, 30)
  AND last_name LIKE '_a%'
ORDER BY salary DESC, last_name;''',
[('WHERE salary BETWEEN 5000 AND 10000', 'Salary from 5000 to 10000 inclusive.'),
 ("  AND last_name LIKE '_a%'", 'Second letter is a.'),
 ('  AND department_id IN (20, 30)', 'Department 20 or 30.'),
 ('ORDER BY salary DESC, last_name;', 'Highest salary first, ties by name.')], 'sql'),
B('sq3', 'Formatted HR report', 'Character, date and conversion functions.',
'''SELECT INITCAP(first_name) AS name,
       UPPER(SUBSTR(last_name, 1, 3)) AS code,
       TO_CHAR(hire_date, 'DD-MON-YYYY') AS hired,
       ROUND(MONTHS_BETWEEN(SYSDATE, hire_date) / 12) AS years,
       NVL(commission_pct, 0) AS comm
FROM employees
ORDER BY hire_date;''',
[("TO_CHAR(hire_date, 'DD-MON-YYYY') AS hired,", 'Show the hire date like 05-MAR-2019.'),
 ('NVL(commission_pct, 0) AS comm', 'Replace a NULL commission with 0.'),
 ('UPPER(SUBSTR(last_name, 1, 3)) AS code,', 'First 3 letters of the surname in capitals.'),
 ('ROUND(MONTHS_BETWEEN(SYSDATE, hire_date) / 12) AS years,', 'Whole years since hiring.'),
 ('SELECT INITCAP(first_name) AS name,', 'Start the SELECT with the first name, capital first letter.')], 'sql'),
B('sq4', 'Salary bands', 'Label each employee with CASE and DECODE.',
'''SELECT last_name,
       CASE WHEN salary >= 15000 THEN 'High'
            WHEN salary >= 6000 THEN 'Mid'
            ELSE 'Low' END AS band,
       DECODE(department_id, 20, 'Sales', 30, 'IT', 'Other') AS dept,
       NVL2(commission_pct, 'SAL+COMM', 'SAL') AS income
FROM employees;''',
[("CASE WHEN salary >= 15000 THEN 'High'", 'Start a CASE: 15000+ is High.'),
 ("ELSE 'Low' END AS band,", 'Everything else is Low; end the CASE.'),
 ("DECODE(department_id, 20, 'Sales', 30, 'IT', 'Other') AS dept,", 'Map 20 → Sales, 30 → IT, else Other.'),
 ("NVL2(commission_pct, 'SAL+COMM', 'SAL') AS income", 'SAL+COMM if there is a commission, else SAL.'),
 ("WHEN salary >= 6000 THEN 'Mid'", '6000+ is Mid.')], 'sql'),
B('sq5', 'Department summary', 'Group, count and filter groups.',
'''SELECT department_id,
       COUNT(*) AS staff,
       ROUND(AVG(salary)) AS avg_sal,
       MAX(salary) AS top_sal
FROM employees
WHERE department_id IS NOT NULL
GROUP BY department_id
HAVING COUNT(*) >= 2
ORDER BY avg_sal DESC;''',
[('GROUP BY department_id', 'One row per department.'),
 ('HAVING COUNT(*) >= 2', 'Keep departments with at least 2 people.'),
 ('COUNT(*) AS staff,', 'Count the rows in each group.'),
 ('ROUND(AVG(salary)) AS avg_sal,', 'Average salary, rounded.'),
 ('WHERE department_id IS NOT NULL', 'Skip people without a department.')], 'sql'),
B('sq6', 'Who works where', 'Inner join employees to departments.',
'''SELECT e.last_name, d.department_name, d.location
FROM employees e
JOIN departments d
  ON e.department_id = d.department_id
WHERE d.location = 'Pune'
ORDER BY d.department_name, e.last_name;''',
[('JOIN departments d', 'Join the departments table with alias d.'),
 ('  ON e.department_id = d.department_id', 'Match on department_id.'),
 ('FROM employees e', 'Start from employees with alias e.'),
 ("WHERE d.location = 'Pune'", 'Only Pune departments.')], 'sql'),
B('sq7', 'Everyone, even without a department', 'LEFT JOIN plus departments that have nobody.',
'''SELECT e.last_name, NVL(d.department_name, 'No department') AS dept
FROM employees e
LEFT JOIN departments d
  ON e.department_id = d.department_id
ORDER BY e.last_name;
SELECT d.department_name
FROM departments d
LEFT JOIN employees e ON e.department_id = d.department_id
WHERE e.employee_id IS NULL;''',
[('LEFT JOIN departments d', 'Keep every employee, even with no department.'),
 ("SELECT e.last_name, NVL(d.department_name, 'No department') AS dept", 'Show "No department" instead of NULL.'),
 ('WHERE e.employee_id IS NULL;', 'Keep departments with no matching employee.'),
 ('LEFT JOIN employees e ON e.department_id = d.department_id', 'Keep every department.')], 'sql'),
B('sq8', 'Managers (self join)', 'Show each employee next to their manager.',
'''SELECT w.last_name AS worker,
       m.last_name AS manager,
       w.salary - m.salary AS diff
FROM employees w
JOIN employees m
  ON w.manager_id = m.employee_id
ORDER BY manager, worker;''',
[('JOIN employees m', 'Join employees to itself as m.'),
 ('  ON w.manager_id = m.employee_id', 'The worker\'s manager_id is the manager\'s id.'),
 ('m.last_name AS manager,', 'The manager\'s surname as manager.'),
 ('w.salary - m.salary AS diff', 'Difference between worker and manager salary.')], 'sql'),
B('sq9', 'Above department average', 'Correlated subquery and a subquery with IN.',
'''SELECT last_name, salary, department_id
FROM employees e
WHERE salary > (SELECT AVG(salary)
                FROM employees
                WHERE department_id = e.department_id)
ORDER BY department_id;
SELECT last_name FROM employees
WHERE department_id IN (SELECT department_id FROM departments WHERE location = 'Pune');''',
[('WHERE salary > (SELECT AVG(salary)', 'Compare with an average from a subquery.'),
 ('                WHERE department_id = e.department_id)', 'Correlate: same department as the outer row.'),
 ("WHERE department_id IN (SELECT department_id FROM departments WHERE location = 'Pune');", 'Departments located in Pune (several rows → IN).'),
 ('FROM employees e', 'Give the outer table the alias e.')], 'sql'),
B('sq10', 'Set operators', 'Combine and compare id lists.',
'''SELECT department_id FROM departments
MINUS
SELECT department_id FROM employees;
SELECT department_id FROM departments
INTERSECT
SELECT department_id FROM employees;
SELECT location AS place FROM departments
UNION
SELECT job_id FROM employees
ORDER BY 1;''',
[('MINUS', 'Rows in the first query but not the second.'),
 ('INTERSECT', 'Rows found in both queries.'),
 ('UNION', 'Combine without duplicates.'),
 ('ORDER BY 1;', 'Sort the combined result by column 1.')], 'sql'),
B('sq11', 'Ranking with window functions', 'Rank by salary overall and within each department.',
'''SELECT last_name, department_id, salary,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS overall,
       ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) AS in_dept,
       SUM(salary) OVER (ORDER BY hire_date) AS running_total
FROM employees
ORDER BY overall;''',
[('DENSE_RANK() OVER (ORDER BY salary DESC) AS overall,', 'Rank by salary with no gaps after ties.'),
 ('ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) AS in_dept,', 'Number people within each department.'),
 ('SUM(salary) OVER (ORDER BY hire_date) AS running_total', 'Running total of salaries by hire date.'),
 ('ORDER BY overall;', 'Sort by the overall rank.')], 'sql'),
B('sq12', 'Second highest salary per department', 'Top-N per group with a subquery.',
'''SELECT department_id, last_name, salary
FROM (
  SELECT e.*, DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS r
  FROM employees e
  WHERE department_id IS NOT NULL
) ranked
WHERE r = 2
ORDER BY department_id;''',
[('SELECT e.*, DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS r', 'Rank salaries inside each department.'),
 ('WHERE r = 2', 'Keep only the second rank.'),
 (') ranked', 'Close the inline view and name it ranked.'),
 ('FROM (', 'Select from an inline view.')], 'sql'),
B('sq13', 'Insert, update, merge, rollback', 'Change data inside a transaction.',
'''INSERT INTO departments (department_id, department_name, location)
VALUES (50, 'Marketing', 'Pune');
UPDATE employees
SET salary = salary * 1.10
WHERE department_id = 30;
SAVEPOINT before_merge;
MERGE INTO employees e
USING (SELECT 105 AS id, 5500 AS sal FROM dual) s
ON (e.employee_id = s.id)
WHEN MATCHED THEN UPDATE SET e.salary = s.sal;
ROLLBACK TO SAVEPOINT before_merge;
COMMIT;''',
[("VALUES (50, 'Marketing', 'Pune');", 'Values for the new department.'),
 ('SET salary = salary * 1.10', 'Give a 10% raise.'),
 ('MERGE INTO employees e', 'Start a MERGE into employees.'),
 ('ROLLBACK TO SAVEPOINT before_merge;', 'Undo only the MERGE.'),
 ('WHEN MATCHED THEN UPDATE SET e.salary = s.sal;', 'When the id exists, update the salary.')], 'sql'),
B('sq14', 'Create tables with constraints', 'Build a bookings table with every kind of constraint.',
'''CREATE TABLE bookings (
  booking_id  NUMBER(6) CONSTRAINT bk_pk PRIMARY KEY,
  employee_id NUMBER(6) REFERENCES employees (employee_id) ON DELETE CASCADE,
  seats       NUMBER(2) DEFAULT 1 NOT NULL CHECK (seats BETWEEN 1 AND 10),
  code        VARCHAR2(10) UNIQUE,
  booked_at   TIMESTAMP DEFAULT SYSTIMESTAMP
);
CREATE INDEX bk_emp_idx ON bookings (employee_id);
CREATE SEQUENCE bk_seq START WITH 1000 INCREMENT BY 1;''',
[('  booking_id  NUMBER(6) CONSTRAINT bk_pk PRIMARY KEY,', 'A named primary key column.'),
 ('  seats       NUMBER(2) DEFAULT 1 NOT NULL CHECK (seats BETWEEN 1 AND 10),', 'Seats: default 1, required, 1 to 10.'),
 ('  employee_id NUMBER(6) REFERENCES employees (employee_id) ON DELETE CASCADE,', 'Foreign key that deletes bookings with the employee.'),
 ('CREATE INDEX bk_emp_idx ON bookings (employee_id);', 'Index the employee_id column.'),
 ('CREATE SEQUENCE bk_seq START WITH 1000 INCREMENT BY 1;', 'A sequence starting at 1000.')], 'sql'),
B('sq15', 'View and privileges', 'A safe view for analysts and the grants to use it.',
'''CREATE OR REPLACE VIEW it_staff AS
  SELECT employee_id, last_name, salary
  FROM employees
  WHERE department_id = 30
  WITH CHECK OPTION;
CREATE ROLE analyst;
GRANT SELECT ON it_staff TO analyst;
GRANT analyst TO izumi;
SELECT view_name FROM user_views;''',
[('CREATE OR REPLACE VIEW it_staff AS', 'Create (or replace) the view it_staff.'),
 ('  WITH CHECK OPTION;', 'Block changes that would move rows out of the view.'),
 ('GRANT SELECT ON it_staff TO analyst;', 'Let the analyst role read the view.'),
 ('GRANT analyst TO izumi;', 'Give the role to izumi.'),
 ('CREATE ROLE analyst;', 'Create a role named analyst.')], 'sql'),
]

BLOCKS = {'py': PY, 'js': JS, 'node': NODE, 'java': JV, 'sql': SQ}
