// Felswände der Anhöhen und Schluchten (relief.js) zum Anschauen. Das Geländenetz hat je Punkt nur eine Höhe; deshalb gehört jeder Punkt zu genau einer Ebene, Kacheln dazwischen werden an der Kante aufgeschnitten,
// und davor steht eine eigene Wand aus kantigen Absätzen. Alles liegt im Netz des jeweiligen Geländestücks (gleiches Material, kein zusätzlicher Zeichenaufruf).
import { C } from './data.js'; import { hash, noise } from './num.js';
const S = 2, G = C / S, DROP = .5, lim = (v, a, b) => (v < a ? a : v > b ? b : v);
export class Cliffs {
  // T = Terrain mit H (Höhen ohne Ebenen), E = W.M.rel
  constructor(T, E) {
    this.T = T; this.E = E; const { N, nx, H, seed } = T, { lvl, lift, edge } = E, k = this.k = new Uint8Array(nx * nx), f1 = this.f1 = new Float32Array(nx * nx).fill(1), f2 = this.f2 = new Float32Array(nx * nx), up = new Float32Array(nx * nx), cell = (x, y) => (y < 0 ? 0 : y >= N ? N - 1 : y) * N + (x < 0 ? 0 : x >= N ? N - 1 : x);
    const busy = new Uint8Array(N * N), own = new Uint8Array(nx * nx); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const c = y * N + x; if (lvl[c] === 1 && !lift[c]) continue; for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) if (x + i >= 0 && y + j >= 0 && x + i < N && y + j < N) busy[c + j * N + i] = 1; }
    for (let j = 0; j < nx; j++) for (let i = 0; i < nx; i++) {
      const n = j * nx + i, u = i / S, v = j / S; k[n] = 1; if (!busy[cell(Math.min(N - 1, u | 0), Math.min(N - 1, v | 0))]) continue; const R = 1.7; let s = 0, a1 = 0, a2 = 0; for (let y = Math.floor(v - R); y <= v + R; y++) for (let x = Math.floor(u - R); x <= u + R; x++) { const dx = x + .5 - u, dy = y + .5 - v, q = R * R - dx * dx - dy * dy; if (q <= 0) continue; const c = cell(x, y), l = lvl[c], w = q * q; s += w; if (l >= 1) a1 += w * (edge[c] && l === 1 ? .5 : 1); if (l >= 2) a2 += w * (edge[c] ? .5 : 1); }
      const wob = (noise(u * .8 + 3, v * .8, seed + 91) - .5) * .34; let x1 = a1 / s, x2 = a2 / s; if (x1 > .02 && x1 < .98) x1 += wob; if (x2 > .02 && x2 < .98) x2 += wob;
      // Was eine begehbare Zelle berührt, gehört zu deren Ebene: die Wand bleibt immer innerhalb der Felskante
      let hi = 0, lo = 0, top = 0, bot = 0, sum = 0, m = 0; for (let y = i & 1 || j & 1 ? (j & 1 ? (j - 1) / 2 : j / 2 - 1) : j / 2 - 1; y <= (j & 1 ? (j - 1) / 2 : j / 2); y++) for (let x = i & 1 ? (i - 1) / 2 : i / 2 - 1; x <= (i & 1 ? (i - 1) / 2 : i / 2); x++) { const c = cell(x, y); if (edge[c]) continue; m++; sum += lift[c]; if (lvl[c] === 2) hi++; else lo++; if (lvl[c] === 0) bot++; else top++; }
      if (hi && !lo) x2 = Math.max(x2, .64); else if (lo && !hi) x2 = Math.min(x2, .36); if (top && !bot) x1 = Math.max(x1, .64); else if (bot && !top) x1 = Math.min(x1, .36);
      f1[n] = x1; f2[n] = x2; k[n] = x2 >= .5 ? 2 : x1 >= .5 ? 1 : 0; own[n] = (hi && lo) || (top && bot) ? 2 : m ? 1 : 3; up[n] = own[n] === 2 ? sum / m : 0;
    }
    // Schmale Zacken und einzelne Punkte der Kante wegnehmen, sonst stehen dort dünne Felsnadeln
    for (let r = 0; r < 4; r++) for (let j = 1; j < nx - 1; j++) for (let i = 1; i < nx - 1; i++) { const n = j * nx + i; if (own[n] !== 3) continue; for (const [F, t] of [[f1, 1], [f2, 2]]) { const me = F[n] >= .5; let d = 0, s = 0; for (const q of [n - 1, n + 1, n - nx, n + nx]) d += F[q] >= .5 !== me; for (const q of [n - nx - 1, n - nx + 1, n + nx - 1, n + nx + 1]) s += F[q] >= .5 !== me; if (d > 2 || (d === 2 && s > 2)) F[n] = me ? .4 : .6; } k[n] = f2[n] >= .5 ? 2 : f1[n] >= .5 ? 1 : 0; }
    for (let j = 0; j < nx; j++) for (let i = 0; i < nx; i++) {
      const n = j * nx + i, K = k[n], u = i / S, v = j / S; if (own[n] !== 1 && own[n] !== 3) continue;
      for (const r of [1.7, 2.9, 4.5]) { let a = 0, b = 0; for (let y = Math.floor(v - r); y <= v + r; y++) for (let x = Math.floor(u - r); x <= u + r; x++) { const dx = x + .5 - u, dy = y + .5 - v, q = r * r - dx * dx - dy * dy; if (q <= 0) continue; const c = cell(x, y); if (lvl[c] !== K) continue; a += q * q * lift[c]; b += q * q; } if (b) { up[n] = a / b; break; } }
    }
    for (let i = 0; i < H.length; i++) H[i] += up[i];
    // ---------- aufgeschnittene Kacheln ----------
    const m = this.m = nx - 1, cut = this.cut = new Uint8Array(m * m), L = []; for (let j = 0; j < m; j++) for (let i = 0; i < m; i++) { const a = j * nx + i, q = [a, a + 1, a + nx + 1, a + nx]; if (k[a] === k[q[1]] && k[a] === k[q[2]] && k[a] === k[q[3]]) continue; let d = 0; for (let e = 0; e < 4; e++) { const p = q[e], r = q[(e + 1) & 3]; if (k[p] !== k[r]) d = Math.max(d, Math.abs(H[p] - H[r])); } if (d > DROP) { cut[j * m + i] = 1; L.push([i, j]); } }
    this.rim = new Uint8Array(nx * nx); this.top = new Float32Array(nx * nx).fill(-99); this.list = new Map(); this.ends = []; const seg = new Map(), mv = new Map(), move = (id, v) => { const l = mv.get(id); if (l) l.push(v); else mv.set(id, [v]); return v; }, CHQ = 24 * S, nc = Math.ceil(N / 24), bin = (i, j) => { const b = (j / CHQ | 0) * nc + (i / CHQ | 0); let o = this.list.get(b); if (!o) this.list.set(b, o = { caps: [], tri: [], walls: [], st: [] }); return o; };
    for (const [i, j] of L) {
      const a = j * nx + i, q = [a, a + 1, a + nx + 1, a + nx], t = Math.max(k[q[0]], k[q[1]], k[q[2]], k[q[3]]), F = t === 2 ? f2 : f1, on = q.map(p => k[p] >= t), o = bin(i, j), X = [], U = [], D = []; for (const p of q) { this.rim[p] = 1; if (k[p] < t) for (const r of q) this.top[p] = Math.max(this.top[p], H[r] - DROP); }
      // Schnittpunkte auf den vier Kachelseiten: oben auf Höhe der oberen, unten auf Höhe der unteren Ebene
      for (let e = 0; e < 4; e++) { const p = q[e], r = q[(e + 1) & 3]; if (on[e] === on[(e + 1) & 3]) { X.push(null); continue; } const A = on[e] ? p : r, B = on[e] ? r : p, w = lim((F[A] - .5) / (F[A] - F[B] || 1), .16, .84), ax = A % nx, ay = (A / nx) | 0, bx = B % nx, by = (B / nx) | 0; X.push({ id: Math.min(A, B) * 2 + (ay === by ? 0 : 1), x: (ax + (bx - ax) * w) * G, z: (ay + (by - ay) * w) * G, ax: ax * G, az: ay * G, dx: (bx - ax) * G, dz: (by - ay) * G, A, B, w }); }
      const pt = (x, w, f, r) => { const n = o.caps.length; o.caps.push([x.ax + x.dx * w, x.az + x.dz * w, x.A, x.B, f, r]); return -1 - n; };      // negativ = Zusatzpunkt dieses Stücks
      for (let e = 0; e < 4; e++) { if (on[e]) U.push(q[e]); else D.push(q[e]); if (X[e]) { X[e].t = pt(X[e], X[e].w, 0, X[e].A); move(X[e].id, o.caps.at(-1)); X[e].b = pt(X[e], X[e].w * .5, 1, X[e].B); U.push(X[e].t); D.push(X[e].b); } }
      const fan = P => { for (let i = 1; i < P.length - 1; i++) o.tri.push(P[0], P[i + 1], P[i]); }, xs = X.filter(Boolean); if (xs.length === 4) { fan(U); for (let e = 0; e < 4; e++) if (!on[e]) fan([X[(e + 3) & 3].b, q[e], X[e].b]); } else { fan(U); fan(D); }
      // offene Seite zu einer ungeschnittenen Kachel schließen
      for (let e = 0; e < 4; e++) if (X[e]) { const I = i + [0, 1, 0, -1][e], J = j + [-1, 0, 1, 0][e]; if (I >= 0 && J >= 0 && I < m && J < m && cut[J * m + I]) continue; const u = X[e].w / (1 + X[e].w * .5), x = pt(X[e], u, u, X[e].A); o.tri.push(X[e].A, X[e].t, x, X[e].A, x, X[e].t, X[e].B, X[e].b, x, X[e].B, x, X[e].b); }
      // Wandstücke: Schnittpunkte verketten
      const link = (p, r) => { seg.set(p.id, { p, to: r.id }); if (!seg.has(r.id)) seg.set(r.id, { p: r, to: -1 }); else seg.get(r.id).p ||= r; }; for (let e = 0; e < 4; e++) if (X[e] && on[e] && !on[(e + 1) & 3]) { let g = e; do g = (g + 3) & 3; while (!X[g]); if (xs.length === 4) { g = (e + 1) & 3; } link(X[e], X[g]); }
    }
    this._walls(seg, bin, seed, H, mv);
  }
  // Wand entlang der Kante: ein Felsblock neben dem anderen, jeder mit eigenem Vorsprung, eigener Höhe des Absatzes und eigenem Deckstein, dazwischen eine Fuge
  _walls(seg, bin, seed, H, mv) {
    const look = this.T.look, into = new Set(); for (const s of seg.values()) if (s.to >= 0) into.add(s.to); const left = new Set(seg.keys()), runs = [], walk = id => { const P = []; let c = id, ring = false; while (left.has(c)) { left.delete(c); const s = seg.get(c); P.push(s.p); if (s.to < 0) break; c = s.to; if (c === id) ring = true; } if (P.length > 1) runs.push([P, ring]); }; for (const id of seg.keys()) if (!into.has(id)) walk(id); for (const id of seg.keys()) if (left.has(id)) walk(id);
    let no = 0; for (const [P, ring] of runs) {
      const n = P.length; let Q = P; for (let r = 0; r < 3; r++) Q = Q.map((p, i) => { if (!ring && (!i || i === n - 1)) return p; const a = Q[(i + n - 1) % n], b = Q[(i + 1) % n]; return { x: p.x * .5 + (a.x + b.x) * .25, z: p.z * .5 + (a.z + b.z) * .25, A: p.A, B: p.B }; });
      Q.forEach((q, i) => { for (const v of mv.get(P[i].id)) { v[0] = q.x; v[1] = q.z; } }); if (ring) Q.push(Q[0]); else this.ends.push(Q[0], Q[n - 1]); this.runs = runs;      // die Geländekante rückt mit auf die geglättete Linie
      let len = 0; const at = Q.map((q, i) => (i ? (len += Math.hypot(q.x - Q[i - 1].x, q.z - Q[i - 1].z)) : 0)), far = Q.length - 2; let k = 0;
      const find = d => { while (k > 0 && at[k] > d) k--; while (k < far && at[k + 1] < d) k++; const a = Q[k], b = Q[k + 1], w = lim((d - at[k]) / (at[k + 1] - at[k] || 1), 0, 1); return { x: a.x + (b.x - a.x) * w, z: a.z + (b.z - a.z) * w, A: w < .5 ? a.A : b.A, B: w < .5 ? a.B : b.B, u: H[a.A] + (H[b.A] - H[a.A]) * w, l: H[a.B] + (H[b.B] - H[a.B]) * w, d }; }, round = d => (ring ? (d + len) % len : lim(d, 0, len));
      const st = []; for (let d = 0; d < len - .05;) { const id = no++, g = i => hash(id, i, seed + 7); let L = 1.5 + g(1) * 2.3; { const a = find(d), b = find(Math.min(len, d + L / 2)), c = find(Math.min(len, d + L)), x1 = b.x - a.x, z1 = b.z - a.z, x2 = c.x - b.x, z2 = c.z - b.z; if (x1 * x2 + z1 * z2 < .86 * Math.hypot(x1, z1) * Math.hypot(x2, z2)) L = 1.2; } if (len - d - L < .9) L = len - d; const b = { id, off: g(2) * .34 - .03, lip: .03 + g(3) * g(3) * .42, y: .2 + g(4) * .46, out: Math.max(.015, g(5) * .4 - .12), tone: g(6), lean: (g(8) - .5) * .5, tip: (g(9) - .5) * .3 }; for (const f of L > 2.1 ? [.02, .35 + g(7) * .3, .98] : [.03, .97]) { const s = find(d + L * f), p = find(round(s.d - .7)), q = find(round(s.d + .7)), dx = q.x - p.x, dz = q.z - p.z, l = Math.hypot(dx, dz) || 1; s.nx = dz / l; s.nz = -dx / l; s.b = b; s.i = st.length; s.P = this._profile(s, seed); st.push(s); } d += L; }
      if (ring) st.push(st[0]); for (let i = 0; i < st.length - 1; i++) { const a = st[i], b = st[i + 1], o = bin(Math.floor((a.x + b.x) / 2 / G), Math.floor((a.z + b.z) / 2 / G)), gap = a.b !== b.b; const A = a.P, B = b.P; for (let r = 0, e = 0; r < A.length - 1 || e < B.length - 1;) {
        const p = A[r], q = B[e], down = e >= B.length - 1 || (r < A.length - 1 && (A[r + 1][6] - B[e + 1][6] || hash(a.b.id, r + a.i, seed + 6) - .5) < 0), z = this._skin(down ? A[r + 1][8] : B[e + 1][8], a.b, look, seed, gap); if (down) o.walls.push({ t: [p, q, A[++r]], z }); else o.walls.push({ t: [p, q, B[++e]], z });
      } }
    }
  }
  // Punkte eines Wandprofils: [x, z, Bezug oben, Abstand dazu, Bezug unten, Abstand dazu, Anteil von oben nach unten, Versatz]. Deckstein, oberer Teil, Absatz, unterer Teil, Fuß
  _profile(s, seed) {
    const D = Math.max(0, s.u - s.l), q = lim(D / 1.8, .2, 1), b = s.b, h = (i, a) => (hash(b.id * 8 + s.i, i, seed + 8) - .5) * a, o = b.off;
    return [[-.38 - b.tone * .3 + h(1, .12), 0, -.09], [.03 + o * .7 + h(2, .07), 0, .04 + (b.lip + h(3, .07)) * q], [.1 + o + h(4, .08), b.y + h(5, .05), 0], [.1 + o + b.out + h(6, .06), b.y + .035 + h(5, .05), 0], [.24 + o * .9 + b.out + h(9, .14), 1, -.16]].map(([o, f, y], i) => { const e = o > 0 ? o * q : o, v = (i < 2 ? b.tip : b.lean * f) * q + h(10 + i, .1); return [s.x + s.nx * e - s.nz * v, s.z + s.nz * e + s.nx * v, s.A, s.u, s.B, s.l, f, y, i - 1]; }).filter((_, i) => i !== 3 || b.out > .02);
  }
  // Stoff je Fläche: [trocken, Waldboden, Ufersand, Fels, Helligkeit]. Auf waagerechten Absätzen hält sich Bewuchs, in der Steppe liegen helle Schichten im Fels, Fugen sind dunkel
  _skin(r, b, look, seed, gap) { const n = hash(b.id, r, seed + 9), t = (b.tone - .5) * 44; if (gap) return [0, 0, 0, 255, r ? 132 : 200]; if (r === 0) return [30, 0, 0, 210, 236 + n * 19]; if (r === 2) return look === 4 ? [0, 80, 0, 120, 225] : look === 3 ? [70, 0, 60, 150, 240 + n * 15] : [24, 0, 0, 176, 222 + n * 20]; return [0, 0, look === 3 && (r === 1 ? n < .3 : n > .45) ? 130 : 0, 255, lim(232 + t + (n - .5) * 26, 120, 255)]; }
  // Wie viele Punkte und Dreiecke kommen im Stück (cx, cy) dazu?
  part(cx, cy) { return this.list.get(cy * Math.ceil(this.T.N / 24) + cx) || null; }
  // Blöcke und Geröll am Fuß der Wand, Gras und Büsche auf der oberen Kante
  dress(add, c, x, y, U, shade) {
    const { E: { lvl, lift }, T: { N } } = this, a = hash(x, y, 71), b = hash(x, y, 72), d = hash(x, y, 73); let dx = 0, dz = 0, lo = 99; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const q = c + j * N + i; if (lvl[q] < lvl[c] && lift[c] - lift[q] > DROP) { dx += i; dz += j; lo = Math.min(lo, lift[q]); } } const l = Math.hypot(dx, dz); if (!l || lift[c] - lo < 1.2) return; dx /= l; dz /= l; const X = (x + .5) * C, Z = (y + .5) * C, sx = -dz * (b - .5), sz = dx * (b - .5);
    if (a < .3) add(c, 'f_crag' + (d < .5 ? 3 : 1), X + dx * .66 + sx, Z + dz * .66 + sz, .26 + d * .2, b * 6.28, null, -.1, true); else if (a < .75) add(c, b < .5 ? 'f_peb' : 'f_peb2', X + dx * .78 + sx, Z + dz * .78 + sz, .9 + d * .7, b * 6.28, null, .02, true);
    if (d < .42) add(c, 'f_' + U.g[Math.floor(b * U.g.length)], X - dx * .5 + sz, Z - dz * .5 - sx, .7 + a * .4, a - .5, shade(a, b), 0, true); else if (d > .86) add(c, 'f_' + U.b[Math.floor(a * U.b.length)], X - dx * .55 + sx, Z - dz * .55 + sz, .5 + b * .35, a * 6, shade(b, a), 0, true); else if (d > .7) add(c, 'f_crag' + (b < .5 ? 3 : 1), X - dx * .1 + sx, Z - dz * .1 + sz, .2 + a * .2, b * 6.28, null, -.12, true);
  }
  // Höhe in einer aufgeschnittenen Kachel: oben oder unten, nie dazwischen
  h(i, j, a, b) { const { T, k, f1, f2 } = this, H = T.H, nx = T.nx, n = j * nx + i, q = [n, n + 1, n + nx, n + nx + 1], w = [(1 - a) * (1 - b), a * (1 - b), (1 - a) * b, a * b], t = Math.max(k[q[0]], k[q[1]], k[q[2]], k[q[3]]), F = t === 2 ? f2 : f1, up = w[0] * F[q[0]] + w[1] * F[q[1]] + w[2] * F[q[2]] + w[3] * F[q[3]] >= .5; let s = 0, g = 0; for (let e = 0; e < 4; e++) if (k[q[e]] >= t === up) { const v = w[e] + 1e-4; s += v * H[q[e]]; g += v; } return g ? s / g : H[n]; }
  // Punkte hinter denen des Geländestücks c schreiben (n0 = deren Zahl)
  fill(c, n0) {
    const o = c.rock, H = this.T.H, nx = this.T.nx, A = c.g.attributes, p = A.position.array, q = A.normal.array, t = A.aTw.array, v = A.aTi.array, x0 = c.cx * 24 * S, y0 = c.cy * 24 * S; let n = n0;
    for (const [x, z, a, b, f, r] of o.caps) { const l = (((r / nx) | 0) - y0) * (c.w + 1) + r % nx - x0; p[n * 3] = x; p[n * 3 + 1] = H[a] + (H[b] - H[a]) * f; p[n * 3 + 2] = z; for (let e = 0; e < 3; e++) q[n * 3 + e] = q[l * 3 + e]; for (let e = 0; e < 4; e++) { t[n * 4 + e] = t[l * 4 + e]; v[n * 4 + e] = v[l * 4 + e]; } n++; }
    // Normale mit Länge 2 = Felswand: daran erkennt sie der Stoff (Schichten waagerecht, Schnee nur auf Flachem). Steile Flächen schauen fürs Licht etwas nach oben, damit die Schattenseite freundlich bleibt
    const P = new Float32Array(9); for (const { t: T, z } of o.walls) {
      for (let e = 0; e < 3; e++) { const w = T[e], u = H[w[2]] + (w[9] ??= w[3] - this.T.base[w[2]]), l = H[w[4]] + (w[10] ??= w[5] - this.T.base[w[4]]); P[e * 3] = w[0]; P[e * 3 + 1] = u + (l - u) * w[6] + w[7]; P[e * 3 + 2] = w[1]; } const ax = P[3] - P[0], ay = P[4] - P[1], az = P[5] - P[2], bx = P[6] - P[0], by = P[7] - P[1], bz = P[8] - P[2], X = ay * bz - az * by, Y = az * bx - ax * bz, Z = ax * by - ay * bx, l = Math.hypot(X, Y, Z) || 1, k = Math.abs(Y / l) < .7 ? .4 : 0, ll = 2 / Math.hypot(X / l, Y / l + k, Z / l), nX = X / l * ll, nY = (Y / l + k) * ll, nZ = Z / l * ll;
      for (let e = 0; e < 3; e++, n++) { p[n * 3] = P[e * 3]; p[n * 3 + 1] = P[e * 3 + 1]; p[n * 3 + 2] = P[e * 3 + 2]; q[n * 3] = nX; q[n * 3 + 1] = nY; q[n * 3 + 2] = nZ; for (let i = 0; i < 4; i++) t[n * 4 + i] = z[i]; v[n * 4] = v[n * 4 + 1] = v[n * 4 + 2] = 127; v[n * 4 + 3] = z[4] * (1 - .26 * T[e][6]); }
    }
  }
}
