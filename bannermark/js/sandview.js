// Bäume und Vorkommen, die erst während der Partie gesetzt wurden (Sandbox): terrain.js baut Wald und Adern einmal am Anfang, alles Spätere zeichnet diese Schicht je Bild. Nur Bild.
import * as THREE from 'three';
import { C } from './data.js'; import { LIB } from './assets.js'; import { hash, fbm } from './num.js'; import { WOODS } from './flora.js';
const O = new THREE.Object3D();
// Form, Drehung und Farbton einer Zelle wie in Terrain._nature, damit gesetzte Bäume nicht auffallen
export function sprout(ter, r, c) {
  const N = ter.N, seed = ter.seed, x = c % N, y = (c / N) | 0, a = hash(x, y, seed + 1), b = hash(x, y, seed + 2), d = hash(x, y, seed + 3), e = hash(x, y, seed + 4), X = (x + .5) * C, Z = (y + .5) * C, tint = new THREE.Color(.78 + a * .42, .82 + b * .34, .72 + a * .32);
  if (r === 1) { const T = WOODS[ter.look], sum = T.reduce((s, q) => s + q[1], 0); let q = Math.min(.999, Math.max(0, fbm(x / 10, y / 10, seed + 40, 2) * 1.7 - .35 + (a - .5) * .4)) * sum, n = T[0][0]; for (const [m, w] of T) { n = m; if ((q -= w) < 0) break; } return { name: 'f_' + n, x: X + (a - .5) * .7, z: Z + (b - .5) * .7, s: .74 + d * .5, rot: e * 6.28, tint, tree: 1 }; }
  if (r === 2 || r === 3) return { name: (r === 2 ? 'f_gold' : 'f_stone') + Math.floor(a * 3), x: X, z: Z, s: .98 + b * .16, rot: d * 6.28, tint: null, lift: .04 }; if (r === 4) return { name: 'f_berry', x: X, z: Z, s: .95 + b * .25, rot: d * 6.28, tint };
  return null;      // Wild und Fische zeichnen view.js und nature.js selbst
}
export class Plants {
  constructor(v) { this.v = v; this.at = new Map(); this.sync(); }
  // Alle Zellen abgleichen: Was das Gelände noch zeigt, obwohl es weg ist, verschwindet; was neu ist, kommt dazu
  sync() {
    const v = this.v, W = v.W, T = v.ter; for (let c = 0; c < W.res.length; c++) { const r = W.res[c], fix = T.at.get(c)?.find(e => e.res), own = this.at.get(c); if (own && own.r !== r) this.at.delete(c); if (r > 0 && r < 5) { if (fix && this.kind(fix.name) !== r) T.gone(c); if (!T.at.get(c)?.some(e => e.res) && !this.at.has(c)) { const q = sprout(T, r, c); if (q && LIB[q.name]) this.at.set(c, { ...q, r, m: null }); } } else if (fix) T.gone(c); }
  }
  kind(n) { return /^f_gold/.test(n) ? 2 : /^f_stone/.test(n) ? 3 : /^f_berry/.test(n) ? 4 : 1; }
  // Gefällt oder leer: dieselben Angaben wie Terrain.gone, damit der Baum umfallen kann
  gone(c) { const q = this.at.get(c); if (!q) return null; this.at.delete(c); return { name: q.name, tree: !!q.tree, q: [q.x, q.z, q.s, q.rot, c, q.tint, 0, 0, 0], y: this.v.ter.h(q.x, q.z) }; }
  matrix(q, k = 1) { O.position.set(q.x, this.v.ter.h(q.x, q.z) - .03 + (q.lift || 0), q.z); O.rotation.set(0, q.rot, 0); O.scale.setScalar(q.s * k); O.updateMatrix(); return O.matrix; }
  frame(on) { const v = this.v; for (const [c, q] of this.at) { if (!on(q.x, q.z)) continue; const k = q.tree ? 1 : .42 + .58 * (v.stage.get(c) ?? 1); if (!q.m || q.k !== k) { q.m = this.matrix(q, k).clone(); q.k = k; } v._tree(q.name, q.m, q.tint); } }
}
