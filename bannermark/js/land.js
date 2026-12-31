// Regeln der vier besonderen Karten (M.land aus maps_b.js): fruchtbarer Boden, Kaiserstraße, Schreine, Lavabetten. Ohne DOM, bitgenau wie sim.js. Alle anderen Karten haben kein W.land, dort läuft nichts davon.
// Lavabetten: Alle Betten eines Rings brechen gemeinsam aus, nach festem Plan aus der Kartennummer (hash, kein rnd). Laufende Ausbrüche stehen als Ereignis { k: 'lava', ring, t0, t1 } in W.E.cur, werden also mitgespeichert.
// Ablauf: Warnung (LAND.warn Sekunden) → in den letzten LAND.clear Sekunden darf niemand mehr hinein und wer darin steht, läuft von selbst hinaus → Ausbruch: Wer noch darin steckt, wird verletzt, stirbt daran aber nie → Kruste, wieder frei.
// W.shut = 1 auf gerade gesperrten Bettzellen. Bauen lässt sich in Betten nie, Vorkommen gibt es dort nicht. Der Generator stellt sicher, dass auch bei allen Ausbrüchen alles erreichbar bleibt.
import { C, LAND } from './data.js'; import { hash } from './num.js'; import { stadtCheck } from './stadt.js'; import { wanStart, wanCheck, wanSoil } from './wandel.js'; import { isSky, skyCheck, skyPace } from './himmel.js';
const HZ = 10;
export function landInit(W) { const L = W.land = W.M.land || null; if (!L) return; W.pf.wide = 1; if (L.fast) { W.pf.fast = L.fast; W.pf.cheap = 1 / LAND.road; } if (L.bed) W.shut = new Uint8Array(W.N * W.N); if (L.wan && L.bed) wanStart(W); }
// Nach dem Laden: Sperren aus den laufenden Ausbrüchen wiederherstellen (vor W._regions())
export function landLoad(W, t) { if (W.shut && !W.land.wan) apply(W, true, t); }
// Fürs Anzeigen: das Bett eines Ausbruchs, das der Haupthalle von Volk p am nächsten liegt
export function nearBed(W, ring, p) { const L = W.land, h = W.B.find(b => b.p === p && !b.dead && b.t === 'hall') || W.B.find(b => b.p === p && !b.dead) || W.U.find(u => u.p === p && !u.dead); let o = null, bd = 1e9; for (const i of L.rings[ring]) { const x = L.beds[i][0] * C, y = L.beds[i][1] * C, d = h ? (x - (h.cx ?? h.x)) ** 2 + (y - (h.cy ?? h.y)) ** 2 : 0; if (d < bd) { bd = d; o = [x, y]; } } return o; }
export const bedAt = (W, c) => !!W.land?.bed?.[c];
// Tempo auf der Zelle unter (x, y)
export const pace = (W, x, y, p) => (isSky(W) ? skyPace(W, x, y, p) : W.land?.fast?.[W.pf.cell(x, y)] ? LAND.road : 1);
// Baugrund: Grund, warum es nicht geht, oder null. Auf der Straße dürfen nur Mauern, Tore und Fallen stehen
export const landCheck = (W, d, c) => (W.land.city ? stadtCheck(W, d, c) : W.land.sky ? skyCheck(W, d, c) : W.land.wan ? wanCheck(W, c) : W.land.bed?.[c] ? 'lava' : W.land.fast?.[c] && !d.wall && !d.gate && !d.trap && !d.spiky ? 'paved' : null);
// Ertrag eines Feldes durch den Boden: Faktor (1 = gewöhnlich)
export function soil(W, x, y, w, h) { const S = W.land?.soil; if (!S) return 1; let n = 0; for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) n += S[j * W.N + i] || 0; const [lo, hi] = LAND.soil[W.land.k]; return (lo + (hi - lo) * n / (w * h)) * (W.land.wan ? wanSoil(W, x, y, w, h) : 1); }
const isShut = (e, t) => t >= e.t0 - LAND.clear * HZ && t < e.t1;
function apply(W, load, t = W.t) {
  const B = W.land.bed, S = W.shut, on = new Set(); for (const e of W.E.cur) if (e.k === 'lava' && isShut(e, t)) for (const i of W.land.rings[e.ring]) on.add(i + 1); let ch = false; for (let c = 0; c < B.length; c++) { if (!B[c]) continue; const v = on.has(B[c]) ? 1 : 0; if (S[c] === v) continue; S[c] = v; W.pf.block[c] = v; ch = true; }
  if (!ch || load) return; W.pf.ver++; W._regions(); if (on.size) for (const g of W.G.values()) if (g.cx != null && S[W.pf.cell(g.cx, g.cy)]) { const c = W.pf.near(Math.floor(g.cx / C), Math.floor(g.cy / C), W.team(g.p)); if (c >= 0) { g.cx = (c % W.N + .5) * C; g.cy = (((c / W.N) | 0) + .5) * C; g.P = null; } }
}
// Welcher Ring bricht beim k-ten Mal aus? Nie zweimal derselbe hintereinander, wenn es mehrere gibt
export function ringAt(W, k) { const n = W.land.rings.length, s = W.cfg.seed | 0; let r = -1; for (let i = 0; i <= k; i++) { const q = Math.floor(hash(i, 7, s) * (r < 0 || n < 2 ? n : n - 1)); r = r >= 0 && n > 1 && q >= r ? q + 1 : q; } return r; }
export function landTick(W) {
  const L = W.land; if (!L) return;
  if (W.shut && L.rings.length) {
    const T = W.t - LAND.first * HZ, P = LAND.every * HZ; if (T >= 0 && T % P === 0) { const ring = ringAt(W, T / P), b = L.beds[L.rings[ring][0]], e = { k: 'lava', ring, x: b[0] * C, y: b[1] * C, t0: W.t + LAND.warn * HZ, t1: W.t + (LAND.warn + LAND.last) * HZ, st: 0 }; W.E.cur.push(e); W.ev.push(['event', 'lava', 0, e.x, e.y, -1, LAND.warn]); }
    if (W.t % 5 === 0) { apply(W); for (const e of W.E.cur) if (e.k === 'lava' && W.t >= e.t0 && W.t < e.t1 && (W.t - e.t0) % HZ === 0) burn(W, W.t === e.t0 ? LAND.burn : LAND.singe); }
  }
  if (L.shr.length && W.t % HZ === 0) for (const [x, y] of L.shr) W.near(x * C, y * C, LAND.shrine[0], u => { if (u.dead || u.in || u.p === 'w' || W.ship(u)) return; const m = W.P[u.p].st[u.t].hp; if (u.hp < m && W.t - (u.ht || -999) > LAND.shrine[2] * HZ) u.hp = Math.min(m, u.hp + LAND.shrine[1]); });
}
// Verletzt anteilig, tötet aber nie
function burn(W, k) { for (const u of W.U) { if (u.dead || u.in || u.air || W.ship(u) || !W.shut[W.pf.cell(u.x, u.y)]) continue; const d = Math.min(u.hp - 1, W.P[u.p].st[u.t].hp * k); if (d > 0) W._harm(u, d); } }
