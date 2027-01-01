// KI: eine Belagerung zu Ende bringen. Wohin kommt das Heer überhaupt (zugang), geht es voran (zug), welche Baustelle ist verloren (tote). Läuft im Gleichschritt auf allen Rechnern.
// Anlass: Partien blieben offen, weil beide Heere minutenlang vor einem Bau standen, der in einer Lücke mitten im Wald lag, weil jeder Angriff nach sechs Minuten abbrach, auch kurz vor dem Sieg.
// Ausprobiert und verworfen: bei Übermacht gleich zur Halle statt zu Mühle und Mine. Das dauert länger (36 Duelle: 33 statt 25 min), weil der Gegner seine Wirtschaft behält und immer neue Leute nachschickt
import { C, UNITS, BUILDINGS, FACTIONS } from './data.js'; import { dist, clamp } from './num.js';
const FAR = 1e9, BREAK = { walls: 26, gates: 20, wallw: 9, gatew: 8 }, HOUSE = 7;      // so viele Schritte Umweg ist es wert, statt durch eine Steinmauer, ein Tor, eine Palisade, ein Haus zu gehen
const ebene = (W, p) => (W.w2s && FACTIONS[p.f].mod.swim ? W.pw : W.pf);      // Atlanter laufen auch durchs Wasser
export const main = t => t === 'hall' || t === 'castle' || t === 'work';      // solange so etwas steht, ist ein Volk nicht besiegt
// Wege des Heeres ab Zelle s, feindliche Gebäude lassen sich einreißen. D = Aufwand je Zelle (FAR = kommt nie hin), F = Zelle davor
export function zugang(W, p, s) {
  const N = W.N, pf = ebene(W, p), T = p.team, D = new Int32Array(N * N).fill(FAR), F = new Int32Array(N * N).fill(-1), B = Array.from({ length: 32 }, () => []), cost = new Map(); let left = 1; D[s] = 0; B[0].push(s);
  const at = c => { if (pf.pass(c, T)) return 1; const o = W.occ[c]; if (!o) return 0; let k = cost.get(o); if (k === undefined) { const b = W.id.get(o); k = b && b.k === 'b' && !b.dead && b.p >= 0 && W.foe(p.i, b.p) ? BREAK[b.t] || HOUSE : 0; cost.set(o, k); } return k; };
  for (let v = 0; left; v++) { const Q = B[v & 31]; for (let h = 0; h < Q.length; h++) { const c = Q[h]; left--; if (D[c] !== v) continue; const x = c % N; for (let d = 0; d < 4; d++) { const j = d === 0 ? (x ? c - 1 : -1) : d === 1 ? (x < N - 1 ? c + 1 : -1) : d === 2 ? c - N : c + N; if (j < 0 || j >= N * N || D[j] <= v + 1) continue; const k = at(j); if (k && D[j] > v + k) { D[j] = v + k; F[j] = c; B[(v + k) & 31].push(j); left++; } } } Q.length = 0; } return { D, F };
}
// Kommt das Heer neben (oder in) dieses Rechteck aus Zellen?
const beside = (W, D, x0, y0, x1, y1) => { const N = W.N; for (let y = Math.max(0, y0 - 1); y <= Math.min(N - 1, y1 + 1); y++) for (let x = Math.max(0, x0 - 1); x <= Math.min(N - 1, x1 + 1); x++) if (D[y * N + x] < FAR) return true; return false; };
// Von wo aus zählt: Mitte des Heeres, sonst die Haupthalle. Einmal je Nachdenken und Ausgangspunkt gerechnet
export function wege(X, from) { const { W, p } = X, c = ebene(W, p).near(Math.floor(from[0] / C), Math.floor(from[1] / C), p.team, 12); if (c < 0) return null; if (X.zg?.c !== c) X.zg = { c, ...zugang(W, p, c) }; return X.zg; }
export function hin(X, from, t) { const Z = wege(X, from); if (!Z) return true; const b = t.id && X.W.id.get(t.id), x = Math.floor(t.x / C), y = Math.floor(t.y / C); return b ? beside(X.W, Z.D, b.x, b.y, b.x + b.w - 1, b.y + b.h - 1) : beside(X.W, Z.D, x - 2, y - 2, x + 2, y + 2); }
// Erstes feindliches Gebäude, das auf dem besten Weg zum Ziel im Weg steht; null = freier Weg (oder gar keiner). X.vor = Platz sechs Schritte davor, dort sammelt sich das Heer: Ein Marschbefehl hinter eine geschlossene Mauer verfällt sofort, und alle bleiben stehen
export function sperre(X, from, t) {
  const { W, p } = X, Z = wege(X, from), N = W.N; if (!Z) return null; const b = W.id.get(t.id), R = b ? [b.x, b.y, b.x + b.w - 1, b.y + b.h - 1] : [Math.floor(t.x / C), Math.floor(t.y / C), Math.floor(t.x / C), Math.floor(t.y / C)]; let c = -1, cd = FAR;
  for (let y = Math.max(0, R[1] - 1); y <= Math.min(N - 1, R[3] + 1); y++) for (let x = Math.max(0, R[0] - 1); x <= Math.min(N - 1, R[2] + 1); x++) { const k = y * N + x; if (Z.D[k] < cd && !(b && W.occ[k] === b.id)) { cd = Z.D[k]; c = k; } }
  let w = null, k = 0; X.vor = null; for (let i = c; i >= 0; i = Z.F[i]) { if (!ebene(W, p).pass(i, p.team)) { w = W.id.get(W.occ[i]) || w; k = 0; } else if (w && ++k <= 6) X.vor = [(i % N + .5) * C, (((i / N) | 0) + .5) * C]; } return w;
}
// Geht es voran? Merkt sich Abschüsse und abgerissene Gebäude. Gibt zurück, wie lange schon nichts mehr passiert ist (Takte)
export function zug(X) { const { W, p, A } = X, n = p.sum.kill + p.sum.razed * 4; if (!A.zg || A.zg[0] !== n || A.zg[1] < A.at) A.zg = [n, W.t]; return W.t - A.zg[1]; }
// Baustellen, an denen anderthalb Minuten lang niemand weiterkommt (von Wald oder Häusern eingeschlossen), gibt sie auf. Sonst wartet sie für immer darauf und baut nie wieder ein Gebäude dieser Art
export function tote(X) {
  const { W, A, me } = X; if (X.threat || W.t < (A.ttT || 0)) return; A.ttT = W.t + 100; const old = A.tt || {}, now = A.tt = {};
  for (const b of X.found) { if (BUILDINGS[b.t].wall) continue; const k = old[b.id], v = Math.round(b.pr * 1e4); if (!k || k[0] !== v) now[b.id] = [v, W.t]; else if (W.t - k[1] < 900) now[b.id] = k; else W.act(me, { c: 'cancel', b: b.id }); }
}
// Kommt ein Siedler an diesen Bauplatz? Ringsum muss eine begehbare Zelle liegen, die nicht in einer kleinen abgeschlossenen Lücke steckt
export function offen(X, x, y, w, h) {
  const { W, p } = X, N = W.N, P = W.pf; X.hp ??= P.pocket(P.near(Math.floor(X.home.cx / C), Math.floor(X.home.cy / C), p.team), p.team);
  for (let j = Math.max(0, y - 1); j <= Math.min(N - 1, y + h); j++) for (let i = Math.max(0, x - 1); i <= Math.min(N - 1, x + w); i++) { if (i >= x && i < x + w && j >= y && j < y + h) continue; const c = j * N + i; if (!P.pass(c, p.team)) continue; const k = P.pocket(c, p.team); if (!k || k === X.hp) return true; } return false;
}
// Mitte der Spitze: Nachschub, der noch unterwegs ist, zieht den Schwerpunkt sonst irgendwo auf den halben Weg, wo niemand steht. Dann wirkt das Heer schwach und bricht den Angriff ab
export function spitze(army, t) {
  const L = army.map(u => [dist(u.x, u.y, t.x, t.y), u]).sort((a, b) => a[0] - b[0] || a[1].id - b[1].id), m = L[Math.floor(L.length * .35)][1]; let x = 0, y = 0, n = 0; for (const u of army) if (dist(u.x, u.y, m.x, m.y) < 18) { x += u.x; y += u.y; n++; } return [x / n, y / n];
}
// Übermacht vor der Halle oder Burg: Wer gerade an Haus oder Mauer herumhackt oder nichts vor sich hat, geht geradewegs darauf los. Schützen decken sie weiter, gegen Mauerwerk richten sie nichts aus. A.bel = bis wann Belagerungsgerät gefragt ist
export function nieder(X, army, c) {
  const { W, A, me } = X, b = W.id.get(A.tgt.id); if (!b || !main(b.t)) return; A.bel = W.t + 1200; if (dist(...c, b.cx, b.cy) > 45 || sperre(X, c, A.tgt)) return;
  const L = army.filter(u => { const d = UNITS[u.t]; if (u.on || d.heal || !d.atk || (d.rng && !d.tags.includes('siege')) || dist(u.x, u.y, b.cx, b.cy) > 45 || (u.o && u.o.k !== 'amove')) return false; const e = u.tgt && W.id.get(u.tgt); return !e || (e.k === 'b' && e.id !== b.id); }); if (L.length) W.act(me, { c: 'atk', u: L.map(u => u.id), t: b.id });
}
// Stehen beim Ziel Türme, Burg oder Geschützturm? Gegen die hilft Übermacht an Truppen nichts, wenn die Leute einzeln ankommen
const turm = ({ W, me }, t) => W.B.some(b => !b.dead && b.done && b.p >= 0 && (b.t === 'tower' || b.t === 'gtower' || b.t === 'castle') && W.foe(me, b.p) && W.seen(me, b) && dist(b.cx, b.cy, t.x, t.y) < 30);
// Das Heer zieht sich auf langen Wegen auseinander, dann stirbt einer nach dem anderen vor der Burg. Ist die Spitze zu dünn, sammelt es sich dort, wo die Mitte der Kolonne gerade ist, und rückt erst gemeinsam weiter. A.sm = [x, y, bis wann], A.smT = frühestens wieder. true = sammelt gerade
export function sammeln(X, army, c, own, foe, strength) {
  const { W, A, me } = X, t = A.tgt; if (t.mark) { A.sm = null; return false; } const go = army.filter(u => !u.on && dist(u.x, u.y, ...X.front) > 16), at = (L, k, x, y) => { if (L.length) W.act(me, { c: k, u: L.map(u => u.id), x, y }); };
  if (A.sm && A.sm[2] < A.at) A.sm = null;
  if (A.sm) {
    const [x, y, T] = A.sm; if (W.t > T || go.length < 10 || go.filter(u => dist(u.x, u.y, x, y) < 14).length > go.length * .7) { A.sm = null; A.smT = W.t + 900; at(go, 'amove', t.x, t.y); return false; }
    at(go.filter(u => dist(u.x, u.y, x, y) > 9 && !(u.o && u.o.x != null && dist(u.o.x, u.o.y, x, y) < 9)), 'amove', x, y); return true;
  }
  if (go.length < 14 || W.t < (A.smT || 0) || dist(...c, t.x, t.y) > 60) return false; const all = strength(W, go); if (own > all * .55 || all < foe || (own > foe * 2.5 && !turm(X, t))) return false;
  const L = go.map(u => [dist(u.x, u.y, t.x, t.y), u]).sort((a, b) => a[0] - b[0] || a[1].id - b[1].id), m = L[L.length >> 1]; if (m[0] < 24) return false; A.sm = [m[1].x, m[1].y, W.t + 450]; at(L.filter(q => q[0] < m[0] - 8).map(q => q[1]), 'move', m[1].x, m[1].y); at(L.filter(q => q[0] >= m[0] - 8).map(q => q[1]), 'amove', m[1].x, m[1].y); return true;
}
// Die freie Zelle, die der Zielmitte am nächsten liegt, kann eine zugebaute Lücke zwischen Häusern sein. Dorthin führt kein Weg, der Marschbefehl verfällt sofort, und das Heer stand bis zu vier Minuten lang davor.
// Steht mehr als die halbe Schar so fest, geht sie statt zur Mitte an die Stelle neben dem Gebäude, die wirklich zu erreichen ist
export function luecke(X, idle, c) {
  const { W, p, A, me } = X, b = W.id.get(A.tgt.id); if (!b || idle.length < 6 || idle.filter(u => !u.o && W.t - (u.jam ?? -999) < 30).length <= idle.length * .5) return false; const P = ebene(W, p), N = W.N, s = P.near(Math.floor(c[0] / C), Math.floor(c[1] / C), p.team, 12); if (s < 0) return false;
  const l = P.find(s, [b.x, b.y, b.x + b.w - 1, b.y + b.h - 1], p.team, 1, 14000); if (l.part) return false; W.act(me, { c: 'amove', u: idle.map(u => u.id), x: (l.end % N + .5) * C, y: (((l.end / N) | 0) + .5) * C }); return true;
}
