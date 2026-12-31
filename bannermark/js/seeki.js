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
  if (!W.M.apart || W.t < 15000 || p.ai < 1 || X.threat || X.army.length < 24 || FACTIONS[p.f].mod.swim) return; if (!H.length) { item(cost('b', 'harbor'), () => false, 1); return; }      // gebaut wird er in navy()
  const h = H.find(b => b.done), t = p.f === 14 ? 'f14' : p.age >= UNITS.troop.age ? 'troop' : 'cog'; if (h && !X.cogs.length && !h.q.some(q => UNITS[q.k]?.hold)) item(cost('u', t), () => W.act(me, { c: 'train', b: h.id, t }).ok, 1);
}
// So viele Siedler braucht ein Volk auf einer leeren Insel höchstens. Die Computergegner hatten dort 120 Siedler, dazu Schiffe, und damit keinen Platz mehr für ein Heer: Mit 20 Mann setzte niemand mehr über
// Läuft der Seehandel (ab Minute 40) und liegt Nahrung für lange Zeit bereit, reichen noch weniger, und Fischerboote braucht niemand mehr: Vorher hatte ein Volk 70 Siedler, 24 Schiffe, volle Kassen und nur 40 Mann Heer
const satt = X => seehandel(X.W) && X.p.res[0] > 6000 && X.p.ai > 0;
export const genug = X => (satt(X) ? 36 : X.W.M.apart && X.W.t > 30000 && X.p.ai > 0 ? 70 : 999);
export const flotte = (X, n) => (seehandel(X.W) ? Math.min(n, 5) : n), boote = (X, n) => (satt(X) || (seehandel(X.W) && !X.cogs.length) ? 0 : n);      // ohne ein einziges Schiff mit Laderaum geht alles Holz in das nächste
export function kuerzen(X, voll) {
  const { W, A, me } = X, n = X.work.length - genug(X); if (voll && satt(X) && X.boats.length && !X.threat && X.army.length < 110) W.act(me, { c: 'raze', u: X.boats.slice(0, 3).map(u => u.id) }); if (n <= 0 || !voll || X.threat || X.army.length > 90 || W.t < (A.kuT || 0)) return; A.kuT = W.t + 300;
  const L = X.work.filter(u => !u.in && !u.cn && u.o?.k !== 'build').sort((a, b) => (a.o ? 1 : 0) - (b.o ? 1 : 0) || a.id - b.id).slice(0, Math.min(n, 10)); if (L.length) W.act(me, { c: 'raze', u: L.map(u => u.id) });
}
// Berge von Nahrung, kein Gold, kein Holz: So viele Tauschgeschäfte zusätzlich auf einmal
export const mehr = (X, v) => (X.W.t > 12000 && v > 5000 ? Math.min(15, Math.floor((v - 4000) / 1000)) : 0);
// Nach drei vergeblichen Landungen setzt spät nicht mehr jeder kleine Haufen einzeln über: höchstens acht Minuten lang sammeln, bis 45 Mann beisammen sind (mit Seehandel vier Minuten und 75 Mann)
export function warten(X, go) { const { W, A } = X; if (!W.M.apart || W.t < 30000 || A.wave < 3 || go.length >= (seehandel(W) ? 75 : 45)) { A.haT = 0; return false; } A.haT ||= W.t + (seehandel(W) ? 2400 : 4800); if (W.t < A.haT) return true; A.haT = 0; return false; }
