// Crate & Caliber – Spiellogik/Wirtschaft (rein, ohne Three.js/DOM; läuft im Browser und in Node ≥ 20).
// Zustand S ist reines JSON (Speicherstand). Jede Zeitabhängigkeit hängt an S.time; Zufall über Seed + Zähler in S.
//
// Labor / Laden / Hitze / laufende Kosten (v3, Plan crate/LABOR.md) – neue Methoden:
//   Uhrzeit:   hour() → 0…24 (voller Tag, siehe DAY/hourAt in data.js) · tod() → 0 (6 Uhr) … 1 (20 Uhr), nachts geklemmt
//   Labor:     labRecipe(station) → {in, out, dur, …} | null · labResult(station, quality, input?) → Schlüssel
//              (growbox/dryrack → 'b:haze', reactor → 'b:ice', press → 'b:pills', packtable + input 'b:ice' → 'd:ice' / 'd:ice_p' bei quality ≥ .8)
//              packYield() → 5 · noteLab(station) → {ok, heat} (nach jedem fertigen Durchgang aufrufen: Hitze + Statistik)
//   Laden:     shopOpen() · shopSellable(key) · shopKinds() (verkaufbare Arten) · shopBase(key) · shopFactor(key) · shopPrice(key) ($ je Stück)
//              setShopPrice(key, f) → {ok, f, price} (f 0,7–1,5, Raster 0,05) · customerRate({hour, neon, stockKinds, quality}) → Kunden/min
//              rollCustomer({stockKinds}) → {id, want, qty, patience, sens, maxF} (Zufall aus S) · shopMissed() (Kunde ging leer weg)
//              sell(key, qty, quality, customer?) → {ok, revenue, unit, rep, heat} | {ok:false, err:'price', refused:true} (zu teuer für den Kunden)
//              S.shop = {prices: {key: f}, streetRep 0–100, sales (Stück), revenue, n}
//   Hitze:     heat() 0–100 · bribeCost() · bribe(amount = bribeCost()) → {ok, drop, cost} · raidDone(confiscatedValue)
//              Ereignisse aus update(): {type:'heatWarn', heat} ab 70 · {type:'raid', fine, at} (ab 90 je 30 s Streife, Zufall aus S;
//              Bußgeld 10 % des Geldes, mit lawyer halbiert, schon abgebucht; danach Hitze 35) → Spiel beschlagnahmt Ware außerhalb des Verstecks und meldet raidDone(Wert)
//   Kosten:    rentPerHour() · powerPerHour() · costBreakdown() → {rent, power, wages, total} ($/Spielstunde) · costsPerHour() → total
//              alle 5 Spielminuten gebucht (S.log 'rent' / 'power', Ereignis {type:'costs', n, rent, power}); bei Geld < 0 läuft nichts auf (wie Lohn)
//   Aufträge:  Kunden velvet / ironsaints (erst mit z_lab) bestellen Labor-Ware ('d:…', mods []) – gemischt mit Waffen möglich.
//   Großhandel: Zutaten 'i:…' über order() wie alles andere (shopList() hat cat = Präfix); 'b:'/'d:' sind nicht bestellbar (err 'notforsale').
//   Großabnehmer (BUYER in data.js, Holzkisten woodcrate.js): buyerRate(k) → Tageskurs 'w'/'a' (Anteil vom Einkaufspreis, Seed + Tag) ·
//              buyerBase(key, mods) → Einkaufspreis eines Teils · buyerQuote(k, items, full) → {pay, base, rate, n, full}
//              dispatch(truckId, contractIds, sale) – sale {pay, n, w, a}: Kisten für den Großabnehmer fahren mit (auch ohne Auftrag; Halt 'buyer'
//              in stops, eigene Fahrstrecke BUYER.dist). Bei Ankunft: earn(pay, 'buyer'), Hitze, Ereignis {type:'buyerPaid', truck, pay, n};
//              Überfall: Ware weg (Ereignis tripEvent mit sale, ohne Erstattung). Lkw ohne Auftrag: kein truckArrived (kein „Auftrag bezahlt“).
import {
  WEAPONS, MODS, ALL_KEYS, kindOf, valueOf, fitsMod, footprint,
  REGIONS, CLIENTS, CLIENT_IDS, LEVELS, UPGRADES, UPGRADE_IDS, needsOf, STAFF, STAFF_IDS,
  TRUCK_EVENTS, INSURE_PREMIUM, BUYER, INSURE_REFUND, TURBO_FACTOR, FAIL_XP, BULK,
  START_MONEY, HAND_CAP, bundleMax, DELIVERY_DELAY, TRUCK_FUEL, OFFER_COUNT, OFFER_REFRESH, OFFER_LIFE, CRATE_IN, SAVE_VERSION,
  WARES, WARE_IDS, BATCHES, LAB_RECIPES, LAB_YIELD, PRIME_Q, LAB_HELP, SHOP, HEAT, RENT, POWER, COST_EVERY, todAt, hourAt, dayAt, STYLE0, BRAND0,
} from './data.js';
import { fits, expand } from './layout.js';

export const STATUSES = ['open', 'sealed', 'loaded', 'shipped'];
const TRUCK_RAMP = 8;          // s: Ausfahrt / Einfahrt am Tor
const EXTRA_STOP = 10;         // s je weiterem Ziel
const MAX_LINES = 4;
const LOG_MAX = 50;
const FLOW_WIN = 300;          // s: Fenster für perMinute()
const RULES0 = () => ({ autoDispatch: { on: false, wait: 60 }, reorder: {}, accept: { on: false, minPay: 0, maxDist: 999, clients: [] }, insure: false, fitter: { orders: true } });   // fitter.orders: Monteur baut nur für offene Aufträge
const STATS0 = () => ({ earned: 0, spent: 0, delivered: 0, contracts: 0, built: 0, modded: 0, ordered: 0, wages: 0, lost: 0, refunds: 0,
  rent: 0, power: 0, buyerSold: 0, buyerRevenue: 0, buyerLost: 0, shopSales: 0, shopRevenue: 0, shopMissed: 0, shopRefused: 0, drugsSold: 0, labBatches: 0, bribes: 0, fines: 0, raids: 0, seized: 0 });
const SHOP0 = () => ({ prices: {}, streetRep: SHOP.rep0, sales: 0, revenue: 0, n: 0 });
const costsAt = t => (Math.floor(t / COST_EVERY + 1e-9) + 1) * COST_EVERY;
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
// Pseudozufall 0…1 aus Zahlen (reine Funktion, ohne den Zähler in S zu verbrauchen) – Tageskurs des Großabnehmers
const hash01 = (...xs) => { let h = 0x9E3779B9 | 0; for (const x of xs) { h = Math.imul(h ^ (x | 0), 0x85EBCA6B); h ^= h >>> 13; h = Math.imul(h, 0xC2B2AE35); h ^= h >>> 16; } return (h >>> 0) / 4294967296; };
const stopDist = r => r === 'buyer' ? BUYER.dist : REGIONS[r].dist;
const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const SHOP_CLS = ['pistol', 'smg'];
// v1 → v2: wer schon Ausbauten hinter einer Zone hatte, bekommt die Zone; Tragen wird nie schlechter (alt: 10 / 16)
const V1_GRANTS = {
  rack3: ['z_racks'], rack4: ['z_racks'], rack5: ['z_racks'], rack6: ['z_racks'], bench2: ['z_workshop'],
  pack2: ['z_dock2'], truck2: ['z_dock2'], pack3: ['z_dock2', 'z_dock3'], truck3: ['z_dock2', 'z_dock3'],
  wall2: ['z_showroom'], neon: ['z_showroom'], range: ['z_range'], carry1: ['carry2'], carry2: ['carry1', 'carry3'],
};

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
const isBuyable = key => isKey(key) && kindOf(key).buyable;
// Etikett: Grundschlüssel oder Waffe mit Mods ('w:falcon|reddot,supp_r'), Mods müssen passen
const isLabelKey = k => { if (typeof k !== 'string') return false; if (/^p:[a-z0-9_]+$/.test(k)) return !!WEAPONS[k.slice(2)];   // Fach für die Einzelteile einer Waffe
  const [b, m] = k.split('|'); if (!isKey(b)) return false; if (!m) return true; return b.startsWith('w:') && m.split(',').every(x => fitsMod(b.slice(2), x)); };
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
      stats: STATS0(),
      staff: {}, pay: { acc: 0, at: 60 }, strike: false, rules: RULES0(), labels: {}, flow: [],
      shop: SHOP0(), heat: 0, heatWarn: false, patrolAt: null, raid: null, costs: { rent: 0, power: 0, at: COST_EVERY },
      style: STYLE0(),   // Gestaltung (custom.js): gekaufte Farben, Auswahl je Bereich, Firmenname/Logo, platzierte Deko
    };
    const e = Object.create(Economy.prototype); e.S = S;
    const tut = { id: S.nextId++, ...structuredClone(TUTORIAL), exp: null, tutorial: true };
    tut.pay = round10(tut.lines.reduce((s, l) => s + valueOf(l.key, l.mods) * l.qty, 0) * CLIENTS.blackridge.pay * (1 + REGIONS.ironhall.bonus));
    tut.xp = Math.round(tut.pay / 40);
    S.offers.push(tut);
    while (S.offers.length < OFFER_COUNT) S.offers.push(e.genOffer());
    return S;
  }

  static newTruck(i) { return { id: i, bay: i, status: 'dock', load: [], t0: 0, dur: 0, dest: null, stops: [], fuelDue: 0, delay: 0, ev: null, insured: 0, sale: null }; }

  // Ältere/unvollständige Stände auffüllen (nichts löschen)
  static migrate(S) {
    const v0 = Number(S.v) || 0;
    const d = { v: SAVE_VERSION, seed: 1, rc: 0, nextId: 1, time: 0, money: START_MONEY, xp: 0, upgrades: {}, orders: [], offers: [], active: [], refill: [], trucks: [], log: [],
      staff: {}, pay: { acc: 0, at: 60 }, strike: false, labels: {}, flow: [], heat: 0, heatWarn: false, patrolAt: null, raid: null };
    for (const k in d) if (S[k] === undefined) S[k] = d[k];
    S.stats = { ...STATS0(), ...(S.stats || {}) };
    { const d0 = STYLE0(), st = S.style && typeof S.style === 'object' ? S.style : {}; S.style = { ...d0, ...st, sel: { ...d0.sel, ...(st.sel || {}) }, own: { ...(st.own || {}) }, brand: { ...BRAND0(), ...(st.brand || {}) }, decor: Array.isArray(st.decor) ? st.decor : [] }; }
    // v2 → v3: Laden, Hitze, laufende Kosten (beginnen ab dem Laden des Spielstands)
    const sh = S.shop || {};
    S.shop = { ...SHOP0(), ...sh, prices: { ...(sh.prices || {}) } };
    S.heat = clamp(Number(S.heat) || 0, 0, HEAT.max);
    if (!S.costs || typeof S.costs !== 'object') S.costs = { rent: 0, power: 0, at: costsAt(Number(S.time) || 0) };
    for (const k of ['rent', 'power']) S.costs[k] = Number(S.costs[k]) || 0;
    if (!Number.isFinite(S.costs.at)) S.costs.at = costsAt(Number(S.time) || 0);
    const R = RULES0(), r = S.rules || {};
    S.rules = { autoDispatch: { ...R.autoDispatch, ...(r.autoDispatch || {}) }, reorder: { ...(r.reorder || {}) }, accept: { ...R.accept, ...(r.accept || {}) }, insure: !!r.insure, fitter: { ...R.fitter, ...(r.fitter || {}) } };
    if (v0 < 2) for (const id of Object.keys(S.upgrades)) for (const g of V1_GRANTS[id] || []) S.upgrades[g] = true;
    for (const t of S.trucks) { t.delay = t.delay || 0; if (t.ev === undefined) t.ev = null; t.insured = t.insured || 0; if (t.sale === undefined) t.sale = null; }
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
  // Labor-Waren (i:/b:/d:) erst mit dem Laborraum z_lab
  unlocked(key) { if (!isKey(key)) return false; const k = kindOf(key); return k.lvl <= this.level() && (!k.lab || this.has('z_lab')) && (!k.need || this.has(k.need)); }
  // Großhandel: nur bestellbare Ware; cat = Präfix ('w','k','m','a','i' = Zutaten vom Schattenlieferanten)
  shopList() { return ALL_KEYS.filter(isBuyable).map(key => { const k = kindOf(key); return { key, cat: k.t, price: k.buy, lvl: k.lvl, locked: !this.unlocked(key) }; }); }

  // ---------- Uhrzeit (wie light.js) ----------
  tod(t = this.S.time) { return todAt(t); }
  hour(t = this.S.time) { return hourAt(t); }

  // ---------- Ausbauten ----------
  has(id) { return !!this.S.upgrades[id]; }
  zone(id) { return this.has(id) || this.has('z_' + id); }                 // zone('racks') == zone('z_racks'); hall2 ebenso
  carryLvl() { return ['carry1', 'carry2', 'carry3'].filter(u => this.has(u)).length; }
  // Wirkungen von Konsumgütern (consume.js setzt eco.fx = name => Wert der handelnden Figur bzw. des besten Spielers; ohne: neutral)
  _fx(name, def) { const v = this.fx ? this.fx(name) : undefined; return Number.isFinite(v) ? v : def; }
  // Vorteile aus Imperium/Kontakten (empire.js setzt eco.perk = name → Faktor; ohne: 1): delivery, trip, customers, contract, xp, buyer, buy, heatGain, heatDecay, raidP, fine, rent
  _pk(name, def = 1) { const v = this.perk ? this.perk(name) : undefined; return Number.isFinite(v) ? v : def; }
  handCap() { return HAND_CAP[this.carryLvl()] + this._fx('hand', 0); }                      // Pizza/Döner +4, Proteinshake +2
  bundleMax(cls) { return bundleMax(cls, this.carryLvl() + this._fx('bundle', 0)); }   // Waffen-Bündel je Hand (data.js BUNDLE_*); Proteinshake +1 Stufe
  deliveryDelay() { return DELIVERY_DELAY[this.has('express') ? 1 : 0] * this._pk('delivery'); }
  truckCap() { return this.has('heavytruck') ? 6 : this.has('bigtruck') ? 4 : 2; }
  truckKind() { return this.has('heavytruck') ? 'heavy' : this.has('armor') ? 'armor' : 'std'; }   // Modell; Panzerung zählt immer (armored)
  armored() { return this.has('armor'); }
  tripFactor() { return (this.has('turbo') ? TURBO_FACTOR : 1) * this._pk('trip'); }
  rackCount() { return 2 + ['rack3', 'rack4', 'rack5', 'rack6'].filter(u => this.has(u)).length; }
  hrackCount() { let n = 0; for (let i = 1; i <= 8; i++) if (this.has('hrack' + i)) n++; return n; }
  benchCount() { return 1 + (this.has('bench2') ? 1 : 0); }
  packCount() { return 1 + (this.has('pack2') ? 1 : 0) + (this.has('pack3') ? 1 : 0); }
  truckCount() { return 1 + (this.has('truck2') ? 1 : 0) + (this.has('truck3') ? 1 : 0); }
  wallCount() { return 1 + (this.has('wall2') ? 1 : 0); }
  upgradeList(cat) {
    const L = this.level();
    return UPGRADE_IDS.filter(id => !cat || UPGRADES[id].cat === cat).map(id => {
      const u = UPGRADES[id], need = needsOf(id), missing = need.filter(n => !this.has(n));
      return { id, cat: u.cat, cost: u.cost, lvl: u.lvl, owned: this.has(id), locked: u.lvl > L, needOk: !missing.length, need, missing };
    });
  }
  buyUpgrade(id) {
    const u = UPGRADES[id];
    if (!u) return { ok: false, err: 'unknown' };
    if (this.has(id)) return { ok: false, err: 'owned' };
    if (u.lvl > this.level()) return { ok: false, err: 'level' };
    if (needsOf(id).some(n => !this.has(n))) return { ok: false, err: 'need' };
    if (!this.spend(u.cost, 'upgrade:' + id)) return { ok: false, err: 'money' };
    this.S.upgrades[id] = true;
    while (this.S.trucks.length < this.truckCount()) this.S.trucks.push(Economy.newTruck(this.S.trucks.length));
    return { ok: true };
  }

  // ---------- Personal ----------
  staffCount(role) { return role ? (this.S.staff[role] | 0) : STAFF_IDS.reduce((s, r) => s + (this.S.staff[r] | 0), 0); }
  wagePerMin() { return STAFF_IDS.reduce((s, r) => s + (this.S.staff[r] | 0) * STAFF[r].wage, 0); }
  // Arbeitet das Personal? (Geld < 0 → Streik). Mit Rolle: nur wenn diese Rolle besetzt ist.
  staffActive(role) { return this.S.money >= 0 && (!role || this.staffCount(role) > 0); }
  staff() {
    const L = this.level(), on = this.staffActive();
    return STAFF_IDS.map(role => {
      const s = STAFF[role], n = this.staffCount(role), need = s.need ? [].concat(s.need) : [];
      return { role, n, max: s.max, hire: s.hire, wage: s.wage, lvl: s.lvl, locked: s.lvl > L, needOk: need.every(x => this.has(x)), active: n > 0 && on };
    });
  }
  hire(role) {
    const s = STAFF[role];
    if (!s) return { ok: false, err: 'unknown' };
    if (this.staffCount(role) >= s.max) return { ok: false, err: 'owned' };
    if (s.lvl > this.level()) return { ok: false, err: 'level' };
    if (s.need && [].concat(s.need).some(x => !this.has(x))) return { ok: false, err: 'need' };
    if (!this.spend(s.hire, 'hire:' + role)) return { ok: false, err: 'money' };
    this.S.staff[role] = this.staffCount(role) + 1;
    if (this.S.pay.at <= this.S.time) this.S.pay.at = (Math.floor(this.S.time / 60) + 1) * 60;
    return { ok: true };
  }
  fire(role) {
    if (!STAFF[role]) return { ok: false, err: 'unknown' };
    const n = this.staffCount(role);
    if (!n) return { ok: false, err: 'none' };
    if (n > 1) this.S.staff[role] = n - 1; else delete this.S.staff[role];
    return { ok: true };
  }

  // ---------- Software-Regeln (wirken nur mit sw_dispatch / sw_reorder / sw_accept / insurance) ----------
  rules() { return this.S.rules; }
  ruleActive(name) {
    const R = this.S.rules, up = { autoDispatch: 'sw_dispatch', reorder: 'sw_reorder', accept: 'sw_accept', insure: 'insurance' }[name];
    if (!up || !this.has(up)) return false;
    return name === 'reorder' ? Object.keys(R.reorder).length > 0 : name === 'insure' ? !!R.insure : !!R[name].on;
  }
  setRule(name, value) {
    const R = this.S.rules, num = (x, lo, hi) => Number.isFinite(Number(x)) ? Math.min(hi, Math.max(lo, Number(x))) : null;
    if (name === 'insure') { R.insure = !!value; return { ok: true, rule: R.insure }; }
    if (!value || typeof value !== 'object') {
      if (name === 'reorder' && value === null) { R.reorder = {}; return { ok: true, rule: R.reorder }; }
      return { ok: false, err: R[name] === undefined ? 'unknown' : 'value' };
    }
    if (name === 'fitter') { if ('orders' in value) R.fitter.orders = !!value.orders; return { ok: true, rule: R.fitter }; }   // ohne Software, gilt immer
    if (name === 'autoDispatch') {
      if ('on' in value) R.autoDispatch.on = !!value.on;
      if ('wait' in value) { const w = num(value.wait, 0, 600); if (w === null) return { ok: false, err: 'value' }; R.autoDispatch.wait = w; }
      return { ok: true, rule: R.autoDispatch };
    }
    if (name === 'reorder') {            // mischt ein: {key: Mindestbestand}; 0/null entfernt die Ware
      const set = [];
      for (const [k, v] of Object.entries(value)) {           // erst alles prüfen, dann übernehmen
        if (!isBuyable(k)) return { ok: false, err: 'unknown' };
        const n = v == null ? 0 : Number(v);
        if (!Number.isFinite(n) || n < 0) return { ok: false, err: 'value' };
        set.push([k, Math.min(999, Math.floor(n))]);
      }
      for (const [k, n] of set) if (n) R.reorder[k] = n; else delete R.reorder[k];
      return { ok: true, rule: R.reorder };
    }
    if (name === 'accept') {
      const A = R.accept;
      if ('on' in value) A.on = !!value.on;
      if ('minPay' in value) { const x = num(value.minPay, 0, 1e9); if (x === null) return { ok: false, err: 'value' }; A.minPay = x; }
      if ('maxDist' in value) { const x = num(value.maxDist, 0, 1e9); if (x === null) return { ok: false, err: 'value' }; A.maxDist = x; }
      if ('clients' in value) { if (!Array.isArray(value.clients)) return { ok: false, err: 'value' }; A.clients = [...new Set(value.clients.filter(c => CLIENTS[c]))]; }
      return { ok: true, rule: A };
    }
    return { ok: false, err: 'unknown' };
  }
  // Lkw automatisch losschicken? n = versiegelte Kisten auf der Ladefläche, waited = s seit der ersten
  shouldDispatch(n, waited = 0) {
    if (!this.ruleActive('autoDispatch') || !(n > 0)) return false;
    return n >= this.truckCap() || waited >= this.S.rules.autoDispatch.wait;
  }
  // Warenkorb, der den Mindestbestand wieder herstellt (unterwegs Bestelltes zählt mit). stockCounts = {key: Anzahl im Lager}
  reorderNeeds(stockCounts = {}) {
    const cart = {};
    if (!this.has('sw_reorder')) return cart;
    for (const [key, min] of Object.entries(this.S.rules.reorder)) {
      if (!this.unlocked(key)) continue;
      const coming = this.S.orders.reduce((s, o) => s + o.lines.reduce((a, l) => a + (l.key === key ? l.qty : 0), 0), 0);
      const n = min - (Number(stockCounts[key]) || 0) - coming;
      if (n > 0) cart[key] = n;
    }
    return cart;
  }
  // Bestes passendes Angebot nach Filter (höchster Lohn) oder null. freeStations = Liste freier Packplätze oder Anzahl
  autoAcceptPick(freeStations) {
    if (!this.ruleActive('accept')) return null;
    const free = Array.isArray(freeStations) ? freeStations.length : Number(freeStations) || 0;
    if (free <= 0) return null;
    const A = this.S.rules.accept;
    const ok = this.S.offers.filter(o => o.pay >= A.minPay && REGIONS[o.region].dist <= A.maxDist && (!A.clients.length || A.clients.includes(o.client)));
    if (!ok.length) return null;
    return ok.reduce((a, o) => o.pay > a.pay ? o : a).id;
  }

  // ---------- Regal-Etiketten ----------
  labels() { return this.S.labels; }
  setLabel(slotId, key) {
    if (typeof slotId !== 'string' || !slotId) return { ok: false, err: 'slot' };
    if (key == null || key === '') { delete this.S.labels[slotId]; return { ok: true, key: null }; }
    if (!isLabelKey(key)) return { ok: false, err: 'unknown' };
    this.S.labels[slotId] = key;
    return { ok: true, key };
  }
  slotsFor(key) { return Object.keys(this.S.labels).filter(s => this.S.labels[s] === key); }

  // ---------- Geld ----------
  canAfford(n) { return Number.isFinite(n) && n >= 0 && this.S.money >= n - 1e-9; }
  _log(n, why) {
    const S = this.S;
    S.log.push({ t: S.time, n, why }); if (S.log.length > LOG_MAX) S.log.splice(0, S.log.length - LOG_MAX);
    if (!/^(upgrade|hire):/.test(why)) {             // Investitionen zählen nicht zum Durchsatz
      S.flow.push([S.time, n]);
      while (S.flow.length && S.flow[0][0] < S.time - FLOW_WIN) S.flow.shift();
    }
  }
  // Abbuchung ohne Deckung (Lohn): Geld darf negativ werden
  _charge(n, why) { this.S.money -= n; this.S.stats.spent += n; this._log(-n, why); }
  // Durchsatz in $ je Minute über die letzten 5 min Spielzeit: Einnahmen (net = true: abzüglich laufender Kosten ohne Investitionen)
  perMinute(net = false) {
    const S = this.S, win = Math.min(FLOW_WIN, Math.max(60, S.time));
    let sum = 0;
    for (const [t, n] of S.flow) if (t > S.time - win && (net || n > 0)) sum += n;
    return sum * 60 / win;
  }
  spend(n, why = '') {
    if (!this.canAfford(n)) return false;
    this.S.money -= n; this.S.stats.spent += n; this._log(-n, why);
    return true;
  }
  // Erfahrung ohne Auftrag (Fundsachen: Geheimtür, versteckter Knopf) → Level-Ereignisse wie bei Lieferungen
  gainXp(n) {
    if (!(n > 0)) return [];
    const l0 = this.level(); this.S.xp += Math.round(n); const ev = [];
    for (let l = l0 + 1; l <= this.level(); l++) ev.push({ type: 'levelUp', level: l });
    return ev;
  }
  earn(n, why = '') {
    if (!Number.isFinite(n) || n < 0) return false;
    this.S.money += n; this.S.stats.earned += n; this._log(n, why);
    return true;
  }
  stats() { return this.S.stats; }
  noteBuilt() { this.S.stats.built++; }
  noteModded() { this.S.stats.modded++; }

  // ---------- Bestellen (Großhandel mit Mengenrabatt je Ware) ----------
  bulkOff(qty) { const b = BULK.find(x => qty >= x.min); return b ? b.off : 0; }
  price(key, qty = 1) { const q = Math.max(0, Math.floor(Number(qty)) || 0); return isBuyable(key) ? Math.round(kindOf(key).buy * q * (1 - this.bulkOff(q)) * this._pk('buy')) : NaN; }
  order(cart) {
    const lines = [];
    for (const [key, q] of Object.entries(cart || {})) {
      if (!isKey(key)) return { ok: false, err: 'unknown' };
      if (!isBuyable(key)) return { ok: false, err: 'notforsale' };
      const qty = Math.floor(Number(q));
      if (!(qty > 0)) continue;
      if (!this.unlocked(key)) return { ok: false, err: 'locked' };
      lines.push({ key, qty });
    }
    if (!lines.length) return { ok: false, err: 'empty' };
    const total = lines.reduce((s, l) => s + this.price(l.key, l.qty), 0);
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
    const clients = CLIENT_IDS.filter(c => { const C = CLIENTS[c]; return C.lvl <= L && (!C.need || this.has(C.need)) && (this._weaponsFor(c).length || (C.drugs && this._waresFor().length)); });
    const cid = this.pick(clients), C = CLIENTS[cid];
    const region = this.pick(C.regions);
    const pool = this._weaponsFor(cid);
    const qMax = Math.min(5, 1 + Math.floor(.5 + L * .45));
    const lines = [], add = (key, mods, qty) => {
      mods = [...mods].sort();
      const same = lines.find(l => l.key === key && sameMods(l.mods, mods));
      if (same) same.qty += qty; else lines.push({ key, mods, qty });
    };
    // Labor-Kunden: 1–2 Zeilen Ware (Prime mit 30 %), Mengen in Fünfern; Waffen nur manchmal dazu
    let nW;
    if (C.drugs) {
      const wares = this._waresFor(), nD = Math.min(2, wares.length ? 1 + (this.rand() < .35 ? 1 : 0) : 0);
      for (let i = 0; i < nD; i++) {
        const w = this.pick(wares), key = 'd:' + (WARES[w + '_p'] && this.rand() < .3 ? w + '_p' : w);
        add(key, [], 5 * this.rint(1, 2 + Math.floor(L / 3)));
      }
      nW = pool.length && (!nD || this.rand() < C.guns) ? 1 : 0;
    } else nW = Math.min(pool.length, 1 + (this.rand() < .25 + .06 * L ? 1 : 0) + (L >= 3 && this.rand() < .15 + .03 * L ? 1 : 0));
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
  // freigeschaltete Labor-Ware (Grundarten ohne _p), nur mit z_lab
  _waresFor() { return WARE_IDS.filter(w => !WARES[w].prime && this.unlocked('d:' + w)); }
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

  // ---------- Labor ----------
  labRecipe(station) { const r = LAB_RECIPES[station]; return r ? structuredClone(r) : null; }
  packYield() { return LAB_YIELD + (this.has('vacuum') ? LAB_HELP.vacuumYield : 0); }
  // Prime-Grenze (Analysegerät senkt sie)
  primeQ() { return this.has('analyzer') ? LAB_HELP.primeQ : PRIME_Q; }
  // Ergebnis-Schlüssel einer Station. packtable braucht das Zwischenprodukt (input 'b:ice' → 'd:ice' bzw. 'd:ice_p' ab quality ≥ primeQ())
  //   mixer mit Füllstoff (Strecken): input = eingelegtes Zwischenprodukt → gleiches Zwischenprodukt
  labResult(station, quality = 0, input = null) {
    const r = LAB_RECIPES[station];
    if (!r) return null;
    if (station === 'mixer' && typeof input === 'string' && input.startsWith('b:') && BATCHES[input.slice(2)]) return input;
    if (station !== 'packtable') return r.out;
    const b = typeof input === 'string' && input.startsWith('b:') ? BATCHES[input.slice(2)] : null;
    if (!b) return null;
    return 'd:' + b.ware + ((Number(quality) || 0) >= this.primeQ() - 1e-9 ? '_p' : '');
  }
  // Ein Durchgang an einer Station ist fertig → Hitze + Statistik
  noteLab(station) {
    if (!LAB_RECIPES[station]) return { ok: false, err: 'unknown' };
    this._addHeat(HEAT.lab[station] || 0);
    this.S.stats.labBatches++;
    return { ok: true, heat: this.S.heat };
  }

  // ---------- Hinterhofladen ----------
  shopOpen() { return this.has('shop'); }
  // Verkauft werden Labor-Ware, Pistolen, Maschinenpistolen und Munition
  shopSellable(key) {
    if (!isKey(key)) return false;
    const k = kindOf(key);
    return k.t === 'd' || k.t === 'a' || k.t === 'x' || (k.t === 'w' && SHOP_CLS.includes(k.cls));   // x: Gummihühner (Fehllieferung) als Gag-Ware
  }
  // Arten, die Kundschaft gerade verlangen kann (freigeschaltet)
  shopKinds() { return ALL_KEYS.filter(k => k[0] !== 'x' && this.shopSellable(k) && this.unlocked(k)); }   // x nur, wenn im Regal (eigene kleine Nachfrage)
  shopBase(key) { const k = kindOf(key); return k.t === 'd' || k.ev ? k.sell : valueOf(key); }
  shopFactor(key) { const f = this.S.shop.prices[key]; return Number.isFinite(f) ? f : 1; }
  shopPrice(key) { return this.shopSellable(key) ? Math.round(this.shopBase(key) * this.shopFactor(key)) : NaN; }
  setShopPrice(key, f) {
    if (!this.shopSellable(key)) return { ok: false, err: 'unknown' };
    const x = Number(f);
    if (!Number.isFinite(x)) return { ok: false, err: 'value' };
    const v = Math.round(clamp(x, SHOP.priceMin, SHOP.priceMax) / SHOP.priceStep) * SHOP.priceStep, r = Math.round(v * 100) / 100;
    if (r === 1) delete this.S.shop.prices[key]; else this.S.shop.prices[key] = r;
    return { ok: true, f: r, price: this.shopPrice(key) };
  }
  streetRep() { return this.S.shop.streetRep; }
  _rep(n) { this.S.shop.streetRep = clamp(this.S.shop.streetRep + n, 0, 100); }
  // Kundschaft je Spielminute. ctx: hour (Standard: jetzt), neon (Standard: shop_neon), stockKinds (Schlüssel im Verkaufsregal), quality 0..1
  customerRate(ctx = {}) {
    if (!this.has('shop')) return 0;
    const h = ctx.hour ?? this.hour(), neon = ctx.neon ?? this.has('shop_neon');
    const kinds = [...new Set((ctx.stockKinds || []).filter(k => this.shopSellable(k)))];
    const repF = .5 + this.S.shop.streetRep / 50;
    const hs = (h + 19) % 24, hourF = SHOP.evening[0] + (SHOP.evening[1] - SHOP.evening[0]) * sstep(SHOP.eveningH[0] - 5, SHOP.eveningH[1] - 5, hs);   // Tag ab 5 Uhr gezählt: morgens ruhig, abends und nachts voll
    const base = SHOP.base * repF * hourF * (neon ? SHOP.neon : 1);
    if (!kinds.length) return base * .2 * this._pk('customers');   // leeres Regal: nur Laufkundschaft
    const nK = kinds.length + (this.has('shop_case') ? SHOP.caseKinds : 0);
    const sort = Math.min(1.5, .55 + .12 * nK);
    const avgF = kinds.reduce((s, k) => s + this.shopFactor(k), 0) / kinds.length;
    const drugs = kinds.filter(k => k[0] === 'd');
    const q = ctx.quality ?? (drugs.length ? .5 + .4 * drugs.filter(k => kindOf(k).prime).length / drugs.length : .6);
    return base * sort * Math.pow(1 / avgF, 2.2) * (.85 + .3 * clamp(q, 0, 1)) * this._pk('customers');
  }
  // Nächster Kunde (Zufall aus S): Wunsch meist aus dem Sortiment (Labor-Ware 3× gewichtet), sonst irgendeine verkaufbare Art
  rollCustomer(ctx = {}) {
    const stock = [...new Set((ctx.stockKinds || []).filter(k => this.shopSellable(k)))].sort(), all = this.shopKinds();
    const pool = stock.length && this.rand() < .8 ? stock : all;
    const w = pool.map(k => k[0] === 'd' ? SHOP.drugWeight : 1), tot = w.reduce((a, b) => a + b, 0);
    let r = this.rand() * tot, want = pool[pool.length - 1];
    for (let i = 0; i < pool.length; i++) { r -= w[i]; if (r < 0) { want = pool[i]; break; } }
    const k = kindOf(want);
    const qty = k.t === 'w' ? 1 : this.rint(SHOP.qty[0], SHOP.qty[1]);
    const patience = this.rint(SHOP.patience[0], SHOP.patience[1]);
    const sens = Math.round((.5 + this.rand()) * 100) / 100;                          // Preisempfindlichkeit .5 … 1,5
    const maxF = Math.round((1.75 - .5 * sens + .1 * (this.rand() - .5)) * 100) / 100;   // höchster akzeptierter Preisfaktor
    return { id: ++this.S.shop.n, want, qty, patience, sens, maxF };
  }
  // Verkauf am Fenster. quality 0..1 (Standard: Prime .9 / Standard .6). customer: Ergebnis von rollCustomer → Ablehnung, wenn zu teuer
  sell(key, qty = 1, quality = null, customer = null) {
    if (!this.has('shop')) return { ok: false, err: 'shop' };
    if (!this.shopSellable(key)) return { ok: false, err: 'unknown' };
    const n = Math.floor(Number(qty));
    if (!(n >= 1)) return { ok: false, err: 'value' };
    const S = this.S, k = kindOf(key), f = this.shopFactor(key);
    if (customer && Number.isFinite(customer.maxF) && f > customer.maxF + 1e-9) {
      this._rep(-SHOP.repRefuse); S.stats.shopRefused++;
      return { ok: false, err: 'price', refused: true, f, maxF: customer.maxF };
    }
    const unit = Math.round(this.shopPrice(key) * this._fx('shop', 1)), revenue = unit * n;   // Kaugummi: Kundschaft zahlt 10 % mehr
    this.earn(revenue, 'shop');
    const q = quality == null ? (k.prime ? .9 : k.t === 'd' ? .6 : .75) : clamp(Number(quality) || 0, 0, 1);
    this._rep(SHOP.repSale * n * (.6 + .8 * q) * (f > 1.2 ? .5 : f < .9 ? 1.3 : 1));
    this._addHeat((HEAT.sell[k.t] || 0) * n);
    S.shop.sales += n; S.shop.revenue += revenue;
    const d = dayAt(S.time); if (S.shop.day !== d) { S.shop.day = d; S.shop.dayRev = 0; } S.shop.dayRev += revenue;   // Umsatz des laufenden Tages (Laptop „heute“)
    S.stats.shopSales += n; S.stats.shopRevenue += revenue;
    if (k.t === 'd') S.stats.drugsSold += n;
    return { ok: true, revenue, unit, qty: n, rep: S.shop.streetRep, heat: S.heat };
  }
  // Umsatz heute (Tageswechsel um Mitternacht); null = alter Stand ohne Tageszähler
  shopToday() { const sh = this.S.shop; return Number.isFinite(sh.dayRev) ? (sh.day === dayAt(this.S.time) ? sh.dayRev : 0) : null; }
  shopMissed() { this._rep(-SHOP.repMiss); this.S.stats.shopMissed++; return { ok: true, rep: this.S.shop.streetRep }; }

  // ---------- Großabnehmer (Ankauf ganzer Holzkisten) ----------
  // Tageskurs je Art ('w' Waffen, 'a' Munition): Anteil vom Einkaufspreis, aus Seed + Tag (wechselt um Mitternacht), 2 Nachkommastellen
  buyerRate(k, t = this.S.time) {
    const R = BUYER.rate[k]; if (!R) return 0;
    return Math.round((R[0] + (R[1] - R[0]) * hash01(this.S.seed, dayAt(t), k === 'w' ? 1 : 2)) * 100) / 100;
  }
  // Einkaufspreis eines Teils: Waffe fertig + Mods, Munition je Schachtel; andere Ware nimmt er nicht (0)
  buyerBase(key, mods = []) {
    if (!isKey(key)) return 0; const k = kindOf(key);
    if (k.t === 'a') return k.buy;
    if (k.t === 'w') return k.buy + (mods || []).reduce((s, m) => s + (MODS[m]?.buy || 0), 0);
    return 0;
  }
  // Angebot für eine Kiste: items [{key, mods}], full = Kiste voll (+BUYER.full)
  buyerQuote(k, items, full = false) {
    const base = (items || []).reduce((s, it) => s + this.buyerBase(it.key, it.mods), 0), rate = Math.round((this.buyerRate(k) + (full ? BUYER.full : 0)) * this._fx('buyer', 1) * 100) / 100;   // Zigarre: +15 %
    return { pay: Math.round(base * rate), base, rate, n: (items || []).length, full: !!full };
  }

  // ---------- Hitze / Razzia ----------
  heat() { return this.S.heat; }
  _addHeat(n) { if (n > 0) n *= this._pk('heatGain'); this.S.heat = clamp(this.S.heat + n, 0, HEAT.max); }
  bribeCost() { return Math.round((HEAT.bribe.base + HEAT.bribe.pct * Math.max(0, this.S.money)) / 100) * 100; }
  // Bestechung: volle Summe (bribeCost) → −30 Hitze; weniger Geld → anteilig weniger; mehr wird nicht genommen
  bribe(amount = null) {
    if (!(this.S.heat > 0)) return { ok: false, err: 'none' };
    const full = this.bribeCost(), a = amount == null ? full : Number(amount);
    if (!Number.isFinite(a) || a <= 0) return { ok: false, err: 'value' };
    const cost = Math.round(Math.min(a, full));
    if (!this.spend(cost, 'bribe')) return { ok: false, err: 'money' };
    const drop = Math.min(this.S.heat, HEAT.bribe.drop * cost / full);
    this._addHeat(-drop); this.S.stats.bribes += cost;
    if (this.S.heat < HEAT.warnReset) this.S.heatWarn = false;
    return { ok: true, drop, cost, heat: this.S.heat };
  }
  // Nach einer Razzia: Wert der beschlagnahmten Ware (außerhalb des Verstecks) melden
  raidDone(confiscatedValue = 0) {
    const R = this.S.raid;
    if (!R || R.done) return { ok: false, err: 'none' };
    const v = Math.max(0, Math.round(Number(confiscatedValue) || 0));
    R.done = true; R.seized = v; this.S.stats.seized += v;
    this._log(0, 'event:raid');
    return { ok: true, seized: v };
  }

  // ---------- Laufende Kosten ($ je Spielstunde) ----------
  rentPerHour() { return Object.keys(RENT).reduce((s, id) => s + (this.has(id) ? RENT[id] : 0), 0) * this._pk('rent'); }
  powerPerHour() { return Object.keys(POWER).reduce((s, id) => s + (this.has(id) ? POWER[id] : 0), 0) * this._pk('rent'); }
  costBreakdown() { const rent = this.rentPerHour(), power = this.powerPerHour(), wages = this.wagePerMin() * 60; return { rent, power, wages, total: rent + power + wages }; }
  costsPerHour() { return this.costBreakdown().total; }

  // ---------- Lkw ----------
  truck(id) { return this.S.trucks.find(t => t.id === id); }
  // Fahrzeit einfach (mit turbo); raw = ohne turbo (Grundlage für Sprit)
  // buyer: zusätzlicher Halt beim Großabnehmer
  tripTime(contractIds, raw = false, buyer = false) {
    const regs = this._stops(contractIds, buyer);
    if (!regs.length) return 0;
    const d = Math.max(...regs.map(stopDist)) + EXTRA_STOP * (regs.length - 1);
    return raw ? d : d * this.tripFactor();
  }
  _stops(contractIds, buyer = false) { const regs = [...new Set(contractIds.map(id => this.contract(id)?.region).filter(Boolean))]; if (buyer) regs.push('buyer'); return regs; }
  fuelCost(contractIds, buyer = false) { return Math.round(TRUCK_FUEL * this.tripTime(contractIds, true, buyer) * 2); }
  insurePremium(contractIds) {
    if (!this.ruleActive('insure')) return 0;
    return Math.round(INSURE_PREMIUM * contractIds.reduce((s, id) => s + (this.contract(id)?.pay || 0), 0));
  }
  // Ankunft am Ziel / zurück am Tor (Spielzeit), Verzögerung eingerechnet
  eta(t) { const d = t.delay || 0; return { arrive: t.t0 + t.dur + d, back: t.t0 + 2 * t.dur + d }; }
  dispatch(truckId, contractIds, sale = null) {
    const t = this.truck(truckId);
    if (!t) return { ok: false, err: 'unknown' };
    if (t.status !== 'dock') return { ok: false, err: 'away' };
    const ids = [...new Set(contractIds || [])];
    const sell = sale && Number.isFinite(+sale.pay) && +sale.pay > 0 && +sale.n > 0 ? { pay: Math.round(+sale.pay), n: Math.round(+sale.n), w: Math.round(+sale.w || 0), a: Math.round(+sale.a || 0) } : null;
    if (!ids.length && !sell) return { ok: false, err: 'empty' };
    if (ids.length > this.truckCap()) return { ok: false, err: 'cap' };
    for (const id of ids) {
      const c = this.contract(id);
      if (!c) return { ok: false, err: 'unknown' };
      if (c.status !== 'loaded') return { ok: false, err: 'notloaded' };
      if (this.S.trucks.some(x => x.load.includes(id))) return { ok: false, err: 'onroad' };
    }
    const dur = this.tripTime(ids, false, !!sell), fuel = this.fuelCost(ids, !!sell);
    const regs = this._stops(ids, !!sell);
    // Sprit sofort; reicht das Geld nicht, wird er bei Ankunft vom Erlös abgezogen (kein Festfahren ohne Geld)
    const paid = this.spend(fuel, 'fuel');
    // Versicherung: Prämie jetzt (nur wenn bezahlbar, sonst unversichert)
    let premium = this.insurePremium(ids);
    if (premium && !this.spend(premium, 'insurance')) premium = 0;
    // Ereignis der Fahrt (Seed): Tutorial-Fahrt bleibt ruhig, gepanzert → kein Überfall
    const r = this.rand();
    let acc = 0, E = TRUCK_EVENTS[0];
    for (const x of TRUCK_EVENTS) { acc += x.p; if (r < acc) { E = x; break; } }
    let kind = E.kind;
    if (ids.some(id => this.contract(id).tutorial) || (kind === 'robbery' && this.armored())) kind = 'none';
    const delay = kind === 'none' ? 0 : (TRUCK_EVENTS.find(x => x.kind === kind).delay || 0);
    Object.assign(t, { status: 'out', load: ids, t0: this.S.time, dur, dest: regs.reduce((a, r) => stopDist(r) > stopDist(a) ? r : a), stops: regs, fuelDue: paid ? 0 : fuel,
      delay, ev: kind === 'none' ? null : { kind, at: this.S.time + dur / 2, done: false }, insured: premium, sale: sell });
    return { ok: true, dur, fuel, premium, sale: sell };
  }
  // Reine Funktion der Zeit. Verzögerung = Halt auf halber Hinfahrt (p bleibt stehen, hold = Art), p erreicht 0,5 bei Ankunft.
  // now: anderer Zeitpunkt (cars.pathTime: Lkw hält vor einem Luxusauto und zeigt eine frühere Lage, auch wenn er laut Wirtschaft schon da ist)
  truckPhase(t, now = this.S.time) {
    if (!t || !(t.dur > 0) || (t.status === 'dock' && (now === this.S.time || !(now - t.t0 < 2 * t.dur + (t.delay || 0))))) return { phase: 'dock', p: 0 };
    const d = t.delay || 0, e = now - t.t0, T = 2 * t.dur + d, hs = t.dur / 2;
    if (e >= T) return { phase: 'dock', p: 0 };
    if (e < TRUCK_RAMP) return { phase: 'leaving', p: Math.max(0, e / TRUCK_RAMP) };
    if (e >= T - TRUCK_RAMP) return { phase: 'arriving', p: Math.min(1, (e - (T - TRUCK_RAMP)) / TRUCK_RAMP) };
    const hold = d > 0 && e >= hs && e < hs + d;
    const em = e < hs ? e : hold ? hs : e - d;
    return hold ? { phase: 'away', p: em / (2 * t.dur), hold: t.ev?.kind || 'hold' } : { phase: 'away', p: em / (2 * t.dur) };
  }

  // ---------- Zeit ----------
  // Ereignisse werden in zeitlicher Reihenfolge an ihrem genauen Zeitpunkt abgearbeitet → update(10) == 10 × update(1).
  // Lohn läuft anteilig mit (nicht im Streik) und wird je volle Spielminute gebucht.
  update(dt) {
    const ev = [], end = this.S.time + Math.max(0, Number(dt) || 0), S = this.S;
    this._strikeCheck(ev); this._heatCheck(ev);
    for (let guard = 0; guard < 10000; guard++) {
      let next = Infinity;
      for (const o of S.orders) next = Math.min(next, o.at);
      for (const t of S.trucks) {
        if (t.status === 'out') { next = Math.min(next, this.eta(t).arrive); if (t.ev && !t.ev.done) next = Math.min(next, t.ev.at); }
        else if (t.status === 'back') next = Math.min(next, this.eta(t).back);
      }
      for (const r of S.refill) next = Math.min(next, r);
      for (const o of S.offers) if (o.exp != null) next = Math.min(next, o.exp);
      if (S.offers.length + S.refill.length < OFFER_COUNT) next = Math.min(next, S.time);
      if (this.staffCount() > 0 || S.pay.acc > 0) next = Math.min(next, S.pay.at);
      if (this.rentPerHour() + this.powerPerHour() > 0 || S.costs.rent + S.costs.power > 0) next = Math.min(next, S.costs.at);
      // Streife alle HEAT.tick s, solange die Hitze ≥ 90 ist (Raster an der Spielzeit → Schrittweite egal)
      if (S.heat >= HEAT.raid) { if (S.patrolAt == null) S.patrolAt = (Math.floor(S.time / HEAT.tick + 1e-9) + 1) * HEAT.tick; next = Math.min(next, S.patrolAt); }
      else S.patrolAt = null;
      if (!(next <= end)) break;
      this._accrue(next);
      S.time = Math.max(S.time, next);
      this._process(ev);
      this._strikeCheck(ev); this._heatCheck(ev);
    }
    this._accrue(end);
    S.time = end;
    return ev;
  }
  _accrue(to) {
    const S = this.S, dt = to - S.time;
    if (!(dt > 0)) return;
    if (S.money >= 0) {                       // im Minus läuft nichts auf (kein Bankrott-Zwang)
      S.pay.acc += this.wagePerMin() * dt / 60;
      S.costs.rent += this.rentPerHour() * dt / 3600;
      S.costs.power += this.powerPerHour() * dt / 3600;
    }
    if (S.heat > 0) S.heat = Math.max(0, S.heat - HEAT.decay * this._pk('heatDecay') * dt / 60);
  }
  _heatCheck(ev) {
    const S = this.S;
    if (!S.heatWarn && S.heat >= HEAT.warn) { S.heatWarn = true; ev.push({ type: 'heatWarn', heat: S.heat }); }
    else if (S.heatWarn && S.heat < HEAT.warnReset) S.heatWarn = false;
  }
  _strikeCheck(ev) {
    const on = this.staffCount() > 0 && this.S.money < 0;
    if (on !== !!this.S.strike) { this.S.strike = on; ev.push({ type: 'strike', on }); }
  }
  _process(ev) {
    const S = this.S, now = S.time;
    // Lohn je volle Minute (Rest bleibt stehen → keine Rundungsdrift)
    if (S.pay.at <= now) {
      const n = Math.round(S.pay.acc);
      if (n > 0) { S.pay.acc -= n; this._charge(n, 'wage'); S.stats.wages += n; ev.push({ type: 'wage', n }); }
      S.pay.at = (Math.floor(now / 60 + 1e-9) + 1) * 60;
    }
    // Miete + Strom je COST_EVERY s
    if (S.costs.at <= now) {
      const r = Math.round(S.costs.rent), p = Math.round(S.costs.power);
      if (r > 0) { S.costs.rent -= r; this._charge(r, 'rent'); S.stats.rent += r; }
      if (p > 0) { S.costs.power -= p; this._charge(p, 'power'); S.stats.power += p; }
      if (r + p > 0) ev.push({ type: 'costs', n: r + p, rent: r, power: p });
      S.costs.at = costsAt(now);
    }
    // Streife: ab 90 Hitze Razzia möglich
    if (S.patrolAt != null && S.patrolAt <= now) {
      S.patrolAt = null;
      if (S.heat >= HEAT.raid && this.rand() < (HEAT.raidP + HEAT.raidPPer * (S.heat - HEAT.raid)) * this._pk('raidP')) {
        const fine = Math.round(Math.max(0, S.money) * HEAT.fine * (this.has('lawyer') ? HEAT.lawyer : 1) * this._pk('fine'));
        if (fine > 0) this.spend(fine, 'fine');
        S.stats.fines += fine; S.stats.raids++;
        S.heat = HEAT.after; S.heatWarn = false;
        S.raid = { at: now, fine, done: false, seized: 0 };
        ev.push({ type: 'raid', fine, at: now });
      }
    }
    // Lieferungen
    for (const o of S.orders.filter(o => o.at <= now)) { S.orders.splice(S.orders.indexOf(o), 1); ev.push({ type: 'delivery', order: o }); }
    // Lkw
    for (const t of S.trucks) {
      if (t.status === 'out' && t.ev && !t.ev.done && t.ev.at <= now) {
        t.ev.done = true;
        const x = { type: 'tripEvent', truck: t, kind: t.ev.kind };
        if (t.ev.kind === 'robbery') {
          const lost = [], floor = LEVELS[this.level() - 1];
          for (const id of t.load) {
            const i = S.active.findIndex(c => c.id === id);
            if (i < 0) continue;
            const [c] = S.active.splice(i, 1);
            c.status = 'lost'; lost.push(c);
            S.xp = Math.max(floor, S.xp - Math.round(c.xp * FAIL_XP));
          }
          const value = lost.reduce((s, c) => s + c.pay, 0), refund = t.insured ? Math.round(value * INSURE_REFUND) : 0;
          if (refund) { this.earn(refund, 'insurance'); S.stats.refunds += refund; }
          S.stats.lost += lost.length;
          const sale = t.sale; t.sale = null; if (sale) S.stats.buyerLost += sale.n;   // Ware für den Großabnehmer: weg, keine Erstattung
          Object.assign(x, { contracts: lost, value: value + (sale ? sale.pay : 0), refund, sale });
        } else x.delay = t.delay;
        this._log(0, 'event:' + t.ev.kind);   // Vorfall ins Logbuch (Betrag 0; Erstattung bucht earn), bleibt nach dem Laden sichtbar
        ev.push(x);
      }
      if (t.status === 'out' && this.eta(t).arrive <= now) {
        const lvl0 = this.level(), contracts = [], had = t.load.length > 0;
        let pay = 0;
        for (const id of t.load) {
          const i = S.active.findIndex(c => c.id === id);
          if (i < 0) continue;
          const [c] = S.active.splice(i, 1);
          c.status = 'shipped';
          pay += Math.round(c.pay * this._pk('contract')); S.xp += Math.round(c.xp * this._pk('xp')); S.stats.delivered++;
          const drugs = c.lines.reduce((n, l) => n + (l.key[0] === 'd' ? l.qty : 0), 0);
          if (drugs) { this._addHeat(HEAT.contract * drugs); S.stats.drugsSold += drugs; }
          contracts.push(c);
        }
        if (had) this.earn(pay, 'delivery');
        if (t.sale) {   // Großabnehmer zahlt bei Ankunft
          const s = t.sale; t.sale = null;
          s.pay = Math.round(s.pay * this._pk('buyer')); this.earn(s.pay, 'buyer'); this._addHeat(BUYER.heat.w * s.w + BUYER.heat.a * s.a);
          S.stats.buyerSold += s.n; S.stats.buyerRevenue += s.pay;
          ev.push({ type: 'buyerPaid', truck: t, pay: s.pay, n: s.n, w: s.w, a: s.a });
        }
        if (t.fuelDue) { const f = Math.max(0, Math.min(t.fuelDue, S.money)); this.spend(f, 'fuel'); t.fuelDue = 0; }
        t.status = 'back';
        if (had) ev.push({ type: 'truckArrived', truck: t, contracts, pay });
        for (let l = lvl0 + 1; l <= this.level(); l++) ev.push({ type: 'levelUp', level: l });
      }
      if (t.status === 'back' && this.eta(t).back <= now) {
        Object.assign(t, { status: 'dock', load: [], stops: [], dest: null, fuelDue: 0, delay: 0, ev: null, insured: 0, sale: null });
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
