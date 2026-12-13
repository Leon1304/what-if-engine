// Eonvale – Spiellogik ohne Grafik, DOM und Netz. Läuft beim Host (bzw. solo); Gäste zeigen nur den Stand an.
// Liefert nur Ids und Zahlen, Texte stehen in lang.js. Alles, was ein Mitspieler auslöst, geht durch act() und wird dort geprüft.
// v2: Gebäude werden auf dem Raster platziert (grid.js) und ausgebaut statt vermehrt; jede Stufe bekommt eine zufällige Variante. Jeder Bewohner ist eine
// Person mit Talent und Aufgabe, Spieler arbeiten nach einem Klick dauerhaft weiter (p.work). Ereignisse: events.js, Überfälle: raid.js.
// v3: Waren, Baumaterial und Verpflegung werden getragen (haul.js), gebaut wird mit der Zeit, das Tal wird Gebiet für Gebiet erschlossen (S.land, S.claim).
import { EV, AGE_EV, THREAT, BUFF, opts, choose, win, fail, start } from './events.js';
import { RAID, HERO, maxHp, startRaid, raidStep } from './raid.js';
import { PLOT, SECT, check, auto, cells, sector, roadPath, paveable, taken, H, W } from './grid.js';
import { haul, produce, build, sites, plan, drop, wanted, idle, scarce, fed, input, FEED, PRIOS } from './haul.js';
export { EV, THREAT, BUFF } from './events.js';
export { RAID, maxHp } from './raid.js';
export { PLOT, SECT } from './grid.js';
export { sites, wanted, idle, cap, fed, stall, input, carriers, donkeys, armsCap, WORKS, feedRes, load as loadSize, PRIOS } from './haul.js';
export const SAVE_VERSION = 3;
// RFROM: ab welchem Zeitalter es die Ware gibt
// Pausen zwischen Überfällen in Sekunden (Leons Vorgabe: eher selten). first = erster im Tal, age = erster im neuen Zeitalter, dazu 0 bis vary
export const RAIDS = { first: 270, age: 210, won: 280, lost: 360, vary: 70 };
export const RES = ['food', 'wood', 'stone', 'know', 'flour', 'bread', 'ore', 'tools', 'plank', 'arms'], RFROM = { food: 0, wood: 0, stone: 0, know: 0, arms: 0, plank: 1, flour: 2, bread: 2, ore: 2, tools: 2 };
export const goods = S => RES.filter(r => RFROM[r] <= S.age);
export const ROLES = ['harvest', 'craft', 'wisdom', 'spirit'];
export const PATHS = ['trade', 'lore', 'war'];
export const HEIRLOOMS = ['flint', 'coin', 'book'];
export const COLORS = ['#e4572e', '#2e86de', '#f2b705', '#8e44ad', '#17a589', '#e84393'];
export const AGES = 3, MAX_PLAYERS = 6, OFFLINE_FULL = 600, RATE = 3, VARIANTS = 12;   // VARIANTS: Vielfaches von 2, 3 und 4; die Szene rechnet modulo
export const CALLS = ['food', 'wood', 'stone', 'monument', 'event', 'thanks', 'brb'];

// Gebäude. cost = Preis beim Platzieren je Zeitalter, grow = Aufschlag je Stufe (Häuser: je Haus-Stufe im ganzen Dorf)
export const SITE = {
  home:   { from: 0, max: 3, cap: [[2, 3, 4], [3, 5, 7], [6, 9, 12]], cost: [{ wood: 12 }, { wood: 60, stone: 30 }, { wood: 330, stone: 200 }], grow: 1.15 },
  food:   { from: 0, max: 3, job: 'food', cost: [{ wood: 16 }, { wood: 200 }, { wood: 1200, stone: 400 }], grow: 2.2 },
  wood:   { from: 0, max: 3, job: 'wood', cost: [{ stone: 12 }, { stone: 150, wood: 80 }, { stone: 900, wood: 500 }], grow: 2.2 },
  stone:  { from: 0, max: 3, job: 'stone', cost: [{ wood: 20 }, { wood: 240 }, { wood: 1400 }], grow: 2.2 },
  know:   { from: 0, max: 3, job: 'know', cost: [{ wood: 16, stone: 16 }, { wood: 180, stone: 180 }, { wood: 900, stone: 1100 }], grow: 2.2 },
  tower:  { from: 0, max: 3, cost: [{ wood: 26, stone: 14 }, { wood: 160, stone: 220 }, { wood: 700, stone: 1200 }], grow: 1.5 },
  mill:   { from: 2, max: 3, job: 'mill', cost: [null, null, { wood: 420, stone: 200 }], grow: 2 },
  bakery: { from: 2, max: 3, job: 'bakery', cost: [null, null, { wood: 300, stone: 330 }], grow: 2 },
  mine:   { from: 2, max: 3, job: 'mine', cost: [null, null, { wood: 560 }], grow: 2 },
  smith:  { from: 2, max: 3, job: 'smith', cost: [null, null, { stone: 460, wood: 260 }], grow: 2 },
  saw:    { from: 1, max: 3, job: 'saw', cost: [null, { wood: 130, stone: 70 }, { wood: 700, stone: 400 }], grow: 2 },
  arms:   { from: 0, max: 3, job: 'arms', cost: [{ wood: 18, stone: 12 }, { wood: 150, stone: 150 }, { wood: 700, stone: 800 }], grow: 2 },
  store:  { from: 0, max: 3, cost: [{ wood: 18 }, { wood: 150, stone: 50 }, { wood: 700, stone: 400 }], grow: 1.8 },
};
// Bauzeit (Arbeit) je Zeitalter und Stufe; Fuhren Material je Stufe
const EFFORT = [3.2, 9, 26], LEVEL = [1, 1.6, 2.4], LOADS = [3, 4, 6], MLOADS = [8, 10, 12, 14];
// Neues Gebiet erschließen: drei Wege. build = Material, lore = gute Worte und Geschenke, war = bewaffnet. Jedes weitere Gebiet kostet mehr.
export const CLAIM = { build: [{ wood: 34, stone: 20 }, { wood: 360, stone: 300 }, { wood: 1700, stone: 1500 }], lore: [{ know: 34, food: 40 }, { know: 260, food: 420 }, { know: 1500, bread: 320 }], war: [{ arms: 3, food: 24 }, { arms: 5, food: 240 }, { arms: 8, bread: 160 }] }, WAYS = Object.keys(CLAIM), SETTLE = [2, 3, 3];
export const ROAD = [{ stone: 2 }, { stone: 16 }, { stone: 70 }];      // Steinstraße je Zelle
export const SITES = ['home', 'store', 'food', 'wood', 'stone', 'know', 'arms', 'saw', 'mill', 'bakery', 'mine', 'smith', 'tower'], CAMP = 4;             // CAMP: so viele schlafen immer am Dorfplatz
export const JOBS = ['food', 'wood', 'stone', 'know', 'saw', 'mill', 'bakery', 'mine', 'smith', 'arms', 'build', 'guard', 'archer', 'scout'];
// Talente: +50 % in diesen Aufgaben
export const TALENTS = { food: ['food', 'mill', 'bakery'], wood: ['wood', 'saw'], stone: ['stone', 'mine'], know: ['know'], build: ['build', 'smith', 'arms'], guard: ['guard', 'archer', 'scout'] };
const TKEYS = ['food', 'wood', 'stone', 'know', 'build', 'guard'];

export const TECH = {
  handaxe:  { age: 0, cost: 10 },
  spear:    { age: 0, cost: 26 },
  embers:   { age: 0, cost: 40 },
  speech:   { age: 0, cost: 60 },
  farming:  { age: 0, cost: 140, req: true },
  plough:   { age: 1, cost: 220 },
  bronze:   { age: 1, cost: 360 },
  writing:  { age: 1, cost: 520 },
  coins:    { age: 1, cost: 700 },
  masonry:  { age: 1, cost: 1300, req: true },
  rotation: { age: 2, cost: 1700 },
  wheel:    { age: 2, cost: 2400 },
  guilds:   { age: 2, cost: 3400 },
  print:    { age: 2, cost: 4600 },
  steam:    { age: 2, cost: 10000, req: true },
};
// Großes Bauwerk je Zeitalter: erst bezahlen, dann anpacken (Spieler + Bauleute)
export const MON = [
  { id: 'circle', stages: [{ cost: { wood: 70, stone: 95 }, work: 110 }] },
  { id: 'temple', stages: [{ cost: { wood: 700, plank: 150, stone: 1000, food: 500 }, work: 220 }, { cost: { wood: 700, plank: 600, stone: 2000, food: 900 }, work: 330 }] },
  { id: 'great', stages: [
    { cost: { stone: 2600, wood: 1500, plank: 500, bread: 260 }, work: 400 },
    { cost: { stone: 4600, plank: 900, bread: 800, tools: 160 }, work: 520 },
    { cost: { stone: 6500, plank: 2600, tools: 380 }, work: 650 },
    { cost: { bread: 2400, tools: 600, know: 1800 }, work: 800 }] },
];
export const NEED_POP = [14, 30, 60];

export const YIELD = { food: [.42, 1.15, 2.3], wood: [.36, 1, 2.6], stone: [.29, .82, 2.2], know: [.14, .44, 1.1], mill: [0, 0, 3.2], bakery: [0, 0, 2.8], mine: [0, 0, 1.2], smith: [0, 0, .9], saw: [0, .8, 2], arms: [.035, .035, .035], build: [.16, .3, .42], guard: [0, 0, 0], archer: [0, 0, 0], scout: [0, 0, 0] };
const HAND = [1, 4, 14];
export const NODE_RES = { food: 'food', wood: 'wood', stone: 'stone', know: 'know', mill: 'flour', bakery: 'bread', mine: 'ore', smith: 'tools', saw: 'plank', arms: 'arms' };
const ROLE_AREA = { harvest: ['food', 'mill', 'bakery'], craft: ['wood', 'stone', 'mine', 'smith', 'saw', 'arms', 'build', 'monument'], wisdom: ['know'], spirit: ['event', 'guard'] };
export const ABILITY_CD = 120, FEST_CD = 120, TICK_MAX = 5, CALM = 20;

const num = (v, d = 0) => (Number.isFinite(+v) ? +v : d);
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
const hash = s => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } h ^= h >>> 15; h = Math.imul(h, 2246822507); h ^= h >>> 13; return h >>> 0; };
const pickVar = rnd => Math.floor(rnd() * VARIANTS);

// ---------- Bewohner ----------
export const talent = (S, f) => TKEYS[hash(S.code + '.' + S.run + '.' + f.i) % TKEYS.length];
export const nameIx = (S, f) => hash('n' + S.code + S.run + f.i);                                   // Name und Aussehen: lang.js bzw. scene.js rechnen modulo
export const skilled = (S, f, j) => !!TALENTS[talent(S, f)]?.includes(j);
export const free = S => S.folk.filter(f => !f.j && !f.w).length, wounded = S => S.folk.filter(f => f.w > 0).length;
function count(S) { for (const j of JOBS) S.jobs[j] = 0; S.eff = {}; for (const f of S.folk) if (f.j) { S.jobs[f.j]++; if (!f.w) S.eff[f.j] = (S.eff[f.j] || 0) + (skilled(S, f, f.j) ? 1.5 : 1); } S.pop = S.folk.length; }
// Nach Zerstörung oder Zeitsprung: überzählige Leute freistellen
function fit(S) { const used = {}; for (const f of S.folk) if (f.j && (used[f.j] = (used[f.j] || 0) + 1) > slots(S, f.j)) put(S, f, ''); count(S); }
function addFolk(S, n = 1) { while (n-- > 0) S.folk.push({ i: S.uid++, j: '' }); count(S); if (S.auto) assignFree(S); }

export function create(code, now = Date.now(), heirlooms = [], run = 1, rnd = Math.random) {
  const S = { v: SAVE_VERSION, code, rev: 0, run, last: now, time: 0, age: 0, res: {}, net: {}, road: [], land: [0], claim: null, trip: [], dk: [], lag: 0, prio: 'mix', pop: 3, folk: [], uid: 0, popT: 0, fire: 70, jobs: {}, eff: {}, auto: false, b: [], bid: 1, bv: 0, tech: [], paths: [], heirlooms: [...heirlooms],
    mon: { stage: 0, paid: false, work: 0, done: false }, fest: 0, festJoin: 0, festIds: [], festCd: 0, cd: {}, foray: 0, buff: {}, raid: null, raidT: RAIDS.first, raidN: 0, raidLast: '', ev: null, evT: 32, evLast: [], evN: 0, vote: null, over: false, players: {}, log: [], logN: 0 };
  for (const r of RES) S.res[r] = 0;
  S.res.food = 8; S.res.wood = 6; S.res.arms = 2; addFolk(S, 3);
  if (heirlooms.includes('book')) S.tech.push('handaxe', 'speech');
  return S;
}

// Fremde oder alte Stände reparieren: unbekannte Ids fallen weg, Zahlen werden begrenzt. v1 (viele Gebäude) wird auf Ausbaustufen umgerechnet.
export function load(raw) {
  if (!raw || typeof raw !== 'object' || !(num(raw.v) >= 1) || num(raw.v) > SAVE_VERSION || !/^[A-Z2-9]{5}$/.test(raw.code)) return null;
  const S = create(raw.code, num(raw.last, Date.now()), (Array.isArray(raw.heirlooms) ? raw.heirlooms : []).filter(h => HEIRLOOMS.includes(h)).slice(0, 50), clamp(num(raw.run, 1) | 0, 1, 999), () => .4);
  S.rev = Math.max(0, num(raw.rev) | 0); S.time = Math.max(0, num(raw.time)); S.age = clamp(num(raw.age) | 0, 0, AGES - 1); S.over = !!raw.over;
  for (const r of RES) S.res[r] = clamp(num(raw.res?.[r]), 0, 1e12); S.land = null;      // Gebiet steht weiter unten; bis dahin gilt die ganze Karte
  const pop = clamp(num(raw.pop, 3) | 0, 1, 200), okJob = j => JOBS.includes(j) && (!SITE[j] || SITE[j].from <= S.age);
  if (num(raw.v) === 1) {                                     // alt: viele gleiche Gebäude ohne Ort → je Typ eines, passend gestellt, Stufe nach Anzahl
    let k = 0; const put = (t, l) => { const b = auto(S, t, () => (k++ * .37) % 1); if (b) { S.b.push({ id: S.bid++, ...b, l: clamp(l, 1, 3), v: k % VARIANTS, hp: 0, d: 0 }); S.b.at(-1).hp = maxHp(S, S.b.at(-1)); } }, n = t => num(raw.bld?.[t]);
    for (let i = 0; i < Math.min(8, n('home')); i++) put('home', 1 + (n('home') > 8 + i) + (n('home') > 11 + i)); for (const t of ['food', 'wood', 'stone', 'know', 'mill', 'bakery', 'mine', 'smith']) if (n(t) > 0 && SITE[t].from <= S.age) put(t, Math.ceil(n(t) * 3 / { food: 8, wood: 6, stone: 6, know: 6, mill: 3, bakery: 3, mine: 3, smith: 3 }[t]));
    S.folk = []; S.uid = 0; for (const j of JOBS) for (let i = 0; i < clamp(num(raw.jobs?.[j]), 0, 90); i++) S.folk.push({ i: S.uid++, j }); while (S.folk.length < pop) S.folk.push({ i: S.uid++, j: '' }); S.folk.length = Math.max(1, Math.min(S.folk.length, 180)); S.auto = raw.auto !== false;
  } else {
    const ids = new Set(), used = new Set(), n = {}; for (const q of (Array.isArray(raw.b) ? raw.b : []).slice(0, 40)) {       // Ort muss auf der Karte liegen und frei sein; die Platzregel selbst wird nicht erneut geprüft (Karten-Updates)
      if (!q || !has(SITE, q.t) || SITE[q.t].from > S.age || (n[q.t] || 0) >= PLOT[q.t].n || !Number.isInteger(q.id) || ids.has(q.id)) continue; const b = { id: q.id, t: q.t, x: num(q.x) | 0, y: num(q.y) | 0, r: (num(q.r) | 0) & 3, l: clamp(num(q.l, 1) | 0, 1, SITE[q.t].max), v: clamp(num(q.v) | 0, 0, VARIANTS - 1), hp: 0, d: q.d ? 1 : 0, ...(q.e ? { e: 1 } : {}) };
      const why = check({ b: S.b }, b); if (['water', 'reserved', 'hill', 'taken', 'rock'].includes(why)) { const a = auto(S, b.t); if (!a) continue; Object.assign(b, a); } b.hp = b.d ? 0 : clamp(num(q.hp, 1e9), 1, maxHp(S, b)); if (num(q.o) > 0) b.o = clamp(num(q.o), 0, 1e9); if (num(q.u, -1) >= 0) b.u = clamp(num(q.u), 0, 1); if (q.i && typeof q.i === 'object') { b.i = {}; for (const r of RES) if (num(q.i[r]) > 0) b.i[r] = clamp(num(q.i[r]), 0, 1e9); } const c = yard(q.c); if (c && !(c.up === 1 && b.l >= SITE[b.t].max) && (c.up === 2) === !!b.d) b.c = c; ids.add(b.id); n[b.t] = (n[b.t] || 0) + 1; S.b.push(b);
    } S.bid = S.b.reduce((a, b) => Math.max(a, b.id + 1), num(raw.bid, 1) | 0); S.bv = num(raw.bv) | 0;
    const seen = new Set(); S.folk = (Array.isArray(raw.folk) ? raw.folk : []).filter(f => f && Number.isInteger(f.i) && f.i >= 0 && f.i < 1e6 && !seen.has(f.i) && seen.add(f.i)).slice(0, 180).map(f => ({ i: f.i, j: okJob(f.j) ? f.j : '', ...(f.w > 0 ? { w: clamp(num(f.w), 0, 120) } : {}), ...(f.a && okJob(f.j) && ARMED.includes(f.j) ? { a: 1 } : {}), ...(Number.isInteger(f.at) && f.at ? { at: f.at } : {}) })); S.uid = S.folk.reduce((a, f) => Math.max(a, f.i + 1), num(raw.uid) | 0);
    while (S.folk.length < 1) S.folk.push({ i: S.uid++, j: '' }); S.auto = !!raw.auto;
  }
  // Gebiet: Stände vor Version 3 behalten alles Land, auf dem schon etwas steht oder stehen musste
  const land = new Set([0]); if (num(raw.v) >= 3) { for (const s of Array.isArray(raw.land) ? raw.land : []) if (SECT[s]) land.add(s); } else { if (S.age || raw.mon?.paid || raw.mon?.done) land.add(MONSECT[0]); for (let a = 1; a <= S.age; a++) if (a < S.age || raw.mon?.paid || raw.mon?.done || num(raw.mon?.stage)) land.add(MONSECT[a]); if (raw.mon?.paid || raw.mon?.done) land.add(MONSECT[S.age]); S.res.arms = 4 + S.age * 3; if (S.age) S.res.plank = [0, 200, 1500][S.age]; for (const f of S.folk) if (ARMED.includes(f.j)) f.a = 1; }
  for (const b of S.b) for (const [i, j] of cells(b)) land.add(sector(i, j)); S.land = [...land].sort(); if (PRIOS.includes(raw.prio)) S.prio = raw.prio;
  const occ = taken(S); S.road = [...new Set(Array.isArray(raw.road) ? raw.road : [])].filter(n => Number.isInteger(n) && n >= 0 && n < W * H && paveable(S, n % W, n / W | 0, occ)).slice(0, 400);
  const cl = raw.claim, cc = yard(cl?.c); if (cc && SECT[cl.s]?.post && !land.has(cl.s)) S.claim = { s: cl.s, w: WAYS.includes(cl.w) ? cl.w : 'build', c: cc };
  for (const r of RES) if (num(raw.net?.[r])) S.net[r] = clamp(num(raw.net[r]), -1e9, 1e9); S.lag = clamp(num(raw.lag), 0, 50);
  fit(S);
  S.fire = clamp(num(raw.fire, 50), 0, 100); S.tech = [...new Set((Array.isArray(raw.tech) ? raw.tech : []).filter(t => has(TECH, t)))];
  S.paths = (Array.isArray(raw.paths) ? raw.paths : []).filter(p => PATHS.includes(p)).slice(0, 2);
  const st = MON[S.age].stages; S.mon = { stage: clamp(num(raw.mon?.stage) | 0, 0, st.length - 1), paid: !!raw.mon?.paid, work: Math.max(0, num(raw.mon?.work)), done: !!raw.mon?.done }; if (S.mon.paid && !S.mon.done) S.mon.c = yard(raw.mon.c) || { ...yardFor(st[S.mon.stage].cost, MLOADS[S.mon.stage] - 2 * (S.age === 0), st[S.mon.stage].work), k: MLOADS[S.mon.stage], w: Math.min(st[S.mon.stage].work, S.mon.work) };
  for (const k of ['fest', 'festJoin', 'festCd', 'foray']) S[k] = clamp(num(raw[k]), 0, 600);
  for (const p of PATHS) if (raw.cd?.[p] > 0) S.cd[p] = clamp(num(raw.cd[p]), 0, 600);
  for (const b in BUFF) if (raw.buff?.[b] > 0) S.buff[b] = clamp(num(raw.buff[b]), 0, 600);
  S.evLast = (Array.isArray(raw.evLast) ? raw.evLast : []).filter(k => has(EV, k)).slice(-4); S.evN = Math.max(0, num(raw.evN) | 0); S.evT = clamp(num(raw.evT, 50), 5, 200); S.raidT = clamp(num(raw.raidT, 120), 45, 600); S.raidN = clamp(num(raw.raidN) | 0, 0, 99); S.raidLast = String(raw.raidLast || '').slice(0, 12);
  for (const [id, p] of Object.entries(raw.players || {}).slice(0, 40)) if (okId(id) && p && typeof p === 'object')
    S.players[id] = { name: cleanName(p.name), role: ROLES.includes(p.role) ? p.role : 'harvest', color: COLORS.includes(p.color) ? p.color : COLORS[0], on: false, work: null, hits: Math.max(0, num(p.hits)), built: Math.max(0, num(p.built)), seen: num(p.seen), ...(Number.isInteger(p.at) ? { at: p.at } : {}) };
  // Unterwegs: Was getragen wurde, liegt nach dem Laden im Lager; Baumaterial liefern die Träger einfach noch einmal. mirror() übernimmt die Fuhren unverändert.
  if (num(raw.v) >= 3) for (const t of (Array.isArray(raw.trip) ? raw.trip : []).slice(0, 200)) if (t && RES[t.r] && num(t.n) > 0) drop(S, { p: t.p, s: t.s, r: t.r, n: clamp(num(t.n), 0, 1e9) });
  S.log = (Array.isArray(raw.log) ? raw.log : []).filter(l => l && typeof l.k === 'string').slice(-60).map(l => ({ n: num(l.n), at: num(l.at), k: l.k.slice(0, 24), who: cleanName(l.who || ''), a: String(l.a ?? '').slice(0, 24), v: num(l.v) }));
  S.logN = Math.max(0, num(raw.logN));
  return S;
}
// Baustelle prüfen bzw. anlegen: q = Waren je Fuhre, k = geliefert, w = gebaut, W = Arbeit, up = 0 neu / 1 Ausbau / 2 Wiederaufbau, v = künftige Variante
function yard(c) { if (!c || typeof c !== 'object' || !(num(c.W) > 0)) return null; const q = (Array.isArray(c.q) ? c.q : []).filter(r => RES[r]).slice(0, 24); return { q, k: clamp(num(c.k), 0, q.length), w: clamp(num(c.w), 0, num(c.W)), W: clamp(num(c.W), .1, 1e6), up: clamp(num(c.up) | 0, 0, 2), ...(c.v != null ? { v: clamp(num(c.v) | 0, 0, VARIANTS - 1) } : {}) }; }
const yardFor = (cost, n, W, up = 0, v) => ({ q: plan(cost, n), k: 0, w: 0, W, up, ...(v != null ? { v } : {}) });
const effort = (S, b, l) => EFFORT[S.age] * LEVEL[l - 1] * Math.sqrt(PLOT[b.t].s[0] * PLOT[b.t].s[1]) / 2;
// Stand des Hosts beim Gast: wie load(), dazu alles, was nur im laufenden Spiel gilt
export function mirror(raw) {
  const S = load(raw); if (!S) return null;
  for (const r of RES) S.res[r] = clamp(num(raw.res?.[r]), 0, 1e12); S.dk = (Array.isArray(raw.dk) ? raw.dk : []).slice(0, 6).map(n => num(n) | 0);
  S.trip = (Array.isArray(raw.trip) ? raw.trip : []).slice(0, 120).filter(t => t && RES[t.r] && (Number.isInteger(t.f) || okId(t.f))).map(t => ({ f: t.f, r: t.r, n: num(t.n), a: num(t.a) | 0, b: num(t.b) | 0, p: t.p ? 1 : 0, t: num(t.t), d: Math.max(.05, num(t.d, 1)), ...(t.s ? { s: 1 } : {}), ...(t.c ? { c: 1 } : {}) }));
  for (const i in S.players) { const p = raw.players[i]; S.players[i].on = !!p.on; }
  const e = raw.ev; S.ev = e && has(EV, e.k) ? { k: e.k, hp: num(e.hp), max: Math.max(1, num(e.max, 1)), left: num(e.left), ...(Number.isInteger(e.b) ? { b: e.b } : {}), ids: Array.isArray(e.ids) ? e.ids.filter(okId) : [] } : null;
  const r = raw.raid, P = o => ({ i: num(o?.i), x: num(o?.x), z: num(o?.z), h: clamp(num(o?.h), 0, 1), g: num(o?.g), r: num(o?.r), m: num(o?.m), ...(o?.j ? { j: o.j === 'archer' ? 'archer' : 'guard' } : {}) }); S.raid = r && has(RAID, r.k) ? { k: r.k, warn: num(r.warn), at: [num(r.at?.[0]) | 0, num(r.at?.[1]) | 0], t: num(r.t), n: num(r.n), lost: num(r.lost), u: (Array.isArray(r.u) ? r.u : []).slice(0, 14).map(P), a: (Array.isArray(r.a) ? r.a : []).slice(0, 60).map(P) } : null;
  const v = raw.vote; if (v && typeof v === 'object' && ['path', 'heir', 'ev'].includes(v.k)) S.vote = { k: v.k, e: has(EV, v.e) ? v.e : undefined, n: num(v.n), left: num(v.left), v: Object.fromEntries(Object.entries(v.v || {}).filter(([i, x]) => okId(i) && typeof x === 'string').map(([i, x]) => [i, x.slice(0, 12)])) };
  if (S.vote?.k === 'ev' && !S.vote.e) S.vote = null; S.festIds = Array.isArray(raw.festIds) ? raw.festIds.filter(okId) : []; S.host = okId(raw.host) ? raw.host : null;
  for (const i in S.players) S.players[i].work = node(S, raw.players[i].work);      // erst jetzt: Ereignis und Überfall müssen schon stehen
  return S;
}
export const cleanName = s => String(s ?? '').replace(/[\u0000-\u001f<>&"'`]/g, '').trim().slice(0, 16);
export const okId = id => typeof id === 'string' && id !== 'undefined' && /^[a-z0-9]{6,24}$/.test(id);

// ---------- Ableitungen (rein lesend, auch für die Anzeige) ----------
export const of = (S, t) => S.b.filter(b => b.t === t);
export const works = b => !b.d && !(b.c && !b.c.up);             // steht und arbeitet (auch während eines Ausbaus)
export const site = (S, t) => S.b.find(b => b.t === t), lvl = (S, t) => { const b = site(S, t); return b && works(b) ? b.l : 0; };
const towers = S => of(S, 'tower').reduce((a, b) => a + (works(b) ? b.l : 0), 0);
export const ARMED = ['guard', 'archer'], MONSECT = [0, 1, 2].map(a => SECT.findIndex(s => s.mon === a));
// Arbeitsplätze: Nahrung, Holz, Stein und Wissen gehen auch ohne Gebäude (Beeren, Wald, Felsen, Lagerfeuer), dann mit wenig Platz
export function slots(S, j) {
  if (j === 'guard' || j === 'archer') return [2, 4, 6][S.age] + towers(S) * [1, 1, 2][S.age]; if (j === 'scout') return 2; if (j === 'build') return [3, 7, 12][S.age]; const d = SITE[j]; if (!d?.job || d.from > S.age) return 0; const l = lvl(S, j); if (j === 'arms') return l && l + S.age; if (j === 'saw') return l && [0, 2 + l, 3 + 2 * l][S.age];
  return d.from === 2 ? [0, 3, 5, 8][l] : [2 + l, 3 + 2 * l, 4 + 4 * l][S.age];
}
// Häuser Wand an Wand bieten je einen Schlafplatz mehr; jeder Vorposten ein paar
const wall = (a, b) => { const A = cells(a), B = new Set(cells(b).map(String)); return A.some(([i, j]) => [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([x, y]) => B.has(i + x + ',' + (j + y)))); };
export const cosy = (S, h) => (works(h) && of(S, 'home').some(o => o.id !== h.id && works(o) && wall(h, o)) ? 1 : 0);
export const housing = S => Math.floor(CAMP + ((S.land?.length || 1) - 1) * SETTLE[S.age] + of(S, 'home').reduce((a, h) => a + (works(h) ? SITE.home.cap[S.age][h.l - 1] + cosy(S, h) : 0), 0) + 1e-6);
export const online = S => Object.values(S.players).filter(p => p.on);
export const pathN = (S, p) => S.paths.filter(x => x === p).length;
export const heir = (S, h) => S.heirlooms.filter(x => x === h).length;
export const popRes = S => (S.age === 2 ? 'bread' : 'food');
export const popCost = S => (S.age === 2 ? Math.round(6 + S.pop * .7) : Math.round(5 * Math.pow(1.13, S.pop)));
// Zu mehreren kostet alles mehr, sonst wäre eine Partie zu viert nach 8 Minuten vorbei. Zählt, wer gerade da ist. Mehr als .2 hieße: zusammen langsamer als allein (tools/bot.mjs).
export const COOP = .2, coop = S => 1 + COOP * Math.max(0, online(S).length - 1);
const scale = (S, base, k) => { if (!base) return null; k *= coop(S); const o = {}; for (const r in base) o[r] = Math.ceil(base[r] * k * Math.pow(.85, pathN(S, 'trade'))); return o; };
const steps = (S, t) => of(S, t).reduce((a, h) => a + h.l - (S.age ? 1 : 0), 0);
export const canBuild = (S, t) => has(SITE, t) && SITE[t].from <= S.age && of(S, t).length < PLOT[t].n;
// Preis fürs Platzieren, für die nächste Stufe (null = voll ausgebaut) und fürs Wiederaufbauen
export const placeCost = (S, t) => scale(S, SITE[t].cost[S.age], t === 'store' ? 1 + of(S, t).length : t === 'home' || t === 'tower' ? Math.pow(SITE[t].grow, Math.max(0, steps(S, t) + (S.age ? of(S, t).length * .3 : 0))) : 1);
// Ausbauen geht ab der Antike zum Teil mit Brettern aus dem Sägewerk
const boards = (S, c) => { if (!c || !S.age) return c; const { wood = 0, ...o } = c; return { ...o, ...(wood ? { wood: Math.ceil(wood * .5) } : {}), plank: Math.ceil((wood || (c.stone || 0) * .5) * .4) }; };
export const upCost = (S, b) => (b.l >= SITE[b.t].max ? null : boards(S, scale(S, SITE[b.t].cost[S.age], b.t === 'home' ? Math.pow(SITE.home.grow, steps(S, 'home')) : Math.pow(SITE[b.t].grow, b.l))));
export const fixCost = (S, b) => scale(S, SITE[b.t].cost[S.age], .35 * (1 + .5 * (b.l - 1)));
export const roadCost = (S, n) => (n ? scale(S, ROAD[S.age], n) : null);
export const claimable = S => (S.claim ? [] : SECT.map((s, i) => i).filter(i => i && !S.land.includes(i) && SECT[i].adj.some(a => S.land.includes(a))));
export const claimCost = (S, w) => { const c = scale(S, CLAIM[w][S.age], 1 + .45 * Math.max(0, S.land.length - 1 - S.age)); if (c.arms) c.arms = CLAIM.war[S.age].arms; return c; };
export const techCost = (S, t) => Math.ceil(TECH[t].cost * coop(S) * Math.pow(.8, pathN(S, 'lore')));
export const canPay = (S, c) => !!c && Object.keys(c).every(r => S.res[r] >= c[r]);
const pay = (S, c) => { for (const r in c) S.res[r] -= c[r]; };
export const tradeRate = S => [0, 3, 2, 1.5][Math.max(S.tech.includes('coins') || heir(S, 'coin') ? 1 : 0, pathN(S, 'trade') ? 1 + pathN(S, 'trade') : 0)];
export const festCost = S => (S.age === 2 ? { bread: 15 + S.pop } : { food: 50 + S.pop * 5 });
export const lvlMul = (S, j) => (SITE[j]?.job ? [1, 1.25, 1.65, 2.1][lvl(S, j)] : 1);

export function mult(S, job) {
  const T = t => S.tech.includes(t), on = online(S);
  let m = 1 + .12 * S.heirlooms.length;
  m *= 1 + .05 * Math.max(0, on.length - 1);
  if (on.some(p => ROLE_AREA[p.role].includes(job))) m *= 1.15;
  if (S.fest > 0) m *= 2;
  if (S.foray > 0) m *= .7;
  for (const b in S.buff) if (S.buff[b] > 0) m *= BUFF[b][job] ?? BUFF[b].all ?? 1;
  if (S.age === 0) m *= .4 + .6 * S.fire / 100;
  if (S.age > 0) m *= 1.05;                                    // Steinkreis wirkt als Ruine weiter
  if (S.age > 1) m *= 1.1;                                     // Tempelruine
  if (job === 'food') { if (T('spear')) m *= 1.4; if (T('plough')) m *= 1.5; if (T('rotation')) m *= 1.5; }
  if (job === 'guard') { if (T('spear')) m *= 1.3; if (T('bronze')) m *= 1.3; }
  if (job === 'wood' || job === 'stone') { if (T('bronze')) m *= 1.4; if (T('guilds')) m *= 1.3; }
  if (job === 'build') { if (T('masonry')) m *= 1.4; if (T('wheel')) m *= 1.3; }
  if (job === 'know') { if (T('speech')) m *= 1.5; if (T('writing')) m *= 1.5; if (T('print')) m *= 1.8; m *= 1 + .4 * pathN(S, 'lore'); }
  if (['mill', 'smith', 'saw'].includes(job) && T('wheel')) m *= 1.6;
  if (['mill', 'bakery', 'mine', 'smith', 'saw'].includes(job) && T('guilds')) m *= 1.3;
  return m * lvlMul(S, job);
}
// Mögliche Leistung je Aufgabe und Sekunde (vor Engpässen)
export function gross(S, job) {
  const b = SITE[job] && site(S, job); return (S.eff[job] || 0) * YIELD[job][S.age] * mult(S, job) * (b && fed(S, b) ? FEED : 1);
}
// d = was zuletzt wirklich je Sekunde im Lager ankam (minus Verbrauch der Werkstätten), g = mögliche Leistung, chain = Auslastung 0–1
export function flow(S) {
  const g = {}, d = {}, chain = {}; for (const r of RES) d[r] = S.net[r] || 0; for (const j of JOBS) { g[j] = gross(S, j); const b = SITE[j] && site(S, j); chain[j] = b ? b.u ?? 1 : 1; } d.know += g.know; return { d, g, chain };
}
export function handPower(S, node, pid) {
  const p = S.players[pid], T = t => S.tech.includes(t);
  let m = HAND[S.age]; if (T('handaxe')) m *= 2; if (T('spear') && node === 'food') m *= 1.5;
  m *= 1 + .5 * pathN(S, 'war'); m *= 1 + .5 * heir(S, 'flint');
  if (p && ROLE_AREA[p.role].includes(node)) m *= 2;
  if (S.fest > 0) m *= 2; for (const b in S.buff) if (S.buff[b] > 0) m *= BUFF[b][node] ?? BUFF[b].all ?? 1;
  if (node === 'know') m *= .6; if (['mill', 'bakery'].includes(node)) m *= .7; if (['mine', 'smith'].includes(node)) m *= .35; if (node === 'saw') m *= .6; if (node === 'arms') return [.05, .06, .07][S.age] * (p && ROLE_AREA[p.role].includes(node) ? 2 : 1) * crew(S);
  return (m * .45 + gross(S, node) * .03) * crew(S);
}
export const comboN = (S, node) => Math.max(1, online(S).filter(p => p.work === node).length);
export const comboMul = n => 1 + .25 * (Math.max(1, n) - 1);
// Jeder zusätzliche Mitspieler hilft, aber nicht voll: sonst wäre das Tal zu viert in Minuten fertig
export const crew = S => 1 / (1 + .5 * Math.max(0, online(S).length - 1));
// Was ein Spieler gerade je Sekunde schafft (Anzeige am Ort)
export function handRate(S, node, pid) {
  const c = comboMul(comboN(S, node)), p = S.players[pid];
  if (node === 'event') return (S.raid ? HERO[S.age] * (1 + .5 * pathN(S, 'war')) : 1) * RATE * (p?.role === 'spirit' ? 2 : 1); if (node === 'haul') return 2; if (node === 'monument' || node === 'claim' || /^b\d/.test(node)) return RATE * .4 * (node === 'monument' ? 1 : [1, 2, 4][S.age]) * (p?.role === 'craft' ? 2 : 1) * (S.tech.includes('masonry') ? 1.5 : 1) * c * crew(S);
  return handPower(S, node, pid) * RATE * c;
}
export const brief = n => n === 'event' || n === 'monument' || n === 'claim' || /^b\d+$/.test(n);      // Orte auf Zeit: danach geht es am vorigen Ort weiter
const node = (S, n) => (n === 'haul' ? n : n === 'claim' ? (S.claim ? n : null) : /^b\d+$/.test(n) ? (S.b.some(b => b.c && 'b' + b.id === n) ? n : null) : n === 'event' ? (S.raid ? (S.raid.warn > 0 ? null : n) : S.ev && EV[S.ev.k].t !== 'buff' ? n : null) : n === 'monument' ? (S.mon.paid && !S.mon.done ? n : null) : has(NODE_RES, n) && SITE[n].from <= S.age && (RES.indexOf(NODE_RES[n]) < 4 || lvl(S, n) > 0) ? n : null);
export const canWork = (S, n) => !!node(S, n);
export function leapReady(S) { return S.mon.done && S.pop >= NEED_POP[S.age] && S.tech.includes(Object.keys(TECH).find(t => TECH[t].age === S.age && TECH[t].req)) && !S.over; }
export const monStage = S => { const m = MON[S.age].stages[S.mon.stage], k = coop(S); if (k === 1) return m; const cost = {}; for (const r in m.cost) cost[r] = Math.round(m.cost[r] * k / 5) * 5; return { cost, work: m.work * k }; };

// ---------- Zeit ----------
export function log(S, k, who = '', a = '', v = 0) { S.log.push({ n: ++S.logN, at: S.last, k, who, a, v: Math.round(v) }); if (S.log.length > 60) S.log.shift(); }
export const api = { log: (...a) => log(...a), loot, addFolk, online: S => online(S), mult: (S, j) => mult(S, j), skilled: (S, f, j) => skilled(S, f, j), count, fit, maxHp, raid: (S, k, rnd, w) => startRaid(S, k, rnd, api, w) };
function finishStage(S) {
  const M = MON[S.age];
  if (S.mon.stage < M.stages.length - 1) { S.mon.stage++; S.mon.paid = false; S.mon.work = 0; delete S.mon.c; log(S, 'stage', '', M.id, S.mon.stage); }
  else { S.mon.done = true; delete S.mon.c; S.mon.work = M.stages[S.mon.stage].work; log(S, 'monument', '', M.id); }
}
// Eine Baustelle ist fertig: Bauabschnitt (-1), Vorposten (-2) oder Gebäude
export function finish(S, id, rnd = Math.random) {
  if (id === -1) return finishStage(S);
  if (id === -2) { const s = S.claim.s; S.claim = null; S.land = [...S.land, s].sort(); S.bv++; const v = loot(S, 25); S.res.know += [12, 90, 420][S.age]; log(S, 'land', '', SECT[s].k, v); return; }
  const b = S.b.find(b => b.id === id), c = b?.c; if (!c) return; delete b.c; if (c.up === 1) { b.l = Math.min(SITE[b.t].max, b.l + 1); if (c.v != null) b.v = c.v; } b.d = 0; b.hp = maxHp(S, b); S.bv++; if (S.auto && (b.t !== 'home' || c.up !== 1)) rebalance(S); log(S, 'ready', '', b.t + '.' + S.age, b.id);
}
// Spieler arbeiten am Ort, den sie zuletzt angetippt haben, bis sie noch einmal tippen. Gibt ihre Schlagkraft im Kampf zurück.
function work(S, dt, rnd, acc, extra) {
  let hero = 0;
  for (const [id, p] of Object.entries(S.players)) {
    if (!p.on || !p.work) continue; if (!node(S, p.work)) { const b = node(S, p.back); p.work = b; p.back = null; if (!b) continue; }
    const n = p.work, v = handRate(S, n, id) * dt; p.hits += dt * RATE;
    if (n === 'event' && S.raid) { hero += v / dt; continue; }
    if (n === 'event') { if (!S.ev.ids.includes(id)) S.ev.ids.push(id); hitEvent(S, v, rnd); continue; }
    if (n === 'haul') continue; if (brief(n)) { const k = n === 'monument' ? -1 : n === 'claim' ? -2 : +n.slice(1); extra[k] = (extra[k] || 0) + v; continue; }
    const I = input(S, n); let x = v; for (const r in I || {}) x = Math.min(x, S.res[r] / I[r]); for (const r in I || {}) { S.res[r] -= x * I[r]; acc[r] = (acc[r] || 0) - x * I[r]; } const o = NODE_RES[n]; S.res[o] += x; acc[o] = (acc[o] || 0) + x;       // Spieler bringen ihre Ware selbst ins Lager
  }
  if (S.ev && THREAT.includes(S.ev.k)) hitEvent(S, (S.eff.build || 0) * .4 * dt, rnd); return hero;
}
function hitEvent(S, v, rnd) { if (!S.ev) return; S.ev.hp -= v; if (S.ev.hp <= 0) { const k = S.ev.k, n = Math.max(1, S.ev.ids.length); S.ev = null; S.evT = CALM + rnd() * 22; log(S, 'evWin', '', k, win(S, k, n, api)); count(S); } }
function nextEvent(S, rnd) {
  const pool = AGE_EV[S.age].filter(k => !S.evLast.includes(k) && !(S.evN < 2 && THREAT.includes(k)) && !(k === 'blaze' && !S.b.some(b => b.t === 'home' && !b.d))); const k = pool[Math.floor(rnd() * pool.length)]; startEvent(S, k, rnd);
}
export function startEvent(S, k, rnd = Math.random) {
  const E = EV[k], n = Math.max(1, online(S).length); S.evLast = [...S.evLast, k].slice(-4); S.evN++; log(S, 'ev', '', k);
  if (E.t === 'choice') S.vote = { k: 'ev', e: k, n: Math.round(api.loot(S, 40, true)), v: {}, left: 30 };
  else { const hp = E.t === 'buff' ? 1 : Math.round((E.hp || 34) * (.75 + .55 * n) + (E.t === 'threat' ? (S.eff.build || 0) * 4 : 0)), hs = S.b.filter(b => b.t === 'home' && !b.d); S.ev = { k, hp, max: hp, left: E.sec, ids: [], ...(k === 'blaze' && hs.length ? { b: hs[Math.floor(rnd() * hs.length)].id } : {}) }; start(S, k, api); }
}
function step(S, dt, live, rnd) {
  S.time += dt; const acc = {}, extra = {};
  if (live) { const hero = work(S, dt, rnd, acc, extra); if (S.raid) for (let q = dt; q > 1e-6; q -= .25) if (raidStep(S, Math.min(.25, q), rnd, api, hero)) { endRaid(S, rnd); break; } }
  for (const f of S.folk) if (f.w > 0 && (f.w -= dt) <= 0) { delete f.w; count(S); }
  if (!S.raid) for (const b of S.b) if (!b.d && b.hp < maxHp(S, b)) b.hp = Math.min(maxHp(S, b), b.hp + maxHp(S, b) * (.008 + .006 * (S.eff.build || 0)) * dt);      // Bauleute flicken Schäden
  // Herstellen, tragen, bauen. Während eines Überfalls suchen die Träger Schutz, und niemand baut.
  const calm = !S.raid || S.raid.warn > 0; arm(S); produce(S, dt, acc); S.res.know += gross(S, 'know') * dt; { const v = idle(S) * .12 * [1, 2.5, 6][S.age] * dt; S.res.food += v; acc.food = (acc.food || 0) + v; }      // wer nichts zu tragen hat, sammelt Beeren
  if (calm) for (let q = dt; q > 1e-6; q -= 1) haul(S, Math.min(1, q), acc); if (calm || Object.keys(extra).length) build(S, dt, calm ? gross(S, 'build') : 0, extra, rnd); if (S.mon.c) S.mon.work = S.mon.c.w / S.mon.c.W * monStage(S).work;
  for (const r of RES) { const v = (S.net[r] || 0) + ((acc[r] || 0) / dt - (S.net[r] || 0)) * (1 - Math.exp(-dt / 15)); S.net[r] = Math.abs(v) < .004 ? 0 : v; S.res[r] = Math.max(0, S.res[r]); }
  if (S.age === 0 && live) S.fire = Math.max(0, S.fire - dt * (S.tech.includes('embers') ? .4 : .8) * (S.buff.storm > 0 ? 3 : 1));
  if (S.age === 0 && live && S.fire < 50 && S.res.wood >= 3 && (S.eff.know > 0 || online(S).some(p => p.work === 'know'))) { S.res.wood -= 3; S.fire += 22; }      // wer am Lagerfeuer erzählt, legt auch nach
  for (const k of ['fest', 'festJoin', 'festCd']) S[k] = Math.max(0, S[k] - dt);
  for (const o of [S.cd, S.buff]) for (const p in o) { o[p] -= dt; if (o[p] <= 0) delete o[p]; }
  if (S.foray > 0) { S.foray -= dt; if (S.foray <= 0) { S.foray = 0; const v = loot(S, 110); log(S, 'raidBack', '', '', v); } }
  // Zuzug: braucht Platz und Nahrung (Mittelalter: Brot)
  S.popT += dt;
  if (S.popT >= 2.5) { S.popT = 0; const r = popRes(S), c = popCost(S); if (S.pop < housing(S) && S.res[r] >= c) { S.res[r] -= c; addFolk(S); } }
  if (S.auto && (S.time % 4 < dt)) { spare(S); assignFree(S); }
  if (live) {
    if (S.ev) { S.ev.left -= dt; if (S.ev.left <= 0) { const k = S.ev.k, t = EV[k].t; S.burn = S.ev.b; S.ev = null; S.evT = CALM + rnd() * 22; if (t === 'threat') { log(S, 'evLose', '', k, fail(S, k, api)); count(S); } else if (t === 'work') log(S, 'evGone', '', k); } }
    else if (!S.vote && !S.over && !S.raid && (S.evT -= dt) <= 0) nextEvent(S, rnd);
    if (!S.raid && !S.over && !(S.vote && S.vote.k !== 'ev') && (S.raidT -= dt) <= 0 && !S.ev) { const L = Object.keys(RAID).filter(k => RAID[k].age === S.age && k !== S.raidLast && !(RAID[k].fly && S.raidN < 1)); S.raidLast = L[Math.floor(rnd() * L.length)] || S.raidLast; startRaid(S, S.raidLast, rnd, api); }
    if (S.vote) { S.vote.left -= dt; const on = online(S), ids = Object.keys(S.players).filter(i => S.players[i].on); if ((on.length && ids.every(i => S.vote.v[i])) || (S.vote.left <= 0 && (Object.keys(S.vote.v).length || S.vote.k === 'ev'))) closeVote(S, rnd); else if (S.vote.left <= 0) S.vote.left = 45; }
  }
}
// Ende eines Überfalls: gewonnen, wenn alle Angreifer weg sind
function endRaid(S, rnd) {
  const r = S.raid, won = !r.u.length; S.raid = null; S.raidT = (won ? RAIDS.won : RAIDS.lost) + rnd() * RAIDS.vary; if (!won) S.raidN = Math.max(0, S.raidN - 2); S.evT = Math.max(S.evT, 15); for (const p of Object.values(S.players)) if (p.work === 'event') { p.work = node(S, p.back); p.back = null; }
  if (won) { const v = loot(S, RAID[r.k].fly ? 110 : 55); S.res.know += [10, 70, 320][S.age] * (RAID[r.k].fly ? 3 : 1); log(S, 'raidWin', '', r.k, v); } else { let v = r.steal; for (const x of ['food', 'wood', 'stone']) { const q = S.res[x] * .12; S.res[x] -= q; v += q; } log(S, 'raidLose', '', r.k, v); }
}
export function tick(S, dt, live = true, rnd = Math.random) {
  dt = clamp(num(dt), 0, 3600 * 24); S.rev++;
  while (dt > 0) { const h = Math.min(dt, live ? 1 : TICK_MAX); step(S, h, live, rnd); dt -= h; }
}
// Niemand da: Das Lager füllt sich, aber immer langsamer, höchstens so viel wie in 10 Minuten Spielzeit (1 Std. → 7,8 Min.). Sonst übersprünge eine Nacht ganze Zeitalter.
export function offline(S, now = Date.now()) {
  const gone = clamp((now - S.last) / 1000, 0, 1e9), before = { ...S.res }, pop = S.pop; S.last = now;
  if (gone < 60 || S.over) return null;
  const fire = S.fire; S.fire = Math.max(20, fire * .5); S.ev = null; S.fest = 0; S.vote = null; S.buff = {}; S.evT = CALM; S.raid = null; S.raidT = Math.max(S.raidT, 100); for (const f of S.folk) delete f.w; count(S);
  tick(S, OFFLINE_FULL * (1 - Math.exp(-gone / 2400)), false); S.fire = Math.max(35, S.fire);
  const gain = {}; for (const r of RES) { const v = S.res[r] - before[r]; if (v >= 1) gain[r] = Math.floor(v); }
  return { gone, gain, pop: S.pop - pop };
}
// Freie Leute auf die Aufgabe mit dem größten Bedarf verteilen, Talente zuerst
export function assignFree(S) {
  const W = { food: 1.25, wood: 1, stone: 1, know: 1, saw: .8, mill: 1.1, bakery: 1.1, mine: 1, smith: 1, arms: S.res.arms < 2 + S.jobs.guard * .2 ? .35 : .05, build: sites(S).length || S.b.some(b => b.d || b.hp < maxHp(S, b)) ? .5 : .12, guard: .45, archer: .3, scout: S.claim ? .25 : .06 }, keep = wanted(S); for (const j in NODE_RES) if (j !== 'know' && j !== 'arms') W[j] *= .45 + 1.1 * scarce(S, NODE_RES[j]);      // volle Lager brauchen weniger Hände
  for (;;) {
    const idle = S.folk.filter(f => !f.j && !f.w); if (idle.length <= keep) break;
    let best = null, bv = Infinity; for (const j of JOBS) { const n = slots(S, j); if (S.jobs[j] >= n) continue; const v = (S.jobs[j] + .5) / (W[j] * Math.sqrt(n)); if (v < bv) { bv = v; best = j; } }
    if (!best) break; put(S, idle.find(f => skilled(S, f, best)) || idle[0], best); count(S);
  }
}
// Automatik: bei neuen Arbeitsplätzen alle neu verteilen, sonst bliebe z. B. die erste Mühle leer, solange alte Felder alle Leute binden
// Wer seine Aufgabe behalten kann, behält sie: sonst liefen nach jedem Neubau alle durcheinander
function rebalance(S) {
  const old = S.folk.map(f => f.j), a = S.folk.map(f => f.a), n0 = S.res.arms; for (const f of S.folk) f.j = ''; count(S); assignFree(S); const n = { ...S.jobs }, rest = [], to = new Map(); S.folk.forEach((f, i) => { f.j = old[i]; if (a[i]) f.a = 1; if (f.j && n[f.j] > 0) { n[f.j]--; to.set(f, f.j); } else rest.push(f); }); S.res.arms = n0;
  for (const j of JOBS) while (n[j]-- > 0) { const k = Math.max(0, rest.findIndex(f => skilled(S, f, j))); to.set(rest.splice(k, 1)[0], j); } for (const f of S.folk) put(S, f, to.get(f) || ''); count(S);
}
// Fehlen Träger, gibt die Aufgabe mit den meisten Leuten jemanden ab
function spare(S) { const n = wanted(S) - free(S); if (n < 1) return; const j = JOBS.filter(j => j !== 'guard' && j !== 'archer').sort((a, b) => S.jobs[b] - S.jobs[a])[0], f = S.jobs[j] > 1 && S.folk.find(f => f.j === j && !f.w && !skilled(S, f, j)) || S.jobs[j] > 1 && S.folk.find(f => f.j === j && !f.w); if (f) { put(S, f, ''); count(S); } }
// Aufgabe wechseln. Soldaten holen sich eine Waffe aus dem Lager (ohne kämpfen sie nur halb so gut) und geben sie wieder ab.
function put(S, f, j) { if (f.a && !ARMED.includes(j)) { delete f.a; S.res.arms++; } f.j = j; }
function arm(S) { if (S.res.arms >= 1) for (const f of S.folk) if (!f.a && ARMED.includes(f.j)) { f.a = 1; if (--S.res.arms < 1) break; } }
function loot(S, sec, dry = false) { const f = flow(S).g, base = [30, 220, 1100][S.age] * sec / 45; let t = 0; for (const r of ['food', 'wood', 'stone']) { const v = Math.max(base, f[r] * sec); if (!dry) S.res[r] += v; t += v; } return dry ? t / 3 : t; }

// ---------- Abstimmung und Zeitsprung ----------
function closeVote(S, rnd) {
  const V = S.vote, n = {}; for (const x of Object.values(V.v)) n[x] = (n[x] || 0) + 1; S.vote = null;
  const top = Math.max(0, ...Object.values(n)), winr = Object.keys(n).filter(k => n[k] === top), pick = winr[Math.floor(rnd() * winr.length)];
  if (V.k === 'ev') { const x = pick || opts(S, V.e).at(-1); S.evT = CALM + rnd() * 25; const r = choose(S, V.e, x, V.n, rnd, api); count(S); log(S, 'chose', '', V.e + '.' + r, 0); if (r === 'siege') { S.raidLast = 'knights'; if (!S.raid) startRaid(S, 'knights', rnd, api, 30); } }
  else if (V.k === 'path') { S.paths.push(pick); leap(S, rnd); log(S, 'leap', '', pick, S.age); } else renew(S, pick);
}
function leap(S, rnd) {
  S.age++; S.mon = { stage: 0, paid: false, work: 0, done: false }; S.ev = null; S.evT = 30; S.evN = 0; S.fest = 0; S.festCd = 0; S.foray = 0; S.raid = null; S.raidT = RAIDS.age; S.raidN = 0; S.buff = {}; S.bv++;
  for (const b of S.b) { b.l = 1; b.d = 0; delete b.c; delete b.o; delete b.i; delete b.u; b.v = pickVar(rnd); b.hp = maxHp(S, b); } for (const t of S.trip) drop(S, t); S.trip = []; S.claim = null; S.net = {}; for (const f of S.folk) delete f.w;
  for (const p of Object.values(S.players)) if (p.work && brief(p.work)) { p.work = node(S, p.back); p.back = null; }
  fit(S); if (S.age === 1) S.res.plank += 60; if (S.age === 2) S.res.bread += 120; if (S.auto) rebalance(S);
}
function renew(S, h) {
  const N = create(S.code, S.last, [...S.heirlooms, h], S.run + 1);
  N.rev = S.rev; N.players = S.players; N.log = S.log; N.logN = S.logN; for (const p of Object.values(N.players)) p.work = null;
  for (const k of Object.keys(S)) delete S[k]; Object.assign(S, N); log(S, 'newValley', '', h, S.run);
}

// ---------- Aktionen ----------
export function join(S, id, me) {
  if (!okId(id)) return null;
  const p = S.players[id] ||= { hits: 0, built: 0, seen: 0, work: null }, used = new Set(Object.entries(S.players).filter(([i, x]) => i !== id && x.on).map(([, x]) => x.color));
  p.name = cleanName(me.name) || 'Player'; p.role = ROLES.includes(me.role) ? me.role : 'harvest';
  p.color = COLORS.includes(me.color) && !used.has(me.color) ? me.color : COLORS.find(c => !used.has(c)) || COLORS[0];
  if (!p.on) log(S, 'join', p.name); p.on = true; return p;
}
export function part(S, id) { const p = S.players[id]; if (p?.on) { p.on = false; p.work = null; p.seen = S.last; log(S, 'part', p.name); if (S.vote) delete S.vote.v[id]; } }

// Gibt { ok, why?, fx? } zurück; fx sind kurze Ereignisse für die Anzeige bei allen
export function act(S, pid, a, rnd = Math.random) {
  const p = S.players[pid]; if (!p?.on || !a || typeof a !== 'object') return { ok: false };
  S.rev++;
  const no = why => ({ ok: false, why }), yes = fx => ({ ok: true, fx });
  if (S.over && a.t !== 'vote' && a.t !== 'renew' && a.t !== 'call') return no('over');
  switch (a.t) {
    // Ein Klick: dort arbeiten, bis noch einmal geklickt wird. Nach Ereignis oder Bauabschnitt geht es am vorigen Ort weiter.
    case 'work': { if (a.node == null) { p.work = p.back = null; return yes(); } const n = node(S, String(a.node)); if (!n) return no(a.node === 'monument' ? 'unpaid' : undefined); if (brief(n) && p.work && !brief(p.work)) p.back = p.work; p.work = n; return yes({ k: 'work', pid, node: n }); }
    case 'fire': if (S.age || S.fire > 96) return no(); if (S.res.wood < 3) return no('poor'); S.res.wood -= 3; S.fire = Math.min(100, S.fire + (p.role === 'spirit' ? 34 : 22)); return yes({ k: 'fire', pid });
    // Bauen: platzieren, ausbauen, versetzen, wiederaufbauen. Welche Variante es wird, entscheidet der Zufall.
    case 'place': {
      const t = String(a.b), b = { t, x: num(a.x, -1) | 0, y: num(a.y, -1) | 0, r: (num(a.r) | 0) & 3 }; if (!canBuild(S, t)) return no('max'); const why = check(S, b); if (why) return no(why); const c = placeCost(S, t); if (!canPay(S, c)) return no('poor');
      pay(S, c); p.built++; const o = { id: S.bid++, ...b, l: 1, v: pickVar(rnd), hp: 0, d: 0 }; o.hp = maxHp(S, o); o.c = yardFor(c, LOADS[0], effort(S, o, 1)); const on = new Set(cells(o).map(([i, j]) => j * W + i)); S.road = S.road.filter(n => !on.has(n)); S.b.push(o); S.bv++; log(S, 'build', p.name, t + '.' + S.age, o.id); return yes({ k: 'build', pid, id: o.id });
    }
    case 'up': { const b = S.b.find(b => b.id === a.id); if (!b || b.d || b.c) return no(); const c = upCost(S, b); if (!c) return no('max'); if (!canPay(S, c)) return no('poor'); pay(S, c); p.built++; b.c = yardFor(c, LOADS[b.l], effort(S, b, b.l + 1), 1, pickVar(rnd)); log(S, 'up', p.name, b.t + '.' + S.age, b.id); return yes({ k: 'up', pid, id: b.id }); }
    case 'fix': { const b = S.b.find(b => b.id === a.id); if (!b?.d || b.c) return no(); if (S.raid && !(S.raid.warn > 0)) return no('raid'); const c = fixCost(S, b); if (!canPay(S, c)) return no('poor'); pay(S, c); p.built++; b.c = yardFor(c, 2, effort(S, b, 1) * .7, 2); log(S, 'fix', p.name, b.t + '.' + S.age, b.id); return yes({ k: 'build', pid, id: b.id }); }
    // Baustelle aufgeben: noch nicht verbautes Material kommt zurück
    case 'stop': { const b = S.b.find(b => b.id === a.id); if (!b?.c) return no(); const c = b.c.up === 1 ? upCost(S, b) : b.c.up === 2 ? fixCost(S, b) : placeCost({ ...S, b: S.b.filter(x => x !== b) }, b.t), f = 1 - b.c.w / b.c.W; for (const r in c) S.res[r] += Math.floor(c[r] * f); if (b.c.up) delete b.c; else S.b = S.b.filter(x => x !== b); S.bv++; return yes(); }
    // Neues Gebiet: Vorposten anlegen. Steinstraße: von Zelle zu Zelle. Verpflegen: Arbeiter bekommen Essen gebracht und schaffen mehr.
    case 'claim': { const s = num(a.s, -1) | 0, w = String(a.w); if (!claimable(S).includes(s) || !WAYS.includes(w)) return no(); const c = claimCost(S, w); if (!canPay(S, c)) return no('poor'); pay(S, c); p.built++; S.claim = { s, w, c: yardFor(c, 4, EFFORT[S.age] * 2.2) }; S.bv++; log(S, 'claim', p.name, SECT[s].k); return yes({ k: 'claim', pid, node: 'claim' }); }
    case 'road': { const A = [num(a.x, -1) | 0, num(a.y, -1) | 0], B = [num(a.u, -1) | 0, num(a.v, -1) | 0], on = ([i, j]) => i >= 0 && j >= 0 && i < W && j < H; if (!on(A) || !on(B)) return no(); const L = roadPath(S, A, B); if (!L.length) return no('noroad'); const c = roadCost(S, L.length); if (!canPay(S, c)) return no('poor'); pay(S, c); p.built++; S.road = [...S.road, ...L.map(([i, j]) => j * W + i)]; S.bv++; log(S, 'road', p.name, '', L.length); return yes({ k: 'road', pid }); }
    case 'feed': { const b = S.b.find(b => b.id === a.id); if (!b || !SITE[b.t].job) return no(); if (b.e) delete b.e; else b.e = 1; return yes(); }
    case 'prio': if (!PRIOS.includes(a.p)) return no(); S.prio = a.p; return yes();
    case 'move': { const b = S.b.find(b => b.id === a.id); if (!b || b.d || b.c) return no(); if (S.raid && !(S.raid.warn > 0)) return no('raid'); const n = { ...b, x: num(a.x, -1) | 0, y: num(a.y, -1) | 0, r: (num(a.r) | 0) & 3 }, why = check(S, n); if (why) return no(why); Object.assign(b, n); const on = new Set(cells(b).map(([i, j]) => j * W + i)); S.road = S.road.filter(n => !on.has(n)); S.bv++; return yes({ k: 'build', pid, id: b.id }); }
    case 'tech': { const t = String(a.id); if (!has(TECH, t) || TECH[t].age > S.age || S.tech.includes(t)) return no(); const c = techCost(S, t); if (S.res.know < c) return no('poor'); S.res.know -= c; S.tech.push(t); log(S, 'tech', p.name, t); return yes({ k: 'tech', pid, node: 'know' }); }
    // Eine Person einteilen (id) oder eine Aufgabe um eine Person ändern (j, n)
    case 'assign': { const f = S.folk.find(f => f.i === a.id), j = String(a.j || ''); if (!f || (j && !JOBS.includes(j)) || f.j === j) return no(); if (j && S.jobs[j] >= slots(S, j)) return no('full'); put(S, f, j); arm(S); S.auto = false; count(S); return yes({ k: 'assign', pid, id: f.i }); }
    case 'job': {
      const j = String(a.j); if (!JOBS.includes(j)) return no();
      if (num(a.n) > 0) { if (S.jobs[j] >= slots(S, j)) return no('full'); const idle = S.folk.filter(f => !f.j && !f.w), f = idle.find(f => skilled(S, f, j)) || idle[0]; if (!f) return no('nofree'); put(S, f, j); arm(S); }
      else { const on = S.folk.filter(f => f.j === j), f = on.find(f => !skilled(S, f, j)) || on[0]; if (!f) return no(); put(S, f, ''); }
      S.auto = false; count(S); return yes();
    }
    case 'auto': S.auto = a.on === undefined ? !S.auto : !!a.on; if (S.auto) rebalance(S); return yes();
    case 'pay': { if (S.mon.paid || S.mon.done) return no(); if (!S.land.includes(MONSECT[S.age])) return no('land'); const c = monStage(S).cost; if (!canPay(S, c)) return no('poor'); pay(S, c); S.mon.paid = true; S.mon.c = yardFor(c, MLOADS[S.mon.stage] - 2 * (S.age === 0), monStage(S).work); S.bv++; p.built++; log(S, 'pay', p.name, MON[S.age].id, S.mon.stage + 1); if (S.auto) rebalance(S); return yes({ k: 'pay', pid, node: 'monument' }); }
    case 'fest': {
      if (!S.age) return no();
      if (S.fest > 0) { if (S.festJoin <= 0 || S.festIds.includes(pid)) return no(); S.festIds.push(pid); S.fest += p.role === 'spirit' ? 15 : 10; log(S, 'dance', p.name); return yes({ k: 'fest', pid }); }
      if (S.festCd > 0) return no('cd'); const c = festCost(S); if (!canPay(S, c)) return no('poor'); pay(S, c); S.fest = p.role === 'spirit' ? 45 : 30; S.festJoin = 15; S.festIds = [pid]; S.festCd = FEST_CD; log(S, 'fest', p.name); return yes({ k: 'fest', pid });
    }
    case 'trade': {
      const r = tradeRate(S), from = String(a.from), to = String(a.to), part = clamp(num(a.part, .25), .05, 1); if (!r) return no();
      if (!has(S.res, from) || !has(S.res, to) || from === to || to === 'know' || from === 'know') return no(); if ([from, to].some(x => RFROM[x] > S.age)) return no();
      const v = Math.floor(S.res[from] * part); if (v < 1) return no('poor'); S.res[from] -= v; S.res[to] += v / r / (WORTH(S, to) / WORTH(S, from)); return yes({ k: 'trade', pid });
    }
    case 'power': {
      const k = String(a.p), n = pathN(S, k); if (!n || S.cd[k] > 0) return no('cd'); S.cd[k] = ABILITY_CD; const pow = n > 1 ? 1.6 : 1; let v = 0;
      if (k === 'trade') { const f = flow(S).g, r = ['food', 'wood', 'stone'].sort((x, y) => S.res[x] - S.res[y])[0]; v = Math.max([0, 260, 1300][S.age], f[r] * 150) * pow; S.res[r] += v; log(S, 'caravanBack', p.name, r, v); }
      if (k === 'lore') { v = Math.max([0, 40, 220][S.age], gross(S, 'know') * 70) * pow; S.res.know += v; log(S, 'idea', p.name, '', v); }
      if (k === 'war') { S.foray = 30; log(S, 'foray', p.name); }
      return yes({ k: 'power', pid, p: k });
    }
    case 'leap': if (S.vote || !leapReady(S)) return no(); if (S.age === AGES - 1) { S.over = true; log(S, 'over', p.name); } else S.vote = { k: 'path', v: {}, left: 60 }; return yes({ k: 'vote', pid });
    case 'renew': if (!S.over || S.vote) return no(); S.vote = { k: 'heir', v: {}, left: 60 }; return yes({ k: 'vote', pid });
    case 'vote': if (!S.vote || typeof a.x !== 'string' || !(S.vote.k === 'path' ? PATHS : S.vote.k === 'heir' ? HEIRLOOMS : opts(S, S.vote.e)).includes(a.x)) return no(); if (S.vote.k === 'ev') { const c = optCost(S, a.x); if (c && !canPay(S, c)) return no('poor'); } S.vote.v[pid] = a.x; return yes();
    case 'role': if (!ROLES.includes(a.r)) return no(); p.role = a.r; return yes();
    case 'call': if (!CALLS.includes(a.c)) return no(); return yes({ k: 'call', pid, c: a.c });
  }
  return no();
}
const WORTH = (S, r) => ({ bread: 1.7, tools: 2, ore: 1.4, plank: 1.4, arms: [14, 70, 80][S.age] }[r] || 1);
// Optionen und Preise der laufenden Entscheidung (Anzeige und Prüfung)
export const voteOpts = S => (S.vote?.k === 'ev' ? opts(S, S.vote.e) : []);
export function optCost(S, x) { const c = S.vote?.k === 'ev' && EV[S.vote.e].o[x]?.c; if (!c) return null; const o = {}; for (const r in c) if (RFROM[r] <= S.age) o[r] = Math.ceil(S.vote.n * c[r]); return o; }
