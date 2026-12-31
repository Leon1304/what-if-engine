// Bedienung zu wehrgang.js: Mauer besetzen, Mauer erstürmen (Rechtsklick, Tippen oder Knopf), Treppen auf die andere Seite, Klänge und Meldungen
import { C, UNITS, BUILDINGS } from './data.js'; import { climber, LADDER } from './wehrgang.js'; import { play } from './audio.js'; import { t } from './lang.js';
const siege = u => UNITS[u.t].tags.includes('siege'), melee = u => climber(u) && !UNITS[u.t].rng;
export const mans = u => climber(u) && !u.in;
// Rechtsklick auf eine feindliche Steinmauer: stürmen, wenn Nahkämpfer zu Fuß dabei sind und kein Belagerungsgerät (das reißt sie wie gewohnt ein). Tore werden mit Rechtsklick weiter angegriffen, erstürmt nur mit dem Knopf
export const storms = (S, e) => e?.k === 'b' && e.t === 'walls' && e.done && S.some(melee) && !S.some(siege);
// Feindliche Mauer unter dem Zeiger, auch wenn die eigenen Leute davor stehen
export function wallAt(I, x, y) { const a = I.a, W = a.s.W, v = a.view, { o, d } = v.ray(x, y); for (let h = 1.6; h >= 0; h -= .2) { const g = v.ground(x, y), t = (v.ter.h(g[0], g[1]) + h - o.y) / d.y, X = o.x + d.x * t, Z = o.z + d.z * t, b = X > 0 && Z > 0 && X < W.N * C && Z < W.N * C && W.id.get(W.occ[W.pf.cell(X, Z)]); if (b && ['walls', 'gates'].includes(b.t) && W.foe(a.me, b.p) && W.seen(a.me, b)) return b; } return null; }
// Nahkämpfer mit Leitern, Schützen geben Deckung: Sie rücken im Angriffsmarsch bis auf Schussweite nach. Sind nur Schützen gewählt, klettern sie selbst. Rückgabe: ob der Befehl ging
export function assault(I, S, e, q) {
  const a = I.a, W = a.s.W, M = S.filter(melee), L = M.length ? M : S.filter(climber), bad = w => { play('no'); a.hud.why(w); return false; }; if (!L.length) return bad('noClimb'); if (!e || e.k !== 'b' || !BUILDINGS[e.t].wall || !W.foe(a.me, e.p) || !['walls', 'gates'].includes(e.t)) return bad('noStorm');
  if (L.some(u => !u.on) && !W.can(W.P[a.me], LADDER)) return bad('poor'); const r = a.cmd({ c: 'storm', u: L.map(u => u.id), b: e.id, q }); if (r && !r.ok) return bad(r.why || 'noStorm');
  const B = S.filter(u => UNITS[u.t].rng && !L.includes(u) && !u.on && !W.ship(u) && u.t !== 'worker'); if (B.length) { let x = 0, y = 0; for (const u of B) { x += u.x / B.length; y += u.y / B.length; } const d = Math.hypot(x - e.cx, y - e.cy) || 1, k = Math.min(d, 6.5) / d; I.go(B.map(u => u.id), [e.cx + (x - e.cx) * k, e.cy + (y - e.cy) * k], 'amove', q); }
  I.flag([e.cx, e.cy], 0xff5a3c); play('war'); a.hud.voice(S.length >= 14 ? 'horde' : 'war'); return true;
}
export function sturmCards(H, S, put) {
  const { a, W } = H, own = S.some(mans) && W.B.some(q => q.t === 'walls' && q.done && !q.dead && W.ally(a.me, q.p)), foe = S.some(climber) && W.B.some(q => q.t === 'walls' && q.done && !q.dead && W.foe(a.me, q.p) && W.seen(a.me, q));
  if (own) put(1, { icon: 'man', n: t('man'), d: t('manD'), on: () => a.inp.aimFor('man') }); if (foe) put(3, { icon: 'ladder', n: t('stormW'), d: t('stormD'), cost: LADDER, on: () => a.inp.aimFor('sturm') });
}
export const flipCard = (H, b) => (b.t === 'walls' && b.done ? { icon: 'rot', n: t('flipW'), d: t('flipD'), on: () => H.a.cmd({ c: 'flip', b: b.id }) } : null);
// Klänge und Meldungen, je Takt
export function sturmNews(H) {
  const { W, a } = H, E = a.ears, me = a.me; for (const e of W.ev) switch (e[0]) {
    case 'ladup': E.at('awood', e[2], e[3], .8); break; case 'ladfall': E.at('creak', e[2], e[3], 1); E.at('ruin', e[2], e[3], .5, .25); break; case 'sturz': { const u = W.id.get(e[1]); if (u) E.at('abody', u.x, u.y, .6); break; } case 'ladtop': { const u = W.id.get(e[1]); if (u) E.cry('yell', u.x, u.y, { p: .4 }); break; }
    case 'storm': E.cry('horde', e[2], e[3]); break; case 'tor': { const b = W.id.get(e[1]); if (!b) break; E.at('gates' === b.t ? 'iron' : 'gate', b.cx, b.cy, 1); if (me >= 0 && e[2] === me) H.toast(t('torWon')); else if (me >= 0 && b.p === me) { H.toast(t('torLost'), 'bad'); H.lastSpot = [b.cx, b.cy]; } break; }
  }
}
