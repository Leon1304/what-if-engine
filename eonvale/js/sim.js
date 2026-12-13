// Eonvale – Spiellogik ohne Grafik, DOM und Netz. Läuft beim Host (bzw. solo); Gäste zeigen nur den Stand an.
// Liefert nur Ids und Zahlen, Texte stehen in lang.js. Alles, was ein Mitspieler auslöst, geht durch act() und wird dort geprüft.
export const SAVE_VERSION = 1;
export const RES = ['food', 'wood', 'stone', 'know', 'flour', 'bread', 'ore', 'tools'];
export const ROLES = ['harvest', 'craft', 'wisdom', 'spirit'];
export const PATHS = ['trade', 'lore', 'war'];
export const HEIRLOOMS = ['flint', 'coin', 'book'];
export const COLORS = ['#e4572e', '#2e86de', '#f2b705', '#8e44ad', '#17a589', '#e84393'];
export const AGES = 3, MAX_PLAYERS = 6, OFFLINE_FULL = 600;
export const CALLS = ['food', 'wood', 'stone', 'monument', 'thanks', 'brb'];

// Gebäude bleiben beim Zeitsprung stehen und werden zur Fassung des neuen Zeitalters
export const BLD = {
  home:   { from: 0, cap: [2, 4, 6], cost: [{ wood: 12 }, { wood: 45, stone: 20 }, { wood: 220, stone: 130 }], grow: 1.2, max: 14 },
  food:   { from: 0, job: 'food', slots: 3, cost: [{ wood: 14 }, { wood: 40 }, { wood: 240, stone: 60 }], grow: 1.32, max: 8 },
  wood:   { from: 0, job: 'wood', slots: 3, cost: [{ stone: 10 }, { stone: 26, wood: 20 }, { stone: 170, wood: 80 }], grow: 1.36, max: 6 },
  stone:  { from: 0, job: 'stone', slots: 3, cost: [{ wood: 18 }, { wood: 55 }, { wood: 300 }], grow: 1.36, max: 6 },
  know:   { from: 1, job: 'know', slots: 2, cost: [null, { wood: 60, stone: 45 }, { wood: 280, stone: 300 }], grow: 1.42, max: 6 },
  mill:   { from: 2, job: 'mill', slots: 2, cost: [null, null, { wood: 260, stone: 120 }], grow: 1.5, max: 3 },
  bakery: { from: 2, job: 'bakery', slots: 2, cost: [null, null, { wood: 180, stone: 200 }], grow: 1.5, max: 3 },
  mine:   { from: 2, job: 'mine', slots: 3, cost: [null, null, { wood: 340 }], grow: 1.5, max: 3 },
  smith:  { from: 2, job: 'smith', slots: 2, cost: [null, null, { stone: 280, wood: 160 }], grow: 1.5, max: 3 },
};
export const JOBS = Object.values(BLD).filter(b => b.job).map(b => b.job);

export const TECH = {
  handaxe:  { age: 0, cost: 10 },
  spear:    { age: 0, cost: 24 },
  embers:   { age: 0, cost: 36 },
  speech:   { age: 0, cost: 55 },
  farming:  { age: 0, cost: 130, req: true },
  plough:   { age: 1, cost: 200 },
  bronze:   { age: 1, cost: 320 },
  writing:  { age: 1, cost: 450 },
  coins:    { age: 1, cost: 600 },
  masonry:  { age: 1, cost: 1150, req: true },
  rotation: { age: 2, cost: 1500 },
  wheel:    { age: 2, cost: 2100 },
  guilds:   { age: 2, cost: 3000 },
  print:    { age: 2, cost: 4000 },
  steam:    { age: 2, cost: 9000, req: true },
};

// Großes Bauwerk je Zeitalter: erst bezahlen, dann anpacken (Klicks aller Spieler + etwas von selbst)
export const MON = [
  { id: 'circle', stages: [{ cost: { wood: 70, stone: 95 }, work: 80 }] },
  { id: 'temple', stages: [{ cost: { wood: 900, stone: 1000, food: 600 }, work: 170 }, { cost: { wood: 1500, stone: 2100, food: 1100 }, work: 260 }] },
  { id: 'great', stages: [
    { cost: { stone: 2600, wood: 2200, bread: 260 }, work: 280 },
    { cost: { stone: 4600, bread: 900, tools: 160 }, work: 360 },
    { cost: { stone: 6500, wood: 5200, tools: 380 }, work: 450 },
    { cost: { bread: 2600, tools: 650, know: 1800 }, work: 560 }] },
];
export const NEED_POP = [12, 30, 60];

const YIELD = { food: [0, .85, 1.7], wood: [0, .7, 1.9], stone: [0, .58, 1.6], know: [0, .34, .9], mill: [0, 0, 2.6], bakery: [0, 0, 2.2], mine: [0, 0, .85], smith: [0, 0, .62] };
const PASSIVE = { food: .45, wood: .34, stone: .28 };                     // Steinzeit: je Gebäude, noch ohne Berufe
const HAND = [1, 4, 15];
export const NODE_RES = { food: 'food', wood: 'wood', stone: 'stone', know: 'know', mill: 'flour', bakery: 'bread', mine: 'ore', smith: 'tools' };
const ROLE_AREA = { harvest: ['food', 'mill', 'bakery'], craft: ['wood', 'stone', 'mine', 'smith', 'monument'], wisdom: ['know'], spirit: ['event'] };
const EVENTS = ['mammoth', 'caravan', 'fair'];
export const ABILITY_CD = 120, FEST_CD = 120, TICK_MAX = 5;

const num = (v, d = 0) => (Number.isFinite(+v) ? +v : d);
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);

export function create(code, now = Date.now(), heirlooms = [], run = 1) {
  const S = { v: SAVE_VERSION, code, rev: 0, run, last: now, time: 0, age: 0, res: {}, pop: 3, popT: 0, fire: 70, jobs: {}, auto: true, bld: {}, tech: [], paths: [], heirlooms: [...heirlooms],
    mon: { stage: 0, paid: false, work: 0, done: false }, fest: 0, festJoin: 0, festIds: [], festCd: 0, cd: {}, raid: 0, ev: null, evT: 45, vote: null, over: false, players: {}, log: [], logN: 0, combo: {} };
  for (const r of RES) S.res[r] = 0;
  for (const j of JOBS) S.jobs[j] = 0;
  for (const b in BLD) S.bld[b] = 0;
  S.res.food = 8; S.res.wood = 6;
  if (heirlooms.includes('book')) S.tech.push('handaxe', 'speech');
  return S;
}

// Fremde oder alte Stände reparieren: unbekannte Ids fallen weg, Zahlen werden begrenzt
export function load(raw) {
  if (!raw || typeof raw !== 'object' || !(num(raw.v) >= 1) || num(raw.v) > SAVE_VERSION || !/^[A-Z2-9]{5}$/.test(raw.code)) return null;
  const S = create(raw.code, num(raw.last, Date.now()), (Array.isArray(raw.heirlooms) ? raw.heirlooms : []).filter(h => HEIRLOOMS.includes(h)).slice(0, 50), clamp(num(raw.run, 1) | 0, 1, 999));
  S.rev = Math.max(0, num(raw.rev) | 0); S.time = Math.max(0, num(raw.time)); S.age = clamp(num(raw.age) | 0, 0, AGES - 1); S.over = !!raw.over;
  for (const r of RES) S.res[r] = clamp(num(raw.res?.[r]), 0, 1e12);
  for (const b in BLD) S.bld[b] = clamp(num(raw.bld?.[b]) | 0, 0, BLD[b].max);
  S.pop = clamp(num(raw.pop, 3) | 0, 1, 400); S.fire = clamp(num(raw.fire, 50), 0, 100); S.auto = raw.auto !== false;
  S.tech = [...new Set((Array.isArray(raw.tech) ? raw.tech : []).filter(t => has(TECH, t)))];
  S.paths = (Array.isArray(raw.paths) ? raw.paths : []).filter(p => PATHS.includes(p)).slice(0, 2);
  for (const j of JOBS) S.jobs[j] = clamp(num(raw.jobs?.[j]) | 0, 0, slots(S, j));
  while (free(S) < 0) S.jobs[JOBS.find(j => S.jobs[j] > 0)]--;
  const st = MON[S.age].stages; S.mon = { stage: clamp(num(raw.mon?.stage) | 0, 0, st.length - 1), paid: !!raw.mon?.paid, work: Math.max(0, num(raw.mon?.work)), done: !!raw.mon?.done };
  for (const k of ['fest', 'festJoin', 'festCd', 'raid']) S[k] = clamp(num(raw[k]), 0, 600);
  for (const p of PATHS) if (raw.cd?.[p] > 0) S.cd[p] = clamp(num(raw.cd[p]), 0, 600);
  for (const [id, p] of Object.entries(raw.players || {}).slice(0, 40)) if (okId(id) && p && typeof p === 'object')
    S.players[id] = { name: cleanName(p.name), role: ROLES.includes(p.role) ? p.role : 'harvest', color: COLORS.includes(p.color) ? p.color : COLORS[0], on: false, hits: Math.max(0, num(p.hits)), built: Math.max(0, num(p.built)), seen: num(p.seen) };
  S.log = (Array.isArray(raw.log) ? raw.log : []).filter(l => l && typeof l.k === 'string').slice(-60).map(l => ({ n: num(l.n), at: num(l.at), k: l.k.slice(0, 24), who: cleanName(l.who || ''), a: String(l.a ?? '').slice(0, 24), v: num(l.v) }));
  S.logN = Math.max(0, num(raw.logN));
  return S;
}
export const cleanName = s => String(s ?? '').replace(/[\u0000-\u001f<>&"'`]/g, '').trim().slice(0, 16);
export const okId = id => typeof id === 'string' && id !== 'undefined' && /^[a-z0-9]{6,24}$/.test(id);

// ---------- Ableitungen (rein lesend, auch für die Anzeige) ----------
export const slots = (S, job) => { const b = Object.keys(BLD).find(k => BLD[k].job === job); return S.age > 0 && b ? S.bld[b] * BLD[b].slots : 0; };
export const free = S => S.pop - JOBS.reduce((a, j) => a + S.jobs[j], 0);
export const housing = S => 4 + S.bld.home * BLD.home.cap[S.age];
export const online = S => Object.values(S.players).filter(p => p.on);
export const pathN = (S, p) => S.paths.filter(x => x === p).length;
export const heir = (S, h) => S.heirlooms.filter(x => x === h).length;
export const popRes = S => (S.age === 2 ? 'bread' : 'food');
export const popCost = S => (S.age === 2 ? Math.round(6 + S.pop * .7) : Math.round(5 * Math.pow(1.13, S.pop)));
export function cost(S, b) {
  const base = BLD[b].cost[S.age]; if (!base) return null;
  const n = Math.max(0, S.bld[b] - (S.age > BLD[b].from ? Math.min(S.bld[b], 3) : 0));      // übernommene Gebäude verteuern den Neuanfang nur wenig
  const k = Math.pow(BLD[b].grow, n) * Math.pow(.85, pathN(S, 'trade')), o = {};
  for (const r in base) o[r] = Math.ceil(base[r] * k);
  return o;
}
export const techCost = (S, t) => Math.ceil(TECH[t].cost * Math.pow(.8, pathN(S, 'lore')));
export const canPay = (S, c) => !!c && Object.keys(c).every(r => S.res[r] >= c[r]);
const pay = (S, c) => { for (const r in c) S.res[r] -= c[r]; };
export const tradeRate = S => [0, 3, 2, 1.5][Math.max(S.tech.includes('coins') || heir(S, 'coin') ? 1 : 0, pathN(S, 'trade') ? 1 + pathN(S, 'trade') : 0)];
export const festCost = S => (S.age === 2 ? { bread: 15 + S.pop } : { food: 50 + S.pop * 5 });

export function mult(S, job) {
  const T = t => S.tech.includes(t), on = online(S);
  let m = 1 + .12 * S.heirlooms.length;
  m *= 1 + .05 * Math.max(0, on.length - 1);
  if (on.some(p => p.role !== 'spirit' && ROLE_AREA[p.role].includes(job))) m *= 1.15;
  if (S.fest > 0) m *= 2;
  if (S.raid > 0) m *= .7;
  if (S.age === 0) m *= .4 + .6 * S.fire / 100;
  if (S.age > 0) m *= 1.05;                                    // Steinkreis wirkt als Ruine weiter
  if (S.age > 1) m *= 1.1;                                     // Tempelruine
  if (job === 'food') { if (T('spear')) m *= 1.4; if (T('plough')) m *= 1.5; if (T('rotation')) m *= 1.5; }
  if (job === 'wood' || job === 'stone') { if (T('bronze')) m *= 1.4; if (T('guilds')) m *= 1.3; }
  if (job === 'know') { if (T('speech')) m *= 1.5; if (T('writing')) m *= 1.5; if (T('print')) m *= 1.8; m *= 1 + .4 * pathN(S, 'lore'); }
  if (['mill', 'smith'].includes(job) && T('wheel')) m *= 1.6;
  if (['mill', 'bakery', 'mine', 'smith'].includes(job) && T('guilds')) m *= 1.3;
  return m;
}
// Mögliche Leistung je Beruf und Sekunde (vor Engpässen)
export function gross(S, job) {
  let g = S.age ? S.jobs[job] * YIELD[job][S.age] : (PASSIVE[job] || 0) * S.bld[job];
  if (job === 'food') g += (S.age ? free(S) * .12 * [1, 2, 2][S.age] : S.pop * .1);
  if (job === 'know' && !S.age) g += S.pop * .035;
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
  step('mill', 'flour', ['food']); step('bakery', 'bread', ['flour']); step('smith', 'tools', ['ore', 'wood']);
  return { d, g, chain };
}
export function handPower(S, node, pid) {
  const p = S.players[pid], T = t => S.tech.includes(t);
  let m = HAND[S.age]; if (T('handaxe')) m *= 2; if (T('spear') && node === 'food') m *= 1.5;
  m *= 1 + .5 * pathN(S, 'war'); m *= 1 + .5 * heir(S, 'flint');
  if (p && ROLE_AREA[p.role].includes(node)) m *= 2;
  if (S.fest > 0) m *= 2;
  if (node === 'know') m *= .6; if (['mill', 'bakery'].includes(node)) m *= .7; if (['mine', 'smith'].includes(node)) m *= .35;
  return (m + gross(S, node) * .04) * crew(S);
}
export const comboN = (S, node) => (S.combo[node] ? Math.max(1, Object.values(S.combo[node]).filter(t => S.time - t < 4).length) : 1);
export const comboMul = n => 1 + .25 * (Math.max(1, n) - 1);
// Jeder zusätzliche Mitspieler hilft, aber nicht voll: sonst wäre das Tal zu viert in Minuten fertig (2 → ×1,7 · 4 → ×2,7 mit Zusammenarbeit)
export const crew = S => 1 / (1 + .5 * Math.max(0, online(S).length - 1));
export function leapReady(S) { return S.mon.done && S.pop >= NEED_POP[S.age] && S.tech.includes(Object.keys(TECH).find(t => TECH[t].age === S.age && TECH[t].req)) && !S.over; }
export const monStage = S => MON[S.age].stages[S.mon.stage];

// ---------- Zeit ----------
function log(S, k, who = '', a = '', v = 0) { S.log.push({ n: ++S.logN, at: S.last, k, who, a, v: Math.round(v) }); if (S.log.length > 60) S.log.shift(); }
function finishStage(S) {
  const M = MON[S.age];
  if (S.mon.stage < M.stages.length - 1) { S.mon.stage++; S.mon.paid = false; S.mon.work = 0; log(S, 'stage', '', M.id, S.mon.stage); }
  else { S.mon.done = true; S.mon.work = M.stages[S.mon.stage].work; log(S, 'monument', '', M.id); }
}
function step(S, dt, live, rnd) {
  S.time += dt;
  const { d, g, chain } = flow(S);
  for (const r of RES) S.res[r] = Math.max(0, S.res[r] + d[r] * dt);
  if (S.age === 0 && live) S.fire = Math.max(0, S.fire - dt * (S.tech.includes('embers') ? .4 : .8));
  for (const k of ['fest', 'festJoin', 'festCd']) S[k] = Math.max(0, S[k] - dt);
  for (const p in S.cd) { S.cd[p] -= dt; if (S.cd[p] <= 0) delete S.cd[p]; }
  if (S.raid > 0) { S.raid -= dt; if (S.raid <= 0) { S.raid = 0; const v = loot(S, 110); log(S, 'raidBack', '', '', v); } }
  // Zuzug: braucht Platz und Nahrung (Mittelalter: Brot)
  S.popT += dt;
  if (S.popT >= 2.5) { S.popT = 0; const r = popRes(S), c = popCost(S); if (S.pop < housing(S) && S.res[r] >= c) { S.res[r] -= c; S.pop++; } }
  if (S.age > 0 && S.auto) assignFree(S);
  if (S.mon.paid && !S.mon.done) { S.mon.work += dt * (.3 + S.pop * .018); if (S.mon.work >= monStage(S).work) finishStage(S); }
  if (live) {
    if (S.ev) { S.ev.left -= dt; if (S.ev.left <= 0) { log(S, 'evGone', '', S.ev.k); S.ev = null; S.evT = 70 + rnd() * 50; } }
    else if (!S.vote && !S.over && (S.evT -= dt) <= 0) { const n = Math.max(1, online(S).length); S.ev = { k: EVENTS[S.age], hp: 16 + 12 * n, max: 16 + 12 * n, left: 25, ids: [] }; log(S, 'ev', '', S.ev.k); }
    if (S.vote) { S.vote.left -= dt; const on = online(S), ids = Object.keys(S.players).filter(i => S.players[i].on); if ((on.length && ids.every(i => S.vote.v[i])) || (S.vote.left <= 0 && Object.keys(S.vote.v).length)) closeVote(S, rnd); else if (S.vote.left <= 0) S.vote.left = 45; }
  }
  return { g, chain };
}
export function tick(S, dt, live = true, rnd = Math.random) {
  dt = clamp(num(dt), 0, 3600 * 24); S.rev++;
  while (dt > 0) { const h = Math.min(dt, live ? 1 : TICK_MAX); step(S, h, live, rnd); dt -= h; }
}
// Niemand da: Das Lager füllt sich, aber immer langsamer, höchstens so viel wie in 10 Minuten Spielzeit (1 Std. → 7,8 Min.). Sonst übersprünge eine Nacht ganze Zeitalter.
export function offline(S, now = Date.now()) {
  const gone = clamp((now - S.last) / 1000, 0, 1e9), before = { ...S.res }, pop = S.pop; S.last = now;
  if (gone < 60 || S.over) return null;
  const fire = S.fire; S.fire = Math.max(20, fire * .5); S.ev = null; S.fest = 0; S.vote = null;
  tick(S, OFFLINE_FULL * (1 - Math.exp(-gone / 2400)), false); S.fire = Math.max(35, S.fire);
  const gain = {}; for (const r of RES) { const v = S.res[r] - before[r]; if (v >= 1) gain[r] = Math.floor(v); }
  return { gone, gain, pop: S.pop - pop };
}
export function assignFree(S) {
  let f = free(S);
  while (f > 0) {
    let best = null, bv = 1; for (const j of JOBS) { const n = slots(S, j); if (!n || S.jobs[j] >= n) continue; const v = S.jobs[j] / n * (j === 'know' ? 1.1 : 1); if (v < bv) { bv = v; best = j; } }
    if (!best) break; S.jobs[best]++; f--;
  }
}
// Automatik: bei neuen Arbeitsplätzen alle neu verteilen, sonst bliebe z. B. die erste Mühle leer, solange alte Felder alle Leute binden
function rebalance(S) { for (const j of JOBS) S.jobs[j] = 0; assignFree(S); }
function loot(S, sec) { const f = flow(S).g, base = [30, 220, 1100][S.age]; let t = 0; for (const r of ['food', 'wood', 'stone']) { const v = Math.max(base, f[r] * sec); S.res[r] += v; t += v; } return t; }

// ---------- Abstimmung und Zeitsprung ----------
function closeVote(S, rnd) {
  const n = {}; for (const x of Object.values(S.vote.v)) n[x] = (n[x] || 0) + 1;
  const top = Math.max(...Object.values(n)), win = Object.keys(n).filter(k => n[k] === top), pick = win[Math.floor(rnd() * win.length)], kind = S.vote.k; S.vote = null;
  if (kind === 'path') { S.paths.push(pick); leap(S); log(S, 'leap', '', pick, S.age); } else renew(S, pick);
}
function leap(S) {
  S.age++; S.mon = { stage: 0, paid: false, work: 0, done: false }; S.ev = null; S.evT = 60; S.fest = 0; S.festCd = 0; S.raid = 0; S.combo = {};
  if (S.age === 1) { S.bld.food = Math.max(1, S.bld.food); S.bld.wood = Math.max(1, S.bld.wood); S.bld.stone = Math.max(1, S.bld.stone); }
  if (S.age === 2) S.res.bread += 120;
  if (S.auto) rebalance(S);
}
function renew(S, h) {
  const N = create(S.code, S.last, [...S.heirlooms, h], S.run + 1);
  N.rev = S.rev; N.players = S.players; N.log = S.log; N.logN = S.logN;
  for (const k of Object.keys(S)) delete S[k]; Object.assign(S, N); log(S, 'newValley', '', h, S.run);
}

// ---------- Aktionen ----------
export function join(S, id, me) {
  if (!okId(id)) return null;
  const p = S.players[id] ||= { hits: 0, built: 0, seen: 0 }, used = new Set(Object.entries(S.players).filter(([i, x]) => i !== id && x.on).map(([, x]) => x.color));
  p.name = cleanName(me.name) || 'Player'; p.role = ROLES.includes(me.role) ? me.role : 'harvest';
  p.color = COLORS.includes(me.color) && !used.has(me.color) ? me.color : COLORS.find(c => !used.has(c)) || COLORS[0];
  if (!p.on) log(S, 'join', p.name); p.on = true; return p;
}
export function part(S, id) { const p = S.players[id]; if (p?.on) { p.on = false; p.seen = S.last; log(S, 'part', p.name); if (S.vote) delete S.vote.v[id]; } }

// Gibt { ok, fx? } zurück; fx sind kurze Ereignisse für die Anzeige bei allen
export function act(S, pid, a, rnd = Math.random) {
  const p = S.players[pid]; if (!p?.on || !a || typeof a !== 'object') return { ok: false };
  S.rev++;
  const no = why => ({ ok: false, why }), yes = fx => ({ ok: true, fx });
  if (S.over && a.t !== 'vote' && a.t !== 'renew' && a.t !== 'call') return no('over');
  switch (a.t) {
    case 'hit': {
      let n = clamp(num(a.n, 1) | 0, 1, 12); const node = String(a.node);
      // höchstens 12 Schläge je Sekunde und Spieler
      p.tok = Math.min(14, (p.tok ?? 14) + (S.time - (p.tokT ?? S.time)) * 12); p.tokT = S.time; n = Math.min(n, Math.floor(p.tok)); if (n < 1) return no('fast'); p.tok -= n; p.hits += n;
      if (node === 'event') {
        if (!S.ev) return no(); S.ev.hp -= n * (p.role === 'spirit' ? 2 : 1); if (!S.ev.ids.includes(pid)) S.ev.ids.push(pid);
        if (S.ev.hp <= 0) { const k = S.ev.k, c = S.ev.ids.length, v = loot(S, 45 * comboMul(c)); S.res.know += [8, 60, 300][S.age]; S.ev = null; S.evT = 80 + rnd() * 60; log(S, 'evWin', '', k, v); return yes({ k: 'evWin', pid, node }); }
        return yes({ k: 'hit', pid, node, n });
      }
      const cm = S.combo[node] ||= {}; cm[pid] = S.time; const c = comboN(S, node), mul = comboMul(c);
      if (node === 'monument') {
        if (!S.mon.paid || S.mon.done) { delete S.combo[node]; return no('unpaid'); }
        const v = n * (p.role === 'craft' ? 2 : 1) * (S.tech.includes('masonry') ? 1.5 : 1) * mul * crew(S); S.mon.work += v; if (S.mon.work >= monStage(S).work) { finishStage(S); return yes({ k: 'monument', pid, node }); }
        return yes({ k: 'hit', pid, node, v, c });
      }
      if (!has(NODE_RES, node) || (has(BLD, node) && BLD[node].from > S.age && node !== 'know') || (BLD[node]?.from === 2 && !S.bld[node])) { delete S.combo[node]; return no(); }
      let v = handPower(S, node, pid) * n * mul; const ins = { mill: ['food'], bakery: ['flour'], smith: ['ore', 'wood'] }[node];
      if (ins) { for (const r of ins) v = Math.min(v, S.res[r]); if (v < .01) return no('input'); for (const r of ins) S.res[r] -= v; }
      S.res[NODE_RES[node]] += v; return yes({ k: 'hit', pid, node, v, c });
    }
    case 'fire': if (S.age || S.fire > 96) return no(); if (S.res.wood < 3) return no('poor'); S.res.wood -= 3; S.fire = Math.min(100, S.fire + (p.role === 'spirit' ? 34 : 22)); return yes({ k: 'fire', pid, node: 'know' });
    case 'build': {
      const b = String(a.b); if (!has(BLD, b) || BLD[b].from > S.age || S.bld[b] >= BLD[b].max) return no();
      const c = cost(S, b); if (!canPay(S, c)) return no('poor'); pay(S, c); S.bld[b]++; p.built++; if (S.auto && S.age) rebalance(S); log(S, 'build', p.name, b, S.bld[b]); return yes({ k: 'build', pid, node: b });
    }
    case 'tech': { const t = String(a.id); if (!has(TECH, t) || TECH[t].age > S.age || S.tech.includes(t)) return no(); const c = techCost(S, t); if (S.res.know < c) return no('poor'); S.res.know -= c; S.tech.push(t); log(S, 'tech', p.name, t); return yes({ k: 'tech', pid, node: 'know' }); }
    case 'job': { const j = String(a.j), n = num(a.n) > 0 ? 1 : -1; if (!S.age || !JOBS.includes(j)) return no(); if (n > 0 && (free(S) < 1 || S.jobs[j] >= slots(S, j))) return no(); if (n < 0 && S.jobs[j] < 1) return no(); S.jobs[j] += n; S.auto = false; return yes(); }
    case 'auto': if (!S.age) return no(); S.auto = true; rebalance(S); return yes();
    case 'pay': { if (S.mon.paid || S.mon.done) return no(); const c = monStage(S).cost; if (!canPay(S, c)) return no('poor'); pay(S, c); S.mon.paid = true; p.built++; log(S, 'pay', p.name, MON[S.age].id, S.mon.stage + 1); return yes({ k: 'build', pid, node: 'monument' }); }
    case 'fest': {
      if (!S.age) return no();
      if (S.fest > 0) { if (S.festJoin <= 0 || S.festIds.includes(pid)) return no(); S.festIds.push(pid); S.fest += p.role === 'spirit' ? 15 : 10; log(S, 'dance', p.name); return yes({ k: 'fest', pid, node: 'know' }); }
      if (S.festCd > 0) return no('cd'); const c = festCost(S); if (!canPay(S, c)) return no('poor'); pay(S, c); S.fest = p.role === 'spirit' ? 45 : 30; S.festJoin = 15; S.festIds = [pid]; S.festCd = FEST_CD; log(S, 'fest', p.name); return yes({ k: 'fest', pid, node: 'know' });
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
      if (k === 'war') { S.raid = 30; log(S, 'raid', p.name); }
      return yes({ k: 'power', pid, p: k });
    }
    case 'leap': if (S.vote || !leapReady(S)) return no(); if (S.age === AGES - 1) { S.over = true; log(S, 'over', p.name); } else S.vote = { k: 'path', v: {}, left: 60 }; return yes({ k: 'vote', pid });
    case 'renew': if (!S.over || S.vote) return no(); S.vote = { k: 'heir', v: {}, left: 60 }; return yes({ k: 'vote', pid });
    case 'vote': if (!S.vote || !(S.vote.k === 'path' ? PATHS : HEIRLOOMS).includes(a.x)) return no(); S.vote.v[pid] = a.x; return yes();
    case 'role': if (!ROLES.includes(a.r)) return no(); p.role = a.r; return yes();
    case 'call': if (!CALLS.includes(a.c)) return no(); return yes({ k: 'call', pid, c: a.c });
  }
  return no();
}
