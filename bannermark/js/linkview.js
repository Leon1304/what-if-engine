// Stege, Bögen, Brücken, Lauben und Leinen zwischen nahen Wohnhäusern zeichnen (Paare aus links.js). Nur Optik, die Simulation bleibt unberührt;
// Figuren gehen darunter durch. Neu geplant wird nur, wenn sich an den Häusern etwas ändert (Bau, Ausbau, Abriss, Brand, Bündnis), sonst
// setzt jedes Bild die fertigen Matrizen als Exemplare (instanziert wie die Mauern). Modelle je Baustil (blender/stege.py): s<i>_steg, _bohle, _leiter, _leine, _mast, _stuetze.
// Regeln: Ein erhöhter Steg beginnt und endet in einer echten Hauswand (oder auf einer Plattform des Hauses); hat nur eines der beiden Häuser eine passende Wand, endet er vor
// dem anderen auf Stützen (außerhalb von allem, was dort vorsteht), und eine Leiter führt vom Stegende hinunter zum Haus. Erst der überdachte Gang, sonst der offene Steg. Die Wand muss den ganzen Querschnitt des Stegs
// aufnehmen (Boden, Geländer, beim Gang auch das Dach): in jeder Höhe trifft ein Teil der Strahlen quer über die Breite eine steile Fläche in einer Flucht (Fenster,
// Türen und Fachwerk dürfen offen sein), und nichts vom Haus ragt dort vor diese Flucht (Traufe, Vordach, Laden, Baum) – so geht kein Steg durch ein Dach.
// Getragen wird er von Stützen bis zum Boden; jede reicht genau vom Boden bis an die Unterkante und steht auf freiem, ebenem Grund (kein Beet, keine Stufe,
// kein Anbau), sonst wird sie versetzt. Kurze Stücke von Wand zu Wand tragen die beiden Häuser auch ohne Stützen (free), längere brauchen Stützen dazwischen.
// Ist der Boden ungleich hoch, darf der Steg leicht steigen (höchstens 0,2). Passt das alles nicht, kommt eine Laube auf Säulen oder eine Leine zwischen Wand und Pfahl.
// Die Hausform kommt aus dem Modell selbst: waagrechte Schnitte alle 0,05 (cuts), darauf Strahlen von außen zur Mitte (face, Side.r).
import * as THREE from 'three';
import { C, LINKS } from './data.js'; import { LIB, SOFT } from './assets.js'; import { fuse } from './figs.js'; import { pairs } from './links.js';
// kind: steg (Gang auf Stützen), bogen (gemauert, auf Pfeilern), bruecke (Hängebrücke zwischen Pfosten), laube (am Boden auf Säulen), ohne: nur Leinen
// seg: Länge eines Stücks · F: Formen [Modell, Art, Querschnitt], die erste zuerst (überdachter Gang, sonst offener Steg); Querschnitt = [Höhe über dem Stegboden, halbe Breite]
// von unten nach oben (aus blender/stege.py, mit etwas Luft) · w: halbe Breite · ladder: Leiter, wenn ein Ende vor einem Haus ohne passende Wand auf Stützen steht
// post: Stützenmodell (1 hoch), two: Stützen paarweise quer versetzt · span: größter Abstand der Stützen · free: so weit trägt ein Stück von Wand zu Wand ohne Stütze
// top: Stütze reicht so weit über den Steg · bed: Unterkante des Stegs unter seinem Boden, genau dort endet die Stütze
// (s1: Platte über den Bögen; die Bögen setzen imp neben der Pfeilermitte an, ihre Zwickel reichen an Wand und Pfeiler 0,5 hinab) · sag: Durchhang je Länge (höchstens 0,1,
// im Querschnitt mitgerechnet) · y: Höhe der Laube
const LOOK = [
  { kind: 'steg', seg: .75, F: [['s0_steg', 'steg', [[-.17, .31], [.55, .38], [.8, .42], [1.09, .07]]], ['s0_bohle', 'bohle', [[-.17, .31], [.5, .37]]]], w: .3, post: 's0_stuetze', two: .24, span: 2.1, free: 1.9, top: 0, bed: .17, ladder: 's0_leiter' },
  { kind: 'bogen', seg: .8, F: [['s1_steg', 'bogen', [[-.5, .31], [.51, .33]]], ['s1_bohle', 'bohle', [[-.2, .31], [.36, .32]]]], w: .32, post: 's1_stuetze', two: 0, span: 2.6, free: 2.4, top: 0, bed: .2, imp: .15, ladder: 's1_leiter' },
  {},
  { kind: 'bruecke', seg: .5, sag: .08, F: [['s3_steg', 'bruecke', [[-.18, .3], [.49, .34]]]], w: .32, post: 's3_stuetze', two: .3, span: 2.8, free: 2.8, top: .55, bed: .06, ladder: 's3_leiter' },
  { kind: 'laube', seg: .9, w: .36, post: 's4_mast', two: .32, span: 1.9, y: 1.3, bed: .1 },
  { kind: 'steg', seg: .8, F: [['s5_steg', 'steg', [[-.08, .3], [.77, .43], [1.01, .07]]], ['s5_bohle', 'bohle', [[-.08, .3], [.44, .31]]]], w: .3, post: 's5_stuetze', two: .24, span: 2.1, free: 1.9, top: 0, bed: .08, ladder: 's5_leiter' },
];
const HY = [1.1, 1, 1.2, .9, 1.3, .8, 1.4, 1.5, 1.6], LY = [1.15, 1.05, .95, .85];      // mögliche Höhen für Stege (die mittleren zuerst) und Leinen (von oben)
const MW = new THREE.Matrix4(), RW = new THREE.Matrix4(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), S = new THREE.Vector3();
const yaw = b => (b.r || 0) * Math.PI / 2;
// ---------- Hausform aus dem Modell ----------
// Waagrechte Schnitte alle 0,05 von 0,25 bis 3,35: je Schnitt Strecken [x0, z0, x1, z1, steil] aus allen festen Dreiecken (ohne bewegliche Teile)
const Y0 = .25, DY = .05, NY = 63, lv = y => Math.max(0, Math.min(NY - 1, Math.round((y - Y0) / DY))), CUT = new Map();
export function cuts(n) {
  let o = CUT.get(n); if (o) return o; o = Array.from({ length: NY }, () => []); if (!LIB[n]) return o; CUT.set(n, o); const f = fuse(n), p = f.pos, I = f.ix;
  for (let i = 0; i < I.length; i += 3) {
    if (f.pv[I[i] * 4 + 3] !== 128) continue; const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, lo = Math.min(p[a + 1], p[b + 1], p[c + 1]), hi = Math.max(p[a + 1], p[b + 1], p[c + 1]); if (hi < Y0) continue;
    const ux = p[b] - p[a], uy = p[b + 1] - p[a + 1], uz = p[b + 2] - p[a + 2], vx = p[c] - p[a], vy = p[c + 1] - p[a + 1], vz = p[c + 2] - p[a + 2], nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, st = Math.abs(ny) < .16 * Math.sqrt(nx * nx + ny * ny + nz * nz) ? 1 : 0;      // steil: höchstens 9° aus dem Lot (Wand, kein Steildach)
    for (let k = 0; k < NY; k++) { const Y = Y0 + k * DY; if (Y <= lo) continue; if (Y >= hi) break; const q = []; for (const [s, e] of [[a, b], [b, c], [c, a]]) { const y0 = p[s + 1], y1 = p[e + 1]; if ((y0 - Y) * (y1 - Y) < 0) { const u = (Y - y0) / (y1 - y0); q.push(p[s] + (p[e] - p[s]) * u, p[s + 2] + (p[e + 2] - p[s + 2]) * u); } } if (q.length === 4) o[k].push([q[0], q[1], q[2], q[3], st]); }
  }
  return o;
}
// Treffer eines Strahls von außen zur Mitte im Schnitt S: lokale Achse ax (0 = x, 1 = z), Richtung sg, quer bei o → [[t, steil], …], äußerster zuerst
function ray(S, ax, sg, o) { const R = []; for (const s of S) { const p0 = ax ? s[0] : s[1], p1 = ax ? s[2] : s[3]; if ((p0 - o) * (p1 - o) > 0 || p0 === p1) continue; const u = (o - p0) / (p1 - p0); R.push([(ax ? s[1] + (s[3] - s[1]) * u : s[0] + (s[2] - s[0]) * u) * sg, s[4]]); } return R.sort((p, q) => q[0] - p[0]); }
// Raster einer Hausseite je Schnitt: t = äußerste breite Fläche (auch die Strahlen bei o ± w treffen sie, höchstens 0,2 daneben; dünne Pfähle zählen nicht),
// v = diese Fläche ist steil (Wand), o = äußerster Treffer überhaupt (auch Pfähle, Vordächer, Geländer)
const FACE = new Map(), RAYS = new Map(), PLANE = new Map();
export function face(n, ax, sg, o, w) {
  const key = n + '|' + ax + sg + '|' + o.toFixed(2) + '|' + w; let F = FACE.get(key); if (F) return F; const Cs = cuts(n); F = { t: new Float32Array(NY).fill(-9), v: new Uint8Array(NY), o: new Float32Array(NY).fill(-9) };
  for (let k = 0; k < NY; k++) { const A = ray(Cs[k], ax, sg, o), L = ray(Cs[k], ax, sg, o - w), R = ray(Cs[k], ax, sg, o + w), near = (B, t) => B.some(q => Math.abs(q[0] - t) <= .2); F.o[k] = Math.max(A[0]?.[0] ?? -9, L[0]?.[0] ?? -9, R[0]?.[0] ?? -9); for (const h of A) if (near(L, h[0]) && near(R, h[0])) { F.t[k] = h[0]; F.v[k] = h[1]; break; } }
  if (LIB[n]) FACE.set(key, F); return F;
}
// Höhe der obersten Fläche des Modells unter top an der lokalen Stelle (x, z): Boden, Sockel, Plattform unter einem Vordach; -9, wenn dort nichts vom Haus ist
const UND = new Map(), GRID = new Map();
// Dreiecke des Modells nach Feldern von 0,1 × 0,1 (Grundriss), damit eine Höhenabfrage nur die Dreiecke an ihrer Stelle prüft
function grid(n) {
  let g = GRID.get(n); if (g) return g; const f = fuse(n), p = f.pos, I = f.ix, K = new Map(); g = { f, K }; GRID.set(n, g);
  for (let i = 0; i < I.length; i += 3) { if (f.pv[I[i] * 4 + 3] !== 128) continue; const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, x0 = Math.floor(Math.min(p[a], p[b], p[c]) * 10), x1 = Math.floor(Math.max(p[a], p[b], p[c]) * 10), z0 = Math.floor(Math.min(p[a + 2], p[b + 2], p[c + 2]) * 10), z1 = Math.floor(Math.max(p[a + 2], p[b + 2], p[c + 2]) * 10);
    for (let X = x0; X <= x1; X++) for (let Z = z0; Z <= z1; Z++) { const k = X * 1000 + Z; let L = K.get(k); if (!L) K.set(k, L = []); L.push(i); } }
  return g;
}
// Speicher auf 1 mm genau, sonst verwischt er Kanten (Stufe, Beetrand)
export function under(n, x, z, top = 9) {
  const key = n + '|' + x.toFixed(3) + ',' + z.toFixed(3) + '|' + top.toFixed(2); let h = UND.get(key); if (h != null) return h; h = -9; if (!LIB[n]) return -9; const { f, K } = grid(n), p = f.pos, I = f.ix;
  for (const i of K.get(Math.floor(x * 10) * 1000 + Math.floor(z * 10)) || []) { const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, d = (p[b + 2] - p[c + 2]) * (p[a] - p[c]) + (p[c] - p[b]) * (p[a + 2] - p[c + 2]); if (Math.abs(d) < 1e-7) continue; const u = ((p[b + 2] - p[c + 2]) * (x - p[c]) + (p[c] - p[b]) * (z - p[c + 2])) / d, v = ((p[c + 2] - p[a + 2]) * (x - p[c]) + (p[a] - p[c]) * (z - p[c + 2])) / d; if (u >= 0 && v >= 0 && u + v <= 1) { const y = u * p[a + 1] + v * p[b + 1] + (1 - u - v) * p[c + 1]; if (y <= top && y > h) h = y; } }
  UND.set(key, h); return h;
}
// Schnitte, die der Querschnitt P in Höhe y überdeckt, und seine halbe Breite in jedem → [K, HW]
function band(y, P) { const K = [], HW = []; for (let k = lv(y + P[0][0]); k <= lv(y + P[P.length - 1][0]); k++) { const dy = Y0 + k * DY - y; let h = P[0][1]; for (let i = 1; i < P.length; i++) if (dy >= P[i - 1][0]) h = dy >= P[i][0] ? P[i][1] : P[i - 1][1] + (P[i][1] - P[i - 1][1]) * (dy - P[i - 1][0]) / (P[i][0] - P[i - 1][0]); K.push(k); HW.push(h); } return [K, HW]; }
const U13 = Array.from({ length: 13 }, (_, i) => i / 6 - 1);      // Strahlen quer über einen Querschnitt (dünne Stangen fallen nicht durch)
const FOOT = [[0, 0], [-.09, -.09], [.09, -.09], [-.09, .09], [.09, .09]];      // Fußfläche einer Stütze
// Eine Hausseite: Haus h aus _plan, Welt-Achse wa der Verbindung (0 = x), ws = +1 nach +x/+z zur Gegenseite hin, quer bei lat (Welt)
export class Side {
  constructor(h, wa, ws, lat) { const a = yaw(h.b), c = Math.cos(a), s = Math.sin(a), loc = (x, z) => [x * c - z * s, x * s + z * c], d = loc(wa ? 0 : ws, wa ? ws : 0), e = loc(wa ? 1 : 0, wa ? 0 : 1); this.n = h.s.n; this.h = h; this.wa = wa; this.ws = ws; this.ax = Math.abs(d[1]) > .5 ? 1 : 0; this.sg = Math.sign(this.ax ? d[1] : d[0]); this.es = Math.sign(this.ax ? e[0] : e[1]); this.c0 = wa ? h.b.cy : h.b.cx; this.lat = lat; this.lo = (lat - (wa ? h.b.cx : h.b.cy)) * this.es; this.g = h.s.y; }
  f(w, dl = 0) { return face(this.n, this.ax, this.sg, this.lo + dl * this.es, w); }
  at(t, dl = 0) { const L = this.lat + dl; return this.wa ? [L, this.c0 + this.ws * t] : [this.c0 + this.ws * t, L]; }      // Welt-Lage im Abstand t von der Hausmitte
  hgt(t, dl = 0, top = 9) { const o = this.lo + dl * this.es; return under(this.n, this.ax ? o : this.sg * t, this.ax ? this.sg * t : o, top); }
  // Strahl quer bei dl (Welt, von der Linie aus, auf 0,02 gerundet) im Schnitt k → Treffer [[t, steil], …], äußerster zuerst (gemerkt je Modell)
  r(dl, k) { const o = this.lo + Math.round(dl * 50) / 50 * this.es, key = this.n + '|' + this.ax + this.sg + '|' + o.toFixed(2) + '|' + k; let R = RAYS.get(key); if (!R) { R = ray(cuts(this.n)[k], this.ax, this.sg, o); if (LIB[this.n]) RAYS.set(key, R); } return R; }
  // äußerste Stelle des Hauses im Schnitt k über die ganze Breite ± w quer (jede Strecke, auf die Breite beschnitten): auch dünne Teile, die zwischen zwei Strahlen fallen (Zunftschild, Ausleger, Pfosten)
  rim(k, w) { const ax = this.ax, sg = this.sg, a = this.lo - w, b = this.lo + w; let m = -9; for (const s of cuts(this.n)[k]) { const p0 = ax ? s[0] : s[1], p1 = ax ? s[2] : s[3], lo = Math.max(a, Math.min(p0, p1)), hi = Math.min(b, Math.max(p0, p1)); if (lo > hi) continue; const t0 = (ax ? s[1] : s[0]) * sg, t1 = (ax ? s[3] : s[2]) * sg; for (const o of [lo, hi]) m = Math.max(m, p0 === p1 ? Math.max(t0, t1) : t0 + (t1 - t0) * (o - p0) / (p1 - p0)); } return m; }
  // Wand für den Querschnitt P in Höhe y: in jeder Höhe des Querschnitts treffen mindestens sechs von dreizehn Strahlen quer über seine Breite eine steile Fläche in einer Flucht
  // (±0,1), zusammen drei Fünftel (Fenster, Türen, Fachwerk dürfen offen sein oder vorstehen); davor ragt nichts mehr als 0,16 heraus (Traufe, Vordach, Laden, Zaun, Baum).
  // Geprüft wird jede Flucht, die die Mittellinie trifft, von außen nach innen → [Abstand der Wand, innerste Stelle der Treffer], sonst null
  plane(y, P) {
    const key = this.n + '|' + this.ax + this.sg + '|' + this.lo.toFixed(2) + '|' + y.toFixed(2) + '|' + P.join(); if (PLANE.has(key)) return PLANE.get(key); let out = null;
    const [K, HW] = band(y, P), far = K.length ? Math.max(...K.map((k, i) => this.rim(k, HW[i]))) : -9;
    const T = [...new Set(K.flatMap(k => this.r(0, k).filter(h => h[1] && h[0] > .3 && h[0] < 1.75).map(h => Math.round(h[0] * 20) / 20)))].sort((p, q) => q - p);
    for (const t of T) { if (far > t + .16) break; let ok = 1, m = 0, tin = t; for (let i = 0; i < K.length && ok; i++) { let c = 0; for (const u of U13) { const R = this.r(u * HW[i], K[i]), h = R.find(h => h[1] && Math.abs(h[0] - t) <= .1); if (h) { c++; tin = Math.min(tin, h[0]); } } if (c < 6) ok = 0; m += c; } if (ok) { const w = P[0][0] === -.5 ? .26 : .2; let c = 0; for (const d of [.08, .25]) for (const u of [-w, 0, w]) if ([y + d - .025, y + d + .025].every(h => this.r(u, lv(h)).some(q => q[0] >= tin - .07 && q[0] <= t + .16))) c++; if (c < 4) ok = 0; }      // Gehweg und Brüstung stecken selbst in der Wand, in der Mitte wie am Rand: sonst endete der Steg vor einem offenen Fenster oder über einer Brüstung
      if (ok && m >= K.length * 7.8) { out = [t, tin]; break; } }
    if (LIB[this.n]) PLANE.set(key, out); return out;
  }
  // äußerster Teil des Hauses im Querschnitt P in Höhe y (alle Treffer, auch Traufe, Vordach, Baum), mindestens 0,3
  out(y, P) { const [K, HW] = band(y, P); let m = .3; for (let i = 0; i < K.length; i++) m = Math.max(m, this.rim(K[i], HW[i])); return m; }
  // Leiter vom Stegende bei t (Höhe y über dem Hausboden) zum Haus hin hinunter: Fuß auf freiem, ebenem Boden (ok), unterwegs ragt nichts vom Haus in sie hinein → Auslauf, sonst -1
  climb(t, y, ok) { for (const run of [.38, .3, .24]) { const f = t - run; if (f < .25 || ![-.13, .13].every(dl => ok(...this.at(f, dl)))) continue; let hit = 0; for (let k = 0; Y0 + k * DY < y && !hit; k++) { const x = t - run * (1 - (Y0 + k * DY) / y); for (const u of [-.2, -.14, -.08, 0, .08, .14, .2]) { const R = this.r(u, k); if (R.length && R[0][0] > x - .06) { hit = 1; break; } } } if (!hit) return run; } return -1; }
  // Stützen und Leiter vor dem Haus: Stützen bei u außerhalb von allem, was im Querschnitt vorsteht, Steg endet 0,1 davor, Leiter von dort zum Haus hinunter → [u, Auslauf], sonst null
  stand(y, P, TW, ok) { const o = this.out(y, P) + .16; for (let u = o; u <= o + .6; u += .05) { if (!TW.every(dl => ok(...this.at(u, dl)))) continue; const run = this.climb(u - .1, y, ok); if (run >= 0) return [u, run]; } return null; }
  // Plattform des Hauses (Pfahlbau, Galerie) in Höhe y: Fläche reicht bis tp, dahinter eine Wand, bis fit darüber (Oberkante des Stegs) ragt nichts weiter heraus → tp, sonst -1
  floor(y, fit, w) {
    const F = this.f(w), kw = lv(y + .4); if (!F.v[kw] || F.t[kw] < .2) return -1;      // dahinter steht eine Wand: Galerie oder Laube, kein Flachdach
    let tp = -1; for (let t = 1.65; t >= F.t[kw] + .1; t -= .05) if (this.hgt(t, 0, y + .12) > y - .08) { tp = t; break; } if (tp < 0) return -1;
    for (const [t, dl] of [[tp - .15, 0], [tp - .3, 0], [tp - .1, -w * .7], [tp - .1, w * .7]]) if (Math.abs(this.hgt(t, dl, y + .12) - y) > .1) return -1;
    if (this.hgt(tp - .15, 0, y + .7) > y + .12) return -1;      // verdeckte Mauerkrone unter Dach oder Giebel: dort steht niemand
    for (let k = lv(y + .15); k <= lv(y + fit); k++) if (F.o[k] > tp - .05) return -1; return tp;
  }
  // äußerster Teil des Hauses zwischen den Höhen a und b (quer ± w)
  reach(a, b, w) { const F = this.f(w); let m = .2; for (let k = lv(a); k <= lv(b); k++) m = Math.max(m, F.o[k]); return m; }
  // Fuß einer Stütze ab t nach außen: erste Stelle, an der quer bei allen dl freier, ebener Boden ist (ok, siehe clear in _link) → t, sonst -1
  foot(t, D, far, ok) { for (let u = Math.max(.3, t); u <= t + far; u += .05) if (D.every(dl => ok(...this.at(u, dl)))) return u; return -1; }
  // Höhe dieses Hauses (über seinem Boden) an der Weltstelle (x, z), -9 außerhalb
  wh(x, z) { const a = yaw(this.h.b), c = Math.cos(a), s = Math.sin(a), X = x - this.h.b.cx, Z = z - this.h.b.cy; return under(this.n, X * c - Z * s, X * s + Z * c); }
}
const dist = (p, q) => Math.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2);
export class Links {
  constructor(v) { this.v = v; this.L = []; this.sig = -1; this.t = -1; this.memo = new Map(); }
  reset() { this.sig = -1; this.t = -1; }
  // je Bild: bei neuem Takt prüfen, ob sich etwas geändert hat; dann alle sichtbaren Teile setzen
  update(on) {
    const v = this.v, W = v.W; if (!W) return; if (W.t !== this.t) { this.t = W.t; const s = this._sig(); if (s !== this.sig) { this.sig = s; this._plan(); } } if (this.more) this._plan();
    // Wäsche, Wimpel und Laternen an Leinen schwingen leicht im Wind (nur Bild; bei ruhiger Darstellung kaum)
    const t = v.fx.t, amp = v.o.calm ? .04 : .15;
    for (const q of this.L) if (on(q.x, q.z)) { let i = 0; for (const [n, m] of q.I) { if (q.kind === 'leine' && n.endsWith('_leine')) { const ph = q.seed * 1.37 + i++ * .83; v.put(n, MW.copy(m).multiply(RW.makeRotationX(amp * (.35 + Math.sin(t * 1.9 + ph) * .55 + Math.sin(t * 3.4 + ph * 1.7) * .3))), q.col, 0, 0, q.seed); } else v.put(n, m, q.col, 0, 0, q.seed); } }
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
    const v = this.v, W = v.W, N = W.N, H = [], t0 = performance.now(); this.L = []; this.more = false;
    for (const b of W.B) { if (b.t !== 'house') continue; const s = v.bs.get(b.id); if (!s?.lk) continue; H.push({ id: b.id, x: b.x, y: b.y, w: b.w, h: b.h, p: b.p, b, s }); }
    const by = new Map(H.map(h => [h.id, h])), busy = (i, j) => { if (i < 0 || j < 0 || i >= N || j >= N) return true; const c = j * N + i; return W.occ[c] !== 0 || (W.res[c] > 0 && W.res[c] < 5); };
    // Ergebnis je Paar merken: hängt nur an den beiden Häusern (Modell, Lage, Drehung, Boden) und am Paar, also rechnet ein neues Haus nur seine eigenen Verbindungen
    if (this.memo.size > 4000) this.memo.clear();
    for (const q of pairs(H, (p, r) => p === r || W.ally(p, r), busy)) {
      const A = by.get(q.a), B = by.get(q.b), st = LINKS[W.P[A.p]?.f] ?? 0, k = [A.id, B.id, A.p, A.s.n, B.s.n, A.b.x, A.b.y, B.b.x, B.b.y, A.b.r | 0, B.b.r | 0, A.s.y.toFixed(3), B.s.y.toFixed(3), q.ax, q.m, q.w, st, LIB[`s${st}_steg`] ? 1 : 0, LIB[`s${st}_bohle`] ? 1 : 0, LIB[`s${st}_leiter`] ? 1 : 0, LIB[`s${st}_leine`] ? 1 : 0].join('|');
      let o = this.memo.get(k); if (o === undefined) { if (SOFT.on && performance.now() - t0 > 3) { this.more = true; continue; } /* der Rest im nächsten Bild, damit keins hängt */ o = this._link(A, B, q); this.memo.set(k, o); } if (o) this.L.push(o);
    }
  }
  // Teile einer Verbindung: A links bzw. oben, B rechts bzw. unten. Erst ein erhöhter Steg, sonst die Laube, sonst eine Leine
  _link(A, B, q) {
    const v = this.v, W = v.W, st = LINKS[W.P[A.p]?.f] ?? 0, lk = LOOK[st] || {}, mp = q.m * C, D = [0, -.3, .3, -.6, .6, -.9, .9].filter(d => Math.abs(d) <= (q.w || 1) * C / 2 - .35), I = [], ry = q.ax ? -Math.PI / 2 : 0;
    const sides = d => [new Side(A, q.ax, 1, mp + d), new Side(B, q.ax, -1, mp + d)], gy = (x, z) => v.ter.h(x, z);
    // Stück von (X0, H0, Z0) nach (X1, H1, Z1), Modell entlang +x; Stütze bei (X, Z) vom Boden bis top
    const piece = (n, X0, H0, Z0, X1, H1, Z1) => { const d = Math.sqrt((X1 - X0) ** 2 + (Z1 - Z0) ** 2); E.set(0, ry, Math.atan2(H1 - H0, d), 'YXZ'); M.compose(P.set(X0, H0, Z0), Q.setFromEuler(E), S.set(Math.sqrt(d * d + (H1 - H0) ** 2), 1, 1)); I.push([n, M.clone()]); };
    const post = (n, X, Z, base, top) => { if (top - base < .05) return; M.compose(P.set(X, base, Z), Q.setFromEuler(E.set(0, ry, 0)), S.set(1, top - base, 1)); I.push([n, M.clone()]); };
    // Stützen an der Stelle t einer Seite (quer bei ±two) und frei dazwischen: Fuß auf dem Hausboden oder Gelände, je nachdem was höher ist
    // Boden unter einer Stütze: Gelände oder eine Fläche eines der beiden Häuser (Hof, Sockel), was höher ist; der Fuß sitzt 0,02 darin
    const HS = [new Side(A, q.ax, 1, mp), new Side(B, q.ax, -1, mp)], ground = (x, z) => Math.max(gy(x, z), ...HS.map(s => s.g + s.wh(x, z)));
    const floorAt = (x, z) => Math.max(gy(x, z), ...HS.map(s => { const w = s.wh(x, z); return w < .22 ? s.g + w : -9; }));      // begehbarer Boden: Gelände oder Hof, kein Dach
    // Platz für eine Stütze: unter ihrem Fuß (Mitte und vier Ecken) kein Teil eines der beiden Häuser höher als 0,22 und alles eben,
    // also Gelände oder ein flacher Hof, kein Beet, keine Stufe, keine Kante, kein Anbau
    const clear = (x, z) => { let lo = 9, hi = -9, m = null; for (const [dx, dz] of FOOT) { const X = x + dx, Z = z + dz, t = gy(X, Z); let h = 0; for (const s of HS) { const w = s.wh(X, Z); if (w >= .22) return false; if (w > -8) h = Math.max(h, s.g + w - t); } lo = Math.min(lo, h); hi = Math.max(hi, h); m ??= t + h; if (Math.abs(t + h - m) > .048) return false; } return hi - lo < .04; };      // m: Boden in der Mitte; auch das Gelände selbst darf unter dem Fuß keine Kante haben
    // Stützen zwischen den Enden (Anteile U[1..-2] der Spannweite) auf freien Boden: wenn nötig bis 0,3 entlang des Gangs versetzen, sonst false (der Gang entsteht so nicht)
    const mids = (U, s0, s1, span, two) => { for (let i = 1; i + 1 < U.length; i++) { let ok = -1; for (const d of [0, .15, -.15, .3, -.3]) { const u = U[i] + d / span, p = lerp(s0, s1, u); if (u - U[i - 1] > .5 / span && U[i + 1] - u > .5 / span && (two ? [-two, two] : [0]).every(dl => clear(...(q.ax ? [p[0] + dl, p[1]] : [p[0], p[1] + dl])))) { ok = u; break; } } if (ok < 0) return false; U[i] = ok; } return true; };
    const pair = (s, t, top, n, two) => { for (const dl of two ? [-two, two] : [0]) { const [x, z] = s.at(t, dl); post(n, x, z, ground(x, z) - .02, top); } };
    const free = (x, z, top, n, two) => { for (const dl of two ? [-two, two] : [0]) { const [X, Z] = q.ax ? [x + dl, z] : [x, z + dl]; post(n, X, Z, ground(X, Z) - .02, top); } };
    const lerp = (p, r, u) => [p[0] + (r[0] - p[0]) * u, p[1] + (r[1] - p[1]) * u], done = kind => { const a = I.length ? I : null; if (!a) return null; let x = 0, z = 0; for (const [, m] of I) { x += m.elements[12]; z += m.elements[14]; } return { a: A.id, b: B.id, kind, ax: q.ax, x: x / I.length, z: z / I.length, col: v.col(A.p), seed: (A.id * 7 + B.id) % 97, I }; };
    // 1) erhöhter Steg, Bogen oder Brücke. Zuerst von Wand zu Wand (oder Plattform), dann von einer Wand zu Stützen mit Leiter vor dem anderen Haus (one);
    //    je Baustil erst die Hauptform (überdachter Gang), dann die offene. Jede Wand nimmt den ganzen Querschnitt auf, Stützen stehen auf freiem Boden
    if (lk.F && LIB[lk.post]) for (const one of [0, 1]) for (const [n, kind, PP] of lk.F) { if (!LIB[n] || one && (!LIB[lk.ladder] || kind === 'bogen')) continue; for (const d of D) {
      const [a, b] = sides(d), TW = lk.two ? [-lk.two, lk.two] : [-.2, 0, .2], top = PP[PP.length - 1][0], wo = kind !== 'bogen';      // ein Bogen braucht an beiden Enden eine Wand (seine Zwickel reichen tief)
      // ein Ende: Wand (Stütze davor, wo Platz ist, sonst trägt die Wand), Plattform des Hauses oder – mit Leiter – Stützen vor dem Haus, außerhalb von allem, was vorsteht
      // → { t: Auflage (Wand, Plattformrand, Stegende), e: Stegende, u: Stütze oder -1, run: Auslauf der Leiter }
      const end = (s, p, y) => { if (p) return { k: 'wand', t: p[0], e: p[1] - .07, u: s.foot(p[0] + .14, TW, .3, clear) }; if (!one) { const t = wo ? s.floor(y, top, lk.w) : -1; return t < 0 ? null : { k: 'boden', t: t - .05, e: t - .08, u: -1 }; }
        const o = s.stand(y, PP, TW, clear); return o && { k: 'leiter', t: o[0] - .1, e: o[0] - .1, u: o[0], run: o[1] }; };
      for (const y of HY) for (const yb of HY.map(h => [h, Math.abs(a.g + y - b.g - h)]).filter(h => h[1] <= .2).sort((p, r) => p[1] - r[1]).map(h => h[0])) {      // möglichst waagrecht, höchstens 0,2 Steigung
        const pa = a.plane(y, PP), pb = b.plane(yb, PP); if (one && !pa === !pb) continue;      // mit Leiter: genau ein Haus ohne passende Wand
        const EA = end(a, pa, y), EB = EA && end(b, pb, yb); if (!EA || !EB) continue;
        const ua = EA.u, ub = EB.u, e0 = a.at(EA.e), e1 = b.at(EB.e), w0 = a.at(EA.t), w1 = b.at(EB.t), s0 = ua >= 0 ? a.at(ua) : w0, s1 = ub >= 0 ? b.at(ub) : w1, span = dist(s0, s1);
        if (dist(e0, e1) < .4 || span < .1 || (q.ax ? s1[1] - s0[1] : s1[0] - s0[0]) < 0) continue;
        const Y0 = a.g + y, Y1 = b.g + yb, L = dist(e0, e1), at = u => Y0 + (Y1 - Y0) * u, ue = p => dist(e0, p) / L;
        // Luft unter dem Gang: zwischen den Auflagen liegt der Boden überall mindestens 0,3 unter der Unterkante (beim Bogen unter den Kämpfern,
        // bei der Brücke unter dem tiefsten Durchhang), sonst wären die Stützen nur Stummel und der Gang streifte den Hang → nicht hier
        const low = kind === 'bogen' ? .5 : lk.bed + (lk.sag ? .1 : 0), gap = dist(w0, w1); let air = 1; for (let i = 0, m = Math.max(1, Math.ceil(gap / .25)); i <= m && air; i++) { const p = lerp(w0, w1, i / m); if (at(ue(p)) - low - floorAt(p[0], p[1]) < .3) air = 0; } if (!air) continue;
        // Stützen dazwischen, wenn die Strecke zwischen zwei Auflagen länger als span ist; finden sie keinen Platz, trägt das Stück nur, wenn es höchstens free lang ist
        const nm = Math.max(0, Math.ceil(span / lk.span) - 1), U = [0, ...Array.from({ length: nm }, (_, i) => (i + 1) / (nm + 1)), 1]; if (!mids(U, s0, s1, span, lk.two)) { if (span > lk.free) continue; U.splice(1, U.length - 2); }
        const has = u => u === 0 ? ua >= 0 : u === 1 ? ub >= 0 : true, R = U.filter(has).map(u => lerp(s0, s1, u));      // wo Stützen stehen
        if (kind === 'bogen') {      // Bögen zwischen den Pfeilern und von der Wand zum ersten Pfeiler, kurze Stücke bis in die Wand
          // zwischen zwei Pfeilern muss ein Bogen Platz haben, sonst stieße der zweite Pfeiler durch; jeder Bogen spannt von Pfeilerflanke zu Pfeilerflanke (Kämpfer imp neben der Pfeilermitte), der Pfeiler reicht bis unter die Platte
          if (R.some((p, i) => i && dist(R[i - 1], p) < 2 * lk.imp + .3)) continue;
          const dx = (e1[0] - e0[0]) / L * lk.imp, dz = (e1[1] - e0[1]) / L * lk.imp, X = [e0]; for (const p of R) X.push([p[0] - dx, p[1] - dz], [p[0] + dx, p[1] + dz]); X.push(e1);
          for (let i = 0; i + 1 < X.length; i++) { const p = X[i], r = X[i + 1], hp = at(ue(p)), hr = at(ue(r)); if (dist(p, r) > .02) piece(n, p[0], hp, p[1], r[0], hr, r[1]); }      // über dem Pfeiler ein schmales Stück, das er ausfüllt
          for (const u of U) { const p = lerp(s0, s1, u), h = at(ue(p)) - lk.bed; if (u === 0) { if (ua >= 0) pair(a, ua, h, lk.post, 0); } else if (u === 1) { if (ub >= 0) pair(b, ub, h, lk.post, 0); } else free(p[0], p[1], h, lk.post, 0); }
        } else {      // Gang oder Brücke in gleich langen Stücken, die Brücke hängt zwischen ihren Auflagen (Wand, Stütze) durch
          const K = [0, ...R.map(ue), 1].sort((p, r) => p - r).filter((u, i, A) => !i || u - A[i - 1] > .02), hang = u => { if (!lk.sag) return 0; for (let i = 0; i + 1 < K.length; i++) if (u <= K[i + 1] + 1e-6) { const w = (u - K[i]) / (K[i + 1] - K[i] || 1), l = (K[i + 1] - K[i]) * L; return Math.min(.1, lk.sag * l) * 4 * w * (1 - w); } return 0; };
          const k = Math.max(1, Math.round(L / lk.seg)), pt = u => { const p = lerp(e0, e1, u); return [p[0], at(u) - hang(u), p[1]]; }; for (let i = 0; i < k; i++) { const p = pt(i / k), r = pt((i + 1) / k); piece(n, p[0], p[1], p[2], r[0], r[1], r[2]); }
          for (const u of U) { const p = lerp(s0, s1, u), h = at(ue(p)) - lk.bed + lk.top; if (u === 0) { if (ua >= 0) pair(a, ua, h, lk.post, lk.two); } else if (u === 1) { if (ub >= 0) pair(b, ub, h, lk.post, lk.two); } else free(p[0], p[1], h, lk.post, lk.two); }
        }
        // Leiter vom Stegende zum Haus hinunter: Fuß auf dem Boden, oben an der Lauffläche, zum Haus hin geneigt
        for (const [s, o, Yt, g] of [[a, EA, Y0, -1], [b, EB, Y1, 1]]) if (o.run) { const [x, z] = s.at(o.t - o.run), base = ground(x, z) - .02, H = Yt - base; E.set(0, ry, g * Math.atan2(o.run, H), 'YXZ'); M.compose(P.set(x, base, z), Q.setFromEuler(E), S.set(1, Math.sqrt(H * H + o.run * o.run), 1)); I.push([lk.ladder, M.clone()]); }
        const o = done(kind); if (o) o.end = [EA.k, EB.k]; return o;
      } } }
    // 2) Laube am Boden: Säulen vor beiden Häusern (und dazwischen), Balken mit Weinlaub darauf
    if (lk.kind === 'laube' && LIB[`s${st}_steg`] && LIB[lk.post]) for (const d of D) {
      const [a, b] = sides(d); if (Math.abs(a.g - b.g) > .35) break; const y = lk.y, TW = [-lk.two, lk.two], ua = a.foot(a.reach(.35, y + .1, lk.two + .06) + .14, TW, .5, clear), ub = b.foot(b.reach(.35, y + .1, lk.two + .06) + .14, TW, .5, clear); if (ua < 0 || ub < 0) continue;
      const s0 = a.at(ua), s1 = b.at(ub), span = dist(s0, s1); if (span < .5 || (q.ax ? s1[1] - s0[1] : s1[0] - s0[0]) < 0) continue;
      const e0 = a.at(ua - .12), e1 = b.at(ub - .12), L = dist(e0, e1), Y0 = Math.max(a.g, b.g) + y, Y1 = Y0, k = Math.max(1, Math.round(L / lk.seg)), n = `s${st}_steg`, nm = Math.max(0, Math.ceil(span / lk.span) - 1);
      const U = Array.from({ length: nm + 2 }, (_, i) => i / (nm + 1)); if (!mids(U, s0, s1, span, lk.two)) continue;
      for (let i = 0; i < k; i++) { const p = lerp(e0, e1, i / k), r = lerp(e0, e1, (i + 1) / k); piece(n, p[0], Y0 + (Y1 - Y0) * i / k, p[1], r[0], Y0 + (Y1 - Y0) * (i + 1) / k, r[1]); }
      for (let i = 0; i <= nm + 1; i++) { const u = U[i], p = lerp(s0, s1, u), h = Y0 + (Y1 - Y0) * (dist(e0, p) / L) - lk.bed; if (i === 0) pair(a, ua, h, lk.post, lk.two); else if (i === nm + 1) pair(b, ub, h, lk.post, lk.two); else free(p[0], p[1], h, lk.post, lk.two); }
      return done('laube');
    }
    // 3) Leine: an einer breiten Wand in Leinenhöhe (kein Pfahl, Taubenschlag oder Schild), sonst an einem Pfahl auf freiem Boden vor dem Haus
    const nl = `s${st}_leine`, nmast = `s${st}_mast`; if (!LIB[nl]) return null; let best = null;
    for (const d of D) { const [a, b] = sides(d); for (const y of LY) {
      const end = s => { const F = s.f(.28), k = lv(y), t = F.t[k]; if (t >= .3 && F.v[k] && F.o[k] <= t + .25) return { t: t - .02, wall: 1 }; const u = s.foot(s.reach(.35, y, .1) + .12, [0], .5, clear); return u < 0 ? null : { t: u, wall: 0 }; };
      const ea = end(a), eb = end(b); if (!ea || !eb) continue; const score = ea.wall + eb.wall - Math.abs(d) * .1; if (!best || score > best.score) best = { score, a, b, ea, eb, y }; if (ea.wall && eb.wall) break; }
      if (best?.score >= 2) break; }
    if (!best || !LIB[nmast] && !(best.ea.wall && best.eb.wall)) return null;
    { const { a, b, ea, eb, y } = best, p0 = a.at(ea.t), p1 = b.at(eb.t), Y0 = a.g + y, Y1 = b.g + y, L = dist(p0, p1); if (L < .3 || L > 7.5 || (q.ax ? p1[1] - p0[1] : p1[0] - p0[0]) < .3) return null;      // die Enden dürfen sich nicht überkreuzen
      const k = Math.max(2, Math.round(L / .55)), sag = Math.min(.3, .04 + L * .045), pt = u => { const p = lerp(p0, p1, u); return [p[0], Y0 + (Y1 - Y0) * u - sag * 4 * u * (1 - u), p[1]]; };
      for (let i = 0; i < k; i++) { const p = pt(i / k), r = pt((i + 1) / k); piece(nl, p[0], p[1], p[2], r[0], r[1], r[2]); }
      if (!ea.wall) pair(a, ea.t, Y0 + .02, nmast, 0); if (!eb.wall) pair(b, eb.t, Y1 + .02, nmast, 0); }
    return done('leine');
  }
}
