// Fischschwärme auf dem Wasser: Über jedem Fischgrund (Rohstoff 6) kreist das Modell fish aus common.glb langsam und wird wie die übrigen Vorkommen in fünf Stufen kleiner. Nur Bild: liest W und die Ansicht, ändert nichts.
import * as THREE from 'three';
import { C } from './data.js'; import { LIB } from './assets.js'; import { WATER } from './terrain.js'; import { hash } from './num.js';
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), P = new THREE.Vector3(), S = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0), WHITE = new THREE.Color(1, 1, 1);
export function schwarm(v, on) {
  const W = v.W, N = W.N, t = v.fx.t, o = v.fischgrund ||= { t: -9, L: [] }; if (!LIB.fish?.neu) return;
  if (t - o.t > 1 || t < o.t) { o.t = t; o.L.length = 0; for (let c = 0; c < N * N; c++) if (W.res[c] === 6 && W.amt[c] > 0) o.L.push(c); }
  const eis = W.jz?.st && W.fzL ? new Set(W.fzL) : null;
  for (const c of o.L) {
    const x = (c % N + .5) * C, z = ((c / N | 0) + .5) * C; if (W.res[c] !== 6 || !on(x, z) || !v.knows(x, z) || eis?.has(c)) continue;
    const h = hash(c), k = .5 + .5 * Math.ceil(W.amt[c] / (W.amt0?.[c] || W.amt[c] || 1) * 5) / 5, s = k * (1.12 + h * .1);
    P.set(x, WATER + .05 + Math.sin(t * 1.6 + h * 40) * .012, z); v.put('fish', M.compose(P, Q.setFromAxisAngle(Y, h * 6.283 - t * (.28 + h * .1)), S.set(s, s, s)), WHITE, 0, 0, c);
  }
}
