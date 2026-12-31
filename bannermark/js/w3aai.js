// Computer: benutzt die Eigenheiten der Völker 54–60 über dieselben Befehle wie ein Mensch. Aufruf in ai.js neben w1Ai. Haka, Beute, Aufprall, Gestüt und Baray laufen von selbst
import { UNITS, C } from './data.js'; import { dist } from './num.js'; import { FYRD } from './w3a.js';
const ids = L => L.map(u => u.id);
export function w3aAi(X, { strength }) { const { W, p } = X; if (!W.w3a || p.ai < 1) return; if (p.f === 58) fyrd(X, strength); if (p.f === 60) chart(X); }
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
