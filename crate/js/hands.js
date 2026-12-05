// Eigene Hände in der Ich-Sicht: zwei Arme in Lederjacke mit taktischen Handschuhen (hands.glb, crate/blender/b_hands.py),
// halten die Ware sichtbar (Stapel mit beiden Händen, Waffen quer mit linker Seite und Visier zur Kamera, Kiste an der Kante), greifen, legen ab, werfen,
// ziehen den Hebel, öffnen Deckel, schrauben an der Werkbank, tippen am Laptop, packen im Labor.
// Zeichnung: eigene Projektion (HFOV, unabhängig von der Sichtfeld-Einstellung) und gestauchte Tiefe → Hände und gehaltene Ware
//   liegen immer vor der Welt (Tiefe auf 3–26 cm vor der Linse gestaucht; Wände sind wegen der Spielerkapsel ≥ 32 cm weg → nie
//   durch Wände/Ware stechen; weiche Partikel/Dunst sehen eine nahe Tiefe; beim Ansehen sind Strahlen/Dunst aus), Licht und Schatten der Szene,
//   nicht im AO-Durchlauf (userData.noAO), werfen keine Schatten. Jedes Bild ist eine Funktion der Zeit seit dem Ereignis.
// Ansehen (Taste V, nur mit Ware in der Hand): Ware groß vor der Kamera, Maus dreht, Mausrad zoomt, Hintergrund abgedunkelt,
//   Info-Karte (Name, Mods, freie Plätze, Wert). V oder Esc verlässt.
// Schnittstelle: app.hands = app.use(new Hands()) · layout(meshes, K, k) (interact._view: Ware in der Hand anordnen; true = erledigt)
//   · fpify(obj) · inspecting · enter() · exit() · debug (Tests: {pose, t} erzwingt eine Pose)
import * as THREE from 'three';
import * as A from './assets.js';
import { kindOf, WEAPONS, MODS, valueOf, slotLabel } from './data.js';
import { itemName } from './interact.js';
import { PAD, padGlyph } from './gamepad.js';   // Controller: eigene Hinweiszeile beim Ansehen
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const HFOV = 66, Z_NEAR = .03, Z_FAR = .26, UA = .30, FA = .27;
const FING = ['index', 'middle', 'ring', 'pinky'];
const PARTS = ['upper', 'fore', 'hand', 'thumb1', 'thumb2', ...FING.flatMap(f => [f + '1', f + '2'])];
const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0), Z = new THREE.Vector3(0, 0, 1);
const PALM = new THREE.Vector3(0, -.019, -.05);       // Mitte der Handfläche (Oberfläche), Handkoordinaten
const FIST = new THREE.Vector3(-.002, -.03, -.066);    // Mitte der geschlossenen Faust (Griffachse)
const TFLEX = new THREE.Vector3(-.762, 0, .647);       // Beugeachse des Daumens (rechte Hand)
const v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const _c = new THREE.Color(), _v = v3(), _w = v3(), _u = v3(), _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion();
const clamp = (x, a, b) => Math.max(a, Math.min(b, x)), ease = x => x * x * (3 - 2 * x), bell = x => x <= 0 || x >= 1 ? 0 : Math.sin(Math.PI * x);

// ---------- Material mit eigener Projektion und gestauchter Tiefe (je Quell-Material eine Kopie) ----------
const U = { uHandProj: { value: new THREE.Matrix4() }, uZA: { value: -1 }, uZB: { value: .5 } };
const fpCache = new Map();
export function fpMat(m) {
  if (!m || m.userData?.fp) return m;
  let c = fpCache.get(m); if (c) return c;
  c = m.clone(); c.userData = { ...m.userData, fp: true };
  c.onBeforeCompile = sh => {
    sh.uniforms.uHandProj = U.uHandProj; sh.uniforms.uZA = U.uZA; sh.uniforms.uZB = U.uZB;
    sh.vertexShader = 'uniform mat4 uHandProj;\nuniform float uZA, uZB;\n' + sh.vertexShader.replace('#include <project_vertex>',
      '#include <project_vertex>\n  gl_Position = uHandProj * mvPosition; gl_Position.z = (uZA + (gl_Position.z / gl_Position.w + 1.) * .5 * (uZB - uZA)) * gl_Position.w;');
  };
  c.customProgramCacheKey = () => 'fpHand';
  fpCache.set(m, c); return c;
}
export function fpify(obj, keep = false) {
  obj.traverse(o => {
    if (!o.isMesh) return;
    if (keep && !o.userData.fpOrig) o.userData.fpOrig = { m: o.material, cs: o.castShadow };
    o.material = Array.isArray(o.material) ? o.material.map(fpMat) : fpMat(o.material);
    o.castShadow = false; o.frustumCulled = false; o.userData.noAO = true;
  });
  return obj;
}
export function unfpify(obj) {
  obj.traverse(o => { const s = o.userData.fpOrig; if (!s) return; o.material = s.m; o.castShadow = s.cs; o.frustumCulled = true; delete o.userData.fpOrig; delete o.userData.noAO; });
}

// Drehung aus Handflächen-Normale n (zeigt aus der Handfläche) und Fingerrichtung f (vom Handgelenk zu den Knöcheln)
function qNF(n, f, out = new THREE.Quaternion()) {
  const y = _v.copy(n).normalize().negate(), z = _w.copy(f).negate();
  z.addScaledVector(y, -z.dot(y)).normalize(); const x = _u.crossVectors(y, z);
  return out.setFromRotationMatrix(_m.makeBasis(x, y, z));
}
const mirQ = q => q.set(q.x, -q.y, -q.z, q.w);

// ---------- ein Arm (Teile aus hands.glb, eigene Drehpunkte) ----------
// Jedes Teil ist ein Knochen; die Geometrie aller Teile wird je Material zu einem SkinnedMesh mit starrer Gewichtung zusammengefasst
// (Knochen-Inverse = Einheit, weil die Teil-Geometrie schon in Teilkoordinaten liegt) → ~10 statt ~45 Zeichenaufrufe je Arm.
class Arm {
  constructor(side, tpl, parent) {
    this.side = side; this.s = side === 'r' ? 1 : -1; this.p = {}; this.meshes = [];
    const src = {}; tpl.traverse(o => { if (o !== tpl && o.userData?.part) src[o.userData.part] = o; });
    const bones = PARTS.map(n => { const b = new THREE.Bone(); b.name = `fp_${side}_${n}`; b.userData.rest = src[n] ? src[n].position.clone() : v3(); this.p[n] = b; return b; });
    parent.add(this.p.upper, this.p.fore, this.p.hand);
    for (const f of ['thumb', ...FING]) {
      const a = this.p[f + '1'], b = this.p[f + '2'];
      this.p.hand.add(a); a.add(b); a.position.copy(a.userData.rest); b.position.copy(b.userData.rest);
    }
    const byMat = new Map();
    PARTS.forEach((n, bi) => {
      const o = src[n]; if (!o) return;
      for (const m of A.nodeGroup(o, true).children) {
        const g = m.geometry.clone(), c = g.getAttribute('position').count, si = new Uint16Array(c * 4), sw = new Float32Array(c * 4);
        for (let i = 0; i < c; i++) { si[i * 4] = bi; sw[i * 4] = 1; }
        g.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.Float32BufferAttribute(sw, 4));
        if (!byMat.has(m.material)) byMat.set(m.material, []); byMat.get(m.material).push(g);
      }
    });
    const skel = new THREE.Skeleton(bones, bones.map(() => new THREE.Matrix4()));
    for (const [mat, gs] of byMat) {
      const geo = gs.length > 1 ? mergeGeometries(gs, false) : gs[0]; if (!geo) continue;
      const sm = new THREE.SkinnedMesh(geo, fpMat(mat)); sm.bind(skel, new THREE.Matrix4());
      sm.frustumCulled = false; sm.castShadow = false; sm.receiveShadow = true; sm.userData.noAO = true; sm.name = `fp_${side}_${mat.name}`;
      parent.add(sm); this.meshes.push(sm);
    }
    this.sh = v3(); this.el = v3();
  }
  // st: {P, Q, c} in Kamerakoordinaten (Hand-Drehpunkt = Handgelenk)
  apply(st) {
    const { P, Q, c } = st, s = this.s, H = this.p.hand;
    H.position.copy(P); H.quaternion.copy(Q);
    const fq = (g, a) => g.quaternion.setFromAxisAngle(X, a);
    fq(this.p.index1, c.i1); fq(this.p.index2, c.i2);
    fq(this.p.middle1, c.m1); fq(this.p.middle2, c.m2);
    fq(this.p.ring1, c.m1 * 1.04 + .02); fq(this.p.ring2, c.m2 * 1.03);
    fq(this.p.pinky1, c.m1 * 1.08 + .05); fq(this.p.pinky2, c.m2 * 1.05);
    // Daumen: beugen (zur Handfläche) und anlegen (zum Zeigefinger)
    const t1 = this.p.thumb1.quaternion.setFromAxisAngle(TFLEX, c.t1).multiply(_q.setFromAxisAngle(Y, -c.to));
    const t2 = this.p.thumb2.quaternion.setFromAxisAngle(TFLEX, c.t2);
    if (s < 0) { mirQ(t1); mirQ(t2); }
    // Arm: zwei Glieder zur Schulter (Ellenbogen nach außen unten); zu weit → Schulter rückt nach (liegt außerhalb des Bildes)
    const S = this.sh.set(s * .18, -.25, .07), d = _v.subVectors(P, S); let L = d.length(); const R = UA + FA - .004;
    if (L > R) { const k = Math.min(L - R, .16); S.addScaledVector(d, k / L); L -= k; }   // vorbeugen (höchstens 16 cm)
    if (L > R) { P.copy(S).addScaledVector(d.normalize(), R); H.position.copy(P); L = R; }   // weiter reicht der Arm nicht
    if (L < .14) { S.addScaledVector(d, -(.14 - L) / Math.max(L, 1e-4)); L = .14; }
    const dir = _v.subVectors(P, S).divideScalar(L), a = (UA * UA - FA * FA + L * L) / (2 * L), h = Math.sqrt(Math.max(0, UA * UA - a * a));
    const pole = _w.set(s * .8, -1, .15); pole.addScaledVector(dir, -pole.dot(dir)).normalize();
    const E = this.el.copy(S).addScaledVector(dir, a).addScaledVector(pole, h);
    // Unterarm: +z zum Ellenbogen, Rollen folgt der Hand
    const zf = _u.subVectors(E, P).normalize(), xr = v3(1, 0, 0).applyQuaternion(Q);
    xr.addScaledVector(zf, -xr.dot(zf)); if (xr.lengthSq() < 1e-6) xr.set(1, 0, 0); xr.normalize();
    const F = this.p.fore; F.position.copy(P); F.quaternion.setFromRotationMatrix(_m.makeBasis(xr, v3().crossVectors(zf, xr), zf));
    const zu = v3().subVectors(S, E).normalize(), xu = xr.clone().addScaledVector(zu, -xr.dot(zu));
    if (xu.lengthSq() < 1e-6) xu.set(1, 0, 0); xu.normalize();
    const Up = this.p.upper; Up.position.copy(E); Up.quaternion.setFromRotationMatrix(_m.makeBasis(xu, v3().crossVectors(zu, xu), zu));
  }
}

// Fingerhaltungen (Winkel in rad, negativ = zur Handfläche)
const C = {
  relax: { i1: -.28, i2: -.32, m1: -.38, m2: -.45, t1: .15, t2: .1, to: .05 },
  open: { i1: -.05, i2: -.06, m1: -.08, m2: -.08, t1: -.05, t2: 0, to: -.1 },
  fist: { i1: -1.42, i2: -1.55, m1: -1.45, m2: -1.6, t1: .75, t2: .55, to: .5 },
  gun: { i1: -.32, i2: -.18, m1: -1.42, m2: -1.62, t1: .55, t2: .35, to: .62 },
  hold: { i1: -.22, i2: -.3, m1: -.26, m2: -.35, t1: .05, t2: .08, to: -.15 },
  hook: { i1: -.95, i2: -1.15, m1: -1.0, m2: -1.2, t1: .2, t2: .2, to: .1 },
  cradle: { i1: -.55, i2: -.7, m1: -.6, m2: -.75, t1: .35, t2: .25, to: .2 },
  palm: { i1: -.12, i2: -.18, m1: -.16, m2: -.22, t1: .0, t2: .05, to: -.25 },
  type: { i1: -.42, i2: -.5, m1: -.48, m2: -.55, t1: .25, t2: .15, to: .1 },
  pinch: { i1: -.75, i2: -.6, m1: -1.1, m2: -1.25, t1: .6, t2: .3, to: .55 },
};
const mixC = (a, b, k, out = {}) => { for (const n in a) out[n] = a[n] + (b[n] - a[n]) * k; return out; };
const pose = (P, n, f, c) => ({ P: P.clone(), Q: qNF(n, f), c: { ...c } });
// Pose für die linke Hand aus einer rechten Pose (gespiegelt an x = 0)
function mirror(p) { return { P: p.P.clone().setX(-p.P.x), Q: mirQ(p.Q.clone()), c: { ...p.c } }; }
// Hand so setzen, dass ihr Punkt `loc` (Handkoordinaten) auf `at` (Kamera) liegt
function anchor(at, n, f, loc, c) { const Q = qNF(n, f); return { P: at.clone().sub(loc.clone().applyQuaternion(Q)), Q, c: { ...c } }; }

export class Hands {
  constructor() { this.name = 'hands'; this.inspecting = false; this.debug = null; this.ev = []; this.hold = null; this.lagY = 0; this.lagP = 0; }
  init(app) {
    this.app = app; app.hands = this; this.U = U; this.hfov = HFOV;
    this.root = new THREE.Group(); this.root.name = 'fpHands'; app.camera.add(this.root);
    this.ok = A.has('fp_r') && A.has('fp_l');
    if (this.ok) this.arms = [new Arm('r', A.tpl('fp_r'), this.root), new Arm('l', A.tpl('fp_l'), this.root)];
    this.st = [null, null];
    // Abdunklung hinter der angesehenen Ware (normale Projektion, 29 cm vor der Linse → vor jeder Wand, hinter der gestauchten Ware)
    this.dim = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0x07090b, transparent: true, opacity: 0, depthWrite: true, fog: false, toneMapped: false }));
    this.dim.position.z = -.29; this.dim.renderOrder = 1; this.dim.visible = false; this.dim.userData.noAO = true; this.dim.frustumCulled = false; app.camera.add(this.dim);
    // Interaktions-Haken (zuerst gefragt): V = ansehen; beim Ansehen keine anderen Aktionen
    app.hooks.unshift({
      key: code => { if (code === 'KeyV') { this.toggle(); return true; } return this.inspecting; },
      primary: () => this.inspecting, secondary: () => this.inspecting, use: () => this.inspecting,
      prompt: (ia, P) => { if (!this.inspecting) return false; P.title = ''; P.sub = ''; return true; },
    });
    app.on((name, d) => this._event(name, d));
    const dom = app.renderer.domElement;
    dom.addEventListener('mousemove', e => { if (!this.inspecting) return; this.iy += e.movementX * .007; this.ip = clamp(this.ip + e.movementY * .007, -1.45, 1.45); });
    dom.addEventListener('wheel', e => { if (this.inspecting) this.iz = clamp(this.iz - Math.sign(e.deltaY) * .12, .7, 1.6); }, { passive: true });
    document.addEventListener('pointerlockchange', () => { if (!document.pointerLockElement && this.inspecting) this.exit(); });
  }
  clear() { this.exit(); this.ev = []; this.hold = null; }
  // ---------- Ereignisse → kurze Bewegungen ----------
  _event(name, d) {
    const map = { pick: 'pick', put: 'put', placeCase: 'put', throw: 'throw', lever: 'lever', lid: 'lid', kit: 'screw', asmStep: 'screw', attach: 'screw', unmod: 'screw', carry: 'pick' };
    if (name === 'placeCase' && this.carried) { unfpify(this.carried.obj); this.carried = null; }   // sofort normale Tiefe (kein Aufblitzen vor Wänden)
    const k = map[name]; if (!k) return;
    if (k === 'lever' && this._panelNear()) return;   // Schaltpult: Hand folgt dem echten Hebel
    let dir = null; const ia = this.app.interact, cam = this.app.camera;
    if (ia?.target?.point) { cam.updateMatrixWorld(true); dir = this.root.worldToLocal(ia.target.point.clone()); }
    this.ev.push({ k, t0: this.app.time, dur: { pick: .34, put: .32, throw: .42, lever: .75, lid: .7, screw: 1.0 }[k], dir, open: d?.open });
    if (this.ev.length > 4) this.ev.shift();
  }
  _panelNear() {
    const st = this.app.stations?.panel; if (!st?.parts?.lever) return false;
    const k = this._knob(); return !!k && k.distanceTo(this.app.camera.getWorldPosition(_v)) < 1.35;
  }
  _knob() {
    const st = this.app.stations?.panel, lv = st?.parts?.lever; if (!lv) return null;
    if (!this.knobL || this.knobSt !== st) {   // Knauf in Hebel-Koordinaten (aus der Ruhelage, Marke m_lever)
      const m = this.app.world.markWorld?.(st, 'm_lever'); if (!m || !lv.parent) return null;
      lv.parent.updateMatrixWorld(true);
      const R = new THREE.Matrix4().compose(lv.position, lv.userData.rest || lv.quaternion, lv.scale).premultiply(lv.parent.matrixWorld);
      this.knobL = m.p.clone().applyMatrix4(R.invert()); this.knobSt = st;
    }
    lv.updateMatrixWorld(true); return lv.localToWorld(this.knobL.clone());
  }
  // ---------- Ware in der Hand anordnen (aus interact._view) ----------
  layout(meshes, K, k) {
    this.exit(); this.ins0 = null; this.ik = 0;
    if (!meshes?.length) { this.hold = null; return true; }
    for (const m of meshes) fpify(m);
    const sz = K.size, bb = K.bbox, n = meshes.length;
    if (k.t === 'w' && n === 1 && this.app.defense?.aims?.()) return this._aim(meshes[0], K);   // Anschlag (defense.js)
    if (k.t === 'w' && n > 1) return this._bundle(meshes, K, n);
    if (k.t === 'w') {   // eine Waffe: quer vor dem Körper, Seite mit Laser/Lampe und Oberseite (Visier) zur Kamera; linke Faust am Griff, rechte am Handschutz/Vordergriff
      const long = sz.x > .5, m = meshes[0];
      m.quaternion.copy(crossQ(long, 0)); m.position.copy(long ? crossL(sz.x) : CROSS_S).sub(bbCenter(bb).applyQuaternion(m.quaternion));
      this.hold = { mode: 'gun', K, n, long, meshes, grip: this._gripAt(m, K, long) };
      return true;
    }
    const small = n === 1 && Math.max(sz.x, sz.y, sz.z) < .3;
    // Stapel: kurze Seite zur Kamera (lange Kartons längs nach vorn), Oberseite leicht zur Kamera gekippt
    const long = Math.max(sz.x, sz.z) > .55, turn = long ? sz.x > sz.z : sz.z > sz.x * 1.15, w = turn ? sz.z : sz.x, d = turn ? sz.x : sz.z, h = sz.y;
    const Rs = new THREE.Quaternion().setFromEuler(new THREE.Euler(small ? .3 : .24, small ? .35 : .06, 0, 'YXZ')), R = Rs.clone().multiply(_q.setFromAxisAngle(Y, turn ? Math.PI / 2 : 0));
    this.hold = { mode: small ? 'small' : 'stack', K, n, w, h, d, R, Rs, meshes, long };
    if (small) return true;   // Lage folgt der Hand (frame)
    // hohe Stapel: nur so viele zeigen, wie unter die Bildmitte passen (Anzahl steht im HUD)
    const nv = Math.max(1, Math.min(n, Math.floor(.34 / Math.max(h, .01))));
    const base = v3(0, long ? -.26 - (nv - 1) * (h + .004) : -.285 - Math.min(.06, (nv - 1) * h * .3), long ? -.3 - d / 2 : -.5);
    this.hold.base = base; this.hold.nv = nv; this.hold.zc = long ? d / 2 - .24 : d * .18;
    meshes.forEach((m, i) => {
      m.visible = m.userData.nv = i < nv;
      m.quaternion.copy(R);
      m.position.copy(base).add(v3(-(bb.min.x + bb.max.x) / 2, -bb.min.y + i * (h + .004), -(bb.min.z + bb.max.z) / 2).applyQuaternion(R));
    });
    return true;
  }
  // Waffen-Bündel (Leon 02.12.2026: ein Stapel zwischen beiden Händen, gleiche Waffen):
  //   Alle Waffen zeigen die linke Seite (Laser, Lampe; +z im Modell) bzw. die Oberseite (Visier) zur Kamera → Mündung rechts.
  //   lange Waffen stehen hochkant quer vor dem Körper wie eine einzelne, dicht hintereinander (weg von der Kamera, die hinteren tiefer gesetzt, damit die Oberkante unter der Bildmitte bleibt);
  //     beide Hände tragen die vorderste von unten (linke hinter dem Griff, rechte am Handschutz).
  //   kurze Waffen liegen flach übereinander (linke Seite oben, Mündung rechts, Griffe zum Körper), beide Hände halten den Stapel seitlich.
  //   Sichtbar höchstens VIEW_L bzw. so viele, dass die Oberkante unter der Bildmitte bleibt (Anzahl steht im HUD).
  _bundle(meshes, K, n) {
    const sz = K.size, bb = K.bbox, long = sz.x > .5, ctr = bbCenter(bb);
    if (long) {
      const nv = Math.min(n, 4), th = sz.z + .008;
      meshes.forEach((m, i) => {
        m.visible = m.userData.nv = i < nv;
        m.quaternion.copy(crossQ(true, i));
        m.position.copy(crossL(sz.x)).add(v3(.012 * i, -.032 * i, 0)).addScaledVector(Z.clone().applyQuaternion(m.quaternion), -i * th).sub(ctr.clone().applyQuaternion(m.quaternion));
      });
      this.hold = { mode: 'bundle', K, n, long, meshes, under: this._underAt(meshes[0], K, true) };
      return true;
    }
    const th = sz.z + .005, nv = Math.max(2, Math.min(n, Math.floor(.15 / th) + 1));
    const Rt = new THREE.Quaternion().setFromAxisAngle(X, .55), up = Y.clone().applyQuaternion(Rt);
    const Q0 = Rt.clone().multiply(_q.setFromAxisAngle(Y, -.12)).multiply(_q2.setFromAxisAngle(X, -Math.PI / 2));   // flach, linke Seite oben, Mündung rechts, Griff zum Körper
    meshes.forEach((m, i) => {
      m.visible = m.userData.nv = i < nv;
      const Q = Q0.clone().multiply(_q.setFromAxisAngle(Z, i ? (i % 2 ? .06 : -.05) : 0));   // leicht gegeneinander verdreht
      m.quaternion.copy(Q); m.position.copy(BUNDLE_S).addScaledVector(up, i * th).sub(ctr.clone().applyQuaternion(Q));
    });
    // Griffstellen: an beiden Enden des Stapels (Griffstück links, Mündung rechts), etwa auf halber Höhe der sichtbaren Lage
    const ax = X.clone().applyQuaternion(Q0), half = sz.x / 2 + .004, mid = BUNDLE_S.clone().addScaledVector(up, Math.min(.05, (nv - 1) * th * .4));
    this.hold = { mode: 'bundle', K, n, long, meshes, up, ax, ends: [mid.clone().addScaledVector(ax, -half), mid.clone().addScaledVector(ax, half)] };
    return true;
  }
  // ---------- Ansehen ----------
  toggle() { if (this.inspecting) this.exit(); else this.enter(); }
  enter() {
    const ia = this.app.interact, h = ia?.handKind();
    if (!h || ia.carry || this.app.ui?.mode !== 'play' || !this.hold) return false;
    this.inspecting = true; this.iy = -.45; this.ip = .22; this.iz = 1;
    if (!this.ins0) { const m0 = this.hold.meshes[0]; this.ins0 = { p: m0.position.clone(), q: m0.quaternion.clone(), s: m0.scale.x }; }
    const ms = new Set(); this.hold.meshes[0].traverse(o => { if (o.isMesh && o.material?.emissive) ms.add(o.material); }); this.showMats = [...ms]; this.showK = -1;
    this.app.player.enabled = false; this.app.player.keys = {};
    // Lichtstrahlen/Dunst (light.js) liegen sonst über der Ware: solange angesehen wird aus
    const L = this.app.light; if (L && 'raysOn' in L) { this.atmo = { r: L.raysOn, h: L.hazeOn }; L.raysOn = false; L.hazeOn = false; }
    this._info(true); this.app.audio?.play('pick', { vol: .5 }); this.app.events?.('inspect', { key: h.key });
    return true;
  }
  exit() {
    if (!this.inspecting) return;
    this.inspecting = false; if (this.app.ui?.mode === 'play' || this.app.ui?.mode === 'pause') this.app.player.enabled = true;
    const L = this.app.light; if (L && this.atmo) { L.raysOn = this.atmo.r; L.hazeOn = this.atmo.h; } this.atmo = null;
    this._info(false);
  }
  _info(on) {
    let el = this.el;
    if (!el) {
      el = this.el = document.createElement('div'); el.id = 'inspect';
      el.style.cssText = 'position:fixed;right:5vw;top:50%;transform:translateY(-50%);width:min(340px,34vw);padding:18px 20px 16px;background:rgba(18,20,23,.86);border:1px solid #343b44;border-left:4px solid #e7b21e;'
        + 'color:#ebe7dc;font-family:"Barlow Condensed","Arial Narrow",sans-serif;font-size:17px;line-height:1.3;pointer-events:none;z-index:30;opacity:0;transition:opacity .2s;box-shadow:0 10px 30px rgba(0,0,0,.45)';
      document.body.appendChild(el);
    }
    const cr = document.querySelector('.cross'); if (cr) cr.style.visibility = on ? 'hidden' : '';
    if (!on) { el.style.opacity = 0; return; }
    const t = this.app.t, ia = this.app.interact, it = ia.handKind(), k = kindOf(it.key), lang = this.app.getLang?.() === 'de' ? 'de-DE' : 'en-US';
    const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const cat = k.t === 'w' ? t('cls.' + k.cls) : t('insp.cat.' + (k.lab ? 'lab' : k.t));
    const rows = [];
    if (k.t === 'w') {
      const W = WEAPONS[k.id], mods = it.mods || [];
      rows.push(`<div style="color:#9aa1a8;margin-top:10px;font-size:14px;letter-spacing:.08em;text-transform:uppercase">${esc(t('insp.mods'))}</div>`);
      rows.push(mods.length ? mods.map(m => `<div>• ${esc(t('mod.' + m))} <span style="color:#9aa1a8">(${esc(t('mslot.' + slotLabel(MODS[m].slot, W.cls)))})</span></div>`).join('') : `<div style="color:#9aa1a8">${esc(t('insp.noMods'))}</div>`);
      const free = W.mounts.filter(s => !mods.some(m => MODS[m]?.slot === s));
      if (free.length) rows.push(`<div style="color:#9aa1a8;font-size:15px;margin-top:4px">${esc(t('insp.free', { name: free.map(s => t('mslot.' + slotLabel(s, W.cls))).join(', ') }))}</div>`);
    }
    const val = valueOf(it.key, it.mods || []), n = ia.hand.length;
    el.innerHTML = `<div style="color:#e7b21e;font-size:13px;letter-spacing:.14em;text-transform:uppercase">${esc(cat)}</div>`
      + `<div style="font-family:'Black Ops One',Impact,sans-serif;font-size:25px;line-height:1.1;margin-top:2px">${esc(itemName(t, { key: it.key, mods: [] }))}</div>`
      + rows.join('')
      + `<div style="display:flex;justify-content:space-between;margin-top:12px;padding-top:9px;border-top:1px dashed #4a525b"><span style="color:#9aa1a8">${esc(t('insp.value'))}${n > 1 ? ' · ' + esc(t('insp.inHand', { n })) : ''}</span><b style="font-size:21px;color:#c8b38a">$${val.toLocaleString(lang)}</b></div>`
      + `<div style="margin-top:12px;color:#9aa1a8;font-size:14px">${PAD.on ? `${padGlyph('RS')} ${esc(t('insp.pad.rot'))} · ${padGlyph('DU')}${padGlyph('DD')} ${esc(t('insp.pad.zoom'))} · ${padGlyph('fB')} ${esc(t('insp.pad.back'))}` : esc(t('insp.keys'))}</div>`;
    el.style.opacity = 1;
  }
  // ---------- pro Bild ----------
  frame(dt) {
    const app = this.app, ia = app.interact, cam = app.camera, p = app.player; if (!ia || !p || this.frozen) return;
    const ui = app.ui?.mode, show = !!app.gfx('hands') && !p.ride && !app.cine?.run && ui !== 'laptop' && ia.view.visible && (ui === 'play' || (ui === 'pause' && app.started));   // am Laptop keine Hände (eigene Projektion passt nicht zur Andock-Kamera → schwebten über dem Bildschirm)
    if (this.inspecting && (ui !== 'play' || !ia.hand.length || ia.carry)) this.exit();
    // eigene Projektion (Seitenverhältnis/Nahebene der Kamera)
    { const top = cam.near * Math.tan(THREE.MathUtils.DEG2RAD * .5 * Math.min(cam.fov, this.hfov)), w = top * cam.aspect; U.uHandProj.value.makePerspective(-w, w, top, -top, cam.near, cam.far);
      const n = cam.near, f = cam.far, ndc = d => (f + n) / (f - n) - 2 * f * n / ((f - n) * d);   // Tiefe (m) → NDC
      U.uZA.value = ndc(Math.max(Z_NEAR, n * 1.01)); U.uZB.value = ndc(Z_FAR); }
    // Nachziehen (Maus) und Wippen (Gehen, Einstellung camBob)
    const dy = Math.atan2(Math.sin(p.yaw - (this.lyaw ?? p.yaw)), Math.cos(p.yaw - (this.lyaw ?? p.yaw))), dp = p.pitch - (this.lpitch ?? p.pitch);
    this.lyaw = p.yaw; this.lpitch = p.pitch;
    const kk = Math.exp(-dt * 9);
    if (!this.inspecting) { this.lagY = clamp(this.lagY * kk + dy, -.22, .22); this.lagP = clamp(this.lagP * kk + dp, -.18, .18); }
    else { this.lagY *= kk; this.lagP *= kk; }
    const ba = (p.bobAmt ?? 1) * (this.inspecting ? 0 : 1), b = p.bob || 0, kick = p.kick || 0;
    const off = v3(Math.sin(b) * .011 * ba + this.lagY * .09, -Math.abs(Math.cos(b)) * .009 * ba + this.lagP * .07 - (p.grounded === false ? .015 : 0), kick * .05);
    const rot = new THREE.Quaternion().setFromEuler(new THREE.Euler(this.lagP * .35 + kick * .12, this.lagY * .45, Math.sin(b) * .012 * ba, 'YXZ'));
    for (const g of [this.root, ia.view]) { g.position.copy(off); g.quaternion.copy(rot); }
    // getragene Kiste: in die Hände, gestauchte Tiefe
    this._carry(ia, off, rot);
    // Ansehen: Ware groß in die Mitte
    this._inspectFrame(ia, dt);
    if (!this.ok) return;
    this.root.visible = show;
    if (!show) return;
    const T = this._targets(ia, p);
    const k = 1 - Math.exp(-dt * 15);
    for (let i = 0; i < 2; i++) {
      const tg = T[i], s = this.st[i];
      if (!s) { this.st[i] = { P: tg.P.clone(), Q: tg.Q.clone(), c: { ...tg.c } }; }
      else { s.P.lerp(tg.P, k); s.Q.slerp(tg.Q, k); mixC(s.c, tg.c, k, s.c); }
      this.arms[i].apply(this._anim(i, this.st[i], tg));
    }
    // Ware in einer Hand: folgt der rechten Hand
    const H = this.hold;
    if (H?.mode === 'small' && !(this.ik > 0)) {
      const a = this.arms[0].p.hand, m = H.meshes[0], bb = H.K.bbox;
      const Qi = _q2.copy(a.quaternion).multiply(_q.setFromAxisAngle(X, Math.PI)).multiply(new THREE.Quaternion().setFromAxisAngle(Y, Math.PI / 2 + .3));
      const at = PALM.clone().add(v3(0, -.003, .004)).applyQuaternion(a.quaternion).add(a.position);
      m.quaternion.copy(Qi); m.position.copy(at).sub(v3((bb.min.x + bb.max.x) / 2, bb.min.y, (bb.min.z + bb.max.z) / 2).applyQuaternion(Qi));
    }
  }
  _carry(ia, off, rot) {
    const C = ia.carry;
    if (C !== this.carried) {
      if (this.carried?.obj) unfpify(this.carried.obj);
      this.carried = C || null; this.cbb = null;
      if (C?.obj) { fpify(C.obj, true); const bb = new THREE.Box3(), inv = new THREE.Matrix4();
        // Maße mit geschlossenem Deckel (klappt evtl. noch zu): Deckel kurz in Ruhelage
        const lq = C.lid?.quaternion.clone(); if (C.lid?.userData.rest) C.lid.quaternion.copy(C.lid.userData.rest);
        C.obj.updateMatrixWorld(true); inv.copy(C.obj.matrixWorld).invert();
        C.obj.traverse(o => { if (o.isMesh && o.geometry) { o.geometry.computeBoundingBox(); bb.union(o.geometry.boundingBox.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld))); } });
        if (lq) { C.lid.quaternion.copy(lq); C.obj.updateMatrixWorld(true); }
        this.cbb = bb; }
    }
    if (!C || !this.cbb) return;
    // Oberkante vorn auf Brusthöhe unten im Bild, Hände an der Vorderkante
    const bb = this.cbb, top = v3(0, -.215, -.56), q = _q.setFromAxisAngle(X, -.12);   // Vorderkante gerade noch im Bild (sonst lägen die Hände unter dem Bildrand und die Kiste schwebte); weiter weg reichen die Arme nicht
    const loc = v3((bb.min.x + bb.max.x) / 2, bb.max.y, bb.max.z).applyQuaternion(q);
    C.obj.quaternion.copy(rot).multiply(q); C.obj.position.copy(top).sub(loc).applyQuaternion(rot).add(off);
    this.caseTop = top;
  }
  _inspectFrame(ia, dt) {
    const on = this.inspecting, H = this.hold;
    this.ik = clamp((this.ik || 0) + (on ? dt : -dt) * 5, 0, 1);
    const k = ease(this.ik);
    this.dim.visible = k > .001; this.dim.material.opacity = .62 * k;
    // Vorführlicht: angesehene Ware leicht aufhellen (Eigenleuchten der Materialkopien, kein zusätzliches Licht → keine Neuübersetzung)
    if (this.showMats && k !== this.showK) { this.showK = k; for (const m of this.showMats) { if (!m.userData.e0) m.userData.e0 = m.emissive.clone(); m.emissive.copy(m.userData.e0).add(_c.copy(m.color).multiplyScalar(.32 * k)); } if (k <= 0) this.showMats = null; }
    if (this.dim.visible) { const cam = this.app.camera, hh = Math.tan(THREE.MathUtils.DEG2RAD * cam.fov / 2) * .29 * 2.2; this.dim.scale.set(hh * cam.aspect, hh, 1); }
    const I = this.ins0; if (!H?.meshes || !I) return;
    const m0 = H.meshes[0];
    H.meshes.forEach((m, i) => { if (i) m.visible = k < .5 && m.userData.nv !== false; });
    if (k <= 0) { m0.position.copy(I.p); m0.quaternion.copy(I.q); m0.scale.setScalar(I.s); this.ins0 = null; return; }
    // Zielpose: links der Info-Karte, größte Seite ~0,42 m, Maus dreht um die Mitte (Waffe: Seitenansicht, Mündung rechts)
    const K = H.K, s = clamp(.42 / Math.max(K.size.x, K.size.y, K.size.z), .5, 2.2) * (this.iz || 1);
    const R = new THREE.Quaternion().setFromEuler(new THREE.Euler(this.ip || 0, this.iy || 0, 0, 'XYZ'));
    const pos = v3(-.1, -.005, -.5).sub(K.center.clone().multiplyScalar(s).applyQuaternion(R));
    m0.position.lerpVectors(I.p, pos, k); m0.quaternion.slerpQuaternions(I.q, R, k); m0.scale.setScalar(I.s + (s - I.s) * k);
  }
  // ---------- Zielposen beider Hände ----------
  _targets(ia, p) {
    const app = this.app, H = this.hold, t = app.time, ui = app.ui?.mode;
    if (this.debug?.pose) { const d = this._named(this.debug.pose, t); if (d) return d; }
    if (this.inspecting || this.ik > .3) { const a = pose(v3(.2, -.62, -.25), v3(-.3, -1, 0), v3(0, .3, -1), C.relax); return [a, mirror(a)]; }
    if (ui === 'laptop') return this._typePose(t);
    if (ia.carry && this.caseTop) {
      const top = this.caseTop, c = C.hook;
      const r = anchor(top.clone().add(v3(.24, -.045, .012)), v3(.12, -.1, -1), v3(.05, 1, -.25), PALM, c);
      const l = anchor(top.clone().add(v3(-.24, -.045, .012)), v3(-.12, -.1, -1), v3(-.05, 1, -.25), PALM, c);
      return [r, l];
    }
    const lab = app.lab?.st?.find?.(s => s.type === 'packtable' && (s.S?.prog || 0) > 0);
    if (lab && (lab.S.prog !== this.labProg)) { this.labProg = lab.S.prog; this.labT = t; }
    if (lab && t - (this.labT ?? -9) < .25) return this._named('pack', t);
    const panel = this._panelPose(); if (panel) return panel;
    if (H?.mode === 'aim') return this._aimPose(H);   // Anschlag: rechte Hand am Griff, linke stützt (defense.js)
    if (H?.mode === 'gun') return this._carryPose(H);   // Faust am Griff, Hand am Handschutz (Mündung rechts)
    if (H?.mode === 'bundle' && H.long) return this._cradle(H);   // Bündel: von unten getragen
    if (H?.mode === 'bundle') {
      // kurze Waffen: Handflächen seitlich an den Enden des Stapels (nach innen), Finger nach vorn/unten wie beim Karton
      return [0, 1].map(i => { const s = i ? -1 : 1, n = H.ax.clone().multiplyScalar(s).addScaledVector(H.up, -.25), f = v3(s * .12, -.2, -1); return anchor(H.ends[i], n, f, PALM, C.hold); });
    }
    if (H?.mode === 'small') { const r = pose(v3(.13, -.255, -.37), v3(-.22, 1, .18), v3(-.42, .05, -1), C.cradle); const l = pose(v3(-.24, -.52, -.28), v3(.3, -1, 0), v3(0, .35, -1), C.relax); return [r, l]; }
    if (H?.mode === 'stack') {
      const R = H.Rs, b = H.base, hw = H.w / 2, hh = Math.min(.1, Math.max(H.h * .5, ((H.nv || 1) - 1) * H.h * .45)), zc = H.zc;   // höhere Stapel: Hände weiter oben (sichtbar)
      const out = [];
      for (const s of [1, -1]) {
        // lange Kartons: Hände greifen die oberen Längskanten (sonst verdeckt der Karton sie); sonst seitlich am unteren Teil
        const at = b.clone().add(v3(s * (hw + .004), H.long ? (H.nv || 1) * (H.h + .004) - .024 : hh, zc).applyQuaternion(R));   // lange Kartons: Oberkante des obersten
        const n = v3(-s, H.long ? -.75 : -.25, 0).applyQuaternion(R), f = v3(s * .12, -.2, -1).applyQuaternion(R);
        out.push(anchor(at, n, f, PALM, H.long ? C.hook : C.hold));
      }
      return out;
    }
    return this._named('idle', t);
  }
  // Tragestellen unter der (vordersten) Waffe, Modellkoordinaten: linke Hand hinter dem Griff (Gehäuse/Schaft), rechte am Handschutz
  // bzw. vorn unter dem Lauf; Unterkante per Strahl von unten gemessen (Griff und Magazin bleiben frei)
  _underAt(m, K, long) {
    const bb = K.bbox, xs = long ? [Math.max(bb.min.x * .3, -.13), Math.min(bb.max.x * .5, .34)] : [Math.max(bb.min.x * .5, -.035), bb.max.x * .62];
    const rc = new THREE.Raycaster(), inv = new THREE.Matrix4(); m.updateMatrixWorld(true); inv.copy(m.matrixWorld).invert();
    return xs.map(x => {
      let y = bb.min.y * .3;
      for (const dz of [0, .006, -.006]) {
        const o = v3(x, bb.min.y - .05, dz).applyMatrix4(m.matrixWorld), d = v3(0, 1, 0).transformDirection(m.matrixWorld);
        rc.set(o, d); rc.far = bb.max.y - bb.min.y + .1;
        const h = rc.intersectObject(m, true)[0]; if (h) { y = h.point.clone().applyMatrix4(inv).y; break; }
      }
      return v3(x, y, (bb.min.z + bb.max.z) / 2);
    });
  }
  // Griffstellen einer einzeln getragenen Waffe (Modellkoordinaten; Ursprung = Oberkante des Pistolengriffs):
  //   rear = Mitte der Faust am Pistolengriff; front = Vordergriff (Mitte, fv) oder Unterkante des Handschutzes (per Strahl, hinter einem Unterschienen-Aufsatz)
  _gripAt(m, K, long) {
    const bb = K.bbox, um = K.marks?.m_under, under = (K.mods || []).find(id => MODS[id]?.slot === 'under');
    const rear = v3(-.024, -.048, 0);
    if (!long) return { rear };
    if (under === 'vgrip' && um) { const h = A.kind('m:vgrip').size.y || .09; return { rear, front: v3(um.p.x, um.p.y - clamp(h * .55, .035, .06), 0), fv: true }; }
    const x = um ? um.p.x - (under ? .08 : .01) : Math.min(bb.max.x * .5, .34);
    return { rear, front: this._bottomAt(m, K, x) };
  }
  // Unterkante der Waffe bei x (Strahl von unten, Modellkoordinaten)
  _bottomAt(m, K, x) {
    const bb = K.bbox, rc = new THREE.Raycaster(), inv = new THREE.Matrix4(); m.updateMatrixWorld(true); inv.copy(m.matrixWorld).invert();
    let y = bb.min.y * .3;
    for (const dz of [0, .006, -.006]) {
      rc.set(v3(x, bb.min.y - .05, dz).applyMatrix4(m.matrixWorld), v3(0, 1, 0).transformDirection(m.matrixWorld)); rc.far = bb.max.y - bb.min.y + .1;
      const h = rc.intersectObject(m, true)[0]; if (h) { y = h.point.clone().applyMatrix4(inv).y; break; }
    }
    return v3(x, y, 0);
  }
  // einzeln getragen: linke Faust am Pistolengriff (Hand an der Schaftseite, Handfläche zum Griff, Knöchel von der Kamera weg, Zeigefinger gestreckt am Abzugsbügel);
  //   rechte Hand: Faust um den Vordergriff, sonst von unten um den Handschutz (Finger um die abgewandte Seite, Daumen vorn). Pistole: rechte Hand locker daneben.
  _carryPose(H) {
    const m = H.meshes[0], q = m.quaternion, G = H.grip, W = p => p.clone().applyQuaternion(q).add(m.position), D = (x, y, z) => v3(x, y, z).applyQuaternion(q);
    const l = anchor(W(G.rear), D(1, -.3, 0), D(.12, 0, -1), FIST, C.gun);
    if (!G.front) return [this._named('idle', this.app.time)[0], l];
    const r = G.fv ? anchor(W(G.front), D(-1, 0, 0), D(-.15, 0, -1), FIST, C.fist)
      : anchor(W(G.front), D(0, 1, 0), D(-.25, 0, -1), PALM, mixC(C.hook, C.cradle, .45));   // halb gebeugt: Fingerspitzen bleiben hinter dünnen Handschützen (MP)
    return [r, l];
  }
  _cradle(H) {
    const m = H.meshes[0], q = m.quaternion, U = H.under;
    return [1, 0].map(i => {   // [rechte, linke]
      const g = U[i].clone().applyQuaternion(q).add(m.position), s = i ? 1 : -1;
      const n = v3(0, 1, -.15).applyQuaternion(q), f = v3(s * .3, .1, -1).applyQuaternion(q);   // Handfläche nach oben, Finger von der Kamera weg
      return anchor(g, n, f, v3(0, -.03, -.055), C.cradle);
    });
  }
  // ---------- Anschlag (Verteidigung, defense.js; Leon 02.12.2026) ----------
  // Gezogene Waffe: Mündung (+x Modell) nach vorn, Griffpunkt (Ursprung) rechts unten; Visierlinie (Oberkante) parallel zur Blickachse.
  // hold.ads = Verschiebung, die die Visierlinie in die Bildmitte bringt (defense.frame mischt sie beim Zielen dazu, ebenso Rückstoß/Nachladen).
  _aim(m, K) {
    const bb = K.bbox, long = K.size.x > .5, Q = new THREE.Quaternion().setFromAxisAngle(Y, Math.PI / 2);
    const P = long ? AIM_L : AIM_S, sight = bb.max.y - (K.size.y > .2 ? .028 : .012), zc = 0;   // Waffen sind um z = 0 gebaut (Aufsätze seitlich verschieben die Mitte nicht)
    m.quaternion.copy(Q); m.position.copy(P);
    const s0 = v3(bb.min.x * .5, sight, zc).applyQuaternion(Q).add(P);   // ein Punkt der Visierlinie (Kamerakoordinaten)
    this.hold = { mode: 'aim', K, n: 1, long, meshes: [m], ads: v3(-s0.x, -s0.y, long ? .06 : .05), muzzle: v3(bb.max.x, sight - .02, zc).applyQuaternion(Q).add(P) };
    return true;
  }
  _aimPose(H) {
    const m = H.meshes[0], q = m.quaternion, bb = H.K.bbox;
    const g = v3(-.012, -.034, 0).applyQuaternion(q).add(m.position);   // rechte Hand: Faust um den Griff (Ursprung = Griffpunkt)
    const r = anchor(g, v3(0, 0, -1).applyQuaternion(q), v3(.8, -.6, 0).applyQuaternion(q), FIST, C.gun);
    if (H.long) {   // linke Hand unter dem Handschutz
      const x = Math.min(bb.max.x * .48, .36), gl = v3(x, Math.max(bb.min.y * .25, -.03), 0).applyQuaternion(q).add(m.position);
      return [r, anchor(gl, v3(0, 1, -.25).applyQuaternion(q), v3(.42, .05, .9).applyQuaternion(q), v3(0, -.04, -.06), C.cradle)];
    }
    // Pistole beidhändig: linke Hand umfasst die rechte von links unten
    const gl = g.clone().add(v3(-.03, -.022, .012));
    return [r, anchor(gl, v3(1, .35, 0), v3(.1, -.5, -1), FIST, C.gun)];
  }
  // Schaltpult: rechte Hand greift den echten Hebelknauf, solange er sich bewegt
  _panelPose() {
    const L = this.app.stations?.lever; if (!L || !(L.busy || L.f > .01)) return null;
    if (!this._panelNear()) return null;
    const k = this._knob(); if (!k) return null;
    this.app.camera.updateMatrixWorld(true); const kc = this.root.worldToLocal(k.clone());
    const r = anchor(kc.add(v3(0, .03, .005)), v3(0, -1, -.1), v3(-.15, -.05, -1), PALM, C.fist);
    return [r, this._named('idle', this.app.time)[1]];
  }
  // Laptop: auf dem Büro-Bildschirm (laptop3d angedockt) tippen die Hände auf der Tastatur davor, sonst feste Tipp-Pose
  _typePose(t) {
    const L3 = this.app.laptop3d, base = this._named('type', t);
    if (!L3?.active || !(L3.docked > .3) || !L3._screen) return base;
    const S = L3._screen(), r = v3().crossVectors(S.u, S.n).normalize(), kb = S.c.clone().addScaledVector(S.n, .22).addScaledVector(S.u, -(S.h * .5 + .1));
    this.app.camera.updateMatrixWorld(true);
    const iq = this.root.getWorldQuaternion(new THREE.Quaternion()).invert(), dl = v => v.clone().applyQuaternion(iq);
    return base.map((b, i) => {
      const s = i ? -1 : 1, P = this.root.worldToLocal(kb.clone().addScaledVector(r, s * .15).addScaledVector(S.n, .09));
      P.add(b.P.clone().sub(v3(s * .13, -.34, -.42)));   // Tipp-Wackeln der festen Pose übernehmen
      const n = dl(S.u.clone().negate().addScaledVector(r, s * .15)), f = dl(S.n.clone().negate().addScaledVector(r, -s * .25).addScaledVector(S.u, -.1));
      return { P, Q: qNF(n, f), c: b.c };
    });
  }
  // feste Posen (auch für Tests über debug.pose)
  _named(name, t) {
    const L = v3(-.24, -.52, -.28);
    switch (name) {
      case 'idle': { const r = pose(v3(.24, -.47, -.32), v3(-.55, -1, .1), v3(-.08, .25, -1), C.relax); return [r, mirror(r)]; }
      case 'type': {
        const out = [];
        for (const s of [1, -1]) {
          const ph = t * (s > 0 ? 9.3 : 8.1) + (s > 0 ? 0 : 1.7), tap = k => Math.max(0, Math.sin(ph + k * 2.1)) * .35;
          const c = { ...C.type, i1: C.type.i1 - tap(0), m1: C.type.m1 - tap(1) * .7, t1: C.type.t1 + tap(2) * .2 };
          const P = v3(s * .13 + Math.sin(t * 1.3 + s) * .01, -.34 + Math.max(0, Math.sin(ph * .5)) * .006, -.42);
          const r = pose(P, v3(s * .15, -1, .1), v3(-s * .25, -.15, -1), c); out.push(r);
        }
        return out;
      }
      case 'pack': {
        const out = [];
        for (const s of [1, -1]) { const w = t * 7 + (s > 0 ? 0 : Math.PI);
          out.push(pose(v3(s * .12 + Math.cos(w) * .03, -.31 + Math.sin(w) * .02, -.44 + Math.sin(w) * .025), v3(s * .5, -1, 0), v3(-s * .3, -.2, -1), C.hold)); }
        return out;
      }
      case 'point': { const r = pose(v3(.17, -.24, -.4), v3(-.4, -1, 0), v3(-.1, .1, -1), { ...C.fist, i1: -.02, i2: -.04, t1: .45 }); return [r, pose(L, v3(.3, -1, 0), v3(0, .35, -1), C.relax)]; }
      case 'open': { const r = pose(v3(.17, -.27, -.4), v3(-.2, -1, 0), v3(-.1, .1, -1), C.open); return [r, mirror(r)]; }
      case 'fist': { const r = pose(v3(.17, -.27, -.4), v3(-.2, -1, 0), v3(-.1, .1, -1), C.fist); return [r, mirror(r)]; }
    }
    return null;
  }
  // ---------- kurze Bewegungen (Ereignisse) auf die Zielpose rechnen; Ergebnis nur für dieses Bild ----------
  _anim(i, s, tg) {
    const t = this.app.time, out = { P: s.P.clone(), Q: s.Q.clone(), c: { ...s.c } };
    for (const e of this.ev) {
      const x = (t - e.t0) / e.dur; if (x < 0 || x >= 1) continue;
      const k = bell(x), right = i === 0, H = this.hold;
      const both = H?.mode === 'stack' || H?.mode === 'bundle' || H?.mode === 'gun' || this.app.interact?.carry;
      if (!right && !both && e.k !== 'lid') continue;
      if (e.k === 'pick' || e.k === 'put') {
        const d = e.dir ? e.dir.clone().sub(out.P) : v3(0, -.1, -1); const len = d.length(); d.normalize();
        out.P.addScaledVector(d, Math.min(.2, len * .5) * k);
        if (!both) mixC(out.c, e.k === 'pick' ? (x < .5 ? C.open : C.fist) : C.open, k * .8, out.c);
      } else if (e.k === 'throw') {
        const a = x < .3 ? ease(x / .3) : 1 - ease((x - .3) / .7) * 1.0, f = x < .3 ? 0 : bell((x - .3) / .7 * .5 + .0);
        out.P.add(v3(.02 * a, .05 * a - .03 * f, .09 * a - .22 * f));
        mixC(out.c, C.open, Math.min(1, f * 1.5), out.c);
      } else if (e.k === 'lever') {
        if (!right) continue;
        const reach = x < .35 ? ease(x / .35) : 1, pull = x < .35 ? 0 : x < .8 ? ease((x - .35) / .45) : 1, back = x > .8 ? ease((x - .8) / .2) : 0;
        const a = v3(.15, -.1, -.52), b = v3(.15, -.32, -.42);
        const P = a.clone().lerp(b, pull); out.P.lerp(P, reach * (1 - back)); out.Q.slerp(qNF(v3(0, -1, -.2), v3(-.1, 0, -1)), reach * (1 - back));
        mixC(out.c, C.fist, reach * (1 - back), out.c);
      } else if (e.k === 'lid') {
        if (!right) continue;
        const up = e.open !== false, a = v3(.08, up ? -.36 : -.05, -.55), b = v3(.08, up ? -.04 : -.34, -.6);
        const reach = x < .3 ? ease(x / .3) : 1, mv = x < .3 ? 0 : x < .75 ? ease((x - .3) / .45) : 1, back = x > .75 ? ease((x - .75) / .25) : 0, w = reach * (1 - back);
        out.P.lerp(a.clone().lerp(b, mv), w); out.Q.slerp(qNF(v3(0, up ? 1 : -1, -.3), v3(0, .1, -1)), w); mixC(out.c, up ? C.hook : C.palm, w, out.c);
      } else if (e.k === 'screw') {
        if (!right) continue;
        const w = x < .2 ? ease(x / .2) : x > .82 ? 1 - ease((x - .82) / .18) : 1;
        const P = v3(.11, -.26, -.47); out.P.lerp(P, w);
        const roll = Math.sin(x * Math.PI * 6) * .5 * w;
        out.Q.slerp(qNF(v3(-.3, -1, -.1), v3(-.2, -.25, -1)), w).multiply(_q.setFromAxisAngle(Z, roll));
        mixC(out.c, C.pinch, w, out.c);
      }
    }
    return out;
  }
}
const AIM_S = v3(.13, -.16, -.36), AIM_L = v3(.14, -.17, -.24);   // Anschlag aus der Hüfte: Griffpunkt Pistole / Langwaffe (defense.js)
const CROSS_S = v3(.02, -.2, -.42), BUNDLE_S = v3(0, -.235, -.47);   // Mitte der getragenen Waffe (lang/kurz), Waffenstapel flach
// Mitte einer quer getragenen Langwaffe: längere weiter weg und etwas nach rechts (Schaft bleibt im Bild, Hände sichtbar)
const crossL = L => v3(.05 + (L - .85) * .15, -.25, -.38 - .27 * L);   // so nah, dass die linke Hand den Griff erreicht (Arm .57 m + 16 cm Vorbeugen)
// quer getragene Waffe: Mündung rechts und etwas von der Kamera weg, Oberseite zur Kamera gekippt → linke Seite + Visier sichtbar
function crossQ(long, i) { return new THREE.Quaternion().setFromAxisAngle(X, (long ? .34 : .42) + i * .03).multiply(_q.setFromAxisAngle(Y, (long ? .34 : .3) + i * .02)); }
const bbCenter = bb => v3((bb.min.x + bb.max.x) / 2, (bb.min.y + bb.max.y) / 2, (bb.min.z + bb.max.z) / 2);
