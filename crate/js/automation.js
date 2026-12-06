// Automatisierung (Reiter „auto“, Plan: crate/AUSBAU.md) – Modul (app.use). Jede Maschine nur aktiv, wenn eco.has(id):
//   belt      Förderband spot_belt_0..n: Schacht-Ware fällt einzeln auf den Bandanfang, fährt mit 0,9 m/s, staut sich am Ende; ohne Sortierer → Haufen
//   sorter    am Bandende: scannt (Blitz, Piep), Lagerdrohne bringt die Ware ins Fach mit passendem Etikett (zones.placeInto),
//             Bausätze ohne Etikett in den Montageautomaten, Rest über die Ausschleus-Rutsche auf den Haufen
//   assembler Montageautomat: Bausätze im Trichter (RMB oder Drohne) → nach 12 s (air: 6 s) Waffe → Mod-Roboter / Waffen-Fach / Ausgabe
//   modbot    Roboterarm (p_robot, IK) mit Eingabe-/Ausgabeablage: rüstet Waffen nach offenem Auftrag aus (Mods von der Ablage oder per Drohne aus Fächern)
//   packbot   je Packplatz ein Arm: Drohne holt, was der offenen Kiste fehlt (Fächer, Ausgaben), Arm legt es hinein, räumt ein, schließt den Deckel
//   loader    Verladeband je Tor: versiegelte Kisten fahren vom Packplatz zum Tor und landen auf einem freien bed_*-Platz der Pritsche
//   sw_*      Software am Server (spot_server, E → Laptop): Lkw losschicken, Nachbestellen (alle 20 s), Aufträge annehmen
// Ware in Automaten: items.state 'belt' (Band, Sortierer) / 'auto' (Drohne, Greifer) / 'machine' (Trichter) – ohne Physik; save()/load() hier.
// Fehlt etwas, stockt die Maschine sichtbar: Lampe blinkt orange, Hinweis beim Draufschauen, einmal eine Meldung.
import * as THREE from 'three';
import * as A from './assets.js';
import { kindId, slotKind } from './assets.js';
import { kindOf, WEAPONS, MODS, CRATE_IN, partSets, partsOf, partKey } from './data.js';
import { restQuat } from './stations.js';
import { pack } from './layout.js';

const UP = new THREE.Vector3(0, 1, 0);
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _a = new THREE.Vector3(), _b = new THREE.Vector3();
const BELT_V = .9, GAP = .07, LOADER_V = .55, CASE_GAP = 1.55, CRUISE = 2.85, DRONE_V = 3.4, HOPPER = 12, BELT_W = .7;
const ease = k => k < .5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const yawOf = d => Math.atan2(-d.z, d.x);
// Ersatz-Plätze, solange hall.glb die Marken nicht hat: [x, y, z, Drehung um y]
const SPOTS = {
  spot_belt_0: [-12.6, 0, -1.6, 0], spot_belt_1: [-12.6, 0, -4.6, 0], spot_belt_2: [-10.6, 0, -4.6, 0], spot_belt_3: [-10.6, 0, -5.6, 0],
  spot_sorter: [-10.6, 0, -6.3, Math.PI / 2], spot_assembler: [6.4, 0, 7.6, Math.PI / 2], spot_modbot: [9.75, 0, 10.25, Math.PI], spot_server: [-15.45, 0, 6.75, Math.PI / 2],
};
const MINE = new Set(['belt', 'sorter', 'assembler', 'modbot', 'packbot', 'loader', 'server']);
// Halbe Höhe eines Teils in Ruhelage, Mittelpunkt, Lage aus Mittelpunkt
const hh = it => (kindOf(it.key).rest === 'side' ? it.K.size.z : it.K.size.y) / 2;
const centerOf = (it, out = new THREE.Vector3()) => out.copy(it.K.center).applyQuaternion(it.pose.q).add(it.pose.p);
const poseFrom = (it, c, q, out = new THREE.Vector3()) => out.copy(it.K.center).applyQuaternion(q).negate().add(c);

// ---------- Polylinie (Band, Verladeband, Flugweg) ----------
class Line {
  constructor(pts) { this.pts = pts; this.cum = [0]; for (let i = 1; i < pts.length; i++) this.cum.push(this.cum[i - 1] + pts[i].distanceTo(pts[i - 1])); this.L = this.cum[this.cum.length - 1]; }
  seg(s) { let i = 0; while (i < this.pts.length - 2 && this.cum[i + 1] < s) i++; return i; }
  at(s, out = new THREE.Vector3()) {
    if (this.pts.length < 2) return out.copy(this.pts[0]);
    s = clamp(s, 0, this.L); const i = this.seg(s), l = this.cum[i + 1] - this.cum[i];
    return out.lerpVectors(this.pts[i], this.pts[i + 1], l > 1e-6 ? (s - this.cum[i]) / l : 0);
  }
  dir(s, out = new THREE.Vector3()) { this.at(s - .22, _a); this.at(s + .22, _b); out.subVectors(_b, _a); out.y = 0; if (out.lengthSq() < 1e-8) out.set(1, 0, 0); return out.normalize(); }
  // nächster Punkt (waagerecht): {s, d}
  project(p) {
    let best = { s: 0, d: 1e9 };
    for (let i = 0; i < this.pts.length - 1; i++) {
      const a = this.pts[i], b = this.pts[i + 1], ab = _a.subVectors(b, a).setY(0), l2 = ab.lengthSq(); if (l2 < 1e-8) continue;
      const k = clamp(_b.subVectors(p, a).setY(0).dot(ab) / l2, 0, 1), d = Math.hypot(a.x + ab.x * k - p.x, a.z + ab.z * k - p.z);
      if (d < best.d) best = { s: this.cum[i] + k * Math.sqrt(l2), d };
    }
    return best;
  }
}

// ---------- Roboterarm p_robot (base → arm1 → arm2 → wrist → grip), IK in der Armebene ----------
class Arm {
  constructor(auto, parent, pos, quat) {
    this.auto = auto; this.app = auto.app; this.root = new THREE.Group(); this.root.position.copy(pos); this.root.quaternion.copy(quat); parent.add(this.root);
    this.j = {}; this.steps = []; this.cur = null; this.held = null; this.off = new THREE.Vector3(); this.tcp = new THREE.Vector3(); this.servoT = 0;
    const r = A.tpl('p_robot'); if (r) this._glb(r); else this._fallback();
    this.root.updateMatrixWorld(true); this._setup();
    this.tcp.copy(this.restTcp).applyMatrix4(this.root.matrixWorld); this.solve(this.tcp);
  }
  _glb(r) {
    r.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(r.matrixWorld).invert(), parts = {};
    r.traverse(o => { if (o !== r && o.userData?.part && !parts[o.userData.part]) parts[o.userData.part] = o; });
    const body = A.bodyGroup('p_robot'); if (body) this.root.add(body);
    let pM = new THREE.Matrix4(), pG = this.root;
    for (const n of ['base', 'arm1', 'arm2', 'wrist', 'grip']) {
      const node = parts[n]; if (!node) continue;
      const M = new THREE.Matrix4().multiplyMatrices(inv, node.matrixWorld), g = A.nodeGroup(node, true);
      new THREE.Matrix4().copy(pM).invert().multiply(M).decompose(g.position, g.quaternion, g.scale);
      g.userData.rest = g.quaternion.clone(); pG.add(g); this.j[n] = g; pM = M; pG = g;
    }
    const mk = A.marks(r); this.restTcp = mk.m_tcp ? mk.m_tcp.p.clone() : new THREE.Vector3(.85, 1.385, 0);
    this.boxes = A.colSplit('p_robot').body;
  }
  _fallback() {
    const mat = new THREE.MeshStandardMaterial({ color: 0xe0a020, roughness: .5 }), dark = new THREE.MeshStandardMaterial({ color: 0x33373c, roughness: .6 });
    const box = (g, w, h, d, x, y, z, m = mat) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = true; g.add(o); };
    const P = { base: [0, .45, 0], arm1: [.1, .43, 0], arm2: [0, .85, 0], wrist: [.75, 0, 0], grip: [0, -.145, 0] };
    box(this.root, .7, .45, .7, 0, .225, 0, dark);
    let pG = this.root;
    for (const n of Object.keys(P)) { const g = new THREE.Group(); g.position.fromArray(P[n]); g.userData.rest = g.quaternion.clone(); pG.add(g); this.j[n] = g; pG = g; }
    box(this.j.base, .4, .4, .4, .05, .2, 0); box(this.j.arm1, .16, .85, .16, 0, .425, 0); box(this.j.arm2, .75, .14, .14, .375, 0, 0); box(this.j.wrist, .1, .145, .1, 0, -.07, 0, dark); box(this.j.grip, .14, .2, .06, 0, -.1, 0, dark);
    this.restTcp = new THREE.Vector3(.85, 1.385, 0); this.boxes = [{ c: [0, .25, 0], h: [.35, .25, .35], q: [0, 0, 0, 1] }];
  }
  // Gelenke in Wurzel-Koordinaten (Ruhe) → Ebene, Längen, Ruhewinkel
  _setup() {
    const inv = new THREE.Matrix4().copy(this.root.matrixWorld).invert(), P = {}, Q = {};
    for (const [n, g] of Object.entries(this.j)) { const M = new THREE.Matrix4().multiplyMatrices(inv, g.matrixWorld); P[n] = new THREE.Vector3().setFromMatrixPosition(M); Q[n] = new THREE.Quaternion().setFromRotationMatrix(M); }
    const B = P.base || new THREE.Vector3(), P1 = P.arm1, P2 = P.arm2, P3 = P.wrist, T = this.restTcp;
    const h = new THREE.Vector3().subVectors(T, P1).setY(0); if (h.lengthSq() < 1e-4) h.set(1, 0, 0); h.normalize();
    const n = new THREE.Vector3().crossVectors(h, UP).normalize();
    const pl = v => [v.dot(h), v.y], ang = v => Math.atan2(v[1], v[0]), len = v => Math.hypot(v[0], v[1]);
    const u1 = pl(_v.subVectors(P2, P1)), u2 = pl(_v.subVectors(P3, P2)), u3 = pl(_v.subVectors(T, P3));
    const qb = Q.base || new THREE.Quaternion();
    this.k = { B, h, r1: _v.subVectors(P1, B).dot(h), sy: P1.y, L1: len(u1), L2: len(u2), L3: len(u3), a1: ang(u1), a2: ang(u2), a3: ang(u3),
      n1: n.clone().applyQuaternion(qb.clone().invert()), n2: n.clone().applyQuaternion(Q.arm1.clone().invert()), n3: n.clone().applyQuaternion(Q.arm2.clone().invert()),
      phiH: yawOf(h) };
  }
  // TCP an Zielpunkt (Welt), Greifer senkrecht nach unten
  solve(target) {
    const k = this.k, t = this.root.worldToLocal(_w.copy(target)), rx = t.x - k.B.x, rz = t.z - k.B.z;
    const psi = yawOf(_v.set(rx, 0, rz)) - k.phiH, px = Math.hypot(rx, rz) - k.r1, py = t.y - k.sy;
    const g = -Math.PI / 2, Wx = px - k.L3 * Math.cos(g), Wy = py - k.L3 * Math.sin(g);
    const d = clamp(Math.hypot(Wx, Wy), Math.abs(k.L1 - k.L2) + .01, k.L1 + k.L2 - .002);
    const a = Math.atan2(Wy, Wx), b = Math.acos(clamp((k.L1 * k.L1 + d * d - k.L2 * k.L2) / (2 * k.L1 * d), -1, 1)), t1 = a + b;
    const Ex = k.L1 * Math.cos(t1), Ey = k.L1 * Math.sin(t1), t2 = Math.atan2(Wy - Ey, Wx - Ex);
    const d1 = t1 - k.a1, d2 = t2 - k.a2, d3 = g - k.a3, J = this.j;
    if (J.base) J.base.quaternion.setFromAxisAngle(UP, psi).multiply(J.base.userData.rest);
    J.arm1.quaternion.setFromAxisAngle(k.n1, d1).multiply(J.arm1.userData.rest);
    J.arm2.quaternion.setFromAxisAngle(k.n2, d2 - d1).multiply(J.arm2.userData.rest);
    J.wrist.quaternion.setFromAxisAngle(k.n3, d3 - d2).multiply(J.wrist.userData.rest);
  }
  home() { return this.restTcp.clone().applyMatrix4(this.root.matrixWorld); }
  busy() { return !!this.cur || this.steps.length > 0; }
  run(...steps) { this.steps.push(...steps); }
  stop() { this.steps = []; this.cur = null; }
  grab(it) {
    if (this.app.items.map.get(it.id) !== it || (it.state !== 'auto' && it.state !== 'free')) { this.held = null; return false; }   // Spieler/Personal war schneller
    if (it.state !== 'auto') this.app.items.show(it, it.pose.p, it.pose.q, 'auto');
    this.held = it; centerOf(it, this.off).sub(this.tcp); this.app.audio?.play('click', { vol: this.auto._vol(this.tcp) * .6, pos: this.tcp });
  }
  release() { const it = this.held; this.held = null; return it; }
  update(dt) {
    if (!this.cur && this.steps.length) {
      this.cur = this.steps.shift(); this.cur.t = 0; this.cur.from = this.tcp.clone();
      this.cur.to = typeof this.cur.to === 'function' ? this.cur.to() : (this.cur.to || this.tcp).clone();
      if (this.cur.from.distanceTo(this.cur.to) > .05 && (this.servoT -= 1) < 0) { this.servoT = 1; this.app.audio?.play('servo', { vol: this.auto._vol(this.tcp), pos: this.tcp }); }
    }
    const c = this.cur; if (!c) return false;
    c.t += dt; const k = ease(Math.min(1, c.t / (c.dur || .8)));
    this.tcp.lerpVectors(c.from, c.to, k); if (c.arc) this.tcp.addScaledVector(UP, Math.sin(Math.PI * k) * c.arc);
    this.solve(this.tcp);
    if (this.held) { const it = this.held; this.app.items.move(it, poseFrom(it, _v.addVectors(this.tcp, this.off), it.pose.q, _w)); }
    if (k >= 1) { this.cur = null; this.servoT = 0; c.fn?.(); }
    return true;
  }
}

export class Automation {
  constructor() {
    this.name = 'automation'; this.speed = 1; this.belt = null; this.sorter = null; this.asm = null; this.mb = null; this.pbs = []; this.loaders = []; this.server = null;
    this.flights = []; this.dronePool = []; this.resv = new Map(); this.busyIt = new Set(); this.tpls = {}; this.sw = { reorderT: 8, acceptT: 2, wait: {} }; this.t = 0;
    this.stats = { fed: 0, slot: 0, asm: 0, mbIn: 0, pile: 0, built: 0, modded: 0, packed: 0, sealed: 0, loaded: 0, dispatched: 0, reorders: 0, accepted: 0 };   // Zähler (Tests, Statistik)
  }
  init(app) {
    this.app = app;
    app.hooks.push({ secondary: ia => this._rmb(ia), use: ia => this._use(ia), prompt: (ia, P) => this._prompt(ia, P) });
  }
  has(id) { return !!this.app.eco?.has(id); }
  _vol(p) { const pl = this.app.player?.pos; return pl ? clamp(1 - pl.distanceTo(p) / 16, 0, 1) : .5; }
  _spot(n) {
    const W = this.app.world;
    if (!W.spots[n] && SPOTS[n]) { const v = SPOTS[n]; W.spots[n] = { p: new THREE.Vector3(v[0], v[1], v[2]), q: new THREE.Quaternion().setFromAxisAngle(UP, v[3]), ud: { fallback: 1 } }; }
    return W.spots[n] || null;
  }
  _spotList(prefix) {
    const W = this.app.world, out = [];
    for (let i = 0; i < 40; i++) { const s = W.spots[prefix + i]; if (!s) break; out.push(s); }
    return out;
  }

  // ================= Aufstellen =================
  refresh() {
    const want = { belt: this.has('belt'), sorter: this.has('sorter'), assembler: this.has('assembler'), modbot: this.has('modbot'), packbot: this.has('packbot'), loader: this.has('loader'),
      server: ['sw_dispatch', 'sw_reorder', 'sw_accept'].some(u => this.has(u)) };
    // Sortierer zuerst (Bandverlauf hängt daran)
    if (want.sorter && !this.sorter) this._buildSorter(); else if (!want.sorter && this.sorter) { this._unplace(this.sorter.st); this.app.scene.remove(this.sorter.flash); this.sorter = null; }
    const beltKey = want.belt ? (this.sorter ? 'S' : 'E') : null;
    if (this.belt && this.belt.key !== beltKey) this._destroyBelt();
    if (beltKey && !this.belt) this._buildBelt(beltKey);
    if (!beltKey && this._keepBelt) { const K = this._keepBelt; this._keepBelt = null; for (const it of [...K.items.map(b => b.it), ...K.falls.map(f => f.it)]) this.app.items.free(it, it.pose.p.clone(), it.pose.q.clone()); }
    if (want.assembler && !this.asm) this._buildAsm(); else if (!want.assembler && this.asm) { this._unplace(this.asm.st); this.asm = null; }
    if (want.modbot && !this.mb) this._buildModbot(); else if (!want.modbot && this.mb) { this._destroyGroup(this.mb.st); this.mb = null; }
    const packs = want.packbot ? this.app.stations.packs : [];
    for (const pb of this.pbs.filter(p => !packs.includes(p.pack))) this._destroyGroup(pb.st);
    this.pbs = this.pbs.filter(p => packs.includes(p.pack));
    packs.forEach((st, i) => { if (!this.pbs.find(p => p.pack === st)) this.pbs.push(this._buildPackbot(st, i)); });
    const defs = want.loader ? this._loaderDefs() : [], same = L => defs.some(d => d.i === L.i && d.pack === L.pack);
    for (const L of this.loaders.filter(L => !same(L))) this._destroyLoader(L);
    this.loaders = this.loaders.filter(same);
    for (const d of defs) if (!this.loaders.find(L => L.i === d.i)) { const L = this._buildLoader(d); if (L) this.loaders.push(L); }
    if (want.server && !this.server) this._buildServer(); else if (!want.server && this.server) { this._unplace(this.server.st); this.server = null; }
  }
  // GLB-Möbel über world.place (Teile, Marken, col), Ersatzplatz falls die Hallen-Marke fehlt
  _place(type, name, spot) { if (!this._spot(spot)) return null; const st = this.app.world.place(type, name, spot); if (st) st.auto = true; return st; }
  _unplace(st) {
    if (!st) return; const W = this.app.world;
    this.app.scene.remove(st.obj); this.app.phys.removeColliders(st.cols);
    W.stations = W.stations.filter(s => s !== st); if (W.byType[st.type]) W.byType[st.type] = W.byType[st.type].filter(s => s !== st);
  }
  _destroyGroup(st) { if (!st) return; st.obj.parent?.remove(st.obj); this.app.phys.removeColliders(st.cols); }
  // Status-Lampe (eigenes Material je Maschine) auf einem Pfosten der Länge pole (Standard: bis zum Boden)
  _lamp(parent, x, y, z, pole = y, r = .05) {
    const m = new THREE.Mesh(new THREE.SphereGeometry(r, 12, 8), new THREE.MeshStandardMaterial({ color: 0x222222, emissive: 0x000000, roughness: .3 }));
    m.position.set(x, y, z); parent.add(m);
    const L = Math.max(.05, pole - r), post = new THREE.Mesh(new THREE.CylinderGeometry(.018, .022, L, 8), new THREE.MeshStandardMaterial({ color: 0x2a2d31, roughness: .6, metalness: .4 })); post.position.set(0, -r - L / 2, 0); post.castShadow = true; m.add(post);
    if (pole >= y - .01) { const foot = new THREE.Mesh(new THREE.CylinderGeometry(.09, .1, .03, 12), post.material); foot.position.set(0, -y + .015, 0); m.add(foot); }
    return m;
  }
  _setLamp(m, state) {
    if (!m) return; m.userData.st = state; const mat = m.material, blink = Math.sin(this.app.time * 9) > 0;
    const c = state === 'warn' ? (blink ? 0xff8a10 : 0x301500) : state === 'run' ? 0x2bd65a : 0x0a0a0a;
    if (mat.userData.c !== c) { mat.userData.c = c; mat.emissive.setHex(c); mat.color.setHex(state === 'idle' ? 0x2a2a2a : c); mat.emissiveIntensity = state === 'idle' ? 0 : 2.4; }
  }
  _warn(M, key, vars) {
    const txt = key ? this.app.t(key, vars) : null, now = this.app.time;
    if (txt && txt !== M.warn && now - (M.toastAt ?? -99) > 25) {
      if (now - (this.toastAt ?? -99) < 6) return;   // ein anderer Automat hat gerade gemeldet: später noch einmal (vorher stapelten sich 4–5 Meldungen über Laptop/HUD); Lampe zeigt es sofort
      M.toastAt = this.toastAt = now; this.app.ui?.toast(txt, 'bad'); this.app.audio?.play('alarm', { vol: .5 });
    }
    M.warn = txt;
  }

  // ---------- Bandstücke (InstancedMesh je Material) + col ----------
  _pieceTpl(name) {
    if (this.tpls[name]) return this.tpls[name];
    const r = A.tpl(name), parts = []; let boxes, len, inX;
    if (r) {
      r.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(r.matrixWorld).invert();
      for (const m of A.bodyGroup(name).children) parts.push({ geometry: m.geometry, material: m.material });
      for (const node of Object.values(A.partNodes(name))) { const M = new THREE.Matrix4().multiplyMatrices(inv, node.matrixWorld); for (const m of A.nodeGroup(node).children) parts.push({ geometry: m.geometry.clone().applyMatrix4(M), material: m.material }); }
      boxes = A.colBoxes(r); len = +(r.userData.len || 1); const mk = A.marks(r); inX = mk.m_in ? mk.m_in.p.x : -len / 2;
    } else {
      len = name === 'p_belt_end' ? .3 : 1; inX = -len / 2;
      const frame = new THREE.MeshStandardMaterial({ color: 0x3d4248, roughness: .6, metalness: .3 }), band = new THREE.MeshStandardMaterial({ color: 0x18191b, roughness: .9 });
      parts.push({ geometry: new THREE.BoxGeometry(len, .1, .7).translate(0, .73, 0), material: frame }, { geometry: new THREE.BoxGeometry(len, .02, .6).translate(0, .79, 0), material: band },
        { geometry: new THREE.BoxGeometry(.06, .68, .6).translate(0, .34, 0), material: frame });
      boxes = [{ c: [0, .4, 0], h: [len / 2, .4, .35], q: [0, 0, 0, 1] }];
    }
    return (this.tpls[name] = { parts, boxes, len, inX });
  }
  // pts: Weltpunkte auf Bandhöhe; width: Breitenfaktor; caps: {start, end}
  _buildPieces(pts, owner, width = 1, caps = {}) {
    const T = this._pieceTpl('p_belt'), mats = [], cmats = [], W = BELT_W * width, top = pts[0].y;
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i], b = pts[i + 1], dir = _v.subVectors(b, a).setY(0), len = dir.length(); if (len < .05) continue; dir.normalize();
      const s0 = i > 0 ? W / 2 : 0, s1 = len + (i < pts.length - 2 ? W / 2 : 0), n = Math.max(1, Math.round((s1 - s0) / T.len)), pl = (s1 - s0) / n;
      const q = new THREE.Quaternion().setFromAxisAngle(UP, yawOf(dir));
      for (let k = 0; k < n; k++) { const c = a.clone().addScaledVector(dir, s0 + (k + .5) * pl); c.y = top - .8; mats.push(new THREE.Matrix4().compose(c, q, new THREE.Vector3(pl / T.len, 1, width))); }
    }
    // Endstück p_belt_end (Auslauf +x): am Ende in Laufrichtung, am Anfang um 180° gedreht
    const capAt = (p, d) => { const E = this._pieceTpl('p_belt_end'), q = new THREE.Quaternion().setFromAxisAngle(UP, yawOf(d)), c = p.clone().addScaledVector(d, -E.inX); c.y = top - .8; cmats.push(new THREE.Matrix4().compose(c, q, new THREE.Vector3(1, 1, width))); };
    if (caps.start) capAt(pts[0], _a.subVectors(pts[0], pts[1]).setY(0).normalize().clone());
    if (caps.end) { const n = pts.length; capAt(pts[n - 1], _a.subVectors(pts[n - 1], pts[n - 2]).setY(0).normalize().clone()); }
    const obj = new THREE.Group(), cols = [];
    const inst = (T2, list) => {
      if (!list.length) return;
      for (const p of T2.parts) { const im = new THREE.InstancedMesh(p.geometry, p.material, list.length); list.forEach((m, i) => im.setMatrixAt(i, m)); im.castShadow = im.receiveShadow = true; im.computeBoundingSphere(); obj.add(im); }
      for (const m of list) cols.push(...this.app.phys.addStatic(T2.boxes, { matrixWorld: m }, owner));
    };
    inst(T, mats); inst(this._pieceTpl('p_belt_end'), cmats);
    this.app.scene.add(obj);
    return { obj, cols };
  }

  // ================= Förderband =================
  _beltPts() {
    let sp = this._spotList('spot_belt_');
    if (sp.length < 2) sp = ['spot_belt_0', 'spot_belt_1', 'spot_belt_2', 'spot_belt_3'].map(n => { delete this.app.world.spots[n]; return this._spot(n); });
    return sp.map(s => { const p = s.p.clone(); if (p.y < .4) p.y += .8; return p; });
  }
  _buildBelt(key) {
    const pts = this._beltPts(), st = { type: 'belt', obj: null, auto: true };
    const vis = this._buildPieces(pts, st, 1, { start: true, end: !this.sorter });
    st.obj = vis.obj; st.cols = vis.cols;
    const path = pts.slice(); let end;
    if (this.sorter) { const W = this.app.world, mi = W.markWorld(this.sorter.st, 'm_in').p.clone(), ms = W.markWorld(this.sorter.st, 'm_scan').p.clone(); mi.y = ms.y = pts[0].y; if (mi.distanceTo(path[path.length - 1]) > .05) path.push(mi); path.push(ms); }
    else { const n = path.length, d = _a.subVectors(path[n - 1], path[n - 2]).setY(0).normalize(); path.push(path[n - 1].clone().addScaledVector(d, .2)); }
    const line = new Line(path); end = line.L;
    const mouth = this.app.stations.chute ? this.app.world.markWorld(this.app.stations.chute, 'm_drop').p : path[0];
    const old = this.belt || this._keepBelt; this._keepBelt = null;
    this.belt = { key, st, line, end, dropS: clamp(line.project(mouth).s, .3, end - .5), items: old?.items || [], falls: old?.falls || [], feedT: 0, humT: 0, moving: false, warn: null };
    for (const b of this.belt.items) { b.s = Math.min(b.s, end); this._beltWrite(b); }
  }
  _destroyBelt() { if (!this.belt) return; this.app.scene.remove(this.belt.st.obj); this.app.phys.removeColliders(this.belt.st.cols); this.belt.st.cols = []; const keep = this.belt; this.belt = null; this._keepBelt = keep; }
  _beltWrite(b) {
    const B = this.belt, p = B.line.at(b.s, _v), d = B.line.dir(b.s, _w), q = restQuat(b.it.key, yawOf(d), _q);
    this.app.items.move(b.it, poseFrom(b.it, p.addScaledVector(UP, hh(b.it) + .004), q, _a), q);
  }
  _beltAdd(it, s) {
    const b = { it, s, len: it.K.size.x };
    const q = restQuat(it.key, 0); if (it.state !== 'belt') this.app.items.show(it, it.pose.p, q, 'belt');
    this.belt.items.push(b); this.belt.items.sort((x, y) => y.s - x.s); this._beltWrite(b); return b;
  }
  _beltStartFree(len) {
    const B = this.belt; if (B.falls.length) return false;
    const last = B.items[B.items.length - 1]; return !last || last.s - last.len / 2 > B.dropS + len / 2 + GAP;
  }
  // von stations._updateChute: mit Band fällt die Ware einzeln auf den Bandanfang (true = Schacht übernommen)
  feedChute(dt) {
    if (!this.belt) return false;
    const S = this.app.stations, B = this.belt; dt *= this.speed;
    if (S.chuteQueue.length && !S.dropping) { S.dropping = true; this.app.fx?.smoke(this.app.world.markWorld(S.chute, 'm_drop').p, .5); }
    B.feedT -= dt;
    if (S.chuteQueue.length && B.feedT <= 0 && !(S.flap < .9)) {   // Klappe erst ganz auf (stations._updateChute), dann Ware
      const d = S.chuteQueue[0], len = A.kind(d.key, d.mods || []).size.x;
      if (this._beltStartFree(len)) {
        S.chuteQueue.shift(); S.lingerT = .6;
        const it = this.app.items.create(d.key, d.mods || []), drop = this.app.world.markWorld(S.chute, 'm_drop');
        // Start ganz unter der Mündung, waagrecht und längs zur Öffnung (wie ohne Band, stations.chuteDropPose) → nichts ragt durch Klappe oder Schachtwand
        const P0 = S.chuteDropPose?.(it, undefined, .25), q0 = P0 ? P0.q : restQuat(it.key, 0);
        const p0 = P0 ? P0.c : drop.p.clone().add(new THREE.Vector3(0, -.25, 0)), s1 = Math.max(B.dropS, len / 2 + .02), p1 = B.line.at(s1).addScaledVector(UP, hh(it) + .004), q1 = restQuat(it.key, yawOf(B.line.dir(s1)));
        this.app.items.show(it, poseFrom(it, p0, q0), q0, 'belt');
        B.falls.push({ it, t: 0, p0, q0, p1, q1, s1 }); B.feedT = .25; this.stats.fed++;
        this.app.audio?.play('rattle', { vol: .35 });
        if (!S.chuteQueue.length) { S.dropping = false; this.app.events?.('delivered'); }
      }
    }
    if (!S.chuteQueue.length) S.dropping = false;
    return true;
  }
  _updateBelt(dt) {
    const B = this.belt; if (!B) return;
    // Fallen aus dem Schacht (Wurfparabel, reine Funktion der Fallzeit)
    for (const f of B.falls) {
      f.t += dt; const k = Math.min(1, f.t / .55);
      const c = _v.lerpVectors(f.p0, f.p1, k); c.y = f.p0.y + (f.p1.y - f.p0.y) * k * k;
      const q = _q.slerpQuaternions(f.q0, f.q1, Math.min(1, k * 1.3));
      this.app.items.move(f.it, poseFrom(f.it, c, q, _a), q);
      if (k >= 1) { f.done = true; this._beltAdd(f.it, f.s1); this.app.audio?.play('put', { vol: this._vol(f.p1) * .7 }); }
    }
    B.falls = B.falls.filter(f => !f.done);
    // Band: vorderstes Teil zuerst, Abstand halten, Stau am Ende
    let moved = false;
    for (let i = 0; i < B.items.length; i++) {
      const b = B.items[i], lim = i === 0 ? B.end : B.items[i - 1].s - (B.items[i - 1].len + b.len) / 2 - GAP;
      const ns = Math.min(b.s + BELT_V * dt, lim);
      if (ns > b.s + 1e-5) { b.s = ns; this._beltWrite(b); moved = true; }
    }
    B.moving = moved;
    const f = B.items[0];
    if (f && f.s >= B.end - 1e-4) {
      if (this.sorter) { if (!this.sorter.cur) { B.items.shift(); this._sorterTake(f.it); } }
      else {
        // Bandende ohne Sortierer: Teil kippt über die Kante auf den Haufen
        B.items.shift(); const d = B.line.dir(B.end, new THREE.Vector3());
        this.app.items.free(f.it, f.it.pose.p.clone().addScaledVector(d, .08), f.it.pose.q.clone(), { lin: { x: d.x * 1.1, y: -.2, z: d.z * 1.1 }, ang: { x: (Math.random() - .5) * 3, y: 0, z: (Math.random() - .5) * 3 } });
        this.app.audio?.play('rattle', { vol: this._vol(f.it.pose.p) * .6 });
      }
    }
    // Brummen in der Nähe
    if (moved && (B.humT -= dt) < 0) { B.humT = 1.3; const v = this._vol(B.line.at(B.line.L / 2, _v)); if (v > .05) this.app.audio?.play('belt', { vol: v, pos: _v }); }
  }

  // ================= Sortierer =================
  _buildSorter() {
    const st = this._place('sorter', 'p_sorter', 'spot_sorter'); if (!st) return;
    const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.app.fx?.tex || null, color: '#7dffb0', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 }));
    flash.scale.setScalar(.5); this.app.scene.add(flash);
    const lamp = this._lamp(st.obj, .55, 1.3, .75);
    this.sorter = { st, cur: null, flash, lamp, warn: null, pileN: 0 };
  }
  _sorterTake(it) { this.sorter.cur = { it, t: 0, phase: 'scan', route: null }; this.app.audio?.play('scan', { vol: this._vol(it.pose.p), pos: it.pose.p }); }
  _updateSorter(dt) {
    const S = this.sorter; if (!S) return;
    const W = this.app.world, gate = S.st.parts.gate, c = S.cur;
    S.flash.material.opacity = Math.max(0, S.flash.material.opacity - dt * 4);
    let gateOpen = 0;
    if (c) {
      c.t += dt;
      if (c.phase === 'scan') {
        const ms = W.markWorld(S.st, 'm_scan').p; S.flash.position.copy(ms).addScaledVector(UP, .45);
        if (c.t < .3) S.flash.material.opacity = .9 * Math.abs(Math.sin(c.t * 30));
        if (c.t >= .45) { c.route = this._routeSorted(c.it); c.phase = c.route.type === 'pile' ? 'side' : 'out'; c.t = 0; c.p0 = centerOf(c.it, new THREE.Vector3()); }
      } else {
        const mk = W.markWorld(S.st, c.phase === 'out' ? 'm_out' : 'm_side'), k = Math.min(1, c.t / .5), q = c.it.pose.q.clone();
        const target = mk.p.clone(); if (c.phase === 'out') target.y = c.p0.y; else target.y = Math.max(mk.p.y, .2) + hh(c.it);
        if (c.phase === 'side') gateOpen = 1;
        this.app.items.move(c.it, poseFrom(c.it, _v.lerpVectors(c.p0, target, k), q, _a), q);
        if (k >= 1) {
          S.cur = null;
          if (c.phase === 'out') this._send(c.it, { p: target }, c.route);
          else { const d = new THREE.Vector3(0, 0, -1).applyQuaternion(S.st.obj.quaternion); this.app.items.free(c.it, c.it.pose.p.clone(), q, { lin: { x: d.x * 1.4, y: .2, z: d.z * 1.4 } }); S.pileN++; this.stats.pile++; }
        }
      }
    }
    if (gate) { gate.userData.k = (gate.userData.k || 0) + ((gateOpen ? 1 : 0) - (gate.userData.k || 0)) * Math.min(1, dt * 10); gate.quaternion.copy(gate.userData.rest).multiply(_q.setFromAxisAngle(UP, gate.userData.k * .9)); }
    this._setLamp(S.lamp, c ? 'run' : this.belt?.items.length ? 'run' : 'idle');
  }
  // Ziel für sortierte Ware: Fach mit Etikett → Montageautomat (Bausatz) → Mod-Roboter → Haufen
  _routeSorted(it) {
    const s = this._labeledSlot(it); if (s) return { type: 'slot', s };
    if ((it.key[0] === 'k' || it.key[0] === 'p') && this.asm && this._asmRoom(it)) { this.asm.inflight++; return { type: 'asm' }; }
    if (it.key[0] === 'w' && this.mb && this._wantMods(it) && this._areaRoom(this._mbIn(), it)) return { type: 'mbIn' };
    const any = this._anySlot(it); if (any) return { type: 'slot', s: any };   // kein Etikett: freies/passendes Fach statt Haufen
    return { type: 'pile' };
  }
  // irgendein Fach ohne fremdes Etikett mit Platz: zuerst eines mit gleicher Ware, dann ein leeres
  _anySlot(it) {
    const Z = this.app.zones; if (!Z?.slots) return null;
    const k = slotKind(it.key, it.mods), cand = [];
    for (const s of Z.slots()) {
      if (s.label && s.label !== k && s.label !== it.key) continue;
      const its = Z.itemsIn(s), same = its.filter(x => slotKind(x.key, x.mods) === k).length;
      if (its.length && !same) continue;                       // nicht in fremde Fächer mischen
      if (!this._slotRoom(s, it)) continue;
      cand.push({ s, score: same ? -same : 1 });
    }
    cand.sort((a, b) => a.score - b.score);
    const s = cand[0]?.s; if (s) this._reserve(s.id, it); return s || null;
  }
  _labeledSlot(it) {
    const Z = this.app.zones; if (!Z?.slots) return null;
    const k = slotKind(it.key, it.mods), all = Z.slots().filter(s => s.label === k || s.label === it.key);
    all.sort((a, b) => (b.label === k) - (a.label === k));
    for (const s of all) if (this._slotRoom(s, it)) { this._reserve(s.id, it); return s; }
    return null;
  }
  // belegt: von einem Automaten unterwegs ODER vom Personal reserviert
  _busy(it) { return this.busyIt.has(it.id) || !!this.app.staff?.res?.has('i' + it.id); }
  _slotRoom(s, it) { const keys = this.app.zones.itemsIn(s).filter(x => !this.busyIt.has(x.id)).map(x => x.key).concat(this.resv.get(s.id) || [], it.key); return pack(keys, s.area).top <= s.area.h + .02; }
  _reserve(id, it) { const l = this.resv.get(id) || []; l.push(it.key); this.resv.set(id, l); }
  _unreserve(id, it) { const l = this.resv.get(id); if (!l) return; const i = l.indexOf(it.key); if (i >= 0) l.splice(i, 1); }
  // Ware per Drohne an ihr Ziel (route: slot | asm | mbIn | out | pile)
  _send(it, from, route) {
    if (this.stats[route.type] != null) this.stats[route.type]++;
    if (route.type === 'slot') {
      const s = route.s, to = { p: s.p.clone().addScaledVector(UP, .12 + hh(it)), front: s.front, depth: s.area.d };
      this._fly(it, from, to, () => {
        this._unreserve(s.id, it); const Z = this.app.zones;
        if (!Z.placeInto(s.id, it)) return this._toPile(it, { p: centerOf(it, new THREE.Vector3()), front: s.front, depth: s.area.d });
        this.app.audio?.play('put', { vol: this._vol(s.p) });
        // Fach ohne Etikett belegt → automatisch beschriften: Fachschild und Regal-Stirnschild zeigen sofort das Warenbild (Leon 06.12.2026)
        if (!Z.slot(s.id)?.label) Z.labelSlot(s.id, slotKind(it.key, it.mods));
      });
    } else if (route.type === 'asm') {
      const m = this.app.world.markWorld(this.asm.st, 'm_in').p.clone().addScaledVector(UP, .3 + hh(it));
      this._fly(it, from, { p: m }, () => { this.asm.inflight = Math.max(0, this.asm.inflight - 1); this.app.items.stash(it, 'machine'); this.asm.queue.push(it); this.app.audio?.play('rattle', { vol: this._vol(m) * .5 }); });
    } else if (route.type === 'mbIn') {
      const a = this._mbIn(); this._fly(it, from, { p: a.p.clone().addScaledVector(UP, .3 + hh(it)) }, () => this._areaPut(a, it)).mbIn = true;
    } else this._toPile(it, from);
  }
  _toPile(it, from) {
    const p = this._pilePoint();
    this._fly(it, from, { p: p.clone().addScaledVector(UP, 1) }, () => this.app.items.free(it, it.pose.p.clone(), it.pose.q.clone(), { lin: { x: (Math.random() - .5), y: 0, z: (Math.random() - .5) } }));
  }
  _pilePoint() {
    if (this.sorter) { const m = this.app.world.markWorld(this.sorter.st, 'm_side').p.clone(), d = new THREE.Vector3(0, 0, -1).applyQuaternion(this.sorter.st.obj.quaternion); return m.addScaledVector(d, .6).setY(0); }
    return (this.app.world.spots.spot_pad?.p || new THREE.Vector3()).clone();
  }

  // ================= Lagerdrohne =================
  _droneMesh() {
    if (this.dronePool.length) { const d = this.dronePool.pop(); d.visible = true; this.app.scene.add(d); return d; }
    const g = new THREE.Group(), y = new THREE.MeshStandardMaterial({ color: 0xf0b21c, roughness: .45, metalness: .2 }), k = new THREE.MeshStandardMaterial({ color: 0x24272b, roughness: .6, metalness: .3 });
    const prop = new THREE.MeshStandardMaterial({ color: 0x15171a, roughness: .5, transparent: true, opacity: .75 });
    const add = (geo, m, x, yy, z, ry = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, yy, z); o.rotation.y = ry; o.castShadow = true; g.add(o); return o; };
    add(new THREE.BoxGeometry(.3, .09, .3), y, 0, 0, 0); add(new THREE.BoxGeometry(.18, .05, .18), k, 0, .07, 0);
    add(new THREE.BoxGeometry(.72, .03, .045), k, 0, .02, 0, Math.PI / 4); add(new THREE.BoxGeometry(.72, .03, .045), k, 0, .02, 0, -Math.PI / 4);
    g.userData.props = [];
    for (const [x, z] of [[.25, .25], [-.25, .25], [.25, -.25], [-.25, -.25]]) { add(new THREE.CylinderGeometry(.035, .035, .06, 10), k, x, .05, z); g.userData.props.push(add(new THREE.BoxGeometry(.28, .008, .035), prop, x, .085, z)); }
    const led = add(new THREE.BoxGeometry(.05, .02, .02), new THREE.MeshStandardMaterial({ color: 0x40ff70, emissive: 0x40ff70, emissiveIntensity: 2 }), 0, 0, .155);
    void led;
    const cable = add(new THREE.CylinderGeometry(.006, .006, 1, 5).translate(0, -.5, 0), k, 0, -.045, 0); g.userData.cable = cable;
    const hook = add(new THREE.BoxGeometry(.12, .03, .05), k, 0, -.3, 0); g.userData.hook = hook;
    this.app.scene.add(g); return g;
  }
  _dronePlace(g, top, itemTop, t) {
    g.position.copy(top); for (const [i, p] of g.userData.props.entries()) p.rotation.y = t * 70 + i;
    const L = Math.max(.02, top.y - .045 - itemTop); g.userData.cable.scale.y = L; g.userData.hook.position.y = -.045 - L;
  }
  // Flugweg: aus dem Fach nach vorn, hoch auf Reisehöhe, rüber, runter (vor dem Zielfach), hinein
  _path(from, to) {
    const pts = [from.p.clone()], up = p => p.clone().setY(Math.max(CRUISE, p.y));
    if (from.front) pts.push(from.p.clone().addScaledVector(from.front, from.depth / 2 + .45));
    pts.push(up(pts[pts.length - 1]));
    if (to.front) { const F = to.p.clone().addScaledVector(to.front, to.depth / 2 + .45); pts.push(up(F), F, to.p.clone()); }
    else pts.push(up(to.p), to.p.clone());
    return new Line(pts.filter((p, i, a) => i === 0 || p.distanceToSquared(a[i - 1]) > 1e-6));
  }
  // it fliegt von from {p (Mittelpunkt), front?, depth?} nach to; onArrive(job); hold = Drohne wartet bis release(job)
  _fly(it, from, to, onArrive, hold = false) {
    const line = this._path(from, to), q0 = it.pose.q.clone();
    if (it.state !== 'auto') this.app.items.show(it, it.pose.p, q0, 'auto');
    this.busyIt.add(it.id);
    const job = { n: this.flightN = (this.flightN || 0) + 1, it, line, T: line.L / DRONE_V + .9, t: 0, onArrive, hold, from, to, q1: q0, drone: this._droneMesh(), leave: -1, holdS: !!from.front, holdE: !!to.front };
    this.flights.push(job); this.app.audio?.play('drone', { vol: this._vol(from.p), pos: from.p });
    return job;
  }
  release(job) { if (job && job.leave < 0) { job.leave = 0; job.it = null; } }
  _updateFlights(dt) {
    for (const j of this.flights) {
      const g = j.drone;
      if (j.leave >= 0) {
        j.leave += dt; g.position.y += dt * 1.6; const s = Math.max(.01, 1 - j.leave / .6); g.scale.setScalar(s); g.userData.cable.scale.y = .02; g.userData.hook.position.y = -.07;
        for (const p of g.userData.props) p.rotation.y += dt * 70;
        if (j.leave >= .6) { j.dead = true; g.scale.setScalar(1); this.app.scene.remove(g); this.dronePool.push(g); }
        continue;
      }
      j.t += dt; const k = ease(Math.min(1, j.t / j.T)), s = k * j.line.L, it = j.it;
      const c = j.line.at(s, _v), h2 = hh(it), hang = h2 + .28;
      this.app.items.move(it, poseFrom(it, c, j.q1, _w), j.q1);
      const segI = j.line.seg(s), n = j.line.pts.length;
      const top = j.holdS && segI === 0 && s < j.line.cum[1] ? j.line.pts[1] : j.holdE && segI === n - 2 ? j.line.pts[n - 2] : c;
      _a.copy(top).addScaledVector(UP, hang); _a.y = Math.max(_a.y, c.y + hang);
      g.scale.setScalar(Math.min(1, j.t / .3));
      this._dronePlace(g, _a, c.y + h2, this.t);
      if (k >= 1 && !j.arrived) { j.arrived = true; this.busyIt.delete(it.id); j.onArrive?.(j); if (!j.hold) this.release(j); }
    }
    this.flights = this.flights.filter(j => !j.dead);
  }

  // ---------- Ablagen (Rechteck auf einer Fläche) ----------
  _areaItems(a) {
    const inv = a.q.clone().invert(), out = [];
    for (const it of this.app.items.map.values()) {
      if (it.state !== 'free') continue;
      const c = centerOf(it, _v).sub(a.p).applyQuaternion(inv);
      if (Math.abs(c.x) < a.w / 2 + .06 && Math.abs(c.z) < a.d / 2 + .08 && c.y > -.06 && c.y < a.h + .25) out.push(it);
    }
    return out;
  }
  _areaRoom(a, it) { const keys = this._areaItems(a).map(x => x.key).concat(it.key); return pack(keys, a).top <= a.h + .02; }
  _areaPut(a, it) { this.app.stations.lay(a.q, a.p, a, this._areaItems(a).filter(x => x !== it).concat(it)); this.app.audio?.play('put', { vol: this._vol(a.p) }); }

  // ================= Montageautomat =================
  _buildAsm() {
    const st = this._place('assembler', 'p_assembler', 'spot_assembler'); if (!st) return;
    const beacon = st.parts.beacon; let bmat = null;
    if (beacon) beacon.traverse(o => { if (o.isMesh && o.material?.emissive?.getHex()) { bmat = bmat || o.material.clone(); o.material = bmat; } });
    const lamp = bmat ? null : this._lamp(st.obj, .7, 2.05, .2, .15);
    this.asm = { st, queue: [], inflight: 0, cur: null, hold: null, bmat, lamp, warn: null, stroke: 0, retry: 0 };
  }
  _asmRoom() { const M = this.asm; return this._asmUnits() + (M.cur ? 1 : 0) + (M.hold ? 1 : 0) < HOPPER; }
  // belegte Plätze im Trichter: Bausatz = 1, Einzelteil = 1/Teile der Waffe (ein voller Satz = 1)
  _asmUnits() { const M = this.asm; let u = 0; for (const it of M.queue) u += it.key[0] === 'p' ? 1 / partsOf(it.key.slice(2).split('.')[0]).length : 1; return u + M.inflight; }
  _asmOut() {
    const M = this.asm, W = this.app.world;
    const m = W.markWorld(M.st, 'm_out'); return { p: m.p.clone(), q: M.st.obj.quaternion.clone(), w: .95, d: .42, h: .4 };
  }
  // Waffen dieser Art, die der Montageautomat schon in Arbeit hat (Warteschlange, im Bau, Bausätze/Teile im Flug) – auch für den Monteur (staff.js)
  asmPending(wid) {
    const M = this.asm; if (!M) return 0;
    const kk = 'k:' + wid, wk = 'w:' + wid;
    return [...M.queue, M.cur?.it, M.hold].filter(x => x && (x.key === kk || x.key === wk)).length + this.flights.filter(j => j.it?.key === kk).length
      + partSets(M.queue).filter(x => x.wid === wid).length + (M.cur?.set && M.cur.wid === wid ? 1 : 0) + Math.floor(this.flights.filter(j => j.it?.key?.startsWith('p:' + wid + '.')).length / partsOf(wid).length);
  }
  // Montageautomat holt Bausätze aus dem Regal (Drohne), wenn offene Aufträge die Waffe brauchen und keine passende Waffe da ist
  _asmPull(dt) {
    const M = this.asm; if (!M || !this.sorter || (M.pullT = (M.pullT || 0) - dt) > 0) return; M.pullT = 2;
    if (!this._asmRoom()) return;
    const N = this._needMap(), want = {};
    for (const e of Object.values(N.need)) if (e.line.key[0] === 'w') want[e.line.key] = (want[e.line.key] || 0) + e.n;
    const Z = this.app.zones; if (!Z?.findFor) return;
    for (const [wk, n] of Object.entries(want)) {
      const kk = 'k:' + wk.slice(2);
      let have = 0; for (const [k, c] of Object.entries(N.have)) if (k === wk || k.startsWith(wk + '|')) have += c;
      const wid = wk.slice(2);
      const pend = this.asmPending(wid);
      if (have + pend >= n) continue;
      // vollständiger Satz Einzelteile in einem Fach → alle Teile per Drohne
      for (const sid of Z.findFor(partKey(wid, partsOf(wid)[0]), [])) {
        const sl = Z.slot(sid), set = sl && partSets(Z.itemsIn(sl).filter(x => !this._busy(x))).find(x => x.wid === wid); if (!set) continue;
        for (const it of set.items) { M.inflight++; const from = { p: centerOf(it, new THREE.Vector3()), front: sl.front, depth: sl.area.d }; this.app.items.show(it, it.pose.p, it.pose.q, 'auto'); this._send(it, from, { type: 'asm' }); }
        return;
      }
      for (const sid of Z.findFor(kk, [])) {
        const sl = Z.slot(sid), kit = sl && Z.itemsIn(sl).find(x => x.key === kk && !this._busy(x)); if (!kit) continue;
        M.inflight++; const from = { p: centerOf(kit, new THREE.Vector3()), front: sl.front, depth: sl.area.d };
        this.app.items.show(kit, kit.pose.p, kit.pose.q, 'auto'); this._send(kit, from, { type: 'asm' }); return;
      }
    }
  }
  _updateAsm(dt) {
    const M = this.asm; if (!M) return;
    this._asmPull(dt);
    if (!M.cur && !M.hold && M.queue.length) {
      const ki = M.queue.findIndex(x => x.key[0] === 'k');
      if (ki >= 0) M.cur = { it: M.queue.splice(ki, 1)[0], t: 0 };
      else { const set = partSets(M.queue)[0]; if (set) { M.queue = M.queue.filter(x => !set.items.includes(x)); M.cur = { it: set.items[0], set: set.items, wid: set.wid, t: 0 }; } }
    }
    const dur = this.has('air') ? 6 : 12;
    if (M.cur) {
      M.cur.t += dt;
      const ph = (M.cur.t % 1.5) / 1.5, st = Math.floor(M.cur.t / 1.5);
      if (ph > .18 && st !== M.stroke) { M.stroke = st; this.app.audio?.play('press', { vol: this._vol(M.st.obj.position), pos: M.st.obj.position }); }
      const press = M.st.parts.press; if (press) press.position.copy(press.userData.restP).addScaledVector(UP, -.2 * Math.max(0, Math.sin(Math.min(1, ph / .4) * Math.PI)));
      if (M.cur.t >= dur) {
        const kit = M.cur.it, wid = M.cur.wid || kindOf(kit.key).id; for (const x of M.cur.set || [kit]) this.app.items.remove(x); M.cur = null; M.stroke = -1;
        const w = this.app.items.create('w:' + wid); this.app.items.stash(w, 'machine'); M.hold = w;
        if (kit.key.startsWith('k:')) this.app.eco.earn(kindOf('e:' + kindOf(kit.key).tray).deposit || 0, 'deposit');   // Automat gibt das leere Tablett selbst zurück (Pfand)
        this.app.eco.noteBuilt(); this.stats.built++; this.app.audio?.play('done', { vol: this._vol(M.st.obj.position) }); this.app.events?.('built', { wid, auto: true });
      }
    }
    if (M.hold && (M.retry -= dt) <= 0) {
      M.retry = .5; const w = M.hold, out = this._asmOut(), from = { p: out.p.clone().addScaledVector(UP, hh(w) + .03) };
      let route = null;
      if (this.mb && this._wantMods(w) && this._areaRoom(this._mbIn(), w)) route = { type: 'mbIn' };
      else if (this.belt && this.sorter) { const s = this._labeledSlot(w) || (!this._areaRoom(out, w) && this._anySlot(w)); if (s) route = { type: 'slot', s }; }   // Ausgabe voll → ins Regal
      if (route) { M.hold = null; const q = restQuat(w.key, yawOf(new THREE.Vector3(1, 0, 0).applyQuaternion(out.q))); this.app.items.show(w, poseFrom(w, from.p, q), q, 'auto'); this._send(w, from, route); this._warn(M, null); }
      else if (this._areaRoom(out, w)) { M.hold = null; this._areaPut(out, w); this._warn(M, null); }
      else this._warn(M, 'auto.w.outFull');
    }
    if (!M.hold && M.warn) this._warn(M, null);
    const state = M.warn ? 'warn' : M.cur ? 'run' : 'idle';
    if (M.bmat) { const on = state === 'run' || (state === 'warn' && Math.sin(this.app.time * 9) > 0); M.bmat.emissiveIntensity = on ? 3 : 0; }
    if (M.st.parts.beacon && state !== 'idle') M.st.parts.beacon.quaternion.copy(M.st.parts.beacon.userData.rest).multiply(_q.setFromAxisAngle(UP, this.app.time * 7));
    this._setLamp(M.lamp, state);
  }

  // ================= Mod-Roboter =================
  _buildModbot() {
    const sp = this._spot('spot_modbot'); if (!sp) return;
    const obj = new THREE.Group(); obj.quaternion.copy(sp.q); obj.position.copy(sp.p).add(new THREE.Vector3(0, 0, .42).applyQuaternion(sp.q)); this.app.scene.add(obj); obj.updateMatrixWorld(true);
    const st = { type: 'modbot', obj, auto: true, cols: [] };
    const steel = A.flatMat('auto_tray', 0x8a9098, .5, .4), lip = new THREE.MeshStandardMaterial({ color: 0x3a3f44, roughness: .6 });
    const tray = (x, z, color, label) => {
      const g = new THREE.Group(); g.position.set(x, 0, z); obj.add(g);
      const add = (geo, m, px, py, pz) => { const o = new THREE.Mesh(geo, m); o.position.set(px, py, pz); o.castShadow = o.receiveShadow = true; g.add(o); };
      const top = new THREE.MeshStandardMaterial({ color: 0x9aa0a6, roughness: .5, metalness: .4 });
      add(new THREE.BoxGeometry(1, .05, .6), top, 0, .775, 0);
      for (const [lx, lz] of [[-.45, -.25], [.45, -.25], [-.45, .25], [.45, .25]]) add(new THREE.BoxGeometry(.05, .75, .05), lip, lx, .375, lz);
      add(new THREE.BoxGeometry(1, .04, .02), new THREE.MeshStandardMaterial({ color, roughness: .5 }), 0, .82, .3);
      add(new THREE.BoxGeometry(1, .06, .02), lip, 0, .83, -.3); add(new THREE.BoxGeometry(.02, .06, .6), lip, -.5, .83, 0); add(new THREE.BoxGeometry(.02, .06, .6), lip, .5, .83, 0);
      const cv = document.createElement('canvas'); cv.width = 128; cv.height = 48; const c = cv.getContext('2d'); c.fillStyle = '#' + color.toString(16).padStart(6, '0'); c.fillRect(0, 0, 128, 48); c.fillStyle = '#111'; c.font = 'bold 34px sans-serif'; c.textAlign = 'center'; c.fillText(label, 64, 36);
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
      const lab = new THREE.Mesh(new THREE.PlaneGeometry(.22, .08), new THREE.MeshStandardMaterial({ map: tex, roughness: .7 })); lab.position.set(0, .7, .306); g.add(lab);
      st.cols.push(...this.app.phys.addStatic([{ c: [x, .775, z], h: [.5, .025, .3], q: [0, 0, 0, 1] }, { c: [x, .38, z], h: [.48, .38, .28], q: [0, 0, 0, 1] }], obj, st));
    };
    void steel;
    tray(-.85, .25, 0x3fbf5f, 'IN'); tray(.85, .25, 0xff8c1a, 'OUT');
    const arm = new Arm(this, obj, new THREE.Vector3(0, 0, -.42), new THREE.Quaternion());
    st.cols.push(...this.app.phys.addStatic(arm.boxes, (arm.root.updateMatrixWorld(true), arm.root), st));
    const lamp = this._lamp(obj, -.62, 1.05, -.62);
    this.mb = { st, arm, lamp, job: null, warn: null, info: null, scanT: 0 };
  }
  _mbArea(x) { const o = this.mb.st.obj; o.updateMatrixWorld(true); return { p: new THREE.Vector3(x, .8, .25).applyMatrix4(o.matrixWorld), q: o.quaternion.clone(), w: .92, d: .52, h: .38 }; }
  _mbIn() { return this._mbArea(-.85); }
  _mbOutA() { return this._mbArea(.85); }
  _mbH() { return new THREE.Vector3(0, 1.5, .2).applyMatrix4(this.mb.st.obj.matrixWorld); }
  // offene Aufträge: Bedarf je Warenart (kindId) minus vorhandene fertige Teile
  _needMap() {
    const need = {}, inCase = new Set();
    for (const C of this.app.cases.all()) if (!C.sealed && C.state === 'world') for (const it of this.app.cases.itemsIn(C)) inCase.add(it.id);
    for (const c of this.app.eco.contracts()) {
      if (c.status !== 'open') continue;
      const C = this.app.cases.ofContract(c.id), rem = this.app.eco.remaining(c.id, C ? this.app.cases.itemsIn(C).map(i => ({ key: i.key, mods: i.mods })) : []);
      for (const l of rem) { const k = kindId(l.key, l.mods); need[k] = (need[k] || { line: l, n: 0 }); need[k].n += l.qty; }
    }
    const have = {};
    for (const it of this.app.items.map.values()) if (!inCase.has(it.id) && it.state !== 'gone' && it.state !== 'hand') { const k = kindId(it.key, it.mods); have[k] = (have[k] || 0) + 1; }
    return { need, have };
  }
  // fehlende Mods für eine Waffe laut offenem Auftrag (oder null)
  _needsMods(w, N = this._needMap(), extra = 0) {
    if (w.key[0] !== 'w') return null;
    for (const [k, e] of Object.entries(N.need)) {
      const l = e.line; if (l.key !== w.key || !l.mods.length || !w.mods.every(m => l.mods.includes(m)) || w.mods.length >= l.mods.length) continue;
      if ((N.have[k] || 0) + extra >= e.n) continue;
      return l.mods.filter(m => !w.mods.includes(m));
    }
    return null;
  }
  // Weiterleiten an den Mod-Roboter nur, solange nicht schon genug Waffen dieser Art dort liegen oder hinfliegen
  _wantMods(w) {
    if (!this.mb || w.key[0] !== 'w') return null;
    const n = this._areaItems(this._mbIn()).filter(x => x.key === w.key && !x.mods.length).length + this.flights.filter(j => j.mbIn && j.it?.key === w.key).length;
    return this._needsMods(w, this._needMap(), n);
  }
  _modSource(mid) {
    const key = 'm:' + mid;
    const t = this._areaItems(this._mbIn()).find(x => x.key === key && !this._busy(x)); if (t) return { type: 'tray', it: t };
    const Z = this.app.zones; if (!Z?.findFor) return null;
    for (const id of Z.findFor(key, [])) { const s = Z.slot(id), it = Z.itemsIn(s).find(x => x.key === key && !x.mods.length && !this._busy(x)); if (it) return { type: 'slot', it, s }; }
    return null;
  }
  _mountPoint(w, mid) {
    const mk = w.K.marks?.['m_' + MODS[mid].slot]; const c = mk ? mk.p.clone().applyQuaternion(w.pose.q).add(w.pose.p) : centerOf(w, new THREE.Vector3());
    c.y = Math.max(c.y, w.pose.p.y) + .05; return c;
  }
  _updateModbot(dt) {
    const M = this.mb; if (!M) return;
    M.arm.update(dt);
    const J = M.job;
    if (J && J.w.state !== 'free' && !J.carrying) { this._mbAbort(); return; }
    if (!J && (M.scanT -= dt) <= 0) {
      M.scanT = .6; M.info = null; let miss = null;
      const N = this._needMap();
      for (const w of this._areaItems(this._mbIn())) {
        if (w.key[0] !== 'w' || this._busy(w)) continue;
        const plan = this._needsMods(w, N); if (!plan) { M.info = 'auto.mbNoJob'; continue; }
        const lack = plan.find(mid => !this._modSource(mid)); if (lack) { miss = lack; continue; }
        M.job = { w, mods: plan.slice() }; this.busyIt.add(w.id); this._warn(M, null); this._mbNext(); return;
      }
      this._warn(M, miss ? 'auto.w.mod' : null, miss ? { name: this.app.t('mod.' + miss) } : undefined);
    }
    if (J?.waitMod && (M.scanT -= dt) <= 0) { M.scanT = .6; this._mbNext(); }
    if (J?.waitOut && (M.scanT -= dt) <= 0) { M.scanT = .6; this._mbFinish(); }
    this._setLamp(M.lamp, M.warn ? 'warn' : M.job ? 'run' : 'idle');
  }
  _mbNext() {
    const M = this.mb, J = M.job; if (!J) return;
    if (J.w.state !== 'free') return this._mbAbort();
    if (!J.mods.length) return this._mbFinish();
    const mid = J.mods[0], src = this._modSource(mid);
    if (!src) { J.waitMod = true; this._warn(M, 'auto.w.mod', { name: this.app.t('mod.' + mid) }); return; }
    J.waitMod = false; this._warn(M, null); J.mods.shift(); this.busyIt.add(src.it.id);
    const arm = M.arm, w = J.w, above = (p, h) => () => p().clone().addScaledVector(UP, h);
    const top = it => () => centerOf(it, new THREE.Vector3()).addScaledVector(UP, hh(it) + .01);
    const attach = () => { const m = arm.release(); if (!m) { this.busyIt.delete(src.it.id); J.mods.unshift(mid); return; } this.busyIt.delete(m.id); this.app.items.remove(m); if (w.state === 'free') { this.app.items.remodel(w, [...w.mods, mid]); this.app.eco.noteModded(); this.stats.modded++; this.app.events?.('modded', { wid: w.key.slice(2), mid, auto: true }); this.app.audio?.play('clack', { vol: this._vol(w.pose.p) }); } };
    const toMount = [{ to: above(() => this._mountPoint(w, mid), .3), dur: .9, arc: .1 }, { to: () => this._mountPoint(w, mid), dur: .5, fn: attach }, { to: above(() => this._mountPoint(w, mid), .3), dur: .4, fn: () => this._mbNext() }];
    if (src.type === 'tray') arm.run({ to: above(top(src.it), .25), dur: .8 }, { to: top(src.it), dur: .4, fn: () => arm.grab(src.it) }, { to: above(top(src.it), .3), dur: .4 }, ...toMount);
    else {
      const H = this._mbH(); arm.run({ to: H.clone().addScaledVector(UP, .45), dur: .9 });
      const fromS = { p: centerOf(src.it, new THREE.Vector3()), front: src.s.front, depth: src.s.area.d };
      J.flight = this._fly(src.it, fromS, { p: H }, job => arm.run({ to: () => H.clone().addScaledVector(UP, hh(src.it) + .01), dur: .5, fn: () => { arm.grab(src.it); this.release(job); } }, ...toMount), true);
    }
  }
  _mbFinish() {
    const M = this.mb, J = M.job, arm = M.arm, w = J.w, out = this._mbOutA();
    if (!this._areaRoom(out, w)) { J.waitOut = true; this._warn(M, 'auto.w.outFull'); return; }
    J.waitOut = false; this._warn(M, null);
    const top = () => centerOf(w, new THREE.Vector3()).addScaledVector(UP, hh(w) + .01);
    arm.run({ to: () => top().addScaledVector(UP, .25), dur: .7 }, { to: top, dur: .4, fn: () => { arm.grab(w); J.carrying = true; } }, { to: () => top().addScaledVector(UP, .35), dur: .4 },
      { to: out.p.clone().addScaledVector(UP, .55), dur: 1.1, arc: .15 }, { to: out.p.clone().addScaledVector(UP, .3 + hh(w)), dur: .4, fn: () => { const it = arm.release(); this.busyIt.delete(it.id); this._areaPut(out, it); M.job = null; } },
      { to: () => arm.home(), dur: .8 });
  }
  _mbAbort() {
    const M = this.mb, J = M.job; if (!J) return;
    M.arm.stop(); const h = M.arm.release();
    if (h) { this.busyIt.delete(h.id); this.app.items.free(h, h.pose.p.clone(), h.pose.q.clone()); }
    if (J.flight && J.flight.it) { const it = J.flight.it; this.release(J.flight); this.busyIt.delete(it.id); this.app.items.free(it, it.pose.p.clone(), it.pose.q.clone()); }
    this.busyIt.delete(J.w.id); M.job = null; M.arm.run({ to: () => M.arm.home(), dur: .8 });
  }

  // ================= Packroboter =================
  _buildPackbot(pack, i) {
    const obj = new THREE.Group(); obj.position.copy(pack.obj.position); obj.quaternion.copy(pack.obj.quaternion); this.app.scene.add(obj); obj.updateMatrixWorld(true);
    const st = { type: 'packbot', obj, auto: true, cols: [], idx: i };
    // Standort des Arms: Marke spot_packbot_<n> (Vorschlag A: an der Wand hinter dem Packplatz, Prop pack = zugehöriger Packplatz), sonst neben dem Tisch.
    // Arm, Wartepunkt H und Lampe drehen/rücken gemeinsam um den Packplatz mit.
    const P0 = new THREE.Vector3(1.15, 0, -.1), H0 = new THREE.Vector3(1.25, 1.75, .8), L0 = new THREE.Vector3(1.45, 1.15, -.42);
    const sp = Object.entries(this.app.world.spots).find(([n, s]) => /^spot_packbot_\d+$/.test(n) && s.ud?.pack === pack.spot)?.[1] || this.app.world.spots['spot_packbot_' + (i + 1)];
    let pos = P0, rot = Math.PI / 2, H = H0, L = L0;
    if (sp) {
      const l = obj.worldToLocal(sp.p.clone()).setY(0), a0 = Math.atan2(-P0.z, P0.x), a1 = Math.atan2(-l.z, l.x), d = a1 - a0, dr = l.length() - Math.hypot(P0.x, P0.z);
      const mv = v => v.clone().applyAxisAngle(UP, d).addScaledVector(l.clone().normalize(), dr);
      pos = l; rot += d; H = mv(H0); L = mv(L0);
    }
    const arm = new Arm(this, obj, pos, new THREE.Quaternion().setFromAxisAngle(UP, rot));
    st.cols.push(...this.app.phys.addStatic(arm.boxes, (arm.root.updateMatrixWorld(true), arm.root), st));
    const lamp = this._lamp(obj, L.x, L.y, L.z);
    return { i, pack, st, arm, lamp, job: null, warn: null, t: 0, H: H.clone().applyMatrix4(obj.matrixWorld), side: pos.clone().setY(0).normalize().applyQuaternion(obj.quaternion) };
  }
  _caseAt(i) {
    const st = this.app.stations.packs[i]; if (!st) return null; const m = this.app.world.markWorld(st, 'm_case');
    return this.app.cases.all().find(C => C.state === 'world' && !C.carried && !C.loader && C.obj.position.distanceTo(m.p) < .9) || null;
  }
  // Quelle für eine Auftragszeile: Ausgaben der Automaten, dann Regalfächer
  _source(key, mods) {
    const k = kindId(key, mods), ok = it => kindId(it.key, it.mods) === k && !this._busy(it);
    for (const a of [this.mb && this._mbOutA(), this.asm && this._asmOut()]) if (a) { const it = this._areaItems(a).find(ok); if (it) return { it, from: { p: centerOf(it, new THREE.Vector3()) } }; }
    const Z = this.app.zones; if (!Z?.findFor) return null;
    for (const id of Z.findFor(key, mods)) { const s = Z.slot(id), it = Z.itemsIn(s).find(ok); if (it) return { it, from: { p: centerOf(it, new THREE.Vector3()), front: s.front, depth: s.area.d } }; }
    return null;
  }
  _updatePackbot(P, dt) {
    P.arm.update(dt);
    // schiebt mit, wenn das Verladeband die Kiste vom Packtisch holt
    const sl = this.loaders.find(L => L.pack === P.pack && L.slide)?.slide;
    if (sl && !P.job && !P.arm.busy()) { P.pushing = true; P.arm.tcp.copy(sl.C.obj.position).addScaledVector(P.side, .74).addScaledVector(UP, .38); P.arm.solve(P.arm.tcp); return; }
    if (P.pushing && !sl) { P.pushing = false; P.arm.run({ to: () => P.arm.home(), dur: .9 }); }
    const C = P.job?.C || this._caseAt(P.i);
    if (P.job) {
      if (!this.app.cases.list.has(P.job.C.id) || P.job.C.sealed && P.job.type !== 'seal') this._pbAbort(P);
      this._setLamp(P.lamp, P.warn ? 'warn' : 'run'); return;
    }
    if ((P.t -= dt) > 0) return; P.t = .35;
    if (!C || C.sealed || P.arm.busy()) { this._warn(P, null); this._setLamp(P.lamp, 'idle'); return; }
    const s = this.app.cases.status(C);
    if (s.extra.length) { if (!this.app.cases.ejectExtras(C)) { this._warn(P, 'auto.w.extra'); this._setLamp(P.lamp, 'warn'); } return; }   // Falsches wieder herauslegen
    if (!s.rem.length) return this._pbSeal(P, C);
    let miss = null;
    for (const l of s.rem) {
      const src = this._source(l.key, l.mods || []);
      if (!src) { miss = miss || l; continue; }
      this._warn(P, null); return this._pbFetch(P, C, src);
    }
    this._warn(P, 'auto.w.missing', { name: this._lineName(miss) }); this._setLamp(P.lamp, 'warn');
  }
  _lineName(l) { const k = kindOf(l.key); const base = k.t === 'w' ? WEAPONS[k.id].name : k.t === 'k' ? this.app.t('kit', { name: WEAPONS[k.id].name }) : k.t === 'm' ? this.app.t('mod.' + k.id) : this.app.t('ammo', { name: k.name }); return base + ((l.mods || []).length ? ' + ' + l.mods.map(m => this.app.t('mod.' + m)).join(' + ') : ''); }
  _pbFetch(P, C, src) {
    const it = src.it, arm = P.arm, H = P.H; P.job = { C, it, type: 'fetch' };
    arm.run({ to: H.clone().addScaledVector(UP, .45), dur: .9 });
    const above = () => this.app.cases.inner(C).floor.clone().addScaledVector(UP, .75);
    P.job.flight = this._fly(it, src.from, { p: H }, job => arm.run(
      { to: () => H.clone().addScaledVector(UP, hh(it) + .01), dur: .5, fn: () => { arm.grab(it); this.release(job); P.job.flight = null; } },
      { to: () => H.clone().addScaledVector(UP, .4), dur: .35 }, { to: above, dur: 1.1, arc: .2 },
      { to: () => this.app.cases.inner(C).floor.clone().addScaledVector(UP, .3 + hh(it)), dur: .45, fn: () => {
        const x = arm.release(); this.busyIt.delete(x.id);
        const I = this.app.cases.inner(C); this.app.stations.lay(I.q, I.floor, CRATE_IN, this.app.cases.itemsIn(C).concat(x)); this.app.audio?.play('put', { vol: this._vol(I.floor) }); this.stats.packed++;
        P.job = null; P.t = .1; } },
      { to: above, dur: .4 }), true);
    this.busyIt.add(it.id);
  }
  _pbSeal(P, C) {
    const arm = P.arm; P.job = { C, type: 'seal' };
    const above = () => this.app.cases.inner(C).floor.clone().addScaledVector(UP, .8);
    arm.run({ to: above, dur: .8, fn: () => this.app.cases.tidy(C) }, { to: () => above().addScaledVector(UP, .1), dur: .6 },
      { to: () => arm.home(), dur: .8, fn: () => {
        if (C.sealed || !C.body || C.loader || !this.app.cases.list.has(C.id)) { P.job = null; return; }   // inzwischen versiegelt/weg → nicht wieder öffnen
        const r = this.app.cases.toggle(C); P.job = null;
        if (r.ok && r.sealed) { this.stats.sealed++; this.app.events?.('sealed', { C, auto: true }); this.app.ui?.toast(this.app.t('auto.toast.sealed', { n: String(C.cid).padStart(3, '0') }), 'good'); }
      } });
  }
  _pbAbort(P) {
    const J = P.job; P.arm.stop(); const h = P.arm.release();
    if (h) { this.busyIt.delete(h.id); this.app.items.free(h, h.pose.p.clone(), h.pose.q.clone()); }
    if (J?.flight?.it) { const it = J.flight.it; this.release(J.flight); this.busyIt.delete(it.id); this.app.items.free(it, it.pose.p.clone(), it.pose.q.clone()); }
    if (J?.it) this.busyIt.delete(J.it.id);
    P.job = null; P.arm.run({ to: () => P.arm.home(), dur: .8 });
  }

  // ================= Verladeband =================
  // je Tor (bay 1..3): Marken spot_loader_<bay>_0..n mit ud.pack (welcher Packplatz), sonst Packplatz i ↔ Tor i
  _loaderDefs() {
    const S = this.app.stations, out = [];
    for (let b = 1; b <= 3; b++) {
      const T = S.trucks[b - 1]; if (!T?.obj) continue;
      const sp = this._spotList(`spot_loader_${b}_`), pack = sp.length >= 2 && sp[0].ud?.pack ? S.packs.find(p => p.spot === sp[0].ud.pack) : S.packs[b - 1];
      if (pack) out.push({ i: b - 1, pack, sp: sp.length >= 2 ? sp : [] });
    }
    return out;
  }
  _buildLoader(def) {
    const W = this.app.world, S = this.app.stations, i = def.i, pack = def.pack, T = S.trucks[i]; if (!pack || !T?.obj) return null;
    let pts = def.sp.map(s => s.p.clone());
    const mc = W.markWorld(pack, 'm_case'), top = mc.p.y;
    if (pts.length < 2) {
      const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(pack.obj.quaternion), back = fwd.clone().negate();
      const P0 = mc.p.clone().addScaledVector(fwd, .14), P1 = P0.clone().addScaledVector(back, 1.25);
      const sh = W.spots['spot_shutter_' + (i + 1)]?.p || T.home.p, G = new THREE.Vector3(sh.x, top, sh.z).addScaledVector(back, -.5);
      const corner = P1.clone(); corner.z = G.z;
      pts = [P0, P1, corner, G].filter((p, k, a) => k === 0 || p.distanceTo(a[k - 1]) > .05);
    }
    pts.forEach(p => { if (p.y < .4) p.y = top; });
    const st = { type: 'loader', obj: null, auto: true, idx: i };
    const vis = this._buildPieces(pts, st, 1.55, { end: true }); st.obj = vis.obj; st.cols = vis.cols;
    const n = pts.length, d = _a.subVectors(pts[n - 1], pts[n - 2]).setY(0).normalize(), side = new THREE.Vector3(d.z, 0, -d.x).multiplyScalar(.62);
    const lp = pts[n - 1].clone().add(side).addScaledVector(d, -.3); const lamp = this._lamp(vis.obj, lp.x, top + .3, lp.z);
    return { i, pack, st, line: new Line(pts), cases: [], xfer: null, slide: null, lamp, warn: null, scanT: 0 };
  }
  _destroyLoader(L) {
    this.app.scene.remove(L.st.obj); this.app.phys.removeColliders(L.st.cols);
    for (const e of L.cases) this._dropCase(e.C);
    if (L.xfer) this._dropCase(L.xfer.C);
    if (L.slide) this._dropCase(L.slide.C);
  }
  _dropCase(C) { if (!this.app.cases.list.has(C.id) || C.body) return; C.loader = false; this.app.cases.drop(C, C.obj.position.clone().add(new THREE.Vector3(0, .05, 0)), C.obj.quaternion.clone()); }
  _bedFree(T, L) {
    const S = this.app.stations, on = S.casesOnBed(T), cap = this.app.eco.truckCap();
    if (on.filter(C => C.sealed).length + (L.xfer ? 1 : 0) >= cap) return null;
    T.obj.updateMatrixWorld(true);
    const beds = Object.entries(T.marks || {}).filter(([n]) => n.startsWith('bed_')).sort((a, b) => +a[0].split('_')[1] - +b[0].split('_')[1]).slice(0, Math.max(cap, 2));
    for (const [nm, m] of beds) {
      if (this.app.staff?.res?.has('bed' + T.i + nm)) continue;   // vom Fahrer (Personal) reserviert
      const p = m.p.clone().applyMatrix4(T.obj.matrixWorld);
      if (!this.app.cases.all().some(C => C.state === 'world' && Math.hypot(C.obj.position.x - p.x, C.obj.position.z - p.z) < .6)) return p;
    }
    return null;
  }
  _updateLoader(L, dt) {
    const S = this.app.stations, T = S.trucks[L.i], line = L.line, top = line.pts[0].y;
    // neue versiegelte Kisten auf dem Band übernehmen
    if ((L.scanT -= dt) <= 0) {
      L.scanT = .25;
      for (const C of this.app.cases.all()) {
        if (!C.sealed || C.state !== 'world' || C.carried || C.truck || C.loader || !C.body || this.app.staff?.res?.has('c' + C.id)) continue;
        const pr = line.project(C.obj.position); if (pr.d > .55 || Math.abs(C.obj.position.y - top) > .3) continue;
        const lv = C.body.linvel(); if (Math.hypot(lv.x, lv.y, lv.z) > .4) continue;
        if (L.cases.some(e => Math.abs(e.s - pr.s) < CASE_GAP * .7)) continue;
        this.app.phys.removeBody(C.body); C.body = null; C.loader = true;
        L.cases.push({ C, s: pr.s, q: C.obj.quaternion.clone(), p0: C.obj.position.clone(), k: 0 }); L.cases.sort((a, b) => b.s - a.s);
      }
    }
    // Rollentisch: versiegelte Kiste vom Packplatz auf den Bandanfang (der Packroboter schiebt mit)
    if (!L.slide && (L.scanT <= 0 || L.scanT === .25)) {
      const m = this.app.world.markWorld(L.pack, 'm_case').p, startFree = !L.cases.some(e => e.s < CASE_GAP);
      const C = startFree && this.app.cases.all().find(C => C.sealed && C.state === 'world' && !C.carried && !C.truck && !C.loader && C.body && !this.app.staff?.res?.has('c' + C.id) && C.obj.position.distanceTo(m) < .9);
      if (C && line.project(C.obj.position).d > .55) {
        const lv = C.body.linvel();
        if (Math.hypot(lv.x, lv.y, lv.z) < .3) { this.app.phys.removeBody(C.body); C.body = null; C.loader = true; L.slide = { C, t: 0, p0: C.obj.position.clone(), p1: line.pts[0].clone().setY(top + .02) }; this.app.audio?.play('lift', { vol: this._vol(m) * .6 }); }
      }
    }
    if (L.slide) {
      const sl = L.slide; sl.t += dt; const k = ease(Math.min(1, sl.t / 1.8)); sl.C.obj.position.lerpVectors(sl.p0, sl.p1, k);
      if (k >= 1) { L.slide = null; L.cases.push({ C: sl.C, s: 0, q: sl.C.obj.quaternion.clone(), p0: sl.p1.clone(), k: 1 }); L.cases.sort((a, b) => b.s - a.s); }
    }
    let moved = false;
    for (let i = 0; i < L.cases.length; i++) {
      const e = L.cases[i], lim = i === 0 ? line.L : L.cases[i - 1].s - CASE_GAP;
      const ns = Math.min(e.s + LOADER_V * dt, lim); if (ns > e.s + 1e-5) { e.s = ns; moved = true; }
      e.k = Math.min(1, e.k + dt * 3);
      const p = line.at(e.s, _v); p.y = top + .02; e.C.obj.position.lerpVectors(e.p0, p, e.k); e.C.obj.quaternion.copy(e.q);
    }
    if (moved && Math.random() < dt * .8) this.app.audio?.play('belt', { vol: this._vol(line.pts[0]) * .7, pos: line.pts[0] });
    // vorderste Kiste am Tor → auf die Pritsche
    const f = L.cases[0]; let warn = null;
    if (f && !L.xfer && f.s >= line.L - .02) {
      const tr = this.app.eco.S.trucks?.[L.i];
      if (!T?.obj || tr?.status !== 'dock' || T.open < .85) warn = 'auto.w.truck';
      else { const bed = this._bedFree(T, L); if (!bed) warn = 'auto.w.bedFull';
        else { L.cases.shift(); const q1 = T.obj.quaternion.clone(); L.xfer = { C: f.C, t: 0, p0: f.C.obj.position.clone(), q0: f.C.obj.quaternion.clone(), p1: bed.clone().add(new THREE.Vector3(0, .03, 0)), q1 }; this.app.audio?.play('lift', { vol: this._vol(bed) }); } }
    }
    if (L.xfer) {
      const x = L.xfer; x.t += dt; const k = ease(Math.min(1, x.t / 1.4));
      x.C.obj.position.lerpVectors(x.p0, x.p1, k).addScaledVector(UP, Math.sin(Math.PI * k) * .55); x.C.obj.quaternion.slerpQuaternions(x.q0, x.q1, k);
      if (k >= 1) { const C = x.C; L.xfer = null; C.loader = false; this.app.cases.drop(C, x.p1.clone(), x.q1.clone()); this.app.audio?.play('thud', { vol: this._vol(x.p1) }); this.stats.loaded++; this.app.events?.('loaded', { C, auto: true }); }
    }
    this._warn(L, warn);
    this._setLamp(L.lamp, L.warn ? 'warn' : L.cases.length || L.xfer || L.slide ? 'run' : 'idle');
  }

  // ================= Server + Software =================
  _buildServer() {
    const st = this._place('server', 'p_server', 'spot_server'); if (!st) return;
    const leds = [];
    st.obj.traverse(o => { if (o.isMesh && /led/.test(o.material?.name || '')) { o.material = o.material.clone(); leds.push(o.material); } });
    this.server = { st, leds };
  }
  _updateServer() {
    const S = this.server; if (!S) return;
    const t = this.app.time;
    S.leds.forEach((m, i) => { const ph = Math.sin(t * (5 + i * 3.7) + i * 2.1) + Math.sin(t * (11 + i) + i); m.emissiveIntensity = ph > .2 ? 3 : .25; });
  }
  _updateSoftware(dt) {
    const app = this.app, eco = app.eco, S = app.stations;
    if (this.has('sw_dispatch')) {
      for (const T of S.trucks) {
        if (!T?.obj) continue; const tr = eco.S.trucks?.[T.i];
        if (tr?.status !== 'dock') { this.sw.wait[T.i] = null; continue; }
        if (this.loaders.some(L => L.i === T.i && L.xfer)) continue;
        const n = S.casesOnBed(T).filter(C => C.sealed).length;
        if (!n) { this.sw.wait[T.i] = null; continue; }
        if (this.sw.wait[T.i] == null) this.sw.wait[T.i] = app.time;
        if (eco.shouldDispatch(n, app.time - this.sw.wait[T.i])) {
          const r = S.dispatch(T); this.sw.wait[T.i] = null;
          if (r.ok) { this.stats.dispatched++; app.ui?.toast(app.t('auto.toast.dispatch', { n: T.i + 1 }), 'good'); app.events?.('dispatched', { auto: true }); }
        }
      }
    }
    if (this.has('sw_reorder') && (this.sw.reorderT -= dt) <= 0) {
      this.sw.reorderT = 20;
      const cart = eco.reorderNeeds(this._stockAll());
      if (Object.keys(cart).length) {
        const r = app.order(cart);
        if (r.ok) this.stats.reorders++;
        if (r.ok) app.ui?.toast(app.t('auto.toast.reorder', { n: Object.values(cart).reduce((a, b) => a + b, 0) }), 'info');
        else if (r.err === 'money') this._warn(this.sw, 'auto.w.money');
      } else this._warn(this.sw, null);
    }
    if (this.has('sw_accept') && (this.sw.acceptT -= dt) <= 0) {
      this.sw.acceptT = 3;
      let free = 0; for (let i = 0; i < S.packs.length; i++) if (this._packFree(i)) free++;
      const id = free ? eco.autoAcceptPick(free) : null;
      if (id != null) { const r = app.acceptOffer(id); if (r.ok) this.stats.accepted++; if (r.ok) app.ui?.toast(app.t('auto.toast.accept', { n: String(r.contract.id).padStart(3, '0') }), 'good'); }
    }
  }
  _packFree(i) {
    const st = this.app.stations.packs[i], m = this.app.world.markWorld(st, 'm_case');
    if (this.app.eco.contracts().some(c => c.station === i && c.status === 'open')) return false;
    return !this.app.cases.all().some(C => C.state === 'world' && !C.carried && C.obj.position.distanceTo(m.p) < .9);
  }
  // Bestand für die Nachbestellung: alles im Lager (Fächer, Haufen, Band, Automaten) + noch im Schacht, ohne Auftragskisten
  _stockAll() {
    const out = {}, inCase = new Set();
    for (const C of this.app.cases.all()) if (!C.sealed) for (const it of this.app.cases.itemsIn(C)) inCase.add(it.id);
    for (const it of this.app.items.map.values()) if (!inCase.has(it.id) && it.state !== 'gone' && it.state !== 'display' && it.state !== 'mount' && it.state !== 'hand' && it.state !== 'tote' && !this.app.tote?.holds(it) && !it.mods.length) out[it.key] = (out[it.key] || 0) + 1;
    for (const d of this.app.stations.chuteQueue) if (!(d.mods || []).length) out[d.key] = (out[d.key] || 0) + 1;
    // Bausätze kommen als Einzelteile: vollständige Teilesätze (Lager, Schacht, Werkbank-Ablage) zählen als Bausatz
    const wids = new Set(Object.keys(out).filter(k => k.startsWith('p:')).map(k => k.slice(2).split('.')[0]));
    for (const b of this.app.stations.benches) if (b.parts) wids.add(b.parts.wid);
    for (const wid of wids) {
      const onBench = pt => this.app.stations.benches.filter(b => b.parts?.wid === wid && b.parts.have.includes(pt)).length;
      const n = Math.min(...partsOf(wid).map(pt => (out[partKey(wid, pt)] || 0) + onBench(pt)));
      if (n > 0) out['k:' + wid] = (out['k:' + wid] || 0) + n;
    }
    return out;
  }

  // ================= Bedienung (Haken) =================
  _mine(ia) { const st = ia.tStation(); return st && MINE.has(st.type) && st.auto ? st : null; }
  _rmb(ia) {
    const st = this._mine(ia), h = ia.handKind(); if (!st || !h) return false;
    if (st.type === 'assembler' && this.asm?.st === st) {
      if (h.key[0] !== 'k' && h.key[0] !== 'p') { this.app.ui?.toast(this.app.t('auto.onlyKits'), 'bad'); this.app.audio?.play('deny'); return true; }
      if (!this._asmRoom()) { this.app.ui?.toast(this.app.t('auto.asmFull'), 'bad'); this.app.audio?.play('deny'); return true; }
      ia._fromHand(h); this.app.items.stash(h, 'machine'); this.asm.queue.push(h); this.app.audio?.play('rattle', { vol: .5 }); this.app.events?.('asmIn', { key: h.key });
      return true;
    }
    if (st.type === 'modbot' && this.mb?.st === st && (h.key[0] === 'w' || h.key[0] === 'm')) {
      const a = this._mbIn(); if (!this._areaRoom(a, h)) { this.app.ui?.toast(this.app.t('auto.w.outFull'), 'bad'); return true; }
      ia._fromHand(h); this.app.items.free(h, a.p.clone().addScaledVector(UP, .3), restQuat(h.key, 0)); this._areaPut(a, h); return true;
    }
    return false;
  }
  _use(ia) { const st = this._mine(ia); if (st?.type === 'server') { this.app.ui?.openLaptop(); return true; } return false; }
  _prompt(ia, P) {
    const st = this._mine(ia); if (!st) return false;
    const t = this.app.t, h = ia.handKind(), keys = P.keys;
    const names = { belt: t('auto.belt'), sorter: t('auto.sorter'), assembler: t('auto.assembler'), modbot: t('auto.modbot'), packbot: t('auto.packbot'), loader: t('auto.loader'), server: t('auto.server') };
    P.title = names[st.type]; P.sub = t('auto.idle');
    if (st.type === 'belt' && this.belt) P.sub = this.belt.items.length ? t('auto.beltN', { n: this.belt.items.length + this.belt.falls.length }) : t('auto.idle');
    if (st.type === 'sorter' && this.sorter) P.sub = this.sorter.cur ? t('auto.scan') : t('auto.idle');
    if (st.type === 'assembler' && this.asm) {
      const M = this.asm; P.sub = M.warn || t('auto.asmQ', { n: M.queue.length + M.inflight, p: M.cur ? Math.round(M.cur.t / (this.has('air') ? 6 : 12) * 100) : 0 });
      if (h?.key[0] === 'k') keys.push(['RMB', t('auto.asmIn')]);
    }
    if (st.type === 'modbot' && this.mb) {
      const M = this.mb; P.sub = M.warn || (M.job ? t('auto.mbJob', { name: WEAPONS[M.job.w.key.slice(2)]?.name || '' }) : M.info ? t(M.info) : t('auto.idle'));
      if (h && (h.key[0] === 'w' || h.key[0] === 'm')) keys.push(['RMB', t('auto.mbIn')]);
    }
    if (st.type === 'packbot') { const Pb = this.pbs.find(p => p.st === st); const C = Pb && this._caseAt(Pb.i); P.sub = Pb?.warn || (C && !C.sealed ? t('auto.pbJob', { n: String(C.cid).padStart(3, '0') }) : t('auto.idle')); }
    if (st.type === 'loader') { const L = this.loaders.find(l => l.st === st); P.sub = L?.warn || t('auto.loaderN', { n: L ? L.cases.length + (L.xfer ? 1 : 0) : 0 }); }
    if (st.type === 'server') { P.sub = this.sw.warn || t('auto.serverSub'); keys.push(['E', t('key.laptop')]); }
    if (h && !keys.find(k => k[0] === 'RMB')) keys.push(['RMB', t('key.put')]);
    if (h) keys.push(['G', t('key.throw')], ['Q', t('key.pour')]);
    return true;
  }

  // ================= Bild für Bild =================
  update(dt) {
    dt *= this.speed; this.t += dt;
    this._updateBelt(dt); this._updateSorter(dt); this._updateFlights(dt); this._updateAsm(dt); this._updateModbot(dt);
    for (const P of this.pbs) this._updatePackbot(P, dt);
    for (const L of this.loaders) this._updateLoader(L, dt);
    this._updateServer(); this._updateSoftware(dt);
  }
  // Zählhilfe (Tests): Ware in den Automaten
  counts() {
    return { belt: this.belt ? this.belt.items.length + this.belt.falls.length : 0, sorter: this.sorter?.cur ? 1 : 0, flights: this.flights.filter(j => j.it && j.leave < 0).length,
      asm: this.asm ? this.asm.queue.length + (this.asm.cur ? 1 : 0) + (this.asm.hold ? 1 : 0) : 0, loader: this.loaders.reduce((s, L) => s + L.cases.length + (L.xfer ? 1 : 0), 0) };
  }
  idle() { const c = this.counts(); return !c.belt && !c.sorter && !c.flights && !c.asm && !this.mb?.job && !this.pbs.some(p => p.job || p.arm.busy()) && !c.loader && !this.app.stations.chuteQueue.length; }

  // ================= Koop: Bewegtes spiegeln =================
  // Der Gast rechnet keine Automaten (coop.js GUEST_SKIP): Ware kam an, aber Arme standen still, Sortierklappe/Scan-Blitz/Presse rührten sich nicht,
  // Lampen blieben aus und Ware flog ohne Drohne durch die Halle. Host: coopVis() → coopsync 'av' (nur bei Änderung); Gast: applyVis(), frame() führt weich nach.
  _arms() { return [this.mb?.arm, ...this.pbs.map(P => P.arm)].filter(Boolean); }
  _lampList() { return [this.sorter?.lamp, this.asm?.lamp, this.mb?.lamp, ...this.pbs.map(P => P.lamp), ...this.loaders.map(L => L.lamp)]; }
  coopVis() {
    const r = v => Math.round(v * 1000) / 1000, S = this.sorter, press = this.asm?.st.parts.press;
    return { a: this._arms().map(A => [r(A.tcp.x), r(A.tcp.y), r(A.tcp.z)]), g: r(S?.st.parts.gate?.userData.k || 0), f: r(S?.flash.material.opacity || 0),
      p: press?.userData.restP ? r(press.position.distanceTo(press.userData.restP)) : 0,
      l: this._lampList().map(m => ({ warn: 'w', run: 'r' })[m?.userData.st] || 'i').join(''),
      d: this.flights.map(j => [j.n, r(j.drone.position.x), r(j.drone.position.y), r(j.drone.position.z), r(j.drone.scale.x), r(j.drone.userData.cable.scale.y)]) };
  }
  applyVis(v) { this.vis = v; }
  frame(dt) {
    const v = this.vis; if (!v || !this.app.coop?.guest) return;
    const k = 1 - Math.exp(-dt * 16);   // wie die gespiegelte Ware (coopsync guestFrame): Drohne und Last bleiben beieinander
    this._arms().forEach((A, i) => { const t = v.a?.[i]; if (!t) return; _v.fromArray(t); const d = A.tcp.distanceTo(_v); if (d < 1e-4) return; if (d > 2) A.tcp.copy(_v); else A.tcp.lerp(_v, k); A.solve(A.tcp); });
    const S = this.sorter;
    if (S) {
      const gate = S.st.parts.gate;
      if (gate?.userData.rest) { gate.userData.k = (gate.userData.k || 0) + ((v.g || 0) - (gate.userData.k || 0)) * k; gate.quaternion.copy(gate.userData.rest).multiply(_q.setFromAxisAngle(UP, gate.userData.k * .9)); }
      S.flash.material.opacity = v.f || 0; if (v.f) S.flash.position.copy(this.app.world.markWorld(S.st, 'm_scan').p).addScaledVector(UP, .45);
    }
    const press = this.asm?.st.parts.press; if (press?.userData.restP) press.position.copy(press.userData.restP).addScaledVector(UP, -(v.p || 0));
    this._lampList().forEach((m, i) => this._setLamp(m, { w: 'warn', r: 'run' }[v.l?.[i]] || 'idle'));
    const D = (this.gd ||= new Map()), live = new Set();
    for (const [n, x, y, z, sc, L] of v.d || []) {
      live.add(n); let g = D.get(n); const nw = !g; if (nw) D.set(n, g = this._droneMesh());
      _a.set(x, y, z); if (nw || g.position.distanceTo(_a) > 2) g.position.copy(_a); else g.position.lerp(_a, k);
      g.scale.setScalar(sc); g.userData.cable.scale.y = L; g.userData.hook.position.y = -.045 - L;
      for (const [j, pr] of g.userData.props.entries()) pr.rotation.y = this.app.time * 70 + j;
    }
    for (const [n, g] of D) if (!live.has(n)) { this.app.scene.remove(g); g.scale.setScalar(1); this.dronePool.push(g); D.delete(n); }
  }

  // ================= Speichern / Laden =================
  save() {
    const e = (it, x = {}) => ({ id: it.id, key: it.key, mods: it.mods, ...x }), known = new Set();
    const belt = [];
    if (this.belt) {
      for (const b of this.belt.items) { belt.push(e(b.it, { s: +b.s.toFixed(3) })); known.add(b.it.id); }
      for (const f of this.belt.falls) { belt.push(e(f.it, { s: f.s1 })); known.add(f.it.id); }
      if (this.sorter?.cur) { belt.push(e(this.sorter.cur.it, { s: this.belt.end })); known.add(this.sorter.cur.it.id); }
    }
    let asm = null;
    if (this.asm) { const M = this.asm, q = [...M.queue, ...(M.cur?.set || [])]; asm = { q: q.map(it => e(it)), cur: M.cur && !M.cur.set ? e(M.cur.it, { t: +M.cur.t.toFixed(2) }) : null, hold: M.hold ? e(M.hold) : null }; for (const it of [...q, M.cur?.it, M.hold]) if (it) known.add(it.id); }
    // alles andere ohne Physik (Drohne, Greifer): frei an der aktuellen Stelle
    const loose = [];
    for (const it of this.app.items.map.values()) if ((it.state === 'auto' || it.state === 'belt' || it.state === 'machine') && !known.has(it.id))
      loose.push(e(it, { p: it.pose.p.toArray().map(v => +v.toFixed(4)), q: it.pose.q.toArray().map(v => +v.toFixed(5)) }));
    return { belt, asm, loose, sw: { reorderT: this.sw.reorderT } };
  }
  load(d) {
    if (!d) return;
    const I = this.app.items, mk = x => I.create(x.key, x.mods || [], x.id);
    for (const x of d.belt || []) {
      const it = mk(x);
      if (this.belt) this._beltAdd(it, clamp(x.s, it.K.size.x / 2, this.belt.end)); else I.free(it, (this.app.world.spots.spot_pad?.p || new THREE.Vector3()).clone().add(new THREE.Vector3(0, 1, 0)), new THREE.Quaternion());
    }
    const toFree = it => I.free(it, this._pilePoint().add(new THREE.Vector3((Math.random() - .5) * .6, 1, (Math.random() - .5) * .6)), new THREE.Quaternion());
    if (d.asm) {
      const list = [d.asm.cur, ...(d.asm.q || [])].filter(Boolean);
      for (const x of list) { const it = mk(x); if (this.asm) { I.stash(it, 'machine'); this.asm.queue.push(it); } else toFree(it); }
      if (this.asm && d.asm.cur && this.asm.queue.length) { this.asm.cur = { it: this.asm.queue.shift(), t: d.asm.cur.t || 0 }; }
      if (d.asm.hold) { const it = mk(d.asm.hold); if (this.asm) { I.stash(it, 'machine'); this.asm.hold = it; } else toFree(it); }
    }
    for (const x of d.loose || []) { const it = mk(x); I.free(it, new THREE.Vector3().fromArray(x.p).add(new THREE.Vector3(0, .05, 0)), new THREE.Quaternion().fromArray(x.q)); }
    if (d.sw) this.sw.reorderT = d.sw.reorderT ?? this.sw.reorderT;
  }
  clear() {
    for (const j of this.flights) { this.app.scene.remove(j.drone); j.drone.scale.setScalar(1); this.dronePool.push(j.drone); }
    this.flights = []; this.resv.clear(); this.busyIt.clear();
    for (const g of this.gd?.values() || []) { this.app.scene.remove(g); g.scale.setScalar(1); this.dronePool.push(g); }
    this.gd?.clear(); this.vis = null;
    if (this.belt) { this.belt.items = []; this.belt.falls = []; }
    if (this.sorter) this.sorter.cur = null;
    if (this.asm) Object.assign(this.asm, { queue: [], inflight: 0, cur: null, hold: null, warn: null });
    if (this.mb) { this.mb.job = null; this.mb.arm.stop(); this.mb.arm.held = null; this.mb.warn = null; }
    for (const P of this.pbs) { P.job = null; P.arm.stop(); P.arm.held = null; P.warn = null; }
    for (const L of this.loaders) { L.cases = []; L.xfer = null; L.warn = null; }
    this.sw = { reorderT: 8, acceptT: 2, wait: {} };
  }
}
