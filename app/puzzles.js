// 🧩 Concept puzzles (v1.39): generators + solvers for TCS NQT reasoning puzzles and GATE simulators.
// Pure functions, so tests can run them in Node (verify21.js) and compare against Python reference solvers.
// A puzzle instance = {title, intro, board(i) -> text shown before step i, steps:[{q, kind, opts, ans, why}]}
// kinds: 'choice' (ans = string, or array of accepted strings), 'multi' (ans = sorted array), 'num' (ans, tol), 'text' (ans, norm).
var PZ_RNG = {r: Math.random};
function pzR(n) { return Math.floor(PZ_RNG.r() * n); }
function pzPick(a) { return a[pzR(a.length)]; }
function pzShuffle(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = pzR(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function pzPerms(a) { if (a.length <= 1) return [a.slice()]; const out = []; a.forEach((x, i) => pzPerms(a.slice(0, i).concat(a.slice(i + 1))).forEach(p => out.push([x].concat(p)))); return out; }
const PZ_NAMES = ['Asha', 'Bilal', 'Chen', 'Divya', 'Esha', 'Farhan', 'Gauri', 'Harsh'];

// choose clues until exactly one candidate satisfies them, then drop clues that are not needed
function pzUnique(cands, facts, minClues) {
  facts = pzShuffle(facts);
  let chosen = [], live = cands;
  for (const f of facts) {
    const next = live.filter(f.ok);
    if (next.length < live.length) { chosen.push(f); live = next; }
    if (live.length === 1) break;
  }
  if (live.length !== 1) return null;
  for (const f of pzShuffle(chosen.slice())) {
    if (chosen.length <= minClues) break;
    const rest = chosen.filter(g => g !== f);
    if (cands.filter(c => rest.every(g => g.ok(c))).length === 1) chosen = rest;
  }
  return chosen;
}

// ---------------- NQT: linear seating ----------------
function pzSeatLinear() {
  const n = pzPick([5, 6]), names = pzShuffle(PZ_NAMES).slice(0, n), sol = pzShuffle(names);
  const P = arr => { const m = {}; arr.forEach((x, i) => m[x] = i); return m; };
  const facts = [];
  for (const x of names) {
    facts.push({t: `${x} sits at one of the two ends.`, ok: a => { const p = P(a)[x]; return p === 0 || p === n - 1; }});
    facts.push({t: `${x} sits at the extreme left end.`, ok: a => P(a)[x] === 0});
    facts.push({t: `${x} sits at the extreme right end.`, ok: a => P(a)[x] === n - 1});
    facts.push({t: `${x} does not sit at either end.`, ok: a => { const p = P(a)[x]; return p > 0 && p < n - 1; }});
    if (n % 2) facts.push({t: `${x} sits exactly in the middle of the row.`, ok: a => P(a)[x] === (n - 1) / 2});
    for (const y of names) if (x !== y) {
      facts.push({t: `${x} sits immediately to the left of ${y}.`, ok: a => P(a)[x] === P(a)[y] - 1});
      facts.push({t: `${x} sits second to the right of ${y}.`, ok: a => P(a)[x] === P(a)[y] + 2});
      facts.push({t: `${x} sits somewhere to the left of ${y}.`, ok: a => P(a)[x] < P(a)[y]});
      if (x < y) {
        facts.push({t: `${x} and ${y} sit next to each other.`, ok: a => Math.abs(P(a)[x] - P(a)[y]) === 1});
        facts.push({t: `${x} does not sit next to ${y}.`, ok: a => Math.abs(P(a)[x] - P(a)[y]) > 1});
        for (let k = 1; k <= n - 2; k++) facts.push({t: `Exactly ${k} ${k === 1 ? 'person sits' : 'people sit'} between ${x} and ${y}.`, ok: a => Math.abs(P(a)[x] - P(a)[y]) - 1 === k});
      }
    }
  }
  const clues = pzUnique(pzPerms(names), facts.filter(f => f.ok(sol)), 3);
  if (!clues) return pzSeatLinear();
  const order = names.slice().sort();
  const steps = sol.map((who, i) => ({q: `Who sits in seat ${i + 1} (counting from the left end)?`, kind: 'choice', opts: order, ans: who,
    why: `Clues that mention ${who}: ${clues.filter(c => c.t.includes(who)).map(c => '"' + c.t + '"').join(' ') || 'none directly; every other seat is already forced, so ' + who + ' takes the one left'}. The only arrangement that satisfies every clue is: ${sol.join(' – ')}.`}));
  const i = pzR(n - 1), a = sol[i], b = sol[i + 1];
  if (pzR(2)) steps.push({q: `Who sits immediately to the right of ${a}?`, kind: 'choice', opts: order, ans: b, why: `Facing north, right means the next seat towards the right end: ${sol.join(' – ')}.`});
  else { const j = Math.min(n - 1, i + 2 + pzR(n - i - 2 || 1)); steps.push({q: `How many people sit between ${sol[i]} and ${sol[j]}?`, kind: 'num', ans: j - i - 1, why: `They are in seats ${i + 1} and ${j + 1}, so ${j - i - 1} ${j - i - 1 === 1 ? 'person sits' : 'people sit'} between them.`}); }
  return {title: `${n} friends in a row, all facing north`, intro: 'Clues:\n' + clues.map((c, k) => `${k + 1}. ${c.t}`).join('\n'),
    board: k => 'Seats (left → right): ' + sol.map((x, j) => j < k ? x : '__').join('  '), steps, m: {sol, clues: clues.map(c => c.t)}};
}

// ---------------- NQT: circular seating, facing the centre ----------------
function pzSeatCircle() {
  const n = 6, names = pzShuffle(PZ_NAMES).slice(0, n), anchor = names[0];
  const sol = [anchor].concat(pzShuffle(names.slice(1)));          // seat 0..5 clockwise
  const P = arr => { const m = {}; arr.forEach((x, i) => m[x] = i); return m; }, md = v => ((v % n) + n) % n;
  const facts = [];
  for (const x of names) for (const y of names) if (x !== y) {
    facts.push({t: `${x} sits immediately to the left of ${y}.`, ok: a => P(a)[x] === md(P(a)[y] + 1)});
    facts.push({t: `${x} sits immediately to the right of ${y}.`, ok: a => P(a)[x] === md(P(a)[y] - 1)});
    facts.push({t: `${x} sits second to the left of ${y}.`, ok: a => P(a)[x] === md(P(a)[y] + 2)});
    if (x < y) {
      facts.push({t: `${x} sits opposite ${y}.`, ok: a => P(a)[x] === md(P(a)[y] + 3)});
      facts.push({t: `${x} is not a neighbour of ${y}.`, ok: a => { const d = md(P(a)[x] - P(a)[y]); return d !== 1 && d !== n - 1; }});
    }
    for (const z of names) if (z !== x && z !== y && y < z) facts.push({t: `${x} sits between ${y} and ${z}.`, ok: a => { const p = P(a); return (p[y] === md(p[x] + 1) && p[z] === md(p[x] - 1)) || (p[z] === md(p[x] + 1) && p[y] === md(p[x] - 1)); }});
  }
  const cands = pzPerms(names.slice(1)).map(p => [anchor].concat(p));
  const clues = pzUnique(cands, facts.filter(f => f.ok(sol)), 3);
  if (!clues) return pzSeatCircle();
  const order = names.slice().sort();
  const steps = [];
  for (let k = 1; k < n; k++) steps.push({q: `Start at ${anchor} and move clockwise (that is towards ${anchor}'s LEFT). Who is in position ${k}?`, kind: 'choice', opts: order.filter(x => x !== anchor), ans: sol[k],
    why: `Facing the centre, a person's left is the next seat clockwise. The only seating that fits every clue, clockwise from ${anchor}: ${sol.join(' → ')}.`});
  const x = pzPick(names), px = sol.indexOf(x);
  if (pzR(2)) steps.push({q: `Who sits opposite ${x}?`, kind: 'choice', opts: order.filter(y => y !== x), ans: sol[md(px + 3)], why: `Opposite = 3 seats away in a circle of 6: ${sol[md(px + 3)]}.`});
  else steps.push({q: `Who sits immediately to the right of ${x}?`, kind: 'choice', opts: order.filter(y => y !== x), ans: sol[md(px - 1)], why: `Facing the centre, right is the next seat ANTI-clockwise: ${sol[md(px - 1)]}.`});
  return {title: '6 friends at a round table, all facing the centre', intro: 'Clues:\n' + clues.map((c, k) => `${k + 1}. ${c.t}`).join('\n') + `\n\n(Everyone faces the centre, so your left is the next seat clockwise. ${anchor} is fixed at position 0.)`,
    board: k => 'Clockwise from ' + anchor + ': ' + sol.map((s, j) => j <= k ? s : '__').join(' → '), steps, m: {sol, clues: clues.map(c => c.t)}};
}

// ---------------- NQT: logic grid ----------------
function pzLogicGrid() {
  const people = pzShuffle(PZ_NAMES).slice(0, 4).sort(), cities = ['Pune', 'Delhi', 'Chennai', 'Kolkata'], langs = ['C', 'Java', 'Python', 'Go'];
  const sc = pzShuffle(cities), sl = pzShuffle(langs);              // person i -> sc[i], sl[i]
  const cands = []; pzPerms(cities).forEach(c => pzPerms(langs).forEach(l => cands.push({c, l})));
  const facts = [];
  people.forEach((p, i) => {
    cities.forEach(c => { facts.push({t: `${p} lives in ${c}.`, ok: s => s.c[i] === c}); facts.push({t: `${p} does not live in ${c}.`, ok: s => s.c[i] !== c}); });
    langs.forEach(l => { facts.push({t: `${p} codes in ${l}.`, ok: s => s.l[i] === l}); facts.push({t: `${p} does not code in ${l}.`, ok: s => s.l[i] !== l}); });
  });
  cities.forEach(c => langs.forEach(l => {
    facts.push({t: `The person who lives in ${c} codes in ${l}.`, ok: s => s.l[s.c.indexOf(c)] === l});
    facts.push({t: `The person who lives in ${c} does not code in ${l}.`, ok: s => s.l[s.c.indexOf(c)] !== l});
  }));
  const clues = pzUnique(cands, facts.filter(f => f.ok({c: sc, l: sl})), 4);
  if (!clues) return pzLogicGrid();
  const steps = [];
  people.forEach((p, i) => {
    steps.push({q: `Which city does ${p} live in?`, kind: 'choice', opts: cities, ans: sc[i], why: `Use the direct clues first, then eliminate: each city belongs to exactly one person. ${p} → ${sc[i]}.`});
    steps.push({q: `Which language does ${p} code in?`, kind: 'choice', opts: langs, ans: sl[i], why: `Link the city–language clues through the city you found. ${p} codes in ${sl[i]}.`});
  });
  const L = pzPick(langs); steps.push({q: `Who codes in ${L}?`, kind: 'choice', opts: people, ans: people[sl.indexOf(L)], why: `From the completed grid: ${people.map((p, i) => p + ' – ' + sc[i] + ' – ' + sl[i]).join('; ')}.`});
  return {title: '4 friends, 4 cities, 4 languages', intro: 'Each person lives in a different city and codes in a different language.\nClues:\n' + clues.map((c, k) => `${k + 1}. ${c.t}`).join('\n'),
    board: k => { const done = Math.floor(k / 2); return people.map((p, i) => `${p.padEnd(7)} ${i < done || (i === done && k % 2) ? sc[i].padEnd(8) : '?'.padEnd(8)} ${i < done ? sl[i] : '?'}`).join('\n'); }, steps, m: {people, sc, sl, clues: clues.map(c => c.t)}};
}

// ---------------- GATE: page replacement ----------------
function pzPageRunner(alg, refs, F) {
  const frames = [], loaded = {}, last = {}, log = []; let faults = 0;
  refs.forEach((p, t) => {
    const before = frames.slice(); let res, victim = null, why;
    if (frames.includes(p)) { res = 'Hit'; why = `${p} is already in a frame: hit, nothing changes.`; }
    else if (frames.length < F) { res = 'Miss (fill an empty frame)'; frames.push(p); faults++; loaded[p] = t; why = `${p} is not in memory and a frame is free: page fault, load it.`; }
    else {
      if (alg === 'FIFO') { victim = frames.reduce((a, b) => loaded[a] <= loaded[b] ? a : b); why = `Page fault. FIFO evicts the page loaded earliest: ${victim} (loaded at reference ${loaded[victim] + 1}).`; }
      else if (alg === 'LRU') { victim = frames.reduce((a, b) => last[a] <= last[b] ? a : b); why = `Page fault. LRU evicts the page unused for longest: ${victim} (last used at reference ${last[victim] + 1}).`; }
      else {
        const nextUse = q => { const k = refs.indexOf(q, t + 1); return k < 0 ? Infinity : k; };
        victim = frames.reduce((a, b) => { const na = nextUse(a), nb = nextUse(b); if (na !== nb) return na > nb ? a : b; return loaded[a] <= loaded[b] ? a : b; });
        const nu = nextUse(victim); why = `Page fault. Optimal evicts the page needed farthest in the future: ${victim} ${nu === Infinity ? '(never used again)' : '(next needed at reference ' + (nu + 1) + ')'}.`;
      }
      res = 'Miss, replace ' + victim; frames[frames.indexOf(victim)] = p; loaded[p] = t; faults++;
    }
    last[p] = t; log.push({p, before, res, why, after: frames.slice()});
  });
  return {log, faults};
}
function pzPage() {
  const alg = pzPick(['FIFO', 'LRU', 'Optimal']), F = 3, refs = Array.from({length: 9}, () => pzR(6) + 1);
  const {log, faults} = pzPageRunner(alg, refs, F);
  const fmt = fr => '[' + Array.from({length: F}, (_, i) => fr[i] === undefined ? '–' : fr[i]).join(', ') + ']';
  const steps = log.map((s, t) => ({q: `Reference ${t + 1}: page ${s.p}. Frames now ${fmt(s.before)}. What happens?`, kind: 'choice',
    opts: ['Hit'].concat(s.before.length < F ? ['Miss (fill an empty frame)'] : s.before.map(f => 'Miss, replace ' + f)), ans: s.res, why: s.why + ` Frames after: ${fmt(s.after)}.`}));
  steps.push({q: 'How many page faults in total?', kind: 'num', ans: faults, why: `Count every miss, including the first loads into empty frames: ${faults}.`});
  return {title: `${alg} page replacement, ${F} frames`, intro: `Reference string: ${refs.join(' ')}\nAll ${F} frames start empty.${alg === 'Optimal' ? '\nIf several pages are never used again, evict the one loaded earliest.' : ''}`,
    board: k => k < log.length ? `Frames: ${fmt(log[k].before)}   next: ${refs.slice(k).join(' ')}` : `Final frames: ${fmt(log[log.length - 1].after)}`, steps, faults, m: {alg, refs}};
}

// ---------------- GATE: CPU scheduling ----------------
function pzSchedRun(alg, ps, q) {
  const n = ps.length, rem = ps.map(p => p.bt), ct = Array(n).fill(0), seg = [];
  const push = (who, s, e) => { if (seg.length && seg[seg.length - 1].who === who && seg[seg.length - 1].e === s) seg[seg.length - 1].e = e; else seg.push({who, s, e}); };
  let t = 0, done = 0;
  const better = (i, j, key) => key(i) !== key(j) ? key(i) < key(j) : ps[i].at !== ps[j].at ? ps[i].at < ps[j].at : i < j;
  if (alg === 'RR') {
    const order = ps.map((_, i) => i).sort((i, j) => ps[i].at - ps[j].at || i - j), queue = []; let k = 0;
    const admit = upto => { while (k < n && ps[order[k]].at <= upto) queue.push(order[k++]); };
    admit(t);
    while (done < n) {
      if (!queue.length) { const nt = ps[order[k]].at; push('idle', t, nt); t = nt; admit(t); continue; }
      const i = queue.shift(), run = Math.min(q, rem[i]); push('P' + (i + 1), t, t + run); t += run; rem[i] -= run;
      admit(t);                                            // arrivals up to t join BEFORE the preempted process
      if (rem[i] > 0) queue.push(i); else { ct[i] = t; done++; }
    }
  } else {
    while (done < n) {
      const ready = ps.map((_, i) => i).filter(i => rem[i] > 0 && ps[i].at <= t);
      if (!ready.length) { const nt = Math.min(...ps.map((p, i) => rem[i] > 0 ? p.at : Infinity)); push('idle', t, nt); t = nt; continue; }
      const key = alg === 'FCFS' ? (i => ps[i].at) : alg === 'SJF' ? (i => ps[i].bt) : (i => rem[i]);
      const i = ready.reduce((a, b) => better(a, b, key) ? a : b);
      const run = alg === 'SRTF' ? 1 : rem[i];
      push('P' + (i + 1), t, t + run); t += run; rem[i] -= run;
      if (!rem[i]) { ct[i] = t; done++; }
    }
  }
  const wt = ps.map((p, i) => ct[i] - p.at - p.bt);
  return {ct, wt, seg, awt: wt.reduce((a, b) => a + b, 0) / n};
}
function pzSched() {
  const alg = pzPick(['FCFS', 'SJF', 'SRTF', 'RR']), q = 2;
  const ps = Array.from({length: 4}, () => ({at: pzR(6), bt: pzR(6) + 1}));
  const r = pzSchedRun(alg, ps, q);
  const gantt = r.seg.map(s => `${s.who} ${s.s}–${s.e}`).join(' | ');
  const name = {FCFS: 'FCFS', SJF: 'SJF (non-preemptive)', SRTF: 'SRTF (preemptive SJF)', RR: `Round Robin (quantum ${q})`}[alg];
  const steps = ps.map((p, i) => ({q: `What is the completion time of P${i + 1}?`, kind: 'num', ans: r.ct[i], why: `Gantt chart: ${gantt}. P${i + 1} finishes at ${r.ct[i]}.`}));
  steps.push({q: 'Average waiting time? (waiting = completion − arrival − burst; 2 decimals)', kind: 'num', ans: Math.round(r.awt * 100) / 100, tol: 0.01,
    why: 'Waiting times: ' + ps.map((p, i) => `P${i + 1} = ${r.ct[i]} − ${p.at} − ${p.bt} = ${r.wt[i]}`).join('; ') + `. Average = ${r.wt.reduce((a, b) => a + b, 0)} / 4 = ${(Math.round(r.awt * 100) / 100).toFixed(2)}.`});
  return {title: name, intro: 'Process  Arrival  Burst\n' + ps.map((p, i) => `P${i + 1}       ${String(p.at).padEnd(8)} ${p.bt}`).join('\n') +
    '\n\nTies: the process that arrived first, then the lower number.' + (alg === 'RR' ? '\nRR: a process that arrives at the same moment as a preemption joins the queue before the preempted one.' : ''),
    board: () => '', steps, r, m: {alg, ps}};
}

// ---------------- GATE: cache address bits ----------------
function pzCache() {
  const A = pzPick([16, 32]), c = pzPick([10, 11, 12, 13, 14, 15, 16]), b = pzPick([4, 5, 6]), ways = pzPick([1, 2, 4, 8, 0]);
  const lines = 2 ** (c - b), w = ways || lines, sets = lines / w, idx = Math.log2(sets), tag = A - idx - b;
  const addr = Math.floor(PZ_RNG.r() * 2 ** Math.min(A, 31)) >>> 0, set = sets > 1 ? Math.floor(addr / 2 ** b) % sets : 0;
  const kb = n => n >= 10 ? 2 ** (n - 10) + ' KB' : 2 ** n + ' B';
  const kind = ways === 1 ? 'direct-mapped' : ways === 0 ? 'fully associative' : ways + '-way set-associative';
  const steps = [
    {q: 'How many OFFSET bits?', kind: 'num', ans: b, why: `Offset picks a byte inside a block: log₂(block size) = log₂(${2 ** b}) = ${b}.`},
    {q: `How many INDEX (set) bits?`, kind: 'num', ans: idx, why: `Lines = cache size / block size = ${2 ** c} / ${2 ** b} = ${lines}. Sets = lines / ways = ${lines} / ${w} = ${sets}. Index bits = log₂(${sets}) = ${idx}.${ways === 0 ? ' Fully associative = one set, so no index bits.' : ''}`},
    {q: 'How many TAG bits?', kind: 'num', ans: tag, why: `Tag = address bits − index − offset = ${A} − ${idx} − ${b} = ${tag}.`}];
  if (sets > 1) steps.push({q: `Which set does address 0x${addr.toString(16).toUpperCase()} map to? (decimal)`, kind: 'num', ans: set,
    why: `Drop the ${b} offset bits: ${addr} / ${2 ** b} = ${Math.floor(addr / 2 ** b)} (block number). Set = block number mod ${sets} = ${set}.`});
  return {title: `${kb(c)} ${kind} cache`, intro: `Byte-addressable memory, ${A}-bit addresses.\nCache size ${kb(c)}, block size ${2 ** b} bytes, ${kind}.`, board: () => '', steps, m: {A, c, b, ways, addr}};
}

// ---------------- GATE: DFA trace ----------------
const PZ_DFAS = [
  {lang: 'strings with an even number of a\'s', st: ['q0', 'q1'], acc: ['q0'], d: {q0: {a: 'q1', b: 'q0'}, q1: {a: 'q0', b: 'q1'}}},
  {lang: 'strings that end with ab', st: ['q0', 'q1', 'q2'], acc: ['q2'], d: {q0: {a: 'q1', b: 'q0'}, q1: {a: 'q1', b: 'q2'}, q2: {a: 'q1', b: 'q0'}}},
  {lang: 'strings that contain aa', st: ['q0', 'q1', 'q2'], acc: ['q2'], d: {q0: {a: 'q1', b: 'q0'}, q1: {a: 'q2', b: 'q0'}, q2: {a: 'q2', b: 'q2'}}},
  {lang: 'strings whose number of b\'s is divisible by 3', st: ['q0', 'q1', 'q2'], acc: ['q0'], d: {q0: {a: 'q0', b: 'q1'}, q1: {a: 'q1', b: 'q2'}, q2: {a: 'q2', b: 'q0'}}},
  {lang: 'strings that start with b', st: ['q0', 'q1', 'q2'], acc: ['q1'], d: {q0: {a: 'q2', b: 'q1'}, q1: {a: 'q1', b: 'q1'}, q2: {a: 'q2', b: 'q2'}}},
  {lang: 'strings that do not contain bb', st: ['q0', 'q1', 'q2'], acc: ['q0', 'q1'], d: {q0: {a: 'q0', b: 'q1'}, q1: {a: 'q0', b: 'q2'}, q2: {a: 'q2', b: 'q2'}}},
];
function pzDfa() {
  const M = pzPick(PZ_DFAS), s = Array.from({length: 6}, () => pzPick(['a', 'b'])).join('');
  let q = 'q0'; const path = ['q0'];
  for (const ch of s) { q = M.d[q][ch]; path.push(q); }
  const table = 'state  a    b\n' + M.st.map(x => `${(x === 'q0' ? '→' : ' ') + (M.acc.includes(x) ? '*' : ' ') + x}  ${M.d[x].a}   ${M.d[x].b}`).join('\n');
  const steps = s.split('').map((ch, i) => ({q: `Symbol ${i + 1} is '${ch}'. You are in ${path[i]}. Which state next?`, kind: 'choice', opts: M.st, ans: path[i + 1], why: `δ(${path[i]}, ${ch}) = ${path[i + 1]} (row ${path[i]}, column ${ch}).`}));
  const accd = M.acc.includes(q);
  steps.push({q: `The input is finished in ${q}. Is "${s}" accepted?`, kind: 'choice', opts: ['Accepted', 'Rejected'], ans: accd ? 'Accepted' : 'Rejected', why: `Accepting states (marked *): ${M.acc.join(', ')}. The run ends in ${q}, so ${accd ? 'accept' : 'reject'}.`});
  const others = pzShuffle(PZ_DFAS.filter(x => x !== M)).slice(0, 3).map(x => x.lang);
  steps.push({q: 'Which language does this DFA accept?', kind: 'choice', opts: pzShuffle([M.lang].concat(others)), ans: M.lang, why: `Test each option on short strings against the table. This DFA accepts ${M.lang}.`});
  return {title: 'Trace a DFA', intro: `Input string: ${s}\n\n${table}\n(→ start state, * accepting)`, board: k => `Path so far: ${path.slice(0, Math.min(k, s.length) + 1).join(' → ')}`, steps, m: {dfa: PZ_DFAS.indexOf(M), s}};
}

// ---------------- GATE: IPv4 subnetting ----------------
function pzIp(n) { return [n >>> 24, (n >>> 16) & 255, (n >>> 8) & 255, n & 255].join('.'); }
function pzSubnet() {
  const p = 20 + pzR(10), ip = (((pzR(223) + 1) << 24) | (pzR(256) << 16) | (pzR(256) << 8) | pzR(256)) >>> 0;
  const mask = p === 0 ? 0 : (0xFFFFFFFF << (32 - p)) >>> 0, net = (ip & mask) >>> 0, bc = (net | (~mask >>> 0)) >>> 0, hosts = 2 ** (32 - p) - 2;
  const oct = Math.floor(p / 8), block = 2 ** (8 - (p % 8 || 8));
  const steps = [
    {q: `Subnet mask for /${p}? (dotted decimal)`, kind: 'text', ans: pzIp(mask), why: `/${p} = ${p} one-bits followed by ${32 - p} zero-bits: ${pzIp(mask)}.`},
    {q: 'Network address?', kind: 'text', ans: pzIp(net), why: `AND the address with the mask.${p % 8 ? ` The interesting octet is octet ${oct + 1}; block size = 256 − ${(mask >>> (24 - 8 * oct)) & 255} = ${block}, so round it down to a multiple of ${block}.` : ''} → ${pzIp(net)}.`},
    {q: 'Broadcast address?', kind: 'text', ans: pzIp(bc), why: `Set all ${32 - p} host bits to 1 (network + block − 1): ${pzIp(bc)}.`},
    {q: 'How many usable host addresses?', kind: 'num', ans: hosts, why: `2^${32 - p} − 2 = ${hosts} (minus the network and broadcast addresses).`}];
  return {title: `Subnet ${pzIp(ip)}/${p}`, intro: `A host has address ${pzIp(ip)}/${p}.`, board: () => '', steps, m: {ip, p}};
}

// ---------------- GATE: heap insertion ----------------
function pzHeapIns(h, x, min) {
  h = h.concat([x]); let i = h.length - 1; const sw = [];
  const better = (a, b) => min ? a < b : a > b;
  while (i > 0) { const pa = (i - 1) >> 1; if (better(h[i], h[pa])) { sw.push(`${h[i]}↔${h[pa]}`); [h[i], h[pa]] = [h[pa], h[i]]; i = pa; } else break; }
  return {h, sw};
}
function pzHeapDel(h, min) {
  h = h.slice(); const top = h[0], last = h.pop(); if (!h.length) return {h, top, sw: []};
  h[0] = last; let i = 0; const sw = [], better = (a, b) => min ? a < b : a > b;
  for (;;) { const l = 2 * i + 1, r = l + 1; let m = i; if (l < h.length && better(h[l], h[m])) m = l; if (r < h.length && better(h[r], h[m])) m = r; if (m === i) break; sw.push(`${h[i]}↔${h[m]}`); [h[i], h[m]] = [h[m], h[i]]; i = m; }
  return {h, top, sw};
}
function pzHeap() {
  const min = !!pzR(2), xs = pzShuffle(Array.from({length: 40}, (_, i) => i + 1)).slice(0, 6), kind = min ? 'min-heap' : 'max-heap';
  let h = []; const steps = [], states = [];
  xs.forEach(x => { const r = pzHeapIns(h, x, min); states.push(h); h = r.h;
    steps.push({q: `Insert ${x}. Type the heap array afterwards (level order, spaces between).`, kind: 'text', ans: h.join(' '), norm: 'nums',
      why: `Put ${x} at the end, then sift up while it is ${min ? 'smaller' : 'larger'} than its parent${r.sw.length ? ': swaps ' + r.sw.join(', ') : ': no swaps needed'}. Array: [${h.join(', ')}].`}); });
  states.push(h);
  const d = pzHeapDel(h, min);
  steps.push({q: `Now delete the root (${d.top}). Type the array afterwards.`, kind: 'text', ans: d.h.join(' '), norm: 'nums',
    why: `Move the last element to the root, then sift down, swapping with the ${min ? 'smaller' : 'larger'} child${d.sw.length ? ': ' + d.sw.join(', ') : ''}. Array: [${d.h.join(', ')}].`});
  return {title: `Build a ${kind}`, intro: `Insert ${xs.join(', ')} one by one into an empty ${kind}, then delete the root once.\nChildren of index i are at 2i+1 and 2i+2.`, board: k => `Heap now: [${(states[k] || []).join(', ')}]`, steps, m: {min, xs}};
}

// ---------------- GATE: conflict serializability ----------------
function pzSerialRun(ops, nT) {
  const edges = new Set(), pairs = [];
  for (let i = 0; i < ops.length; i++) for (let j = i + 1; j < ops.length; j++) {
    const a = ops[i], b = ops[j];
    if (a.t !== b.t && a.x === b.x && (a.op === 'W' || b.op === 'W')) { edges.add(`T${a.t}→T${b.t}`); pairs.push(`${a.op}${a.t}(${a.x}) before ${b.op}${b.t}(${b.x})`); }
  }
  const E = [...edges].sort(), orders = pzPerms(Array.from({length: nT}, (_, i) => i + 1)).filter(o => E.every(e => { const [u, v] = e.replace(/T/g, '').split('→').map(Number); return o.indexOf(u) < o.indexOf(v); })).map(o => o.map(x => 'T' + x).join(' → '));
  return {E, pairs, orders};
}
function pzSerial() {
  const nT = 3, ops = [];
  for (let t = 1; t <= nT; t++) for (let k = 0; k < 2; k++) ops.push({t, op: pzPick(['R', 'W']), x: pzPick(['A', 'B'])});
  const sched = pzShuffle(ops), r = pzSerialRun(sched, nT);
  const all = []; for (let i = 1; i <= nT; i++) for (let j = 1; j <= nT; j++) if (i !== j) all.push(`T${i}→T${j}`);
  const steps = [{q: 'Select EVERY edge of the precedence graph.', kind: 'multi', opts: all, ans: r.E,
    why: `Conflicts are two operations from different transactions on the same item, at least one a write: ${r.pairs.join('; ') || 'none'}. Each gives an edge from the earlier transaction to the later one: ${r.E.join(', ') || 'no edges'}.`},
    {q: 'Is the schedule conflict serializable?', kind: 'choice', opts: ['Yes', 'No'], ans: r.orders.length ? 'Yes' : 'No', why: r.orders.length ? 'The precedence graph has no cycle, so it is conflict serializable.' : 'The precedence graph has a cycle, so it is NOT conflict serializable.'}];
  if (r.orders.length) steps.push({q: 'Pick an equivalent serial order.', kind: 'choice', opts: pzPerms(['T1', 'T2', 'T3']).map(o => o.join(' → ')), ans: r.orders, why: `Any topological order of the graph works: ${r.orders.join('  or  ')}.`});
  return {title: 'Conflict serializability', intro: 'Schedule (time goes down):\n' + sched.map((o, i) => `${String(i + 1).padStart(2)}. ${'          '.repeat(o.t - 1)}${o.op}${o.t}(${o.x})`).join('\n'), board: () => '', steps, r, m: {sched}};
}

// ---------------- GATE: TCP congestion window (Tahoe) ----------------
function pzTcpRun(ss, rtts, timeoutAt) {
  const w = []; let cwnd = 1, th = ss; const why = [];
  for (let k = 1; k <= rtts; k++) {
    w.push(cwnd);
    if (k === timeoutAt) { why.push(`RTT ${k}: cwnd = ${cwnd}. A timeout happens: ssthresh = ${cwnd}/2 = ${Math.max(1, Math.floor(cwnd / 2))}, cwnd resets to 1.`); th = Math.max(1, Math.floor(cwnd / 2)); cwnd = 1; }
    else if (cwnd < th) { const nx = Math.min(2 * cwnd, th); why.push(`RTT ${k}: cwnd = ${cwnd} < ssthresh ${th}: slow start doubles it (capped at ssthresh) → ${nx} next.`); cwnd = nx; }
    else { why.push(`RTT ${k}: cwnd = ${cwnd} ≥ ssthresh ${th}: congestion avoidance adds 1 → ${cwnd + 1} next.`); cwnd += 1; }
  }
  return {w, why};
}
function pzTcp() {
  const ss = pzPick([8, 16]), rtts = 10, timeoutAt = 5 + pzR(4), r = pzTcpRun(ss, rtts, timeoutAt);
  const steps = r.w.map((x, k) => ({q: `cwnd during RTT ${k + 1}? (in MSS)`, kind: 'num', ans: x, why: k ? r.why[k - 1] : 'The connection starts with cwnd = 1 MSS.'}));
  return {title: `TCP Tahoe, initial ssthresh ${ss}`, intro: `cwnd starts at 1 MSS, ssthresh = ${ss}.\nSlow start: double each RTT, but never above ssthresh. Then +1 per RTT.\nA timeout is detected at the end of RTT ${timeoutAt}: ssthresh = cwnd/2 and cwnd = 1.`, board: k => `cwnd so far: ${r.w.slice(0, k).join(', ')}`, steps, r, m: {ss, timeoutAt}};
}


// ---------------- OS: Banker's algorithm ----------------
function pzBankerSafe(alloc, need, avail) {
  const n = alloc.length, m = avail.length, idx = Array.from({length: n}, (_, i) => i), safe = [];
  pzPerms(idx).forEach(o => { let w = avail.slice(), ok = true; for (const i of o) { if (need[i].every((x, j) => x <= w[j])) w = w.map((x, j) => x + alloc[i][j]); else { ok = false; break; } } if (ok) safe.push(o); });
  return safe;
}
function pzBanker() {
  const n = 4, m = 3, alloc = [], max = [];
  for (let i = 0; i < n; i++) { const a = Array.from({length: m}, () => pzR(4)); alloc.push(a); max.push(a.map(x => x + pzR(5))); }
  const avail = Array.from({length: m}, () => pzR(4) + 1), need = max.map((r, i) => r.map((x, j) => x - alloc[i][j]));
  const safe = pzBankerSafe(alloc, need, avail), seq = o => o.map(i => 'P' + i).join(' → ');
  const steps = need.map((r, i) => ({q: `Need of P${i}? (three numbers: A B C)`, kind: 'text', norm: 'nums', ans: r.join(' '), why: `Need = Max − Allocation = [${max[i].join(' ')}] − [${alloc[i].join(' ')}] = [${r.join(' ')}].`}));
  steps.push({q: 'Is the system in a safe state?', kind: 'choice', opts: ['Safe', 'Unsafe'], ans: safe.length ? 'Safe' : 'Unsafe',
    why: safe.length ? `Start with Available [${avail.join(' ')}]. Repeatedly pick a process whose Need ≤ Work, let it finish and add its Allocation to Work. Order ${seq(safe[0])} lets everyone finish, so the state is safe.` : `Starting from Available [${avail.join(' ')}], at some point no remaining process has Need ≤ Work, so not every process can finish: unsafe.`});
  if (safe.length) {
    const all = pzPerms([0, 1, 2, 3]), bad = pzShuffle(all.filter(o => !safe.some(sq => sq.join() === o.join()))).slice(0, 3), opts = pzShuffle([safe[pzR(safe.length)]].concat(bad));
    steps.push({q: 'Which of these is a safe sequence?', kind: 'choice', opts: opts.map(seq), ans: opts.filter(o => safe.some(sq => sq.join() === o.join())).map(seq),
      why: `Check each order step by step: every process must have Need ≤ current Work when its turn comes. Safe orders here include ${safe.slice(0, 3).map(seq).join(', ')}.`});
  }
  const row = (a, i) => `P${i}  ${alloc[i].join(' ')}      ${max[i].join(' ')}`;
  return {title: "Banker's algorithm: 4 processes, 3 resource types", intro: 'Proc Alloc(A B C)  Max(A B C)\n' + alloc.map(row).join('\n') + `\n\nAvailable: ${avail.join(' ')}`, board: () => '', steps, m: {alloc, max, avail}};
}

// ---------------- OS: disk scheduling ----------------
function pzDiskRun(alg, head, reqs, maxCyl) {
  let pos = head, left = reqs.slice(), order = [], dist = 0, dir = 1;
  if (alg === 'FCFS') order = reqs.slice();
  else if (alg === 'SSTF') { while (left.length) { const nx = left.reduce((a, b) => Math.abs(b - pos) < Math.abs(a - pos) || (Math.abs(b - pos) === Math.abs(a - pos) && b < a) ? b : a); order.push(nx); left.splice(left.indexOf(nx), 1); pos = nx; } }
  else { const up = reqs.filter(r => r >= head).sort((a, b) => a - b), down = reqs.filter(r => r < head).sort((a, b) => b - a); order = up.concat(down); }
  pos = head; const path = [head];
  if (alg === 'SCAN' && reqs.some(r => r < head)) { for (const r of order.filter(r => r >= head)) path.push(r); if (path[path.length - 1] !== maxCyl) path.push(maxCyl); for (const r of order.filter(r => r < head)) path.push(r); }
  else for (const r of order) path.push(r);
  for (let i = 1; i < path.length; i++) dist += Math.abs(path[i] - path[i - 1]);
  return {order, dist, path};
}
function pzDisk() {
  const alg = pzPick(['FCFS', 'SSTF', 'SCAN', 'LOOK']), maxCyl = 199, head = 20 + pzR(160);
  const reqs = pzShuffle(Array.from({length: 199}, (_, i) => i + 1).filter(x => x !== head)).slice(0, 6);
  const r = pzDiskRun(alg, head, reqs, maxCyl);
  const steps = []; let pos = head, left = reqs.slice();
  r.order.forEach((c, k) => {
    const why = alg === 'FCFS' ? `FCFS serves requests in arrival order: next is ${c}.` : alg === 'SSTF' ? `SSTF picks the closest pending request to ${pos}: ${c} (distance ${Math.abs(c - pos)}).` : `${alg} keeps moving towards higher cylinders first, serving requests in order; ${r.order.filter(x => x >= head).length && c < head ? 'after the highest request it reverses' + (alg === 'SCAN' ? ' (SCAN first goes all the way to cylinder ' + maxCyl + ')' : '') + '. ' : ''}Next: ${c}.`;
    steps.push({q: `Head at ${pos}. Pending: ${left.slice().sort((a, b) => a - b).join(', ')}. Which cylinder is served next?`, kind: 'choice', opts: left.slice().sort((a, b) => a - b).map(String), ans: String(c), why});
    left.splice(left.indexOf(c), 1); pos = c;
  });
  steps.push({q: 'Total head movement (in cylinders)?', kind: 'num', ans: r.dist, why: `Head path: ${r.path.join(' → ')}. Add the distances: ${r.path.slice(1).map((x, i) => Math.abs(x - r.path[i])).join(' + ')} = ${r.dist}.`});
  return {title: `${alg} disk scheduling`, intro: `Cylinders 0–${maxCyl}. Head starts at ${head}${alg === 'SCAN' || alg === 'LOOK' ? ', moving towards HIGHER cylinders' : ''}.\nRequest queue (arrival order): ${reqs.join(', ')}` + (alg === 'SSTF' ? '\nTie: pick the lower cylinder.' : '') + (alg === 'SCAN' ? '\nSCAN goes to the last cylinder before reversing; LOOK reverses at the last request.' : ''), board: () => '', steps, m: {alg, head, reqs}};
}

// ---------------- OS: paging address translation ----------------
function pzPaging() {
  const off = pzPick([8, 9, 10]), L = off + pzPick([2, 3, 4]), pages = 2 ** (L - off);
  const frames = pzShuffle(Array.from({length: 64}, (_, i) => i)).slice(0, pages), la = pzR(2 ** L), pg = Math.floor(la / 2 ** off), o = la % 2 ** off, pa = frames[pg] * 2 ** off + o;
  const steps = [
    {q: 'How many OFFSET bits?', kind: 'num', ans: off, why: `Offset bits = log₂(page size) = log₂(${2 ** off}) = ${off}.`},
    {q: 'How many PAGE NUMBER bits?', kind: 'num', ans: L - off, why: `Page bits = logical address bits − offset bits = ${L} − ${off} = ${L - off} (so ${pages} pages).`},
    {q: `Logical address ${la}: page number?`, kind: 'num', ans: pg, why: `Page = ⌊${la} / ${2 ** off}⌋ = ${pg}.`},
    {q: `Logical address ${la}: offset?`, kind: 'num', ans: o, why: `Offset = ${la} mod ${2 ** off} = ${o}.`},
    {q: 'Physical address? (decimal)', kind: 'num', ans: pa, why: `The page table maps page ${pg} → frame ${frames[pg]}. Physical = frame × page size + offset = ${frames[pg]} × ${2 ** off} + ${o} = ${pa}.`}];
  return {title: 'Paging: translate an address', intro: `${L}-bit logical addresses, page size ${2 ** off} bytes.\nPage table (page → frame):\n` + frames.map((f, i) => `  ${i} → ${f}`).join('\n'), board: () => '', steps, m: {L, off, frames, la}};
}

// ---------------- System design: capacity estimation ----------------
function pzCapacity() {
  const dau = pzPick([1, 2, 5, 10, 20, 50]) * 1e6, rpu = pzPick([5, 10, 20, 40]), peak = pzPick([2, 3, 5]), wr = pzPick([0.1, 0.2, 0.5]), kb = pzPick([1, 2, 5, 10]), days = 365 * pzPick([1, 3, 5]);
  const qps = Math.round(dau * rpu / 86400), pk = qps * peak, writes = dau * rpu * wr, tb = Math.round(writes * kb * 1e3 * days / 1e12 * 10) / 10;
  const steps = [
    {q: 'Average requests per second (QPS)? (round to the nearest whole number)', kind: 'num', ans: qps, tol: 1, why: `${dau / 1e6}M users × ${rpu} requests = ${(dau * rpu / 1e6).toLocaleString()}M requests/day. A day has 86,400 seconds (≈ 10⁵ for quick estimates): ${(dau * rpu).toLocaleString()} / 86,400 ≈ ${qps}.`},
    {q: 'Peak QPS?', kind: 'num', ans: pk, tol: peak, why: `Peak = average × ${peak} = ${pk}. Design servers for the peak, not the average.`},
    {q: `Storage needed for ${days / 365} year${days > 365 ? 's' : ''} of writes, in TB (1 decimal)?`, kind: 'num', ans: tb, tol: 0.15, why: `Writes/day = ${(dau * rpu).toLocaleString()} × ${wr} = ${writes.toLocaleString()}. Each is ${kb} KB → ${(writes * kb / 1e6).toLocaleString()} GB/day. × ${days} days = ${tb} TB (using 1 KB = 10³ bytes, 1 TB = 10¹² bytes).`}];
  return {title: 'Back-of-the-envelope capacity estimate', intro: `Daily active users: ${dau / 1e6} million\nRequests per user per day: ${rpu}\nPeak traffic: ${peak}× the average\n${wr * 100}% of requests are writes, each storing ${kb} KB\nKeep data for ${days / 365} year${days > 365 ? 's' : ''} (365-day years)`, board: () => '', steps, m: {dau, rpu, peak, wr, kb, days}};
}

// ---------------- System design: consistent hashing ----------------
function pzHashRing() {
  const pos = pzShuffle(Array.from({length: 100}, (_, i) => i)).slice(0, 4).sort((a, b) => a - b), names = ['S1', 'S2', 'S3', 'S4'];
  const servers = pos.map((p, i) => ({n: names[i], p})), keys = pzShuffle(Array.from({length: 100}, (_, i) => i).filter(x => !pos.includes(x))).slice(0, 5).map((h, i) => ({k: 'key' + (i + 1), h}));
  const owner = (h, list) => (list.find(s => s.p >= h) || list[0]).n;
  const steps = keys.map(K => ({q: `${K.k} hashes to ${K.h}. Which server stores it?`, kind: 'choice', opts: names, ans: owner(K.h, servers), why: `Walk clockwise from ${K.h} to the first server position: ${owner(K.h, servers)}${servers.every(s => s.p < K.h) ? ' (wrapping past 99 back to the start of the ring)' : ''}.`}));
  const gone = pzPick(servers), rest = servers.filter(s => s !== gone);
  const moved = keys.filter(K => owner(K.h, servers) === gone.n).map(K => K.k);
  steps.push({q: `${gone.n} crashes and is removed. Select EVERY key that moves to another server.`, kind: 'multi', opts: keys.map(K => K.k), ans: moved.slice().sort(),
    why: `Only the keys that were on ${gone.n} move (to the next server clockwise, ${owner(gone.p, rest)}): ${moved.join(', ') || 'none'}. That is the point of consistent hashing: with mod-N hashing almost every key would move.`});
  return {title: 'Consistent hashing ring (0–99)', intro: 'Servers on the ring: ' + servers.map(s => `${s.n} at ${s.p}`).join(', ') + '\nA key is stored on the first server at or after its hash, going clockwise (wrapping 99 → 0).', board: () => '', steps, m: {pos, keys: keys.map(K => K.h), gone: names.indexOf(gone.n)}};
}

// ---------------- System design: token bucket rate limiter ----------------
function pzTokenRun(cap, rate, times) {
  let tok = cap, last = 0; const out = [];
  for (const t of times) { tok = Math.min(cap, tok + rate * (t - last)); last = t; if (tok >= 1) { tok -= 1; out.push({ok: true, tok}); } else out.push({ok: false, tok}); }
  return out;
}
function pzToken() {
  const cap = pzPick([3, 4, 5]), rate = pzPick([1, 2]) / pzPick([1, 2]);
  let t = 0; const times = [];
  for (let i = 0; i < 9; i++) { times.push(t); t += pzPick([0, 0, 0, 1, 1, 2]); }
  const r = pzTokenRun(cap, rate, times);
  const steps = times.map((tm, i) => ({q: `Request ${i + 1} arrives at t = ${tm}s. Allowed or rejected?`, kind: 'choice', opts: ['Allowed', 'Rejected (429)'], ans: r[i].ok ? 'Allowed' : 'Rejected (429)',
    why: `Refill since the last request, capped at ${cap}; then a request needs 1 token. ${r[i].ok ? 'A token was available' : 'Fewer than 1 token'}: ${r[i].ok ? 'allowed' : 'rejected'}, leaving ${Math.round(r[i].tok * 100) / 100} token${r[i].tok === 1 ? '' : 's'}.`}));
  steps.push({q: 'How many requests were rejected?', kind: 'num', ans: r.filter(x => !x.ok).length, why: 'Count the rejections above. Bursts are allowed up to the bucket size, then the refill rate limits the long-run throughput.'});
  return {title: 'Token bucket rate limiter', intro: `Bucket capacity: ${cap} tokens, starts full.\nRefill: ${rate} token${rate === 1 ? '' : 's'} per second (continuous, never above ${cap}).\nEach request uses 1 token; with fewer than 1 token it is rejected.\nRequest times (s): ${times.join(', ')}`, board: k => `Requests so far: ${r.slice(0, k).map(x => x.ok ? '✅' : '⛔').join(' ')}`, steps, m: {cap, rate, times}};
}

var PZ_TYPES = [
  {id: 'seat', sec: 'nqt', name: 'Linear seating', emoji: '🪑', gen: pzSeatLinear,
   idea: 'A row of people facing north: seat 1 is the left end. Turn each clue into a position fact, place the most definite clue first, and keep a written row.',
   rules: ['Facing north, left = towards seat 1, right = towards the last seat', '"Immediately left of Y" = the seat just before Y; "second to the right of Y" = two seats after Y', '"Exactly k people between X and Y" = their seat numbers differ by k + 1', 'Place fixed seats (ends, middle) first, then pairs, then use the "not" clues to decide between options']},
  {id: 'circle', sec: 'nqt', name: 'Circular seating', emoji: '⭕', gen: pzSeatCircle,
   idea: 'Around a table, rotations are the same arrangement, so fix one person and place everyone relative to them.',
   rules: ['Facing the centre: your LEFT is the next seat clockwise, your RIGHT is the next seat anticlockwise', 'With 6 seats, opposite = 3 seats away', '"X sits between Y and Z" means X\'s two neighbours are Y and Z', 'Fix one person, place the opposite and adjacent clues around them']},
  {id: 'grid', sec: 'nqt', name: 'Logic grid', emoji: '🧮', gen: pzLogicGrid,
   idea: 'Each person matches exactly one city and one language. Mark definite matches, cross out impossible ones, and use "only one left" elimination.',
   rules: ['A "yes" in a row means "no" for everyone else in that column', 'Chain clues: city → language → person', 'When three options in a row are crossed out, the fourth is the answer']},
  {id: 'page', sec: 'gate', name: 'Page replacement', emoji: '📄', gen: pzPage,
   idea: 'Memory holds a few frames. On a miss with full frames, the policy picks a victim.',
   rules: ['FIFO: evict the page loaded earliest (hits do not change the order)', 'LRU: evict the page whose last use is oldest', 'Optimal: evict the page needed farthest in the future (or never again)', 'Every miss is a page fault, including filling empty frames']},
  {id: 'sched', sec: 'gate', name: 'CPU scheduling', emoji: '⏱️', gen: pzSched,
   idea: 'Draw the Gantt chart first; completion, turnaround and waiting times all come from it.',
   rules: ['Turnaround = completion − arrival; waiting = turnaround − burst', 'FCFS: in arrival order; SJF: shortest burst among the arrived ones, no preemption', 'SRTF: at every moment run the shortest REMAINING time', 'RR: each process runs up to one quantum, then goes to the back of the queue', 'If nothing has arrived yet, the CPU is idle']},
  {id: 'cache', sec: 'gate', name: 'Cache address bits', emoji: '🧠', gen: pzCache,
   idea: 'An address splits into tag | index | offset.',
   rules: ['offset = log₂(block size)', 'lines = cache size / block size; sets = lines / ways', 'index = log₂(sets) (0 for fully associative)', 'tag = address bits − index − offset', 'set = (address / block size) mod sets']},
  {id: 'dfa', sec: 'gate', name: 'DFA tracing', emoji: '🤖', gen: pzDfa,
   idea: 'A DFA reads one symbol at a time and follows exactly one arrow. The string is accepted if the last state is accepting.',
   rules: ['Start in the → state', 'Read the next symbol, move to δ(state, symbol) from the table', 'After the last symbol: accept only if the state is marked *', 'To name the language, test short strings: ε, a, b, aa, ab, …']},
  {id: 'subnet', sec: 'gate', name: 'IPv4 subnetting', emoji: '🌐', gen: pzSubnet,
   idea: 'A /p prefix keeps the first p bits as the network part.',
   rules: ['Mask: p ones then zeros, e.g. /26 = 255.255.255.192', 'Block size in the interesting octet = 256 − mask octet', 'Network = address rounded down to a multiple of the block size; broadcast = network + block − 1', 'Usable hosts = 2^(32 − p) − 2']},
  {id: 'heap', sec: 'gate', name: 'Heap insertion', emoji: '🔺', gen: pzHeap,
   idea: 'A heap is a complete binary tree stored in an array. Insert at the end and sift up; delete the root by moving the last element up and sifting down.',
   rules: ['Parent of i = ⌊(i − 1)/2⌋; children = 2i + 1 and 2i + 2', 'Min-heap: every parent ≤ its children (max-heap: ≥)', 'Sift up: swap with the parent while the order is violated', 'Sift down: swap with the smaller child (min-heap) or larger child (max-heap)']},
  {id: 'serial', sec: 'gate', name: 'Conflict serializability', emoji: '🔀', gen: pzSerial,
   idea: 'Build the precedence graph: an edge Ti → Tj for every conflicting pair where Ti\'s operation comes first. No cycle = conflict serializable.',
   rules: ['Conflict = different transactions, same item, at least one write (R-W, W-R, W-W)', 'R-R is never a conflict', 'Acyclic graph → serializable; any topological order is an equivalent serial schedule']},
  {id: 'banker', sec: 'gate', name: "Banker's algorithm", emoji: '🏦', gen: pzBanker,
   idea: 'Deadlock avoidance: only grant resources if the system stays in a SAFE state, where some order lets every process finish.',
   rules: ['Need = Max − Allocation', 'Work starts as Available', 'Pick any process with Need ≤ Work, let it finish: Work += its Allocation', 'If every process can finish this way, the state is safe; the order is a safe sequence']},
  {id: 'disk', sec: 'gate', name: 'Disk scheduling', emoji: '💽', gen: pzDisk,
   idea: 'The disk arm moves between cylinders; the order you serve requests in decides the total head movement.',
   rules: ['FCFS: arrival order', 'SSTF: always the closest pending request', 'SCAN (elevator): sweep in one direction to the END of the disk, then reverse', 'LOOK: like SCAN but reverse at the last request', 'Total movement = sum of |next − current|']},
  {id: 'paging', sec: 'gate', name: 'Paging address translation', emoji: '🗺️', gen: pzPaging,
   idea: 'A logical address splits into page number | offset; the page table turns the page number into a frame number.',
   rules: ['offset bits = log₂(page size)', 'page number = address / page size; offset = address mod page size', 'physical = frame × page size + offset']},
  {id: 'capacity', sec: 'sd', name: 'Capacity estimation', emoji: '📊', gen: pzCapacity,
   idea: 'System design interviews start with rough numbers: requests per second and storage, to size servers and databases.',
   rules: ['QPS = daily requests / 86,400 (≈ 10⁵ for quick maths)', 'Plan for peak = average × peak factor', 'Storage = writes per day × size × days kept', '1 KB = 10³ B, 1 GB = 10⁹ B, 1 TB = 10¹² B for estimates']},
  {id: 'ring', sec: 'sd', name: 'Consistent hashing', emoji: '💍', gen: pzHashRing,
   idea: 'Servers and keys sit on a hash ring. A key belongs to the next server clockwise, so adding or removing a server moves only the keys next to it.',
   rules: ['Walk clockwise from the key\'s hash to the first server', 'Wrap around past the largest position', 'Removing a server moves only its keys to the next server', 'With hash mod N, changing N moves almost every key']},
  {id: 'token', sec: 'sd', name: 'Token bucket rate limiter', emoji: '🪣', gen: pzToken,
   idea: 'A rate limiter lets short bursts through (up to the bucket size) but limits the long-run rate to the refill rate.',
   rules: ['The bucket starts full', 'Before each request, add rate × elapsed seconds, capped at the capacity', 'A request needs 1 token, otherwise it is rejected with HTTP 429']},
  {id: 'tcp', sec: 'gate', name: 'TCP congestion window', emoji: '📈', gen: pzTcp,
   idea: 'TCP grows cwnd fast (slow start) until ssthresh, then slowly (congestion avoidance). Tahoe resets to 1 on a timeout.',
   rules: ['Slow start: cwnd doubles each RTT, capped at ssthresh', 'Congestion avoidance: cwnd + 1 per RTT', 'Timeout: ssthresh = cwnd / 2, cwnd = 1, slow start again']},
];
if (typeof module !== 'undefined') module.exports = {pzBankerSafe, pzDiskRun, pzTokenRun, PZ_RNG, PZ_TYPES, pzPageRunner, pzSchedRun, pzHeapIns, pzHeapDel, pzSerialRun, pzTcpRun, PZ_DFAS, pzPerms};
