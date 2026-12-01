// Versteckter Knopf (Leons Wunsch): winziger roter Not-Aus-Knopf unten an der Rückseite des Schubladen-Containers vom Büro-Schreibtisch,
// knapp über dem Teppich. Man sieht ihn nur, wenn man hinter den Schreibtisch geht und nach unten schaut.
// Drücken (E oder linke Maus) → +100 000 $ (Logbuch „Fundsache“). Kurze Sperre gegen Dauerfeuer; die Kappe federt sichtbar ein.
import * as THREE from 'three';

export const SECRET_PAY = 100000;
const LOCAL = new THREE.Vector3(.48, .13, -.37);   // am Schreibtisch (desk.obj, Ursprung Mitte/Boden): Rückwand des Containers z = −0,37
const REACH = 3.2, HIT_R = .05, COOLDOWN = .6, PRESS = .28;

export class Secret {
  constructor() { this.name = 'secret'; this.obj = null; this.cap = null; this.led = null; this.at = -1e9; }
  init(app) {
    this.app = app;
    app.hooks.push({ use: ia => this._try(ia), primary: ia => this._try(ia), prompt: (ia, P) => this._prompt(ia, P) });
  }
  refresh() {
    const desk = this.app.stations?.desk; if (!desk?.obj) return;
    if (!this.obj) this.obj = build();
    if (this.obj.parent !== desk.obj) { desk.obj.add(this.obj); this.obj.position.copy(LOCAL); this.obj.rotation.set(0, Math.PI, 0); }   // Vorderseite zeigt nach −z (zur Wand)
    this.cap = this.obj.userData.cap; this.led = this.obj.userData.led;
  }
  clear() { this.at = -1e9; }
  // Bild = Funktion der Zeit seit dem letzten Druck (kein aufaddierter Zustand)
  frame() {
    if (!this.cap) return;
    const s = (this.app.time - this.at) / PRESS, k = s >= 0 && s < 1 ? Math.sin(Math.min(1, s * 2.2) * Math.PI / 2) * (1 - Math.max(0, s - .45) / .55) : 0;
    this.cap.position.z = this.cap.userData.z0 - k * .008;
    this.led.material.emissiveIntensity = k > 0 ? 4 : .6 + .4 * Math.sin(this.app.time * 2.5);
  }
  // Strahl aus der Bildmitte trifft den Knopf (und nichts davor)?
  _hit(ia) {
    if (!this.obj?.parent || !ia.origin || !ia.dir) return false;
    const c = this.obj.getWorldPosition(new THREE.Vector3()), v = c.sub(ia.origin), d = v.dot(ia.dir);
    if (d < 0 || d > REACH || v.lengthSq() - d * d > HIT_R * HIT_R) return false;
    return !ia.far || ia.far.toi >= d - .15;   // Wand/Glas davor → nein (Schreibtisch-Hitbox liegt 3 cm davor, schräg von oben bis ~8 cm: Toleranz)
  }
  _try(ia) {
    if (!this._hit(ia)) return false;
    const A = this.app; if (A.time - this.at < COOLDOWN) return true;
    this.at = A.time;
    A.eco.earn(SECRET_PAY, 'secret');
    A.audio?.play('click'); A.audio?.play('cash_out');
    A.ui?.toast(A.t('secret.toast', { n: SECRET_PAY.toLocaleString('en-US') }), 'money');
    A.events?.('secret', { n: SECRET_PAY });
    return true;
  }
  _prompt(ia, P) {
    if (!this._hit(ia)) return false;
    P.title = this.app.t('secret.title'); P.sub = this.app.t('secret.sub'); P.keys.push(['E', this.app.t('secret.press')]);
    return true;
  }
}

// Not-Aus-Knopf im Kleinformat: Gehäuse mit Fase, gelber Ring, rote Pilzkappe, zwei Schrauben, Kontroll-LED (Vorderseite +z, vom Halter gedreht)
function build() {
  const g = new THREE.Group(); g.name = 'secret_button';
  const M = (c, r, m = 0, e) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...(e ? { emissive: e, emissiveIntensity: 1 } : {}) });
  const box = new THREE.Mesh(new THREE.BoxGeometry(.062, .062, .02), M(0x2b2e31, .55, .5)); box.position.z = .01; g.add(box);
  const bev = new THREE.Mesh(new THREE.BoxGeometry(.054, .054, .004), M(0x3a3e42, .45, .55)); bev.position.z = .021; g.add(bev);
  const ring = new THREE.Mesh(new THREE.CylinderGeometry(.021, .023, .005, 24), M(0xe0b416, .5)); ring.rotation.x = Math.PI / 2; ring.position.z = .024; g.add(ring);
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(.011, .011, .012, 16), M(0x8f1010, .5)); stem.rotation.x = Math.PI / 2; stem.position.z = .031; g.add(stem);
  const cap = new THREE.Group(); cap.position.z = .037; cap.userData.z0 = .037; g.add(cap);
  const dome = new THREE.Mesh(new THREE.SphereGeometry(.017, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), M(0xd01a14, .32)); dome.rotation.x = Math.PI / 2; dome.scale.set(1, .55, 1); cap.add(dome);
  const rim = new THREE.Mesh(new THREE.CylinderGeometry(.017, .0165, .004, 20), M(0xb3140f, .38)); rim.rotation.x = Math.PI / 2; cap.add(rim);
  for (const s of [-1, 1]) { const sc = new THREE.Mesh(new THREE.CylinderGeometry(.0028, .0028, .002, 8), M(0x9aa0a4, .3, .9)); sc.rotation.x = Math.PI / 2; sc.position.set(s * .023, s * -.023, .024); g.add(sc); }
  const led = new THREE.Mesh(new THREE.SphereGeometry(.0026, 8, 6), M(0x30ff60, .3, 0, 0x30ff60)); led.position.set(.022, .022, .024); g.add(led);
  g.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = true; } });
  g.userData.cap = cap; g.userData.led = led;
  return g;
}
