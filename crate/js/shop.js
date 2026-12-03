// Hinterhofladen (crate/LABOR.md §3): shop.glb (Rollgitter, Fächer shop_slot_*, Vitrine case_slot_*), Kundschaft aus people.glb,
// Verkauf am Fenster (RMB mit passender Ware auf den Kunden), Verkäufer clerk bedient aus den Ladenfächern, Kamera-Klingel.
// Modul (app.use). Ladenfächer sind Stationen 'xshelf' → Fach-API in zones.js (xslots, Etiketten mit L, Plaketten mit Warenbild).
// Schnittstelle (Laptop, Tests): app.shop.state() · spawn(c?) · give(c, n) (Verkauf an Kunde c) · customers · stockKinds()
// Kundschaft wird nicht gespeichert (save liefert nur den Ankunftszähler).
// Nachschub (Labor 2.0, Leon 02.12.2026): Der Verkäufer füllt bei Leerlauf (keine Kundschaft) die Ladenfächer selbst auf – Etikett = Art,
//   sonst die Art im Fach, sonst (leeres Fach) die Labor-Ware mit dem kleinsten Ladenbestand. Quellen: Laborregale und offenes Versteck
//   (nur bei offener Geheimtür), Hallenregale (nur Arten mit Ladenetikett bzw. Labor-Ware). Wege über das Personalnetz (staff.nav).
import * as THREE from 'three';
import * as A from './assets.js';
import { kindId } from './assets.js';
import { kindOf } from './data.js';
import { itemName } from './interact.js';
import { makePerson, placePerson, removePerson, walk, stepPerson, face, bubble } from './people.js';
import { pack } from './layout.js';

const UP = new THREE.Vector3(0, 1, 0);
const _v = new THREE.Vector3();
const QMAX = 4;                                  // Plätze in der Schlange (+ Fenster)
// Ersatz-Laden (shop.glb fehlt): Container im Nordhof, Fenster nach Osten zur Gasse
const FB = { x0: 35.2, z0: -16.4, x1: 40.4, z1: -11.4, win: [40.4, -13.9] };
const FB_SPOTS = {
  spot_shop_counter: [39.5, 0, -13.9, -Math.PI / 2], spot_shop_window: [41.2, 0, -13.9, -Math.PI / 2], spot_shop_spawn: [47.2, 0, -30, 0],
  spot_shop_queue_1: [41.9, 0, -15.1, 0], spot_shop_queue_2: [42.3, 0, -16.2, 0], spot_shop_queue_3: [42.6, 0, -17.3, 0], spot_shop_queue_4: [42.9, 0, -18.4, 0],
  spot_shop_neon: [40.55, 2.6, -13.9, Math.PI / 2], spot_shop_case: [37.8, 0, -12, Math.PI], spot_shop_cam: [40.2, 2.4, -11.6, Math.PI / 2], spot_shop_clerk: [39.3, 0, -12.8, -Math.PI / 2],
};
const FB_SLOTS = [[35.65, .9], [35.65, 1.45], [35.65, 2.0]].flatMap(([x, y]) => [-15.6, -14.5, -13.4].map(z => [x, y, z]));
const wrapYaw = q => new THREE.Euler().setFromQuaternion(q, 'YXZ').y;

export class Shop {
  constructor() { this.name = 'shop'; this.customers = []; this.shelves = []; this.parts = {}; this.acc = 0; this.n = 0; this.open = 0; this.clerk = null; this.extra = []; }
  init(app) {
    this.app = app; this._build();
    app.hooks.push({ secondary: ia => this._secondary(ia), prompt: (ia, P) => this._prompt(ia, P), use: ia => this._use(ia) });
    app.shop = this;
  }
  // ---------- Aufbau ----------
  _build() {
    const app = this.app, W = app.world, r = A.tpl('shop');
    if (r) {
      const grp = this.grp = A.staticGroup('shop', p => p !== r && !!p.userData?.part); app.scene.add(grp); grp.updateMatrixWorld(true);
      for (const [pn, node] of Object.entries(A.partNodes('shop'))) {
        const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
        m.decompose(g.position, g.quaternion, g.scale); grp.add(g); g.userData.rest = g.quaternion.clone(); g.userData.restP = g.position.clone(); g.userData.ud = node.userData; this.parts[pn] = g;
      }
      const mk = A.marks(r); this.marks = mk;
      // Kundenweg (net=customer) bleibt im Laden – nicht ins Personalnetz (nav.js liest W.spots nav_*)
      this.custNav = {};
      for (const [n, m] of Object.entries(mk)) {
        if (/^nav_shop_/.test(n) && m.ud?.net === 'customer') { this.custNav[n] = { p: m.p.clone(), q: m.q.clone(), ud: m.ud }; continue; }
        if (!W.spots[n]) W.spots[n] = { p: m.p.clone(), q: m.q.clone(), ud: m.ud };
      }
      this.real = true; grp.visible = false;   // erst nach dem Kauf zeigen
      this.boxes = A.colBoxes(r, r, p => p !== r && p.userData?.part === 'shutter');
      this.shutBoxes = A.colSplit('shop').parts.shutter || [];
    } else this._fb();
    if (!r) for (const [n, v] of Object.entries(FB_SPOTS)) if (!W.spots[n]) W.spots[n] = { p: new THREE.Vector3(v[0], v[1], v[2]), q: new THREE.Quaternion().setFromAxisAngle(UP, v[3]), ud: {} };
    if (!W.spots.spot_shop_clerk) {   // Platz des Verkäufers: hinter der Theke, etwas zum Regal hin
      const c = W.spots.spot_shop_counter, sh = Object.values(this.marks).find((m, i) => /^shop_slot_/.test(Object.keys(this.marks)[i]));
      const p = c.p.clone(); if (sh) p.lerp(new THREE.Vector3(sh.p.x, 0, sh.p.z), .3); p.x += .7;
      W.spots.spot_shop_clerk = { p, q: c.q.clone(), ud: {} };
    }
    // Lichter (höchstens 2, gleich zu Beginn mit Stärke 0 → keine Shader-Neubauten beim Kauf)
    this.lights = Object.entries(W.spots).filter(([n]) => /^light_shop_(1|alley)$/.test(n)).map(([, s]) => { const L = new THREE.PointLight(s.ud?.color || '#ffe2b0', 0, 10, 1.7); L.position.copy(s.p); L.visible = false; L.userData.on = 6 * Math.min(3, +(s.ud?.power || 120) / 60); app.scene.add(L); return L; });
    // Fächer → Stationen 'xshelf' (eine je Ausrichtung), Kollisionsquader nahe einem Fach gehören zur Station (Zielen, Etikett mit L)
    const slots = Object.entries(this.marks).filter(([n]) => /^shop_slot_/.test(n));
    this.shelves = this._shelves(slots, 'spot_shop_shelf');
    const own = new Map(); for (const b of this.boxes) { const c = new THREE.Vector3().fromArray(b.c).applyMatrix4(this.grp.matrixWorld); const sh = this.shelves.find(st => Object.keys(st.marks).some(n => app.world.markWorld(st, n).p.distanceTo(c) < .75)); own.set(b, sh || { type: 'wall' }); }
    this.cols = []; for (const [b, o] of own) this.cols.push(...app.phys.addStatic([b], this.grp, o));
    for (const st of this.shelves) st.cols = [];
    this._show(false, true);
    // Rollgitter: Kollision, solange es unten ist
    if (this.shutBoxes.length && this.parts.shutter) { this.parts.shutter.updateMatrixWorld(true); this.shutCols = app.phys.addStatic(this.shutBoxes, this.parts.shutter, { type: 'wall' }); }
    // Schild „bald geöffnet“ am Fenster
    const ws = W.spots.spot_shop_window, cs = W.spots.spot_shop_counter;
    const dir = cs ? cs.p.clone().sub(ws.p).setY(0).normalize() : new THREE.Vector3(0, 0, 1);
    this.sign = new THREE.Mesh(new THREE.PlaneGeometry(.9, .32), new THREE.MeshStandardMaterial({ map: this._signTex(), roughness: .7 }));
    this.sign.position.copy(ws.p).addScaledVector(dir, .32).setY(1.45); this.sign.lookAt(ws.p.clone().setY(1.55)); this.sign.position.addScaledVector(dir, -.02);
    app.scene.add(this.sign);
    // Licht des Leuchtschilds (gleich zu Beginn anlegen, Stärke 0)
    const ns = W.spots.spot_shop_neon; this.neonL = new THREE.PointLight('#ff3ca0', 0, 8, 1.8); this.neonL.visible = false; this.neonL.position.copy(ns.p).addScaledVector(dir.clone().negate(), .5); app.scene.add(this.neonL);
    // Wege der Kundschaft (nav_shop_*)
    this._graph();
  }
  _fb() {
    const app = this.app, g = this.grp = new THREE.Group(), boxes = this.boxes = [], { x0, z0, x1, z1, win } = FB, H = 2.9;
    const brick = A.flatMat('fb_shop_brick', 0x8a4a35, .9), floor = A.flatMat('fb_shop_floor', 0x6b6a66, .8), wood = A.flatMat('fb_shop_wood', 0x6e5038, .7), steel = A.flatMat('fb_shop_steel', 0x8c9298, .5, .5);
    const B = (m, x, y, z, w, h, d, col = true, par = g) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; par.add(b); if (col) boxes.push({ c: [x, y, z], h: [w / 2, h / 2, d / 2], q: [0, 0, 0, 1] }); return b; };
    const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
    B(floor, cx, .01, cz, x1 - x0, .02, z1 - z0, false);
    B(brick, cx, H / 2, z0, x1 - x0, H, .24); B(brick, x0, H / 2, cz, .24, H, z1 - z0);
    B(brick, cx - .8, H / 2, z1, x1 - x0 - 1.6, H, .24); B(brick, x1 - .4, 2.4, z1, .8, 1, .24);   // Tür zum Hof (Westteil der Nordwand offen)
    B(brick, x1, .55, win[1], .24, 1.1, 1.6); B(brick, x1, 2.45, win[1], .24, .9, 1.6);           // Fenster mit Brüstung
    B(brick, x1, H / 2, (z0 + win[1] - .8) / 2, .24, H, win[1] - .8 - z0); B(brick, x1, H / 2, (win[1] + .8 + z1) / 2, .24, H, z1 - win[1] - .8);
    B(brick, cx, H + .06, cz, x1 - x0 + .3, .12, z1 - z0 + .3, false);
    B(wood, x1 - .45, .95, win[1], .6, .08, 1.7); B(wood, x1 - .45, .48, win[1], .55, .9, 1.6);   // Theke
    for (const [x, y, z] of FB_SLOTS) B(steel, x, y - .03, z, .5, .04, 1.05, true);
    B(steel, x0 + .3, 1.4, cz - 1, .06, 2.4, 3.4, true);
    app.scene.add(g); g.updateMatrixWorld(true);
    const sh = new THREE.Group(); sh.position.set(x1 + .16, 2.0, win[1]); g.add(sh); B(A.flatMat('fb_shop_shutter', 0x6c7176, .5, .4), 0, -.5, 0, .04, 1, 1.56, false, sh);
    sh.userData.rest = sh.quaternion.clone(); sh.userData.restP = sh.position.clone(); sh.userData.ud = {}; this.parts.shutter = sh;
    this.shutBoxes = [{ c: [0, -.5, 0], h: [.04, .5, .78], q: [0, 0, 0, 1] }];
    this.marks = {}; FB_SLOTS.forEach(([x, y, z], i) => { this.marks['shop_slot_' + i] = { p: new THREE.Vector3(x + .02, y, z), q: new THREE.Quaternion().setFromAxisAngle(UP, Math.PI / 2), ud: { w: .5, d: .42, h: .42 } }; });
  }
  // Fächer einer Art (Marken in Welt-Koordinaten) → Pseudo-Stationen je Ausrichtung
  _shelves(slots, spot) {
    const groups = new Map();
    for (const [n, m] of slots) { const y = Math.round(wrapYaw(m.q) / (Math.PI / 4)); if (!groups.has(y)) groups.set(y, []); groups.get(y).push([n, m]); }
    const out = []; let i = 0;
    for (const [y, list] of groups) {
      // Ursprung = Mitte der Fächer (zones.slotAt sucht Stationen im Umkreis)
      const c = list.reduce((a, [, m]) => a.add(m.p), new THREE.Vector3()).multiplyScalar(1 / list.length).setY(0);
      const obj = new THREE.Object3D(); obj.position.copy(c); obj.quaternion.setFromAxisAngle(UP, y * Math.PI / 4); obj.updateMatrixWorld(true);
      const inv = obj.quaternion.clone().invert(), marks = {};
      for (const [n, m] of list) marks['slot_' + n] = { p: m.p.clone().sub(c).applyQuaternion(inv), q: inv.clone().multiply(m.q), ud: m.ud || {} };
      out.push({ type: 'xshelf', name: 'shop', spot: spot + '_' + (i++), obj, marks, parts: {}, cols: [], shop: true });
    }
    return out;
  }
  _signTex() {
    const c = document.createElement('canvas'); c.width = 512; c.height = 180; const g = c.getContext('2d');
    g.fillStyle = '#f4d23a'; g.fillRect(0, 0, 512, 180); g.fillStyle = '#16171a'; g.fillRect(8, 8, 496, 164); g.fillStyle = '#f4d23a';
    const txt = this.app.t('shop.sign.soon'); let px = 70; g.textAlign = 'center'; g.textBaseline = 'middle';
    do { g.font = `700 ${px}px "Black Ops One", Impact, sans-serif`; px -= 2; } while (g.measureText(txt).width > 460 && px > 20);
    g.fillText(txt, 256, 92);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  }
  _graph() {
    const W = this.app.world, N = Object.entries(this.custNav || Object.fromEntries(Object.entries(W.spots).filter(([n]) => /^nav_shop_/.test(n)))).map(([n, s]) => ({ n, p: s.p.clone().setY(0), ud: s.ud, l: new Set() }));
    const idx = new Map(N.map((x, i) => [x.n, i]));
    N.forEach((a, i) => { let ls = a.ud?.links; if (typeof ls === 'string') { try { ls = JSON.parse(ls); } catch (e) { ls = ls.split(/[ ,;]+/); } } for (const l of ls || []) { const j = idx.get(l); if (j != null && j !== i) { a.l.add(j); N[j].l.add(i); } } });
    if (N.length && N.every(a => !a.l.size)) N.forEach((a, i) => N.forEach((b, j) => { if (i !== j && a.p.distanceTo(b.p) < 4.5) a.l.add(j); }));
    this.nodes = N;
  }
  // Weg über das Kundennetz (A*), Endpunkt b
  path(a, b) {
    const N = this.nodes; if (!N?.length || a.distanceTo(b) < 2) return [b];
    const near = p => N.reduce((best, x, i) => x.p.distanceTo(p) < best.d ? { i, d: x.p.distanceTo(p) } : best, { i: -1, d: 1e9 }).i;
    const s = near(a), t = near(b);
    // Einbahn-Rundweg (Prop next): Gasse rein, Schlange, Fenster, hinten herum wieder raus
    if (N.every(x => x.ud?.next)) {
      const byN = new Map(N.map((x, i) => [x.n, i])), out = []; let i = s;
      for (let k = 0; k < N.length + 1; k++) { if (k || a.distanceTo(N[i].p) > .5) out.push(N[i].p.clone()); if (i === t) return out.concat(b); i = byN.get(N[i].ud.next); if (i == null) break; }
    }
    const g = new Map([[s, 0]]), from = new Map(), open = new Set([s]);
    while (open.size) {
      let c = -1, cf = 1e9; for (const i of open) { const f = g.get(i) + N[i].p.distanceTo(N[t].p); if (f < cf) { cf = f; c = i; } }
      if (c === t) break; open.delete(c);
      for (const j of N[c].l) { const ng = g.get(c) + N[c].p.distanceTo(N[j].p); if (ng < (g.get(j) ?? 1e9)) { g.set(j, ng); from.set(j, c); open.add(j); } }
    }
    if (!g.has(t)) return [b];
    const out = []; for (let i = t; i != null; i = from.get(i)) out.unshift(N[i].p.clone());
    if (out.length > 1 && out[0].distanceTo(b) < a.distanceTo(b) && out[0].distanceTo(a) > out[1].distanceTo(a)) out.shift();
    return out.concat(b);
  }

  // Laden zeigen/verstecken (shop.glb nur nach dem Kauf): Bild, Kollision, Ladenfächer als Stationen
  _show(on, force = false) {
    if (!force && this.shown === on) return; this.shown = on;
    const W = this.app.world, vis = on || !this.real;
    this.grp.visible = vis;
    for (const c of this.cols || []) c.setEnabled(vis);
    for (const st of this.shelves) {
      const has = W.stations.includes(st);
      if (vis && !has) { W.stations.push(st); (W.byType.xshelf ||= []).push(st); }
      if (!vis && has) { W.stations = W.stations.filter(x => x !== st); W.byType.xshelf = (W.byType.xshelf || []).filter(x => x !== st); }
    }
    this.app.zones?.dirty?.();
  }
  // ---------- Ausbau ----------
  refresh() {
    const app = this.app, eco = app.eco; if (!eco) return;
    const on = eco.has('shop');
    this._show(on); app.world.syncOptional?.(eco);   // Zaunstück fence_shop (hall.glb) verschwindet mit dem Laden
    this.sign.visible = !on && !this.real;
    for (const [id, nm, sp] of [['shop_neon', 'p_shop_neon', 'spot_shop_neon'], ['shop_case', 'p_shop_case', 'spot_shop_case'], ['shop_cam', 'p_shop_cam', 'spot_shop_cam']]) {
      if (!eco.has(id) || this.extra.find(s => s.up === id) || !app.world.spots[sp]) continue;
      if (!A.has(nm) && id !== 'shop_case') { this.extra.push({ up: id, obj: this._fbExtra(id, sp) }); continue; }
      const st = A.has(nm) ? app.world.place('shopx', nm, sp) : null;
      if (st) { st.up = id; this.extra.push(st); }
      // Vitrine: Fächer case_slot_* (Marken des Möbels) oder Ersatz vor der Theke
      if (id === 'shop_case') {
        let cs = st ? Object.entries(st.marks).filter(([n]) => /^case_slot_/.test(n)).map(([n]) => [n, app.world.markWorld(st, n)]) : [];
        if (!cs.length) { const s = app.world.spots[sp]; cs = [0, 1, 2].map(i => ['case_slot_' + i, { p: s.p.clone().add(new THREE.Vector3((i - 1) * .55, .95, 0).applyQuaternion(s.q)), q: s.q.clone(), ud: { w: .5, d: .4, h: .3 } }]); if (!st) this.extra.push({ up: id, obj: this._fbExtra(id, sp) }); }
        for (const sh of this._shelves(cs.map(([n, w]) => [n, { p: w.p, q: w.q, ud: (st?.marks[n]?.ud) || w.ud || { w: .5, d: .4, h: .3 } }]), 'spot_shop_case')) {
          app.world.stations.push(sh); (app.world.byType.xshelf ||= []).push(sh); this.shelves.push(sh);
          if (st) { for (const c of st.cols) app.phys.owner.set(c.handle, sh); }
        }
      }
    }
    this.neonL.intensity = on && eco.has('shop_neon') ? 6 : 0; this.neonL.userData.want = this.neonL.intensity > 0;
    for (const L of this.lights || []) { L.intensity = on ? L.userData.on : 0; L.userData.want = !!on; }
    this._lightLod();
    app.zones?.dirty?.();
  }
  _fbExtra(id, sp) {
    const s = this.app.world.spots[sp], g = new THREE.Group(); g.position.copy(s.p); g.quaternion.copy(s.q);
    if (id === 'shop_neon') { const m = new THREE.Mesh(new THREE.BoxGeometry(1.2, .32, .06), new THREE.MeshStandardMaterial({ color: 0xff5ab4, emissive: 0xff2a90, emissiveIntensity: 2.2 })); g.add(m); }
    else if (id === 'shop_cam') { const m = new THREE.Mesh(new THREE.BoxGeometry(.12, .1, .22), new THREE.MeshStandardMaterial({ color: 0xdedede })); m.position.z = .1; g.add(m); }
    else if (id === 'shop_case') { const m = new THREE.Mesh(new THREE.BoxGeometry(1.7, .9, .5), A.flatMat('fb_shop_case', 0x3a3d42, .5, .3)); m.position.y = .45; m.castShadow = true; g.add(m); const gl = new THREE.Mesh(new THREE.BoxGeometry(1.7, .4, .5), A.material({ name: 'glass' })); gl.position.y = 1.1; g.add(gl); }
    this.app.scene.add(g); return g;
  }

  // ---------- Fächer, Bestand ----------
  slots() { const Z = this.app.zones; return Z?.xslots ? Z.xslots().filter(s => s.st.shop) : []; }
  stockItems() { const Z = this.app.zones; return this.slots().flatMap(s => Z.itemsIn(s)); }
  stockKinds() { return [...new Set(this.stockItems().map(it => kindId(it.key, it.mods)))]; }

  // ---------- Kundschaft ----------
  queueSpot(i) { const W = this.app.world.spots; return (i === 0 ? W.spot_shop_window : W['spot_shop_queue_' + i] || W.spot_shop_window).p; }
  spawn(want = null) {
    const app = this.app, eco = app.eco, W = app.world.spots;
    if (!want?.force && this.customers.filter(c => c.st !== 'leave').length > QMAX) return null;   // force: Sonderkunde (events.js) kommt immer
    const roll = want ? { id: ++this.n, want, qty: 1, patience: 60, sens: 1, maxF: 1.5, ...(typeof want === 'object' ? want : {}) } : eco.rollCustomer?.({ stockKinds: this.stockKinds() });
    if (!roll) return null;
    if (typeof roll.want !== 'string') roll.want = roll.want?.want || 'a:a9';
    const role = roll.role || 'cust_' + (this.n++ % 6), w = makePerson(app, role, 1.9 + Math.random() * .5);   // roll.role: Sonderfigur (events.js, people.LOOKS)
    const c = { w, ...roll, got: 0, st: 'arrive', pat: roll.patience, pat0: roll.patience, slot: -1, mood: '' };
    placePerson(app, w, W.spot_shop_spawn.p, 0);
    if (roll.front) this.customers.unshift(c); else this.customers.push(c);   // front: drängelt sich vor (VIP, Rivalen – events.js)
    this._requeue();
    app.events?.('customer', { want: c.want, qty: c.qty });
    return c;
  }
  _requeue() {
    const q = this.customers.filter(c => c.st === 'arrive' || c.st === 'queue' || c.st === 'window');
    q.forEach((c, i) => { if (c.slot !== i) { c.slot = i; walk(c.w, this.path(c.w.pos.clone(), this.queueSpot(Math.min(i, QMAX)).clone())); c.st = i === 0 ? 'arrive' : c.st === 'window' ? 'queue' : c.st; c.moving = true; } });
  }
  front() { return this.customers.find(c => c.st === 'window') || null; }
  // Übergabe von n Teilen der gewünschten Ware an Kunde c (Spieler oder Verkäufer); Teile werden entfernt
  give(c, its) {
    const app = this.app, eco = app.eco; if (!c || c.st !== 'window' || !its.length) return { ok: false, err: 'none' };
    const n = Math.min(its.length, c.qty - c.got); if (n <= 0) return { ok: false, err: 'none' };
    const r = eco.sell ? eco.sell(c.want, n, null, c) : (eco.earn(eco.shopPrice?.(c.want) * n || 100 * n, 'shop'), { ok: true, revenue: 100 * n });
    if (!r.ok) {
      if (r.refused) { this._leave(c, 'angry'); app.ui?.toast(app.t('shop.toast.tooExpensive'), 'bad'); app.audio?.play('deny'); }
      return r;
    }
    for (const it of its.slice(0, n)) { if (app.interact.hand.includes(it)) app.interact._fromHand(it); app.items.remove(it); }
    c.got += n; app.audio?.play('till'); this._moneyFx(c);
    app.ui?.toast(app.t('shop.toast.sold', { n, name: itemName(app.t, { key: c.want, mods: [] }), money: Math.round(r.revenue).toLocaleString() }), 'money');
    app.events?.('shopSale', { key: c.want, n, revenue: r.revenue });
    if (c.got >= c.qty) this._leave(c, 'happy');
    return r;
  }
  _moneyFx(c) { const p = c.w.pos.clone().add(new THREE.Vector3(0, 1.5, 0)); for (let i = 0; i < 8; i++) this.app.fx?.glow(p, { v: [(Math.random() - .5) * 1.2, 1 + Math.random(), (Math.random() - .5) * 1.2], s0: .05, s1: .02, life: .8, a: 1, e: 1, col: [.6, 2.4, .8], drag: 1, g: 2 }); }
  _leave(c, mood) {
    if (c.st === 'leave') return;
    c.st = 'leave'; c.mood = mood; c.slot = -1;
    c.onLeave?.(c, mood);   // Sonderkunde (events.js): Ereignis erfährt, dass er geht
    if (mood === 'angry') { this.app.eco.shopMissed?.(); c.w.act = { kind: 'wave', t: 0, dur: 1 }; }
    walk(c.w, this.path(c.w.pos.clone(), this.app.world.spots.spot_shop_spawn.p.clone()));
    this._requeue();
  }
  _hit(o, d, max = 4.5) {
    let best = null;
    for (const c of this.customers) {
      const w = c.w, cx = w.pos.x - o.x, cz = w.pos.z - o.z, t = (cx * d.x + cz * d.z) / Math.max(1e-4, d.x * d.x + d.z * d.z); if (t <= 0) continue;
      const px = o.x + d.x * t, pz = o.z + d.z * t, py = o.y + d.y * t, hd = Math.hypot(px - w.pos.x, pz - w.pos.z), dist = Math.hypot(px - o.x, py - o.y, pz - o.z);
      if (hd < .42 && py > .1 && py < 2.5 && dist < max && (!best || dist < best.dist)) best = { c, dist };
    }
    return best;
  }
  _aimC(ia) { if (!ia.origin || !ia.dir || !this.customers.length) return null; const h = this._hit(ia.origin, ia.dir); if (!h) return null; if (ia.target && ia.target.toi < h.dist - .6 && ia.target.owner?.type !== 'wall') return null; return h.c; }
  _secondary(ia) {
    const c = this._aimC(ia), h = ia.handKind(); if (!c || !h || ia.carry) return false;
    if (c.st !== 'window') { this.app.ui?.toast(this.app.t('shop.toast.wait'), ''); return true; }
    if (h.key !== c.want) { this.app.ui?.toast(this.app.t('shop.toast.wrong', { name: itemName(this.app.t, { key: c.want, mods: [] }) }), 'bad'); this.app.audio?.play('deny'); return true; }
    this.give(c, ia.hand.filter(it => it.key === c.want && !it.mods.length));
    return true;
  }
  _use(ia) { return false; }
  _prompt(ia, P) {
    const c = this._aimC(ia); if (!c) return false;
    const t = this.app.t, h = ia.handKind(), price = this.app.eco.shopPrice?.(c.want);
    P.title = t('shop.customer');
    P.sub = c.st === 'leave' ? t(c.mood === 'angry' ? 'shop.c.angry' : 'shop.c.happy') : t('shop.c.wants', { n: c.qty - c.got, name: itemName(t, { key: c.want, mods: [] }), price: Number.isFinite(price) ? '$' + price : '' });
    if (c.st === 'window' && h) P.keys.push(['RMB', h.key === c.want ? t('shop.key.sell') : t('shop.key.wrong')]);
    return true;
  }

  // ---------- Verkäufer (Personal 'clerk') ----------
  _clerkStep(dt) {
    const app = this.app, eco = app.eco, on = eco.staffCount?.('clerk') > 0, W = app.world.spots;
    if (!on) { this._dropClerk(); return; }
    if (!this.clerk) { const w = makePerson(app, 'clerk', 2.2); const s = W.spot_shop_clerk || W.spot_shop_counter; placePerson(app, w, s.p, wrapYaw(s.q)); this.clerk = { w, job: null, t: 0, home: s.p.clone() }; }
    const K = this.clerk, w = K.w, active = eco.staffActive?.('clerk') && !eco.S.strike && eco.has('shop');
    K.t += dt;
    if (!K.job && active && !this.customers.some(c => c.st !== 'leave') && (K.rest = (K.rest || 0) - dt) <= 0) { K.rest = 3; this._planRestock(); }
    if (K.job?.restock) { this._restockStep(dt); stepPerson(app, w, dt); bubble(w, null); return; }
    if (!K.job && active) {
      const c = this.front();
      if (c && c.got < c.qty && !c.noClerk) {   // noClerk: Sonderkunde (events.js) bedient nur der Spieler
        const its = []; for (const s of this.slots()) for (const it of app.zones.itemsIn(s)) if (it.key === c.want && !it.mods.length && its.length < c.qty - c.got && !this._busy(it)) its.push({ it, s });
        if (its.length) { K.job = { c, its, phase: 'fetch' }; walk(w, [its[0].s.p.clone().addScaledVector(its[0].s.front, .7)]); }
      }
    }
    const J = K.job;
    if (J) {
      // Kunde weg (Geduld, verärgert) während der Verkäufer Ware trägt → Ware zurück ins Fach (sonst bliebe sie unsichtbar im Zustand 'clerk')
      if (J.c.st !== 'window') { this._putBack(J); K.job = null; walk(w, [K.home]); }
      else if (J.phase === 'fetch' && w.arrived) {
        if (!w.act) w.act = { kind: 'reach', t: 0, dur: .5, h: J.its[0].s.p.y };
        else if ((w.act.t += dt) > .5) { w.act = null; J.phase = 'serve'; J.took = J.its.map(x => x.it).filter(it => app.items.map.get(it.id) === it && it.state === 'free' && !this._busy(it)); for (const it of J.took) app.items.stash(it, 'clerk'); walk(w, [W.spot_shop_counter.p.clone()]); }
      } else if (J.phase === 'serve' && w.arrived) {
        // Rest (Kunde brauchte weniger, z. B. weil der Spieler schon verkauft hat, oder Verkauf abgelehnt) → zurück an den alten Platz
        if (face(w, J.c.w.pos, dt)) { this.give(J.c, J.took); this._putBack(J); K.job = null; }
      }
    } else if (!w.path && w.pos.distanceTo(K.home) > .3) walk(w, [K.home]);
    stepPerson(app, w, dt);
    bubble(w, !active && on ? { text: app.t('staff.bubble.strike') } : null);
  }

  // ---------- Nachschub ----------
  // Platz im Ladenfach s für m Teile der Art key
  _room(s, key) { const keys = this.app.zones.itemsIn(s).map(x => x.key); let m = 0; for (let n = 1; n <= 12; n++) { if (pack(keys.concat(Array(n).fill(key)), s.area).top <= s.area.h + .02) m = n; else break; } return m; }
  _restockSources(match) {
    const app = this.app, Z = app.zones, L = app.lab, out = [], busy = it => this._busy(it) || it.state !== 'free';
    const labOpen = !!L?.avail?.() && L.door.open;
    if (labOpen) {
      for (const s of Z.xslots().filter(s => !s.st.shop)) for (const it of Z.itemsIn(s)) if (match(it) && !busy(it)) out.push({ it, s });
      if (L.byType('stash').some(st => st.S.open)) for (const it of app.items.map.values()) if (it.state === 'free' && match(it) && !busy(it) && L.inStash(it.pose.p)) out.push({ it, s: null });
    }
    for (const s of Z.slots()) for (const it of Z.itemsIn(s)) if (match(it) && !busy(it)) out.push({ it, s });
    const home = this.clerk.home; out.sort((a, b) => a.it.pose.p.distanceTo(home) - b.it.pose.p.distanceTo(home));
    return out;
  }
  _planRestock() {
    const app = this.app, eco = app.eco, Z = app.zones, K = this.clerk, nav = app.staff?.nav; if (!Z?.xslots || !nav) return;
    const shopN = k => this.stockItems().filter(it => kindId(it.key, it.mods) === k).length;
    for (const s of this.slots()) {
      const inS = Z.itemsIn(s); let kinds;
      if (s.label) kinds = [s.label];
      else if (inS.length) kinds = [kindId(inS[0].key, inS[0].mods)];
      else kinds = [...new Set(this._restockSources(it => it.key.startsWith('d:') && !it.mods.length).map(x => x.it.key))].sort((a, b) => shopN(a) - shopN(b));
      for (const k of kinds) {
        const [key] = String(k).split('|'); if (!eco.shopSellable?.(key)) continue;
        const room = this._room(s, key); if (!room) continue;
        const src = this._restockSources(it => kindId(it.key, it.mods) === k && (k.startsWith('d:') || !!s.label));
        if (!src.length) continue;
        const take = []; let h = 0; for (const x of src) { const hh = kindOf(x.it.key).hand; if (take.length >= room || h + hh > 6) break; h += hh; take.push(x); }
        if (!take.length) continue;
        const first = take[0], stand = first.s ? (app.staff._slotStand(first.s) || first.s.p) : (nav.nearFree(first.it.pose.p, .26, 1.6) || first.it.pose.p);
        const path = nav.path(K.w.pos, stand); if (!path) continue;
        for (const x of take) app.staff._res('i' + x.it.id, K);
        K.job = { restock: true, phase: 'go', slot: s, take, took: [], stand }; walk(K.w, path); return;
      }
    }
  }
  _restockStep(dt) {
    const app = this.app, K = this.clerk, J = K.job, w = K.w, nav = app.staff.nav;
    const end = () => { for (const x of J.take) app.staff._unres('i' + x.it.id); K.job = null; walk(w, nav.path(w.pos, K.home) || [K.home]); };
    if (!app.eco.staffActive?.('clerk') || app.eco.S.strike) { this._putBack(J); end(); return; }
    if (J.phase === 'go' && w.arrived) {
      if (!w.act) w.act = { kind: 'reach', t: 0, dur: .6, h: J.take[0].it.pose.p.y + .1 };
      else if ((w.act.t += dt) > .6) {
        w.act = null; J.took = J.take.map(x => x.it).filter(it => app.items.map.get(it.id) === it && it.state === 'free');
        for (const it of J.took) app.items.stash(it, 'clerk');
        for (const x of J.take) app.staff._unres('i' + x.it.id);
        if (!J.took.length) { end(); return; }
        const st = app.staff._slotStand(J.slot) || J.slot.p; J.phase = 'back'; walk(w, nav.path(w.pos, st) || [st]);
      }
    } else if (J.phase === 'back' && w.arrived) {
      if (!w.act) w.act = { kind: 'reach', t: 0, dur: .6, h: J.slot.p.y + .1 };
      else if ((w.act.t += dt) > .6) {
        w.act = null; const left = [];
        for (const it of J.took) { if (app.items.map.get(it.id) !== it || it.state !== 'clerk') continue; app.items.free(it, J.slot.p.clone().setY(J.slot.p.y + .2), it.pose.q.clone()); if (!app.zones.placeInto(J.slot.id, it)) left.push(it); }
        for (const it of left) app.items.free(it, w.pos.clone().setY(.4), it.pose.q.clone());
        if (J.took.length - left.length) { app.audio?.play('put', { vol: .4 }); app.events?.('shopRestock', { key: J.took[0].key, n: J.took.length - left.length }); }
        J.took = []; K.job = null; walk(w, nav.path(w.pos, K.home) || [K.home]);
      }
    } else if (w.path === null && !w.arrived && !w.act) { this._putBack(J); end(); }
  }
  // Verkäufer weg (entlassen, Laden, neues Spiel): getragene Ware zurück an ihren Platz
  _dropClerk() {
    if (!this.clerk) return;
    if (this.clerk.job) this._putBack(this.clerk.job);
    removePerson(this.clerk.w); this.clerk = null;
  }
  // Teil gerade von Personal/Automaten reserviert? (nicht wegschnappen)
  _busy(it) { return !!(this.app.staff?.res?.has('i' + it.id) || this.app.automation?.busyIt?.has(it.id)); }
  // getragene, nicht verkaufte Ware frei an ihren alten Platz (Fach) legen
  _putBack(J) { for (const it of J?.took || []) if (this.app.items.map.get(it.id) === it && it.state === 'clerk') this.app.items.free(it, it.pose.p.clone(), it.pose.q.clone()); }
  // ---------- pro Bild ----------
  // Ladenlampen nur in der Nähe sichtbar (kosten sonst in jedem Shader Zeit; siehe lab.js _lightLod)
  _lightLod() {
    const s = this.app.world?.spots?.spot_shop_window, near = !!s && this.app.camera.position.distanceTo(s.p) < 26;
    if (this.neonL) this.neonL.visible = !!this.neonL.userData.want && near;
    for (const L of this.lights || []) L.visible = !!L.userData.want && near;
  }
  update(dt) {
    const app = this.app, eco = app.eco; if (!eco) return;
    const on = eco.has('shop');
    this._lightLod();
    // Rollgitter
    this.open += ((on ? 1 : 0) - this.open) * Math.min(1, dt * 1.5);
    const sh = this.parts.shutter; if (sh) { sh.scale.y = Math.max(.06, 1 - this.open * .94); }
    if (this.shutCols) for (const c of this.shutCols) c.setEnabled(this.shown && this.open < .5);
    if (!on) { for (const c of [...this.customers]) this._drop(c); return; }
    // Ankunft
    const rate = eco.customerRate?.({ stockKinds: this.stockKinds() }) ?? 1;
    this.acc += rate * dt / 60;
    if (this.acc >= 1) { this.acc -= 1; if (this.customers.length < QMAX + 2) this.spawn(); }
    const W = app.world.spots;
    for (const c of [...this.customers]) {
      const w = c.w;
      if (c.st !== 'leave') {
        if (w.arrived && c.slot === 0 && c.st !== 'window') { c.st = 'window'; this._camBell(c); }
        else if (w.arrived && c.slot > 0) c.st = 'queue';
        if (c.st === 'window' || c.st === 'queue') { if (!c.noPat) c.pat -= dt * (c.st === 'queue' ? .6 : 1); face(w, c.st === 'window' ? W.spot_shop_counter.p : this.queueSpot(c.slot - 1), dt); }   // noPat: Geduld führt events.js
        if (c.pat <= 0) { this._leave(c, 'angry'); app.ui?.toast(app.t('shop.toast.left'), 'bad'); }
      } else if (w.arrived) { this._drop(c); continue; }
      // vordere Person in der Schlange nicht überholen
      stepPerson(app, w, dt, me => this.customers.some(o => o !== c && o.st !== 'leave' && c.st !== 'leave' && o.slot >= 0 && o.slot < c.slot && o.w.pos.distanceTo(me.pos) < .9 && _v.set(o.w.pos.x - me.pos.x, 0, o.w.pos.z - me.pos.z).dot(new THREE.Vector3(Math.sin(me.heading), 0, Math.cos(me.heading))) > 0));
      if (w.act?.kind === 'wave' && (w.act.t += dt) > w.act.dur) w.act = null;
      const ic = app.icons?.canvas(c.want);
      bubble(w, c.bub ? c.bub(c) : c.st === 'leave' ? (c.mood === 'angry' ? { text: '✗', mood: 'angry' } : { text: '✓' }) : { icon: ic, iconKey: c.want, text: (c.qty - c.got) + '×', bar: c.pat / c.pat0 });   // c.bub: eigene Blase (events.js)
    }
    this._clerkStep(dt);
  }
  _camBell(c) {
    const app = this.app; if (!app.eco.has('shop_cam')) return;
    if (app.player.pos.distanceTo(app.world.spots.spot_shop_counter.p) < 6) return;
    app.audio?.play('shopbell'); app.ui?.toast(app.t('shop.toast.waiting', { name: itemName(app.t, { key: c.want, mods: [] }) }), 'info');
  }
  _drop(c) { removePerson(c.w); this.customers = this.customers.filter(x => x !== c); }

  state() {
    const eco = this.app.eco;
    return { open: !!eco?.has('shop'), rate: eco?.customerRate?.({ stockKinds: this.stockKinds() }) ?? 0, stock: this.stockKinds().map(k => ({ key: k, n: this.stockItems().filter(it => kindId(it.key, it.mods) === k).length })),
      slots: this.slots().map(s => ({ id: s.id, label: s.label, n: this.app.zones.itemsIn(s).length })), clerk: !!this.clerk,
      customers: this.customers.map(c => ({ id: c.id, want: c.want, qty: c.qty, got: c.got, st: c.st, patience: +(c.pat / c.pat0).toFixed(2), mood: c.mood, ev: c.ev || null })) };   // ev: Sonderkunde (events.js)
  }
  // Ware, die der Verkäufer gerade trägt, als freie Ware an ihrem alten Platz speichern
  saveItems(list) { return list.map(s => s.s === 'clerk' ? { ...s, s: 'free', ref: null } : s); }
  save() { return { n: this.n }; }
  load(d) { this.n = d?.n || 0; this.acc = 0; }
  clear() {
    for (const c of [...this.customers]) this._drop(c);
    this._dropClerk();
    // Ausbauten-Möbel abbauen (Laden selbst bleibt stehen, Fächer der Rückwand auch)
    for (const x of this.extra) { if (x.cols) this.app.world.unplace(x); else x.obj?.parent?.remove(x.obj); }
    this.extra = [];
    const W = this.app.world, keep = this.shelves.filter(s => !s.spot.startsWith('spot_shop_case'));
    for (const s of this.shelves) if (!keep.includes(s)) { W.stations = W.stations.filter(x => x !== s); W.byType.xshelf = (W.byType.xshelf || []).filter(x => x !== s); }
    this.shelves = keep; this.open = 0; this._show(false, true);
  }
}
