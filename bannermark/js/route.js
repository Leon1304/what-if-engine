// Handelsroute: Die Handelsposten (t:'mark' in W.marks) liegen an einer Straße, auf der Kutschen fahren. Hält eine am Posten, bekommt sein Besitzer den gewählten Rohstoff.
// Eine Strecke je Landfläche, mit Kehre an beiden Enden. Posten allein auf einer Insel beliefert ein Handelsschiff, und wo auch kein tiefes Wasser ist, kommt die Ware im gleichen Takt von selbst.
// Ab der Bannerzeit baut der Besitzer eines Postens die Strecke zur Eisenbahn aus: für alle, die an ihr Posten halten. Wasserstrecken bekommen ein Dampfschiff.
// Zum Spielstand gehört nur, wo die Wagen sind und was ausgebaut ist. Die Strecke selbst folgt immer aus der Karte. Ohne DOM und bitgenau wie sim.js.
//   W.route   Zellen aller Landstrecken der Reihe nach    W.way  1 = Straßenzelle (nicht bebaubar)
//   W.lines   [{ kind: 'land'|'sea'|'fix', posts: [Nummer in W.marks], cells (Rundkurs), L (Weg bis dorthin), len, stops: [[Weg, Posten]], lv: 0|1, up (Takt, zu dem die Bahn fertig ist), by (Posten, der ausbaut), cars: [{ x (Weg), i (nächster Halt), w (Halt noch so viele Takte), b (steht vor einer Lücke seit … Takten) }] }]
import { C, BUILDINGS } from './data.js'; import { noise } from './num.js';
const HZ = 10, INF = 1e9;
export const RAIL = { age: 3, cost: [0, 200, 350, 150], time: 45 };
export const XPR = 4;                                         // Wahl 4: Erfahrung für die Heimat statt eines Rohstoffs
const SPEED = [3.4, 7.2], WAIT = [30, 25], RATE = [.85, 1.5], ROUND = 65, MEND = 1800;      // Tempo, Halt in Takten, Ertrag je Posten und Sekunde (Kutsche, Bahn) · alle ROUND Sekunden eine Kutsche · MEND Takte bis die Händler eine Brücke flicken
const XPK = .35, TAX = 1.5;
const near4 = N => [1, -1, N, -N];

// ---------- Strecke legen ----------
// Kürzeste Wege von s über die Kosten K (Zellen mit K >= INF sind gesperrt). Schräg nur, wenn beide Nachbarn frei sind
// G: Brückenzellen und ihre Köpfe mit Richtung (1 = entlang x, 2 = entlang y): auf eine Brücke geht es nur gerade an ihren Enden, nie durchs Geländer
function spread(N, K, s, G) {
  const D = new Float64Array(N * N).fill(INF), F = new Int32Array(N * N).fill(-1), hk = [], hv = []; D[s] = 0;
  const push = (k, v) => { let i = hk.length; hk.push(k); hv.push(v); while (i) { const p = (i - 1) >> 1; if (hk[p] <= k) break; hk[i] = hk[p]; hv[i] = hv[p]; i = p; } hk[i] = k; hv[i] = v; };
  const pop = () => { const v = hv[0], k = hk.pop(), w = hv.pop(), n = hk.length; if (n) { let i = 0; for (;;) { let c = i * 2 + 1; if (c >= n) break; if (c + 1 < n && hk[c + 1] < hk[c]) c++; if (hk[c] >= k) break; hk[i] = hk[c]; hv[i] = hv[c]; i = c; } hk[i] = k; hv[i] = w; } return v; };
  const done = new Uint8Array(N * N); push(0, s);
  while (hk.length) { const c = pop(); if (done[c]) continue; done[c] = 1; for (const [dx, dy, q] of [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.4142], [-1, 1, 1.4142], [1, -1, 1.4142], [-1, -1, 1.4142]]) { const j = c + dy * N + dx; if (j < 0 || j >= N * N || done[j] || K[j] >= INF || (q > 1 && (K[c + dx] >= INF || K[c + dy * N] >= INF)) || (G && G[c] !== G[j] && (q > 1 || (G[c] || G[j]) !== (dx ? 1 : 2)))) continue; const v = D[c] + q * (K[c] + K[j]) * .5; if (v < D[j]) { D[j] = v; F[j] = c; push(v, j); } } }
  return { D, F };
}
const trace = (F, c) => { const o = []; for (; c >= 0; c = F[c]) o.push(c); return o.reverse(); };
// Kürzester offener Weg über alle Orte (höchstens fünf Posten, also einfach alle Reihenfolgen)
function order(n, d) { let best = null, bv = INF; const go = (o, v) => { if (v >= bv) return; if (o.length === n) { bv = v; best = o.slice(); return; } for (let i = 0; i < n; i++) if (!o.includes(i)) { o.push(i); go(o, v + (o.length > 1 ? d(o[o.length - 2], i) : 0)); o.pop(); } }; go([], 0); return best; }
const ring = (N, x, y) => { const o = []; for (let i = -1; i < 2; i++) o.push([x + i, y + 2]); o.push([x + 2, y + 2]); for (let j = 1; j >= -1; j--) o.push([x + 2, y + j]); for (let i = 1; i >= -1; i--) o.push([x + i, y - 1]); for (let j = 0; j < 2; j++) o.push([x - 1, y + j]); return o.map(([a, b]) => b * N + a); };      // zwölf Zellen um einen Posten, ab der Ecke links vorn

// Aus der frisch erzeugten Karte M: Strecken legen und Bäume wie Vorkommen auf ihnen entfernen (M.res, M.amt). sm = tiefes Wasser
export function lay(M, sm) {
  const { N, ter, res, amt } = M, P = M.marks, way = new Uint8Array(N * N), route = [], lines = []; if (!P.length) return { way, route, lines };
  const at = (x, y) => y * N + x, deck = new Uint8Array(N * N), K = new Float64Array(N * N), land = c => (ter[c] === 0 || (ter[c] === 2 && !M.ex?.ice) || deck[c]);      // auf Eis fährt niemand: es bricht
  for (const [x, y, w, h] of M.bridges) for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) deck[at(i, j)] = w > h ? 1 : 2;
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const c = at(x, y); if (x < 4 || y < 4 || x > N - 5 || y > N - 5 || !land(c) || M.land?.bed?.[c] || M.land?.quart?.[c]) { K[c] = INF; continue; }
    let k = deck[c] ? 1.2 : ter[c] === 2 ? 2.4 : 1; const r = res[c]; k += r === 1 ? .7 : r && r < 5 ? 9 : 0; k += noise(x * .11, y * .11, (M.seed | 0) + 71) * 1.1;      // sanfte Bögen statt schnurgerader Striche
    if (!deck[c]) for (const d of near4(N)) if (!land(c + d)) k += .5; for (const [bx, by] of M.bases) { const d = Math.sqrt((x - bx) * (x - bx) + (y - by) * (y - by)); if (d < 17) k += (17 - d) * 1.3; } if (M.land?.fast?.[c]) k *= .45; K[c] = k;
  }
  // Feste Orte der Sonderkarten (places.js, sonder.js) stehen erst nach der Strecke, sperren sie aber schon jetzt: mit einer Zelle Abstand
  const shut = (x, y, w, h) => { for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) if (i >= 0 && j >= 0 && i < N && j < N) K[at(i, j)] = INF; }; for (const [x, y] of P) shut(x, y, 2, 2); for (const [x, y] of M.posts) shut(x - 1, y - 1, 5, 5); const k = M.land?.k, m = (N >> 1) - 1; for (const [x, y] of ['citadel', 'wrecks', 'banditking'].includes(k) ? [[m, m]] : k === 'kings' ? M.land.tombs : k === 'tunnels' ? M.land.adits : []) shut(x - 1, y - 1, 5, 5); for (const [x, y] of M.camps) shut(x - 2, y - 2, 5, 5); for (const [x, y] of M.bases) shut(x - 5, y - 5, 11, 11);
  // Brückenköpfe: zwei Zellen weit geradeaus, außer dicht an einem Posten
  const G = deck.slice(); for (const [x, y, w, h] of M.bridges) for (let k = 1; k < 3; k++) for (let i = 0; i < Math.min(w, h); i++) for (const [a, b] of w > h ? [[x - k, y + i], [x + w - 1 + k, y + i]] : [[x + i, y - k], [x + i, y + h - 1 + k]]) if (a > 0 && b > 0 && a < N && b < N && !G[at(a, b)] && K[at(a, b)] < INF && !P.some(([u, v]) => a >= u - 1 && b >= v - 1 && a <= u + 2 && b <= v + 2)) G[at(a, b)] = w > h ? 1 : 2;
  // Halteplatz: vor dem Posten, sonst die nächste freie Zelle am Rand
  const R = P.map(([x, y]) => ring(N, x, y)), halt = R.map(L => [1, 2, 3, 0, 4, 11, 5, 10, 6, 9, 7, 8].map(i => L[i]).find(c => K[c] < INF) ?? -1);
  // Geht es so nicht zu jedem Posten (schmales Ufer am Brückenkopf), darf die Straße dort auch schräg auf die Brücke
  const all = g => halt.map(h => (h < 0 ? null : spread(N, K, h, g))), met = S => S.reduce((n, s) => n + (s ? halt.filter(h => h >= 0 && s.D[h] < INF).length : 0), 0); let S = all(G), g0 = G; if (M.bridges.length && met(S) < halt.length * halt.length) { const T = all(deck); if (met(T) > met(S)) { S = T; g0 = deck; } }
  const group = (n, ok) => { const L = [], used = new Set(); for (let i = 0; i < n; i++) { if (used.has(i)) continue; const g = [i]; used.add(i); for (let j = i + 1; j < n; j++) if (!used.has(j) && ok(i, j)) { g.push(j); used.add(j); } L.push(g); } return L; }, alone = [];
  for (const g of group(P.length, (i, j) => S[i] && halt[j] >= 0 && S[i].D[halt[j]] < INF)) {
    if (g.length < 2) { alone.push(g[0]); continue; } const o = order(g.length, (a, b) => S[g[a]].D[halt[g[b]]]).map(i => g[i]), cells = [halt[o[0]]], stops = [[0, o[0]]];
    // Etappe für Etappe: neben schon gelegter Straße wird es teuer, damit die Strecke nicht auf sich selbst zurückläuft
    const add = []; for (let i = 1; i < o.length; i++) { const T = spread(N, K, halt[o[i - 1]], g0), L = trace(T.F, halt[o[i]]); for (const c of L) { const X = c % N, Y = (c / N) | 0; for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) { const q = at(X + a, Y + b); if (K[q] < INF && !deck[q] && ter[q] !== 2) { K[q] += a || b ? 1.2 : 2.5; add.push(q); } } } for (const c of L.slice(1)) cells.push(c); stops.push([cells.length - 1, o[i]]); }
    for (const c of cells) route.push(c); lines.push(make('land', o, cells, stops, [R[o[0]], R[o[o.length - 1]]].map(L => (L.some(c => deck[c]) ? null : L)), K, N));
  }
  if (alone.length) sea(M, sm, alone, lines);
  for (const l of lines) if (l.kind === 'land') for (const c of l.cells) way[c] = 1;
  const wipe = c => { res[c] = 0; amt[c] = 0; }; for (let c = 0; c < N * N; c++) if (way[c]) { if (res[c] && res[c] !== 6) wipe(c); for (const d of near4(N)) if (res[c + d] === 1 && !way[c + d]) wipe(c + d); }
  return { way, route, lines };
}
// Rundkurs: hin, Kehre um den letzten Posten, zurück, Kehre um den ersten. rings = Zellen um die beiden Endposten
function make(kind, posts, path, stops, rings, K, N) {
  const n = path.length, cells = path.slice(), at = stops.map(([i, p]) => [i, p]);
  // Wie herum? So, dass die Kehre nicht gleich wieder auf der ankommenden Straße läuft
  const loop = (L, c, from) => { if (!L || L.some(q => K[q] >= INF)) return []; const i = L.indexOf(c), fwd = L.slice(i + 1).concat(L.slice(0, i)), k = fwd.indexOf(from); return k >= 0 && k < 6 ? fwd.reverse() : fwd; };
  for (const c of loop(rings[1], path[n - 1], path[n - 2])) cells.push(c); if (cells.length > n) cells.push(path[n - 1]); for (let i = n - 2; i > 0; i--) { cells.push(path[i]); const s = stops.find(q => q[0] === i); if (s) at.push([cells.length - 1, s[1]]); } cells.push(path[0]); for (const c of loop(rings[0], path[0], path[1])) cells.push(c);
  const L = [0]; for (let i = 1; i <= cells.length; i++) { const a = cells[i - 1], b = cells[i % cells.length], dx = Math.abs(a % N - b % N), dy = Math.abs(((a / N) | 0) - ((b / N) | 0)); L.push(L[i - 1] + (dx && dy ? 1.4142 : dx || dy ? 1 : 0) * C); }
  return fresh({ kind, posts, path, cells, L, len: L[cells.length], stops: at.map(([i, p]) => [L[i], p]) });
}
// Posten ohne Landverbindung: Schiffe, je Meer eine Strecke. Ein einzelner Posten bekommt Besuch von weit draußen
function sea(M, sm, alone, lines) {
  const { N } = M, K = new Float64Array(N * N); for (let c = 0; c < N * N; c++) { const x = c % N, y = (c / N) | 0; if (!sm[c] || x < 2 || y < 2 || x > N - 3 || y > N - 3) { K[c] = INF; continue; } K[c] = 1 + noise(x * .09, y * .09, (M.seed | 0) + 83) * .8; for (const d of [1, -1, N, -N, N + 1, N - 1, 1 - N, -1 - N]) if (!sm[c + d]) K[c] += .5; }
  const best = (p, ok) => { const [x, y] = M.marks[p]; let b = -1, bd = 15 * 15; for (let j = -15; j < 17; j++) for (let i = -15; i < 17; i++) { const X = x + i, Y = y + j; if (X < 0 || Y < 0 || X >= N || Y >= N) continue; const c = Y * N + X, d = (i - .5) * (i - .5) + (j - .5) * (j - .5); if (d < bd && K[c] < INF && ok(c)) { bd = d; b = c; } } return b; };
  let left = alone.slice(); while (left.length) {
    const p = left[0], s = best(p, () => true), T = s >= 0 ? spread(N, K, s) : null; let big = 0; if (T) for (let c = 0; c < N * N; c++) if (T.D[c] < INF) big++; if (big < 160) { lines.push(fixed([p])); left = left.slice(1); continue; }
    const g = left.map(q => [q, q === p ? s : best(q, c => T.D[c] < INF)]).filter(q => q[1] >= 0); left = left.filter(q => !g.some(e => e[0] === q)); const D = g.map(q => spread(N, K, q[1]));
    if (g.length < 2) { let e = -1, ev = INF; for (let c = 0; c < N * N; c++) { const d = T.D[c]; if (d >= INF || d < 12) continue; const x = c % N, y = (c / N) | 0, v = Math.abs(d - N * .4) + Math.min(x, y, N - 1 - x, N - 1 - y) * 1.5; if (v < ev) { ev = v; e = c; } } if (e < 0) { lines.push(fixed([p])); continue; } lines.push(make('sea', [p], trace(T.F, e), [[0, p]], [], K, N)); continue; }
    const o = order(g.length, (a, b) => D[a].D[g[b][1]]), cells = [g[o[0]][1]], stops = [[0, g[o[0]][0]]]; for (let i = 1; i < o.length; i++) { for (const c of trace(D[o[i - 1]].F, g[o[i]][1]).slice(1)) cells.push(c); stops.push([cells.length - 1, g[o[i]][0]]); } lines.push(make('sea', o.map(i => g[i][0]), cells, stops, [], K, N));
  }
}
const fixed = posts => fresh({ kind: 'fix', posts, path: [], cells: [], L: [0], len: 150, stops: posts.map((p, i) => [i, p]) });

// ---------- Fahrplan ----------
const lap = (l, lv = l.lv) => l.len / SPEED[lv] + l.stops.length * WAIT[lv] / HZ, count = l => (l.lv || l.kind !== 'land' ? 1 : Math.max(1, Math.min(4, Math.round(lap(l) / ROUND))));      // Sekunden je Runde; auf langen Strecken fahren mehrere Kutschen, ein Zug fährt immer allein
function seat(l, x) { let i = l.stops.findIndex(s => s[0] > x + .01); return { x, i: i < 0 ? 0 : i, w: 0, b: 0 }; }
function fresh(l) { l.lv = 0; l.up = 0; l.by = -1; const n = count(l); l.cars = []; for (let k = 0; k < n; k++) l.cars.push(seat(l, l.len * ((k + .5) / n))); return l; }
export const lineOf = (W, b) => { const i = W.marks.indexOf(b); return W.lines.find(l => l.posts.includes(i)) || null; };
// Ertrag je Halt an diesem Posten: jeder Posten bringt über die Zeit gleich viel, der am Ende der Strecke seltener, dafür mehr
export function load(W, l, b, p, lv = l.lv) {
  const i = W.marks.indexOf(b), n = l.stops.filter(s => s[1] === i).length || 1, cars = lv ? 1 : l.lv ? count({ ...l, lv: 0 }) : l.cars.length, v = RATE[lv] * lap(l, lv) / n / cars * (p?.eff?.taxes ? TAX : 1); const g = good(W, b); return Math.max(5, Math.round(v * (g === XPR ? XPK : 1) / 5) * 5);
}
export const good = (W, b) => { const g = b.good ?? 2; return g === XPR && !W.home ? 2 : g; };
// Takte bis zum nächsten Halt am Posten (-1 = keine Strecke)
export function eta(W, b) { const l = lineOf(W, b), p = W.marks.indexOf(b); if (!l) return -1; let m = INF; for (const c of l.cars) { let t = c.w, x = c.x, i = c.i; for (let k = 0; k <= l.stops.length; k++) { const s = l.stops[i], d = s[0] - x; t += (d < 0 ? d + l.len : d) / SPEED[l.lv] * HZ; if (s[1] === p) break; t += WAIT[l.lv]; x = s[0]; i = (i + 1) % l.stops.length; } if (t < m) m = t; } return Math.ceil(m); }
// Nummer der Zelle, in der ein Wagen beim Weg x steckt
export function leg(l, x) { let a = 0, b = l.cells.length; while (b - a > 1) { const m = (a + b) >> 1; if (l.L[m] <= x) a = m; else b = m; } return a; }
// Ist die Zelle befahrbar? Hochwasser hält Kutschen an der Furt auf, die Bahn fährt auf Stelzen darüber
const open = (W, l, c) => l.kind !== 'land' || W.ter[c] === 0 || W.deck[c] || (W.ter[c] === 2 && (l.lv || !W.flood));

export function ride(W) {
  // Steht der Wagen auf einer Brücke, die gerade einstürzt, fährt er bis zur letzten heilen Zelle zurück und wartet dort
  for (const l of W.lines) {
    if (l.up && W.t >= l.up) { l.up = 0; l.lv = 1; const c = l.cars[0], x = c.x; l.cars = [{ ...seat(l, x), w: c.w }]; W.ev.push(['railed', W.marks[l.by]?.own ?? -1, W.lines.indexOf(l)]); l.by = -1; }
    if (l.kind === 'sea' && W.jz?.st && W.fz[l.cells[0]]) continue; const v = SPEED[l.lv] / HZ; for (const c of l.cars) {
      if (c.w > 0) { c.w--; continue; } const s = l.stops[c.i]; let d = s[0] - c.x; if (d < -.001) d += l.len; let x = d <= v ? s[0] : c.x + v; if (x >= l.len) x -= l.len;
      if (l.kind === 'land') { const q = l.cells[(leg(l, x) + 1) % l.cells.length]; if (!open(W, l, q) && !(d <= v)) { let k = leg(l, c.x); for (let n = l.cells.length; n-- && !open(W, l, l.cells[k]);) c.x = l.L[k = (k || l.cells.length) - 1]; if (++c.b >= MEND) { mend(W, q); c.b = 0; } continue; } } c.b = 0; c.x = x;
      if (d <= v) { c.w = WAIT[l.lv]; c.i = (c.i + 1) % l.stops.length; drop(W, l, s[1]); }
    }
  }
}
function drop(W, l, i) {
  const b = W.marks[i], p = b && b.own >= 0 ? W.P[b.own] : null; if (!p?.alive) return; const n = load(W, l, b, p), g = good(W, b); if (g === XPR) W._xp(p, n); else { p.res[g] += n; p.sum.got[g] += n; } W.ev.push(['cargo', b.own, b.id, g, n, l.lv]);
}
// Die Händler flicken eine eingestürzte Brücke auf ihrer Strecke selbst, wenn es lange niemand sonst tut
function mend(W, c) { const N = W.N, x = c % N, y = (c / N) | 0, q = W.M.bridges.find(q => x >= q[0] && y >= q[1] && x < q[0] + q[2] && y < q[1] + q[3]); if (!q || W.ter[c] === 2) return; for (let j = q[1]; j < q[1] + q[3]; j++) for (let i = q[0]; i < q[0] + q[2]; i++) { const o = W.id.get(W.occ[j * N + i]); if (o) { if (o.done || !BUILDINGS[o.t].over) return; W._raze(o, true); } } W._put('bridge', -1, q[0], q[1], q[4], true, { w: q[2], h: q[3] }); W._regions(); }

// ---------- Befehle ----------
const post = (W, pi, id) => { const b = W.id.get(id); return b && b.t === 'mark' && !b.dead && b.own === pi ? b : null; };
export function choose(W, pi, a) { const b = post(W, pi, a.b); if (!b || !Number.isInteger(a.r) || a.r < 0 || a.r > (W.home ? XPR : 3)) return { ok: false, why: 'no' }; b.good = a.r; return { ok: true }; }
export function railWhy(W, pi, b) { const p = W.P[pi], l = lineOf(W, b); return !l || l.kind === 'fix' || b.own !== pi ? 'no' : l.lv || l.up ? 'max' : p.age < RAIL.age ? 'age' : !W.can(p, RAIL.cost) ? 'poor' : null; }
export function build(W, pi, a) { const b = post(W, pi, a.b), why = b ? railWhy(W, pi, b) : 'no'; if (why) return { ok: false, why }; const l = lineOf(W, b); W._pay(W.P[pi], RAIL.cost); l.up = W.t + RAIL.time * HZ; l.by = W.marks.indexOf(b); W.ev.push(['rails', pi, b.id, W.lines.indexOf(l)]); return { ok: true }; }

// ---------- Spielstand ----------
export const pack = W => W.lines.map(l => ({ lv: l.lv, up: l.up, by: l.by, cars: l.cars.map(c => ({ ...c })) }));
// Ältere Stände haben keine Strecke: dann fährt alles frisch los
export function unpack(W, s) { if (Array.isArray(s) && s.length === W.lines.length) W.lines.forEach((l, k) => { const q = s[k]; l.lv = q.lv ? 1 : 0; l.up = q.up || 0; l.by = q.by ?? -1; l.cars = q.cars.map(c => ({ ...c })); }); for (const b of W.marks) if (b.good == null) b.good = 2; }
export function mix(W, m) { for (const l of W.lines) { m(l.lv * 3 + l.up); for (const c of l.cars) { m(c.x); m(c.i * 7 + c.w + c.b * 11); } } for (const b of W.marks) m(b.own * 5 + (b.good ?? 2)); }

// ---------- Computergegner ----------
// Eigener Posten, von dem aus sich der Ausbau lohnt: das eigene Team hält dort mehr Posten als die Gegner (min: wenigstens so viele)
export function railAt(W, p, min = 1) {
  if (p.ai < 1 || p.age < RAIL.age) return null; for (const b of W.marks) { if (b.own !== p.i) continue; const l = lineOf(W, b), why = railWhy(W, p.i, b); if (!l || (why && why !== 'poor')) continue; let me = 0, them = 0; for (const i of l.posts) { const o = W.marks[i].own; if (o < 0) continue; if (W.P[o].team === p.team) me++; else them++; } if (me > them && me >= min) return b; } return null;
}
// Wählt an eigenen Posten, was am knappsten ist, und baut die Bahn, wenn genug übrig ist und sie selbst am meisten davon hat
export function trade(W, p, need = [0, 0, 0, 0], calm = true) {
  const own = W.marks.filter(b => b.own === p.i); if (!own.length || (W.t + p.i * 7) % 100 > 40) return; const want = [1, .9, 1, .4], s = r => (p.res[r] - (need[r] || 0) * .6) / want[r]; let r = 0; for (let k = 1; k < 4; k++) if (s(k) < s(r)) r = k; if (W.home && s(r) > 3500) r = XPR;
  for (const b of own) { const g = good(W, b); if (g !== r && (g === XPR ? s(r) < 2500 : r === XPR || s(g) > s(r) + 350)) W.act(p.i, { c: 'route', b: b.id, r }); }
  const b = calm && railAt(W, p); if (!b) return;
  // Holz und Stein sind bei der KI immer knapp: Was fehlt, kauft sie wie ein Spieler am Markt gegen Gold, aber nur, wenn das Gold für alles reicht
  const lack = r => Math.max(0, Math.ceil((RAIL.cost[r] - p.res[r]) / 60)), k = lack(1) + lack(3); if (p.res[2] < RAIL.cost[2] + k * 100 + (k ? 250 : 100)) return;
  for (const r of [1, 3]) for (let i = 0; i < 6 && p.res[r] < RAIL.cost[r]; i++) if (!W.act(p.i, { c: 'swap', f: 2, t: r }).ok) break;
  W.act(p.i, { c: 'rail', b: b.id });
}
