// KI zur See: drei Lagen, in denen sonst nie wieder jemand übersetzt und die Partie offen bleibt. Läuft im Gleichschritt auf allen Rechnern.
import { UNITS, FACTIONS } from './data.js'; import { dist } from './num.js'; import { seehandel } from './seehandel.js';
// Gestrandet: Truppen stehen untätig auf einer Insel, auf der es nichts (mehr) zu erobern gibt. Schiffe holen sie ab und bringen sie zum nächsten Ziel. go = overseas aus ai.js. true = unterwegs
export function abholen(X, G, t, go) { const { W, A } = X; if (!t || A.st !== 'home' || G.length < 6 || !X.cogs.length || W.t < (A.shW || 0)) return false; go(X, G, t); if (A.st !== 'ship') return false; A.at += 900; return true; }      // der Weg hin dauert, so lange länger wird gewartet
// Bevölkerung voll und kein einziges Schiff mit Laderaum: Der Hafen kann keines mehr bauen, und das Heer steht für immer zu Hause. Dann entlässt sie die schwächsten Fußsoldaten, bis das nächste Schiff Platz hat
export function platz(X, H) {
  const { W, p, A, me } = X, h = H.find(h => h.done && h.q[0] && !h.q[0].t), k = h && UNITS[h.q[0].k].pop, n = k ? p.pop + k - Math.min(p.cap, W.host.pop) : 0; if (n <= 0 || X.cogs.length || FACTIONS[p.f].mod.swim || X.army.length < 40 || W.t < (A.plT || 0)) return; A.plT = W.t + 300;
  const L = X.army.filter(u => !u.in && !u.on && UNITS[u.t].pop === 1 && UNITS[u.t].tags.includes('inf')).sort((a, b) => a.hp - b.hp || a.id - b.id).slice(0, Math.min(n, 12)); if (L.length) W.act(me, { c: 'raze', u: L.map(u => u.id) });
}
// Niemand kam an Bord (das Schiff liegt hinter Mauern und Häusern): Schiffe vor den Sammelpunkt, Truppen auch dorthin, nach einer Minute neuer Versuch
export function umsteigen(X) { const { W, A, me } = X, x = X.front[0], y = X.front[1], S = X.cogs.filter(c => !c.inn.length && dist(c.x, c.y, x, y) > 12); A.shW = W.t + 600; if (S.length) W.act(me, { c: 'move', u: S.map(c => c.id), x, y }); }
// Inselkarten, spät: Gold und Holz auf dem eigenen Land sind weg. Fehlt der Hafen oder jedes Schiff mit Laderaum, geht das vor allem anderen (item und cost aus spend)
export function vorrang(X, item, cost, holz, markt) {
  const { W, p, me, by } = X, H = by.harbor || []; if (W.M.apart && W.t > 9000 && p.ai > 0 && p.age && !by.market?.length && holz < 40) { markt(); return; }      // ohne Markt gibt es nie wieder Holz, und ohne Holz nie wieder einen Markt
  if (!W.M.apart || W.t < 15000 || p.ai < 1 || (X.threat && !trotz(X)) || X.army.length < 24 || FACTIONS[p.f].mod.swim) return; if (!H.length) { const c = cost('b', 'harbor'), z = Math.ceil(80 * (p.px?.[1] ?? 1)), n = Math.ceil((c[1] - p.res[1]) / 100); if (seehandel(W) && n > 0 && by.market?.some(b => b.done)) { if (p.res[2] >= z) W.act(me, { c: 'swap', f: 2, t: 1 }); item([0, c[1], n * z, 0], () => false, 1); } else item(c, () => false, 1); return; }      // gebaut wird er in navy()
  const h = H.find(b => b.done), t = p.f === 14 ? 'f14' : p.age >= UNITS.troop.age ? 'troop' : 'cog'; if (h && !X.cogs.length && !h.q.some(q => UNITS[q.k]?.hold)) item(cost('u', t), () => W.act(me, { c: 'train', b: h.id, t }).ok, 1);
}
// So viele Siedler braucht ein Volk auf einer leeren Insel höchstens. Die Computergegner hatten dort 120 Siedler, dazu Schiffe, und damit keinen Platz mehr für ein Heer: Mit 20 Mann setzte niemand mehr über
// Läuft der Seehandel (ab Minute 40) und liegt Nahrung für lange Zeit bereit, reichen noch weniger, und Fischerboote braucht niemand mehr: Vorher hatte ein Volk 70 Siedler, 24 Schiffe, volle Kassen und nur 40 Mann Heer
// Nur wer auch das Gold für Ersatz hat und wen gerade niemand angreift, entlässt jemanden: Der Platz soll ans Heer gehen, nicht leer bleiben
const satt = X => seehandel(X.W) && X.p.res[0] > 6000 && X.p.ai > 0, reich = X => satt(X) && X.p.res[2] > 600;
// Kein Hafen, aber ein ganzes Heer daheim: Der Hafen wird auch gebaut, wenn feindliche Schiffe vor der Küste liegen, sonst kommt dieses Volk nie wieder aufs Meer
export const trotz = X => seehandel(X.W) && X.army.length > 40;
export const genug = X => (reich(X) ? 36 : X.W.M.apart && X.W.t > 30000 && X.p.ai > 0 ? 70 : 999);
export const flotte = (X, n) => (seehandel(X.W) ? Math.min(n, 5) : n), boote = (X, n) => ((seehandel(X.W) && X.p.res[0] > 3000) || (seehandel(X.W) && !X.cogs.length) ? 0 : n);      // ohne ein einziges Schiff mit Laderaum geht alles Holz in das nächste
export function kuerzen(X, voll) {
  const { W, A, me } = X, n = X.work.length - genug(X); if (voll && reich(X) && X.boats.length && !X.threat && X.army.length < 110) W.act(me, { c: 'raze', u: X.boats.slice(0, 3).map(u => u.id) }); if (n <= 0 || !voll || X.threat || X.army.length > 90 || W.t < (A.kuT || 0)) return; A.kuT = W.t + 300;
  const L = X.work.filter(u => !u.in && !u.cn && u.o?.k !== 'build').sort((a, b) => (a.o ? 1 : 0) - (b.o ? 1 : 0) || a.id - b.id).slice(0, Math.min(n, 10)); if (L.length) W.act(me, { c: 'raze', u: L.map(u => u.id) });
}
// Berge von Nahrung, kein Gold, kein Holz: So viele Tauschgeschäfte zusätzlich auf einmal
export const mehr = (X, v) => (X.W.t > 12000 && v > 5000 ? Math.min(15, Math.floor((v - 4000) / 1000)) : 0);
// Nach drei vergeblichen Landungen setzt spät nicht mehr jeder kleine Haufen einzeln über: höchstens acht Minuten lang sammeln, bis 45 Mann beisammen sind (mit Seehandel vier Minuten und 75 Mann)
export function warten(X, go) { const { W, A } = X; if (!W.M.apart || W.t < 30000 || A.wave < 3 || go.length >= (seehandel(W) ? 75 : 45)) { A.haT = 0; return false; } A.haT ||= W.t + (seehandel(W) ? 2400 : 4800); if (W.t < A.haT) return true; A.haT = 0; return false; }
// Handelsposten auf den Inseln dazwischen: Wer alle sieben Minuten hält, gewinnt. Auf Inselkarten fuhr nie ein Computergegner hin, die Posten blieben bis zum Schluss frei. Mit dem Seehandel (ab Minute 40)
// schickt, wer klar vorn liegt (ab Minute 75: wer vorn liegt), zu jedem freien Posten ein Schiff mit zehn Mann; die bleiben dort als Wache. Die anderen fahren nur los, wenn sonst der Gegner alle hält:
// Sonst jagten sich alle nur noch die Posten ab, statt zu kämpfen. A.tr = Trupps { m: Posten, s: Schiff, u: Leute, ph: 0 steigt ein · 1 fährt · 2 drüben, t: Frist }, höchstens einer je Posten
const vorn = X => { const { W, p, me } = X; if (W.hold && W.war(X.T, W.hold.team)) return true; let top = 0; for (const q of W.P) if (q.alive && W.foe(me, q.i)) top = Math.max(top, q.pop); return p.pop > top * (W.t < 45000 ? 1.25 : 1); };
export function posten(X) {
  const { W, A, me, T, p } = X; if (!seehandel(W) || p.ai < 1 || W.cfg.win?.marks === false) return; const mein = m => m.own >= 0 && (W.P[m.own].team === T || !W.foe(me, m.own)), at = m => [m.cx, m.cy + 3.2];
  A.tr = (A.tr || []).filter(r => { const m = W.marks.find(m => m.id === r.m), U = r.u.map(i => W.id.get(i)).filter(u => u && !u.dead), s = r.s && W.id.get(r.s); r.u = U.map(u => u.id); if (!m || !U.length) return false; const [x, y] = at(m);
    if (r.ph === 0) { const n = U.filter(u => u.in).length; if (!s || s.dead) return false; if (n < U.length && W.t < r.t) return true; if (n < 4) return false; r.u = U.filter(u => u.in).map(u => u.id); W.act(me, { c: 'unload', u: [s.id], x, y }); r.ph = 1; r.t = W.t + 3000; return true; }
    if (r.ph === 1) { if (U.some(u => u.in)) { if (W.t > r.t) return false; if (s && !s.dead && !s.o) W.act(me, { c: 'unload', u: [s.id], x, y }); return true; } r.ph = 2; r.s = 0; r.t = W.t + 1800; }
    if (mein(m)) r.t = W.t + 1800; else if (W.t > r.t) return false; const L = U.filter(u => !u.o && !u.tgt && dist(u.x, u.y, x, y) > 5); if (L.length) W.act(me, { c: 'amove', u: L.map(u => u.id), x, y }); return true; });
  const weg = new Set(A.tr.flatMap(r => r.u)), sch = new Set(A.tr.map(r => r.s)); if (weg.size) X.army = X.army.filter(u => !weg.has(u.id)); if (sch.size) X.cogs = X.cogs.filter(c => !sch.has(c.id));
  if (X.foot || A.st !== 'home' || W.t < (A.poT || 0) || !vorn(X)) return; A.poT = W.t + 100; const F = X.army.filter(u => !u.in && !u.on && X.on(u.x, u.y) && UNITS[u.t].pop === 1 && UNITS[u.t].tags.includes('inf') && u.hp > p.st[u.t].hp * .5), S = X.cogs.filter(c => !c.inn.length && (!c.o || c.o.k === 'move'));
  for (const m of W.marks) { if (mein(m) || A.tr.some(r => r.m === m.id) || X.army.length < 35 || F.length < 10) continue; const [x, y] = at(m), da = X.on(x, y); if (!da && !S.length) continue; let s = null; if (!da) { S.sort((a, b) => dist(a.x, a.y, x, y) - dist(b.x, b.y, x, y) || a.id - b.id); s = S.shift(); }
    const k = s ? [s.x, s.y] : [x, y]; F.sort((a, b) => dist(a.x, a.y, ...k) - dist(b.x, b.y, ...k) || a.id - b.id); const u = F.splice(0, 10).map(u => u.id); if (s) { W.act(me, { c: 'stop', u: [s.id] }); W.act(me, { c: 'enter', b: s.id, u }); } A.tr.push({ m: m.id, s: s ? s.id : 0, u, ph: s ? 0 : 2, t: W.t + (s ? 900 : 1800) });
    const L = new Set(u); X.army = X.army.filter(u => !L.has(u.id)); if (s) X.cogs = X.cogs.filter(c => c !== s); }
}
