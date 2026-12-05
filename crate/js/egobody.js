// Eigener Körper in der Ich-Sicht (Leon 05.12.2026: „wenn man runterschaut, auch einen Körper mit Beinen und Schuhen sehen“ – vorher nur Gürtel/Weste).
// Figur cust_1 aus people.glb (Lederjacke, schwarze Jeans, Stiefel; Jacke im Braun der Ärmel aus hands.glb), Kopf und Arme aus
// (die Arme zeichnet hands.js in eigener Projektion); der Kopf wirft nur noch Schatten (Material ohne Farbe/Tiefe), Oberkörper, Hüfte, Beine und Schuhe bleiben sichtbar.
// Steht an den Füßen des Spielers, BACK hinter dem Auge (die Augen sitzen vor der Wirbelsäule; so liegt die Kamera nicht im Hals),
// Hüfte folgt dem Blick (im Stand erst ab TURN0 Abweichung – dann kleine Schritte), Gang über staff._animate = Funktion der gelaufenen Strecke.
// Gürtel/Weste (defense.js df_body) bekommen dieselbe Lage. Sichtbar wie df_body (spielen, nicht im Fahrzeug/Kamerafahrt) und mit dem Schalter „Hände“.
// Schnittstelle: app.egoBody · w (Figur, Tests) · heading
import * as THREE from 'three';

const BACK = .1, DOWN = .04, LEAN = .16, TURN0 = .7, LEATHER = { ppl_leather: 0x4f3626, ppl_leather_d: 0x2a1d15 };   // hands.glb: hand_leather / hand_leather_d
const HIDE = ['head', 'arm_l', 'forearm_l', 'arm_r', 'forearm_r'], SHADOW = ['head'];   // Oberkörper bleibt; damit er Beine und Schuhe nicht verdeckt, lehnt sich die Figur beim Blick nach unten zurück (frame)
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));

export class EgoBody {
  constructor() { this.name = 'egobody'; this.w = null; this.heading = 0; this.last = null; }
  init(app) { this.app = app; app.egoBody = this; }
  _build() {
    const a = this.app, f = a.staff?._figure?.('cust_1'); if (!f?.parts?.hips) return null;
    const parts = new Set(Object.values(f.parts)), shadowOnly = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false });
    const own = (g, fn) => { for (const c of g.children) if (!parts.has(c)) c.traverse(o => { if (o.isMesh) fn(o); }); };   // nur die eigenen Teile, nicht angehängte Körperteile
    for (const n of new Set([...HIDE, ...SHADOW])) { const g = f.parts[n]; if (!g) continue; own(g, o => { if (SHADOW.includes(n)) { o.material = shadowOnly; o.castShadow = true; o.receiveShadow = false; o.userData.noAO = true; } else o.visible = false; }); }
    const tint = new Map();
    f.obj.traverse(o => {
      if (!o.isMesh || o.material === shadowOnly) return;
      const hex = LEATHER[o.material?.name]; if (hex != null) { let m = tint.get(o.material); if (!m) { m = o.material.clone(); m.color.setHex(hex); tint.set(o.material, m); } o.material = m; }
      o.castShadow = true; o.receiveShadow = true;
    });
    f.cup.visible = f.drill.visible = false;
    const w = { id: 0, role: 'ego', ...f, pos: new THREE.Vector3(1e5, 0, 1e5),   // pos weit weg: staff._animate spielt Schritte nach Entfernung – die eigenen Schritte kommen schon vom Spieler
      heading: 0, dist: 0, walkW: 0, speedNow: 0, turning: false, act: null, carry: [], case: null, sit: null, cur: {}, stepN: 0, dt: 0 };
    w.cur.hy = 0;
    for (const n of ['hips', 'torso', 'head', 'arm_l', 'forearm_l', 'arm_r', 'forearm_r', 'leg_l', 'shin_l', 'leg_r', 'shin_r']) w.cur[n] ||= [0, 0, 0];
    a.scene.add(w.obj); return w;
  }
  frame(dt) {
    const a = this.app, p = a.player, D = a.defense; if (!p || !a.staff) return;
    const show = (D?.body ? D.body.visible : a.ui?.mode === 'play' && !p.ride && !a.cine?.run) && a.gfx('hands') !== false;
    if (!this.w) { if (!show) return; this.w = this._build(); if (!this.w) return; this.heading = p.yaw; }
    const w = this.w; w.obj.visible = show; if (!show) { this.last = null; return; }
    // Bewegung seit dem letzten Bild (Sprung > 1 m = Teleport, zählt nicht)
    const pos = p.pos, L = this.last || (this.last = pos.clone()), d = Math.hypot(pos.x - L.x, pos.z - L.z); L.copy(pos);
    const moved = d < 1 ? d : 0, sp = moved / Math.max(dt, 1e-4);
    // Hüfte: beim Gehen dem Blick nach, im Stand erst bei größerer Abweichung (dann Schritt auf der Stelle)
    const diff = wrap(p.yaw - this.heading), turn = sp > .2 || Math.abs(diff) > TURN0 || this.turnT > 0;
    if (Math.abs(diff) > TURN0) this.turnT = .35;
    this.turnT = Math.max(0, (this.turnT || 0) - dt);
    if (turn) { const s = diff * Math.min(1, dt * (sp > .2 ? 10 : 7)); this.heading = wrap(this.heading + s); w.dist += Math.abs(s) * .25; w.turning = Math.abs(s) > 1e-3; }
    w.dist += moved; w.speedNow = sp;
    const kd = Math.min(1, Math.max(0, (-p.pitch - .35) / .95)), back = BACK + DOWN * kd * kd * (3 - 2 * kd);   // Blick nach unten: Kopf beugt sich vor → Körper rückt zurück (Kragen/Schultern aus dem Bild, Beine und Schuhe sichtbar)
    const h = this.heading, bx = Math.sin(h) * back, bz = Math.cos(h) * back;
    const lean = LEAN * kd * kd * (3 - 2 * kd);
    w.obj.position.set(pos.x + bx, pos.y, pos.z + bz); w.obj.rotation.set(-lean, h + Math.PI, 0, 'YXZ');   // Figur schaut nach +z, Spieler nach −z; beim Blick nach unten leicht zurückgelehnt (um die Füße): Hüfte weicht zurück, Beine schräg nach vorn ins Bild
    a.staff._animate(w, dt);
    if (D?.body) { D.body.position.set(pos.x + bx, pos.y, pos.z + bz); D.body.rotation.set(lean, h, 0, 'YXZ'); }   // Gürtel/Weste an derselben Hüfte
  }
  clear() { this.last = null; }
}
