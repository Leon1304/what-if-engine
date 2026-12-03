// Ware im Spiel: jedes Teil hat einen Physik-Körper (frei), liegt in der Hand, ist in einer Kiste verpackt,
// steckt im Schraubstock (mount) oder hängt an der Wand (display). Gezeichnet wird je Warenart mit InstancedMesh (wenige Draw Calls).
import * as THREE from 'three';
import { kind, kindId } from './assets.js';
import { GROUPS } from './physics.js';
import { kindOf } from './data.js';

const _m = new THREE.Matrix4(), _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(1, 1, 1);
const ZERO = new THREE.Matrix4().makeScale(0, 0, 0);
const DENS = { w: 650, k: 260, m: 900, a: 900 };

export class Items {
  constructor(scene, phys) {
    this.scene = scene; this.phys = phys; this.map = new Map(); this.pools = new Map(); this.nextId = 1;
  }
  _pool(K) {
    let P = this.pools.get(K.id); if (P) return P;
    P = { K, cap: 0, n: 0, meshes: [], ids: [] };
    this._grow(P, 16); this.pools.set(K.id, P); return P;
  }
  _grow(P, cap) {
    const old = P.meshes; P.meshes = [];
    for (const part of P.K.parts) {
      const im = new THREE.InstancedMesh(part.geometry, part.material, cap);
      im.castShadow = !part.material.transparent; im.receiveShadow = true; im.frustumCulled = false; im.count = P.n;
      im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.scene.add(im); P.meshes.push(im);
    }
    if (old.length) {
      for (let i = 0; i < P.n; i++) { old[0].getMatrixAt(i, _m); for (const im of P.meshes) im.setMatrixAt(i, _m); }
      for (const im of old) { this.scene.remove(im); im.dispose(); }
    }
    P.cap = cap;
  }
  _addInst(it) {
    const P = this._pool(it.K); if (P.n >= P.cap) this._grow(P, P.cap * 2);
    it.slot = P.n; P.ids[P.n] = it; P.n++;
    for (const im of P.meshes) { im.count = P.n; im.setMatrixAt(it.slot, ZERO); im.instanceMatrix.needsUpdate = true; }
  }
  _delInst(it) {
    const P = this.pools.get(it.K.id); if (!P || it.slot < 0) return;
    const last = P.n - 1, other = P.ids[last];
    if (other !== it) { for (const im of P.meshes) { im.getMatrixAt(last, _m); im.setMatrixAt(it.slot, _m); } other.slot = it.slot; P.ids[it.slot] = other; }
    P.ids[last] = undefined; P.n--; it.slot = -1;
    for (const im of P.meshes) { im.count = P.n; im.instanceMatrix.needsUpdate = true; }
  }
  setMatrix(it, m) {
    const P = this.pools.get(it.K.id); if (!P || it.slot < 0) return;
    if (it.hide) m = ZERO;   // eigene Darstellung (ammobox.js: offene Munitionsschachtel) – Instanz bleibt unsichtbar, Lage/Körper unverändert
    for (const im of P.meshes) { im.setMatrixAt(it.slot, m); im.instanceMatrix.needsUpdate = true; }
  }
  // ---------- Leben eines Teils ----------
  create(key, mods = [], id = null) {
    const K = kind(key, mods);
    const it = { id: id ?? this.nextId++, key, mods: K.mods, K, state: 'none', body: null, slot: -1, ref: null, pose: { p: new THREE.Vector3(), q: new THREE.Quaternion() } };
    if (id && id >= this.nextId) this.nextId = id + 1;
    this.map.set(it.id, it); return it;
  }
  // frei mit Physik an pos/quat (Welt)
  free(it, pos, quat, opt = {}) {
    this._clear(it);
    it.state = 'free'; it.ref = null;
    it.body = this.phys.addBody({ boxes: it.K.boxes, pos, quat, groups: GROUPS.item, density: DENS[it.K.t] || 600, owner: it, lin: opt.lin, ang: opt.ang, sleep: opt.sleep });
    this._addInst(it); it.pose.p.copy(pos); it.pose.q.copy(quat); this._write(it);
    return it;
  }
  // fest an einer Stelle (Schraubstock, Haken): fester Körper, damit man draufzielen kann
  fixed(it, pos, quat, state = 'mount', ref = null) {
    this._clear(it);
    it.state = state; it.ref = ref;
    it.body = this.phys.addBody({ boxes: it.K.boxes, pos, quat, type: 'fixed', groups: GROUPS.item, owner: it });
    this._addInst(it); it.pose.p.copy(pos); it.pose.q.copy(quat); this._write(it);
  }
  // unsichtbar ohne Körper: in der Hand oder verpackt
  stash(it, state, ref = null) { this._clear(it); it.state = state; it.ref = ref; }
  // sichtbar ohne Physik (Förderband, Greifer, Drohne – automation.js); Lage danach per move()
  show(it, pos, quat, state = 'auto', ref = null) { this._clear(it); it.state = state; it.ref = ref; this._addInst(it); it.pose.p.copy(pos); it.pose.q.copy(quat); this._write(it); }
  move(it, pos, quat) { it.pose.p.copy(pos); if (quat) it.pose.q.copy(quat); this._write(it); }
  remove(it) { this._clear(it); it.state = 'gone'; this.map.delete(it.id); }
  _clear(it) {
    if (it.body) { this.phys.removeBody(it.body); it.body = null; }
    if (it.slot >= 0) this._delInst(it);
  }
  // Mods geändert → neue Darstellung/Kollision
  remodel(it, mods) {
    const state = it.state, p = it.pose.p.clone(), q = it.pose.q.clone(), ref = it.ref;
    this._clear(it); it.K = kind(it.key, mods); it.mods = it.K.mods;
    if (state === 'free') this.free(it, p, q); else if (state === 'mount' || state === 'display' || state === 'bench') this.fixed(it, p, q, state, ref); else it.state = state;
  }
  _write(it) { _m.compose(it.pose.p, it.pose.q, _s); this.setMatrix(it, _m); }
  // Pro Bild: wache Körper → Matrizen
  sync() {
    let awake = 0;
    for (const it of this.map.values()) {
      if (it.state !== 'free' || !it.body || it.body.isSleeping()) continue;
      awake++;
      const t = it.body.translation(), r = it.body.rotation();
      it.pose.p.set(t.x, t.y, t.z); it.pose.q.set(r.x, r.y, r.z, r.w);
      if (t.y < -5) { it.body.setTranslation({ x: t.x, y: 1.5, z: t.z }, true); it.body.setLinvel({ x: 0, y: 0, z: 0 }, true); }   // durch den Boden gefallen → zurück
      this._write(it);
    }
    return awake;
  }
  // Teil per Strahl treffen
  ofCollider(owner) { return owner && owner.K && this.map.get(owner.id) === owner ? owner : null; }
  count() { return this.map.size; }
  byState(s) { return [...this.map.values()].filter(it => it.state === s); }
  // ---------- Speichern ----------
  save() {
    return [...this.map.values()].filter(it => it.state !== 'gone').map(it => ({
      id: it.id, key: it.key, mods: it.mods, s: it.state, ref: it.ref,
      p: it.pose.p.toArray().map(v => +v.toFixed(4)), q: it.pose.q.toArray().map(v => +v.toFixed(5)),
    }));
  }
}
export const isWeapon = it => it && it.key.startsWith('w:');
export const handWeight = it => kindOf(it.key).hand;
export const sameKind = (a, b) => kindId(a.key, a.mods) === kindId(b.key, b.mods);
