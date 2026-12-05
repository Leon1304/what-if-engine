// Auftragskisten (case_contract): Körper mit hohlem Innenraum, Deckel (offen/zu), Etikett mit Auftragsnummer.
// Inhalt = freie Ware, deren Mitte im Innenraum liegt. Deckel zu bei erfülltem Auftrag → versiegelt (Ware wird „verpackt“).
// Versiegelte Kisten kann man tragen, auf die Pritsche stellen; beim Losschicken hängen sie am Lkw.
import * as THREE from 'three';
import * as A from './assets.js';
import { GROUPS, G } from './physics.js';
import { CRATE_IN, CLIENTS } from './data.js';
import { pack } from './layout.js';
import { AutoTidy } from './tidy.js';

const UP = new THREE.Vector3(0, 1, 0), X = new THREE.Vector3(1, 0, 0);
const _v = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), _v2 = new THREE.Vector3(), _up = new THREE.Vector3();

export class Cases {
  constructor(app) { this.app = app; this.list = new Map(); this.nextId = 1; this.tpl = null; this.auto = new AutoTidy(); this.autoT = 0; app.on?.(n => { if (n === 'lang') this.relabel(); }); }
  // Sprachwechsel: Etiketten (Kunde, Ziel) neu schreiben – sonst blieben sie bis zum Neuladen in der alten Sprache
  relabel() { for (const C of this.list.values()) { const old = C.obj?.children.find(m => m.userData.caseLabel); if (!old) continue; C.obj.remove(old); old.geometry.dispose(); old.material.map?.dispose(); old.material.dispose(); C.obj.add(this._label(C)); } }
  _template() {
    if (this.tpl) return this.tpl;
    const r = A.tpl('case_contract');
    if (r) {
      const split = A.colSplit('case_contract'), mk = A.marks(r), parts = A.partNodes('case_contract');
      const lidNode = parts.lid, lidM = lidNode ? new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(lidNode.matrixWorld) : null;
      this.tpl = { body: A.bodyGroup('case_contract'), lid: lidNode ? A.nodeGroup(lidNode) : null, lidM, boxes: split.body, lidBoxes: split.parts.lid || [], marks: mk };
    } else {
      // Ersatz: hohle Kiste aus Quadern
      const w = 1.3, d = .8, h = .55, t = .05, boxes = [
        { c: [0, t / 2, 0], h: [w / 2, t / 2, d / 2], q: [0, 0, 0, 1] }, { c: [0, h / 2, d / 2 - t / 2], h: [w / 2, h / 2, t / 2], q: [0, 0, 0, 1] },
        { c: [0, h / 2, -d / 2 + t / 2], h: [w / 2, h / 2, t / 2], q: [0, 0, 0, 1] }, { c: [w / 2 - t / 2, h / 2, 0], h: [t / 2, h / 2, d / 2], q: [0, 0, 0, 1] },
        { c: [-w / 2 + t / 2, h / 2, 0], h: [t / 2, h / 2, d / 2], q: [0, 0, 0, 1] }];
      const body = new THREE.Group(), mat = A.flatMat('fb_case', 0x3c4630, .7);
      for (const b of boxes) { const m = new THREE.Mesh(new THREE.BoxGeometry(b.h[0] * 2, b.h[1] * 2, b.h[2] * 2), mat); m.position.fromArray(b.c); m.castShadow = m.receiveShadow = true; body.add(m); }
      const lid = new THREE.Group(), lm = new THREE.Mesh(new THREE.BoxGeometry(w, .06, d), A.flatMat('fb_case_l', 0x55603f, .7)); lm.position.set(0, .03, d / 2); lm.castShadow = true; lid.add(lm);
      this.tpl = { body, lid, lidM: new THREE.Matrix4().makeTranslation(0, h, -d / 2), boxes, lidBoxes: [{ c: [0, .03, d / 2], h: [w / 2, .03, d / 2], q: [0, 0, 0, 1] }],
        marks: { m_inside: { p: new THREE.Vector3(0, t, 0), q: new THREE.Quaternion() }, m_label: { p: new THREE.Vector3(0, h * .55, d / 2 + .002), q: new THREE.Quaternion() } } };
    }
    const bb = new THREE.Box3(); for (const b of this.tpl.boxes) { bb.expandByPoint(_v.fromArray(b.c).add(new THREE.Vector3(...b.h))); bb.expandByPoint(_v.fromArray(b.c).sub(new THREE.Vector3(...b.h))); }
    this.tpl.size = bb.getSize(new THREE.Vector3()); this.tpl.top = bb.max.y;
    return this.tpl;
  }
  _label(C) {
    const c = this.app.eco.contract(C.cid), cv = document.createElement('canvas'); cv.width = 512; cv.height = 192;
    const g = cv.getContext('2d'); g.fillStyle = '#e8e0c8'; g.fillRect(0, 0, 512, 192); g.strokeStyle = '#2a2a2a'; g.lineWidth = 8; g.strokeRect(8, 8, 496, 176);
    g.fillStyle = '#1e1e1e'; g.font = 'bold 64px "Black Ops One", Impact, sans-serif'; g.textAlign = 'center'; g.fillText('#' + String(C.cid).padStart(3, '0'), 256, 88);
    g.font = 'bold 34px "Barlow Condensed", Arial Narrow, sans-serif'; g.fillText(c ? this.app.t('client.' + c.client).toUpperCase() : '', 256, 140);
    g.font = '24px "Barlow Condensed", sans-serif'; g.fillText(c ? '→ ' + this.app.t('region.' + c.region).toUpperCase() : '', 256, 172);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(.36, .135), new THREE.MeshStandardMaterial({ map: tex, roughness: .8 }));
    const lm = this.tpl.marks.m_label; if (lm) { m.position.copy(lm.p); m.quaternion.copy(lm.q); m.translateZ(.004); }
    m.userData.caseLabel = true; return m;
  }
  // neue Kiste für einen Auftrag an einer Pose (Welt)
  create(cid, pos, quat, opt = {}) {
    const T = this._template(), C = { id: opt.id ?? this.nextId++, cid, sealed: !!opt.sealed, open: opt.sealed ? 0 : 1, want: opt.sealed ? 0 : 1, contents: opt.contents || [], state: 'world', carried: false, truck: null };
    if (C.id >= this.nextId) this.nextId = C.id + 1;
    const obj = new THREE.Group(); obj.add(...T.body.children.map(m => { const c = new THREE.Mesh(m.geometry, m.material); c.castShadow = true; c.receiveShadow = true; return c; }));
    if (T.lid) { const lid = new THREE.Group(); for (const m of T.lid.children) { const c = new THREE.Mesh(m.geometry, m.material); c.castShadow = c.receiveShadow = true; lid.add(c); } T.lidM.decompose(lid.position, lid.quaternion, lid.scale); lid.userData.rest = lid.quaternion.clone(); obj.add(lid); C.lid = lid; }
    obj.add(this._label(C)); obj.position.copy(pos); obj.quaternion.copy(quat); this.app.scene.add(obj); C.obj = obj;
    this._body(C, pos, quat); this.list.set(C.id, C); return C;
  }
  _body(C, pos, quat, sleep = false) {
    const T = this._template(), boxes = C.sealed ? [...T.boxes, { c: [0, T.top - .03, 0], h: [T.size.x / 2 - .02, .03, T.size.z / 2 - .02], q: [0, 0, 0, 1] }] : T.boxes;
    C.body = this.app.phys.addBody({ boxes, pos, quat, groups: GROUPS.case, density: 260, owner: { type: 'case', C }, friction: .9, restitution: .02, sleep, ccd: true });
  }
  all() { return [...this.list.values()]; }
  ofContract(cid) { return this.all().find(C => C.cid === cid); }
  // Innenraum in Weltkoordinaten
  inner(C) {
    const T = this._template(), m = T.marks.m_inside || { p: new THREE.Vector3(0, .05, 0), q: new THREE.Quaternion() };
    const q = C.obj.quaternion.clone(), c = m.p.clone().add(new THREE.Vector3(0, CRATE_IN.h / 2, 0)).applyQuaternion(q).add(C.obj.position);
    return { c, q, h: new THREE.Vector3(CRATE_IN.w / 2 + .03, CRATE_IN.h / 2 + .08, CRATE_IN.d / 2 + .03), floor: m.p.clone().applyQuaternion(q).add(C.obj.position) };
  }
  itemsIn(C) {
    const I = this.inner(C), inv = new THREE.Quaternion().copy(I.q).invert(), out = [];
    for (const it of this.app.items.map.values()) {
      if (it.state !== 'free') continue;
      const c = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).sub(I.c).applyQuaternion(inv);
      if (Math.abs(c.x) < I.h.x && Math.abs(c.y) < I.h.y && Math.abs(c.z) < I.h.z) out.push(it);
    }
    return out;
  }
  status(C) {
    const items = C.sealed ? C.contents : this.itemsIn(C).map(it => ({ key: it.key, mods: it.mods }));
    const rem = this.app.eco.remaining(C.cid, items);
    return { items, rem, extra: rem.extra || [], done: this.app.eco.complete(C.cid, items) };
  }
  // Deckel: zu (versiegeln, wenn vollständig) / auf
  toggle(C) {
    if (C.carried || C.truck) return { ok: false };
    if (!C.sealed) {
      const st = this.status(C);
      if (!st.done) return { ok: false, err: st.extra.length ? 'extra' : 'missing', st };
      const its = this.itemsIn(C); C.contents = its.map(it => ({ key: it.key, mods: it.mods }));
      for (const it of its) this.app.items.remove(it);
      C.sealed = true; C.want = 0; this._rebody(C); this.app.eco.setStatus(C.cid, 'sealed'); this.app.audio?.play('lid');
      return { ok: true, sealed: true };
    }
    // wieder öffnen: Ware ordentlich hineinlegen
    C.sealed = false; C.want = 1; this._rebody(C); this.app.eco.setStatus(C.cid, 'open');
    const keys = C.contents; C.contents = [];
    this._lay(C, keys.map(k => { const it = this.app.items.create(k.key, k.mods); return it; }));
    this.app.audio?.play('lid'); return { ok: true, sealed: false };
  }
  _rebody(C) { const p = C.obj.position.clone(), q = C.obj.quaternion.clone(); this.app.phys.removeBody(C.body); this._body(C, p, q); }
  // ordentlich einräumen (Taste T)
  tidy(C) { if (C.sealed) return; const its = this.itemsIn(C); this._lay(C, its); this.auto.mark(C.id, its); this.app.audio?.play('tidy'); }
  _lay(C, its) { const I = this.inner(C); this.app.stations.lay(I.q, I.floor, CRATE_IN, its); }
  // Überzählige/falsche Ware aus einer offenen Kiste nehmen und vor die Kiste legen (Packroboter/Personal); Anzahl zurück
  ejectExtras(C) {
    if (C.sealed) return 0;
    const st = this.status(C); if (!st.extra.length) return 0;
    const want = st.extra.map(e => e.key + '|' + [...(e.mods || [])].sort().join(',')), its = this.itemsIn(C);
    const front = new THREE.Vector3(0, 0, 1).applyQuaternion(C.obj.quaternion);
    let n = 0;
    for (const w of want) {
      const it = its.find(x => x.key + '|' + [...x.mods].sort().join(',') === w); if (!it) continue;
      its.splice(its.indexOf(it), 1);
      const p = C.obj.position.clone().addScaledVector(front, .95 + n * .12); p.y = Math.max(p.y, 0) + .35;
      this.app.items.free(it, p, it.pose.q.clone(), { lin: { x: front.x * .8, y: .5, z: front.z * .8 } }); n++;
    }
    if (n) this.app.audio?.play('put');
    return n;
  }
  // ---------- tragen ----------
  pick(C) {
    if (!C.sealed || C.truck) return false;
    this.app.phys.removeBody(C.body); C.body = null; C.carried = true; return true;
  }
  drop(C, pos, quat) {
    if (C.body) { this.app.phys.removeBody(C.body); C.body = null; }   // nie zwei Körper für eine Kiste
    C.carried = false; C.obj.position.copy(pos); C.obj.quaternion.copy(quat); this._body(C, pos, quat);
  }
  attach(C, T) {
    // beim Losschicken: Kiste fährt mit (Körper weg, Mesh am Lkw)
    this.app.phys.removeBody(C.body); C.body = null; C.truck = T.i; C.state = 'truck';
    T.obj.updateMatrixWorld(true); _m.copy(T.obj.matrixWorld).invert().multiply(C.obj.matrixWorld);
    T.obj.add(C.obj); _m.decompose(C.obj.position, C.obj.quaternion, C.obj.scale);
    this.app.eco.setStatus?.(C.cid, 'loaded');
  }
  // Auftrag bezahlt → Kiste weg
  delivered(cid) { const C = this.ofContract(cid); if (C) this.remove(C); }
  remove(C) { this.auto.forget(C.id); C.obj.parent?.remove(C.obj); if (C.body) this.app.phys.removeBody(C.body); C.body = null; C.state = 'gone'; this.list.delete(C.id); }
  // Ware, die in einer offenen Kiste zur Ruhe kommt, ordentlich einräumen (nur wenn alles hineinpasst und nichts reserviert ist)
  _autoTidy(dt) {
    const A = this.app;
    for (const C of this.list.values()) {
      if (C.sealed || C.carried || C.loader || !C.body || C.state !== 'world') continue;
      const v = C.body.linvel(); if (Math.hypot(v.x, v.y, v.z) > .2) continue;
      this.auto.step(C.id, this.itemsIn(C), dt, its => {
        if (its.some(it => A.automation?.busyIt?.has(it.id) || A.staff?.res?.has('i' + it.id))) return false;
        if (pack(its.map(it => it.key), CRATE_IN).top > CRATE_IN.h + .02) return true;   // passt nicht ordentlich → so lassen
        this._lay(C, its); A.audio?.play('tidy', { vol: .5 }); A.events?.('autoTidy', { C });
      });
    }
  }
  // ---------- Platz für eine Kiste? (Abstellen, Rettung) ----------
  // frei = schneidet keine Wand/Ware/Kiste/Lkw und hat Kopffreiheit (nicht unter Lkw-Pritsche, Regalboden, Tisch)
  fits(pos, quat, ignore = null) {
    const T = this._template(), ph = this.app.phys, top = (T.top || .6) + .02;
    const groups = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK);
    const lifted = pos.clone().add(_up.set(0, .03, 0));
    if (ph.overlaps(T.boxes, lifted, quat, groups)) {
      // eigene Kiste (beim Retten) nicht mitzählen
      if (!ignore) return false;
      const hit = ph.inBox(lifted.clone().add(_up.set(0, top / 2, 0)), new THREE.Vector3((T.size?.x || 1.2) / 2 * .96, top / 2 * .96, (T.size?.z || .7) / 2 * .96), quat, groups);
      if (hit.some(o => !(o?.type === 'case' && o.C === ignore))) return false;
    }
    for (const [dx, dz] of [[0, 0], [.4, .2], [-.4, -.2], [.4, -.2], [-.4, .2]]) {   // Kopffreiheit: über der Kiste 1,2 m nichts (Lkw, Regal)
      const o = _v2.set(dx, 0, dz).applyQuaternion(quat).add(pos); o.y = pos.y + top + .02;
      if (ph.ray(o, _up.set(0, 1, 0), 1.2, ((0xffff) << 16) | (G.STATIC | G.TRUCK))) return false;
    }
    return true;
  }
  // Kiste unter/in einem Lkw (abgestellt, vom ankommenden Lkw überfahren, durchgerutscht) → daneben auf freien Boden setzen
  _unstuck() {
    const ph = this.app.phys;
    for (const C of this.list.values()) {
      if (C.carried || C.state !== 'world' || !C.body || C.loader) continue;
      const p = C.obj.position, T = this._template(), top = (T.top || .6) + .02;
      const o = _v2.copy(p); o.y += top + .02;
      const roof = ph.ray(o, _up.set(0, 1, 0), 1.5, ((0xffff) << 16) | G.TRUCK);
      if (!roof) continue;
      const q = new THREE.Quaternion().setFromAxisAngle(_up.set(0, 1, 0), new THREE.Euler().setFromQuaternion(C.obj.quaternion, 'YXZ').y);
      let best = null;
      for (let r = 1.2; r <= 7 && !best; r += .6) for (let k = 0; k < 16 && !best; k++) {
        const a = k / 16 * Math.PI * 2, c = new THREE.Vector3(p.x + Math.cos(a) * r, 0, p.z + Math.sin(a) * r);
        if (this.fits(c, q, C)) best = c;
      }
      if (!best) continue;
      ph.removeBody(C.body); C.body = null; this.drop(C, best.setY(.02), q);
      this.app.events?.('caseRescued', { C });
    }
  }
  update(dt) {
    if ((this.autoT += dt) >= .2) { this._autoTidy(this.autoT); this.autoT = 0; }
    if ((this.stuckT = (this.stuckT || 0) + dt) >= .5) { this.stuckT = 0; this._unstuck(); }
    for (const C of this.list.values()) {
      if (C.body && !C.carried) { const t = C.body.translation(), r = C.body.rotation(); C.obj.position.set(t.x, t.y, t.z); C.obj.quaternion.set(r.x, r.y, r.z, r.w);
        if (t.y < -5) { C.body.setTranslation({ x: t.x, y: 1, z: t.z }, true); C.body.setLinvel({ x: 0, y: 0, z: 0 }, true); } }
      C.open += (C.want - C.open) * Math.min(1, dt * 7);
      if (C.lid) C.lid.quaternion.copy(C.lid.userData.rest).multiply(_q.setFromAxisAngle(X, -C.open * 1.72));
    }
  }
  save() {
    return this.all().filter(C => C.state === 'world' || C.carried).map(C => ({ id: C.id, cid: C.cid, sealed: C.sealed, contents: C.contents, carried: C.carried,
      p: C.obj.getWorldPosition(new THREE.Vector3()).toArray().map(v => +v.toFixed(3)), q: C.obj.getWorldQuaternion(new THREE.Quaternion()).toArray().map(v => +v.toFixed(5)) }));
  }
}
export const clientName = (t, id) => t('client.' + id) || CLIENTS[id];
