// Kleiner Low-Poly-Baukasten: sammelt gefärbte Grundkörper und fügt sie zu einer Geometrie je Ebene zusammen (solid, glow).
// Reihenfolge = Baureihenfolge: über setDrawRange wächst ein Bauwerk Stück für Stück (scene.js, Baustelle).
import * as THREE from 'three';
export const rng = s => () => { s |= 0; s = s + 0x6d2b79f5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const T = {}, tpl = (k, f) => (T[k] ||= (() => { let g = f(); g.deleteAttribute('uv'); return g.index ? g.toNonIndexed() : g; })());
const prism = () => { const g = new THREE.BufferGeometry(), a = [-.5, 0], b = [.5, 0], c = [0, 1], p = [], q = (u, w) => p.push(...u, -.5, ...w, .5, ...w, -.5, ...u, -.5, ...u, .5, ...w, .5);
  p.push(...a, .5, ...b, .5, ...c, .5, ...b, -.5, ...a, -.5, ...c, -.5); q(b, c); q(c, a); q(a, b); const P = new Float32Array(p); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.computeVertexNormals();
  // Ausrichtung sichern: Normalen müssen nach außen zeigen
  const N = g.attributes.normal.array; for (let i = 0; i < P.length; i += 9) { const cx = (P[i] + P[i + 3] + P[i + 6]) / 3, cy = (P[i + 1] + P[i + 4] + P[i + 7]) / 3 - .35, cz = (P[i + 2] + P[i + 5] + P[i + 8]) / 3; if (N[i] * cx + N[i + 1] * cy + N[i + 2] * cz < 0) for (let k = 0; k < 3; k++) { const t = P[i + 3 + k]; P[i + 3 + k] = P[i + 6 + k]; P[i + 6 + k] = t; } }
  g.computeVertexNormals(); return g; };
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), V = new THREE.Vector3(), S = new THREE.Vector3(), C = new THREE.Color(), N3 = new THREE.Matrix3();
export class Kit {
  constructor(seed = 1) { this.r = rng(seed * 7919 + 13); this.L = {}; this.st = [new THREE.Matrix4()]; this.jit = .07; this.ao = true; this.smoke = []; this.parts = []; }
  R(a = 0, b = 1) { return a + (b - a) * this.r(); }
  pick(a) { return a[Math.floor(this.r() * a.length)]; }
  at(p, ry, fn, s = 1) { this.st.push(this.st.at(-1).clone().multiply(new THREE.Matrix4().compose(new THREE.Vector3(...p), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)), new THREE.Vector3(s, s, s)))); fn(); this.st.pop(); return this; }
  _(g, c, p, s, r, layer = 'solid') {
    M.compose(V.set(...p), Q.setFromEuler(E.set(...(r || [0, 0, 0]))), S.set(...s)).premultiply(this.st.at(-1)); N3.getNormalMatrix(M);
    const P = g.attributes.position, N = g.attributes.normal, o = this.L[layer] ||= { p: [], n: [], c: [] }; C.set(c);
    for (let i = 0; i < P.count; i++) {
      if (i % 3 === 0) this.k = 1 + (this.r() - .5) * 2 * this.jit;
      V.fromBufferAttribute(P, i).applyMatrix4(M); o.p.push(V.x, V.y, V.z); const a = this.ao && layer === 'solid' ? .74 + .26 * Math.min(1, Math.max(0, V.y / .55)) : 1; o.c.push(C.r * this.k * a, C.g * this.k * a, C.b * this.k * a);
      V.fromBufferAttribute(N, i).applyMatrix3(N3).normalize(); o.n.push(V.x, V.y, V.z);
    } return this;
  }
  box(c, p, s, r, l) { return this._(tpl('b', () => new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0)), c, p, s, r, l); }
  cyl(c, p, r, h, n = 7, top = 1, rot, l) { return this._(tpl('c' + n + '_' + top, () => new THREE.CylinderGeometry(top, 1, 1, n).translate(0, .5, 0)), c, p, [r, h, r], rot, l); }
  cone(c, p, r, h, n = 7, rot) { return this._(tpl('k' + n, () => new THREE.ConeGeometry(1, 1, n).translate(0, .5, 0)), c, p, [r, h, r], rot); }
  ball(c, p, s, l, d = 0) { return this._(tpl('i' + d, () => new THREE.IcosahedronGeometry(1, d)), c, p, Array.isArray(s) ? s : [s, s, s], [this.R(0, 3), this.R(0, 3), 0], l); }
  roof(c, p, w, h, d, ry = 0) { return this._(tpl('p', prism), c, p, [w, h, d], [0, ry, 0]); }
  glow(c, p, s, r) { return this.box(c, p, s, r, 'glow'); }
  part(p, spin, fn) { const k = new Kit(this.R(1, 999)); k.ao = false; fn(k); this.parts.push({ p, spin, g: k.geo('solid') }); return this; }
  geo(l) { const o = this.L[l]; if (!o) return null; const g = new THREE.BufferGeometry(); for (const [n, a] of [['position', o.p], ['normal', o.n], ['color', o.c]]) g.setAttribute(n, new THREE.Float32BufferAttribute(a, 3)); g.computeBoundingSphere(); return g; }
}
