// Kaiser- und Dampfzeit im Bild: Das vorhandene Modell eines Volkes bekommt Anbauten (l4_…, ab der Dampfzeit zusätzlich l5_… aus assets/l<volk>.glb) und feinere Farben für Dächer und Wände.
// Zusammengesetzt wird beim ersten Zeigen, das Ergebnis liegt als eigenes Modell „name@4“ oder „name@5“ in LIB. So wirken Änderungen an den Grundmodellen von selbst weiter.
import * as THREE from 'three'; import { LIB, loadFile } from './assets.js';
// Je Volk: [Fläche (1 = Dach, −1 = Wand, 0 = beides), alter Farbton, neue Farbe, wie nah der Farbton liegen muss, ab Höhe, Material (8 Holz, 9 Stein, 10 Stroh, 11 Ziegel, 12 Putz, auch Schiefer und Blei, 1 Schindel)]. Die erste passende Zeile gilt, ab der Dampfzeit zuerst die neuen, dann die der Kaiserzeit; Schatten und Streuung bleiben erhalten
const SKIN = {
  4: [
    [[0, 0x616f38, 0x4d5764, .22, .4, 12], [1, 0x515128, 0x4d5764, .3, 1, 12], [0, 0x6c5325, 0x56606c, .16, 1.3, 12], [0, 0x776f62, 0xc4b391, .1, .1, 12]],                                                  // Schiefer und heller Putz
    [[0, 0xa28e68, 0xe4d9bd, .14, .1, 12], [0, 0x8d8679, 0xd2c8b0, .1, .4, 12]],                                                                                // weiß gekalkt
    [[-1, 0x52391f, 0x86301f, .2, .25, 8], [1, 0x4f4234, 0x3d3a38, .14, .5, 8]],                                                                                // roter Holzanstrich, geteerte Dächer
    [[0, 0x1e181e, 0x7d6c60, .08, .1, 9], [0, 0x3a363a, 0x9a897a, .13, .1, 9], [1, 0x673a22, 0x9a5428, .16, .4, 11]],                                                                                // heller Basalt, blankes Kupfer
    [[0, 0x788038, 0x7d4c2c, .2, .3, 8], [0, 0xc8b795, 0xe8dcc0, .1, .5, 12]],                                                                                  // Zedernschindeln, gebleichte Planen
    [[1, 0x4e4121, 0x84692f, .2, .5, 10], [-1, 0x524322, 0x9c6b3c, .2, .1, 12]],                                                                                // frisches Stroh, Lehmputz
    [[0, 0x655f4f, 0xcfc4a6, .12, .1, 12], [0, 0x9d9380, 0xe2d9c0, .1, .1, 12]],                                                                                // weißer Stuck
    [[0, 0x4b4130, 0x7f3f29, .15, .4, 11], [0, 0x545555, 0xa8a596, .08, .1, 9], [0, 0x8a8271, 0xc9bd9d, .09, .1, 12]],                                          // Ziegeldächer, heller Haustein
    [[-1, 0xaf9d79, 0xc98f43, .14, .1, 12], [-1, 0xb7aa98, 0xd9b271, .08, .1, 12]],                                                                             // ockerfarbener Putz
    [[-1, 0x958970, 0xdad3c4, .12, .1, 12], [1, 0x7a6b4e, 0x7f432c, .13, .8, 11]],                                                                              // weißer Marmor, Ziegelflächen
    [[0, 0x9a814f, 0x46505c, .2, .35, 12], [-1, 0x99968a, 0xe3dfd2, .09, .1, 12]],                                                                               // Tonziegel statt Stroh, weißer Kalk
    [[1, 0x847050, 0x8a4a30, .13, .8, 11], [-1, 0x8f7f5c, 0xd9ccab, .16, .1, 12]],                                                                              // gebrannte Fliesen, weiße Wände
    [[0, 0x8c4530, 0x5c7784, .2, .5, 12], [-1, 0xa29781, 0xe0cfb4, .1, .1, 12]],                                                                                 // Bleidächer, heller Putz
    [[-1, 0x55401f, 0xa8683a, .24, .25, 12], [1, 0x8c6b38, 0x9c7c38, .16, .5, 10]]                                                                              // Ockerlehm, frisches Stroh
  ],
  5: [
    [[0, 0x776f62, 0x8c4a35, .1, .1, 11]], [[1, 0xa28e68, 0x3a726c, .14, .8, 11], [1, 0x8d8679, 0x3a726c, .08, 1.6, 11]], [[1, 0x4f4234, 0x486a5f, .14, .5, 9], [1, 0x432b1c, 0x44645a, .16, .8, 9]], [[1, 0x673a22, 0x466c61, .16, .4, 9]],
    [[-1, 0x4d3420, 0x8e3f2a, .16, .4, 8]], [[1, 0x4e4121, 0x7c4527, .2, .5, 8]], [[-1, 0x655f4f, 0x9a4230, .12, .1, 12]], [[0, 0x1e1e24, 0x3d5f58, .18, .6, 9], [-1, 0x8a8271, 0x8c4631, .09, .1, 11], [-1, 0x56412c, 0x8c4631, .14, .1, 11]],
    [[0, 0x7b3e28, 0x515b66, .16, .4, 12], [-1, 0xaf9d79, 0xe3ded0, .14, .1, 12]], [[-1, 0x958970, 0xc7a071, .12, .1, 12]], [[0, 0x41484f, 0x48695f, .2, .5, 9], [0, 0x464646, 0x44645a, .04, .5, 9]], [[1, 0x847050, 0x6a3350, .13, .8, 11]],
    [[-1, 0xa29781, 0xb9765a, .1, .1, 11], [0, 0x67797f, 0x48705f, .16, 1, 12]], [[1, 0x8c6b38, 0x74482a, .16, .5, 8]]
  ]
};
// Test-Volk 20 (Wehrmacht): Bauten ohne eigenes Modell in jedem Zeitalter in Teerpappe, feldgrau gestrichenem Holz, Beton und dunklem Klinker; Felder, Pflanzen und Spielerfarbe bleiben
const GREY = { 20: [[1, 0xa0704a, 0x474b46, .55, .3, 0], [1, 0x8a8a8a, 0x52565a, .12, .3, 0], [-1, 0x7a5532, 0x666b57, .32, .1, 8], [0, 0xd9c79a, 0xa8a69c, .26, .1, 0], [0, 0x8f8a80, 0x9d9c94, .16, .1, 9], [0, 0xb5482f, 0x7b5143, .3, .1, 11]] };
const OWN = {}, KEEP = /^(farm_|work_|wonder|bridge_|well|d_|berry)/;      // eigene Modelle des Volkes, Felder, Große Werke, Brücken und Brunnen bleiben
const load = new Set(), hue = c => { const r = c >> 16, g = c >> 8 & 255, b = c & 255, m = Math.max(r, g, b, 1); return [r / m, g / m, b / m, m, r, g, b]; };
function dye(g, L) {
  if (!g || !L.length) return g; const p = g.attributes.position.array, o = g.attributes.color.array, I = g.index.array, c = o.slice(), S = L.map(([w, a, b, t, y, m]) => [w, hue(a), hue(b), t, y, m]), q = new THREE.BufferGeometry(), up = new Float32Array(c.length / 4), al = new Float32Array(c.length / 4);
  // Wie steil liegt die Fläche an diesem Eckpunkt? Danach trennen sich Dach und Wand
  for (let i = 0; i < I.length; i += 3) { const a = I[i] * 3, b = I[i + 1] * 3, d = I[i + 2] * 3, ux = p[b] - p[a], uy = p[b + 1] - p[a + 1], uz = p[b + 2] - p[a + 2], vx = p[d] - p[a], vy = p[d + 1] - p[a + 1], vz = p[d + 2] - p[a + 2], ny = uz * vx - ux * vz, A = Math.hypot(uy * vz - uz * vy, ny, ux * vy - uy * vx); for (let k = 0; k < 3; k++) { up[I[i + k]] += ny; al[I[i + k]] += A; } }
  for (let i = 0, j = 0, v = 0; v < up.length; i += 4, j += 3, v++) { const r = o[i], G = o[i + 1], b = o[i + 2], m = Math.max(r, G, b, 1), n = up[v] / (al[v] || 1); for (const [w, A, B, t, y, mat] of S) { if (p[j + 1] < y || w > 0 && n < .22 || w < 0 && n > .3 || Math.abs(r / m - A[0]) + Math.abs(G / m - A[1]) + Math.abs(b / m - A[2]) > t) continue; const k = m / A[3] > 2 ? 0 : .3 + .7 * m / A[3]; if (!k) continue; for (let e = 0; e < 3; e++) c[i + e] = Math.min(250, B[4 + e] * k); c[i + 3] = mat; break; } }
  q.setAttribute('position', g.attributes.position); q.setAttribute('color', new THREE.BufferAttribute(c, 4, true)); q.setIndex(g.index); q.blind = g.blind; return q;
}
// Neuer Stil: Die Modelle behalten ihre Farben, sie werden nur gleichmäßig etwas dunkler und rußiger. Der Zeitsprung kommt aus den Anbauten l4_/l5_
const RUSS = { 4: [.98, .975, .965], 5: [.92, .905, .88] };
function russ(g, m) { if (!g) return g; const o = g.attributes.color.array, c = o.slice(), q = new THREE.BufferGeometry(); for (let i = 0; i < c.length; i += 4) for (let k = 0; k < 3; k++) c[i + k] = o[i + k] * m[k]; q.setAttribute('position', g.attributes.position); for (const k in g.attributes) if (!q.attributes[k]) q.setAttribute(k, g.attributes[k]); q.setAttribute('color', new THREE.BufferAttribute(c, 4, true)); q.setIndex(g.index); q.blind = g.blind; return q; }
function join(L) {
  L = L.filter(Boolean); if (!L.length) return undefined; let n = 0, k = 0; for (const g of L) { n += g.attributes.position.count; k += g.index.count; } const p = new Float32Array(n * 3), c = new Uint8Array(n * 4), x = n > 65535 ? new Uint32Array(k) : new Uint16Array(k); let a = 0, b = 0;
  for (const g of L) { p.set(g.attributes.position.array, a * 3); c.set(g.attributes.color.array, a * 4); const i = g.index.array; for (let j = 0; j < i.length; j++) x[b + j] = a + i[j]; a += g.attributes.position.count; b += i.length; }
  const g = new THREE.BufferGeometry(); if (L.some(q => q.blind)) { g.blind = new Uint8Array(k / 3); let o = 0; for (const q of L) { if (q.blind) g.blind.set(q.blind, o); o += q.index.count / 3; } } g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('color', new THREE.BufferAttribute(c, 4, true)); g.setIndex(new THREE.BufferAttribute(x, 1)); g.computeBoundingSphere(); g.computeBoundingBox(); return g;
}
// Modellname für das Zeitalter des Besitzers. Ab der Bannerzeit werden die Anbauten schon geholt, damit sie beim Aufstieg bereitliegen
export function late(n, p) {
  const G = p && GREY[p.f]; if (G) { const f = p.f; if (KEEP.test(n) || (OWN[f] ||= new RegExp(`^(hall_\\d_${f}|fhome_${f}_|uniq_${f}|n${f}_)`)).test(n)) return n; const key = n + '@g', b = LIB[n]; if (LIB[key]) return key; if (!b) return n; LIB[key] = { ...b, name: key, v: dye(b.v, G) }; return key; }
  const A = p ? p.age : 0; if (A < 3 || !/^(hall_|fhome_|uniq_|[ns]\d+_)/.test(n) || /_(walls|wallw|gates)/.test(n)) return n; const f = 'l' + p.f; if (!load.has(f)) { load.add(f); loadFile(f).catch(() => null); } if (A < 4) return n;
  // Neu modellierte Bauten (stilbau.py) nehmen nur ihre eigenen neuen Anbauten, die alten passen nicht auf ihre Form
  const key = n + '@' + A; if (LIB[key]) return key; const b = LIB[n]; if (!b || !LIB[`l4_hall_2_${p.f}`]) return n; const S = b.neu ? [] : [...(A > 4 ? SKIN[5][p.f] || [] : []), ...(SKIN[4][p.f] || [])], L = [b, LIB['l4_' + n], A > 4 && LIB['l5_' + n]].filter(q => q && (!b.neu || q.neu)); if (L.length < 2 && !S.length && !b.neu) return n;
  const e = { name: key, parts: b.parts, smoke: [...L].reverse().flatMap(q => q.smoke), fire: L.flatMap(q => q.fire), v: join([b.neu ? russ(b.v, RUSS[Math.min(A, 5)]) : dye(b.v, S), ...L.slice(1).map(q => q.v)]), t: join(L.map(q => q.t)), g: join(L.map(q => q.g)) }; e.top = Math.max(...[e.v, e.t, e.g].filter(Boolean).map(g => g.boundingBox.max.y)); LIB[key] = e; return key;
}
