// Lebendige Küsten, nur Bild: Möwen kreisen über Meeresküsten. Wo Meer ist, weiß terrain.js (seaC); über Flüssen und Seen im Land fliegt keine.
// Brandung, Schaum und Gischt rechnen die Shader in terrain.js (Wasser) und assets.js (Strand). Alles ist eine reine Funktion der Zeit.
import * as THREE from 'three';
import { C } from './data.js'; import { LIB } from './assets.js'; import { hash } from './num.js'; import { J } from './figs.js'; import { WATER } from './terrain.js';
const M = new THREE.Matrix4(), V = new THREE.Vector3(), Q = new THREE.Quaternion(), E = new THREE.Euler(), S = new THREE.Vector3(), WHITE = new THREE.Color(1, 1, 1);
// Kleines Netz aus Dreiecken [a, b, c, Farbe]; jede Fläche zweiseitig, Farben wie aus Blender (Alpha 0 = ohne Fotodetail)
export function tris(T) {
  const n = T.length * 6, pos = new Float32Array(n * 3), col = new Uint8Array(n * 4), ix = new Uint16Array(n); let k = 0;
  for (const [a, b, c, h] of T) for (const v of [a, b, c, a, c, b]) { pos.set(v, k * 3); col[k * 4] = (h >> 16) & 255; col[k * 4 + 1] = (h >> 8) & 255; col[k * 4 + 2] = h & 255; ix[k] = k; k++; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 4, true)); g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeBoundingBox(); g.computeBoundingSphere(); return g;
}
// Möwe: weißer Leib, hellgraue Flügel mit schwarzen Spitzen, gelber Schnabel. Flügel als Teile wingL/wingR (J[0] hebt beide)
function gull() {
  if (LIB.a_gull) return; const W = 0xf4f3ee, G = 0xd8dade, D = 0x9ea4ac, K = 0x26262b, Y = 0xe8b43a, n = [0, .012, .1], t = [0, .014, -.075], u = [0, .032, .012], r = [.028, .008, 0], b = [0, -.02, 0], l = [-.028, .008, 0];
  const body = tris([[n, r, u, W], [n, u, l, W], [n, l, b, G], [n, b, r, G], [t, u, r, W], [t, l, u, W], [t, b, l, G], [t, r, b, G], [[0, .02, .085], [.012, .012, .09], [-.012, .012, .09], W], [[0, .012, .1], [.007, .009, .1], [0, .006, .128], Y], [[0, .012, .1], [-.007, .009, .1], [0, .006, .128], Y], [[0, .013, -.06], [.032, .01, -.115], [-.032, .01, -.115], W], [[.032, .01, -.115], [-.032, .01, -.115], [0, .011, -.13], D]]);
  const wing = s => tris([[[0, 0, .036], [0, 0, -.026], [s * .13, .012, -.032], G], [[0, 0, .036], [s * .13, .012, -.032], [s * .13, .012, .03], G], [[s * .13, .012, .03], [s * .13, .012, -.032], [s * .21, .003, -.042], D], [[s * .13, .012, .03], [s * .21, .003, -.042], [s * .21, .003, .012], G], [[s * .21, .003, .012], [s * .21, .003, -.042], [s * .285, -.008, -.05], K]]);
  const top = .05; LIB.a_gull = { name: 'a_gull', v: body, parts: [{ name: 'wingL', p: [.022, .014, 0], v: wing(1) }, { name: 'wingR', p: [-.022, .014, 0], v: wing(-1) }], smoke: [], fire: [], top };
}
// Ankerpunkte an der Meeresküste: je Feld von 9 × 9 Zellen die Landzelle am Meer, die der Feldmitte am nächsten liegt
function anchors(T) {
  const W = T.W, N = W.N, S = T.seaC, B = 9, L = []; for (let by = 0; by < N; by += B) for (let bx = 0; bx < N; bx += B) { let best = -1, bd = 1e9; for (let y = by; y < Math.min(N, by + B); y++) for (let x = bx; x < Math.min(N, bx + B); x++) { const c = y * N + x; if (W.ter[c] === 1 || S[c]) continue; let sea = 0; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const a = x + i, e = y + j; if (a >= 0 && e >= 0 && a < N && e < N && S[e * N + a]) sea++; } if (!sea) continue; const d = (x - bx - B / 2) ** 2 + (y - by - B / 2) ** 2; if (d < bd) { bd = d; best = c; } } if (best >= 0) L.push({ i: L.length, x: (best % N + .5) * C, z: (((best / N) | 0) + .5) * C }); }
  return L;
}
// Je Bild: die nächsten Küstenstücke im Blick bekommen zwei oder drei kreisende Möwen. Gleiten mit leicht angehobenen Flügeln, ab und zu ein paar Schläge
export function gulls(v, on) {
  const T = v.ter; if (!T?.seaC || v.zoom > 90) return; gull(); const A = T._gullA ||= anchors(T); if (!A.length) return; const t = v.fx.t, near = [];
  for (const a of A) if (on(a.x, a.z) && v.knows(a.x, a.z)) near.push(a); near.sort((p, q) => Math.hypot(p.x - v.tx, p.z - v.tz) - Math.hypot(q.x - v.tx, q.z - v.tz));
  for (const a of near.slice(0, v.o.low ? 2 : 4)) {
    const i = a.i, m = 2 + (hash(i, 1) < .45 ? 1 : 0), cx = a.x + (hash(i, 2) - .5) * 4, cz = a.z + (hash(i, 3) - .5) * 4;
    for (let j = 0; j < m; j++) {
      const s = hash(i, j + 4), r = 2.4 + s * 3.2, w = (.3 + hash(i, j + 5) * .16) * (hash(i, 6) < .5 ? 1 : -1), g = t * w + hash(i, j + 7) * 6.283 + j * 2.1, x = cx + Math.cos(g) * r, z = cz + Math.sin(g) * r, y = WATER + 3.4 + s * 2.2 + Math.sin(t * .6 + j * 1.7 + i) * .35;
      const flap = Math.sin(t * .41 + j * 2.3 + i * 1.3) > .6; J.fill(0); J[0] = flap ? .12 + Math.sin(t * 10.5 + j) * .62 : .2 + Math.sin(t * 1.4 + j + i) * .05;
      M.compose(V.set(x, y, z), Q.setFromEuler(E.set(flap ? -.08 : .04, Math.atan2(-Math.sin(g) * w, Math.cos(g) * w), w > 0 ? -.32 : .32, 'YXZ')), S.setScalar(1.25)); v.put('a_gull', M, WHITE, 0, 0, i * 3 + j);
    }
  }
  J.fill(0);
}
