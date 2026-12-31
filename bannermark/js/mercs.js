// Acht weitere Söldner mit eigener Fähigkeit: Schildwall-Veteran, Falkner, Netzkämpfer, Feldarzt, Hundeführer, Saboteur, Rauchgrenadier, Kopfgeldjäger. Rechnet in der Simulation mit (kein Math.random, kein DOM).
// Knöpfe stehen in mercui.js, was man sieht in mercfx.js. Befehl { c: 'merc', k: Einheit, u: [Figuren], x, y, b: Ziel, q }.
// Felder der Figuren: acd = ab diesem Takt wieder bereit · wal, wac = Schildwall wirkt bis (dauernd, ausgerufen) · net = im Netz bis · kgt, kgp = Steckbrief bis, von wem · ttl = läuft nur bis (Hunde).
// W.mz = { eyes: [Falken], clouds: [Rauch], bombs: [Sprengladungen] }, entsteht erst mit der ersten Fähigkeit und ist danach wieder null
import { C, UNITS, MERCS, MELEE, BUILDINGS } from './data.js'; import { dist, clamp, hash, sin, cos, TAU } from './num.js';
const HZ = 10, WILD = 'w', worth = c => c[0] + c[1] + c[2] + c[3], own = (o, k) => typeof k === 'string' && Object.prototype.hasOwnProperty.call(o, k);
// ---------- Einheiten ----------
const U = o => ({ rng: 0, am: 0, ap: 0, sight: 10, r: .28, bonus: {}, pop: 1, acc: 1, time: 1, key: '', merc: 1, ...o, m: ['u_' + o.id] });
Object.assign(UNITS, {
  shwall: U({ id: 'shwall', n: ['Schildwall-Veteran', 'Shield Wall Veteran'], d: ['Söldner aus vielen Schlachten. Wer dicht neben ihm steht, nimmt 15 % weniger Schaden. Ruft er den Schildwall aus, hält ringsum für kurze Zeit alles stand', 'Mercenary of many battles. Whoever stands close beside him takes 15% less damage. When he calls the shield wall, everyone around holds firm for a while'], sh: 1, tags: ['inf', 'heavy', 'melee'], hp: 175, atk: 10, cd: 1.6, spd: 1.95, am: 3, ap: 3, cost: [0, 0, 135, 0], age: 1, bonus: { cav: 6 }, pose: 'f9' }),
  falc: U({ id: 'falc', n: ['Falkner', 'Falconer'], d: ['Söldner mit Jagdfalken. Der Falke stößt auf Feinde herab, der Falkner selbst sieht weit und entdeckt Fallen. Auf Zuruf fliegt der Vogel weit voraus und deckt das Gelände auf', 'Mercenary with a hunting falcon. The bird swoops at foes, the falconer himself sees far and spots traps. On command the bird flies far ahead and reveals the land'], tags: ['inf', 'light', 'range'], hp: 88, atk: 9, cd: 1.7, spd: 2.35, ap: 1, rng: 9, cost: [0, 0, 105, 0], age: 1, bonus: { light: 3, range: 3 }, sight: 14, pose: 'sling', shot: 'p_falcon' }),
  netz: U({ id: 'netz', n: ['Netzkämpfer', 'Net Fighter'], d: ['Söldner mit Dreizack und Wurfnetz. Stark gegen Reiter. Sein Netz hält eine kleine Gruppe vier Sekunden lang fest', 'Mercenary with trident and throwing net. Strong against cavalry. His net holds a small group in place for four seconds'], tags: ['inf', 'light', 'melee'], hp: 145, atk: 11, cd: 1.5, spd: 2.35, am: 1, ap: 2, cost: [0, 0, 120, 0], age: 1, bonus: { cav: 13 }, pose: 'spear' }),
  medic: U({ id: 'medic', n: ['Feldarzt', 'Field Doctor'], d: ['Söldner ohne Waffe. Versorgt Verwundete mitten im Gefecht, viel schneller als ein Heiler. Sein Notverband hilft allen ringsum auf einmal und stoppt Gift', 'Unarmed mercenary. Tends the wounded in the thick of battle, much faster than a healer. His emergency dressing helps everyone around at once and stops poison'], tags: ['inf', 'light', 'support'], hp: 125, atk: 0, cd: 1, spd: 2.25, am: 1, ap: 1, heal: 6, rng: 6, cost: [0, 0, 150, 0], age: 2, pose: 'healer' }),
  houndm: U({ id: 'houndm', n: ['Hundeführer', 'Houndmaster'], d: ['Söldner mit Jagdspieß und Bluthunden. Lässt er die Meute los, hetzen drei Hunde Schützen, Siedler und Fliehende', 'Mercenary with a boar spear and bloodhounds. When he looses the pack, three hounds chase marksmen, settlers and anyone fleeing'], tags: ['inf', 'light', 'melee'], hp: 130, atk: 10, cd: 1.5, spd: 2.5, am: 1, ap: 1, cost: [0, 0, 165, 0], age: 2, bonus: { light: 4 }, pose: 'spear', sight: 11 }),
  sabot: U({ id: 'sabot', n: ['Saboteur', 'Saboteur'], d: ['Söldner für Gebäude. Schleicht sich an, legt eine Sprengladung mit Lunte und ist weg, bevor sie hochgeht. Siedler am Gebäude können die Lunte austreten', 'Mercenary for buildings. Sneaks up, plants a charge with a fuse and is gone before it blows. Settlers at the building can stamp out the fuse'], tags: ['inf', 'light', 'melee'], hp: 140, atk: 14, cd: 1.35, spd: 2.7, am: 1, ap: 2, cost: [0, 0, 190, 0], age: 3, bonus: { siege: 18 }, pose: 'f10', sight: 11 }),
  rauch: U({ id: 'rauch', n: ['Rauchgrenadier', 'Smoke Grenadier'], d: ['Söldner mit Pistole und Rauchtöpfen. Im Rauch treffen Pfeile und Kugeln kaum noch, weder hinein noch heraus', 'Mercenary with pistol and smoke pots. Inside the smoke arrows and bullets hardly hit any more, neither in nor out'], tags: ['inf', 'range'], hp: 145, atk: 25, cd: 2.7, spd: 2.2, am: 1, ap: 2, rng: 7, cost: [0, 0, 165, 0], age: 4, bonus: { light: 5 }, pow: 1, pose: 'corsair' }),
  bounty: U({ id: 'bounty', n: ['Kopfgeldjäger', 'Bounty Hunter'], d: ['Söldner mit Repetiergewehr. Setzt er einen Steckbrief auf einen Feind aus, trifft ihn jeder härter, und wenn er fällt, gibt es Gold', 'Mercenary with a repeating rifle. When he puts a bounty on a foe everyone hits it harder, and there is gold when it falls'], tags: ['inf', 'light', 'range'], hp: 150, atk: 18, cd: 1.25, spd: 2.35, ap: 2, rng: 10, cost: [0, 0, 225, 0], age: 5, bonus: { heavy: 5 }, pow: 1, pose: 'rep', sight: 12 }),
  // Hund aus der Meute: gehört keinem Angebot an, kostet nichts, zählt nicht zur Bevölkerung und läuft nach einer Weile davon
  hound: { ...U({ id: 'hound', n: ['Bluthund', 'Bloodhound'], d: ['Aus der Meute des Hundeführers. Schnell und bissig, läuft nach kurzer Zeit wieder davon', 'From the houndmaster’s pack. Fast and fierce, runs off again after a short while'], tags: ['beast', 'light'], hp: 34, atk: 5, cd: 1.2, spd: 3.9, cost: [0, 0, 0, 0], age: 9, pop: 0, bonus: { range: 3, worker: 4 }, r: .3, pose: 'wolf' }), merc: 0 },
});
for (const k of ['shwall', 'falc', 'netz', 'medic', 'houndm', 'sabot', 'rauch', 'bounty']) MERCS.push([k, UNITS[k].age, UNITS[k].cost[2]]);
Object.assign(MELEE, { falc: [.8, 'knife'], rauch: [.9, 'sword'], bounty: [.7, 'butt'] });
// ---------- Fähigkeiten ----------
// cd = Abklingzeit in Sekunden · aim: 1 Platz, 'u' feindliche Truppe, 'b' feindliches Gebäude, sonst wirkt sie an Ort und Stelle · r = Reichweite · rad = Umkreis · time = Dauer
export const SKILL = {
  shwall: { cd: 40, rad: 4, time: 10, icon: 'wall_', n: ['Schildwall', 'Shield Wall'], d: ['Zehn Sekunden lang nehmen eigene und verbündete Truppen im Umkreis von 4 ein Drittel weniger Schaden', 'For ten seconds your and allied troops within 4 take a third less damage'] },
  falc: { cd: 50, aim: 1, r: 45, rad: 13.5, time: 12, icon: 'falcon', n: ['Falke', 'Falcon'], d: ['Der Falke fliegt bis zu 45 weit und deckt dort zwölf Sekunden lang alles auf, auch Fallen und versteckte Kisten', 'The falcon flies up to 45 away and reveals everything there for twelve seconds, traps and hidden chests included'] },
  netz: { cd: 30, aim: 1, r: 6.5, rad: 1.8, time: 4, icon: 'net_', n: ['Wurfnetz', 'Throwing Net'], d: ['Feinde an dieser Stelle können vier Sekunden lang nicht laufen, nur zuschlagen, was sie erreichen. Hält auch Reiter', 'Foes on that spot cannot move for four seconds, they only strike what is in reach. Holds cavalry too'] },
  medic: { cd: 45, rad: 5, part: .3, icon: 'bandage', n: ['Notverband', 'Emergency Dressing'], d: ['Alle eigenen und verbündeten Truppen im Umkreis von 5 bekommen sofort knapp ein Drittel ihres Lebens zurück, Gift hört auf', 'All your and allied troops within 5 regain almost a third of their health at once, poison stops'] },
  houndm: { cd: 70, n0: 3, r: 18, time: 15, icon: 'hound', n: ['Hunde los', 'Loose the Hounds'], d: ['Drei Bluthunde stürzen sich 15 Sekunden lang auf Feinde in der Nähe', 'Three bloodhounds throw themselves at nearby foes for 15 seconds'] },
  sabot: { cd: 55, aim: 'b', r: 1.2, rad: 2.6, plant: 3, fuse: 9, dmg: 560, wall: 380, burst: 45, icon: 'charge_', n: ['Sprengladung', 'Demolition Charge'], d: ['Legt an einem feindlichen Gebäude eine Ladung: drei Sekunden Arbeit, neun Sekunden Lunte, dann schwerer Schaden. Siedler daneben können sie entschärfen', 'Plants a charge at an enemy building: three seconds of work, a nine-second fuse, then heavy damage. Settlers beside it can defuse it'] },
  rauch: { cd: 40, aim: 1, r: 10, rad: 3.4, time: 12, icon: 'smoke_', n: ['Rauchtopf', 'Smoke Pot'], d: ['Zwölf Sekunden dichter Rauch: Pfeile und Kugeln richten hinein und heraus nur noch ein Drittel des Schadens an. Geschütze treffen weiter', 'Twelve seconds of thick smoke: arrows and bullets do only a third of their damage into and out of it. Siege guns still hit'] },
  bounty: { cd: 35, aim: 'u', r: 14, time: 20, more: .3, icon: 'wanted', n: ['Steckbrief', 'Wanted Poster'], d: ['Zwanzig Sekunden lang nimmt der gewählte Feind von allen 30 % mehr Schaden. Fällt er, bekommst du Gold', 'For twenty seconds the chosen foe takes 30% more damage from everyone. If it falls you get gold'] },
};
export const isSkilled = t => own(SKILL, t), AURA = 2.2, GUARD = .85, WALLED = .67, SMOKE = .35;
export const skillCd = k => SKILL[k].cd * HZ, ready = (W, u) => (u.acd || 0) <= W.t && !(u.o?.k === 'cast');
const ship = u => UNITS[u.t].tags[0] === 'ship', heavy = u => ship(u) || UNITS[u.t].tags.includes('siege'), shows = (W, pi, u) => W.vis[pi]?.[W.pf.cell(u.x, u.y)] === 2, fights = u => UNITS[u.t].atk > 0 && u.t !== 'worker' && u.t !== 'scout';
const box = b => [b.x, b.y, b.x + b.w - 1, b.y + b.h - 1], edge = (x, y, b) => { const x0 = b.x * C, y0 = b.y * C, x1 = (b.x + b.w) * C, y1 = (b.y + b.h) * C, dx = x < x0 ? x0 - x : x > x1 ? x - x1 : 0, dy = y < y0 ? y0 - y : y > y1 ? y - y1 : 0; return Math.sqrt(dx * dx + dy * dy); };
const zone = W => (W.mz ||= { eyes: [], clouds: [], bombs: [] });
// Welche Truppen stehen zur Auswahl? Von den ersten zwei im Angebot ist einer aus der alten, einer aus der neuen Runde, der dritte frei. Gleich viele Zufallszahlen wie früher
export function pick(L, o) { if (o.length > 1) return L; const M = L.filter(m => UNITS[m[0]].merc), X = o.length ? M.filter(m => isSkilled(m[0]) !== isSkilled(o[0][0])) : M; return X.length ? X : M.length ? M : L; }
// Der sichtbare Feind, der dem Klick am nächsten steht
export function preyAt(W, pi, x, y, r = 2.6) { let e = null, bd = r * r + 1e-9; W.near(x, y, r, (u, q) => { if (q < bd && W.foe(pi, u.p) && !u.ttl && shows(W, pi, u)) { bd = q; e = u; } }); return e; }
export const blastable = (W, pi, b) => !!b && b.k === 'b' && !b.dead && b.p >= 0 && W.foe(pi, b.p) && !BUILDINGS[b.t].trap && !BUILDINGS[b.t].spiky && !BUILDINGS[b.t].over && !BUILDINGS[b.t].flat && W.seen(pi, b);
// ---------- Befehl: null = angenommen, sonst der Grund ----------
export function mercCast(W, pi, a, L, x, y) {
  const k = a.k; if (!own(SKILL, k)) return 'no'; const A = SKILL[k], S = L.filter(u => u.t === k); if (!S.length) return 'no'; const R = S.filter(u => ready(W, u)); if (!R.length) return 'heroCd';
  if (!A.aim) { let n = 0, why = 'heroCd'; for (const u of R) { const w = fire(W, u, k); if (w) why = w; else n++; } return n ? null : why; }
  let e = null; if (A.aim === 'b') { e = W.id.get(a.b); if (!blastable(W, pi, e)) return 'mercBld'; x = e.cx; y = e.cy; } else if (A.aim === 'u') { e = a.b ? W.id.get(a.b) : preyAt(W, pi, x, y); if (!e || e.k !== 'u' || e.dead || e.in || e.ttl || !W.foe(pi, e.p) || !shows(W, pi, e)) return 'heroAim'; x = e.x; y = e.y; } else if (k !== 'falc' && !W.vis[pi][W.pf.cell(x, y)]) return 'dark'; else if (k === 'netz') e = preyAt(W, pi, x, y, A.rad);
  let u = null, bd = 1e18; for (const v of R) { const d = dist(v.x, v.y, x, y); if (d < bd) { bd = d; u = v; } }
  if (k === 'falc' && bd > A.r) { x = u.x + (x - u.x) / bd * A.r; y = u.y + (y - u.y) / bd * A.r; bd = A.r; }
  if (k !== 'sabot' && !a.q && bd <= A.r + .01) return fire(W, u, k, x, y, e); W._order(u, { k: 'cast', a: k, x, y, id: e ? e.id : 0, T: W.t + 600 }, !!a.q); return null;
}
// Die Fähigkeit wirkt. null = ausgeführt, sonst der Grund (dann läuft auch keine Abklingzeit)
function fire(W, u, k, x = u.x, y = u.y, e = null) {
  const A = SKILL[k], t = W.t, pi = u.p; if ((u.acd || 0) > t) return 'heroCd'; let n = 0;
  if (k === 'shwall') { if ((u.wac || 0) > t) return 'heroCd'; W.near(u.x, u.y, A.rad, v => { if (W.ally(pi, v.p) && !heavy(v)) v.wac = Math.max(v.wac || 0, t + A.time * HZ); }); }
  else if (k === 'medic') { W.near(u.x, u.y, A.rad, v => { if (!W.ally(pi, v.p) || heavy(v)) return; const m = W.P[v.p].st[v.t].hp; if (v.hp > m - .5 && !(v.tox > t)) return; v.hp = Math.min(m, v.hp + m * A.part); v.tox = 0; n++; }); if (!n) return 'mercWell'; }
  else if (k === 'houndm') { let f = null, bd = 1e9; W.near(u.x, u.y, A.r, (v, q) => { if (!W.foe(pi, v.p) || ship(v) || !shows(W, pi, v) || W.regOf(v) !== W.regOf(u)) return; const z = q - (UNITS[v.t].tags.includes('range') || v.t === 'worker' ? 30 : 0); if (z < bd) { bd = z; f = v; } }); if (!f) return 'mercNone'; const d = dist(u.x, u.y, f.x, f.y) || 1, X = (f.x - u.x) / d, Y = (f.y - u.y) / d; for (let i = 0; i < A.n0; i++) { const s = (i - 1) * .7, h = W._spawn('hound', pi, u.x + X * .7 - Y * s, u.y + Y * .7 + X * s); h.ttl = t + A.time * HZ; h.vx = X; h.vy = Y; h.o = { k: 'amove', x: f.x, y: f.y }; } x = f.x; y = f.y; }
  else if (k === 'falc') { const d = dist(u.x, u.y, x, y); zone(W).eyes.push({ p: pi, u: u.id, x, y, X: u.x, Y: u.y, t, a: t + Math.max(4, Math.round(d / 16 * HZ)), T: t + Math.round(d / 16 * HZ) + A.time * HZ }); }
  else if (k === 'netz') { W.near(x, y, A.rad, v => { if (!W.foe(pi, v.p) || heavy(v) || v.on || UNITS[v.t].tags.includes('ele')) return; v.net = Math.max(v.net || 0, t + A.time * HZ); v.mv = null; n++; }); if (!n) return 'heroAim'; }
  else if (k === 'rauch') zone(W).clouds.push({ p: pi, x, y, t, T: t + 6 + A.time * HZ });
  else if (k === 'bounty') { e.kgt = t + A.time * HZ; e.kgp = pi; }
  if (A.aim && (x !== u.x || y !== u.y)) { u.vx = x - u.x; u.vy = y - u.y; } u.acd = t + skillCd(k); W.ev.push(['merc', pi, u.id, k, u.x, u.y, x, y, e ? e.id : 0]); return null;
}
// ---------- Auftrag 'cast': hingehen, bis das Ziel in Reichweite ist, dann wirken ----------
export function castStep(W, u, o, spd) {
  const A = SKILL[o.a]; if (!A || W.t > o.T || (u.acd || 0) > W.t) return W._next(u); let e = o.id ? W.id.get(o.id) : null;
  if (o.a === 'sabot') return plant(W, u, o, e, spd); if (o.id && (!e || e.in || !shows(W, u.p, e))) { if (A.aim === 'u') return W._next(u); e = null; o.id = 0; } if (e) { o.x = e.x; o.y = e.y; }
  if (dist(u.x, u.y, o.x, o.y) > A.r - .1) { u.act = 0; if (W.go(u, o.x, o.y, A.r * .85, null, spd) && dist(u.x, u.y, o.x, o.y) > A.r) W._next(u); return; }
  u.mv = null; fire(W, u, o.a, o.x, o.y, e); W._next(u);
}
function plant(W, u, o, b, spd) {
  const A = SKILL.sabot; if (!b || b.dead || !W.foe(u.p, b.p)) return W._next(u); if (!o.w) { u.act = 0; if (!W.go(u, b.cx, b.cy, A.r, box(b), spd)) return; if (u.jam === W.t || edge(u.x, u.y, b) > A.r + .4) return W._next(u); o.w = W.t; }
  u.mv = null; u.act = 2; u.vx = b.cx - u.x; u.vy = b.cy - u.y; if ((W.t - o.w) % 8 === 0) W.ev.push(['hit', u.id, b.id, 0]); if (W.t - o.w < A.plant * HZ) return;
  const x = u.x + (clamp(u.x, b.x * C, (b.x + b.w) * C) - u.x) * .6, y = u.y + (clamp(u.y, b.y * C, (b.y + b.h) * C) - u.y) * .6; zone(W).bombs.push({ p: u.p, u: u.id, b: b.id, x, y, t: W.t, T: W.t + A.fuse * HZ, df: 0 }); u.acd = W.t + skillCd('sabot'); W.ev.push(['merc', u.p, u.id, 'sabot', u.x, u.y, x, y, b.id]);
  // Nach dem Legen geht er in Deckung, wenn nichts anderes befohlen ist
  if (!u.q.length) { const d = dist(b.cx, b.cy, u.x, u.y) || 1, q = W.reachable(u, clamp(u.x + (u.x - b.cx) / d * 6, 1, W.N * C - 1), clamp(u.y + (u.y - b.cy) / d * 6, 1, W.N * C - 1)); u.q.push({ k: 'move', x: q[0], y: q[1] }); } W._next(u);
}
// Im Netz: kann nicht laufen, nur zuschlagen oder schießen, was in Reichweite ist
export function pinned(W, u, s, d) { u.mv = null; u.act = 0; if (d.atk && u.t !== 'worker') { const e = W._target(u, s, d, Math.max(s.rng, 1.4)); if (e) W._fight(u, e, s, false); } return true; }
// ---------- Schaden: Schildwall, Steckbrief, Rauch. 1 = nichts davon wirkt ----------
const fog = (W, x, y) => { for (const c of W.mz.clouds) if (W.t >= c.t + 6 && dist(c.x, c.y, x, y) < SKILL.rauch.rad) return true; return false; };
export function mercWard(W, e, a, s, sg) { let k = e.wac > W.t ? WALLED : e.wal > W.t ? GUARD : 1; if (e.kgt > W.t) k *= 1 + SKILL.bounty.more; if (W.mz && W.mz.clouds.length && a.rng && !a.area && !sg && (fog(W, e.x, e.y) || (s.x != null && fog(W, s.x, s.y)))) k *= SMOKE; return k; }
// Ein Gesuchter fällt: Gold für den, der den Steckbrief ausgesetzt hat. Hunde zählen nicht als Verlust
export function mercFell(W, u) { if (u.ttl) W.P[u.p].sum.lost--; if (u.kgt > W.t) { const p = W.P[u.kgp]; if (p && p.alive && W.foe(u.kgp, u.p)) { const g = Math.round(clamp(worth(UNITS[u.t].cost) * .35, 15, 90)); p.res[2] += g; p.sum.got[2] += g; W.ev.push(['bounty', u.kgp, u.x, u.y, g]); } } }
// Wer am Ende eines Falkenflugs etwas sieht: see(x, y, Zellen) aus _fog
export function mercSight(W, T, see) { for (const q of W.mz.eyes) if (W.t >= q.a && W.kin(T, W.P[q.p].team)) see(Math.floor(q.x / C), Math.floor(q.y / C), SKILL.falc.rad / C); }
// ---------- Jeder Takt ----------
export function mercTick(W) {
  const t = W.t, five = t % 5 === 0; if (five) for (const u of W.U) { if (u.dead) continue; if (u.t === 'shwall' && !u.in) W.near(u.x, u.y, AURA, v => { if (v !== u && W.ally(u.p, v.p) && !heavy(v)) v.wal = t + 7; }); if (u.ttl && t >= u.ttl) leave(W, u); }
  const Z = W.mz; if (!Z) return; Z.clouds = Z.clouds.filter(c => t < c.T); Z.eyes = Z.eyes.filter(c => t < c.T);
  if (five) for (const q of Z.eyes) if (t >= q.a) { const bit = 1 << W.P[q.p].team, r = SKILL.falc.rad; for (const b of W.B) if (BUILDINGS[b.t].trap && !b.dead && W.foe(q.p, b.p) && dist(b.cx, b.cy, q.x, q.y) < r) b.sn = (b.sn || 0) | bit; for (const c of W.chests) if (c.hid && !c.got && dist(c.x, c.y, q.x, q.y) < r) c.seen = (c.seen || 0) | bit; }
  if (Z.bombs.length) { const L = Z.bombs; Z.bombs = []; for (const m of L) { if (five) { let k = 0; W.near(m.x, m.y, 1.9, v => { if (v.t === 'worker' && W.foe(m.p, v.p)) k++; }); m.df = k ? m.df + 5 : 0; if (m.df >= 20) { W.ev.push(['defuse', m.x, m.y, m.b, m.p]); continue; } } if (t < m.T) Z.bombs.push(m); else blow(W, m); } }
  if (!Z.eyes.length && !Z.clouds.length && !Z.bombs.length) W.mz = null;
}
function blow(W, m) {
  const A = SKILL.sabot, b = W.id.get(m.b), L = []; W.ev.push(['boom', m.x, m.y, 'sabot']); W.near(m.x, m.y, A.rad, u => { if (W.foe(m.p, u.p)) L.push(u); }); for (const u of L) W._harm(u, A.burst, m.p, 1);
  if (b && b.k === 'b' && !b.dead) { W._harm(b, BUILDINGS[b.t].wall ? A.wall : A.dmg, m.p); if (!b.dead) W._kindle(b, m.p, .4); }
}
function leave(W, u) { if (u.in) { const b = W.id.get(u.in); if (b?.inn) b.inn = b.inn.filter(i => i !== u.id); } if (u.gr) W._leave(u); W._drop(u); u.dead = true; W.id.delete(u.id); W.ev.push(['whistle', u.x, u.y]); }
export function mercSum(W, m) { for (const u of W.U) { if (u.acd) m(u.acd); if (u.wac) m(u.wac); if (u.net) m(u.net + 3); if (u.kgt) m(u.kgt + 5); if (u.ttl) m(u.ttl + 7); } const Z = W.mz; if (Z) { for (const q of Z.eyes) { m(q.x); m(q.y); m(q.T); } for (const q of Z.clouds) { m(q.x); m(q.y); m(q.T); } for (const q of Z.bombs) { m(q.x); m(q.y); m(q.T + q.df); } } }
export function mercLoad(W, s) { W.mz = s.mz || null; }

// ---------- Computergegner ----------
// Anwerben: von den Helfern (Feldarzt, Falkner, Saboteur, Rauchgrenadier) höchstens ein paar, und erst, wenn genug Kämpfer da sind, denen sie nützen
const FEW = { medic: 2, falc: 1, sabot: 2, rauch: 2 };
export function wanted(X, k) { if (!own(FEW, k)) return true; const q = X.W.squad(X.p, k); let n = 0; for (const u of X.army) if (u.t === k) n++; return n < FEW[k] * q && X.army.length >= (k === 'falc' ? 4 : 8); }
// So viel Gold soll nach dem Anwerben ohne Not übrig bleiben
export const spare = k => (isSkilled(k) ? 900 : 1500);
// Einsetzen: gleiche Befehle wie ein Mensch, nur gesehene Feinde. Leicht nutzt nur, was ohne Ziel auskommt, und denkt seltener daran
export function mercAi(X) {
  const { W, p, A, me } = X, L = X.army.filter(u => isSkilled(u.t) && !u.in && ready(W, u)); defend(X); if (!L.length || (p.ai < 1 && (W.t / 10 | 0) % 3)) return;
  for (const u of L) {
    const S = SKILL[u.t]; if (p.ai < 1 && S.aim) continue; const F = [], R = Math.max(S.r || 0, 9) + 4; let mine = 0, gap = 0, hurt = 0, close = 0; if (u.t !== 'falc') W.near(u.x, u.y, Math.min(R, 18), (v, q) => { if (W.foe(me, v.p)) { if (shows(W, me, v) && !v.ttl) { F.push(v); if (q < 49 && fights(v)) close++; } } else if (W.ally(me, v.p) && !heavy(v)) { if (q < 25) { const m = W.P[v.p].st[v.t].hp, z = m - v.hp; if (z > m * .2) { hurt++; gap += Math.min(z, m * .3); } } if (q < 20 && fights(v)) mine++; } });
    const go = more => W.act(me, { c: 'merc', k: u.t, u: [u.id], ...more }), troop = F.filter(fights);
    if (u.t === 'shwall') { if (close > 2 && mine > 2) go(); }
    else if (u.t === 'medic') { if (hurt > 2 || gap > 130) go(); }
    else if (u.t === 'houndm') { if (F.filter(v => !heavy(v) && dist(v.x, v.y, u.x, u.y) < 14).length > 1) go(); }
    else if (u.t === 'netz') { let b = null, bs = 1.5; for (const v of troop) { if (heavy(v) || v.on || v.net > W.t || dist(v.x, v.y, u.x, u.y) > S.r + 1.5) continue; let n = 0; for (const w of troop) if (!heavy(w) && dist(v.x, v.y, w.x, w.y) < S.rad) n += UNITS[w.t].tags.includes('cav') ? 2 : 1; if (n > bs) { bs = n; b = v; } } if (b) go({ x: b.x, y: b.y }); }
    else if (u.t === 'rauch') { const G = troop.filter(v => UNITS[v.t].rng && !heavy(v)); if (G.length < 3 || mine < 2) continue; let b = null, bn = 2; for (const v of G) { if (dist(v.x, v.y, u.x, u.y) > S.r + 2) continue; let n = 0; for (const w of G) if (dist(v.x, v.y, w.x, w.y) < S.rad) n++; if (n > bn && !W.mz?.clouds.some(c => dist(c.x, c.y, v.x, v.y) < S.rad)) { bn = n; b = v; } } if (b) go({ x: b.x, y: b.y }); }
    else if (u.t === 'bounty') { let b = null, bs = 110; for (const v of troop) { if (ship(v) || v.kgt > W.t || dist(v.x, v.y, u.x, u.y) > S.r) continue; const s = Math.min(v.hp, 400) * .5 + worth(UNITS[v.t].cost) * .5; if (s > bs) { bs = s; b = v; } } if (b) go({ x: b.x, y: b.y, b: b.id }); }
    else if (u.t === 'sabot') { let b = null, bs = 1e9; if (A.st !== 'attack' && !X.foot) continue; for (const e of W.B) { if (!blastable(W, me, e) || W.reg[W.pf.cell(u.x, u.y)] !== X.reg && !W.touches(u, box(e))) continue; const d = edge(u.x, u.y, e), B = BUILDINGS[e.t]; if (d > 26 || !W.touches(u, box(e)) || W.mz?.bombs.some(m => m.b === e.id && m.p === me)) continue; const s = d - (B.arrows || B.gun ? 14 : B.gate ? 12 : ['barracks', 'range', 'stable', 'siege', 'hall', 'castle'].includes(e.t) ? 8 : 0) + (B.wall && !B.gate ? 14 : 0); if (s < bs) { bs = s; b = e; } } if (b) go({ b: b.id }); }
    else if (u.t === 'falc') { const t = X.threat || (A.st === 'attack' ? A.tgt : null); let x, y; if (t) { x = t.x; y = t.y; } else { if ((W.t + u.id * 13) % 900 > 60) continue; const a = hash(W.t, u.id, 5) * TAU; x = clamp(u.x + cos(a) * 42, 6, W.N * C - 6); y = clamp(u.y + sin(a) * 42, 6, W.N * C - 6); } if (!t || dist(u.x, u.y, x, y) < S.r + 8 && W.vis[me][W.pf.cell(x, y)] !== 2) go({ x, y }); }
  }
}
// Eine Lunte brennt am eigenen Gebäude: die zwei nächsten Siedler treten sie aus
function defend(X) { const { W, p, me } = X; if (p.ai < 1 || !W.mz) return; for (const m of W.mz.bombs) { const b = W.id.get(m.b); if (!b || b.p !== me || m.ask === me) continue; m.ask = me; const L = X.work.filter(u => !u.in && dist(u.x, u.y, m.x, m.y) < 16).sort((a, c) => dist(a.x, a.y, m.x, m.y) - dist(c.x, c.y, m.x, m.y) || a.id - c.id).slice(0, 2); if (L.length) W.act(me, { c: 'move', u: L.map(u => u.id), x: m.x, y: m.y }); } }
