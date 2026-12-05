// Personal-Figuren mit Laufwege-Netz und Aufgaben (Lagerist, Monteur, Packer, Fahrer) – Modul (app.use). Siehe crate/AUSBAU.md und die Haken in main.js.
// Je eingestellter Person eine Figur aus staff.glb (Teile mit Drehpunkten, Hierarchie wie im Modell; Ersatzfigur aus Quadern).
// Bewegung: A* (nav.js), Figur dreht weich in Laufrichtung und geht nur vorwärts; Gang = reine Funktion der gelaufenen Strecke.
// Aufgaben sind Generatoren (ein Schritt je Bild); Ware/Kiste/Werkbank/Fach werden reserviert und bei Abbruch freigegeben.
import * as THREE from 'three';
import * as A from './assets.js';
import { kindId, slotKind } from './assets.js';
import { kindOf, footprint, STAFF_IDS, MODS, fitsMod, partsOf, partKey, partSets } from './data.js';
import { pack } from './layout.js';
import { restQuat } from './stations.js';
import { itemName } from './interact.js';
import { Nav } from './nav.js';

const ROLES = {
  stocker: { speed: 3.3, names: ['Mika', 'Ari'], col: 0xf2701c },
  fitter:  { speed: 2.7, names: ['Jo', 'Kim'], col: 0x2f5fa8 },
  packer:  { speed: 3.0, names: ['Sam', 'Toni'], col: 0x8a8f96 },
  trucker: { speed: 3.0, names: ['Lou', 'Ben'], col: 0x5b4a3a },
  chemist: { speed: 2.8, names: ['Nova', 'Rene'], col: 0xe8e6da },   // Laborant (Labor 2.0): arbeitet nur im Labor, Zutaten aus der Halle nur bei offener Geheimtür
};
const ROLE_KEY = { stocker: 'staff.role.stocker', fitter: 'staff.role.fitter', packer: 'staff.role.packer', trucker: 'staff.role.trucker', chemist: 'staff.role.chemist' };
const TASK_KEY = {
  idle: 'staff.task.idle', strike: 'staff.task.strike', stock: 'staff.task.stock', build: 'staff.task.build', mod: 'staff.task.mod', store: 'staff.task.store',
  pack: 'staff.task.pack', seal: 'staff.task.seal', load: 'staff.task.load', dispatch: 'staff.task.dispatch', putaway: 'staff.task.putaway', noSlot: 'staff.task.noSlot', fetch: 'staff.task.fetch',
  harvest: 'staff.task.harvest', water: 'staff.task.water', labFeed: 'staff.task.labFeed', labRun: 'staff.task.labRun', labPack: 'staff.task.labPack', labStore: 'staff.task.labStore',
};
const PARTS = ['hips', 'torso', 'head', 'arm_l', 'forearm_l', 'arm_r', 'forearm_r', 'leg_l', 'shin_l', 'leg_r', 'shin_r'];
const CYCLE = 1.9, TURN = 8, CAP = 6, STEP_T = .6, UP = new THREE.Vector3(0, 1, 0);
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _m = new THREE.Matrix4();
const MATS = new Map();       // eigene Materialien ohne Vertexfarben (Becher, Akkuschrauber, Ersatzfigur)
const mat = (name, hex, rough = .7) => { if (!MATS.has(name)) MATS.set(name, new THREE.MeshStandardMaterial({ name, color: hex, roughness: rough })); return MATS.get(name); };
const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));

export class Staff {
  constructor() { this.name = 'staff'; this.workers = []; this.res = new Map(); this.slotIn = new Map(); this.loose = new Set(); this.stats = { maxStuck: 0, inside: 0 }; this.nextId = 1;
    // Erweiterungen anderer Module (consume.js): { pre(w) → Auftrag vor der Rollenarbeit, post(w) → Auftrag, wenn die Rolle nichts zu tun hat,
    //   owns(it) → Ware gehört dieser Erweiterung (Lagerist räumt sie nicht ins Regal) }; Auftrag = { kind, gen } wie _plan
    this.ext = []; }
  init(app) {
    this.app = app; this.nav = new Nav(app);
    app.hooks.push({ prompt: (ia, P) => this._prompt(ia, P) });
  }
  // ---------- Modul ----------
  refresh() { if (!this.app.eco || !this.app.world) return; this.nav.build(); this._breakSpots(); this._sync(); }
  clear() {
    for (const w of [...this.workers]) this._remove(w, false);
    this.workers = []; this.res.clear(); this.slotIn.clear(); this.loose.clear();
  }
  save() {
    return { v: 1, w: this.workers.map(w => ({ role: w.role, slot: w.slot, p: [+w.pos.x.toFixed(3), +w.pos.z.toFixed(3)], h: +w.heading.toFixed(3),
      carry: w.carry.map(it => ({ key: it.key, mods: it.mods })), case: w.case ? w.case.id : null })) };
  }
  load(d) {
    this.res.clear(); this.slotIn.clear(); this._sync();
    for (const s of d?.w || []) {
      const w = this.workers.find(x => x.role === s.role && x.slot === s.slot); if (!w) continue;
      if (Array.isArray(s.p) && this.nav.free(_v.set(s.p[0], 0, s.p[1]), .2) && this._reach(_v)) w.pos.set(s.p[0], 0, s.p[1]);   // eingesperrt (z. B. alter Stand neben der Leergut-Box) → am Pausenplatz bleiben
      w.heading = +s.h || 0; w.obj.position.copy(w.pos); w.obj.rotation.y = w.heading;
      // getragene Ware vor der Figur ablegen (nichts geht verloren)
      (s.carry || []).forEach((c, i) => { const it = this.app.items.create(c.key, c.mods || []); this._dropItem(w, it, i); });
      if (s.case != null) { const C = this.app.cases.list.get(s.case); if (C && C.body) { const p = this._front(w, .95); C.body.setTranslation({ x: p.x, y: .05, z: p.z }, true); C.body.setRotation(_q.setFromAxisAngle(UP, w.heading), true); C.obj.position.set(p.x, .05, p.z); } }
    }
  }
  // Rollen laut Wirtschaft ↔ Figuren
  _sync() {
    const eco = this.app.eco; if (!eco) return;
    for (const role of STAFF_IDS) {
      if (!ROLES[role]) continue;   // andere Rollen (Verkäufer im Laden) steuert ihr eigenes Modul (shop.js)
      const n = eco.staffCount(role), have = this.workers.filter(w => w.role === role);
      for (let i = have.length; i < n; i++) this._spawn(role, i);
      for (const w of have.slice(n)) this._remove(w, true);
    }
  }
  _spawn(role, slot) {
    const R = ROLES[role] || ROLES.stocker, fig = this._figure(role);
    const w = { id: this.nextId++, role, slot, name: R.names[slot % R.names.length], speed: R.speed, ...fig,
      pos: new THREE.Vector3(), heading: Math.PI, dist: 0, walkW: 0, path: null, pi: 0, stop: .08, arrived: false, goal: null, lastP: new THREE.Vector3(), stuckT: 0, waitT: 0,
      carry: [], case: null, job: null, jobKind: null, task: 'idle', taskArg: '', act: null, planT: Math.random() * .5, cur: {}, stepN: 0, dt: 0, note: null, blockedBy: null, cool: 0 };
    for (const n of PARTS) w.cur[n] = [0, 0, 0]; w.cur.hy = 0;
    this.workers.push(w);
    const sp = this._breakSpot(w); w.pos.copy(sp.stand || sp.p); w.lastP.copy(w.pos);
    w.obj.position.copy(w.pos); w.obj.rotation.y = w.heading; this.app.scene.add(w.obj);
    return w;
  }
  _remove(w, drop) {
    if (w.job) { try { w.job.return(); } catch (e) { /* egal */ } }
    this._release(w);
    if (drop) this._dropAll(w); else { for (const it of w.carry) if (it.state === 'staff') this.app.items.remove(it); w.carry = []; }
    w.obj.parent?.remove(w.obj);
    this.workers = this.workers.filter(x => x !== w);
  }
  // ---------- Figur ----------
  _figure(role) {
    const r = A.tpl('f_' + role), obj = new THREE.Group(), inner = new THREE.Group(); obj.add(inner);
    const parts = {}, marks = {};
    if (r) {
      r.updateMatrixWorld(true);
      const grpOf = new Map([[r, inner]]), list = [];
      r.traverse(o => { if (o !== r && o.userData?.part) list.push(o); });
      const partParent = o => { let p = o.parent; while (p && p !== r && !p.userData?.part) p = p.parent; return p || r; };
      for (const node of list) {
        const pn = partParent(node), g = A.nodeGroup(node, true);
        _m.copy(pn.matrixWorld).invert().multiply(node.matrixWorld); _m.decompose(g.position, g.quaternion, g.scale);
        (grpOf.get(pn) || inner).add(g); grpOf.set(node, g); parts[node.userData.part] = g;
      }
      const body = A.nodeGroup(r, true); if (body.children.length) inner.add(body);
      r.traverse(o => {
        if (o.isMesh || !o.userData?.mark) return;
        const pn = partParent(o), h = new THREE.Object3D(); h.name = A.markName(o.name);
        _m.copy(pn.matrixWorld).invert().multiply(o.matrixWorld); _m.decompose(h.position, h.quaternion, h.scale);
        (grpOf.get(pn) || inner).add(h); marks[h.name] = h;
      });
      // Blickrichtung: m_carry muss vorn (+z) liegen
      if (marks.m_carry) { inner.updateMatrixWorld(true); if (marks.m_carry.getWorldPosition(_v).z < 0) inner.rotation.y = Math.PI; }
    }
    if (!parts.hips || !parts.torso) return this._fallbackFigure(role);
    for (const g of Object.values(parts)) { g.userData.rest = g.quaternion.clone(); g.userData.restP = g.position.clone(); }
    obj.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    return this._extras({ obj, parts, marks, model: true });
  }
  // Ersatzfigur (staff.glb fehlt): Quader/Kugeln in derselben Teile-Hierarchie
  _fallbackFigure(role) {
    const col = ROLES[role]?.col || 0x777777, skin = mat('staff_skin', 0xd9a17c, .8), pants = mat('staff_pants', role === 'fitter' ? col : 0x33373d, .85);
    const top = mat('staff_top_' + role, col, .8), boots = mat('staff_boots', 0x2a2420, .9);
    const obj = new THREE.Group(), inner = new THREE.Group(); obj.add(inner);
    const box = (par, mat, sx, sy, sz, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(sx, sy, sz), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; par.add(m); return m; };
    const grp = (par, x, y, z) => { const g = new THREE.Group(); g.position.set(x, y, z); par.add(g); return g; };
    const P = {};
    P.hips = grp(inner, 0, .95, 0); box(P.hips, pants, .32, .16, .2, 0, 0, 0);
    for (const [s, x] of [['l', .092], ['r', -.092]]) {
      P['leg_' + s] = grp(P.hips, x, -.045, 0); box(P['leg_' + s], pants, .13, .4, .15, 0, -.19, 0);
      P['shin_' + s] = grp(P['leg_' + s], 0, -.405, 0); box(P['shin_' + s], pants, .115, .42, .13, 0, -.2, 0); box(P['shin_' + s], boots, .12, .08, .25, 0, -.43, .04);
    }
    P.torso = grp(P.hips, 0, .07, 0); box(P.torso, top, .38, .44, .23, 0, .2, 0);
    P.head = grp(P.torso, 0, .432, 0);
    const head = new THREE.Mesh(new THREE.SphereGeometry(.115, 14, 10), skin); head.position.y = .13; head.castShadow = true; P.head.add(head);
    if (role === 'trucker') box(P.head, mat('staff_cap', 0x2c3e50, .8), .25, .06, .26, 0, .23, .02);
    const marks = {};
    for (const [s, x] of [['l', .183], ['r', -.183]]) {
      P['arm_' + s] = grp(P.torso, x, .375, 0); box(P['arm_' + s], top, .1, .29, .1, 0, -.14, 0);
      P['forearm_' + s] = grp(P['arm_' + s], 0, -.281, 0); box(P['forearm_' + s], skin, .085, .27, .085, 0, -.14, 0);
      const h = new THREE.Object3D(); h.position.set(0, -.29, .04); P['forearm_' + s].add(h); marks['m_hand_' + s] = h;
    }
    const c = new THREE.Object3D(); c.position.set(0, .21, .44); P.torso.add(c); marks.m_carry = c;
    for (const g of Object.values(P)) { g.userData.rest = g.quaternion.clone(); g.userData.restP = g.position.clone(); }
    return this._extras({ obj, parts: P, marks, model: false });
  }
  // Tragegruppe, Kaffeebecher, Akkuschrauber, Sprechblase
  _extras(f) {
    const carry = new THREE.Group(); (f.marks.m_carry || f.parts.torso).add(carry); if (!f.marks.m_carry) carry.position.set(0, .21, .44);
    const hand = f.marks.m_hand_r || f.parts.forearm_r;
    const cup = new THREE.Group(), cm = new THREE.Mesh(new THREE.CylinderGeometry(.04, .033, .1, 12), mat('staff_cup', 0xf1ede4, .5));
    const cc = new THREE.Mesh(new THREE.CylinderGeometry(.034, .034, .005, 12), mat('staff_coffee', 0x3b2414, .3)); cc.position.y = .045;
    cup.add(cm, cc); cup.position.set(0, -.02, .03); cup.visible = false; hand?.add(cup);
    const drill = new THREE.Group(), dm = mat('staff_drill', 0xe8b21c, .5), dk = mat('staff_drill_k', 0x1d1f21, .7);
    const d1 = new THREE.Mesh(new THREE.BoxGeometry(.05, .06, .17), dm); d1.position.set(0, .03, .05);
    const d2 = new THREE.Mesh(new THREE.BoxGeometry(.04, .11, .05), dk); d2.position.set(0, -.03, 0);
    const d3 = new THREE.Mesh(new THREE.CylinderGeometry(.006, .006, .08, 6), dk); d3.rotation.x = Math.PI / 2; d3.position.set(0, .04, .17);
    drill.add(d1, d2, d3); drill.visible = false; hand?.add(drill);
    f.obj.traverse(o => { if (o.isMesh) o.castShadow = true; });
    return { ...f, carryGrp: carry, cup, drill, bubble: null, bubbleTxt: '' };
  }
  _carryView(w) {
    const g = w.carryGrp; g.clear(); const it = w.carry[0]; if (!it) return;
    let y = -.04;
    w.carry.slice(0, 8).forEach((x, i) => {
      const m = A.kindMesh(x.K), q = restQuat(x.key, 0), f = footprint(x.key);
      m.quaternion.copy(q); m.position.set((i % 2 ? .015 : -.015), y + f.fh / 2, 0).sub(x.K.center.clone().applyQuaternion(q));
      y += f.fh + .006; g.add(m);
    });
  }
  _setBubble(w, txt) {
    if (w.bubbleTxt === txt) return; w.bubbleTxt = txt;
    if (w.bubble) { w.obj.remove(w.bubble); w.bubble.material.map.dispose(); w.bubble.material.dispose(); w.bubble = null; }
    if (!txt) return;
    const cv = document.createElement('canvas'); cv.width = 512; cv.height = 160; const g = cv.getContext('2d');
    g.fillStyle = 'rgba(20,22,24,.86)'; g.beginPath(); g.roundRect(8, 8, 496, 112, 30); g.fill();
    g.beginPath(); g.moveTo(236, 118); g.lineTo(256, 152); g.lineTo(276, 118); g.fill();
    g.fillStyle = '#ffd34d'; g.font = 'bold 60px "Barlow Condensed", Arial Narrow, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 256, 66);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, depthTest: true, transparent: true })); s.scale.set(.9, .28, 1); s.position.set(0, 2.2, 0); s.renderOrder = 3;
    w.obj.add(s); w.bubble = s;
  }
  // ---------- Pose ----------
  _animate(w, dt) {
    const T = {}; for (const n of PARTS) T[n] = [0, 0, 0]; T.hy = 0;
    const a = w.act, t = a ? a.t : 0, sp = w.speedNow || 0;
    T.forearm_l[0] = T.forearm_r[0] = -.18; T.arm_l[2] = .06; T.arm_r[2] = -.06;
    const reach = (h, k = 1) => {
      if (h < .55) {        // Hocke
        T.leg_l[0] = T.leg_r[0] = -1.0 * k; T.shin_l[0] = T.shin_r[0] = 1.86 * k; T.hy = -.34 * k; T.torso[0] = .55 * k; T.head[0] = -.25 * k;
        T.arm_l[0] = T.arm_r[0] = -(.35 + .55) * k; T.forearm_l[0] = T.forearm_r[0] = -.3 * k;
      } else {
        const tau = h < 1.05 ? (1.05 - h) * .7 : 0, th = Math.acos(clamp((1.4 - h) / .62, -1, 1));
        T.torso[0] = tau * k; T.arm_l[0] = T.arm_r[0] = -(th + tau) * k; T.forearm_l[0] = T.forearm_r[0] = -.15 * k; T.head[0] = (h > 1.5 ? -.3 : .1) * k;
        T.arm_l[2] = .12; T.arm_r[2] = -.12;
      }
    };
    const kind = a?.kind;
    if (kind === 'bend' || kind === 'reach') { const k = Math.sin(Math.min(1, t / (a.dur || .3)) * Math.PI) * .7 + .3; reach(a.h ?? .3, k); }
    else if (kind === 'hammer') {
      const s = Math.sin(t * 9); T.torso[0] = .2; T.arm_r[0] = -1.25 - .35 * Math.max(0, s); T.forearm_r[0] = -.8 + .55 * s; T.arm_l[0] = -1.1; T.arm_l[2] = -.15; T.forearm_l[0] = -.55; T.head[0] = .25;
    } else if (kind === 'screw') {
      const s = Math.sin(t * 14); T.torso[0] = .22; T.arm_r[0] = -1.2; T.arm_r[2] = .05; T.forearm_r[0] = -.55; T.forearm_r[1] = .45 * s; T.arm_l[0] = -1.05; T.arm_l[2] = -.18; T.forearm_l[0] = -.5; T.head[0] = .3;
    } else if (kind === 'coffee') {
      const c = (t + w.id * 1.7) % 6, sip = c < 1.4 ? Math.sin(c / 1.4 * Math.PI) : 0;
      T.arm_r[0] = -.3 - .25 * sip; T.forearm_r[0] = -1.25 - .85 * sip; T.forearm_r[1] = -.3; T.head[0] = -.18 * sip; T.head[1] = Math.sin(t * .4 + w.id) * .35 * (1 - sip);
      T.hips[2] = Math.sin(t * .7 + w.id) * .03; T.arm_l[2] = .1;
    } else if (kind === 'strike') {
      T.arm_l[0] = -.55; T.arm_l[2] = -.25; T.forearm_l[0] = -1.55; T.forearm_l[1] = -.85;
      T.arm_r[0] = -.5; T.arm_r[2] = .25; T.forearm_r[0] = -1.5; T.forearm_r[1] = .85; T.head[1] = Math.sin(t * .5 + w.id) * .3; T.head[0] = -.1;
    } else if (kind === 'wave') {
      T.arm_r[0] = -2.7; T.arm_r[2] = -.35; T.forearm_r[0] = -.25 + .3 * Math.sin(t * 11); T.head[1] = -.2;
    } else if (kind === 'push') {
      const k = Math.min(1, t / .25); T.torso[0] = .25 * k; T.arm_l[0] = T.arm_r[0] = -1.55 * k; T.arm_l[2] = .25; T.arm_r[2] = -.25; T.forearm_l[0] = T.forearm_r[0] = -.1;
    } else if (this.poses?.[kind]) { this.poses[kind](T, t, w, a);   // Zusatzposen anderer Module (ev_staff.js: nap, cheer, oops)
    } else if (w.case) {
      T.arm_l[0] = T.arm_r[0] = -1.0; T.arm_l[2] = .38; T.arm_r[2] = -.38; T.forearm_l[0] = T.forearm_r[0] = -.55; T.torso[0] = -.06;
    } else if (w.carry.length) {
      T.arm_l[0] = T.arm_r[0] = -.62; T.arm_l[2] = .14; T.arm_r[2] = -.14; T.forearm_l[0] = T.forearm_r[0] = -1.05;
    }
    if (w.sit) {       // auf dem Stuhl (Sitzhöhe aus spot_staff_*.seat)
      const k = w.sit.k; T.leg_l[0] = T.leg_r[0] = -1.5 * k; T.shin_l[0] = T.shin_r[0] = 1.45 * k; T.hy = -(.95 - w.sit.seat - .12) * k; T.torso[0] -= .06 * k;
      T.leg_l[2] = .05 * k; T.leg_r[2] = -.05 * k; T.hips[2] = 0;
    }
    w.cup.visible = kind === 'coffee'; w.drill.visible = kind === 'screw';
    // weich überblenden
    const k = w.sit ? 1 : 1 - Math.exp(-dt * 11);
    for (const n of PARTS) for (let i = 0; i < 3; i++) w.cur[n][i] += (T[n][i] - w.cur[n][i]) * k;
    w.cur.hy += (T.hy - w.cur.hy) * k;
    // Gang: reine Funktion der gelaufenen Strecke
    w.walkW += ((sp > .05 || w.turning ? 1 : 0) - w.walkW) * (1 - Math.exp(-dt * 8));
    const ph = w.dist / CYCLE * Math.PI * 2, s = Math.sin(ph), wg = w.walkW * (w.act ? .2 : 1), armFree = (w.carry.length || w.case || w.act) ? 0 : 1;
    const P = {};
    for (const n of PARTS) P[n] = w.cur[n].slice();
    P.leg_l[0] += -s * .46 * wg; P.leg_r[0] += s * .46 * wg;
    P.shin_l[0] += (.1 + .85 * Math.max(0, Math.cos(ph)) ** 1.5) * wg; P.shin_r[0] += (.1 + .85 * Math.max(0, -Math.cos(ph)) ** 1.5) * wg;
    P.arm_l[0] += s * .45 * wg * armFree; P.arm_r[0] += -s * .45 * wg * armFree; P.forearm_l[0] += -.2 * wg * armFree; P.forearm_r[0] += -.2 * wg * armFree;
    P.hips[1] += s * .08 * wg; P.torso[1] += -s * .12 * wg; P.torso[0] += .06 * wg;
    for (const n of PARTS) { const g = w.parts[n]; if (!g) continue; _e.set(P[n][0], P[n][1], P[n][2]); g.quaternion.copy(g.userData.rest).multiply(_q.setFromEuler(_e)); }
    const hp = w.parts.hips; hp.position.copy(hp.userData.restP); hp.position.y += w.cur.hy + (Math.abs(Math.cos(ph)) * .045 - .03) * wg;
    if (w.cup.visible && w.cup.parent) {     // Becher bleibt aufrecht (beim Trinken leicht gekippt)
      w.obj.updateMatrixWorld(true); w.cup.parent.getWorldQuaternion(_q).invert();
      w.cup.quaternion.copy(_q).multiply(_e.set(-Math.max(0, -w.cur.head[0]) * 2.2, w.heading, 0, 'YXZ') && new THREE.Quaternion().setFromEuler(_e));
    }
    // Schritte (leise, nach Entfernung)
    const n = Math.floor(w.dist / (CYCLE / 2));
    if (n !== w.stepN) { w.stepN = n; const d = this.app.player ? this.app.player.pos.distanceTo(w.pos) : 99, v = .3 * (1 - d / 14); if (v > .03 && (this.app.timeScale || 1) <= 1) this.app.audio?.play('step', { vol: v, pos: w.pos }); }
    w.turning = false;
  }
  // ---------- Bewegung ----------
  _front(w, d = .6, out = new THREE.Vector3()) { return out.set(w.pos.x + Math.sin(w.heading) * d, 0, w.pos.z + Math.cos(w.heading) * d); }
  _blocked(w) {
    const fx = Math.sin(w.heading), fz = Math.cos(w.heading), others = this.workers.filter(o => o !== w).map(o => ({ p: o.pos, o }));
    if (this.app.player) others.push({ p: this.app.player.pos, o: null });
    for (const { p, o } of others) {
      const dx = p.x - w.pos.x, dz = p.z - w.pos.z, d = Math.hypot(dx, dz); if (d > 1.2 || d < 1e-4) continue;
      if ((dx * fx + dz * fz) / d < .55) continue;
      if (d < (o ? .85 : 1.0)) return o || 'player';
    }
    return null;
  }
  _move(w, dt) {
    w.speedNow = 0;
    if (!w.path) return;
    const last = w.pi >= w.path.length - 1, tg = w.path[Math.min(w.pi, w.path.length - 1)];
    const dx = tg.x - w.pos.x, dz = tg.z - w.pos.z, d = Math.hypot(dx, dz);
    if (last && d <= w.stop) {
      if (w.detour) {           // Ausweichplatz erreicht: kurz warten, dann neu zum Ziel
        w.detour.hold -= dt; if (w.detour.hold > 0) return;
        const goal = w.detour.goal; w.detour = null; w.path = this.nav.path(w.pos, goal) || [goal]; w.pi = 0; w.stop = w.detour0 ?? .08; return;
      }
      w.path = null; w.arrived = true; return;
    }
    if (!last && d < .16) { w.pi++; return; }
    const dh = wrap(Math.atan2(dx, dz) - w.heading), turn = clamp(dh, -TURN * dt, TURN * dt);
    w.heading = wrap(w.heading + turn); if (Math.abs(turn) > 1e-4) { w.dist += Math.abs(turn) * .2; w.turning = true; }
    const c = Math.cos(dh); let v = w.speed * (c > .7 ? (c - .7) / .3 : 0);   // > 45° daneben: erst auf der Stelle drehen
    if (last) v *= clamp(d / .7 + .25, .25, 1);
    if (w.case) v *= .75; else if (w.carry.length) v *= .92;
    // Luxusauto voraus (cars.js): geparkt → außen herum (Umweg um den Umriss), fahrend/besetzt → warten (nie hindurch, auch nicht nach Wartezeit)
    const Cs = this.app.cars, fr = Cs?.list?.length ? this._front(w, .55) : null, car = fr ? Cs.blocks(fr.x, fr.z, .22) : null;
    if (car) {
      w.carT = (w.carT || 0) + dt;
      if (car.rest && car.by == null && w.carT > .2) {
        let k = w.pi; while (k < w.path.length - 1 && Cs.blocks(w.path[k].x, w.path[k].z, .5) === car) k++;
        const pts = Cs.detour(car, w.pos, w.path[k]);
        if (pts?.length) { w.path = [...pts, ...w.path.slice(k)]; w.pi = 0; w.carT = 0; return; }
      }
      w.speedNow = 0; w.blockedBy = 'car'; return;
    }
    w.carT = 0;
    const blk = w.ghostT > 0 ? null : this._blocked(w); w.blockedBy = blk;
    if (blk) {
      v = 0; w.waitT += dt;
      // Gegenverkehr: der Jüngere tritt zur Seite oder weicht an eine breite Stelle aus; sonst nach gut 2 s vorbeigehen
      const mutual = blk !== 'player' && blk.blockedBy === w && w.id > blk.id;
      if (!w.tried && ((mutual && w.waitT > .3) || w.waitT > 1.1)) { w.tried = true; if (!this._sidestep(w) && mutual) this._retreat(w, blk); }
      if (w.waitT > 2.2) { w.ghostT = 1.6; w.waitT = 0; w.tried = false; }
      // Ziel ist von jemandem belegt, der dort arbeitet: daneben gilt als angekommen
      if (w.goal && !w.detour && w.pos.distanceTo(w.goal) < 1.4 && (blk === 'player' ? this.app.player.pos : blk.pos).distanceTo(w.goal) < 1.0 && w.waitT > .8) { w.path = null; w.arrived = true; }
      return;
    }
    w.ghostT = (w.ghostT || 0) - dt; w.tried = false;
    w.waitT = 0;
    w.pos.x += Math.sin(w.heading) * v * dt; w.pos.z += Math.cos(w.heading) * v * dt; w.dist += v * dt; w.speedNow = v;
  }
  _sidestep(w) {
    const rx = -Math.cos(w.heading), rz = Math.sin(w.heading);
    for (const s of [.8, -.8, .5, -.5]) {
      const p = new THREE.Vector3(w.pos.x + rx * s + Math.sin(w.heading) * .1, 0, w.pos.z + rz * s + Math.cos(w.heading) * .1);
      if (!this.nav.free(p, .26) || !this.nav.clearExact(w.pos, p, .2)) continue;
      const rest = w.goal ? this.nav.path(p, w.goal) : null; if (!rest) continue;      // vom Ausweichpunkt neu planen
      w.path = [p, ...rest]; w.pi = 0; return true;
    }
    return false;
  }
  // stuckT: ohne Fortschritt auf dem aktuellen Weg; np: ohne Fortschritt, solange die Figur irgendwohin will (für Tests)
  // Enger Gang, Gegenverkehr: zu einer breiten Stelle abseits ausweichen, warten, dann neu planen
  _retreat(w, blk) {
    const g = this.nav.grid; if (!g || !w.goal || w.detour) return false;
    const bp = blk === 'player' ? this.app.player.pos : blk.pos, cands = [];
    for (let dz = -8; dz <= 8; dz++) for (let dx = -8; dx <= 8; dx++) {
      const c = this.nav._cell(w.pos.x + dx * .4, w.pos.z + dz * .4); if (c < 0 || !g.s[c] || g.near[c]) continue;
      const p = this.nav._center(c), d = p.distanceTo(_v.set(w.pos.x, 0, w.pos.z)), db = p.distanceTo(_w.set(bp.x, 0, bp.z));
      if (db < 1.6 || d < .4) continue;
      const tow = ((p.x - w.pos.x) * (bp.x - w.pos.x) + (p.z - w.pos.z) * (bp.z - w.pos.z)) / Math.max(1e-3, d * Math.hypot(bp.x - w.pos.x, bp.z - w.pos.z));
      if (tow > .3) continue;                     // nicht auf den anderen zu
      if (this.workers.some(o => o !== w && o.pos.distanceTo(p) < 1)) continue;
      cands.push({ p, d });
    }
    cands.sort((a, b) => a.d - b.d);
    for (const { p } of cands.slice(0, 6)) {
      const path = this.nav.path(w.pos, p); if (!path) continue;
      w.detour = { goal: w.goal.clone(), hold: 1.4 }; w.detour0 = w.stop; w.path = path; w.pi = 0; w.stop = .1; w.waitT = 0; return true;
    }
    return false;
  }
  _stuck(w, dt) {
    if (!w.inGo) { w.np = 0; w.npP = w.pos.clone(); }
    else { if (!w.npP || w.pos.distanceTo(w.npP) > .25) { w.npP = w.pos.clone(); w.np = 0; } else w.np += dt; this.stats.maxStuck = Math.max(this.stats.maxStuck, w.np); }
    if (!w.path) { w.stuckT = 0; w.lastP.copy(w.pos); return; }
    if (w.pos.distanceTo(w.lastP) > .25) { w.lastP.copy(w.pos); w.stuckT = 0; } else w.stuckT += dt;
  }
  // Gehen (Generator): true = angekommen. ok() = Ziel noch gültig?
  *_go(w, p, { stop = .08, face = null, ok = null } = {}) {
    let goal = new THREE.Vector3(p.x, 0, p.z);
    // Ziel liegt in Möbeln/Zaun (z. B. Ware am Geländer): nächster freier Punkt, dort ganz hin
    if (!this.nav.free(goal, .22)) { const q = this.nav.nearFree(goal, .24, 1.6); if (!q) return false; goal = q; stop = .08; }
    w.inGo = true;
    try { yield* this._goInner(w, goal, stop, ok); } finally { w.inGo = false; }
    const done = w.arrived; w.arrived = false; w.path = null; w.goal = null;
    if (!done) return false;
    if (face) yield* this._face(w, face);
    return true;
  }
  *_goInner(w, goal, stop, ok) {
    for (let tries = 0; tries < 3 && !w.arrived; tries++) {
      const path = this.nav.path(w.pos, goal); if (!path) break;
      Object.assign(w, { path, pi: 0, stop, arrived: false, goal, stuckT: 0, detour: null }); w.lastP.copy(w.pos);
      while (w.path) {
        yield;
        if (ok && !ok()) { w.path = null; w.arrived = false; return; }
        if (w.stuckT > 4) { w.path = null; break; }
        if (w.waitT > 6) { w.path = null; break; }
      }
    }
  }
  *_face(w, p) {
    for (let i = 0; i < 90; i++) {
      const dh = wrap(Math.atan2(p.x - w.pos.x, p.z - w.pos.z) - w.heading); if (Math.abs(dh) < .05) break;
      const turn = clamp(dh, -TURN * w.dt, TURN * w.dt); w.heading = wrap(w.heading + turn); w.dist += Math.abs(turn) * .2; w.turning = true;
      yield;
    }
  }
  *_act(w, kind, dur, opt = {}) {
    w.act = { kind, t: 0, dur, ...opt };
    while (w.act.t < dur) { yield; w.act.t += w.dt; }
    w.act = null;
  }
  // ---------- Reservierungen ----------
  _res(key, w) { const o = this.res.get(key); if (o && o !== w) return false; this.res.set(key, w); return true; }
  _isRes(key, w) { const o = this.res.get(key); if (o && o !== w) return true; return key[0] === 'i' && !!this.app.automation?.busyIt?.has(+key.slice(1)); }   // auch Automaten-Reservierung
  _unres(key) { this.res.delete(key); }
  _release(w) {
    for (const [k, o] of [...this.res]) if (o === w) this.res.delete(k);
    for (const [s, m] of this.slotIn) { m.delete(w); if (!m.size) this.slotIn.delete(s); }
  }
  // ---------- Ware ----------
  _isFree(it) { return this.app.items.map.get(it.id) === it && it.state === 'free'; }
  _settled(it) { const b = it.body; if (!b) return false; if (b.isSleeping()) return true; const v = b.linvel(); return Math.hypot(v.x, v.y, v.z) < .15; }
  _take(w, it) { this.app.items.stash(it, 'staff', { who: w.id }); this.loose.delete(it.id); w.carry.push(it); this._carryView(w); this.app.audio?.play('pick', { vol: .4 }); }
  _fromCarry(w, it) { const i = w.carry.indexOf(it); if (i >= 0) w.carry.splice(i, 1); this._carryView(w); }
  _dropItem(w, it, i = 0) {
    const f = footprint(it.key), q = restQuat(it.key, w.heading + (i % 3 - 1) * .3);
    let p = this._front(w, .55 + (i % 2) * .2); if (!this.nav.free(p, .12)) p = w.pos.clone();
    p.y = .05 + f.fh / 2 + Math.floor(i / 2) * (f.fh + .02); p.x += (i % 3 - 1) * .12;
    this.app.items.free(it, p.sub(it.K.center.clone().applyQuaternion(q)), q);
    this.loose.add(it.id);
  }
  _dropAll(w) {
    w.carry.forEach((it, i) => { if (it.state === 'staff') this._dropItem(w, it, i); }); w.carry = []; this._carryView(w);
    if (w.case) this._dropCase(w);
  }
  _dropCase(w) {
    const C = w.case; if (!C) return; w.case = null;
    let p = this._front(w, .95); if (!this.nav.free(p, .3)) p = w.pos.clone(); p.y = .03;
    this.app.scene.attach(C.obj); this.app.cases.drop(C, p, _q.setFromAxisAngle(UP, w.heading).clone());
  }
  // Fächer (zones.js): passendes Fach für Ware wählen → {id, m (wie viele passen)}
  _incoming(id, w) { const m = this.slotIn.get(id); if (!m) return []; const out = []; for (const [o, keys] of m) if (o !== w) out.push(...keys); return out; }
  _chooseSlot(key, mods, its, w, nearP = null) {
    const Z = this.app.zones; if (!Z?.slots) return null;
    const k = slotKind(key, mods), out = [], benches = this.app.stations.benches, isKit = key.startsWith('k:') || key.startsWith('p:');
    for (const s of Z.slots()) {
      if (s.label && s.label !== k) continue;
      const inS = Z.itemsIn(s), same = inS.filter(x => slotKind(x.key, x.mods) === k).length;
      if (!s.label && inS.length > same) continue;              // nicht in fremde Fächer mischen
      if (this.slotIn.get(s.id) && [...this.slotIn.get(s.id).keys()].some(o => o !== w && o.slotKind?.[s.id] !== k)) continue;
      const keys = inS.map(x => x.key).concat(this._incoming(s.id, w));
      let m = 0; for (let n = its.length; n >= 1; n--) if (pack(keys.concat(its.slice(0, n).map(x => x.key)), s.area).top <= s.area.h + .02) { m = n; break; }
      if (!m) continue;
      let d = (nearP || w.pos).distanceTo(s.p);
      if (isKit && benches.length) d = Math.min(...benches.map(b => b.st.obj.position.distanceTo(s.p)));
      out.push({ id: s.id, m, score: (s.label === k ? 0 : same ? 100 : 200) + d - m * .5 });
    }
    out.sort((a, b) => a.score - b.score); return out[0] || null;
  }
  _slotStand(s) {
    const p = this.nav.approach(s.p, s.front, s.area.d / 2 + .3, 2.2);
    return p;
  }
  // Bedarf offener Aufträge je Warenart minus Bestand in Fächern, an Werkbänken und unterwegs
  _need() {
    const app = this.app, need = new Map(), add = (k, n) => need.set(k, (need.get(k) || 0) + n);
    for (const c of app.eco.contracts()) {
      if (c.status !== 'open') continue;
      const C = app.cases.ofContract(c.id), items = C && C.state === 'world' && !C.sealed ? app.cases.itemsIn(C).map(it => ({ key: it.key, mods: it.mods })) : [];
      for (const r of app.eco.remaining(c.id, items)) add(kindId(r.key, r.mods), r.qty);
    }
    for (const [k, n] of Object.entries(app.zones?.stock?.() || {})) add(k, -n);
    for (const w of this.workers) for (const it of w.carry) add(kindId(it.key, it.mods), -1);
    for (const b of app.stations.benches) { for (const x of app.stations.hung(b)) add(kindId(x.key, x.mods), -1); if (b.asm) add('w:' + b.asm.wid, -1); }
    return need;
  }
  // Bau-Bedarf je Waffe (wid) für den Monteur (Leon 03.12.2026: nur für offene Aufträge bauen, keine Überproduktion):
  // offene Auftragsmengen (auch mit Mods) minus fertige Waffen (Lager, Werkbank-Lochwand, getragen, im Auftragskorb), minus schlichte
  // Waffen derselben Art als Vorrat zum Nachrüsten, minus alles schon in Arbeit: Montage, offenes Tablett, Tabletts in den Fächern,
  // Teile auf der Ablage, Montageautomat – und Bausätze, die ein anderer Monteur gerade holt (w.buildWid = Reservierung).
  _buildNeed(w) {
    const app = this.app, dem = new Map(), add = (wid, n) => dem.set(wid, (dem.get(wid) || 0) + n);
    for (const [k, n] of this._need()) {
      if (!k.startsWith('w:') || !n) continue;
      const wid = k.slice(2).split('|')[0];
      if (n > 0) add(wid, n); else if (!k.includes('|')) add(wid, n);   // überzählige schlichte Waffe: lässt sich für den Auftrag nachrüsten
    }
    for (const b of app.stations.benches) {
      if (b.cur && !b.cur.used && !b.asm) add(b.cur.wid, -1);
      for (const it of b.bays || []) if (it?.key?.startsWith('k:')) add(it.key.slice(2), -1);
      if (b.parts && !b.asm) add(b.parts.wid, -1);
    }
    for (const wid of [...dem.keys()]) add(wid, -(app.automation?.asmPending?.(wid) || 0));
    for (const o of this.workers) if (o !== w && o.buildWid) add(o.buildWid, -1);
    return dem;
  }
  // offenes Tablett dieser Waffe zusammenbauen? Bedarf aus Aufträgen, abzüglich laufender Montagen; Tabletts an den Werkbänken
  // (Platte + Fächer) zählen _buildNeed als vorhanden ab – hier zurückrechnen: gebraucht, solange der Bedarf ohne sie > 0 ist
  _curWanted(w, wid) {
    const S = this.app.stations; let mine = 0;
    for (const b of S.benches) { if (b.cur && !b.cur.used && !b.asm && b.cur.wid === wid) mine++; for (const it of b.bays || []) if (it?.key === 'k:' + wid) mine++; }
    return (this._buildNeed(w).get(wid) || 0) + mine > 0;
  }
  // nur für Aufträge bauen? (Laptop › Personal › Monteur; Standard an)
  _ordersOnly() { return this.app.eco.rules?.().fitter?.orders !== false; }
  // freie Ware im Fach (nicht reserviert)
  _slotItems(id, k, w) { return (this.app.zones.itemsIn(id) || []).filter(it => kindId(it.key, it.mods) === k && !this._isRes('i' + it.id, w)); }
  _findInSlots(key, mods, w) {
    for (const id of this.app.zones.findFor(key, mods)) { const its = this._slotItems(id, kindId(key, mods), w); if (its.length) return { id, its }; }
    return null;
  }
  // ---------- Aufgaben ----------
  _plan(w) {
    if (w.role === 'chemist') return this._planChemist(w);   // Laborant bleibt im Labor (keine Erweiterungen)
    if (w.carry.length || w.case) return { kind: 'putaway', gen: this._jobPutAway(w) };
    for (const x of this.ext) { const j = x.pre?.(w); if (j) return j; }
    const f = { stocker: this._planStocker, fitter: this._planFitter, packer: this._planPacker, trucker: this._planTrucker }[w.role];
    return (f ? f.call(this, w) : null) || this._planPost(w);
  }
  _planPost(w) { if (w.jobKind !== 'idle') return null; for (const x of this.ext) { const j = x.post?.(w); if (j) return j; } return null; }   // nur aus der Pause heraus
  _setJob(w, kind, gen) {
    if (w.job) { try { w.job.return(); } catch (e) { /* egal */ } }
    this._release(w); w.buildWid = null; w.act = null; w.path = null; w.arrived = false; w.goal = null; w.detour = null;
    w.job = gen || null; w.jobKind = gen ? kind : null;
    if (kind !== 'strike') this._setBubble(w, w.note === 'noSlot' ? this.app.t('staff.bubble.noSlot') : '');
  }
  // Lagerist: Haufen am Abladeplatz → Fach
  _padItems(w) {
    const pad = this.app.world.spots.spot_pad, r = +(pad?.ud?.r || 2.5) + .3, out = [];
    // Großlieferung per Lieferwagen (bulk.js): Ware auf den Lieferpaletten im Hof räumt der Lagerist ebenfalls ein
    const dels = (this.app.vehicles?.pallets || []).filter(P => P.del && P.body && !P.truck).map(P => P.obj.position);
    const onDel = it => dels.some(q => Math.abs(it.pose.p.x - q.x) < .75 && Math.abs(it.pose.p.z - q.z) < .75 && it.pose.p.y < 2.2);
    for (const it of this.app.items.map.values()) {
      if (it.state !== 'free' || this._isRes('i' + it.id, w) || this.app.tote?.holds(it) || this.app.woodcrate?.holds(it)) continue;   // Sammelkiste/Holzkiste gehört dem Spieler
      const onPad = pad && Math.hypot(it.pose.p.x - pad.p.x, it.pose.p.z - pad.p.z) < r && it.pose.p.y < 1.2;
      if ((onPad || this.loose.has(it.id) || onDel(it)) && this._settled(it)) out.push(it);
    }
    return out;
  }
  _planStocker(w) {
    const pile = this._padItems(w).filter(it => !this.ext.some(x => x.owns?.(it))); if (!pile.length) { w.note = null; return null; }
    const groups = new Map(); for (const it of pile) { const k = slotKind(it.key, it.mods); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(it); }   // Teile einer Waffe zusammen
    const isK = k => k.startsWith('k:') || k.startsWith('p:'), order = [...groups.entries()].sort((a, b) => (isK(b[0]) - isK(a[0])) || (b[1].length - a[1].length));
    for (const [, its] of order) {
      its.sort((a, b) => a.pose.p.distanceTo(w.pos) - b.pose.p.distanceTo(w.pos));
      const take = []; let wt = 0; for (const it of its) { const h = kindOf(it.key).hand; if (wt + h > CAP) break; wt += h; take.push(it); }
      if (!take.length) continue;
      const ch = this._chooseSlot(take[0].key, take[0].mods, take, w, its[0].pose.p); if (!ch) continue;
      const list = take.slice(0, ch.m); for (const it of list) this._res('i' + it.id, w);
      w.note = null; return { kind: 'stock', gen: this._jobStock(w, list, ch.id) };
    }
    w.note = 'noSlot'; return null;
  }
  *_jobStock(w, list, slotId) {
    w.task = 'stock'; w.taskArg = itemName(this.app.t, list[0]);
    yield* this._collect(w, list);
    if (!w.carry.length) return;
    yield* this._store(w, slotId);
  }
  // Teile einsammeln (vom Boden oder aus einem Fach)
  *_collect(w, list, slot = null) {
    let stood = false;
    for (const it of list) {
      if (!this._isFree(it)) { this._unres('i' + it.id); continue; }
      const p0 = it.pose.p.clone(), ok = () => this._isFree(it) && it.pose.p.distanceTo(p0) < .5;
      if (slot) {
        if (!stood) { const st = this._slotStand(slot); if (!st || !(yield* this._go(w, st, { face: slot.p, ok }))) { this._unres('i' + it.id); continue; } stood = true; }
      } else if (!(yield* this._go(w, p0, { stop: .55, face: p0, ok }))) { this._unres('i' + it.id); continue; }
      const h = it.pose.p.y;
      yield* this._act(w, 'bend', slot ? .26 : .34, { h: slot ? h + .1 : h });
      if (!ok()) { this._unres('i' + it.id); continue; }
      this._take(w, it); this._unres('i' + it.id);
    }
  }
  // Getragene Ware in Fächer räumen (prefId: vorgeplantes Fach)
  *_store(w, prefId = null) {
    w.task = w.task === 'stock' ? 'stock' : 'store';
    for (let tries = 0; tries < 5 && w.carry.length; tries++) {
      const it0 = w.carry[0], ch = tries === 0 && prefId ? { id: prefId } : this._chooseSlot(it0.key, it0.mods, w.carry, w);
      if (!ch) break;
      const keys = w.carry.map(x => x.key); (this.slotIn.get(ch.id) || this.slotIn.set(ch.id, new Map()).get(ch.id)).set(w, keys);
      (w.slotKind ||= {})[ch.id] = slotKind(it0.key, it0.mods);
      const s = this.app.zones.slot(ch.id), st = s && this._slotStand(s);
      if (!st || !(yield* this._go(w, st, { face: s.p }))) { this.slotIn.get(ch.id)?.delete(w); continue; }
      while (w.carry.length) {
        const it = w.carry[w.carry.length - 1];
        yield* this._act(w, 'reach', .24, { h: s.p.y + .12 });
        this._fromCarry(w, it);
        if (!this.app.zones.placeInto(ch.id, it)) { w.carry.push(it); this._carryView(w); break; }
        this.app.audio?.play('put', { vol: .35 });
      }
      this.slotIn.get(ch.id)?.delete(w);
    }
    if (w.carry.length) {          // kein Platz mehr: sichtbar melden und vor sich ablegen
      w.note = 'noSlot'; this._setBubble(w, this.app.t('staff.bubble.noSlot'));
      yield* this._act(w, 'bend', .4, { h: .2 }); this._dropAll(w);
    }
  }
  *_jobPutAway(w) {
    w.task = 'putaway';
    if (w.case) { yield* this._act(w, 'bend', .4, { h: .3 }); this._dropCase(w); }
    if (w.carry.length) yield* this._store(w);
  }
  // Monteur
  _modsFor(wpn) {
    const need = this._need(), own = kindId(wpn.key, wpn.mods);
    if ((need.get(own) || 0) > 0) return [];
    for (const [k, n] of need) {
      if (n <= 0 || !k.startsWith(wpn.key + '|')) continue;
      const mods = k.slice(wpn.key.length + 1).split(',');
      if (!wpn.mods.every(m => mods.includes(m))) continue;
      const add = mods.filter(m => !wpn.mods.includes(m));
      if (add.length && add.every(m => fitsMod(wpn.key.slice(2), m) && this._findInSlots('m:' + m, [], null))) return add;
    }
    return [];
  }
  _planFitter(w) {
    const S = this.app.stations, now = this.app.time;
    // offenes Tablett: E halten – „nur für Aufträge“: nur, wenn ein Auftrag diese Waffe braucht (sonst baute er alle Tabletts aus den Fächern
    // nacheinander zusammen und räumte die Waffen weg: Leon 03.12.2026 „Bausatz-Tabletts sind wirklich weg“); laufende Montage wird fertig
    const curOk = b => b.asm || !this._ordersOnly() || this._curWanted(w, b.cur.wid);
    for (const b of S.benches) if ((b.asm || (b.cur && !b.cur.used)) && curOk(b) && !this._isRes('b' + b.idx, w)) { this._res('b' + b.idx, w); return { kind: 'build', gen: this._jobBench(w, b, null) }; }
    for (const b of S.benches) if (b.mounted && !b.asm && !this._isRes('b' + b.idx, w) && !(b.staffCool > now)) { this._res('b' + b.idx, w); return { kind: 'finish', gen: this._jobBench(w, b, null) }; }
    const b = S.benches.find(x => !x.asm && !x.mounted && (!x.cur || S.freeBay(x) >= 0) && !this._isRes('b' + x.idx, w)); if (!b) return null;   // Platte oder ein Fach frei für ein Tablett
    // Waffe aus dem Regal nachrüsten, wenn ein Auftrag sie mit Mods braucht
    const need = this._need();
    for (const [k, n] of need) {
      if (n <= 0 || !k.startsWith('w:') || !k.includes('|')) continue;
      const [key, ms] = k.split('|'), want = ms.split(',');
      for (const s of this.app.zones.slots()) {
        const it = this.app.zones.itemsIn(s).find(x => x.key === key && !this._isRes('i' + x.id, w) && x.mods.every(m => want.includes(m)) && x.mods.length < want.length && (need.get(kindId(x.key, x.mods)) || 0) <= 0);
        if (!it) continue;
        if (!want.filter(m => !it.mods.includes(m)).every(m => this._findInSlots('m:' + m, [], w))) continue;
        this._res('b' + b.idx, w); this._res('i' + it.id, w);
        return { kind: 'mod', gen: this._jobBench(w, b, { it, slot: s }) };
      }
    }
    // Bausatz: aus einem Fach (gebraucht zuerst), notfalls vom Abladeplatz
    // … oder ein vollständiger Satz Einzelteile (Bausätze kommen lose aus dem Schacht); Teile, die schon auf der Ablage liegen, ergänzen
    // Nur für Aufträge (Standard): nur Waffen mit Bau-Bedarf; Teile, die schon auf der Ablage liegen, werden fertig montiert (Arbeit läuft schon)
    const only = this._ordersOnly(), dem = only ? this._buildNeed(w) : null, wanted = wid => !only || (dem.get(wid) || 0) > 0 || b.parts?.wid === wid;
    if (only && !b.parts && ![...dem.values()].some(n => n > 0)) return null;
    let best = null;
    const consider = (its, s, wid) => { if (!wanted(wid)) return; const sc = (need.get('w:' + wid) > 0 ? 0 : 50) + its[0].pose.p.distanceTo(b.st.obj.position); if (!best || sc < best.sc) best = { its, s, sc, wid }; };
    const free = it => !this._isRes('i' + it.id, w);
    const sets = (its, s) => {
      if (b.parts) { const want = partsOf(b.parts.wid).filter(x => !b.parts.have.includes(x)), got = want.map(x => its.find(it => it.key === partKey(b.parts.wid, x) && free(it))); if (got.every(Boolean)) consider(got, s, b.parts.wid); return; }
      for (const set of partSets(its.filter(free))) consider(set.items, s, set.wid);
    };
    for (const s of this.app.zones.slots()) { const its = this.app.zones.itemsIn(s); if (!b.parts) for (const it of its) if (it.key.startsWith('k:') && free(it)) consider([it], s, it.key.slice(2)); sets(its, s); }
    if (!best) { const pad = this._padItems(w); if (!b.parts) for (const it of pad) if (it.key.startsWith('k:')) consider([it], null, it.key.slice(2)); sets(pad, null); }
    if (!best) {   // Satz über mehrere Fächer/Abladeplatz verteilt (ein Fach fasst nicht alle Teile) → Fach für Fach einsammeln
      const all = [], where = new Map();
      for (const s of this.app.zones.slots()) for (const it of this.app.zones.itemsIn(s)) if (it.key.startsWith('p:') && free(it)) { all.push(it); where.set(it, s); }
      for (const it of this._padItems(w)) if (it.key.startsWith('p:')) { all.push(it); where.set(it, null); }
      let its = null;
      if (b.parts) { const got = partsOf(b.parts.wid).filter(x => !b.parts.have.includes(x)).map(x => all.find(it => it.key === partKey(b.parts.wid, x))); if (got.every(Boolean)) its = got; }
      else { const set = partSets(all).find(x => wanted(x.wid)); if (set) { its = set.items; best = { wid: set.wid }; } }
      if (its) best = { its, s: null, where, sc: 0, wid: b.parts?.wid || best?.wid };
    }
    if (!best) return null;
    this._res('b' + b.idx, w); for (const it of best.its) this._res('i' + it.id, w);
    return { kind: 'build', wid: b.parts ? null : best.wid, gen: this._jobBench(w, b, { its: best.its, it: best.its[0], slot: best.s, where: best.where, kit: true }) };
  }
  _benchStand(b) { return this.nav.approach(b.st.obj.position, _v.set(0, 0, 1).applyQuaternion(b.st.obj.quaternion).clone(), .62, 2.2); }
  *_jobBench(w, b, src) {
    const S = this.app.stations, vise = () => this.app.world.markWorld(b.st, 'm_vise').p.clone();
    const stand = this._benchStand(b); if (!stand) return;
    if (src) {                                   // Bausatz/Waffe holen
      w.task = src.kit ? 'fetch' : 'mod'; w.taskArg = itemName(this.app.t, src.it.key.startsWith('p:') ? { key: 'p:' + src.it.key.slice(2).split('.')[0], mods: [] } : src.it);
      if (src.where) {   // Teile aus mehreren Fächern: je Fach einmal hinstellen
        const groups = new Map(); for (const it of src.its) { const sl = src.where.get(it) ?? null; (groups.get(sl) || groups.set(sl, []).get(sl)).push(it); }
        for (const [sl, list] of groups) yield* this._collect(w, list, sl);
      } else yield* this._collect(w, src.its || [src.it], src.slot);
      if (!w.carry.length) return;
      const room = () => src.it.key.startsWith('k:') ? !b.cur || S.freeBay(b) >= 0 : !b.asm && (src.it.key.startsWith('p:') || !b.mounted);
      if (!(yield* this._go(w, stand, { face: vise(), ok: room }))) return;
      const it = w.carry[0];
      yield* this._act(w, 'reach', .3, { h: .95 });
      w.buildWid = null;   // Bausatz/Teile liegen gleich an der Werkbank und zählen dort als „in Arbeit“
      if (!room()) return;
      if (it.key.startsWith('p:')) {   // Teile einzeln auf die Ablage; der letzte startet die Montage
        for (const p of [...w.carry]) { if (!p.key.startsWith('p:')) continue; const r = S.addPart(b, p, true); if (r.ok) { this._fromCarry(w, p); if (r.done) this.app.events?.('kit', { wid: r.wid, staff: true }); } }
        if (!b.asm) return;
      } else {
      this._fromCarry(w, it);
      if (src.kit && it.key.startsWith('k:')) { if (S.addTray(b, it)) this.app.events?.('kit', { wid: it.key.slice(2), staff: true }); else { w.carry.push(it); return; } }
      else S.mount(b, it);
      }
    } else if (!(yield* this._go(w, stand, { face: vise() }))) return;
    // montieren
    // Tablett zusammenbauen: der Monteur hält E (b.hold), bis die Waffe an der Lochwand hängt – eine Waffe je Auftrag, danach einräumen
    if (b.asm || (b.cur && !b.cur.used && (!this._ordersOnly() || this._curWanted(w, b.cur.wid)))) {
      const wid = (b.asm || b.cur).wid;
      w.task = 'build'; w.taskArg = itemName(this.app.t, { key: 'w:' + wid, mods: [] });
      let started = !!b.asm, guard = 0;
      while (b.asm || (!started && b.cur && !b.cur.used)) {
        if (!w.act || (w.act.kind !== 'screw' && w.act.kind !== 'hammer')) w.act = { kind: (b.asm?.step || 0) % 3 === 2 ? 'hammer' : 'screw', t: 0, dur: 1e9 };
        b.hold = .2; yield; w.act.t += w.dt; guard += w.dt; if (b.asm) { started = true; w.act.kind = b.asm.step % 3 === 2 ? 'hammer' : 'screw'; }
        if (w.pos.distanceTo(stand) > 1.5 || guard > 60) break;
      }
      w.act = null;
    }
    // Mods nach Auftrag anbauen
    for (let n = 0; n < 4; n++) {
      const wpn = b.mounted; if (!wpn || b.asm) return;
      const add = this._modsFor(wpn); if (!add.length) break;
      const src2 = this._findInSlots('m:' + add[0], [], w); if (!src2) break;
      const mod = src2.its[0]; this._res('i' + mod.id, w);
      w.task = 'mod'; w.taskArg = this.app.t('mod.' + add[0]);
      yield* this._collect(w, [mod], this.app.zones.slot(src2.id));
      if (!w.carry.includes(mod)) return;
      if (!(yield* this._go(w, stand, { face: vise() }))) return;
      if (!S.isHung(b, wpn)) return;
      yield* this._act(w, 'screw', .9);
      if (!S.isHung(b, wpn)) return;
      this._fromCarry(w, mod);
      if (S.attachMod(b, mod, wpn)) this.app.items.remove(mod); else w.carry.push(mod);
    }
    // fertige Waffe einräumen
    const wpn = b.mounted; if (!wpn || b.asm) return;
    const ch = this._chooseSlot(wpn.key, wpn.mods, [wpn], w);
    if (!ch) {
      const wall = S.walls.find(x => x.st); if (wall && kindOf(wpn.key).t === 'w') {
        w.task = 'store'; yield* this._act(w, 'reach', .3, { h: 1.0 }); if (!S.isHung(b, wpn)) return;
        S.unhang(wpn); this._take(w, wpn);
        const p = this.app.world.markWorld(wall.st, 'hook_0').p, st = this.nav.approach(wall.st.obj.position, _v.set(0, 0, 1).applyQuaternion(wall.st.obj.quaternion).clone(), .5, 2.2);
        if (st && (yield* this._go(w, st, { face: p }))) { yield* this._act(w, 'reach', .3, { h: 1.3 }); this._fromCarry(w, wpn); if (!S.hang(wall, wpn)) w.carry.push(wpn); }
        return;
      }
      b.staffCool = this.app.time + 20; w.note = 'noSlot'; return;
    }
    w.task = 'store'; w.taskArg = itemName(this.app.t, wpn);
    yield* this._act(w, 'reach', .3, { h: 1.0 });
    if (!S.isHung(b, wpn)) return;
    S.unhang(wpn); this._take(w, wpn);
    this._unres('b' + b.idx);
    yield* this._store(w, ch.id);
  }
  // Packer
  _caseStand(C) {
    const p = C.obj.position, f = _v.set(0, 0, 1).applyQuaternion(C.obj.quaternion).clone(), r = new THREE.Vector3(f.z, 0, -f.x);
    for (const d of [f, r, r.clone().negate(), f.clone().negate()]) { const s = this.nav.approach(p, d, .78, 2.4); if (s) return s; }
    return null;
  }
  _planPacker(w) {
    const app = this.app;
    for (const C of app.cases.all()) {
      if (C.state !== 'world' || C.sealed || C.carried || this._isRes('c' + C.id, w)) continue;
      const c = app.eco.contract(C.cid); if (!c || c.status !== 'open') continue;
      if (app.automation?.pbs?.some(P => P.i === c.station)) continue;   // dort packt der Roboter – nicht doppelt befüllen
      const st = app.cases.status(C); if (st.extra.length) { app.cases.ejectExtras(C); continue; }
      if (st.done) { this._res('c' + C.id, w); return { kind: 'seal', gen: this._jobPack(w, C, null, []) }; }
      for (const r of st.rem) {
        const k = kindId(r.key, r.mods);
        for (const id of app.zones.findFor(r.key, r.mods)) {
          const its = this._slotItems(id, k, w), take = []; let wt = 0;
          for (const it of its) { const h = kindOf(it.key).hand; if (take.length >= r.qty || wt + h > CAP) break; wt += h; take.push(it); }
          if (!take.length) continue;
          this._res('c' + C.id, w); for (const it of take) this._res('i' + it.id, w);
          return { kind: 'pack', gen: this._jobPack(w, C, app.zones.slot(id), take) };
        }
      }
    }
    return null;
  }
  *_jobPack(w, C, slot, list) {
    const app = this.app, valid = () => C.state === 'world' && !C.sealed && !C.carried && app.cases.list.get(C.id) === C && app.eco.contract(C.cid)?.status === 'open';
    if (list.length) { w.task = 'pack'; w.taskArg = itemName(app.t, list[0]); yield* this._collect(w, list, slot); if (!w.carry.length) return; }
    else w.task = 'seal';
    const stand = this._caseStand(C); if (!stand) return;
    if (!(yield* this._go(w, stand, { face: C.obj.position, ok: valid }))) return;
    while (w.carry.length) {
      if (!valid()) return;
      const it = w.carry[w.carry.length - 1], rem = app.cases.status(C).rem;
      if (!rem.some(r => kindId(r.key, r.mods) === kindId(it.key, it.mods))) break;   // inzwischen voll → Rest zurück ins Fach
      yield* this._act(w, 'reach', .26, { h: C.obj.position.y + .35 });
      if (!valid()) return;
      this._fromCarry(w, it);
      app.cases._lay(C, app.cases.itemsIn(C).concat(it)); app.audio?.play('put', { vol: .35 });
    }
    if (!valid()) return;
    app.cases.tidy(C);
    if (app.cases.status(C).done) {
      w.task = 'seal'; yield* this._act(w, 'reach', .45, { h: C.obj.position.y + .7 });
      if (valid() && app.cases.toggle(C).sealed) app.events?.('sealed', { C, staff: true });
    }
  }
  // Fahrer
  _trucksReady() {
    const eco = this.app.eco;
    return this.app.stations.trucks.filter(T => T?.obj && T.obj.visible && eco.S.trucks[T.i]?.status === 'dock' && eco.truckPhase(eco.S.trucks[T.i]).phase === 'dock');
  }
  _bedSlots(T) {
    const n = this.app.eco.truckCap(), names = Object.keys(T.marks || {}).filter(x => x.startsWith('bed_')).sort((a, b) => +a.split('_')[1] - +b.split('_')[1]).slice(0, n);
    T.obj.updateMatrixWorld(true);
    return names.map(nm => ({ nm, local: T.marks[nm].p, p: T.marks[nm].p.clone().applyMatrix4(T.obj.matrixWorld), q: T.obj.quaternion.clone().multiply(T.marks[nm].q) }));
  }
  _freeBed(T, w) {
    const on = this.app.cases.all().filter(C => C.state === 'world' && !C.carried);
    const xf = (this.app.automation?.loaders || []).map(L => L.xfer?.p1).filter(Boolean);   // Ziel des Verladebands
    return this._bedSlots(T).find(s => !this._isRes('bed' + T.i + s.nm, w) && !on.some(C => Math.hypot(C.obj.position.x - s.p.x, C.obj.position.z - s.p.z) < .6) && !xf.some(p => Math.hypot(p.x - s.p.x, p.z - s.p.z) < .6)) || null;
  }
  _onBed(C) { return this.app.stations.trucks.some(T => T?.obj && this.app.stations.casesOnBed(T).includes(C)); }
  _truckStand(T, local) {
    const S = this.app.stations, bb = S.bedBox(T), z = local ? local.z : (bb.min.z + bb.max.z) / 2;
    let minX = bb.min.x + .8; for (const b of (A.has('p_truck') ? A.colSplit('p_truck').body : [])) minX = Math.min(minX, b.c[0] - b.h[0]);
    const p = new THREE.Vector3(minX - .5, 0, z).applyMatrix4(T.obj.matrixWorld), back = new THREE.Vector3(-1, 0, 0).applyQuaternion(T.obj.quaternion);
    return this.nav.approach(p, back, 0, 2.5, .26);
  }
  _planTrucker(w) {
    const app = this.app, trucks = this._trucksReady(); if (!trucks.length) return null;
    const waiting = app.cases.all().filter(C => C.sealed && C.state === 'world' && !C.carried && !C.truck && C.body && !C.loader && !this._isRes('c' + C.id, w) && !this._onBed(C));
    for (const C of waiting) for (const T of trucks) { const s = this._freeBed(T, w); if (s) { this._res('c' + C.id, w); this._res('bed' + T.i + s.nm, w); return { kind: 'load', gen: this._jobLoad(w, C, T, s) }; } }
    const busy = this.workers.some(o => o !== w && o.role === 'trucker' && o.case);
    for (const T of trucks) {
      const on = app.stations.casesOnBed(T).filter(C => C.sealed);
      if (on.length && (on.length >= app.eco.truckCap() || (!waiting.length && !busy)) && !this._isRes('t' + T.i, w)) { this._res('t' + T.i, w); return { kind: 'dispatch', gen: this._jobDispatch(w, T) }; }
    }
    return null;
  }
  *_jobLoad(w, C, T, bed) {
    const app = this.app, eco = app.eco, ready = () => this._trucksReady().includes(T);
    w.task = 'load'; w.taskArg = '#' + String(C.cid).padStart(3, '0');
    const okC = () => C.sealed && C.state === 'world' && !C.carried && !!C.body && !C.loader && app.cases.list.get(C.id) === C;
    const dir = w.pos.clone().sub(C.obj.position); dir.y = 0; if (dir.lengthSq() < 1e-4) dir.set(1, 0, 0);
    const st = this.nav.approach(C.obj.position, dir, .85, 2.4) || this._caseStand(C); if (!st) return;
    if (!(yield* this._go(w, st, { face: C.obj.position, ok: okC }))) return;
    yield* this._act(w, 'bend', .4, { h: .5 });
    if (!okC() || !app.cases.pick(C)) return;
    w.case = C; w.obj.add(C.obj); C.obj.position.set(0, .58, .66); C.obj.quaternion.identity(); app.audio?.play('lift', { vol: .5 });
    this._unres('c' + C.id);
    for (let tries = 0; tries < 3; tries++) {
      if (!ready() || !this._freeBed(T, w)) { const alt = this._trucksReady().map(x => ({ T: x, s: this._freeBed(x, w) })).find(x => x.s); if (!alt) break; T = alt.T; bed = alt.s; this._res('bed' + T.i + bed.nm, w); }
      const stand = this._truckStand(T, bed.local); if (!stand) break;
      if (!(yield* this._go(w, stand, { face: bed.p, ok: () => ready() }))) continue;
      const s2 = this._bedSlots(T).find(x => x.nm === bed.nm) || bed;
      // auf die Pritsche schieben
      app.scene.attach(C.obj); const p0 = C.obj.position.clone(), q0 = C.obj.quaternion.clone(), p1 = s2.p.clone().add(new THREE.Vector3(0, .03, 0));
      w.act = { kind: 'push', t: 0, dur: .8 };
      while (w.act.t < .8) { yield; w.act.t += w.dt; const k = Math.min(1, w.act.t / .8), e = k * k * (3 - 2 * k); C.obj.position.lerpVectors(p0, p1, e); C.obj.position.y += Math.sin(Math.min(1, k * 1.6) * Math.PI / 2) * .15 * (1 - k); C.obj.quaternion.slerpQuaternions(q0, s2.q, e); }
      w.act = null; w.case = null;
      app.cases.drop(C, p1, s2.q); app.audio?.play('thud', { vol: .6 }); app.events?.('placeCase', { C, staff: true });
      return;
    }
    if (w.case === C) { yield* this._act(w, 'bend', .4, { h: .3 }); this._dropCase(w); }
    void eco;
  }
  *_jobDispatch(w, T) {
    const app = this.app; w.task = 'dispatch'; w.taskArg = String(T.i + 1);
    const stand = this._truckStand(T, null); if (!stand) return;
    if (!(yield* this._go(w, stand, { face: T.obj.position, ok: () => this._trucksReady().includes(T) }))) return;
    yield* this._act(w, 'wave', .9);
    if (!this._trucksReady().includes(T)) return;
    const r = app.stations.dispatch(T);
    if (r.ok) { app.ui?.toast(app.t('staff.toast.dispatched', { name: w.name, n: T.i + 1 }), 'good'); app.events?.('dispatched', { staff: true }); }
  }
  // Pausenecke
  // ---------- Laborant (Labor 2.0) ----------
  // Reihenfolge: Getragenes einräumen → Ernten → Pflege (ohne Bewässerung) → Stationen beladen und laufen lassen (ohne Minispiel,
  // feste Qualität, nie Prime) → abpacken (Taste halten) → lose Ware im Labor ins Laborregal. Quellen: lose Ware im Labor, Laborregale,
  // offenes Versteck; Hallenregale nur bei offener Geheimtür.
  _labOn() { const L = this.app.lab; return !!L?.avail?.(); }
  _inLab(p) { return !!this.app.lab?.inner?.containsPoint(_v.set(p.x, Math.max(.2, p.y), p.z)); }
  _labSlots() { return (this.app.zones?.xslots?.() || []).filter(s => !s.st.shop && /^lab_rack_/.test(s.st.spot.replace('spot_', ''))); }
  _stStand(st, d = .75) { return this.nav.approach(st.obj.position, _w.set(0, 0, 1).applyQuaternion(st.obj.quaternion).clone(), d, 2.4); }
  // freie Labor-Ware einer Art: lose im Labor (nicht im Fach, nicht im geschlossenen Versteck), in Laborregalen, Hallenregalen (Tür offen)
  _labSources(match, w) {
    const app = this.app, L = app.lab, Z = app.zones, out = [], inSlot = new Set();
    for (const s of this._labSlots()) for (const it of Z.itemsIn(s)) { inSlot.add(it.id); if (match(it.key) && !this._isRes('i' + it.id, w)) out.push({ it, slot: s }); }
    const stashOpen = L.byType('stash').some(st => st.S.open);
    for (const it of app.items.map.values()) {
      if (it.state !== 'free' || inSlot.has(it.id) || !match(it.key) || this._isRes('i' + it.id, w) || app.tote?.holds(it) || app.woodcrate?.holds(it)) continue;
      if (!this._inLab(it.pose.p) || (!stashOpen && L.inStash(it.pose.p)) || !this._settled(it)) continue;
      out.push({ it, slot: null });
    }
    if (L.door.open) for (const s of Z.slots()) for (const it of Z.itemsIn(s)) if (match(it.key) && !this._isRes('i' + it.id, w)) out.push({ it, slot: s, far: true });
    out.sort((a, b) => (a.far ? 1 : 0) - (b.far ? 1 : 0) || a.it.pose.p.distanceTo(w.pos) - b.it.pose.p.distanceTo(w.pos));
    return out;
  }
  // Zutaten für alle fehlenden Schlüssel einer Station finden (null, wenn etwas fehlt)
  _gather(st, need, w) {
    const pick = [], used = new Set();
    for (const [k, n] of Object.entries(need)) {
      const match = k === 'b:*' ? (x => x.startsWith('b:')) : (x => x === k);
      let src = this._labSources(match, w).filter(x => !used.has(x.it.id));
      if (k === 'b:*' && src.length) { const kk = src[0].it.key; src = src.filter(x => x.it.key === kk); }   // eine Art Zwischenprodukt
      if (src.length < n) return null;
      for (const x of src.slice(0, n)) { pick.push(x); used.add(x.it.id); }
    }
    let hand = 0; for (const x of pick) hand += kindOf(x.it.key).hand;
    return hand <= CAP + 2 ? pick : null;
  }
  _planChemist(w) {
    const app = this.app, L = app.lab; if (!this._labOn()) return null;
    if (w.carry.length) return { kind: 'labStore', gen: this._jobLabStore(w) };
    const free = st => !this._isRes('s' + st.spot, w);
    // 1) Ernte (Growbox braucht Platz auf dem Trockengestell)
    for (const st of L.st) if ((st.type === 'growbox' || st.type === 'shroom') && st.S.phase === 'ready' && free(st)) {
      if (st.type === 'growbox' && !L.byType('dryrack').some(d => d.S.batches.length < 4)) continue;
      this._res('s' + st.spot, w); return { kind: 'harvest', gen: this._jobLabUse(w, st, 'harvest') };
    }
    // 2) Pflege (nur ohne Bewässerung – die macht das sonst selbst)
    if (!app.eco.has('sprinkler')) { const now = app.eco.S.time; for (const st of L.st) if ((st.type === 'growbox' || st.type === 'shroom') && st.S.phase === 'grow' && free(st) && st.S.care.some(c => !c.hit && !c.auto && now >= c.at - 2 && now <= c.at + .07 * st.S.dur)) { this._res('s' + st.spot, w); return { kind: 'water', gen: this._jobLabWater(w, st) }; } }
    // 3) Packtisch fertig beladen → halten
    for (const st of L.byType('packtable')) if (L.ready(st) && free(st)) { this._res('s' + st.spot, w); return { kind: 'labPack', gen: this._jobLabPack(w, st) }; }
    // 4) Stationen beladen (Extraktor vor Packtisch: Haze ist als Wachs mehr wert); Mischstation nur Neon Drops
    const order = ['extractor', 'packtable', 'mixer', 'reactor', 'press', 'shroom', 'growbox'];
    for (const type of order) for (const st of L.byType(type)) {
      if (st.S.phase !== 'idle' || !free(st) || L.mini?.st === st) continue;
      if (L.ready(st) && type !== 'packtable') { this._res('s' + st.spot, w); return { kind: 'labRun', gen: this._jobLabUse(w, st, 'run') }; }
      let need = L.needs(st);
      if (type === 'mixer') { const md = L.mode(st); if (!md || md.m !== 'main') continue; need = md.need; }
      if (!Object.keys(need).length) continue;
      const pick = this._gather(st, need, w); if (!pick) continue;
      this._res('s' + st.spot, w); for (const x of pick) this._res('i' + x.it.id, w);
      return { kind: 'labFeed', gen: this._jobLabFeed(w, st, pick) };
    }
    // 5) lose Ware/Zwischenprodukte im Labor einräumen
    const loose = this._labSources(k => /^[bd]:/.test(k), w).filter(x => !x.slot && !x.far);
    if (loose.length) { const take = []; let h = 0; for (const x of loose) { const hh = kindOf(x.it.key).hand; if (h + hh > CAP) break; h += hh; take.push(x); this._res('i' + x.it.id, w); } if (take.length) return { kind: 'labStore', gen: this._jobLabCollectStore(w, take) }; }
    return null;
  }
  *_labTake(w, list) {   // [{it, slot}] einsammeln
    let lastSlot = null;
    for (const { it, slot } of list) {
      if (!this._isFree(it)) { this._unres('i' + it.id); continue; }
      const p0 = it.pose.p.clone(), ok = () => this._isFree(it) && it.pose.p.distanceTo(p0) < .5;
      if (slot) { if (slot !== lastSlot) { const sp = this._slotStand(slot); if (!sp || !(yield* this._go(w, sp, { face: slot.p, ok }))) { this._unres('i' + it.id); continue; } lastSlot = slot; } }
      else if (!(yield* this._go(w, p0, { stop: .55, face: p0, ok }))) { this._unres('i' + it.id); continue; }
      yield* this._act(w, slot ? 'reach' : 'bend', .3, { h: it.pose.p.y + .1 });
      if (!ok()) { this._unres('i' + it.id); continue; }
      this._take(w, it); this._unres('i' + it.id);
    }
  }
  *_jobLabFeed(w, st, pick) {
    const L = this.app.lab; w.task = 'labFeed'; w.taskArg = this.app.t('lab.st.' + st.type);
    yield* this._labTake(w, pick);
    const sp = this._stStand(st); if (!sp || !(yield* this._go(w, sp, { face: st.obj.position }))) return;
    for (const it of [...w.carry]) {
      if (!L.accepts(st, it.key)) continue;
      yield* this._act(w, 'reach', .3, { h: 1 });
      this._fromCarry(w, it);
      if (!L.insert(st, it)) { w.carry.push(it); this._carryView(w); }
    }
    if (L.ready(st)) {
      if (st.type === 'packtable') yield* this._holdPack(w, st);
      else { yield* this._act(w, 'reach', .4, { h: 1.1 }); L.autoRun(st); }
    }
  }
  *_jobLabUse(w, st, what) {
    const L = this.app.lab; w.task = what === 'harvest' ? 'harvest' : 'labRun'; w.taskArg = this.app.t('lab.st.' + st.type);
    const sp = this._stStand(st); if (!sp || !(yield* this._go(w, sp, { face: st.obj.position }))) return;
    yield* this._act(w, what === 'harvest' ? 'bend' : 'reach', what === 'harvest' ? 1.2 : .5, { h: what === 'harvest' ? .5 : 1.1 });
    if (what === 'harvest') { if (st.S.phase === 'ready') L.harvest(st); }
    else if (L.ready(st)) L.autoRun(st);
  }
  *_jobLabWater(w, st) {
    const L = this.app.lab; w.task = 'water'; w.taskArg = this.app.t('lab.st.' + st.type);
    const sp = this._stStand(st); if (!sp || !(yield* this._go(w, sp, { face: st.obj.position }))) return;
    for (let i = 0; i < 40 && st.S.phase === 'grow'; i++) {   // aufs Fenster warten (bis ~4 s)
      const r = L.water(st); if (r.ok) { yield* this._act(w, 'bend', .7, { h: .6 }); return; }
      yield* this._act(w, 'coffee', .1);
    }
  }
  *_jobLabPack(w, st) { w.task = 'labPack'; w.taskArg = ''; const sp = this._stStand(st); if (!sp || !(yield* this._go(w, sp, { face: st.obj.position }))) return; yield* this._holdPack(w, st); }
  *_holdPack(w, st) {
    const L = this.app.lab; w.task = 'labPack';
    L.hold(true, st);
    try { for (let i = 0; i < 600 && L.ready(st); i++) yield* this._act(w, 'reach', .25, { h: .95 }); }
    finally { L.hold(false, st); }
  }
  *_jobLabCollectStore(w, take) { w.task = 'labStore'; w.taskArg = itemName(this.app.t, take[0].it); yield* this._labTake(w, take); yield* this._jobLabStore(w); }
  // Getragenes ins Laborregal (Etikett der Art → gleiche Art → leeres Fach); sonst ins offene Versteck bzw. vor sich ablegen
  *_jobLabStore(w) {
    const Z = this.app.zones; w.task = 'labStore';
    for (let tries = 0; tries < 6 && w.carry.length; tries++) {
      const it0 = w.carry[0], k = slotKind(it0.key, it0.mods), same = w.carry.filter(x => slotKind(x.key, x.mods) === k);
      let best = null;
      for (const s of this._labSlots()) {
        if (s.label && s.label !== k) continue;
        const inS = Z.itemsIn(s), n = inS.filter(x => slotKind(x.key, x.mods) === k).length; if (!s.label && inS.length > n) continue;
        const keys = inS.map(x => x.key); let m = 0; for (let c = same.length; c >= 1; c--) if (pack(keys.concat(same.slice(0, c).map(x => x.key)), s.area).top <= s.area.h + .02) { m = c; break; }
        if (!m) continue;
        const sc = (s.label === k ? 0 : n ? 50 : 100) + s.p.distanceTo(w.pos) - m * .3; if (!best || sc < best.sc) best = { s, sc };
      }
      if (!best) break;
      const s = best.s, sp = this._slotStand(s); if (!sp || !(yield* this._go(w, sp, { face: s.p }))) continue;
      for (const it of same) { yield* this._act(w, 'reach', .22, { h: s.p.y + .12 }); this._fromCarry(w, it); if (!Z.placeInto(s.id, it)) { w.carry.push(it); this._carryView(w); break; } this.app.audio?.play('put', { vol: .35 }); }
    }
    if (w.carry.length) { w.note = 'noSlot'; this._setBubble(w, this.app.t('staff.bubble.noSlot')); yield* this._act(w, 'bend', .4, { h: .2 }); this._dropAll(w); }
  }
  _breakSpots() {
    const W = this.app.world, out = [];
    for (let i = 1; i <= 8; i++) {
      const s = W.spots['spot_staff_' + i]; if (!s) continue;
      const p = new THREE.Vector3(s.p.x, 0, s.p.z), f = new THREE.Vector3(0, 0, 1).applyQuaternion(s.q).setY(0).normalize();
      const sit = s.ud?.pose === 'sit' ? { seat: +(s.ud.seat || .46) } : null;
      out.push({ p, q: s.q, f, sit });
    }
    if (!out.length) {
      // Ersatz: freie Plätze zwischen Abladeplatz und Büro
      const base = W.spots.spot_desk ? new THREE.Vector3(W.spots.spot_desk.p.x + 2.6, 0, W.spots.spot_desk.p.z - 4.6) : new THREE.Vector3(-11, 0, 3);
      for (const [dx, dz] of [[0, 0], [1.1, 0], [0, 1.1], [1.1, 1.1], [2.2, 0], [2.2, 1.1], [-1.1, 0], [-1.1, 1.1]]) {
        const p = new THREE.Vector3(base.x + dx, 0, base.z + dz); if (this.nav.free(p, .3)) out.push({ p, q: null });
        if (out.length >= 4) break;
      }
      if (!out.length) out.push({ p: W.spots.spot_spawn.p.clone().setY(0), q: null });
    }
    const c = out.reduce((a, s) => a.add(s.p), new THREE.Vector3()).multiplyScalar(1 / out.length);
    // Standplatz muss vom Wegenetz aus erreichbar sein (sonst steckt die Figur dort fest, z. B. wenn ein Möbel – die Leergut-Box neben
    // dem Schaltpult – die Lücke zwischen Pausentisch und Abladegitter schließt) und der Weg zum Stuhl darf durch keinen anderen Stuhl gehen
    const reach = p => this._reach(p);
    const crosses = (s, p) => out.some(o => { if (o === s) return false; const ab = _v.subVectors(s.p, p), t = clamp(o.p.clone().sub(p).dot(ab) / Math.max(1e-6, ab.lengthSq()), 0, 1); return p.clone().addScaledVector(ab, t).distanceTo(o.p) < .3; });
    for (const s of out) {
      s.look = s.f ? s.p.clone().add(s.f) : (s.p.distanceTo(c) < .1 ? s.p.clone().add(new THREE.Vector3(0, 0, 1)) : c.clone());
      // Sitzplatz: von der Seite (weg von der Gruppe) an den Stuhl treten
      if (s.sit) {
        const r = new THREE.Vector3(s.f.z, 0, -s.f.x), out1 = s.p.clone().sub(c).dot(r) >= 0 ? r : r.clone().negate();
        s.stand = null;
        for (const d of [out1, out1.clone().negate(), s.f.clone().negate()]) { const q = this.nav.approach(s.p, d, .55, 1.4); if (q && reach(q) && !crosses(s, q)) { s.stand = q; break; } }
        if (!s.stand) s.sit = null;
      }
    }
    // kein erreichbarer Stuhl (oder Stehplatz im Möbel/abgeschlossen): nächster erreichbarer freier Platz daneben (nicht auf einem anderen Platz), Blick zum Tisch
    const taken = p => out.some(o => (o.stand || o.p).distanceTo(p) < .75);
    const near = p => out.some(o => { const q = o.stand || (o.sit ? null : o.p); if (!q || q.distanceTo(p) > 2.6) return false; const P = this.nav.path(p, q); let L = 0, a = p; for (const b of P || []) { L += a.distanceTo(b); a = b; } return !!P && L < 3; });   // im selben Raum (nicht hinter einer Wand)
    for (const s of out) {
      if (s.sit || (this.nav.free(s.p, .26) && reach(s.p))) continue;
      let best = null;
      for (let d = .55; d <= 2.2 && !best; d += .25) for (let k = 0; k < 16 && !best; k++) { const a = k / 16 * Math.PI * 2, q = new THREE.Vector3(s.p.x + Math.cos(a) * d, 0, s.p.z + Math.sin(a) * d); if (this.nav.free(q, .26) && !taken(q) && reach(q) && (out.length < 2 || near(q))) best = q; }
      if (best) { s.p = best; s.stand = null; s.look = c.distanceTo(best) < .1 ? best.clone().add(new THREE.Vector3(0, 0, 1)) : c.clone(); }
    }
    this.breaks = out;
  }
  // Punkt vom Wegenetz aus erreichbar? (Bezug: Spieler-Startplatz bzw. Abladeplatz; ohne Wegenetz: ja)
  _reach(p) {
    if (!p) return false; if (!this.nav.grid) return true;
    if (this._refV !== this.nav.version) { this._refV = this.nav.version; const W0 = this.app.world.spots.spot_spawn || this.app.world.spots.spot_pad; this._ref = W0 ? this.nav.nearFree(new THREE.Vector3(W0.p.x, 0, W0.p.z), .26, 2) : null; }
    return !this._ref || !!this.nav.path(p, this._ref);
  }
  _breakSpot(w) {
    if (w.role === 'chemist') {   // Laborant wartet im Labor (Marke spot_lab_idle, sonst Raummitte)
      const s = this.app.world.spots.spot_lab_idle || this.app.world.spots.nav_lab_3;
      if (s) { const p = new THREE.Vector3(s.p.x, 0, s.p.z), f = new THREE.Vector3(0, 0, 1).applyQuaternion(s.q || new THREE.Quaternion()).setY(0).normalize(); return { p, q: s.q, f, sit: null, look: p.clone().add(f) }; }
    }
    if (!this.breaks) this._breakSpots(); const i = Math.max(0, this.workers.indexOf(w)); return this.breaks[i % this.breaks.length];
  }
  *_jobIdle(w, strike = false) {
    w.task = strike ? 'strike' : 'idle'; w.taskArg = '';
    const sp = this._breakSpot(w);
    if (sp.sit && !(w.sit && w.sit.spot === sp)) {
      if (yield* this._go(w, sp.stand)) {
        yield* this._face(w, sp.look.clone().add(sp.stand).sub(sp.p));
        // hinsetzen: seitlich auf den Stuhl, dabei in die Knie
        const p0 = w.pos.clone(); w.sit = { spot: sp, seat: sp.sit.seat, k: 0, stand: p0 };
        while (w.sit.k < 1) { yield; w.sit.k = Math.min(1, w.sit.k + w.dt / .7); const e = w.sit.k * w.sit.k * (3 - 2 * w.sit.k); w.pos.lerpVectors(p0, sp.p, e); }
      }
    } else if (!sp.sit) { yield* this._go(w, sp.p, { face: sp.look }); yield* this._face(w, sp.look); }
    w.act = { kind: strike ? 'strike' : 'coffee', t: Math.random() * 3, dur: 1e9 };
    for (;;) { yield; w.act.t += w.dt; }
  }
  // ---------- pro Bild ----------
  update(dt) {
    const app = this.app; if (!app.eco || !app.world) return;
    this._sync();
    for (const w of this.workers) {
      w.dt = dt;
      const on = app.eco.staffActive(w.role) && !app.eco.S.strike;
      if (!on && w.jobKind !== 'strike') { this._dropAll(w); w.note = null; this._setJob(w, 'strike', this._jobIdle(w, true)); this._setBubble(w, app.t('staff.bubble.strike')); }
      else if (on && w.jobKind === 'strike') { this._setJob(w, null, null); }
      if (on) {
        w.planT -= dt;
        if ((!w.job || w.jobKind === 'idle') && w.planT <= 0) {
          w.planT = .5; const j = this._plan(w);
          if (j) { this._setJob(w, j.kind, j.gen); w.buildWid = j.wid || null; if (j.kind !== 'putaway') w.note = null; }
        }
        if (!w.job) this._setJob(w, 'idle', this._jobIdle(w));
      }
      if (w.sit && w.jobKind !== 'idle' && w.jobKind !== 'strike') {       // erst aufstehen
        w.sit.k = Math.max(0, w.sit.k - dt / .55); const e = w.sit.k * w.sit.k * (3 - 2 * w.sit.k); w.pos.lerpVectors(w.sit.stand, w.sit.spot.p, e);
        if (w.sit.k <= 0) w.sit = null;
      } else try { const r = w.job.next(dt); if (r.done) { this._setJob(w, null, null); w.task = 'idle'; w.planT = 0; } }
      catch (e) { console.error('[staff]', e); this._setJob(w, null, null); this._dropAll(w); }
      this._move(w, dt); this._stuck(w, dt);
      w.obj.position.copy(w.pos); w.obj.rotation.y = w.heading;
      this._animate(w, dt);
    }
  }
  // ---------- Anschauen: Name, Rolle, Aufgabe ----------
  _hit(o, d, max = 4) {
    let best = null;
    for (const w of this.workers) {
      const cx = w.pos.x - o.x, cz = w.pos.z - o.z, t = (cx * d.x + cz * d.z) / Math.max(1e-4, Math.hypot(d.x, d.z) ** 2);
      if (t <= 0) continue;
      const px = o.x + d.x * t, pz = o.z + d.z * t, py = o.y + d.y * t, hd = Math.hypot(px - w.pos.x, pz - w.pos.z), dist = Math.hypot(px - o.x, py - o.y, pz - o.z);
      if (hd < .32 && py > .05 && py < 1.95 && dist < max && (!best || dist < best.dist)) best = { w, dist };
    }
    return best;
  }
  _prompt(ia, P) {
    if (!ia.origin || !ia.dir || !this.workers.length) return false;
    const h = this._hit(ia.origin, ia.dir); if (!h || (ia.target && ia.target.toi < h.dist)) return false;
    const t = this.app.t, w = h.w;
    P.title = w.name + ' · ' + t(ROLE_KEY[w.role]);
    P.sub = t(TASK_KEY[w.note === 'noSlot' && w.task === 'idle' ? 'noSlot' : w.task] || TASK_KEY.idle, { name: w.taskArg || '' });
    return true;
  }
  // für Tests: Zustand der Figuren
  info() { return this.workers.map(w => ({ id: w.id, role: w.role, name: w.name, task: w.task, job: w.jobKind, p: [w.pos.x, w.pos.z], h: w.heading, carry: w.carry.length, case: !!w.case, stuck: w.stuckT, act: w.act?.kind || null, sit: !!w.sit })); }
}
