// Konsumgüter & Pausenecke (Leon 04.12.2026: „verschiedene Gegenstände konsumieren … durch das Konsumieren bestimmte temporäre Vorteile“, dazu Dart).
// Stationen (consume.glb, Bauskript blender/b_consume.py), Plätze aus hall.glb (spot_*), Humidor im Geheimraum (vault.glb m_humidor),
// Kaugummi auf der Ladentheke (neben spot_shop_counter):
//   Grundausstattung: Kaffeemaschine (spot_coffee), Wasserspender (spot_water), Erste-Hilfe-Wandschrank (spot_firstaid, Werkstattgitter am Fußweg Süd),
//     Whisky-Tablett im Büro (spot_whisky), Dartscheibe (spot_dartboard + Abwurflinie spot_oche)
//   Ausbau „Pausenecke“ (breakroom): Zigaretten-, Getränke-, Snackautomat, Protein-Kühlschrank (spot_vend_cig/drink/snack, spot_fridge)
//   Ausbau „Humidor“ (humidor): Zigarren im Geheimraum · Laden (shop): Kaugummi-Display an der Kasse
// Ablauf: E an der Station → Ware in die Hand (Automat kostet, Rest ist Vorrat), F mit f:… in der Hand → verzehren → Wirkung (data.js BUFFS).
// Gleiche Wirkung erneut verlängert die Dauer (bis max), nie stärker. Nachteile: Zigarette → Husten beim Sprint, 3. Kaffee in 4 min → Zittern,
// Energy → danach Absturz, Pizza/Döner → kurz träge, Whisky → Schwanken + Stapler lenkt schlechter. Wasser hebt Zittern/Schwanken/Husten/Absturz auf.
// Vorrat (Kühlschrank, Humidor, Whisky, Kaugummi, Erste Hilfe) füllt ein Nachfüllset r:<id> (Laptop-Bestellung, kommt mit der Lieferung):
// Lagerist bringt es selbst hin (staff.ext pre), ohne Lagerist trägt man es hin und drückt E an der Station.
// Pizza/Döner: Laptop-Tab „Pause“ → Lieferdienst; Roller fährt in den Hof, Kurier (ev_visit.js) bringt die Box zum Pausentisch.
// Dart: hinter der Abwurflinie mit leeren Händen auf die Scheibe zielen, LMB wirft (Streuung hängt an den Wirkungen: Zigarette ruhig, Whisky/Zittern wild).
//   Spielarten 501 (Double-Out) und „Rund um die Uhr“ (1…20, dann Bull); E an der Scheibe wechselt. Bestwerte im Spielstand. Personal wirft in der Pause.
// Zustand eco.S.consume = { stock: {ware: n}, buffs: {aid: {name: [von, bis]}}, cups: {aid: [t…]}, ord: [{id, kind, n, at}], dart: {aid: {...}}, n: {ware: Stück}, nid }
// → Spielstand + Koop-Spiegel (Gäste lesen nur). Alles Sichtbare ist eine Funktion von eco.S.time (Würfe, Roller, Kurier, Wirkungs-Anzeige).
// Schnittstelle: app.consume.fx(name, aid, def) · eat(aid, key) · give(stationId, ia) · refill(stationId, key) · orderFood(kind) · dartThrow(aid, x, y)
//   state() (Tests) · stations · near(p)
import * as THREE from 'three';
import * as A from './assets.js';
import { CONSUME, REFILL, BUFFS, COFFEE_JITTER, PIZZA_SLICES, DELIVERY, DART, dartScore, dart501, kindOf } from './data.js';
import { makeTrack, trackDur, trackAt } from './ev_common.js';

const UP = new THREE.Vector3(0, 1, 0), AXZ = new THREE.Vector3(0, 1, 0), AXX = new THREE.Vector3(1, 0, 0);
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), _r = new THREE.Ray();
// Stationen: id · Modell · Platz · Ausbau · Ware · Art (vend = Automat zahlt, stock = Vorrat, brew = Zubereitung in s)
export const STATIONS = [
  { id: 'coffee', model: 'p_coffee', spot: 'spot_coffee', give: ['coffee'], brew: 2.6 },
  { id: 'water', model: 'p_water', spot: 'spot_water', give: ['water'], brew: 1.2 },
  { id: 'firstaid', model: 'p_firstaid', spot: 'spot_firstaid', give: ['medkit', 'pills'], stock: true },
  { id: 'whisky', model: 'p_whisky', spot: 'spot_whisky', give: ['whisky'], stock: true },
  { id: 'fridge', model: 'p_fridge', spot: 'spot_fridge', need: 'breakroom', give: ['shake'], stock: true },
  { id: 'vend_cig', model: 'p_vend_cig', spot: 'spot_vend_cig', need: 'breakroom', give: ['cigs'], vend: true },
  { id: 'vend_drink', model: 'p_vend_drink', spot: 'spot_vend_drink', need: 'breakroom', give: ['energy'], vend: true },
  { id: 'vend_snack', model: 'p_vend_snack', spot: 'spot_vend_snack', need: 'breakroom', give: ['choco', 'chips'], vend: true },
  { id: 'humidor', model: 'p_humidor', spot: 'spot_humidor', need: 'humidor', give: ['cigar'], stock: true },
  { id: 'gum', model: 'p_gum', spot: 'spot_gum', need: 'shop', give: ['gum'], stock: true },
  { id: 'dart', model: 'p_dartboard', spot: 'spot_dartboard', give: [] },
];
const SDEF = Object.fromEntries(STATIONS.map(s => [s.id, s]));
// Ersatzplätze (Spielkoordinaten x, y, z, Drehung um y), falls eine ältere hall.glb die Marken nicht hat
const FB = {
  spot_coffee: [-15.68, .92, .865, Math.PI / 2], spot_water: [-15.68, 0, 1.85, Math.PI / 2], spot_firstaid: [.45, 1.05, 4.565, Math.PI],
  spot_whisky: [-11.4, 1.32, 10.62, Math.PI / 2], spot_fridge: [-15.03, 0, .93, 0], spot_vend_cig: [-14.27, 0, .88, 0], spot_vend_drink: [-13.35, 0, 1.02, 0],
  spot_vend_snack: [-12.36, 0, 1.02, 0], spot_dartboard: [-15.94, 0, 5.35, Math.PI / 2], spot_oche: [-13.51, 0, 5.35, Math.PI / 2],
};
const MULT = new Set(['speed', 'run', 'spread', 'reload', 'work', 'dmg', 'steer', 'shop', 'vip', 'buyer', 'regenX']);   // Faktoren (sonst Zuschlag; regenDelay = kleinster)
const BREAK_EVERY = [140, 260];   // s zwischen zwei Pausen-Besuchen einer Figur
const DART_SIGMA = .028;          // m Streuung (1 σ) ohne Wirkungen
const DART_FLY = .32;             // s Flugzeit
const DART_CLEAR = 1.6;
const SCOOT_T = 10;               // s Anfahrt bzw. Abfahrt des Lieferrollers           // s nach dem 3. Pfeil: Pfeile holen
const rnd = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const gauss = s => Math.sqrt(-2 * Math.log(Math.max(1e-6, rnd(s)))) * Math.cos(2 * Math.PI * rnd(s + 17.3));

export class Consume {
  constructor() { this.name = 'consume'; this.st = {}; this.pend = []; this.anim = {}; this.slices = new Map(); this.darts = []; this.hudEl = null; this.hudKey = ''; this.view = null; this.viewUntil = 0; this.puffT = 0; this.coughT = 0; this.nextBreak = new Map(); this.scooter = null; this.courierBox = null; this.clock = 0; }
  init(app) {
    this.app = app; app.consume = this;
    // Wirkungen für die Wirtschaft: Tragen gilt für die handelnde Figur, Preise für den besten Spieler (Kaugummi/Zigarre irgendwer)
    if (app.eco) this._ecoFx();
    app.hooks.push({ owner: 'consume', use: ia => this._use(ia), key: (code, ia) => this._key(code, ia), primary: ia => this._primary(ia), prompt: (ia, P) => this._prompt(ia, P), promptAdd: (ia, P) => this._promptAdd(ia, P) });
    this._css();
    const ui = app.ui; if (ui) {
      (ui.extTabs ||= []).push({ id: 'pause', icon: 'coffee', live: true, render: () => this.renderTab(), badge: () => { const n = (this.S?.ord || []).length; return n ? `<sup>${n}</sup>` : ''; } });
      (ui.extActs ||= {}).consAct = async ds => {
        const r = app.coop?.guest ? await app.coop.sync.call('consAct', [ds.n, ds.k]) : this.act(ds.n, ds.k);
        if (r && !r.ok) ui.toast(app.t(r.err === 'money' ? 'err.money' : 'cons.err.' + (r.err || 'x')), 'bad'); else if (r?.ok) app.audio?.play('ui_ok');
      };
    }
  }
  // Personal-Erweiterung (staff wird erst nach diesem Modul angelegt: Laufwege sehen so die Automaten)
  _wire() {
    const app = this.app; if (this.wired || !app.staff) return; this.wired = true;
    app.staff.ext.push({ pre: w => this._staffRefill(w), post: w => this._staffBreak(w), owns: it => it.key.startsWith('r:') });
    (app.staff.poses ||= {}), Object.assign(app.staff.poses, {
      smoke: (T, t, w) => { const c = (t + w.id) % 5, d = c < 1.1 ? Math.sin(c / 1.1 * Math.PI) : 0; T.arm_r[0] = -.35 - .3 * d; T.forearm_r[0] = -1.3 - .9 * d; T.forearm_r[1] = -.35; T.head[0] = -.1 * d; T.arm_l[2] = .1; T.head[1] = Math.sin(t * .4 + w.id) * .3 * (1 - d); },
      sip: (T, t, w) => { const c = (t + w.id) % 4, d = c < 1.3 ? Math.sin(c / 1.3 * Math.PI) : 0; T.arm_r[0] = -.4 - .3 * d; T.forearm_r[0] = -1.2 - 1.0 * d; T.forearm_r[1] = -.3; T.head[0] = -.25 * d; },
      throw: (T, t) => { const k = Math.min(1, t / .45), s = k < .55 ? -k / .55 : (k - .55) / .45; T.arm_r[0] = -1.9 - .5 * Math.max(0, -s) + .3 * Math.max(0, s); T.forearm_r[0] = -1.6 * Math.max(0, -s) - .2; T.torso[1] = -.15; T.head[0] = .05; },
    });
  }
  _ecoFx() { const e = this.app.eco; e.fx = n => (n === 'hand' || n === 'bundle') ? this.fx(n, this._actor(), 0) : this.fxBest(n, 1); }
  get S() {
    const E = this.app.eco?.S; if (!E) return null;
    const C = E.consume && typeof E.consume === 'object' ? E.consume : (E.consume = {});
    C.stock ||= {}; C.buffs ||= {}; C.cups ||= {}; C.ord ||= []; C.dart ||= {}; C.n ||= {}; C.nid ||= 1; C.staffDarts ||= [];
    for (const [id, x] of Object.entries(CONSUME)) if (x.stock && !Number.isFinite(C.stock[id])) C.stock[id] = x.stock;   // neue/alte Stände: voll
    return C;
  }
  now() { return this.app.eco?.S.time ?? 0; }
  _actor() { return this.app.remoteActor?.id ?? this.myAid(); }
  myAid() { return this.app.coop?.guest ? this.app.coop.myId : 0; }
  // ======================================================== Wirkungen
  active(aid = 0, now = this.now()) {
    const B = this.S?.buffs?.[aid]; if (!B) return [];
    return Object.entries(B).filter(([n, iv]) => Array.isArray(iv) && BUFFS[n.split(':')[0]] && now >= iv[0] && now < iv[1]).map(([n, iv]) => ({ n, from: iv[0], to: iv[1], left: iv[1] - now, bad: !!BUFFS[n]?.bad }));
  }
  has(name, aid = 0) { const iv = this.S?.buffs?.[aid]?.[name]; const now = this.now(); return !!iv && now >= iv[0] && now < iv[1]; }
  fx(name, aid = 0, def = 1) {
    const list = this.active(aid); let v = def, any = false;
    for (const b of list) {
      const f = BUFFS[b.n]?.fx?.[name]; if (f == null) continue;
      any = true;
      if (name === 'regenDelay') v = Math.min(v, f); else if (MULT.has(name)) v *= f; else v += f;
    }
    return any ? v : def;
  }
  fxBest(name, def = 1) {
    const ids = [0, ...(this.app.coop?.players ? [...this.app.coop.players.keys()] : [])];
    let best = def; for (const aid of ids) { const v = this.fx(name, aid, def); if (v > best) best = v; } return best;
  }
  near(p) {   // Spieler, der am nächsten an p steht (Werkbank-Kaffee im Koop)
    if (!p) return 0; let best = 0, d0 = this.app.player.pos.distanceTo(p);
    for (const [id, P] of this.app.coop?.players || []) { const q = P.w?.pos || P.pos; if (q && q.distanceTo(p) < d0) { d0 = q.distanceTo(p); best = id; } }
    return best;
  }
  _set(aid, name, from, to) { const S = this.S; (S.buffs[aid] ||= {})[name] = [Math.floor(from * 100) / 100, Math.ceil(to * 100) / 100]; }   // abrunden/aufrunden: gilt sofort
  // Verzehren (Host): Wirkung anwenden → { ok, buff }
  eat(aid, key, it = null) {
    const S = this.S, id = String(key).split(':')[1], X = CONSUME[id]; if (!S || !X) return { ok: false, err: 'x' };
    const name = X.buff, B = BUFFS[name], now = this.now(), app = this.app, cur = (S.buffs[aid] ||= {})[name];
    // sofort: Leben
    if (B.instant?.hp && app.defense) { const s = app.defense.S(aid); if (!s.ko) s.hp = Math.min(100, s.hp + B.instant.hp); }
    if (B.clears) {   // Wasser: Nachteile weg, Schwanken/Husten bis zum Ende der Wirkung aus
      for (const c of ['jitter', 'crash', 'full']) { const iv = S.buffs[aid][c]; if (iv && iv[1] > now) iv[1] = now; }
      const wk = S.buffs[aid].whisky, cg = S.buffs[aid].cig;
      if (wk && wk[1] > now) this._set(aid, 'sober', now, wk[1]); if (cg && cg[1] > now) this._set(aid, 'nocough', now, cg[1]);
      S.cups[aid] = [];
    }
    if (B.dur > 0) {
      const on = cur && cur[1] > now, to = Math.min(now + B.max, (on ? cur[1] : now) + B.dur);
      this._set(aid, name, on ? cur[0] : now, to);
      if (B.side) this._set(aid, B.side, to, to + BUFFS[B.side].dur);                       // Absturz nach dem Energy (verschiebt sich mit)
      if (B.side0 && !on) this._set(aid, B.side0, now, now + BUFFS[B.side0].dur);           // satt: kurz träge (nur bei neuer Mahlzeit)
      if (name === 'whisky') { const sb = S.buffs[aid].sober; if (sb && sb[1] > now) sb[1] = now; }   // neuer Whisky: wieder schwankend
      if (name === 'cig') { const nc = S.buffs[aid].nocough; if (nc && nc[1] > now) nc[1] = now; }
    }
    if (name === 'coffee') {
      const cups = (S.cups[aid] || []).filter(t => now - t < COFFEE_JITTER.win); cups.push(now); S.cups[aid] = cups.map(t => Math.round(t));
      if (cups.length >= COFFEE_JITTER.n) { const j = S.buffs[aid].jitter, on = j && j[1] > now; this._set(aid, 'jitter', on ? j[0] : now, Math.min(now + BUFFS.jitter.max, (on ? j[1] : now) + BUFFS.jitter.dur)); }
    }
    S.n[id] = (S.n[id] || 0) + 1;
    app.events?.('consume', { aid, id, buff: name });
    return { ok: true, buff: name };
  }
  // ======================================================== Stationen aufstellen
  _spot(id) {
    const W = this.app.world, d = SDEF[id]; if (W.spots[d.spot]) return d.spot;
    if (id === 'humidor') {
      const m = this.app.vault?._markW?.('m_humidor'); if (!m) return null;
      W.spots.spot_humidor = { p: m.p.clone(), q: m.q.clone(), ud: { from: 'vault' } }; return d.spot;
    }
    if (id === 'gum') {
      const c = W.spots.spot_shop_counter; if (!c || !this.app.eco?.has('shop')) return null;
      const off = new THREE.Vector3(-.62, 1.0, -.28).applyQuaternion(c.q);   // auf der Theke, links neben der Kasse (Blick zur Kundschaft)
      W.spots.spot_gum = { p: c.p.clone().add(off), q: c.q.clone(), ud: { from: 'shop' } }; return d.spot;
    }
    const f = FB[d.spot]; if (!f) return null;
    W.spots[d.spot] = { p: new THREE.Vector3(f[0], f[1], f[2]), q: new THREE.Quaternion().setFromAxisAngle(UP, f[3]), ud: { fallback: true } }; return d.spot;
  }
  refresh() {
    const app = this.app, W = app.world, eco = app.eco; if (!W || !eco) return;
    this._ecoFx(); this._wire(); this._retry = 0;
    for (const d of STATIONS) {
      const want = (!d.need || eco.has(d.need)) && A.has(d.model);
      let st = this.st[d.id];
      if (st && !W.stations.includes(st)) st = this.st[d.id] = null;
      if (!want) { if (st) { W.unplace(st); this.st[d.id] = null; } continue; }
      if (st) continue;
      if (d.id === 'humidor' || d.id === 'gum') delete W.spots[d.spot];   // Raum/Laden kann neu stehen
      const sp = this._spot(d.id); if (!sp) continue;
      st = W.place('cons', d.model, sp); if (!st) continue;
      st.cons = d.id; this.st[d.id] = st;
      for (const [k, P] of Object.entries(st.parts)) { P.userData.noBatch = true; P.userData.ud = A.partNodes(d.model)[k]?.userData || {}; }
      st.obj.traverse(o => { if (o.isMesh) o.userData.noBatch = true; });
      // Lichter (Automaten-Innenlicht, Leuchtkopf, Dartlampe): klein, warm, vom lightpool verwaltet
      for (const [mn, m] of Object.entries(st.marks)) if (/^light_/.test(mn) && mn !== 'light_head' && mn !== 'light_tail') {
        const L = new THREE.PointLight(m.ud?.color || '#fff2dd', .9 * (+(m.ud?.power) || 4) / 4, 3.2, 2); L.position.copy(m.p); L.userData.slotLight = 1; L.userData.poolBoost = -.4; st.obj.add(L);
      }
    }
    this._stockView();
  }
  stations() { return Object.values(this.st).filter(Boolean); }
  _def(st) { return st?.cons ? SDEF[st.cons] : null; }
  // Dart: steht hinter der Linie, zielt auf die Scheibe, Hände leer, Durchgang läuft (hands.js zeigt dann einen Pfeil in der Hand)
  dartReady(ia) {
    const st = this.aimed(ia); if (!st || this._def(st)?.id !== 'dart' || ia.hand.length || ia.carry || !this._atOche(ia)) return false;
    const D = this.dartOf(this._actor()); return !(D.end != null && this.now() - D.end < DART_CLEAR);
  }
  aimed(ia) { const o = ia.target?.owner; return o && o.cons && this.st[o.cons] === o ? o : null; }
  // Vorrat sichtbar machen (Shakes, Zigarren, Kaugummi, Erste Hilfe, Whisky-Füllung)
  _stockView() {
    const S = this.S; if (!S) return;
    const vis = (st, re, n) => { if (!st) return; const ps = Object.entries(st.parts).filter(([k]) => re.test(k)).sort((a, b) => +a[0].split('_')[1] - +b[0].split('_')[1]); ps.forEach(([, P], i) => { P.visible = i < n; }); };
    vis(this.st.fridge, /^s_\d+$/, S.stock.shake ?? 12); vis(this.st.humidor, /^c_\d+$/, S.stock.cigar ?? 10); vis(this.st.gum, /^g_\d+$/, S.stock.gum ?? 12);
    vis(this.st.firstaid, /^kit_\d+$/, S.stock.medkit ?? 4); vis(this.st.firstaid, /^pill_\d+$/, S.stock.pills ?? 4);
    const f = this.st.whisky?.parts.fill; if (f) { const k = Math.max(.02, (S.stock.whisky ?? 12) / CONSUME.whisky.stock); f.scale.set(1, k, 1); f.visible = (S.stock.whisky ?? 12) > 0; }
  }
  // ======================================================== Ware holen (E)
  // welche Ware an dieser Stelle der Station? (Snackautomat: Fach unter dem Blick · Erste Hilfe: oberes Fach = Tabletten)
  _pick(st, ia) {
    const d = this._def(st); if (!d.give.length) return null; if (d.give.length === 1) return d.give[0];
    const p = ia.target?.point; if (!p) return d.give[0];
    const loc = _v.copy(p).applyMatrix4(_m.copy(st.obj.matrixWorld).invert());
    if (d.id === 'firstaid') return loc.y > .34 ? 'pills' : 'medkit';
    if (d.id === 'vend_snack') { const j = Math.max(0, Math.min(4, Math.floor((loc.y - .52) / .25))), i = Math.max(0, Math.min(3, Math.floor((loc.x + .41) / .1375))); return [0, 1, 4, 7].includes((i + j * 3) % 8) ? 'chips' : 'choco'; }
    return d.give[0];
  }
  // Ware an Station id ausgeben (Host) → { ok, err, it }
  give(id, ia = this.app.interact, want = null) {
    const st = this.st[id], d = SDEF[id], S = this.S, app = this.app, eco = app.eco; if (!st || !d || !S) return { ok: false, err: 'x' };
    const ware = want || this._pick(st, ia); if (!ware) return { ok: false, err: 'x' };
    const X = CONSUME[ware], now = this.now();
    if (d.stock && (S.stock[ware] ?? 0) <= 0) return { ok: false, err: 'empty' };
    if ((this.anim[id]?.until || 0) > now && d.brew) return { ok: false, err: 'busy' };
    if (ia.hand.length && ia.hand[0].key !== 'f:' + ware) return { ok: false, err: 'hands' };
    if (X.buy > 0) { if (!eco.spend(X.buy, 'consume')) return { ok: false, err: 'money' }; }
    if (d.stock) S.stock[ware]--;
    this.anim[id] = { t0: now, until: now + (d.brew || 1.2), ware };
    const deliver = () => {
      const it = app.items.create('f:' + ware), out = this._outPose(st);
      if (!(ia.hand.length < 1 || ia.hand[0].key === 'f:' + ware) || !ia.take(it, true)) app.items.free(it, out.p, out.q);
      app.audio?.play('pick');
    };
    if (d.brew) this.pend.push({ t: now + d.brew, fn: deliver }); else deliver();
    app.audio?.play(d.vend ? 'vend' : d.id === 'coffee' ? 'steam' : d.id === 'water' ? 'water' : d.id === 'fridge' ? 'door' : 'lid');
    if (d.vend) app.audio?.play('cash', { vol: .5 });
    this._stockView();
    app.events?.('consumeGet', { id, ware, aid: this._actor() });
    return { ok: true, ware };
  }
  _outPose(st) {
    const m = st.marks.m_cup || st.marks.m_out || st.marks.m_glass || st.marks.m_stand, o = st.obj; o.updateMatrixWorld(true);
    const p = (m ? m.p.clone() : new THREE.Vector3()).applyMatrix4(o.matrixWorld);
    if (st.marks.m_stand && m === st.marks.m_stand) p.y = .95; else if (st.marks.m_out) p.add(_v.set(0, 0, .5).applyQuaternion(o.quaternion)).setY(Math.max(.95, p.y));
    else p.y += .03;
    return { p, q: o.quaternion.clone() };
  }
  // Nachfüllset in Station füllen (Host) → { ok, n }
  refill(id, key) {
    const r = REFILL[String(key).split(':')[1]], S = this.S; if (!r || r.at !== id || !S) return { ok: false, err: 'wrong' };
    let n = 0; for (const [ware, k] of Object.entries(r.fill)) { const cap = CONSUME[ware].stock || k, have = S.stock[ware] ?? 0; n += Math.max(0, cap - have); S.stock[ware] = cap; }
    this._stockView(); this.app.audio?.play('lid'); this.app.events?.('consumeRefill', { id });
    return { ok: true, n };
  }
  _use(ia) {
    const st = this.aimed(ia); if (!st) return false;
    const d = this._def(st), app = this.app, t = app.t, top = ia.hand[ia.hand.length - 1];
    if (d.id === 'dart') { this._dartMode(this._actor()); return true; }
    if (top?.key.startsWith('r:')) {
      const r = this.refill(d.id, top.key);
      if (!r.ok) { app.ui?.toast(t('cons.err.wrongRefill', { name: t('cons.st.' + REFILL[top.key.slice(2)].at) }), 'bad'); app.audio?.play('deny'); return true; }
      ia._fromHand(top); app.items.remove(top); app.ui?.toast(t('cons.t.refilled', { name: t('cons.st.' + d.id) }), 'good'); return true;
    }
    const r = this.give(d.id, ia);
    if (!r.ok) { if (r.err !== 'busy') { app.ui?.toast(t(r.err === 'money' ? 'err.money' : 'cons.err.' + r.err, { name: t('cons.st.' + d.id) }), 'bad'); app.audio?.play('deny'); } }
    return true;
  }
  // ======================================================== Verzehren (F)
  _key(code, ia) {
    if (code !== 'KeyF') return false;
    const top = ia.hand[ia.hand.length - 1]; if (!top?.key.startsWith('f:') || ia.carry) return false;
    const aid = this._actor(), id = top.key.slice(2), app = this.app;
    if (id === 'pizza') {   // eine Pizza = 8 Stück; erst das letzte Stück nimmt die Box aus der Hand
      const n = (this.slices.get(top.id) || 0) + 1; this.slices.set(top.id, n);
      this.eat(aid, top.key); if (n >= PIZZA_SLICES) { ia._fromHand(top); app.items.remove(top); this.slices.delete(top.id); }
      app.ui?.toast(app.t('cons.t.slice', { n, max: PIZZA_SLICES }), 'info');
    } else { ia._fromHand(top); app.items.remove(top); this.eat(aid, top.key); }
    app.ui?.toast(app.t('cons.t.ate.' + CONSUME[id].buff), 'good');
    this._fxEat(aid, id);
    app.firstTime?.('consume');
    return true;
  }
  _fxEat(aid, id) {
    const app = this.app, snd = { cigs: 'lighter', cigar: 'lighter', coffee: 'drink', water: 'drink', energy: 'canopen', shake: 'drink', whisky: 'drink', medkit: 'lid', pills: 'rattle', gum: 'eat', choco: 'eat', chips: 'eat', pizza: 'eat', doner: 'eat' }[id];
    app.audio?.play(snd || 'eat'); if (id === 'energy') setTimeout(() => app.audio?.play('drink'), 350);
    if ((id === 'cigs' || id === 'cigar') && aid === this.myAid()) { this.viewUntil = this.now() + (id === 'cigar' ? 14 : 9); this.viewKind = id === 'cigar' ? 'v_cigar' : 'v_cig'; }
  }
  // ======================================================== Hinweiszeile
  _prompt(ia, P) {
    const st = this.aimed(ia); if (!st) return false;
    const d = this._def(st), t = this.app.t, S = this.S || { stock: {} }, top = ia.hand[ia.hand.length - 1];
    P.title = t('cons.st.' + d.id);
    if (d.id === 'dart') { const D = this.dartOf(this._actor()); P.sub = t('cons.dart.' + D.mode) + ' · ' + this._dartLine(D); P.keys.push(['E', t('cons.dart.key.mode')]); if (this._atOche(ia)) P.keys.push(['LMB', ia.hand.length ? t('cons.dart.hands') : t('cons.dart.key.throw')]); else P.sub += ' · ' + t('cons.dart.toLine'); return true; }
    if (top?.key.startsWith('r:')) { const ok = REFILL[top.key.slice(2)].at === d.id; P.keys.push(['E', ok ? t('cons.key.refill') : t('cons.key.wrongRefill')]); }
    const ware = this._pick(st, ia), X = CONSUME[ware];
    const stock = d.stock ? ' · ' + t('cons.stock', { n: S.stock[ware] ?? 0, cap: X.stock }) : '';
    P.sub = t('cons.name.' + ware) + ' · ' + t('cons.eff.' + X.buff) + stock;
    if (!top?.key.startsWith('r:')) P.keys.push(['E', X.buy ? t('cons.key.buy', { n: X.buy }) : t(d.brew ? 'cons.key.brew' : 'cons.key.take')]);
    if (d.stock && (S.stock[ware] ?? 0) <= 0) P.sub += ' · ' + t('cons.emptyHint');
    return true;
  }
  _promptAdd(ia, P) {
    const top = ia.hand[ia.hand.length - 1]; if (!top?.key.startsWith('f:') || ia.carry) return;
    const id = top.key.slice(2); P.keys.unshift(['F', this.app.t(id === 'pizza' ? 'cons.key.slice' : 'cons.key.eat.' + CONSUME[id].buff)]);
  }
  // ======================================================== Dart
  dartOf(aid) { const S = this.S; const D = (S.dart[aid] ||= { mode: '501', left: DART.start, tgt: 1, at: [], n: 0, games: 0, best501: null, bestClock: null }); D.at ||= []; return D; }
  _dartLine(D) { return D.mode === '501' ? this.app.t('cons.dart.left', { n: D.left, d: D.n }) : this.app.t('cons.dart.tgt', { n: D.tgt > 20 ? 'Bull' : D.tgt, d: D.n }); }
  _dartMode(aid) {
    const D = this.dartOf(aid); D.mode = D.mode === '501' ? 'clock' : '501'; D.left = DART.start; D.tgt = 1; D.at = []; D.end = null; D.n = 0;
    this.app.ui?.toast(this.app.t('cons.dart.new.' + D.mode), 'info'); this.app.audio?.play('click');
  }
  _board() {
    const st = this.st.dart; if (!st) return null; const m = st.marks.m_face, o = st.obj; o.updateMatrixWorld(true);
    const c = (m ? m.p.clone() : new THREE.Vector3(0, 1.73, .065)).applyMatrix4(o.matrixWorld), n = new THREE.Vector3(0, 0, 1).applyQuaternion(o.quaternion), rt = new THREE.Vector3(1, 0, 0).applyQuaternion(o.quaternion);
    return { c, n, rt, up: UP, st };
  }
  // Steht der Spieler hinter der Linie (bis 1 m dahinter, seitlich ±0,7 m)?
  _atOche(ia) {
    const B = this._board(); if (!B) return false; const p = this.app.player.pos;
    const d = _v.subVectors(p, B.c).setY(0), along = d.dot(B.n), side = Math.abs(d.dot(B.rt));
    return along >= DART.oche - .12 && along <= DART.oche + 1.1 && side < .7;
  }
  _primary(ia) {
    const st = this.aimed(ia); if (!st || this._def(st).id !== 'dart' || !this._atOche(ia)) return false;
    if (ia.hand.length || ia.carry) { this.app.ui?.toast(this.app.t('cons.dart.hands'), 'bad'); return true; }
    const aid = this._actor(), D = this.dartOf(aid), now = this.now();
    if (D.end != null) { if (now - D.end < DART_CLEAR) return true; D.at = []; D.end = null; }   // Durchgang vorbei: erst Pfeile holen
    if (D.at.length && now - D.at[D.at.length - 1].t < .45) return true;      // nicht schneller als ein Wurf je 0,45 s
    const B = this._board(), o = ia.origin || this.app.camera.position, dir = ia.dir || this.app.camera.getWorldDirection(_w);
    const den = dir.dot(B.n); if (den > -.05) return true;
    const tt = _v.subVectors(B.c, o).dot(B.n) / den, hit = o.clone().addScaledVector(dir, tt), rel = hit.sub(B.c);
    let x = rel.dot(B.rt), y = rel.y;
    const sg = DART_SIGMA * this.fx('spread', aid, 1) * (this.has('whisky', aid) && !this.has('sober', aid) ? 1.6 : 1), seed = now * 13.7 + D.n * 3.1 + aid;
    x += gauss(seed) * sg; y += gauss(seed + 5.5) * sg;
    this.dartThrow(aid, x, y, o);
    return true;
  }
  // Wurf werten (Host): x/y in m auf der Scheibe → Treffer
  // Durchgang = bis 3 Pfeile; D.end = Zeit, zu der er endete (3 Pfeile, überworfen, gewonnen) → danach DART_CLEAR s Pfeile holen
  dartThrow(aid, x, y, from = null) {
    const D = this.dartOf(aid), now = this.now(), h = dartScore(x, y), app = this.app, t = app.t;
    if (D.end != null) { D.at = []; D.end = null; }
    if (!D.at.length) D.turn0 = D.left;
    const rec = { x: +x.toFixed(4), y: +y.toFixed(4), t: +now.toFixed(2), n: h.n, mul: h.mul, seg: h.seg };
    if (from) rec.o = [+from.x.toFixed(2), +from.y.toFixed(2), +from.z.toFixed(2)];
    D.at.push(rec); D.n++;
    let msg = h.ring === 'miss' || h.ring === 'out' ? t('cons.dart.miss') : h.seg === 25 ? (h.n === 50 ? 'BULLSEYE!' : '25') : (h.mul === 3 ? 'T' : h.mul === 2 ? 'D' : '') + h.seg;
    if (D.mode === '501') {
      const r = dart501(D.left, h);
      if (r.bust) { msg += ' · ' + t('cons.dart.bust'); D.left = D.turn0 ?? D.left; D.end = now; }
      else D.left = r.left;
      if (r.win) { D.games++; if (!D.best501 || D.n < D.best501) D.best501 = D.n; app.ui?.toast(t('cons.dart.win501', { n: D.n, best: D.best501 }), 'money'); app.audio?.play('level'); app.events?.('dartWin', { aid, mode: '501', n: D.n }); D.left = DART.start; D.n = 0; D.end = now; }
    } else {
      const want = D.tgt > 20 ? 25 : D.tgt;
      if (h.seg === want && h.n > 0) D.tgt += 1;
      if (D.tgt > 21) { D.games++; if (!D.bestClock || D.n < D.bestClock) D.bestClock = D.n; app.ui?.toast(t('cons.dart.winClock', { n: D.n, best: D.bestClock }), 'money'); app.audio?.play('level'); app.events?.('dartWin', { aid, mode: 'clock', n: D.n }); D.tgt = 1; D.n = 0; D.end = now; }
    }
    if (D.at.length >= 3 && D.end == null) D.end = now;
    app.ui?.toast(msg, h.n >= 50 || h.mul === 3 ? 'good' : 'info');
    app.audio?.play('whoosh', { vol: .4 }); setTimeout(() => app.audio?.play('dart', { vol: h.ring === 'miss' ? .5 : 1 }), DART_FLY * 1000);
    app.events?.('dart', { aid, n: h.n, mul: h.mul, seg: h.seg });
    if (D.games === 0 && D.n === 1) app.firstTime?.('darts');
    return h;
  }
  // Pfeile zeichnen: Spieler-Würfe (aktueller Durchgang) + Personal-Würfe (reine Funktion der Zeit)
  _drawDarts() {
    const B = this._board(), now = this.now(), want = [];
    if (B) {
      for (const D of Object.values(this.S?.dart || {})) if (D.end == null || now - D.end < DART_CLEAR) for (const r of D.at || []) if (r && now >= r.t) want.push(r);
      for (const r of this.S?.staffDarts || []) if (now - r.t < 6 && now >= r.t) want.push(r);
    }
    while (this.darts.length < want.length) { const g = this._dartMesh(this.darts.length % 3); this.app.scene.add(g); this.darts.push(g); }
    this.darts.forEach((g, i) => {
      const r = want[i]; g.visible = !!r; if (!r) return;
      const hit = B.c.clone().addScaledVector(B.rt, r.x).addScaledVector(UP, r.y), miss = Math.hypot(r.x, r.y) > DART.board + .1;
      const tip = hit.clone().addScaledVector(B.n, miss ? -.06 : -.012);   // daneben: steckt in der Wand hinter der Scheibe
      const k = Math.min(1, Math.max(0, (now - r.t) / DART_FLY));
      const o = r.o ? new THREE.Vector3(...r.o) : hit.clone().addScaledVector(B.n, DART.oche).setY(1.55);
      o.addScaledVector(B.rt, .18).y -= .12;
      const p = new THREE.Vector3().lerpVectors(o, tip, k); p.y += Math.sin(k * Math.PI) * .18;
      const dir = k < 1 ? new THREE.Vector3().lerpVectors(o, tip, Math.min(1, k + .05)).sub(p).add(_v.set(0, Math.cos(k * Math.PI) * .03, 0)) : B.n.clone().negate().add(_v.set(0, -.12, 0)).add(B.rt.clone().multiplyScalar(((r.x * 37) % .1) - .05));
      g.position.copy(p); g.lookAt(p.clone().add(dir.normalize()));
    });
  }
  _dartMesh(i) {
    const name = ['v_dart', 'v_dart_b', 'v_dart_y'][i], g = new THREE.Group(), src = A.has(name) ? A.bodyGroup(name) : null;
    if (src) for (const m of src.children) { const c = new THREE.Mesh(m.geometry, m.material); c.castShadow = true; g.add(c); }
    else { const m = new THREE.Mesh(new THREE.CylinderGeometry(.003, .003, .15, 6), new THREE.MeshStandardMaterial({ color: 0xcc2222 })); m.rotation.x = Math.PI / 2; m.position.z = -.075; g.add(m); }
    // Modell: Spitze im Ursprung, Körper entlang Blender +y = three −z → lookAt dreht +z zum Ziel: umdrehen
    const w = new THREE.Group(); g.rotation.y = Math.PI; w.add(g); w.userData.noBatch = true; return w;
  }
  // ======================================================== Lieferdienst
  orderFood(kind, n = 1) {
    const X = CONSUME[kind], app = this.app, S = this.S; if (!X || X.from !== 'delivery' || !S) return { ok: false, err: 'x' };
    n = Math.max(1, Math.min(4, Math.floor(n) || 1));
    if ((S.ord || []).length >= 2) return { ok: false, err: 'busy' };
    const cost = X.buy * n + DELIVERY.fee; if (!app.eco.spend(cost, 'consume')) return { ok: false, err: 'money' };
    const o = { id: S.nid++, kind, n, at: Math.round(this.now() + DELIVERY.eta) };
    S.ord.push(o); app.ui?.toast(app.t('cons.t.ordered', { name: app.t('cons.name.' + kind), n: DELIVERY.eta }), 'info');
    app.events?.('foodOrder', { kind, n });
    return { ok: true, order: o };
  }
  _courierRoute() {
    const W = this.app.world.spots, d = W.spot_door_yard, tb = W.spot_cake || W.spot_radio_break;
    const door = d ? d.p : new THREE.Vector3(16.15, 0, -10.25), table = tb ? tb.p : new THREE.Vector3(-13.9, 0, 3.6);
    // Roller parkt auf dem Asphalt vor der Personentür (Front nach −z); Wege siehe _scootPath
    const scoot = [door.x + 5.25, door.z - .35], park = [scoot[0] - .7, scoot[1]], out = [door.x + .9, door.z], inn = [door.x - 1.2, door.z];
    const stand = [table.x + .95, table.z - .65];
    return { scoot, park, pts: [[...park, 0], [...out, 0], [...inn, 0], [...stand, 2.2], [...inn, 0], [...out, 0], [...park, 0]], table, door };
  }
  _deliveryTick() {
    const S = this.S, app = this.app, now = this.now(), V = app.evVisit; if (!S || !V) return;
    for (const o of [...S.ord]) {
      if (now < o.at) continue;
      if (!o.track) {
        const R = this._courierRoute(); o.track = makeTrack(app, R.pts.map(p => [p[0], p[1], p[2]])); o.t0 = Math.round(now * 10) / 10;
        o.drop = o.track.findIndex(p => p[2] >= 2); o.dur = trackDur(o.track, 1.5);
        V.add({ id: 'courier_' + o.id, kit: 'courier', track: o.track, t0: o.t0, spd: 1.5, acts: { [o.drop]: 'reach' }, look: { [o.drop]: [R.table.x, R.table.z] }, say: app.t('cons.courier.say') });
        app.ui?.toast(app.t('cons.t.arrive'), 'info'); app.audio?.play('bell');
      }
      const r = trackAt(o.track, now - o.t0, 1.5);
      if (!o.dropped && r.i >= o.drop && !r.moving) {
        o.dropped = true; const R = this._courierRoute();
        for (let i = 0; i < o.n; i++) { const it = app.items.create('f:' + o.kind); app.items.free(it, new THREE.Vector3(R.table.x + (i % 2) * .05 - .02, .82 + i * .06, R.table.z + .1 - (i % 2) * .05), new THREE.Quaternion().setFromAxisAngle(UP, .2 * i)); }
        app.audio?.play('put'); app.ui?.toast(app.t('cons.t.delivered', { name: app.t('cons.name.' + o.kind) }), 'good');
      }
      if (r.done) { V.remove('courier_' + o.id); S.ord = S.ord.filter(x => x !== o); }
    }
  }
  // Roller im Hof + Pizzakarton beim Kurier (Darstellung, alle Clients)
  // Rollerweg (Spielkoordinaten): durch die Hofeinfahrt (x 42, dort fahren auch die Lkw), südlich an den Lkw-Stellplätzen vorbei (z −7,8),
  // Bogen zur Personentür, parken. Ab: Wende im Halbkreis, zurück zur Gasse, hinaus. Nur vorwärts. → { pts: [[x, z]…], len: [kumuliert] }
  _scootPath(R, dir) {
    const [px, pz] = R.scoot, CZ = -7.8, arc = (cx, cz, r, a0, a1, n = 8) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + Math.cos(a) * r, cz + Math.sin(a) * r]; });
    let pts;
    if (dir === 'in') pts = [[62, -6.4], [50, -7.0], [44, CZ], [px + .8, CZ], ...arc(px + .8, CZ - .8, .8, Math.PI / 2, Math.PI).slice(1), [px, pz]];
    else pts = [[px, pz], ...arc(px + .6, pz, .6, Math.PI, 2 * Math.PI).slice(1), [px + 1.2, CZ - .8], ...arc(px + 2, CZ - .8, .8, Math.PI, Math.PI / 2).slice(1), [44, CZ], [50, -7.0], [62, -6.4]];
    const len = [0]; for (let i = 1; i < pts.length; i++) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
    return { pts, len };
  }
  _alongPath(P, d) {   // Lage nach Strecke d → { x, z, h }
    const { pts, len } = P, L = len[len.length - 1]; d = Math.max(0, Math.min(L, d));
    let i = 1; while (i < pts.length - 1 && len[i] < d) i++;
    const a = pts[i - 1], b = pts[i], k = (d - len[i - 1]) / Math.max(1e-6, len[i] - len[i - 1]);
    return { x: a[0] + (b[0] - a[0]) * k, z: a[1] + (b[1] - a[1]) * k, h: Math.atan2(b[0] - a[0], b[1] - a[1]) };
  }
  _deliveryView() {
    const S = this.S, now = this.now(), o = S?.ord?.find(x => now >= x.at - SCOOT_T);
    if (!o) { if (this.scooter) this.scooter.visible = false; return; }
    if (!this.scooter) { this.scooter = this.app.world._meshOf('p_scooter') || new THREE.Group(); this.scooter.userData.noBatch = true; this.app.scene.add(this.scooter); }
    const R = this._courierRoute(), t0 = o.at, t1 = (o.t0 ?? o.at) + (o.dur ?? 40);
    const inK = Math.min(1, Math.max(0, (now - (t0 - SCOOT_T)) / SCOOT_T)), outK = Math.min(1, Math.max(0, (now - t1) / SCOOT_T));
    const e = k => k * k * (3 - 2 * k), P = this._scootPath(R, outK > 0 ? 'out' : 'in'), L = P.len[P.len.length - 1];
    const q = this._alongPath(P, outK > 0 ? L * e(outK) : L * e(inK)), p = new THREE.Vector3(q.x, 0, q.z);   // Modell-Front = +z → Drehung = Fahrtrichtung
    this.scooter.position.copy(p); this.scooter.rotation.y = q.h; this.scooter.visible = outK < 1;
    const moving = inK < 1 || outK > 0;
    if (moving && (this._mopedT = (this._mopedT ?? 0) - (this._dt || .016)) <= 0 && this.app.camera.position.distanceTo(p) < 30) { this._mopedT = .9; this.app.audio?.play('moped', { vol: Math.max(.15, 1 - this.app.camera.position.distanceTo(p) / 30) }); }
    // Karton am Kurier, bis er abgestellt ist
    const fig = this.app.evVisit?.fig('courier_' + o.id);
    if (fig) {
      const U = fig.obj.userData;   // Karton vor dem Bauch (Tragemarke wie beim Personal), Arme in Tragehaltung, bis er abgestellt ist
      if (!U.box) { const b = A.has('food_' + o.kind) ? A.kindMesh(A.kind('f:' + o.kind)) : null; if (b) { b.userData.noBatch = true; (fig.carryGrp || fig.obj).add(b); if (!fig.carryGrp) b.position.set(0, 1.02, .32); U.box = b; } }
      if (U.box) U.box.visible = !o.dropped;
      fig.carry.length = 0; if (!o.dropped) fig.carry.push(U.box);
    }
  }
  // ======================================================== Personal: Nachfüllen + Pause
  _staffRefill(w) {
    if (w.role !== 'stocker') return null;
    const S = this.S, staff = this.app.staff; if (!S) return null;
    for (const it of this.app.items.map.values()) {
      if (it.state !== 'free' || !it.key.startsWith('r:') || staff._isRes('i' + it.id, w) || !staff._settled(it)) continue;
      const r = REFILL[it.key.slice(2)], st = this.st[r?.at]; if (!st) continue;
      if (r.at === 'humidor' && !this.app.vault?.doorOpen?.()) continue;   // Geheimraum zu: nicht verraten
      const full = Object.entries(r.fill).every(([ware]) => (S.stock[ware] ?? 0) >= (CONSUME[ware].stock || 0)); if (full) continue;
      staff._res('i' + it.id, w);
      return { kind: 'refill', gen: this._jobRefill(w, it, r.at) };
    }
    return null;
  }
  *_jobRefill(w, it, id) {
    const staff = this.app.staff; w.task = 'store'; w.taskArg = this.app.t('cons.st.' + id);
    yield* staff._collect(w, [it]); if (!w.carry.includes(it)) return;
    const st = this.st[id], sp = this._standOf(st); if (!st || !sp) return;
    if (!(yield* staff._go(w, sp, { face: st.obj.position }))) return;
    yield* staff._act(w, 'reach', 1.1, { h: Math.min(1.7, st.obj.position.y + .9) });
    staff._fromCarry(w, it); this.app.items.remove(it); this.refill(id, it.key);
  }
  _standOf(st) {
    if (!st) return null; const m = st.marks.m_stand, o = st.obj; o.updateMatrixWorld(true);
    const p = m ? m.p.clone().applyMatrix4(o.matrixWorld).setY(0) : o.position.clone().add(_v.set(0, 0, .8).applyQuaternion(o.quaternion)).setY(0);
    if (st.cons === 'dart') { const B = this._board(); if (B) p.copy(B.c).addScaledVector(B.n, DART.oche + .25).setY(0); }
    const nav = this.app.staff?.nav, q = nav?.nearFree?.(p, .26, 1.4); return q || p;
  }
  _staffBreak(w) {
    const now = this.now(), nx = this.nextBreak.get(w.id);
    if (nx == null) { this.nextBreak.set(w.id, now + BREAK_EVERY[0] * .5 + rnd(w.id * 7.3) * 60); return null; }
    if (now < nx) return null;
    this.nextBreak.set(w.id, now + BREAK_EVERY[0] + rnd(now + w.id) * (BREAK_EVERY[1] - BREAK_EVERY[0]));
    const opts = ['coffee', 'water', 'vend_cig', 'vend_drink', 'vend_snack', 'dart'].filter(id => this.st[id] && !this.app.staff.workers.some(o => o !== w && o.consAt === id));
    if (!opts.length) return null;
    const id = opts[Math.floor(rnd(now * 3.3 + w.id) * opts.length)];
    return { kind: 'break', gen: this._jobBreak(w, id) };
  }
  *_jobBreak(w, id) {
    const staff = this.app.staff, st = this.st[id], sp = this._standOf(st); if (!st || !sp) return;
    w.task = 'idle'; w.taskArg = ''; w.consAt = id;
    try {
      const look = id === 'dart' ? this._board()?.c : st.obj.position;
      if (!(yield* staff._go(w, sp, { face: look }))) return;
      if (look) yield* staff._face(w, look);
      if (id === 'dart') {
        for (let k = 0; k < 3; k++) {
          yield* staff._act(w, 'throw', .5);
          const now = this.now(), sg = .05, x = gauss(now * 7.1 + w.id) * sg, y = gauss(now * 3.9 + k) * sg, o = w.pos.clone().setY(1.55);
          (this.S.staffDarts ||= []).push({ x: +x.toFixed(4), y: +y.toFixed(4), t: +now.toFixed(2), o: [o.x, o.y, o.z] }); this.S.staffDarts = this.S.staffDarts.slice(-6);
          this.app.audio?.play('dart', { vol: .5 });
          yield* staff._act(w, 'reach', .4, { h: 1.6 });
        }
        yield* staff._act(w, 'coffee', 1.5);
        return;
      }
      yield* staff._act(w, 'reach', .9, { h: id === 'coffee' ? 1.1 : 1.2 });
      this.anim[id] = { t0: this.now(), until: this.now() + (SDEF[id].brew || 1.2), ware: SDEF[id].give[0] };
      if (SDEF[id].vend) this.app.audio?.play('vend', { vol: .4 });
      yield* staff._act(w, id === 'vend_cig' ? 'smoke' : id === 'coffee' ? 'coffee' : 'sip', 6 + rnd(w.id + this.now()) * 4);
    } finally { w.consAt = null; }
  }
  // ======================================================== Laptop-Tab „Pause“
  act(n, k) {
    if (n === 'food') return this.orderFood(String(k));
    if (n === 'refill') return this.app.order ? this.app.order({ ['r:' + k]: 1 }) : this.app.eco.order({ ['r:' + k]: 1 });
    return { ok: false, err: 'x' };
  }
  renderTab() {
    const app = this.app, t = app.t, S = this.S || { stock: {}, ord: [] }, eco = app.eco, now = this.now(), esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const img = k => { const u = app.icons?.get?.(k); return u ? `<img src="${u}" alt="">` : ''; };
    const food = ['pizza', 'doner'].map(k => `<div class="cp-card">${img('f:' + k)}<b>${esc(t('cons.name.' + k))}</b><small>${esc(t('cons.eff.' + CONSUME[k].buff))}</small>
      <button class="btn hz sm" data-act="consAct" data-n="food" data-k="${k}">${esc(t('cons.tab.order', { n: CONSUME[k].buy + DELIVERY.fee }))}</button></div>`).join('');
    const ord = (S.ord || []).map(o => `<div class="cp-ord">${esc(t('cons.name.' + o.kind))} · ${o.at > now ? esc(t('cons.tab.eta', { n: Math.max(0, Math.round(o.at - now)) })) : esc(t('cons.tab.onWay'))}</div>`).join('');
    const rows = Object.entries(REFILL).map(([id, r]) => {
      const st = this.st[r.at], wares = Object.keys(r.fill), lock = r.need && !eco.has(r.need), lvl = r.lvl > eco.level();
      const have = wares.map(w => `${esc(t('cons.name.' + w))} ${S.stock[w] ?? 0}/${CONSUME[w].stock}`).join(' · ');
      return `<tr><td>${img('r:' + id)}</td><td><b>${esc(t('cons.st.' + r.at))}</b><small>${st ? have : esc(t(lock ? 'cons.tab.needUp' : 'cons.tab.noSt', { up: t('up.' + r.need) }))}</small></td>
        <td><button class="btn sm" data-act="consAct" data-n="refill" data-k="${id}" ${lock || lvl ? 'disabled' : ''}>${esc(t('cons.tab.refill', { n: r.buy }))}</button></td></tr>`;
    }).join('');
    const B = this.active(this.myAid()).filter(b => !BUFFS[b.n]?.hidden).map(b => `<span class="cp-buff ${b.bad ? 'bad' : ''}">${esc(t('cons.buff.' + b.n))} ${Math.ceil(b.left)} s</span>`).join('') || `<small>${esc(t('cons.tab.noBuff'))}</small>`;
    const D = this.dartOf(this.myAid());
    return `<div class="tab-pause"><h2>${esc(t('cons.tab.title'))}</h2>
      <section><h3>${esc(t('cons.tab.food'))}</h3><div class="cp-food">${food}</div>${ord}</section>
      <section><h3>${esc(t('cons.tab.stock'))}</h3><table class="cp-t">${rows}</table><small>${esc(t('cons.tab.stockHint'))}</small></section>
      <section><h3>${esc(t('cons.tab.me'))}</h3><div class="cp-buffs">${B}</div></section>
      <section><h3>${esc(t('cons.tab.dart'))}</h3><small>${esc(t('cons.tab.dartBest', { a: D.best501 ?? '–', b: D.bestClock ?? '–', g: D.games || 0 }))}</small></section></div>`;
  }
  _css() {
    if (document.getElementById('cons-css')) return;
    const s = document.createElement('style'); s.id = 'cons-css';
    s.textContent = `
.h-buffs{display:flex;flex-wrap:wrap;gap:5px;max-width:300px}
.h-buffs .hb{position:relative;display:flex;align-items:center;gap:6px;padding:3px 9px 5px 4px;background:rgba(16,18,20,.74);border-left:3px solid #6fcf7a;font:700 13px var(--cond);color:#f3efe4;letter-spacing:.02em}
.h-buffs .hb.bad{border-left-color:#e2554b}
.h-buffs .hb img{width:26px;height:26px;object-fit:contain}
.h-buffs .hb small{font:600 12px var(--cond);color:var(--muted);font-variant-numeric:tabular-nums}
.h-buffs .hb i{position:absolute;left:0;right:0;bottom:0;height:2px;background:rgba(255,255,255,.12)}
.h-buffs .hb i b{display:block;height:100%;background:#6fcf7a}
.h-buffs .hb.bad i b{background:#e2554b}
.h-dart{padding:4px 10px;background:rgba(16,18,20,.74);border-left:3px solid #ffd34d;font:700 15px var(--cond);color:#f3efe4}
.h-dart small{display:block;font:600 11px var(--cond);letter-spacing:.18em;text-transform:uppercase;color:var(--muted)}
.h-dart u{text-decoration:none;display:inline-block;min-width:34px;margin-right:4px;padding:0 4px;background:rgba(255,255,255,.08);text-align:center}
.tab-pause section{margin:0 0 14px}
.tab-pause .cp-food{display:flex;gap:12px}
.tab-pause .cp-card{display:grid;gap:4px;justify-items:start;padding:8px 10px;background:rgba(255,255,255,.05);min-width:200px}
.tab-pause .cp-card img,.tab-pause .cp-t img{width:44px;height:44px;object-fit:contain}
.tab-pause .cp-t td{padding:3px 8px;vertical-align:middle}
.tab-pause .cp-t small{display:block;opacity:.75}
.tab-pause .cp-ord{margin-top:6px;color:#ffd34d}
.tab-pause .cp-buffs{display:flex;gap:6px;flex-wrap:wrap}
.tab-pause .cp-buff{padding:2px 8px;background:rgba(111,207,122,.18)} .tab-pause .cp-buff.bad{background:rgba(226,85,75,.2)}`;
    document.head.appendChild(s);
  }
  // ======================================================== pro Schritt (Host) / pro Bild (alle)
  update(dt) {
    if (!this.app.eco || this.app.coop?.guest) return;
    const now = this.now();
    for (const p of [...this.pend]) if (now >= p.t) { this.pend.splice(this.pend.indexOf(p), 1); try { p.fn(); } catch (e) { console.error('[consume]', e); } }
    this._deliveryTick();
    const S = this.S; if (S) S.staffDarts = (S.staffDarts || []).filter(r => now - r.t < 8);
  }
  frame(dt) {
    const app = this.app; if (!app.eco) return;
    this.clock += dt; this._dt = dt;
    const aid = this.myAid(), now = this.now(), pl = app.player;
    // Spielfigur: Tempo, Schwanken, Zittern
    if (pl?.fx) {
      const whisky = this.has('whisky', aid) && !this.has('sober', aid), jit = this.has('jitter', aid);
      pl.fx.speed = this.fx('speed', aid, 1); pl.fx.run = this.fx('run', aid, 1); pl.fx.t = this.clock;
      pl.fx.sway += ((whisky ? 1 : 0) - pl.fx.sway) * Math.min(1, dt * .8); pl.fx.shake += ((jit ? 1 : 0) - pl.fx.shake) * Math.min(1, dt * 2);
      // Husten beim Sprint (Zigarette, ohne Wasser): alle paar Sekunden, kurz langsamer
      if (this.has('cig', aid) && !this.has('nocough', aid) && pl.running) {
        this.coughT -= dt; if (this.coughT <= 0) { this.coughT = 3.5 + Math.random() * 3; app.audio?.play('cough'); pl.kick = Math.min(1.2, (pl.kick || 0) + .4); this._coughUntil = this.clock + .8; app.firstTime?.('cough'); }
      } else this.coughT = Math.max(this.coughT, .6);
      if (this._coughUntil > this.clock) pl.fx.run *= .55;
    }
    if ((this._retry -= dt) <= 0) { this._retry = 1; const E = app.eco; if ((E.has('humidor') && !this.st.humidor && app.vault?.room) || (E.has('shop') && !this.st.gum && app.world.spots.spot_shop_counter)) this.refresh(); }
    this._animStations(dt, now);
    this._drawDarts();
    this._deliveryView();
    this._smokeView(dt, now);
    this._hud(now, aid);
    if (this._stockSeen !== JSON.stringify(this.S?.stock)) { this._stockSeen = JSON.stringify(this.S?.stock); this._stockView(); }
  }
  // Klappen, Türen, Dampf, Licht der Stationen (aus anim[id] bzw. Zeit)
  _animStations(dt, now) {
    for (const [id, st] of Object.entries(this.st)) {
      if (!st) continue; const a = this.anim[id], P = st.parts, k = a ? (now - a.t0) / Math.max(.3, a.until - a.t0 + 1.4) : 2, on = k >= 0 && k < 1;
      const swing = on ? Math.sin(Math.min(1, k * 1.25) * Math.PI) : 0;
      const rot = (g, axis, ang) => { if (!g) return; g.quaternion.copy(g.userData.rest).multiply(_q.setFromAxisAngle(axis, ang)); };
      if (P.flap) rot(P.flap, AXX, -1.05 * swing);
      if (P.door) rot(P.door, AXZ, (+P.door.userData.ud?.open || 1.5) * swing);
      if (P.lid) rot(P.lid, AXX, (+P.lid.userData.ud?.open || -1.1) * swing);
      if (id === 'coffee' && on && k < .7 && this.app.fx && (this._stT = (this._stT || 0) - dt) <= 0) {
        this._stT = .12; const m = st.marks.m_steam; if (m) { const p = m.p.clone().applyMatrix4(st.obj.matrixWorld); this.app.fx.emit?.('steam', p, { v: [(Math.random() - .5) * .05, .25, (Math.random() - .5) * .05], s0: .02, s1: .12, life: 1.1 }); }
      }
      if (id === 'water' && P.water) { const S = this.S; P.water.scale.set(1, .55 + .45 * (.5 + .5 * Math.sin((S?.n?.water || 0) * 1.7)), 1); }
    }
  }
  // Zigarette/Zigarre in der Ansicht (unten rechts) mit Glut und Rauch
  _smokeView(dt, now) {
    const app = this.app, on = now < this.viewUntil;
    if (on && !this.view) {
      const name = this.viewKind || 'v_cig', src = A.has(name) ? A.bodyGroup(name) : null, g = new THREE.Group();
      if (src) for (const m of src.children) g.add(new THREE.Mesh(m.geometry, m.material));
      const em = A.partNodes(name)?.ember; if (em) { const e = A.nodeGroup(em); g.add(e); }
      g.position.set(.17, -.16, -.34); g.rotation.set(.15, -.9, .25); g.userData.noBatch = true; app.camera.add(g); this.view = g; this.view.userData.kind = name;
    }
    if (this.view && (!on || this.view.userData.kind !== (this.viewKind || 'v_cig'))) { this.view.removeFromParent(); this.view = null; this.viewByHand = false; return; }
    if (!this.view) return;
    const left = this.viewUntil - now;
    if (!this.viewByHand) this.view.position.y = -.16 - Math.max(0, .6 - left) * .4 + Math.sin(this.clock * 1.3) * .004;   // ohne eigene Hände: feste Lage unten rechts (sonst hält hands.js sie zwischen den Fingern)
    if (!this.view.visible) return;
    if ((this.puffT -= dt) <= 0 && app.fx) {
      this.puffT = .35 + Math.random() * .3; const p = new THREE.Vector3(-.045, 0, 0).applyMatrix4(this.view.matrixWorld);
      app.fx.emit?.('puff', p, { v: [(Math.random() - .5) * .04, .18, (Math.random() - .5) * .04], s0: .015, s1: .14, life: 1.6, a: .18, col: [.8, .8, .82] });
    }
  }
  _hud(now, aid) {
    const ui = this.app.ui; if (!ui?.$) return;
    if (!this.hudEl) { const tl = ui.$('.hud-tl'); if (!tl) return; this.hudEl = document.createElement('div'); this.hudEl.className = 'h-buffs'; tl.appendChild(this.hudEl); this.dartEl = document.createElement('div'); this.dartEl.className = 'h-dart'; this.dartEl.hidden = true; tl.appendChild(this.dartEl); }
    const list = this.active(aid, now).filter(b => !BUFFS[b.n]?.hidden);
    const key = list.map(b => b.n + ':' + Math.ceil(b.left)).join('|');
    if (key !== this.hudKey) {
      this.hudKey = key; const t = this.app.t;
      this.hudEl.innerHTML = list.map(b => {
        const ware = Object.entries(CONSUME).find(([, x]) => x.buff === b.n)?.[0], u = ware ? this.app.icons?.get?.('f:' + ware) : null, tot = Math.max(1, b.to - b.from);
        return `<div class="hb ${b.bad ? 'bad' : ''}">${u ? `<img src="${u}" alt="">` : ''}<span>${t('cons.buff.' + b.n)}</span><small>${fmtT(b.left)}</small><i><b style="width:${Math.max(0, Math.min(100, b.left / tot * 100)).toFixed(1)}%"></b></i></div>`;
      }).join('');
    }
    // Dart-Anzeige, solange man hinter der Linie steht
    const D = this.S?.dart?.[aid], at = this.st.dart && this._atOche(this.app.interact);
    this.dartEl.hidden = !(at && D) && !(D && D.at?.length && now - D.at[D.at.length - 1].t < 4);
    if (!this.dartEl.hidden && D) {
      const t = this.app.t, hits = (D.at || []).map(r => `<u>${r.n ? (r.seg === 25 ? (r.n === 50 ? 'BULL' : '25') : (r.mul === 3 ? 'T' : r.mul === 2 ? 'D' : '') + r.seg) : '·'}</u>`).join('');
      const html = `<small>${t('cons.dart.' + D.mode)}</small>${this._dartLine(D)} ${hits}`;
      if (html !== this._dartHtml) { this._dartHtml = html; this.dartEl.innerHTML = html; }
    }
  }
  clear() {
    this.pend = []; this.anim = {}; this.slices.clear(); this.nextBreak.clear(); this.viewUntil = 0;
    if (this.view) { this.view.removeFromParent(); this.view = null; this.viewByHand = false; }
    for (const g of this.darts) g.parent?.remove(g); this.darts = [];
    if (this.scooter) this.scooter.visible = false;
  }
  // ---------- Tests ----------
  state() {
    const S = this.S || {}, aid = this.myAid();
    return { placed: Object.fromEntries(STATIONS.map(d => [d.id, !!this.st[d.id]])), stock: { ...(S.stock || {}) }, buffs: this.active(aid).map(b => b.n), ord: (S.ord || []).length,
      fx: { speed: this.fx('speed', aid), run: this.fx('run', aid), spread: this.fx('spread', aid), dmg: this.fx('dmg', aid), hand: this.fx('hand', aid, 0), work: this.fx('work', aid) },
      dart: S.dart?.[aid] ? { mode: S.dart[aid].mode, left: S.dart[aid].left, n: S.dart[aid].n, at: (S.dart[aid].at || []).length } : null,
      pos: Object.fromEntries(Object.entries(this.st).filter(([, s]) => s).map(([k, s]) => [k, s.obj.position.toArray().map(v => +v.toFixed(2))])) };
  }
}
const fmtT = s => { s = Math.max(0, Math.ceil(s)); return s >= 60 ? `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}` : `${s}s`; };
