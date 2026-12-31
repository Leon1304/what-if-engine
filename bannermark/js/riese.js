// Regeln der Karte „Der schlafende Riese“ (maps_riese.js): Atem, Traum, Herz und Erwachen. Ohne DOM, bitgenau wie sim.js, ohne rnd: Alle Zeiten folgen aus Kartennummer und Takt. wandel.js reicht seine Aufrufe hierher weiter, auf anderen Karten läuft nichts davon.
//   W.wan { k: 'giant', n, z, st, t0, t1, t2 }     der tiefe Atemzug: st 0 ruhig bis t0 · 1 Warnung bis t1 · 2 Spalten der Zone z offen bis t2. z wechselt immer zwischen 1 (Brustmitte) und 2 (Flanken), es bleibt also stets ein Weg
//   .h { n, i, p: [links, rechts], st, t0, t1, t2, m }     die Hände: p 0 Wall an der Hüfte · 1 Brücke zum Knie. st 1 Warnung für Hand i bis t1 · 2 sie bewegt sich bis t2 · m = so oft gewartet, weil noch jemand darauf stand
//   .r { u, e, o, b }     das Herz: u Unruhe 0–1000 · e Sekunden ohne eigene Truppen · o letztes Bündnis · b Nummer des Herzens · f gemeldete Stufe
//   .a null oder { T, p, t0, t1, t2, n, s: [[x, y, Takt, Seite, erledigt]] }     wach von t0 bis t1, das Herz bleibt bis t2 verschlossen. s = Schläge
import { C, BUILDINGS, UNITS } from './data.js'; import { dist, clamp } from './num.js'; import { lock, nearHome } from './wandel.js';
const HZ = 10, sec = s => Math.round(s * HZ);
// Sekunden wie in WAN (wandel.js). breath, hand · heart: r Umkreis, lose = nach so vielen Sekunden ohne eigene Truppen ist es frei, up / down = Unruhe je Sekunde (1000 weckt ihn), pay = Gold je Sekunde ruhig und kurz vor dem Erwachen
// wake: lift = so viel später hebt er die Hände, hit = Abstand der Schläge, warn = Ring vor dem Schlag, n Schläge, r Umkreis, hurt = Anteil vom Leben (Mitte, Rand), house = an Gebäuden, keep = so viel Leben behält ein Gebäude mindestens, hall = Abstand zur Haupthalle, rest = danach bleibt das Herz verschlossen
export const RIESE = {
  breath: { first: 110, warn: 20, clear: 8, last: 35, rest: 55, hurt: .15 }, hand: { first: 200, warn: 25, clear: 12, move: 6, rest: 110, wait: 15 },
  heart: { r: 6.5, lose: 5, up: 6, down: 12, pay: [1.2, 2.6], stir: [500, 800] }, wake: { lift: 8, warn: 5, hit: 8, n: 3, r: 5.2, hurt: [.6, .35], house: .3, keep: .15, hall: 15, last: 34, rest: 45 },
};
const R = RIESE, D = ['handw', 'handb'];
export function rStart(W) { W.wan = { k: 'giant', n: 0, z: ((W.cfg.seed | 0) & 1) + 1, st: 0, t0: sec(R.breath.first), t1: 0, t2: 0, h: { n: 0, i: side(W, 0), p: [0, 0], st: 0, t0: sec(R.hand.first), t1: 0, t2: 0, m: 0 }, r: { u: 0, e: 0, o: -1, b: 0, f: 0 }, a: null }; W.thin = W.shut; lock(W, true); }
// Welche Hand träumt beim n-ten Mal? L R R L L R R L …, welche beginnt, bestimmt die Kartennummer: So hat jede Seite gleich oft den Vorteil
const side = (W, n) => ((((n + 1) >> 1) + (((W.cfg.seed | 0) >> 1) & 1)) & 1);
// Das Herz: ein eroberbarer Ort (places.js) in der offenen Brust
export function rHeart(W) { const [x, y] = W.land.riese.heart, b = W._put('pherz', -1, Math.floor(x) - 1, Math.floor(y) - 1, 0, true); Object.assign(b, { own: -1, cap: -1, pr: 0, cd: 0 }); W.places.push(b); W.wan.r.b = b.id; }
// Solange er wach ist und eine Weile danach lässt sich das Herz nicht einnehmen
export const rLocked = W => !!W.wan?.a;
export function rShut(W, z, t) { const w = W.wan, h = w.h; if (z < 3) return w.z === z && (w.st === 2 || (w.st === 1 && t >= w.t1 - sec(R.breath.clear))); if (z > 4) return false; const i = z - 3; return !h.p[i] || awake(w, t) || (h.i === i && (h.st === 2 || (h.st === 1 && t >= h.t1 - sec(R.hand.clear)))); }
const awake = (w, t) => !!w.a && t < w.a.t1;
export function rSum(W, m) { const { h, r, a } = W.wan; m(h.n * 64 + h.i * 32 + h.p[0] * 16 + h.p[1] * 8 + h.st); m(h.t0 + h.t1 * 3 + h.t2 * 7 + h.m); m(r.u * 64 + r.e * 8 + r.o + 1); if (a) { m(a.t0 + a.T * 5 + a.n); for (const q of a.s) { m(q[0]); m(q[1]); m(q[2] + q[4]); } } }
export const rCheck = (W, c) => { const b = W.land.bed?.[c]; return !b ? null : b < 3 ? 'chasm' : 'hand'; };
// ---------- Anzeige ----------
const mitte = (W, z) => { const L = W.land.riese; if (z > 2) { const h = L.hands[z - 3]; return [[(h[0] + h[4] * h[6] * .55) * C, (h[1] + h[5] * h[6] * .55) * C]]; } return L.cuts.filter(q => q[0] === z).map(q => [(q[1] + q[3]) / 2 * C, (q[2] + q[4]) / 2 * C]); };
export const rNear = (W, p, k) => nearHome(W, p, mitte(W, k === 'handw' || k === 'handb' ? 3 + W.wan.h.i : W.wan.z));
// Wie unruhig ist er? 0–1, dazu wer ihn weckt: { u, own, team, awake, locked }
export function rMood(W) { const w = W.wan, b = W.id.get(w.r.b); return { u: w.a ? (W.t < w.a.t1 ? 1 : 0) : w.r.u / 1000, own: b?.own ?? -1, awake: awake(w, W.t), locked: !!w.a, left: Math.ceil((1000 - w.r.u) / R.heart.up) }; }
// ---------- Ablauf ----------
const push = (W, k, x, y, t0, t1, s) => { W.E.cur.push({ k, x, y, t0, t1, st: 0, z: 1 }); W.ev.push(['event', k, 0, x, y, -1, s]); };
export function rTick(W) {
  const w = W.wan; if (w.a) strikes(W, w.a); if (W.t % HZ) return; const d = R.breath;
  if (!w.st) { if (W.t >= w.t0) { w.st = 1; w.t1 = W.t + sec(d.warn); w.t2 = w.t1 + sec(d.last); push(W, 'breath', ...mitte(W, w.z)[0], w.t1, w.t2, d.warn); } }
  else if (w.st === 1) { if (W.t >= w.t1 - sec(d.clear)) lock(W); if (W.t >= w.t1) { w.st = 2; W.ev.push(['wan', 2, w.z]); left(W, w.z, d.hurt); } }
  else if (W.t >= w.t2) { W.ev.push(['wan', 0, w.z]); w.st = 0; w.n++; w.z = 3 - w.z; w.t0 = W.t + sec(d.rest); lock(W); }
  else left(W, w.z, 0);
  hands(W, w); heart(W, w);
}
const inZone = (W, z) => W.U.filter(u => !u.dead && !u.in && !u.on && !u.air && !W.ship(u) && W.land.bed[W.pf.cell(u.x, u.y)] === z);
// Wer noch in der Zone steckt, wird an ihren Rand gesetzt: Niemand wird eingeschlossen oder zerdrückt. hurt = Kratzer dabei (Anteil vom Leben, tötet nie)
function left(W, z, hurt) { for (const u of inZone(W, z)) { const c = W.pf.near(W.pf.cell(u.x, u.y) % W.N, (W.pf.cell(u.x, u.y) / W.N) | 0, W.team(u.p)); if (c >= 0) { u.x = (c % W.N + .5) * C; u.y = (((c / W.N) | 0) + .5) * C; u.mv = null; u.slip = null; } if (hurt) { const k = Math.min(u.hp - 1, W.P[u.p].st[u.t].hp * hurt); if (k > 0) W._harm(u, k); } W.ev.push(['dust', u.x, u.y]); } }
function hands(W, w) {
  const h = w.h, d = R.hand; if (w.a) { if (awake(w, W.t)) { if (W.t === w.a.t0) lock(W); if (W.t >= w.a.t0 + sec(R.wake.lift)) for (const z of [3, 4]) left(W, z, 0); } else if (W.t === w.a.t1) lock(W); }
  if (!h.st) { if (w.a) { h.t0 = Math.max(h.t0, w.a.t2 + sec(20)); return; } if (W.t < h.t0) return; h.i = side(W, h.n); h.st = 1; h.m = 0; h.t1 = W.t + sec(d.warn); h.t2 = h.t1 + sec(d.move); push(W, D[1 - h.p[h.i]], ...mitte(W, 3 + h.i)[0], h.t1, h.t2, d.warn); return; }
  if (h.st === 1) {
    if (W.t >= h.t1 - sec(d.clear)) lock(W); if (W.t < h.t1) return;
    // Steht noch jemand darauf, wartet er im Traum ein wenig; danach setzt er alle am Ufer ab
    const e = W.E.cur.find(e => D.includes(e.k)); if (h.m < d.wait && (awake(w, W.t) || inZone(W, 3 + h.i).length)) { h.m++; h.t1 += HZ; h.t2 += HZ; if (e) { e.t0 += HZ; e.t1 += HZ; } return; } left(W, 3 + h.i, 0); h.st = 2; W.ev.push(['wan', 3, 3 + h.i]); return;
  }
  if (W.t < h.t2) { left(W, 3 + h.i, 0); return; } h.p[h.i] ^= 1; h.st = 0; h.n++; h.t0 = W.t + sec(d.rest); lock(W); W.ev.push(['wan', 4, 3 + h.i]);
}
const troop = u => (UNITS[u.t].atk && u.t !== 'worker') || UNITS[u.t].heal;
function heart(W, w) {
  const r = w.r, d = R.heart, b = W.id.get(r.b); if (!b) return; if (w.a) { if (W.t >= w.a.t2) { w.a = null; r.f = 0; W.ev.push(['event', 'calm', 0, b.cx, b.cy, -1, 0]); } else { b.own = b.cap = -1; b.pr = 0; r.u = W.t < w.a.t1 ? 1000 : 0; } return; }
  if (b.own < 0) { r.u = Math.max(0, r.u - d.down); r.e = 0; if (r.u < d.stir[0]) r.f = 0; return; }
  const p = W.P[b.own]; if (r.o !== p.team) { if (r.o >= 0) r.u >>= 1; r.o = p.team; r.e = 0; if (r.u < d.stir[1]) r.f = Math.min(r.f, r.u < d.stir[0] ? 0 : 1); }
  let on = 0; W.near(b.cx, b.cy, d.r + 1.5, u => { if (!u.in && W.ally(b.own, u.p) && troop(u)) on++; }); r.e = on ? 0 : r.e + 1; if (r.e >= d.lose) { b.own = -1; r.e = 0; if (r.u > 150) W.ev.push(['event', 'lost', 0, b.cx, b.cy, p.i, 0]); return; }
  const g = d.pay[0] + (d.pay[1] - d.pay[0]) * r.u / 1000; p.res[2] += g; p.sum.got[2] += g; r.u += d.up; for (const i of [0, 1]) if (r.f === i && r.u >= d.stir[i]) { r.f++; W.ev.push(['event', 'stir', i, b.cx, b.cy, -1, Math.ceil((1000 - r.u) / d.up)]); } if (r.u >= 1000) wake(W, w, p, b);
}
function wake(W, w, p, b) { const d = R.wake; b.own = b.cap = -1; b.pr = 0; w.r.u = 1000; w.r.o = -1; w.a = { T: p.team, p: p.i, t0: W.t, t1: W.t + sec(d.last), t2: W.t + sec(d.last + d.rest), n: 0, s: [] }; W.E.cur.push({ k: 'wake', x: b.cx, y: b.cy, t0: W.t, t1: w.a.t1, st: 0 }); lock(W); }
// ---------- Schläge ----------
const hallNear = (W, x, y) => W.B.some(b => !b.dead && b.t === 'hall' && dist(b.cx, b.cy, x, y) < R.wake.hall);
// Ziel: abwechselnd die dichteste Truppe und ein Bauwerk des Weckers, nie bei einer Haupthalle. Ohne Truppen trifft es Bauten und umgekehrt
function target(W, a) {
  const T = a.T, far = (x, y) => a.s.every(q => dist(q[0], q[1], x, y) > 3), army = () => { const L = W.U.filter(u => !u.dead && !u.in && u.p !== 'w' && W.P[u.p].team === T && troop(u) && !u.air && !W.ship(u)); let b = null, bs = 0; for (let i = 0, m = Math.max(1, Math.ceil(L.length / 60)); i < L.length; i += m) { const u = L[i]; if (hallNear(W, u.x, u.y) || !far(u.x, u.y)) continue; let k = 0; for (const v of L) if (dist(u.x, u.y, v.x, v.y) < 4.5) k++; if (k > bs) { bs = k; b = u; } } return b && [b.x, b.y]; };
  const house = () => { const h = W.id.get(W.wan.r.b); let b = null, bd = 1e9; for (const q of W.B) { if (q.dead || !q.done || q.p < 0 || !W.P[q.p] || W.P[q.p].team !== T || q.t === 'hall' || BUILDINGS[q.t].flat || BUILDINGS[q.t].trap || hallNear(W, q.cx, q.cy) || !far(q.cx, q.cy)) continue; const d = dist(q.cx, q.cy, h.cx, h.cy); if (d < bd) { bd = d; b = q; } } return b && [b.cx, b.cy]; };
  return a.n & 1 ? house() || army() : army() || house();
}
function strikes(W, a) {
  const d = R.wake, k = W.t - a.t0 - sec(d.lift); if (k >= 0 && a.n < d.n && k === a.n * sec(d.hit)) { const q = target(W, a); a.n++; if (q) { const i = q[0] < W.N * C / 2 ? 0 : 1; a.s.push([q[0], q[1], W.t + sec(d.warn), i, 0]); W.ev.push(['event', 'slam', 0, q[0], q[1], a.p, d.warn]); } }
  for (const s of a.s) if (!s[4] && W.t >= s[2]) {
    s[4] = 1; const [x, y] = s; W.ev.push(['slam', x, y, s[3]]); const L = []; W.near(x, y, d.r, u => { if (!u.in && !W.ship(u)) L.push(u); }); L.sort((a, b) => a.id - b.id); for (const u of L) { if (u.dead || u.p === 'w') continue; const q = dist(u.x, u.y, x, y) / d.r; u.slow = W.t + 25; W._harm(u, W.P[u.p].st[u.t].hp * (d.hurt[0] + (d.hurt[1] - d.hurt[0]) * q)); }
    for (const b of W.B) { if (b.dead || b.p < 0 || !W.P[b.p] || W.P[b.p].team !== a.T || b.t === 'hall' || dist(b.cx, b.cy, x, y) > d.r + 1) continue; const m = W.maxHp(b), h = Math.min(b.hp - m * d.keep, m * d.house); if (h > 0) W._harm(b, h); }
  }
}
// ---------- Computergegner ----------
// Geht mit einem Trupp zum Herzen, hält es und zieht rechtzeitig ab (Geduld je Stufe), greift einen Halter an, den er schlagen kann, und läuft aus den Ringen der Schläge. A.hz = { u, t }
const GEDULD = [1100, 960, 880, 820, 780, 760];
export function rAi(X, H) {
  const { W, p, A, me, T } = X, w = W.wan, b = W.id.get(w.r.b); if (p.ai < 1 || !b) return; const { foesNear, strength } = H, home = L => L.length && W.act(me, { c: 'move', u: L.map(u => u.id), x: X.front[0], y: X.front[1] });
  if (w.a) for (const s of w.a.s) if (!s[4]) { const L = [...X.army, ...X.work].filter(u => !u.in && dist(u.x, u.y, s[0], s[1]) < RIESE.wake.r + 1); if (!L.length) continue; let q = null; for (let i = 0; i < 8 && !q; i++) { const [i1, j1] = [[1, 0], [0, 1], [-1, 0], [0, -1], [.7, .7], [-.7, .7], [-.7, -.7], [.7, -.7]][(i + me) % 8], x = s[0] + i1 * 9, y = s[1] + j1 * 9, c = W.pf.cell(x, y); if (x > 6 && y > 6 && x < W.N * C - 6 && y < W.N * C - 6 && !W.pf.block[c] && X.on(x, y)) q = [x, y]; } if (q) W.act(me, { c: 'move', u: L.map(u => u.id), x: q[0], y: q[1] }); }
  const mine = b.own >= 0 && W.P[b.own].team === T, max = GEDULD[clamp(p.ai, 0, 5)], Z = A.hz, seen = W.vis[me][W.pf.cell(b.cx, b.cy + 3)];
  // Zu unruhig: Alle eigenen Truppen verlassen das Herz, auch die übrigen des Heeres
  if (mine && w.r.u >= max) { const L = X.army.filter(u => !u.in && dist(u.x, u.y, b.cx, b.cy) < RIESE.heart.r + 3); if (!foesNear(X, b.cx, b.cy, 12).length || w.r.u > 930) { home(L); A.hz = null; A.hzT = W.t + sec(45); } return; }
  if (Z) {
    const L = Z.u.map(i => W.id.get(i)).filter(u => u && !u.in && !u.dead); Z.u = L.map(u => u.id); const quit = t => { A.hz = null; A.hzT = W.t + sec(t); home(L); }; if (!L.length) { A.hz = null; A.hzT = W.t + sec(120); return; } if (w.a) return quit(60); if (X.threat && X.threat.w > 3) return quit(60);
    const F = foesNear(X, L[0].x, L[0].y, 12); if (F.length && strength(W, F) > strength(W, L) * 1.3) return quit(100); if (!mine && W.t - Z.t > sec(170)) return quit(120); const I = L.filter(u => !u.o && !u.tgt && dist(u.x, u.y, b.cx, b.cy) > 5.5); if (I.length) W.act(me, { c: 'amove', u: I.map(u => u.id), x: b.cx, y: b.cy + 3.4 }); return;
  }
  if (w.a || X.threat || (p.age < 1 && W.t < 3000) || W.t < (W.cfg.grace || 0) * 600 || W.t < (A.hzT || 0) || A.st !== 'home') return; A.hzT = W.t + sec(12); if (!X.on(b.cx, b.cy + 3)) return;
  // Kurz vor dem Erwachen lässt man dem Gegner das Herz gern; ein Verbündeter hält es schon selbst
  const foe = b.own >= 0 && !mine; if (mine || (foe && w.r.u > 850) || (!foe && w.r.u > max * .45)) return; const busy = new Set([...A.sq, ...A.raid, ...(A.den?.u || []), ...(A.pl?.u || [])]), army = X.army.filter(u => !busy.has(u.id) && !u.in && W.regOf(u) === X.reg && !UNITS[u.t].tags.includes('siege')); if (army.length < 8) return;
  const F = seen ? foesNear(X, b.cx, b.cy, 13) : [], n = clamp(Math.floor(army.length * (foe ? .45 : .3)), 4, 6 + p.ai * 3), L = army.sort((a, c) => dist(a.x, a.y, b.cx, b.cy) - dist(c.x, c.y, b.cx, b.cy) || a.id - c.id).slice(0, n); if (strength(W, L) < strength(W, F) * 1.2) return; A.hz = { u: L.map(u => u.id), t: W.t }; W.act(me, { c: 'amove', u: A.hz.u, x: b.cx, y: b.cy + 3.4 });
}
