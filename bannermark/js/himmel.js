// Regeln der Himmelsinseln (M.land.sky aus maps_himmel.js): treibende Inseln, wechselnde Kettenbrücken, Windtempel. Ohne DOM, bitgenau wie sim.js, ohne rnd: Die Reihenfolge der Winde folgt aus der Kartennummer. wandel.js ruft die Funktionen auf.
// Ablauf: ruhig → Warnung (warn Sekunden, der nächste Wind steht fest) → clear Sekunden vorher betritt niemand mehr die Brücken, die sich lösen, und wer darauf steht, geht von selbst an Land → Ketten los, die Treibinseln wandern (drift Sekunden) → neue Brücken rasten ein.
// Wer beim Lösen noch auf einer Brücke steckt, wird unverletzt ans Ufer gezogen. Aufträge über den Himmel bleiben während des Wechsels bestehen: Truppen warten und laufen weiter, sobald die Brücke da ist (W.sky, wan.wait).
//   W.wan { k: 'isles', n: wievielter Wind, cur, nx: Wind jetzt und danach (Nummer in STATES), st: 0 ruhig · 1 Warnung · 2 Treiben, t0: nächste Warnung, t1: Ketten los, t2: eingerastet, wait: Takt, bis zu dem Truppen warten, by: wer den nächsten Wind gewählt hat (−1 niemand), z: 0 }
//   W.sky = 1 auf Brücken, die bald einrasten: gelten schon als verbunden (Auftrag, Computergegner), betreten kann man sie erst danach
import { C } from './data.js'; import { hash, dist } from './num.js'; import { STATES } from './maps_himmel.js';
const HZ = 10;
export const WIND = { first: 110, warn: 30, clear: 16, drift: 8, rest: 100, fast: 1.35, flee: 1.4 };
export const isSky = W => W.wan?.k === 'isles';
export const kindOf = (W, c) => { const b = W.land.bed[c]; return b ? ((b - 1) / W.land.sky.m) | 0 : -1; };
// Ist Brücke z (Nummer in sky.links) bei Wind s offen?
export const linked = (W, z, s) => STATES(W.land.sky.m)[s].includes((z / W.land.sky.m) | 0);
const pick = (W, n, cur) => { const k = STATES(W.land.sky.m).length, q = Math.floor(hash(n, 5, (W.cfg.seed | 0) + 877) * (k - 1)); return q >= cur ? q + 1 : q; };
export const locked = (W, t = W.t) => { const w = W.wan; return w.st === 2 || (w.st === 1 && t >= w.t1 - WIND.clear * HZ); };
export function skyStart(W) { const w = W.wan = { k: 'isles', n: 0, cur: 0, nx: 0, st: 0, t0: WIND.first * HZ, t1: 0, t2: 0, wait: 0, by: -1, z: 0 }; w.cur = Math.floor(hash(0, 5, (W.cfg.seed | 0) + 877) * 2); w.nx = pick(W, 1, w.cur); W.sky = new Uint8Array(W.N * W.N); lock(W, true); }
export function skyLoad(W, s, t) { W.wan = s; lock(W, true, t); }
export function skySum(W, m) { const w = W.wan; m(w.n * 64 + w.cur * 16 + w.nx * 4 + w.st); m(w.t0 + w.t1 * 3 + w.t2 * 7); }
// Baugrund: auf den Brücken nie, an ihren Köpfen nur Mauern, Tore und Fallen
export const skyCheck = (W, d, c) => (W.land.bed[c] ? 'chain' : W.land.sky.head[c] && !d.wall && !d.gate && !d.trap && !d.spiky && !d.inwall ? 'head' : null);
function lock(W, load, t = W.t) {
  const w = W.wan, B = W.land.bed, S = W.shut, K = W.sky, m = W.land.sky.m, L = STATES(m), on = locked(W, t), a = L[w.cur], b = L[w.nx], shut = [], soon = []; for (let k = 0; k < 4; k++) { shut.push(!a.includes(k) || (on && !b.includes(k)) ? 1 : 0); soon.push(on && b.includes(k) && !a.includes(k) ? 1 : 0); }
  let ch = false; for (let c = 0; c < B.length; c++) { if (!B[c]) continue; const k = ((B[c] - 1) / m) | 0; if (K[c] !== soon[k]) { K[c] = soon[k]; ch = true; } if (S[c] !== shut[k]) { S[c] = shut[k]; ch = true; } W.pf.block[c] = shut[k]; }
  if (!ch || load) return; W.pf.ver++; W.pf.flows.clear(); W._regions(); for (const u of W.U) if (u.mv) u.mv.re = Math.min(u.mv.re || 1e9, W.t + (u.id % 5)); for (const g of W.G.values()) if (g.cx != null) { g.P = null; const c = W.pf.cell(g.cx, g.cy); if (!S[c]) continue; const q = W.pf.near(Math.floor(g.cx / C), Math.floor(g.cy / C), W.team(g.p)); if (q >= 0) { g.cx = (q % W.N + .5) * C; g.cy = (((q / W.N) | 0) + .5) * C; } }
}
// Weg während des Wechsels zu Ende: an den Kopf der Brücke gehen, die gleich einrastet und dem Ziel am nächsten liegt, und dort warten. go() in sim.js ruft das auf, wenn es nicht weitergeht
export function skyWait(W, u, m) {
  if (W.wan.wait <= W.t) { m.re = Math.min(m.re, W.t + 1 + u.id % 5); return false; }
  const S = W.land.sky, N = W.N, me = S.own[W.pf.cell(u.x, u.y)] - 1; let P = m.P?.length ? m.P.slice(-2) : [u.x, u.y]; m.part = true; m.re = W.wan.wait + 1 + u.id % 9; m.i = 0; m.F = -1;
  if (me >= 0 && !m.sk) { let b = null, bd = 1e9; S.links.forEach((k, z) => { if (!linked(W, z, W.wan.nx) || linked(W, z, W.wan.cur) || (k.a !== me && k.b !== me)) return; const f = k.a === me, [x, y, X, Y] = f ? [k.x, k.y, k.X, k.Y] : [k.X, k.Y, k.x, k.y], d = dist(u.x, u.y, x * C, y * C) + dist(X * C, Y * C, m.x, m.y) * 1.2; if (d < bd) { bd = d; const l = dist(x, y, X, Y), t = 2.4 + hash(u.id, 3, 5) * 3.4, s = (hash(u.id, 4, 5) - .5) * 4.4; b = [x - (X - x) / l * t - (Y - y) / l * s, y - (Y - y) / l * t + (X - x) / l * s]; } }); if (b) { const c = W.pf.near(Math.floor(b[0]), Math.floor(b[1]), W.pt(u), 6), s = W.pf.cell(u.x, u.y); if (c >= 0) { const x = c % N, y = (c / N) | 0, L = W.pf.find(s, [x, y, x, y], W.pt(u)); if (L.length && !L.part) P = W.pf.pull(L, u.x, u.y, W.pt(u), .3); } } }
  m.sk = 1; m.P = P; return false;
}
// Niemand stürzt ab: Wer noch auf einer gelösten Brücke steht, landet unverletzt am nächsten Ufer
function ashore(W) { for (const u of W.U) { if (u.dead || u.in || W.ship(u)) continue; const c = W.pf.cell(u.x, u.y); if (!W.shut[c]) continue; const q = W.pf.near(c % W.N, (c / W.N) | 0, W.pt(u), 40); if (q < 0) continue; u.x = (q % W.N + .3 + hash(u.id, 1, 7) * .4) * C; u.y = (((q / W.N) | 0) + .3 + hash(u.id, 2, 7) * .4) * C; u.mv = null; u.slip = null; W.ev.push(['ashore', u.id, u.x, u.y]); } }
// Für die Anzeige: Mitte der Brücke, die sich als Nächstes löst (oder kommt) und der Haupthalle von Volk p am nächsten liegt
export function nearLink(W, p) { const w = W.wan, L = W.land.sky.links, h = W.B.find(b => b.p === p && !b.dead && b.t === 'hall') || W.B.find(b => b.p === p && !b.dead); let o = [W.N / 2 * C, W.N / 2 * C], bd = 1e9; L.forEach((k, z) => { if (linked(W, z, w.cur) === linked(W, z, w.nx)) return; const x = (k.x + k.X) / 2 * C, y = (k.y + k.Y) / 2 * C, d = h ? dist(x, y, h.cx, h.cy) : 0; if (d < bd) { bd = d; o = [x, y]; } }); return o; }
export function skyTick(W) {
  const w = W.wan; if (W.t % HZ) return;
  if (!w.st) { if (W.t < w.t0) return; const x = W.N / 2 * C; w.st = 1; w.t1 = W.t + WIND.warn * HZ; w.t2 = w.t1 + WIND.drift * HZ; W.E.cur.push({ k: 'wind', x, y: x, t0: w.t1, t1: w.t2, st: 0, z: w.nx }); W.ev.push(['event', 'wind', 0, x, x, -1, WIND.warn], ['wan', 1, w.nx]); return; }
  if (w.st === 1) { if (W.t === w.t1 - WIND.clear * HZ) { w.wait = w.t2 + 1; lock(W); } if (W.t >= w.t1) { w.st = 2; ashore(W); W.ev.push(['wan', 2, w.nx]); } return; }
  if (W.t < w.t2) { ashore(W); return; }
  w.st = 0; w.n++; w.cur = w.nx; w.nx = pick(W, w.n + 1, w.cur); w.by = -1; w.t0 = W.t + WIND.rest * HZ; lock(W); W.ev.push(['wan', 0, w.cur]);
}
// Tempo auf den Brücken: Der Halter des Windtempels und seine Verbündeten sind schneller. Wer eine Brücke räumen muss, rennt
export function skyPace(W, x, y, p) { const c = W.pf.cell(x, y); if (!W.land.bed[c]) return 1; const t = W.places?.[0], k = t && t.own >= 0 && W.ally(t.own, p) ? WIND.fast : 1; return W.shut[c] ? Math.max(k, WIND.flee) : k; }
// Befehl {c:'wind', b, i}: Der Halter des Windtempels bestimmt den nächsten Wind, solange die Warnung noch nicht läuft. Antwort null = erledigt, sonst der Grund
export function skyChoose(W, pi, id, i) { const w = W.wan, b = W.id.get(id); if (!isSky(W) || !b || b.t !== 'pwind' || b.own !== pi || !STATES(W.land.sky.m)[i] || i === w.cur) return 'no'; if (w.st) return 'windlate'; w.nx = i; w.by = pi; W.ev.push(['wind', pi, i]); return null; }
// Windtempel genau in der Mitte, dazu ein Wächterlager auf der freien Seite
export function windTemple(W, guard) {
  const N = W.N, m = (N >> 1) - 1, b = W._put('pwind', -1, m, m, 0, true); Object.assign(b, { own: -1, cap: -1, pr: 0, cd: 0 }); W.places.push(b); if (!guard) return; const [x, y] = W.M.marks[0]; let o = null, bd = 0;
  for (let j = m - 7; j <= m + 9; j++) for (let i = m - 7; i <= m + 9; i++) { const d = dist(i + .5, j + .5, N / 2, N / 2); if (d < 4 || d > 7.2) continue; let free = true; for (let v = -1; v <= 1 && free; v++) for (let u = -1; u <= 1; u++) { const c = (j + v) * N + i + u; if (W.pf.block[c] || W.occ[c] || W.ter[c] || W.res[c] || W.land.bed[c] || W.land.sky.head[c]) { free = false; break; } } const q = free ? dist(i, j, x, y) + hash(i, j, 12) : 0; if (q > bd) { bd = q; o = [i, j]; } }
  if (o) { W._camp([o[0], o[1], 1]); W.chests.at(-1).pl = b.id; }
}
// Computergegner als Halter: nie den Wirbelwind, der die Mitte abschneidet, außer der Feind ist dort viel stärker. Sonst nimmt er, was kommt
export function skyAi(X, H) { const { W, p, me, T } = X, w = W.wan; if (!isSky(W) || p.ai < 1 || w.st || W.t < w.t0 - 300 || w.by >= 0) return; const b = W.places[0]; if (!b || b.own !== me) return; const F = H.foesNear(X, b.cx, b.cy, 20), own = X.army.filter(u => dist(u.x, u.y, b.cx, b.cy) < 20), want = H.strength(W, F) > H.strength(W, own) * 1.5 + 4 ? 2 : -1; if (want === 2 ? w.nx === 2 || w.cur === 2 : w.nx !== 2) return; let i = want; if (i < 0) { i = pick(W, w.n + 41, w.cur); if (i === 2) i = w.cur ? 0 : 1; } W.act(me, { c: 'wind', b: b.id, i }); }
