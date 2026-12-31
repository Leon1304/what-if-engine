// Computer: benutzt die Eigenheiten der Völker 37–44 über dieselben Befehle wie ein Mensch. Aufruf in ai.js neben mercAi
import { UNITS, FACTIONS, C } from './data.js'; import { dist, clamp } from './num.js'; import { FLUT, trapsOf, trapWhy, isW1 } from './w1.js';
const ids = L => L.map(u => u.id);
export function w1Ai(X, { place, foesNear, strength }) {
  const { W, p, A, me } = X; if (!isW1(p.f)) return; const q = FACTIONS[p.f].uniq, U = X.by.uniq || [];
  // Schleuse: fluten, sobald ein Haufen Feinde nah genug ist, dass das Wasser ihn noch erwischt
  if (q.sluice && p.ai > 0) for (const b of U) { if (!b.done || b.ft != null) continue; const F = foesNear(X, b.cx, b.cy, FLUT.r + 5).filter(u => UNITS[u.t].atk && u.t !== 'worker' && u.t !== 'scout' && !W.ship(u)); if (F.length > 3 && strength(W, F) > 5) W.act(me, { c: 'w1', k: 'flut', b: b.id }); }
  // Fallensteller: im Frieden Gruben auf den Anmarschweg, sonst rund um den Sammelpunkt
  if (p.f === 44 && p.ai > 0 && !X.threat && W.t >= (A.w1T || 0) && p.res[1] > 60) { const L = X.army.filter(u => UNITS[u.t].art?.trapper && !u.in && (!u.o || u.o.k === 'falle' || u.o.k === 'amove') && u.act !== 2 && dist(u.x, u.y, X.home.cx, X.home.cy) < 45), n = trapsOf(W, me); A.w1T = W.t + 60; if (L.length && n < Math.min(10, 3 + p.ai * 2)) { const w = A.way?.length ? A.way[(n * 7 + (W.t / 60 | 0)) % A.way.length][0] : null, x = w != null ? (w % W.N + .5) * C : X.front[0] + (n % 5 - 2) * 1.5, y = w != null ? (((w / W.N) | 0) + .5) * C : X.front[1] + ((n / 5 | 0) - .5) * 1.5; for (const [i, j] of [[0, 0], [1.4, 0], [-1.4, 0], [0, 1.4], [0, -1.4]]) if (!trapWhy(W, me, x + i, y + j) && dist(x + i, y + j, X.home.cx, X.home.cy) < 50 && W.act(me, { c: 'w1', k: 'falle', u: ids(L), x: x + i, y: y + j }).ok) break; } }
  // Großzelt: zieht mit dem Heer. Ist das Ziel weit weg, wird es abgebaut und auf halbem Weg wieder aufgeschlagen, höchstens alle vier Minuten
  if (FACTIONS[p.f].mod.tent && p.ai > 1) {
    const z = W.U.find(u => u.p === me && u.t === 'zelt' && !u.dead); if (z) { if (z.o?.k === 'pitch') return; const t = A.st === 'attack' && A.tgt && X.army.length > 11 && !X.threat && X.on(A.tgt.x, A.tgt.y) ? A.tgt : null, m = W.N * C, k = t ? .55 : 0, x = clamp(X.home.cx + ((t?.x ?? 0) - X.home.cx) * k, 6, m - 6), y = clamp(X.home.cy + ((t?.y ?? 0) - X.home.cy) * k, 6, m - 6), s = place(X, 'uniq', t ? x : X.front[0], t ? y : X.front[1], 0, 12, 1) || place(X, 'uniq', X.home.cx, X.home.cy, 3, 16, 1); if (s) W.act(me, { c: 'pitch', u: z.id, x: s[0], y: s[1], r: 0 }); A.ztT = W.t + 2400; return; }
    if (A.st === 'attack' && A.tgt && !X.threat && W.t >= (A.ztT || 0) && X.army.length > 17 && !p.pack) { const b = U.find(b => b.done && !b.fi && !b.q.length && dist(b.cx, b.cy, A.tgt.x, A.tgt.y) > 55 && dist(b.cx, b.cy, X.home.cx, X.home.cy) < 40); if (b && !foesNear(X, b.cx, b.cy, 22).length && X.on(A.tgt.x, A.tgt.y)) { A.ztT = W.t + 2400; W.act(me, { c: 'w1', k: 'zelt', b: b.id }); } }
  }
}
