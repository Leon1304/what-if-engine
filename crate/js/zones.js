// Hallenzonen (Bauzäune), Anbau Halle 2 + Galerie, Hochregale, Regal-Etiketten (L), Werkzeuge (Druckluft, Mod-Lehre) – Modul (app.use).
// Siehe crate/AUSBAU.md und die Haken in main.js.
//
// GEMEINSAME FACH-API (von automation.js und staff.js benutzt – Namen/Rückgaben nicht ändern):
//   slots()            → [{ id, kind:'rack'|'hrack', st, mark, label (Warenschlüssel inkl. Mods als kindId oder null), p (Boden-Mitte, Welt), q, area:{w,d,h}, front (Vector3, Bedienseite) }]
//   slot(id)           → ein Fach oder null
//   itemsIn(id)        → freie Ware, deren Mitte im Fach liegt
//   stock()            → { kindId: anzahl } aller freien Ware in Fächern (für Nachbestellung/Packroboter) – inkl. Holzkisten (woodcrate.js, Fach-id 'wc:<id>')
//   findFor(key, mods) → Fach-ids mit passender Ware (Etikett zuerst), sortiert nach Menge
//   placeInto(id, it)  → Ware ordentlich ins Fach legen (ordnet alle Teile im Fach neu); false, wenn voll
//   labelSlot(id, kindId|null)
// Weitere Helfer: slotAt(point) (Fach an einem Weltpunkt) · fenceCount(zone) · hall2Open()
//
// Zustand liegt komplett in eco (Ausbauten, S.labels) → save() bleibt leer, alte Spielstände laden unverändert.
import * as THREE from 'three';
import * as A from './assets.js';
import { kindId, slotKind } from './assets.js';
import { pack } from './layout.js';
import { UPGRADES, ZONES, MODS, fitsMod, needsOf } from './data.js';
import { itemName } from './interact.js';
import { getLang } from './i18n.js';
import { AutoTidy, moving } from './tidy.js';

const UP = new THREE.Vector3(0, 1, 0), X = new THREE.Vector3(1, 0, 0);
const _q = new THREE.Quaternion(), _pv = new THREE.Vector3(), _c = new THREE.Vector3();
const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
const yawQ = ry => new THREE.Quaternion().setFromAxisAngle(UP, ry);

// Ersatz-Zaunlinien (x0, z0 → x1, z1), solange hall.glb keine zone_<id>_<n>-Marken hat (three.js: x Ost, z Süd)
const FB_LINES = {
  z_racks: [[-5.0, -11, -5.0, -4.9], [-5.0, -4.9, 1.75, -4.9], [1.75, -4.9, 1.75, -11]],
  z_workshop: [[5.2, 11, 5.2, 8.0], [5.2, 8.0, 11.0, 8.0], [11.0, 8.0, 11.0, 11]],
  z_dock2: [[15.5, 1.75, 10.4, 1.75], [10.4, 1.75, 10.4, -4.3], [10.4, -4.3, 15.5, -4.3]],
  z_dock3: [[15.5, -4.55, 10.6, -4.55], [10.6, -4.55, 10.6, -7.5], [11.2, 11, 11.2, 7.95], [11.2, 7.95, 15.5, 7.95]],
  z_showroom: [[-5.0, 11, -5.0, 8.6], [-5.0, 8.6, 0.4, 8.6], [0.4, 8.6, 0.4, 11]],
  z_range: [[3.5, -7.25, 5.3, -7.25]],
};
// Ersatz-Plätze [x, y, z, ry]
const FB_SPOTS = {
  spot_air: [10.3, 0, 10.4, Math.PI], spot_jig: [5.6, 0, 10.2, Math.PI],
  ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8].map(i => ['spot_hrack_' + i, [19 + (i - 1) * 3.1, 0, -15.5, 0]])),
};
const LABEL_COL = { w: '#2b2d31', k: '#a97a45', m: '#2f5d8a', a: '#5d6b3a' };
// Start-Etiketten (neues Spiel): häufige Stufe-1-Ware, damit man sofort sieht, was wohin gehört; einige Fächer bleiben frei
// (Leon 02.12.2026: 2 breite Fächer je Ebene, Ebene 0 = unten)
const START_LABELS = {
  'rack_1:slot_0_0': 'a:a9', 'rack_1:slot_0_1': 'a:a762', 'rack_1:slot_1_0': 'a:a45', 'rack_1:slot_1_1': 'a:a12',
  'rack_1:slot_2_0': 'm:reddot', 'rack_1:slot_2_1': 'm:comp',
  'rack_2:slot_0_0': 'k:kestrel', 'rack_2:slot_0_1': 'k:brute', 'rack_2:slot_1_0': 'w:kestrel', 'rack_2:slot_1_1': 'w:vexp9', 'rack_2:slot_2_0': 'w:duke45',
};

export class Zones {
  constructor() {
    this.name = 'zones'; this.fences = new Map(); this.anims = []; this.plaques = new Map(); this.placed = []; this.fresh = true;
    this.h2 = null; this.h2open = false; this.galOn = false; this.texCache = new Map(); this.labKey = ''; this.chk = 0; this.lang = getLang(); this.auto = new AutoTidy(); this.watch = new Set(); this.tidyT = 0;
  }
  init(app) {
    this.app = app;
    const busy = () => !!(app.vehicles?.drive || app.vehicles?.push);   // fährt/schiebt → Fahrzeug-Haken hat Vorrang
    app.hooks.push({
      key: (code, ia) => busy() ? false : code === 'KeyL' ? this._keyLabel(ia) : code === 'KeyT' ? this._keyTidy(ia) : false,
      use: ia => !busy() && this._use(ia),
      secondary: ia => !busy() && this._secondary(ia),
      prompt: (ia, P) => !busy() && this._prompt(ia, P),
    });
    app.on?.((name, d) => { if (name === 'upgrade') this._onUpgrade(d?.id); if (name === 'newGame') this.startLabels(); });
  }
  // ---------- Fächer ----------
  // Fächer werden je Spielschritt einmal berechnet (Personal/Roboter fragen sehr oft); dirty() erzwingt Neuberechnung
  slots() {
    const app = this.app, key = app.time;
    if (this._sc && this._sck === key) return this._sc;
    const out = [], labels = app.eco.labels?.() || app.eco.S.labels || {};
    for (const st of app.stations.racks) this._slotsOf(st, 'rack', labels, out);
    for (const st of app.world.byType?.hrack || []) this._slotsOf(st, 'hrack', labels, out);
    // Zusatzfächer (Laden, Laborregale: Stationen 'xshelf'): eigene Liste, Personal/Automaten nutzen sie nicht
    const xs = []; for (const st of app.world.byType?.xshelf || []) this._slotsOf(st, 'xshelf', labels, xs);
    for (const sl of out.concat(xs)) { sl.qi = sl.q.clone().invert(); sl.r = Math.hypot(sl.area.w, sl.area.d, sl.area.h) / 2 + .6; }
    this._sc = out; this._xs = xs; this._sck = key; this._byId = new Map(out.concat(xs).map(sl => [sl.id, sl]));
    return out;
  }
  // Zusatzfächer (Laden, Laborregale) – gleiche Form wie slots()
  xslots() { this.slots(); return this._xs || []; }
  dirty() { this._sc = null; }
  _slotsOf(st, kind, labels, out = []) {
    const pre = kind === 'hrack' ? 'pal_' : 'slot_';
    for (const [n, m] of Object.entries(st.marks)) {
      if (!n.startsWith(pre)) continue;
      const ud = kind === 'rack' ? m.ud : kind === 'xshelf' ? { w: .6, d: .4, h: .35, ...m.ud } : { w: 1.2, d: 1.0, h: 1.0, ...m.ud };
      const w = this.app.world.markWorld(st, n), id = st.spot.replace('spot_', '') + ':' + n;
      if (kind === 'hrack') {   // steht dort eine Palette, liegt die Ware auf ihrer Oberkante
        const pal = this.app.vehicles?.pallets?.find(P => P.obj && P.obj.getWorldPosition(_pv).distanceTo(w.p) < .4);
        if (pal) w.p.y += .144;
        if (this.app.woodcrate?.occupies(w.p)) continue;   // dort steht eine Holzkiste: kein Fach (ihr Inhalt zählt über woodcrate.slots())
      }
      out.push({ id, kind, st, mark: n, label: labels[id] || null, p: w.p, q: w.q, area: { w: +(ud?.w || 1), d: kind === 'rack' ? Math.min(+(ud?.d || .75), .64) : +(ud?.d || .75), h: +(ud?.h || .62), front: kind !== 'hrack' },   // Regal: 4 cm Luft zur Vorderkante   // Regal (Leon 02.12.2026): exakt die Fachfläche, nichts steht über, Fächer überlappen nicht
        front: new THREE.Vector3(0, 0, 1).applyQuaternion(st.obj.quaternion) });
    }
    return out;
  }
  slot(id) { this.slots(); return this._byId.get(id) || this.app.woodcrate?.slot(id) || null; }   // auch Holzkisten 'wc:<id>' (woodcrate.js)
  _inside(s, it) {
    const p = it.pose.p; if (s.r && Math.abs(p.x - s.p.x) > s.r + .7 || Math.abs(p.z - s.p.z) > (s.r || 9) + .7) return false;   // schnell aussortieren
    const c = _c.copy(it.K.center).applyQuaternion(it.pose.q).add(p).sub(s.p).applyQuaternion(s.qi || s.q.clone().invert());
    return Math.abs(c.x) < s.area.w / 2 + .05 && Math.abs(c.z) < s.area.d / 2 + .08 && c.y > -.05 && c.y < s.area.h + .1;
  }
  itemsIn(id) { const s = typeof id === 'string' ? this.slot(id) : id; if (!s) return []; const T = this.app.tote, WC = s.kind === 'wcrate' ? null : this.app.woodcrate; return [...this.app.items.map.values()].filter(it => it.state === 'free' && this._inside(s, it) && !T?.holds(it) && !WC?.holds(it)); }
  // Fächer + Holzkisten (Bestand, Suche nach Ware); slots() selbst bleibt ohne Kisten (dort räumt niemand automatisch ein)
  _stockSlots() { return this.slots().concat(this.app.woodcrate?.slots() || []); }
  stock() {
    const out = {};
    for (const s of this._stockSlots()) for (const it of this.itemsIn(s)) { const k = kindId(it.key, it.mods); out[k] = (out[k] || 0) + 1; }
    return out;
  }
  findFor(key, mods = []) {
    const k = slotKind(key, mods), res = [];
    for (const s of this._stockSlots()) { const n = this.itemsIn(s).filter(it => slotKind(it.key, it.mods) === k).length; if (n) res.push({ id: s.id, n, lab: s.label === k }); }
    return res.sort((a, b) => (b.lab - a.lab) || (b.n - a.n)).map(r => r.id);
  }
  placeInto(id, it) {
    const s = this.slot(id); if (!s) return false;
    const its = this.itemsIn(s).filter(x => x !== it).concat(it);
    if (pack(its.map(x => x.key), s.area).top > s.area.h + .02) return false;
    this.app.stations.lay(s.q, s.p, s.area, its); return true;
  }
  // alte Spielstände (3 Fächer je Ebene): freie Ware jedes Regals dem nächsten neuen Fach zuordnen und ordentlich einräumen;
  // was nicht mehr passt, kommt in ein anderes Fach desselben Regals, sonst auf den Boden vor dem Regal
  relayRacks() {
    const app = this.app, sts = [...app.stations.racks, ...(app.world.byType?.xshelf || []).filter(s => s.name === 'p_rack')];
    const fits = (s, its) => pack(its.map(x => x.key), s.area).top <= s.area.h + .02;
    for (const st of sts) {
      const slots = this._slotsOf(st, st.type === 'xshelf' ? 'xshelf' : 'rack', app.eco.labels?.() || {}); if (!slots.length) continue;
      st.obj.updateMatrixWorld(true);
      const inv = st.obj.quaternion.clone().invert(), loc = v => v.clone().sub(st.obj.position).applyQuaternion(inv), by = new Map(slots.map(s => [s, []])), over = [];
      for (const it of app.items.map.values()) {
        if (it.state !== 'free') continue;
        const c = loc(it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p));
        if (Math.abs(c.x) > 1.65 || Math.abs(c.z) > .55 || c.y < -.05 || c.y > 2.45) continue;
        let best = null, bd = 1e9;
        for (const s of slots) { const l = loc(s.p), d = Math.abs(l.x - c.x) + (c.y < l.y - .08 ? 9 : Math.abs(c.y - l.y) * 2); if (d < bd) { bd = d; best = s; } }
        by.get(best).push(it);
      }
      for (const [s, its] of by) { its.sort((a, b) => (a.key < b.key ? -1 : a.key > b.key ? 1 : 0)); while (its.length && !fits(s, its)) over.push(its.pop()); }
      for (const it of over) { const s = slots.find(x => (!x.label || x.label === slotKind(it.key, it.mods)) && fits(x, by.get(x).concat(it))) || slots.find(x => fits(x, by.get(x).concat(it))); if (s) by.get(s).push(it); else {
        const f = new THREE.Vector3(0, 0, 1).applyQuaternion(st.obj.quaternion), p = st.obj.position.clone().addScaledVector(f, 1.1 + Math.random() * .3).add(new THREE.Vector3((Math.random() - .5) * 2, .3, 0).applyQuaternion(st.obj.quaternion));
        app.items.free(it, p, it.pose.q); } }
      for (const [s, its] of by) if (its.length) { app.stations.lay(s.q, s.p, s.area, its); this.auto.mark(s.id, its); }
    }
  }
  labelSlot(id, k) {
    this.dirty();
    const eco = this.app.eco;
    if (eco.setLabel) {
      const r = eco.setLabel(id, k);
      // eco.setLabel kennt nur Grundschlüssel – Ware mit Mods (kindId 'w:falcon|reddot') direkt eintragen
      if (!r?.ok && r?.err === 'unknown' && k && eco.setLabel(id, k.split('|')[0])?.ok) eco.S.labels[id] = k;
    } else { (eco.S.labels ||= {})[id] = k; if (!k) delete eco.S.labels[id]; }
    this.app.events?.('label', { id, k }); this._syncLabels();
  }
  // Fach an einem Weltpunkt (nur Regale/Hochregale in der Nähe), sonst null
  slotAt(point, sts = null) {
    const app = this.app, labels = app.eco.labels?.() || app.eco.S.labels || {};
    const list = sts || [...app.stations.racks, ...(app.world.byType?.hrack || []), ...(app.world.byType?.xshelf || [])].filter(st => st.obj.position.distanceTo(point) < 4.5);
    let best = null, bd = 1e9;
    for (const st of list) for (const s of this._slotsOf(st, st.type === 'hrack' ? 'hrack' : st.type === 'xshelf' ? 'xshelf' : 'rack', labels)) {
      const c = point.clone().sub(s.p).applyQuaternion(s.q.clone().invert());
      if (Math.abs(c.x) > s.area.w / 2 + .1 || Math.abs(c.z) > s.area.d / 2 + .3 || c.y < -.22 || c.y > s.area.h + .12) continue;
      const d = Math.abs(c.x) / s.area.w + Math.abs(c.y - s.area.h * .35) / s.area.h;
      if (d < bd) { bd = d; best = s; }
    }
    return best;
  }
  _slotAtTarget(ia) {
    const tg = ia.target; if (!tg) return null;
    const o = tg.owner;
    if (o?.obj && (o.type === 'rack' || o.type === 'hrack' || o.type === 'xshelf')) return this.slotAt(tg.point, [o]);
    if (o?.K && o.state === 'free') return this.slotAt(tg.point) || this.slotAt(o.K.center.clone().applyQuaternion(o.pose.q).add(o.pose.p));   // Treffer auf der Kante/Oberseite einer Kiste ganz oben im Fach
    return null;
  }
  fenceCount(id) { return this.fences.get(id)?.panels.length || 0; }
  hall2Open() { return this.h2open; }

  // ---------- Aufbau nach Ausbaustand ----------
  refresh() {
    this.dirty();
    const app = this.app, eco = app.eco; if (!eco || !app.world || !app.stations) return;
    const anim = !this.fresh; this.fresh = false;
    this._setup();
    for (const id of Object.keys(this.lines)) {
      const open = eco.has(id), F = this.fences.get(id);
      if (!open && !F) this.fences.set(id, this._buildFence(id));
      else if (open && F) { this.fences.delete(id); this._dropFence(F, anim); }
    }
    const h2 = eco.has('hall2');
    if (h2 !== this.h2open || !this.h2init) { this.h2init = true; this._setHall2(h2, anim && h2 !== this.h2open); }
    if (h2) for (let i = 1; i <= 8; i++) if (eco.has('hrack' + i)) this._place('hrack', 'p_hrack', 'spot_hrack_' + i, i - 1);
    this._setGallery(h2 && eco.has('cratestore'));   // Kistenlager in Halle 2 (Vorschlag A; ersetzt die Galerie, alte Stände: save.js v5)
    if (eco.has('air')) this._place('air', 'p_air', 'spot_air');
    if (eco.has('modjig')) this._place('jig', 'p_jig', 'spot_jig');
    this._syncLabels(true);
  }
  // Einmalig: Zaunlinien aus den Marken, Ersatz-Plätze, Halle 2 vorbereiten
  _setup() {
    if (this.lines) return;
    const W = this.app.world, by = {};
    for (const [n, s] of Object.entries(W.spots)) {
      const m = /^zone_(.+)_(\d+)$/.exec(n); if (!m) continue;
      const id = ZONES.includes(m[1]) ? m[1] : ZONES.includes('z_' + m[1]) ? 'z_' + m[1] : null; if (!id) continue;
      (by[id] ||= []).push({ p: s.p.clone(), q: s.q.clone(), sx: +(s.ud?.len || 2.4) / 2.4, n: +m[2] });   // Prop len: kürzere/längere Felder (Werkstatt-Durchgänge)
    }
    this.lines = {};
    for (const id of ZONES) {
      if (by[id]) this.lines[id] = by[id].sort((a, b) => a.n - b.n);
      else if (FB_LINES[id]) this.lines[id] = FB_LINES[id].flatMap(seg => panelsAlong(seg));
    }
    this.fromMarks = Object.keys(by).length > 0;
    for (const [n, v] of Object.entries(FB_SPOTS)) if (!W.spots[n]) {
      if (n === 'spot_jig' && W.spots.spot_air && !this._fbAir) { const a = W.spots.spot_air; W.spots[n] = { p: a.p.clone().add(new THREE.Vector3(-1.8, 0, 0).applyQuaternion(a.q)), q: a.q.clone(), ud: {} }; continue; }
      if (n.startsWith('spot_hrack_') && A.has('hall2')) continue;
      W.spots[n] = { p: new THREE.Vector3(v[0], v[1], v[2]), q: yawQ(v[3]), ud: {} };
      if (n === 'spot_air') this._fbAir = true;
    }
    this._h2Build();
  }

  // ---------- Bauzäune ----------
  _buildFence(id) {
    const list = this.lines[id], F = { id, panels: [], sign: null };
    const cen = list.reduce((s, l) => s.add(l.p), new THREE.Vector3()).multiplyScalar(1 / list.length);
    for (const l of list) {
      const obj = this._mesh('p_fence') || fbFence(), owner = { type: 'fence', zone: id, obj };
      obj.position.copy(l.p); obj.quaternion.copy(l.q); obj.scale.x = l.sx; obj.updateMatrixWorld(true); this.app.scene.add(obj);
      const r = A.tpl('p_fence');
      owner.cols = this.app.phys.addStatic(r ? A.colBoxes(r) : [{ c: [0, 1, 0], h: [1.2, 1, .06], q: [0, 0, 0, 1] }], obj, owner);
      // Kipprichtung: Oberkante fällt in die Zone hinein
      const nrm = new THREE.Vector3(0, 0, 1).applyQuaternion(l.q);
      let inn = cen.clone().sub(l.p); inn.y = 0;
      if (Math.abs(inn.dot(nrm)) < .3) { inn = l.p.clone(); inn.y = 0; }    // einzelnes Feld: weg von der Hallenmitte
      owner.tip = Math.sign(inn.dot(nrm)) || 1; owner.rest = { p: l.p.clone(), q: l.q.clone() };
      F.panels.push(owner);
    }
    // Schild vor dem Feld, das der Hallenmitte am nächsten ist
    const near = F.panels.reduce((a, b) => (Math.hypot(a.rest.p.x, a.rest.p.z) <= Math.hypot(b.rest.p.x, b.rest.p.z) ? a : b));
    const out = new THREE.Vector3(0, 0, -near.tip).applyQuaternion(near.rest.q); out.y = 0; out.normalize();
    F.sign = this._sign(id, near.rest.p.clone().addScaledVector(out, .5), yawQ(Math.atan2(out.x, out.z)));
    F.sign.tip = -1;
    return F;
  }
  _sign(id, p, q) {
    const obj = this._mesh('p_sign_locked') || fbSign(), owner = { type: 'zonesign', zone: id, obj };
    obj.position.copy(p); obj.quaternion.copy(q); obj.updateMatrixWorld(true); this.app.scene.add(obj);
    const r = A.tpl('p_sign_locked'), mk = r ? A.marks(r).m_label : null;
    owner.cols = this.app.phys.addStatic(r ? A.colBoxes(r) : [{ c: [0, .75, 0], h: [.3, .75, .05], q: [0, 0, 0, 1] }], obj, owner);
    const w = +(mk?.ud?.w || .48), h = +(mk?.ud?.h || .15);
    const lab = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: this._signTex(id, w / h), roughness: .65, polygonOffset: true, polygonOffsetFactor: -2 }));
    lab.position.copy(mk ? mk.p : new THREE.Vector3(0, 1.0, .03)).add(new THREE.Vector3(0, 0, .002)); lab.receiveShadow = true;
    obj.add(lab); owner.label = lab; owner.rest = { p: p.clone(), q: q.clone() };
    return owner;
  }
  _signTex(id, aspect) {
    const t = this.app.t, u = UPGRADES[id], c = document.createElement('canvas'); c.width = 512; c.height = Math.round(512 / aspect);
    const g = c.getContext('2d'), H = c.height;
    g.fillStyle = '#f4f1e8'; g.fillRect(0, 0, 512, H);
    g.fillStyle = '#16171a'; g.textAlign = 'center'; g.textBaseline = 'middle';
    fitText(g, money(u.cost), 'bold', 92, 490); g.fillText(money(u.cost), 256, H * .4);
    const sub = t('zones.lvl', { n: u.lvl }) + ' · ' + t('up.' + id);
    fitText(g, sub, '600', 34, 490); g.fillStyle = '#b3261e'; g.fillText(sub.toUpperCase(), 256, H * .82);
    const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY; return tx;
  }
  _dropFence(F, anim) {
    const all = [...F.panels, F.sign].filter(Boolean);
    for (const o of all) { this.app.phys.removeColliders(o.cols); o.cols = []; }
    if (!anim) { for (const o of all) this._kill(o.obj); return; }
    all.forEach((o, i) => this.anims.push({ kind: 'tip', o, t: -i * .09, landed: false }));
    this.app.audio?.play('lever'); this.app.audio?.play('rattle');
  }
  _kill(obj) {
    this.app.scene.remove(obj);
    obj.traverse(m => { if (m.isMesh && m.userData.own) { m.geometry.dispose(); } if (m.isMesh && m.material?.map) { m.material.map.dispose(); m.material.dispose(); } });
  }
  _mesh(name) { return A.has(name) ? this.app.world._meshOf(name) : null; }

  // ---------- Halle 2 ----------
  _h2Build() {
    if (this.h2) return;
    const W = this.app.world, app = this.app, r = A.tpl('hall2'), H = this.h2 = { grp: null, boxes: [], cols: null, gal: null, lights: [] };
    // Ausbau-Teil in Halle 2: Kistenlager (part = cratestore, Bodenplätze/Schilder/Leuchte); ältere hall2.glb: Galerie (part = gallery)
    const isGal = p => p !== r && (p.userData?.part === 'cratestore' || p.userData?.part === 'gallery' || /gallery|cratestore/i.test(p.name || ''));
    if (r) {
      H.grp = A.staticGroup('hall2', isGal); H.boxes = A.colBoxes(r, r, isGal);
      // Kistenlager/Galerie: eigenes Teil im GLB oder eigene Wurzel
      let gn = null; r.traverse(o => { if (!gn && isGal(o) && !isGal(o.parent) && (o.isMesh || o.children.length)) gn = o; });
      const gr = A.tpl('hall2_gallery') || A.tpl('gallery');
      if (gn) {
        const g = A.nodeGroup(gn), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(gn.matrixWorld); m.decompose(g.position, g.quaternion, g.scale);
        H.gal = { obj: g, boxes: A.colBoxes(gn, r), cols: null };
      } else if (gr) H.gal = { obj: A.staticGroup(gr.name), boxes: A.colBoxes(gr), cols: null };
      for (const [n, m] of Object.entries(A.marks(r))) { if (!W.spots[n]) W.spots[n] = { p: m.p.clone(), q: m.q.clone(), ud: m.ud }; else if (!/^light_/.test(n)) console.warn('[zones] Marke doppelt (hall2):', n); }
    } else {
      // Ersatz-Anbau im Hof: Boden + Rückwand, nur damit Hochregale stehen können
      const g = H.grp = new THREE.Group(), mat = A.flatMat('fb_h2', 0x8f8a80, .8);
      const box = (x, y, z, w, h, d) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; g.add(m); H.boxes.push({ c: [x, y, z], h: [w / 2, h / 2, d / 2], q: [0, 0, 0, 1] }); };
      box(29.85, .02, -15.5, 26, .04, 3.2); box(29.85, 3, -17.3, 26, 6, .3);
    }
    H.real = !!r;
    if (H.grp) { H.grp.visible = false; app.scene.add(H.grp); }
    if (H.gal) { H.gal.obj.visible = false; app.scene.add(H.gal.obj); }
    // Lichter jetzt anlegen (Stärke 0), damit beim Kauf keine Shader neu gebaut werden
    // höchstens 4 Hallenlichter (jedes zweite) + 1 Galerie-Licht; Prop upgrade bestimmt, wann es angeht
    const ls = Object.entries(W.spots).filter(([n]) => /^light_h2/.test(n)).sort((a, b) => a[0].localeCompare(b[0], 'en', { numeric: true }));
    const isOpt = s => s.ud?.upgrade === 'gallery' || s.ud?.upgrade === 'cratestore';
    const hallL = ls.filter(([, s]) => !isOpt(s)), galL = ls.filter(([, s]) => isOpt(s));
    const pick = [...hallL.filter((x, i) => hallL.length <= 4 || i % Math.ceil(hallL.length / 4) === 0).slice(0, 4), ...galL.slice(0, 1)];
    for (const [, s] of pick) {
      const L = new THREE.PointLight(s.ud?.color || '#ffe2b0', 0, 18, 1.6); L.position.copy(s.p); L.visible = false; L.userData.on = 9 * Math.min(3, +(s.ud?.power || 1)); L.userData.up = isOpt(s) ? 'gallery' : 'hall2';
      app.scene.add(L); H.lights.push(L);
    }
  }
  _setHall2(on, anim) {
    const H = this.h2, W = this.app.world, an = W.annex; this.h2open = on;
    if (H?.grp) {
      // Anbau aus hall2.glb ist ein ganzes Gebäude: steht immer (sonst fehlt es hinter den Fenstern), innen Licht erst nach Kauf.
      // Ersatz-Anbau (ohne GLB) nur nach Kauf.
      const show = on || H.real;
      H.grp.visible = show;
      if (show && !H.cols) { H.grp.updateMatrixWorld(true); H.cols = this.app.phys.addStatic(H.boxes, H.grp, { type: 'wall' }); }
      if (!show && H.cols) { this.app.phys.removeColliders(H.cols); H.cols = null; }
      for (const L of H.lights) if (L.userData.up === 'hall2') { L.intensity = on ? L.userData.on : 0; L.visible = on; }
    }
    if (!an) return;
    for (const c of an.cols || []) c.setEnabled(!on);
    this.anims = this.anims.filter(a => a.kind !== 'annex');
    if (on && anim) {
      this.anims.push({ kind: 'annex', t: 0 });
      this.app.audio?.play('lever'); this.app.audio?.play('truck');
      this.app.fx?.smoke(an.obj.position.clone().add(an.center).setY(.2), .4);
    } else rollAnnex(an, on ? 1 : 0);
  }
  _setGallery(on) {
    const G = this.h2?.gal; if (!G || on === this.galOn) return; this.galOn = on;
    G.obj.visible = on;
    for (const L of this.h2.lights) if (L.userData.up === 'gallery') { L.intensity = on ? L.userData.on : 0; L.visible = on; }
    if (on && !G.cols) { G.obj.updateMatrixWorld(true); G.cols = this.app.phys.addStatic(G.boxes, this.h2.grp || G.obj, { type: 'wall' }); }
    if (!on && G.cols) { this.app.phys.removeColliders(G.cols); G.cols = null; }
  }

  // ---------- Möbel dieses Moduls (Hochregale, Druckluft, Mod-Lehre) ----------
  _place(type, name, spot, idx = 0) {
    const W = this.app.world, have = W.stations.find(s => s.spot === spot); if (have) return have;
    const st = W.place(type, name, spot, idx); if (st) this.placed.push(st);
    return st;
  }
  _unplace(st) {
    const W = this.app.world;
    this.app.scene.remove(st.obj); this.app.phys.removeColliders(st.cols);
    W.stations.splice(W.stations.indexOf(st), 1); const b = W.byType[st.type]; if (b) b.splice(b.indexOf(st), 1);
  }

  // ---------- Etiketten ----------
  _syncLabels(force = false) {
    const app = this.app, labels = app.eco?.labels?.() || app.eco?.S.labels || {};
    const n = app.stations.racks.length + (app.world.byType?.hrack?.length || 0) + '/' + (app.world.byType?.xshelf?.length || 0), key = JSON.stringify(labels) + '#' + n + getLang();
    if (!force && key === this.labKey) return; this.labKey = key;
    for (const m of this.plaques.values()) app.scene.remove(m);
    this.plaques.clear();
    for (const s of this.slots().concat(this._xs || [])) {
      if (!s.label) continue;
      const hr = s.kind === 'hrack', mat = this._plaqueMat(s.label), img = mat.userData.img, w = hr ? (img ? .6 : .56) : img ? .3 : .3, h = img ? w * 160 / 512 : hr ? .13 : .07;
      const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat);
      mesh.position.copy(s.p).addScaledVector(s.front, s.area.d / 2 + (hr ? .2 : .07)).addScaledVector(UP, hr ? -.075 : img ? -.036 : -.045);
      mesh.quaternion.copy(s.st.obj.quaternion); mesh.userData.slot = s.id; mesh.renderOrder = 1;
      app.scene.add(mesh); this.plaques.set(s.id, mesh);
    }
    this._syncSigns(labels);
  }
  // Stirnschilder der Regale (Marken sign_rack_N der Halle): Gang + Nummer + Bilder der Waren, die in dieses Regal gehören
  _syncSigns(labels) {
    const app = this.app; for (const m of this.signs || []) { app.scene.remove(m); m.material.map?.dispose(); m.material.dispose(); } this.signs = [];
    for (const st of app.stations.racks) {
      const n = st.spot.replace('spot_rack_', ''), sp = app.world.spots['sign_rack_' + n]; if (!sp) continue;
      const kinds = [...new Set(Object.entries(labels).filter(([id]) => id.startsWith('rack_' + n + ':')).map(([, k]) => k))].slice(0, 6);   // Regal = 6 Fächer
      const cv = document.createElement('canvas'); cv.width = 512; cv.height = 410; const g = cv.getContext('2d');
      g.fillStyle = '#1c1e21'; g.fillRect(0, 0, 512, 410); g.fillStyle = '#e7b21e'; g.fillRect(0, 0, 512, 74);
      g.fillStyle = '#1c1e21'; g.font = '700 54px "Black Ops One", Impact, sans-serif'; g.textBaseline = 'middle';
      const aisle = sp.ud?.aisle ? String(sp.ud.aisle) : '';
      g.textAlign = 'left'; g.fillText((aisle ? aisle + ' · ' : '') + (getLang() === 'de' ? 'REGAL ' : 'RACK ') + n, 20, 40);
      if (!kinds.length) { g.fillStyle = '#8a8f96'; g.font = '600 34px "Barlow Condensed", sans-serif'; g.textAlign = 'center'; g.fillText(getLang() === 'de' ? 'frei – Etikett mit L' : 'free – label with L', 256, 240); }
      // Raster: 1 Bild groß, bis 4 als 2×2, bis 6 als 3×2 (jedes Fach des Regals eine Kachel)
      const nk = kinds.length, cols = nk === 1 ? 1 : nk <= 4 ? 2 : 3, rows = Math.ceil(nk / cols), gap = 8, x0 = 16, y0 = 84;
      const cw = nk === 1 ? 300 : (512 - 2 * x0 - (cols - 1) * gap) / cols, ch = nk === 1 ? 312 : (410 - y0 - 10 - (rows - 1) * gap) / rows;
      kinds.forEach((k, i) => {
        const cx = nk === 1 ? 106 : x0 + (i % cols) * (cw + gap), cy = y0 + Math.floor(i / cols) * (ch + gap), sz = Math.min(cw, ch) - 6;
        const ic = app.icons?.canvas(k); g.fillStyle = '#e9e4d6'; g.fillRect(cx, cy, cw, ch);
        if (ic) g.drawImage(ic, cx + (cw - sz) / 2, cy + (ch - sz) / 2, sz, sz);
      });
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
      const w = +(sp.ud?.w || .5), h = +(sp.ud?.h || .4);
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex, roughness: .7 }));
      m.position.copy(sp.p).add(new THREE.Vector3(0, 0, .012).applyQuaternion(sp.q)); m.quaternion.copy(sp.q); app.scene.add(m); this.signs.push(m);
    }
  }
  startLabels() { for (const [id, k] of Object.entries(START_LABELS)) if (this.slot(id) && !this.slot(id).label) this.labelSlot(id, k); }
  // Etikett mit Warenbild (app.icons) links und Namen rechts
  _plaqueMat(k) {
    const id = k + '#' + getLang(); if (this.texCache.has(id)) return this.texCache.get(id);
    const icon = this.app.icons?.canvas(k);
    if (icon) {
      const c = document.createElement('canvas'); c.width = 512; c.height = 160; const g = c.getContext('2d');
      g.fillStyle = '#f7f5ef'; g.fillRect(0, 0, 512, 160);
      const gr = g.createRadialGradient(92, 84, 10, 92, 84, 86); gr.addColorStop(0, '#ffffff'); gr.addColorStop(1, '#e4e0d4'); g.fillStyle = gr; g.fillRect(18, 8, 148, 144);
      g.fillStyle = 'rgba(0,0,0,.13)'; g.beginPath(); g.ellipse(92, 132, 58, 9, 0, 0, Math.PI * 2); g.fill();
      g.drawImage(icon, 20, 10, 140, 140);
      g.fillStyle = LABEL_COL[k[0]] || '#444'; g.fillRect(0, 0, 14, 160);
      g.strokeStyle = '#1d1e21'; g.lineWidth = 6; g.strokeRect(3, 3, 506, 154); g.beginPath(); g.moveTo(170, 6); g.lineTo(170, 154); g.lineWidth = 3; g.stroke();
      const name = this.kindName(k), [a, ...rest] = name.split(' + ');
      g.fillStyle = '#141518'; g.textBaseline = 'middle'; g.textAlign = 'left';
      fitText(g, a, 'bold', 58, 322); g.fillText(a, 184, rest.length ? 58 : 80);
      if (rest.length) { const r = '+ ' + rest.join(' + '); fitText(g, r, '600', 36, 322); g.fillStyle = '#2f5d8a'; g.fillText(r, 184, 112); }
      const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
      const m = new THREE.MeshStandardMaterial({ map: tx, roughness: .7, polygonOffset: true, polygonOffsetFactor: -2 }); m.userData.img = true; this.texCache.set(id, m); return m;
    }
    const c = document.createElement('canvas'); c.width = 512; c.height = 120; const g = c.getContext('2d');
    g.fillStyle = '#f7f5ef'; g.fillRect(0, 0, 512, 120); g.fillStyle = LABEL_COL[k[0]] || '#444'; g.fillRect(0, 0, 26, 120);
    g.strokeStyle = '#1d1e21'; g.lineWidth = 6; g.strokeRect(3, 3, 506, 114);
    const name = this.kindName(k); g.fillStyle = '#141518'; g.textBaseline = 'middle'; g.textAlign = 'left';
    fitText(g, name, 'bold', 60, 460); g.fillText(name, 40, 62);
    const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
    const m = new THREE.MeshStandardMaterial({ map: tx, roughness: .7, polygonOffset: true, polygonOffsetFactor: -2 }); this.texCache.set(id, m); return m;
  }
  kindName(k) { const [key, mods] = String(k).split('|'); return itemName(this.app.t, { key, mods: mods ? mods.split(',') : [] }); }
  _keyLabel(ia) {
    const s = this._slotAtTarget(ia); if (!s) return false;
    const t = this.app.t, h = ia.carry ? null : ia.handKind(), k = h ? slotKind(h.key, h.mods) : null;
    if (!k && !s.label) { this.app.ui?.toast(t('zones.noLabel'), ''); this.app.audio?.play('deny'); return true; }
    this.labelSlot(s.id, k);
    this.app.ui?.toast(k ? t('zones.labelSet', { name: this.kindName(k) }) : t('zones.labelOff'), k ? 'good' : '');
    this.app.audio?.play('click'); return true;
  }
  _keyTidy(ia) {
    const s = this._slotAtTarget(ia); if (!s || s.kind !== 'hrack') return false;
    const its = this.itemsIn(s); if (its.length) { this.app.stations.lay(s.q, s.p, s.area, its); this.auto.mark(s.id, its); this.app.audio?.play('tidy'); }
    return true;
  }

  // ---------- Mod-Lehre ----------
  _jigList(s, h) {
    if (!h || !h.key.startsWith('m:') || !this.app.eco.has('modjig')) return [];
    const mid = h.key.slice(2), sl = MODS[mid]?.slot;
    return this.itemsIn(s).filter(it => it.key.startsWith('w:') && fitsMod(it.key.slice(2), mid) && !it.mods.some(m => MODS[m]?.slot === sl));
  }
  _secondary(ia) {
    if (ia.carry) return false;
    const h = ia.handKind(), s = h ? this._slotAtTarget(ia) : null; if (!s) return false;
    const guns = h.key.startsWith('m:') ? this._jigList(s, h) : []; if (!guns.length) return this._shelfPut(ia, h, s);
    const mid = h.key.slice(2), all = this.itemsIn(s); let n = 0;
    for (const w of guns) {
      const m = ia.hand[ia.hand.length - 1]; if (!m) break;
      ia._fromHand(m); this.app.items.remove(m);
      this.app.items.remodel(w, w.mods.concat(mid)); this.app.eco.noteModded?.(); n++;
      this.app.events?.('modded', { wid: w.key.slice(2), mid, via: 'jig' });
    }
    this.app.stations.lay(s.q, s.p, s.area, all);
    this.app.audio?.play('done'); this.app.audio?.play('click');
    this.app.ui?.toast(this.app.t('zones.jigDone', { n, mod: this.app.t('mod.' + mid) }), 'good');
    return true;
  }

  // RMB auf ein Regalfach: liegt die Ware an der Zielstelle frei im Fach, normal ablegen; sonst (vordere Reihe voll, Ziel auf
  // der Stirnseite der Kisten, oben kein Platz) ordentlich ins Fach einräumen – vorher fiel sie vor das Regal und ließ sich nur
  // noch hineinwerfen (Leon 03.12.2026). Fach wirklich voll → Meldung, Ware bleibt in der Hand.
  _shelfPut(ia, h, s) {
    // frei ablegen nur auf einer Oberfläche (Treffer von oben), ganz im Fach (Mitte innerhalb, nicht über der Vorderkante), unter dem Boden darüber
    const sp = ia._spot(h), c = h.K.center.clone().applyQuaternion(sp.q).add(sp.p), top = c.y + h.K.size.y / 2;
    const l = c.clone().sub(s.p).applyQuaternion(s.q.clone().invert()), up = (ia.target?.normal?.y ?? 0) > .5;
    if (up && Math.abs(l.x) <= s.area.w / 2 - .03 && Math.abs(l.z) <= s.area.d / 2 - .03 && top <= s.p.y + s.area.h + .02 && !this.app.phys.overlaps(h.K.boxes, sp.p, sp.q)) return false;
    ia._fromHand(h);
    if (!this.placeInto(s.id, h)) { ia.hand.push(h); ia._view(); this.app.ui?.toast(this.app.t('zones.slotFull'), 'bad'); this.app.audio?.play('deny'); return true; }
    this.app.audio?.play('put'); this.app.events?.('put', { key: h.key }); return true;
  }

  // ---------- Bedienung ----------
  _use(ia) {
    const o = ia.target?.owner;
    if (o?.type !== 'fence' && o?.type !== 'zonesign' && o?.type !== 'annex') return false;
    const ui = this.app.ui; if (ui) { ui.tab = 'upgrades'; ui.openLaptop?.(); }
    return true;
  }
  _prompt(ia, P) {
    const t = this.app.t, o = ia.target?.owner;
    if (o?.type === 'fence' || o?.type === 'zonesign' || o?.type === 'annex') {
      const id = o.type === 'annex' ? 'hall2' : o.zone, u = UPGRADES[id], eco = this.app.eco;
      const miss = needsOf(id).filter(n => !eco.has(n)).map(n => t('up.' + n));
      P.title = o.type === 'annex' ? t('zones.annex') : t('zones.locked', { name: t('up.' + id) });
      P.sub = money(u.cost) + ' · ' + t('zones.lvl', { n: u.lvl }) + (miss.length ? ' · ' + t('zones.needs', { name: miss.join(', ') }) : '');
      P.keys.push(['E', t('zones.key.shop')]);
      return true;
    }
    if (ia.carry) return false;
    const s = this._slotAtTarget(ia); if (!s) return false;
    const h = ia.handKind();
    if (s.label) P.sub = t('zones.label', { name: this.kindName(s.label) });
    const fl = this.fillInfo(s), min = s.label ? this.app.eco.rules?.().reorder?.[s.label] : 0;   // Füllstand (logistics.js, Leon 03.12.2026)
    if (fl) P.sub = [P.sub, t(fl.room == null ? 'logi.fillN' : fl.room ? 'logi.fill' : 'logi.fillFull', { n: fl.n, r: fl.room }), min ? t('logi.fillMin', { m: min }) : ''].filter(Boolean).join(' · ');
    if (h) P.keys.push(['L', t('zones.key.label')]); else if (s.label) P.keys.push(['L', t('zones.key.unlabel')]);
    const n = Math.min(this._jigList(s, h).length, ia.hand.length); if (n) P.keys.push(['RMB', t('zones.key.jig', { n })]);
    if (s.kind === 'hrack') P.keys.push(['T', t('key.tidy')]);
    return false;
  }
  // Füllstand eines Fachs: Stückzahl und wie viele der Etikett-Ware (sonst der ersten Ware darin) noch hineinpassen → { n, room } oder null
  fillInfo(s) {
    const its = this.itemsIn(s), key = s.label ? s.label.split('|')[0] : its[0]?.key; if (!key || key.startsWith('p:')) return its.length ? { n: its.length, room: null } : null;
    const ck = s.id + '|' + its.length + '|' + key, C = this._fillC ||= new Map(); if (C.has(ck)) return C.get(ck);
    const keys = its.map(x => x.key); let room = 0;
    while (room < 60 && pack(keys.concat(Array(room + 1).fill(key)), s.area).top <= s.area.h + .02) room++;
    if (C.size > 200) C.clear(); const r = { n: its.length, room }; C.set(ck, r); return r;
  }
  _onUpgrade(id) {
    const t = this.app.t, ui = this.app.ui, eco = this.app.eco; if (!id || !ui) return;
    if (/^carry\d$/.test(id)) ui.toast(t('zones.carry', { n: eco.handCap() }), 'good');
    else if (id === 'air') ui.toast(t('zones.air'), 'good');
    else if (id === 'modjig') ui.toast(t('zones.jig'), 'good');
    else if (id === 'hall2') ui.toast(t('zones.h2open'), 'good');
    else if (id === 'cratestore') ui.toast(t('zones.cratestore'), 'good');
  }

  // ---------- pro Bild ----------
  update(dt) {
    const fx = this.app.fx;
    for (const a of this.anims) {
      a.t += dt;
      if (a.kind === 'tip') {
        const o = a.o, k = Math.max(0, Math.min(1, a.t / .75)), sink = Math.max(0, a.t - .75) / .6;
        o.obj.quaternion.copy(o.rest.q).multiply(_q.setFromAxisAngle(X, o.tip * (k * k) * Math.PI / 2 * .97));
        o.obj.position.copy(o.rest.p).addScaledVector(UP, -sink * .35);
        if (k >= 1 && !a.landed) {
          a.landed = true; const p = new THREE.Vector3(0, 0, o.tip).applyQuaternion(o.rest.q).multiplyScalar(1).add(o.rest.p).setY(.25);
          fx?.smoke(p, .3); this.app.audio?.play('thud', { vol: .6 });
        }
        if (sink >= 1) { this._kill(o.obj); a.done = true; }
      } else if (a.kind === 'annex') {
        const an = this.app.world.annex, k = Math.min(1, a.t / 3);
        rollAnnex(an, ease(k));
        if (k >= 1) a.done = true;
      }
    }
    this.anims = this.anims.filter(a => !a.done);
    this.chk += dt; if (this.chk > .4) { this.chk = 0; this._syncLabels(); this._langCheck(); }
    if ((this.tidyT += dt) >= .25) { this._autoTidy(this.tidyT); this.tidyT = 0; }
  }
  // Regalfach automatisch einräumen: Fächer mit wacher Ware beobachten, nach Ruhe einmal sortieren (tidy.js)
  _autoTidy(dt) {
    const app = this.app, slots = this.slots(), veh = !!(app.vehicles?.drive || app.vehicles?.push);
    for (const it of app.items.map.values()) {
      if (it.state !== 'free' || !it.body || it.body.isSleeping()) continue;
      for (const s of slots) if (this._inside(s, it)) { this.watch.add(s.id); break; }
    }
    for (const id of this.watch) {
      const s = this.slot(id); if (!s) { this.watch.delete(id); continue; }
      if (s.kind === 'hrack' && veh) continue;
      const its = this.itemsIn(s);
      this.auto.step(id, its, dt, list => {
        if (list.some(it => app.automation?.busyIt?.has(it.id) || app.staff?.res?.has('i' + it.id))) return false;
        if (pack(list.map(it => it.key), s.area).top > s.area.h + .02) return true;   // zu voll → nicht umschichten
        app.stations.lay(s.q, s.p, s.area, list); app.audio?.play('tidy', { vol: .4 });
      });
      const e = this.auto.m.get(id);
      if (!its.length || (e && e.sig === e.seen && !its.some(moving))) this.watch.delete(id);
    }
  }
  _langCheck() {
    if (getLang() === this.lang) return; this.lang = getLang();
    for (const F of this.fences.values()) if (F.sign?.label) { const m = F.sign.label.material, a = m.map.image.width / m.map.image.height; m.map.dispose(); m.map = this._signTex(F.id, a); m.needsUpdate = true; }
  }
  save() { return null; }
  load(d) { void d; }
  clear() {
    const app = this.app;
    for (const F of this.fences.values()) for (const o of [...F.panels, F.sign].filter(Boolean)) { app.phys.removeColliders(o.cols); this._kill(o.obj); }
    this.fences.clear();
    for (const a of this.anims) if (a.kind === 'tip') this._kill(a.o.obj);
    this.anims = [];
    for (const st of this.placed) this._unplace(st);
    this.placed = [];
    for (const m of this.plaques.values()) app.scene.remove(m);
    this.plaques.clear(); this.labKey = ''; this.auto.clear(); this.watch.clear();
    if (this.h2) { this._setGallery(false); this._setHall2(false, false); }
    this.fresh = true;
  }
}

// ---------- Helfer ----------
const money = n => '$' + Math.round(n).toLocaleString(getLang() === 'de' ? 'de-DE' : 'en-US');
function fitText(g, s, weight, size, maxW) {
  let px = size; g.font = `${weight} ${px}px "Barlow Condensed", "Arial Narrow", Arial, sans-serif`;
  while (g.measureText(s).width > maxW && px > 12) { px -= 2; g.font = `${weight} ${px}px "Barlow Condensed", "Arial Narrow", Arial, sans-serif`; }
}
// Anbauwand wie ein Rolltor aufrollen: Oberkante bleibt, Höhe schrumpft auf 5 % (k = 0 zu … 1 offen)
function rollAnnex(an, k) {
  const top = an.center.y + an.height / 2, s = 1 - .95 * k;
  an.obj.scale.y = s; an.obj.position.copy(an.rest); an.obj.position.y += top * (1 - s); an.obj.visible = true;
}
// Zaunfelder entlang einer Linie: so viele 2,4-m-Felder wie nötig, bei kurzen Linien schmaler
function panelsAlong([x0, z0, x1, z1]) {
  const L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.ceil(L / 2.45 - .15)), ry = Math.atan2(-(z1 - z0), x1 - x0), out = [];
  for (let i = 0; i < n; i++) { const f = (i + .5) / n; out.push({ p: new THREE.Vector3(x0 + (x1 - x0) * f, 0, z0 + (z1 - z0) * f), q: yawQ(ry), sx: Math.min(1, L / n / 2.4), n: i }); }
  return out;
}
// Ersatzformen, falls auto.glb fehlt
function fbFence() {
  const g = new THREE.Group(), frame = A.flatMat('fb_fence', 0xa7adb3, .5, .6), tarp = A.flatMat('fb_tarp', 0x2f5130, .9);
  const add = (m, x, y, z, w, h, d) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = true; b.userData.own = 1; g.add(b); };
  for (const s of [-1, 1]) { add(frame, s * 1.12, 1.05, 0, .04, 1.9, .04); add(A.flatMat('fb_foot', 0x8a8780, .9), s * 1.06, .07, 0, .28, .14, .2); }
  add(frame, 0, 1.97, 0, 2.28, .04, .04); add(frame, 0, .2, 0, 2.28, .04, .04); add(tarp, 0, 1.05, -.012, 2.12, 1.1, .006);
  return g;
}
function fbSign() {
  const g = new THREE.Group(), add = (hex, x, y, z, w, h, d) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), A.flatMat('fb_sign' + hex, hex, .6)); b.position.set(x, y, z); b.castShadow = true; b.userData.own = 1; g.add(b); };
  add(0x222222, 0, .03, 0, .4, .06, .4); add(0x9a9da1, 0, .7, -.04, .05, 1.4, .05); add(0xf2c230, 0, 1.2, 0, .64, .64, .03);
  return g;
}
