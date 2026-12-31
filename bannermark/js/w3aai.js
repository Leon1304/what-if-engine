// Computer: benutzt die Eigenheiten der Völker 54–60 über dieselben Befehle wie ein Mensch. Aufruf in ai.js neben w1Ai. Haka, Beute und Aufprall laufen von selbst
import { UNITS, C } from './data.js'; import { dist } from './num.js'; import { FYRD } from './w3a.js';
const ids = L => L.map(u => u.id);
export function w3aAi(X, { place, strength }) { const { W, p } = X; if (!W.w3a || p.ai < 1) return; if (p.f === 54 || p.f === 56) rural(X, place); if (p.f === 58) fyrd(X, strength); if (p.f === 60) chart(X); }
// Haka-Führer und Königsthegn stärken das ganze Heer: Fehlt einer, bestellt das eigene Gebäude vor den Kasernen
export function leadFirst(X, B) { const { W, p, army } = X, k = p.f === 59 ? 'sp59b' : p.f === 58 ? 'sp58b' : ''; if (k && p.age >= UNITS[k].age && army.length > (p.f === 59 ? 4 : 7) && army.filter(u => u.t === k).length < (p.f === 59 || W.t % 400 < 200 ? 2 : 1)) B.sort((a, b) => (b.t === 'uniq' ? 1 : 0) - (a.t === 'uniq' ? 1 : 0)); }
// Fyrd: Reicht das Heer daheim nicht, greifen die nächsten Siedler zum Speer, höchstens gut die Hälfte. Acht Sekunden nach dem letzten Feind gehen sie zurück aufs Feld
function fyrd(X, strength) {
  const { W, p, A, me, home } = X, t = W.t, F = X.foot; A.fyL = (A.fyL || []).filter(i => W.id.get(i)?.t === 'sp58a'); if (F && dist(F.x, F.y, home.cx, home.cy) < 38) A.fyT = t;
  if (A.fyL.length && t - (A.fyT || 0) > 80) { const L = A.fyL.map(i => W.id.get(i)).filter(u => !u.in && !u.on && !(u.lvy > t)); if (L.length && W.act(me, { c: 'w3a', k: 'feld', u: ids(L) }).ok) A.fyR = (A.fyR || 0) + L.length; return; }
  if (!F || A.fyT !== t || p.bell || p.age < FYRD.age || t < (A.fyN || 0) || F.w < 2.5) return; const near = X.army.filter(u => !u.in && dist(u.x, u.y, F.x, F.y) < 40), lack = F.w * 1.15 - strength(W, near); if (lack <= 0) return; A.fyN = t + 50;
  const one = Math.max(.35, strength(W, [{ t: 'sp58a', p: me, hp: p.st.sp58a.hp }]) || .6), L = X.work.filter(u => !u.in && !(u.lvy > t) && u.hp > p.st.worker.hp * .6 && dist(u.x, u.y, F.x, F.y) < 34).sort((a, b) => dist(a.x, a.y, F.x, F.y) - dist(b.x, b.y, F.x, F.y) || a.id - b.id), n = Math.min(Math.ceil(lack / one), Math.floor((X.work.length + A.fyL.length) * .55) - A.fyL.length, Math.floor(p.res[1] / UNITS.sp58a.art.fyrd)); if (n < 2 || L.length < 2) return;
  const S = ids(L.slice(0, n)); if (!W.act(me, { c: 'w3a', k: 'speere', u: S }).ok) return; A.fyL.push(...S); A.fyC = (A.fyC || 0) + S.length; W.act(me, { c: 'amove', u: S, x: F.x, y: F.y });
}
// Karte zeichnen: vor dem Angriff das Ziel, sonst das nächste bekannte feindliche Dorf, und kennt er keines, die Gegend gegenüber
function chart(X) {
  const { W, A, me, home } = X, t = W.t; if (t < (A.kaT || 0) || t < 600) return; A.kaT = t + 30; const u = X.army.find(u => UNITS[u.t].art?.karte && !u.in && !(u.kar > t)); if (!u) return; const m = W.N * C; let g = null;
  if (A.st === 'attack' && A.tgt) { if (dist(A.tgt.x, A.tgt.y, u.x, u.y) > 14) g = [A.tgt.x, A.tgt.y]; } else { let bd = 1e9; for (const k in A.known) { const [n, x, y, o] = A.known[k]; if (n !== 'hall' || !W.P[o].alive || !W.foe(me, o)) continue; const d = dist(x, y, home.cx, home.cy); if (d < bd) { bd = d; g = [x, y]; } } if (!g) g = [m - home.cx, m - home.cy]; }
  if (g && W.act(me, { c: 'w3a', k: 'karte', u: [u.id], x: g[0], y: g[1] }).ok) A.kaT = t + (A.st === 'attack' ? 450 : 1200);
}
// Khmer legen Felder rings um das Baray an, statt auf das Ende der Beeren zu warten. Ungarn setzen ihre Weiden neben das Gestüt
function rural(X, place) {
  const { W, p, A, me, by, home } = X, t = W.t, b = by.uniq?.find(b => b.done); if (!b || X.threat || t < (A.ruT || 0) || X.work.length < 20) return; A.ruT = t + 80; const k = p.f === 54 ? 'farm' : 'pasture', c = W.cost(p, 'b', k), n = (by[k] || []).filter(f => p.f !== 54 || f.ba).length, r = (p.f === 54 ? 13 : 17), most = p.f === 54 ? Math.min(8, X.work.length / 4 | 0) : Math.min(4, X.work.length / 11 | 0); if (n >= most || (by[k] || []).some(f => !f.done) || p.res[1] < c[1] + 50) return;
  const at = p.f === 54 ? place(X, k, home.cx, home.cy, 2, 10, 0, (x, y) => (dist((x + 1) * C, (y + 1) * C, b.cx, b.cy) < r ? -60 : 0)) : place(X, k, b.cx, b.cy, 1, 5, 1); if (!at || p.f === 54 && dist((at[0] + 1) * C, (at[1] + 1) * C, b.cx, b.cy) >= r) return; const u = X.work.filter(u => !u.in && u.o?.k !== 'build' && u.o?.k !== 'farm' && u.o?.k !== 'herd' && !u.cn).sort((a, c) => (a.o ? 1 : 0) - (c.o ? 1 : 0) || dist(a.x, a.y, b.cx, b.cy) - dist(c.x, c.y, b.cx, b.cy) || a.id - c.id).slice(0, k === 'farm' ? 1 : 3); if (u.length) W.act(me, { c: 'build', t: k, x: at[0], y: at[1], u: ids(u) });
}
