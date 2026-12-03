// Spielfigur aus der Ich-Perspektive: WASD, Maus (Pointer Lock), Shift = rennen, Leertaste = springen; Controller über axis (gamepad.js).
// Bewegung über Rapiers Character Controller (Stufen, Rampen, schiebt Kisten an). Kopfwippen, Schrittgeräusche über onStep.
import * as THREE from 'three';

export class Player {
  constructor(camera, phys, dom) {
    this.cam = camera; this.phys = phys; this.dom = dom;
    this.pos = new THREE.Vector3(); this.yaw = 0; this.pitch = 0; this.vy = 0; this.grounded = true;
    this.keys = {}; this.axis = null; this.locked = false; this.enabled = true; this.bob = 0; this.stepAcc = 0; this.slow = 1; this.sens = 1;
    this.eye = 1.62; this.onStep = null; this.kick = 0;
    addEventListener('keydown', e => { this.keys[e.code] = true; });
    addEventListener('keyup', e => { this.keys[e.code] = false; });
    addEventListener('blur', () => { this.keys = {}; });
    document.addEventListener('pointerlockchange', () => { this.locked = document.pointerLockElement === dom; });
    dom.addEventListener('mousemove', e => {
      if (!this.locked || !this.enabled) return;
      const s = .0022 * this.sens;
      this.yaw -= e.movementX * s; this.pitch = Math.max(-1.45, Math.min(1.45, this.pitch - e.movementY * s));
    });
  }
  lock() { if (!this.locked) this.dom.requestPointerLock?.()?.catch?.(() => {}); }
  unlock() { if (document.pointerLockElement) document.exitPointerLock(); }
  spawn(p, yaw = 0) { this.pos.copy(p); this.yaw = yaw; this.pitch = 0; this.vy = 0; this.phys.setPlayer(p); this.sync(0); }
  forward(out = new THREE.Vector3()) { return out.set(0, 0, -1).applyQuaternion(this.cam.quaternion); }
  update(dt) {
    if (this.ride) return this.ride(dt);   // fährt (Gabelstapler): Fahrzeug steuert Körper und Kamera (vehicles.js)
    const k = this.enabled ? this.keys : {};
    // Controller (gamepad.js): axis = { f, r, run } stufenlos −1…1, zusätzlich zu den Tasten
    const ax = this.enabled ? this.axis : null;
    const f = (k.KeyW || k.ArrowUp ? 1 : 0) - (k.KeyS || k.ArrowDown ? 1 : 0) + (ax?.f || 0), r = (k.KeyD || k.ArrowRight ? 1 : 0) - (k.KeyA || k.ArrowLeft ? 1 : 0) + (ax?.r || 0);
    const run = k.ShiftLeft || k.ShiftRight || ax?.run, speed = (run ? 6.2 : 3.7) * this.slow;
    const sy = Math.sin(this.yaw), cy = Math.cos(this.yaw);
    let mx = -sy * f + cy * r, mz = -cy * f - sy * r; const l = Math.hypot(mx, mz); if (l > 1) { mx /= l; mz /= l; }
    if (this.grounded) { this.vy = -1; if (k.Space && this.enabled) { this.vy = 4.6; this.grounded = false; } }
    else this.vy = Math.max(this.vy - 14 * dt, -20);
    const res = this.phys.movePlayer({ x: mx * speed * dt, y: this.vy * dt, z: mz * speed * dt });
    const was = this.grounded; this.grounded = res.grounded && this.vy <= 0;
    if (!was && this.grounded && this.vy < -6) this.onStep?.(1.4);
    this.pos.set(res.pos.x, res.pos.y - .9, res.pos.z);
    const moving = l > .1 && this.grounded;
    if (moving) { this.bob += dt * speed * 2.1; this.stepAcc += dt * speed; if (this.stepAcc > (run ? 1.7 : 1.45)) { this.stepAcc = 0; this.onStep?.(run ? 1.1 : .8); } }
    else this.bob += (Math.round(this.bob / Math.PI) * Math.PI - this.bob) * Math.min(1, dt * 8);
    this.sync(dt);
  }
  sync(dt) {
    this.kick = Math.max(0, this.kick - dt * 6);
    const ba = this.bobAmt ?? 1;   // Kopfwippen abschaltbar (Einstellung camBob)
    this.cam.position.set(this.pos.x, this.pos.y + this.eye + Math.abs(Math.sin(this.bob)) * .035 * ba, this.pos.z);
    this.cam.rotation.set(this.pitch + this.kick * .05, this.yaw, Math.sin(this.bob) * .004 * ba, 'YXZ');
  }
}
