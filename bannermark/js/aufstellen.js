// Aufstellen mit gehaltener Maustaste: aus dem Strich von A nach B werden Befehl und Vorschau, dazu die Bodenmarken. Gerechnet wird nur mit World.layout und World._draw,
// also mit denselben Plätzen, die der Befehl danach vergibt. Nur Bild und Eingabe, ändert nichts an der Partie.
import * as THREE from 'three';
import { C, UNITS, COLORS } from './data.js'; import { arm } from './arms.js';
export const MIN = 1.4, TIEF = 25;      // kürzester Zug in Metern (darunter bleibt es ein Klick) · höchstens so viele Mann hintereinander
// ---------- Strich → Aufstellung ----------
// Maße der Aufstellung je Reihenbreite: [Breite, vorderste Stelle, Mitte seitlich, längste Reihe]. Gilt für die Auswahl S in der Form form, memo merkt sie für die Dauer des Zugs
function masse(W, S, form, memo) {
  const key = form + ':' + S.length + ':' + S.reduce((a, u) => (a * 31 + u.id) | 0, 7); if (memo.key === key) return memo;
  const air = S.filter(u => u.air), land = S.filter(u => !u.air && !W.ship(u)), sea = S.filter(u => !u.air && W.ship(u)), L = land.length ? land : sea.length ? sea : air, f = W._form(L, form), M = W.N * C / 2;
  const at = w => { const P = L === air ? W.layout(L, M, M, 0, { dx: 0, dy: -1, w }).map(q => [q[0], q[1] - M, q[2] - M, 0, 0, Math.round(q[2])]) : W._draw(L, f, w, 0, 0, 0, -1); let a = 1e9, z = -1e9, v = 1e9; const n = {}; let k = 0; for (const q of P) { a = Math.min(a, q[1]); z = Math.max(z, q[1]); v = Math.min(v, q[2]); k = Math.max(k, n[q[5]] = (n[q[5]] || 0) + 1); } return [z - a, -v, (a + z) / 2, k]; };
  memo.key = key; memo.T = [at(0)]; if (L.length > 1) for (let w = 1; w <= 60; w++) { memo.T.push(at(w)); if (w > L.length + 2) break; } const B = memo.T.slice(1).map(q => q[0]); memo.fest = !B.length || Math.max(...B) - Math.min(...B) < .5;      // Ring, Keil, Schildring: Breite liegt fest
  memo.w0 = Math.min(B.length, Math.max(2, Math.ceil(L.length / TIEF))); memo.n = L.length; return memo;
}
// Was ergibt der Strich A → B? null = zu kurz. Quer zum Strich schauen sie nach vorn (von links nach rechts gezogen: vom Betrachter weg). Ein Einzelner steht bei A und schaut zu B
export function zug(W, S, form, A, B, memo = {}) {
  const dx = B[0] - A[0], dy = B[1] - A[1], d = Math.hypot(dx, dy); if (!S.length || d < MIN) return null; const solo = S.length === 1, D = solo ? [dx / d, dy / d] : [dy / d, -dx / d], K = masse(W, S, form, memo), m = solo ? A : [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2];
  let w = 0; if (!solo && !K.fest && d >= Math.max(3, K.T[K.w0][0] * .9)) { let b = 1e9; for (let i = K.w0; i < K.T.length; i++) { const q = Math.abs(K.T[i][0] - d); if (q < b - .01) { b = q; w = i; } } }      // kurzer Zug: nur die Richtung, Breite wie gewohnt
  const [len, vorn, mid, row] = K.T[w], M = W.N * C, cl = v => Math.max(0, Math.min(M, v)), at = solo ? A.map(cl) : [cl(m[0] - D[0] * vorn + D[1] * mid), cl(m[1] - D[1] * vorn - D[0] * mid)], o = { dx: D[0], dy: D[1], w, nah: 1 };
  return { P: W.layout(S, at[0], at[1], form, o), at, o, D, m, len, row: K.fest ? 0 : row, solo };
}
// ---------- Bodenmarken ----------
const flat = o => new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, toneMapped: false, fog: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -6, side: THREE.DoubleSide, ...o });
const ring = (n, r, a0 = 0) => Array.from({ length: n }, (_, i) => { const a = a0 + i / n * Math.PI * 2; return [Math.sin(a) * r, Math.cos(a) * r]; });
// Umrisse, Spitze nach vorn (+y): Nahkämpfer Scheibe mit Nase, Schützen Pfeilspitze, Reiter Raute, Geräte Rahmen, Schiffe Rumpf, alle übrigen Kreuz. x = gesperrter Platz
const SHAPE = {
  foot: [[0, .46], ...ring(14, .29).filter(q => q[1] < .24 && q[0] > 0), ...ring(14, .29).filter(q => q[1] < .24 && q[0] <= 0)], shot: [[0, .48], [.34, -.3], [0, -.12], [-.34, -.3]], horse: [[0, .8], [.34, .05], [.2, -.6], [-.2, -.6], [-.34, .05]],
  siege: [[0, 1.05], [.3, .75], [.72, .75], [.72, -.8], [-.72, -.8], [-.72, .75], [-.3, .75]], ship: [[0, 1], [.28, .5], [.3, -.7], [.18, -.9], [-.18, -.9], [-.3, -.7], [-.28, .5]], rest: [[-.11, .36], [.11, .36], [.11, .11], [.36, .11], [.36, -.11], [.11, -.11], [.11, -.36], [-.11, -.36], [-.11, -.11], [-.36, -.11], [-.36, .11], [-.11, .11]],
  x: [[0, .12], [.26, .38], [.38, .26], [.12, 0], [.38, -.26], [.26, -.38], [0, -.12], [-.26, -.38], [-.38, -.26], [-.12, 0], [-.38, .26], [-.26, .38]],
}, HOLE = { siege: [[-.42, -.5], [.42, -.5], [.42, .45], [-.42, .45]] };
const kindOf = t => { const a = arm(t); return a === 'bow' || a === 'gun' ? 'shot' : a || 'rest'; };
// Helle Form auf dunklem Rand in einem Netz; die Farbe kommt je Marke dazu
function geo(k) {
  const pts = SHAPE[k].map(q => new THREE.Vector2(...q)), edge = .075, g = [], n = pts.length, out = pts.map((p, i) => { const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n], u = p.clone().sub(a).normalize(), v = b.clone().sub(p).normalize(), s = THREE.ShapeUtils.isClockWise(pts) ? 1 : -1, N = new THREE.Vector2(-(u.y + v.y), u.x + v.x).normalize(); return p.clone().addScaledVector(N, s * Math.min(edge * 1.8, edge / Math.max(.5, Math.abs(N.x * -u.y + N.y * u.x)))); });
  const mk = (P, c, a, hole, y) => { const s = new THREE.Shape(P); if (hole) s.holes.push(new THREE.Path(hole.map(q => new THREE.Vector2(...q)))); const q = new THREE.ShapeGeometry(s).rotateX(Math.PI / 2).translate(0, y, 0), m = q.attributes.position.count, col = new Float32Array(m * 4); for (let i = 0; i < m; i++) col.set([c, c, c, a], i * 4); g.push([q.attributes.position.array, col, q.index.array]); }; mk(out, .03, .6, HOLE[k]?.map(([x, y]) => [x * .84, y * .84]), 0); mk(pts, 1, .96, HOLE[k], .004);
  const P = [], K = [], I = []; for (const [p, c, i] of g) { const b = P.length / 3; P.push(...p); K.push(...c); for (const v of i) I.push(v + b); } const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); o.setAttribute('color', new THREE.Float32BufferAttribute(K, 4)); o.setIndex(I); return o;
}
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), N = new THREE.Vector3(), V = new THREE.Vector3(), S3 = new THREE.Vector3(), K = new THREE.Color(), AMBER = new THREE.Color(0xffb02e), RED = new THREE.Color(0xff4a30), SEG = 40;
export class Marken {
  constructor(view) { this.v = view; this.g = new THREE.Group(); this.g.visible = false; this.I = {}; this.mat = flat({ vertexColors: true }); this.mat2 = flat({ vertexColors: true, depthFunc: THREE.GreaterDepth, polygonOffset: false });      /* mat2: verdeckte Marken (Bäume, Häuser, Kuppen) scheinen schwach durch */ this.P = null;
    const b = new THREE.BufferGeometry(), ix = []; for (let i = 0; i < SEG; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); b.setAttribute('position', new THREE.BufferAttribute(new Float32Array((SEG + 1) * 6), 3)); b.setIndex(ix); this.line = new THREE.Mesh(b, flat({ color: 0xffd97a, opacity: .85 })); this.line.frustumCulled = false; this.line.renderOrder = 3; this.g.add(this.line); }
  inst(k, n) { let m = this.I[k]; if (m && m.instanceMatrix.count >= n) return m; const g = m?.geometry || geo(k); if (m) { m.removeFromParent(); m.b.removeFromParent(); m.dispose(); } m = this.I[k] = new THREE.InstancedMesh(g, this.mat, Math.max(64, Math.ceil(n * 1.5))); m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(m.instanceMatrix.count * 3), 3); m.frustumCulled = false; m.renderOrder = 3; m.raycast = () => {}; const b = m.b = new THREE.InstancedMesh(g, this.mat2, 1); b.instanceMatrix = m.instanceMatrix; b.instanceColor = m.instanceColor; b.frustumCulled = false; b.renderOrder = 2.9; b.raycast = () => {}; this.g.add(m, b); return m; }
  // P = Plätze aus World.layout, L = laufender Zug (Strich und Länge), al = Deckkraft
  show(P, L, al = 1, war = 0) {
    const v = this.v; if (this.g.parent !== v.scene) v.scene.add(this.g); this.g.visible = true; this.mat.opacity = al; this.mat2.opacity = al * .38; this.line.visible = !!L && !L.solo; if (this.P === P) { this.line.material.color.setHex(war ? 0xff7a3c : 0xffd97a); return; } this.P = P; const ter = v.ter, n = {}, J = {}, kinds = P.map(q => kindOf(q[0].t)); let bad = 0; P.forEach((q, i) => { n[kinds[i]] = (n[kinds[i]] || 0) + 1; if (q[8]) bad++; }); if (bad) n.x = bad;
    for (const k in this.I) this.I[k].count = this.I[k].b.count = 0; for (const k in n) { const m = this.inst(k, n[k]); m.count = m.b.count = n[k]; J[k] = 0; } const c = P[0] && v.W.P[P[0][0].p]?.color, own = new THREE.Color(COLORS[c] || '#ffffff'); { const h = {}; own.getHSL(h); own.setHSL(h.h, h.s, Math.max(.56, h.l)); }
    const set = (k, x, y, fx, fy, s, col) => { const m = this.I[k], i = J[k]++, e = .3, h = Math.max(ter.gy(x, y), ter.top(x, y, -.25)); N.set(ter.gy(x - e, y) - ter.gy(x + e, y), 2 * e, ter.gy(x, y - e) - ter.gy(x, y + e)); if (Math.abs(N.x) > e || Math.abs(N.z) > e) N.set(0, 1, 0); N.normalize(); Q.setFromUnitVectors(UP, N).multiply(Q2.setFromAxisAngle(UP, Math.atan2(fx, fy))); M4.compose(V.set(x, h + .07, y), Q, S3.set(s, s, s)); m.setMatrixAt(i, M4); m.setColorAt(i, col); };
    P.forEach((q, i) => { const k = kinds[i], u = UNITS[q[0].t], s = k === 'ship' ? (u.hull || 1) * 1.1 : k === 'siege' ? Math.max(.7, u.r / .62 * .8) : k === 'horse' ? Math.max(.85, u.r / .42 * .8) : 1; set(k, q[1], q[2], q[3] ?? L?.D[0] ?? 0, q[4] ?? L?.D[1] ?? 1, s, q[8] ? AMBER : own); if (q[8]) set('x', q[8][0], q[8][1], 0, 1, .8, RED); });
    for (const k in this.I) this.I[k].visible = this.I[k].b.visible = this.I[k].count > 0; for (const k in n) { this.I[k].instanceMatrix.needsUpdate = true; this.I[k].instanceColor.needsUpdate = true; } this.line.material.color.setHex(war ? 0xff7a3c : 0xffd97a);
    if (L && !L.solo) { const a = this.line.geometry.attributes.position, [dx, dy] = L.D, W = Math.max(1, L.len + .7), M = v.W.N * C - .1, cl = q => Math.max(.1, Math.min(M, q)); for (let i = 0; i <= SEG; i++) { const s = (i / SEG - .5) * W; for (const j of [0, 1]) { const f = .72 + j * .13, x = cl(L.m[0] - dy * s + dx * f), y = cl(L.m[1] + dx * s + dy * f); a.setXYZ(i * 2 + j, x, Math.max(ter.gy(x, y), ter.top(x, y, -.25)) + .09, y); } } a.needsUpdate = true; }
  }
  hide() { if (!this.g.visible) return; this.g.visible = false; this.P = null; }
}
