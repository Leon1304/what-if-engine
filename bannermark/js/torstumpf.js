// Steintore bringen beidseits ein kurzes, dünnes Mauerstück mit (|x| 1,65 bis 2,25). Neben der dicken Mauer stünde es als Absatz auf dem Wehrgang: Es wird beim Laden abgeschnitten, dafür läuft die Mauer bis an den Torturm (walls.js wide).
import * as THREE from 'three';
export const EDGE = 1.64, LEAD = .8; const HALF = .38, TOP = 1.2, isGate = /^(hi_)?(n\d+_)?gates$/;
function cut(g) {
  const p = g.attributes.position.array, c = g.attributes.color.array, I = g.index.array, P = [], K = [], ix = []; let hit = 0; const at = new Map(), old = i => { let k = at.get(i); if (k == null) { at.set(i, k = P.length / 3); P.push(p[i * 3], p[i * 3 + 1], p[i * 3 + 2]); K.push(c[i * 4], c[i * 4 + 1], c[i * 4 + 2], c[i * 4 + 3]); } return k; };
  for (let i = 0; i < I.length; i += 3) {
    const T = [I[i], I[i + 1], I[i + 2]], s = p[T[0] * 3] < 0 ? -1 : 1, x = T.map(k => p[k * 3] * s); if (Math.max(...x) <= EDGE + .002 || T.some(k => Math.abs(p[k * 3 + 2]) > HALF || p[k * 3 + 1] > TOP)) { ix.push(...T.map(old)); continue; } hit++; if (Math.min(...x) >= EDGE - .002) continue;
    const Q = []; for (let k = 0; k < 3; k++) { const a = T[k], b = T[(k + 1) % 3], u = x[k], v = x[(k + 1) % 3]; if (u <= EDGE) Q.push(old(a)); if ((u <= EDGE) !== (v <= EDGE)) { const t = (EDGE - u) / (v - u); Q.push(P.length / 3); for (let q = 0; q < 3; q++) P.push(p[a * 3 + q] + (p[b * 3 + q] - p[a * 3 + q]) * t); K.push(c[a * 4], c[a * 4 + 1], c[a * 4 + 2], c[a * 4 + 3]); } } for (let k = 1; k < Q.length - 1; k++) ix.push(Q[0], Q[k], Q[k + 1]);
  }
  if (!hit) return g; const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3)); o.setAttribute('color', new THREE.BufferAttribute(new Uint8Array(K), 4, true)); o.setIndex(new THREE.BufferAttribute(P.length / 3 > 65535 ? new Uint32Array(ix) : new Uint16Array(ix), 1)); o.computeBoundingSphere(); o.computeBoundingBox(); g.dispose(); return o;
}
export function trim(e) { if (isGate.test(e.name)) for (const m of ['v', 't', 'g']) if (e[m]) { const g = cut(e[m]); if (g.index.count) e[m] = g; else delete e[m]; } }
