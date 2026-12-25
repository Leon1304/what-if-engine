// Kundschafter-Held: Erfahrung, fünf Stufen, Fähigkeiten mit Abklingzeit und zwei Entscheidungen. Rechnet in der Simulation mit (kein Math.random, kein DOM); Bild und Knöpfe stehen in heroui.js.
// p.hero = { xp, lv 1–5, pick: [Wahl auf Stufe 3, Wahl auf Stufe 5] (−1 offen), cd: { Fähigkeit: Takt, ab dem sie wieder bereit ist }, id: Nummer der Figur, camp: Feldlager { x, y, T }, vol: Pfeilhagel { x, y, T } }
// Der Stand gehört dem Spieler und überlebt den Tod des Helden. Ältere Spielstände beginnen auf Stufe 1, Partien ohne Held (cfg.hero 0) haben p.hero = null
import { C, UNITS, hero } from './data.js'; import { dist, clamp, hash, sin, cos, TAU } from './num.js';
const HZ = 10, WILD = 'w', worth = c => c[0] + c[1] + c[2] + c[3];
// need: Erfahrung je Stufe · near: so nah muss der Held am Geschehen sein · hp, atk: Zuwachs je Stufe
export const HERO = { need: [0, 60, 160, 320, 560], near: 14, hp: .14, atk: .14, kill: .1, wild: 9, chest: 18, hoard: 40, mark: 25, place: 35 };
export const HERO_MAX = HERO.need.length;
// Fähigkeiten: lv = ab Stufe, cd = Abklingzeit in Sekunden, aim = braucht ein Ziel (r = Reichweite), rad = Umkreis, time = Dauer. pick = [Entscheidung, Seite]
export const ABIL = {
  cry: { lv: 2, cd: 75, rad: 9, time: 12, icon: 'cry', n: ['Schlachtruf', 'Battle Cry'], d: ['Eigene und verbündete Truppen im Umkreis von 9 machen 12 Sekunden lang 25 % mehr Schaden', 'Your and allied troops within 9 deal 25% more damage for 12 seconds'] },
  camp: { lv: 3, cd: 90, rad: 7, time: 20, heal: 6, pick: [0, 0], icon: 'tent', n: ['Feldlager', 'Field Camp'], d: ['Ein Lager heilt 20 Sekunden lang Truppen im Umkreis von 7, solange niemand sie angreift', 'A camp heals troops within 7 for 20 seconds as long as nobody attacks them'] },
  ambush: { lv: 3, cd: 65, rad: 3.6, r: 13, dmg: 38, slow: 6, aim: 1, pick: [0, 1], icon: 'volley', n: ['Hinterhalt', 'Ambush'], d: ['Pfeilhagel auf eine Stelle: verletzt alle Feinde im Umkreis und bremst sie 6 Sekunden lang', 'A hail of arrows on one spot: hurts every enemy there and slows them for 6 seconds'] },
  shot: { lv: 4, cd: 45, r: 15, dmg: 150, aim: 1, icon: 'aim', n: ['Gezielter Schuss', 'Aimed Shot'], d: ['Ein schwerer Schuss auf eine einzelne feindliche Truppe, weiter als sonst', 'One heavy shot at a single enemy, farther than usual'] },
};
// Die zwei Entscheidungen: Stufe und zwei Seiten
export const PICKS = [
  { lv: 3, o: [{ k: 'camp', icon: 'tent', n: ABIL.camp.n, d: ABIL.camp.d }, { k: 'ambush', icon: 'volley', n: ABIL.ambush.n, d: ABIL.ambush.d }] },
  { lv: 5, o: [{ k: 'swift', icon: 'clock', n: ['Unermüdlich', 'Tireless'], d: ['Alle Fähigkeiten sind ein Drittel schneller wieder bereit', 'All abilities are ready again a third sooner'] }, { k: 'bulwark', icon: 'shield', n: ['Bollwerk', 'Bulwark'], d: ['Der Schlachtruf schützt auch: Truppen im Umkreis nehmen 20 % weniger Schaden', 'The Battle Cry also protects: troops around take 20% less damage'] }] },
];
const own = (o, k) => typeof k === 'string' && Object.prototype.hasOwnProperty.call(o, k);
export const freshHero = () => ({ xp: 0, lv: 1, pick: [-1, -1], cd: {}, id: 0, camp: null, vol: null });
// Beim Start und beim Laden: fehlender oder unvollständiger Stand wird ergänzt
export function heroInit(W) { for (const p of W.P) { if (W.cfg.hero === 0) p.hero = null; else { const h = p.hero ||= freshHero(); h.lv = clamp(h.lv | 0, 1, HERO_MAX); h.pick ||= [-1, -1]; h.cd ||= {}; } } }
// Die lebende Figur (auch an Bord oder in einem Gebäude)
export function heroUnit(W, p) { const h = p?.hero; if (!h) return null; const u = W.id.get(h.id); if (u && u.p === p.i && !u.dead && hero(u.t)) return u; if (p.back) return null; return W.U.find(u => u.p === p.i && !u.dead && hero(u.t)) || null; }
// Welche Entscheidung steht an? −1 = keine
export const openPick = p => (p.hero ? PICKS.findIndex((q, i) => p.hero.lv >= q.lv && !(p.hero.pick[i] >= 0)) : -1);
export const hasAbil = (p, k) => { const a = ABIL[k], h = p.hero; return !!h && !!a && h.lv >= a.lv && (!a.pick || h.pick[a.pick[0]] === a.pick[1]); };
export const abilCd = (p, k) => Math.round(ABIL[k].cd * HZ * (p.hero?.pick[1] === 0 ? .67 : 1));
export const abilities = p => ['cry', 'camp', 'ambush', 'shot'].filter(k => hasAbil(p, k));
// Stufe in den Werten: Aufruf am Ende von World._stats
export function heroStats(p) { const n = (p.hero?.lv || 1) - 1; if (n > 0) for (const k of ['pathf', 'pathr']) { const s = p.st[k]; s.hp = Math.round(s.hp * (1 + HERO.hp * n)); s.atk *= 1 + HERO.atk * n; } }
export function heroXp(p, n) { const h = p.hero; if (h && p.alive && h.lv < HERO_MAX) h.xp = Math.min(HERO.need[HERO_MAX - 1], h.xp + n); }
// Ein Feind fällt: Erfahrung bekommt, wessen Held dabei ist. Große Heere (host.k) bringen je Mann entsprechend weniger
export function heroKill(W, q, u) { if (!q.hero || q.hero.lv >= HERO_MAX) return; const v = heroUnit(W, q); if (v && v !== u && !v.in && dist(v.x, v.y, u.x, u.y) < HERO.near) heroXp(q, u.p === WILD ? HERO.wild : worth(UNITS[u.t].cost) * HERO.kill / (W.host.k || 1)); }
export function heroNear(W, p, x, y, n, r = 9) { const v = heroUnit(W, p); if (v && !v.in && dist(v.x, v.y, x, y) < r) heroXp(p, n); }
// Truppen, die Schlachtruf und Bollwerk erreichen: kämpfende Truppen des eigenen Bündnisses
export const rallied = (W, p, x, y, r, fn) => W.near(x, y, r, u => { if (W.ally(p.i, u.p) && UNITS[u.t].atk && u.t !== 'worker' && !W.ship(u)) fn(u); });
// Gezielter Schuss: der Feind, der dem Klick am nächsten steht und zu sehen ist
export function shotAt(W, pi, x, y, r = 2.6) { let e = null, bd = r * r; const v = W.vis[pi]; W.near(x, y, r, (u, q) => { if (q <= bd && W.foe(pi, u.p) && v[W.pf.cell(u.x, u.y)] === 2) { bd = q; e = u; } }); return e; }
// Befehl {c:'hero', k, x, y}: x, y nur für Fähigkeiten mit Ziel. Antwort null = erledigt, sonst der Grund
export function heroCast(W, pi, k, x, y) {
  const p = W.P[pi], h = p.hero; if (!h || !own(ABIL, k) || !hasAbil(p, k)) return 'no'; const u = heroUnit(W, p), a = ABIL[k]; if (!u) return 'heroGone'; if (u.in) return 'heroIn'; if ((h.cd[k] || 0) > W.t) return 'heroCd';
  if (k === 'cry') { const T = W.t + a.time * HZ; rallied(W, p, u.x, u.y, a.rad, v => { v.cry = T; if (h.pick[1] === 1) v.gu = Math.max(v.gu || 0, T); }); x = u.x; y = u.y; }
  else if (k === 'camp') { if (W.ship(u)) return 'no'; h.camp = { x: u.x, y: u.y, T: W.t + a.time * HZ }; x = u.x; y = u.y; }
  else if (k === 'ambush') { const d = dist(u.x, u.y, x, y); if (d > a.r + .01) { x = u.x + (x - u.x) / d * a.r; y = u.y + (y - u.y) / d * a.r; } if (!W.vis[pi][W.pf.cell(x, y)]) return 'dark'; h.vol = { x, y, T: W.t + 9 }; for (let i = 0; i < 9; i++) { const q = i / 9 * TAU, r = a.rad * (.3 + hash(W.t, i, pi) * .65); W.shots.push({ id: W.nid++, a: 'archer', p: pi, x: u.x + cos(q) * .7, y: u.y + sin(q) * .7, X: x + cos(q) * r, Y: y + sin(q) * r, e: 0, b: 0, tb: 0, t: W.t, T: W.t + 7 + i % 4, atk: 0, k: 1, sc: 1, h: null }); } }
  else if (k === 'shot') { const e = shotAt(W, pi, x, y); if (!e) return 'heroAim'; const d = dist(u.x, u.y, e.x, e.y); if (d > a.r) return 'heroFar'; x = e.x; y = e.y; W.shots.push({ id: W.nid++, a: u.t, p: pi, x: u.x, y: u.y, X: x, Y: y, e: e.id, b: 0, tb: 0, t: W.t, T: W.t + Math.max(1, Math.round(d / 26 * HZ)), atk: a.dmg, k: 1, sc: 1, h: W.M.rel ? W.hgt(u.x, u.y) : null }); }
  if (a.aim) { u.vx = x - u.x; u.vy = y - u.y; } h.cd[k] = W.t + abilCd(p, k); W.ev.push(['heroUse', pi, u.id, k, u.x, u.y, x, y]); return null;
}
// Befehl {c:'heroPick', w}: w = 0 oder 1 für die älteste offene Entscheidung
export function heroPick(W, pi, w) { const p = W.P[pi], i = openPick(p); if (i < 0 || (w !== 0 && w !== 1)) return 'no'; p.hero.pick[i] = w; W.ev.push(['heroPick', pi, i, w]); return null; }
// Jeder Takt: Erfahrung für eingesammelte Kisten und gehisste Banner (aus den Ereignissen dieses Takts), Pfeilhagel schlägt ein
export function heroTick(W) {
  for (const e of W.ev) if (e[0] === 'chest') heroNear(W, W.P[e[1]], e[5], e[6], e[7] ? HERO.hoard : HERO.chest); else if (e[0] === 'mark') { const b = W.id.get(e[2]); if (b) heroNear(W, W.P[e[1]], b.cx, b.cy, HERO.mark); }
  for (const p of W.P) { const v = p.hero?.vol; if (!v || W.t < v.T) continue; p.hero.vol = null; const a = ABIL.ambush, L = []; W.near(v.x, v.y, a.rad, u => { if (W.foe(p.i, u.p)) L.push(u); }); for (const u of L) { u.slow = Math.max(u.slow || 0, W.t + a.slow * HZ); W._harm(u, a.dmg, p.i); } } }
// Jede Sekunde: Aufstieg und Feldlager. Der Aufstieg erst hier, nie mitten in einem Kampfschlag
export function heroSecond(W) {
  for (const p of W.P) {
    const h = p.hero; if (!h || !p.alive) continue; const u = heroUnit(W, p); h.id = u ? u.id : 0; while (h.lv < HERO_MAX && h.xp >= HERO.need[h.lv]) { W._restat(p, () => { h.lv++; }); if (u) u.hp = Math.min(p.st[u.t].hp, u.hp + p.st[u.t].hp * .25); W.ev.push(['heroLv', p.i, h.id, h.lv]); }
    if (h.camp) { if (W.t >= h.camp.T) h.camp = null; else W.near(h.camp.x, h.camp.y, ABIL.camp.rad, v => { if (W.ally(p.i, v.p)) W._mend(v, ABIL.camp.heal); }); }
  }
}
export function heroSum(p, m) { const h = p.hero; if (!h) return; m(h.xp); m(h.lv * 9 + h.pick[0] * 3 + h.pick[1]); for (const k in ABIL) m(h.cd[k] || 0); if (h.camp) m(h.camp.T + h.camp.x); if (h.vol) m(h.vol.T + h.vol.x); }

// ---------- Computergegner ----------
// Leicht wählt nur und ruft selten; ab Mittel zieht der Held mit dem Heer, ab Schwer zielt er. Gleiche Befehle wie ein Mensch, nur gesehene Feinde
export function heroAi(X, army) {
  const { W, p, A, me } = X, h = p.hero; if (!h) return false; if (openPick(p) >= 0) W.act(me, { c: 'heroPick', w: openPick(p) === 0 ? (p.i + W.cfg.seed + (p.trait | 0)) & 1 : p.trait === 2 ? 1 : (p.i + p.f) & 1 });
  const u = heroUnit(W, p); if (!u || u.in) return false; const v = W.vis[me], ready = k => hasAbil(p, k) && (h.cd[k] || 0) <= W.t; let foes = [], mine = 0, hurt = 0, close = 0; W.near(u.x, u.y, 15, (e, q) => { if (W.foe(me, e.p)) { if (v[W.pf.cell(e.x, e.y)] === 2 && UNITS[e.t].atk && e.t !== 'worker') { foes.push(e); if (q < 100) close++; } } else if (q < 81 && W.ally(me, e.p) && UNITS[e.t].atk && e.t !== 'worker') { mine++; if (e.hp < W.P[e.p].st[e.t].hp * .7 && W.t - (e.ht || -99) > 20) hurt++; } });
  if (ready('cry') && close >= 3 && mine >= (p.ai > 1 ? 5 : 9)) W.act(me, { c: 'hero', k: 'cry' }); if (ready('camp') && !close && hurt >= 4) W.act(me, { c: 'hero', k: 'camp' });
  if (p.ai > 0 && ready('ambush') && foes.length > 3) { let b = null, bn = 3; for (const e of foes.slice(0, 24)) { if (dist(e.x, e.y, u.x, u.y) > 13) continue; let n = 0; for (const f of foes) if (dist(e.x, e.y, f.x, f.y) < 3.4) n++; if (n > bn) { bn = n; b = e; } } if (b) W.act(me, { c: 'hero', k: 'ambush', x: b.x, y: b.y }); }
  if (p.ai > 0 && ready('shot') && foes.length) { let b = null, bs = 0; for (const e of foes) { if (dist(e.x, e.y, u.x, u.y) > 14.5) continue; const s = Math.min(e.hp, 150) * (e.hp <= 130 ? 1.3 : 1) + (hero(e.t) ? 60 : 0) + (UNITS[e.t].tags.includes('siege') ? 40 : 0); if (s > bs) { bs = s; b = e; } } if (b && bs > 70) W.act(me, { c: 'hero', k: 'shot', x: b.x, y: b.y }); }
  // Mitziehen: hinter der Mitte des Heeres, verletzt zurück zur Halle. Gegen Räuberlager und zur Verteidigung auch
  const m = p.st[u.t].hp, low = u.hp < m * (h.hb ? .8 : .38); if (low !== !!h.hb) h.hb = low ? 1 : 0; if (low) { if (dist(u.x, u.y, X.home.cx, X.home.cy) > 9) { if (u.o?.k !== 'move' || dist(u.o.x, u.o.y, X.home.cx, X.home.cy) > 9) W.act(me, { c: 'move', u: [u.id], x: X.home.cx, y: X.home.cy + 5 }); } return true; }
  if (p.ai < 1 || A.st === 'ship' || W.regOf(u) !== X.reg) return false; let x = 0, y = 0, n = 0; const den = A.den?.u, L = A.st === 'attack' ? army : X.foot ? [{ x: X.foot.x, y: X.foot.y }] : den?.length ? den.map(i => W.id.get(i)).filter(Boolean) : null; if (!L?.length) return false; for (const q of L) { x += q.x; y += q.y; n++; } x /= n; y /= n; const t = X.foot || (A.st === 'attack' ? A.tgt : null), d = t ? dist(t.x, t.y, x, y) || 1 : 1; if (t && d > 6 && !X.foot) { x -= (t.x - x) / d * 3; y -= (t.y - y) / d * 3; }
  if (dist(u.x, u.y, x, y) > 7 && !(u.o && u.o.x != null && dist(u.o.x, u.o.y, x, y) < 5)) W.act(me, { c: 'amove', u: [u.id], x, y }); return true;
}
