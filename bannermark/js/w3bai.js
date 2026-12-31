// Computer: benutzt die Eigenheiten der Völker 61–67 über dieselben Befehle wie ein Mensch. Aufruf in ai.js neben w3aAi. Scheinflucht, Veteranen, Ziegelmeister auf der Baustelle und alle Umkreise laufen von selbst
import { UNITS, C } from './data.js'; import { dist } from './num.js'; import { KANU, landing, siedWhy, colony, colonies } from './w3b.js';
const ids = L => L.map(u => u.id);
export function w3bAi(X) { const { W, p } = X; if (!W.w3b || p.ai < 1) return; if (p.f === 62) portage(X); if (p.f === 67) canoes(X); }
// Unterstützer mit großem Umkreis zuerst bestellen, sobald ein Heer da ist
export function guideFirst(X, B) { const { W, p, army } = X, k = { 63: 'sp63b', 66: 'sp66b' }[p.f]; if (k && p.age >= UNITS[k].age && army.length > 9 && army.filter(u => u.t === k).length < 1) B.sort((a, b) => (b.t === 'uniq' ? 1 : 0) - (a.t === 'uniq' ? 1 : 0)); }
// Wolok: Liegen Kriegsschiffe untätig in einem Gewässer ohne Feind, zieht er sie dorthin, wo ein bekanntes feindliches Gebäude am Ufer steht
function portage(X) {
  const { W, A, me, by } = X, t = W.t; if (t < (A.woT || 1200) || X.threat) return; A.woT = t + 300; if (!(by.uniq || []).some(b => b.done)) return; const L = X.fleet.filter(u => !u.o && !u.shl && u.hp > W.P[me].st[u.t].hp * .6); if (L.length < 2) return; const N = W.N, r0 = W.regOf(L[0]); let g = null, bd = 1e9;
  for (const k in A.known) { const [, x, y, o] = A.known[k]; if (!W.P[o]?.alive || !W.foe(me, o)) continue; const cx = Math.floor(x / C), cy = Math.floor(y / C), d = dist(x, y, L[0].x, L[0].y); if (d >= bd) continue; let near = 0, far = null; for (let j = -7; j <= 7; j++) for (let i = -7; i <= 7; i++) { const a = cx + i, b = cy + j; if (a < 0 || b < 0 || a >= N || b >= N) continue; const r = W.sreg[b * N + a]; if (r === r0) near = 1; else if (r && !far) far = [(a + .5) * C, (b + .5) * C]; } if (far && !near) { bd = d; g = far; } }
  const G = L.filter(u => W.regOf(u) === r0).slice(0, 6); if (g && W.act(me, { c: 'w3b', k: 'schlepp', u: ids(G), x: g[0], y: g[1] }).ok) { A.woN = (A.woN || 0) + G.length; A.woT = t + 1800; W.act(me, { c: 'amove', u: ids(G), x: g[0], y: g[1], q: 1 }); }
}
// Doppelrumpfkanus: Krieger an Bord ausbilden, solange Plätze und Vorräte reichen, und an fernen Vorkommen eine zweite Siedlung gründen
function canoes(X) {
  const { W, p, A, me, home } = X, t = W.t; if (t < (A.kaN || 0) || !(X.by.uniq || []).some(b => b.done)) return; A.kaN = t + 60; const L = X.fleet.filter(u => u.t === 'war' && !u.shl); if (!L.length) return;
  if (!X.threat && t > (A.siT || 3600) && !W.U.some(u => u.p === me && !u.dead && u.o?.k === 'sied') && p.age > 0 && W.can(p, colony(W, p).map((v, i) => v + [60, 60, 0, 0][i])) && colonies(W, me) < Math.min(2, KANU.max)) {
    A.siT = t + 600; const N = W.N, u = L.find(u => !u.o) || L[0], r = W.regOf(u), S = []; for (let c = (t / 60 | 0) % 3; c < N * N; c += 3) if (W.res[c] && W.res[c] !== 5 && W.res[c] !== 6 && W.vis[me][c]) { const x = c % N, y = (c / N) | 0, d = dist(x * C, y * C, home.cx, home.cy); if (d > 34 && !W.B.some(b => b.p >= 0 && !b.dead && dist(b.cx, b.cy, x * C, y * C) < 22)) S.push([d, x, y]); }
    S.sort((a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2]); if (r) out: for (let i = 0; i < S.length; i += Math.max(1, Math.floor(S.length / 12))) { const [, cx, cy] = S[i]; for (const [a, b] of [[-6, -2], [3, -2], [-2, 3], [-2, -6], [-7, 2], [4, 3]]) { const x = cx + a, y = cy + b; const z = siedWhy(W, me, x, y) ? -1 : landing(W, u, x, y); if (z < 0) continue; if (W.sea.flow(z, W.pt(u), W.t)[W.sea.cell(u.x, u.y)] >= 1e9) break;      // Fahrwasser versperrt
      if (W.act(me, { c: 'w3b', k: 'siedeln', u: [u.id], x, y }).ok) { A.siN = (A.siN || 0) + 1; A.siT = t + 900; } break out; } }
  }
  if (p.res[0] > 320 && p.res[1] > 260 && p.pop < p.cap - 6) { const F = L.filter(u => !u.knu && !u.knw && u.o?.k !== 'sied').slice(0, 2); if (F.length && W.act(me, { c: 'w3b', k: 'ausb', u: ids(F) }).ok) A.kaC = (A.kaC || 0) + 1; }
}
