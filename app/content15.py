"""Gargey Codes: 🎮 Game code pack (v1.22).

12 complete programs implementing patterns that game studios and engines use every day: a fixed-timestep game loop,
AABB collision and resolution, a spatial hash, A* pathfinding, a state machine, an entity-component-system, object
pools, camera follow and easing, coyote time and jump buffering (JavaScript), plus data-oriented particles, a quadtree
and generational entity handles (C++). They are original teaching implementations of these well-known patterns, not
copies of any repository; 'ref' names open-source projects where the same ideas can be studied in production code.

Each block has 5 key lines (rewritten round by round), one explanation per code line ('~' = nothing new) and 2 practice
tasks. verify10.py runs every program (node / g++) and every task, and stores the output."""
from content7 import B
from content9 import T

BLOCKS, EXPL, TASKS = [], {}, []


def G(id, title, goal, ref, code, steps, lang, expl):
    b = B(id, title, goal, code, steps, lang)
    b['ref'], b['game'] = ref, True
    BLOCKS.append(b)
    EXPL[id] = [('' if l.strip() == '~' else l.strip()) for l in expl.strip('\n').split('\n')]


def GT(block, n, title, context, code, task, sol, checks, why, alts=(), wrong=(), lang='js'):
    t = T('%s_t%d' % (block, n), title, context, code, task, sol, checks, why, alts, wrong, lang)
    t['game'], t['group'] = True, block
    TASKS.append(t)


# ======================================================================================================
G('gm1', 'Fixed-timestep game loop', 'Run physics at a steady 60 updates per second whatever the frame rate, and draw smoothly in between.',
  'Glenn Fiedler\'s "Fix Your Timestep!" article; the game-loop chapter of Game Programming Patterns; Phaser and raylib main loops (github.com/phaserjs/phaser, github.com/raysan5/raylib).',
'''const STEP = 1 / 60;
let accumulator = 0;
let x = 0, prevX = 0;
const speed = 120;
function update(dt) {
  prevX = x;
  x += speed * dt;
}
function render(alpha) {
  const drawX = prevX + (x - prevX) * alpha;
  return drawX.toFixed(2);
}
const frameTimes = [0.016, 0.033, 0.008, 0.05];
for (const frame of frameTimes) {
  accumulator += Math.min(frame, 0.25);
  let steps = 0;
  while (accumulator >= STEP) {
    update(STEP);
    accumulator -= STEP;
    steps++;
  }
  console.log(`frame ${frame}s: ${steps} updates, draw at x=${render(accumulator / STEP)}`);
}''',
[('accumulator += Math.min(frame, 0.25);', 'Add this frame\'s time to the accumulator, capped at 0.25 s so a long pause cannot freeze the game.'),
 ('while (accumulator >= STEP) {', 'Run fixed updates for as long as at least one full step of time is stored.'),
 ('accumulator -= STEP;', 'Spend one step of stored time after each update.'),
 ('const drawX = prevX + (x - prevX) * alpha;', 'Blend the previous and current positions by alpha for smooth drawing.'),
 ('console.log(`frame ${frame}s: ${steps} updates, draw at x=${render(accumulator / STEP)}`);', 'Render with alpha = leftover time ÷ STEP.')], 'js',
'''STEP is the fixed physics time step: 1/60 of a second. Physics always moves in exactly this amount.
The accumulator stores real time that has passed but has not been simulated yet.
x is the object's position now; prevX is where it was one update ago (needed for smooth drawing).
The object moves at 120 pixels per second.
update moves the world forward by exactly dt seconds. Same input, same result: deterministic physics.
Remember the old position first…
…then move. 120 × 1/60 = 2 pixels per update.
~
render draws the world. alpha (0–1) says how far we are between the last two updates.
Linear interpolation (lerp): blend old and new positions, so motion looks smooth even at 144 Hz.
toFixed(2) just formats the number for printing.
~
Pretend frame times in seconds: 60 fps, a slow 30 fps frame, a fast 125 fps frame, and a 20 fps hitch.
The main loop: one pass per rendered frame.
Bank the frame time. Math.min caps it at 0.25 s so a debugger pause cannot cause thousands of updates ("spiral of death").
Count how many physics steps this frame needs.
While at least one whole step is banked…
…simulate one fixed step…
…and spend that time.
~
~
Draw with the leftover fraction. Slow frames run 2 updates, fast frames may run 0: speed stays correct either way.
~''')

GT('gm1', 1, 'Cap the frame time', 'A breakpoint paused the game for 3 seconds; the next frame would run 180 updates at once.',
   'const STEP = 1 / 60;\nlet accumulator = 0;\nconst frame = 3;\n@@\nconsole.log(Math.floor(accumulator / STEP));',
   'Add frame to accumulator, but never more than 0.25 seconds.',
   'accumulator += Math.min(frame, 0.25);',
   [(r'^accumulator\+=', 'Add to the accumulator with +=.'), (r'math\.min\(frame,0\.25\)|math\.min\(0\.25,frame\)', 'Cap it with Math.min(frame, 0.25).')],
   'Capping turns a 3 s hitch into 15 updates instead of 180, so the game slows down briefly instead of locking up.',
   alts=['accumulator += Math.min(0.25, frame);'], wrong=['accumulator += frame;', 'accumulator = Math.min(frame, 0.25);'])
GT('gm1', 2, 'Interpolate the drawing', 'Physics ran at 60 Hz but the screen is 144 Hz: draw between the last two positions.',
   'const prevX = 100, x = 102, alpha = 0.5;\n@@\nconsole.log(drawX);',
   'Store in drawX the position alpha of the way from prevX to x (linear interpolation).',
   'const drawX = prevX + (x - prevX) * alpha;',
   [(r'^(const|let) drawx=', 'Store it in drawX.'), (r'prevx\+\(x-prevx\)\*alpha', 'prevX + (x - prevX) * alpha')],
   'Halfway between 100 and 102 is 101. Without this, motion stutters when frames and updates do not line up.',
   alts=['const drawX = prevX * (1 - alpha) + x * alpha;'.replace('prevX * (1 - alpha) + x * alpha', 'prevX + (x - prevX) * alpha')], wrong=['const drawX = x;', 'const drawX = (prevX + x) * alpha;'])

# ======================================================================================================
G('gm2', 'AABB collision & push-out', 'Detect when two boxes overlap and push the player out along the shallowest side, like every 2D platformer.',
  'Phaser Arcade Physics bodies; Box2D\'s broad-phase AABBs (github.com/erincatto/box2d); the collision part of most 2D engines.',
'''function overlaps(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x &&
         a.y < b.y + b.h && a.y + a.h > b.y;
}
function resolve(player, wall) {
  const dx = (player.x + player.w / 2) - (wall.x + wall.w / 2);
  const dy = (player.y + player.h / 2) - (wall.y + wall.h / 2);
  const ox = (player.w + wall.w) / 2 - Math.abs(dx);
  const oy = (player.h + wall.h) / 2 - Math.abs(dy);
  if (ox < oy) player.x += dx > 0 ? ox : -ox;
  else player.y += dy > 0 ? oy : -oy;
}
const player = { x: 90, y: 40, w: 20, h: 20 };
const wall = { x: 100, y: 0, w: 50, h: 100 };
console.log("hit:", overlaps(player, wall));
resolve(player, wall);
console.log("pushed to x =", player.x, "| hit now:", overlaps(player, wall));''',
[('return a.x < b.x + b.w && a.x + a.w > b.x &&', 'On the x axis: a starts before b ends AND a ends after b starts.'),
 ('const dx = (player.x + player.w / 2) - (wall.x + wall.w / 2);', 'Distance between the two box centres on x.'),
 ('const ox = (player.w + wall.w) / 2 - Math.abs(dx);', 'How deep the boxes overlap on x: half-widths added, minus the centre distance.'),
 ('if (ox < oy) player.x += dx > 0 ? ox : -ox;', 'If the x overlap is smaller, push along x, away from the wall\'s centre.'),
 ('else player.y += dy > 0 ? oy : -oy;', 'Otherwise push along y.')], 'js',
'''AABB = Axis-Aligned Bounding Box: a rectangle that never rotates. Each box has x, y (top-left), w and h.
Two boxes overlap on x when each one starts before the other ends.
The same test on y. Both must be true for a collision. Four comparisons: this is why AABBs are so fast.
~
resolve pushes the player out of the wall by the smallest possible move.
Centre-to-centre distance on x (centre = x + w/2). Its sign says which side the player is on.
The same on y.
Overlap depth on x: if the boxes just touch, the half-widths add up to exactly the centre distance.
Overlap depth on y.
Push along the axis with the SMALLER overlap: that is the side the player really came from.
Otherwise push vertically (landing on top of a platform, hitting a ceiling).
~
A 20×20 player whose right side is 10 px inside…
…a tall wall starting at x = 100.
They overlap: true.
Resolve the collision.
The player is pushed left by 10 px to x = 80, just touching: no longer overlapping.''')

GT('gm2', 1, 'Point inside a box?', 'A mouse click hits a button if the point is inside its rectangle.',
   'const btn = { x: 10, y: 10, w: 100, h: 40 };\nfunction hit(px, py) {\n  @@\n}\nconsole.log(hit(50, 20), hit(5, 20), hit(50, 60));',
   'Return true when (px, py) is inside btn: x from btn.x to btn.x + btn.w, y from btn.y to btn.y + btn.h.',
   'return px >= btn.x && px <= btn.x + btn.w && py >= btn.y && py <= btn.y + btn.h;',
   [(r'^return ', 'Return the result.'), (r'px>=btn\.x', 'px >= btn.x'), (r'px<=btn\.x\+btn\.w', 'px <= btn.x + btn.w'), (r'py>=btn\.y', 'py >= btn.y'), (r'py<=btn\.y\+btn\.h', 'py <= btn.y + btn.h'), (r'&&.*&&.*&&', 'All four must hold: join with &&.')],
   'A point is a zero-size box, so it is the same AABB test: true false false.',
   wrong=['return px >= btn.x || px <= btn.x + btn.w || py >= btn.y || py <= btn.y + btn.h;'])
GT('gm2', 2, 'Overlap on y', 'Write the y half of the AABB test.',
   'const a = { y: 0, h: 10 }, b = { y: 5, h: 10 }, c = { y: 20, h: 5 };\nconst overlapY = (p, q) =>\n  @@\nconsole.log(overlapY(a, b), overlapY(a, c));',
   'Complete the arrow function: p starts before q ends AND p ends after q starts (vertically). End with a semicolon.',
   'p.y < q.y + q.h && p.y + p.h > q.y;',
   [(r'p\.y<q\.y\+q\.h', 'p.y < q.y + q.h'), (r'&&', 'Join with &&.'), (r'p\.y\+p\.h>q\.y', 'p.y + p.h > q.y')],
   'Separating axis idea: if the boxes are apart on ANY axis, they do not collide: true false.',
   wrong=['p.y < q.y && p.y + p.h > q.y + q.h;'])

# ======================================================================================================
G('gm3', 'Spatial hash grid', 'Find nearby enemies without checking every pair: bucket objects by grid cell.',
  'Broad-phase collision in engines (the "spatial partition" chapter of Game Programming Patterns); the grid/tree broad phases in Box2D and Phaser\'s arcade physics.',
'''const CELL = 64;
const grid = new Map();
const key = (cx, cy) => cx + "," + cy;
function insert(obj) {
  const cx = Math.floor(obj.x / CELL), cy = Math.floor(obj.y / CELL);
  const k = key(cx, cy);
  if (!grid.has(k)) grid.set(k, []);
  grid.get(k).push(obj);
}
function nearby(x, y) {
  const cx = Math.floor(x / CELL), cy = Math.floor(y / CELL);
  const found = [];
  for (let dx = -1; dx <= 1; dx++)
    for (let dy = -1; dy <= 1; dy++)
      found.push(...(grid.get(key(cx + dx, cy + dy)) || []));
  return found;
}
const enemies = [{ id: "bat", x: 10, y: 10 }, { id: "orc", x: 70, y: 20 }, { id: "boss", x: 900, y: 900 }];
enemies.forEach(insert);
console.log(nearby(30, 30).map(e => e.id));''',
[('const cx = Math.floor(obj.x / CELL), cy = Math.floor(obj.y / CELL);', 'Which grid cell the object is in: divide by the cell size and round down.'),
 ('if (!grid.has(k)) grid.set(k, []);', 'Create an empty bucket the first time a cell is used.'),
 ('grid.get(k).push(obj);', 'Drop the object into its cell\'s bucket.'),
 ('for (let dx = -1; dx <= 1; dx++)', 'Loop over the neighbouring cells on x (left, same, right).'),
 ('found.push(...(grid.get(key(cx + dx, cy + dy)) || []));', 'Add everything in that neighbour cell (or nothing if it is empty).')], 'js',
'''Cell size in pixels. Pick it near the size of a typical object.
A Map from "cx,cy" to the list of objects in that cell. Only used cells take memory (a sparse grid).
Turn two cell numbers into one Map key, like "1,0".
insert puts an object into the cell under its position.
Cell coordinates: floor(10 / 64) = 0. Every point inside the same 64×64 square gets the same cell.
The cell's key.
First object in this cell? Create its bucket.
Add the object.
~
nearby returns the objects in the 3×3 cells around a point.
The cell of the query point.
Results collect here.
Columns: left, same, right…
…rows: up, same, down. 9 cells in total.
Spread the bucket's objects into found. || [] handles cells that have nothing.
~
~
Three enemies; the boss is far away.
Insert each one.
Only nearby cells are searched, so the boss is never even looked at: ["bat", "orc"]. With 10 000 enemies this is the difference between 50 million checks and a few hundred.''')

GT('gm3', 1, 'Which cell?', 'An object at (130, 70) with 64-pixel cells.',
   'const CELL = 64;\nconst obj = { x: 130, y: 70 };\n@@\nconsole.log(cx, cy);',
   'Store the cell column in cx and the cell row in cy (one line, both with Math.floor).',
   'const cx = Math.floor(obj.x / CELL), cy = Math.floor(obj.y / CELL);',
   [(r'cx=math\.floor\(obj\.x/cell\)', 'cx = Math.floor(obj.x / CELL)'), (r'cy=math\.floor\(obj\.y/cell\)', 'cy = Math.floor(obj.y / CELL)')],
   '130 / 64 = 2.03 → column 2; 70 / 64 = 1.09 → row 1. Math.round would put objects in the wrong cell half the time.',
   wrong=['const cx = Math.round(obj.x / CELL), cy = Math.round(obj.y / CELL);', 'const cx = obj.x / CELL, cy = obj.y / CELL;'])
GT('gm3', 2, 'Bucket on first use', 'The grid is a Map of cell keys to arrays.',
   'const grid = new Map();\nfunction add(k, obj) {\n  @@\n  grid.get(k).push(obj);\n}\nadd("0,0", "bat"); add("0,0", "orc");\nconsole.log(grid.get("0,0"));',
   'If grid has no entry for k yet, set it to an empty array (one line).',
   'if (!grid.has(k)) grid.set(k, []);',
   [(r'^if\(!grid\.has\(k\)\)', 'if (!grid.has(k))'), (r'grid\.set\(k,\[\]\);?$', 'grid.set(k, []);')],
   'Without the check, the second add would replace the bucket and lose "bat": ["bat", "orc"].',
   wrong=['grid.set(k, []);'])

# ======================================================================================================
G('gm4', 'A* pathfinding', 'Find the shortest route for an enemy through a maze, the way most games move their AI.',
  'PathFinding.js (github.com/qiao/PathFinding.js); Unity and Godot navigation (AStar2D in github.com/godotengine/godot); Red Blob Games\' A* guide.',
'''const map = [
  "S..#....",
  ".#.#.##.",
  ".#...#..",
  "...#...G",
];
const H = map.length, W = map[0].length;
const find = ch => { for (let y = 0; y < H; y++) { const x = map[y].indexOf(ch); if (x >= 0) return [x, y]; } };
const [sx, sy] = find("S"), [gx, gy] = find("G");
const h = (x, y) => Math.abs(x - gx) + Math.abs(y - gy);
const open = [{ x: sx, y: sy, g: 0, f: h(sx, sy) }];
const cost = new Map([[sx + "," + sy, 0]]);
const came = new Map();
while (open.length) {
  open.sort((a, b) => a.f - b.f);
  const cur = open.shift();
  if (cur.x === gx && cur.y === gy) break;
  for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
    const nx = cur.x + dx, ny = cur.y + dy, k = nx + "," + ny;
    if (nx < 0 || ny < 0 || nx >= W || ny >= H || map[ny][nx] === "#") continue;
    const g = cur.g + 1;
    if (g < (cost.get(k) ?? Infinity)) {
      cost.set(k, g);
      came.set(k, cur.x + "," + cur.y);
      open.push({ x: nx, y: ny, g, f: g + h(nx, ny) });
    }
  }
}
const path = [];
for (let k = gx + "," + gy; k; k = came.get(k)) path.unshift(k);
console.log("steps:", path.length - 1, "| route:", path.join(" "));''',
[('const h = (x, y) => Math.abs(x - gx) + Math.abs(y - gy);', 'The heuristic: Manhattan distance from (x, y) to the goal.'),
 ('open.sort((a, b) => a.f - b.f);', 'Put the most promising node (lowest f) first.'),
 ('if (nx < 0 || ny < 0 || nx >= W || ny >= H || map[ny][nx] === "#") continue;', 'Skip neighbours outside the map or inside a wall.'),
 ('if (g < (cost.get(k) ?? Infinity)) {', 'Only continue if this is the cheapest way found so far to that tile.'),
 ('open.push({ x: nx, y: ny, g, f: g + h(nx, ny) });', 'Queue the neighbour with f = cost so far + estimated cost left.')], 'js',
'''The level as text: S = start, G = goal, # = wall, . = floor.
~
~
~
~
~
Height and width of the grid.
Helper: find the x, y of a character in the map.
Start and goal coordinates.
Heuristic h: Manhattan distance (moves up/down/left/right). It never overestimates, so A* still finds the shortest path.
The open list: tiles to explore, each with g (steps from start) and f = g + h (estimated total).
cost remembers the cheapest known g for each tile.
came remembers which tile we came from, to rebuild the path at the end.
Keep exploring while there are tiles to try.
Sort by f so the best-looking tile is first. (Real games use a binary heap here; sorting keeps the idea simple.)
Take that tile.
Reached the goal: stop.
Try the four neighbours.
Neighbour position and its Map key.
Outside the map or a wall? Skip it.
Moving costs 1 step.
Is this a cheaper way to reach the neighbour than any found before?
Record the new cost…
…and where we came from…
…and queue it with its score.
~
~
~
Rebuild the path backwards from the goal…
…following came until the start (which has no parent).
The number of steps and the route of tiles.''')

GT('gm4', 1, 'Manhattan heuristic', 'Units move only up, down, left and right.',
   'const gx = 7, gy = 3;\n@@\nconsole.log(h(0, 0), h(7, 3));',
   'Create an arrow function h(x, y) that returns the Manhattan distance to (gx, gy).',
   'const h = (x, y) => Math.abs(x - gx) + Math.abs(y - gy);',
   [(r'^(const|let) h=\(x,y\)=>', 'const h = (x, y) => ...'), (r'math\.abs\(x-gx\)', 'Math.abs(x - gx)'), (r'\+math\.abs\(y-gy\)', '+ Math.abs(y - gy)')],
   'For 4-way movement, the Manhattan distance never overestimates the real cost, so A* stays exact: 10 0.',
   alts=['const h = (x, y) => Math.abs(gx - x) + Math.abs(gy - y);'.replace('Math.abs(gx - x) + Math.abs(gy - y)', 'Math.abs(x - gx) + Math.abs(y - gy)')], wrong=['const h = (x, y) => (x - gx) + (y - gy);', 'const h = (x, y) => Math.max(Math.abs(x - gx), Math.abs(y - gy));'])
GT('gm4', 2, 'Skip walls and edges', 'The neighbour (nx, ny) must be inside the W×H map and not a "#".',
   'const map = ["..#", "..."];\nconst H = 2, W = 3;\nconst ok = [];\nfor (const [nx, ny] of [[2, 0], [3, 1], [1, 1], [-1, 0]]) {\n  @@\n  ok.push(nx + "," + ny);\n}\nconsole.log(ok);',
   'Skip (continue) when nx or ny is outside the map or map[ny][nx] is "#" (one line).',
   'if (nx < 0 || ny < 0 || nx >= W || ny >= H || map[ny][nx] === "#") continue;',
   [(r'nx<0', 'nx < 0'), (r'ny<0', 'ny < 0'), (r'nx>=w', 'nx >= W'), (r'ny>=h', 'ny >= H'), (r'map\[ny\]\[nx\]==="#"', 'map[ny][nx] === "#" (row first, then column)'), (r'continue;?$', 'continue;')],
   'Check the bounds BEFORE reading map[ny][nx], or you index outside the array. Only "1,1" survives.',
   wrong=['if (map[nx][ny] === "#") continue;'])

# ======================================================================================================
G('gm5', 'Player state machine', 'Keep idle, run and jump logic separate, with enter actions, like a Phaser or Unity character controller.',
  'The State chapter of Game Programming Patterns; Unity Animator state machines; Godot\'s AnimationTree; Gargey: Mayhem\'s own player states.',
'''class StateMachine {
  constructor(states, initial) {
    this.states = states;
    this.current = initial;
    this.states[initial].enter?.();
  }
  change(next) {
    if (next === this.current) return;
    this.states[this.current].exit?.();
    this.current = next;
    this.states[next].enter?.();
  }
  update(input) {
    const next = this.states[this.current].update(input);
    if (next) this.change(next);
  }
}
const player = new StateMachine({
  idle: { enter: () => console.log("idle"), update: i => i.jump ? "jump" : i.move ? "run" : null },
  run: { enter: () => console.log("run"), update: i => i.jump ? "jump" : !i.move ? "idle" : null },
  jump: { enter: () => console.log("jump!"), update: i => i.grounded ? "idle" : null },
}, "idle");
for (const input of [{ move: true }, { move: true, jump: true }, { move: true }, { grounded: true }])
  player.update(input);''',
[('this.states[initial].enter?.();', 'Run the starting state\'s enter action, if it has one.'),
 ('if (next === this.current) return;', 'Changing to the state you are already in does nothing.'),
 ('this.states[this.current].exit?.();', 'Let the old state clean up (stop a sound, reset a timer).'),
 ('const next = this.states[this.current].update(input);', 'Ask only the CURRENT state what to do with this input.'),
 ('if (next) this.change(next);', 'If it named a new state, switch to it.')], 'js',
'''A reusable finite state machine (FSM): the character is in exactly one state at a time.
The constructor takes all states and the name of the first one.
Keep the table of states.
Remember the current state's name.
Run the first state's enter action. ?.() calls it only if it exists.
~
change moves to another state.
Ignore "change" to the same state, so enter does not fire every frame.
The old state's exit runs first…
…switch…
…then the new state's enter (start an animation, play a sound).
~
update runs once per frame with this frame's input.
The current state alone decides: no giant if/else over every state.
A returned name means "switch"; null means "stay".
~
~
Build the player's machine.
Idle: jump if jump is pressed, run if moving, else stay.
Run: jump, or go back to idle when movement stops.
Jump: in the air you cannot start running; landing returns to idle.
Start in idle (prints "idle").
Four frames of input: move, move + jump, move in the air, land.
Prints run, jump!, (nothing: jump ignores move), idle. Each state only knows its own rules.''')

GT('gm5', 1, 'Ignore same-state changes', 'Calling change("run") every frame while running restarts the run animation each frame.',
   'class FSM {\n  constructor() { this.current = "idle"; this.enters = 0; }\n  change(next) {\n    @@\n    this.current = next;\n    this.enters++;\n  }\n}\nconst f = new FSM();\nf.change("run"); f.change("run"); f.change("run");\nconsole.log(f.current, f.enters);',
   'Return early when next is the same as this.current (one line).',
   'if (next === this.current) return;',
   [(r'^if\(next===this\.current\)return;?$', 'if (next === this.current) return;')],
   'Enter runs once instead of three times: run 1.',
   alts=['if (this.current === next) return;'.replace('this.current === next', 'next === this.current')], wrong=['if (next !== this.current) return;'])
GT('gm5', 2, 'Let the current state decide', 'Each state object has an update(input) that returns the next state name or null.',
   'const states = { idle: { update: i => i.move ? "run" : null }, run: { update: i => i.move ? null : "idle" } };\nlet current = "idle";\nfor (const input of [{ move: true }, { move: true }, {}]) {\n  @@\n  if (next) current = next;\n  console.log(current);\n}',
   'Store in next what the current state\'s update returns for input.',
   'const next = states[current].update(input);',
   [(r'^(const|let) next=states\[current\]\.update\(input\);?$', 'const next = states[current].update(input);')],
   'Looking the state up by name replaces a long if/else chain: run run idle.',
   wrong=['const next = states.idle.update(input);'])

# ======================================================================================================
G('gm6', 'Entity-Component-System (ECS)', 'Build game objects from data components and run behaviour in systems, the way Unity DOTS, Bevy and many engines do.',
  'bitECS (github.com/NateTheGreatt/bitECS) and EnTT (github.com/skypjack/entt); Unity DOTS; Bevy (github.com/bevyengine/bevy).',
'''let nextId = 0;
const position = new Map(), velocity = new Map(), health = new Map();
function createEntity(components) {
  const id = nextId++;
  if (components.position) position.set(id, components.position);
  if (components.velocity) velocity.set(id, components.velocity);
  if (components.health) health.set(id, components.health);
  return id;
}
function movementSystem(dt) {
  for (const [id, vel] of velocity) {
    const pos = position.get(id);
    if (!pos) continue;
    pos.x += vel.x * dt;
    pos.y += vel.y * dt;
  }
}
function damageSystem(amount) {
  for (const [id, hp] of health) {
    hp.value -= amount;
    if (hp.value <= 0) {
      health.delete(id);
      velocity.delete(id);
      console.log(`entity ${id} destroyed`);
    }
  }
}
const hero = createEntity({ position: { x: 0, y: 0 }, velocity: { x: 10, y: 0 }, health: { value: 100 } });
const rock = createEntity({ position: { x: 5, y: 5 } });
const slime = createEntity({ position: { x: 50, y: 0 }, velocity: { x: -5, y: 0 }, health: { value: 20 } });
movementSystem(0.5);
damageSystem(25);
console.log(position.get(hero), position.get(rock), health.has(slime));''',
[('const id = nextId++;', 'An entity is just a new number.'),
 ('if (components.velocity) velocity.set(id, components.velocity);', 'Store the velocity component, if this entity has one.'),
 ('for (const [id, vel] of velocity) {', 'The movement system visits only entities that HAVE a velocity.'),
 ('pos.x += vel.x * dt;', 'Move along x by velocity × time.'),
 ('if (hp.value <= 0) {', 'When health runs out, the entity is destroyed.')], 'js',
'''Entities are only ids: the next free number.
One Map per component type: id → data. No classes, no inheritance trees.
createEntity attaches whatever components you pass.
Take a new id (nextId++ returns the old value, then adds 1).
Has a position? Store it under this id.
Has a velocity? Store it.
Has health? Store it.
The caller gets the id back.
~
A system is a function that runs one behaviour over every entity with the right components.
Loop over everything that can move.
Moving also needs a position.
No position? Skip (an entity can have any mix of components).
Update x…
…and y.
~
~
The damage system hits everything that has health.
Visit only entities that HAVE a health component.
Lose health.
Dead?
Remove its health…
…and its velocity, so it stops moving.
Report it.
~
~
~
The hero: position, velocity and health.
A rock: only a position, so no system ever moves or damages it.
A slime with 20 health.
Half a second of movement: the hero moves 5 px right, the slime 2.5 px left.
25 damage destroys the slime ("entity 2 destroyed").
{ x: 5, y: 0 } { x: 5, y: 5 } false. New behaviour = a new component + a new system, without touching old code.''')

GT('gm6', 1, 'A new entity id', 'Entities are just numbers handed out in order.',
   'let nextId = 0;\nfunction createEntity() {\n  @@\n  return id;\n}\nconsole.log(createEntity(), createEntity(), nextId);',
   'Store the current nextId in id and increase nextId by one, in one line.',
   'const id = nextId++;',
   [(r'^(const|let) id=nextid\+\+;?$', 'const id = nextId++; (post-increment returns the old value)')],
   'nextId++ gives the old value, then adds 1: 0 1 2. ++nextId would start at 1.',
   wrong=['const id = ++nextId;', 'const id = nextId;'])
GT('gm6', 2, 'A gravity system', 'Add gravity to every entity that has a velocity.',
   'const velocity = new Map([[0, { x: 1, y: 0 }], [3, { x: 0, y: -5 }]]);\nfunction gravitySystem(dt) {\n  @@\n}\ngravitySystem(0.5);\nconsole.log([...velocity.values()]);',
   'Loop over velocity with for...of, destructuring [id, vel], and add 10 * dt to vel.y (one line).',
   'for (const [id, vel] of velocity) vel.y += 10 * dt;',
   [(r'^for\(const\[\w+,vel\]of velocity\)', 'for (const [id, vel] of velocity)'), (r'vel\.y\+=10\*dt;?$', 'vel.y += 10 * dt;')],
   'Iterating a Map gives [key, value] pairs. Only entities WITH a velocity are touched: y becomes 5 and 0.',
   alts=['for (const [, vel] of velocity) vel.y += 10 * dt;'.replace('[, vel]', '[id, vel]')], wrong=['for (const vel of velocity) vel.y += 10 * dt;'])

# ======================================================================================================
G('gm7', 'Object pool for bullets', 'Reuse bullet objects instead of creating thousands, so the garbage collector never stutters the game.',
  'The Object Pool chapter of Game Programming Patterns; Phaser Groups with maxSize (github.com/phaserjs/phaser); Unity\'s ObjectPool<T>.',
'''class Pool {
  constructor(create, size) {
    this.create = create;
    this.free = [];
    for (let i = 0; i < size; i++) this.free.push(create());
    this.created = size;
  }
  get() {
    if (this.free.length === 0) {
      this.created++;
      return this.create();
    }
    return this.free.pop();
  }
  release(obj) {
    obj.active = false;
    this.free.push(obj);
  }
}
const bullets = new Pool(() => ({ x: 0, y: 0, active: false }), 3);
const live = [];
for (let shot = 0; shot < 5; shot++) {
  const b = bullets.get();
  Object.assign(b, { x: 0, y: shot * 10, active: true });
  live.push(b);
  if (live.length > 2) bullets.release(live.shift());
}
console.log("objects ever created:", bullets.created, "| free now:", bullets.free.length);''',
[('for (let i = 0; i < size; i++) this.free.push(create());', 'Create all the objects up front, during loading.'),
 ('if (this.free.length === 0) {', 'If the pool is empty, we have to make a new object.'),
 ('return this.free.pop();', 'Otherwise hand out an object that is waiting in the pool.'),
 ('this.free.push(obj);', 'Put a released object back into the pool for reuse.'),
 ('if (live.length > 2) bullets.release(live.shift());', 'When more than 2 bullets are flying, the oldest one goes back to the pool.')], 'js',
'''A pool keeps spare objects ready instead of creating and throwing them away.
It takes a factory function and how many objects to prepare.
Remember the factory for emergencies.
free holds the objects waiting to be used.
Make them all now, while the level loads, not in the middle of a fight.
Count every object ever made.
~
get hands out an object.
Pool empty?
Count the extra object…
…and create one (better than crashing; a real game might also log a warning).
~
pop takes the last free object: O(1), no allocation.
~
release returns an object when the bullet hits something or leaves the screen.
Mark it inactive so update/draw code skips it.
Back into the pool.
~
~
A pool of 3 bullets.
Bullets currently flying.
Fire 5 shots.
Take a bullet from the pool.
Reset its fields (a reused object keeps old values, so always reinitialise).
It is now flying.
Only 2 bullets may fly at once: recycle the oldest.
~
5 shots, but still only 3 objects ever created, and 1 waiting: no garbage for the collector to clean up mid-fight.''')

GT('gm7', 1, 'Take from the pool', 'The pool has spare objects in this.free.',
   'class Pool {\n  constructor() { this.free = [{ id: 1 }, { id: 2 }]; }\n  get() {\n    @@\n  }\n}\nconst p = new Pool();\nconsole.log(p.get().id, p.free.length);',
   'Return the last object from this.free, removing it (O(1)).',
   'return this.free.pop();',
   [(r'^return this\.free\.pop\(\);?$', 'return this.free.pop();')],
   'pop is O(1); shift would move every other item and is O(n): 2 1.',
   wrong=['return this.free[0];', 'return this.free.shift();'])
GT('gm7', 2, 'Recycle a bullet', 'A bullet left the screen.',
   'const free = [];\nfunction release(obj) {\n  @@\n  free.push(obj);\n}\nconst b = { active: true };\nrelease(b);\nconsole.log(b.active, free.length);',
   'Mark obj as no longer active (one line).',
   'obj.active = false;',
   [(r'^obj\.active=false;?$', 'obj.active = false;')],
   'Update and draw loops skip inactive objects; forgetting this draws "ghost" bullets: false 1.',
   wrong=['obj = null;', 'delete obj.active;'])

# ======================================================================================================
G('gm8', 'Camera follow & easing', 'A camera that ignores small moves (deadzone), glides after the player (lerp), and eased tweens for UI.',
  'Phaser\'s camera startFollow with lerp and deadzone, and its tween easing functions (github.com/phaserjs/phaser); Robert Penner\'s easing equations.',
'''const lerp = (a, b, t) => a + (b - a) * t;
const easeOutQuad = t => 1 - (1 - t) * (1 - t);
const camera = { x: 0, deadzone: 40, smoothing: 0.2 };
function follow(targetX) {
  const offset = targetX - camera.x;
  if (Math.abs(offset) <= camera.deadzone) return;
  const goal = targetX - Math.sign(offset) * camera.deadzone;
  camera.x = lerp(camera.x, goal, camera.smoothing);
}
for (const px of [10, 30, 120, 160, 200, 200, 200]) {
  follow(px);
  console.log(`player ${px} -> camera ${camera.x.toFixed(1)}`);
}
for (let i = 0; i <= 4; i++) console.log("tween", i / 4, "->", Math.round(lerp(0, 100, easeOutQuad(i / 4))));''',
[('const lerp = (a, b, t) => a + (b - a) * t;', 'Linear interpolation: t = 0 gives a, t = 1 gives b.'),
 ('const easeOutQuad = t => 1 - (1 - t) * (1 - t);', 'Ease-out: fast at the start, slowing down at the end.'),
 ('if (Math.abs(offset) <= camera.deadzone) return;', 'Inside the deadzone the camera does not move at all.'),
 ('const goal = targetX - Math.sign(offset) * camera.deadzone;', 'Aim so the player sits on the edge of the deadzone.'),
 ('camera.x = lerp(camera.x, goal, camera.smoothing);', 'Move 20% of the way to the goal each frame: a smooth glide.')], 'js',
'''lerp blends two numbers. t = 0.5 gives the middle. The most used helper in game code.
An easing curve: reshapes t (0–1) so motion starts fast and lands softly.
The camera: position, a 40 px deadzone, and 20% smoothing per frame.
follow is called once per frame with the player's x.
How far the player is from the camera centre.
Small moves (breathing, tiny steps) do not shake the screen.
Where the camera should be: just enough to put the player back on the deadzone edge.
Glide towards it instead of snapping. Smaller smoothing = lazier camera.
~
Simulate the player moving right.
Update the camera…
…and print it.
~
Ease-out tween from 0 to 100 in 5 steps: 0, 44, 75, 94, 100: big steps first, gentle landing.''')

GT('gm8', 1, 'Lerp', 'Every camera, tween and health bar uses linear interpolation.',
   '@@\nconsole.log(lerp(0, 100, 0.25), lerp(10, 20, 1));',
   'Create lerp(a, b, t) that returns a + (b - a) * t.',
   'const lerp = (a, b, t) => a + (b - a) * t;',
   [(r'^(const|let) lerp=\(a,b,t\)=>', 'const lerp = (a, b, t) => ...'), (r'a\+\(b-a\)\*t;?$', 'a + (b - a) * t')],
   'At t = 0.25 you are a quarter of the way: 25 20.',
   alts=['const lerp = (a, b, t) => a * (1 - t) + b * t;'.replace('a * (1 - t) + b * t', 'a + (b - a) * t')], wrong=['const lerp = (a, b, t) => (a + b) * t;'])
GT('gm8', 2, 'Deadzone', 'Do not move the camera while the player is within 40 px of it.',
   'const camera = { x: 100, deadzone: 40 };\nfunction follow(targetX) {\n  const offset = targetX - camera.x;\n  @@\n  camera.x = targetX;\n}\nfollow(120); console.log(camera.x);\nfollow(200); console.log(camera.x);',
   'Return early when the absolute offset is at most camera.deadzone (one line).',
   'if (Math.abs(offset) <= camera.deadzone) return;',
   [(r'^if\(math\.abs\(offset\)<=camera\.deadzone\)return;?$', 'if (Math.abs(offset) <= camera.deadzone) return;')],
   'Math.abs makes it work for both directions: 100, then 200.',
   wrong=['if (offset <= camera.deadzone) return;'])

# ======================================================================================================
G('gm9', 'Coyote time & jump buffer', 'The two tricks that make platformer jumps feel fair: jump just after leaving a ledge, and jump pressed just before landing.',
  'Celeste\'s and Hollow Knight\'s widely discussed "game feel" techniques; Maddy Thorson\'s Celeste player code write-ups; most platformer controllers on GitHub.',
'''const COYOTE = 0.1, BUFFER = 0.12;
let coyoteTimer = 0, bufferTimer = 0, vy = 0;
function tick(dt, grounded, jumpPressed) {
  coyoteTimer = grounded ? COYOTE : Math.max(0, coyoteTimer - dt);
  bufferTimer = jumpPressed ? BUFFER : Math.max(0, bufferTimer - dt);
  if (bufferTimer > 0 && coyoteTimer > 0) {
    vy = -300;
    bufferTimer = 0;
    coyoteTimer = 0;
    return "JUMP";
  }
  return "-";
}
const frames = [[true, false], [false, false], [false, true], [false, false], [false, true], [false, false], [true, false]];
console.log(frames.map(([g, j]) => tick(0.03, g, j)).join(" "));''',
[('coyoteTimer = grounded ? COYOTE : Math.max(0, coyoteTimer - dt);', 'On the ground, refill the coyote timer; in the air, let it run down.'),
 ('bufferTimer = jumpPressed ? BUFFER : Math.max(0, bufferTimer - dt);', 'A jump press starts the buffer timer; otherwise it runs down.'),
 ('if (bufferTimer > 0 && coyoteTimer > 0) {', 'Jump when a recent press meets recent ground contact.'),
 ('bufferTimer = 0;', 'Use up the buffered press so one press gives one jump.'),
 ('coyoteTimer = 0;', 'Use up the coyote time so you cannot double jump with it.')], 'js',
'''Coyote time: 0.1 s after walking off a ledge you can still jump. Buffer: a press counts for 0.12 s.
Both timers count down to 0; vy is the vertical speed.
tick runs once per frame.
Grounded: reset to 0.1 s. In the air: subtract this frame's time, never below 0.
Pressed now: remember it for 0.12 s; otherwise forget it slowly.
Both are still alive?
Jump (negative y is up on screen).
Clear the buffer…
…and the coyote time.
~
~
No jump this frame.
~
Frames of (grounded, jump pressed): on ground, walk off, press in the air, fall, press before landing, fall, land.
"- - JUMP - - - JUMP": the first JUMP is coyote time (pressed after leaving the ledge), the second is the buffer (pressed before landing). Without them both presses would be ignored and the player would say "I pressed jump!".''')

GT('gm9', 1, 'Refill or run down', 'The coyote timer resets on the ground and counts down in the air, never below 0.',
   'const COYOTE = 0.1;\nlet coyoteTimer = 0;\nfunction tick(dt, grounded) {\n  @@\n  return coyoteTimer.toFixed(2);\n}\nconsole.log(tick(0.03, true), tick(0.03, false), tick(0.08, false));',
   'Set coyoteTimer to COYOTE when grounded, otherwise to max(0, coyoteTimer - dt), in one line.',
   'coyoteTimer = grounded ? COYOTE : Math.max(0, coyoteTimer - dt);',
   [(r'^coyotetimer=grounded\?coyote:', 'coyoteTimer = grounded ? COYOTE : ...'), (r'math\.max\(0,coyotetimer-dt\);?$', 'Math.max(0, coyoteTimer - dt)')],
   'Math.max keeps it from going negative: 0.10 0.07 0.00.', wrong=['coyoteTimer = grounded ? COYOTE : coyoteTimer - dt;'])
GT('gm9', 2, 'The jump condition', 'Jump only when a recent press and recent ground contact overlap.',
   'function canJump(bufferTimer, coyoteTimer) {\n  @@\n}\nconsole.log(canJump(0.05, 0.02), canJump(0, 0.1), canJump(0.1, 0));',
   'Return true when both timers are above 0.',
   'return bufferTimer > 0 && coyoteTimer > 0;',
   [(r'^return buffertimer>0&&coyotetimer>0;?$', 'return bufferTimer > 0 && coyoteTimer > 0;')],
   'Both conditions must hold: true false false.', wrong=['return bufferTimer > 0 || coyoteTimer > 0;'])

# ======================================================================================================
G('gm10', 'Data-oriented particles (C++)', 'Store particles as arrays of numbers (structure of arrays) so the CPU cache flies through them, like real engines\' particle systems.',
  'Data-oriented design talks (Mike Acton, CppCon); EnTT\'s packed component storage (github.com/skypjack/entt); Unity DOTS particle jobs.',
'''#include <cstdio>
#include <vector>

struct Particles {
    std::vector<float> x, y, vx, vy;
    std::vector<int> life;
    void spawn(float px, float py, float pvx, float pvy, int frames) {
        x.push_back(px); y.push_back(py);
        vx.push_back(pvx); vy.push_back(pvy);
        life.push_back(frames);
    }
    void update(float dt) {
        const float gravity = 98.0f;
        for (size_t i = 0; i < x.size(); i++) {
            vy[i] += gravity * dt;
            x[i] += vx[i] * dt;
            y[i] += vy[i] * dt;
            life[i]--;
        }
        for (size_t i = 0; i < x.size();) {
            if (life[i] <= 0) {
                size_t last = x.size() - 1;
                x[i] = x[last]; y[i] = y[last]; vx[i] = vx[last]; vy[i] = vy[last]; life[i] = life[last];
                x.pop_back(); y.pop_back(); vx.pop_back(); vy.pop_back(); life.pop_back();
            } else {
                i++;
            }
        }
    }
};

int main() {
    Particles sparks;
    for (int i = 0; i < 5; i++) sparks.spawn(0, 0, 10.0f * i, -50.0f, i + 1);
    for (int frame = 1; frame <= 4; frame++) {
        sparks.update(0.1f);
        std::printf("frame %d: %zu alive\\n", frame, sparks.x.size());
    }
    std::printf("last spark at (%.1f, %.1f)\\n", sparks.x[0], sparks.y[0]);
}''',
[('std::vector<float> x, y, vx, vy;', 'One array per field (structure of arrays), not one array of objects.'),
 ('vy[i] += gravity * dt;', 'Gravity speeds the particle up downwards.'),
 ('y[i] += vy[i] * dt;', 'Move by velocity × time on y.'),
 ('size_t last = x.size() - 1;', 'Index of the last particle.'),
 ('x.pop_back(); y.pop_back(); vx.pop_back(); vy.pop_back(); life.pop_back();', 'Drop the (now duplicated) last element from every array.')], 'cpp',
'''printf for output.
std::vector: a growable array, stored contiguously in memory.
~
All particles live in one struct.
Structure of arrays (SoA): all x values next to each other, all y values next to each other… Looping over x touches only x memory, so the CPU cache and SIMD work at full speed.
Frames left to live.
spawn adds one particle by appending to every array.
Position…
…velocity…
…and lifetime.
~
update moves every particle forward by dt seconds.
Gravity in pixels per second².
One tight loop over plain arrays: the fastest loop a CPU can run.
Accelerate downwards (y grows down on screen).
Move on x.
Move on y.
One frame older.
~
Second pass: remove dead particles. i only advances when nothing was removed.
Dead?
"Swap and pop": find the last particle…
…copy it into this slot, in every array…
…then shrink every array by one. O(1) removal; the order does not matter for particles.
~
Alive: move on.
~
~
~
~
~
The program starts here.
One particle system.
Five sparks flying up and out, living 1–5 frames.
Four frames at 0.1 s.
Update all particles.
One fewer dies each frame: 4, 3, 2, 1 alive.
~
The survivor (it was swapped into slot 0) and where gravity has carried it.
~''')

GT('gm10', 1, 'Apply gravity', 'Inside the update loop, gravity changes the vertical velocity.',
   '#include <cstdio>\n#include <vector>\nint main() {\n    std::vector<float> vy = {0.0f, -50.0f};\n    const float gravity = 98.0f, dt = 0.5f;\n    for (size_t i = 0; i < vy.size(); i++) {\n        @@\n    }\n    std::printf("%.1f %.1f\\n", vy[0], vy[1]);\n}',
   'Add gravity × dt to vy[i] (one line).',
   'vy[i] += gravity * dt;',
   [(r'^vy\[i\]\+=gravity\*dt;$', 'vy[i] += gravity * dt;')],
   'Velocity changes by acceleration × time: 49.0 -1.0.', wrong=['vy[i] = gravity * dt;', 'vy[i] += gravity;'], lang='cpp')
GT('gm10', 2, 'Swap and pop', 'Remove element i from a vector in O(1) when order does not matter.',
   '#include <cstdio>\n#include <vector>\nint main() {\n    std::vector<int> ids = {10, 20, 30, 40};\n    size_t i = 1;\n    @@\n    for (int id : ids) std::printf("%d ", id);\n    std::printf("\\n");\n}',
   'Copy the last element into ids[i], then remove the last element (two statements on one line).',
   'ids[i] = ids.back(); ids.pop_back();',
   [(r'ids\[i\]=ids(\.back\(\)|\[ids\.size\(\)-1\]);', 'ids[i] = ids.back();'), (r'ids\.pop_back\(\);$', 'ids.pop_back();')],
   'erase(begin() + i) would shift every later element (O(n)); swap-and-pop is O(1): 10 40 30.',
   alts=['ids[i] = ids[ids.size() - 1]; ids.pop_back();'], wrong=['ids.pop_back();', 'ids.erase(ids.begin() + i);'], lang='cpp')

# ======================================================================================================
G('gm11', 'Quadtree (C++)', 'Split the world into four, then four again, so "who is near me?" only searches a few boxes.',
  'Spatial partitioning in engines and map tools; the spatial-partition chapter of Game Programming Patterns; many C++ quadtree libraries on GitHub.',
'''#include <cstdio>
#include <memory>
#include <vector>

struct Point { float x, y; int id; };
struct Rect {
    float x, y, w, h;
    bool contains(const Point& p) const { return p.x >= x && p.x < x + w && p.y >= y && p.y < y + h; }
    bool intersects(const Rect& o) const { return x < o.x + o.w && x + w > o.x && y < o.y + o.h && y + h > o.y; }
};

class Quadtree {
    static constexpr size_t CAPACITY = 2;
    Rect bounds;
    std::vector<Point> points;
    std::unique_ptr<Quadtree> kids[4];
    void split() {
        float hw = bounds.w / 2, hh = bounds.h / 2;
        kids[0] = std::make_unique<Quadtree>(Rect{bounds.x, bounds.y, hw, hh});
        kids[1] = std::make_unique<Quadtree>(Rect{bounds.x + hw, bounds.y, hw, hh});
        kids[2] = std::make_unique<Quadtree>(Rect{bounds.x, bounds.y + hh, hw, hh});
        kids[3] = std::make_unique<Quadtree>(Rect{bounds.x + hw, bounds.y + hh, hw, hh});
    }
public:
    explicit Quadtree(Rect r) : bounds(r) {}
    bool insert(const Point& p) {
        if (!bounds.contains(p)) return false;
        if (!kids[0] && points.size() < CAPACITY) { points.push_back(p); return true; }
        if (!kids[0]) split();
        for (auto& k : kids) if (k->insert(p)) return true;
        return false;
    }
    void query(const Rect& area, std::vector<int>& out) const {
        if (!bounds.intersects(area)) return;
        for (const auto& p : points) if (area.contains(p)) out.push_back(p.id);
        if (kids[0]) for (const auto& k : kids) k->query(area, out);
    }
};

int main() {
    Quadtree tree(Rect{0, 0, 100, 100});
    Point enemies[] = {{10, 10, 1}, {80, 15, 2}, {12, 18, 3}, {55, 70, 4}, {90, 90, 5}, {14, 12, 6}};
    for (const auto& e : enemies) tree.insert(e);
    std::vector<int> near;
    tree.query(Rect{0, 0, 30, 30}, near);
    std::printf("enemies near the player:");
    for (int id : near) std::printf(" %d", id);
    std::printf("\\n");
}''',
[('if (!bounds.contains(p)) return false;', 'A point outside this node\'s box does not belong here.'),
 ('if (!kids[0] && points.size() < CAPACITY) { points.push_back(p); return true; }', 'A leaf with room keeps the point itself.'),
 ('if (!kids[0]) split();', 'A full leaf splits into four children.'),
 ('if (!bounds.intersects(area)) return;', 'Skip this whole branch if it does not touch the search area.'),
 ('if (kids[0]) for (const auto& k : kids) k->query(area, out);', 'Search the children too.')], 'cpp',
'''Output.
unique_ptr: owning pointer that frees its child automatically (no manual delete, no leaks).
Growable arrays.
~
A point with an id (an enemy).
An axis-aligned rectangle.
Position and size.
Is a point inside? Left/top edges included, right/bottom excluded, so a point never belongs to two boxes.
Do two rectangles overlap? (The AABB test.)
~
~
Each node covers a rectangle and holds a few points or four children.
A node holds at most 2 points before splitting (real trees use 8–16).
The area this node covers.
Points stored directly in this node.
Four children: top-left, top-right, bottom-left, bottom-right. Empty until a split.
split creates the four children.
Half width and half height.
Top-left quarter.
Top-right.
Bottom-left.
Bottom-right.
~
~
A node starts as an empty leaf covering r. explicit stops accidental conversions from Rect.
insert returns true if the point was stored somewhere in this subtree.
Not in my box? Not my job.
Still a leaf with room: keep it here.
Full: split once.
Hand the point to whichever child accepts it.
(Unreachable for points inside bounds.)
~
query collects the ids of points inside area.
The key speed-up: whole branches far from the area are skipped with one test.
Check this node's own points.
Recurse into the children.
~
~
~
~
The world is 100×100.
Six enemies: four in the top-left corner.
Insert them all; the top-left fills up and splits.
Results go here.
Search the 30×30 area around the player.
~
Print the ids found.
~
Prints 1 3 6: the far quarters were never searched at all.''')

GT('gm11', 1, 'Point in rectangle', 'Left and top edges count as inside, right and bottom do not.',
   '#include <cstdio>\nstruct Rect {\n    float x, y, w, h;\n    bool contains(float px, float py) const {\n        @@\n    }\n};\nint main() {\n    Rect r{0, 0, 10, 10};\n    std::printf("%d %d %d\\n", r.contains(0, 0), r.contains(10, 5), r.contains(5, 9.5f));\n}',
   'Return whether (px, py) is inside: px from x (included) to x + w (excluded), and the same for y.',
   'return px >= x && px < x + w && py >= y && py < y + h;',
   [(r'^return ', 'return ...;'), (r'px>=x', 'px >= x (left edge included)'), (r'px<x\+w', 'px < x + w (right edge excluded)'), (r'py>=y', 'py >= y'), (r'py<y\+h', 'py < y + h'), (r'&&.*&&.*&&', 'Join all four with &&.')],
   'Half-open boxes mean a point on a shared edge goes to exactly one quadrant: 1 0 1.',
   wrong=['return px >= x && px <= x + w && py >= y && py <= y + h;'], lang='cpp')
GT('gm11', 2, 'Prune far branches', 'query must skip a node whose box does not touch the search area.',
   '#include <cstdio>\nstruct Rect {\n    float x, y, w, h;\n    bool intersects(const Rect& o) const { return x < o.x + o.w && x + w > o.x && y < o.y + o.h && y + h > o.y; }\n};\nint visited = 0;\nvoid query(const Rect& bounds, const Rect& area) {\n    @@\n    visited++;\n}\nint main() {\n    Rect area{0, 0, 30, 30};\n    query(Rect{0, 0, 50, 50}, area);\n    query(Rect{50, 50, 50, 50}, area);\n    std::printf("%d\\n", visited);\n}',
   'Return immediately if bounds does not intersect area (one line).',
   'if (!bounds.intersects(area)) return;',
   [(r'^if\(!bounds\.intersects\(area\)\)return;$', 'if (!bounds.intersects(area)) return;')],
   'One cheap test skips a whole quarter of the world and everything inside it: 1.',
   wrong=['if (bounds.intersects(area)) return;'], lang='cpp')

# ======================================================================================================
G('gm12', 'Generational entity handles (C++)', 'Reuse entity slots safely: an old handle to a dead goblin must never point at the new bat.',
  'EnTT entity versions (github.com/skypjack/entt); "slot map" containers used across game engines; Bevy\'s Entity generation (github.com/bevyengine/bevy).',
'''#include <cstdint>
#include <cstdio>
#include <vector>

struct Handle { uint32_t index, generation; };

class EntityPool {
    std::vector<uint32_t> generations;
    std::vector<uint32_t> freeList;
public:
    Handle create() {
        if (!freeList.empty()) {
            uint32_t i = freeList.back();
            freeList.pop_back();
            return {i, generations[i]};
        }
        generations.push_back(0);
        return {static_cast<uint32_t>(generations.size() - 1), 0};
    }
    void destroy(Handle h) {
        if (!alive(h)) return;
        generations[h.index]++;
        freeList.push_back(h.index);
    }
    bool alive(Handle h) const {
        return h.index < generations.size() && generations[h.index] == h.generation;
    }
};

int main() {
    EntityPool pool;
    Handle goblin = pool.create();
    Handle arrow = pool.create();
    pool.destroy(goblin);
    Handle bat = pool.create();
    std::printf("bat reuses slot %u (generation %u)\\n", bat.index, bat.generation);
    std::printf("old goblin handle alive? %s\\n", pool.alive(goblin) ? "yes" : "no");
    std::printf("arrow alive? %s\\n", pool.alive(arrow) ? "yes" : "no");
}''',
[('uint32_t i = freeList.back();', 'Take a freed slot index from the free list.'),
 ('return {i, generations[i]};', 'The new handle carries the slot\'s CURRENT generation.'),
 ('generations[h.index]++;', 'Destroying bumps the generation, so every old handle to this slot becomes stale.'),
 ('freeList.push_back(h.index);', 'The slot can be reused.'),
 ('return h.index < generations.size() && generations[h.index] == h.generation;', 'A handle is valid only if its generation still matches the slot\'s.')], 'cpp',
'''Fixed-width integers (uint32_t).
printf.
Growable arrays.
~
A handle = slot index + generation. Games pass handles around instead of raw pointers.
~
The pool manages entity slots.
generations[i] = how many times slot i has been reused.
Slots that are free to reuse.
~
create returns a handle to a new entity.
Is there a free slot?
Take the most recently freed one.
Remove it from the free list.
Hand it out with the slot's current generation.
~
No free slot: make a new one with generation 0.
Its index is the last position.
~
destroy frees an entity.
Destroying twice (or with a stale handle) does nothing.
Bump the generation: handles that still say the old number are now invalid.
Make the slot reusable.
~
alive checks whether a handle still refers to a living entity.
Index in range AND generations match. This catches "use after free" bugs that raw pointers would turn into crashes.
~
~
~
~
A new pool.
Slot 0, generation 0.
Slot 1, generation 0.
Free slot 0 (its generation becomes 1).
The bat reuses slot 0, with generation 1.
"bat reuses slot 0 (generation 1)".
The goblin handle says generation 0, the slot says 1: "no". A raw pointer here would have silently pointed at the bat.
The arrow was never destroyed: "yes".
~''')

GT('gm12', 1, 'Is this handle still valid?', 'A handle is alive only if its index is in range and its generation matches.',
   '#include <cstdint>\n#include <cstdio>\n#include <vector>\nstruct Handle { uint32_t index, generation; };\nstd::vector<uint32_t> generations = {1, 0};\nbool alive(Handle h) {\n    @@\n}\nint main() { std::printf("%d %d %d\\n", alive({0, 1}), alive({0, 0}), alive({5, 0})); }',
   'Return true when h.index < generations.size() and generations[h.index] == h.generation.',
   'return h.index < generations.size() && generations[h.index] == h.generation;',
   [(r'^return h\.index<generations\.size\(\)', 'Check h.index < generations.size() FIRST.'), (r'&&generations\[h\.index\]==h\.generation;$', '&& generations[h.index] == h.generation')],
   'The range check must come first: && stops early, so generations[5] is never read: 1 0 0.',
   wrong=['return generations[h.index] == h.generation;'], lang='cpp')
GT('gm12', 2, 'Invalidate old handles', 'Destroying an entity must make every existing handle to it stale.',
   '#include <cstdint>\n#include <cstdio>\n#include <vector>\nstd::vector<uint32_t> generations = {0, 0};\nstd::vector<uint32_t> freeList;\nvoid destroy(uint32_t index) {\n    @@\n    freeList.push_back(index);\n}\nint main() { destroy(1); std::printf("%u %zu\\n", generations[1], freeList.size()); }',
   'Increase the slot\'s generation by one (one line).',
   'generations[index]++;',
   [(r'^(generations\[index\]\+\+|\+\+generations\[index\]|generations\[index\]\+=1);$', 'generations[index]++;')],
   'Old handles still say generation 0, so alive() now rejects them: 1 1.',
   alts=['++generations[index];', 'generations[index] += 1;'], wrong=['generations[index] = 0;'], lang='cpp')
