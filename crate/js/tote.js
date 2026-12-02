// Sammelkiste (p_tote, Ersatz: offener Karton) – je Werkbank eine an der Marke m_tote.
// Ware hineinlegen/werfen (gemischt, physikalisch, wird automatisch eingeräumt). LMB mit leeren Händen = tragen (Inhalt fährt mit),
// mit getragener Kiste auf eine offene Auftragskiste zielen → E/RMB: auskippen (nur was der Auftrag braucht), RMB sonst = abstellen.
// Personal/Automaten zählen den Inhalt nicht als Lagerbestand (holds(it)). Modul (app.use) mit Interaktions-Haken.
// Koop: T.by = wer die Kiste trägt (0 = Host, sonst Gast-Id), T.cam = hängt an der eigenen Kamera (sonst an der Figur des Trägers).
//   this.carry ist immer die Kiste des gerade Handelnden (coopsync asActor tauscht sie für Gast-Aktionen).
import * as THREE from 'three';
import * as A from './assets.js';
import { GROUPS } from './physics.js';
import { pack } from './layout.js';
import { AutoTidy } from './tidy.js';
import { itemName } from './interact.js';

const UP = new THREE.Vector3(0, 1, 0), XA = new THREE.Vector3(1, 0, 0);
const _m = new THREE.Matrix4(), _v = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(1, 1, 1);
const FB = { W: .8, D: .5, H: .36, t: .025 };
const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;

export class Tote {
  constructor() { this.name = 'tote'; this.list = []; this.carry = null; this.actAt = -9; this.auto = new AutoTidy(); this.autoT = 0; this.tpl = null; }
  init(app) {
    this.app = app;
    // eigene Haken vorn (Vorrang vor Fahrzeugen, Zonen …), wirken nur bei Sammelkiste im Ziel bzw. in den Händen
    app.hooks.unshift({
      primary: ia => this._primary(ia), secondary: ia => this._secondary(ia), use: ia => this._use(ia),
      key: code => !!this.carry && (code === 'KeyG' || code === 'KeyQ' || code === 'KeyT' || code === 'KeyF'), prompt: (ia, P) => this._prompt(ia, P),
    });
  }
  // ---------- Vorlage ----------
  _template() {
    if (this.tpl) return this.tpl;
    const r = A.tpl('p_tote');
    if (r) {
      const mk = A.marks(r), ins = mk.m_inside, boxes = A.colBoxes(r), bb = new THREE.Box3();
      for (const b of boxes) { bb.expandByPoint(_v.fromArray(b.c).add(new THREE.Vector3(...b.h))); bb.expandByPoint(_v.fromArray(b.c).sub(new THREE.Vector3(...b.h))); }
      const sz = bb.getSize(new THREE.Vector3()), fy = ins ? ins.p.y : bb.min.y + .02;
      const area = { w: +(ins?.ud?.w || sz.x - .08), d: +(ins?.ud?.d || sz.z - .08), h: +(ins?.ud?.h || bb.max.y - fy - .02) };
      this.tpl = { body: A.bodyGroup('p_tote'), boxes, marks: mk, area, floor: new THREE.Vector3(ins ? ins.p.x : 0, fy, ins ? ins.p.z : 0), top: bb.max.y,
        pour: mk.m_pour ? mk.m_pour.p.clone() : new THREE.Vector3(0, bb.max.y, -sz.z / 2) };
    } else {
      const { W, D, H, t } = FB, boxes = [
        { c: [0, t / 2, 0], h: [W / 2, t / 2, D / 2], q: [0, 0, 0, 1] },
        { c: [0, H / 2, D / 2 - t / 2], h: [W / 2, H / 2, t / 2], q: [0, 0, 0, 1] }, { c: [0, H / 2, -D / 2 + t / 2], h: [W / 2, H / 2, t / 2], q: [0, 0, 0, 1] },
        { c: [W / 2 - t / 2, H / 2, 0], h: [t / 2, H / 2, D / 2], q: [0, 0, 0, 1] }, { c: [-W / 2 + t / 2, H / 2, 0], h: [t / 2, H / 2, D / 2], q: [0, 0, 0, 1] }];
      const body = new THREE.Group(), card = A.flatMat('fb_tote', 0xb88f5c, .92), dark = A.flatMat('fb_tote_d', 0x8d6a40, .95), tape = A.flatMat('fb_tote_t', 0xd8c49a, .6);
      const add = (m, c, s, rx = 0, rz = 0) => { const o = new THREE.Mesh(new THREE.BoxGeometry(...s), m); o.position.set(...c); o.rotation.set(rx, 0, rz); o.castShadow = o.receiveShadow = true; body.add(o); };
      for (const b of boxes) add(card, b.c, b.h.map(x => x * 2));
      add(dark, [0, t + .002, 0], [W - 2 * t - .01, .004, D - 2 * t - .01]);                         // Boden innen dunkler
      for (const s of [-1, 1]) { add(card, [0, H + .07 * Math.cos(.5), s * (D / 2 + .07 * Math.sin(.5))], [W - .02, .15, .012], s * -(Math.PI / 2 - .5)); }   // Laschen, nach außen geklappt
      for (const s of [-1, 1]) { add(dark, [s * (W / 2 + .001), H * .62, 0], [.004, .07, .16]); add(tape, [0, H * .5, s * (D / 2 + .002)], [.07, H * .98, .004]); }   // Grifflöcher, Klebeband
      this.tpl = { body, boxes, marks: {}, area: { w: W - 2 * t - .03, d: D - 2 * t - .03, h: H - t - .01 }, floor: new THREE.Vector3(0, t, 0), top: H, pour: new THREE.Vector3(0, H, -D / 2) };
    }
    return this.tpl;
  }
  // ---------- Aufbau ----------
  _home(b) {
    const W = this.app.world;
    if (b.st.marks.m_tote) return W.markWorld(b.st, 'm_tote');
    b.st.obj.updateMatrixWorld(true);   // Ersatz: rechts neben der Werkbank auf dem Boden
    const bb = new THREE.Box3().setFromObject(b.st.obj), half = Math.max(.9, bb.getSize(_v).x / 2, bb.getSize(_v).z / 2);
    return { p: new THREE.Vector3(Math.min(half, 1.05) + .52, 0, .1).applyMatrix4(b.st.obj.matrixWorld).setY(.005), q: b.st.obj.quaternion.clone() };
  }
  _make(i, p, q) {
    const T = { i, obj: new THREE.Group(), body: null, load: [], pour: null }, tp = this._template();
    for (const m of tp.body.children) { const c = new THREE.Mesh(m.geometry, m.material); c.position.copy(m.position); c.quaternion.copy(m.quaternion); c.scale.copy(m.scale); c.castShadow = c.receiveShadow = true; T.obj.add(c); }
    T.obj.position.copy(p); T.obj.quaternion.copy(q); this.app.scene.add(T.obj); this._body(T); return T;
  }
  _body(T) {
    if (T.body) this.app.phys.removeBody(T.body);
    T.body = this.app.phys.addBody({ boxes: this._template().boxes, pos: T.obj.position, quat: T.obj.quaternion, groups: GROUPS.case, density: 180, owner: { type: 'tote', T }, friction: .9, restitution: .02, ccd: true });
  }
  get remote() { return this.app.coop?.acting || null; }
  // wer trägt T und wo steht er (Speichern, Ablegen, Koop-Kopie)
  _holder(T) {
    const P = T.cam || T.by == null ? null : this.app.coop?.players.get(T.by);
    if (P?.w) return { pos: P.w.pos, yaw: P.w.heading + Math.PI };
    return { pos: this.app.player.pos, yaw: this.app.player.yaw };
  }
  refresh() {
    for (const b of this.app.stations.benches) if (!this.list.find(T => T.i === b.idx)) { const h = this._home(b); this.list.push(this._make(b.idx, h.p, h.q)); }
  }
  clear() {
    if (this.carry && this.carry.cam) this.app.player.slow = 1;
    this.carry = null;
    for (const T of this.list) { T.obj.parent?.remove(T.obj); if (T.body) this.app.phys.removeBody(T.body); }
    this.list = []; this.auto.clear();
  }
  // ---------- Inhalt ----------
  inner(T) {
    const tp = this._template(), q = T.obj.quaternion;
    return { q: q.clone(), floor: tp.floor.clone().applyQuaternion(q).add(T.obj.position), area: tp.area };
  }
  _inside(T, it, pad = .05) {
    if (T.by != null) return false;
    const p = it.pose.p; if (Math.abs(p.x - T.obj.position.x) > 1.2 || Math.abs(p.z - T.obj.position.z) > 1.2) return false;
    const I = this.inner(T), c = _v.copy(it.K.center).applyQuaternion(it.pose.q).add(p).sub(I.floor).applyQuaternion(_q.copy(I.q).invert());
    return Math.abs(c.x) < I.area.w / 2 + pad && Math.abs(c.z) < I.area.d / 2 + pad && c.y > -.06 && c.y < I.area.h + .12;
  }
  itemsIn(T) { const out = []; for (const it of this.app.items.map.values()) if (it.state === 'free' && this._inside(T, it)) out.push(it); return out; }
  // gehört die Ware gerade einer Sammelkiste? (Personal/Automaten/Fächer lassen sie in Ruhe)
  holds(it) { if (it.state === 'tote') return true; if (it.state !== 'free') return false; for (const T of this.list) if (this._inside(T, it)) return true; return false; }
  // ---------- Tragen ----------
  pick(T) {
    const its = this.itemsIn(T); this.app.phys.removeBody(T.body); T.body = null;
    T.obj.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(T.obj.matrixWorld).invert();
    T.load = its.map(it => { _m.compose(it.pose.p, it.pose.q, _s).premultiply(inv); const lp = new THREE.Vector3(), lq = new THREE.Quaternion(); _m.decompose(lp, lq, new THREE.Vector3()); this.app.items.show(it, it.pose.p, it.pose.q, 'tote', { tote: T.i }); return { it, lp, lq }; });
    this.carry = T; T.by = this.remote?.id ?? 0;
    this._attach(T, !this.remote);
    this._carryPose(T, 0); this.app.player.slow = .78; this.app.audio?.play('lift'); this.app.events?.('toteCarry', { n: its.length });
  }
  // an die eigene Kamera (cam) oder an die Figur des Trägers (Koop) hängen; Ausgieß-Kante nach vorn (vom Träger weg)
  _attach(T, cam) {
    T.obj.parent?.remove(T.obj); T.cam = cam;
    const P = cam ? null : this.app.coop?.players.get(T.by);
    (cam ? this.app.camera : P?.w?.obj || this.app.scene).add(T.obj);
    const pz = this._template().pour.z > 0; T.flip = cam ? (pz ? Math.PI : 0) : (pz ? 0 : Math.PI);
  }
  _carryPose(T, tilt) {
    T.tilt = tilt;
    if (!T.cam) {   // vor dem Bauch der Figur (vorn = +z)
      T.obj.position.set(0, .56 + tilt * .4, .52 + tilt * .2);
      T.obj.quaternion.setFromAxisAngle(XA, tilt).multiply(_q.setFromAxisAngle(UP, T.flip || 0)); return;
    }
    const bob = Math.sin(this.app.player.bob) * .012;
    T.obj.position.set(0, -.84 + bob + tilt * .52, -1.18 - tilt * .28);   // tief vor dem Bauch, beim Kippen angehoben
    T.obj.quaternion.setFromAxisAngle(XA, -tilt).multiply(_q.setFromAxisAngle(UP, T.flip || 0));
  }
  _syncLoad(T) {
    T.obj.parent?.updateMatrixWorld(true); T.obj.updateMatrixWorld(true);
    for (const e of T.load) { _m.compose(e.lp, e.lq, _s).premultiply(T.obj.matrixWorld); const p = new THREE.Vector3(), q = new THREE.Quaternion(); _m.decompose(p, q, new THREE.Vector3()); if (!e.fly) this.app.items.move(e.it, p, q); }
  }
  // Ablagepose vor dem Spieler (auch fürs Speichern während des Tragens)
  _dropPose(target, P = this.app.player) {
    const fwd = new THREE.Vector3(-Math.sin(P.yaw), 0, -Math.cos(P.yaw));
    let p;
    if (target && target.normal.y > .55) p = target.point.clone().add(new THREE.Vector3(0, .03, 0));
    else p = P.pos.clone().addScaledVector(fwd, 1.15).setY(P.pos.y + .03);
    return { p, q: new THREE.Quaternion().setFromAxisAngle(UP, P.yaw + (this.carry?.cam === false ? (this.carry.flip || 0) + Math.PI : this.carry?.flip || 0)) };
  }
  place(T, pose) {
    T.obj.parent?.remove(T.obj); this.app.scene.add(T.obj); T.obj.position.copy(pose.p); T.obj.quaternion.copy(pose.q); T.obj.updateMatrixWorld(true);
    this._body(T);
    for (const e of T.load) { _m.compose(e.lp, e.lq, _s).premultiply(T.obj.matrixWorld); const p = new THREE.Vector3(), q = new THREE.Quaternion(); _m.decompose(p, q, new THREE.Vector3()); p.addScaledVector(UP, .01); this.app.items.free(e.it, p, q); }
    T.load = []; T.by = null; T.cam = false; T.pour = null; if (this.carry === T) this.carry = null; this.app.player.slow = 1; this.app.audio?.play('thud'); this.app.events?.('toteDrop');
  }
  // ---------- Auskippen ----------
  // nur, was der Auftrag noch braucht; Rest bleibt in der Kiste. Rückgabe {n, left}
  pourInto(T, C) {
    if (T.pour || C.sealed || !this.app.eco.contract(C.cid) || this.app.eco.contract(C.cid).status !== 'open') return { n: 0, left: T.load.length };
    const rem = this.app.eco.remaining(C.cid, this.app.cases.itemsIn(C).map(it => ({ key: it.key, mods: it.mods }))), out = [];
    for (const e of T.load) { const l = rem.find(r => r.qty > 0 && this.app.eco.matches(r, e.it)); if (l) { l.qty--; out.push(e); } }
    if (out.length) T.pour = { C, t: 0, list: out, k: 0 };
    if (this.app.ui && !this.remote) this.app.ui.focusCid = C.cid;   // Auftragskarte zeigt diese Kiste
    return { n: out.length, left: T.load.length - out.length };
  }
  _updatePour(T, dt) {
    const P = T.pour; P.t += dt;
    const nOut = P.list.length, dur = .45 + nOut * .12 + .5, tilt = P.t < .45 ? ease(P.t / .45) * .95 : P.t > dur - .4 ? ease(Math.max(0, (dur - P.t) / .4)) * .95 : .95;
    this._carryPose(T, tilt); this._syncLoad(T);
    const C = P.C, I = this.app.cases.list.has(C.id) && !C.sealed ? this.app.cases.inner(C) : null;
    // Teile nacheinander: kurzer Flug von der Kante über die Auftragskiste, dann frei fallen
    while (P.k < nOut && P.t > .4 + P.k * .12) {
      const e = P.list[P.k++]; e.fly = { t: 0, p0: e.it.pose.p.clone(), q0: e.it.pose.q.clone(), j: new THREE.Vector3((Math.random() - .5) * .5, 0, (Math.random() - .5) * .22) };
    }
    for (const e of P.list) {
      if (!e.fly || e.done) continue;
      e.fly.t += dt; const k = Math.min(1, e.fly.t / .28);
      const to = I ? I.c.clone().add(e.fly.j.clone().applyQuaternion(I.q)).addScaledVector(UP, .18) : e.fly.p0;
      const p = e.fly.p0.clone().lerp(to, ease(k)).addScaledVector(UP, Math.sin(k * Math.PI) * .1);
      this.app.items.move(e.it, p.clone().sub(e.it.K.center.clone().applyQuaternion(e.fly.q0)).add(e.it.K.center.clone().applyQuaternion(e.fly.q0)), e.fly.q0);
      if (k >= 1) {
        e.done = true; T.load.splice(T.load.indexOf(e), 1);
        this.app.items.free(e.it, e.it.pose.p.clone(), e.it.pose.q.clone(), { lin: { x: 0, y: -1.2, z: 0 }, ang: { x: (Math.random() - .5) * 3, y: (Math.random() - .5) * 3, z: 0 } });
        this.app.audio?.play('rattle', { vol: .35 });
      }
    }
    if (P.t >= dur && P.list.every(e => e.done)) { T.pour = null; this._carryPose(T, 0); this.app.events?.('totePoured', { C }); }
  }
  // ---------- Bedienung (Haken) ----------
  _tTote(ia) { const o = ia.target?.owner; return o?.type === 'tote' ? o.T : null; }
  _tOpenCase(ia) { const o = ia.target?.owner; const C = o?.type === 'case' ? o.C : null; return C && !C.sealed && !C.carried && !C.truck ? C : null; }
  _primary(ia) {
    if (this.carry) return true;
    const T = this._tTote(ia); if (!T || ia.carry) return false;
    if (ia.handCount ? ia.handCount() : ia.hand.length) { this.app.ui?.toast(this.app.t('toast.handsFull'), 'bad'); this.app.audio?.play('deny'); return true; }
    this.pick(T); this.actAt = this.app.time; return true;
  }
  _pour(ia) {
    const C = this._tOpenCase(ia); if (!C) return false;
    const T = this.carry; if (T.pour) return true;
    if (!T.load.length) { this.app.ui?.toast(this.app.t('tote.empty'), ''); return true; }
    const r = this.pourInto(T, C);
    if (!r.n) { this.app.ui?.toast(this.app.t('tote.none'), 'bad'); this.app.audio?.play('deny'); }
    else { this.app.audio?.play('whoosh'); if (r.left) this.app.ui?.toast(this.app.t('tote.left', { n: r.left }), 'info'); }
    return true;
  }
  _secondary(ia) {
    if (!this.carry) return false;
    if (this.carry.pour || this.app.time - (this.actAt ?? -9) < .6) return true;   // gehaltene Maustaste: nicht gleich wieder abstellen/kippen
    this.actAt = this.app.time;
    if (this._pour(ia)) return true;
    const pose = this._dropPose(ia.target);
    if (pose.p.distanceTo(this.app.player.pos) < .7) { this.app.ui?.toast(this.app.t('toast.tooClose'), 'bad'); return true; }
    this.place(this.carry, pose); return true;
  }
  _use(ia) { if (!this.carry) return false; this.actAt = this.app.time; this._pour(ia); return true; }
  _prompt(ia, P) {
    const t = this.app.t;
    if (this.carry) {
      const T = this.carry, C = this._tOpenCase(ia);
      P.title = t('tote.carry'); P.sub = t('tote.n', { n: T.load.length });
      P.list = T.load.map(e => itemName(t, e.it));
      if (C && T.load.length && !T.pour) P.keys.push(['E', t('tote.key.pour')]);
      else if (!T.pour) P.keys.push(['RMB', t('tote.key.drop')]);
      return true;
    }
    const T = this._tTote(ia); if (!T) return false;
    const its = this.itemsIn(T);
    P.title = t('tote.name'); P.sub = its.length ? t('tote.n', { n: its.length }) : t('tote.hint');
    if (!(ia.handCount ? ia.handCount() : ia.hand.length) && !ia.carry) P.keys.push(['LMB', t('tote.key.carry')]);
    else if (ia.hand.length) P.keys.push(['RMB', t('key.put')], ['G', t('key.throw')], ['Q', t('key.pour')]);
    return true;
  }
  // ---------- pro Bild ----------
  update(dt) {
    for (const T of this.list) {
      if (T.by != null) continue;
      if (T.body) { const p = T.body.translation(), r = T.body.rotation(); T.obj.position.set(p.x, p.y, p.z); T.obj.quaternion.set(r.x, r.y, r.z, r.w);
        if (p.y < -5) { T.body.setTranslation({ x: p.x, y: 1, z: p.z }, true); T.body.setLinvel({ x: 0, y: 0, z: 0 }, true); } }
    }
    for (const T of this.list) if (T.by != null) { if (T.pour) this._updatePour(T, dt); else { this._carryPose(T, 0); this._syncLoad(T); } }   // auch die von Mitspielern (Koop)
    // abgestellte Kisten automatisch einräumen
    if ((this.autoT += dt) >= .2) {
      for (const X of this.list) {
        if (X.by != null || !X.body) continue;
        const v = X.body.linvel(); if (Math.hypot(v.x, v.y, v.z) > .2) continue;
        this.auto.step(X.i, this.itemsIn(X), this.autoT, its => {
          const I = this.inner(X); if (pack(its.map(it => it.key), I.area).top > I.area.h + .02) return true;
          this.app.stations.lay(I.q, I.floor, I.area, its); this.app.audio?.play('tidy', { vol: .4 });
        });
      }
      this.autoT = 0;
    }
  }
  // ---------- Speichern ----------
  // getragene Kiste: wird als abgestellt (vor dem Spieler) gespeichert, Inhalt als freie Ware darin
  _savePose(T) {
    if (T.by == null) return { p: T.obj.position.clone(), q: T.obj.quaternion.clone() };
    const keep = this.carry; this.carry = T; const ps = this._dropPose(null, this._holder(T)); this.carry = keep; return ps;
  }
  saveItems(list) {
    const by = new Map(), M = new Map();
    for (const T of this.list) if (T.by != null && T.load.length) { const ps = this._savePose(T); M.set(T, new THREE.Matrix4().compose(ps.p, ps.q, _s)); for (const e of T.load) by.set(e.it.id, [T, e]); }
    if (!by.size) return list;
    return list.map(s => {
      const x = by.get(s.id); if (!x || s.s !== 'tote') return s;
      const [T, e] = x;
      _m.compose(e.lp, e.lq, _s).premultiply(M.get(T));
      const p = new THREE.Vector3(), q = new THREE.Quaternion(); _m.decompose(p, q, new THREE.Vector3());
      return { ...s, s: 'free', ref: null, p: p.toArray().map(v => +v.toFixed(4)), q: q.toArray().map(v => +v.toFixed(5)) };
    });
  }
  save() { return { totes: this.list.map(T => { const ps = this._savePose(T); return { i: T.i, p: ps.p.toArray().map(v => +v.toFixed(3)), q: ps.q.toArray().map(v => +v.toFixed(5)) }; }) }; }
  load(d) {
    for (const s of d?.totes || []) {
      const T = this.list.find(x => x.i === s.i); if (!T || !s.p) continue;
      T.obj.position.fromArray(s.p); T.obj.quaternion.fromArray(s.q); this._body(T);
    }
  }
}
