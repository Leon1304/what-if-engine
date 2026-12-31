// Computer: benutzt die Eigenheiten der Völker 45–49 über dieselben Befehle wie ein Mensch. Aufruf in ai.js neben w1Ai
import { UNITS, FACTIONS, BUILDINGS } from './data.js'; import { dist } from './num.js'; import { isW2A, ratBait, guarded, KLAU } from './w2a.js';
const can = (u, k, t) => UNITS[u.t].art?.[k] && !u.in && !(u.pau > t);
export function w2aAi(X, { foesNear }) {
  const { W, p, A, me } = X; if (!isW2A(p.f) || p.ai < 1 || W.t < (W.cfg.grace || 0) * 600) return; const t = W.t;
  // Rattenfänger: verderben das nächste Feld, das gerade jemand bestellt, wenn kein Feind auf dem Weg steht
  if (p.f === 45 && t >= (A.raT || 0)) { A.raT = t + 60; const L = X.army.filter(u => can(u, 'rats', t) && u.act !== 2 && u.o?.k !== 'w2a').slice(0, 2); for (const u of L) { let b = null, bd = A.st === 'attack' ? 55 : 80; for (const q of W.B) { if (!ratBait(q) || !W.foe(me, q.p) || q.rat > t || (q.t === 'farm' && !q.wk) || !W.seen(me, q)) continue; const d = dist(u.x, u.y, q.cx, q.cy); if (d < bd && foesNear(X, q.cx, q.cy, 10).filter(v => UNITS[v.t].atk && v.t !== 'worker').length < 3) { bd = d; b = q; } } if (b) { W.act(me, { c: 'w2a', k: 'ratten', u: [u.id], b: b.id }); break; } } }
  if (p.f !== 47) return;
  // Schattenmagier: Rauch, sobald eine Gruppe beschossen wird
  for (const u of X.army) if (can(u, 'smoke', t)) { let n = 0, hit = 0; W.near(u.x, u.y, 5, v => { if (v.p !== me || v.t === 'worker') return; n++; if (t - (v.ht ?? -99) < 15) hit++; }); if (n > 4 && hit > 1 && foesNear(X, u.x, u.y, 12).some(v => UNITS[v.t].rng)) W.act(me, { c: 'w2a', k: 'rauch', u: [u.id] }); }
  // Diebe: nachts (ohne Nacht jederzeit) in das nächste unbewachte Lager, zu dritt; am Morgen oder verletzt zurück
  const D = X.army.filter(u => UNITS[u.t].art?.steal && !u.in); if (!D.length || t < (A.klT || 0)) return; A.klT = t + 40; const busy = D.filter(u => u.o?.k === 'atk'), weak = busy.filter(u => u.hp < p.st[u.t].hp * .5 || (W.t - (u.ht ?? -99) < 20 && foesNear(X, u.x, u.y, 6).some(v => UNITS[v.t].atk && v.t !== 'worker'))); if (weak.length) W.act(me, { c: 'move', u: weak.map(u => u.id), x: X.front[0], y: X.front[1] });
  if (busy.length || X.threat || !(W.nacht || W.ewig) || A.st !== 'home') return; const F = D.filter(u => u.hp > p.st[u.t].hp * .8).slice(0, 3); if (F.length < 2) return; let b = null, bd = 1e9; for (const q of W.B) { if (q.dead || !q.done || !W.foe(me, q.p) || !(KLAU.at.includes(q.t) || BUILDINGS[q.t].drop) || q.t === 'harbor' || !W.seen(me, q) || !X.on(q.cx, q.cy + q.h) && !W.touches(F[0], [q.x, q.y, q.x + q.w - 1, q.y + q.h - 1])) continue; const o = W.P[q.p].dieb; if (o && t - o[0] < KLAU.per && o[1] >= KLAU.cap) continue; if (guarded(W, q, me)) continue; const d = dist(F[0].x, F[0].y, q.cx, q.cy) + (q.t === 'hall' ? 25 : 0); if (d < bd) { bd = d; b = q; } } if (b) W.act(me, { c: 'atk', u: F.map(u => u.id), t: b.id });
}
// Atlanter: Ihr Fußvolk erreicht jedes Ufer. Solange das Heer plant, gilt deshalb die ganze Karte als erreichbar
export const swimmer = X => !!X.W.w2s && !!FACTIONS[X.p.f].mod.swim;
export function wading(X, fn) { if (!swimmer(X)) return fn(X); const on = X.on; X.on = () => true; fn(X); X.on = on; }
export const here = (X, u) => X.W.regOf(u) === X.reg || X.W.swims(u);
