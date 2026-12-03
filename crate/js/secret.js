// Versteckter Knopf (Leons Wunsch, 02.12.2026 besser versteckt): kleiner roter Not-Aus-Knopf in einem Gehäuse UNTER der Tischplatte des
// Büro-Schreibtischs (Kniebereich, links hinter der Vorderkante, Knopf schräg nach unten zum Sitzplatz). Im Stehen verdeckt ihn die Platte;
// man sieht ihn nur, wenn man sich hinkniet (C halten) und von vorn/schräg vorn unter den Tisch schaut (Stuhl, Container, PC verdecken ihn).
// Drücken (E oder linke Maus) → +100 000 $ (Logbuch „Fundsache“). Erster Fund: +500 Erfahrung; danach +50 Erfahrung höchstens einmal je
// Spielminute (eco.S.vault.btn / btnT). Kurze Sperre gegen Dauerfeuer; die Kappe federt sichtbar ein.
// Knien: Taste C (halten) senkt die Augenhöhe (player.eye) weich auf 0,62 m – auch für Gäste im Koop (lokal).
import * as THREE from 'three';

export const SECRET_PAY = 100000;
export const SECRET_XP = { first: 500, again: 50, every: 60 };
// Lage am Schreibtisch (desk.obj, Ursprung Mitte/Boden, +z = Sitzseite): unter der Platte (Unterkante 0,716 m), 0,2 m hinter der Vorderkante
export const LOCAL = new THREE.Vector3(-.45, .716, .2);
const TILT = .6;                                   // Knopf-Fläche schräg nach unten-vorn (rad)
const REACH = 2.2, HIT_R = .035, COOLDOWN = .6, PRESS = .28;
const EYE = 1.62, CROUCH = .62;
// Verdeckende Teile des Schreibtischs (desk-lokal, three-Achsen; aus b_props.py build_desk): [min, max]
const OCC = [
  [[-.81, .716, -.41], [.81, .77, .41]],          // Tischplatte samt Zarge
  [[.3, 0, -.37], [.78, .716, .382]],              // Schubladen-Container rechts
  [[-.73, .3, -.35], [.3, .715, -.33]],            // Sichtblende hinten
  [[-.66, 0, -.25], [-.46, .47, .25]],             // PC-Turm
  [[-.79, 0, -.03], [-.73, .72, .03]],             // Tischbein links (Pfosten)
  [[-.785, .69, -.35], [-.735, .72, .35]],         // obere Traverse links
  [[-.79, 0, -.36], [-.73, .035, .36]],            // Fußtraverse links
];
const CHAIR = { c: new THREE.Vector3(.05, .5, .66), h: new THREE.Vector3(.31, .5, .31), ry: .25 };   // Bürostuhl (Kollisionsquader des Modells)
const _v = new THREE.Vector3(), _o = new THREE.Vector3(), _d = new THREE.Vector3(), _i = new THREE.Matrix4(), _q = new THREE.Quaternion();

export class Secret {
  constructor() { this.name = 'secret'; this.obj = null; this.cap = null; this.led = null; this.at = -1e9; }
  init(app) {
    this.app = app;
    app.hooks.push({ use: ia => this._try(ia), primary: ia => this._try(ia), prompt: (ia, P) => this._prompt(ia, P) });
  }
  refresh() {
    const desk = this.app.stations?.desk; if (!desk?.obj) return;
    if (!this.obj) this.obj = build();
    if (this.obj.parent !== desk.obj) { desk.obj.add(this.obj); this.obj.position.copy(LOCAL); this.obj.rotation.set(0, 0, 0); }
    this.cap = this.obj.userData.cap; this.led = this.obj.userData.led; this.face = this.obj.userData.face;
  }
  clear() { this.at = -1e9; }
  // Knien (C halten): Augenhöhe weich absenken; im Fahrzeug, im Laptop oder mit getragener Kiste nicht
  update(dt) {
    const P = this.app.player; if (!P) return;
    const want = P.enabled && !P.ride && P.keys.KeyC && !this.app.interact?.carry && this.app.ui?.mode === 'play' ? CROUCH : EYE;
    if (P.eye !== want) { P.eye += (want - P.eye) * Math.min(1, dt * 9); if (Math.abs(want - P.eye) < .004) P.eye = want; }
    this.crouch = P.eye < 1.2;
  }
  // Bild = Funktion der Zeit seit dem letzten Druck (kein aufaddierter Zustand)
  frame() {
    if (!this.cap) return;
    const s = (this.app.time - this.at) / PRESS, k = s >= 0 && s < 1 ? Math.sin(Math.min(1, s * 2.2) * Math.PI / 2) * (1 - Math.max(0, s - .45) / .55) : 0;
    this.cap.position.z = this.cap.userData.z0 - k * .008;
    this.led.material.emissiveIntensity = k > 0 ? 4 : .6 + .4 * Math.sin(this.app.time * 2.5);
  }
  // Mitte der Knopfkappe (Welt) und Blickrichtung der Fläche
  _pose() {
    this.face.updateWorldMatrix(true, false);
    return { c: this.face.getWorldPosition(new THREE.Vector3()), n: new THREE.Vector3(0, 0, 1).applyQuaternion(this.face.getWorldQuaternion(_q)) };
  }
  // Sieht ein Auge (Welt) die Knopfkappe? Fläche zugewandt, freie Sicht an Tischplatte, Container, PC, Bein und Stuhl vorbei.
  visible(eye) {
    if (!this.obj?.parent) return false;
    const { c, n } = this._pose(); _d.copy(eye).sub(c); const L = _d.length(); if (L < .05) return false; _d.divideScalar(L);
    if (_d.dot(n) < .2) return false;                 // Fläche von der Seite/hinten
    const desk = this.obj.parent; desk.updateMatrixWorld(true); _i.copy(desk.matrixWorld).invert();
    const a = _o.copy(c).addScaledVector(_d, .012).applyMatrix4(_i), b = _v.copy(eye).applyMatrix4(_i);
    for (const [mn, mx] of OCC) if (segBox(a, b, mn, mx)) return false;
    // Stuhl: Strecke in Stuhl-Koordinaten
    const ca = Math.cos(-CHAIR.ry), sa = Math.sin(-CHAIR.ry), tr = p => { const x = p.x - CHAIR.c.x, z = p.z - CHAIR.c.z; return new THREE.Vector3(x * ca + z * sa, p.y - CHAIR.c.y, -x * sa + z * ca); };
    const h = CHAIR.h;
    if (segBox(tr(a), tr(b), [-h.x, -h.y, -h.z], [h.x, h.y, h.z])) return false;
    return true;
  }
  // Strahl aus der Bildmitte trifft den Knopf (und nichts davor)?
  _hit(ia) {
    if (!this.obj?.parent || !ia.origin || !ia.dir) return false;
    const { c } = this._pose(), v = c.clone().sub(ia.origin), d = v.dot(ia.dir);
    if (d < 0 || d > REACH || v.lengthSq() - d * d > HIT_R * HIT_R) return false;
    if (!this.visible(ia.origin)) return false;
    const f = ia.far, desk = this.app.stations?.desk;
    return !f || f.owner === desk || f.toi >= d - .05;   // die Tisch-Hitbox umschließt den Knopf → eigene Verdeckungsprüfung oben
  }
  _try(ia) {
    if (!this._hit(ia)) return false;
    const A = this.app; if (A.time - this.at < COOLDOWN) return true;
    this.at = A.time;
    A.eco.earn(SECRET_PAY, 'secret');
    const V = A.vault?.S || (A.eco.S.vault ||= {}), now = A.eco.S.time;
    let xp = 0;
    if (!V.btn) { V.btn = true; V.btnT = now; xp = SECRET_XP.first; }
    else if (!(now - (V.btnT ?? -1e9) < SECRET_XP.every)) { V.btnT = now; xp = SECRET_XP.again; }
    if (xp) A.gainXp?.(xp);
    A.audio?.play('click'); A.audio?.play('cash_out');
    A.ui?.toast(A.t(xp ? 'secret.toastXp' : 'secret.toast', { n: SECRET_PAY.toLocaleString('en-US'), xp }), 'money');
    A.events?.('secret', { n: SECRET_PAY, xp });
    return true;
  }
  _prompt(ia, P) {
    if (!this._hit(ia)) return false;
    P.title = this.app.t('secret.title'); P.sub = this.app.t('secret.sub'); P.keys.push(['E', this.app.t('secret.press')]);
    return true;
  }
}

// Strecke a→b schneidet Quader [mn, mx]? (Slab-Test)
function segBox(a, b, mn, mx) {
  let t0 = 0, t1 = 1;
  for (const k of ['x', 'y', 'z']) {
    const i = k === 'x' ? 0 : k === 'y' ? 1 : 2, d = b[k] - a[k];
    if (Math.abs(d) < 1e-9) { if (a[k] < mn[i] || a[k] > mx[i]) return false; continue; }
    let u = (mn[i] - a[k]) / d, w = (mx[i] - a[k]) / d; if (u > w) [u, w] = [w, u];
    t0 = Math.max(t0, u); t1 = Math.min(t1, w); if (t0 > t1) return false;
  }
  return true;
}

// Unter-Tisch-Gehäuse (Montageplatte an der Plattenunterseite, schräge Front) mit Not-Aus-Knopf: Gehäuse mit Fase, gelber Ring,
// rote Pilzkappe, zwei Schrauben, Kontroll-LED, Kabel zur Zarge. Ursprung = Plattenunterseite, Knopf-Fläche zeigt nach +z und schräg nach unten.
function build() {
  const g = new THREE.Group(); g.name = 'secret_button';
  const M = (c, r, m = 0, e) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...(e ? { emissive: e, emissiveIntensity: 1 } : {}) });
  const dark = M(0x2b2e31, .55, .5), mid = M(0x3a3e42, .45, .55);
  const plate = new THREE.Mesh(new THREE.BoxGeometry(.11, .006, .09), dark); plate.position.y = -.003; g.add(plate);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const sc = new THREE.Mesh(new THREE.CylinderGeometry(.004, .004, .002, 8), M(0x9aa0a4, .3, .9)); sc.position.set(sx * .045, -.007, sz * .035); g.add(sc); }
  // Keil-Gehäuse: hinten 6,4 cm tief herunter, vorn bündig an der Platte – die Schräge dazwischen trägt den Knopf
  const sh = new THREE.Shape([new THREE.Vector2(-.042, 0), new THREE.Vector2(.004, 0), new THREE.Vector2(-.042, -.064)]);
  const wedge = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: .08, bevelEnabled: true, bevelThickness: .003, bevelSize: .003, bevelSegments: 1 }), dark);
  wedge.rotation.y = -Math.PI / 2; wedge.position.set(.04, -.006, 0); g.add(wedge);   // Profil in der y-z-Ebene (z vorn)
  // Knopf-Fläche (Gruppe face): Mitte auf der Schräge, Normale +z gekippt nach unten
  const face = new THREE.Group(); face.position.set(0, -.006 - .032 - .0006, -.019 + .0008); face.rotation.x = TILT; g.add(face);
  const bev = new THREE.Mesh(new THREE.BoxGeometry(.062, .05, .004), mid); bev.position.z = .006; face.add(bev);
  const ring = new THREE.Mesh(new THREE.CylinderGeometry(.019, .021, .005, 24), M(0xe0b416, .5)); ring.rotation.x = Math.PI / 2; ring.position.z = .009; face.add(ring);
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(.01, .01, .012, 16), M(0x8f1010, .5)); stem.rotation.x = Math.PI / 2; stem.position.z = .015; face.add(stem);
  const cap = new THREE.Group(); cap.position.z = .021; cap.userData.z0 = .021; face.add(cap);
  const dome = new THREE.Mesh(new THREE.SphereGeometry(.016, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), M(0xd01a14, .32)); dome.rotation.x = Math.PI / 2; dome.scale.set(1, .55, 1); cap.add(dome);
  const rim = new THREE.Mesh(new THREE.CylinderGeometry(.016, .0155, .004, 20), M(0xb3140f, .38)); rim.rotation.x = Math.PI / 2; cap.add(rim);
  const led = new THREE.Mesh(new THREE.SphereGeometry(.0024, 8, 6), M(0x30ff60, .3, 0, 0x30ff60)); led.position.set(.024, .017, .009); face.add(led);
  // Kabel nach hinten zur Zarge
  const cable = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0, -.01, -.045), new THREE.Vector3(0, -.02, -.12), new THREE.Vector3(.02, -.006, -.3)]), 8, .003, 5), M(0x141516, .9));
  g.add(cable);
  g.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = true; } });
  g.userData.cap = cap; g.userData.led = led; g.userData.face = cap; g.userData.noBatch = true;
  return g;
}
