// Formationen der Völker 37–44 (FORMS 56–63): Plätze und Wirkung. arms.js fragt hier nach. Ohne DOM, bitgleich
import { UNITS } from './data.js';
const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), ele = u => UNITS[u.t].tags.includes('ele'), big = u => UNITS[u.t].r > .6;
export const PACE_W1 = { 56: .9, 57: .8, 59: .85, 60: .85, 63: .95 }, TIGHT_W1 = { 56: .95, 57: .74, 58: 1.35, 59: .62, 60: .95, 61: .9, 62: 1, 63: 1.05 }, TURN_W1 = {}; const WAGEN = 1.75;      // so lang ist die Bretterwand eines Wagens: Wand an Wand, die Reihen greifen an den Ecken ineinander
// Plätze wie ranks() in arms.js: [Figur, seitlich, nach hinten, Blick seitlich, Blick nach hinten, Gruppe]
export function ranksW1(S, f, w) {
  const o = [], n = S.length, put = (u, s, b, g) => o.push([u, s, b, 0, -1, g]), mid = () => { let a = 1e9, z = -1e9; for (const q of o) { a = Math.min(a, q[2]); z = Math.max(z, q[2]); } for (const q of o) q[2] -= (a + z) / 2; return o; };
  const rows = (L, k, ds, db, b0, key, zig = 0) => { let j = 0; for (let i = 0; i < L.length; i += k, j++) { const R = L.slice(i, i + k); R.forEach((u, q) => put(u, (q - (R.length - 1) / 2 + (zig ? (j & 1 ? .25 : -.25) : 0)) * ds, b0 + j * db, key + j)); } return b0 + j * db; };
  if (f === 56) { const E = S.filter(ele), R = S.filter(u => !ele(u)); let b = 0; if (E.length) b = rows(E, clamp(E.length, 1, 8), 1.9, 2, 0, 'f') + .2; rows(R, w || clamp(Math.ceil(R.length / (R.length > 30 ? 4 : 3)), 4, 20), 1, 1, b, 'b'); return mid(); }      // Elefanten vorn, dahinter alle anderen
  if (f === 57) { rows(S, w || Math.min(16, Math.max(5, Math.ceil(Math.sqrt(n * 1.6)))), 1, 1, 0, 'f'); return mid(); }      // Syntagma: tiefer Block
  if (f === 58) { const k = w || clamp(Math.ceil(n / 3), 3, 12); S.forEach((u, i) => { const j = (i / k) | 0, q = i % k; put(u, (q - (Math.min(k, n - j * k) - 1) / 2) * 1.5 + ((i * 7) % 5 - 2) * .22, j * 1.7 + ((i * 11) % 7 - 3) * .2, 'f' + j); }); return mid(); }      // Schwarm: weit verstreut
  if (f === 59) { rows(S, w || clamp(Math.ceil(n / (n > 44 ? 4 : n > 20 ? 3 : 2)), 4, 26), 1.12, 1.1, 0, 'f'); return mid(); }      // Pavesenwand: gerade, Schild neben Schild
  if (f === 60) {      // Tabor: Wagen als Ring, die anderen darin. Ohne Wagen steht außen der Nahkampf
    let O = S.filter(big), I = S.filter(u => !big(u)); if (O.length < 3) { O = S.filter(u => !UNITS[u.t].rng); I = S.filter(u => UNITS[u.t].rng); if (O.length < 6) { O = S.slice(0, Math.ceil(n / 2)); I = S.slice(O.length); } }
    const m = O.length, k = Math.max(1, Math.ceil(m / 4)), wag = O.some(big), G = S.some(big) ? TIGHT_W1[60] * 1.8 : 1, g = wag ? WAGEN / G : 1, v = wag ? .375 / G : 0, z = (wag ? .9 : .95) / G * (S.some(big) ? 1 : G), h = Math.max(wag ? k * g / 2 : 1.6, k * g / 2, Math.sqrt(I.length) * z * .56 + .4 / G); O.forEach((u, i) => { const s = i % 4, q = (i / 4) | 0, c = Math.ceil((m - s) / 4), x = (q - (c - 1) / 2) * g, P = s === 0 ? [x + v, -h, 0, -1] : s === 1 ? [x - v, h, 0, 1] : s === 2 ? [-h, x - v, -1, 0] : [h, x + v, 1, 0]; o.push([u, P[0], P[1], P[2], P[3], 'o' + s]); });
    const c = Math.max(1, Math.ceil(Math.sqrt(I.length))); I.forEach((u, i) => { const j = (i / c) | 0, q = i % c, r = Math.ceil(I.length / c); put(u, (q - (Math.min(c, I.length - j * c) - 1) / 2) * z, (j - (r - 1) / 2) * z, 'i' + j); }); return o;
  }
  if (f === 61) { const F = S.filter(u => !UNITS[u.t].rng), R = S.filter(u => UNITS[u.t].rng), B = Math.max(1, Math.round(n / 16)), k = Math.max(4, Math.ceil(n / B / 3)); let b = 0; for (const L of [R, F]) { for (let i = 0, j = 0; i < L.length; j++) { const Q = L.slice(i, i + k * B); Q.forEach((u, q) => { const z = Math.floor(q / k); put(u, q - (Q.length - 1) / 2 + (z - (Math.ceil(Q.length / k) - 1) / 2) * 1.4, b, 'f' + b); }); i += Q.length; b++; } } return mid(); }      // Bataillone: drei flache Glieder, Gassen dazwischen
  if (f === 62) { const k = w || clamp(Math.ceil(n / (n > 24 ? 3 : 2)), 5, 22); for (let i = 0, j = 0; i < n; i += k, j++) { const R = S.slice(i, i + k), m = (R.length - 1) / 2 || 1; R.forEach((u, q) => { const a = (q - (R.length - 1) / 2) / m; put(u, a * m * .95, j * 1.3 - a * a * m * .55, 'f' + j); }); } return mid(); }      // Halbmond: die Hörner greifen vor
  const k = w || clamp(Math.ceil(n / (n > 36 ? 4 : 3)), 4, 20); rows(S, k, 1.1, .95, 0, 'g', 1); return mid();      // Bambusreihen: auf Lücke
}
// Wie viel vom Treffer durchkommt. c = 1 von vorn … −1 von hinten, shot = Geschoss, at = steht
export function guardW1(f, a, c, siege, shot, at) {
  const cav = a.tags?.[0] === 'cav' && !a.rng; switch (f) {
    case 56: return siege ? 1.25 : shot && at ? .8 : 1; case 57: return c < .3 ? 1.25 : shot || siege ? 1 : .82; case 58: return at ? 1.15 : shot || siege ? .85 : 1; case 59: return siege ? 1.3 : shot && at ? .75 : 1;
    case 60: return siege ? 1.3 : cav && at ? .78 : 1; case 61: return siege ? .85 : cav ? 1.12 : 1; case 62: return c > .5 ? 1.1 : 1; case 63: return shot || siege ? .86 : 1.1; } return 1;
}
// Angriff aus der Form
export function edgeW1(W, u, e, d, at, still) {
  switch (u.fm) {
    case 56: case 60: if (d.rng && still) at.atk *= 1.08; return; case 57: if (!d.rng) at.atk *= 1.08; return; case 58: if (!still) at.atk *= 1.1; return; case 59: case 63: if (d.rng && still) at.atk *= 1.1; return; case 61: if (d.rng && still) at.atk *= 1.14; return;
    case 62: if (!d.rng && e.k === 'u') { const fx = e.fx ?? e.vx ?? 0, fy = e.fy ?? e.vy ?? 0, x = u.x - e.x, y = u.y - e.y, D = Math.sqrt((x * x + y * y) * (fx * fx + fy * fy)); if (D > .01 && (x * fx + y * fy) / D < .2) at.atk *= 1.12; } return;
  }
}
export const chargeW1 = f => (f === 62 ? 6 : 0);      // Ansturm der Reiter
