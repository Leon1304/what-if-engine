// Bild der letzten Stadt (maps_stadt.js): Häuserruinen, Stadtmauer, Kanal, Palasthügel, Aquädukt und die Zeichen der Herrschaft (Banner, Feuerschalen). Liest nur W.M.land und W.places, ändert nichts an der Simulation.
// Gleiche Schnittstelle wie MapView (mapview_a.js), terrain.js legt es an (this.mx). Alles steht in Instanzfeldern (streu.js): ein Zeichenaufruf je Modell. Modelle: karte_stadt.glb (blender/karte_stadt.py). Wahrzeichen sind Bauwerke, die zeichnet view.js
import * as THREE from 'three';
import { C, COLORS } from './data.js'; import { LIB, MAT } from './assets.js'; import { Feld } from './streu.js'; import { hash, noise } from './num.js'; import { PALAST } from './stadt.js';
const Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), Z = new THREE.Vector3(), M4 = new THREE.Matrix4(), K = new THREE.Color(), cl = v => Math.min(1, Math.max(0, v)), TAU = Math.PI * 2;
const FREI = 0x9d9280, FLACH = /bresche|glut|kraut/, GROSS = ['vs_h0', 'vs_h1', 'vs_h2', 'vs_h3', 'vs_h4', 'vs_h0', 'vs_h2', 'vs_h1', 'vs_h3', 'vs_h5'], KLEIN = ['vs_k1', 'vs_k2', 'vs_k0', 'vs_k1', 'vs_k2', 'vs_k1', 'vs_k3'];
export class MapViewStadt {
  constructor(T, W) { const N = this.N = W.N; this.T = T; this.W = W; this.L = W.M.land; this.off = new Uint8Array(N * N); this.dust = null; this.ms = []; this.Li = new Map(); this.rand = (i, j = 0) => hash(i, j, (W.cfg.seed | 0) + 560); }
  sea() { return false; } flow() { return null; }
  // Über den Kanal führen Brücken: Der Boden darunter ist abgesenkt, Füße stehen auf der Fahrbahn
  gy(c, h, x, z) { if (!this.B7 || !this.furt[c]) return undefined; const u = x / C, v = z / C, m = this.N / 2, d = Math.hypot(u - m, v - m), [ks, ke] = this.L.city.k; return d > ks - .75 && d < ke + .75 && this._weg(u, v, .5) ? Math.max(h, this._hgt(u, v) + .03) : undefined; }
  _weg(x, y, e) { const m = this.N / 2, ex = x - m, ey = y - m; return this.B7.some(w => { const u = ex * w[2] + ey * w[3], t = ey * w[2] - ex * w[3]; return u > 0 && Math.abs(t) < w[5] + e; }); }
  _hgt(u, v) { const N = this.N, G = this.W.M.hgt, n1 = N + 1, a = Math.min(N - 1, u | 0), b = Math.min(N - 1, v | 0), fx = u - a, fy = v - b; return (G[b * n1 + a] * (1 - fx) + G[b * n1 + a + 1] * fx) * (1 - fy) + (G[(b + 1) * n1 + a] * (1 - fx) + G[(b + 1) * n1 + a + 1] * fx) * fy; }
  beast() { return null; } lip() { return false; } roar() { return 0; }
  // Auf dem Pflaster wächst nur, was zwischen den Platten Platz hat
  strew(add, c, x, y, a, b, d) { const { L } = this; if (!L.quart[c] && !L.pfl[c]) return false; if (this.W.ter[c]) return true; const X = (x + .5) * C, Y = (y + .5) * C; if (a < .1) add(c, b < .5 ? 'f_peb' : 'f_peb2', X + (b - .5), Y + (d - .5), .5 + d * .5, a * 60, null, .01, true); return true; }
  // Bäume aus dem Wald der Landschaft wachsen in den offenen Ruinen, in Höfen und auf Schutt (Zahlen: Ort im Haus, Größe)
  gruen(add, c, shade) {
    if (!this.wuchs) { const { L, N } = this, G = this.wuchs = new Map(), put = (x, z, s, i) => { const k = (z | 0) * N + (x | 0); if (!G.has(k)) G.set(k, []); G.get(k).push([x * C, z * C, s, i]); }, B = { vs_h1: [[.4, -.3, .62], [-1.0, .6, .3]], vs_h2: [[1.1, -.3, .34]], vs_h5: [[.9, -.8, .66]], vs_k2: [[.55, .1, .36]], vs_k3: [[-.35, -.35, .7]] }; L.haus.forEach((h, i) => { const [n] = this.art(h), [x, z, dx, dy] = h; for (const [u, v, s] of B[n] || []) if (this.rand(i, 31) < .85 || s > .65) put(x + (dy * u + dx * v) / C, z + (dy * v - dx * u) / C, s * (1.15 + this.rand(i, 32) * .6), i); }); L.rest.forEach(([x, z], i) => { if (this._rest(i) === 1) put(x, z, .7 + this.rand(i, 33) * .4, i); }); L.walls.forEach((w, i) => { if (w[4] === 3 && this.rand(i, 1) >= .5) put(w[0], w[1], .5, i); }); }
    const T = this.T, F = ['oak', 'beech', 'birch', 'elm', 'lime'].map(n => 'f_' + n).filter(n => LIB[n]), own = F.length ? F : T.U.b.map(n => 'f_' + n); for (const [x, z, s, i] of this.wuchs.get(c) || []) add(c, own[Math.floor(this.rand(i, 34) * own.length)], x, z, s, this.rand(i, 35) * 6.28, shade(this.rand(i, 36), this.rand(i, 37)));
  }
  // Welches Haus steht dort? Tiefe Häuser aus der großen, schmale aus der kleinen Reihe
  art([, , , , w, t, sd]) { const big = w > 2.1 && t > 1.95, S = big ? GROSS : KLEIN; return [S[sd % S.length], big]; }
  _rest(i) { const q = this.rand(i, 11); return q < .3 ? 0 : q < .42 ? 1 : q < .74 ? 2 : 3; }
  // Kanten im Boden: Der Kanal fällt senkrecht ab, der Palasthügel endet an seiner Stützmauer. Die Mauern stehen davor
  ground(H) {
    const { L, W, N } = this, nx = N * 2 + 1, m = N / 2, { p, k: [ks, ke], h: [lo, hi], sea, R } = L.city, d8 = this.dust = new Float32Array(nx * nx), seed = (W.cfg.seed | 0) + 561; this.B7 = L.walls.filter(w => w[4] === 7); this.furt = new Uint8Array(N * N); for (let c = 0; c < N * N; c++) { const d = Math.hypot(c % N + .5 - m, ((c / N) | 0) + .5 - m); if (d > ks - 1.6 && d < ke + 1.6) this.furt[c] = 1; }
    for (let j = 0; j < nx; j++) for (let i = 0; i < nx; i++) { const u = i / 2, v = j / 2, d = Math.hypot(u - m, v - m); if (d > R + 4) continue; const c = j * nx + i; d8[c] = cl((R + 3 - d) / 3) * (.12 + noise(u / 4, v / 4, seed) * .4); if (d > ke + 2.2) continue; if (d > ks - .22 && d < ke + .02) H[c] = -1.05; else if (this._weg(u, v, .12)) H[c] = this._hgt(u, v); else if (d >= ke + .02) H[c] = Math.max(this._hgt(u, v), lo - .1); else H[c] = !sea && d > p + .05 ? lo : hi; }
    this._ton();
  }
  // Bodenfarbe: Das Pflaster ist grauer als das Land, an Mauern und in den kahlen Stellen kommt Grün durch
  _ton() { const lb = this.T.lb, old = lb.paint.bind(lb), { R } = this.L.city, m = this.N / 2, s = (this.W.cfg.seed | 0) + 563; lb.paint = (w, c, i, n, u, v) => { old(w, c, i, n, u, v); const e = cl((R + 1 - Math.hypot(u - m, v - m)) / 2); if (!e) return; const q = noise(u / 5, v / 5, s), g = cl((q - .42) * 3) * e; w[i] *= 1 - g * .55; c[i] *= 1 - e * .1 - g * .2; c[i + 1] *= 1 - e * .06 - g * .03; c[i + 2] *= 1 - e * .02 - g * .16; }; }
  put(n, x, y, z, ry = 0, sx = 1, sy = 1, sz = 1, col = null, rx = 0) { if (!LIB[n]) return; if (!this.Li.has(n)) this.Li.set(n, []); this.Li.get(n).push([new THREE.Matrix4().compose(P.set(x, y, z), Q.setFromEuler(E.set(rx, ry, 0, 'YXZ')), Z.set(sx, sy, sz)), col]); }
  _flush() { for (const [n, A] of this.Li) for (const g of ['v', 't', 'g']) { if (!LIB[n][g]) continue; const m = new Feld(this.T.streu, LIB[n][g], MAT[g], A.length, { cast: !FLACH.test(n) && g !== 'g', color: g === 't' || g === 'v' && !!A[0][1] }); for (const [q, c] of A) m.put(q, g === 't' ? K.set(FREI) : c); m.end(); this.ms.push(m); } this.Li.clear(); }
  build() {
    if (this.done || !LIB.vs_h0) return; this.done = 1; const { T, L, W, N } = this, R = this.rand, m = N / 2, { R: RR, h: [lo, hi], k: [ks, ke] } = L.city, y = (x, z, r) => { let q = 99; for (const [a, b] of [[0, 0], [r, r], [-r, r], [r, -r], [-r, -r]]) q = Math.min(q, T.h(x + a, z + b)); return q; }, tor = L.walls.filter(w => w[4] === 1);
    // Verblichene Farben: jedes Haus einen Hauch heller, wärmer oder grauer als sein Nachbar
    const ton = (i, k = .16) => { const a = .9 + R(i, 7) * k, w = (R(i, 8) - .5) * .12; return new THREE.Color(a * (1 + w), a, a * (1 - w * 1.3)); };
    L.haus.forEach(([x, z, dx, dy, w, t, sd], i) => { const X = x * C, Zz = z * C, [n, big] = this.art([x, z, dx, dy, w, t, sd]); this.put(n, X, y(X, Zz, 1) - .03, Zz, Math.atan2(dx, dy), w * C / (big ? 3.72 : 2.5), .92 + R(i, 3) * .24, t * C / (big ? 3.6 : 2.62), ton(i)); });
    L.rest.forEach(([x, z], i) => { this.put('vs_r' + this._rest(i), x * C, T.h(x * C, z * C) - .02, z * C, Math.floor(R(i, 12) * 4) * TAU / 4 + (R(i, 13) - .5) * .3, 1, .85 + R(i, 14) * .4, 1); });
    // Unkraut: dicht an Mauern und Häusern, sonst nur hier und da
    for (let c = N; c < N * N - N; c++) { if (!L.quart[c] || W.M.ter[c]) continue; let u = 0, v = 0; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) if (W.M.ter[c + a + b * N] === 3) { u += a; v += b; } const x = c % N, z = (c / N) | 0, r = R(c, 21), wild = noise(x / 5, z / 5, (W.cfg.seed | 0) + 563) > .52; if (r > (u || v ? .46 : L.fast[c] ? .015 : wild ? .13 : .03)) continue; const X = (x + .5 + u * .3 + (R(c, 22) - .5) * .3) * C, Zz = (z + .5 + v * .3 + (R(c, 23) - .5) * .3) * C, s = .7 + R(c, 24) * .5; this.put('vs_kraut', X, T.h(X, Zz) - .01, Zz, r * 60, s, s, s); }
    L.walls.forEach(([x, z, dx, dy, k, a, b, c], i) => {
      const X = x * C, Zz = z * C, ry = -Math.atan2(dy, dx), out = Math.atan2(dx, dy), q = R(i, 1); if (k === 0) this.put('vs_wall' + (q < .5 ? 0 : q < .74 ? 1 : 2), X, y(X, Zz, .8) - .02 + (i % 2) * .012, Zz, ry + Math.PI, b * C / 1.6); else if (k === 4) this.put('vs_end', X, y(X, Zz, .8) - .02, Zz, ry + (a > 0 ? Math.PI : 0), b * C / 1.6);
      else if (k === 1) this.put('vs_tor', X, y(X, Zz, 1.5) - .02, Zz, ry + Math.PI, a / 2.45, .9 + a * .041, 1); else if (k === 2) this.put('vs_bresche', X, T.h(X, Zz) + .01, Zz, ry, a * 2 * C / 5.2);
      else if (k === 3) { const g = tor.find(w => Math.hypot(w[0] - x, w[1] - z) < w[5] + 1.6); let u = X, v = Zz; if (g) { const l = Math.hypot(x - g[0], z - g[1]) || 1; u += (x - g[0]) / l * 1.75; v += (z - g[1]) / l * 1.75; } this.put(g || q < .5 ? 'vs_turm0' : 'vs_turm1', u, y(u, v, 1) - .02, v, out); }
      else if (k === 5) { const h = T.h(X - dx * .9, Zz - dy * .9); this.put(a ? 'vs_kai1' : 'vs_kai0', X, h, Zz, out); } else if (k === 6) this.put('vs_terr', X, hi - 1.95, Zz, out);
      else if (c) this.put('vs_treppe', X, lo + .05, Zz, out, a * 3 / 7.7, (hi - lo) / 1.97, b * C / 5.4);
      else { const l = b * C / 2 + .55, h1 = this._hgt(x + dx * l / C, z + dy * l / C), h0 = this._hgt(x - dx * l / C, z - dy * l / C), rx = -Math.atan((h1 - h0) / (l * 2)), hm = (h0 + h1) / 2, sz = l * 2 / 4.2; this.put('vs_deck', X, hm, Zz, out, (a * 2 * C + .3) / 7, 1, sz, null, rx); for (const s of [1, -1]) { const px = -dy * s, pz = dx * s, r = -Math.atan2(pz, px), f = Math.sin(r) * dx + Math.cos(r) * dy > 0 ? 1 : -1; this.put('vs_brueck', X + px * (a * C + .18), hm, Zz + pz * (a * C + .18), r, 1, 1, sz, null, rx * f); } }
    });
    for (const [x, z, dx, dy, nx, pv] of L.aqua) { const X = x * C, Zz = z * C, r = -Math.atan2(dy, dx); if (nx) { this.put('vs_aq', X, .3, Zz, r); this.put('vs_bogen', X, .3, Zz, r); } else if (pv) this.put('vs_aqend', X, .3, Zz, r); else this.put('vs_aqstumpf', X, T.h(X, Zz), Zz, r); }
    // Banner und Feuerschalen: rund um jedes Wahrzeichen, an den Straßen des Viertels und am Tor. q = Nummer des Viertels, zuletzt der Palast
    const F = this.zei = [], B = [], add = (A, x, z, q, r) => { const c = (z | 0) * N + (x | 0); if (W.M.ter[c]) return; A.push([x * C, T.h(x * C, z * C), z * C, q, r]); }, sec = TAU / L.city.q, nq = L.qs.length;
    L.qs.forEach(([x, z, a], i) => { for (const f of [.62, -.62, 2.5, -2.5]) add(B, x + 1.5 + Math.cos(a + f) * 2.65, z + 1.5 + Math.sin(a + f) * 2.65, i, a + f); for (const f of [0, 1.57, 3.14, -1.57]) add(F, x + 1.5 + Math.cos(a + f) * 2.5, z + 1.5 + Math.sin(a + f) * 2.5, i, 0);
      for (const s of [1, -1]) { const b = a - s * sec / 2, w = L.walls.find(e => e[4] === 7 && Math.abs(Math.cos(b) - e[2]) + Math.abs(Math.sin(b) - e[3]) < .01)?.[5] || 1.9, at = (r, o) => [m + Math.cos(b) * r - Math.sin(b) * s * o, m + Math.sin(b) * r + Math.cos(b) * s * o]; let n = 0; for (let r = ke + 1.2; r < RR - 1.5; r += 3.6) { const [u, v] = at(r, w - .3); add(n++ % 2 ? B : F, u, v, i, b + s * 1.57 + Math.PI); } { const [u, v] = at(RR + 1.6, w + .45); add(B, u, v, i, b); } } });
    for (let i = 0; i < nq; i++) { const a = L.city.turn + (i + .5) * sec, r = L.city.p - .75; add(B, m + Math.cos(a) * r, m + Math.sin(a) * r, nq, a); for (const e of [-.24, .24]) add(F, m + Math.cos(a + e) * r, m + Math.sin(a + e) * r, nq, a); }
    for (const [x, h, z, , r] of B) this.put('vs_banner', x, h, z, Math.PI / 2 - r); for (const [x, h, z] of F) this.put('vs_schale', x, h, z, x); this.ban = B; this._flush();
    const n = this.ms.findIndex(f => f.geo === LIB.vs_banner.t); this.tuch = this.ms[n]; this.glut = new Feld(T.streu, LIB.vs_glut.g, MAT.g, F.length); this.ms.push(this.glut); this.palast = W.places.find(b => b.t === PALAST); this.sig = '';
    // Zuordnung nach dem Sortieren der Kacheln: Stelle im Feld über die Lage finden
    this.wo = B.map(([x, , z]) => { const s = this.tuch.src; for (let i = 0; i < this.tuch.len; i++) if (Math.abs(s[i * 16 + 12] - x) < .01 && Math.abs(s[i * 16 + 14] - z) < .01) return i; return 0; });
  }
  _own(q) { const { W, L } = this; return (q < L.qs.length ? W.places[q] : this.palast)?.own ?? -1; }
  // Wer ein Viertel hält, dessen Tuch hängt dort, und die Schalen brennen
  _farben() { const { W, L } = this, s = [...L.qs, 0].map((_, q) => this._own(q)).join(); if (s === this.sig) return; this.sig = s; this.ban.forEach((b, i) => { const o = this._own(b[3]); this.tuch.tint(this.wo[i], K.set(o >= 0 ? COLORS[W.P[o].color] : FREI)); }); this.glut.begin(); for (const f of this.zei) { f[5] = this._own(f[3]) >= 0; if (f[5]) this.glut.put(M4.makeTranslation(f[0], f[1], f[2])); } this.glut.end(); }
  update(t) {
    if (!this.done) this.build(); if (!this.done) return; this._farben(); const v = this.T.view, fx = v?.fx; if (!fx || v.zoom > 60) return; void t; const r = (v.span || 30) * 1.3 + 6; for (const f of this.zei) { if (!f[5] || Math.abs(f[0] - v.tx) > r || Math.abs(f[2] - v.tz) > r || !v.sees(f[0], f[2])) continue; fx.flame(f[0], f[1] + 1.12, f[2], .2); v.light.put(f[0], f[1] + 1.4, f[2], 3.2, .45); }
  }
  drop() { for (const m of this.ms) m.drop(); }
}
