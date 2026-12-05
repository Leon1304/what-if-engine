// Figuren außerhalb des Personals (Kundschaft, Verkäufer, Polizei) – gemeinsame Helfer für shop.js / police.js.
// Figur aus people.glb (f_cust_0..5, f_clerk, f_cop_0..1, f_burglar_0..2, f_guard_0..2; Aufbau wie staff.glb) über staff._figure, Gang/Posen über staff._animate.
// Bewegung: Wegpunkte (Liste), weich in Laufrichtung drehen, nur vorwärts gehen; Gang = Funktion der gelaufenen Strecke.
// Sprechblase: Sprite mit Warenbild, Menge und Geduld-Balken (Canvas).
import * as THREE from 'three';
import * as A from './assets.js';

const PARTS = ['hips', 'torso', 'head', 'arm_l', 'forearm_l', 'arm_r', 'forearm_r', 'leg_l', 'shin_l', 'leg_r', 'shin_r'];
const TURN = 7;
// Ersatzfarben (people.glb fehlt): Oberteil je Rolle
const TINT = { cust_0: 0x3d5a80, cust_1: 0x6b3a2a, cust_2: 0x2e7d4f, cust_3: 0x2b2d31, cust_4: 0xb5651d, cust_5: 0x4a6fa5, clerk: 0x7a1f2b, cop_0: 0x1d2f5c, cop_1: 0x1d2f5c, guard_0: 0x2b313a, guard_1: 0x2b313a, guard_2: 0x2b313a };
const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
let nextId = 1000;
// Sonderfiguren (Zufallsereignisse, events.js): Rolle → { base: 'cust_5', tint: { Materialname: 0xRRGGBB }, hide: [Materialname], acc: ['hat_cloche', …] }.
// makePerson nimmt die Grundfigur base, färbt Kleidung um, blendet Teile aus und hängt Requisiten aus events.glb (acc_*) an die Körperteile.
// Die Rolle reist im Koop mit den Puppen (coopsync.figs) – der Gast baut dieselbe Figur, weil events.js LOOKS schon beim Import füllt.
export const LOOKS = {};
const _tintMats = new Map(), _m4 = new THREE.Matrix4();
function dress(fig, L) {
  if (L.tint || L.hide) fig.obj.traverse(o => {
    if (!o.isMesh) return; const n = o.material?.name;
    if (L.hide?.includes(n)) { o.visible = false; return; }
    const hex = L.tint?.[n]; if (hex == null) return;
    const k = n + '|' + hex; let m = _tintMats.get(k);
    if (!m) { m = o.material.clone(); m.color.setHex(hex); _tintMats.set(k, m); }
    o.material = m;
  });
  const inner = fig.obj.children[0] || fig.obj; inner.updateMatrixWorld(true);
  for (const a of L.acc || []) {
    const r = A.tpl('acc_' + a), g = r && A.staticGroup('acc_' + a); if (!g) continue;
    const part = fig.parts[r.userData.attach] || fig.parts.torso; if (!part) continue;
    // Requisit liegt im Figurenraum (Ruhepose) → um die Ruhelage des Körperteils zurückschieben
    part.updateMatrixWorld(true); _m4.copy(inner.matrixWorld).invert().multiply(part.matrixWorld).invert(); g.applyMatrix4(_m4);
    g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    part.add(g); (fig.acc ||= {})[a] = g;
  }
}

// Alle Figuren aus makePerson (Personal kommt über staff.workers dazu): cars.js hält vor jeder an (nichts fährt durch Figuren).
// Wer gerade zählt, entscheidet der Abfragende (in der Szene, sichtbar); removePerson trägt aus.
export const live = new Set();
// Neue Figur (nicht in der Szene). role = 'cust_3' | 'clerk' | 'cop_0' … | Sonderfigur aus LOOKS
export function makePerson(app, role, speed = 2.4) {
  const L = LOOKS[role], base = L?.base || role;
  const fig = app.staff._figure(base);
  if (L) dress(fig, L);
  if (!fig.model) {   // Ersatzfigur einfärben (eigenes Material je Rolle)
    fig.obj.traverse(o => { if (o.isMesh && o.material?.name === 'staff_top_' + base) { o.material = o.material.clone(); o.material.color.setHex(TINT[base] ?? 0x777777); } });
    if (/^cop_/.test(base)) {   // Mütze
      const cap = new THREE.Mesh(new THREE.CylinderGeometry(.13, .12, .07, 14), new THREE.MeshStandardMaterial({ color: 0x14204a, roughness: .6 })); cap.position.y = .25; fig.parts.head?.add(cap);
    }
  }
  const w = { id: nextId++, role, speed, ...fig, pos: new THREE.Vector3(), heading: 0, dist: 0, walkW: 0, speedNow: 0, turning: false, act: null,
    carry: [], case: null, sit: null, cur: {}, stepN: 0, path: null, pi: 0, dt: 0, arrived: true };
  for (const n of PARTS) w.cur[n] = [0, 0, 0]; w.cur.hy = 0;
  live.add(w);
  return w;
}
export function placePerson(app, w, p, heading = 0) {
  w.pos.set(p.x, 0, p.z); w.heading = heading; w.obj.position.copy(w.pos); w.obj.rotation.y = heading;
  if (!w.obj.parent) app.scene.add(w.obj);
}
export function removePerson(w) {
  live.delete(w);
  w.obj.parent?.remove(w.obj);
  if (w.bub) { w.bub.material.map.dispose(); w.bub.material.dispose(); w.bub = null; }
}
// Weg setzen (Liste von Punkten, y egal)
export function walk(w, pts) { w.path = pts.map(p => new THREE.Vector3(p.x, 0, p.z)); w.pi = 0; w.arrived = !w.path.length; }
// Ein Schritt: entlang des Wegs, drehen, gehen; dann Pose. block(w) → true = warten (Schlange)
export function stepPerson(app, w, dt, block = null) {
  w.dt = dt; w.speedNow = 0;
  if (w.path && w.pi < w.path.length) {
    const tg = w.path[w.pi], dx = tg.x - w.pos.x, dz = tg.z - w.pos.z, d = Math.hypot(dx, dz), last = w.pi === w.path.length - 1;
    if (d < (last ? .06 : .2)) { w.pi++; if (w.pi >= w.path.length) { w.path = null; w.arrived = true; } }
    else {
      const dh = wrap(Math.atan2(dx, dz) - w.heading), turn = Math.max(-TURN * dt, Math.min(TURN * dt, dh));
      w.heading = wrap(w.heading + turn); if (Math.abs(turn) > 1e-4) { w.dist += Math.abs(turn) * .2; w.turning = true; }
      const c = Math.cos(dh); let v = w.speed * (c > .7 ? (c - .7) / .3 : 0);
      if (last) v *= Math.max(.3, Math.min(1, d / .6 + .3));
      if (block && block(w)) v = 0;
      const s = Math.min(v * dt, d); w.pos.x += Math.sin(w.heading) * s; w.pos.z += Math.cos(w.heading) * s; w.dist += s; w.speedNow = s / Math.max(dt, 1e-6);
    }
  }
  w.obj.position.copy(w.pos); w.obj.rotation.y = w.heading;
  app.staff._animate(w, dt);
}
// Auf der Stelle zu einem Punkt drehen; true = ausgerichtet
export function face(w, p, dt) {
  const dh = wrap(Math.atan2(p.x - w.pos.x, p.z - w.pos.z) - w.heading); if (Math.abs(dh) < .04) return true;
  const turn = Math.max(-TURN * dt, Math.min(TURN * dt, dh)); w.heading = wrap(w.heading + turn); w.dist += Math.abs(turn) * .2; w.turning = true; return false;
}
// Sprechblase: {icon (Canvas|null), text, bar (0..1|null), col} – zeichnet nur bei Änderung neu
export function bubble(w, o) {
  const key = o ? [o.iconKey || '', o.text || '', o.bar == null ? '' : Math.round(o.bar * 40), o.col || '', o.mood || ''].join('|') : '';
  if (key === w.bubKey) return; w.bubKey = key;
  if (!o) { if (w.bub) w.bub.visible = false; return; }
  if (!w.bub) {
    const cv = document.createElement('canvas'); cv.width = 256; cv.height = 168;
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    w.bub = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: true, toneMapped: false })); w.bub.scale.set(.56, .37, 1); w.bub.position.set(0, 2.32, 0); w.bub.renderOrder = 3;
    w.obj.add(w.bub);
  }
  w.bub.visible = true;
  const cv = w.bub.material.map.image, g = cv.getContext('2d'); g.clearRect(0, 0, 256, 168);
  g.fillStyle = o.mood === 'angry' ? 'rgba(120,24,20,.9)' : 'rgba(250,248,240,.95)'; g.strokeStyle = 'rgba(20,22,24,.85)'; g.lineWidth = 5;
  g.beginPath(); g.roundRect(6, 6, 244, 128, 22); g.fill(); g.stroke();
  g.beginPath(); g.moveTo(112, 132); g.lineTo(128, 162); g.lineTo(144, 132); g.closePath(); g.fill();
  if (o.icon) g.drawImage(o.icon, 14, 12, 112, 112);
  g.fillStyle = o.mood === 'angry' ? '#ffe9e4' : '#16171a'; g.textBaseline = 'middle'; g.textAlign = o.icon ? 'left' : 'center';
  g.font = `700 ${o.icon ? 54 : 46}px "Barlow Condensed", "Arial Narrow", sans-serif`;
  g.fillText(o.text || '', o.icon ? 132 : 128, o.bar == null ? 70 : 60);
  if (o.bar != null) {
    const b = Math.max(0, Math.min(1, o.bar));
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(132, 98, 104, 14);
    g.fillStyle = b > .5 ? '#3fae5a' : b > .25 ? '#e0a52a' : '#d2453a'; g.fillRect(132, 98, 104 * b, 14);
  }
  w.bub.material.map.needsUpdate = true;
}
// Fahrzeug aus einem GLB (v_police …): Körper, Räder (wheel_*), weitere Teile (lightbar …); Ersatz aus Quadern
export function makeVehicle(app, name) {
  const r = A.tpl(name), parts = {}, wheels = [];
  let obj = r ? app.world._meshOf(name) : null;
  if (obj && r) {
    for (const [pn, node] of Object.entries(A.partNodes(name))) {
      const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
      m.decompose(g.position, g.quaternion, g.scale); g.userData.rest = g.quaternion.clone(); obj.add(g);
      if (pn.startsWith('wheel')) wheels.push(g); else parts[pn] = g;
    }
  } else {
    obj = new THREE.Group();
    const M = (hex, rough = .5, metal = .2) => new THREE.MeshStandardMaterial({ color: hex, roughness: rough, metalness: metal });
    const box = (m, w, h, d, x, y, z) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; obj.add(b); return b; };
    const body = M(0xf2f2f0), blue = M(0x1d3f8a), dark = M(0x1c1d20, .7), glass = M(0x30404c, .1, .5);
    box(body, 4.6, .7, 1.8, 0, .65, 0); box(blue, 4.62, .18, 1.82, 0, .72, 0); box(body, 2.4, .6, 1.7, -.2, 1.3, 0); box(glass, 2.2, .5, 1.72, -.2, 1.32, 0);
    for (const [x, z] of [[1.45, .82], [1.45, -.82], [-1.45, .82], [-1.45, -.82]]) {
      const wg = new THREE.Group(); wg.position.set(x, .36, z); const t = new THREE.Mesh(new THREE.CylinderGeometry(.36, .36, .24, 16), dark); t.rotation.x = Math.PI / 2; t.castShadow = true; wg.add(t); obj.add(wg); wg.userData.rest = wg.quaternion.clone(); wheels.push(wg);
    }
    const lb = new THREE.Group(); lb.position.set(-.2, 1.63, 0);
    const lr = new THREE.Mesh(new THREE.BoxGeometry(.22, .1, .5), new THREE.MeshStandardMaterial({ color: 0xff2020, emissive: 0xff1010, emissiveIntensity: 0 })); lr.position.z = .27; lr.material.name = 'police_red';
    const lbl = new THREE.Mesh(new THREE.BoxGeometry(.22, .1, .5), new THREE.MeshStandardMaterial({ color: 0x2050ff, emissive: 0x1040ff, emissiveIntensity: 0 })); lbl.position.z = -.27; lbl.material.name = 'police_blue';
    lb.add(lr, lbl); obj.add(lb); parts.lightbar = lb;
  }
  return { obj, parts, wheels };
}
