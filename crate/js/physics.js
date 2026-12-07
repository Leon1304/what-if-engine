// Physik mit Rapier (WASM): feste Welt (Halle, Möbel), Ware als Körper aus Quadern, Kisten, Lkw (kinematisch), Spielfigur (Character Controller).
// Kollisionsgruppen: Ware stößt nicht mit der Spielfigur zusammen (man bleibt nie an Haufen hängen), Kisten/Lkw/Wände schon.
import * as THREE from 'three';
import RAPIER from 'rapier';

export const G = { STATIC: 1, ITEM: 2, PLAYER: 4, CASE: 8, TRUCK: 16, SENSOR: 32, MATE: 64 };   // MATE: Figuren der Koop-Mitspieler (nur gegen die eigene Spielfigur)
const grp = (member, filter) => ((member & 0xffff) << 16) | (filter & 0xffff);
export const GROUPS = {
  static: grp(G.STATIC, 0xffff),
  item:   grp(G.ITEM, G.STATIC | G.ITEM | G.CASE | G.TRUCK),
  case:   grp(G.CASE, G.STATIC | G.ITEM | G.CASE | G.TRUCK | G.PLAYER),
  truck:  grp(G.TRUCK, G.ITEM | G.CASE | G.PLAYER),
  player: grp(G.PLAYER, G.STATIC | G.CASE | G.TRUCK),   // nicht G.MATE: Koop-Mitspieler sind durchlässig
  mate:   grp(G.MATE, G.PLAYER),
};
const _m = new THREE.Matrix4(), _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _v = new THREE.Vector3();

export class Physics {
  async init() {
    await RAPIER.init();
    this.R = RAPIER;
    this.world = new RAPIER.World({ x: 0, y: -9.81, z: 0 });
    this.world.timestep = 1 / 60;
    // genauere Kontakte: mehr Löser-Durchgänge, damit Ware in Haufen/Kisten nicht ineinander rutscht
    const ip = this.world.integrationParameters;
    if (ip) { if ('numSolverIterations' in ip) ip.numSolverIterations = 8; if ('numAdditionalFrictionIterations' in ip) ip.numAdditionalFrictionIterations = 2; if ('maxCcdSubsteps' in ip) ip.maxCcdSubsteps = 2; }
    this.acc = 0; this.owner = new Map();      // collider handle → Besitzer (Ware, Kiste, Lkw, Möbel)
    const ground = this.world.createRigidBody(RAPIER.RigidBodyDesc.fixed());
    this.world.createCollider(RAPIER.ColliderDesc.cuboid(300, .5, 300).setTranslation(0, -.5, 0).setFriction(.9).setCollisionGroups(GROUPS.static), ground);
    this.staticBody = this.world.createRigidBody(RAPIER.RigidBodyDesc.fixed());
  }
  // Quader [{c, h, q}] (lokal zu obj) als feste Kollision; obj = Object3D mit gültiger matrixWorld
  addStatic(boxes, obj, owner = null, groups = GROUPS.static) {
    const out = [];
    for (const b of boxes) {
      _m.compose(_p.fromArray(b.c), _q.fromArray(b.q), _s.set(1, 1, 1)).premultiply(obj.matrixWorld).decompose(_p, _q, _s);
      const cd = this.R.ColliderDesc.cuboid(b.h[0] * _s.x, b.h[1] * _s.y, b.h[2] * _s.z).setTranslation(_p.x, _p.y, _p.z)
        .setRotation({ x: _q.x, y: _q.y, z: _q.z, w: _q.w }).setFriction(.8).setCollisionGroups(groups);
      const c = this.world.createCollider(cd, this.staticBody); if (owner) this.owner.set(c.handle, owner); out.push(c);
    }
    return out;
  }
  removeColliders(cols) { for (const c of cols || []) { this.owner.delete(c.handle); this.world.removeCollider(c, false); } }
  // Körper aus Quadern. type: 'dynamic' | 'kinematic' | 'fixed'
  addBody({ boxes, pos, quat, type = 'dynamic', groups = GROUPS.item, density = 500, owner = null, lin, ang, friction = .75, restitution = .08, ccd = true, sleep = false }) {
    const R = this.R;
    const d = type === 'dynamic' ? R.RigidBodyDesc.dynamic() : type === 'kinematic' ? R.RigidBodyDesc.kinematicPositionBased() : R.RigidBodyDesc.fixed();
    d.setTranslation(pos.x, pos.y, pos.z).setRotation({ x: quat.x, y: quat.y, z: quat.z, w: quat.w }).setLinearDamping(.05).setAngularDamping(.4);
    if (type === 'dynamic') { d.setCcdEnabled(ccd); if (sleep) d.setSleeping(true); }
    const body = this.world.createRigidBody(d);
    for (const b of boxes) {
      const cd = R.ColliderDesc.cuboid(b.h[0], b.h[1], b.h[2]).setTranslation(b.c[0], b.c[1], b.c[2])
        .setRotation({ x: b.q[0], y: b.q[1], z: b.q[2], w: b.q[3] }).setDensity(density).setFriction(friction).setRestitution(restitution).setCollisionGroups(groups);
      const c = this.world.createCollider(cd, body); if (owner) this.owner.set(c.handle, owner);
    }
    if (lin) body.setLinvel(lin, true);
    if (ang) body.setAngvel(ang, true);
    return body;
  }
  removeBody(body) {
    if (!body) return;
    for (let i = 0; i < body.numColliders(); i++) this.owner.delete(body.collider(i).handle);
    this.world.removeRigidBody(body);
  }
  step(dt) {
    this.acc = Math.min(this.acc + dt, 4 / 60);
    let n = 0;
    while (this.acc >= 1 / 60) { this.world.step(); this.acc -= 1 / 60; n++; }
    return n;
  }
  // Strahl: → {owner, collider, toi, point, normal} oder null
  ray(origin, dir, max = 3.2, groups = 0xffffffff, excludeBody = null, pred = null) {
    const r = new this.R.Ray({ x: origin.x, y: origin.y, z: origin.z }, { x: dir.x, y: dir.y, z: dir.z });
    const hit = this.world.castRayAndGetNormal(r, max, true, undefined, groups, undefined, excludeBody || undefined, pred ? (c => pred(this.owner.get(c.handle), c)) : undefined);
    if (!hit) return null;
    const toi = hit.timeOfImpact ?? hit.toi;
    return { owner: this.owner.get(hit.collider.handle) || null, collider: hit.collider, toi, point: new THREE.Vector3(origin.x + dir.x * toi, origin.y + dir.y * toi, origin.z + dir.z * toi), normal: new THREE.Vector3(hit.normal.x, hit.normal.y, hit.normal.z) };
  }
  // Alle Körper-Besitzer, deren Collider ein Quader (Welt) schneidet
  inBox(center, half, quat, groups = 0xffffffff) {
    const shape = new this.R.Cuboid(half.x, half.y, half.z), seen = new Set();
    this.world.intersectionsWithShape(center, quat, shape, c => { const o = this.owner.get(c.handle); if (o) seen.add(o); return true; }, undefined, groups);
    return [...seen];
  }
  // Schneidet ein Körper aus Quadern (lokal) an pos/quat bereits Ware/Kisten/Welt? (vor dem Ablegen prüfen)
  overlaps(boxes, pos, quat, groups = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK)) {
    for (const b of boxes) {
      const c = _v.fromArray(b.c).applyQuaternion(quat).add(pos), q = _q.fromArray(b.q).premultiply(quat);
      let hit = false;
      this.world.intersectionsWithShape({ x: c.x, y: c.y, z: c.z }, { x: q.x, y: q.y, z: q.z, w: q.w }, new this.R.Cuboid(b.h[0] * .96, b.h[1] * .96, b.h[2] * .96), () => { hit = true; return false; }, undefined, groups);
      if (hit) return true;
    }
    return false;
  }
  // Spielfigur: Kapsel + Character Controller
  makePlayer(pos) {
    const R = this.R;
    this.pBody = this.world.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(pos.x, pos.y + .9, pos.z));
    this.pCol = this.world.createCollider(R.ColliderDesc.capsule(.55, .32).setCollisionGroups(GROUPS.player), this.pBody);
    this.cc = this.world.createCharacterController(.02);
    this.cc.enableAutostep(.3, .25, false); this.cc.enableSnapToGround(.3);
    this.cc.setMaxSlopeClimbAngle(50 * Math.PI / 180); this.cc.setSlideEnabled(true);
    this.cc.setApplyImpulsesToDynamicBodies(true); this.cc.setCharacterMass(70);
  }
  movePlayer(delta) {
    this.cc.computeColliderMovement(this.pCol, delta, undefined, GROUPS.player);
    const m = this.cc.computedMovement(), t = this.pBody.translation();
    const n = { x: t.x + m.x, y: t.y + m.y, z: t.z + m.z };
    this.pBody.setNextKinematicTranslation(n);
    return { pos: n, grounded: this.cc.computedGrounded() };
  }
  setPlayer(pos) { this.pBody.setTranslation({ x: pos.x, y: pos.y + .9, z: pos.z }, true); this.pBody.setNextKinematicTranslation({ x: pos.x, y: pos.y + .9, z: pos.z }); }
}
export const bodyPose = (body, obj) => { const t = body.translation(), r = body.rotation(); obj.position.set(t.x, t.y, t.z); obj.quaternion.set(r.x, r.y, r.z, r.w); };
export { RAPIER };
