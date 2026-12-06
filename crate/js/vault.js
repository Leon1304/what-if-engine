// Geheimer Waffenraum hinter dem Büro (Leon 02.12.2026): Bücherregal-Geheimtür in der Bürowand, Schalter = ein Buch im Regal, das man kippt.
// Dahinter: zwei verglaste Waffenschränke (je 4 Reihen, Waffen liegen nebeneinander auf den Auflagen), Regal für Munition/Aufsätze,
// Westenständer (4 Bügel, Ware 'v:…'), Geldkäfig mit Halbpalette (Geldlager: Geld aus dem Tresor/Konto einlagern und wieder holen),
// Reinigungstisch, Licht, Lüftung, Kabelrinne. Modell: assets/vault.glb (crate/blender/b_vault.py) – Wurzeln 'vault' (Raum) und 'vault_door' (Tür).
//
// Platz: Marken der Halle spot_vault (Raummitte am Boden, +z zur Tür) und spot_vault_door (Mitte der Wandöffnung am Boden, +z ins Büro),
// Props w/d/h (Raum) und t (Wandstärke; sonst aus dem Abstand der beiden Marken). Fehlen sie (Halle noch ohne Raum), steht der Raum als
// Ersatz außen vor der Bürowand (FB) mit eigener Hülle (Teil shell); die Hallenwand bekommt dort eine Öffnung (Kollision geteilt, Bild geclippt).
//
// Zustand in eco.S.vault = { open, cash, found, btn, btnT, cabs: [0|1, 0|1], carry ($ Bargeld in der Hand, Leon 06.12.2026) } → mit dem Spielstand gespeichert, im Koop an die Gäste gespiegelt.
// Ware im Raum: Waffen/Westen hängen als items 'display' mit ref { vault: 'cab', row, x } bzw. { vault: 'vest', hook }; Munition/Aufsätze liegen
// frei ('free') in den Regalfächern. Bestand (automation._stockAll) zählt die hängenden Teile mit; Razzia (police.contraband) sieht bei
// geschlossener Tür nichts im Raum; Geld im Geldlager zählt nicht zum Kontostand (Strafe = Anteil des Kontos).
// Tür: schwenkt in den Raum, hält an, solange eine Figur (Spieler, Mitspieler, Personal, Verkäufer, Polizei) im Weg wäre; Kollision folgt dem Türblatt.
//
// Modul (app.use): init · refresh · update(dt) · frame · save/load/clear · Schnittstelle: toggle(by) · setOpen(open) · deposit(n) · withdraw(n)
//   hangGun(it, cab) · hangVest(it) · shelfPut(it, point) · inRoom(p) · doorOpen() · state() (Tests) · Ereignisse 'vault' / 'vestEquip'
import * as THREE from 'three';
import * as A from './assets.js';
import { kindOf } from './data.js';
import { pack } from './layout.js';
import { restQuat } from './stations.js';
import { itemName } from './interact.js';

const UP = new THREE.Vector3(0, 1, 0), X = new THREE.Vector3(1, 0, 0);
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), _s = new THREE.Vector3();
const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
const fmt = n => Math.round(n).toLocaleString('en-US');
// Ersatzplatz (Halle ohne spot_vault*): Öffnung in der Südwand des Büros zwischen Tresor und Pinnwand, Raum draußen davor
const FB = { door: [-14.62, 0, 11.15, Math.PI], room: [-14.62, 0, 12.86, Math.PI], t: .42,
  cork: { min: [-14.45, .95, 10.83], max: [-12.75, 2.13, 10.939] } };   // Pinnwand der Halle verschwindet hinter dem Regal
const TN = .24, DOOR_W = 1.0, DOOR_H = 2.1;    // Nennwandstärke im Modell, Öffnung
const LEAF = { w: .945, d: .24 };               // Türblatt (hinge-lokal: x −w…0, z 0…d Richtung Büro)
const OPEN_S = 1.35, FIG_R = .34;               // Dauer Auf/Zu (s), Figurenradius für den Schwenkbereich
const BOOK_R = .045, REACH = 2.4;               // Treffer-Radius Schalter-Buch / Hebel, Reichweite
const BUNDLE = 10000, STEP = 10000, CASH_CAP = 900, HELD_MAX = 8;   // HELD_MAX: so viele Bündel sind in der Hand zu sehen   // $ je Geldbündel auf der Palette, $ je Klick, höchstens so viele Bündel sichtbar
const XP_DOOR = 300;                             // Erfahrung beim ersten Öffnen der Geheimtür
const SHELF_OK = k => k.startsWith('a:') || k.startsWith('m:') || k.startsWith('g:');   // Regal: Munition, Aufsätze, Magazine (Leon 03.12.2026: auch einzelne Magazine)
const isVest = k => typeof k === 'string' && k.startsWith('v:');

export class Vault {
  constructor() { this.name = 'vault'; this.ok = false; this.a = 0; this.bk = 0; this.lv = 0; this.cab = [0, 0]; this.lid = 0; this.moving = []; this.blockT = -9; this.cashShown = -1; this.lights = []; }
  get S() {   // Zustand immer frisch aus eco (Koop-Gast bekommt ein neues S-Objekt)
    const S = this.app.eco?.S; if (!S) return null;
    const V = S.vault ||= { open: false, cash: 0, found: false, btn: false, btnT: -1e9, cabs: [0, 0] };
    if (!Array.isArray(V.cabs)) V.cabs = [0, 0];
    if (!(V.carry >= 0)) V.carry = 0;
    return V;
  }
  init(app) {
    this.app = app; app.vault = this;
    this._build();
    app.hooks.push({ owner: 'vault',
      use: ia => this._use(ia), primary: ia => this._primary(ia), secondary: ia => this._secondary(ia),
      key: (code, ia) => this._key(code, ia), prompt: (ia, P) => this._prompt(ia, P),
    });
    // Bestand: hängende Waffen/Westen zählen mit (ohne Mods, wie im Lager)
    const au = app.automation;
    if (au?._stockAll) { const f = au._stockAll.bind(au); au._stockAll = () => { const out = f(); for (const it of this.hung()) if (!it.mods.length) out[it.key] = (out[it.key] || 0) + 1; return out; }; }
    // Razzia: bei geschlossener Tür ist der Raum unsichtbar
    const po = app.police;
    if (po?.contraband) { const f = po.contraband.bind(po); po.contraband = () => f().filter(it => this.doorOpen() || !this.inRoom(it.pose.p)); }
  }

  // ======================================================================= Aufbau
  _build() {
    const app = this.app, W = app.world, r = A.tpl('vault'), rd = A.tpl('vault_door');
    if (!r || !rd) { console.warn('[vault] vault.glb fehlt – kein Waffenraum'); return; }
    const sr = W.spots.spot_vault, sd = W.spots.spot_vault_door;
    this.fb = !(sr && sd);
    const pose = (sp, fb) => sp ? { p: sp.p.clone(), q: sp.q.clone() } : { p: new THREE.Vector3(fb[0], fb[1], fb[2]), q: new THREE.Quaternion().setFromAxisAngle(UP, fb[3]) };
    const rp = pose(sr, FB.room), dp = pose(sd, FB.door);
    // Wandstärke: Prop t, sonst Abstand Tür-Marke ↔ Raum-Vorderwand
    let t = this.fb ? FB.t : +(sd.ud?.t ?? sr.ud?.t);
    if (!(t > .05)) { const d = +(sr?.ud?.d || 3), loc = dp.p.clone().sub(rp.p).applyQuaternion(rp.q.clone().invert()); t = 2 * (loc.z - d / 2); }
    this.t = t = Math.min(.8, Math.max(.08, Number.isFinite(t) ? t : TN));
    if (!this.fb && (+(sr.ud?.w || 4) < 3.98 || +(sr.ud?.d || 3) < 2.98)) console.warn('[vault] Raum kleiner als 4 × 3 m:', sr.ud);
    // ---- Raum
    const room = this.room = new THREE.Group(); room.name = 'vault';
    room.position.copy(rp.p); room.quaternion.copy(rp.q); app.scene.add(room);
    const isPart = p => p !== r && !!p.userData?.part;
    const body = A.staticGroup('vault', isPart); room.add(body);
    room.updateMatrixWorld(true);
    this.marks = A.marks(r);
    const ownerOf = grp => (this.owners[grp] ||= { type: 'vault', grp, V: this });
    this.owners = {};
    for (const [grp, boxes] of Object.entries(groupBy(colsOf(r, r, true), 'grp'))) app.phys.addStatic(boxes, room, ownerOf(grp));
    // Türöffnung im Raum (lokal): Streifen der Bürowand davor ausblenden
    const dl = dp.p.clone().sub(rp.p).applyQuaternion(rp.q.clone().invert());
    this.doorX = dl.x;
    for (const [pn, node] of Object.entries(A.partNodes('vault'))) {
      const ud = node.userData;
      if (pn === 'shell' && !this.fb) continue;
      if (/^front_lo_/.test(pn) && +ud.x1 > dl.x - DOOR_W / 2 - .004 && +ud.x0 < dl.x + DOOR_W / 2 + .004) continue;
      const g = A.nodeGroup(node, true); place(g, r, node); room.add(g); g.userData.rest = g.quaternion.clone(); g.userData.ud = ud;
      const own = colsOf(node, node, true);
      if (/^cab\d_w[lr]$/.test(pn) || /^box_lid_/.test(pn)) { g.userData.noBatch = true; (this.parts ||= {})[pn] = g; }
      if (own.length) {
        g.updateMatrixWorld(true);
        const cols = app.phys.addStatic(own, g, ownerOf(own[0].grp || 'wall'));
        if (/^cab\d_w[lr]$/.test(pn)) this.moving.push({ g, boxes: own, cols });
      }
    }
    // ---- Tür
    const door = this.door = new THREE.Group(); door.name = 'vault_door';
    door.position.copy(dp.p); door.quaternion.copy(dp.q); app.scene.add(door); door.updateMatrixWorld(true);
    const Dn = A.partNodes('vault_door'), D = this.dparts = {}, delta = (t - TN) / 2;
    const add = (pn, parentG, parentNode) => {
      const node = Dn[pn]; if (!node) return null;
      const g = A.nodeGroup(node, true); place(g, parentNode, node); parentG.add(g);
      g.userData.rest = g.quaternion.clone(); g.userData.ud = node.userData; g.userData.noBatch = true; D[pn] = g; return g;
    };
    add('reveal', door, rd); add('casing_o', door, rd); add('casing_v', door, rd); add('leaf', door, rd);
    if (D.leaf) add('book', D.leaf, Dn.leaf);
    if (D.casing_v) add('lever', D.casing_v, Dn.casing_v);
    if (D.reveal) D.reveal.scale.z = t / TN;
    if (D.casing_o) { D.casing_o.position.z += delta; D.casing_o.userData.noBatch = false; }
    if (D.casing_v) D.casing_v.position.z -= delta;
    if (D.leaf) D.leaf.position.z -= delta;
    if (D.reveal) D.reveal.userData.noBatch = false;
    this.hinge = D.leaf ? D.leaf.position.clone() : new THREE.Vector3(.49, 0, -t / 2);
    this.leafAng = +(Dn.leaf?.userData.open ?? -1.6);
    this.bookAng = +(Dn.book?.userData.open ?? .42);
    this.leverAng = +(Dn.lever?.userData.open ?? -1.1);
    this.bookMark = Dn.book ? A.marks(Dn.book, Dn.book).m_book?.p.clone() : null;
    this.leverMark = Dn.lever ? A.marks(Dn.lever, Dn.lever).m_lever?.p.clone() : null;
    this.doorOwner = { type: 'vaultdoor', V: this };
    if (D.leaf) {
      door.updateMatrixWorld(true);
      const boxes = colsOf(Dn.leaf, Dn.leaf, true), cols = app.phys.addStatic(boxes, D.leaf, this.doorOwner);
      this.leafCols = { g: D.leaf, boxes, cols }; this.moving.push(this.leafCols);
    }
    // ---- Ersatzplatz: Öffnung in die Hallenwand schneiden (Kollision + Bild)
    if (this.fb) this._hole(dp, t);
    // ---- Innenraum (lokal) für inRoom/Licht, Lampen
    this.box = new THREE.Box3(new THREE.Vector3(-2, -.1, -1.5), new THREE.Vector3(2, 2.6, 1.5));
    for (const [n, m] of Object.entries(this.marks)) if (/^light_vault/.test(n)) {
      const L = new THREE.PointLight(m.ud?.color || '#e6efff', 0, 6.5, 1.8); L.position.copy(m.p); L.visible = false; L.userData.on = 8; room.add(L); this.lights.push(L);
    }
    this._cashVisual();
    this.ok = true;
  }
  // Ersatzplatz: Kollision der Hallenwand um die Öffnung herum neu aufteilen, Wand und Pinnwand im Bild wegschneiden (clippingPlanes)
  _hole(dp, t) {
    const app = this.app, P = app.phys, R = P.R;
    const ax = Math.abs(new THREE.Vector3(1, 0, 0).applyQuaternion(dp.q).x) > .7 ? 0 : 2;   // Wand läuft entlang x (0) oder z (2)
    const c = dp.p, h = [DOOR_W / 2, DOOR_H / 2, t / 2 + .08];
    const hole = { min: [0, 0, 0], max: [0, 0, 0] };
    for (const k of [0, 2]) { const e = k === ax ? h[0] : h[2]; hole.min[k] = c.getComponent(k) - e; hole.max[k] = c.getComponent(k) + e; }
    hole.min[1] = .004; hole.max[1] = DOOR_H;
    const clip = { min: [...hole.min], max: [...hole.max] }; clip.min[2 - ax] -= .35; clip.max[2 - ax] += .35;   // Bild: auch Sockelleiste vor der Wand
    const found = [];
    const half = { x: ax === 0 ? h[0] - .02 : h[2], y: DOOR_H / 2 - .1, z: ax === 2 ? h[0] - .02 : h[2] };
    P.world.intersectionsWithShape({ x: c.x, y: DOOR_H / 2, z: c.z }, { x: 0, y: 0, z: 0, w: 1 }, new R.Cuboid(half.x, half.y, half.z), col => {
      const o = P.owner.get(col.handle); if (o?.type === 'wall' && col.parent()?.isFixed?.() !== false) found.push(col); return true; });
    for (const col of found) {
      const q = col.rotation(); if (Math.abs(q.x) > .01 || Math.abs(q.z) > .01 || (Math.abs(q.y) > .01 && Math.abs(Math.abs(q.y) - 1) > .01)) continue;   // nur achsparallele Quader
      const he = col.halfExtents(), tr = col.translation(), mn = [tr.x - he.x, tr.y - he.y, tr.z - he.z], mx = [tr.x + he.x, tr.y + he.y, tr.z + he.z];
      const a0 = hole.min[ax], a1 = hole.max[ax], pieces = [];
      const box = (lo, hi) => { if (hi[0] - lo[0] > .005 && hi[1] - lo[1] > .005 && hi[2] - lo[2] > .005) pieces.push({ c: [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2], h: [(hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, (hi[2] - lo[2]) / 2], q: [0, 0, 0, 1] }); };
      const set = (arr, k, v) => { const o = [...arr]; o[k] = v; return o; };
      box(mn, set(mx, ax, Math.min(mx[ax], a0)));                                   // links der Öffnung
      box(set(mn, ax, Math.max(mn[ax], a1)), mx);                                   // rechts
      const lo = set(set(mn, ax, Math.max(mn[ax], a0)), 1, Math.max(mn[1], hole.max[1])), hi = set(mx, ax, Math.min(mx[ax], a1));
      box(lo, hi);                                                                  // Sturz
      if (hole.min[1] - mn[1] > .03) box(set(mn, ax, Math.max(mn[ax], a0)), set(set(mx, ax, Math.min(mx[ax], a1)), 1, hole.min[1]));
      const owner = P.owner.get(col.handle); P.removeColliders([col]);
      if (pieces.length) P.addStatic(pieces, new THREE.Object3D(), owner);
    }
    // Bild: Materialien der Halle an der Öffnung (Wand) bzw. vor der Wand (Pinnwand) clippen – nur die eigenen Lightmap-Materialien der Halle
    const r = app.renderer || app.world?.renderer; if (r) r.localClippingEnabled = true;
    // clipIntersection: weggeschnitten wird, was auf der negativen Seite ALLER Ebenen liegt → Normalen zeigen aus dem Quader heraus
    const planes = (mn, mx) => [new THREE.Plane(new THREE.Vector3(-1, 0, 0), mn[0]), new THREE.Plane(new THREE.Vector3(1, 0, 0), -mx[0]), new THREE.Plane(new THREE.Vector3(0, -1, 0), mn[1]),
      new THREE.Plane(new THREE.Vector3(0, 1, 0), -mx[1]), new THREE.Plane(new THREE.Vector3(0, 0, -1), mn[2]), new THREE.Plane(new THREE.Vector3(0, 0, 1), -mx[2])];
    const wallP = planes(clip.min, clip.max), corkP = planes(FB.cork.min, FB.cork.max);
    // Dreieck schneidet Quader? (Hüllquader überlappen und die Dreiecksebene trennt die Ecken des Quaders)
    const A_ = new THREE.Vector3(), B_ = new THREE.Vector3(), C_ = new THREE.Vector3(), N_ = new THREE.Vector3(), E_ = new THREE.Vector3();
    const triBox = (mn, mx) => {
      if (Math.max(A_.x, B_.x, C_.x) < mn[0] || Math.min(A_.x, B_.x, C_.x) > mx[0] || Math.max(A_.y, B_.y, C_.y) < mn[1] || Math.min(A_.y, B_.y, C_.y) > mx[1] || Math.max(A_.z, B_.z, C_.z) < mn[2] || Math.min(A_.z, B_.z, C_.z) > mx[2]) return false;
      N_.subVectors(B_, A_).cross(E_.subVectors(C_, A_)); let pos = 0, neg = 0;
      for (let i = 0; i < 8; i++) { const d = N_.dot(E_.set(i & 1 ? mx[0] : mn[0], i & 2 ? mx[1] : mn[1], i & 4 ? mx[2] : mn[2]).sub(A_)); if (d >= 0) pos++; if (d <= 0) neg++; }
      return pos > 0 && neg > 0;
    };
    const hits = (o, mn, mx) => {
      const p = o.geometry.attributes.position, ix = o.geometry.index, n = ix ? ix.count : p.count, M = o.matrixWorld;
      o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox.clone().applyMatrix4(M);
      if (bb.max.x < mn[0] || bb.min.x > mx[0] || bb.max.y < mn[1] || bb.min.y > mx[1] || bb.max.z < mn[2] || bb.min.z > mx[2]) return false;
      for (let i = 0; i + 2 < n; i += 3) {
        const a = ix ? ix.getX(i) : i, b = ix ? ix.getX(i + 1) : i + 1, c = ix ? ix.getX(i + 2) : i + 2;
        A_.fromBufferAttribute(p, a).applyMatrix4(M); B_.fromBufferAttribute(p, b).applyMatrix4(M); C_.fromBufferAttribute(p, c).applyMatrix4(M);
        if (triBox(mn, mx)) return true;
      }
      return false;
    };
    const hall = app.world?.hall; if (!hall) return;
    hall.updateMatrixWorld(true);
    this.clipped = [];
    hall.traverse(o => {
      if (!o.isMesh || !o.material || Array.isArray(o.material) || o.material.clippingPlanes?.length) return;
      const corkish = /^(hall_cork|hall_panel|hall_frame|paper|sign_y)$/.test(o.material.name);   // Pinnwand: ganz weg (ragt sonst seitlich unter der Zarge hervor)
      const cork = hits(o, FB.cork.min, FB.cork.max) && (corkish || !hits(o, clip.min, clip.max)), wall = !cork && hits(o, clip.min, clip.max);
      if (!wall && !cork) return;
      // Lightmap-Materialien der Halle gehören nur der Halle → direkt; geteilte Palettenmaterialien → eigene Kopie für dieses Hallen-Mesh
      let m = o.material;
      if (m.userData?.gi !== 'hall') { const c = m.clone(); c.userData = { ...m.userData }; delete c.userData.ccCloud; o.material = m = c; }
      m.clippingPlanes = wall ? wallP : corkP; m.clipIntersection = true; m.clipShadows = true; m.needsUpdate = true; this.clipped.push(m.name + (wall ? '' : ':cork'));
    });
  }
  // Geldbündel auf der Palette (InstancedMesh je Teilmesh von cash_stack)
  _cashVisual() {
    const grp = A.staticGroup('cash_stack'), mk = this.marks.m_cash; if (!grp || !mk) return;
    const bb = new THREE.Box3(); for (const m of grp.children) { m.geometry.computeBoundingBox(); bb.union(m.geometry.boundingBox); }
    const size = bb.getSize(new THREE.Vector3()), area = { w: +(mk.ud?.w || .56), d: +(mk.ud?.d || .76), h: +(mk.ud?.h || 1.1) };
    const gx = size.x + .006, gz = size.z + .006, cols = Math.max(1, Math.floor(area.w / gx)), rows = Math.max(1, Math.floor(area.d / gz)), lay = Math.max(1, Math.floor(area.h / size.y));
    const cap = Math.min(CASH_CAP, cols * rows * lay);
    const ims = grp.children.map(m => { const im = new THREE.InstancedMesh(m.geometry, m.material, cap); im.count = 0; im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false; this.room.add(im); return im; });
    for (let i = 0; i < cap; i++) {
      const L = Math.floor(i / (cols * rows)), k = i % (cols * rows), cx = k % cols, cz = Math.floor(k / cols);
      const j = Math.sin(i * 12.9898) * 43758.5453 % 1;   // fester Versatz je Bündel (kein Zufall zwischen Bildern)
      _v.set((cx - (cols - 1) / 2) * gx + j * .004, L * size.y - bb.min.y, (cz - (rows - 1) / 2) * gz).add(mk.p);
      _q.copy(mk.q).multiply(new THREE.Quaternion().setFromAxisAngle(UP, j * .05));
      _m.compose(_v, _q, _s.set(1, 1, 1));
      for (const im of ims) im.setMatrixAt(i, _m);
    }
    for (const im of ims) im.instanceMatrix.needsUpdate = true;
    this.cash = { ims, cap, per: cols * rows, size, area };
  }

  // ======================================================================= Abfragen
  avail() { return this.ok; }
  doorOpen() { return this.ok && this.a > .25; }
  inRoom(p) { if (!this.ok) return false; _v.copy(p); this.room.worldToLocal(_v); return this.box.containsPoint(_v); }
  hung() { return [...this.app.items.map.values()].filter(it => it.state === 'display' && it.ref?.vault); }
  _markW(name) { const m = this.marks[name]; if (!m) return null; this.room.updateMatrixWorld(true); return { p: m.p.clone().applyMatrix4(this.room.matrixWorld), q: this.room.quaternion.clone().multiply(m.q), ud: m.ud }; }
  _rows(cab) { return Object.entries(this.marks).filter(([n, m]) => /^hook_\d+$/.test(n) && (cab == null || +m.ud?.cab === cab)).map(([n, m]) => ({ n: +n.slice(5), cab: +m.ud?.cab, w: +(m.ud?.w || 1.3), h: +(m.ud?.h || .4), m })).sort((a, b) => a.n - b.n); }
  _vests() { return Object.keys(this.marks).filter(n => /^vest_\d+$/.test(n)).sort(); }
  _slots() { return Object.keys(this.marks).filter(n => /^slot_\d+_\d+$/.test(n)).sort(); }
  _figs() {   // Figuren, die das Türblatt nicht treffen darf (Füße, Welt)
    const a = this.app, out = [];
    out.push(a.player.pos);
    for (const P of a.coop?.players?.values?.() || []) { const p = P.tgt?.p || P.w?.pos; if (p) out.push(p); }
    for (const f of [...(a.staff?.workers || []), a.shop?.clerk?.w, ...(a.police?.R?.cops || []).map(C => C.w)]) if (f?.pos) out.push(f.pos);
    if (a.remoteActor?.tgt?.p) out.push(a.remoteActor.tgt.p);
    return out;
  }
  // Türblatt bei Öffnung k (0…1) trifft eine Figur? (Kreis gegen Rechteck in Scharnier-Koordinaten)
  _leafHits(k) {
    const th = ease(k) * this.leafAng, c = Math.cos(-th), s = Math.sin(-th);
    this.door.updateMatrixWorld(true);
    for (const f of this._figs()) {
      _v.copy(f); this.door.worldToLocal(_v); if (_v.y > DOOR_H + .2 || _v.y < -1.9) continue;
      const x = _v.x - this.hinge.x, z = _v.z - this.hinge.z;
      const u = x * c + z * s, w = -x * s + z * c;
      const du = Math.max(-LEAF.w - u, 0, u), dw = Math.max(-w, 0, w - LEAF.d);
      if (du * du + dw * dw < FIG_R * FIG_R) return true;
    }
    return false;
  }

  // Glastüren eines Schranks schwenken bis 0,7 m in den Raum: steht dort jemand, bleiben sie stehen
  _cabHits(i) {
    const R = this._rows(i)[0]; if (!R) return false;
    const cx = R.m.p.x, z0 = R.m.p.z + .465, w = .72;   // Schrank-Mitte, Vorderkante (Raum lokal: Lochwand + 0,465 m; +z = in den Raum)
    for (const f of this._figs()) {
      _v.copy(f); this.room.worldToLocal(_v);
      const dx = Math.max(Math.abs(_v.x - cx) - w, 0), dz = Math.max(z0 - _v.z, 0, _v.z - (z0 + .74));
      if (dx * dx + dz * dz < FIG_R * FIG_R) return true;
    }
    return false;
  }

  // ======================================================================= Tür
  // by = auslösende Stelle ('book' | 'lever' | 'leaf'); Host bzw. Einzelspieler
  toggle(by = 'book') {
    if (!this.ok || this.app.coop?.guest) return false;
    const V = this.S, open = !V.open;
    if (open && !V.found && by === 'book') { V.found = true; this.app.gainXp?.(XP_DOOR); this.app.ui?.toast(this.app.t('vault.toast.found', { n: XP_DOOR }), 'level'); this.app.events?.('vaultFound', { xp: XP_DOOR }); }
    this.setOpen(open); this.app.audio?.play(by === 'lever' ? 'lever' : 'click');
    return true;
  }
  setOpen(open) {
    if (!this.ok) return false;
    const V = this.S; if (!!V.open === !!open) return true;
    V.open = !!open; this.app.audio?.play('secret_door', { vol: .8 }); this.app.events?.('vault', { open: V.open });
    return true;
  }
  _doorStep(dt) {
    const want = this.S?.open ? 1 : 0; if (this.a === want) return;
    const step = dt / OPEN_S, next = want > this.a ? Math.min(want, this.a + step) : Math.max(want, this.a - step);
    if (this._leafHits(next)) {   // jemand steht im Schwenkbereich → anhalten (schließt nie auf eine Figur)
      if (this.app.time - this.blockT > 2.5 && !this.app.coop?.guest) { this.blockT = this.app.time; this.app.ui?.toast(this.app.t('vault.toast.blocked'), 'bad'); }
      this.blocked = true; return;
    }
    this.blocked = false; this.a = next;
  }
  _pose(dt) {
    const D = this.dparts, V = this.S; if (!V) return;
    const k = (x, w, sp) => { const y = x + (w - x) * Math.min(1, dt * sp); return Math.abs(w - y) < .002 ? w : y; };
    this.bk = k(this.bk, V.open ? 1 : 0, 5); this.lv = k(this.lv, V.open ? 1 : 0, 9);
    if (D.leaf) { D.leaf.quaternion.copy(D.leaf.userData.rest).multiply(_q.setFromAxisAngle(UP, ease(this.a) * this.leafAng)); }
    if (D.book) D.book.quaternion.copy(D.book.userData.rest).multiply(_q.setFromAxisAngle(X, ease(this.bk) * this.bookAng));
    if (D.lever) D.lever.quaternion.copy(D.lever.userData.rest).multiply(_q.setFromAxisAngle(X, ease(this.lv) * this.leverAng));
    for (let i = 0; i < 2; i++) {
      const c0 = this.cab[i], c1 = k(c0, V.cabs[i] ? 1 : 0, 4);
      this.cabBlocked = this.cabBlocked || [false, false];
      this.cabBlocked[i] = c1 !== c0 && this._cabHits(i);
      if (!this.cabBlocked[i]) this.cab[i] = c1;
      for (const s of ['wl', 'wr']) { const g = this.parts?.[`cab${i}_${s}`]; if (g) g.quaternion.copy(g.userData.rest).multiply(_q.setFromAxisAngle(UP, ease(this.cab[i]) * +(g.userData.ud?.open ?? 0))); }
    }
    // Deckel der Geldkassetten: offen, solange jemand am Käfig steht (nur Bild)
    const near = this.ok && this.app.player.pos.distanceTo(this._markW('m_cash').p.setY(this.app.player.pos.y)) < 1.9;
    this.lid = k(this.lid, near ? 1 : 0, 4);
    for (const n of ['box_lid_0', 'box_lid_1']) { const g = this.parts?.[n]; if (g) g.quaternion.copy(g.userData.rest).multiply(_q.setFromAxisAngle(X, ease(this.lid) * +(g.userData.ud?.open ?? -1.1))); }
    for (const M of this.moving) this._poseCols(M);
  }
  _poseCols(M) {
    M.g.updateMatrixWorld(true);
    const key = M.g.matrixWorld.elements.join(','); if (key === M.key) return; M.key = key;
    M.boxes.forEach((b, i) => {
      const c = M.cols[i]; if (!c) return;
      _m.compose(_v.fromArray(b.c), _q.fromArray(b.q), _s.set(1, 1, 1)).premultiply(M.g.matrixWorld).decompose(_v, _q, _s);
      if (c.setTranslationWrtParent) { c.setTranslationWrtParent({ x: _v.x, y: _v.y, z: _v.z }); c.setRotationWrtParent({ x: _q.x, y: _q.y, z: _q.z, w: _q.w }); }
      else { c.setTranslation({ x: _v.x, y: _v.y, z: _v.z }); c.setRotation({ x: _q.x, y: _q.y, z: _q.z, w: _q.w }); }
    });
  }

  // ======================================================================= Geld
  // Bargeld wird getragen (Leon 06.12.2026: „Geld … kann nicht in den Geheimraum gebracht werden“):
  // Büro-Tresor (Konto) → Hand → Geldkäfig und zurück. carry = $ in der Hand, gespeichert in eco.S.vault.
  carried() { return this.S?.carry || 0; }
  _deny(key) { this.app.ui?.toast(this.app.t(key), 'bad'); this.app.audio?.play('deny'); return 0; }
  // Tresor → Hand (vom Konto abgebucht)
  safeTake(n) {
    const e = this.app.eco, V = this.S; if (!this.ok || !e || !V) return 0;
    n = Math.floor(Math.min(n, e.S.money)); if (!(n > 0)) return this._deny('vault.toast.noMoney');
    e.S.money -= n; V.carry += n; this.app.audio?.play('cash_out', { vol: .6 }); this.app.events?.('cashCarry', { n, carry: V.carry });
    return n;
  }
  // Hand → Tresor (zurück aufs Konto)
  safePut(n) {
    const e = this.app.eco, V = this.S; if (!this.ok || !e || !V) return 0;
    n = Math.floor(Math.min(n, V.carry)); if (!(n > 0)) return this._deny('vault.toast.noCarry');
    V.carry -= n; e.S.money += n; this.app.audio?.play('cash', { vol: .6 }); this.app.events?.('cashCarry', { n: -n, carry: V.carry });
    return n;
  }
  // Hand → Geldkäfig
  cagePut(n) {
    const V = this.S; if (!this.ok || !V) return 0;
    n = Math.floor(Math.min(n, V.carry)); if (!(n > 0)) return this._deny('vault.toast.noCarry');
    V.carry -= n; V.cash += n; this.app.audio?.play('cash_out', { vol: .6 }); this.app.events?.('vaultCash', { n, cash: V.cash });
    return n;
  }
  // Geldkäfig → Hand
  cageTake(n) {
    const V = this.S; if (!this.ok || !V) return 0;
    n = Math.floor(Math.min(n, V.cash)); if (!(n > 0)) return this._deny('vault.toast.empty');
    V.cash -= n; V.carry += n; this.app.audio?.play('cash', { vol: .6 }); this.app.events?.('vaultCash', { n: -n, cash: V.cash });
    return n;
  }
  _carryToast(n, at) { if (n) this.app.ui?.toast(this.app.t(at === 'safe' ? (n > 0 ? 'vault.toast.safeOut' : 'vault.toast.safeIn') : (n > 0 ? 'vault.toast.in' : 'vault.toast.out'), { n: fmt(Math.abs(n)), v: fmt(at === 'safe' ? this.app.eco.S.money : this.S.cash), c: fmt(this.S.carry) }), 'money'); }
  _safe(ia) { return ia.tStation?.()?.type === 'safe'; }
  _cashOK() { return this.ok && !this.app.coop?.guest; }   // Koop-Gast: Geld gehört dem Gastgeber
  // Bargeld in der Hand: Bündel vor der Kamera (links unten), reine Funktion von carry
  _heldDraw() {
    const n = Math.min(HELD_MAX, Math.ceil(Math.max(0, this.S?.carry || 0) / BUNDLE));
    if (n === this.heldShown) return; this.heldShown = n;
    if (!this.held) {
      const grp = A.staticGroup('cash_stack'); if (!grp) return;
      const bb = new THREE.Box3(); for (const m of grp.children) { m.geometry.computeBoundingBox(); bb.union(m.geometry.boundingBox); }
      const size = bb.getSize(new THREE.Vector3()), sc = .1 / Math.max(.01, size.x);
      this.held = new THREE.Group(); this.held.name = 'held_cash'; this.held.renderOrder = 2;
      for (let i = 0; i < HELD_MAX; i++) {
        const b = new THREE.Group(); b.position.set(Math.sin(i * 7.3) * .004, (i * size.y - bb.min.y) * sc, Math.cos(i * 5.1) * .004); b.rotation.y = Math.sin(i * 3.7) * .06;
        for (const m of grp.children) { const x = new THREE.Mesh(m.geometry, m.material); x.frustumCulled = false; x.castShadow = false; b.add(x); }
        b.scale.setScalar(sc); this.held.add(b);
      }
      this.held.position.set(-.3, -.3, -.62); this.held.rotation.set(.45, .55, 0);
      this.app.camera.add(this.held);
    }
    this.held.visible = n > 0; this.held.children.forEach((b, i) => { b.visible = i < n; });
  }
  deposit(n) {
    const e = this.app.eco, V = this.S; if (!this.ok || !e || !V) return 0;
    n = Math.floor(Math.min(n, e.S.money)); if (!(n > 0)) { this.app.ui?.toast(this.app.t('vault.toast.noMoney'), 'bad'); this.app.audio?.play('deny'); return 0; }
    e.S.money -= n; V.cash += n; this.app.audio?.play('cash_out', { vol: .6 }); this.app.events?.('vaultCash', { n, cash: V.cash });
    return n;
  }
  withdraw(n) {
    const e = this.app.eco, V = this.S; if (!this.ok || !e || !V) return 0;
    n = Math.floor(Math.min(n, V.cash)); if (!(n > 0)) { this.app.ui?.toast(this.app.t('vault.toast.empty'), 'bad'); this.app.audio?.play('deny'); return 0; }
    V.cash -= n; e.S.money += n; this.app.audio?.play('cash', { vol: .6 }); this.app.events?.('vaultCash', { n: -n, cash: V.cash });
    return n;
  }
  _cashToast(n) { if (n) this.app.ui?.toast(this.app.t(n > 0 ? 'vault.toast.in' : 'vault.toast.out', { n: fmt(Math.abs(n)), v: fmt(this.S.cash) }), 'money'); }
  _cashDraw() {
    const C = this.cash, V = this.S; if (!C || !V) return;
    const want = Math.min(C.cap, Math.ceil(Math.max(0, V.cash) / BUNDLE));
    if (want !== this.cashShown) { this.cashShown = want; for (const im of C.ims) im.count = want; }
  }

  // ======================================================================= Ware
  // Waffe in einen Schrank: nächste Reihe zum Zielpunkt mit genug Platz; Waffen liegen nebeneinander auf den Auflagen
  hangGun(it, cab = null, near = null) {
    if (!this.ok || !it?.key?.startsWith('w:')) return false;
    const K = it.K, sz = K.size, rows = this._rows(cab);
    if (sz.y > .4) return false;
    if (near) rows.sort((a, b) => this._markW('hook_' + a.n).p.distanceTo(near) - this._markW('hook_' + b.n).p.distanceTo(near));
    for (const R of rows) {
      const used = this.hung().filter(x => x.ref.vault === 'cab' && x.ref.row === R.n).map(x => [x.ref.x - x.K.size.x / 2, x.ref.x + x.K.size.x / 2]).sort((a, b) => a[0] - b[0]);
      let x0 = -R.w / 2, at = null;
      for (const [a, b] of [...used, [R.w / 2, R.w / 2]]) { if (a - x0 >= sz.x + .025) { at = x0 + .012 + sz.x / 2; break; } x0 = Math.max(x0, b); }
      if (at == null) continue;
      this._placeGun(it, R.n, at); this.app.audio?.play('clack'); this.app.events?.('vaultHang', { key: it.key, row: R.n });
      return true;
    }
    return false;
  }
  _placeGun(it, row, x) {
    const m = this.marks['hook_' + row], K = it.K, sz = K.size;
    const q = this.room.quaternion.clone().multiply(m.q);
    const L = new THREE.Vector3(x, .02 + sz.y / 2, .03 + sz.z / 2).sub(K.center).applyQuaternion(m.q).add(m.p);
    this.room.updateMatrixWorld(true);
    this.app.items.fixed(it, L.applyMatrix4(this.room.matrixWorld), q, 'display', { vault: 'cab', row, x: +x.toFixed(4) });
  }
  // Weste auf den nächsten freien Bügel
  hangVest(it, near = null) {
    if (!this.ok || !isVest(it?.key)) return false;
    // crate-defense: Westen sind getragen gebaut (Brust/Rücken mit Taschen, 0,31–0,41 m tief) – ein Bügel ist frei, wenn die Weste nicht in die Nachbarn
    // ragt (Abstand der Haken ≥ halbe Tiefe beider); bei 0,22 m Hakenabstand passen so 4 flache oder 2 tiefe Westen
    const K = it.K, vs = this.hung().filter(x => x.ref.vault === 'vest');
    const fits = n => { const p = this._markW(n).p; return vs.every(x => x.ref.hook !== n && p.distanceTo(this._markW(x.ref.hook).p) >= (K.size.z + x.K.size.z) / 2 + .005); };
    const free = this._vests().filter(fits);
    if (!free.length || K.size.z > .45) return false;
    if (near) free.sort((a, b) => this._markW(a).p.distanceTo(near) - this._markW(b).p.distanceTo(near));
    this._placeVest(it, free[0]); this.app.audio?.play('clack'); this.app.events?.('vaultHang', { key: it.key, vest: free[0] });
    return true;
  }
  _placeVest(it, hook) {
    const m = this.marks[hook], K = it.K, q = this.room.quaternion.clone().multiply(m.q);
    const L = new THREE.Vector3(0, -.02 - K.size.y / 2, 0).sub(K.center).applyQuaternion(m.q).add(m.p);
    this.room.updateMatrixWorld(true);
    this.app.items.fixed(it, L.applyMatrix4(this.room.matrixWorld), q, 'display', { vault: 'vest', hook });
  }
  // Regalfach am Punkt: Ware des Fachs + neues Teil ordentlich einräumen (false, wenn es nicht passt)
  _slotAt(point) {
    let best = null, bd = 1e9;
    for (const n of this._slots()) { const w = this._markW(n), d = w.p.distanceTo(point) + Math.max(0, w.p.y - point.y - .05) * 3; if (d < bd) { bd = d; best = { n, ...w }; } }
    return best;
  }
  _slotItems(s) {
    const area = { w: +(s.ud?.w || .43), d: +(s.ud?.d || .38), h: +(s.ud?.h || .38) }, inv = s.q.clone().invert(), its = [];
    for (const it of this.app.items.map.values()) {
      if (it.state !== 'free') continue;
      const c = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).sub(s.p).applyQuaternion(inv);
      if (Math.abs(c.x) < area.w / 2 + .04 && Math.abs(c.z) < area.d / 2 + .06 && c.y > -.05 && c.y < area.h + .05) its.push(it);
    }
    return { area, its };
  }
  _fits(its, area) {
    const sizes = its.map(it => { const f = it.K.size; return kindOf(it.key).rest === 'side' ? { fx: f.x, fz: f.y, fh: f.z } : { fx: f.x, fz: f.z, fh: f.y }; });
    const P = pack(its.map(it => it.key), area, sizes);
    return P.top <= area.h + .01 && P.poses.every(p => p && !p.over);
  }
  shelfPut(it, point) {
    if (!this.ok || !SHELF_OK(it.key)) return false;
    const s = this._slotAt(point); if (!s) return false;
    const { area, its } = this._slotItems(s), all = [...its, it];
    if (!this._fits(all, area)) return false;
    if (it.state === 'hand') this.app.items.free(it, s.p.clone().add(new THREE.Vector3(0, .1, 0)), restQuat(it.key, 0), { sleep: true });
    this.app.stations.lay(s.q, s.p, area, all); this.app.audio?.play('put'); this.app.events?.('vaultShelf', { key: it.key, slot: s.n });
    return true;
  }

  // ======================================================================= Eingaben
  _ownerOf(ia) { const o = ia.target?.owner; return o?.V === this ? o : null; }
  _gunIn(ia) { const it = ia.tItem?.(); return it?.ref?.vault ? it : null; }
  _cabOf(ia) { const o = this._ownerOf(ia), it = this._gunIn(ia); if (o && /^cab\d$/.test(o.grp)) return +o.grp[3]; if (it?.ref?.vault === 'cab') return this._rows().find(R => R.n === it.ref.row)?.cab ?? null; return null; }
  _rayPt(ia, p, r) { if (!ia.origin || !ia.dir) return -1; _v.copy(p).sub(ia.origin); const d = _v.dot(ia.dir); if (d < 0 || d > REACH || _v.lengthSq() - d * d > r * r) return -1; return d; }
  _bookHit(ia) {
    if (!this.ok || !this.bookMark || !this.dparts.book) return false;
    const p = this.bookMark.clone().applyMatrix4(this.dparts.book.matrixWorld), d = this._rayPt(ia, p, BOOK_R); if (d < 0) return false;
    const f = ia.far; return !f || f.owner === this.doorOwner || f.toi >= d - .08;
  }
  _leverHit(ia) {
    if (!this.ok || !this.leverMark || !this.dparts.lever) return false;
    const p = this.leverMark.clone().applyMatrix4(this.dparts.lever.matrixWorld), d = this._rayPt(ia, p, .07); if (d < 0) return false;
    const f = ia.far; return !f || f.toi >= d - .12;
  }
  // Türblatt angezielt: von innen (Raumseite) immer, von außen nur, wenn es offen steht (zu = getarnt, nur das Buch reagiert)
  _leafBack(ia) {
    if (ia.target?.owner !== this.doorOwner) return false;
    if (this.S?.open) return true;
    _v.copy(ia.origin); this.door.worldToLocal(_v); return _v.z < this.hinge.z - .05 || this.inRoom(this.app.player.pos);
  }
  _cage(ia) { const o = this._ownerOf(ia); return o?.grp === 'cage'; }
  _use(ia) {
    if (!this.ok) return false;
    if (this._bookHit(ia)) return this.toggle('book');
    if (this._leverHit(ia)) return this.toggle('lever');
    if (this._leafBack(ia)) return this.toggle('leaf');
    const it = this._gunIn(ia);
    if (it && isVest(it.key) && it.ref.vault === 'vest') { this.app.events?.('vestEquip', it); return true; }
    const cab = this._cabOf(ia);
    if (cab != null) { const V = this.S; V.cabs[cab] = V.cabs[cab] ? 0 : 1; this.app.audio?.play(V.cabs[cab] ? 'lid' : 'clunk', { vol: .7 }); return true; }
    if (this._cage(ia) && this._cashOK()) { this._carryToast(this.cagePut(this.S.carry), 'cage'); return true; }
    if (this._safe(ia) && this._cashOK() && this.S.carry > 0) { this._carryToast(-this.safePut(this.S.carry), 'safe'); return true; }
    return false;
  }
  _primary(ia) {
    if (!this.ok) return false;
    if (this._cage(ia) && this._cashOK() && !ia.handCount()) { this._carryToast(-this.cageTake(STEP), 'cage'); return true; }
    if (this._safe(ia) && this._cashOK() && !ia.handCount() && !ia.carry) { this._carryToast(this.safeTake(STEP), 'safe'); return true; }
    if (this._bookHit(ia)) return true;   // Buch nicht „aufheben“
    return false;
  }
  _secondary(ia) {
    if (!this.ok) return false;
    const h = ia.handKind();
    if (this._cage(ia) && this._cashOK() && !h) { this._carryToast(this.cagePut(STEP), 'cage'); return true; }
    if (this._safe(ia) && this._cashOK() && !h) { this._carryToast(-this.safePut(STEP), 'safe'); return true; }
    if (!h || ia.carry) return false;
    const o = this._ownerOf(ia), cab = this._cabOf(ia), pt = ia.target?.point;
    if (h.key.startsWith('w:') && cab != null) {
      const V = this.S;
      if (this.hangGun(h, cab, pt)) { if (!V.cabs[cab]) V.cabs[cab] = 1; ia._fromHand(h); }
      else { this.app.ui?.toast(this.app.t(h.K.size.y > .4 ? 'vault.toast.gunBig' : 'vault.toast.cabFull'), 'bad'); this.app.audio?.play('deny'); }
      return true;
    }
    if (isVest(h.key) && (o?.grp === 'vest' || this._gunIn(ia)?.ref?.vault === 'vest')) {
      if (this.hangVest(h, pt)) ia._fromHand(h); else { this.app.ui?.toast(this.app.t('vault.toast.vestFull'), 'bad'); this.app.audio?.play('deny'); }
      return true;
    }
    if (o?.grp === 'shelf' || (ia.tItem?.() && pt && this.inRoom(pt) && this._slotAt(pt)?.p.distanceTo(pt) < .45)) {
      if (!SHELF_OK(h.key)) { this.app.ui?.toast(this.app.t('vault.toast.shelfOnly'), 'bad'); this.app.audio?.play('deny'); return true; }
      if (!pt) return false;
      if (this.shelfPut(h, pt)) ia._fromHand(h); else { this.app.ui?.toast(this.app.t('vault.toast.shelfFull'), 'bad'); this.app.audio?.play('deny'); }
      return true;
    }
    return false;
  }
  _key(code, ia) {
    if (!this.ok || this.app.coop?.guest) return false;
    if (code === 'KeyF' && this._cage(ia)) { this._carryToast(-this.cageTake(this.S.cash), 'cage'); return true; }
    if (code === 'KeyF' && this._safe(ia) && !ia.handCount() && !ia.carry) { this._carryToast(this.safeTake(this.app.eco.S.money), 'safe'); return true; }
    if (code === 'KeyT' && this._ownerOf(ia)?.grp === 'shelf' && ia.target?.point) {
      const s = this._slotAt(ia.target.point), { area, its } = this._slotItems(s);
      if (its.length) { this.app.stations.lay(s.q, s.p, area, its); this.app.audio?.play('tidy'); }
      return true;
    }
    return false;
  }
  _prompt(ia, P) {
    if (!this.ok) return false;
    const t = this.app.t, V = this.S, h = ia.handKind();
    if (this._bookHit(ia)) { P.title = t('vault.book'); P.sub = t(V.open ? 'vault.book.subOpen' : 'vault.book.sub'); P.keys.push(['E', t(V.open ? 'vault.k.push' : 'vault.k.pull')]); return true; }
    if (this._leverHit(ia)) { P.title = t('vault.lever'); P.keys.push(['E', t(V.open ? 'vault.k.close' : 'vault.k.open')]); return true; }
    if (this._leafBack(ia)) { P.title = t('vault.door'); if (this.blocked) P.sub = t('vault.toast.blocked'); P.keys.push(['E', t(V.open ? 'vault.k.close' : 'vault.k.open')]); return true; }
    if (this._cage(ia)) {
      P.title = t('vault.cash'); P.sub = t('vault.cash.sub', { v: fmt(V.cash), c: fmt(V.carry) });
      if (this.app.coop?.guest) return true;
      if (!h && V.cash > 0) P.keys.push(['LMB', t('vault.k.take', { n: fmt(Math.min(STEP, V.cash)) })]);
      if (!h && V.carry > 0) P.keys.push(['RMB', t('vault.k.put', { n: fmt(Math.min(STEP, V.carry)) })]);
      if (V.carry > 0) P.keys.push(['E', t('vault.k.putAll')]);
      if (V.cash > 0) P.keys.push(['F', t('vault.k.takeAll')]);
      if (!V.carry && !V.cash) P.sub += ' · ' + t('vault.cash.hint');
      return true;
    }
    if (this._safe(ia) && !this.app.coop?.guest) {
      const m = this.app.eco.S.money, free = !h && !ia.carry;
      P.title = t('st.safe'); P.sub = t('vault.safe.sub', { m: fmt(m), c: fmt(V.carry) });
      if (free && m > 0) P.keys.push(['LMB', t('vault.k.take', { n: fmt(Math.min(STEP, Math.floor(m))) })]);
      if (!h && V.carry > 0) P.keys.push(['RMB', t('vault.k.put', { n: fmt(Math.min(STEP, V.carry)) })], ['E', t('vault.k.putAll')]);
      if (free && m > 0) P.keys.push(['F', t('vault.k.takeAll')]);
      return true;
    }
    const it = this._gunIn(ia);
    if (it) {
      P.title = itemName(t, it); P.sub = t(it.ref.vault === 'vest' ? 'vault.vest' : 'vault.cab', { n: (this._rows().find(R => R.n === it.ref.row)?.cab ?? 0) === 0 ? 'A' : 'B' });
      if (!h || h.key === it.key) P.keys.push(['LMB', t('key.take')]);
      if (it.ref.vault === 'vest') P.keys.push(['E', t('vault.k.wear')]);
      if (h && (h.key.startsWith('w:') && it.ref.vault === 'cab' || isVest(h.key) && it.ref.vault === 'vest')) P.keys.push(['RMB', t('vault.k.hang')]);
      return true;
    }
    const o = this._ownerOf(ia), cab = this._cabOf(ia);
    if (cab != null) {
      const n = this.hung().filter(x => x.ref.vault === 'cab' && this._rows(cab).some(R => R.n === x.ref.row)).length;
      P.title = t('vault.cab', { n: cab ? 'B' : 'A' }); P.sub = t('vault.cab.sub', { n });
      if (this.cabBlocked?.[cab]) P.sub = t('vault.cab.blocked');
      P.keys.push(['E', t(V.cabs[cab] ? 'vault.k.lock' : 'vault.k.unlock')]);
      if (h?.key.startsWith('w:')) P.keys.push(['RMB', t('vault.k.hang')]);
      return true;
    }
    if (o?.grp === 'vest') {
      const n = this.hung().filter(x => x.ref.vault === 'vest').length;
      P.title = t('vault.vests'); P.sub = t('vault.vests.sub', { n, cap: this._vests().length });
      if (isVest(h?.key)) P.keys.push(['RMB', t('vault.k.hang')]);
      return true;
    }
    if (o?.grp === 'shelf') {
      P.title = t('vault.shelf'); P.sub = t('vault.shelf.sub');
      if (h && SHELF_OK(h.key)) P.keys.push(['RMB', t('key.put')]);
      P.keys.push(['T', t('key.tidy')]);
      return true;
    }
    return false;
  }

  // ======================================================================= Ablauf
  refresh() { if (!this.ok) return; this.S; this._lightsOn(); }
  _lightsOn() {
    const cam = this.app.camera?.position, on = !!cam && (this.inRoom(cam) || this.a > .02);
    for (const L of this.lights) { L.visible = on; L.intensity = on ? L.userData.on : 0; }
  }
  update(dt) {
    if (!this.ok || !this.S) return;
    this._doorStep(dt);
  }
  frame(dt) {
    if (!this.ok || !this.S) return;
    if (this.app.paused) dt = 0;
    this._pose(dt); this._lightsOn(); this._cashDraw(); this._heldDraw();
  }
  save() { return { v: 1 }; }
  // Laden: hängende Ware an die (evtl. verschobenen) Plätze; was nicht mehr passt, fällt vor die Schränke
  load() {
    if (!this.ok) return;
    const V = this.S; this.a = V.open ? 1 : 0; this.bk = this.lv = this.a; this.cab = V.cabs.map(c => c ? 1 : 0); this.cashShown = -1; this.heldShown = -1;
    for (const it of this.hung()) {
      const r = it.ref;
      if (r.vault === 'cab' && this.marks['hook_' + r.row] && Number.isFinite(+r.x)) this._placeGun(it, r.row, +r.x);
      else if (r.vault === 'vest' && this.marks[r.hook] && isVest(it.key)) this._placeVest(it, r.hook);
      else { const p = this.room.localToWorld(new THREE.Vector3(0, .3, .3)); this.app.items.free(it, p, it.pose.q.clone()); }
    }
    this._pose(1);
  }
  clear() { this.a = 0; this.bk = this.lv = 0; this.cab = [0, 0]; this.cashShown = -1; this.heldShown = -1; this.blocked = false; if (this.ok) this._pose(1); }

  // ======================================================================= Tests
  state() {
    if (!this.ok) return { ok: false };
    const V = this.S, w = p => p.toArray().map(x => +x.toFixed(3));
    const D = this.dparts, book = this.bookMark && D.book ? this.bookMark.clone().applyMatrix4(D.book.matrixWorld) : null, lever = this.leverMark && D.lever ? this.leverMark.clone().applyMatrix4(D.lever.matrixWorld) : null;
    return { ok: true, fb: this.fb, t: +this.t.toFixed(3), open: !!V.open, a: +this.a.toFixed(3), blocked: !!this.blocked, cash: V.cash, carry: V.carry || 0, held: this.heldShown, found: !!V.found, btn: !!V.btn, cabs: [...V.cabs],
      room: { p: w(this.room.position), ry: +new THREE.Euler().setFromQuaternion(this.room.quaternion, 'YXZ').y.toFixed(3) },
      door: { p: w(this.door.position), ry: +new THREE.Euler().setFromQuaternion(this.door.quaternion, 'YXZ').y.toFixed(3) },
      book: book && w(book), lever: lever && w(lever), cage: w(this._markW('m_cash').p), hooks: this._rows().map(R => ({ n: R.n, cab: R.cab, p: w(this._markW('hook_' + R.n).p) })),
      vests: this._vests().map(n => ({ n, p: w(this._markW(n).p) })), slots: this._slots().map(n => ({ n, p: w(this._markW(n).p) })),
      hung: this.hung().map(it => ({ id: it.id, key: it.key, ref: it.ref })), cashShown: this.cashShown, lights: this.lights.filter(L => L.visible).length, clipped: this.clipped || [] };
  }
}

// ---------- Hilfen ----------
// Kollisionsquader unter node relativ zu base (verschachtelte Teile ausgelassen): [{c, h, q, grp}]
function colsOf(node, base, skipParts) {
  const inv = new THREE.Matrix4().copy(base.matrixWorld).invert(), out = [];
  node.traverse(o => {
    if (!o.isMesh || !o.userData?.col) return;
    if (skipParts) for (let p = o.parent; p && p !== node; p = p.parent) if (p.userData?.part) return;
    o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox;
    const m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld), p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3();
    m.decompose(p, q, s);
    const c = bb.getCenter(new THREE.Vector3()).multiply(s).applyQuaternion(q).add(p), h = bb.getSize(new THREE.Vector3()).multiply(s).multiplyScalar(.5);
    out.push({ c: c.toArray(), h: [Math.abs(h.x), Math.abs(h.y), Math.abs(h.z)], q: q.toArray(), grp: o.userData.grp || 'wall' });
  });
  return out;
}
const groupBy = (list, k) => list.reduce((o, x) => ((o[x[k]] ||= []).push(x), o), {});
// Group g an die Lage von node relativ zu parentNode setzen
function place(g, parentNode, node) {
  new THREE.Matrix4().copy(parentNode.matrixWorld).invert().multiply(node.matrixWorld).decompose(g.position, g.quaternion, g.scale);
}
