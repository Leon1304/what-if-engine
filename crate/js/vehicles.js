// Sackkarre, Hubwagen + Europaletten, Gabelstapler, Lkw-Varianten – Modul (app.use). Siehe crate/AUSBAU.md und die Haken in main.js.
// Fahrzeug V: obj (Pose: Position + Gier yaw, vorn = −z wie beim Spieler) → tiltG (Kippen der Sackkarre) → inner → mdl (Modell, Front +x auf −z gedreht).
//   Marken/Kollisionsquader stehen im obj-Rahmen. Körper kinematisch (Gruppe truck): schiebt lose Ware/Kisten/Paletten weg, blockiert den Spieler.
//   Vor jeder Bewegung prüft _hits() Quader gegen Wände, Regale, Lkw, andere Fahrzeuge (gleiten an Wänden, sonst stehen bleiben).
// Lasten: Palette/Kiste auf den Gabeln + alles darauf wird gekoppelt (Körper kinematisch, folgt V.carrier); beim Absetzen wieder dynamisch.
// Steuerung: E schieben/loslassen bzw. ein-/aussteigen · Sackkarre LMB Kiste auf, RMB ab · Hubwagen RMB heben/senken · Stapler WASD, R/F Gabel.
// Koop: V.by = wer das Fahrzeug gerade schiebt/fährt (0 = Host, sonst Gast-Id), V.mode 'push'|'drive'. Gast-Aktionen laufen beim Host mit
//   getauschtem push/drive (coopsync asActor; this.remote = der Gast); Kamera, Körper und Hände des Hosts bleiben dann unberührt.
import * as THREE from 'three';
import * as A from './assets.js';
import { G, GROUPS } from './physics.js';
const _gp = new THREE.Vector3(), _gq = new THREE.Quaternion(), _gs = new THREE.Vector3();

const UP = new THREE.Vector3(0, 1, 0), XA = new THREE.Vector3(1, 0, 0);
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _m = new THREE.Matrix4(), _m2 = new THREE.Matrix4(), _s = new THREE.Vector3();
const grp = (member, filter) => ((member & 0xffff) << 16) | (filter & 0xffff);
const QG_SOLID = grp(G.PLAYER, G.STATIC | G.TRUCK);                 // Wände, Regale, Lkw, andere Fahrzeuge
const QG_TOP = grp(G.TRUCK, G.ITEM | G.CASE);                        // was auf einer Palette liegt
const QG_SUPPORT = grp(G.CASE, G.STATIC | G.ITEM | G.CASE | G.TRUCK); // trägt eine abgesenkte Last
const QG_PLAYER = grp(G.PLAYER, G.STATIC | G.CASE | G.TRUCK);
const QG_STATIC = grp(G.CASE, G.STATIC);
const RAY = grp(0xffff, G.STATIC | G.ITEM | G.CASE | G.TRUCK), REACH = 3.2;
const NAME = { cart: 'veh.cart', jack: 'veh.jack', forklift: 'veh.forklift' };
const SPEC = {
  cart: { model: 'v_cart', from: 'm_grip', to: 'm_load_0', spot: 'spot_cart', def: [7.4, 0, 6.6, 0], grip: .42, slow: .8, slowL: .7, tilt: .2 },
  jack: { model: 'v_jack', from: 'm_grip', to: 'm_fork', spot: 'spot_jack', def: [5.2, 0, 6.8, 0], grip: .42, slow: .8, slowL: .62, handle: .85 },
  forklift: { model: 'v_forklift', from: 'm_seat', to: 'm_fork', spot: 'spot_forklift', def: [-4.6, 0, 5.8, -Math.PI / 2] },
};
const PAL = { spot: 'spot_pallets', def: [1.2, 0, 5.8, 0], size: new THREE.Vector3(1.2, .144, .8) };
const fwd = (yaw, out = new THREE.Vector3()) => out.set(-Math.sin(yaw), 0, -Math.cos(yaw));
const yawOf = q => new THREE.Euler().setFromQuaternion(q, 'YXZ').y;
const ang = d => { while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return d; };
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const toBox = (b, m) => { const c = new THREE.Vector3().fromArray(b.c).applyMatrix4(m), q = new THREE.Quaternion().setFromRotationMatrix(_m2.extractRotation(m)).multiply(new THREE.Quaternion().fromArray(b.q)); return { c: c.toArray(), h: b.h.slice(), q: q.toArray() }; };
// Quader für Abfragen: etwas kleiner, Boden ausgespart (y ≥ 5 cm), k = Anteil am Hub (Gabel 1, Innenmast 0,5)
const qbox = (b, k = 0) => ({ c: new THREE.Vector3().fromArray(b.c), h: new THREE.Vector3(Math.max(.01, b.h[0] - .03), Math.max(.01, b.h[1] - .01), Math.max(.01, b.h[2] - .03)), q: new THREE.Quaternion().fromArray(b.q), k });
// Rapier-Körper der gekoppelten Dinge: Ware (it.body), Kiste (C.body), Palette (P.body)
const entOf = o => o?.K ? (o.state === 'free' && o.body ? { kind: 'item', ref: o } : null) : o?.type === 'case' ? (o.C.body && !o.C.carried ? { kind: 'case', ref: o.C } : null) : o?.type === 'pallet' ? (o.P.body ? { kind: 'pallet', ref: o.P } : null) : o?.type === 'wcrate' ? (o.W.body && o.W.truck == null ? { kind: 'wcrate', ref: o.W } : null) : null;

// ---------- Modelle (vehicles.glb; verschachtelte Teile wie carriage/mast2 unter mast werden nachgebaut) ----------
function buildModel(name, from, to) {
  const r = A.tpl(name), M = { mdl: new THREE.Group(), parts: {}, marks: {}, boxes: [], partBoxes: {}, glb: !!r };
  if (r) {
    const rinv = new THREE.Matrix4().copy(r.matrixWorld).invert(), byNode = new Map(), pm = {};
    M.mdl.add(A.bodyGroup(name));
    for (const [pn, node] of Object.entries(A.partNodes(name))) { const g = A.nodeGroup(node, true); g.userData.ud = node.userData; byNode.set(node, g); M.parts[pn] = g; pm[node.userData.part] = rinv.clone().multiply(node.matrixWorld); }
    for (const [node, g] of byNode) {
      let par = node.parent; while (par && par !== r && !byNode.has(par)) par = par.parent;
      const pg = par && byNode.get(par), m = pg ? new THREE.Matrix4().copy(par.matrixWorld).invert().multiply(node.matrixWorld) : rinv.clone().multiply(node.matrixWorld);
      m.decompose(g.position, g.quaternion, g.scale); g.userData.rest = g.quaternion.clone(); g.userData.restP = g.position.clone(); (pg || M.mdl).add(g);
    }
    M.marks = A.marks(r); const sp = A.colSplit(name); M.boxes = sp.body;
    for (const [pn, bs] of Object.entries(sp.parts)) if (pm[pn]) M.partBoxes[pn] = bs.map(b => toBox(b, pm[pn]));
    M.ud = r.userData;
  } else {
    // Ersatz (GLB fehlt): schlichter Quader mit den nötigen Marken, Front +x
    const s = { v_cart: [.6, 1.4, .7], v_jack: [1.6, .5, .6], v_forklift: [2.6, 2.1, 1.2] }[name] || [1, 1, 1];
    const m = new THREE.Mesh(new THREE.BoxGeometry(...s), new THREE.MeshStandardMaterial({ color: name === 'v_forklift' ? 0xe0a020 : 0xb03020, roughness: .6 }));
    m.position.y = s[1] / 2; m.castShadow = m.receiveShadow = true; M.mdl.add(m);
    M.boxes = [{ c: [0, s[1] / 2, 0], h: [s[0] / 2, s[1] / 2, s[2] / 2], q: [0, 0, 0, 1] }];
    const mk = (x, y, z) => ({ p: new THREE.Vector3(x, y, z), q: new THREE.Quaternion(), ud: {} });
    M.marks = { m_grip: mk(-s[0] / 2, 1.1, 0), m_seat: mk(-.4, 1.1, 0), m_eye: mk(-.3, 2, 0), m_fork: mk(s[0] / 2 + .6, .06, 0), m_load_0: mk(.4, .02, 0), m_load_1: mk(.4, .64, 0) };
    M.marks.m_load_0.q.setFromAxisAngle(UP, Math.PI / 2); M.marks.m_load_1.q.setFromAxisAngle(UP, Math.PI / 2);
  }
  // Front des Modells (from → to) auf −z drehen
  const a = M.marks[from]?.p, b = M.marks[to]?.p, d = a && b ? b.clone().sub(a) : new THREE.Vector3(1, 0, 0);
  M.alpha = Math.atan2(-d.x, -d.z); const R = new THREE.Quaternion().setFromAxisAngle(UP, -M.alpha); M.R = R; M.Ri = R.clone().invert();
  M.mdl.quaternion.copy(R);
  const Rm = new THREE.Matrix4().makeRotationFromQuaternion(R);
  for (const k of Object.keys(M.marks)) { const mk = M.marks[k]; M.marks[k] = { p: mk.p.clone().applyQuaternion(R), q: R.clone().multiply(mk.q), ud: mk.ud || {} }; }
  M.boxes = M.boxes.map(bx => toBox(bx, Rm));
  for (const k of Object.keys(M.partBoxes)) M.partBoxes[k] = M.partBoxes[k].map(bx => toBox(bx, Rm));
  for (const [k, g] of Object.entries(M.parts)) if (g.parent === M.mdl) g.userData.objP = g.userData.restP.clone().applyQuaternion(R);
  return M;
}
// Achse (obj-Rahmen) im lokalen Rahmen eines Teils
const axisIn = (M, g, axis) => { const a = axis.clone().applyQuaternion(M.Ri); for (let p = g; p && p !== M.mdl; p = p.parent) a.applyQuaternion(p.userData.rest ? p.userData.rest.clone().invert() : _q.identity()); return a.normalize(); };

export class Vehicles {
  constructor() { this.name = 'vehicles'; this.V = {}; this.pallets = []; this.push = null; this.drive = null; this.cool = 0; this.nextPal = 1; this.tk = 0; this._fixExit = null; }
  init(app) {
    this.app = app;
    app.hooks.push({ owner: 'vehicles', use: ia => this.onUse(ia), primary: ia => this.onPrimary(ia), secondary: ia => this.onSecondary(ia), key: code => this.onKey(code), prompt: (ia, P) => this.onPrompt(ia, P) });
    app.on((n, d) => { if (n === 'truckLoaded' && d?.T) this._palletsToTruck(d.T); });
  }
  get R() { return this.app.phys.R; }
  // Koop: Gast, für den gerade eine Aktion läuft (null = der Spieler an diesem Rechner)
  get remote() { return this.app.coop?.acting || null; }
  _who() { return this.remote?.id ?? 0; }
  busy(V) { return V.by != null && V.by !== this._who(); }
  _take(V, mode) { V.by = this._who(); V.mode = mode; }
  _free(V) { if (V) { V.by = null; V.mode = null; } }
  // Blickstrahl des Handelnden (Gast: von seinem Standort)
  _eye() { const ia = this.app.interact, cam = this.app.camera; return this.remote && ia.origin ? { o: ia.origin.clone(), d: ia.dir.clone() } : { o: cam.getWorldPosition(new THREE.Vector3()), d: cam.getWorldDirection(new THREE.Vector3()) }; }
  // ---------- Aufstellen ----------
  refresh() {
    const eco = this.app.eco; if (!eco) return;
    let made = false;
    for (const k of ['cart', 'jack', 'forklift']) if (eco.has(k) && !this.V[k]) { this.V[k] = this._make(k); made = true; }
    if (made) for (const V of Object.values(this.V)) if (V.parked) this._settle(V);
    if (eco.has('jack') && !this.pallets.some(P => !P.del)) this._defaultPallets();   // Lieferpaletten (bulk.js, del) zählen nicht
    this._checkTrucks(true);
  }
  // Hallen-Marke: Modell steht wie gebaut (Front +x) in der Marken-Drehung → Gier = Marke + alpha; Ersatzplatz: Gier direkt
  _spot(name, def, alpha = 0) {
    const s = this.app.world.spots[name];
    return s ? { p: s.p.clone(), yaw: yawOf(s.q) + alpha, q: s.q.clone(), ud: s.ud || {} } : { p: new THREE.Vector3(def[0], def[1], def[2]), yaw: def[3], q: new THREE.Quaternion().setFromAxisAngle(UP, def[3]), ud: null };
  }
  // Parkplatz: Stapler mit Halle 2 an der Ladestation dort (Marke spot_forklift_h2), sonst Marke aus SPEC
  _home(kind) { return kind === 'forklift' && this.app.eco?.has?.('hall2') && this.app.world.spots.spot_forklift_h2 ? 'spot_forklift_h2' : SPEC[kind].spot; }
  // Spielstand-Umbau (main.js hallMigrate): Fahrzeug, das in neuer Hallen-Geometrie steht, zurück auf seinen Parkplatz. → Anzahl
  relocate(blocked) {
    let n = 0;
    for (const V of Object.values(this.V)) {
      if (this.drive === V || V.carry) continue;
      const ax = [new THREE.Vector3(Math.cos(V.yaw), 0, -Math.sin(V.yaw)), new THREE.Vector3(Math.sin(V.yaw), 0, Math.cos(V.yaw))];
      const pts = [V.pos.clone().setY(.5), ...ax.flatMap(a => [-1, 1].map(t => V.pos.clone().addScaledVector(a, t).setY(.5)))];
      if (!pts.some(blocked)) continue;
      const sp = this._spot(this._home(V.kind), V.S.def, V.M.alpha);
      V.pos.copy(sp.p); V.yaw = sp.yaw; V.h = 0; V.lift = V.liftT = 0; this._apply(V, true); this._animate(V, 0); V.parked = sp.p.clone(); V.parkYaw = V.yaw; n++;
    }
    return n;
  }
  _make(kind) {
    const S = SPEC[kind], M = buildModel(S.model, S.from, S.to);
    const V = { kind, S, M, obj: new THREE.Group(), tiltG: new THREE.Group(), inner: new THREE.Group(), carrier: new THREE.Object3D(), pos: new THREE.Vector3(), yaw: 0,
      roll: 0, v: 0, steer: 0, h: 0, hv: 0, lift: 0, liftT: 0, tilt: 0, handle: 0, look: 0, load: [], carry: null, beepT: 0, spd: 0 };
    V.obj.add(V.tiltG); V.tiltG.add(V.inner); V.inner.add(M.mdl); V.obj.add(V.carrier); V.obj.name = 'veh_' + kind;
    const P = M.parts, wheels = Object.entries(P).filter(([k]) => k.startsWith('wheel')).map(([, g]) => g);
    V.wheels = wheels.map(g => {
      const hub = (g.userData.objP || new THREE.Vector3()).clone(), bb = new THREE.Box3().setFromObject(g);
      const r = +(g.userData.ud?.radius) || Math.max(.05, bb.getSize(_v).y / 2);
      return { g, r, hub, ax: axisIn(M, g, XA), steer: kind === 'forklift' && (!!g.userData.ud?.steer || hub.z > 0) };
    });
    V.axle = V.wheels.length ? V.wheels.reduce((s, w) => s.add(w.hub), new THREE.Vector3()).multiplyScalar(1 / V.wheels.length) : new THREE.Vector3();
    // Griffpunkt beim Schieben (Karre gekippt, Deichsel geneigt) → Abstand zum Spieler
    const grip = M.marks.m_grip?.p || new THREE.Vector3(0, 1, .3);
    if (kind === 'cart') { V.tiltG.position.copy(V.axle); V.inner.position.copy(V.axle).negate(); V.gripZ = this._rot(grip, V.axle, S.tilt); }
    else if (kind === 'jack' && P.handle) { V.handleAx = axisIn(M, P.handle, XA); V.gripZ = this._rot(grip, P.handle.userData.objP, S.handle); }
    else V.gripZ = grip.z;
    // Hub: Gabeln (Hubwagen) bzw. Träger + Innenmast (Stapler)
    V.liftMax = +(P.forks?.userData.ud?.lift ?? M.ud?.lift ?? .12);
    V.maxH = +(P.carriage?.userData.ud?.lift ?? 4.35); V.ratio = +(P.mast2?.userData.ud?.ratio ?? .5);
    if (P.steer) V.steerAx = new THREE.Vector3(0, 1, 0);
    // Kollision: Körper aus den festen col-Quadern (Hubwagen ohne flache Rollen-Quader, Stapler mit Mast); bewegliche Teile nur in der Abfrage
    let body = M.boxes;
    if (kind === 'jack') body = body.filter(b => b.c[1] + b.h[1] > .1);
    if (kind === 'forklift') body = body.concat(M.partBoxes.mast || []);
    V.bodyBoxes = body; V.qboxes = body.map(b => qbox(b));
    V.lboxes = [];
    if (kind === 'jack') V.lboxes = (M.partBoxes.forks || []).map(b => qbox(b, 1));
    if (kind === 'forklift') V.lboxes = [...(M.partBoxes.carriage || []).map(b => qbox(b, 1)), ...(M.partBoxes.mast2 || []).map(b => qbox(b, V.ratio))];
    if (kind === 'forklift') this._beacon(V);
    const sp = this._spot(this._home(kind), S.def, M.alpha); V.pos.copy(sp.p); V.yaw = sp.yaw;
    this.app.scene.add(V.obj); this._rebody(V); this._apply(V, true); this._animate(V, 0);
    V.parked = sp.p.clone(); V.parkYaw = V.yaw;
    return V;
  }
  // am Parkplatz: Gabeln/Teile ragen in ein anderes Fahrzeug → ein Stück zurücksetzen
  _settle(V) {
    const f = fwd(V.parkYaw), others = Object.values(this.V).filter(o => o !== V);
    const clash = p => others.some(o => this._overlap(V, p, o));
    for (let d = 0; d <= 1.2; d += .1) { const p = V.parked.clone().addScaledVector(f, -d); if (!clash(p)) { V.pos.copy(p); V.yaw = V.parkYaw; this._apply(V, true); return; } }
  }
  // grobe Hüllen (Draufsicht) zweier Fahrzeuge überlappen?
  _overlap(V, p, O) {
    const hull = (X, pos, yaw) => { const bb = new THREE.Box3(); for (const b of [...X.qboxes, ...X.lboxes]) bb.expandByPoint(_v.copy(b.c).sub(b.h)).expandByPoint(_w.copy(b.c).add(b.h)); const c = bb.getCenter(new THREE.Vector3()).applyAxisAngle(UP, yaw).add(pos); return { c, h: bb.getSize(new THREE.Vector3()).multiplyScalar(.5), yaw }; };
    const a = hull(V, p, V.parkYaw), b = hull(O, O.pos, O.yaw);
    // getrennte Achse (2D, je zwei Achsen)
    const ax = [a.yaw, a.yaw + Math.PI / 2, b.yaw, b.yaw + Math.PI / 2].map(y => new THREE.Vector2(Math.cos(y), -Math.sin(y)));
    const proj = (H, n) => { const u = new THREE.Vector2(Math.cos(H.yaw), -Math.sin(H.yaw)), w = new THREE.Vector2(Math.sin(H.yaw), Math.cos(H.yaw)); return Math.abs(u.dot(n)) * H.h.x + Math.abs(w.dot(n)) * H.h.z; };
    const d = new THREE.Vector2(b.c.x - a.c.x, b.c.z - a.c.z);
    return ax.every(n => Math.abs(d.dot(n)) < proj(a, n) + proj(b, n));
  }
  // Punkt p (obj) um die x-Achse durch pivot kippen → neue z
  _rot(p, pv, a) { const y = p.y - pv.y, z = p.z - pv.z; return pv.z + y * Math.sin(a) + z * Math.cos(a); }
  _beacon(V) {
    const bb = new THREE.Box3().setFromObject(V.M.mdl.children[0] || V.M.mdl);
    const mat = new THREE.MeshStandardMaterial({ color: 0xff8a1a, emissive: 0xff7a00, emissiveIntensity: .2, roughness: .3, transparent: true, opacity: .9 });
    const g = new THREE.Group(), cap = new THREE.Mesh(new THREE.CylinderGeometry(.065, .075, .12, 16), mat), base = new THREE.Mesh(new THREE.CylinderGeometry(.085, .085, .035, 16), new THREE.MeshStandardMaterial({ color: 0x222222, roughness: .7 }));
    cap.position.y = .075; g.add(base, cap);
    // auf dem Schutzdach: hinten oben (obj +z = hinten)
    g.position.set((bb.min.x + bb.max.x) / 2 + .3, bb.max.y, bb.max.z - .35);
    V.obj.add(g); V.beacon = { g, mat, light: new THREE.PointLight('#ff8a1a', 0, 7, 1.6) };
    V.beacon.light.position.set(0, .3, 0); V.beacon.light.visible = false; g.add(V.beacon.light);   // aus = unsichtbar (Stärke 0 kostet sonst in jedem Shader), an nur beim Fahren
  }
  _rebody(V) {
    if (V.body) this.app.phys.removeBody(V.body);
    const boxes = V.bodyBoxes.concat(V.load.map(C => this._loadBox(V, C)));
    V.qall = V.qboxes.concat(V.load.map(C => qbox(this._loadBox(V, C))));
    _q.setFromAxisAngle(UP, V.yaw);
    V.body = this.app.phys.addBody({ boxes, pos: V.pos, quat: _q, type: 'kinematic', groups: GROUPS.truck, owner: V.owner || (V.owner = { type: 'vehicle', V }) });
  }
  _loadBox(V, C) {
    const i = V.load.indexOf(C), mk = this._loadMark(V, i), sz = this.app.cases._template().size;
    return { c: mk.p.clone().add(new THREE.Vector3(0, sz.y / 2, 0)).toArray(), h: [sz.x / 2, sz.y / 2, sz.z / 2], q: mk.q.toArray() };
  }
  _loadMark(V, i) { return V.M.marks['m_load_' + i] || { p: new THREE.Vector3(0, .02 + i * .63, -.42), q: new THREE.Quaternion().setFromAxisAngle(UP, Math.PI / 2) }; }
  _apply(V, tele = false) {
    _q.setFromAxisAngle(UP, V.yaw); V.obj.position.copy(V.pos); V.obj.quaternion.copy(_q);
    const b = V.body; if (!b) return;
    if (tele) { b.setTranslation(V.pos, true); b.setRotation(_q, true); }
    b.setNextKinematicTranslation(V.pos); b.setNextKinematicRotation(_q); if (b.isSleeping()) b.wakeUp();
  }
  _off(V, h = V.h, lift = V.lift) { return V.kind === 'forklift' ? h : V.kind === 'jack' ? lift * V.liftMax : 0; }
  // ---------- Kollision ----------
  _test(c, h, q, pos, yaw, off = 0, k = 0, groups = QG_SOLID, excl = null, pred = undefined) {
    _q2.setFromAxisAngle(UP, yaw);
    let lo = c.y + off * k - h.y, hi = c.y + off * k + h.y; lo = Math.max(lo, .05); if (hi - lo < .01) return false;
    _w.set(c.x, (lo + hi) / 2, c.z).applyQuaternion(_q2).add(pos); _q.copy(_q2).multiply(q);
    let hit = false;
    this.app.phys.world.intersectionsWithShape(_w, _q, new this.R.Cuboid(h.x, (hi - lo) / 2, h.z), () => { hit = true; return false; }, undefined, groups, undefined, excl || undefined, pred);
    return hit;
  }
  // body: Fahrgestell prüfen · lifted: Gabel/Träger/Innenmast/Last bei Hub off
  _hits(V, pos, yaw, body = true, off = this._off(V), lifted = true) {
    if (body) for (const b of V.qall || V.qboxes) if (this._test(b.c, b.h, b.q, pos, yaw, 0, 0, QG_SOLID, V.body)) return true;
    if (!lifted) return false;
    for (const b of V.lboxes) if (this._test(b.c, b.h, b.q, pos, yaw, off, b.k, QG_SOLID, V.body)) return true;
    if (V.carry?.box) { const b = V.carry.box; if (this._test(b.c, b.h, b.q, pos, yaw, off, 1, QG_SOLID, V.body)) return true; }
    return false;
  }
  // Bewegen mit Gleiten; 0 = blockiert, 1 = teilweise, 2 = frei
  _move(V, np, ny) {
    const stuck = this._hits(V, V.pos, V.yaw);
    const tries = [[np.x, np.z, ny], [np.x, V.pos.z, ny], [V.pos.x, np.z, ny], [np.x, np.z, V.yaw], [V.pos.x, V.pos.z, ny]];
    for (let i = 0; i < tries.length; i++) {
      const [x, z, y] = tries[i]; _p.set(x, V.pos.y, z);
      if (stuck || !this._hits(V, _p, y)) {
        const d = _v.set(x - V.pos.x, 0, z - V.pos.z), f = fwd(V.yaw, _w);
        V.roll += d.dot(f); V.spd = d.length(); if (V.spd > 1e-4) V.parked = null; V.pos.copy(_p); V.yaw = y; this._apply(V); return i === 0 ? 2 : 1;
      }
    }
    V.spd = 0; return 0;
  }
  // ---------- Paletten ----------
  _palTpl() {
    if (this.palT) return this.palT;
    const r = A.tpl('p_pallet');
    if (r) this.palT = { grp: A.staticGroup('p_pallet'), boxes: A.colBoxes(r) };
    else {
      const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: 0xc89a5c, roughness: .85 });
      const add = (w, h, d, x, y, z) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; g.add(b); };
      add(1.2, .022, .8, 0, .133, 0); for (const x of [-.53, 0, .53]) for (const z of [-.33, 0, .33]) add(.145, .1, .1, x, .061, z); for (const z of [-.33, 0, .33]) add(1.2, .022, .1, 0, .011, z);
      this.palT = { grp: g, boxes: [{ c: [0, .072, 0], h: [.6, .072, .4], q: [0, 0, 0, 1] }] };
    }
    if (!this.palT.boxes.length) this.palT.boxes = [{ c: [0, .072, 0], h: [.6, .072, .4], q: [0, 0, 0, 1] }];
    return this.palT;
  }
  _makePallet(p, q, id = null, sleep = true) {
    const T = this._palTpl(), obj = new THREE.Group();
    for (const m of T.grp.children) { const c = new THREE.Mesh(m.geometry, m.material); c.position.copy(m.position); c.quaternion.copy(m.quaternion); c.castShadow = c.receiveShadow = true; obj.add(c); }
    this.app.scene.add(obj);
    const P = { id: id ?? this.nextPal++, obj, body: null, truck: null }; if (P.id >= this.nextPal) this.nextPal = P.id + 1;
    P.owner = { type: 'pallet', P }; this._palBody(P, p, q, sleep); this.pallets.push(P); return P;
  }
  _palBody(P, p, q, sleep = false) {
    P.obj.position.copy(p); P.obj.quaternion.copy(q);
    P.body = this.app.phys.addBody({ boxes: this._palTpl().boxes, pos: p, quat: q, groups: GROUPS.case, density: 300, owner: P.owner, friction: 1, restitution: .02, sleep });
  }
  _defaultPallets() {
    const sp = this._spot(PAL.spot, PAL.def);
    // Hallen-Marke mit n: Stapel; sonst zwei Reihen à 3
    if (sp.ud?.n) { for (let i = 0; i < 6; i++) this._makePallet(new THREE.Vector3(0, .002 + i * (PAL.size.y + .004), 0).add(sp.p), sp.q.clone()); return; }
    for (const [x, z] of [[-1.35, -.5], [0, -.5], [1.35, -.5], [-1.35, .5], [0, .5], [1.35, .5]])
      this._makePallet(new THREE.Vector3(x, .002, z).applyQuaternion(sp.q).add(sp.p), sp.q.clone());
  }
  _removePallet(P) { P.obj.parent?.remove(P.obj); if (P.body) this.app.phys.removeBody(P.body); P.body = null; }
  // ---------- Lasten auf Gabeln ----------
  // Paletten (und beim Stapler Kisten), deren Unterseite an der Gabel liegt und deren Mitte über den Gabeln ist
  onForks(V) {
    const fm = V.M.marks.m_fork; if (!fm) return [];
    V.obj.updateMatrixWorld(true);
    const inv = _m.copy(V.obj.matrixWorld).invert(), top = fm.p.y + this._off(V), halfL = (+fm.ud?.l || 1.15) / 2, out = [];
    const test = (obj, kind, ref) => {
      const lp = _v.copy(obj.position).applyMatrix4(inv);
      if (Math.abs(lp.x - fm.p.x) > .3 || Math.abs(lp.z - fm.p.z) > halfL - .12 || lp.y < top - .17 || lp.y > top + .1) return;
      const m = Math.abs(ang(yawOf(obj.quaternion) - V.yaw)) % (Math.PI / 2); if (Math.min(m, Math.PI / 2 - m) > .45) return;
      out.push({ kind, ref });
    };
    for (const P of this.pallets) if (P.body && !this._coupled(P)) test(P.obj, 'pallet', P);
    if (V.kind === 'forklift') for (const C of this.app.cases.all()) if (C.body && !C.carried && C.state === 'world' && !this._coupled(C)) test(C.obj, 'case', C);
    for (const W of this.app.woodcrate?.list || []) if (W.body && W.truck == null && !this._coupled(W) && this.app.woodcrate.forkOk(V, W)) test(W.obj, 'wcrate', W);   // Holzkisten: Gabel in den Taschen
    return out;
  }
  _coupled(ref) { for (const V of Object.values(this.V)) if (V.carry?.list.some(e => e.ref === ref)) return V; return null; }
  _size(e) { return e.kind === 'pallet' ? PAL.size : e.kind === 'wcrate' ? this.app.woodcrate.size(e.ref) : this.app.cases._template().size; }
  // alles in der Säule über einer Palette/Kiste (bis zum nächsten Regalboden darüber)
  _column(e) {
    const o = e.ref.obj, sz = this._size(e), top = _v.copy(UP).multiplyScalar(sz.y + .02).applyQuaternion(o.quaternion).add(o.position);
    const hit = this.app.phys.ray(top, UP, 1.6, QG_STATIC), hgt = Math.max(.1, (hit ? hit.toi : 1.6) - .02);
    const c = new THREE.Vector3(0, sz.y + hgt / 2, 0).applyQuaternion(o.quaternion).add(o.position), out = [];
    this.app.phys.world.intersectionsWithShape(c, o.quaternion, new this.R.Cuboid(sz.x / 2 - .02, hgt / 2, sz.z / 2 - .02), col => { const ow = this.app.phys.owner.get(col.handle); if (ow) out.push(ow); return true; }, undefined, QG_TOP);
    return out;
  }
  couple(V) {
    const roots = this.onForks(V); if (!roots.length) return false;
    const all = new Map(); for (const r of roots) all.set(r.ref, r);
    for (let pass = 0; pass < 2; pass++) for (const e of [...all.values()]) if (e.kind !== 'item') for (const ow of this._column(e)) { const x = entOf(ow); if (x && !all.has(x.ref) && !this._coupled(x.ref)) all.set(x.ref, x); }
    for (const e of [...all.values()]) if (e.kind === 'wcrate') for (const it of this.app.woodcrate.itemsIn(e.ref)) { const x = entOf(it); if (x && !all.has(it) && !this._coupled(it)) all.set(it, x); }   // Ware in der Holzkiste fährt mit
    V.obj.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(V.carrier.matrixWorld).invert(), K = this.R.RigidBodyType.KinematicPositionBased, list = [];
    for (const e of all.values()) {
      const b = e.ref.body, t = b.translation(), r = b.rotation();
      e.body = b; e.root = roots.some(x => x.ref === e.ref);
      e.lm = inv.clone().multiply(_m.compose(_p.set(t.x, t.y, t.z), _q.set(r.x, r.y, r.z, r.w), _s.set(1, 1, 1)));
      b.setBodyType(K, true); b.enableCcd(false); list.push(e);   // CCD würde kinematische Sprünge an Wänden festhalten
    }
    V.carry = { list, box: this._carryBox(V, list) };
    this.app.events?.('palletLift', { kind: V.kind, n: list.length });
    return true;
  }
  // Hülle aller gekoppelten Körper im Träger-Rahmen (für die Kollision der Last)
  _carryBox(V, list) {
    const inv = new THREE.Matrix4().copy(V.carrier.matrixWorld).invert(), bb = new THREE.Box3();
    for (const e of list) for (let i = 0; i < e.body.numColliders(); i++) {
      const c = e.body.collider(i), he = c.halfExtents?.(); if (!he) continue;
      const t = c.translation(), r = c.rotation(); _m.compose(_p.set(t.x, t.y, t.z), _q.set(r.x, r.y, r.z, r.w), _s.set(1, 1, 1)).premultiply(inv);
      for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [-1, 1]) bb.expandByPoint(_v.set(sx * he.x, sy * he.y, sz * he.z).applyMatrix4(_m));
    }
    if (bb.isEmpty()) return null;
    const c = bb.getCenter(new THREE.Vector3()), h = bb.getSize(new THREE.Vector3()).multiplyScalar(.5);
    return { c, h: new THREE.Vector3(Math.max(.01, h.x - .04), Math.max(.01, h.y - .03), Math.max(.01, h.z - .04)), q: new THREE.Quaternion() };
  }
  _syncCarry(V) {
    const C = V.carry; if (!C) return;
    V.obj.updateMatrixWorld(true);
    C.list = C.list.filter(e => e.ref.body === e.body);
    for (const e of C.list) {
      _m.multiplyMatrices(V.carrier.matrixWorld, e.lm).decompose(_p, _q, _s);
      e.body.setNextKinematicTranslation(_p); e.body.setNextKinematicRotation(_q); if (e.body.isSleeping()) e.body.wakeUp();   // schlafende Körper ignorieren das Ziel
      if (e.kind === 'item') { e.ref.pose.p.copy(_p); e.ref.pose.q.copy(_q); this.app.items._write(e.ref); }
      else { e.ref.obj.position.copy(_p); e.ref.obj.quaternion.copy(_q); }
    }
    if (!C.list.length) V.carry = null;
  }
  uncouple(V, snap = false) {
    const C = V.carry; if (!C) return; V.carry = null;
    const live = C.list.filter(e => e.ref.body === e.body);
    let T = null;
    if (snap) T = this._snapHrack(live);
    const D = this.R.RigidBodyType.Dynamic;
    for (const e of live) {
      const b = e.body; b.setBodyType(D, true); b.enableCcd(true); b.setLinvel({ x: 0, y: 0, z: 0 }, true); b.setAngvel({ x: 0, y: 0, z: 0 }, true);
      if (T) {
        const t = b.translation(), r = b.rotation(); _m.compose(_p.set(t.x, t.y, t.z), _q.set(r.x, r.y, r.z, r.w), _s.set(1, 1, 1)).premultiply(T).decompose(_p, _q, _s);
        b.setTranslation(_p, true); b.setRotation(_q, true);
        if (e.kind === 'item') { e.ref.pose.p.copy(_p); e.ref.pose.q.copy(_q); this.app.items._write(e.ref); } else { e.ref.obj.position.copy(_p); e.ref.obj.quaternion.copy(_q); }
      }
      b.wakeUp();
    }
    this.app.events?.('palletDrop', { kind: V.kind });
  }
  // Palette nahe einem Hochregal-Platz (pal_*): exakt einrasten
  _snapHrack(list) {
    const root = list.find(e => e.root && e.kind === 'pallet'); if (!root) return null;
    const slots = (this.app.zones?.slots?.() || []).filter(s => s.kind === 'hrack'); if (!slots.length) return null;
    const t = root.body.translation(), r = root.body.rotation(), pp = new THREE.Vector3(t.x, t.y, t.z), pq = new THREE.Quaternion(r.x, r.y, r.z, r.w);
    let best = null, bd = .42;
    for (const s of slots) { const d = Math.hypot(s.p.x - pp.x, s.p.z - pp.z); if (d < bd && Math.abs(s.p.y - pp.y) < .3) { bd = d; best = s; } }
    if (!best) return null;
    let tq = null, ba = 9;
    for (let k = 0; k < 4; k++) { const q = best.q.clone().multiply(_q2.setFromAxisAngle(UP, k * Math.PI / 2)), a = q.angleTo(pq); if (a < ba) { ba = a; tq = q; } }
    return new THREE.Matrix4().compose(best.p, tq, _s.set(1, 1, 1)).multiply(new THREE.Matrix4().compose(pp, pq, new THREE.Vector3(1, 1, 1)).invert());
  }
  // steht die abgesenkte Last auf etwas?
  _supported(V) {
    const ex = new Set([V.body.handle, ...V.carry.list.map(e => e.body.handle)]), pred = c => !ex.has(c.parent()?.handle);
    for (const e of V.carry.list) {
      if (e.kind === 'item') continue;
      const o = e.ref.obj, sz = this._size(e), c = new THREE.Vector3(0, -.03, 0).applyQuaternion(o.quaternion).add(o.position);
      let hit = false;
      this.app.phys.world.intersectionsWithShape(c, o.quaternion, new this.R.Cuboid(Math.max(.05, sz.x / 2 - .08), .02, Math.max(.05, sz.z / 2 - .08)), () => { hit = true; return false; }, undefined, QG_SUPPORT, undefined, undefined, pred);
      if (hit) return true;
    }
    return false;
  }
  // leere Palette oben auf einem Stapel: von Hand herunternehmen (E) → vor dem Spieler auf den Boden
  canUnstack(P) {
    if (!P.body || this._coupled(P) || P.truck != null) return false;
    const below = this.app.phys.ray(P.obj.position.clone().add(new THREE.Vector3(0, .03, 0)), new THREE.Vector3(0, -1, 0), .12, grp(G.CASE, G.CASE), P.body);
    return below?.owner?.type === 'pallet' && !this._column({ kind: 'pallet', ref: P }).length;
  }
  // Paletten an derselben Stelle wie P (Stapel), unten → oben; die oberste nimmt E herunter, egal auf welche gezielt wird
  _stackAt(P) {
    const p = P.obj.position;
    return this.pallets.filter(o => o === P || (o.body && o.truck == null && !this._coupled(o) && Math.abs(o.obj.position.x - p.x) < .35 && Math.abs(o.obj.position.z - p.z) < .35 && Math.abs(o.obj.position.y - p.y) < 2))
      .sort((a, b) => a.obj.position.y - b.obj.position.y);
  }
  _stackTop(P) { const s = this._stackAt(P); return s[s.length - 1]; }
  unstack(P) {
    const pl = this.app.player, q = new THREE.Quaternion().setFromAxisAngle(UP, pl.yaw + Math.PI / 2), h = PAL.size.clone().multiplyScalar(.5).subScalar(.02);
    const pred = c => c.parent()?.handle !== P.body.handle;
    // Vor dem Spieler, sonst links/rechts daneben – meist steht man direkt vor dem Stapel, dann ist genau davor kein Platz
    // (früher nur geradeaus gesucht → E auf den Stapel tat nichts). Die Palette liegt längs zum Blick: Hubwagen fährt direkt darunter.
    const f = fwd(pl.yaw, new THREE.Vector3()), rt = new THREE.Vector3(-f.z, 0, f.x), iq = q.clone().invert(), lp = new THREE.Vector3();
    for (const [d, sd] of [[1.5, 0], [2.1, 0], [1.1, 0], [1.1, 1.1], [1.1, -1.1], [.6, 1.2], [.6, -1.2], [1.7, 1.3], [1.7, -1.3], [0, 1.3], [0, -1.3], [-.9, 1.2], [-.9, -1.2], [-1.3, 0]]) {
      const p = f.clone().multiplyScalar(d).addScaledVector(rt, sd).add(pl.pos); p.y = pl.pos.y + .004;
      lp.copy(pl.pos).sub(p).applyQuaternion(iq); if (Math.abs(lp.x) < h.x + .38 && Math.abs(lp.z) < h.z + .38) continue;   // nicht auf die eigenen Füße
      let hit = false; this.app.phys.world.intersectionsWithShape({ x: p.x, y: p.y + .08, z: p.z }, q, new this.R.Cuboid(h.x, .06, h.z), () => { hit = true; return false; }, undefined, QG_PLAYER, undefined, undefined, pred);
      if (hit) continue;
      this.app.phys.removeBody(P.body); this._palBody(P, p, q); this.app.audio?.play('thud'); this.app.events?.('unstack'); return true;
    }
    this._toast('veh.t.blocked'); this.app.audio?.play('deny'); return false;
  }
  // ---------- Schieben (Sackkarre, Hubwagen) ----------
  grab(V) {
    const ia = this.app.interact; if (ia.carry) { this._toast('veh.t.handsFull'); return false; }
    if (this.busy(V)) { this._toast('veh.t.busy'); this.app.audio?.play('deny'); return false; }
    if (this.push) this.release();
    this.push = V; this._take(V, 'push'); if (!this.remote) ia.view.visible = false; this.app.audio?.play('cart'); this.app.events?.('vehicleGrab', { kind: V.kind });
    return true;
  }
  release() {
    const V = this.push; if (!V) return; this.push = null; this._free(V);
    if (V.kind === 'jack') V.liftT = 0;
    this.app.player.slow = 1; if (!this.remote) this.app.interact.view.visible = true;
  }
  _updatePush(V, dt) {
    const P = this.app.player, S = V.S;
    const yaw = V.yaw + ang(P.yaw - V.yaw) * (1 - Math.exp(-dt * 7));
    const np = fwd(yaw, new THREE.Vector3()).multiplyScalar(S.grip + V.gripZ).add(P.pos); np.y = V.pos.y;
    this._move(V, np, yaw);
    if (Math.hypot(np.x - V.pos.x, np.z - V.pos.z) > .9) { if (this.app.coop?.guest) return; this.release(); this._toast('veh.t.stuck'); return; }   // Koop-Gast: loslassen entscheidet der Host
    P.slow = V.load.length || V.carry ? S.slowL : S.slow;
    if (!this.remote) this.app.audio?.hum?.('cart', Math.min(1, V.spd / dt / 3), .8 + V.spd / dt / 6);
  }
  // Sackkarre: Kiste auf die Schaufel (aus den Armen oder vom Boden)
  loadCase(V, C) {
    const ia = this.app.interact;
    if (V.load.length >= 2) { this._toast('veh.t.full'); this.app.audio?.play('deny'); return false; }
    if (ia.carry === C) { C.obj.parent?.remove(C.obj); ia.carry = null; this.app.player.slow = 1; }
    else if (!C.sealed || C.truck || C.carried || !this.app.cases.pick(C)) return false;
    const mk = this._loadMark(V, V.load.length);
    V.inner.add(C.obj); C.obj.position.copy(mk.p); C.obj.quaternion.copy(mk.q); C.onCart = true;
    V.load.push(C); this._rebody(V); this._apply(V, true);
    this.app.audio?.play('lift'); this.app.events?.('cartLoad', { C });
    return true;
  }
  unloadCase(V) {
    const C = V.load[V.load.length - 1]; if (!C) return false;
    const { o, d } = this._eye();
    // Karre steht vor dem Spieler → etwas mehr Reichweite (Kiste wird vorn abgekippt), höchstens 3,4 m von der Karre
    const hit = this.app.phys.ray(o, d, REACH + 1.3, RAY, V.body), sz = this.app.cases._template().size;
    let p;
    if (hit && hit.normal.y > .55 && hit.owner?.type !== 'vehicle' && hit.point.distanceTo(V.pos) < 3.4) p = hit.point.clone().add(new THREE.Vector3(0, .04, 0));
    else { const mk = this._loadMark(V, 0); p = fwd(V.yaw, new THREE.Vector3()).multiplyScalar(-mk.p.z + sz.z + .12).add(V.pos); p.y = V.pos.y + .03; }
    let q = new THREE.Quaternion().setFromAxisAngle(UP, V.yaw);
    // auf die Pritsche: nächster freier Kistenplatz bed_*, Kiste längs zum Lkw
    const T = hit?.owner?.type === 'truck' ? hit.owner.T : null;
    if (T && p) {
      T.obj.updateMatrixWorld(true);
      const free = Object.entries(T.marks || {}).filter(([n]) => n.startsWith('bed_')).map(([, m]) => m.p.clone().applyMatrix4(T.obj.matrixWorld))
        .filter(w => !this.app.cases.all().some(o => o !== C && !o.carried && Math.hypot(o.obj.position.x - w.x, o.obj.position.z - w.z) < .45))
        .sort((a, b) => a.distanceTo(hit.point) - b.distanceTo(hit.point));
      if (free[0] && free[0].distanceTo(V.pos) < 3.6) { p = free[0].add(new THREE.Vector3(0, .04, 0)); q = T.obj.quaternion.clone(); }
    }
    // Platz frei? (Kistenquader gegen Wände, Lkw, andere Kisten)
    const box = { c: new THREE.Vector3(0, sz.y / 2 + .03, 0), h: new THREE.Vector3(sz.x / 2 - .05, sz.y / 2 - .03, sz.z / 2 - .05), q: new THREE.Quaternion() };
    if (this._test(box.c, box.h, box.q, p, yawOf(q), 0, 0, QG_PLAYER, V.body)) { this._toast('veh.t.blocked'); this.app.audio?.play('deny'); return false; }
    V.load.pop(); V.inner.remove(C.obj); this.app.scene.add(C.obj); C.onCart = false;
    this.app.cases.drop(C, p, q); this._rebody(V); this._apply(V, true);
    this.app.audio?.play('thud'); this.app.events?.('placeCase', { C });
    return true;
  }
  // Hubwagen: anheben / absenken
  toggleLift(V) {
    if (V.liftT) V.liftT = 0;
    else { this.couple(V); V.liftT = 1; }
    this.app.audio?.play('hydraulic');
  }
  // ---------- Gabelstapler ----------
  enter(V) {
    const ia = this.app.interact, P = this.app.player; if (ia.carry) { this._toast('veh.t.handsFull'); return false; }
    if (this.busy(V)) { this._toast('veh.t.busy'); this.app.audio?.play('deny'); return false; }
    if (this.push) this.release();
    if (this.remote) { this.drive = V; this._take(V, 'drive'); V.v = 0; this.app.audio?.play('forklift_engine'); this.app.events?.('forkliftIn'); return true; }   // Gast: Kamera/Körper stellt sein Rechner um
    this.drive = V; this._take(V, 'drive'); V.look = 0; P.yaw = V.yaw; V.lastYaw = P.yaw; P.pitch = -.12; P.slow = 1;
    P.ride = () => {}; this.app.phys.pCol.setEnabled(false); ia.view.visible = false;
    this.app.audio?.play('forklift_engine'); this.app.events?.('forkliftIn');
    this._driveCam(V); return true;
  }
  _exitSpot(V) {
    V.obj.updateMatrixWorld(true);
    const cap = new this.R.Capsule(.55, .32);
    for (const [x, z] of [[-1.05, .4], [1.05, .4], [-1.05, -.4], [1.05, -.4], [0, 2.3], [-1.3, 1.4], [1.3, 1.4]]) {
      const w = new THREE.Vector3(x, 0, z).applyMatrix4(V.obj.matrixWorld); w.y = V.pos.y;
      let hit = false; this.app.phys.world.intersectionsWithShape({ x: w.x, y: w.y + .95, z: w.z }, { x: 0, y: 0, z: 0, w: 1 }, cap, () => { hit = true; return false; }, undefined, QG_PLAYER);
      if (!hit) return w;
    }
    return null;
  }
  exit(force = false) {
    const V = this.drive; if (!V) return false;
    const spot = this._exitSpot(V);
    if (!spot && !force) { this._toast('veh.t.noRoom'); this.app.audio?.play('deny'); return false; }
    const P = this.app.player; this.drive = null; this._free(V); V.v = 0;
    if (this.remote) { const p = spot || new THREE.Vector3(-1.1, 0, .4).applyMatrix4(V.obj.matrixWorld); P.pos.copy(p); this.app.coop?.sync.teleport(this.remote, p, P.yaw); this.app.events?.('forkliftOut'); return true; }
    P.ride = null;
    this.app.phys.pCol.setEnabled(true); this.app.interact.view.visible = true;
    P.spawn(spot || new THREE.Vector3(-1.1, 0, .4).applyMatrix4(V.obj.matrixWorld), P.yaw);
    this.app.events?.('forkliftOut'); return true;
  }
  _driveCam(V) {
    const P = this.app.player, cam = this.app.camera, eye = V.M.marks.m_eye?.p || new THREE.Vector3(0, 2, .3);
    V.obj.updateMatrixWorld(true);
    V.look = clamp(V.look + ang(P.yaw - V.lastYaw), -2.3, 2.3); P.yaw = V.yaw + V.look; V.lastYaw = P.yaw;
    cam.position.copy(eye).applyMatrix4(V.obj.matrixWorld); cam.position.y += Math.sin(this.app.time * 31) * .004 * Math.min(1, Math.abs(V.v));
    cam.rotation.set(P.pitch, P.yaw, 0, 'YXZ');
    // Körper-Position für Speichern/Abstände: neben dem Fahrersitz
    P.pos.copy(new THREE.Vector3(-1.05, 0, .4).applyMatrix4(V.obj.matrixWorld)); P.pos.y = V.pos.y;
  }
  // keys: Tasten eines Gasts (Koop) – dann ohne Kamera und Klang (die laufen bei ihm)
  _updateDrive(V, dt, keys = null) {
    const k = keys || this.app.player.keys, ui = keys || (!this.app.player.enabled ? {} : k);
    let thr = (ui.KeyW || ui.ArrowUp ? 1 : 0) - (ui.KeyS || ui.ArrowDown ? 1 : 0), st = (ui.KeyA || ui.ArrowLeft ? 1 : 0) - (ui.KeyD || ui.ArrowRight ? 1 : 0);
    // Controller (gamepad.js setzt player.axis): stufenlos Gas und Lenkung statt an/aus – halber Stick = langsam rangieren
    const ax = !keys && this.app.player.enabled ? this.app.player.axis : null;
    if (ax && (Math.abs(ax.f) > .04 || Math.abs(ax.r) > .04)) { thr = clamp(ax.f, -1, 1); st = clamp(-ax.r, -1, 1); }
    // träge: Gas, Bremse (Gegenrichtung), Ausrollen
    const vmax = (V.carry ? 2.8 : 3.6) * (Math.abs(thr) < 1 && thr ? Math.max(.25, Math.abs(thr)) : 1);
    if (thr && (Math.sign(thr) === Math.sign(V.v) || Math.abs(V.v) < .05)) V.v += Math.abs(V.v) > vmax ? -Math.sign(V.v) * Math.min(Math.abs(V.v) - vmax, 1.4 * dt) : thr * 1.7 * dt;
    else if (thr) V.v += thr * 5 * dt;
    else V.v -= Math.sign(V.v) * Math.min(Math.abs(V.v), 1.4 * dt);
    V.v = clamp(V.v, -2.2, V.carry ? 2.8 : 3.6);
    // Whisky (consume.js fx steer < 1): Lenkung träger und leicht schlingernd (Funktion der Uhr)
    const dr = this.app.consume ? this.app.consume.fx('steer', 0, 1) : 1, wob = dr < 1 ? (1 - dr) * .35 * Math.sin((this.app.time || 0) * 1.7) * Math.min(1, Math.abs(V.v)) : 0;
    const sT = st * .9 * (1 - Math.min(.4, Math.abs(V.v) / 9)) + wob;
    V.steer += clamp(sT - V.steer, -1.8 * dr * dt, 1.8 * dr * dt);
    // Heckschwenk-Lenkung: Drehpunkt Vorderachse, Hinterräder lenken
    const fz = V.frontZ ?? (V.frontZ = Math.min(0, ...V.wheels.filter(w => !w.steer).map(w => w.hub.z), 0) || -.1);
    const L = V.wheelbase ?? (V.wheelbase = Math.max(.8, Math.max(...V.wheels.map(w => w.hub.z), .6) - fz));
    const ny = V.yaw + V.v * Math.tan(V.steer) / L * dt;
    const fa = new THREE.Vector3(0, 0, fz).applyAxisAngle(UP, V.yaw).add(V.pos).addScaledVector(fwd((V.yaw + ny) / 2), V.v * dt);
    const np = fa.sub(new THREE.Vector3(0, 0, fz).applyAxisAngle(UP, ny));
    if (Math.abs(V.v) > .001 || Math.abs(ny - V.yaw) > 1e-5) {
      const r = this._move(V, np, ny);
      if (r === 0 || (r === 1 && Math.abs(V.v) > .3)) { if (Math.abs(V.v) > 1.3) { this.app.audio?.play('thud'); if (!keys) this.app.player.kick = .6; } V.v *= r === 0 ? -.15 : .6; }
    }
    // Gabel: R hoch, F runter
    const hk = (ui.KeyR ? 1 : 0) - (ui.KeyF ? 1 : 0);
    V.hv += (hk * (V.carry ? .42 : .55) - V.hv) * Math.min(1, dt * 8);
    if (Math.abs(V.hv) > .005) {
      if (V.hv > 0 && !V.carry && this.onForks(V).length) { this.couple(V); this.app.audio?.play('clack'); }
      if (V.hv < 0 && V.carry && this._supported(V)) { this.uncouple(V, true); this.app.audio?.play('thud'); }
      const nh = clamp(V.h + V.hv * dt, 0, V.maxH);
      if (nh !== V.h && !this._hits(V, V.pos, V.yaw, false, nh)) V.h = nh; else V.hv = 0;
      if (hk && !V.hydr && !keys) this.app.audio?.play('hydraulic');
    }
    V.hydr = !!hk;
    if (keys) return;
    // Klang: Motor, Pumpe, Rückfahrwarner
    const A_ = this.app.audio;
    A_?.hum?.('forklift_engine', .55 + Math.abs(V.v) / 5 + (hk ? .2 : 0), .85 + Math.abs(V.v) / 3.5 + (hk ? .35 : 0));
    A_?.hum?.('hydraulic', Math.abs(V.hv) > .05 ? .8 : 0, 1 + (V.carry ? -.1 : .1));
    if (V.v < -.15) { V.beepT -= dt; if (V.beepT <= 0) { A_?.play('beep'); V.beepT = .75; } } else V.beepT = 0;
    this._driveCam(V);
  }
  // ---------- Animation der Teile ----------
  _animate(V, dt) {
    const P = V.M.parts;
    for (const w of V.wheels) {
      w.g.quaternion.copy(w.g.userData.rest).multiply(_q.setFromAxisAngle(w.ax, -V.roll / w.r));
      if (w.steer) w.g.quaternion.premultiply(_q2.setFromAxisAngle(UP, -V.steer));
    }
    if (V.kind === 'cart') { V.tilt += ((V.mode === 'push' ? V.S.tilt : 0) - V.tilt) * Math.min(1, dt * 5); V.tiltG.rotation.x = V.tilt; }
    if (V.kind === 'jack') {
      const was = V.lift; V.lift = clamp(V.lift + Math.sign(V.liftT - V.lift) * dt / .8, 0, 1);
      if (V.lift !== was && V.carry && this._hits(V, V.pos, V.yaw, false)) V.lift = was;   // Last stößt oben an
      if (P.forks) P.forks.position.y = P.forks.userData.restP.y + V.lift * V.liftMax;
      if (V.lift <= 0 && V.carry) { this.uncouple(V); this.app.audio?.play('thud'); }
      V.handle += ((V.mode === 'push' ? V.S.handle : 0) - V.handle) * Math.min(1, dt * 6);
      if (P.handle && V.handleAx) P.handle.quaternion.copy(P.handle.userData.rest).multiply(_q.setFromAxisAngle(V.handleAx, V.handle));
      if (Math.abs(V.lift - was) > 1e-4 && !this.guestView) this.app.audio?.hum?.('hydraulic', .6, 1.2);
    }
    if (V.kind === 'forklift') {
      if (P.carriage) P.carriage.position.y = P.carriage.userData.restP.y + V.h;
      if (P.mast2) P.mast2.position.y = P.mast2.userData.restP.y + V.h * V.ratio;
      if (P.steer) P.steer.quaternion.copy(P.steer.userData.rest).multiply(_q.setFromAxisAngle(V.steerAx, V.steer * 3));
      if (V.beacon) { const on = V.mode === 'drive', ph = (this.app.time * 2.2) % 1, f = on ? Math.max(0, Math.sin(ph * Math.PI * 2)) ** 3 : 0; V.beacon.mat.emissiveIntensity = .2 + f * 6; V.beacon.light.intensity = f * 3; V.beacon.light.visible = on; }
    }
    V.carrier.position.y = this._off(V);
  }
  // ---------- Lkw: Modell je Ausbau, Paletten fahren mit ----------
  _phase(i) { const tr = this.app.eco.S.trucks?.[i]; return tr ? this.app.eco.truckPhase(tr).phase : 'dock'; }
  _checkTrucks(now = false) {
    const S = this.app.stations, kind = this.app.eco.truckKind();
    for (const T of S.trucks || []) {
      if (!T?.obj || T.kind === kind || this._phase(T.i) !== 'dock' || this.pallets.some(P => P.truck === T.i)) continue;
      this._swapTruck(T); if (!now) this._toast('veh.t.swap', 'info');
    }
  }
  _bedY(T) { const ys = Object.entries(T.marks || {}).filter(([n]) => n.startsWith('bed_')).map(([, m]) => m.p.y); return ys.length ? ys.reduce((a, b) => a + b, 0) / ys.length : 1.25; }
  _onBed(T, p) { T.obj.updateMatrixWorld(true); return this.app.stations.bedBox(T).containsPoint(p.clone().applyMatrix4(_m.copy(T.obj.matrixWorld).invert())); }
  _swapTruck(T) {
    const S = this.app.stations, y0 = this._bedY(T);
    const bodies = [...S.casesOnBed(T).map(C => C.body), ...this.pallets.filter(P => P.body && this._onBed(T, P.obj.position)).map(P => P.body)].filter(Boolean);
    // Bordwand-Körper mit entfernen (vorher blieb die alte Klappe als unsichtbare Kollision am Heck stehen)
    this.app.scene.remove(T.obj); this.app.phys.removeBody(T.body); if (T.gateBody) this.app.phys.removeBody(T.gateBody); T.obj = null; T.body = null; T.gateBody = null;
    S._makeTruck(T); if (!T.obj) return;
    const dy = this._bedY(T) - y0 + .03;
    for (const b of bodies) { const t = b.translation(); b.setTranslation({ x: t.x, y: t.y + Math.max(.03, dy), z: t.z }, true); b.wakeUp(); }
  }
  _palletsToTruck(T) {
    if (!T.obj) return;
    for (const P of this.pallets) {
      if (!P.body || this._coupled(P) || !this._onBed(T, P.obj.position)) continue;
      this.app.phys.removeBody(P.body); P.body = null; P.truck = T.i; T.obj.attach(P.obj);
    }
  }
  _palletsBack() {
    for (const P of this.pallets) {
      if (P.truck == null) continue;
      const T = this.app.stations.trucks[P.truck];
      if (!T?.obj) { P.truck = null; this.app.scene.attach(P.obj); this._palBody(P, P.obj.position.clone(), P.obj.quaternion.clone()); continue; }
      if (this._phase(P.truck) !== 'dock') continue;
      T.obj.updateMatrixWorld(true); this.app.scene.attach(P.obj); P.truck = null;
      this._palBody(P, P.obj.position.clone().add(new THREE.Vector3(0, .02, 0)), P.obj.quaternion.clone());
    }
  }
  _gates(dt) {
    for (const T of this.app.stations.trucks || []) {
      if (!T?.gate) continue;
      const want = this._phase(T.i) === 'dock' ? 1 : 0; T.gateOpen = (T.gateOpen ?? want) + (want - (T.gateOpen ?? want)) * Math.min(1, dt * 2);
      T.gate.quaternion.copy(T.gate.userData.rest).multiply(_q.setFromAxisAngle(_v.set(0, 0, 1), -T.gate.userData.open * T.gateOpen));
      if (T.gateBody) {   // Kollision der Klappe mitführen (Lkw weg: unter den Boden wie die Karosserie)
        T.obj.updateMatrixWorld(true); T.gate.matrixWorld.decompose(_gp, _gq, _gs);
        if (!T.obj.visible) _gp.y = -50;
        T.gateBody.setNextKinematicTranslation({ x: _gp.x, y: _gp.y, z: _gp.z }); T.gateBody.setNextKinematicRotation({ x: _gq.x, y: _gq.y, z: _gq.z, w: _gq.w });
      }
    }
  }
  // ---------- pro Bild ----------
  update(dt) {
    if (!this.app.eco) return;
    this.cool -= dt;
    if (this._recouple) { for (const V of this._recouple) if (!V.carry) this.couple(V); this._recouple = null; }
    if (this._fixExit) { const V = this._fixExit; this._fixExit = null; const s = this._exitSpot(V); if (s) this.app.player.spawn(s, this.app.player.yaw); }
    // Paletten: Lage aus der Physik
    for (const P of this.pallets) if (P.body && !P.body.isSleeping() && !this._coupled(P)) {
      const t = P.body.translation(), r = P.body.rotation(); P.obj.position.set(t.x, t.y, t.z); P.obj.quaternion.set(r.x, r.y, r.z, r.w);
      if (t.y < -5) { P.body.setTranslation({ x: t.x, y: 1, z: t.z }, true); P.body.setLinvel({ x: 0, y: 0, z: 0 }, true); }
    }
    for (const V of Object.values(this.V)) {
      const mate = V.by != null && V.by !== 0 && this.app.coop?.host;   // ein Gast schiebt/fährt (Koop): Schritt mit seinen Tasten/seiner Lage
      if (mate) { if (!this.app.coop.sync.vehStep(V, dt)) this._free(V); }
      else {
        if (V === this.push) this._updatePush(V, dt);
        if (V === this.drive) this._updateDrive(V, dt);
        else if (V.kind === 'forklift') { V.v = 0; V.steer *= Math.max(0, 1 - dt * 2); }
      }
      if (V !== this.push && !(mate && V.mode === 'push')) V.spd = 0;
      this._animate(V, dt);
      this._syncCarry(V);
    }
    this._palletsBack(); this._gates(dt);
    if ((this.tk -= dt) < 0) { this.tk = .5; this._checkTrucks(); }
  }
  // ---------- Haken (Interact) ----------
  _tV(ia) { const o = ia.target?.owner; return o?.type === 'vehicle' ? o.V : null; }
  _tPallet(ia) { const o = ia.target?.owner; return o?.type === 'pallet' ? o.P : null; }
  // Kiste im Blick, Karre selbst ausgenommen (sie steht beim Schieben im Weg)
  _rayCase(V) {
    const { o, d } = this._eye(), h = this.app.phys.ray(o, d, REACH, RAY, V.body);
    return h?.owner?.type === 'case' ? h.owner.C : null;
  }
  _toast(key, kind = 'bad') { this.app.ui?.toast(this.app.t(key), kind); }
  onUse(ia) {
    if (this.drive) { this.exit(); return true; }
    if (this.push) { this.release(); this.app.audio?.play('put'); return true; }
    const Pa = this._tPallet(ia), Pl = Pa && this._stackTop(Pa); if (Pl && !ia.carry && this.canUnstack(Pl)) { this.unstack(Pl); return true; }
    const V = this._tV(ia); if (!V) return false;
    if (V.kind === 'cart' && ia.carry) { this.loadCase(V, ia.carry); return true; }
    if (V.kind === 'forklift') this.enter(V); else this.grab(V);
    return true;
  }
  onPrimary(ia) {
    if (this.drive) return true;
    const V = this.push; if (!V) return false;
    if (V.kind === 'cart') { const C = this._rayCase(V); if (C && C.sealed && !C.truck && !C.carried) this.loadCase(V, C); }
    return true;
  }
  onSecondary(ia) {
    if (this.drive) return true;
    const V = this.push;
    if (!V) { const T = this._tV(ia); if (T?.kind === 'cart' && ia.carry) { this.loadCase(T, ia.carry); return true; } return false; }
    if (this.cool > 0) return true; this.cool = .45;
    if (V.kind === 'cart') this.unloadCase(V); else this.toggleLift(V);
    return true;
  }
  onKey(code) { return !!(this.drive || this.push) && code !== 'KeyE' && code !== 'Tab' && code !== 'Escape'; }
  onPrompt(ia, P) {
    const t = this.app.t, k = P.keys;
    if (this.drive) {
      const V = this.drive; P.title = t('veh.forklift');
      P.sub = t('veh.forkH', { n: ((V.M.marks.m_fork?.p.y || 0) + V.h).toFixed(2) }) + (V.carry ? ' · ' + t('veh.loaded') : '');
      k.push(['W/S', t('veh.k.drive')], ['A/D', t('veh.k.steer')], ['R/F', t('veh.k.fork')], ['E', t('veh.k.exit')]); return true;
    }
    if (this.push) {
      const V = this.push;
      if (V.kind === 'cart') {
        P.title = t('veh.cart'); P.sub = t('veh.cartLoad', { n: V.load.length, cap: 2 });
        const C = this._rayCase(V); if (C?.sealed && !C.truck && V.load.length < 2) k.push(['LMB', t('veh.k.load')]);
        if (V.load.length) k.push(['RMB', t('veh.k.unload')]);
      } else {
        P.title = t('veh.jack');
        const on = V.liftT ? [] : this.onForks(V), pal = on.find(e => e.kind === 'pallet'), n = pal ? this._stackAt(pal.ref).length : 0;
        P.sub = V.liftT ? t('veh.jackUp') : n > 1 ? t('veh.jackStack', { n }) : on.length ? t('veh.jackReady') : t('veh.jackFree');
        k.push(['RMB', V.liftT ? t('veh.k.lower') : t('veh.k.lift')]);
      }
      k.push(['E', t('veh.k.park')]); return true;
    }
    const V = this._tV(ia);
    if (V) {
      P.title = t(NAME[V.kind]);
      if (V.kind === 'cart') P.sub = t('veh.cartLoad', { n: V.load.length, cap: 2 });
      if (V.kind === 'forklift') P.sub = t('veh.forkH', { n: ((V.M.marks.m_fork?.p.y || 0) + V.h).toFixed(2) });
      const mate = V.by != null && V.by !== (this.app.coop?.guest ? this.app.coop.myId : 0) ? this.app.coop?.nameOf?.(V.by) : null;
      if (mate) P.sub = t('veh.busyBy', { name: mate });
      else if (ia.carry) { if (V.kind === 'cart' && V.load.length < 2) k.push(['RMB', t('veh.k.putCart')]); }
      else k.push(['E', V.kind === 'forklift' ? t('veh.k.enter') : t('veh.k.push')]);
      return true;
    }
    const Pl = this._tPallet(ia);
    if (Pl) {
      const st = this._stackAt(Pl), top = st[st.length - 1];
      P.title = t('veh.pallet'); P.sub = st.length > 1 ? t('veh.palletStack', { n: st.length }) : t('veh.palletHint');
      if (!ia.carry && this.canUnstack(top)) k.push(['E', t('veh.k.unstack')]);
      return !ia.hand.length && !ia.carry;
    }
    return false;
  }
  // ---------- Speichern / Laden ----------
  save() {
    const r = a => a.map(x => +x.toFixed(4));
    return {
      v: Object.values(this.V).map(V => ({ k: V.kind, p: r(V.pos.toArray()), yaw: +V.yaw.toFixed(4), h: +V.h.toFixed(3), lift: V.liftT ? 1 : 0, load: V.load.map(C => C.id) })),
      pal: this.pallets.map(P => ({ id: P.id, truck: P.truck, p: r(P.obj.position.toArray()), q: r(P.obj.quaternion.toArray()), ...(P.del ? { del: 1 } : {}) })),
      drive: this.drive ? this.drive.kind : null,
    };
  }
  load(d) {
    if (!d) return;
    for (const s of d.v || []) {
      const V = this.V[s.k]; if (!V) continue;
      V.pos.fromArray(s.p); V.yaw = s.yaw || 0; V.parked = null; V.h = s.h || 0; V.lift = V.liftT = s.lift ? 1 : 0; this._apply(V, true); this._animate(V, 0);
      for (const id of s.load || []) { const C = this.app.cases.list.get(id); if (C) this.loadCase(V, C); }
    }
    if (Array.isArray(d.pal)) {
      for (const P of this.pallets) this._removePallet(P); this.pallets = [];
      for (const s of d.pal) {
        const p = new THREE.Vector3().fromArray(s.p), q = new THREE.Quaternion().fromArray(s.q), T = s.truck != null ? this.app.stations.trucks[s.truck] : null;
        if (T?.obj && this._phase(s.truck) !== 'dock') { const P = this._makePallet(p, q, s.id); this.app.phys.removeBody(P.body); P.body = null; P.truck = s.truck; T.obj.add(P.obj); P.obj.position.copy(p); P.obj.quaternion.copy(q); }
        else if (T?.obj) { T.obj.updateMatrixWorld(true); const m = new THREE.Matrix4().compose(p, q, new THREE.Vector3(1, 1, 1)).premultiply(T.obj.matrixWorld); m.decompose(p, q, _s); this._makePallet(p.add(new THREE.Vector3(0, .02, 0)), q, s.id); }
        else this._makePallet(p, q, s.id).del = !!s.del;
      }
    }
    // gehobene Lasten wieder an die Gabeln koppeln – erst nach dem nächsten Physik-Schritt (neue Körper sind vorher für Abfragen unsichtbar)
    this._recouple = Object.values(this.V).filter(V => (V.kind === 'jack' && V.lift > 0) || (V.kind === 'forklift' && V.h > .02));
    this._fixExit = d.drive && this.V[d.drive] ? this.V[d.drive] : null;
  }
  clear() {
    if (this.drive) { const P = this.app.player; this.drive = null; P.ride = null; this.app.phys.pCol.setEnabled(true); }
    this.push = null; this._guest = null; if (this.app.player) this.app.player.slow = 1; if (this.app.interact) this.app.interact.view.visible = true;
    for (const V of Object.values(this.V)) {
      if (V.carry) this.uncouple(V);
      for (const C of V.load) { C.obj.parent?.remove(C.obj); C.onCart = false; }
      V.obj.parent?.remove(V.obj); if (V.body) this.app.phys.removeBody(V.body);
    }
    this.V = {};
    for (const P of this.pallets) this._removePallet(P); this.pallets = []; this.nextPal = 1;
    this._fixExit = null; this._recouple = null;
  }
}
