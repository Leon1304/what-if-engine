// Gebäude gehen Stück für Stück kaputt: Das Modell ist in Würfel geteilt, jeder hat eine feste Bruchgrenze (Dach zuerst, unten zuletzt). Überschreitet der Schaden sie, verschwindet der Würfel im Haus und fällt als echtes Stück herunter.
// Dieselbe Rechnung läuft hier und auf der Grafikkarte (GLSL in figs.js), damit Loch und fallendes Stück genau zusammenpassen.
import { LIB } from './assets.js'; import { fuse, CELL } from './figs.js';
export const SEEDS = 17, WHOLE = .12;      // Anzahl Bruchmuster · bis zu diesem Schaden bleibt alles ganz
const fr = v => v - Math.floor(v), rh = (x, y, z) => { x = fr(x * .1031); y = fr(y * .1031); z = fr(z * .1031); const d = x * (z + 31.32) + y * (y + 31.32) + z * (x + 31.32); return fr((x + y + 2 * d) * (z + d)); };
const tr = v => Math.abs(fr(v) - .5), cell = (x, y, z) => [Math.floor((x + tr(y * 1.13 + z * .83) * .8 + tr(z * 2.9 + y * 2.3 + .3) * .36 - .29) / CELL + .137), Math.floor((y + tr(z * .97 + x * .71 + .2) * .8 + tr(x * 2.7 + z * 2.1) * .36 - .29) / CELL + .137), Math.floor((z + tr(x * 1.07 + y * .77 + .6) * .8 + tr(y * 2.5 + x * 3.1 + .1) * .36 - .29) / CELL + .137)];
export const topOf = n => Math.min(3.6, Math.max(1.2, LIB[n].top));
const brk = (c, sd, top) => { const a = rh(c[0] + sd, 3, c[2] + sd * 2), b = rh(c[0] + sd, c[1] + sd, c[2] + sd); return Math.max(.14 + .2 * a, .32 + .42 * a + .09 * b + .5 * (1 - (c[1] + .363) * CELL / top)); };
// Würfel eines Modells mit Mitte, Fläche und Farbe: { code, c, p: [x, y, z], n, hex, rock }
const MOD = new Map(); function cells(n) {
  const f = fuse(n); let o = MOD.get(n); if (o && o.f === f) return o.L; const m = new Map(), P = f.pos, K = f.col; for (let i = 0; i < f.ix.length; i += 3) {
    const a = f.ix[i] * 3, b = f.ix[i + 1] * 3, c = f.ix[i + 2] * 3, ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2], A = Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / 2; if (A < 1e-6) continue; const N = Math.min(120, Math.ceil(A / .05)), q = f.ix[i], team = f.fl[q * 2];
    for (let k = 0; k < N; k++) { let u = fr(.5 + k * .7549), v = fr(.5 + k * .5698); if (u + v > 1) { u = 1 - u; v = 1 - v; } const x = P[a] + ux * u + vx * v, y = P[a + 1] + uy * u + vy * v, z = P[a + 2] + uz * u + vz * v, e = cell(x, y, z), code = e[0] + 32 + (e[1] + 32) * 64 + (e[2] + 32) * 4096, w = A / N; let r = m.get(code); if (!r) m.set(code, r = { code, c: e, p: [0, 0, 0], n: 0, r: 0, g: 0, b: 0, k: 0, t: -9 }); r.p[0] += x * w; r.p[1] += y * w; r.p[2] += z * w; r.n += w; r.t = Math.max(r.t, y); if (!team) { r.r += K[q * 4] * w; r.g += K[q * 4 + 1] * w; r.b += K[q * 4 + 2] * w; r.k += w; } }
  }
  const L = [...m.values()].filter(r => r.n > .02); for (const r of L) { for (let i = 0; i < 3; i++) r.p[i] /= r.n; const k = r.k || 1, R = r.k ? r.r / k : 120, G = r.k ? r.g / k : 90, B = r.k ? r.b / k : 60; r.hex = (R << 16) | (G << 8) | (B | 0); r.rock = Math.max(R, G, B) - Math.min(R, G, B) < 34 ? 1 : 0; } MOD.set(n, o = { f, L }); return L;
}
// Bruchreihenfolge eines Gebäudes: L nach Grenze sortiert, i = so viele sind schon heraus, roof = oberste stehende Würfel (dort brennt es)
export class Ruin {
  constructor(n, id) { this.n = n; this.sd = id % SEEDS; this.top = topOf(n); this.L = cells(n).map(q => ({ q, th: brk(q.c, this.sd, this.top) })).sort((a, b) => a.th - b.th); this.i = 0; this.roof = null; this.id = id; }
  // Schaden D (0–1): ruft out(Würfel) für jedes neu herausbrechende Stück auf
  to(D, out) { const L = this.L, i = this.i; while (this.i < L.length && L[this.i].th < D) { const q = L[this.i++].q; if (out) out(q); } while (this.i > 0 && L[this.i - 1].th >= D) this.i--; if (i !== this.i) this.roof = null; }
  tops() { if (this.roof) return this.roof; const m = new Map(); for (let i = this.i; i < this.L.length; i++) { const q = this.L[i].q, k = q.c[0] * 99 + q.c[2], o = m.get(k); if (!o || o.c[1] < q.c[1]) m.set(k, q); } const key = q => rh(q.c[0] + this.sd, q.c[2] + 9, this.sd); return (this.roof = [...m.values()].filter(q => q.t > .5).sort((a, b) => key(a) - key(b))); }
  // Ist die Stelle (Modellkoordinaten) noch da?
  has(x, y, z, D) { return brk(cell(x, y, z), this.sd, this.top) >= D; }
}
