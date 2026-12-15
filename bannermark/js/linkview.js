// Stege, Bögen, Brücken, Lauben und Leinen zwischen nahen Wohnhäusern zeichnen (Paare aus links.js). Nur Optik, die Simulation bleibt unberührt;
// Figuren gehen darunter durch. Neu geplant wird nur, wenn sich an den Häusern etwas ändert (Bau, Ausbau, Abriss, Brand, Bündnis), sonst
// setzt jedes Bild die fertigen Matrizen als Exemplare (instanziert wie die Mauern). Modelle je Baustil (blender/stege.py): s<i>_steg, _leine, _mast, _stuetze.
// Regeln: Ein erhöhter Steg beginnt und endet in einer echten Hauswand (oder auf einer Plattform des Hauses) und steht an beiden Enden, bei langen
// Stücken auch dazwischen, auf Stützen bis zum Boden. Passt das nicht, kommt eine Laube auf Säulen oder eine Leine zwischen Wand und Pfahl.
// Die Hausform kommt aus dem Modell selbst: waagrechte Schnitte alle 0,1 (cuts), darauf Strahlen von außen zur Mitte (face).
import * as THREE from 'three';
import { C, STYLE } from './data.js'; import { LIB } from './assets.js'; import { fuse } from './figs.js'; import { pairs } from './links.js';
// kind: steg (Gang auf Stützen), bogen (gemauert, auf Pfeilern), bruecke (Hängebrücke zwischen Pfosten), laube (am Boden auf Säulen), ohne: nur Leinen
// seg: Länge eines Stücks · hs: Höhe des Stegs über seinem Boden · fit: so hoch über dem Stegboden muss die Wand reichen (Gänge laufen unter die Traufe,
// der Bogen mit Stube muss ganz unter die Mauerkrone) · w: halbe Breite · post: Stützenmodell (1 hoch), two: Stützen paarweise quer versetzt
// span: größter Abstand der Stützen · top: Stütze reicht so weit über den Steg · bed: Unterkante des Stegs unter seinem Boden · y: Höhe der Laube
const LOOK = [
  { kind: 'steg', seg: .75, hs: 1.05, fit: .45, w: .3, post: 's0_stuetze', two: .24, span: 2.1, top: 0, bed: .17 },
  { kind: 'bogen', hs: .5, fit: .52, w: .32, post: 's1_stuetze', two: 0, span: 2.6, top: 0, bed: .2 },
  {},
  { kind: 'bruecke', seg: .5, sag: .08, hs: .45, fit: .3, w: .32, post: 's3_stuetze', two: .3, span: 2.8, top: .55, bed: .06 },
  { kind: 'laube', seg: .9, w: .36, post: 's4_mast', two: .32, span: 1.9, y: 1.3, bed: .1 },
  { kind: 'steg', seg: .8, hs: .97, fit: .45, w: .3, post: 's5_stuetze', two: .24, span: 2.1, top: 0, bed: .08 },
];
const HY = [1.35, 1.25, 1.15, 1.05, .95, .85], LY = [1.15, 1.05, .95, .85];      // mögliche Höhen für Stege und Leinen, von oben
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), S = new THREE.Vector3();
const yaw = b => (b.r || 0) * Math.PI / 2;
// ---------- Hausform aus dem Modell ----------
// Waagrechte Schnitte bei 0,25 … 2,55: je Schnitt Strecken [x0, z0, x1, z1, steil] aus allen festen Dreiecken (ohne bewegliche Teile)
const Y0 = .25, NY = 24, lv = y => Math.max(0, Math.min(NY - 1, Math.round((y - Y0) * 10))), CUT = new Map();
export function cuts(n) {
  let o = CUT.get(n); if (o) return o; o = Array.from({ length: NY }, () => []); if (!LIB[n]) return o; CUT.set(n, o); const f = fuse(n), p = f.pos, I = f.ix;
  for (let i = 0; i < I.length; i += 3) {
    if (f.pv[I[i] * 4 + 3] !== 128) continue; const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, lo = Math.min(p[a + 1], p[b + 1], p[c + 1]), hi = Math.max(p[a + 1], p[b + 1], p[c + 1]); if (hi < Y0) continue;
    const ux = p[b] - p[a], uy = p[b + 1] - p[a + 1], uz = p[b + 2] - p[a + 2], vx = p[c] - p[a], vy = p[c + 1] - p[a + 1], vz = p[c + 2] - p[a + 2], nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, st = Math.abs(ny) < .16 * Math.sqrt(nx * nx + ny * ny + nz * nz) ? 1 : 0;      // steil: höchstens 9° aus dem Lot (Wand, kein Steildach)
    for (let k = 0; k < NY; k++) { const Y = Y0 + k * .1; if (Y <= lo) continue; if (Y >= hi) break; const q = []; for (const [s, e] of [[a, b], [b, c], [c, a]]) { const y0 = p[s + 1], y1 = p[e + 1]; if ((y0 - Y) * (y1 - Y) < 0) { const u = (Y - y0) / (y1 - y0); q.push(p[s] + (p[e] - p[s]) * u, p[s + 2] + (p[e + 2] - p[s + 2]) * u); } } if (q.length === 4) o[k].push([q[0], q[1], q[2], q[3], st]); }
  }
  return o;
}
// Treffer eines Strahls von außen zur Mitte im Schnitt S: lokale Achse ax (0 = x, 1 = z), Richtung sg, quer bei o → [[t, steil], …], äußerster zuerst
function ray(S, ax, sg, o) { const R = []; for (const s of S) { const p0 = ax ? s[0] : s[1], p1 = ax ? s[2] : s[3]; if ((p0 - o) * (p1 - o) > 0 || p0 === p1) continue; const u = (o - p0) / (p1 - p0); R.push([(ax ? s[1] + (s[3] - s[1]) * u : s[0] + (s[2] - s[0]) * u) * sg, s[4]]); } return R.sort((p, q) => q[0] - p[0]); }
// Raster einer Hausseite je Schnitt: t = äußerste breite Fläche (auch die Strahlen bei o ± w treffen sie, höchstens 0,2 daneben; dünne Pfähle zählen nicht),
// v = diese Fläche ist steil (Wand), o = äußerster Treffer überhaupt (auch Pfähle, Vordächer, Geländer)
const FACE = new Map();
export function face(n, ax, sg, o, w) {
  const key = n + '|' + ax + sg + '|' + o.toFixed(2) + '|' + w; let F = FACE.get(key); if (F) return F; const Cs = cuts(n); F = { t: new Float32Array(NY).fill(-9), v: new Uint8Array(NY), o: new Float32Array(NY).fill(-9) };
  for (let k = 0; k < NY; k++) { const A = ray(Cs[k], ax, sg, o), L = ray(Cs[k], ax, sg, o - w), R = ray(Cs[k], ax, sg, o + w), near = (B, t) => B.some(q => Math.abs(q[0] - t) <= .2); F.o[k] = Math.max(A[0]?.[0] ?? -9, L[0]?.[0] ?? -9, R[0]?.[0] ?? -9); for (const h of A) if (near(L, h[0]) && near(R, h[0])) { F.t[k] = h[0]; F.v[k] = h[1]; break; } }
  if (LIB[n]) FACE.set(key, F); return F;
}
// Höhe der obersten Fläche des Modells unter top an der lokalen Stelle (x, z): Boden, Sockel, Plattform unter einem Vordach
const UND = new Map(), GRID = new Map();
// Dreiecke des Modells nach Feldern von 0,1 × 0,1 (Grundriss), damit eine Höhenabfrage nur die Dreiecke an ihrer Stelle prüft
function grid(n) {
  let g = GRID.get(n); if (g) return g; const f = fuse(n), p = f.pos, I = f.ix, K = new Map(); g = { f, K }; GRID.set(n, g);
  for (let i = 0; i < I.length; i += 3) { if (f.pv[I[i] * 4 + 3] !== 128) continue; const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, x0 = Math.floor(Math.min(p[a], p[b], p[c]) * 10), x1 = Math.floor(Math.max(p[a], p[b], p[c]) * 10), z0 = Math.floor(Math.min(p[a + 2], p[b + 2], p[c + 2]) * 10), z1 = Math.floor(Math.max(p[a + 2], p[b + 2], p[c + 2]) * 10);
    for (let X = x0; X <= x1; X++) for (let Z = z0; Z <= z1; Z++) { const k = X * 1000 + Z; let L = K.get(k); if (!L) K.set(k, L = []); L.push(i); } }
  return g;
}
export function under(n, x, z, top = 9) {
  const key = n + '|' + x.toFixed(2) + ',' + z.toFixed(2) + '|' + top.toFixed(2); let h = UND.get(key); if (h != null) return h; h = 0; if (!LIB[n]) return 0; const { f, K } = grid(n), p = f.pos, I = f.ix;
  for (const i of K.get(Math.floor(x * 10) * 1000 + Math.floor(z * 10)) || []) { const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, d = (p[b + 2] - p[c + 2]) * (p[a] - p[c]) + (p[c] - p[b]) * (p[a + 2] - p[c + 2]); if (Math.abs(d) < 1e-7) continue; const u = ((p[b + 2] - p[c + 2]) * (x - p[c]) + (p[c] - p[b]) * (z - p[c + 2])) / d, v = ((p[c + 2] - p[a + 2]) * (x - p[c]) + (p[a] - p[c]) * (z - p[c + 2])) / d; if (u >= 0 && v >= 0 && u + v <= 1) { const y = u * p[a + 1] + v * p[b + 1] + (1 - u - v) * p[c + 1]; if (y <= top && y > h) h = y; } }
  UND.set(key, h); return h;
}
// Eine Hausseite: Haus h aus _plan, Welt-Achse wa der Verbindung (0 = x), ws = +1 nach +x/+z zur Gegenseite hin, quer bei lat (Welt)
export class Side {
  constructor(h, wa, ws, lat) { const a = yaw(h.b), c = Math.cos(a), s = Math.sin(a), loc = (x, z) => [x * c - z * s, x * s + z * c], d = loc(wa ? 0 : ws, wa ? ws : 0), e = loc(wa ? 1 : 0, wa ? 0 : 1); this.n = h.s.n; this.wa = wa; this.ws = ws; this.ax = Math.abs(d[1]) > .5 ? 1 : 0; this.sg = Math.sign(this.ax ? d[1] : d[0]); this.es = Math.sign(this.ax ? e[0] : e[1]); this.c0 = wa ? h.b.cy : h.b.cx; this.lat = lat; this.lo = (lat - (wa ? h.b.cx : h.b.cy)) * this.es; this.g = h.s.y; }
  f(w, dl = 0) { return face(this.n, this.ax, this.sg, this.lo + dl * this.es, w); }
  at(t, dl = 0) { const L = this.lat + dl; return this.wa ? [L, this.c0 + this.ws * t] : [this.c0 + this.ws * t, L]; }      // Welt-Lage im Abstand t von der Hausmitte
  hgt(t, dl = 0, top = 9) { const o = this.lo + dl * this.es; return under(this.n, this.ax ? o : this.sg * t, this.ax ? this.sg * t : o, top); }
  // Wand für einen Steg in Höhe y: vom Stegboden bis fit darüber eine steile, breite Fläche in einer Flucht, davor ragt nichts heraus.
  // Darüber darf das Dach des Hauses überstehen → Abstand der Wand, sonst -1
  wall(y, fit, w) { const F = this.f(w), k0 = lv(y), t = F.t[k0]; if (t < .3 || !F.v[k0]) return -1; for (let k = lv(y - .1); k <= lv(y + fit); k++) { if (F.o[k] > t + .2) return -1; if (k >= k0 && (!F.v[k] || Math.abs(F.t[k] - t) > .3)) return -1; } return t; }
  // Plattform des Hauses (Pfahlbau, Galerie) in Höhe y: Fläche reicht bis tp, dahinter eine Wand, darüber ragt nichts weiter heraus → tp, sonst -1
  floor(y, fit, w) {
    const F = this.f(w), kw = lv(y + .4); if (!F.v[kw] || F.t[kw] < .2) return -1;      // dahinter steht eine Wand: Galerie oder Laube, kein Flachdach
    let tp = -1; for (let t = 1.65; t >= F.t[kw] + .1; t -= .05) if (this.hgt(t, 0, y + .12) > y - .08) { tp = t; break; } if (tp < 0) return -1;
    for (const [t, dl] of [[tp - .15, 0], [tp - .3, 0], [tp - .1, -w * .7], [tp - .1, w * .7]]) if (Math.abs(this.hgt(t, dl, y + .12) - y) > .1) return -1;
    for (let k = lv(y + .15); k <= lv(y + fit); k++) if (F.o[k] > tp - .05) return -1; return tp;
  }
  // äußerster Teil des Hauses zwischen den Höhen a und b (quer ± w)
  reach(a, b, w) { const F = this.f(w); let m = .2; for (let k = lv(a); k <= lv(b); k++) m = Math.max(m, F.o[k]); return m; }
  // Fuß einer Stütze ab t nach außen: erste Stelle, an der quer bei allen dl freier Boden ist (Modell dort niedriger als 0,22) → t, sonst -1
  foot(t, D, far = .5) { for (let u = Math.max(.3, t); u <= t + far; u += .05) if (D.every(dl => this.hgt(u, dl) < .22)) return u; return -1; }
}
const dist = (p, q) => Math.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2);
export class Links {
  constructor(v) { this.v = v; this.L = []; this.sig = -1; this.t = -1; this.memo = new Map(); }
  reset() { this.sig = -1; this.t = -1; }
  // je Bild: bei neuem Takt prüfen, ob sich etwas geändert hat; dann alle sichtbaren Teile setzen
  update(on) {
    const v = this.v, W = v.W; if (!W) return; if (W.t !== this.t) { this.t = W.t; const s = this._sig(); if (s !== this.sig) { this.sig = s; this._plan(); } }
    for (const q of this.L) if (on(q.x, q.z)) for (const [n, m] of q.I) v.put(n, m, q.col, 0, 0, q.seed);
  }
  // Zählt ein Haus mit? Fremde Häuser im Nebel behalten den Stand, in dem man sie zuletzt gesehen hat (s.lk), sonst verriete ein Steg, was dort geschieht
  _ok(b, s) { const W = this.v.W; if (!s || s.gone || b.p < 0) return 0; if (this.v.seesB(b)) s.lk = b.done && !b.dead && b.hp >= W.maxHp(b) * .3 && LIB[s.n] ? 1 : 0; return s.lk | 0; }
  // Fingerabdruck aller Häuser, die zählen könnten, und der Bündnisse
  _sig() {
    const W = this.v.W, bs = this.v.bs; let h = W.P.length; for (const p of W.P) h = Math.imul(h ^ (p.team + 7), 16777619) >>> 0;
    for (const b of W.B) { if (b.t !== 'house') continue; const s = bs.get(b.id), n = s?.n || ''; let k = b.id * 131 + b.x * 7 + b.y * 13 + (b.p + 3) * 17 + this._ok(b, s) * 19 + (b.v | 0) * 11 + (b.r | 0) * 29; for (let i = 0; i < n.length; i++) k = Math.imul(k ^ n.charCodeAt(i), 16777619); h = Math.imul(h ^ k, 2654435761) >>> 0; }
    return h;
  }
  _plan() {
    const v = this.v, W = v.W, N = W.N, H = []; this.L = [];
    for (const b of W.B) { if (b.t !== 'house') continue; const s = v.bs.get(b.id); if (!s?.lk) continue; H.push({ id: b.id, x: b.x, y: b.y, w: b.w, h: b.h, p: b.p, b, s }); }
    const by = new Map(H.map(h => [h.id, h])), busy = (i, j) => { if (i < 0 || j < 0 || i >= N || j >= N) return true; const c = j * N + i; return W.occ[c] !== 0 || (W.res[c] > 0 && W.res[c] < 5); };
    // Ergebnis je Paar merken: hängt nur an den beiden Häusern (Modell, Lage, Drehung, Boden) und am Paar, also rechnet ein neues Haus nur seine eigenen Verbindungen
    if (this.memo.size > 4000) this.memo.clear();
    for (const q of pairs(H, (p, r) => p === r || W.ally(p, r), busy)) {
      const A = by.get(q.a), B = by.get(q.b), st = STYLE[W.P[A.p]?.f] ?? 0, k = [A.id, B.id, A.p, A.s.n, B.s.n, A.b.x, A.b.y, B.b.x, B.b.y, A.b.r | 0, B.b.r | 0, A.s.y.toFixed(3), B.s.y.toFixed(3), q.ax, q.m, q.w, st, LIB[`s${st}_steg`] ? 1 : 0, LIB[`s${st}_leine`] ? 1 : 0].join('|');
      let o = this.memo.get(k); if (o === undefined) { o = this._link(A, B, q); this.memo.set(k, o); } if (o) this.L.push(o);
    }
  }
  // Teile einer Verbindung: A links bzw. oben, B rechts bzw. unten. Erst ein erhöhter Steg, sonst die Laube, sonst eine Leine
  _link(A, B, q) {
    const v = this.v, W = v.W, st = STYLE[W.P[A.p]?.f] ?? 0, lk = LOOK[st] || {}, mp = q.m * C, D = [0, -.45, .45, -.9, .9].filter(d => Math.abs(d) <= (q.w || 1) * C / 2 - .35), I = [], ry = q.ax ? -Math.PI / 2 : 0;
    const sides = d => [new Side(A, q.ax, 1, mp + d), new Side(B, q.ax, -1, mp + d)], gy = (x, z) => v.ter.h(x, z);
    // Stück von (X0, H0, Z0) nach (X1, H1, Z1), Modell entlang +x; Stütze bei (X, Z) vom Boden bis top
    const piece = (n, X0, H0, Z0, X1, H1, Z1) => { const d = Math.sqrt((X1 - X0) ** 2 + (Z1 - Z0) ** 2); E.set(0, ry, Math.atan2(H1 - H0, d), 'YXZ'); M.compose(P.set(X0, H0, Z0), Q.setFromEuler(E), S.set(Math.sqrt(d * d + (H1 - H0) ** 2), 1, 1)); I.push([n, M.clone()]); };
    const post = (n, X, Z, base, top) => { if (top - base < .05) return; M.compose(P.set(X, base, Z), Q.setFromEuler(E.set(0, ry, 0)), S.set(1, top - base, 1)); I.push([n, M.clone()]); };
    // Stützen an der Stelle t einer Seite (quer bei ±two) und frei dazwischen: Fuß auf dem Hausboden oder Gelände, je nachdem was höher ist
    const pair = (s, t, top, n, two) => { for (const dl of two ? [-two, two] : [0]) { const [x, z] = s.at(t, dl); post(n, x, z, Math.max(gy(x, z), s.g + s.hgt(t, dl)) - .03, top); } };
    const free = (x, z, top, n, two) => { for (const dl of two ? [-two, two] : [0]) { const [X, Z] = q.ax ? [x + dl, z] : [x, z + dl]; post(n, X, Z, gy(X, Z) - .03, top); } };
    const lerp = (p, r, u) => [p[0] + (r[0] - p[0]) * u, p[1] + (r[1] - p[1]) * u], done = kind => { const a = I.length ? I : null; if (!a) return null; let x = 0, z = 0; for (const [, m] of I) { x += m.elements[12]; z += m.elements[14]; } return { a: A.id, b: B.id, kind, ax: q.ax, x: x / I.length, z: z / I.length, col: v.col(A.p), seed: (A.id * 7 + B.id) % 97, I }; };
    // 1) erhöhter Steg, Bogen oder Brücke: beide Enden an einer Wand oder auf einer Plattform, Stützen auf freiem Boden
    if (lk.hs && LIB[`s${st}_steg`] && LIB[lk.post]) for (const d of D) {
      const [a, b] = sides(d); if (Math.abs(a.g - b.g) > .35) break; const TW = lk.two ? [-lk.two, lk.two] : [-.2, 0, .2];
      for (const y of HY) {      // waagrecht: am Haus B gilt dieselbe Höhe über dem Meer, also y plus der Unterschied der Böden
        const yb = Math.round((y + a.g - b.g) * 10) / 10; if (yb < .85 || yb > 1.45) continue;
        let ta = a.wall(y, lk.fit, lk.w), tb = b.wall(yb, lk.fit, lk.w); const fa = ta < 0, fb = tb < 0; if (fa) ta = a.floor(y, lk.fit, lk.w); if (fb) tb = b.floor(yb, lk.fit, lk.w); if (ta < 0 || tb < 0) continue;
        const ua = fa ? ta - .05 : a.foot(ta + .14, TW, .3), ub = fb ? tb - .05 : b.foot(tb + .14, TW, .3); if (ua < 0 || ub < 0) continue;
        const e0 = a.at(ta - .1), e1 = b.at(tb - .1), s0 = a.at(ua), s1 = b.at(ub), span = dist(s0, s1); if (dist(e0, e1) < .4 || span < .1 || (q.ax ? s1[1] - s0[1] : s1[0] - s0[0]) < 0) continue;
        const Y0 = a.g + y, Y1 = Y0, n = `s${st}_steg`, nm = Math.max(0, Math.ceil(span / lk.span) - 1), at = u => Y0 + (Y1 - Y0) * u, U = [0, ...Array.from({ length: nm }, (_, i) => (i + 1) / (nm + 1)), 1], L = dist(e0, e1), ue = p => dist(e0, p) / L;
        if (lk.kind === 'bogen') {      // Bögen zwischen den Pfeilern, kurze Stücke bis in die Wand
          const X = [e0, ...U.map(u => lerp(s0, s1, u)), e1]; for (let i = 0; i + 1 < X.length; i++) { const p = X[i], r = X[i + 1], hp = at(ue(p)), hr = at(ue(r)); if (dist(p, r) > .02) piece(n, p[0], hp, p[1], r[0], hr, r[1]); }
          for (const u of U) { const p = lerp(s0, s1, u), h = at(ue(p)) - lk.bed; if (u === 0 && fa) continue; if (u === 1 && fb) continue; if (u === 0) pair(a, ua, h, lk.post, 0); else if (u === 1) pair(b, ub, h, lk.post, 0); else free(p[0], p[1], h, lk.post, 0); }
        } else {      // Gang oder Brücke in gleich langen Stücken, die Brücke hängt zwischen den Stützen durch
          const K = [0, ...U.map(u => ue(lerp(s0, s1, u))), 1].filter((u, i, A) => !i || u - A[i - 1] > .02), hang = u => { if (!lk.sag) return 0; for (let i = 0; i + 1 < K.length; i++) if (u <= K[i + 1] + 1e-6) { const w = (u - K[i]) / (K[i + 1] - K[i] || 1), l = (K[i + 1] - K[i]) * L; return lk.sag * l * 4 * w * (1 - w); } return 0; };
          const k = Math.max(1, Math.round(L / lk.seg)), pt = u => { const p = lerp(e0, e1, u); return [p[0], at(u) - hang(u), p[1]]; }; for (let i = 0; i < k; i++) { const p = pt(i / k), r = pt((i + 1) / k); piece(n, p[0], p[1], p[2], r[0], r[1], r[2]); }
          for (const u of U) { const p = lerp(s0, s1, u), h = at(ue(p)) - lk.bed + lk.top; if (u === 0 && fa) continue; if (u === 1 && fb) continue; if (u === 0) pair(a, ua, h, lk.post, lk.two); else if (u === 1) pair(b, ub, h, lk.post, lk.two); else free(p[0], p[1], h, lk.post, lk.two); }
        }
        return done(lk.kind);
      }
    }
    // 2) Laube am Boden: Säulen vor beiden Häusern (und dazwischen), Balken mit Weinlaub darauf
    if (lk.kind === 'laube' && LIB[`s${st}_steg`] && LIB[lk.post]) for (const d of D) {
      const [a, b] = sides(d); if (Math.abs(a.g - b.g) > .35) break; const y = lk.y, TW = [-lk.two, lk.two], ua = a.foot(a.reach(.35, y + .1, lk.two + .06) + .14, TW), ub = b.foot(b.reach(.35, y + .1, lk.two + .06) + .14, TW); if (ua < 0 || ub < 0) continue;
      const s0 = a.at(ua), s1 = b.at(ub), span = dist(s0, s1); if (span < .5 || (q.ax ? s1[1] - s0[1] : s1[0] - s0[0]) < 0) continue;
      const e0 = a.at(ua - .12), e1 = b.at(ub - .12), L = dist(e0, e1), Y0 = Math.max(a.g, b.g) + y, Y1 = Y0, k = Math.max(1, Math.round(L / lk.seg)), n = `s${st}_steg`, nm = Math.max(0, Math.ceil(span / lk.span) - 1);
      for (let i = 0; i < k; i++) { const p = lerp(e0, e1, i / k), r = lerp(e0, e1, (i + 1) / k); piece(n, p[0], Y0 + (Y1 - Y0) * i / k, p[1], r[0], Y0 + (Y1 - Y0) * (i + 1) / k, r[1]); }
      for (let i = 0; i <= nm + 1; i++) { const u = i / (nm + 1), p = lerp(s0, s1, u), h = Y0 + (Y1 - Y0) * (dist(e0, p) / L) - lk.bed; if (i === 0) pair(a, ua, h, lk.post, lk.two); else if (i === nm + 1) pair(b, ub, h, lk.post, lk.two); else free(p[0], p[1], h, lk.post, lk.two); }
      return done('laube');
    }
    // 3) Leine: an einer breiten Wand in Leinenhöhe (kein Pfahl, Taubenschlag oder Schild), sonst an einem Pfahl auf freiem Boden vor dem Haus
    const nl = `s${st}_leine`, nmast = `s${st}_mast`; if (!LIB[nl]) return null; let best = null;
    for (const d of D) { const [a, b] = sides(d); for (const y of LY) {
      const end = s => { const F = s.f(.28), k = lv(y), t = F.t[k]; if (t >= .3 && F.v[k] && F.o[k] <= t + .25) return { t: t - .02, wall: 1 }; const u = s.foot(s.reach(.35, y, .1) + .12, [0]); return u < 0 ? null : { t: u, wall: 0 }; };
      const ea = end(a), eb = end(b); if (!ea || !eb) continue; const score = ea.wall + eb.wall - Math.abs(d) * .1; if (!best || score > best.score) best = { score, a, b, ea, eb, y }; if (ea.wall && eb.wall) break; }
      if (best?.score >= 2) break; }
    if (!best || !LIB[nmast] && !(best.ea.wall && best.eb.wall)) return null;
    { const { a, b, ea, eb, y } = best, p0 = a.at(ea.t), p1 = b.at(eb.t), Y0 = a.g + y, Y1 = b.g + y, L = dist(p0, p1); if (L < .3 || L > 7.5) return null;
      const k = Math.max(2, Math.round(L / .55)), sag = Math.min(.3, .04 + L * .045), pt = u => { const p = lerp(p0, p1, u); return [p[0], Y0 + (Y1 - Y0) * u - sag * 4 * u * (1 - u), p[1]]; };
      for (let i = 0; i < k; i++) { const p = pt(i / k), r = pt((i + 1) / k); piece(nl, p[0], p[1], p[2], r[0], r[1], r[2]); }
      if (!ea.wall) pair(a, ea.t, Y0 + .02, nmast, 0); if (!eb.wall) pair(b, eb.t, Y1 + .02, nmast, 0); }
    return done('leine');
  }
}
