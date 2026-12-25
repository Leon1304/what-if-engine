// Handelsroute im Bild (Regeln in route.js): Straße im Wegenetz, Gleise, Kutschen, Züge und Handelsschiffe. Die Modelle liegen in assets/route.glb (blender/route.py).
// Die Strecke besteht aus Zellen; gezeichnet wird eine geglättete Linie darüber. Alles hier folgt nur dem Fahrplan der Simulation und ändert ihn nie.
import * as THREE from 'three'; import { C, baseLook } from './data.js'; import { RAIL } from './route.js'; import { LIB, loadFile } from './assets.js'; import { J } from './figs.js'; import { WATER } from './terrain.js';
const STEP = .3, SOFT = 6, LANE = .3, BED = .13, PIECE = .75, HZ = 10, M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), S = new THREE.Vector3(1, 1, 1), E = new THREE.Euler(0, 0, 0, 'YXZ'), WHITE = new THREE.Color(1, 1, 1), wrap = (x, n) => ((x % n) + n) % n, turn = a => a - Math.round(a / 6.2832) * 6.2832;
const TRAIN = [['rt_loco', 0], ['rt_tender', -1.45], ['rt_box', -2.74], ['rt_flat', -4.1], ['rt_box', -5.46]];
export const loadRoute = () => loadFile('route').catch(() => null);

// ---------- Geglättete Linie ----------
const CURVE = new WeakMap();
// Punkte alle STEP Einheiten auf dem Rundkurs, über ein kurzes Fenster gemittelt; nach dem Laden rechnet sie jede Welt neu
export function curve(W, l) {
  let q = CURVE.get(l); if (q) return q; const N = W.N, n = Math.max(1, Math.round(l.len / STEP)), X = new Float32Array(n), Z = new Float32Array(n), mid = new Map(); for (const [x, y, w, h] of W.M.bridges) for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) mid.set(j * N + i, w > h ? [0, (y + h / 2) * C] : [(x + w / 2) * C, 0]);
  const at = c => { const m = mid.get(c); return [m?.[0] || (c % N + .5) * C, m?.[1] || (((c / N) | 0) + .5) * C]; }; let k = 0;      // über Brücken in der Mitte
  for (let i = 0; i < n; i++) { const s = i / n * l.len; while (k < l.cells.length - 1 && l.L[k + 1] <= s) k++; const a = at(l.cells[k]), b = at(l.cells[(k + 1) % l.cells.length]), d = l.L[k + 1] - l.L[k], u = d ? (s - l.L[k]) / d : 0; X[i] = a[0] + (b[0] - a[0]) * u; Z[i] = a[1] + (b[1] - a[1]) * u; }
  const P = new Float32Array(n * 2); for (let i = 0; i < n; i++) { let x = 0, z = 0; for (let j = -SOFT; j <= SOFT; j++) { const o = wrap(i + j, n); x += X[o]; z += Z[o]; } P[i * 2] = x / (SOFT * 2 + 1); P[i * 2 + 1] = z / (SOFT * 2 + 1); }
  // Einmal gebaute Abschnitte: Hinweg mit Kehre und die Kehre am Anfang. Der Rückweg liegt auf dem Hinweg
  const m = l.path.length, end = l.cells.indexOf(l.path[m - 1], m), i1 = end < 0 ? m - 1 : end, back = Math.min(l.cells.length, i1 + m - 1); q = { P, n, len: l.len, runs: [[0, l.L[i1]], [l.L[back], l.len]].filter(r => r[1] - r[0] > .1) }; CURVE.set(l, q); return q;
}
const spot = (q, x, o) => { const f = wrap(x, q.len) / q.len * q.n, i = Math.floor(f) % q.n, j = (i + 1) % q.n, u = f - Math.floor(f), P = q.P; o[0] = P[i * 2] + (P[j * 2] - P[i * 2]) * u; o[1] = P[i * 2 + 1] + (P[j * 2 + 1] - P[i * 2 + 1]) * u; return o; };
// Für das Wegenetz (roads.js): Zellen und Linie je Landstrecke, Maße in Zellen
export function beds(W) { return (W.lines || []).filter(l => l.kind === 'land').map(l => { const q = curve(W, l), o = [0, 0]; q.beds ||= { P: [...new Set(l.cells)], L: q.runs.map(([a, b]) => { const L = [], n = Math.max(1, Math.round((b - a) / 1.2)); for (let i = 0; i <= n; i++) { spot(q, a + (b - a) * i / n, o); L.push([o[0] / C, o[1] / C]); } return L; }) }; return q.beds; }); }

// ---------- Gleise und Fahrzeuge ----------
export class RouteView {
  constructor(v) { this.v = v; this.cars = new Map(); this.rails = new Map(); this.go = []; }
  // Gleisstücke einer Strecke, vom ausbauenden Posten aus nach beiden Seiten
  _track(l, by) {
    let L = this.rails.get(l); if (L) return L; const fx = this.v.fx, q = curve(this.v.W, l), a = [0, 0], b = [0, 0]; L = []; const from = l.stops.find(s => s[1] === by)?.[0] ?? 0; for (const [s, e] of q.runs) { const n = Math.max(1, Math.round((e - s) / PIECE)), d = (e - s) / n; for (let i = 0; i < n; i++) { const m = s + (i + .5) * d; spot(q, m - d / 2, a); spot(q, m + d / 2, b); const dx = b[0] - a[0], dz = b[1] - a[1], g = Math.hypot(dx, dz) || 1e-6, ya = fx.gy(a[0], a[1]), yb = fx.gy(b[0], b[1]); let w = Math.abs(m - from); w = Math.min(w, l.len - w); L.push({ x: (a[0] + b[0]) / 2, y: (ya + yb) / 2, z: (a[1] + b[1]) / 2, a: Math.atan2(dx, dz), t: -Math.atan2(yb - ya, g), s: Math.hypot(g, yb - ya) / PIECE * 1.03, w }); } }
    const top = L.reduce((m, r) => Math.max(m, r.w), 1); for (const r of L) r.w /= top; this.rails.set(l, L); return L;
  }
  // Ort eines Fahrzeugs zwischen zwei Takten, mit weichem Anfahren und Bremsen
  _at(l, k, c) { const W = this.v.W, key = W.lines.indexOf(l) * 16 + k + (l.lv ? 8 : 0); let s = this.cars.get(key); if (!s) this.cars.set(key, s = { p: c.x, q: c.x, x: c.x, t: W.t, sp: 0, roll: 0, ph: 0 }); if (s.t !== W.t) { s.t = W.t; s.p = s.q; s.q = c.x; } let d = s.q - s.p; if (d < -l.len / 2) d += l.len; const to = wrap(s.p + d * this.v.mix, l.len); let g = to - s.x; g -= Math.round(g / l.len) * l.len; if (Math.abs(g) > 6) { s.x = to; g = 0; } const m = g * Math.min(1, this.v.dt * (l.lv ? 4 : 6)); s.x = wrap(s.x + m, l.len); const v = this.v.dt > 0 ? m / this.v.dt : 0; s.sp += (v - s.sp) * Math.min(1, this.v.dt * 8); s.roll += m; return s; }
  // Ein Teil auf der Linie: Richtung und Neigung aus zwei Punkten davor und dahinter
  _place(q, x, half, side, up, o) { const fx = this.v.fx, a = [0, 0], b = [0, 0]; spot(q, x - half, a); spot(q, x + half, b); const dx = b[0] - a[0], dz = b[1] - a[1], g = Math.hypot(dx, dz) || 1e-6, nx = -dz / g * side, nz = dx / g * side, ya = fx.gy(a[0] + nx, a[1] + nz), yb = fx.gy(b[0] + nx, b[1] + nz); o.x = (a[0] + b[0]) / 2 + nx; o.z = (a[1] + b[1]) / 2 + nz; o.y = (ya + yb) / 2 + up; o.a = Math.atan2(dx, dz); o.t = -Math.atan2(yb - ya, g); return o; }
  _put(n, o, seed = 0, roll = 0) { M.compose(V.set(o.x, o.y, o.z), Q.setFromEuler(E.set(o.t, o.a, roll)), S); this.v.put(n, M, WHITE, 0, 0, seed); }
  frame(dt, on) {
    const v = this.v, W = v.W, fx = v.fx, N = v.light.night, o = {}; this.go.length = 0; if (!LIB.rt_coach) return; if (this.nb !== v.bs.size) { this.nb = v.bs.size; this.rails.clear(); }      // neue Häuser ebnen den Boden: Gleise neu auflegen
    W.lines.forEach((l, i) => {
      if (l.kind === 'fix') return; const q = curve(W, l); if (l.kind === 'land' && (l.lv || l.up)) this._rails(l, on);
      l.cars.forEach((c, k) => {
        const s = this._at(l, k, c), mv = s.sp > .25; spot(q, s.x, this.o ||= [0, 0]); const [x, z] = this.o; if (!v.sees(x, z)) return; this.go.push({ x, y: z, k: l.kind === 'sea' ? 'ship' : l.lv ? 'rail' : 'coach', mv }); if (!on(x, z)) return;
        if (l.kind === 'sea') this._ship(l, q, s, i, mv, dt, N, o); else if (l.lv) this._train(q, s, i, mv, dt, on, N, o); else this._coach(q, s, i * 4 + k, mv, dt, N, o); J.fill(0);
      });
    });
  }
  _rails(l, on) { const v = this.v, W = v.W, L = this._track(l, l.by), k = l.lv ? 2 : 1 - (l.up - W.t - v.mix) / (RAIL.time * HZ); J.fill(0); let end = null; for (const r of L) { if (r.w > k || !on(r.x, r.z) || !v.knows(r.x, r.z)) { if (!l.lv && r.w > k && r.w < k + .012) end = r; continue; } M.compose(V.set(r.x, r.y - .01, r.z), Q.setFromEuler(E.set(r.t, r.a, 0)), S.set(1, 1, r.s)); v.put('rt_rail', M, WHITE); } S.set(1, 1, 1); if (end && on(end.x, end.z) && v.sees(end.x, end.z) && v.fx.rnd() < v.dt * 5) v.fx.dust(end.x, end.y, end.z, .3, 3, 0xb3a68c, .6); }
  _coach(q, s, id, mv, dt, N, o) {
    const v = this.v, fx = v.fx, W = v.W, wet = W.ter[W.pf.cell(...this.o)] === 2 && !W.M.ex?.ice; s.ph += dt * s.sp * 2.7; J.fill(0); const k = mv ? Math.min(1, s.sp / 2.4) * .62 : 0; J[2] = Math.sin(s.ph) * k; J[3] = Math.sin(s.ph + 2.9) * k; J[4] = Math.sin(s.ph + 3.4) * k; J[5] = Math.sin(s.ph + .4) * k;
    this._place(q, s.x + 1.22, .3, LANE, mv ? Math.abs(Math.sin(s.ph)) * .025 : 0, o); this._put('rt_team', o, id); J.fill(0); J[2] = s.roll / .185; this._place(q, s.x, .4, LANE, 0, o); this._put('rt_coach', o, id, mv ? Math.sin(s.roll * 2.3) * .018 : 0);
    const S1 = Math.sin(o.a), C1 = Math.cos(o.a); if (N > .05) { v.light.put(o.x + S1 * .3, o.y + .7, o.z + C1 * .3, 3.6, .6 * N); }
    if (mv && v.zoom < 60) { if (wet) { if (fx.rnd() < dt * 7) fx.foam(o.x, WATER + .02, o.z, .1, .4, .9, .6); } else if (!W.rain && !W.deck[W.pf.cell(o.x, o.z)] && fx.rnd() < dt * (v.o.low ? 3 : 8)) fx.p(o.x - S1 * .5, o.y + .08, o.z - C1 * .5, fx.r(-.3, .3), .35, fx.r(-.3, .3), fx.r(.9, 1.6), .14, .62, 0, baseLook(W.cfg.look) === 2 ? 0xe4ebf2 : 0xbba884, .32, { drag: 2, wind: .7, spin: .2 }); }
  }
  _train(q, s, id, mv, dt, on, N, o) {
    const v = this.v, fx = v.fx; J.fill(0); J[2] = s.roll / .16; TRAIN.forEach(([n, d], i) => { this._place(q, s.x + d, .42, 0, BED, o); if (!on(o.x, o.z)) return; this._put(n, o, id + i, mv ? Math.sin(s.roll * 1.7 + i) * .008 : 0); if (i) return;
      const a = Math.sin(o.a), c = Math.cos(o.a), X = o.x + a * .56, Z = o.z + c * .56, Y = o.y + 1.12; if (fx.rnd() < dt * (mv ? (v.o.low ? 6 : 15) : 3)) fx.puff(X + fx.r(-.04, .04), Y, Z + fx.r(-.04, .04), fx.r(-.15, .15), fx.r(1, 1.7), fx.r(-.15, .15), fx.rnd() < .35 ? 0x8d8a88 : 0xe9e8e6, fx.r(.75, 1.25), fx.r(1.3, 2.3), .55);
      if (!mv && fx.rnd() < dt * 5) fx.puff(o.x + c * .3, o.y + .15, o.z - a * .3, c * .9, .15, -a * .9, 0xf2f4f5, .5, .8, .5); if (N > .05) { v.light.put(X + a * 1.5, o.y + .7, Z + c * 1.5, 4.6, .42 * N, 0xffe2a8, 0); v.light.put(o.x - a * .5, o.y + .5, o.z - c * .5, 2.6, .7 * N); } });
  }
  _ship(l, q, s, id, mv, dt, N, o) {
    const v = this.v, fx = v.fx, t = fx.t; s.ph += dt; const a = [0, 0], b = [0, 0]; spot(q, s.x - .9, a); spot(q, s.x + .9, b); const want = Math.hypot(b[0] - a[0], b[1] - a[1]) > .2 ? Math.atan2(b[0] - a[0], b[1] - a[1]) : s.a ?? 0; s.a = s.a == null ? want : s.a + turn(want - s.a) * Math.min(1, dt * 1.6); o.x = this.o[0]; o.z = this.o[1]; o.y = WATER + .05 + Math.sin(t * 1.1 + id) * .03; o.a = s.a; o.t = Math.sin(t * .9 + id) * .018;
    J.fill(0); if (l.lv) J[2] = s.roll * 1.6; else J[6] = Math.sin(t * .5 + id) * .1; this._put(l.lv ? 'rt_steam' : 'rt_ship', o, id, Math.sin(t * .8 + id * 2) * .025); const S1 = Math.sin(s.a), C1 = Math.cos(s.a);
    if (mv && fx.rnd() < dt * (v.o.low ? 5 : 14)) { const w = fx.r(-.45, .45); fx.foam(o.x - S1 * 1.6 + C1 * w, WATER + .02, o.z - C1 * 1.6 - S1 * w, .16, l.lv ? .9 : .6, 1.6, .5); } if (l.lv && mv && fx.rnd() < dt * 12) { const w = fx.rnd() < .5 ? .8 : -.8; fx.foam(o.x - S1 * .5 + C1 * w, WATER + .03, o.z - C1 * .5 - S1 * w, .16, .6, 1, .7); }
    if (l.lv && fx.rnd() < dt * (mv ? 9 : 3)) fx.puff(o.x - S1 * .62, o.y + 1.7, o.z - C1 * .62, fx.r(-.15, .15), fx.r(.8, 1.4), fx.r(-.15, .15), 0xb9b5b0, fx.r(.8, 1.3), fx.r(1.4, 2.4), .5); if (N > .05) v.light.put(o.x - S1 * 1.3, o.y + 1.2, o.z - C1 * 1.3, 4, .7 * N);
  }
  // Ware wird abgeladen: kurzer Glanz über der Rampe
  cargo([, , id]) { const s = this.v.bs.get(id); if (!s || !this.v.sees(s.b.cx, s.b.cy)) return; const b = s.b, fx = this.v.fx; for (let i = 0; i < 3; i++) fx.gleam(b.cx + fx.r(-.9, .9), s.y + fx.r(.5, 1.3), b.cy + fx.r(.2, 1), .3); fx.dust(b.cx, s.y, b.cy + 1.1, .4, 4, 0xc9b48c, .5); }
  reset() { this.cars.clear(); this.rails.clear(); }
}
