// Computer: benutzt die Eigenheiten der Völker 50–53 über dieselben Befehle wie ein Mensch. Aufruf in ai.js neben w1Ai. Drachen und Luftschiffe fliegt flugki.js
import { UNITS, BUILDINGS, FACTIONS } from './data.js'; import { dist } from './num.js'; import { target } from './flugki.js'; import { TUNNEL, digger, tunnelsOf, tunWhy, crawls } from './w2b.js';
const ids = L => L.map(u => u.id);
// Uhrwerker brauchen weniger Nahrung, dafür mehr Holz, Gold und Stein (economy)
export const brassMix = (p, w) => { if (!FACTIONS[p.f].mod.brass) return w; const q = w[0] * .42; w[0] -= q; w[1] += q * .5; w[2] += q * .35; w[3] += q * .15; return w; };
// Horst und Ankerturm bestellen zuerst, sonst haben die Kasernen das Geld für Drachen und Luftschiffe schon verbraucht
export const roostFirst = (X, B) => { if (X.p.age > 1 && !X.threat && X.army.length > 9) B.sort((a, b) => (b.t === 'uniq' ? 1 : 0) - (a.t === 'uniq' ? 1 : 0)); };
export function w2bAi(X, { strength }) {
  const { W, p, A, me } = X; if (!W.w2b || p.ai < 1) return; mounds(X); if (p.f === 51) lift(X); if (p.f === 53) dig(X, strength); if (W.sc?.length) gather(X);
}
const idle = (X, u) => !u.o && !u.in && !u.on && u.act !== 2 && !u.tgt && X.on(u.x, u.y);
// Fremde Erdhaufen in der Nähe: ein paar Leute stellen sich darauf und schütten sie zu
function mounds(X) { const { W, me } = X; if (!W.tn?.length) return; for (const g of W.tn) { if (!W.foe(me, g.p)) continue; for (const [x, y] of [[g.X, g.Y], [g.x, g.y]]) { if (W.vis[me][W.pf.cell(x, y)] !== 2 || !X.on(x, y)) continue; const L = X.army.filter(u => idle(X, u) && UNITS[u.t].tags[0] === 'inf' && UNITS[u.t].atk && dist(u.x, u.y, x, y) < 24).sort((a, b) => dist(a.x, a.y, x, y) - dist(b.x, b.y, x, y) || a.id - b.id).slice(0, 6); if (L.length) W.act(me, { c: 'amove', u: ids(L), x, y }); } } }
// Schrott in der Nähe des Heers aufsammeln
function gather(X) { const { W, p, A, me } = X; if (X.threat || W.t < (A.scT || 0)) return; A.scT = W.t + 40; if (!FACTIONS[p.f].mod.brass && p.ai < 2) return; const used = new Set(); let n = 0; for (const q of W.sc) { if (n > 3 || W.vis[me][W.pf.cell(q.x, q.y)] !== 2 || !X.on(q.x, q.y)) continue; let b = null, bd = 14; for (const u of X.army) { if (used.has(u.id) || !idle(X, u) || UNITS[u.t].tags[0] === 'siege') continue; const d = dist(u.x, u.y, q.x, q.y); if (d < bd) { bd = d; b = u; } } if (b) { used.add(b.id); n++; W.act(me, { c: 'move', u: [b.id], x: q.x, y: q.y }); } } }
// Ballon: lädt ein Kommando ein, setzt es bei einem schwach bewachten Gebäude ab und fliegt heim. A.lt = { b: Ballon, u: Leute, st, t, x, y }
function lift(X) {
  const { W, p, A, me, home } = X, F = A.lt, stop = w => { A.lt = null; A.ltT = W.t + w; };
  if (F) { const b = W.id.get(F.b), L = F.u.map(i => W.id.get(i)).filter(u => u && !u.dead), on = b ? L.filter(u => u.in === b.id) : []; if (!b || b.dead || !L.length) return stop(900);
    if (F.st === 'load') { if (on.length < L.length && W.t - F.t < 440) return; if (on.length < 4) { W.act(me, { c: 'stop', u: ids(L.filter(u => !u.in)) }); if (on.length) W.act(me, { c: 'unload', u: [b.id], x: home.cx, y: home.cy + 5 }); return stop(600); } const g = target(X, b.x, b.y, b.hp / 9, { no: {} }); if (!g) { if (W.t - F.t < 900) return; W.act(me, { c: 'unload', u: [b.id], x: home.cx, y: home.cy + 5 }); return stop(900); } const D = dist(b.x, b.y, g.x, g.y) || 1, q = Math.max(0, D - 7) / D; F.st = 'fly'; F.t = W.t; F.x = g.x; F.y = g.y; W.act(me, { c: 'unload', u: [b.id], x: b.x + (g.x - b.x) * q, y: b.y + (g.y - b.y) * q }); return; }
    if (on.length && W.t - F.t < 1500) { if (!b.o) W.act(me, { c: 'unload', u: [b.id], x: F.x, y: F.y }); return; } if (on.length) { W.act(me, { c: 'unload', u: [b.id], x: home.cx, y: home.cy + 5 }); return stop(1200); }
    W.act(me, { c: 'amove', u: ids(L), x: F.x, y: F.y }); W.act(me, { c: 'move', u: [b.id], x: home.cx, y: home.cy + 5 }); A.ltN = (A.ltN || 0) + 1; return stop([0, 1800, 1200, 900, 700][p.ai] || 1200); }
  const full = (X.air || []).filter(u => u.inn?.length && !u.o && UNITS[u.t].hold); if (full.length) W.act(me, { c: 'unload', u: ids(full), x: home.cx, y: home.cy + 5 });      // wer noch an Bord sitzt, steigt daheim aus
  if (X.threat || W.rain || W.t < (A.ltT || 0) || W.t < (W.cfg.grace || 0) * 600 + 1800 || p.age < 1) return; const b = (X.air || []).find(u => UNITS[u.t].hold && !u.inn.length && !u.in && (!u.o || u.o.k === 'roam') && u.hp > p.st[u.t].hp * .8); if (!b) return; A.ltT = W.t + 100;
  const hold = UNITS[b.t].hold, busy = new Set([...(A.st === 'home' ? [] : A.sq), ...A.raid]), k = u => (UNITS[u.t].art?.chute ? 0 : UNITS[u.t].rng ? 2 : 1), S = X.army.filter(u => (idle(X, u) || !u.in && !u.on && u.act !== 2 && !u.tgt && (u.o?.k === 'move' || u.o?.k === 'amove')) && !busy.has(u.id) && UNITS[u.t].tags[0] === 'inf' && UNITS[u.t].atk && UNITS[u.t].pop < 2 && u.fm !== 99 && dist(u.x, u.y, home.cx, home.cy) < 45); if (S.length < (S.some(u => !k(u)) ? 8 : 12) || !target(X, b.x, b.y, b.hp / 9, { no: {} })) return;
  const L = S.sort((a, c) => k(a) - k(c) || dist(a.x, a.y, b.x, b.y) - dist(c.x, c.y, b.x, b.y) || a.id - c.id).slice(0, hold); if (W.act(me, { c: 'enter', b: b.id, u: ids(L) }).ok) A.lt = { b: b.id, u: ids(L), st: 'load', t: W.t, x: 0, y: 0 };
}
// Tunnel: beim Angriff steht das Heer vor einer Mauer und der Gräber ist da. Heraus geht es ein Stück dahinter, in Richtung des Ziels
function dig(X, strength) {
  const { W, p, A, me, T } = X; if (A.st !== 'attack' || !A.tgt || W.t < (A.tuT || 0) || p.res[1] < 60 || tunnelsOf(W, me)) return; A.tuT = W.t + 50; const x = A.tgt.x, y = A.tgt.y, u = digger(W, X.army.filter(u => u.o?.k !== 'tunl' && u.o?.k !== 'grab'), x, y); if (!u || dist(u.x, u.y, x, y) > 45) return;
  const D = dist(u.x, u.y, x, y) || 1, X1 = (x - u.x) / D, Y1 = (y - u.y) / D; let wall = 0; for (let s = 1; s < Math.min(D, 16); s += .7) { const b = W.id.get(W.occ[W.pf.cell(u.x + X1 * s, u.y + Y1 * s)]); if (b && b.p >= 0 && BUILDINGS[b.t].wall && W.war(T, W.P[b.p].team)) wall = s; else if (wall && s > wall + 2.5) break; } if (!wall) return;
  const L = X.army.filter(v => v !== u && !v.in && !v.on && crawls(W, v) && UNITS[v.t].atk && dist(v.x, v.y, u.x, u.y) < 16).sort((a, b) => (UNITS[a.t].rng ? 1 : 0) - (UNITS[b.t].rng ? 1 : 0) || dist(a.x, a.y, u.x, u.y) - dist(b.x, b.y, u.x, u.y) || a.id - b.id).slice(0, 14); if (L.length < 5 || strength(W, L) < 4) return;
  for (let s = wall + 3; s <= Math.min(TUNNEL.far - 1, D); s += 1.5) { const X2 = u.x + X1 * s, Y2 = u.y + Y1 * s; if (!tunWhy(W, me, u.x, u.y, X2, Y2) && W.act(me, { c: 'w2b', k: 'tunnel', u: [u.id, ...ids(L)], x: X2, y: Y2 }).ok) { A.tuT = W.t + 700; A.tuN = (A.tuN || 0) + 1; return; } }
}

