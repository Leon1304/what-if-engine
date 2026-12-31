// KI zu flug.js: feindliche Flieger erkennen und abwehren, eigene sinnvoll einsetzen. Kennt wie ai.js nur, was ihr Team gesehen hat. Läuft in allen Stufen, „Leicht“ setzt eigene Flieger nur zur Verteidigung ein.
// Merkt sich in p.ad: sky = Takt, zu dem zuletzt feindliche Flieger gesehen wurden, skn = wie viele · fl = { st 'home' | 'hit', x, y, at, no: { Ziel: bis } }, bk = Flieger auf dem Weg zur Erholung
import { C, UNITS, BUILDINGS } from './data.js'; import { dist } from './num.js'; import { kit } from './nation.js'; import { aa, nest, able } from './flug.js'; import { wind } from './sonder.js';
const MEMO = 3000, dmg = d => aa(d) * (d.atk || 0) / (d.cd || 2);
// Wie dringend braucht dieses Volk Luftabwehr (0 bis 1)?
export const alarm = X => { const A = X.A; return A.sky == null || X.W.t - A.sky > MEMO ? 0 : Math.min(1, .35 + A.skn * .15); };
// Ausbildung: Schützen und Speerschleudern, wenn der Feind fliegt; je mehr davon schon stehen, desto weniger
export function boost(X, k, s, have) { const a = alarm(X); if (!a) return s; const q = aa(kit(k, X.p.f)); if (q < 1) return s * (1 - a * .4); if (q < 2) return s * (1 + a * 1.3); return s + a * 1.6 / (1 + (have[k] || 0) * .8); }
export const towers = X => (alarm(X) ? 1 + Math.min(3, X.A.skn >> 1) : 0);
export function spotSky(X) { const { W, A, me, T } = X; let n = 0; for (const u of W.AU) if (!u.dead && !u.in && W.war(T, W.P[u.p].team) && W.vis[me][W.pf.cell(u.x, u.y)] === 2) n++; if (n) { A.skn = W.t - (A.sky ?? -1e9) > MEMO ? n : Math.max(n, A.skn || 0); A.sky = W.t; } }
// Gefahr aus der Luftabwehr um (x, y): bekannte Türme und gesehene Schützen, Schaden je Sekunde
function danger(X, x, y, r = 13) { const { W, A } = X; let s = 0; for (const k in A.known) { const [t, bx, by, p] = A.known[k], B = BUILDINGS[t], d = dist(x, y, bx, by); if (B.arrows && d < (B.rng || 9) + 4) s += (B.arrows || 1) * (B.atk || 8) * aa(B) / (B.cd || 2); if (B.train && t !== 'stable' && d < 9 && p >= 0) s += 3; } for (const k in A.foes) { const f = A.foes[k]; if (W.t - f[3] > 500 || f[4] === 'w' && dist(x, y, f[1], f[2]) > 9) continue; if (dist(x, y, f[1], f[2]) < r) s += dmg(kit(f[0], W.P[f[4]]?.f)); } return s; }
export function flugAi(X) {
  const { W, p, A, me, T, home } = X; spotSky(X); defend(X); const L = (X.air || []).filter(u => !u.in); if (!L.length) return;
  const F = A.fl ||= { st: 'home', at: 0, no: {} }, bk = new Set((A.bk || []).filter(i => W.id.has(i))), cy = home.cy, ids = a => a.map(u => u.id), frac = u => u.hp / p.st[u.t].hp, send = (c, a, x, y, m) => { if (a.length) W.act(me, { c, u: ids(a), x, y, ...m }); };
  // Angeschlagene fliegen nach Hause und kommen erst erholt wieder
  for (const u of L) { if (bk.has(u.id)) { if (frac(u) > .9) bk.delete(u.id); } else if (frac(u) < (p.ai > 1 ? .5 : .35)) bk.add(u.id); if (bk.has(u.id)) { const h = nest(W, u); if (h && u.o?.k !== 'move' && dist(u.x, u.y, h.cx, h.cy) > 8) send('move', [u], h.cx, h.cy + 4); } } A.bk = [...bk];
  const fit = L.filter(u => !bk.has(u.id)), eye = fit.filter(u => !UNITS[u.t].atk), war = fit.filter(u => UNITS[u.t].atk); if (eye.length && p.ai > 0) { const o = eye.filter(u => !u.o); if (o.length && W.t % 600 < 60) W.act(me, { c: 'roam', u: ids(o) }); } if (!war.length) { F.st = 'home'; return; }
  let cx = 0, cz = 0, hp = 0; for (const u of war) { cx += u.x / war.length; cz += u.y / war.length; hp += u.hp; } const bear = hp / 11, rough = (W.rain || wind(W) < 1) && war.some(u => (UNITS[u.t].air.wind || 0) > .5);
  // Verteidigen geht vor
  if (X.threat && dist(X.threat.x, X.threat.y, home.cx, home.cy) < 45 && danger(X, X.threat.x, X.threat.y) < bear * 1.6) { F.st = 'home'; const o = war.filter(u => !u.o || u.o.k === 'move' || (u.o.k === 'amove' && dist(u.o.x, u.o.y, X.threat.x, X.threat.y) > 9)); send('amove', o, X.threat.x, X.threat.y); return; }
  if (F.st === 'hit') { const d = danger(X, cx, cz); if (d > bear || rough) { F.no[F.k] = W.t + 1500; F.st = 'home'; F.at = W.t; send('move', war, home.cx, cy + 5); return; } if (W.t - F.at > 1100 || (W.t - F.at > 80 && war.every(u => !u.o) && dist(cx, cz, F.x, F.y) < 14 && !prize(X, F.x, F.y))) { F.no[F.k] = W.t + 500; F.st = 'home'; F.at = W.t - 250; } else send('amove', war.filter(u => !u.o), F.x, F.y); if (F.st === 'hit') return; }
  const far = war.filter(u => !u.o && dist(u.x, u.y, home.cx, cy) > 18); send('move', far, home.cx, cy + 6);
  const mass = war.reduce((n, u) => n + UNITS[u.t].pop, 0); if (p.ai < 1 || rough || mass < [99, 8, 6, 6, 5][p.ai] || W.t < (W.cfg.grace || 0) * 600 + 1200 || W.t - F.at < [0, 900, 600, 400, 300][p.ai] || war.some(u => frac(u) < .7 && UNITS[u.t].pop > 3)) return;
  const g = target(X, cx, cz, bear, F); if (!g) return; F.st = 'hit'; F.at = W.t; F.k = g.k; F.x = g.x; F.y = g.y; const D = dist(cx, cz, g.x, g.y) || 1, q = Math.max(0, D - 12) / D; W.act(me, { c: 'move', u: ids(war), x: cx + (g.x - cx) * q, y: cz + (g.y - cz) * q }); W.act(me, { c: 'amove', u: ids(war), x: g.x, y: g.y, q: 1 });
}
const prize = (X, x, y) => { for (const k in X.A.known) { const q = X.A.known[k]; if (!BUILDINGS[q[0]].wall && dist(x, y, q[1], q[2]) < 10) return true; } return false; };
// Lohnendes Ziel mit wenig Abwehr, auch auf dem Weg dorthin: Bauten und Siedler vor Truppen
export function target(X, x, y, bear, F) {
  const { W, A, T } = X; let b = null, bs = 1e9; for (const k in F.no) if (F.no[k] < W.t) delete F.no[k];
  const L = []; for (const k in A.known) { const [t, bx, by, p] = A.known[k], B = BUILDINGS[t]; if (F.no[k] || B.wall || B.flat || B.trap || p < 0 || !W.war(T, W.P[p].team)) continue; L.push([k, bx, by, t === 'house' || t === 'mill' || t === 'lumber' || t === 'mine' ? 14 : B.arrows ? -10 : 6]); } for (const k in A.foes) { const f = A.foes[k]; if (F.no[k] || f[0] !== 'worker' || W.t - f[3] > 900) continue; L.push([k, f[1], f[2], 16]); }
  const st = Math.max(1, Math.ceil(L.length / 40)); for (let i = (W.t / 10 | 0) % st; i < L.length; i += st) { const [k, bx, by, w] = L[i], d = danger(X, bx, by); if (d > bear * .7) continue; let way = 0; for (let j = 1; j < 4; j++) way = Math.max(way, danger(X, x + (bx - x) * j / 4, y + (by - y) * j / 4)); if (way > bear) continue; const s = dist(x, y, bx, by) * .25 - w + d / bear * 40 + way / bear * 12; if (s < bs) { bs = s; b = { k, x: bx, y: by }; } } return b;
}
// Schützen in der Nähe gehen auf Flieger über dem Dorf, nicht mehr als nötig; Nahkämpfer bleiben bei ihrer Arbeit
function defend(X) {
  const { W, me, T, home } = X; let n = 0; const S = []; for (const e of W.AU) { if (e.dead || e.in || !W.war(T, W.P[e.p].team) || W.vis[me][W.pf.cell(e.x, e.y)] !== 2) continue; let near = false; for (const b of W.B) if (b.p === me && !b.dead && !BUILDINGS[b.t].wall && dist(b.cx, b.cy, e.x, e.y) < 15) { near = true; break; } if (!near || ++n > 6) continue;
    if (!S.length) for (const u of X.army) if (!u.in && !u.on && aa(kit(u.t, X.p.f)) >= 1 && u.o?.k !== 'atk' && u.o?.k !== 'man' && u.o?.k !== 'board' && dist(u.x, u.y, home.cx, home.cy) < 60) S.push(u); if (!S.length) return;
    const reg = W.reg[W.pf.cell(e.x, e.y)], need = Math.ceil(e.hp / 45), L = S.filter(u => W.regOf(u) === reg && able(W, u, e)).map(u => [dist(u.x, u.y, e.x, e.y), u]).filter(q => q[0] < 34).sort((a, b) => a[0] - b[0] || a[1].id - b[1].id).slice(0, need).map(q => q[1]); if (L.length) { W.act(me, { c: 'atk', u: L.map(u => u.id), t: e.id }); for (const u of L) S.splice(S.indexOf(u), 1); } }
}
// Solange Schützen fehlen (unter der Hälfte des Heers), bilden nur Häuser aus, die Luftabwehr haben. Kommt der Feind zu Fuß, wieder alle
export function yards(X, B) { if (!alarm(X) || X.foot || !X.army.length) return B; const { W, p } = X, n = X.army.filter(u => aa(kit(u.t, p.f)) >= 1).length; if (n > X.army.length * .55) return B; const S = B.filter(b => W.trains(b).some(k => { const d = kit(k, p.f); return aa(d) >= 1 && W.ageOf(p, d) <= p.age; })); if (strong(X) < 2) { const k = b => (W.trains(b).some(q => aa(kit(q, p.f)) >= 2) ? 0 : 1); S.sort((a, b) => k(a) - k(b)); } return S.length ? S : B; }
const strong = X => X.army.filter(u => aa(kit(u.t, X.p.f)) >= 2).length;
// Auf die ersten beiden starken Geräte wird gespart
export const spare2 = (X, k, have) => (UNITS[k].air ? (X.threat || X.army.length < 8 || (have[k] || 0) >= 3 ? 0 : .8) : alarm(X) && aa(kit(k, X.p.f)) >= 2 && (have[k] || 0) < 2 ? .8 : 0);
