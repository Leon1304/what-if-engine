// Personentüren der Halle (Leon 02.12.2026): Teile door_* aus hall.glb (Wurzel hall), Konvention wie door_yard:
//   Teil mit userData axis ('z' = Hochachse, Blender), open (Winkel), w/h; Marke spot_<teil> (Öffnung, +z nach außen); optional Prop lock_until = Ausbau
//   (am Teil oder an der Marke): bis zu diesem Kauf abgeschlossen (zu, Kollision aktiv, Hinweis beim Anschauen).
//   door_yard: Ostwand y 9,75…10,75 zum Lkw-Hof, von Anfang an offen (Leon 03.12.2026).
//   door_lot: Tür zum Grundstück Süd (EMPIRE.md), lock_until 'lot_south' – fehlt in älteren hall.glb, dann läuft nur door_yard.
// Automatiktür mit Obentürschließer: öffnet, sobald Spieler, Koop-Mitspieler, Personal oder Wachleute näher als OPEN_R an der Öffnung sind
// (auch Beamte bei einer Razzia, Besucher), und fällt CLOSE_DELAY s nach dem letzten Kontakt langsam wieder zu. Die Kollision (col-Quader des Teils) dreht mit dem Blatt.
// Ein Prop zone am Teil/an der Marke (ältere hall.glb: z_dock3) wird ignoriert.
// Öffnet der Spieler selbst die geschlossene Hoftür, geht app.events('yardDoor') (Erklär-Karte, firsttime.js).
// Kein eigener Spielstand: Winkel folgt nur den Positionen und dem Ausbau (Koop: Host und Gäste rechnen dasselbe).
// Schnittstelle: app.hallDoor.state(name = 'door_yard') → { open, ang, locked } · app.hallDoor.near(p) · app.hallDoor.door(name) · app.hallDoor.D (= door_yard)
import * as THREE from 'three';
import * as A from './assets.js';

const OPEN_R = 2.2, CLOSE_DELAY = 1.4, OPEN_SPEED = 3.3, CLOSE_SPEED = 1.1;   // m, s, rad/s
const AXES = { z: new THREE.Vector3(0, 1, 0), x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1) };   // Blender-Achse → three.js
const _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _m = new THREE.Matrix4();
const FB_BOX = [{ c: [0, 1.05, .5], h: [.03, 1.05, .5], q: [0, 0, 0, 1] }];

export class HallDoor {
  constructor() { this.name = 'halldoor'; this.doors = []; this.clock = 0; }
  init(app) {
    this.app = app; app.hallDoor = this;
    const W = app.world;
    for (const file of ['hall']) {   // world.js lässt diese Teile aus der statischen Halle weg
      const r = A.tpl(file); if (!r) continue;
      for (const [name, node] of Object.entries(A.partNodes(file))) {
        if (!/^door_/.test(name)) continue;
        const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
        m.decompose(g.position, g.quaternion, g.scale); app.scene.add(g); g.updateMatrixWorld(true);
        const ud = node.userData || {}, sp = W.spots['spot_' + name];
        const boxes = A.colBoxes(node, node), D = {
          name, obj: g, rest: g.quaternion.clone(), max: +(ud.open ?? 1.62), axis: AXES[ud.axis] || AXES.z, boxes: boxes.length ? boxes : FB_BOX,
          lockUntil: ud.lock_until || sp?.ud?.lock_until || null, ang: 0, hold: 0,
          mid: sp ? sp.p.clone().setY(0) : new THREE.Vector3().setFromMatrixPosition(g.matrixWorld).setY(0),
        };
        D.cols = app.phys.addStatic(D.boxes, g, { type: 'halldoor', obj: g, door: name });
        this.doors.push(D);
      }
    }
    this.doors.sort((a, b) => (a.name === 'door_yard' ? -1 : b.name === 'door_yard' ? 1 : 0));
    // Hinweis an einer abgeschlossenen Tür (Anschauen) und Rütteln mit E
    app.hooks.push({ owner: 'halldoor', prompt: (ia, P) => this._prompt(ia, P), use: ia => this._use(ia) });
  }
  get D() { return this.door('door_yard'); }   // Hoftür (Tests, layout-test.mjs)
  get ang() { return this.D?.ang ?? 0; }
  door(name) { return this.doors.find(D => D.name === name) || null; }
  isLocked(D) { return !!(D?.lockUntil && !this.app.eco?.has(D.lockUntil)); }
  get locked() { return this.isLocked(this.D); }   // Hoftür: nie abgeschlossen (Text door.locked bleibt für alte Stände/Tests ungenutzt)
  // Wer steht an der Tür? (Spieler, Koop-Figuren, Personal)
  near(p, r = OPEN_R, D = this.D) { return !!D && Math.hypot(p.x - D.mid.x, p.z - D.mid.z) < r; }
  _someoneNear(D) {
    const app = this.app;
    if (this.near(app.camera.position, OPEN_R, D)) return 'player';
    for (const P of app.coop?.players?.values?.() || []) if (P.w?.pos && this.near(P.w.pos, OPEN_R, D)) return 'coop';
    for (const w of app.staff?.workers || []) if (w.pos && this.near(w.pos, OPEN_R, D)) return 'staff';
    for (const C of app.police?.R?.cops || []) if (C.w?.pos && this.near(C.w.pos, OPEN_R, D)) return 'police';
    for (const F of app.evVisit?.figs?.values?.() || []) if (F.w?.pos && this.near(F.w.pos, OPEN_R, D)) return 'visitor';   // Besucher (z. B. Pizza-Kurier, consume.js)
    for (const w of app.guards?.figs?.() || []) if (this.near(w.pos, OPEN_R, D)) return 'guard';   // Wachleute (guards.js)
    return null;
  }
  update(dt) {
    this.clock += dt;
    for (const D of this.doors) this._step(D, dt);
  }
  _step(D, dt) {
    const locked = this.isLocked(D), who = locked ? null : this._someoneNear(D);
    if (who === 'player' && D.name === 'door_yard' && D.ang === 0 && D.hold === 0) this.app.events?.('yardDoor');
    if (who) D.hold = CLOSE_DELAY; else D.hold = locked ? 0 : Math.max(0, D.hold - dt);
    const target = D.hold > 0 ? D.max : 0, prev = D.ang, sgn = Math.sign(D.max) || 1, a = Math.abs(D.ang), tA = Math.abs(target);
    const nA = tA > a ? Math.min(tA, a + OPEN_SPEED * dt) : Math.max(tA, a - CLOSE_SPEED * dt * (.35 + .65 * Math.min(1, a / .5)));
    D.ang = nA * sgn;
    if (D.ang === prev) return;
    D.obj.quaternion.copy(D.rest).multiply(_q.setFromAxisAngle(D.axis, D.ang)); D.obj.updateMatrixWorld(true);
    // Kollision folgt dem Blatt (feste Quader am statischen Körper: Lage neu setzen)
    D.cols.forEach((c, i) => {
      const b = D.boxes[i] || D.boxes[0];
      _m.compose(_p.fromArray(b.c), _q.fromArray(b.q), _s.set(1, 1, 1)).premultiply(D.obj.matrixWorld).decompose(_p, _q, _s);
      c.setTranslationWrtParent({ x: _p.x, y: _p.y, z: _p.z }); c.setRotationWrtParent({ x: _q.x, y: _q.y, z: _q.z, w: _q.w });
    });
    const d = Math.hypot(this.app.camera.position.x - D.mid.x, this.app.camera.position.z - D.mid.z), vol = Math.max(0, 1 - d / 18);
    if (vol > .05 && prev === 0 && D.ang !== 0) this.app.audio?.play?.('door', { vol: .7 * vol });
    if (vol > .05 && prev !== 0 && D.ang === 0) this.app.audio?.play?.('door', { vol: .7 * vol, shut: true });
  }
  // abgeschlossene Tür im Blick?
  _lockedAt(ia) { const o = ia.target?.owner; if (o?.type !== 'halldoor') return null; const D = this.door(o.door); return D && this.isLocked(D) ? D : null; }
  _prompt(ia, P) {
    const D = this._lockedAt(ia); if (!D) return false;
    const t = this.app.t; P.title = t('est.door.' + D.name.slice(5)); P.sub = t('est.locked', { up: t('up.' + D.lockUntil) }); return true;
  }
  _use(ia) {
    const D = this._lockedAt(ia); if (!D) return false;
    const t = this.app.t; this.app.audio?.play?.('rattle', { vol: .6 }); this.app.ui?.toast(t('est.locked', { up: t('up.' + D.lockUntil) }), 'bad'); return true;
  }
  state(name = 'door_yard') { const D = this.door(name); return { open: !!D && Math.abs(D.ang) > .05, ang: D ? +D.ang.toFixed(3) : 0, locked: this.isLocked(D), has: !!D }; }
}
