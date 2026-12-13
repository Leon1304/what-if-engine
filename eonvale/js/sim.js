// Eonvale – Spiellogik ohne Grafik, DOM und Netz. Läuft beim Host (bzw. solo); Gäste zeigen nur den Stand an.
// Liefert nur Ids und Zahlen, Texte stehen in lang.js. Alles, was ein Mitspieler auslöst, geht durch act() und wird dort geprüft.
// v2: Gebäude werden auf dem Raster platziert (grid.js) und ausgebaut statt vermehrt; jede Stufe bekommt eine zufällige Variante. Jeder Bewohner ist eine
// Person mit Talent und Aufgabe, Spieler arbeiten nach einem Klick dauerhaft weiter (p.work). Ereignisse: events.js, Überfälle: raid.js.
import { EV, AGE_EV, THREAT, BUFF, opts, choose, win, fail, start } from './events.js';
import { RAID, HERO, maxHp, startRaid, raidStep } from './raid.js';
import { PLOT, check, auto } from './grid.js';
export { EV, THREAT, BUFF } from './events.js';
export { RAID, maxHp } from './raid.js';
export { PLOT } from './grid.js';
export const SAVE_VERSION = 2;
export const RES = ['food', 'wood', 'stone', 'know', 'flour', 'bread', 'ore', 'tools'];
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
};
export const SITES = Object.keys(SITE), CAMP = 4;             // CAMP: so viele schlafen immer am Dorfplatz
export const JOBS = ['food', 'wood', 'stone', 'know', 'mill', 'bakery', 'mine', 'smith', 'build', 'guard', 'archer', 'scout'];
// Talente: +50 % in diesen Aufgaben
export const TALENTS = { food: ['food', 'mill', 'bakery'], wood: ['wood'], stone: ['stone', 'mine'], know: ['know'], build: ['build', 'smith'], guard: ['guard', 'archer', 'scout'] };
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
  { id: 'temple', stages: [{ cost: { wood: 900, stone: 1000, food: 600 }, work: 280 }, { cost: { wood: 1500, stone: 2100, food: 1100 }, work: 420 }] },
  { id: 'great', stages: [
    { cost: { stone: 2600, wood: 2200, bread: 260 }, work: 480 },
    { cost: { stone: 4600, bread: 900, tools: 160 }, work: 620 },
    { cost: { stone: 6500, wood: 5200, tools: 380 }, work: 780 },
    { cost: { bread: 2600, tools: 650, know: 1800 }, work: 950 }] },
];
export const NEED_POP = [14, 30, 60];

const YIELD = { food: [.36, .95, 1.9], wood: [.3, .8, 2.1], stone: [.24, .68, 1.8], know: [.13, .42, 1.05], mill: [0, 0, 2.7], bakery: [0, 0, 2.3], mine: [0, 0, .95], smith: [0, 0, .7], build: [.16, .3, .42], guard: [0, 0, 0], archer: [0, 0, 0], scout: [0, 0, 0] };
const HAND = [1, 4, 14];
export const NODE_RES = { food: 'food', wood: 'wood', stone: 'stone', know: 'know', mill: 'flour', bakery: 'bread', mine: 'ore', smith: 'tools' };
const INPUT = { mill: ['food'], bakery: ['flour'], smith: ['ore', 'wood'] };
const ROLE_AREA = { harvest: ['food', 'mill', 'bakery'], craft: ['wood', 'stone', 'mine', 'smith', 'build', 'monument'], wisdom: ['know'], spirit: ['event', 'guard'] };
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
function fit(S) { const used = {}; for (const f of S.folk) if (f.j && (used[f.j] = (used[f.j] || 0) + 1) > slots(S, f.j)) f.j = ''; count(S); }
function addFolk(S, n = 1) { while (n-- > 0) S.folk.push({ i: S.uid++, j: '' }); count(S); if (S.auto) assignFree(S); }

export function create(code, now = Date.now(), heirlooms = [], run = 1, rnd = Math.random) {
  const S = { v: SAVE_VERSION, code, rev: 0, run, last: now, time: 0, age: 0, res: {}, pop: 3, folk: [], uid: 0, popT: 0, fire: 70, jobs: {}, eff: {}, auto: false, b: [], bid: 1, bv: 0, tech: [], paths: [], heirlooms: [...heirlooms],
    mon: { stage: 0, paid: false, work: 0, done: false }, fest: 0, festJoin: 0, festIds: [], festCd: 0, cd: {}, foray: 0, buff: {}, raid: null, raidT: 150, raidN: 0, raidLast: '', ev: null, evT: 32, evLast: [], evN: 0, vote: null, over: false, players: {}, log: [], logN: 0 };
  for (const r of RES) S.res[r] = 0;
  S.res.food = 8; S.res.wood = 6; addFolk(S, 3);
  if (heirlooms.includes('book')) S.tech.push('handaxe', 'speech');
  return S;
}

// Fremde oder alte Stände reparieren: unbekannte Ids fallen weg, Zahlen werden begrenzt. v1 (viele Gebäude) wird auf Ausbaustufen umgerechnet.
export function load(raw) {
  if (!raw || typeof raw !== 'object' || !(num(raw.v) >= 1) || num(raw.v) > SAVE_VERSION || !/^[A-Z2-9]{5}$/.test(raw.code)) return null;
  const S = create(raw.code, num(raw.last, Date.now()), (Array.isArray(raw.heirlooms) ? raw.heirlooms : []).filter(h => HEIRLOOMS.includes(h)).slice(0, 50), clamp(num(raw.run, 1) | 0, 1, 999), () => .4);
  S.rev = Math.max(0, num(raw.rev) | 0); S.time = Math.max(0, num(raw.time)); S.age = clamp(num(raw.age) | 0, 0, AGES - 1); S.over = !!raw.over;
  for (const r of RES) S.res[r] = clamp(num(raw.res?.[r]), 0, 1e12);
  const pop = clamp(num(raw.pop, 3) | 0, 1, 200), okJob = j => JOBS.includes(j) && (!SITE[j] || SITE[j].from <= S.age);
  if (num(raw.v) === 1) {                                     // alt: viele gleiche Gebäude ohne Ort → je Typ eines, passend gestellt, Stufe nach Anzahl
    let k = 0; const put = (t, l) => { const b = auto(S, t, () => (k++ * .37) % 1); if (b) { S.b.push({ id: S.bid++, ...b, l: clamp(l, 1, 3), v: k % VARIANTS, hp: 0, d: 0 }); S.b.at(-1).hp = maxHp(S, S.b.at(-1)); } }, n = t => num(raw.bld?.[t]);
    for (let i = 0; i < Math.min(8, n('home')); i++) put('home', 1 + (n('home') > 8 + i) + (n('home') > 11 + i)); for (const t of ['food', 'wood', 'stone', 'know', 'mill', 'bakery', 'mine', 'smith']) if (n(t) > 0 && SITE[t].from <= S.age) put(t, Math.ceil(n(t) * 3 / { food: 8, wood: 6, stone: 6, know: 6, mill: 3, bakery: 3, mine: 3, smith: 3 }[t]));
    S.folk = []; S.uid = 0; for (const j of JOBS) for (let i = 0; i < clamp(num(raw.jobs?.[j]), 0, 90); i++) S.folk.push({ i: S.uid++, j }); while (S.folk.length < pop) S.folk.push({ i: S.uid++, j: '' }); S.folk.length = Math.max(1, Math.min(S.folk.length, 110)); S.auto = raw.auto !== false;
  } else {
    const ids = new Set(), used = new Set(), n = {}; for (const q of (Array.isArray(raw.b) ? raw.b : []).slice(0, 40)) {       // Ort muss auf der Karte liegen und frei sein; die Platzregel selbst wird nicht erneut geprüft (Karten-Updates)
      if (!q || !has(SITE, q.t) || SITE[q.t].from > S.age || (n[q.t] || 0) >= PLOT[q.t].n || !Number.isInteger(q.id) || ids.has(q.id)) continue; const b = { id: q.id, t: q.t, x: num(q.x) | 0, y: num(q.y) | 0, r: (num(q.r) | 0) & 3, l: clamp(num(q.l, 1) | 0, 1, SITE[q.t].max), v: clamp(num(q.v) | 0, 0, VARIANTS - 1), hp: 0, d: q.d ? 1 : 0 };
      const why = check({ b: S.b }, b); if (['water', 'reserved', 'hill', 'taken', 'rock'].includes(why)) { const a = auto(S, b.t); if (!a) continue; Object.assign(b, a); } b.hp = b.d ? 0 : clamp(num(q.hp, 1e9), 1, maxHp(S, b)); ids.add(b.id); n[b.t] = (n[b.t] || 0) + 1; S.b.push(b);
    } S.bid = S.b.reduce((a, b) => Math.max(a, b.id + 1), num(raw.bid, 1) | 0); S.bv = num(raw.bv) | 0;
    const seen = new Set(); S.folk = (Array.isArray(raw.folk) ? raw.folk : []).filter(f => f && Number.isInteger(f.i) && f.i >= 0 && f.i < 1e6 && !seen.has(f.i) && seen.add(f.i)).slice(0, 110).map(f => ({ i: f.i, j: okJob(f.j) ? f.j : '', ...(f.w > 0 ? { w: clamp(num(f.w), 0, 120) } : {}) })); S.uid = S.folk.reduce((a, f) => Math.max(a, f.i + 1), num(raw.uid) | 0);
    while (S.folk.length < 1) S.folk.push({ i: S.uid++, j: '' }); S.auto = !!raw.auto;
  }
  fit(S);
  S.fire = clamp(num(raw.fire, 50), 0, 100); S.tech = [...new Set((Array.isArray(raw.tech) ? raw.tech : []).filter(t => has(TECH, t)))];
  S.paths = (Array.isArray(raw.paths) ? raw.paths : []).filter(p => PATHS.includes(p)).slice(0, 2);
  const st = MON[S.age].stages; S.mon = { stage: clamp(num(raw.mon?.stage) | 0, 0, st.length - 1), paid: !!raw.mon?.paid, work: Math.max(0, num(raw.mon?.work)), done: !!raw.mon?.done };
  for (const k of ['fest', 'festJoin', 'festCd', 'foray']) S[k] = clamp(num(raw[k]), 0, 600);
  for (const p of PATHS) if (raw.cd?.[p] > 0) S.cd[p] = clamp(num(raw.cd[p]), 0, 600);
  for (const b in BUFF) if (raw.buff?.[b] > 0) S.buff[b] = clamp(num(raw.buff[b]), 0, 600);
  S.evLast = (Array.isArray(raw.evLast) ? raw.evLast : []).filter(k => has(EV, k)).slice(-4); S.evN = Math.max(0, num(raw.evN) | 0); S.evT = clamp(num(raw.evT, 50), 5, 200); S.raidT = clamp(num(raw.raidT, 120), 45, 600); S.raidN = clamp(num(raw.raidN) | 0, 0, 99); S.raidLast = String(raw.raidLast || '').slice(0, 12);
  for (const [id, p] of Object.entries(raw.players || {}).slice(0, 40)) if (okId(id) && p && typeof p === 'object')
    S.players[id] = { name: cleanName(p.name), role: ROLES.includes(p.role) ? p.role : 'harvest', color: COLORS.includes(p.color) ? p.color : COLORS[0], on: false, work: null, hits: Math.max(0, num(p.hits)), built: Math.max(0, num(p.built)), seen: num(p.seen) };
  S.log = (Array.isArray(raw.log) ? raw.log : []).filter(l => l && typeof l.k === 'string').slice(-60).map(l => ({ n: num(l.n), at: num(l.at), k: l.k.slice(0, 24), who: cleanName(l.who || ''), a: String(l.a ?? '').slice(0, 24), v: num(l.v) }));
  S.logN = Math.max(0, num(raw.logN));
  return S;
}
// Stand des Hosts beim Gast: wie load(), dazu alles, was nur im laufenden Spiel gilt
export function mirror(raw) {
  const S = load(raw); if (!S) return null;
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
export const site = (S, t) => S.b.find(b => b.t === t), lvl = (S, t) => { const b = site(S, t); return b && !b.d ? b.l : 0; };
const towers = S => of(S, 'tower').reduce((a, b) => a + (b.d ? 0 : b.l), 0);
// Arbeitsplätze: Nahrung, Holz, Stein und Wissen gehen auch ohne Gebäude (Beeren, Wald, Felsen, Lagerfeuer), dann mit wenig Platz
export function slots(S, j) {
  if (j === 'guard' || j === 'archer') return [2, 4, 6][S.age] + towers(S) * [1, 1, 2][S.age]; if (j === 'scout') return 2; if (j === 'build') return [3, 7, 12][S.age]; const d = SITE[j]; if (!d || d.from > S.age) return 0; const l = lvl(S, j);
  return d.from === 2 ? [0, 3, 5, 8][l] : [2 + l, 3 + 2 * l, 4 + 4 * l][S.age];
}
export const housing = S => Math.floor(CAMP + of(S, 'home').reduce((a, h) => a + (h.d ? 0 : SITE.home.cap[S.age][h.l - 1]), 0) + 1e-6);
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
export const placeCost = (S, t) => scale(S, SITE[t].cost[S.age], t === 'home' || t === 'tower' ? Math.pow(SITE[t].grow, Math.max(0, steps(S, t) + (S.age ? of(S, t).length * .3 : 0))) : 1);
export const upCost = (S, b) => (b.l >= SITE[b.t].max ? null : scale(S, SITE[b.t].cost[S.age], b.t === 'home' ? Math.pow(SITE.home.grow, steps(S, 'home')) : Math.pow(SITE[b.t].grow, b.l)));
export const fixCost = (S, b) => scale(S, SITE[b.t].cost[S.age], .35 * (1 + .5 * (b.l - 1)));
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
  if (['mill', 'smith'].includes(job) && T('wheel')) m *= 1.6;
  if (['mill', 'bakery', 'mine', 'smith'].includes(job) && T('guilds')) m *= 1.3;
  return m * lvlMul(S, job);
}
// Mögliche Leistung je Aufgabe und Sekunde (vor Engpässen)
export function gross(S, job) {
  let g = (S.eff[job] || 0) * YIELD[job][S.age]; if (job === 'food') g += free(S) * .1 * [1, 2, 4][S.age];
  return g * mult(S, job);
}
// Netto je Rohstoff inkl. Ketten; chain zeigt, was gebremst wird
export function flow(S) {
  const g = {}, d = {}, chain = {}; for (const r of RES) d[r] = 0; for (const j of JOBS) g[j] = gross(S, j);
  d.food = g.food; d.wood = g.wood; d.stone = g.stone; d.know = g.know; d.ore = g.mine;
  const step = (job, out, ins) => {
    let k = 1; for (const r of ins) if (S.res[r] < g[job] * 2) k = Math.min(k, g[job] > 0 ? clamp(Math.max(0, d[r]) / g[job], 0, 1) : 1);
    chain[job] = k; for (const r of ins) d[r] -= g[job] * k; d[out] += g[job] * k;
  };
  step('mill', 'flour', INPUT.mill); step('bakery', 'bread', INPUT.bakery); step('smith', 'tools', INPUT.smith);
  return { d, g, chain };
}
export function handPower(S, node, pid) {
  const p = S.players[pid], T = t => S.tech.includes(t);
  let m = HAND[S.age]; if (T('handaxe')) m *= 2; if (T('spear') && node === 'food') m *= 1.5;
  m *= 1 + .5 * pathN(S, 'war'); m *= 1 + .5 * heir(S, 'flint');
  if (p && ROLE_AREA[p.role].includes(node)) m *= 2;
  if (S.fest > 0) m *= 2; for (const b in S.buff) if (S.buff[b] > 0) m *= BUFF[b][node] ?? BUFF[b].all ?? 1;
  if (node === 'know') m *= .6; if (['mill', 'bakery'].includes(node)) m *= .7; if (['mine', 'smith'].includes(node)) m *= .35;
  return (m * .45 + gross(S, node) * .03) * crew(S);
}
export const comboN = (S, node) => Math.max(1, online(S).filter(p => p.work === node).length);
export const comboMul = n => 1 + .25 * (Math.max(1, n) - 1);
// Jeder zusätzliche Mitspieler hilft, aber nicht voll: sonst wäre das Tal zu viert in Minuten fertig
export const crew = S => 1 / (1 + .5 * Math.max(0, online(S).length - 1));
// Was ein Spieler gerade je Sekunde schafft (Anzeige am Ort)
export function handRate(S, node, pid) {
  const c = comboMul(comboN(S, node)), p = S.players[pid];
  if (node === 'event') return (S.raid ? HERO[S.age] * (1 + .5 * pathN(S, 'war')) : 1) * RATE * (p?.role === 'spirit' ? 2 : 1); if (node === 'monument') return RATE * .4 * (p?.role === 'craft' ? 2 : 1) * (S.tech.includes('masonry') ? 1.5 : 1) * c * crew(S);
  return handPower(S, node, pid) * RATE * c;
}
const node = (S, n) => (n === 'event' ? (S.raid ? (S.raid.warn > 0 ? null : n) : S.ev && EV[S.ev.k].t !== 'buff' ? n : null) : n === 'monument' ? (S.mon.paid && !S.mon.done ? n : null) : has(NODE_RES, n) && SITE[n].from <= S.age && (SITE[n].from < 2 || lvl(S, n) > 0) ? n : null);
export const canWork = (S, n) => !!node(S, n);
export function leapReady(S) { return S.mon.done && S.pop >= NEED_POP[S.age] && S.tech.includes(Object.keys(TECH).find(t => TECH[t].age === S.age && TECH[t].req)) && !S.over; }
export const monStage = S => { const m = MON[S.age].stages[S.mon.stage], k = coop(S); if (k === 1) return m; const cost = {}; for (const r in m.cost) cost[r] = Math.round(m.cost[r] * k / 5) * 5; return { cost, work: m.work * k }; };

// ---------- Zeit ----------
export function log(S, k, who = '', a = '', v = 0) { S.log.push({ n: ++S.logN, at: S.last, k, who, a, v: Math.round(v) }); if (S.log.length > 60) S.log.shift(); }
export const api = { log: (...a) => log(...a), loot, addFolk, online: S => online(S), mult: (S, j) => mult(S, j), skilled: (S, f, j) => skilled(S, f, j), count, fit, maxHp, raid: (S, k, rnd, w) => startRaid(S, k, rnd, api, w) };
function finishStage(S) {
  const M = MON[S.age];
  if (S.mon.stage < M.stages.length - 1) { S.mon.stage++; S.mon.paid = false; S.mon.work = 0; log(S, 'stage', '', M.id, S.mon.stage); }
  else { S.mon.done = true; S.mon.work = M.stages[S.mon.stage].work; log(S, 'monument', '', M.id); }
}
// Spieler arbeiten am Ort, den sie zuletzt angetippt haben, bis sie noch einmal tippen. Gibt ihre Schlagkraft im Kampf zurück.
function work(S, dt, rnd) {
  let hero = 0;
  for (const [id, p] of Object.entries(S.players)) {
    if (!p.on || !p.work) continue; if (!node(S, p.work)) { const b = node(S, p.back); p.work = b; p.back = null; if (!b) continue; }
    const n = p.work, v = handRate(S, n, id) * dt; p.hits += dt * RATE;
    if (n === 'event' && S.raid) { hero += v / dt; continue; }
    if (n === 'event') { if (!S.ev.ids.includes(id)) S.ev.ids.push(id); hitEvent(S, v, rnd); continue; }
    if (n === 'monument') { S.mon.work += v; if (S.mon.work >= monStage(S).work) finishStage(S); continue; }
    let x = v; for (const r of INPUT[n] || []) x = Math.min(x, S.res[r]); for (const r of INPUT[n] || []) S.res[r] -= x; S.res[NODE_RES[n]] += x;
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
  S.time += dt;
  if (live) { const hero = work(S, dt, rnd); if (S.raid) for (let q = dt; q > 1e-6; q -= .25) if (raidStep(S, Math.min(.25, q), rnd, api, hero)) { endRaid(S, rnd); break; } }
  for (const f of S.folk) if (f.w > 0 && (f.w -= dt) <= 0) { delete f.w; count(S); }
  if (!S.raid) for (const b of S.b) if (!b.d && b.hp < maxHp(S, b)) b.hp = Math.min(maxHp(S, b), b.hp + maxHp(S, b) * (.008 + .006 * (S.eff.build || 0)) * dt);      // Bauleute flicken Schäden
  const { d, g, chain } = flow(S);
  for (const r of RES) S.res[r] = Math.max(0, S.res[r] + d[r] * dt);
  if (S.age === 0 && live) S.fire = Math.max(0, S.fire - dt * (S.tech.includes('embers') ? .4 : .8) * (S.buff.storm > 0 ? 3 : 1));
  if (S.age === 0 && live && S.fire < 50 && S.res.wood >= 3 && (S.eff.know > 0 || online(S).some(p => p.work === 'know'))) { S.res.wood -= 3; S.fire += 22; }      // wer am Lagerfeuer erzählt, legt auch nach
  for (const k of ['fest', 'festJoin', 'festCd']) S[k] = Math.max(0, S[k] - dt);
  for (const o of [S.cd, S.buff]) for (const p in o) { o[p] -= dt; if (o[p] <= 0) delete o[p]; }
  if (S.foray > 0) { S.foray -= dt; if (S.foray <= 0) { S.foray = 0; const v = loot(S, 110); log(S, 'raidBack', '', '', v); } }
  // Zuzug: braucht Platz und Nahrung (Mittelalter: Brot)
  S.popT += dt;
  if (S.popT >= 2.5) { S.popT = 0; const r = popRes(S), c = popCost(S); if (S.pop < housing(S) && S.res[r] >= c) { S.res[r] -= c; addFolk(S); } }
  if (S.auto && free(S)) assignFree(S);
  if (S.mon.paid && !S.mon.done) { S.mon.work += dt * (.15 + g.build); if (S.mon.work >= monStage(S).work) finishStage(S); }
  if (live) {
    if (S.ev) { S.ev.left -= dt; if (S.ev.left <= 0) { const k = S.ev.k, t = EV[k].t; S.burn = S.ev.b; S.ev = null; S.evT = CALM + rnd() * 22; if (t === 'threat') { log(S, 'evLose', '', k, fail(S, k, api)); count(S); } else if (t === 'work') log(S, 'evGone', '', k); } }
    else if (!S.vote && !S.over && !S.raid && (S.evT -= dt) <= 0) nextEvent(S, rnd);
    if (!S.raid && !S.over && !(S.vote && S.vote.k !== 'ev') && (S.raidT -= dt) <= 0 && !S.ev) { const L = Object.keys(RAID).filter(k => RAID[k].age === S.age && k !== S.raidLast && !(RAID[k].fly && S.raidN < 2)); S.raidLast = L[Math.floor(rnd() * L.length)] || S.raidLast; startRaid(S, S.raidLast, rnd, api); }
    if (S.vote) { S.vote.left -= dt; const on = online(S), ids = Object.keys(S.players).filter(i => S.players[i].on); if ((on.length && ids.every(i => S.vote.v[i])) || (S.vote.left <= 0 && (Object.keys(S.vote.v).length || S.vote.k === 'ev'))) closeVote(S, rnd); else if (S.vote.left <= 0) S.vote.left = 45; }
  }
  return { g, chain };
}
// Ende eines Überfalls: gewonnen, wenn alle Angreifer weg sind
function endRaid(S, rnd) {
  const r = S.raid, won = !r.u.length; S.raid = null; S.raidT = (won ? 105 : 170) + rnd() * 45; if (!won) S.raidN = Math.max(0, S.raidN - 2); S.evT = Math.max(S.evT, 15); for (const p of Object.values(S.players)) if (p.work === 'event') { p.work = node(S, p.back); p.back = null; }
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
  const W = { food: 1.25, wood: 1, stone: 1, know: 1, mill: 1.1, bakery: 1.1, mine: 1, smith: 1, build: (S.mon.paid && !S.mon.done) || S.b.some(b => b.d || b.hp < maxHp(S, b)) ? .5 : .08, guard: .45, archer: .3, scout: .06 };
  for (;;) {
    const idle = S.folk.filter(f => !f.j && !f.w); if (!idle.length) break;
    let best = null, bv = Infinity; for (const j of JOBS) { const n = slots(S, j); if (S.jobs[j] >= n) continue; const v = (S.jobs[j] + .5) / (W[j] * Math.sqrt(n)); if (v < bv) { bv = v; best = j; } }
    if (!best) break; (idle.find(f => skilled(S, f, best)) || idle[0]).j = best; count(S);
  }
}
// Automatik: bei neuen Arbeitsplätzen alle neu verteilen, sonst bliebe z. B. die erste Mühle leer, solange alte Felder alle Leute binden
function rebalance(S) { for (const f of S.folk) f.j = ''; count(S); assignFree(S); }
function loot(S, sec, dry = false) { const f = flow(S).g, base = [30, 220, 1100][S.age] * sec / 45; let t = 0; for (const r of ['food', 'wood', 'stone']) { const v = Math.max(base, f[r] * sec); if (!dry) S.res[r] += v; t += v; } return dry ? t / 3 : t; }

// ---------- Abstimmung und Zeitsprung ----------
function closeVote(S, rnd) {
  const V = S.vote, n = {}; for (const x of Object.values(V.v)) n[x] = (n[x] || 0) + 1; S.vote = null;
  const top = Math.max(0, ...Object.values(n)), winr = Object.keys(n).filter(k => n[k] === top), pick = winr[Math.floor(rnd() * winr.length)];
  if (V.k === 'ev') { const x = pick || opts(S, V.e).at(-1); S.evT = CALM + rnd() * 25; const r = choose(S, V.e, x, V.n, rnd, api); count(S); log(S, 'chose', '', V.e + '.' + r, 0); if (r === 'siege') { S.raidLast = 'knights'; if (!S.raid) startRaid(S, 'knights', rnd, api, 30); } }
  else if (V.k === 'path') { S.paths.push(pick); leap(S, rnd); log(S, 'leap', '', pick, S.age); } else renew(S, pick);
}
function leap(S, rnd) {
  S.age++; S.mon = { stage: 0, paid: false, work: 0, done: false }; S.ev = null; S.evT = 30; S.evN = 0; S.fest = 0; S.festCd = 0; S.foray = 0; S.raid = null; S.raidT = 95; S.raidN = 0; S.buff = {}; S.bv++;
  for (const b of S.b) { b.l = 1; b.d = 0; b.v = pickVar(rnd); b.hp = maxHp(S, b); } for (const f of S.folk) delete f.w;
  for (const p of Object.values(S.players)) if (p.work === 'monument' || p.work === 'event') p.work = null;
  fit(S); if (S.age === 2) S.res.bread += 120; if (S.auto) rebalance(S);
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
    case 'work': { if (a.node == null) { p.work = p.back = null; return yes(); } const n = node(S, String(a.node)); if (!n) return no(a.node === 'monument' ? 'unpaid' : undefined); if ((n === 'event' || n === 'monument') && p.work && p.work !== 'event' && p.work !== 'monument') p.back = p.work; p.work = n; return yes({ k: 'work', pid, node: n }); }
    case 'fire': if (S.age || S.fire > 96) return no(); if (S.res.wood < 3) return no('poor'); S.res.wood -= 3; S.fire = Math.min(100, S.fire + (p.role === 'spirit' ? 34 : 22)); return yes({ k: 'fire', pid });
    // Bauen: platzieren, ausbauen, versetzen, wiederaufbauen. Welche Variante es wird, entscheidet der Zufall.
    case 'place': {
      const t = String(a.b), b = { t, x: num(a.x, -1) | 0, y: num(a.y, -1) | 0, r: (num(a.r) | 0) & 3 }; if (!canBuild(S, t)) return no('max'); const why = check(S, b); if (why) return no(why); const c = placeCost(S, t); if (!canPay(S, c)) return no('poor');
      pay(S, c); p.built++; const o = { id: S.bid++, ...b, l: 1, v: pickVar(rnd), hp: 0, d: 0 }; o.hp = maxHp(S, o); S.b.push(o); S.bv++; if (S.auto) rebalance(S); log(S, 'build', p.name, t + '.' + S.age, o.id); return yes({ k: 'build', pid, id: o.id });
    }
    case 'up': { const b = S.b.find(b => b.id === a.id); if (!b || b.d) return no(); const c = upCost(S, b); if (!c) return no('max'); if (!canPay(S, c)) return no('poor'); pay(S, c); p.built++; b.l++; b.v = pickVar(rnd); b.hp = maxHp(S, b); if (S.auto && b.t !== 'home') rebalance(S); log(S, 'up', p.name, b.t + '.' + S.age, b.l); return yes({ k: 'up', pid, id: b.id }); }
    case 'fix': { const b = S.b.find(b => b.id === a.id); if (!b?.d) return no(); if (S.raid && !(S.raid.warn > 0)) return no('raid'); const c = fixCost(S, b); if (!canPay(S, c)) return no('poor'); pay(S, c); p.built++; b.d = 0; b.hp = maxHp(S, b); S.bv++; if (S.auto) rebalance(S); log(S, 'fix', p.name, b.t + '.' + S.age, b.l); return yes({ k: 'build', pid, id: b.id }); }
    case 'move': { const b = S.b.find(b => b.id === a.id); if (!b || b.d) return no(); if (S.raid && !(S.raid.warn > 0)) return no('raid'); const n = { ...b, x: num(a.x, -1) | 0, y: num(a.y, -1) | 0, r: (num(a.r) | 0) & 3 }, why = check(S, n); if (why) return no(why); Object.assign(b, n); S.bv++; return yes({ k: 'build', pid, id: b.id }); }
    case 'tech': { const t = String(a.id); if (!has(TECH, t) || TECH[t].age > S.age || S.tech.includes(t)) return no(); const c = techCost(S, t); if (S.res.know < c) return no('poor'); S.res.know -= c; S.tech.push(t); log(S, 'tech', p.name, t); return yes({ k: 'tech', pid, node: 'know' }); }
    // Eine Person einteilen (id) oder eine Aufgabe um eine Person ändern (j, n)
    case 'assign': { const f = S.folk.find(f => f.i === a.id), j = String(a.j || ''); if (!f || (j && !JOBS.includes(j)) || f.j === j) return no(); if (j && S.jobs[j] >= slots(S, j)) return no('full'); f.j = j; S.auto = false; count(S); return yes({ k: 'assign', pid, id: f.i }); }
    case 'job': {
      const j = String(a.j); if (!JOBS.includes(j)) return no();
      if (num(a.n) > 0) { if (S.jobs[j] >= slots(S, j)) return no('full'); const idle = S.folk.filter(f => !f.j && !f.w), f = idle.find(f => skilled(S, f, j)) || idle[0]; if (!f) return no('nofree'); f.j = j; }
      else { const on = S.folk.filter(f => f.j === j), f = on.find(f => !skilled(S, f, j)) || on[0]; if (!f) return no(); f.j = ''; }
      S.auto = false; count(S); return yes();
    }
    case 'auto': S.auto = a.on === undefined ? !S.auto : !!a.on; if (S.auto) rebalance(S); return yes();
    case 'pay': { if (S.mon.paid || S.mon.done) return no(); const c = monStage(S).cost; if (!canPay(S, c)) return no('poor'); pay(S, c); S.mon.paid = true; p.built++; log(S, 'pay', p.name, MON[S.age].id, S.mon.stage + 1); if (S.auto) rebalance(S); return yes({ k: 'pay', pid, node: 'monument' }); }
    case 'fest': {
      if (!S.age) return no();
      if (S.fest > 0) { if (S.festJoin <= 0 || S.festIds.includes(pid)) return no(); S.festIds.push(pid); S.fest += p.role === 'spirit' ? 15 : 10; log(S, 'dance', p.name); return yes({ k: 'fest', pid }); }
      if (S.festCd > 0) return no('cd'); const c = festCost(S); if (!canPay(S, c)) return no('poor'); pay(S, c); S.fest = p.role === 'spirit' ? 45 : 30; S.festJoin = 15; S.festIds = [pid]; S.festCd = FEST_CD; log(S, 'fest', p.name); return yes({ k: 'fest', pid });
    }
    case 'trade': {
      const r = tradeRate(S), from = String(a.from), to = String(a.to), part = clamp(num(a.part, .25), .05, 1); if (!r) return no();
      if (!has(S.res, from) || !has(S.res, to) || from === to || to === 'know' || from === 'know') return no(); if (S.age < 2 && [from, to].some(x => RES.indexOf(x) > 3)) return no();
      const v = Math.floor(S.res[from] * part); if (v < 1) return no('poor'); S.res[from] -= v; S.res[to] += v / r / ([from, to].includes('tools') || [from, to].includes('bread') ? (to === 'tools' || to === 'bread' ? 2 : .7) : 1); return yes({ k: 'trade', pid });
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
// Optionen und Preise der laufenden Entscheidung (Anzeige und Prüfung)
export const voteOpts = S => (S.vote?.k === 'ev' ? opts(S, S.vote.e) : []);
export function optCost(S, x) { const c = S.vote?.k === 'ev' && EV[S.vote.e].o[x]?.c; if (!c) return null; const o = {}; for (const r in c) if (RES.indexOf(r) < 4 || S.age === 2) o[r] = Math.ceil(S.vote.n * c[r]); return o; }
