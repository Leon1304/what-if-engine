// Personentür zum Lkw-Hof (Leon 02.12.2026): Teil door_yard aus hall.glb (Ostwand, y 9,75…10,75, Band außen an der Nordseite).
// Automatiktür mit Obentürschließer: öffnet, sobald Spieler, Koop-Mitspieler oder Personal näher als OPEN_R an der Öffnung (Marke spot_door_yard)
// sind (auch Beamte bei einer Razzia), und fällt CLOSE_DELAY s nach dem letzten Kontakt langsam wieder zu. Die Kollision (col-Quader des Teils) dreht mit dem Blatt.
// Von Anfang an offen (Leon 03.12.2026). Ein Prop zone am Teil/an der Marke (ältere hall.glb: z_dock3) wird ignoriert; locked bleibt immer false.
// Öffnet der Spieler selbst die geschlossene Tür, geht app.events('yardDoor') (Erklär-Karte, firsttime.js).
// Kein eigener Spielstand: Winkel folgt nur den Positionen (Koop: Host und Gäste rechnen dasselbe).
// Schnittstelle: app.hallDoor.state() → { open, ang, locked } · app.hallDoor.near(p)
import * as THREE from 'three';
import * as A from './assets.js';

const OPEN_R = 2.2, CLOSE_DELAY = 1.4, OPEN_SPEED = 3.3, CLOSE_SPEED = 1.1;   // m, s, rad/s
const UP = new THREE.Vector3(0, 1, 0);
const _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _m = new THREE.Matrix4();

export class HallDoor {
  constructor() { this.name = 'halldoor'; this.D = null; this.ang = 0; this.hold = 0; this.clock = 0; }
  init(app) {
    this.app = app; app.hallDoor = this;
    const W = app.world, r = A.tpl('hall'), node = A.partNodes('hall').door_yard;
    if (!r || !node) return;   // alte hall.glb ohne Tür
    const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
    m.decompose(g.position, g.quaternion, g.scale); app.scene.add(g); g.updateMatrixWorld(true);
    const ud = node.userData || {}, sp = W.spots.spot_door_yard;
    const boxes = A.colBoxes(node, node);
    this.D = {
      obj: g, rest: g.quaternion.clone(), max: +(ud.open ?? 1.62), boxes,
      mid: sp ? sp.p.clone().setY(0) : new THREE.Vector3().setFromMatrixPosition(g.matrixWorld).setY(0),
      cols: app.phys.addStatic(boxes.length ? boxes : [{ c: [0, 1.05, .5], h: [.03, 1.05, .5], q: [0, 0, 0, 1] }], g, { type: 'halldoor', obj: g })
    };
    if (!boxes.length) this.D.boxes = [{ c: [0, 1.05, .5], h: [.03, 1.05, .5], q: [0, 0, 0, 1] }];
  }
  get locked() { return false; }   // früher an Zone Tor 3 gebunden (Text door.locked bleibt für alte Stände/Tests ungenutzt)
  // Wer steht an der Tür? (Spieler, Koop-Figuren, Personal)
  near(p, r = OPEN_R) { return !!this.D && Math.hypot(p.x - this.D.mid.x, p.z - this.D.mid.z) < r; }
  _someoneNear() {
    const app = this.app;
    if (this.near(app.camera.position)) return 'player';
    for (const P of app.coop?.players?.values?.() || []) if (P.w?.pos && this.near(P.w.pos)) return 'coop';
    for (const w of app.staff?.workers || []) if (w.pos && this.near(w.pos)) return 'staff';
    for (const C of app.police?.R?.cops || []) if (C.w?.pos && this.near(C.w.pos)) return 'police';
    for (const F of app.evVisit?.figs?.values?.() || []) if (F.w?.pos && this.near(F.w.pos)) return 'visitor';   // Besucher (z. B. Pizza-Kurier, consume.js)
    return null;
  }
  update(dt) {
    const D = this.D; if (!D) return;
    this.clock += dt;
    const who = this._someoneNear();
    if (who === 'player' && this.ang === 0 && this.hold === 0) this.app.events?.('yardDoor');
    if (who) this.hold = CLOSE_DELAY; else this.hold = Math.max(0, this.hold - dt);
    const target = this.hold > 0 ? D.max : 0, prev = this.ang;
    this.ang = target > this.ang ? Math.min(target, this.ang + OPEN_SPEED * dt) : Math.max(target, this.ang - CLOSE_SPEED * dt * (.35 + .65 * Math.min(1, this.ang / .5)));
    if (this.ang === prev) return;
    D.obj.quaternion.copy(D.rest).multiply(_q.setFromAxisAngle(UP, this.ang)); D.obj.updateMatrixWorld(true);
    // Kollision folgt dem Blatt (feste Quader am statischen Körper: Lage neu setzen)
    D.cols.forEach((c, i) => {
      const b = D.boxes[i] || D.boxes[0];
      _m.compose(_p.fromArray(b.c), _q.fromArray(b.q), _s.set(1, 1, 1)).premultiply(D.obj.matrixWorld).decompose(_p, _q, _s);
      c.setTranslationWrtParent({ x: _p.x, y: _p.y, z: _p.z }); c.setRotationWrtParent({ x: _q.x, y: _q.y, z: _q.z, w: _q.w });
    });
    const d = Math.hypot(this.app.camera.position.x - D.mid.x, this.app.camera.position.z - D.mid.z), vol = Math.max(0, 1 - d / 18);
    if (vol > .05 && prev === 0 && this.ang > 0) this.app.audio?.play?.('door', { vol: .7 * vol });
    if (vol > .05 && prev > 0 && this.ang === 0) this.app.audio?.play?.('door', { vol: .7 * vol, shut: true });
  }
  state() { return { open: this.ang > .05, ang: +this.ang.toFixed(3), locked: this.locked }; }
}
