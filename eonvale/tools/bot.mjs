// Bot-Partie fürs Balancing: platziert, baut aus, sammelt, verteidigt und stimmt ab, bis zum Ende. Meldet Dauer je Zeitalter und Überfälle.
//   node eonvale/tools/bot.mjs [spieler] [soldaten 0..1]
import * as X from '../js/sim.js'; import * as G from '../js/grid.js';
export const lcg = seed => { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; };
// Entscheidungen einer Sekunde: A(i, aktion) führt als Spieler i aus. Auch im Browser benutzbar (play.mjs).
export function think(S, A, n, { rnd = Math.random, army = 1, path = 'trade', pick = false } = {}) {
  if (S.vote) { const o = S.vote.k === 'ev' ? X.voteOpts(S) : S.vote.k === 'path' ? [path] : ['flint']; for (let i = 0; i < n; i++) { if (!A(i, { t: 'vote', x: o[0] }).ok) A(i, { t: 'vote', x: o.at(-1) }); } }
  if (!army) { S.auto = false; for (const f of S.folk) if (!f.j || ['guard', 'archer', 'scout'].includes(f.j)) { const j = X.JOBS.filter(j => !['guard', 'archer', 'scout', 'build'].includes(j) && S.jobs[j] < X.slots(S, j)).sort((a, b) => S.jobs[a] / X.slots(S, a) - S.jobs[b] / X.slots(S, b))[0]; if (j) A(0, { t: 'assign', id: f.i, j }); } }
  const want = {}; const add = c => { for (const r in c || {}) want[r] = (want[r] || 0) + c[r]; };
  const ms = G.SECT.findIndex(s => s.mon === S.age), cl = X.claimable(S); if (S.land.includes(ms)) { if (!S.mon.paid && !S.mon.done) add(X.monStage(S).cost); } else if (cl.includes(ms)) { const c = X.claimCost(S, 'build'); if (!A(0, { t: 'claim', s: ms, w: 'build' }).ok) add(c); }
  const t = Object.keys(X.TECH).filter(k => X.TECH[k].age <= S.age && !S.tech.includes(k)).sort((a, b) => X.TECH[a].cost - X.TECH[b].cost)[0]; if (t) { add({ know: X.techCost(S, t) }); A(0, { t: 'tech', id: t }); }
  if (S.fire < 45) A(0, { t: 'fire' });
  if (cl.length && S.land.length < 2 + S.age * 2 && !cl.includes(ms) && S.land.includes(ms)) A(0, { t: 'claim', s: cl[0], w: 'build' });
  for (const b of S.b) if (b.d && !b.c) { if (!A(1, { t: 'fix', id: b.id }).ok) add(X.fixCost(S, b)); }
  // bauen: erst Wohnraum, wenn voll; sonst das Billigste
  const full = S.pop >= X.housing(S) - 1, L = []; for (const k of X.SITES) if (X.canBuild(S, k) && (k !== 'tower' || X.of(S, 'tower').length < 1 + (S.raidN > 1)) && (k !== 'home' || full) && (k !== 'store' || X.of(S, 'store').length < (S.b.length > 4) + (S.age > 0)) && (k !== 'arms' || S.raidN > 0) && army + (k !== 'tower')) L.push([k, 'place', X.placeCost(S, k)]);
  for (const b of S.b) if (!b.d && !b.c && (b.t !== 'home' || full)) { const c = X.upCost(S, b); if (c) L.push([b.id, 'up', c]); }
  const can = c => Object.keys(c).every(r => S.res[r] >= c[r] || X.canWork(S, Object.keys(X.NODE_RES).find(k => X.NODE_RES[k] === r))); for (let k = L.length; k--;) if (!can(L[k][2])) L.splice(k, 1);      // ohne Sägewerk keine Bretter: erst das Sägewerk
  const sum = c => Object.entries(c).reduce((a, [r, v]) => a + v, 0); L.sort((a, b) => sum(a[2]) * (a[1] === 'place' ? .6 : 1) * (a[0] === 'home' ? .4 : 1) - sum(b[2]) * (b[1] === 'place' ? .6 : 1) * (b[0] === 'home' ? .4 : 1));
  if (L[0]) { const [k, what, c] = L[0]; if (X.canPay(S, c)) { if (what === 'up') A(1, { t: 'up', id: k }); else { const p = G.auto(S, k, rnd); if (p) A(1, { ...p, t: 'place', b: k }); else if (S.time % 60 < 1) console.log('kein Platz für', k, S.age); } } else if (S.time % 3 < 2) add(c); }
  // Steinstraßen von den Erzeugern zum nächsten Lager, Verpflegung für die größten Betriebe
  if (S.time % 20 < 1 && S.b.length > 4) for (const b of S.b) if (['food', 'wood', 'stone', 'mine'].includes(b.t) && X.works(b)) { const [x, y] = G.hub(S, b.id), [u, v] = G.hub(S, G.nearStore(S, b.id)), n = G.roadPath(S, [x, y], [u, v]).length, c = X.roadCost(S, n); if (n && S.res.stone > c.stone * 2.5) { A(1, { t: 'road', x, y, u, v }); break; } if (!b.e && S.res[X.feedRes(S)] > 200 * (1 + S.age * 3)) A(1, { t: 'feed', id: b.id }); }
  if (S.pop < X.housing(S)) add({ [X.popRes(S)]: X.popCost(S) });
  if (!S.mon.paid && !S.mon.done && S.land.includes(ms) && X.canPay(S, X.monStage(S).cost)) A(0, { t: 'pay' });
  if (S.age && S.festCd <= 0 && X.canPay(S, X.festCost(S))) A(0, { t: 'fest' }); if (S.fest > 0) for (let i = 1; i < n; i++) A(i, { t: 'fest' });
  for (const p of new Set(S.paths)) if (!S.cd[p]) A(0, { t: 'power', p });
  if (X.leapReady(S)) A(0, { t: 'leap' });
  for (let i = 0; i < n; i++) { let node = 'food'; const yd = S.b.find(b => b.c); if (X.canWork(S, 'event')) node = 'event'; else if (!pick && S.time % 4 >= 1) continue; else if (yd && i === 0 && yd.c.k > 0) node = 'b' + yd.id; else if (X.canWork(S, 'claim') && i === 0) node = 'claim'; else if (X.canWork(S, 'monument')) node = 'monument'; else { let best = -1; for (const r in want) { const k = Object.keys(X.NODE_RES).find(k => X.NODE_RES[k] === r), lack = (want[r] - S.res[r]) / want[r]; if (lack > best && k && X.canWork(S, k)) { best = lack; node = k; } } } A(i, { t: 'work', node }); }
}
// gap/acts: gemütliches Spiel, nur alle gap Sekunden höchstens acts Aktionen (Arbeitsplatz wählen und abstimmen zählt nicht)
export function play(n = 1, { seed = 7, maxT = 3 * 3600, army = 1, gap = 1, acts = Infinity, hook } = {}) {
  const rnd = lcg(seed), S = X.create('BBBBB', 0, [], 1, rnd), ids = Array.from({ length: n }, (_, i) => 'player' + i), paths = ['trade', 'lore', 'war'], marks = [], st = { raids: 0, won: 0, ruin: 0, ev: 0, evWin: 0 };
  ids.forEach((id, i) => X.join(S, id, { name: 'P' + i, role: X.ROLES[i % 3] })); let left = acts; const A = (i, a) => { const free = a.t === 'work' || a.t === 'vote'; if (!free && left < 1) return { ok: false }; const r = X.act(S, ids[i % n], a, rnd); if (r.ok && !free) left--; return r; }; A(0, { t: 'auto', on: true });
  let age = 0, stuck = 0, seen = 0;
  while (!S.over && S.time < maxT) {
    for (let q = 0; q < 4; q++) X.tick(S, .25, true, rnd); S.last += 1000; hook?.(S);
    for (const l of S.log) if (l.n > seen) { if (l.k === 'raid') st.raids++; if (l.k === 'raidWin') st.won++; if (l.k === 'ruin') st.ruin++; if (l.k === 'ev') st.ev++; if (l.k === 'evWin') st.evWin++; } seen = S.logN;
    if (S.age !== age) { marks.push(S.time); age = S.age; } st.lag = (st.lag || 0) + S.lag; st.free = (st.free || 0) + X.free(S) / S.pop;
    if (Math.floor(S.time) % gap === 0) { left = acts; think(S, A, n, { rnd, army, path: paths[(S.age + seed) % 3], pick: gap > 1 }); }
    if (S.time - (marks.at(-1) || 0) > 3600) { stuck = 1; break; }
  }
  marks.push(S.time); return { S, marks, stuck, st };
}
if (typeof process !== 'undefined' && import.meta.url === 'file://' + process.argv[1]) {
  const f = t => `${Math.floor(t / 60)}:${String(Math.round(t % 60)).padStart(2, '0')}`;
  for (const [n, army, seed] of process.argv[2] ? [[+process.argv[2], +(process.argv[3] ?? 1), 7]] : [[1, 1, 7], [1, 1, 99], [1, 0, 7], [2, 1, 7], [4, 1, 7]]) {
    const { S, marks, stuck, st } = play(n, { army, seed }); console.log(`${n} Spieler, Soldaten ${army ? 'ja' : 'nein'}: ` + marks.map((m, i) => `Z${i + 1} ${f(m - (marks[i - 1] || 0))}`).join(' · ') + ` · gesamt ${f(S.time)} · ${S.pop} Leute · Überfälle ${st.won}/${st.raids} abgewehrt, ${st.ruin} zerstört · Ereignisse ${st.evWin}/${st.ev} · Träger ${Math.round(st.free / S.time * 100)} % · Rückstand ${(st.lag / S.time).toFixed(1)} · Straße ${S.road.length} · Gebiete ${S.land.length}${stuck ? ' · HÄNGT ' + JSON.stringify({ age: S.age, pop: S.pop, hous: X.housing(S), res: S.res, mon: S.mon, b: S.b.map(b => b.t + b.l + (b.d ? 'x' : '')).join(), tech: S.tech.length, jobs: S.jobs, free: X.free(S), lag: S.lag, trip: S.trip.length, land: S.land, claim: S.claim, net: S.net, o: S.b.map(b => [b.t, b.o | 0, b.u, b.i, b.c]) }) : ''}`);
  }
}
