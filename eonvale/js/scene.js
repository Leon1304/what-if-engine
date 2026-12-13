// Das Tal in 3D, Blick fest von oben (60°). Zeigt nur an: Stand rein (sync), kurze Ereignisse rein (fx), Antippen raus (onNode).
import * as THREE from 'three';
import { B, M, P, FLAG, make } from './models.js';
import { rng } from './kit.js';
export const LOTS = {
  home: [[-6.5, -2.5], [-6.9, 1.2], [-5.3, 4], [-1.2, 4.5], [-.4, -3.7], [-4.2, -4.4], [-9.2, -.6], [-8.7, 3.4], [-9.6, -3.7], [-7.3, -5.6], [-2.8, 6.7], [-6.3, 6.7], [-11.7, 1.6], [-11, 5.4]],
  food: [[9.6, -1.2], [9.7, 3], [13.3, -1.2], [13.4, 3], [9.4, -5.2], [13.1, -5.2], [17, -1.2], [17.1, 3]],
  wood: [[-10.4, -8], [-12.9, -6.2], [-8.4, -9.6], [-15, -8.2], [-11.8, -10.4], [-16.2, -5.4]],
  stone: [[-14.9, .2], [-15.5, 3.6], [-14.4, 6.6], [-17.8, 1.6], [-17.6, 5.2], [-18.2, -1.8]],
  know: [[1.3, -6.9], [1.6, -4.1], [2.4, -1], [2.5, 1.9], [2.4, 4.6], [-4.8, -7.1]],
  mill: [[9.6, 7.3], [12.9, 7.5], [16.2, 7.1]], bakery: [[1.5, 7.5], [-1.4, 9], [1.8, 10.3]], mine: [[8.2, -9.9], [18.4, -6.4], [20.2, 6]], smith: [[-13, -2.9], [-13.6, 9.2], [-5.4, 9.4]],
};
const MON = [[13.4, -9.4], [-3, -10.7], [-9.8, 10.2]], PLAZA = [-3, 0], EVENT = [-2, 13];
export const NODES = { food: [11.5, 1], wood: [-12.6, -8], stone: [-16.4, 2.6], know: PLAZA, monument: MON[0], event: EVENT, mill: LOTS.mill[0], bakery: LOTS.bakery[0], mine: LOTS.mine[0], smith: LOTS.smith[0] };
const PATHS = [[PLAZA, [2.5, .4], [5.6, .6], [9, 1], [17, 1]], [PLAZA, [-6, -5], [-10, -7.4], [-14, -7.4]], [PLAZA, [-8, .6], [-13.4, 2], [-16, 2.4]], [PLAZA, [-2.4, -5], [-3, -9]], [PLAZA, [-3.6, 5.4], [-4, 8.2], [-8, 9]], [[-4, 8.2], [-2, 12.4]], [[7.6, .8], [7.6, -5], [8.6, -8.6], [11, -9.2]], [[7.6, .8], [7.9, 5.4], [12, 5.6], [16, 5.6]]];
const DECO = [[[-.2, -1.9], [-.6, 2.2], [-5.7, -.6], [-4.6, 1.9]], [[-8.6, -7.6], [-12.6, 3.6], [-8.4, 7.4], [.7, 3.2]]];
const riverX = z => 5.4 + Math.sin(z * .22) * 1.3 + Math.sin(z * .51 + 1) * .35;
const sm = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); }, lerp = (a, b, t) => a + (b - a) * t;
const hash = (x, z) => { const s = Math.sin(x * 127.1 + z * 311.7) * 43758.5453; return s - Math.floor(s); };
const noise = (x, z) => { const i = Math.floor(x), j = Math.floor(z), u = sm(0, 1, x - i), v = sm(0, 1, z - j); return lerp(lerp(hash(i, j), hash(i + 1, j), u), lerp(hash(i, j + 1), hash(i + 1, j + 1), u), v); };
const segD = (x, z, a, b) => { const dx = b[0] - a[0], dz = b[1] - a[1], t = Math.min(1, Math.max(0, ((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz || 1))); return Math.hypot(x - a[0] - dx * t, z - a[1] - dz * t); };
const pathD = (x, z) => { let d = 99; for (const p of PATHS) for (let i = 1; i < p.length; i++) d = Math.min(d, segD(x, z, p[i - 1], p[i])); return d; };
const ALL = [...Object.entries(LOTS).flatMap(([b, l]) => l.map(p => [p[0], p[1], b === 'food' ? 2.3 : 1.5])), ...MON.map(p => [...p, 3.1]), [...PLAZA, 2.3], [...EVENT, 2.4]];
const lotD = (x, z) => { let d = 99; for (const [a, b, r] of ALL) d = Math.min(d, Math.hypot(x - a, z - b) - r); return d; };
function height(x, z) {
  const e = Math.hypot(x / 21.5, z / (z > 0 ? 16.5 : 14.6)); let h = (noise(x * .35, z * .35) - .5) * .22;
  if (e > .93) h += Math.pow(sm(.93, 2, e), .9) * lerp(10, 4.6, sm(-4, 12, z)) * (.55 + noise(x * .23 + 9, z * .23) * .9) + (noise(x * .7, z * .7) - .4) * sm(1, 1.4, e) * 1.5;
  h *= sm(-.1, 1.6, lotD(x, z)) * sm(.3, 1.3, pathD(x, z)); const r = Math.abs(x - riverX(z)); return lerp(-.75, h, sm(.85, 1.75, r));
}
const GRASS = [[0x9c9d4c, 0xb0a658], [0xa8b455, 0xc0bd63], [0x74a348, 0x8cb554]], DIRT = [0xa98a5c, 0xcdb27c, 0xa79d8c], LEAF = [[0x7f9440, 0xa79a3e, 0x6f8a3a], [0x7f9c45, 0x97a94a, 0x6d8f3f], [0x4f9440, 0x66a648, 0x3f8238]], PINE = [0x3c6b46, 0x3f7448, 0x2f6a3e];
const SKY = [[0, 0x1d2c4e, .42, 0x7f9bd8], [.2, 0x2a3a5c, .5, 0x8fa6dc], [.27, 0xf2b98a, 1.5, 0xffc08a], [.36, 0xdfe9ee, 2.5, 0xfff0d6], [.64, 0xdfe9ee, 2.5, 0xfff0d6], [.74, 0xeda877, 1.6, 0xffa869], [.82, 0x2a3a5c, .5, 0x8fa6dc], [1, 0x1d2c4e, .42, 0x7f9bd8]];
const solid = new THREE.MeshLambertMaterial({ vertexColors: true, flatShading: true }), glowM = new THREE.MeshBasicMaterial({ vertexColors: true }), tint = new THREE.MeshLambertMaterial({ vertexColors: true, flatShading: true });
const O = new THREE.Object3D(), C = new THREE.Color(), C2 = new THREE.Color(), V = new THREE.Vector3();

export class Scene {
  constructor(canvas, onNode) {
    this.canvas = canvas; this.onNode = onNode; this.calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.12;
    this.s = new THREE.Scene(); this.s.fog = new THREE.Fog(0xdfe9ee, 60, 130); this.cam = new THREE.PerspectiveCamera(28, 1, 5, 220);
    this.hemi = new THREE.HemisphereLight(0xdcebff, 0x8a7a55, 1.25); this.sun = new THREE.DirectionalLight(0xfff0d6, 2.4); this.sun.castShadow = true; this.sun.shadow.mapSize.set(2048, 2048); Object.assign(this.sun.shadow.camera, { left: -27, right: 27, top: 21, bottom: -21, near: 5, far: 110 }); this.sun.shadow.bias = -.0006; this.sun.shadow.normalBias = .06;
    this.lamp = new THREE.PointLight(0xff9a45, 0, 15, 1.6); this.lamp.position.set(PLAZA[0], 1.6, PLAZA[1]); this.s.add(this.hemi, this.sun, this.sun.target, this.lamp);
    this.t = 0; this.day = .33; this.tx = -1.5; this.tz = .6; this.zoom = 1; this.age = -1; this.built = new Map(); this.anim = []; this.players = new Map(); this.smoke = []; this.spin = []; this.crops = []; this.warp = 0; this.shake = 0; this.rand = rng(5);
    this._water(); this._trees(); this._pools(); this._input(); this.resize(); new ResizeObserver(() => this.resize()).observe(canvas.parentElement);
  }
  resize() { const e = this.canvas.parentElement, w = e.clientWidth || 1, h = e.clientHeight || 1; this.w = w; this.h = h; this.r.setPixelRatio(Math.min(devicePixelRatio || 1, w < 700 ? 2 : 1.75)); this.r.setSize(w, h, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); const tan = Math.tan(14 * Math.PI / 180); this.fit = Math.min(92, Math.max(38 / (2 * tan * this.cam.aspect), 27 / (2 * tan) * .9)); this._camera(); }
  _camera() { const d = this.fit / this.zoom, a = Math.PI / 3; this.tx = Math.min(16, Math.max(-16, this.tx)); this.tz = Math.min(11, Math.max(-9, this.tz)); this.cam.position.set(this.tx, Math.sin(a) * d, this.tz + Math.cos(a) * d); this.cam.lookAt(this.tx, 0, this.tz); this.s.fog.near = d * 1.25; this.s.fog.far = d * 2.5; }
  zoomBy(f) { this.zoom = Math.min(3.6, Math.max(.8, this.zoom * f)); this._camera(); }
  focus(node) { const p = this.pos(node); if (p) { this.tx = p[0]; this.tz = p[1]; this._camera(); } }
  pos(node) { return node === 'monument' ? MON[Math.max(0, this.age)] : NODES[node]; }
  // Bildschirmpunkt eines Orts (Pins, Namen, Zahlen)
  project(x, y, z) { V.set(x, y, z).project(this.cam); return [(V.x * .5 + .5) * this.w, (-V.y * .5 + .5) * this.h]; }
  nodeScreen(node, y = 2.4) { const p = this.pos(node); return this.project(p[0], y, p[1]); }

  _input() {
    const c = this.canvas, pt = new Map(); let moved = 0, pinch = 0; const unit = () => 2 * Math.tan(14 * Math.PI / 180) * (this.fit / this.zoom) / this.h;
    c.addEventListener('pointerdown', e => { c.setPointerCapture(e.pointerId); pt.set(e.pointerId, [e.clientX, e.clientY]); moved = pt.size > 1 ? 99 : 0; pinch = 0; });
    c.addEventListener('pointermove', e => { const p = pt.get(e.pointerId); if (!p) return; const dx = e.clientX - p[0], dy = e.clientY - p[1]; p[0] = e.clientX; p[1] = e.clientY; moved += Math.abs(dx) + Math.abs(dy); if (moved < 7) return;
      const n = pt.size; this.tx -= dx * unit() / n; this.tz -= dy * unit() / .866 / n; if (n === 2) { const [a, b] = [...pt.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) this.zoomBy(d / pinch); pinch = d; } this._camera(); });
    const up = e => { if (!pt.delete(e.pointerId)) return; if (e.type === 'pointerup' && moved < 7) this._tap(e); pinch = 0; }; c.addEventListener('pointerup', up); c.addEventListener('pointercancel', up);
    c.addEventListener('wheel', e => { e.preventDefault(); this.zoomBy(Math.exp(-e.deltaY * .0012)); }, { passive: false });
  }
  _tap(e) {
    const b = this.canvas.getBoundingClientRect(); V.set((e.clientX - b.left) / b.width * 2 - 1, -(e.clientY - b.top) / b.height * 2 + 1, .5).unproject(this.cam).sub(this.cam.position); const k = -(this.cam.position.y - .6) / V.y, x = this.cam.position.x + V.x * k, z = this.cam.position.z + V.z * k;
    let best = null, bd = 1; const test = (n, p, r) => { const d = Math.hypot(x - p[0], z - p[1]) / r; if (d < bd) { bd = d; best = n; } };
    if (this.S?.ev) test('event', EVENT, 3); if (this.S?.mon.paid && !this.S.mon.done) test('monument', MON[this.age], 3.6); test('know', PLAZA, 2.6); test('food', NODES.food, 4.5); test('wood', NODES.wood, 4.8); test('stone', NODES.stone, 3.6);
    for (const b of ['food', 'wood', 'stone', 'know', 'mill', 'bakery', 'mine', 'smith']) for (let i = 0; i < (this.S?.bld[b] || 0); i++) test(b, LOTS[b][i], b === 'food' ? 2.4 : 1.7); if (best) this.onNode(best);
  }

  // ---------- Landschaft ----------
  _ground(age) {
    const X0 = -46, Z0 = -34, NX = 116, NZ = 82, st = .8, p = [], c = [], H = [], at = (i, j) => H[j * (NX + 1) + i]; for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) { const jx = (hash(i, j) - .5) * .3, jz = (hash(j, i + 7) - .5) * .3, x = X0 + i * st + jx, z = Z0 + j * st + jz; H.push([x, height(x, z), z]); }
    const [g1, g2] = GRASS[age].map(v => new THREE.Color(v)), dirt = new THREE.Color(DIRT[age]), rock = new THREE.Color(0x8f897d), rock2 = new THREE.Color(0xa59c8b), snow = new THREE.Color(0xf4f6f5), sand = new THREE.Color(0xd9c592), bed = new THREE.Color(0x4f8f96), n = new THREE.Vector3(), a = new THREE.Vector3(), b = new THREE.Vector3();
    const tri = (A, B2, D) => { const x = (A[0] + B2[0] + D[0]) / 3, y = (A[1] + B2[1] + D[1]) / 3, z = (A[2] + B2[2] + D[2]) / 3; n.crossVectors(a.set(B2[0] - A[0], B2[1] - A[1], B2[2] - A[2]), b.set(D[0] - A[0], D[1] - A[1], D[2] - A[2])).normalize(); const rd = Math.abs(x - riverX(z));
      C.copy(g1).lerp(g2, noise(x * .28, z * .28)); if (y > .5) C.lerp(rock, sm(.93, .76, n.y)); if (y > 3) C.lerp(rock2, sm(3, 5, y)); if (y > 5.4) C.lerp(snow, sm(5.4, 6.6, y + noise(x, z))); const pd = pathD(x, z) + (hash(x, z) - .5) * .3, w = age === 2 ? .75 : .6; if (pd < w && y < 1) C.lerp(dirt, .85); if (rd < 1.9 && y < .6) C.lerp(sand, sm(1.9, 1.5, rd)); if (rd < 1.05) C.copy(bed); C.multiplyScalar(.95 + hash(x * 3, z * 3) * .1);
      for (const q of [A, B2, D]) { p.push(...q); c.push(C.r, C.g, C.b); } };
    for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { tri(at(i, j), at(i, j + 1), at(i + 1, j)); tri(at(i + 1, j), at(i, j + 1), at(i + 1, j + 1)); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.computeVertexNormals(); if (this.land) { this.land.geometry.dispose(); this.land.geometry = g; } else { this.land = new THREE.Mesh(g, solid); this.land.receiveShadow = true; this.s.add(this.land); }
  }
  _water() {
    const p = [], N = 90; for (let i = 0; i < N; i++) { const a = -34 + i * .73, b = a + .73, xa = riverX(a), xb = riverX(b), w = 1.7; p.push(xa - w, 0, a, xb - w, 0, b, xa + w, 0, a, xa + w, 0, a, xb - w, 0, b, xb + w, 0, b); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.computeVertexNormals();
    this.water = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ color: 0x3f9fc4, transparent: true, opacity: .86 })); this.water.position.y = -.2; this.water.receiveShadow = true; this.foam = new THREE.InstancedMesh(new THREE.BoxGeometry(.07, .02, .8), new THREE.MeshLambertMaterial({ color: 0xe8f6fa, transparent: true, opacity: .75 }), 46); this.foam.frustumCulled = false; this.s.add(this.water, this.foam);
  }
  _trees() {
    const R = rng(11), L = []; for (let n = 0; n < 5200 && L.length < 620; n++) { const x = -42 + R() * 84, z = -30 + R() * 56, e = Math.hypot(x / 21.5, z / (z > 0 ? 16.5 : 14.6)), fw = Math.hypot(x + 13, (z + 8.6) * 1.15); if (Math.abs(x - riverX(z)) < 2 || lotD(x, z) < .5 || pathD(x, z) < 1.1) continue;
      const y = height(x, z); if (y > 5.2) continue; const d = fw < 7.5 ? .95 : e > 1 ? .42 * (noise(x * .2, z * .2) > .42 ? 1 : .15) : .07; if (R() > d || L.some(q => Math.hypot(q.x - x, q.z - z) < (fw < 7.5 ? .95 : 1.25))) continue; L.push({ x, y: y - .06, z, s: .8 + R() * .65, a: R() * 6, p: y > 1.4 || z < -9 ? R() < .85 : R() < .3, v: R(), fw }); }
    this.trees = L; const mk = (g, n) => { const m = new THREE.InstancedMesh(g, tint, n); m.castShadow = true; m.receiveShadow = true; m.frustumCulled = false; this.s.add(m); return m; };
    this.pineI = mk(make(P.pine, 1).geo('solid'), L.filter(t => t.p).length); this.leafI = mk(make(P.leaf, 2).geo('solid'), L.filter(t => !t.p).length); this.stumpI = mk(make(P.stump, 3).geo('solid'), L.length); this.rockI = mk(make(P.rock, 4).geo('solid'), 90);
    let r = 0; for (let n = 0; n < 900 && r < 90; n++) { const x = -40 + R() * 80, z = -28 + R() * 52; if (Math.abs(x - riverX(z)) < 1.6 || lotD(x, z) < .3 || pathD(x, z) < .8) continue; const e = Math.hypot(x / 21.5, z / 15); if (e < .9 && R() > .18) continue; O.position.set(x, height(x, z) - .05, z); O.rotation.set(0, R() * 6, 0); O.scale.setScalar(.4 + R() * (e > 1 ? 1.3 : .5)); O.updateMatrix(); this.rockI.setMatrixAt(r, O.matrix); this.rockI.setColorAt(r++, C.set([0x9a958a, 0x8a857b, 0xaaa395][r % 3])); } this.rockI.count = r;
  }
  // Der Wald lichtet sich rund um die Holzplätze, dort bleiben Stümpfe
  _wood(S) {
    const cut = LOTS.wood.slice(0, S.bld.wood), k = [0, 0, 0], reach = 2.2 + this.age * .9; for (const t of this.trees) { O.position.set(t.x, t.y, t.z); O.rotation.set(0, t.a, 0); const gone = cut.some(c => Math.hypot(c[0] - t.x, c[1] - t.z) < reach); if (gone) { O.scale.setScalar(t.s); O.updateMatrix(); this.stumpI.setMatrixAt(k[2]++, O.matrix); }
      const m = t.p ? this.pineI : this.leafI, i = t.p ? k[0]++ : k[1]++; O.scale.setScalar(gone ? 0 : t.s * (t.p ? 1.15 : 1)); O.updateMatrix(); m.setMatrixAt(i, O.matrix); m.setColorAt(i, t.p ? C.set(PINE[this.age]).offsetHSL(0, 0, (t.v - .5) * .09) : C.set(LEAF[this.age][t.v * 3 | 0]).offsetHSL(0, 0, (t.v * 7 % 1 - .5) * .07)); }
    this.stumpI.count = k[2]; for (const m of [this.pineI, this.leafI, this.stumpI]) { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
  }
  _pools() {
    const inst = (g, n, m, sh) => { const i = new THREE.InstancedMesh(g, m, n); i.frustumCulled = false; i.castShadow = !!sh; i.count = 0; this.s.add(i); return i; };
    this.smokeI = inst(new THREE.IcosahedronGeometry(.22, 0), 90, new THREE.MeshLambertMaterial({ color: 0xf1efea, transparent: true, opacity: .5 })); this.chipI = inst(new THREE.BoxGeometry(.13, .13, .13), 160, new THREE.MeshLambertMaterial(), true); this.chips = [];
    this.flame = new THREE.Group(); for (const [c, s, y] of [[0xff6a1f, 1, 0], [0xffa92e, .68, .06], [0xfff0a0, .36, .1]]) { const m = new THREE.Mesh(new THREE.ConeGeometry(.5 * s, 1.5 * s, 6).translate(0, .75 * s + y, 0), new THREE.MeshBasicMaterial({ color: c })); this.flame.add(m); } this.flame.position.set(PLAZA[0], .1, PLAZA[1]); this.s.add(this.flame);
    this.folk = []; const R = rng(21); for (let i = 0; i < 46; i++) this.folk.push({ x: PLAZA[0] + R() * 4 - 2, z: PLAZA[1] + R() * 4 - 2, tx: PLAZA[0], tz: PLAZA[1], w: R() * 4, v: 1.1 + R() * .7, ph: R() * 6, out: false });
  }

  // ---------- Stand übernehmen ----------
  sync(S, me) {
    this.S = S; this.me = me; if (this.age < 0) this._setAge(S.age, true); else if (S.age !== this.wantAge) { this.wantAge = S.age; this.warp = this.calm ? .9 : 3.8; this.swapped = false; } if (this.warp > 0 && !this.swapped) return; this._objects(S);
    for (const [id, a] of this.players) if (!S.players[id]) { this.s.remove(a.g); this.players.delete(id); }
    for (const [id, p] of Object.entries(S.players)) { let a = this.players.get(id); if (!p.on) { if (a) { this.s.remove(a.g); this.players.delete(id); } continue; } if (!a || a.c !== p.color || a.age !== this.age) { const old = a; if (a) this.s.remove(a.g); const g = new THREE.Mesh(make(P.player, 3, this.age, p.color).geo('solid'), solid); g.castShadow = true; a = { g, c: p.color, age: this.age, x: old?.x ?? PLAZA[0] + 1.6, z: old?.z ?? PLAZA[1] + 2, tx: old?.tx ?? PLAZA[0] + 1.6, tz: old?.tz ?? PLAZA[1] + 2.2, hop: 0 }; this.s.add(g); this.players.set(id, a); } a.name = p.name; }
  }
  _setAge(a) { this.age = this.wantAge = a; NODES.monument = MON[a]; for (const [, o] of this.built) this._drop(o); this.built.clear(); this.spin = []; this.smoke = []; this.crops = []; this._ground(a); this.woodN = -1; if (this.folkI) this.s.remove(this.folkI); this.folkI = new THREE.InstancedMesh(make(P.villager, 5, a).geo('solid'), solid, 46); this.folkI.castShadow = true; this.folkI.frustumCulled = false; this.s.add(this.folkI); }
  _drop(o) { this.s.remove(o.g); o.g.traverse(m => m.geometry?.dispose()); this.spin = this.spin.filter(s => s.o !== o); this.smoke = this.smoke.filter(s => s.o !== o); this.crops = this.crops.filter(s => s.o !== o); }
  _put(key, x, z, fn, seed, args = [], fresh = false, ry = 0) {
    if (this.built.has(key)) return this.built.get(key); const k = make(fn, seed, ...args), o = { g: new THREE.Group(), x, z }, s = k.geo('solid'), gl = k.geo('glow'); if (s) { o.solid = new THREE.Mesh(s, solid); o.solid.castShadow = o.solid.receiveShadow = true; o.g.add(o.solid); } if (gl) { o.glow = new THREE.Mesh(gl, glowM); o.g.add(o.glow); }
    for (const p of k.parts) { const m = new THREE.Mesh(p.g, solid); m.position.set(...p.p); m.castShadow = true; o.g.add(m); this.spin.push({ m, a: p.spin, o }); } for (const p of k.smoke) this.smoke.push({ o, x: x + p[0], y: p[1], z: z + p[2] }); o.g.position.set(x, 0, z); o.g.rotation.y = ry; this.s.add(o.g); this.built.set(key, o); if (fresh) { o.born = this.t; this.anim.push(o); this.burst(x, .2, z, 0xcbb894, 12); } return o;
  }
  _objects(S) {
    const a = this.age, fresh = this.t - (this.ageAt ?? -9) > 1 && this.t > 1; this._put('plaza', ...PLAZA, P.plaza, 1, [a]); this._put('bridge', riverX(.6), .6, P.bridge, 2, [a]); if (!a) for (let i = 0; i < 9; i++) this._put('bush' + i, 8.4 + (i % 3) * 2.9 + hash(i, 2), -1.2 + (i / 3 | 0) * 2.5 + hash(2, i), P.bush, 10 + i);
    for (const b in LOTS) for (let i = 0; i < S.bld[b]; i++) { const fn = B[b + a], k = b + i; if (!fn || this.built.has(k)) continue; const ry = b === 'home' ? (hash(i, 4) - .5) * .5 : 0, o = this._put(k, ...LOTS[b][i], fn, i * 13 + b.length, [], fresh, ry); if (b === 'food' && a) { const m = new THREE.Mesh(make(B['crop' + a], i + 3).geo('solid'), solid); m.receiveShadow = true; o.g.add(m); this.crops.push({ o, m, ph: hash(i, 9) }); } }
    for (const b in LOTS) { let i = S.bld[b]; while (this.built.has(b + i)) { this._drop(this.built.get(b + i)); this.built.delete(b + i++); } }       // neues Tal: Überzähliges abräumen
    // Bauwerke: alte als Ruine, aktuelles wächst mit dem Fortschritt
    if (a > 0) this._put('r0', ...MON[0], M.circle, 1, [true]); if (a > 1) this._put('r1', ...MON[1], M.temple, 1, [true]); const st = [1, 2, 4][a], f = S.mon.done ? 1 : (S.mon.stage + (S.mon.paid ? Math.min(1, S.mon.work / this.workOf(S)) : 0)) / st;
    const mk = [M.circle, M.temple, M.great][a], o = this._put('mon', ...MON[a], mk, 1, a === 2 ? [S.paths[1] || 'trade'] : []), n = o.solid.geometry.attributes.position.count; o.solid.geometry.setDrawRange(0, Math.floor(n * f / 3) * 3); if (o.glow) o.glow.visible = f >= 1; this._put('site', MON[a][0], MON[a][1], k => { for (const [x, z] of [[-2.9, -2.2], [2.9, -2.2], [-2.9, 2.2], [2.9, 2.2]]) { k.cyl(0x7a5233, [x, 0, z], .07, .9, 5); k.box(0xe4572e, [x, .68, z], [.2, .18, .2]); } }, 3).g.visible = !S.mon.done;
    for (const [i, p] of S.paths.slice(0, a).entries()) this._put('deco' + i + p, 0, 0, P.deco, 4, [p, DECO[i]]);
    if (S.paths.includes('war') && a) this._put('fence', 0, 0, P.fence, 5, [Array.from({ length: 40 }, (_, i) => { const w = 2 + i * .06; return [-4.6 + Math.cos(w) * 9.4, .4 + Math.sin(w) * 9]; }).filter(([x, z]) => pathD(x, z) > .9 && lotD(x, z) > -.9)]);
    const ek = S.ev?.k; for (const k of ['mammoth', 'caravan', 'fair']) if (k !== ek && this.built.has('ev' + k)) { this._drop(this.built.get('ev' + k)); this.built.delete('ev' + k); } if (ek && P[ek]) { const e = this._put('ev' + ek, ...EVENT, P[ek], 6, [], true); e.ev = true; }
    if (this.woodN !== S.bld.wood) { this.woodN = S.bld.wood; this._wood(S); }
  }
  workOf(S) { return this.work?.(S) || 1; }

  // ---------- Kurze Ereignisse ----------
  burst(x, y, z, c, n = 8, up = 3.2) { if (this.calm) n = Math.min(n, 3); for (let i = 0; i < n; i++) { if (this.chips.length > 155) this.chips.shift(); const a = this.rand() * 6.28, v = .6 + this.rand() * 1.5; this.chips.push({ x, y, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: up * (.6 + this.rand() * .6), t: .9, c, s: .6 + this.rand() * .9 }); } }
  fx(f) {
    const COL = { food: this.age === 2 ? 0xe3b53e : 0xcf2f48, wood: 0x9a6b41, stone: 0xb9b4a8, know: 0xffd27a, monument: 0xd8cfbc, event: 0xf0c04a, mill: 0xf6eedb, bakery: 0xd99a48, mine: 0xb06a3c, smith: 0xff7a2e }, p = f.node && this.pos(f.node); const a = this.players.get(f.pid);
    if (p && a && f.k !== 'build') { const i = [...this.players.keys()].indexOf(f.pid), r = f.node === 'monument' || f.node === 'event' ? 3.3 : f.node === 'know' ? 2 : 1.8, w = [1.57, .75, 2.4, .2, 2.95, 1.15][i % 6]; a.tx = p[0] + Math.cos(w) * r; a.tz = p[1] + Math.sin(w) * r; a.hop = .3; }
    if (f.k === 'hit' && p) { const [x, z] = a && Math.hypot(a.x - p[0], a.z - p[1]) < 4.5 ? [a.x * .55 + p[0] * .45, a.z * .55 + p[1] * .45] : p; this.burst(x, .7, z, COL[f.node] || 0xffffff, 5); } else if (f.k === 'fire') this.burst(PLAZA[0], .8, PLAZA[1], 0xffa02e, 12, 5); else if (f.k === 'monument' || f.k === 'evWin') { this.shake = .5; for (const c of [0xf0c04a, 0xe4572e, 0x2e86de, 0x17a589]) this.burst(p[0], 2, p[1], c, 14, 7); } else if (f.k === 'fest') for (const c of [0xf0c04a, 0xe4572e, 0x2e86de]) this.burst(PLAZA[0], 1.5, PLAZA[1], c, 12, 7); else if (f.k === 'tech') this.burst(PLAZA[0], 1.5, PLAZA[1], 0xffd27a, 16, 6);
  }

  // ---------- Bild ----------
  update(dt) {
    const S = this.S; if (!S) return; dt = Math.min(dt, .1); this.t += dt; const t = this.t; let sp = 1 / 300;
    if (this.warp > 0) { this.warp -= dt; sp = this.calm ? sp : .85; if (!this.swapped && this.warp < (this.calm ? .5 : 1.9)) { this.swapped = true; this._setAge(this.wantAge); this.ageAt = t; this.sync(S, this.me); } if (this.warp <= 0) { this.day = .36; this.sync(S, this.me); } }
    if (this.day > .78 || this.day < .22) sp *= 1.8; this.day = (this.day + dt * sp) % 1; let i = 1; while (SKY[i][0] < this.day) i++; const A = SKY[i - 1], D = SKY[i], k = (this.day - A[0]) / (D[0] - A[0]); C.set(A[1]).lerp(C2.set(D[1]), k); this.s.background = this.s.fog.color.copy(C); const li = lerp(A[2], D[2], k), night = 1 - sm(.5, 1.6, li); this.sun.intensity = li; this.sun.color.set(A[3]).lerp(C2.set(D[3]), k); this.hemi.intensity = lerp(.62, 1.3, 1 - night); const w = (this.day - .25) / .5 * Math.PI, up = this.day > .22 && this.day < .78, an = up ? Math.min(2.75, Math.max(.4, w)) : 1.1; this.sun.position.set(-Math.cos(an) * 40, 24 + Math.sin(an) * 26, 18); glowM.color.setScalar(lerp(.62, 1.25, night));
    // Feuer, Fest
    const fire = this.age === 0 ? S.fire / 100 : 0; this.flame.visible = fire > .02; const fl = .75 + Math.sin(t * 11) * .08 + Math.sin(t * 17.3) * .06; this.flame.scale.set(.5 + fire * .75, (.35 + fire * .95) * fl, .5 + fire * .75); this.flame.rotation.y = t * 1.3; this.lamp.intensity = this.age === 0 ? (8 + night * 60) * fire * fl : night * 26 + (S.fest > 0 ? 30 : 0);
    if (S.fest > 0 && !this.calm && this.rand() < dt * 9) this.burst(PLAZA[0] + this.rand() * 4 - 2, 2.6, PLAZA[1] + this.rand() * 4 - 2, [0xf0c04a, 0xe4572e, 0x2e86de, 0x17a589][this.rand() * 4 | 0], 2, 2);
    for (const s of this.spin) s.m.rotation.z += dt * s.a[2] * (this.calm ? .2 : .55); for (const c of this.crops) { const g = (t / 26 + c.ph) % 1; c.m.scale.y = Math.max(.12, Math.min(1, g * 1.5)); }
    this.anim = this.anim.filter(o => { const q = (t - o.born) / .55; if (q >= 1) { o.g.scale.setScalar(1); return false; } const e = 1 + 2.2 * Math.pow(q - 1, 3) + 1.2 * Math.pow(q - 1, 2); o.g.scale.set(.6 + .4 * e, Math.max(.02, e), .6 + .4 * e); return true; });
    for (const [key, o] of this.built) if (o.ev) { o.g.rotation.y = Math.sin(t * 1.6) * .12; o.g.position.y = this.calm ? 0 : Math.abs(Math.sin(t * 3)) * .12; }
    // Wasser, Rauch, Splitter
    for (let j = 0; j < 46; j++) { const z = -30 + ((j * 1.37 + t * (1 + (j % 3) * .25)) % 56), x = riverX(z) + (hash(j, 1) - .5) * 1.5; O.position.set(x, -.16, z); O.rotation.set(0, Math.atan2(riverX(z + .4) - riverX(z - .4), .8), 0); O.scale.set(1, 1, .5 + hash(j, 3)); O.updateMatrix(); this.foam.setMatrixAt(j, O.matrix); } this.foam.instanceMatrix.needsUpdate = true;
    let n = 0; O.rotation.set(0, 0, 0); for (const [j, s] of this.smoke.entries()) for (let q = 0; q < 3 && n < 90; q++) { const a = (t * .28 + q / 3 + j * .17) % 1; O.position.set(s.x + a * .9, s.y + a * 1.9, s.z - a * .2); O.scale.setScalar((.45 + a * 1.5) * Math.min(1, (1 - a) * 3)); O.updateMatrix(); this.smokeI.setMatrixAt(n++, O.matrix); } this.smokeI.count = n; this.smokeI.instanceMatrix.needsUpdate = true;
    this.chips = this.chips.filter(c => (c.t -= dt) > 0); this.chips.forEach((c, j) => { c.vy -= 11 * dt; c.x += c.vx * dt; c.z += c.vz * dt; c.y += c.vy * dt; if (c.y < .08) { c.y = .08; c.vy *= -.35; c.vx *= .6; c.vz *= .6; } O.position.set(c.x, c.y, c.z); O.rotation.set(c.t * 9, c.t * 7, 0); O.scale.setScalar(c.s * Math.min(1, c.t * 3)); O.updateMatrix(); this.chipI.setMatrixAt(j, O.matrix); this.chipI.setColorAt(j, C.set(c.c)); }); this.chipI.count = this.chips.length; this.chipI.instanceMatrix.needsUpdate = true; if (this.chipI.instanceColor) this.chipI.instanceColor.needsUpdate = true;
    this._folk(dt, S); for (const a of this.players.values()) { const dx = a.tx - a.x, dz = a.tz - a.z, d = Math.hypot(dx, dz); if (d > .08) { const v = Math.min(d, dt * (6 + d * 1.5)); a.x += dx / d * v; a.z += dz / d * v; a.g.rotation.y = Math.atan2(dx, dz); } a.hop = Math.max(0, a.hop - dt); a.g.position.set(a.x, Math.max(0, this.gy(a.x, a.z)) + (d > .08 ? Math.abs(Math.sin(t * 13)) * .16 : Math.sin(a.hop / .3 * Math.PI) * .35), a.z); a.g.scale.setScalar(1.25); }
    if (this.shake > 0) { this.shake -= dt; if (!this.calm) { const q = this.shake * .25; this.cam.position.x += (this.rand() - .5) * q; this.cam.position.y += (this.rand() - .5) * q; } if (this.shake <= 0) this._camera(); }
    this.frame = (this.frame || 0) + 1; this.r.shadowMap.autoUpdate = false; if (this.frame % 2 === 1) this.r.shadowMap.needsUpdate = true; this.r.render(this.s, this.cam);
  }
  gy(x, z) { return Math.abs(z - .6) < 1 && Math.abs(x - riverX(.6)) < 2.1 ? .3 : height(x, z); }
  _folk(dt, S) {
    const n = Math.min(46, S.pop), spots = []; if (this.age) for (const j of ['food', 'wood', 'stone', 'know', 'mill', 'bakery', 'mine', 'smith']) for (let i = 0; i < Math.min(12, S.jobs[j]); i++) spots.push(LOTS[j][i % Math.max(1, S.bld[j])]); else spots.push(NODES.food, [-10.8, -6.6], [-14.6, 2], PLAZA, PLAZA); const homes = Math.max(1, S.bld.home);
    for (let i = 0; i < n; i++) { const f = this.folk[i]; let dx = f.tx - f.x, dz = f.tz - f.z, d = Math.hypot(dx, dz), y = 0;
      if (d < .15) { if ((f.w -= dt) <= 0) { f.out = !f.out; const r = () => (this.rand() - .5) * 2; const p = S.fest > 0 ? PLAZA : f.out ? spots[i % Math.max(1, spots.length)] || PLAZA : this.rand() < .5 ? PLAZA : LOTS.home[i % homes]; const o = p === PLAZA ? 2 : 1.25, a = this.rand() * 6.28; f.via = (p[0] > 6) !== (f.x > 6) ? [[f.x > 6 ? 8 : 3.4, .6], [f.x > 6 ? 3.4 : 8, .6]] : []; f.go = [p[0] + Math.cos(a) * o + r() * .3, p[1] + Math.sin(a) * o + r() * .3]; const q = f.via.shift() || f.go; f.tx = q[0]; f.tz = q[1]; f.w = f.via.length || q !== f.go ? 0 : 2 + this.rand() * 6; f.leg = q !== f.go; }
        else if (f.leg) f.w = 0; else y = Math.abs(Math.sin(t2(this.t, f))) * (S.fest > 0 ? .32 : .08); if (f.leg && d < .15) { const q = f.via.shift() || f.go; f.tx = q[0]; f.tz = q[1]; f.leg = q !== f.go; f.w = f.leg ? 0 : 2 + this.rand() * 6; } }
      else { const v = Math.min(d, dt * f.v * (S.fest > 0 ? 2 : 1.25)); f.x += dx / d * v; f.z += dz / d * v; f.a = Math.atan2(dx, dz); y = Math.abs(Math.sin(this.t * 8 + f.ph)) * .07; }
      O.position.set(f.x, Math.max(-.02, this.gy(f.x, f.z)) + y, f.z); O.rotation.set(0, f.a || 0, 0); O.scale.setScalar(1.25); O.updateMatrix(); this.folkI.setMatrixAt(i, O.matrix); } this.folkI.count = n; this.folkI.instanceMatrix.needsUpdate = true;
  }
}
const t2 = (t, f) => t * (4 + f.v) + f.ph;
