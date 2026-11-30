// Crate & Caliber – Spiellogik/Wirtschaft (rein, ohne Three.js/DOM; läuft im Browser und in Node ≥ 20).
// Zustand S ist reines JSON (Speicherstand). Jede Zeitabhängigkeit hängt an S.time; Zufall über Seed + Zähler in S.
import {
  WEAPONS, MODS, ALL_KEYS, kindOf, valueOf, fitsMod, footprint,
  REGIONS, CLIENTS, CLIENT_IDS, LEVELS, UPGRADES, UPGRADE_IDS,
  START_MONEY, HAND_CAP, DELIVERY_DELAY, TRUCK_FUEL, OFFER_COUNT, OFFER_REFRESH, OFFER_LIFE, CRATE_IN, SAVE_VERSION,
} from './data.js';
import { fits, expand } from './layout.js';

export const STATUSES = ['open', 'sealed', 'loaded', 'shipped'];
const TRUCK_RAMP = 8;          // s: Ausfahrt / Einfahrt am Tor
const EXTRA_STOP = 10;         // s je weiterem Ziel
const MAX_LINES = 4;
const LOG_MAX = 50;

const TUTORIAL = {
  client: 'blackridge', region: 'ironhall',
  lines: [
    { key: 'w:kestrel', mods: ['reddot'], qty: 2 },
    { key: 'w:vexp9', mods: [], qty: 2 },
    { key: 'a:a9', mods: [], qty: 3 },
    { key: 'a:a762', mods: [], qty: 2 },
  ],
};

const round10 = n => Math.round(n / 10) * 10;
const sameMods = (a = [], b = []) => {
  if (a.length !== b.length) return false;
  const x = [...a].sort(), y = [...b].sort();
  return x.every((m, i) => m === y[i]);
};
const isKey = key => ALL_KEYS.includes(key);
// Einzelteil passt überhaupt in die Kiste (Breite, notfalls gedreht)? Reaper .50 komplett ist z. B. zu lang.
export function fitsCrateOne(key) {
  const f = footprint(key), w = CRATE_IN.w + 1e-6, d = CRATE_IN.d + 1e-6;
  return f.fh <= CRATE_IN.h + .02 && ((f.fx <= w && f.fz <= d) || (f.fx <= d && f.fz <= w));
}
export const linesFit = lines => lines.every(l => fitsCrateOne(l.key)) && fits(expand(lines));
// Einkaufswert einer Zeile auf dem Bausatz-Weg (Bausatz + Mods bzw. Munition/Mod direkt)
export function kitCost(line) {
  const k = kindOf(line.key);
  const unit = k.t === 'w' ? WEAPONS[k.id].kit + (line.mods || []).reduce((s, m) => s + MODS[m].buy, 0) : k.buy;
  return unit * line.qty;
}

export class Economy {
  constructor(S) {
    this.S = S ? Economy.migrate(S) : Economy.fresh();
  }

  static fresh(seed = Date.now() % 1e9) {
    const S = {
      v: SAVE_VERSION, seed: seed | 0, rc: 0, nextId: 1,
      time: 0, money: START_MONEY, xp: 0,
      upgrades: {}, orders: [], offers: [], active: [], refill: [],
      trucks: [Economy.newTruck(0)],
      log: [],
      stats: { earned: 0, spent: 0, delivered: 0, contracts: 0, built: 0, modded: 0, ordered: 0 },
    };
    const e = Object.create(Economy.prototype); e.S = S;
    const tut = { id: S.nextId++, ...structuredClone(TUTORIAL), exp: null, tutorial: true };
    tut.pay = round10(tut.lines.reduce((s, l) => s + valueOf(l.key, l.mods) * l.qty, 0) * CLIENTS.blackridge.pay * (1 + REGIONS.ironhall.bonus));
    tut.xp = Math.round(tut.pay / 40);
    S.offers.push(tut);
    while (S.offers.length < OFFER_COUNT) S.offers.push(e.genOffer());
    return S;
  }

  static newTruck(i) { return { id: i, bay: i, status: 'dock', load: [], t0: 0, dur: 0, dest: null, stops: [], fuelDue: 0 }; }

  // Ältere/unvollständige Stände auffüllen (nichts löschen)
  static migrate(S) {
    const d = { v: SAVE_VERSION, seed: 1, rc: 0, nextId: 1, time: 0, money: START_MONEY, xp: 0, upgrades: {}, orders: [], offers: [], active: [], refill: [], trucks: [], log: [] };
    for (const k in d) if (S[k] === undefined) S[k] = d[k];
    S.stats = { earned: 0, spent: 0, delivered: 0, contracts: 0, built: 0, modded: 0, ordered: 0, ...(S.stats || {}) };
    const ids = [...S.orders, ...S.offers, ...S.active].map(o => o.id).filter(Number.isFinite);
    S.nextId = Math.max(S.nextId, 1 + Math.max(0, ...ids));
    S.v = SAVE_VERSION;
    const e = Object.create(Economy.prototype); e.S = S;
    while (S.trucks.length < e.truckCount()) S.trucks.push(Economy.newTruck(S.trucks.length));
    return S;
  }

  // ---------- Zufall (deterministisch, Zustand = seed + Zähler) ----------
  rand() {
    let t = (this.S.seed + Math.imul(this.S.rc++, 0x6D2B79F5)) | 0;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }
  pick(arr) { return arr[Math.floor(this.rand() * arr.length)]; }
  rint(a, b) { return a + Math.floor(this.rand() * (b - a + 1)); }

  // ---------- Stufe ----------
  level(x = this.S.xp) { let l = 0; while (l < LEVELS.length && x >= LEVELS[l]) l++; return Math.max(1, l); }
  levelInfo() {
    const lvl = this.level(), lo = LEVELS[lvl - 1], hi = LEVELS[lvl];
    if (hi === undefined) return { lvl, cur: this.S.xp - lo, need: 0, frac: 1 };
    return { lvl, cur: this.S.xp - lo, need: hi - lo, frac: Math.min(1, (this.S.xp - lo) / (hi - lo)) };
  }
  unlocked(key) { return isKey(key) && kindOf(key).lvl <= this.level(); }
  shopList() { const L = this.level(); return ALL_KEYS.map(key => { const k = kindOf(key); return { key, price: k.buy, lvl: k.lvl, locked: k.lvl > L }; }); }

  // ---------- Ausbauten ----------
  has(id) { return !!this.S.upgrades[id]; }
  handCap() { return HAND_CAP[(this.has('carry1') ? 1 : 0) + (this.has('carry2') ? 1 : 0)]; }
  deliveryDelay() { return DELIVERY_DELAY[this.has('express') ? 1 : 0]; }
  truckCap() { return this.has('bigtruck') ? 4 : 2; }
  rackCount() { return 2 + ['rack3', 'rack4', 'rack5', 'rack6'].filter(u => this.has(u)).length; }
  benchCount() { return 1 + (this.has('bench2') ? 1 : 0); }
  packCount() { return 1 + (this.has('pack2') ? 1 : 0) + (this.has('pack3') ? 1 : 0); }
  truckCount() { return 1 + (this.has('truck2') ? 1 : 0) + (this.has('truck3') ? 1 : 0); }
  wallCount() { return 1 + (this.has('wall2') ? 1 : 0); }
  upgradeList() {
    const L = this.level();
    return UPGRADE_IDS.map(id => { const u = UPGRADES[id]; return { id, cost: u.cost, lvl: u.lvl, owned: this.has(id), locked: u.lvl > L, needOk: !u.need || this.has(u.need) }; });
  }
  buyUpgrade(id) {
    const u = UPGRADES[id];
    if (!u) return { ok: false, err: 'unknown' };
    if (this.has(id)) return { ok: false, err: 'owned' };
    if (u.lvl > this.level()) return { ok: false, err: 'level' };
    if (u.need && !this.has(u.need)) return { ok: false, err: 'need' };
    if (!this.spend(u.cost, 'upgrade:' + id)) return { ok: false, err: 'money' };
    this.S.upgrades[id] = true;
    while (this.S.trucks.length < this.truckCount()) this.S.trucks.push(Economy.newTruck(this.S.trucks.length));
    return { ok: true };
  }

  // ---------- Geld ----------
  canAfford(n) { return Number.isFinite(n) && n >= 0 && this.S.money >= n - 1e-9; }
  _log(n, why) { this.S.log.push({ t: this.S.time, n, why }); if (this.S.log.length > LOG_MAX) this.S.log.splice(0, this.S.log.length - LOG_MAX); }
  spend(n, why = '') {
    if (!this.canAfford(n)) return false;
    this.S.money -= n; this.S.stats.spent += n; this._log(-n, why);
    return true;
  }
  earn(n, why = '') {
    if (!Number.isFinite(n) || n < 0) return false;
    this.S.money += n; this.S.stats.earned += n; this._log(n, why);
    return true;
  }
  stats() { return this.S.stats; }
  noteBuilt() { this.S.stats.built++; }
  noteModded() { this.S.stats.modded++; }

  // ---------- Bestellen ----------
  order(cart) {
    const lines = [];
    for (const [key, q] of Object.entries(cart || {})) {
      if (!isKey(key)) return { ok: false, err: 'unknown' };
      const qty = Math.floor(Number(q));
      if (!(qty > 0)) continue;
      if (!this.unlocked(key)) return { ok: false, err: 'locked' };
      lines.push({ key, qty });
    }
    if (!lines.length) return { ok: false, err: 'empty' };
    const total = lines.reduce((s, l) => s + kindOf(l.key).buy * l.qty, 0);
    if (!this.spend(total, 'order')) return { ok: false, err: 'money' };
    const order = { id: this.S.nextId++, lines, total, at: this.S.time + this.deliveryDelay() };
    this.S.orders.push(order);
    this.S.stats.ordered += lines.reduce((s, l) => s + l.qty, 0);
    return { ok: true, order };
  }

  // ---------- Angebote / Aufträge ----------
  offers() { return this.S.offers; }
  contracts() { return this.S.active; }
  contract(id) { return this.S.active.find(c => c.id === id); }

  // Neues Angebot (Generator, zieht Zufall aus S)
  genOffer() {
    const L = this.level();
    const clients = CLIENT_IDS.filter(c => CLIENTS[c].lvl <= L && this._weaponsFor(c).length);
    const cid = this.pick(clients), C = CLIENTS[cid];
    const region = this.pick(C.regions);
    const pool = this._weaponsFor(cid);
    const nW = Math.min(pool.length, 1 + (this.rand() < .25 + .06 * L ? 1 : 0) + (L >= 3 && this.rand() < .15 + .03 * L ? 1 : 0));
    const qMax = Math.min(5, 1 + Math.floor(.5 + L * .45));
    const lines = [], add = (key, mods, qty) => {
      mods = [...mods].sort();
      const same = lines.find(l => l.key === key && sameMods(l.mods, mods));
      if (same) same.qty += qty; else lines.push({ key, mods, qty });
    };
    const wids = [];
    for (let i = 0; i < nW; i++) {
      const wid = this.pick(pool);
      wids.push(wid);
      let mods = [];
      if (this.rand() < C.modChance) {
        const cand = Object.keys(MODS).filter(m => fitsMod(wid, m) && MODS[m].lvl <= L);
        const n = this.rand() < .4 ? 2 : 1;
        for (let j = 0; j < n && cand.length; j++) {
          const m = this.pick(cand);
          mods.push(m);
          for (let k = cand.length - 1; k >= 0; k--) if (MODS[cand[k]].slot === MODS[m].slot) cand.splice(k, 1);   // ein Mod je Halterung
        }
      }
      add('w:' + wid, mods, this.rint(1, qMax));
    }
    // Munition passend zum Kaliber
    for (const wid of wids) {
      const a = 'a:' + WEAPONS[wid].ammo;
      if (lines.length < MAX_LINES && this.rand() < .6 && this.unlocked(a)) add(a, [], this.rint(1, 2 + Math.floor(L * .4)));
    }
    // Manchmal lose Mods (zu einer der Waffen passend)
    if (lines.length < MAX_LINES && this.rand() < .22) {
      const cand = Object.keys(MODS).filter(m => MODS[m].lvl <= L && wids.some(w => fitsMod(w, m)));
      if (cand.length) add('m:' + this.pick(cand), [], this.rint(1, 2));
    }
    // Muss in EINE Kiste passen: größte Menge verringern, sonst letzte Nicht-Waffen-Zeile / letzte Zeile streichen
    while (!linesFit(lines)) {
      let big = null;
      for (const l of lines) if (l.qty > 1 && (!big || l.qty * footprint(l.key).fx * footprint(l.key).fz > big.qty * footprint(big.key).fx * footprint(big.key).fz)) big = l;
      if (big) { big.qty--; continue; }
      if (lines.length <= 1) break;
      const j = lines.map(l => l.key[0]).lastIndexOf('a') >= 0 ? lines.map(l => l.key[0]).lastIndexOf('a') : lines.length - 1;
      lines.splice(j, 1);
    }
    const f = C.pay * (1 + REGIONS[region].bonus) * (.95 + .2 * this.rand());
    const pay = round10(lines.reduce((s, l) => s + valueOf(l.key, l.mods) * l.qty, 0) * f);
    return { id: this.S.nextId++, client: cid, region, lines, pay, xp: Math.round(pay / 40), exp: this.S.time + OFFER_LIFE };
  }
  _weaponsFor(cid) {
    const L = this.level(), cls = CLIENTS[cid].classes;
    return Object.keys(WEAPONS).filter(w => cls.includes(WEAPONS[w].cls) && WEAPONS[w].lvl <= L && fitsCrateOne('w:' + w));
  }

  accept(offerId, station) {
    const i = this.S.offers.findIndex(o => o.id === offerId);
    if (i < 0) return { ok: false, err: 'unknown' };
    if (!Number.isInteger(station) || station < 0 || station >= this.packCount()) return { ok: false, err: 'station' };
    if (this.S.active.some(c => c.station === station && c.status === 'open')) return { ok: false, err: 'busy' };
    const [o] = this.S.offers.splice(i, 1);
    const contract = { ...o, station, status: 'open' };
    this.S.active.push(contract);
    this.S.refill.push(this.S.time + OFFER_REFRESH);
    this.S.stats.contracts++;
    return { ok: true, contract };
  }
  setStatus(id, status) {
    const c = this.contract(id);
    if (!c) return { ok: false, err: 'unknown' };
    if (!STATUSES.includes(status) || status === 'shipped') return { ok: false, err: 'status' };
    if (this.S.trucks.some(t => t.load.includes(id))) return { ok: false, err: 'onroad' };
    c.status = status;
    return { ok: true };
  }
  matches(line, item) { return !!item && line.key === item.key && sameMods(line.mods || [], item.mods || []); }
  // Was fehlt noch? Array [{key, mods, qty}], Überzähliges zusätzlich in .extra ([{key, mods}])
  remaining(id, items = []) {
    const c = this.contract(id) || this.S.offers.find(o => o.id === id);
    if (!c) { const r = []; r.extra = items.map(it => ({ key: it.key, mods: [...(it.mods || [])].sort() })); return r; }
    const left = c.lines.map(l => ({ key: l.key, mods: [...l.mods], qty: l.qty }));
    const extra = [];
    for (const it of items) {
      const l = left.find(x => x.qty > 0 && this.matches(x, it));
      if (l) l.qty--; else extra.push({ key: it.key, mods: [...(it.mods || [])].sort() });
    }
    const out = left.filter(l => l.qty > 0);
    out.extra = extra;
    return out;
  }
  complete(id, items = []) {
    if (!this.contract(id)) return false;
    const r = this.remaining(id, items);
    return r.length === 0 && r.extra.length === 0;
  }
  cancel(id) {
    const i = this.S.active.findIndex(c => c.id === id);
    if (i < 0) return { ok: false, err: 'unknown' };
    if (this.S.trucks.some(t => t.load.includes(id))) return { ok: false, err: 'onroad' };
    const [c] = this.S.active.splice(i, 1);
    const floor = LEVELS[this.level() - 1];          // Ruf sinkt, aber nie unter die aktuelle Stufengrenze (≥ 0)
    this.S.xp = Math.max(floor, this.S.xp - Math.round(c.xp * .1));
    return { ok: true, contract: c };
  }

  // ---------- Lkw ----------
  truck(id) { return this.S.trucks.find(t => t.id === id); }
  tripTime(contractIds) {
    const regs = [...new Set(contractIds.map(id => this.contract(id)?.region).filter(Boolean))];
    if (!regs.length) return 0;
    return Math.max(...regs.map(r => REGIONS[r].dist)) + EXTRA_STOP * (regs.length - 1);
  }
  fuelCost(contractIds) { return Math.round(TRUCK_FUEL * this.tripTime(contractIds) * 2); }
  dispatch(truckId, contractIds) {
    const t = this.truck(truckId);
    if (!t) return { ok: false, err: 'unknown' };
    if (t.status !== 'dock') return { ok: false, err: 'away' };
    const ids = [...new Set(contractIds || [])];
    if (!ids.length) return { ok: false, err: 'empty' };
    if (ids.length > this.truckCap()) return { ok: false, err: 'cap' };
    for (const id of ids) {
      const c = this.contract(id);
      if (!c) return { ok: false, err: 'unknown' };
      if (c.status !== 'loaded') return { ok: false, err: 'notloaded' };
      if (this.S.trucks.some(x => x.load.includes(id))) return { ok: false, err: 'onroad' };
    }
    const dur = this.tripTime(ids), fuel = this.fuelCost(ids);
    const regs = [...new Set(ids.map(id => this.contract(id).region))];
    // Sprit sofort; reicht das Geld nicht, wird er bei Ankunft vom Erlös abgezogen (kein Festfahren ohne Geld)
    const paid = this.spend(fuel, 'fuel');
    Object.assign(t, { status: 'out', load: ids, t0: this.S.time, dur, dest: regs.reduce((a, r) => REGIONS[r].dist > REGIONS[a].dist ? r : a), stops: regs, fuelDue: paid ? 0 : fuel });
    return { ok: true, dur, fuel };
  }
  truckPhase(t) {
    if (!t || t.status === 'dock' || !(t.dur > 0)) return { phase: 'dock', p: 0 };
    const e = this.S.time - t.t0, T = 2 * t.dur;
    if (e >= T) return { phase: 'dock', p: 0 };
    if (e < TRUCK_RAMP) return { phase: 'leaving', p: Math.max(0, e / TRUCK_RAMP) };
    if (e >= T - TRUCK_RAMP) return { phase: 'arriving', p: Math.min(1, (e - (T - TRUCK_RAMP)) / TRUCK_RAMP) };
    return { phase: 'away', p: e / T };
  }

  // ---------- Zeit ----------
  // Ereignisse werden in zeitlicher Reihenfolge an ihrem genauen Zeitpunkt abgearbeitet → update(10) == 10 × update(1).
  update(dt) {
    const ev = [], end = this.S.time + Math.max(0, Number(dt) || 0), S = this.S;
    for (let guard = 0; guard < 10000; guard++) {
      let next = Infinity;
      for (const o of S.orders) next = Math.min(next, o.at);
      for (const t of S.trucks) if (t.status === 'out') next = Math.min(next, t.t0 + t.dur); else if (t.status === 'back') next = Math.min(next, t.t0 + 2 * t.dur);
      for (const r of S.refill) next = Math.min(next, r);
      for (const o of S.offers) if (o.exp != null) next = Math.min(next, o.exp);
      if (S.offers.length + S.refill.length < OFFER_COUNT) next = Math.min(next, S.time);
      if (!(next <= end)) break;
      S.time = Math.max(S.time, next);
      this._process(ev);
    }
    S.time = end;
    return ev;
  }
  _process(ev) {
    const S = this.S, now = S.time;
    // Lieferungen
    for (const o of S.orders.filter(o => o.at <= now)) { S.orders.splice(S.orders.indexOf(o), 1); ev.push({ type: 'delivery', order: o }); }
    // Lkw
    for (const t of S.trucks) {
      if (t.status === 'out' && t.t0 + t.dur <= now) {
        const lvl0 = this.level(), contracts = [];
        let pay = 0;
        for (const id of t.load) {
          const i = S.active.findIndex(c => c.id === id);
          if (i < 0) continue;
          const [c] = S.active.splice(i, 1);
          c.status = 'shipped';
          pay += c.pay; S.xp += c.xp; S.stats.delivered++;
          contracts.push(c);
        }
        this.earn(pay, 'delivery');
        if (t.fuelDue) { const f = Math.min(t.fuelDue, S.money); this.spend(f, 'fuel'); t.fuelDue = 0; }
        t.status = 'back';
        ev.push({ type: 'truckArrived', truck: t, contracts, pay });
        for (let l = lvl0 + 1; l <= this.level(); l++) ev.push({ type: 'levelUp', level: l });
      }
      if (t.status === 'back' && t.t0 + 2 * t.dur <= now) {
        Object.assign(t, { status: 'dock', load: [], stops: [], dest: null, fuelDue: 0 });
        ev.push({ type: 'truckBack', truck: t });
      }
    }
    // Verfallene Angebote → sofort Ersatz
    for (const o of S.offers.filter(o => o.exp != null && o.exp <= now)) {
      S.offers.splice(S.offers.indexOf(o), 1);
      ev.push({ type: 'offerExpired', id: o.id });
      const n = this.genOffer(); S.offers.push(n); ev.push({ type: 'offerNew', offer: n });
    }
    // Nachschub nach Annahme
    for (const r of S.refill.filter(r => r <= now)) {
      S.refill.splice(S.refill.indexOf(r), 1);
      if (S.offers.length < OFFER_COUNT) { const n = this.genOffer(); S.offers.push(n); ev.push({ type: 'offerNew', offer: n }); }
    }
    // Lücken auffüllen (z. B. alter Spielstand)
    while (S.offers.length + S.refill.length < OFFER_COUNT) { const n = this.genOffer(); S.offers.push(n); ev.push({ type: 'offerNew', offer: n }); }
  }
}
