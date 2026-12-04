// Besucher (Sicherheitsprüfer, Dachdecker, Fahrer für die Starthilfe): Figuren aus people.glb, die einen gespeicherten Laufweg abgehen.
// Zustand in eco.S.hx.vis = [{ id, role, kit ('inspector'|'roofer'|'mechanic'), track, t0, spd, acts: {i: Pose}, look: {i: [x, z]} }]
// Lage = reine Funktion der Zeit (trackAt) → Koop-Gäste sehen dasselbe. Posen: staff._animate (bend, reach, hammer, screw, wave, push, coffee …).
import * as THREE from 'three';
import { makePerson, placePerson, removePerson, bubble } from './people.js';
import { hx, trackAt, wrapA } from './ev_common.js';

const KIT = {   // Figur + Ausrüstung
  inspector: { role: 'cust_3', hat: true, clip: true },
  roofer: { role: 'cust_2', hat: true, hammer: true },
  mechanic: { role: 'cust_4', hat: false, cables: true },
  courier: { role: 'cust_1', moto: true },   // Pizza-/Döner-Kurier (consume.js), Motorradhelm aus consume.glb
};
export class Visitors {
  constructor(app) { this.name = 'evvisit'; this.app = app; this.figs = new Map(); }
  init(app) { this.app = app; app.evVisit = this; }
  list() { return hx(this.app)?.vis || []; }
  add(v) { const H = hx(this.app); (H.vis ||= []).push(v); return v; }
  remove(id) { const H = hx(this.app); if (H?.vis) H.vis = H.vis.filter(v => v.id !== id); }
  get(id) { return this.list().find(v => v.id === id) || null; }
  // Lage jetzt: { x, z, h, done, i, waiting, act }
  at(v, now = this.app.eco.S.time) { const r = trackAt(v.track, now - v.t0, v.spd || 1.3); r.waiting = !r.moving && !r.done; r.act = r.waiting ? v.acts?.[r.i] || null : null; return r; }
  fig(id) { return this.figs.get(id)?.w || null; }
  _make(v) {
    const K = KIT[v.kit] || KIT.inspector, w = makePerson(this.app, K.role, v.spd || 1.3), W = this.app.world;
    if (K.hat) {   // Schutzhelm (events_hall.glb p_hardhat) auf dem Kopf
      const hat = W._meshOf('p_hardhat'); if (hat && w.parts.head) { hat.position.set(0, .2, 0.0); hat.scale.setScalar(1); w.parts.head.add(hat); }
    }
    if (K.moto) { const h = W._meshOf('p_moto_helmet'); if (h && w.parts.head) { h.position.set(0, .12, 0); w.parts.head.add(h); } }
    const hand = w.marks.m_hand_l || w.parts.forearm_l;
    if (K.clip && hand) { const c = W._meshOf('p_clipboard'); if (c) { c.rotation.set(-1.2, 0, Math.PI / 2); c.position.set(.02, -.06, .08); hand.add(c); w.clip = c; } }
    if (K.hammer) {
      const hr = w.marks.m_hand_r || w.parts.forearm_r, g = new THREE.Group(), m1 = new THREE.MeshStandardMaterial({ color: 0x7a5530, roughness: .8 }), m2 = new THREE.MeshStandardMaterial({ color: 0x4a4d52, roughness: .4, metalness: .8 });
      const hd = new THREE.Mesh(new THREE.CylinderGeometry(.012, .014, .28, 8), m1); hd.position.y = -.1; const hh = new THREE.Mesh(new THREE.BoxGeometry(.035, .035, .11), m2); hh.position.y = -.23;
      g.add(hd, hh); g.rotation.x = Math.PI / 2; hr?.add(g);
    }
    if (K.cables) {
      const hr = w.marks.m_hand_r || w.parts.forearm_r, m = new THREE.MeshStandardMaterial({ color: 0xc0302a, roughness: .6 }), m2 = new THREE.MeshStandardMaterial({ color: 0x1b1c1e, roughness: .6 });
      const g = new THREE.Group(); for (const [x, M2] of [[-.03, m], [.03, m2]]) { const c = new THREE.Mesh(new THREE.TorusGeometry(.09, .01, 6, 16), M2); c.position.set(x, -.1, 0); c.rotation.y = Math.PI / 2; g.add(c); } hr?.add(g);
    }
    w.obj.traverse(o => { if (o.isMesh) o.castShadow = true; });
    placePerson(this.app, w, new THREE.Vector3(v.track[0][0], 0, v.track[0][1]), 0);
    return w;
  }
  // pro Bild (auch beim Gast): Figuren anlegen/abbauen, Lage und Pose aus dem Zustand
  frame(dt) {
    const app = this.app; if (!app.eco || !app.staff) return;
    const L = this.list(), ids = new Set(L.map(v => v.id)), now = app.eco.S.time;
    for (const [id, F] of this.figs) if (!ids.has(id)) { removePerson(F.w); this.figs.delete(id); }
    for (const v of L) {
      let F = this.figs.get(v.id); if (!F) { F = { w: this._make(v), t: 0 }; this.figs.set(v.id, F); }
      const w = F.w, r = this.at(v, now);
      w.pos.set(r.x, 0, r.z); w.dist = r.dist; w.speedNow = r.moving ? (v.spd || 1.3) : 0;
      let h = r.h; const lk = r.waiting && v.look?.[r.i]; if (lk) h = Math.atan2(lk[0] - r.x, lk[1] - r.z);
      w.heading += wrapA(h - w.heading) * Math.min(1, dt * 8);
      w.act = r.act ? { kind: r.act, t: r.waitT || 0, dur: r.act === 'reach' || r.act === 'bend' ? .8 : 1e9, h: r.act === 'reach' ? 1.7 : .3 } : null;
      w.obj.position.copy(w.pos); w.obj.rotation.y = w.heading;
      try { app.staff._animate(w, Math.max(dt, 1e-3)); } catch (e) { /* Figur ohne Teile */ }
      if (w.clip) w.clip.visible = true;
      bubble(w, v.say && r.waiting ? { text: v.say } : null);
    }
  }
  clear() { for (const F of this.figs.values()) removePerson(F.w); this.figs.clear(); }
}
