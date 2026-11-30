// Warenbilder: kleiner Offscreen-Render je Warenart (kindId, z. B. 'w:falcon|reddot' oder 'a:a9'), einmal gebaut und zwischengespeichert.
// Schräg von vorn, weiches Licht, durchsichtiger Hintergrund. Eigener kleiner WebGL-Kontext (stört das Hauptbild nicht).
//   app.icons.canvas(kindId) → 2D-Canvas (für Etiketten-Texturen) · app.icons.get(kindId) → DataURL (HUD, Laptop)
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import * as A from './assets.js';

const SIZE = 192;

export class Icons {
  constructor(app) { this.app = app; this.cv = new Map(); this.url = new Map(); this.r = null; }
  _setup() {
    if (this.r) return true;
    try {
      const c = document.createElement('canvas'); c.width = c.height = SIZE * 2;
      const r = this.r = new THREE.WebGLRenderer({ canvas: c, antialias: true, alpha: true, preserveDrawingBuffer: true });
      r.setPixelRatio(1); r.setSize(SIZE * 2, SIZE * 2, false); r.setClearColor(0x000000, 0);
      r.toneMapping = THREE.AgXToneMapping; r.toneMappingExposure = 1.25; r.outputColorSpace = THREE.SRGBColorSpace;
      const s = this.scene = new THREE.Scene(), pm = new THREE.PMREMGenerator(r);
      s.environment = pm.fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = .7;
      s.add(new THREE.HemisphereLight('#f2f4ff', '#6b5a4a', 1.4));
      const key = new THREE.DirectionalLight('#fff3e0', 2.6); key.position.set(2, 3, 4); s.add(key);
      const rim = new THREE.DirectionalLight('#cfe0ff', 1.4); rim.position.set(-3, 2, -2.5); s.add(rim);
      this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, .01, 50);
      return true;
    } catch (e) { console.warn('[icons]', e.message); this.r = null; this.fail = true; return false; }
  }
  // 2D-Canvas des Warenbilds (null, wenn WebGL fehlt)
  canvas(k) {
    if (this.cv.has(k)) return this.cv.get(k);
    if (this.fail || !this._setup()) return null;
    const [key, ms] = String(k).split('|'), K = A.kind(key, ms ? ms.split(',') : []);
    const m = A.kindMesh(K), g = new THREE.Group(); g.add(m); m.position.copy(K.center).negate();
    // Ansicht: leicht von rechts oben vorn; Waffen flacher, Kartons/Dosen etwas mehr von oben
    const wpn = K.t === 'w' || K.t === 'm';
    g.rotation.set(wpn ? .12 : .32, wpn ? -.42 : -.62, 0); this.scene.add(g); g.updateMatrixWorld(true);
    const cam = this.cam; cam.position.set(0, 0, 10); cam.lookAt(0, 0, 0); cam.updateMatrixWorld(true);
    // Rahmen: Bildschirmmaße der 8 Ecken
    const bb = K.bbox, v = new THREE.Vector3(), M = new THREE.Matrix4().copy(m.matrixWorld);
    let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
    for (let i = 0; i < 8; i++) { v.set(i & 1 ? bb.max.x : bb.min.x, i & 2 ? bb.max.y : bb.min.y, i & 4 ? bb.max.z : bb.min.z).applyMatrix4(M); x0 = Math.min(x0, v.x); x1 = Math.max(x1, v.x); y0 = Math.min(y0, v.y); y1 = Math.max(y1, v.y); }
    const h = Math.max(x1 - x0, y1 - y0) / 2 * 1.1, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
    cam.left = cx - h; cam.right = cx + h; cam.top = cy + h; cam.bottom = cy - h; cam.updateProjectionMatrix();
    this.r.render(this.scene, cam); this.scene.remove(g);
    const out = document.createElement('canvas'); out.width = out.height = SIZE;
    const c2 = out.getContext('2d'); c2.imageSmoothingQuality = 'high'; c2.drawImage(this.r.domElement, 0, 0, SIZE, SIZE);
    this.cv.set(k, out); return out;
  }
  // fehlende Bilder nach und nach im Hintergrund bauen (je Schritt 2), danach done()
  warm(keys, done) {
    const todo = keys.filter(k => !this.cv.has(k)); if (!todo.length || this.fail) return;
    this.q = [...new Set([...(this.q || []), ...todo])]; this.done = done;
    if (this.tm) return;
    const step = () => { for (let i = 0; i < 2 && this.q.length; i++) this.canvas(this.q.shift()); if (this.q.length) this.tm = setTimeout(step, 16); else { this.tm = null; this.done?.(); } };
    this.tm = setTimeout(step, 16);
  }
  get(k) {
    if (this.url.has(k)) return this.url.get(k);
    const c = this.canvas(k), u = c ? c.toDataURL('image/png') : ''; this.url.set(k, u); return u;
  }
}
