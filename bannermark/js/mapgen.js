// Erzeugt die Karte aus einer Zahl (seed): Gelände, Wasser, Furten, Felsen, Wälder, Rohstoffe, Startplätze, Marksteine. Ohne DOM, auf jedem Gerät gleich.
// ter: 0 Boden · 1 tiefes Wasser · 2 Furt · 3 Fels (unbegehbar) · 4 Brücke     res: 0 nichts · 1 Wald · 2 Gold · 3 Stein · 4 Beeren · 5 Wild
import { SPOT } from './data.js';
import { rnd, hash, fbm, noise, sin, cos, TAU, dist, clamp, smooth } from './num.js';
export const PAD = 3;                                         // Rand der Karte: nicht begehbar
export function generate({ seed, cells: N, map, spots }) {     // spots = Startplätze in Reihenfolge der Plätze (Mitspieler eines Teams nebeneinander)
  for (let k = 0; k < 12; k++) { const M = attempt((seed + k * 7919) | 0, N, map, spots); if (M) return M; } throw new Error('map');
}
function attempt(seed, N, map, n) {
  const S = { rs: seed }, R = (a = 0, b = 1) => a + (b - a) * rnd(S), at = (x, y) => y * N + x, inn = (x, y) => x >= PAD && y >= PAD && x < N - PAD && y < N - PAD;
  const ter = new Uint8Array(N * N), res = new Uint8Array(N * N), amt = new Uint16Array(N * N), hgt = new Float32Array((N + 1) * (N + 1)), keep = new Uint8Array(N * N);
  // ---------- Startplätze auf einem Kreis, etwas verwackelt ----------
  const mid = N / 2, rad = N * (n > 4 ? .375 : .35), turn = R(0, TAU), bases = [];
  for (let i = 0; i < n; i++) { const a = turn + i / n * TAU + R(-.06, .06), sq = 1 + .13 * (1 - Math.abs(cos(a * 2))), r = rad * sq * R(.95, 1.02); bases.push({ x: Math.round(clamp(mid + cos(a) * r, 17, N - 18)), y: Math.round(clamp(mid + sin(a) * r, 17, N - 18)), a }); }
  const dBase = (x, y) => { let d = 1e9; for (const b of bases) d = Math.min(d, dist(x, y, b.x, b.y)); return d; };
  // ---------- Höhen ----------
  const high = map === 'high', amp = high ? 5.2 : map === 'plain' ? 2.4 : 3;
  for (let y = 0; y <= N; y++) for (let x = 0; x <= N; x++) { let h = (fbm(x / 26, y / 26, seed, 3) - .42) * amp; h = h < 0 ? h * .35 : h; const d = dBase(x, y); h *= smooth((d - 9) / 9); const e = Math.min(x, y, N - x, N - y); if (e < 7) h += (7 - e) * .34 * (.7 + .6 * noise(x / 5, y / 5, seed + 9)); hgt[y * (N + 1) + x] = h; }
  const H = (x, y) => hgt[clamp(Math.round(y), 0, N) * (N + 1) + clamp(Math.round(x), 0, N)];
  // ---------- Wasser ----------
  const wet = (cx, cy, r, w = 1) => { for (let y = Math.floor(cy - r - 1); y <= cy + r + 1; y++) for (let x = Math.floor(cx - r - 1); x <= cx + r + 1; x++) if (x >= 0 && y >= 0 && x < N && y < N && dist(x + .5, y + .5, cx, cy) < r && (w !== 1 || dBase(x, y) > 13)) ter[at(x, y)] = w; };
  const river = []; if (map === 'river') {
    const a = turn + TAU / n * .5 + (n % 2 ? .4 : 0), dx = cos(a), dy = sin(a), L = N * .75, ph = R(0, 9); for (let t = -L; t < L; t += .5) { const w = sin(t / 13 + ph) * 6 + sin(t / 29 + ph * 2) * 7, x = mid + dx * t - dy * w, y = mid + dy * t + dx * w; river.push([x, y, dx, dy]); wet(x, y, 3.1 + sin(t / 9) * .6); }
    const ins = river.filter(p => inn(Math.round(p[0]), Math.round(p[1]))), m = Math.max(3, Math.round(N / 34)); for (let i = 0; i < m; i++) { const p = ins[Math.floor((i + .5 + R(-.15, .15)) / m * ins.length)]; if (p) for (let y = Math.floor(p[1] - 6); y < p[1] + 7; y++) for (let x = Math.floor(p[0] - 6); x < p[0] + 7; x++) if (x >= 0 && y >= 0 && x < N && y < N && ter[at(x, y)] === 1 && Math.abs((x + .5 - p[0]) * dx + (y + .5 - p[1]) * dy) < 2.6) ter[at(x, y)] = 2; }
  }
  const lakes = { plain: 1, forest: 2, river: 1, high: 1 }[map] * Math.round(N / 70); for (let i = 0, t = 0; i < lakes && t < 60; t++) { const x = R(14, N - 14), y = R(14, N - 14); if (dBase(x, y) < 22 || dist(x, y, mid, mid) < 13) continue; i++; for (let k = 0; k < 5; k++) wet(x + R(-4, 4), y + R(-3, 3), R(2.2, 4.2)); }
  // ---------- Felsrücken ----------
  const ridges = { plain: 2, forest: 3, river: 3, high: 11 }[map] * Math.round(N / 64); for (let i = 0, t = 0; i < ridges && t < 200; t++) { let x = R(10, N - 10), y = R(10, N - 10), a = R(0, TAU); const L = R(6, high ? 17 : 10); if (dBase(x, y) < 20) continue; i++; for (let q = 0; q < L; q += .7) { x += cos(a) * .7; y += sin(a) * .7; a += R(-.22, .22); const w = 1.2 + sin(q / L * TAU / 2) * 1.1; if (dBase(x, y) < 15) break; for (let j = Math.floor(y - w); j <= y + w; j++) for (let k = Math.floor(x - w); k <= x + w; k++) if (inn(k, j) && dist(k + .5, j + .5, x, y) < w && !ter[at(k, j)]) ter[at(k, j)] = 3; } }
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) if (!inn(x, y) && ter[at(x, y)] !== 1) ter[at(x, y)] = 3;
  // ---------- Rohstoffe ----------
  const free = (x, y) => inn(x, y) && !ter[at(x, y)] && !res[at(x, y)] && !keep[at(x, y)], put = (x, y, t) => { res[at(x, y)] = t; amt[at(x, y)] = SPOT[t].amt; };
  const area = (cx, cy, r, v = 1) => { for (let y = Math.floor(cy - r); y <= cy + r; y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) if (x >= 0 && y >= 0 && x < N && y < N && dist(x, y, cx, cy) <= r) keep[at(x, y)] = v; };
  const clump = (cx, cy, t, m) => { const o = []; for (let k = 0; k < 90 && o.length < m; k++) { const b = o.length ? o[Math.floor(R() * o.length)] : [Math.round(cx), Math.round(cy)], x = b[0] + (o.length ? Math.floor(R() * 3) - 1 : 0), y = b[1] + (o.length ? Math.floor(R() * 3) - 1 : 0); if (free(x, y)) { put(x, y, t); o.push([x, y]); } } return o.length; };
  const around = (b, d, a, t, m) => { for (let k = 0; k < 40; k++) { const q = a + (k % 2 ? 1 : -1) * k * .14, r = d + (k >> 3) * .8, x = b.x + cos(q) * r, y = b.y + sin(q) * r, X = Math.round(x), Y = Math.round(y); let ok = true; for (let j = -2; j <= 2 && ok; j++) for (let i = -2; i <= 2; i++) if (!free(X + i, Y + j)) { ok = false; break; } if (ok) { clump(x, y, t, m); return true; } } return false; };
  const grove = (cx, cy, r) => { for (let y = Math.floor(cy - r); y <= cy + r; y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) if (free(x, y) && dist(x, y, cx, cy) < r * (.65 + .5 * hash(x, y, seed)) ) put(x, y, 1); };
  for (const b of bases) area(b.x, b.y, 5.5); let good = true;
  for (const b of bases) { const a = b.a, hub = a + TAU / 2;          // sichere Seite = weg von der Mitte
    good &&= around(b, 8.5, a + .5, 2, 7) && around(b, 10, a - .9, 3, 5) && around(b, 6.8, hub + .7, 4, 6) && around(b, 9.5, a + 1.7, 5, 4) && around(b, 15, hub - .5, 5, 5) && around(b, 19, hub + .9, 2, 7) && around(b, 17, a - 2.2, 4, 6) && around(b, 21, hub - 1.1, 3, 6);
    for (const [q, d, r] of [[a + 2.4, 11, 3.6], [a - .15, 12, 3.4], [a - 2, 11.5, 3.5], [hub + .15, 15, 3.4]]) grove(b.x + cos(q) * d, b.y + sin(q) * d, r); }
  if (!good) return null;
  // ---------- Marksteine, Handelsposten, Kisten ----------
  const marks = [], posts = [], chests = [], flat = (x, y, w, h) => { for (let j = -1; j <= h; j++) for (let i = -1; i <= w; i++) if (!inn(x + i, y + j) || ter[at(x + i, y + j)] || res[at(x + i, y + j)]) return false; return true; };
  const spot = (x, y, w, h, far) => { for (let r = 0; r < far; r++) for (let k = 0; k < 10; k++) { const a = k / 10 * TAU + r, X = Math.round(x + cos(a) * r), Y = Math.round(y + sin(a) * r); if (flat(X, Y, w, h)) return [X, Y]; } return null; };
  const m = n <= 2 ? 3 : n <= 4 ? 4 : 5, at0 = turn + TAU / n * .5; { const c = spot(mid - 1, mid - 1, 2, 2, 16); if (!c) return null; marks.push(c); for (let i = 0; i < m - 1; i++) { const a = at0 + i / (m - 1) * TAU, c = spot(mid + cos(a) * N * .24, mid + sin(a) * N * .24, 2, 2, 18); if (!c) return null; marks.push(c); } }
  for (const [x, y] of marks) area(x + 1, y + 1, 5); for (let i = 0; i < 2; i++) for (let k = 0; k < 9; k++) { const a = at0 + i * TAU / 2 + (n === 2 ? 0 : .35) + (k % 2 ? -1 : 1) * Math.ceil(k / 2) * .2, r = N * (k < 5 ? .41 : .3), p = spot(mid + cos(a) * r, mid + sin(a) * r, 3, 3, 20); if (p && dBase(...p) > 11 && posts.every(q => { const X = q[0] - p[0], Y = q[1] - p[1]; return X * X + Y * Y > N * N * .09; })) { posts.push(p); area(p[0] + 1, p[1] + 1, 4); break; } }
  for (const b of bases) area(b.x, b.y, 7.5, 2);
  const scat = (t, m, c, d0) => { for (let i = 0, k = 0; i < c && k < 400; k++) { const x = Math.floor(R(9, N - 9)), y = Math.floor(R(9, N - 9)); if (dBase(x, y) < d0 || !free(x, y)) continue; let ok = true; for (let j = -3; j <= 3 && ok; j++) for (let q = -3; q <= 3; q++) if (res[at(x + q, y + j)]) { ok = false; break; } if (ok && clump(x, y, t, m) > 2) i++; } }, area2 = N * N / 4096;
  scat(2, 8, Math.round(area2 * 1.1), 25); scat(3, 6, Math.round(area2 * 1), 25); scat(4, 6, Math.round(area2 * 1), 22); scat(5, 5, Math.round(area2 * 1.5), 20);
  for (let i = 0, k = 0; i < Math.round(area2 * 1.8) && k < 400; k++) { const x = Math.floor(R(8, N - 8)), y = Math.floor(R(8, N - 8)); if (free(x, y) && dBase(x, y) > 16) { chests.push([x, y, Math.floor(R() * 4), 60 + Math.floor(R() * 3) * 20]); keep[at(x, y)] = 1; i++; } }
  // ---------- Wald ----------
  const lim = { plain: .655, forest: .535, river: .62, high: .625 }[map]; for (let y = PAD; y < N - PAD; y++) for (let x = PAD; x < N - PAD; x++) { if (!free(x, y)) continue; const d = dBase(x, y); if (d < 13) continue; const e = Math.min(x, y, N - 1 - x, N - 1 - y), v = fbm(x / 11, y / 11, seed + 101, 3) + (e < 7 ? .1 : 0) - smooth((24 - d) / 11) * .12; if (v > lim && hash(x, y, seed + 5) < .93) { let near = false; for (let j = -1; j <= 1 && !near; j++) for (let i = -1; i <= 1; i++) if (res[at(x + i, y + j)] > 1) { near = true; break; } if (!near) put(x, y, 1); } }
  // ---------- Alles muss erreichbar sein ----------
  const open = i => ter[i] !== 1 && ter[i] !== 3 && !res[i], flood = s => { const D = new Int32Array(N * N).fill(-1), q = [s]; D[s] = 0; for (let h = 0; h < q.length; h++) { const i = q[h]; for (const d of [1, -1, N, -N]) { const j = i + d; if (D[j] < 0 && open(j)) { D[j] = D[i] + 1; q.push(j); } } } return D; };
  const start = at(bases[0].x, bases[0].y), goals = [...bases.slice(1).map(b => [b.x, b.y]), ...marks.map(([x, y]) => [x - 1, y]), ...posts.map(([x, y]) => [x - 1, y + 1])];
  for (let k = 0; k < 12; k++) { const D = flood(start), g = goals.find(([x, y]) => D[at(x, y)] < 0); if (!g) break; if (k === 11) return null;
    // Schneise vom nächsten erreichten Punkt graben
    let b = null, bd = 1e9; for (let y = PAD; y < N - PAD; y += 2) for (let x = PAD; x < N - PAD; x += 2) if (D[at(x, y)] >= 0) { const d = dist(x, y, ...g); if (d < bd) { bd = d; b = [x, y]; } } if (!b) return null;
    for (let t = 0; t <= bd; t += .5) { const x = b[0] + (g[0] - b[0]) * t / bd, y = b[1] + (g[1] - b[1]) * t / bd; for (let j = -1; j <= 2; j++) for (let i = -1; i <= 2; i++) { const X = Math.floor(x) + i, Y = Math.floor(y) + j; if (!inn(X, Y)) continue; const q = at(X, Y); if (ter[q] === 1) ter[q] = 2; if (ter[q] === 3) ter[q] = 0; if (res[q] === 1) { res[q] = 0; amt[q] = 0; } } }
  }
  // Ufer und Fels formen die Höhe
  const low = new Float32Array((N + 1) * (N + 1)); for (let y = 0; y <= N; y++) for (let x = 0; x <= N; x++) { let w = 0, r = 0, f = 0; for (let j = -1; j <= 0; j++) for (let i = -1; i <= 0; i++) { const X = clamp(x + i, 0, N - 1), Y = clamp(y + j, 0, N - 1), t = ter[at(X, Y)]; w += t === 1; f += t === 2; r += t === 3; } low[y * (N + 1) + x] = w * -.32 - f * .17 + r * r * .11 * (.8 + hash(x, y, seed) * .9); }
  for (let i = 0; i < hgt.length; i++) { if (low[i] < 0) hgt[i] = Math.min(hgt[i], .25) * .3 + low[i]; else hgt[i] += low[i]; }
  for (const [list, w] of [[marks, 2], [posts, 3]]) for (const [x, y] of list) { const h = H(x + w / 2, y + w / 2); for (let j = -1; j <= w + 1; j++) for (let i = -1; i <= w + 1; i++) hgt[(y + j) * (N + 1) + x + i] = h; }
  return { N, seed, map, ter, res, amt, hgt, bases: bases.map(b => [b.x, b.y]), marks, posts, chests };
}
