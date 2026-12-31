// Zusammenhängendes Gebirge als Netz über unbegehbaren Zellen: für Lawinenpass (mapview_c.js) und die Karten aus maps_d.js. Reines Bild.
// solid(c) = Zelle trägt Fels. hoch(x, y, d) = Höhe über dem Boden an einem Punkt (Zellen), d = Abstand zum nächsten freien Feld. farbe(out, x, y, h, ny, r) färbt eine Fläche (ny = Steigung, 1 waagrecht, r = Zufall)
// Gezeichnet wird mit dem Stoff des Bodens, out = [trocken, Waldboden, Sand, Fels, Farbton r, g, b, Helligkeit] mit 0–1, Farbton 1 = unverändert (Fels über .5 gilt als Wand: Muster von der Seite, Schnee nur auf Absätzen, siehe gK in assets.js): So passt das Gebirge zu jeder Landschaft
import * as THREE from 'three';
import { C } from './data.js'; import { hash, noise } from './num.js'; import { MAT } from './assets.js';
const MAXD = 7, STUECK = 48;
// Gratrauschen: 1 auf dem Grat, 0 im Einschnitt
export const grat = (x, y, s, seed) => 1 - Math.abs(noise(x / s, y / s, seed) * 2 - 1);
export class Gebirge {
  constructor(T, N, solid, hoch, farbe, seed = 1, o = {}) {
    const nx = N * 2 + 1, S = new Uint8Array(N * N); for (let c = 0; c < N * N; c++) S[c] = solid(c) ? 1 : 0; const free = (x, y) => x >= 0 && y >= 0 && x < N && y < N && !S[y * N + x]; this.N = N; this.nx = nx; this.T = T; this.ms = [];
    // Punkte: halbe Zellen, innen leicht verrückt, damit kein Raster zu sehen ist
    const px = new Float32Array(nx * nx), pz = new Float32Array(nx * nx), H = this.H = new Float32Array(nx * nx).fill(-1e3), D = this.D = new Float32Array(nx * nx);
    for (let j = 0; j < nx; j++) for (let i = 0; i < nx; i++) {
      const x0 = i / 2, y0 = j / 2; let any = 0, rand = 0; for (const [a, b] of [[-.1, -.1], [.1, -.1], [-.1, .1], [.1, .1]]) { const X = Math.floor(x0 + a), Y = Math.floor(y0 + b); if (X < 0 || Y < 0 || X >= N || Y >= N) continue; if (S[Y * N + X]) any = 1; else rand = 1; } if (!any) continue;
      const k = j * nx + i, x = x0 + (rand ? 0 : (hash(i, j, seed + 3) - .5) * .3), y = y0 + (rand ? 0 : (hash(i, j, seed + 4) - .5) * .3); let d = rand ? 0 : MAXD * MAXD; if (!rand) { const X = Math.floor(x), Y = Math.floor(y); for (let r = 0; r <= MAXD && r * r < d + 2 * r; r++) for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) { if (Math.max(Math.abs(a), Math.abs(b)) !== r || !free(X + a, Y + b)) continue; const u = Math.max(X + a - x, 0, x - X - a - 1), v = Math.max(Y + b - y, 0, y - Y - b - 1); d = Math.min(d, u * u + v * v); } }
      px[k] = x * C; pz[k] = y * C; D[k] = d = Math.sqrt(d); H[k] = T.h(x * C, y * C) + (rand ? -.14 : hoch(x, y, d));
    }
    // Der Rand folgt den Zellen in Stufen: zweimal zur Mitte seiner Nachbarn gezogen, wird daraus eine ruhige Linie
    for (let r = 0; r < 2; r++) { const L = []; for (let k = 0; k < H.length; k++) { if (H[k] < -500 || D[k] > 0) continue; let a = 0, b = 0, n = 0; for (const e of [1, -1, nx, -nx]) if (H[k + e] > -500 && D[k + e] === 0) { a += px[k + e]; b += pz[k + e]; n++; } if (n > 1) L.push([k, (px[k] + a / n) / 2, (pz[k] + b / n) / 2]); } for (const [k, a, b] of L) { px[k] = a; pz[k] = b; H[k] = T.h(a, b) - .14; } }
    // Weiche Normalen je Punkt; die Flächen mischen ihre eigene hinein, das gibt Kanten ohne Facettenmuster
    const NX = new Float32Array(nx * nx * 3), tris = (x, y, f) => { for (let j = 0; j < 2; j++) for (let i = 0; i < 2; i++) { const a = (y * 2 + j) * nx + x * 2 + i, b = a + 1, c = a + nx, e = c + 1; if (Math.abs(H[a] - H[e]) < Math.abs(H[b] - H[c])) { f(a, c, e); f(a, e, b); } else { f(a, c, b); f(b, c, e); } } }, nor = (u, v, w) => { const ax = px[v] - px[u], ay = H[v] - H[u], az = pz[v] - pz[u], bx = px[w] - px[u], by = H[w] - H[u], bz = pz[w] - pz[u]; return [ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx]; };
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) if (S[y * N + x]) tris(x, y, (u, v, w) => { const n = nor(u, v, w); for (const k of [u, v, w]) for (let i = 0; i < 3; i++) NX[k * 3 + i] += n[i]; });
    const q = new Map(), col = [0, 0, 0, 0, 1, 1, 1, 1], b8 = v => Math.max(0, Math.min(255, v * 255)), kante = o.kante ?? .55; for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      if (!S[y * N + x]) continue; const key = Math.floor(x / STUECK) + 9 * Math.floor(y / STUECK); let o = q.get(key); if (!o) q.set(key, o = { p: [], n: [], w: [], i: [] });
      tris(x, y, (u, v, w) => { const [n0, n1, n2] = nor(u, v, w), l = Math.hypot(n0, n1, n2) || 1, mx = (px[u] + px[v] + px[w]) / 3, mz = (pz[u] + pz[v] + pz[w]) / 3, my = (H[u] + H[v] + H[w]) / 3; col[0] = col[1] = col[2] = col[3] = 0; col[4] = col[5] = col[6] = col[7] = 1; let sy = 0; for (const k of [u, v, w]) sy += NX[k * 3 + 1] / (Math.hypot(NX[k * 3], NX[k * 3 + 1], NX[k * 3 + 2]) || 1); farbe(col, mx / C, mz / C, my - T.h(mx, mz), n1 / l * .3 + sy / 3 * .7, hash(u, w, seed + 5)); for (const k of [u, v, w]) { const L = Math.hypot(NX[k * 3], NX[k * 3 + 1], NX[k * 3 + 2]) || 1; o.p.push(px[k], H[k], pz[k]); const N3 = [n0, n1, n2].map((q, i) => q / l * kante + NX[k * 3 + i] / L * (1 - kante)), M = Math.hypot(...N3) || 1, f = col[3] > .5 ? 2 : 1; for (const q of N3) o.n.push(q / M * f); for (let i = 0; i < 4; i++) o.w.push(b8(col[i])); for (let i = 4; i < 7; i++) o.i.push(b8(col[i] / 2)); o.i.push(b8(col[7])); } });
    }
    for (const c of q.values()) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(c.p), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(c.n), 3)); g.setAttribute('aTw', new THREE.BufferAttribute(new Uint8Array(c.w), 4, true)); g.setAttribute('aTi', new THREE.BufferAttribute(new Uint8Array(c.i), 4, true)); g.computeBoundingSphere(); const m = new THREE.Mesh(g, MAT.ground); m.castShadow = m.receiveShadow = true; m.matrixAutoUpdate = false; T.root.add(m); this.ms.push(m); }
    this.px = px; this.pz = pz;
  }
  // Höhe der Bergfläche (oder des Bodens) an einem Punkt in Metern
  h(x, z) { const u = x / C * 2, v = z / C * 2, i = Math.max(0, Math.min(this.nx - 2, Math.floor(u))), j = Math.max(0, Math.min(this.nx - 2, Math.floor(v))), a = u - i, b = v - j, g = this.T.h(x, z), H = (p, q) => Math.max(this.H[q * this.nx + p], g - .14); return Math.max(g, (H(i, j) * (1 - a) + H(i + 1, j) * a) * (1 - b) + (H(i, j + 1) * (1 - a) + H(i + 1, j + 1) * a) * b); }
  // Gipfel: höchste Punkte mit Abstand r (Zellen) zueinander
  gipfel(m, r) { const L = [], o = []; for (let k = 0; k < this.H.length; k++) if (this.D[k] > 1.5) L.push(k); L.sort((a, b) => this.H[b] - this.H[a] || a - b); for (const k of L) { if (o.length >= m) break; const x = this.px[k], z = this.pz[k]; if (!o.some(p => Math.hypot(p[0] - x, p[2] - z) < r * C)) o.push([x, this.H[k], z]); } return o; }
  drop() { for (const m of this.ms) m.geometry.dispose(); }
}
