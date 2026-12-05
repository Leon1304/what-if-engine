// Zufallsereignisse (crate/EVENTS.md): gemeinsamer Ereignis-Planer + Ereignisse „Laden & Unterwelt“.
// Planer: alle SLOT s Spielzeit ein Wurf (reine Funktion von Seed + Spielzeit), Gewichte, Abklingzeiten, Bedingungen (Tageszeit, Stufe,
//   Ruf, Hitze, Laden), nie im Tutorial, nie während einer Razzia, immer nur ein Ereignis gleichzeitig, danach GAP s Pause.
//   Schnittstelle für andere Module: app.randomEvents.register({ id, weight, cooldown, when(ctx), start(ctx, opts), update(dt, ctx), end(ctx, r), save(), load(d) })
//   Test/Entwicklung: app.events_.force('<id>', opts) · app.randomEvents.dryRun(t0, t1, flags) (Häufigkeit ohne Spielen)
// Eingebaut (Laden & Unterwelt): oddCustomer (10 Sonderkunden), vip (Countdown), fakeMoney (Blüten + UV-Prüflampe), undercover (Zivilfahnder),
//   blackMarket (Lieferwagen nachts im Hof), rivals (Bande: Deal oder Schutzgeld → Sabotage: Reifen / Graffiti).
// Zustand: app.eco.S.evs (gespeichert, im Koop an Gäste gespiegelt). Bilder (Lieferwagen, UV-Lampe, Scheine, Graffiti, Anzeigen) sind
//   reine Funktionen dieses Zustands und der Spielzeit (frame, auch beim Gast). Logik nur beim Host (update); Gast-Tasten kommen über coop.js.
// Tasten: E = prüfen / annehmen / kaufen / schrubben, F = ablehnen / wegschicken, RMB mit Ware auf Sonderkunde = übergeben.
import * as THREE from 'three';
import * as A from './assets.js';
import { kindOf, valueOf, WEAPONS, MODS, DAY, hourAt, hasFx } from './data.js';
import { itemName } from './interact.js';
import { TUT_STEPS } from './tutorial.js';
import { LOOKS, makePerson, placePerson, removePerson, stepPerson, face, bubble, makeVehicle } from './people.js';

const SLOT = 20, CHANCE = .16, GAP = 45, SAY_T = 6.5, STREET_X = 46.4;
const _v = new THREE.Vector3(), _v2 = new THREE.Vector3(), _q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), ZAX = new THREE.Vector3(0, 0, 1);
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));

// ---------- Pseudo-Zufall: reine Funktion von (Seed, Zahlen) → [0, 1) ----------
function hash(...xs) {
  let h = 2166136261 >>> 0;
  for (const x of xs) {
    const k = typeof x === 'string' ? [...x].reduce((a, c) => Math.imul(a ^ c.charCodeAt(0), 16777619) >>> 0, 7) : Math.floor(Number(x) || 0) >>> 0;
    h = Math.imul(h ^ k, 16777619) >>> 0; h ^= h >>> 13; h = Math.imul(h, 0x5bd1e995) >>> 0; h ^= h >>> 15;
  }
  return (h >>> 0) / 4294967296;
}
function rngOf(...seed) {
  let s = Math.floor(hash(...seed) * 4294967296) >>> 0;
  return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const pick = (r, list) => list[Math.min(list.length - 1, Math.floor(r() * list.length))];

// ---------- Sonderfiguren (people.LOOKS): Grundfigur, umgefärbte Kleidung, Requisiten aus events.glb ----------
const BEANIE = ['ppl_beanie', 'ppl_beanie_d'], SHADES = ['ppl_shades', 'lens'];
Object.assign(LOOKS, {
  ev_granny: { base: 'cust_5', tint: { ppl_denim: 0x9d86b8, ppl_denim_d: 0x7d6a96, ppl_hair_rd: 0xcfcac2, ppl_jeans_k: 0x4f4a58, ppl_jeans_kd: 0x3f3a47 }, hide: BEANIE, acc: ['hat_cloche', 'glasses_round', 'pearls', 'handbag', 'cane'] },
  ev_prepper: { base: 'cust_0', tint: { ppl_hood: 0x55603a, ppl_hood_d: 0x434c2c, ppl_jog: 0x4a4f3a, ppl_jog_d: 0x3a3e2c }, acc: ['gasmask', 'backpack'] },
  ev_hero: { base: 'cust_2', tint: { ppl_track: 0x4b5a32, ppl_track_d: 0x3a4626 }, acc: ['bandana', 'aviators'] },
  ev_collector: { base: 'cust_3', tint: { ppl_suit: 0x7a6a4f, ppl_suit_d: 0x5e5038, ppl_tie: 0x6b2a2a }, hide: SHADES, acc: ['bowler', 'monocle'] },
  ev_yogi: { base: 'cust_5', tint: { ppl_denim: 0x3a9a8f, ppl_denim_d: 0x2c7a70, ppl_jeans_k: 0x6b4f8a, ppl_jeans_kd: 0x553e70 }, hide: BEANIE, acc: ['yogamat', 'bandana'] },
  ev_tourist: { base: 'cust_4', tint: { ppl_canvas: 0x2bb3b8, ppl_canvas_d: 0x1f8c90, ppl_cargo: 0xd9c9a0, ppl_cargo_d: 0xbfae86 }, acc: ['bucket_hat', 'camera'] },
  ev_bureaucrat: { base: 'cust_3', tint: { ppl_suit: 0x6d7075, ppl_suit_d: 0x55585c, ppl_tie: 0x3a4f8a }, hide: SHADES, acc: ['glasses_round', 'clipboard'] },
  ev_knight: { base: 'cust_0', tint: { ppl_hood: 0x7a2430, ppl_hood_d: 0x5c1a24 }, acc: ['helmet_knight', 'shield'] },
  ev_influencer: { base: 'cust_5', tint: { ppl_denim: 0xe07ab0, ppl_denim_d: 0xc25e94, ppl_jeans_k: 0xf2f0ea, ppl_jeans_kd: 0xd8d5cc }, hide: BEANIE, acc: ['selfiestick', 'aviators'] },
  ev_neighbor: { base: 'cust_4', tint: { ppl_canvas: 0x9cc3e0, ppl_canvas_d: 0x7fa6c4, ppl_cargo: 0x9cc3e0, ppl_cargo_d: 0x7fa6c4, staff_boot_br: 0x5a3a7a }, acc: ['mug', 'glasses_round'] },
  ev_vip: { base: 'cust_3', tint: { ppl_suit: 0xf2efe6, ppl_suit_d: 0xd8d3c4, ppl_tie: 0xd9a93a, ppl_shirt_w: 0x1d1c1f }, acc: ['briefcase', 'chain_gold'] },
  ev_cop: { base: 'cust_4', tint: { ppl_canvas: 0x4d5560, ppl_canvas_d: 0x3d444d, staff_boot_br: 0xf6f6f2, staff_sole: 0xffffff }, acc: ['earpiece', 'radio', 'note', 'pricetag'] },
  ev_nervous: { base: 'cust_4', tint: { ppl_canvas: 0x4d5560, ppl_canvas_d: 0x3d444d }, acc: ['note', 'pricetag'] },
  ev_dealer: { base: 'cust_4', tint: { ppl_canvas: 0x2a2c30, ppl_canvas_d: 0x1f2024, ppl_cargo: 0x3b3f2c, ppl_cargo_d: 0x2e3122 }, acc: ['cap_back', 'bumbag'] },
  ev_rival: { base: 'cust_1', tint: { ppl_leather: 0x2a1d17, ppl_leather_d: 0x1c130f }, acc: ['fedora', 'cigar', 'chain_gold'] },
});

// ---------- Sonderkunden (Ereignis oddCustomer) ----------
// lines(e): Bestellung [{ key, n, m }] (m: Sonderregel, siehe matchLine) oder null (geht gerade nicht); mult: Preisfaktor, tip: Trinkgeld-Anteil
const PISTOLS = ['vexp9', 'duke45', 'hammer357', 'viper'];
export const ODD = {
  granny: { role: 'ev_granny', lines: e => e.u('a:a12') && [{ key: 'a:a12', n: 2 }], tip: .5 },
  prepper: { role: 'ev_prepper', lines: e => [{ key: 'a:a9', n: 2 }, { key: 'a:a12', n: 1 }, e.u('m:light') && { key: 'm:light', n: 1 }].filter(Boolean), tip: .25 },
  hero: { role: 'ev_hero', lines: e => { const ps = PISTOLS.filter(w => e.u('w:' + w)); return ps.length && [{ key: 'w:' + pick(e.r, ps), n: 2 }]; }, tip: .3 },
  collector: { role: 'ev_collector', lines: e => [{ key: 'w:vexp9', n: 1, m: 'oneMod' }], mult: 1.6 },
  yogi: { role: 'ev_yogi', lines: e => e.u('m:supp_p') && [{ key: 'm:supp_p', n: 1 }], tip: .2 },
  tourist: { role: 'ev_tourist', lines: e => [{ key: 'a:a9', n: 1, m: 'anyAmmo' }], tip: 1 },
  bureaucrat: { role: 'ev_bureaucrat', lines: e => [{ key: 'a:a9', n: 3 }], tip: .15 },
  knight: { role: 'ev_knight', lines: e => e.u('a:a45') && [{ key: 'a:a45', n: 2 }], tip: .3 },
  influencer: { role: 'ev_influencer', lines: e => e.u('m:laser_p') && [{ key: 'w:vexp9', n: 1, m: 'laser' }], mult: 1.5, rep: 4 },
  neighbor: { role: 'ev_neighbor', lines: e => (e.u('m:supp_p') || e.u('m:supp_r')) && [{ key: e.u('m:supp_p') ? 'm:supp_p' : 'm:supp_r', n: 1 }], back: true },
};
export const ODD_IDS = Object.keys(ODD);
const LINE_ICON = { oneMod: 'w:vexp9', laser: 'm:laser_p', anyAmmo: 'a:a9' };
function matchLine(l, it) {
  if (l.m === 'oneMod') return it.key.startsWith('w:') && it.mods.length === 1;
  if (l.m === 'laser') return it.key.startsWith('w:') && hasFx(it.mods, 'laser');   // Laser, Pistolenlaser oder Kombi
  if (l.m === 'anyAmmo') return it.key.startsWith('a:') && !it.mods.length;
  return it.key === l.key && !it.mods.length;
}

export class RandomEvents {
  constructor() { this.name = 'randomEvents'; this.defs = new Map(); this.live = {}; this.V = {}; this.seen = null; this.ext = {}; }
  init(app) {
    this.app = app; app.randomEvents = this;
    app.events_ = { force: (id, o) => this.force(id, o), list: () => [...this.defs.keys()], state: () => this.state(), dry: (a, b, f) => this.dryRun(a, b, f) };
    // vorn einreihen (vor shop.js), aber hinter coop.js: Gast-Aktionen gehen weiter an den Host
    app.hooks.unshift({ owner: 'events', use: ia => this._use(ia), key: (code, ia) => code === 'KeyF' && this._refuse(ia), secondary: ia => this._secondary(ia), prompt: (ia, P) => this._prompt(ia, P) });
    this._sounds(); this._hudDom();
    for (const d of BUILTIN(this)) this.register(d);
  }
  // ---------- Planer ----------
  register(def) {
    if (!def?.id || typeof def.id !== 'string') throw new Error('randomEvents.register: id fehlt');
    this.defs.set(def.id, { weight: 1, cooldown: 300, ...def }); return this;
  }
  get E() {
    const S = this.app.eco.S;
    const E = S.evs || (S.evs = {});
    if (!E.cd) Object.assign(E, { slot: -1, gap: 0, cd: {}, cnt: {}, n: 0, cur: null, say: null, log: [] });
    E.fake ||= []; E.hot ||= []; E.rival ||= { sab: [], tires: null, graf: null, truce: 0 }; E.rival.sab ||= [];
    return E;
  }
  _seed() { return (this.app.eco.S.seed ?? 1) | 0; }
  tut() { const S = this.app.eco.S; return S.tut != null && S.tut < TUT_STEPS.length; }
  raid() { const S = this.app.eco.S; return !!(this.app.police?.R || (S.raid && !S.raid.done)); }
  blocked() { return !this.app.eco || this.app.coop?.guest || this.tut() || this.raid(); }
  _ctx(t = null, F = null) {
    const app = this.app, eco = app.eco, S = eco.S, now = t ?? S.time, h = hourAt(now);
    return { app, eco, S, E: this.E, t: now, hour: h, night: h >= 21 || h < 4, dry: !!F,
      level: F?.level ?? eco.level(), rep: F?.rep ?? (eco.streetRep?.() ?? 0), heat: F?.heat ?? (eco.heat?.() ?? 0),
      shop: F ? !!F.shop : !!(eco.has('shop') && app.shop), lab: F ? !!F.lab : eco.has('z_lab'), raid: F ? false : this.raid(),
      queue: F ? 0 : (app.shop?.customers?.filter(c => c.st !== 'leave').length || 0), truce: this.E.rival.truce || 0,
      has: id => F ? (F.has || []).includes(id) : eco.has(id), u: key => F ? true : eco.unlocked(key),
      rng: (...k) => hash(this._seed(), Math.floor(now * 10), ...k), say: (who, k, v) => this.say(who, k, v), done: r => this.finish(r) };
  }
  // Wurf für Zeitschlitz slot: Chance, dann gewichtete Wahl unter den erlaubten Ereignissen (ohne Abklingzeit, when() wahr)
  _roll(slot, ctx, cd) {
    const seed = this._seed(); if (hash(seed, slot, 1) >= CHANCE) return null;
    const ok = [...this.defs.values()].filter(d => (cd[d.id] || 0) <= ctx.t && d.weight > 0 && (() => { try { return d.when ? !!d.when(ctx) : true; } catch (e) { return false; } })());
    if (!ok.length) return null;
    const tot = ok.reduce((s, d) => s + d.weight, 0); let r = hash(seed, slot, 2) * tot;
    for (const d of ok) { r -= d.weight; if (r < 0) return d; }
    return ok[ok.length - 1];
  }
  start(def, o = {}) {
    const E = this.E, now = this.app.eco.S.time;
    E.cur = { id: def.id, t0: now };
    let ok; try { ok = def.start?.(this._ctx(), o); } catch (e) { console.error('[events start ' + def.id + ']', e); ok = false; }
    if (ok === false) { E.cur = null; E.cd[def.id] = now + 30; return false; }
    E.cnt[def.id] = (E.cnt[def.id] || 0) + 1; E.n = (E.n || 0) + 1;
    this.app.events?.('randomEvent', { id: def.id, phase: 'start' });
    return true;
  }
  finish(r = 'done') {
    const E = this.E, cur = E.cur; if (!cur) return;
    const def = this.defs.get(cur.id), now = this.app.eco.S.time;
    try { def?.end?.(this._ctx(), r); } catch (e) { console.error('[events end ' + cur.id + ']', e); }
    const c = this.live.c; if (c && c.st !== 'leave' && this.app.shop?.customers.includes(c)) { c.onLeave = null; this.app.shop._leave(c, 'busted'); }
    this.live = {}; E.cur = null; E.cd[cur.id] = now + (def?.cooldown ?? 300); E.gap = now + GAP;
    E.log.push({ id: cur.id, t: Math.round(cur.t0), r: String(r) }); if (E.log.length > 30) E.log.shift();
    this.app.events?.('randomEvent', { id: cur.id, phase: 'end', r });
  }
  force(id, o = {}) {
    if (this.app.coop?.guest) return { ok: false, err: 'guest' };
    const d = this.defs.get(id); if (!d) return { ok: false, err: 'unknown' };
    if (this.E.cur) this.finish('forced');
    return this.start(d, o) ? { ok: true, id } : { ok: false, err: 'start' };
  }
  // Häufigkeit ohne Spielen: Schlitze von t0 bis t1 würfeln, Ereignis dauert def.dur (Standard 120 s), danach Abklingzeit + Pause
  dryRun(t0, t1, F = { shop: true, level: 5, heat: 30, lab: true }) {
    const cd = {}, by = {}; let n = 0, busy = -1e9;
    for (let slot = Math.ceil(t0 / SLOT); slot * SLOT < t1; slot++) {
      const t = slot * SLOT; if (t < busy) continue;
      const d = this._roll(slot, this._ctx(t, F), cd); if (!d) continue;
      n++; by[d.id] = (by[d.id] || 0) + 1; const dur = d.dur ?? 120; cd[d.id] = t + dur + d.cooldown; busy = t + dur + GAP;
    }
    return { n, by, days: (t1 - t0) / DAY.period };
  }
  say(who, k, v = {}) { this.E.say = { who, k, v, at: this.app.eco.S.time }; }
  isHot(it) { const E = this.app.eco?.S.evs; if (!E?.hot?.length || !it) return false; const now = this.app.eco.S.time; return E.hot.some(h => h.id === it.id && h.until > now); }
  figs() { return this.live.dealer ? [this.live.dealer] : []; }
  state() {
    const E = this.E, c = this.live.c;
    return { cur: E.cur ? JSON.parse(JSON.stringify(E.cur)) : null, cd: { ...E.cd }, cnt: { ...E.cnt }, n: E.n, fake: E.fake.length, hot: E.hot.length, rival: JSON.parse(JSON.stringify(E.rival)),
      say: E.say?.k || null, cust: c ? { st: c.st, role: c.w.role, mood: c.mood } : null, dealer: !!this.live.dealer, van: !!this.V.van, blocked: this.blocked() };
  }

  // ---------- pro Schritt (nur Host) ----------
  update(dt) {
    const app = this.app, eco = app.eco; if (!eco || app.coop?.guest) return;
    const E = this.E, now = eco.S.time;
    this._background(E, now, dt);
    if (E.cur) {
      const def = this.defs.get(E.cur.id);
      if (!def) { E.cur = null; return; }
      let r; try { r = def.update?.(dt, this._ctx()); } catch (e) { console.error('[events ' + E.cur.id + ']', e); r = 'error'; }
      if (r) this.finish(r);
      return;
    }
    if (this.blocked()) return;
    const slot = Math.floor(now / SLOT); if (slot === E.slot) return; E.slot = slot;
    if (now < (E.gap || 0)) return;
    const d = this._roll(slot, this._ctx(), E.cd); if (d) this.start(d);
  }
  // Nachwirkungen: Blüten fliegen auf, Sabotage, Graffiti kostet Ruf, heiße Ware kühlt ab
  _background(E, now) {
    const app = this.app, eco = app.eco, t = app.t;
    for (const f of [...E.fake]) if (f.at <= now) {
      E.fake.splice(E.fake.indexOf(f), 1); eco._charge(f.n, 'event:counterfeit');
      app.ui?.toast(t('ev.t.fakeLoss', { money: '$' + Math.round(f.n).toLocaleString() }), 'bad'); app.audio?.play('deny');
    }
    E.hot = E.hot.filter(h => h.until > now && app.items.map.has(h.id));
    const R = E.rival;
    for (const s of [...R.sab]) if (s.at <= now) {
      R.sab.splice(R.sab.indexOf(s), 1);
      if (s.kind === 'graffiti') { R.graf = { k: 1, at: now, drift: now, v: Math.floor(hash(this._seed(), now) * 3) }; app.ui?.toast(t('ev.t.graffiti'), 'bad'); app.audio?.play('ev_spray'); }
      else { R.tires = { at: now }; app.ui?.toast(t('ev.t.tires'), 'bad'); }
    }
    if (R.tires) {
      const T = eco.S.trucks.find(x => x.status === 'out' && x.t0 >= R.tires.at - 1 && !x.ev);
      if (T) { T.ev = { kind: 'sabotage', at: Math.max(now + 2, T.t0 + T.dur / 2), done: false }; T.delay = (T.delay || 0) + 45; R.tires = null; }
      else if (now - R.tires.at > DAY.period) R.tires = null;
    }
    if (R.graf && now - R.graf.drift >= 60) { R.graf.drift = now; eco._rep(-.5); }
  }

  // ---------- Sonderkunde am Laden ----------
  _cust(o) {
    const sh = this.app.shop; if (!sh) return null;
    const lines = o.lines || [];
    const c = sh.spawn({ want: lines[0]?.key || 'a:a9', qty: lines.reduce((s, l) => s + l.n, 0) || 1, role: o.role, ev: o.ev, force: true, front: !!o.front, noClerk: true, noPat: !!o.noPat, patience: o.patience || 150, maxF: 9 });
    if (!c) return null;
    c.lines = lines; c.who = o.who; c.bub = cc => this._bub(cc); c.onLeave = (cc, mood) => this.defs.get(cc.ev)?.left?.(cc, mood, this._ctx());
    this.live.c = c; return c;
  }
  _bub(c) {
    if (c.st === 'leave') return c.mood === 'happy' ? { text: '✓' } : { text: c.mood === 'busted' ? '…' : '✗', mood: 'angry' };
    const E = this.E, L = c.lines?.find(l => l.got < l.n), cur = E.cur, now = this.app.eco.S.time;
    if (cur?.phase === 'offer') return { text: '?', mood: '' };
    const bar = cur?.dl ? clamp((cur.dl - now) / Math.max(1, cur.dl - cur.t0), 0, 1) : c.noPat ? null : c.pat / c.pat0;
    if (!L) return { text: '…' };
    const key = L.m ? LINE_ICON[L.m] : L.key;
    return { icon: this.app.icons?.canvas(key), iconKey: key + (L.m || ''), text: (L.n - L.got) + '×' + (L.m ? '*' : ''), bar };
  }
  linesText(lines) {
    const t = this.app.t;
    return (lines || []).filter(l => l.got < l.n).map(l => (l.n - l.got) + '× ' + (l.m ? t('ev.line.' + l.m) : itemName(t, { key: l.key, mods: [] }))).join(', ') || '—';
  }
  _val(it) {
    const eco = this.app.eco, k = kindOf(it.key);
    if (!it.mods.length && eco.shopSellable?.(it.key)) return eco.shopPrice(it.key);
    return k.t === 'd' ? (k.sell || 0) : valueOf(it.key, it.mods);
  }
  // Ware aus der aktiven Hand an Sonderkunde c (passend zu offenen Posten); null = nichts Passendes
  _deliver(c, ia) {
    const app = this.app; let n = 0, val = 0; const keys = [];
    for (const it of [...ia.hand]) {
      const L = c.lines.find(l => l.got < l.n && matchLine(l, it)); if (!L) continue;
      L.got++; n++; val += this._val(it); keys.push(it.key);
      if (ia.hand.includes(it)) ia._fromHand(it); app.items.remove(it);
    }
    if (!n) { app.ui?.toast(app.t('ev.t.wrong', { what: this.linesText(c.lines) }), 'bad'); app.audio?.play('deny'); return null; }
    c.got += n; app.audio?.play('till'); app.shop?._moneyFx?.(c);
    return { n, val, keys, done: c.lines.every(l => l.got >= l.n) };
  }
  _xp(n) {
    const app = this.app, e = app.eco, l0 = e.level(); e.S.xp += n;
    for (let l = l0 + 1; l <= e.level(); l++) { app.ui?.toast(app.t('toast.level', { n: l }), 'level'); app.audio?.play('level'); app.events?.('levelUp', { type: 'levelUp', level: l }); }
  }
  _leave(c, mood) { const sh = this.app.shop; if (c && sh?.customers.includes(c) && c.st !== 'leave') { if (mood !== 'happy') c.w.act = { kind: 'wave', t: 0, dur: 1 }; sh._leave(c, mood); } }
  cust() { const c = this.live.c; return c && this.app.shop?.customers.includes(c) ? c : null; }

  // ---------- Zielen ----------
  _ray(ia, c, r) {   // Abstand Strahl → Kugel (c, r) oder null
    const o = ia.origin, d = ia.dir; if (!o || !d) return null;
    _v.copy(c).sub(o); const tt = _v.dot(d); if (tt < 0) return null;
    const d2 = _v.lengthSq() - tt * tt; return d2 <= r * r ? tt : null;
  }
  _target(ia) {
    const app = this.app, E = app.eco?.S.evs, cur = E?.cur; if (!E) return null;
    let best = null; const take = (o, dist, max = 3.2) => { if (dist != null && dist < max && (!best || dist < best.dist)) best = { ...o, dist }; };
    const c = app.shop?._aimC?.(ia); if (c && c === this.cust() && c.st !== 'leave' && cur?.id === c.ev) take({ type: 'cust', c }, ia.origin.distanceTo(c.w.pos) - .3, 4.5);
    const L = this.V.lamp; if (L?.obj.visible) { take({ type: 'lamp' }, this._ray(ia, L.center, .17)); if (this.V.cash?.obj.visible) take({ type: 'lamp' }, this._ray(ia, this.V.cash.obj.position, .12)); }
    const V = this.V.van; if (V && cur?.id === 'blackMarket' && this.V.vanPh === 'park') {
      cur.goods?.forEach((g, i) => { if (!g.sold && V.goods[i]) take({ type: 'good', i }, this._ray(ia, V.goods[i].getWorldPosition(_v2).clone().add(_v.set(0, .06, 0)), .24), 3.4); });
      const dl = this.live.dealer; if (dl) take({ type: 'dealer' }, this._ray(ia, dl.pos.clone().setY(1.2), .45), 4);
    }
    const G = this.V.graf; if (G?.mesh.visible) {
      const n = G.n, den = ia.dir.dot(n);
      if (den < -.1) { const tt = _v.copy(G.mesh.position).sub(ia.origin).dot(n) / den; if (tt > 0) { const p = ia.origin.clone().addScaledVector(ia.dir, tt); _v.copy(p).sub(G.mesh.position); if (Math.abs(_v.dot(G.side)) < .78 && Math.abs(_v.y) < .42) take({ type: 'graf' }, tt, 3); } }
    }
    if (best && ia.target && ia.target.toi < best.dist - .35 && ia.target.owner?.type !== 'wall' && best.type !== 'cust') return null;
    return best;
  }
  _use(ia) {
    const tg = this._target(ia); if (!tg) return false;
    const app = this.app, E = this.E, cur = E.cur;
    if (tg.type === 'lamp') { const d = cur && this.defs.get(cur.id); if (d?.check) return d.check(ia, this._ctx()), true; app.ui?.toast(app.t('ev.t.lampIdle'), ''); return true; }
    if (tg.type === 'good' || tg.type === 'dealer') return this.defs.get('blackMarket').buy(ia, tg, this._ctx()), true;
    if (tg.type === 'graf') { this._scrub(); return true; }
    if (tg.type === 'cust') { const d = this.defs.get(tg.c.ev); if (d?.accept) { d.accept(tg.c, ia, this._ctx()); return true; } return false; }
    return false;
  }
  _refuse(ia) {
    const tg = this._target(ia); if (!tg) return false;
    if (tg.type === 'cust') { const d = this.defs.get(tg.c.ev); if (!d) return false; if (tg.c.st !== 'window' && tg.c.st !== 'queue') return false; if (d.refuse) d.refuse(tg.c, ia, this._ctx()); else this._sendAway(tg.c, this._ctx()); return true; }
    if (tg.type === 'dealer') { this.defs.get('blackMarket').shoo(this._ctx()); return true; }
    return false;
  }
  _sendAway(c, ctx) { ctx.say(c.who, 'away'); this._leave(c, 'angry'); }
  _secondary(ia) {
    const c = this.app.shop?._aimC?.(ia); if (!c || c !== this.cust() || c.st === 'leave' || this.E.cur?.id !== c.ev || ia.carry) return false;
    const app = this.app, d = this.defs.get(c.ev);
    if (c.st !== 'window') { app.ui?.toast(app.t('shop.toast.wait'), ''); return true; }
    if (!ia.hand.length) return true;
    if (d.sell) d.sell(c, ia, this._ctx()); return true;
  }
  _prompt(ia, P) {
    const tg = this._target(ia); if (!tg) return false;
    const app = this.app, t = app.t, E = this.E, cur = E.cur, now = app.eco.S.time;
    if (tg.type === 'lamp') {
      P.title = t('ev.p.lamp'); const fk = cur?.id === 'fakeMoney' && cur.win;
      P.sub = fk ? (cur.chk ? t(cur.fake ? 'ev.p.lampFake' : 'ev.p.lampReal') : t('ev.p.lampReady')) : t('ev.p.lampIdle');
      if (fk && !cur.chk) P.keys.push(['E', t('ev.k.check')]); return true;
    }
    if (tg.type === 'good') { const g = cur.goods[tg.i]; P.title = itemName(t, { key: g.key, mods: [] }); P.sub = t('ev.p.good', { money: '$' + g.p.toLocaleString(), worth: '$' + Math.round(valueOf(g.key)).toLocaleString() }); P.keys.push(['E', t('ev.k.buy')]); return true; }
    if (tg.type === 'dealer') { P.title = t('ev.who.dealer'); P.sub = t('ev.p.dealer'); P.keys.push(['F', t('ev.k.shoo')]); return true; }
    if (tg.type === 'graf') { P.title = t('ev.p.graf'); P.sub = t('ev.p.grafSub', { n: Math.round((1 - (E.rival.graf?.k ?? 1)) * 100) }); P.keys.push(['E', t('ev.k.scrub')]); return true; }
    const c = tg.c, d = this.defs.get(c.ev);
    P.title = t('ev.who.' + (c.who || 'odd'));
    P.sub = d.sub ? d.sub(c, this._ctx()) : this.linesText(c.lines);
    if (cur?.dl) P.sub += ' · ' + clock(cur.dl - now);
    if (c.st === 'window' && cur?.phase === 'offer') { P.keys.push(['E', t('ev.k.accept')]); P.keys.push(['F', t('ev.k.refuse')]); return true; }
    if (c.st === 'window' && ia.hand.length) P.keys.push(['RMB', c.lines?.some(l => l.got < l.n && ia.hand.some(it => matchLine(l, it))) ? t('ev.k.give') : t('shop.key.wrong')]);
    if (c.st === 'window' && cur?.id === 'fakeMoney' && !cur.chk) P.keys.push(['E', t('ev.k.check')]);
    if (c.st === 'window' || c.st === 'queue') P.keys.push(['F', t(d.refuseKey || 'ev.k.away')]);
    return true;
  }
  _scrub() {
    const app = this.app, R = this.E.rival; if (!R.graf) return;
    R.graf.k = Math.max(0, R.graf.k - .25); app.audio?.play('ev_scrub');
    if (R.graf.k <= .001) { R.graf = null; app.eco._rep(1); app.ui?.toast(app.t('ev.t.clean'), 'good'); }
  }

  // ---------- Bilder (Host und Gast) ----------
  frame(dt) {
    const app = this.app, eco = app.eco; if (!eco) return;
    const E = this.E, now = eco.S.time;
    if ((E.cur?.id || null) !== this.seen) { this.seen = E.cur?.id || null; if (this.seen) app.firstTime?.('ev.' + this.seen); }
    this._lampFrame(E, now); this._vanFrame(E, now, dt); this._grafFrame(E, now); this._hud(E, now);
    // Zivilfahnder: Funkgerät knistert, wenn man nah dran ist
    const c = this.live.c, cur = E.cur;
    if (c && cur?.id === 'undercover' && cur.cop && (c.st === 'queue' || c.st === 'window')) {
      const k = Math.floor((now - cur.t0) / 7); if (k !== this.crackle) { this.crackle = k; const d = app.player.pos.distanceTo(c.w.pos); if (d < 6) { app.audio?.play('ev_radio', { vol: 1 - d / 7 }); if (k % 2 === 0) this.say('radio', 'radio'); } }
    }
  }
  _shopPose() {
    const W = this.app.world?.spots, ws = W?.spot_shop_window, cs = W?.spot_shop_counter; if (!ws || !cs) return null;
    const d = ws.p.clone().sub(cs.p).setY(0).normalize(), e = new THREE.Vector3(d.z, 0, -d.x);
    return { ws: ws.p, cs: cs.p, d, e };
  }
  _lampFrame(E, now) {
    const app = this.app, on = app.eco.has('shop') && (app.shop?.grp?.visible ?? false);
    if (!this.V.lamp) {
      if (!on || !A.has('p_uvlamp')) return;
      const P = this._shopPose(); if (!P) return;
      const g = A.staticGroup('p_uvlamp'), mats = {};
      g.traverse(o => { if (o.isMesh && /^ev_(uv_tube|led)$/.test(o.material.name)) { o.material = o.material.clone(); mats[o.material.name] = o.material; } });
      g.position.copy(P.cs).addScaledVector(P.d, .66).addScaledVector(P.e, -.25).setY(1.012); g.rotation.y = Math.atan2(-P.d.x, -P.d.z);
      const glow = new THREE.Mesh(new THREE.PlaneGeometry(.22, .14), new THREE.MeshBasicMaterial({ color: 0x8a4bff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
      glow.rotation.x = -Math.PI / 2; glow.position.set(0, .04, 0); g.add(glow);
      app.scene.add(g); g.updateMatrixWorld(true);
      const mk = A.marks(A.tpl('p_uvlamp')); const note = mk.m_note ? g.localToWorld(mk.m_note.p.clone()) : g.position.clone().setY(1.05);
      note.addScaledVector(P.d, -.035);   // Scheine ragen vorn etwas heraus: Streifen sichtbar
      this.V.lamp = { obj: g, mats, glow, note, front: P.d.clone().negate(), center: g.localToWorld(new THREE.Vector3(0, .1, 0)), tray: P.ws.clone().addScaledVector(P.d, -.92).setY(1.075), yaw: g.rotation.y };
      const cg = A.staticGroup('ev_cash'); let strip = null;
      cg.traverse(o => { if (o.isMesh && o.material.name === 'ev_uv_strip') { o.material = o.material.clone(); o.material.color.setHex(0xa9c89a); o.material.emissive = new THREE.Color(0x7bffb0); o.material.emissiveIntensity = 0; strip = o; } });
      cg.visible = false; app.scene.add(cg); this.V.cash = { obj: cg, strip };
    }
    const L = this.V.lamp, C = this.V.cash, cur = E.cur;
    L.obj.visible = on;
    const fk = on && cur?.id === 'fakeMoney' && cur.win;
    const lit = fk && cur.chk && now - cur.chk < 8, k = lit ? clamp((now - cur.chk) / .4, 0, 1) : 0;
    if (L.mats.ev_uv_tube) L.mats.ev_uv_tube.emissiveIntensity = lit ? 3.5 * k : .08;
    if (L.mats.ev_led) { L.mats.ev_led.emissive.setHex(fk && cur.chk ? (cur.fake ? 0xff2a1a : 0x3be06a) : 0x3be06a); L.mats.ev_led.emissiveIntensity = fk && cur.chk && Math.floor(now * 4) % 2 ? 3 : 1; }
    L.glow.material.opacity = .8 * k;
    C.obj.visible = fk;
    if (fk) {
      const u = cur.chk ? clamp((now - cur.chk) / .45, 0, 1) : 0, s = u * u * (3 - 2 * u);
      C.obj.position.copy(L.tray).lerp(L.note, s); C.obj.position.y += Math.sin(s * Math.PI) * .08; C.obj.rotation.set(0, L.yaw + (1 - s) * .5, 0);
      if (C.strip) { C.strip.visible = !cur.fake; C.strip.material.emissiveIntensity = lit ? 6 * k : 0; }
    }
  }
  // Lieferwagen: Weg = reine Funktion der Zeit (Ankunft, Parken mit offenen Türen, Rückwärts raus, weg)
  _vanPlan() {
    if (this.plan) return this.plan;
    const W = this.app.world.spots, g = W.spot_gate?.p || new THREE.Vector3(41.6, 0, -3.75), V3 = (x, z) => new THREE.Vector3(x, 0, z);
    const park = V3(g.x - 7, g.z - 6.4);
    const P = pts => { const c = new THREE.CatmullRomCurve3(pts, false, 'centripetal', .5), n = Math.max(8, Math.round(c.getLength() * 3)), s = c.getSpacedPoints(n); const len = [0]; for (let i = 1; i < s.length; i++) len.push(len[i - 1] + s[i].distanceTo(s[i - 1])); return { s, len, L: len[len.length - 1] }; };
    const a = P([V3(STREET_X, -70), V3(STREET_X, g.z - 9), V3(g.x + 2.2, g.z - .6), V3(g.x - 1.5, g.z), V3(g.x - 4.6, g.z - .5), V3(park.x, g.z - 3.2), park]);
    const r = P([park, V3(park.x - .3, park.z + 2.6), V3(park.x - 2.2, g.z - 1)]);
    const f = P([V3(park.x - 2.2, g.z - 1), V3(park.x + .6, g.z + .2), V3(g.x - 1.5, g.z + .3), V3(g.x + 2.2, g.z + .7), V3(STREET_X + 1.8, g.z + 7), V3(STREET_X + 1.8, 70)]);
    return (this.plan = { park, a, r, f, Ta: a.L / 5.5 + 1.5, Tr: r.L / 1.4 + 1, Tf: f.L / 5.5 + 1.5 });
  }
  _at(P, s) {
    s = clamp(s, 0, P.L); let i = 1; while (i < P.len.length - 1 && P.len[i] < s) i++;
    const a = P.s[i - 1], b = P.s[i], k = (s - P.len[i - 1]) / Math.max(1e-6, P.len[i] - P.len[i - 1]);
    return { p: a.clone().lerp(b, k), d: b.clone().sub(a).normalize() };
  }
  vanPose(cur, now) {
    const pl = this._vanPlan(), t = now - cur.t0, yawOf = d => Math.atan2(-d.z, d.x);
    if (t < pl.Ta) { const u = t / pl.Ta, s = pl.a.L * (1 - (1 - u) * (1 - u)), x = this._at(pl.a, s); return { ph: 'arrive', p: x.p, yaw: yawOf(x.d), dist: s, door: 0 }; }
    const end = this._at(pl.a, pl.a.L), parkYaw = yawOf(end.d), L = cur.leaveAt;
    if (L == null || now < L) return { ph: 'park', p: end.p, yaw: parkYaw, dist: pl.a.L, door: clamp((t - pl.Ta - .5) / 1.6, 0, 1) };
    const tl = now - L;
    if (tl < 1.3) return { ph: 'close', p: end.p, yaw: parkYaw, dist: pl.a.L, door: 1 - clamp(tl / 1.2, 0, 1) };
    if (tl < 1.3 + pl.Tr) { const u = (tl - 1.3) / pl.Tr, s = pl.r.L * u * u * (3 - 2 * u), x = this._at(pl.r, s); return { ph: 'leave', p: x.p, yaw: yawOf(x.d.clone().negate()), dist: pl.a.L - s, door: 0 }; }
    const u = Math.min(1, (tl - 1.3 - pl.Tr) / pl.Tf), s = pl.f.L * u * u, x = this._at(pl.f, s);
    const rEnd = this._at(pl.r, pl.r.L), y0 = yawOf(rEnd.d.clone().negate()), y1 = yawOf(x.d), bl = clamp(s / 2.2, 0, 1);
    let dy = y1 - y0; while (dy > Math.PI) dy -= 2 * Math.PI; while (dy < -Math.PI) dy += 2 * Math.PI;
    return { ph: u >= 1 ? 'gone' : 'leave', p: x.p, yaw: y0 + dy * bl, dist: pl.a.L - pl.r.L + s, door: 0 };
  }
  _vanFrame(E, now) {
    const app = this.app, cur = E.cur?.id === 'blackMarket' ? E.cur : null;
    if (!cur || !A.has('ev_van')) { if (this.V.van) this._dropVan(); this.V.vanPh = null; return; }
    if (!this.V.van) {
      const V = makeVehicle(app, 'ev_van'), mk = A.marks(A.tpl('ev_van')); V.goods = [];
      (cur.goods || []).forEach((g, i) => {
        const m = mk['m_goods_' + i]; if (!m) return;
        const grp = A.kindMesh(A.kind(g.key, [])); grp.position.copy(m.p).add(_v.set(0, .005, 0)); grp.rotation.set(0, (i % 2 ? .12 : -.08), 0); V.obj.add(grp); V.goods[i] = grp;
      });
      V.mk = mk; V.boxes = A.colBoxes(A.tpl('ev_van'), A.tpl('ev_van')); app.scene.add(V.obj); this.V.van = V;
    }
    const V = this.V.van, nowV = app.cars?.pathTime ? app.cars.pathTime('evvan', now, x => { const Q = this.vanPose(cur, x); return { x: Q.p.x, z: Q.p.z, ry: Q.yaw }; }, { obj: V.obj }) : now;   // Luxusauto im Weg → bremst/wartet
    const P = this.vanPose(cur, nowV);
    V.obj.position.copy(P.p); V.obj.rotation.set(0, P.yaw, 0); V.obj.updateMatrixWorld(true);
    for (const w of V.wheels) w.quaternion.copy(w.userData.rest).multiply(_q.setFromAxisAngle(ZAX, -P.dist / .36));
    for (const [n, s] of [['door_l', -1.75], ['door_r', 1.75]]) { const d = V.parts[n]; if (d) d.quaternion.copy(d.userData.rest).multiply(_q.setFromAxisAngle(UP, s * P.door * P.door * (3 - 2 * P.door))); }
    (cur.goods || []).forEach((g, i) => { if (V.goods[i]) V.goods[i].visible = !g.sold; });
    this.V.vanPh = P.ph === 'park' && P.door > .6 ? 'park' : P.ph;
    const parked = P.ph === 'park' || P.ph === 'close';
    if (parked && !V.cols) V.cols = app.phys.addStatic(V.boxes, V.obj, { type: 'wall' });
    if (!parked && V.cols) { app.phys.removeColliders(V.cols); V.cols = null; }
  }
  _dropVan() { const V = this.V.van; if (!V) return; if (V.cols) this.app.phys.removeColliders(V.cols); V.obj.parent?.remove(V.obj); this.V.van = null; }
  vanWorld(name) { const V = this.V.van, m = V?.mk?.[name]; return m ? V.obj.localToWorld(m.p.clone()) : null; }
  _grafFrame(E, now) {
    const G0 = E.rival?.graf, on = !!G0 && this.app.eco.has('shop');
    if (!this.V.graf) {
      if (!on) return; const P = this._shopPose(); if (!P) return;
      const cv = document.createElement('canvas'); cv.width = 512; cv.height = 256; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
      const mesh = new THREE.Mesh(new THREE.PlaneGeometry(1.5, .75), new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: .8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
      mesh.position.copy(P.ws).addScaledVector(P.d, -.605).addScaledVector(P.e, -2.0).setY(2.12);   // Ladenwand links vom Fenster, über den Plakaten mesh.lookAt(mesh.position.clone().add(P.d)); mesh.renderOrder = 2;
      this.app.scene.add(mesh);
      const bucket = A.has('ev_bucket') ? A.staticGroup('ev_bucket') : null; if (bucket) { bucket.position.copy(mesh.position).addScaledVector(P.d, .45).addScaledVector(P.e, -.55).setY(0); bucket.rotation.y = .6; bucket.visible = false; this.app.scene.add(bucket); }
      this.V.graf = { mesh, cv, tex, n: P.d.clone(), side: P.e.clone(), drawn: null, bucket };
    }
    const G = this.V.graf; G.mesh.visible = on;
    if (G.bucket) G.bucket.visible = on && G0.k < 1;
    if (!on) return;
    const key = G0.v + '|' + this.app.getLang?.(); if (G.drawn !== key) { G.drawn = key; this._drawGraf(G, G0.v); }
    G.mesh.material.opacity = .25 + .75 * G0.k;
  }
  _drawGraf(G, v) {
    const g = G.cv.getContext('2d'), t = this.app.t, txt = t('ev.graffiti.' + (v % 3)); g.clearRect(0, 0, 512, 256);
    const cols = [['#ff3fa4', '#2de2ff'], ['#7cff3f', '#ff7a1a'], ['#ffd21f', '#8a4bff']][v % 3];
    g.save(); g.translate(256, 120); g.rotate(-.08); g.textAlign = 'center'; g.textBaseline = 'middle';
    let px = 120; do { g.font = `900 ${px}px "Black Ops One", Impact, sans-serif`; px -= 4; } while (g.measureText(txt).width > 470 && px > 30);
    g.lineJoin = 'round'; g.lineWidth = 22; g.strokeStyle = '#111'; g.strokeText(txt, 0, 0); g.lineWidth = 10; g.strokeStyle = cols[1]; g.strokeText(txt, 0, 0); g.fillStyle = cols[0]; g.fillText(txt, 0, 0);
    g.restore(); g.fillStyle = cols[0];
    for (let i = 0; i < 9; i++) { const x = 70 + i * 45 + (i * 37 % 13), h = 18 + (i * 53 % 40); g.fillRect(x, 150, 5, h); g.beginPath(); g.arc(x + 2.5, 150 + h, 4, 0, 7); g.fill(); }
    g.font = '700 30px "Black Ops One", Impact, sans-serif'; g.fillStyle = '#fff'; g.fillText('♛', 440, 60);
    G.tex.needsUpdate = true;
  }
  // Anzeigen: Countdown oben, Untertitel unten
  _hudDom() {
    if (typeof document === 'undefined' || document.getElementById('evhud')) return;
    const st = document.createElement('style'); st.textContent = `#evhud{position:fixed;inset:0;pointer-events:none;z-index:40;font-family:"Barlow Condensed","Arial Narrow",sans-serif}
#evhud .ev-clock{position:absolute;top:16px;left:50%;transform:translateX(-50%);display:none;align-items:center;gap:12px;padding:8px 18px;background:rgba(14,15,18,.82);border:2px solid #d9a93a;border-radius:10px;color:#f4ecd8;box-shadow:0 6px 20px rgba(0,0,0,.4)}
#evhud .ev-clock b{font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:#d9a93a}#evhud .ev-clock span{font-size:30px;font-weight:700;font-variant-numeric:tabular-nums}
#evhud .ev-clock.low{border-color:#e0452f;animation:evp .5s infinite alternate}#evhud .ev-clock.low span{color:#ff6a50}#evhud .ev-clock.late b,#evhud .ev-clock.late span{color:#ff6a50}
@keyframes evp{to{box-shadow:0 0 22px rgba(224,69,47,.7)}}
#evhud .ev-say{position:absolute;bottom:128px;left:50%;transform:translateX(-50%);max-width:min(760px,80vw);display:none;padding:9px 18px 10px;background:rgba(10,11,13,.78);border-radius:8px;color:#f6f1e4;font-size:23px;line-height:1.25;text-align:center;text-shadow:0 1px 2px #000}
#evhud .ev-say em{display:block;font-style:normal;font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:#d9a93a;margin-bottom:2px}`;
    document.head.appendChild(st);
    const d = document.createElement('div'); d.id = 'evhud'; d.innerHTML = '<div class="ev-clock"><b></b><span></span></div><div class="ev-say"><em></em><span></span></div>';
    document.body.appendChild(d); this.hud = { root: d, clock: d.querySelector('.ev-clock'), cb: d.querySelector('.ev-clock b'), cs: d.querySelector('.ev-clock span'), say: d.querySelector('.ev-say'), sw: d.querySelector('.ev-say em'), st: d.querySelector('.ev-say span') };
  }
  _hud(E, now) {
    const H = this.hud; if (!H) return;
    const app = this.app, t = app.t, vis = app.ui?.mode !== 'menu'; H.root.style.display = vis ? '' : 'none'; if (!vis) return;
    const cur = E.cur, dl = cur?.dl;
    if (dl) {
      const left = dl - now, txt = t('ev.hud.' + (cur.id === 'vip' ? 'vip' : 'rival')) + (left < 0 ? ' · ' + t('ev.hud.late') : '');
      if (H.cbT !== txt) { H.cbT = txt; H.cb.textContent = txt; }
      const s = left < 0 ? '+' + clock(-left) : clock(left); if (H.csT !== s) { H.csT = s; H.cs.textContent = s; }
      H.clock.style.display = 'flex'; H.clock.classList.toggle('low', left >= 0 && left < 30); H.clock.classList.toggle('late', left < 0);
      const sec = Math.ceil(left); if (left > 0 && left < 10 && sec !== this.tick) { this.tick = sec; app.audio?.play('ev_tick'); }
    } else H.clock.style.display = 'none';
    const S = E.say;
    if (S && now - S.at < SAY_T && now >= S.at) {
      const v = { ...S.v }; if (v.item) v.name = itemName(t, { key: v.item, mods: [] }); if (v.lines) v.list = v.lines;
      const k = S.k + '|' + S.at + '|' + app.getLang?.();
      if (H.sayK !== k) { H.sayK = k; H.sw.textContent = t('ev.who.' + S.who); H.st.textContent = t('ev.say.' + S.k, v); }
      H.say.style.display = 'block';
    } else H.say.style.display = 'none';
  }
  _sounds() {
    const au = this.app.audio; if (!au) return;
    Object.assign(au, {
      s_ev_radio(t, o) { const b = this._bus(.3 * (o?.vol ?? 1), .05); this._nz(b, t, .32, { type: 'bandpass', f: 2300, f2: 1300, q: 1.3, gain: .4 }); this._osc(b, 'square', 1250, t + .34, .07, { gain: .07, curve: 'lin' }); this._nz(b, t + .43, .16, { type: 'highpass', f: 3200, gain: .18 }); return .7; },
      s_ev_uv(t) { const b = this._bus(.3, .1); this._osc(b, 'square', 2400, t, .04, { gain: .08, curve: 'lin' }); this._osc(b, 'sawtooth', 100, t + .05, .7, { gain: .045 }); this._osc(b, 'sine', 50, t + .05, .7, { gain: .08 }); return .8; },
      s_ev_spray(t) { const b = this._bus(.35, .15); this._metal?.(b, t, 2600, .05, .06); this._nz(b, t + .08, .9, { type: 'highpass', f: 2800, gain: .28, a: .05 }); this._nz(b, t + 1.1, .5, { type: 'highpass', f: 3000, gain: .22, a: .03 }); return 1.7; },
      s_ev_scrub(t) { const b = this._bus(.4, .1); for (let i = 0; i < 4; i++) this._nz(b, t + i * .14, .12, { type: 'bandpass', f: 1500 + (i % 2) * 400, q: .7, gain: .3 }); return .65; },
      s_ev_tick(t) { const b = this._bus(.22, .05); this._osc(b, 'square', 1900, t, .03, { gain: .12, curve: 'lin' }); return .1; },
      s_ev_grumble(t) { const b = this._bus(.35, .12); this._osc(b, 'sawtooth', 118, t, .55, { gain: .1, f2: 78 }); this._nz(b, t, .45, { type: 'lowpass', f: 480, gain: .25 }); return .6; },
    });
  }

  // ---------- Speichern / Laden ----------
  save() { const ext = {}; for (const d of this.defs.values()) if (!d.builtin && d.save) { try { ext[d.id] = d.save(); } catch (e) { console.error(e); } } return { ext }; }
  load(d) {
    this.live = {}; this.seen = null; this.plan = null;
    for (const def of this.defs.values()) if (!def.builtin && def.load) { try { def.load(d?.ext?.[def.id]); } catch (e) { console.error(e); } }
    if (this.app.coop?.guest || !this.app.eco) return;
    const E = this.E, cur = E.cur; if (!cur) return;
    const def = this.defs.get(cur.id); let ok = false;
    try { ok = !!def && (def.resume ? def.resume(this._ctx()) !== false : !def.builtin); } catch (e) { console.error(e); }
    if (!ok) { E.cur = null; E.cd[cur.id] = this.app.eco.S.time + (def?.cooldown ?? 300); E.gap = this.app.eco.S.time + GAP; }   // sauber abbrechen
  }
  clear() {
    if (this.live.dealer) removePerson(this.live.dealer);
    this.live = {}; this._dropVan(); this.seen = null; this.plan = null;
    if (this.V.graf) this.V.graf.mesh.visible = false;
  }
}
const clock = s => { s = Math.max(0, Math.round(s)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };

// =====================================================================
// Eingebaute Ereignisse
// =====================================================================
function BUILTIN(M) {
  const app = M.app, t = (k, v) => app.t(k, v), money = n => '$' + Math.round(n).toLocaleString();
  const shopOk = ctx => ctx.shop && ctx.queue < 4;
  const stockKeys = () => (app.shop?.stockKinds?.() || []).map(k => String(k).split('|')[0]).filter(k => app.eco.shopSellable(k));
  const sellableKeys = ctx => (ctx.eco.shopKinds?.() || []).filter(k => !k.startsWith('b:'));
  const R = ctx => rngOf(M._seed(), Math.floor(ctx.t * 10), ctx.E.n || 0);

  // ---------- 1) Sonderkunden ----------
  const odd = {
    id: 'oddCustomer', builtin: true, weight: 3, cooldown: 240, dur: 120,
    when: ctx => shopOk(ctx),
    start(ctx, o) {
      const r = R(ctx), e = { u: ctx.u, r };
      const ids = o.type ? [o.type] : ODD_IDS.slice().sort((a, b) => hash(M._seed(), ctx.t, a) - hash(M._seed(), ctx.t, b));
      for (const id of ids) {
        const T = ODD[id], lines = T.lines(e); if (!lines || !lines.length) continue;
        const L = lines.map(l => ({ key: l.key, n: l.n, m: l.m || null, got: 0 }));
        Object.assign(ctx.E.cur, { type: id, lines: L });
        const c = M._cust({ role: T.role, ev: 'oddCustomer', who: id, lines: L, patience: 170 }); if (!c) return false;
        ctx.say(id, id + '.hi', { lines: M.linesText(L) }); return true;
      }
      return false;
    },
    update(dt, ctx) {
      const cur = ctx.E.cur, c = M.cust();
      if (cur.back && ctx.t >= cur.back) {   // Nachbar bringt den Schalldämpfer zurück
        cur.back = null; const it = app.items.create(cur.backKey); const L = M.V.lamp;
        app.items.free(it, (L?.tray || c?.w.pos || new THREE.Vector3()).clone().add(new THREE.Vector3(0, .15, 0)), new THREE.Quaternion());
        ctx.eco.earn(cur.fee, 'event:oddCustomer'); app.ui?.toast(t('ev.t.neighborBack', { money: money(cur.fee) }), 'money');
        ctx.say('neighbor', 'neighbor.back'); if (c) M._leave(c, 'happy'); return 'done';
      }
      if (!c && !cur.back) return cur.res || 'gone';
      return null;
    },
    sell(c, ia, ctx) {   // auch in mehreren Übergaben (Prepper-Liste)
      const cur = ctx.E.cur, r = M._deliver(c, ia); if (!r) return;
      cur.val = (cur.val || 0) + r.val; if (!r.done) { app.ui?.toast(t('ev.t.partial', { what: M.linesText(c.lines) }), 'info'); return; }
      const T = ODD[cur.type], val = cur.val;
      if (T.back) { cur.back = ctx.t + 3.5; cur.backKey = r.keys[r.keys.length - 1]; cur.fee = Math.round(val * .25); ctx.say(cur.type, cur.type + '.done'); return; }
      const pay = Math.round(val * (T.mult || 1) + val * (T.tip || 0));
      ctx.eco.earn(pay, 'event:oddCustomer'); ctx.eco._rep(2 + (T.rep || 0)); cur.res = 'sold';
      app.ui?.toast(t('ev.t.oddPaid', { money: money(pay), bonus: money(Math.max(0, pay - val)) }), 'money');
      ctx.say(cur.type, cur.type + '.done'); M._leave(c, 'happy');
    },
    left(c, mood, ctx) { const cur = ctx.E.cur; if (cur && !cur.res && mood !== 'happy') { cur.res = 'left'; ctx.say(cur.type, cur.type + '.angry'); } },
  };
  // ---------- 2) VIP mit Countdown ----------
  const vip = {
    id: 'vip', builtin: true, weight: 1.2, cooldown: 600, dur: 200,
    when: ctx => shopOk(ctx) && ctx.hour >= 10 && ctx.level >= 2,
    start(ctx, o) {
      const r = R(ctx), stock = stockKeys(), all = sellableKeys(ctx); if (!all.length) return false;
      const pool = [...new Set([...stock, ...stock, ...all])], n = o.lines ? 0 : 2 + (r() < .4 ? 1 : 0), lines = [];
      for (let i = 0; i < n && pool.length; i++) { const k = pick(r, pool); pool.splice(pool.indexOf(k), 1); if (lines.some(l => l.key === k)) continue; const kk = kindOf(k); lines.push({ key: k, n: kk.t === 'w' ? 1 : kk.t === 'd' ? 1 + Math.floor(r() * 3) : 2 + Math.floor(r() * 3), m: null, got: 0 }); }
      const L = o.lines ? o.lines.map(l => ({ key: l.key, n: l.n, m: null, got: 0 })) : lines;
      const D = o.time ?? Math.round(150 + 90 * r());
      Object.assign(ctx.E.cur, { lines: L, dl: ctx.t + D, val: 0 });
      if (!M._cust({ role: 'ev_vip', ev: 'vip', who: 'vip', lines: L, front: true, noPat: true })) return false;
      ctx.say('vip', 'vip.hi', { lines: M.linesText(L), n: clock(D) }); return true;
    },
    update(dt, ctx) {
      const cur = ctx.E.cur, c = M.cust(); if (!c) return cur.res || 'gone';
      if (!cur.res && ctx.t > cur.dl + 60) {
        cur.res = 'late'; ctx.eco._rep(-8); const fee = 500; if (!ctx.eco.spend(fee, 'event:vipFee')) ctx.eco._charge(fee, 'event:vipFee');
        if (cur.val > 0) ctx.eco.earn(cur.val, 'shop');
        app.ui?.toast(t('ev.t.vipLate', { money: money(fee) }), 'bad'); ctx.say('vip', 'vip.angry'); M._leave(c, 'angry');
      }
      return null;
    },
    sell(c, ia, ctx) {
      const cur = ctx.E.cur, r = M._deliver(c, ia); if (!r) return;
      cur.val += r.val; if (!r.done) { app.ui?.toast(t('ev.t.partial', { what: M.linesText(c.lines) }), 'info'); return; }
      const late = Math.max(0, ctx.t - cur.dl), full = Math.max(800, Math.round(cur.val * .6)), bonus = Math.round(full * clamp(1 - late / 60, 0, 1));
      const cig = ctx.eco._fx ? ctx.eco._fx('vip', 1) : 1, tot = Math.round((cur.val + bonus) * cig);   // Zigarre: VIP zahlt 15 % mehr
      ctx.eco.earn(tot, 'event:vip'); ctx.eco._rep(late ? 2 : 6); cur.res = late ? 'lateOk' : 'ok';
      app.ui?.toast(t(late ? 'ev.t.vipPartial' : 'ev.t.vipOk', { money: money(tot), bonus: money(tot - cur.val) }), 'money'); app.audio?.play('cash');
      ctx.say('vip', late ? 'vip.late' : 'vip.done'); M._leave(c, 'happy');
    },
    left(c, mood, ctx) { const cur = ctx.E.cur; if (cur && !cur.res) cur.res = 'left'; },
    resume(ctx) {   // nach dem Laden: VIP steht wieder vorn, Restzeit bleibt
      const cur = ctx.E.cur; if (!cur.lines || ctx.t > cur.dl + 50 || cur.res) return false;
      return !!M._cust({ role: 'ev_vip', ev: 'vip', who: 'vip', lines: cur.lines, front: true, noPat: true });
    },
  };

  // ---------- 3) Falschgeld + UV-Prüflampe ----------
  const fake = {
    id: 'fakeMoney', builtin: true, weight: 1.5, cooldown: 400, dur: 120, refuseKey: 'ev.k.refuseMoney',
    when: ctx => shopOk(ctx),
    start(ctx, o) {
      const r = R(ctx), stock = stockKeys(), all = sellableKeys(ctx), pool = stock.length ? stock : all; if (!pool.length) return false;
      const key = o.want || pick(r, pool), k = kindOf(key), n = o.qty || (k.t === 'w' ? 1 : 1 + Math.floor(r() * 2));
      const isFake = o.fake ?? r() < .72, part = Math.round((.45 + .55 * r()) * 100) / 100;
      Object.assign(ctx.E.cur, { lines: [{ key, n, m: null, got: 0 }], fake: isFake, part, chk: null, win: false });
      return !!M._cust({ role: 'cust_' + Math.floor(r() * 6), ev: 'fakeMoney', who: 'stranger', lines: ctx.E.cur.lines, patience: 160 });
    },
    update(dt, ctx) {
      const cur = ctx.E.cur, c = M.cust(); if (!c) return cur.res || 'gone';
      if (!cur.win && c.st === 'window') {
        cur.win = true; ctx.say('stranger', 'fake.hi', { item: cur.lines[0].key, n: cur.lines[0].n });
        if (ctx.has('shop_uv')) this.check(null, ctx, true);
      }
      return null;
    },
    check(ia, ctx, auto = false) {
      const cur = ctx.E.cur; if (cur?.id !== 'fakeMoney') return;
      if (!cur.win) { app.ui?.toast(t('ev.t.noCash'), ''); return; }
      if (cur.chk) return;
      cur.chk = ctx.t; app.audio?.play('ev_uv');
      app.ui?.toast(t(cur.fake ? (auto ? 'ev.t.uvFakeAuto' : 'ev.t.uvFake') : (auto ? 'ev.t.uvRealAuto' : 'ev.t.uvReal')), cur.fake ? 'bad' : 'good');
      if (cur.fake) ctx.say('stranger', 'fake.nervous');
    },
    sell(c, ia, ctx) {
      const cur = ctx.E.cur, L = cur.lines[0], r = M._deliver(c, ia); if (!r) return;
      const rev = r.val; ctx.eco.earn(rev, 'shop'); ctx.eco._rep(1);
      if (cur.fake) { const n = Math.round(rev * cur.part); ctx.E.fake.push({ at: ctx.t + 90 + Math.round(90 * hash(M._seed(), ctx.t)), n }); cur.res = 'acceptedFake'; }
      else cur.res = 'sold';
      if (!r.done) return;
      app.ui?.toast(t('shop.toast.sold', { n: L.n, name: itemName(t, { key: L.key, mods: [] }), money: Math.round(rev).toLocaleString() }), 'money');
      ctx.say('stranger', cur.fake ? 'fake.smug' : 'fake.thanks'); M._leave(c, 'happy');
    },
    refuse(c, ia, ctx) {
      const cur = ctx.E.cur;
      if (cur.fake) { cur.res = 'refusedFake'; M._xp(15); ctx.say('stranger', 'fake.busted'); app.ui?.toast(t('ev.t.fakeRefused'), 'good'); app.audio?.play('ev_grumble'); M._leave(c, 'busted'); }
      else { cur.res = 'refusedReal'; ctx.eco._rep(-3); ctx.say('stranger', 'fake.insulted'); app.ui?.toast(t('ev.t.realRefused'), 'bad'); M._leave(c, 'angry'); }
    },
    sub: (c, ctx) => { const cur = ctx.E.cur; return M.linesText(c.lines) + (cur.win ? ' · ' + t(cur.chk ? (cur.fake ? 'ev.p.lampFake' : 'ev.p.lampReal') : 'ev.p.cashDown') : ''); },
    left(c, mood, ctx) { const cur = ctx.E.cur; if (cur && !cur.res) cur.res = 'left'; },
  };

  // ---------- 4) Zivilfahnder ----------
  const under = {
    id: 'undercover', builtin: true, weight: 1.2, cooldown: 500, dur: 120, refuseKey: 'ev.k.refuseCop',
    when: ctx => shopOk(ctx) && (ctx.heat >= 15 || ctx.lab) && ctx.heat < 85,
    start(ctx, o) {
      const r = R(ctx), drugs = stockKeys().filter(k => k.startsWith('d:')), pist = PISTOLS.filter(w => ctx.u('w:' + w)).map(w => 'w:' + w);
      const key = o.want || (drugs.length && r() < .7 ? pick(r, drugs) : pist.length ? pick(r, pist) : null); if (!key) return false;
      const cop = o.cop ?? r() < .72;
      Object.assign(ctx.E.cur, { lines: [{ key, n: 1, m: null, got: 0 }], cop });
      if (!M._cust({ role: cop ? 'ev_cop' : 'ev_nervous', ev: 'undercover', who: 'suspect', lines: ctx.E.cur.lines, patience: 160 })) return false;
      ctx.say('suspect', key.startsWith('d:') ? 'cop.hiDrug' : 'cop.hiGun', { item: key }); return true;
    },
    update(dt, ctx) { const cur = ctx.E.cur; return M.cust() ? null : (cur.res || 'gone'); },
    sell(c, ia, ctx) {
      const cur = ctx.E.cur, r = M._deliver(c, ia); if (!r) return;
      ctx.eco.earn(r.val, 'shop');
      if (cur.cop) { cur.res = 'soldCop'; ctx.eco._addHeat(35); app.ui?.toast(t('ev.t.copSold'), 'bad'); app.audio?.play('ev_radio'); ctx.say('suspect', 'cop.gotcha'); }
      else { cur.res = 'sold'; ctx.eco._rep(1); app.ui?.toast(t('shop.toast.sold', { n: 1, name: itemName(t, { key: r.keys[0], mods: [] }), money: Math.round(r.val).toLocaleString() }), 'money'); ctx.say('suspect', 'nervous.thanks'); }
      M._leave(c, 'happy');
    },
    refuse(c, ia, ctx) {
      const cur = ctx.E.cur;
      if (cur.cop) { cur.res = 'refusedCop'; M._xp(25); app.ui?.toast(t('ev.t.copRefused'), 'good'); ctx.say('suspect', 'cop.busted'); M._leave(c, 'busted'); }
      else { cur.res = 'refusedNervous'; ctx.eco._rep(-3); app.ui?.toast(t('ev.t.nervousRefused'), 'bad'); ctx.say('suspect', 'nervous.hurt'); M._leave(c, 'angry'); }
    },
    sub: (c, ctx) => M.linesText(c.lines) + ' · ' + t('ev.p.suspect'),
    left(c, mood, ctx) { const cur = ctx.E.cur; if (cur && !cur.res) cur.res = 'left'; },
  };

  // ---------- 5) Schwarzhändler nachts im Hof ----------
  const bm = {
    id: 'blackMarket', builtin: true, weight: 1.4, cooldown: 900, dur: 200,
    when: ctx => ctx.night && ctx.level >= 2 && !ctx.raid && ctx.heat < 90,
    start(ctx, o) {
      if (!A.has('ev_van')) return false;
      const r = R(ctx), lvl = ctx.level;
      const wpool = Object.keys(WEAPONS).filter(w => WEAPONS[w].lvl >= 2).sort((a, b) => (WEAPONS[b].lvl > lvl) - (WEAPONS[a].lvl > lvl) || WEAPONS[b].lvl - WEAPONS[a].lvl).slice(0, 7).map(w => 'w:' + w);
      const mpool = Object.keys(MODS).filter(m => (MODS[m].lvl || 1) >= 2).map(m => 'm:' + m);
      const goods = [], n = o.n || 4 + Math.floor(r() * 3);
      for (let i = 0; i < n; i++) {
        const pool = i % 3 === 2 ? mpool : wpool; if (!pool.length) continue;
        const key = pick(r, pool); pool.splice(pool.indexOf(key), 1);
        goods.push({ key, p: Math.max(50, Math.round(valueOf(key) * (.55 + .2 * r()) / 10) * 10), sold: 0 });
      }
      if (!goods.length) return false;
      M.plan = null; Object.assign(ctx.E.cur, { goods, stay: o.stay || 150, leaveAt: null });
      app.audio?.play('truck'); return true;
    },
    update(dt, ctx) {
      const cur = ctx.E.cur, P = M.vanPose(cur, ctx.t), day = ctx.hour >= 5 && ctx.hour < 20;
      if (cur.leaveAt == null && P.ph === 'park' && (ctx.t - cur.t0 > M._vanPlan().Ta + cur.stay || day || ctx.raid || cur.goods.every(g => g.sold))) {
        cur.leaveAt = ctx.t; ctx.say('dealer', ctx.raid ? 'dealer.raid' : cur.goods.every(g => g.sold) ? 'dealer.soldOut' : 'dealer.bye');
      }
      // Händler steht hinter dem Wagen, solange die Türen offen sind
      let dl = this.dealer(), want = P.ph === 'park' && P.door > .5;
      if (want && !dl) {
        dl = M.live.dealer = makePerson(app, 'ev_dealer', 1.6); M._vanFrame(ctx.E, ctx.t);
        const p = M.vanWorld('m_dealer') || P.p; placePerson(app, dl, p, P.yaw + Math.PI); ctx.say('dealer', 'dealer.hi');
      }
      if (!want && dl) { removePerson(dl); M.live.dealer = null; dl = null; }
      if (dl) { const pl = app.player.pos; if (pl.distanceTo(dl.pos) < 7) face(dl, pl, dt); stepPerson(app, dl, dt); bubble(dl, { text: '$$$' }); }
      return P.ph === 'gone' ? (cur.res || 'gone') : null;
    },
    dealer() { return M.live.dealer || null; },
    buy(ia, tg, ctx) {
      const cur = ctx.E.cur; if (cur?.id !== 'blackMarket' || cur.leaveAt != null) return;
      if (tg.type === 'dealer') { app.ui?.toast(t('ev.t.bmHint'), 'info'); return; }
      const g = cur.goods[tg.i]; if (!g || g.sold) return;
      if (!ctx.eco.spend(g.p, 'event:blackmarket')) { app.ui?.toast(t('ev.t.noMoney', { money: money(g.p) }), 'bad'); app.audio?.play('deny'); ctx.say('dealer', 'dealer.broke'); return; }
      g.sold = 1; cur.res = 'bought';
      const p = M.vanWorld('m_drop') || app.player.pos.clone(), it = app.items.create(g.key);
      app.items.free(it, p.clone().add(new THREE.Vector3((hash(ctx.t, 1) - .5) * .5, .25, (hash(ctx.t, 2) - .5) * .5)), new THREE.Quaternion().setFromAxisAngle(UP, hash(ctx.t, 3) * 6.28));
      const heat = 4 + Math.round(4 * hash(M._seed(), ctx.t, 4)); ctx.eco._addHeat(heat); ctx.E.hot.push({ id: it.id, until: ctx.t + DAY.period });
      app.audio?.play('cash_out'); app.ui?.toast(t('ev.t.bmBought', { name: itemName(t, { key: g.key, mods: [] }), money: money(g.p), n: heat }), 'money');
      ctx.say('dealer', 'dealer.sold' + (cur.goods.filter(x => x.sold).length % 3));
    },
    shoo(ctx) { const cur = ctx.E.cur; if (cur?.id !== 'blackMarket' || cur.leaveAt != null) return; cur.leaveAt = ctx.t; cur.res = cur.res || 'shooed'; ctx.say('dealer', 'dealer.shoo'); },
    resume: () => true,
    end() { if (M.live.dealer) { removePerson(M.live.dealer); M.live.dealer = null; } },
  };

  // ---------- 6) Rivalisierende Bande ----------
  const rivals = {
    id: 'rivals', builtin: true, weight: .8, cooldown: 1200, dur: 200,
    when: ctx => shopOk(ctx) && ctx.level >= 4 && !(ctx.truce > ctx.t),
    start(ctx, o) {
      const r = R(ctx), mode = o.mode || (r() < .6 ? 'deal' : 'protect');
      const cur = Object.assign(ctx.E.cur, { mode, phase: 'offer', winAt: null });
      if (mode === 'deal') {
        const pool = sellableKeys(ctx).filter(k => !k.startsWith('d:') || ctx.lab); if (!pool.length) return false;
        const key = o.want || pick(r, pool), k = kindOf(key); cur.lines = [{ key, n: o.qty || (k.t === 'w' ? 2 : k.t === 'd' ? 3 : 4 + Math.floor(r() * 3)), m: null, got: 0 }]; cur.val = 0;
      } else { cur.lines = []; cur.demand = clamp(Math.round(ctx.S.money * .02 / 100) * 100, 500, 5000); }
      if (!M._cust({ role: 'ev_rival', ev: 'rivals', who: 'rival', lines: cur.lines, front: true, noPat: true })) return false;
      return true;
    },
    update(dt, ctx) {
      const cur = ctx.E.cur, c = M.cust(); if (!c) return cur.res || 'gone';
      if (cur.phase === 'offer' && c.st === 'window') {
        if (cur.winAt == null) { cur.winAt = ctx.t; cur.mode === 'deal' ? ctx.say('rival', 'rival.deal', { lines: M.linesText(cur.lines), n: '3:00' }) : ctx.say('rival', 'rival.protect', { money: money(cur.demand) }); }
        else if (ctx.t - cur.winAt > 45) { ctx.say('rival', 'rival.ignored'); this.sabotage(ctx); cur.res = 'ignored'; M._leave(c, 'angry'); }
      }
      if (cur.phase === 'deal' && !cur.res && ctx.t > cur.dl) { cur.res = 'late'; ctx.say('rival', 'rival.late'); this.sabotage(ctx); if (cur.val) ctx.eco.earn(Math.round(cur.val * .7), 'event:rivalDeal'); M._leave(c, 'angry'); }
      return null;
    },
    accept(c, ia, ctx) {
      const cur = ctx.E.cur; if (cur.phase !== 'offer' || c.st !== 'window') return;
      if (cur.mode === 'deal') { cur.phase = 'deal'; cur.dl = ctx.t + 180; ctx.say('rival', 'rival.accept'); app.ui?.toast(t('ev.t.dealOn', { what: M.linesText(cur.lines) }), 'info'); return; }
      if (ctx.eco.spend(cur.demand, 'event:protection')) { cur.res = 'paid'; ctx.E.rival.truce = ctx.t + 2 * DAY.period; ctx.say('rival', 'rival.paid'); app.ui?.toast(t('ev.t.protectPaid', { money: money(cur.demand) }), 'info'); M._leave(c, 'happy'); }
      else { cur.res = 'broke'; ctx.say('rival', 'rival.broke'); this.sabotage(ctx); M._leave(c, 'angry'); }
    },
    refuse(c, ia, ctx) {
      const cur = ctx.E.cur; if (cur.res) return;
      cur.res = cur.phase === 'deal' ? 'backedOut' : 'refused'; ctx.say('rival', 'rival.refused'); this.sabotage(ctx); app.audio?.play('ev_grumble'); M._leave(c, 'angry');
    },
    sell(c, ia, ctx) {
      const cur = ctx.E.cur; if (cur.phase !== 'deal') { app.ui?.toast(t('ev.t.rivalFirst'), ''); return; }
      const r = M._deliver(c, ia); if (!r) return; cur.val += r.val;
      if (!r.done) { app.ui?.toast(t('ev.t.partial', { what: M.linesText(c.lines) }), 'info'); return; }
      const pay = Math.round(cur.val * .7); ctx.eco.earn(pay, 'event:rivalDeal'); ctx.eco._rep(10); ctx.E.rival.truce = ctx.t + 2 * DAY.period; cur.res = 'delivered';
      app.ui?.toast(t('ev.t.dealDone', { money: money(pay) }), 'money'); ctx.say('rival', 'rival.done'); M._leave(c, 'happy');
    },
    sabotage(ctx) {
      const R0 = ctx.E.rival, kind = hash(M._seed(), ctx.t, 9) < .5 && ctx.S.trucks?.length ? 'tires' : 'graffiti';
      R0.sab.push({ kind, at: ctx.t + 60 + Math.round(90 * hash(M._seed(), ctx.t, 10)) }); ctx.E.cur.sab = kind;
    },
    sub: (c, ctx) => { const cur = ctx.E.cur; return cur.mode === 'deal' ? t('ev.p.deal', { what: M.linesText(c.lines), pct: 70 }) : t('ev.p.protect', { money: money(cur.demand) }); },
    left(c, mood, ctx) { const cur = ctx.E.cur; if (cur && !cur.res) { cur.res = 'left'; } },
    resume(ctx) {
      const cur = ctx.E.cur; if (cur.res || (cur.dl && ctx.t > cur.dl)) return false;
      if (cur.phase === 'offer') cur.winAt = null;
      return !!M._cust({ role: 'ev_rival', ev: 'rivals', who: 'rival', lines: cur.lines, front: true, noPat: true });
    },
  };
  return [odd, vip, fake, under, bm, rivals];
}
