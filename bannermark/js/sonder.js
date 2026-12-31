// Regeln der sechs Karten mit M.land.so (maps_d.js): Titanenwald, Stollenberge, Tal der Könige, Schiffsfriedhof, Räuberkönig, Mammutsteppe. Ohne DOM, bitgenau wie sim.js, ohne rnd: alles folgt aus Kartennummer und Uhr. Auf anderen Karten läuft nichts davon.
// W.so = { k: Karte, … }, steht im Spielstand und in der Prüfsumme:
//   titans     d = Nummern der fällbaren Riesen, f = Takt, in dem der Riese kippt (0 = steht), −1 = liegt
//   tunnels    a = Nummern der Mundlöcher (2 i und 2 i + 1 gehören zusammen), tr = unterwegs im Berg { u, a, b: Mundlöcher von und nach, t0, t, r: umgekehrt }
//   kings      d = Grabtempel, g = schon geplündert, n, t0, t1 = Sandsturm von bis, on = er weht gerade
//   wrecks     l = Leuchtturm, n, t0 = nächstes Strandgut
//   banditking c = Kiste des Lagers, l = Burg, u = Räuberkönig (0 = tot), n, t0 = nächster Überfall
//   mammoth    H = Herden [{ u: Nummern, i: Wegpunkt, t: weiter ab, z: gereizt bis }]
// Verhüllte Stellen (Kronendach, Nebelbank): Truppen und Gebäude dort sieht ein Gegner erst aus der Nähe (soFog). Das gilt für alle gleich, auch für den Computer, und wirkt damit auch auf Ziele und Schüsse
import { C, UNITS, BUILDINGS } from './data.js'; import { hash, dist, clamp, sin, cos, TAU } from './num.js';
const HZ = 10, WILD = 'w';
// Sekunden, sonst Zellen. titans near = Sicht unter Kronen · tunnels je Zelle Stollen · kings Sicht und Schussweite im Sturm · wrecks Nebelbänke
export const SO = {
  titans: { near: 4.5, fall: 2.6, hurt: 170 }, tunnels: { base: 3, cell: .62 }, kings: { first: 210, warn: 20, last: 45, rest: 150, see: .5, rng: .6, gold: 170 },
  wrecks: { near: 5, turn: 420, gold: 90, rest: 240 }, banditking: { first: 240, rest: 165, warn: 15, last: 120, gold: 420 }, mammoth: { herd: 4, anger: 25, food: 70, meat: 260, back: 330, rest: 9 },
};
const live = W => W.P.filter(p => p.alive), say = (W, k, ph, x, y, s = 0, p = -1) => W.ev.push(['event', k, ph, x, y, p, s]), mid = b => [b.x + b.w / 2, b.y + b.h / 2];
// Eigene Orte (W.places) und Riesen in einem eigenen Nummernkreis, damit die übrige Partie davon unberührt bleibt. Vor placesInit
export function soInit(W) {
  const L = W.land; if (!L?.so) return; const k = L.k, s = W.so = { k }, nid = W.nid, rs = W.rs, N = W.N, guard = (W.cfg.loot ?? 1) > 0, tabu = L.tabu = new Uint8Array(N * N), no = (x, y, r) => { for (let j = Math.floor(y - r); j <= y + r; j++) for (let i = Math.floor(x - r); i <= x + r; i++) if (i >= 0 && j >= 0 && i < N && j < N && dist(i + .5, j + .5, x, y) <= r) tabu[j * N + i] = 1; };
  const place = (t, x, y, r = 0) => { const b = W._put(t, -1, x, y, r, true); Object.assign(b, { own: -1, cap: -1, pr: 0, cd: 0 }); (W.places ||= []).push(b); no(...mid(b), 6); return b; }; W.nid = 2e6;
  if (k === 'titans') { s.d = L.fall.map(q => W._put('titan', -1, q[0], q[1], 0, true).id); s.f = s.d.map(() => 0); for (const q of L.fall) { no(q[0] + 1.5, q[1] + 1.5, 5); no(q[2] + q[4] / 2, q[3] + q[5] / 2, Math.max(q[4], q[5]) / 2 + 5); } }
  if (k === 'tunnels') { s.a = L.adits.map((q, i) => { const b = place('adit', q[0], q[1]); b.ad = i; b.dir = Math.abs(q[2]) > Math.abs(q[3]) ? (q[2] > 0 ? 2 : 6) : q[3] > 0 ? 0 : 4; return b.id; }); s.tr = []; }
  if (k === 'kings') { Object.assign(s, { d: L.tombs.map(q => place('ptomb', q[0], q[1]).id), g: L.tombs.map(() => 0), n: 0, t0: SO.kings.first * HZ, t1: 0, on: 0 }); if (guard) s.d.forEach((i, j) => { if (W.P.length > 0 && j < L.tombs.length) wache(W, W.id.get(i), ['bandit', 'bandit', 'bandbow'], [60, 0, 60, 0]); }); }
  if (k === 'wrecks') { const m = (N >> 1) - 1; Object.assign(s, { l: place('plight', m, m).id, n: 0, t0: 0 }); }
  if (k === 'banditking') burg(W, L, s, place, guard, no);
  if (k === 'mammoth') s.H = L.zug.map((z, i) => ({ u: herde(W, z[0], i), i: 1, t: 0, z: 0 }));
  W.nid = nid; W.rs = rs;
}
// Kleine Wache neben einem Ort. Solange sie lebt, gehört er niemandem
function wache(W, b, G, gold) { const N = W.N, [bx, by] = mid(b), m = N / 2, d = dist(bx, by, m, m) || 1, D = [[(m - bx) / d, (m - by) / d], [(m - by) / d, (bx - m) / d], [(by - m) / d, (m - bx) / d], [(bx - m) / d, (by - m) / d]]; for (const [u, v] of D) { const X = Math.floor(bx + u * 4.4), Y = Math.floor(by + v * 4.4); let ok = true; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const c = (Y + j) * N + X + i; if (W.pf.block[c] || W.occ[c] || W.way[c] || W.ter[c]) ok = false; } if (ok) return lager(W, X + .5, Y + .5, G, gold, b.id); } return null; }
function lager(W, x, y, G, l, pl, r = 0) { const c = { i: W.chests.length, x: x * C, y: y * C, r: 2, n: l[2], k: 'hoard', lv: r ? 2 : 0, l, g: [], pl }; W.chests.push(c); G.forEach((t, i) => { const a = (i + .5) / G.length * TAU, d = r ? (i % 2 ? r : r * .55) : 1.9, u = W._spawn(t, WILD, c.x + cos(a) * d, c.y + sin(a) * d); u.den = c.i; u.vx = cos(a); u.vy = sin(a); c.g.push(u.id); }); return c; }
function burg(W, L, s, place, guard, no) {
  const N = W.N, m = N / 2, [rw, , turn] = L.fort, n = Math.max(2, W.P.length); s.l = place('pking', (N >> 1) - 1, (N >> 1) - 1).id; no(m, m, rw + 5); s.n = 0; s.t0 = Math.max(SO.banditking.first, (W.cfg.grace || 0) * 60 + 30) * HZ;
  const G = Array.from({ length: Math.min(16, 6 + n * 2) }, (_, i) => (i % 2 ? 'bandbow' : 'bandit')), c = lager(W, m + cos(turn) * 3.2, m + sin(turn) * 3.2, guard ? G : G.slice(0, 6), [guard ? 200 : 0, guard ? 200 : 0, guard ? SO.banditking.gold : 0, guard ? 120 : 0], s.l, Math.min(6.5, rw * .52) * C), u = W._spawn('bking', WILD, m * C + cos(turn) * 3.4 * C, m * C + sin(turn) * 3.4 * C); u.den = c.i; c.g.unshift(u.id); s.u = u.id; s.c = c.i;
}
const herde = (W, [x, y], h) => Array.from({ length: SO.mammoth.herd }, (_, i) => { const a = (i / 3 + hash(h, 0, 41)) * TAU, u = W._spawn('mammut', WILD, (x + cos(a) * (i ? 2.6 : 0)) * C, (y + sin(a) * (i ? 2.6 : 0)) * C); u.calm = 1; return u.id; });
export function soLoad(W, s) { if (W.so && s) W.so = s; }
export function soSum(W, m) { const s = W.so; if (!s) return; if (s.f) for (const f of s.f) m(f); if (s.tr) for (const q of s.tr) { m(q.u); m(q.t); m(q.b); } if (s.t0 != null) { m(s.n * 8 + (s.on || 0)); m(s.t0); m(s.t1 || 0); } if (s.u != null) m(s.u); if (s.H) for (const h of s.H) { m(h.i * 64 + h.u.length); m(h.t); m(h.z); } }
export const dim = W => (W.so?.on ? SO.kings.see : 1), wind = W => (W.so?.on ? SO.kings.rng : 1);

// ---------- Sicht ----------
// Nebelbänke des Schiffsfriedhofs zur Zeit t (Takte): [[x, y, Halbmesser], …] in Zellen. Reine Funktion der Uhr, das Bild benutzt dieselbe
export const banks = (L, N, t) => L.nebel.map(([a, d, r], i) => { const q = a + t / (SO.wrecks.turn * HZ) * TAU * (i % 2 ? -1 : 1), k = d * (1 + .16 * sin(t / 1130 + i * 2.1)); return [N / 2 + cos(q) * k, N / 2 + sin(q) * k, r * (1 + .12 * sin(t / 870 + i))]; });
let near = null;
export function soFog(W, T, v) {
  const s = W.so; if (!s || (s.k !== 'titans' && s.k !== 'wrecks')) return; const L = W.land, N = W.N, F = s.k === 'titans' ? L.dach : null, B = F ? null : banks(L, N, W.t), r = SO[s.k].near; if (!near || near.length !== N * N) near = new Uint8Array(N * N); else near.fill(0);
  const see = (x, y, r) => { const x0 = Math.max(0, Math.floor(x - r)), x1 = Math.min(N - 1, Math.floor(x + r)), y0 = Math.max(0, Math.floor(y - r)), y1 = Math.min(N - 1, Math.floor(y + r)); for (let j = y0; j <= y1; j++) for (let i = x0; i <= x1; i++) if ((i + .5 - x) * (i + .5 - x) + (j + .5 - y) * (j + .5 - y) <= r * r) near[j * N + i] = 1; };
  for (const u of W.U) if (W.P[u.p].team === T && !u.dead && !u.in) see(u.x / C, u.y / C, r); for (const b of W.B) if (b.p >= 0 && !b.dead && W.P[b.p].team === T) see(b.cx / C, b.cy / C, r + Math.max(b.w, b.h) / 2); if (B) { const b = W.id.get(s.l); if (b?.own >= 0 && W.P[b.own].team === T) see(b.cx / C, b.cy / C, 25); }
  if (F) { for (let c = 0; c < v.length; c++) if (F[c] && v[c] === 2 && !near[c] && (F[c] < 2 || !s.f[F[c] - 2])) v[c] = 1; return; }
  for (const [x, y, R] of B) { const x0 = Math.max(0, Math.floor(x - R)), x1 = Math.min(N - 1, Math.floor(x + R)), y0 = Math.max(0, Math.floor(y - R)), y1 = Math.min(N - 1, Math.floor(y + R)); for (let j = y0; j <= y1; j++) for (let i = x0; i <= x1; i++) { const c = j * N + i; if (v[c] === 2 && !near[c] && (i + .5 - x) * (i + .5 - x) + (j + .5 - y) * (j + .5 - y) < R * R) v[c] = 1; } }
}

// ---------- Ablauf ----------
export function soTick(W) { const s = W.so; if (s) TICK[s.k](W, s, SO[s.k]); }
const TICK = {
  titans(W, s, d) {
    if (W.t % 5) return; s.d.forEach((id, i) => {
      const f = s.f[i], q = W.land.fall[i], x = (q[2] + q[4] / 2) * C, y = (q[3] + q[5] / 2) * C; if (f < 0) return;
      if (!f) { if (W.id.get(id)) return; s.f[i] = W.t; say(W, 'timber', 1, x, y, 0); W.ev.push(['so', 'fall', i]); return; } if (W.t < f + d.fall * HZ) return; s.f[i] = -1;
      // Aufschlag: der Stamm liegt über der Schlucht, die Krone auf dem anderen Ufer. Wer darunter steht, hat Pech
      const [rx, ry, rw, rh] = krone(q), hit = (a, b, e = 0) => (a > (q[2] - e) * C && a < (q[2] + q[4] + e) * C && b > (q[3] - e) * C && b < (q[3] + q[5] + e) * C) || (a > rx * C && a < (rx + rw) * C && b > ry * C && b < (ry + rh) * C);
      for (const u of W.U) if (!u.dead && !u.in && !u.air && !W.ship(u) && hit(u.x, u.y, .3)) W._harm(u, d.hurt, -1, 1); for (const b of W.B) if (!b.dead && b.p >= 0 && hit(b.cx, b.cy)) W._harm(b, d.hurt * 2);
      W._put('bridge', -1, q[2], q[3], q[6], true, { w: q[4], h: q[5], log: 1 }); W.ev.push(['so', 'land', i, x, y]);
    });
  },
  tunnels(W, s, d) {
    if (!s.tr.length || W.t % 2) return; const keep = []; for (const q of s.tr) {
      const u = W.id.get(q.u); if (!u || u.dead) continue; if (W.t < q.t) { keep.push(q); continue; } const b = W.id.get(q.b), T = W.P[u.p].team;
      if (b.own >= 0 && W.war(T, W.P[b.own].team) && !q.r) { [q.a, q.b] = [q.b, q.a]; q.t += q.t - q.t0; q.r = 1; keep.push(q); if (W.t - (s.tb || -999) > 100) { s.tb = W.t; say(W, 'adit', 2, b.cx, b.cy, 0, u.p); } continue; }
      const [, , dx, dy] = W.land.adits[b.ad], c = W.pf.near(Math.floor(b.cx / C + dx * 2.6), Math.floor(b.cy / C + dy * 2.6), T), k = hash(u.id, 5, 3), l = hash(u.id, 6, 3); if (c < 0) { q.t = W.t + 10; keep.push(q); continue; } u.in = 0; u.x = (c % W.N + .2 + k * .6) * C; u.y = (((c / W.N) | 0) + .2 + l * .6) * C; u.vx = dx; u.vy = dy; u.mv = null; W._next(u); u.hx = u.x + dx * 2 + (k - .5) * 3; u.hy = u.y + dy * 2 + (l - .5) * 3; W.ev.push(['so', 'out', b.id]);
    } s.tr = keep;
  },
  kings(W, s, d) {
    if (W.t % HZ) return; s.d.forEach((i, j) => { const b = W.id.get(i); if (s.g[j] || b.own < 0) return; s.g[j] = 1; if (!(W.cfg.loot ?? 1)) return; const p = W.P[b.own]; p.res[2] += d.gold; p.sum.got[2] += d.gold; if (typeof p.sum.loot === 'number') p.sum.loot++; say(W, 'tomb', 1, b.cx, b.cy, d.gold, b.own); });
    if (!s.t1) { if (W.t < s.t0) return; s.t0 = W.t + d.warn * HZ; s.t1 = s.t0 + d.last * HZ; const x = W.N * C / 2; W.E.cur.push({ k: 'sand', x, y: x, t0: s.t0, t1: s.t1, st: 0, all: 1, z: 9 }); say(W, 'sand', 0, x, x, d.warn); return; }
    s.on = W.t >= s.t0 && W.t < s.t1 ? 1 : 0; if (W.t >= s.t1) { s.n++; s.t0 = W.t + d.rest * HZ; s.t1 = 0; }
  },
  wrecks(W, s, d) {
    if (W.t % HZ || W.t < s.t0) return; s.t0 = W.t + d.rest * HZ; if (!(W.cfg.loot ?? 1)) return; let k = 0; W.land.gut.forEach(([x, y], i) => { if (W.chests.some(c => c.so === i + 1 && !c.got)) return; const c = W.pf.near(Math.floor(x), Math.floor(y), 0); if (c < 0) return; W.chests.push({ i: W.chests.length, x: (c % W.N + .5) * C, y: (((c / W.N) | 0) + .5) * C, r: s.n % 3 === 2 ? 3 : 2, n: d.gold + Math.min(5, s.n) * 15, so: i + 1 }); k++; }); if (k && s.n) say(W, 'flotsam', 1, W.N * C / 2, W.N * C / 2); s.n++;
  },
  banditking(W, s, d) {
    if (W.t % HZ || !s.u) return; const m = W.N * C / 2; if (!W.id.get(s.u)) { s.u = 0; say(W, 'bking', 2, m, m); return; } if (W.t < s.t0) return; s.t0 = W.t + d.rest * HZ; const n = Math.min(8, 3 + Math.floor(W.t / 2400)), R = W.land.fort[0] + 3.5; let k = 0;
    // Jedes lebende Volk bekommt gleichzeitig denselben Besuch
    for (const p of live(W)) { const x = p.base[0] * C, y = p.base[1] * C, l = dist(x, y, m, m) || 1, X = m + (x - m) / l * R * C, Y = m + (y - m) / l * R * C; W.E.cur.push({ k: 'raid', x: X, y: Y, p: p.i, t0: W.t + d.warn * HZ, t1: W.t + (d.warn + d.last) * HZ, n, st: 0, z: 9, L: Array.from({ length: n }, (_, i) => (i % 3 === 1 ? 'bandbow' : 'bandit')), u: null }); k++; } if (k) say(W, 'bking', 0, m, m, d.warn); s.n++;
  },
  mammoth(W, s, d) {
    if (W.t % 5) return; s.H.forEach((h, q) => {
      const Z = W.land.zug[q]; if (!h.u.length) { if (W.t < h.t) return; const p = Z[h.i % Z.length], c = W.pf.cell(p[0] * C, p[1] * C); if (!W.cfg.sand && live(W).some(p => W.vis[p.i][c] === 2)) { h.t = W.t + 100; return; } h.u = herde(W, p, q); h.t = h.z = 0; return; }
      const L = h.u.map(i => W.id.get(i)).filter(u => u && !u.dead); h.u = L.map(u => u.id); if (!L.length) { h.t = W.t + d.back * HZ; h.z = 0; return; } let x = 0, y = 0; for (const u of L) { x += u.x; y += u.y; } x /= L.length; y /= L.length;
      const hurt = L.find(u => W.t - (u.ht ?? -99) < 8); if (hurt) { if (h.z <= W.t) { say(W, 'mammut', 1, x, y); for (const u of L) { u.calm = 0; u.o = null; u.q = []; u.mv = null; u.hx = u.x; u.hy = u.y; } } h.z = W.t + d.anger * HZ; }
      if (h.z > W.t) { for (const u of L) if (!u.o && !u.tgt) { let b = null, bd = 13 * 13; W.near(u.x, u.y, 13, (v, e) => { if (v.p !== WILD && e < bd && !W.ship(v)) { bd = e; b = v; } }); if (b) W._order(u, { k: 'atk', id: b.id }); } return; }
      if (h.z) { h.z = 0; for (const u of L) { u.calm = 1; u.tgt = 0; u.o = null; u.mv = null; u.hx = u.x; u.hy = u.y; } } if (W.t % 50 === 0) for (const u of L) W._mend(u, 12);
      if (W.t < h.t) return; const p = Z[h.i % Z.length], X = p[0] * C, Y = p[1] * C; if (dist(x, y, X, Y) < 4.2 || W.t > (h.w || 0)) { h.i++; h.w = W.t + 45 * HZ; h.t = W.t + (h.i % 3 ? 10 : d.rest * HZ); return; }
      L.forEach((u, i) => { if (!u.o) { const a = (i / 3 + hash(q, 0, 41)) * TAU; W._order(u, { k: 'move', x: clamp(X + cos(a) * (i ? 4.6 : 0), 2, W.N * C - 2), y: clamp(Y + sin(a) * (i ? 4.6 : 0), 2, W.N * C - 2) }); } });
    });
  },
};
export const krone = q => (q[6] ? [q[2] - 1, q[7] > 0 ? q[3] + q[5] : q[3] - 4, 4, 4] : [q[7] > 0 ? q[2] + q[4] : q[2] - 4, q[3] - 1, 4, 4]);
// Erlegtes Mammut: ein Teil geht gleich an den Jäger, der Rest liegt da und muss geholt werden
export function soDie(W, u, by) { if (u.t !== 'mammut' || !W.so?.H) return; const d = SO.mammoth, c = W.pf.cell(u.x, u.y), N = W.N; let n = 0; for (const e of [c, c + 1, c + N, c - 1, c - N, c + N + 1]) if (n < 2 && W._grow(e, 5, d.meat)) { W.fell[e] = 24; W.ev.push(['game', e, 1]); n++; } if (by >= 0 && W.P[by]) { W.P[by].res[0] += d.food; W.P[by].sum.got[0] += d.food; } }

// ---------- Stollen ----------
// Befehl {c:'stol', b, u}: Fußtruppen durch den Stollen schicken. Antwort null = gut, sonst der Grund
export const other = (W, b) => W.id.get(W.so.a[b.ad ^ 1]), stolT = (W, b) => SO.tunnels.base + W.land.stol[b.ad >> 1] * SO.tunnels.cell;      // Sekunden für den Weg
const bar = (W, b, T) => b.own >= 0 && W.war(T, W.P[b.own].team);
export function stol(W, pi, b, L, q) { if (!b || b.t !== 'adit' || !W.so?.a) return 'no'; const T = W.P[pi].team; if (bar(W, b, T) || bar(W, other(W, b), T)) return 'aditHeld'; let k = 0; for (const u of L) if (W.fits(u) || u.t === 'worker') { W._order(u, { k: 'stol', id: b.id }, q); k++; } return k ? null : 'aditFoot'; }
export function stolStep(W, u, o, spd) { const b = W.id.get(o.id), T = W.P[u.p].team; if (!b || !W.so?.a || bar(W, b, T)) return W._next(u); if (!W.go(u, b.cx, b.cy, 1.1, [b.x, b.y, b.x + 1, b.y + 1], spd)) return; if (u.jam === W.t) return W._next(u); u.in = b.id; u.act = 0; u.tgt = 0; u.mv = null; W.so.tr.push({ u: u.id, a: b.id, b: other(W, b).id, t0: W.t, t: W.t + Math.round(stolT(W, b) * HZ) }); W.ev.push(['so', 'in', b.id]); }

// ---------- Computergegner ----------
// Ein Trupp mit einem Auftrag, nie statt Verteidigung oder Angriff: Riesen fällen (neuer Weg zum Gegner), durch den Stollen in den Rücken fallen, Mammuts jagen. A.so = { k, id, u, t }
export function soAi(X, H) {
  const { W, p, A, me, T } = X, s = W.so; if (!s || p.ai < 1) return; const { foesNear, strength } = H, D = A.so, go = (u, x, y, c = 'amove', q) => W.act(me, { c, u, x, y, q });
  if (D) { const L = D.u.map(i => W.id.get(i)).filter(u => u && !u.dead), F = L.filter(u => !u.in); D.u = L.map(u => u.id); const quit = w => { A.so = null; A.soT = W.t + w; if (F.length) go(F.map(u => u.id), X.front[0], X.front[1], 'move'); }; if (!L.length) return quit(1200); if (!F.length) return; if ((X.threat && X.threat.w > 3 && D.k !== 'tunnels') || W.t - D.t > 1800) return quit(900); const u = F[0], E = foesNear(X, u.x, u.y, 12); if (E.length && strength(W, E) > strength(W, L) * 1.35) return quit(1500);
    const I = F.filter(u => !u.o && !u.tgt).map(u => u.id); if (D.k === 'titans') { const b = W.id.get(D.id); if (!b) return quit(1500); if (I.length) W.act(me, W.seen(me, b) ? { c: 'atk', u: I, t: b.id } : { c: 'move', u: I, x: b.cx, y: b.cy }); return; }
    if (D.k === 'mammoth') { const h = s.H[D.id]; if (!h.u.length) { return quit(1800); } const m = W.id.get(h.u[0]); if (I.length && m) W.act(me, W.vis[me][W.pf.cell(m.x, m.y)] === 2 ? { c: 'atk', u: I, t: m.id } : { c: 'amove', u: I, x: m.x, y: m.y }); return; }
    if (I.length === L.length && W.t - D.t > 60) return quit(1500); return; }
  if (X.threat || p.age < 1 || A.st !== 'home' || W.t < (W.cfg.grace || 0) * 600 || W.t < (A.soT || 0)) return; A.soT = W.t + 300; const busy = new Set([...A.sq, ...A.raid, ...(A.den?.u || []), ...(A.pl?.u || [])]), army = X.army.filter(u => !busy.has(u.id) && !u.in && W.regOf(u) === X.reg && !UNITS[u.t].tags.includes('siege')), v = W.vis[me], hx = X.home.cx, hy = X.home.cy;
  const squad = (L, x, y, n) => L.sort((a, b) => dist(a.x, a.y, x, y) - dist(b.x, b.y, x, y) || a.id - b.id).slice(0, n), send = (k, id, L) => { A.so = { k, id, u: L.map(u => u.id), t: W.t }; return A.so.u; };
  if (s.k === 'titans' && army.length > 9) { let b = null, bd = W.N * C * .42; s.d.forEach((i, j) => { const q = W.id.get(i); if (!q || s.f[j]) return; const e = dist(q.cx, q.cy, hx, hy), f = Math.min(...live(W).filter(p => W.war(T, p.team)).map(p => dist(p.base[0] * C, p.base[1] * C, q.cx, q.cy))); if (e < bd && e < f && [[0, 3], [3, 0], [0, -3], [-3, 0]].some(([i, k]) => v[W.pf.cell(q.cx + i, q.cy + k)] && X.on(q.cx + i, q.cy + k))) { bd = e; b = q; } }); if (b) { const L = squad(army, b.cx, b.cy, Math.floor(army.length * .5)); W.act(me, { c: 'move', u: send('titans', b.id, L), x: b.cx, y: b.cy }); } return; }
  if (s.k === 'mammoth' && army.length > 9) { let b = -1, bd = W.N * C * .4; s.H.forEach((h, i) => { const m = h.u.length && W.id.get(h.u[0]); if (!m || v[W.pf.cell(m.x, m.y)] !== 2 && !v[W.pf.cell(m.x, m.y)]) return; const e = dist(m.x, m.y, hx, hy); if (e < bd) { bd = e; b = i; } }); if (b >= 0 && army.length >= 13 + s.H[b].u.length) { const m = W.id.get(s.H[b].u[0]), L = squad(army, m.x, m.y, Math.floor(army.length * .8)); go(send('mammoth', b, L), m.x, m.y, 'move'); } return; }
  if (s.k === 'tunnels' && army.length > 11) {
    // Von hier in den Berg, drüben zum nächsten bekannten Gebäude eines Gegners
    let b = null, z = null, bs = 1e9; for (const i of s.a) { const a = W.id.get(i), o = other(W, a); if (bar(W, a, T) || bar(W, o, T) || !X.on(a.cx + W.land.adits[a.ad][2] * 4, a.cy + W.land.adits[a.ad][3] * 4)) continue; const e = dist(a.cx, a.cy, hx, hy); if (e > dist(o.cx, o.cy, hx, hy) || e > W.N * C * .45) continue; for (const k in A.known) { const [t, x, y, q] = A.known[k]; if (!W.P[q]?.alive || BUILDINGS[t].wall || BUILDINGS[t].arrows) continue; const d = e * .5 + dist(o.cx, o.cy, x, y); if (d < bs) { bs = d; b = a; z = [x, y]; } } }
    const foot = army.filter(u => W.fits(u)); if (!b || foot.length < 8) return; const L = squad(foot, b.cx, b.cy, clamp(Math.floor(army.length * .4), 5, 16)), u = send('tunnels', b.id, L); W.act(me, { c: 'stol', b: b.id, u }); go(u, z[0], z[1], 'amove', 1);
  }
}
