// Regeln der Karten, deren Gelände sich ändert (M.land.wan aus maps_c.js): Gezeiten, Lawinen, Staudamm. Ohne DOM, bitgenau wie sim.js, ohne rnd: Alle Zeiten folgen aus der Kartennummer. Auf anderen Karten läuft nichts davon.
// Zonen (land.bed) werden als Ganzes gesperrt und wieder frei. W.shut = 1 auf gesperrten Zellen. Ablauf immer gleich: Warnung → kurz vorher betritt niemand mehr die Zone, und wer darin steht, geht von selbst hinaus → Ereignis. Wer dann noch darin steckt, wird verletzt, stirbt daran aber nie.
//   W.wan { k: Karte, n: wievieltes Mal, z: Zone, st, t0, t1, t2 (Takte) }     st 0 ruhig · 1 Warnung bis t1 · 2 Flut, Schnee oder Welle bis t2 · 3 Stausee leer (nur dam)     d = Nummern der Schleusenwerke
// Laufende Ereignisse stehen auch in W.E.cur ('tide', 'aval', 'dam'), dort hängen Anzeige, Minikarte und Meldungen daran
import { C, BUILDINGS } from './data.js'; import { hash, dist } from './num.js'; import { isSky, skyStart, skyLoad, skySum, skyCheck, skyTick, skyAi, nearLink } from './himmel.js';      // Himmelsinseln: eigene Regeln
import { rStart, rShut, rSum, rCheck, rNear, rTick, rAi } from './riese.js'; const giant = W => W.wan?.k === 'giant';      // Der schlafende Riese hat eigene Regeln
const HZ = 10;
// Sekunden: first = erste Warnung, warn = Vorwarnung, clear = so lange vorher ist die Zone gesperrt, last = Dauer, rest = Ruhe bis zur nächsten Warnung · hurt = Schaden als Anteil vom Leben, house = an Gebäuden, soil = Feldertrag nach der Flut (Faktor)
export const WAN = {
  tide: { first: 150, warn: 30, clear: 20, last: 75, rest: 135, hurt: .1, ev: 'tide', back: 15 }, avalanche: { first: 170, warn: 25, clear: 9, last: 60, rest: 45, hurt: .3, ev: 'aval' },
  dam: { warn: 15, clear: 12, last: 45, hurt: .3, house: .35, soil: 1.2, ev: 'dam' },
};
// Vor W._regions() im Konstruktor: Uhr stellen; der Stausee ist von Anfang an gesperrt
export function wanStart(W) { if (W.land.k === 'giant') return rStart(W); if (W.land.sky) return skyStart(W); const k = W.land.k, d = WAN[k]; if (!d) return; W.wan = { k, n: 0, z: k === 'avalanche' ? zone(W, 0) : 1, st: 0, t0: (d.first || 0) * HZ, t1: 0, t2: 0 }; if (k === 'tide') W.thin = W.shut; lock(W, true); }
// Später im Konstruktor: Schleusenwerke setzen
export function wanInit(W) { if (W.wan?.k !== 'dam') return; W.wan.d = W.land.dams.map(([x, y]) => W._put('dam', -1, x, y, 0, true).id); }
export function wanLoad(W, s, t) { if (!W.wan || !s) return; if (isSky(W)) return skyLoad(W, s, t); W.wan = s; lock(W, true, t); }
export function wanSum(W, m) { const w = W.wan; if (isSky(W)) return skySum(W, m); if (w) { m(w.n * 16 + w.st * 4 + w.z); m(w.t0 + w.t1 * 3 + w.t2 * 7); if (w.h) rSum(W, m); } }
// Baugrund: Grund, warum es nicht geht, oder null. In den Tälern darf gebaut werden, nur nicht, während sie unter Wasser stehen
export const wanCheck = (W, c) => { if (giant(W)) return rCheck(W, c); const b = W.land.bed?.[c]; return !b ? null : W.wan?.k === 'dam' && b > 1 ? (W.shut[c] || (W.wan.st === 1 && b === W.wan.z) ? 'flooded' : null) : W.wan?.k === 'avalanche' ? 'slide' : 'seabed'; };
// Feldertrag: Das überflutete Tal ist danach noch fruchtbarer
export const wanSoil = (W, x, y, w, h) => { const q = W.wan; return q?.k === 'dam' && q.st === 3 && W.land.bed[(y + (h >> 1)) * W.N + x + (w >> 1)] === q.z ? WAN.dam.soil : 1; };
// Steht das Ziel b (Feld, Baustelle) gerade unter Wasser? Dann warten die Siedler am Rand, statt den Auftrag zu verlieren
export const held = (W, b) => !!b && !!W.shut[W.pf.cell(b.cx, b.cy)];
// Welcher Pass beim n-ten Mal? Nie zweimal derselbe hintereinander
function zone(W, n) { const m = W.land.zones, s = (W.cfg.seed | 0) + 611; let r = -1; for (let i = 0; i <= n; i++) { const q = Math.floor(hash(i, 3, s) * (r < 0 || m < 2 ? m : m - 1)); r = r >= 0 && m > 1 && q >= r ? q + 1 : q; } return r + 1; }
const shutZ = (W, z, t) => { const w = W.wan; if (w.h) return rShut(W, z, t); return w.k === 'dam' && z === 1 ? w.st < 3 : z === w.z && (w.st === 2 || (w.st === 1 && t >= w.t1 - WAN[w.k].clear * HZ)); };
// Sperren nach dem Stand der Uhr setzen. load = beim Aufbau und nach dem Laden (Gebäude kommen dort erst danach). Gebäude in der Zone behalten ihre eigene Sperre
export function lock(W, load, t = W.t) {
  const B = W.land.bed, S = W.shut, on = []; for (let z = 0; z < 10; z++) on.push(z && shutZ(W, z, t) ? 1 : 0); let ch = false, any = 0;
  for (let c = 0; c < B.length; c++) { if (!B[c]) continue; const v = on[B[c]]; any |= v; if (S[c] === v) continue; S[c] = v; ch = true; const b = !load && W.occ[c] ? W.id.get(W.occ[c]) : null; if (b && !BUILDINGS[b.t].flat && !BUILDINGS[b.t].over) continue; W.pf.block[c] = v ? 1 : W.ter[c] === 1 || W.ter[c] === 3 ? 1 : W.res[c] && W.res[c] !== 5 ? 2 : 0; }
  if (!ch || load) return; W.pf.ver++; W._regions(); if (any) for (const g of W.G.values()) if (g.cx != null && S[W.pf.cell(g.cx, g.cy)]) { const c = W.pf.near(Math.floor(g.cx / C), Math.floor(g.cy / C), W.team(g.p)); if (c >= 0) { g.cx = (c % W.N + .5) * C; g.cy = (((c / W.N) | 0) + .5) * C; g.P = null; } }
}
const at = W => { const L = W.land, w = W.wan; if (w.k === 'tide') return [W.N / 2, W.N / 2]; if (w.k === 'dam') { const d = L.dams[w.z - 2]; return [d[0] + 1.5, d[1] + 1.5]; } const q = L.chutes.find(q => q[6] === w.z); return [q[0], q[1]]; };
// Für die Anzeige: die betroffene Stelle, die der Haupthalle von Volk p am nächsten liegt
export function nearZone(W, p, k) { if (giant(W)) return rNear(W, p, k); if (isSky(W)) return nearLink(W, p); const w = W.wan, L = W.land; return nearHome(W, p, w.k === 'avalanche' ? L.chutes.filter(q => q[6] === w.z).map(q => [q[0] * C, q[1] * C]) : [at(W)].map(q => [q[0] * C, q[1] * C])); }
export function nearHome(W, p, Q) { const h = W.B.find(b => b.p === p && !b.dead && b.t === 'hall') || W.B.find(b => b.p === p && !b.dead); let o = null, bd = 1e9; for (const [x, y] of Q) { const d = h ? dist(x, y, h.cx, h.cy) : 0; if (d < bd) { bd = d; o = [x, y]; } } return o; }
function warn(W, d) { const w = W.wan, [x, y] = at(W); w.st = 1; w.t1 = W.t + d.warn * HZ; w.t2 = w.t1 + d.last * HZ; W.E.cur.push({ k: d.ev, x: x * C, y: y * C, t0: w.t1, t1: w.t2, st: 0, z: w.z }); W.ev.push(['event', d.ev, 0, x * C, y * C, -1, d.warn], ['wan', 1, w.z]); }
// Verletzt anteilig, tötet nie
function wash(W, d) { for (const u of W.U) { if (u.dead || u.in || u.on || u.air || W.ship(u) || !W.shut[W.pf.cell(u.x, u.y)] || W.deck[W.pf.cell(u.x, u.y)]) continue; const k = Math.min(u.hp - 1, W.P[u.p].st[u.t].hp * d.hurt); if (k > 0) W._harm(u, k); if (W.wan.k !== 'avalanche') W.ev.push(['splash', u.x, u.y]); } if (d.house) for (const b of W.B) if (!b.dead && b.p !== -1 && held(W, b)) { const k = Math.min(b.hp - 1, W.maxHp(b) * d.house); if (k > 0) W._harm(b, k); b.fi = b.he = 0; } }
export function wanTick(W) {
  if (isSky(W)) return skyTick(W);
  const w = W.wan; if (w?.h) return rTick(W); if (!w || W.t % HZ) return; const d = WAN[w.k];
  if (w.k === 'dam' && !w.st) { const i = w.d.findIndex(i => !W.id.get(i)); if (i < 0) return; w.z = i + 2; warn(W, d); return; }
  if (!w.st) { if (W.t < w.t0) return; warn(W, d); return; }
  if (w.st === 1) { if (W.t >= w.t1 - d.clear * HZ) lock(W); if (W.t >= w.t1) { w.st = 2; W.ev.push(['wan', 2, w.z]); wash(W, d); } return; }
  if (w.st === 2) {
    if (d.back && W.t === w.t2 - d.back * HZ) { const [x, y] = at(W); W.ev.push(['event', 'ebb', 0, x * C, y * C, -1, d.back]); }
    if (W.t < w.t2) { for (const u of W.U) if (!u.dead && !u.in && !u.on && !u.air && W.shut[W.pf.cell(u.x, u.y)]) u.slow = Math.max(u.slow || 0, W.t + HZ + 2); return; }
    W.ev.push(['wan', w.k === 'dam' ? 3 : 0, w.z]); if (w.k === 'dam') { w.st = 3; lock(W); for (const p of W.P) W._fields(p); relics(W); return; }
    w.st = 0; lock(W); w.n++; w.t0 = W.t + d.rest * HZ; if (w.k === 'avalanche') w.z = zone(W, w.n);
  }
}
// Auf dem trockenen Seegrund liegt frei, was einst versank
function relics(W) { const m = W.N / 2, s = W.cfg.seed | 0, n = Math.max(2, W.P.length); if (!(W.cfg.loot ?? 1)) return; for (let i = 0; i < n; i++) { const c = W.pf.near(Math.floor(m + (hash(i, 1, s) - .5) * W.land.lake), Math.floor(m + (hash(i, 2, s) - .5) * W.land.lake), 0); if (c >= 0) W.chests.push({ i: W.chests.length, x: (c % W.N + .5) * C, y: (((c / W.N) | 0) + .5) * C, r: i % 2 ? 2 : 3, n: 120 }); } }

// ---------- Computergegner ----------
// Stauseetal: Hat der Gegner im Tal deutlich mehr stehen als man selbst, reißt ein Trupp die Mauer darüber ein. Nur mit gesehenen Gebäuden, nie statt der Verteidigung
export const inVale = (W, b) => (b.done && W.land.bed[W.pf.cell(b.cx, b.cy)] > 1 ? 1 : 0);
// Stauseetal: Ein Speicher im nächsten Tal, damit die Felder auf dem fruchtbaren Boden liegen. Nur wenn das Tal nah ist und dort kein Gegner steht
export function wanMill(X, place, n, open) {
  const { W, A, me, T } = X, w = W.wan; if (w.k !== 'dam' || w.st === 1 || w.st === 2 || open || n > 11 || X.threat || X.work.length < 14 || W.t < (A.vmT || 0)) return null; A.vmT = W.t + 200; for (const b of W.B) if (b.p === me && !b.dead && b.t === 'mill' && W.land.bed[W.pf.cell(b.cx, b.cy)] > 1) return null;
  const B = W.land.bed, N = W.N, hx = X.home.cx / C, hy = X.home.cy / C; let b = null, bd = Math.max(26, N * (X.work.length > 24 ? .38 : .24)); for (let c = 0; c < B.length; c++) { if (B[c] < 2 || !W.vis[me][c] || W.occ[c]) continue; const x = c % N, y = (c / N) | 0, d = dist(x, y, hx, hy); if (d >= bd) continue; let k = 0; for (const [i, j] of [[4, 0], [-4, 0], [0, 4], [0, -4]]) if (B[(y + j) * N + x + i] === B[c]) k++; if (k === 4) { bd = d; b = [x, y]; } }
  if (!b || W.B.some(q => !q.dead && q.p >= 0 && W.war(T, W.P[q.p].team) && dist(q.cx, q.cy, b[0] * C, b[1] * C) < 18 && W.vis[me][W.pf.cell(q.cx, q.cy)])) return null; return place(X, 'mill', b[0] * C, b[1] * C, 0, 5, 1);
}
export function wanAi(X, H) {
  if (isSky(X.W)) return skyAi(X, H);
  const { W, p, A, me, T } = X, w = W.wan; if (w?.h) return rAi(X, H); if (w?.k !== 'dam' || p.ai < 2) return; const { foesNear, strength } = H, D = A.dm;
  if (D) { const b = W.id.get(D.id), L = D.u.map(i => W.id.get(i)).filter(u => u && !u.in); D.u = L.map(u => u.id); if (!b || !L.length || w.st || (X.threat && X.threat.w > 3) || W.t - D.t > 1500) { A.dm = null; A.dmT = W.t + 1800; if (L.length) W.act(me, { c: 'move', u: D.u, x: X.front[0], y: X.front[1] }); return; } const F = foesNear(X, L[0].x, L[0].y, 12); if (F.length && strength(W, F) > strength(W, L) * 1.25) { A.dm = null; A.dmT = W.t + 1800; W.act(me, { c: 'move', u: D.u, x: X.front[0], y: X.front[1] }); return; } const I = L.filter(u => !u.o && !u.tgt); if (I.length) W.act(me, W.seen(me, b) ? { c: 'atk', u: I.map(u => u.id), t: b.id } : { c: 'move', u: I.map(u => u.id), x: b.cx, y: b.cy }); return; }
  if (w.st || X.threat || p.age < 1 || A.st !== 'home' || W.t < (A.dmT || 0)) return; A.dmT = W.t + 300; const v = W.vis[me], sum = {}; for (const b of W.B) { if (b.dead || b.p < 0 || !W.P[b.p]) continue; const z = W.land.bed[W.pf.cell(b.cx, b.cy)]; if (z < 2) continue; const mine = !W.war(T, W.P[b.p].team); if (!mine && !v[W.pf.cell(b.cx, b.cy)]) continue; sum[z] = (sum[z] || 0) + (mine ? -1.5 : 1); }
  let z = 0; for (const k in sum) if (sum[k] >= 3 && (!z || sum[k] > sum[z])) z = +k; if (!z) return; const b = W.id.get(w.d[z - 2]), busy = new Set([...A.sq, ...A.raid, ...(A.den?.u || []), ...(A.pl?.u || [])]), army = X.army.filter(u => !busy.has(u.id) && !u.in && W.regOf(u) === X.reg); if (!b || army.length < 14) return;
  const L = army.sort((a, c) => dist(a.x, a.y, b.cx, b.cy) - dist(c.x, c.y, b.cx, b.cy) || a.id - c.id).slice(0, Math.floor(army.length * .5)); A.dm = { id: b.id, u: L.map(u => u.id), t: W.t }; W.act(me, { c: 'move', u: A.dm.u, x: b.cx, y: b.cy });
}
