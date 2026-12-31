// Prüft, ob Computergegner Belagerungen zu Ende bringen: erreichbare Ziele, Mauer im Weg, verlorene Baustellen, Wegsuche zu geschlossenen Flecken, Sturm mit Speerträgern, mittlere Stufen gegen eine geschlossene Mauer, Spielstand. node bannermark/tools/belagern.mjs → BELAGERN OK
import { World, HZ } from '../js/sim.js'; import { C, UNITS, BUILDINGS, MAPS } from '../js/data.js'; import { hin, sperre, tote } from '../js/belagern.js'; import { Paths } from '../js/path.js';
let bad = 0; const ok = (n, v, ...a) => { if (!v) bad++; console.log(v ? 'ok  ' : 'FEHLER', n, ...a); };
// Wie in sturm.mjs: Ebene ohne Wald, Platz 0 hinter einer Ringmauer, Platz 1 greift an
function field(o = {}) {
  const W = new World({ seed: o.seed ?? 5, map: MAPS.findIndex(m => m.k === 'plain'), size: 0, start: 2, reveal: true, events: 0, age: 3, relief: 0, players: [0, 1].map(i => ({ f: o.f?.[i] ?? i, team: i, color: i, ai: o.ai?.[i] ?? -1 })) }), N = W.N; for (const p of W.P) { p.res = [9e3, 9e3, 9e3, 9e3]; p.tech.stonew = 1; W._stats(p); } for (let c = 0; c < N * N; c++) if (W.res[c]) W._deplete(c);
  if (o.leer !== 0) { for (const u of W.U) u.dead = true; for (const c of W.chests) c.got = 1; for (const b of W.B.slice()) if (b.p >= 0 && b.t !== 'hall') W._raze(b, true); } W.vis.forEach(v => v.fill(2)); const h = W.B.find(b => b.p === 0 && b.t === 'hall'), R = o.r ?? 8, x0 = h.x + 1 - R, y0 = h.y + 1 - R, x1 = h.x + 1 + R, y1 = h.y + 1 + R, G = {}; const put = (t, x, y, r = 0) => W._put(t, 0, x, y, r, true);
  if (o.ring !== 0) { const gx = h.x; for (let x = x0; x <= x1; x++) { put('walls', x, y0); if (x < gx || x > gx + 2) put('walls', x, y1); } G.gate = put('gates', gx, y1, 0); for (let y = y0 + 1; y < y1; y++) { put('walls', x0, y); put('walls', x1, y); } } W._regions(); W.settle(); for (let i = 0; i < 6; i++) W.tick();
  return { W, h, x0, y0, x1, y1, ...G, at: (x, y) => W.id.get(W.occ[y * N + x]), men: (t, p, n, x, y) => Array.from({ length: n }, (_, i) => W._spawn(t, p, x + (i % 8) * .8, y + Math.floor(i / 8) * .8)) };
}
const run = (W, s, until, each) => { for (let i = 0; i < s * HZ; i++) { W.tick(); each?.(); if (until?.()) return (i + 1) / HZ; } return until ? -1 : s; }, ids = L => L.map(u => u.id), live = L => L.filter(u => !u.dead);
const denk = (W, i) => ({ W, p: W.P[i], A: W.P[i].ad ||= {}, me: i, found: W.B.filter(b => b.p === i && !b.done && !b.dead) });
{
  const F = field(), { W } = F, X = denk(W, 1), from = [F.h.cx, (F.y1 + 14) * C], t = { id: F.h.id, x: F.h.cx, y: F.h.cy }; ok('Halle hinter einer Mauer gilt als erreichbar', hin(X, from, t)); const w = sperre(X, from, t); ok('die Mauer im Weg wird erkannt', w && BUILDINGS[w.t].wall && w.p === 0, w?.t); ok('Sammelplatz liegt draußen davor', X.vor && X.vor[1] > (F.y1 + 1) * C, X.vor?.map(v => v.toFixed(1)).join(', '));
  // Fels statt Mauer: da kommt niemand durch
  for (const b of W.B) if (b.p === 0 && BUILDINGS[b.t].wall && !b.dead) W._raze(b, true); for (let y = F.y0; y <= F.y1; y++) for (let x = F.x0; x <= F.x1; x++) if (x === F.x0 || x === F.x1 || y === F.y0 || y === F.y1) { W.ter[y * W.N + x] = 3; W.pf.block[y * W.N + x] = 1; } W.pf.ver++; ok('Halle in einem geschlossenen Felsring: kein Ziel', !hin(denk(W, 1), from, t));
}
{
  // Kurzer Prozess mit unerreichbaren Zielen darf nie einen vorhandenen Weg übersehen
  const F = field(), { W } = F, zu = Paths.prototype._zu, s = W.pf.cell(F.h.cx, (F.y1 + 30) * C), R = [F.h.x, F.h.y, F.h.x + 3, F.h.y + 3], a = W.pf.find(s, R, 1, 1, 9000); Paths.prototype._zu = () => false; const b = W.pf.find(s, R, 1, 1, 9000); Paths.prototype._zu = zu; ok('Ziel hinter der Mauer: gleicher Punkt davor, weniger Zellen', a.part && b.part && a.end === b.end && a.used <= b.used, a.used + ' statt ' + b.used);
  W._raze(F.gate, true); const c = W.pf.find(s, R, 1, 1, 9000); ok('Tor weg: Weg gefunden', !c.part);
}
{
  const F = field({ ring: 0 }), { W } = F, b = W._put('mill', 1, F.h.x + 14, F.h.y + 14, 0, false), X = denk(W, 1); W.tick(); let n = -1; for (let i = 0; i < 1500 && !b.dead; i++) { W.t++; X.found = [b]; tote(X); n = i; } ok('Baustelle ohne Fortschritt wird nach anderthalb Minuten aufgegeben', b.dead && n >= 890 && n < 1200, n + ' Takte');
}
{
  const K = 6, one = (n, k) => { const F = field({ seed: 5 + k * 7 }), { W } = F, b = F.at(F.h.x + [-4, 4, -3, 3, -6, 5][k], F.y1), D = F.men('archer', 0, 8, F.h.cx - 6, F.h.cy + 4); W.act(0, { c: 'man', u: ids(D), b: b.id }); run(W, 25); const A = F.men('spear', 1, n, F.h.cx - 10 + k * 5 % 9, (F.y1 + 8 + k % 4) * C); W.act(1, { c: 'storm', u: ids(A), b: b.id }); run(W, 200, () => F.gate.fo || !live(A).length); return F.gate.fo ? 1 : 0; }, win = n => Array.from({ length: K }, (_, k) => one(n, k)).reduce((a, b) => a + b, 0), a = win(15), b = win(25);
  ok('15 Speerträger gegen 8 Schützen auf der Mauer: die Verteidiger halten meist', a <= 2, a + '/' + K); ok('25 Speerträger, dreifache Übermacht: der Sturm gelingt meist', b >= 5, b + '/' + K);
}
{
  const play = (lv, seed) => { const W = new World({ seed, map: MAPS.findIndex(m => m.k === 'plain'), size: 0, start: 1, events: 0, relief: 0, age: 3, players: [{ f: 0, team: 0, color: 0, ai: -1 }, { f: [5, 0, 28][seed % 3], team: 1, color: 1, ai: lv }] }), N = W.N, p = W.P[0], h = W.B.find(b => b.p === 0 && b.t === 'hall'), R = 9; p.res = [9e3, 9e3, 9e3, 9e3]; p.tech.stonew = 1; W._stats(p); const L = []; for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) if (Math.max(Math.abs(x), Math.abs(y)) === R) { const X = h.x + 1 + x, Y = h.y + 1 + y; if (X > 1 && Y > 1 && X < N - 2 && Y < N - 2) L.push([X, Y]); }
    for (const [x, y] of L) { const c = y * N + x, q = W.occ[c] && W.id.get(W.occ[c]); if (W.res[c]) W._deplete(c); if (q) W._raze(q, true); } W._put('gates', 0, h.x, h.y + 1 + R, 0, true); for (const [x, y] of L) if (!W.occ[y * N + x] && !W.ter[y * N + x]) W._put('walls', 0, x, y, 0, true); W._regions(); W.settle(); const D = Array.from({ length: 14 }, (_, i) => W._spawn(i < 8 ? 'archer' : 'sword', 0, h.cx - 3 + i % 8 * .8, h.cy + 5 + (i >> 3))); for (let i = 0; i < 5; i++) W.tick(); const E = W.B.find(b => b.p === 1 && b.t === 'hall'), near = W.B.filter(b => b.t === 'walls').sort((a, b) => Math.hypot(a.cx - E.cx, a.cy - E.cy) - Math.hypot(b.cx - E.cx, b.cy - E.cy))[0]; W.act(0, { c: 'man', u: ids(D), b: near.id });
    let st = 0, tor = 0; while (!W.over && W.t < 25 * 600) { W.tick(); for (const e of W.ev) { if (e[0] === 'storm' && e[1] === 1) st++; if (e[0] === 'tor') tor++; } } return { st, tor, win: W.over?.team === 1, t: (W.t / 600).toFixed(1) }; };
  for (const [lv, n, min] of [[1, 'Mittel', 1], [2, 'Schwer', 2]]) { const L = [12, 13, 14].map(s => play(lv, s)); ok(`Geschlossene, besetzte Mauer, KI „${n}“: stürmt und gewinnt`, L.filter(q => q.st).length >= min && L.every(q => q.win), L.map(q => `${q.st} Stürme, Tor ${q.tor}, Sieg ${q.t}′`).join(' | ')); }
}
{
  const W = new World({ seed: 1, map: 0, size: 1, players: [0, 1].map(i => ({ f: 1 + i * 6, team: i, color: i, ai: 4 })) }); while (!W.over && W.t < 16000 && !(W.t > 9000 && W.P.some(p => p.ad.st === 'attack'))) W.tick(); W.settle(); const V = World.load(JSON.parse(JSON.stringify(W.save()))); let gl = W.sum() === V.sum(); for (let i = 0; i < 3000 && gl; i++) { W.tick(); V.tick(); if (i % 100 === 0) gl = W.sum() === V.sum(); } ok('Spielstand mitten im Angriff läuft gleich weiter', gl, (W.t / 600).toFixed(1) + '′');
}
console.log(bad ? bad + ' FEHLER' : 'BELAGERN OK'); process.exit(bad ? 1 : 0);
