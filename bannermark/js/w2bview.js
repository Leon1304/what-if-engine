// Was man von den Völkern 50–53 sieht: Fallschirme, Federsprünge, Erdhaufen und Tunnel, Schrott, brennende Schiffe, müde Uhrwerke, Schlag der Großen Uhr. Reines Bild (Regeln in w2b.js). Fehlt ein Modell, steht ein Ersatz aus vorhandenen Teilen da
import * as THREE from 'three'; import { LIB } from './assets.js'; import { C, FACTIONS } from './data.js'; import { J } from './figs.js'; import { hash } from './num.js'; import { T as TILE } from './fx.js'; import { WATER } from './terrain.js'; import { SCHIRM, SCHROTT, TUNNEL, WERK, HORST, worn } from './w2b.js';
const M = new THREE.Matrix4(), V = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(1, 1, 1), Y = new THREE.Vector3(0, 1, 0), { min, max, sin, cos, PI } = Math, HIGH = 5.4;
const fall = (v, u) => max(0, min(1, (u.cf - v.W.t - v.mix + 1) / SCHIRM.fall));      // 1 = gerade gesprungen, 0 = am Boden
// Höhe einer Figur über dem Boden (aus _units)
export function hoch(v, u) { if (u.cf > v.W.t) return fall(v, u) * HIGH; if (u.hj) { const k = max(0, min(1, (v.W.t + v.mix - u.hj[4]) / u.hj[5])); return sin(k * PI) * 2.4; } return 0; }
// Modell am Schirm; ohne eigenes Modell bleibt die Figur, der Schirm kommt aus schirm()
export const mann = (v, u, n) => (u.cf > v.W.t && LIB[n + '_1'] ? n + '_1' : n);
function schirm(v, u, x, y, z) { const fx = v.fx, c = v.col(u.p), k = min(1, (1 - fall(v, u)) * 6); for (let i = 0; i < 7; i++) { const a = i / 6 * 2 * PI, r = i === 6 ? 0 : .34 * k; fx.put(x + cos(a) * r, y + 1.6 + (i === 6 ? .16 : 0), z + sin(a) * r, .4 * k, [i % 2 ? .5 : .12 + c.r * .6, i % 2 ? .46 : .12 + c.g * .6, i % 2 ? .4 : .12 + c.b * .6], .95, a, TILE.ball, 0, 0, 0); if (i < 6) for (let j = 1; j < 5; j++) fx.put(x + cos(a) * r * j / 5, y + .8 + j * .18, z + sin(a) * r * j / 5, .025, [.85, .8, .7], .8, 0, TILE.dot); } }
export const w2bView = {
  $schlag([, , , x, z], T) { this.waves.push({ x, z, r: 16, t: T, c: 0xffd76a }); },
  $landung([, id], T, fx) { const u = this.W.id.get(id); if (u && this.zoom < 70 && this.sees(u.x, u.y)) fx.dust(u.x, fx.gy(u.x, u.y), u.y, .4, 8, 0xb5a080, .7); void T; },
  $hopp([, id], T, fx) { const u = this.W.id.get(id); if (u && this.zoom < 60 && this.sees(u.x, u.y)) fx.dust(u.x, fx.gy(u.x, u.y), u.y, .3, 6, 0xb5a080, .5); void T; },
  $schrott([, p, x, z], T, fx) { if (!this.sees(x, z)) return; const y = fx.gy(x, z); for (let i = 0; i < 4; i++) fx.gleam(x + fx.r(-.25, .25), y + fx.r(.2, .8), z + fx.r(-.25, .25), .2, 0xffd76a); void T; void p; },
  $tungrab([, , x, z], T, fx) { if (this.sees(x, z)) fx.earth(x, fx.gy(x, z), z, .5); void T; },
  $tunnel([, , x, z, X, Z], T, fx) { for (const [a, b] of [[x, z], [X, Z]]) if (this.sees(a, b)) { fx.earth(a, fx.gy(a, b), b, .8); fx.dust(a, fx.gy(a, b), b, .8, 12, 0x9a8a6c, .9); } void T; },
  $tunein([, , x, z], T, fx) { if (this.zoom < 60 && this.sees(x, z)) fx.dust(x, fx.gy(x, z), z, .4, 4, 0x9a8a6c, .5); void T; }, $tunaus([, , x, z], T, fx) { if (this.zoom < 60 && this.sees(x, z)) fx.dust(x, fx.gy(x, z), z, .5, 6, 0x9a8a6c, .6); void T; },
  $tunzu([, , x, z, X, Z], T, fx) { for (const [a, b] of [[x, z], [X, Z]]) if (this.sees(a, b)) { fx.dust(a, fx.gy(a, b), b, 1, 16, 0x9a8a6c, 1); fx.burst(a, fx.gy(a, b) + .2, b, 0x7a6a50, 10, 2, .12, 1, 1); } void T; },
  // Jedes Bild
  _w2b(dt, on) {
    const W = this.W; if (!W.w2b) return; const fx = this.fx, B = this.bars, t = fx.t, T = W.t, far = this.zoom > 62, me = this.me;
    // Erdhaufen: beide Enden, für jeden sichtbar, der hinsieht. Wer einen zuschüttet, sieht den Ring schrumpfen
    for (const g of W.tn || []) { const L = Math.hypot(g.X - g.x, g.Y - g.y) || 1, dx = (g.X - g.x) / L, dz = (g.Y - g.y) / L, mine = me < 0 || W.ally(me, g.p); for (let i = 0; i < 2; i++) { const x = i ? g.X : g.x, z = i ? g.Y : g.y; if (!on(x, z) || !(mine || this.sees(x, z))) continue; const y = fx.gy(x, z), a = i ? Math.atan2(dx, dz) : Math.atan2(-dx, -dz), k = min(1, (T - g.t0 + this.mix) / 12), n = LIB.p_erdhaufen ? 'p_erdhaufen' : null; J.fill(0);
      if (n) { M.compose(V.set(x, y - (1 - k) * .5, z), Q.setFromAxisAngle(Y, a), S.setScalar(1)); this.put(n, M, this.col(g.p)); } else { B._mark(x, y + .04, z, 0, .5 * k, .5 * k, 6, .2, 0x0c0906, 1); if (LIB.p_stone) for (let j = 0; j < 11; j++) { const b = a + .6 + j / 10 * (2 * PI - 1.2), s = 1.6 + hash(g.id, j) * 1.4; M.compose(V.set(x + sin(b) * .62, y + .06, z + cos(b) * .62), Q.setFromAxisAngle(Y, b * 3), S.setScalar(s * k)); this.put('p_stone', M); } }
      if (!far) B.ring(x, y + .02, z, .95, g.z ? 0xff5a4a : mine ? 0x8fd06a : 0xff7a4a, g.z ? .95 : .5, 1); if (g.z) B.ring(x, y + .03, z, .95 * (1 - g.z / TUNNEL.fill), 0xff5a4a, .9, 0); if (T < g.o && !far && fx.rnd() < dt * 3) fx.dust(x, y, z, .4, 3, 0x9a8a6c, .5); } }
    if (this.a2) { const c = this.a2(); if (c) { const [x, z, X, Z, why] = c, col = why ? 0xff5a4a : 0x8fd06a, n = max(2, Math.round(Math.hypot(X - x, Z - z) * 1.4)); B.range(x, z, TUNNEL.far, 0xffffff, fx.gy, .3); B.ring(X, fx.gy(X, Z), Z, .9, col, .95, 0); for (let i = 1; i < n; i++) { const a = x + (X - x) * i / n, b = z + (Z - z) * i / n; B.ring(a, fx.gy(a, b), b, .13, col, .8, 0); } } }
    // Schrott
    if (!far) for (const q of W.sc || []) { if (!on(q.x, q.y) || !this.sees(q.x, q.y)) continue; const y = fx.gy(q.x, q.y), a = hash(q.t, 3) * 6.28, k = min(1, (SCHROTT.last - (T - q.t)) / 40); J.fill(0); if (LIB.p_schrott) { M.compose(V.set(q.x, y - (1 - k) * .2, q.y), Q.setFromAxisAngle(Y, a), S.setScalar(1)); this.put('p_schrott', M); } else if (LIB.p_stone) for (let i = 0; i < 4; i++) { M.compose(V.set(q.x + sin(a + i * 1.6) * .16, y + .03, q.y + cos(a + i * 1.6) * .16), Q.setFromAxisAngle(Y, a + i), S.setScalar(1.1 * k)); this.put('p_stone', M, this.col(-1)); } if (fx.rnd() < dt * .35) fx.gleam(q.x + fx.r(-.15, .15), y + .2, q.y + fx.r(-.15, .15), .2, 0xffd76a); }
    // Reichweite der Uhren und Horste am ausgewählten Gebäude
    if (this.sel.size === 1) { const b = W.id.get([...this.sel][0]); if (b?.k === 'b' && b.p === me && b.done) { const F = FACTIONS[W.P[me].f]; if (F.mod.brass && (b.t === 'uniq' || b.t === 'hall' || b.t === 'castle' || b.t === 'tower' || b.t === 'gtower')) B.range(b.cx, b.cy, WERK.r + b.w * C / 2, 0xffd76a, fx.gy, .45); if (b.t === 'uniq' && F.uniq.roost) B.range(b.cx, b.cy, HORST.r, 0x8fd06a, fx.gy, .45); } }
    for (const u of W.U) {
      if (!(u.cf > T || u.bu > T || u.uz != null) || u.dead || u.in || !on(u.x, u.y) || !this.sees(u.x, u.y)) continue; const v = this.us.get(u.id); if (!v) continue; const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix, y = fx.gy(x, z);
      if (u.cf > T) { const h = hoch(this, u); B._mark(x, y + .02, z, 0, .4, .4, 6, .4, 0x05070a, .7); if (!LIB[this.model(u.t, u.p, u.id) + '_1'] && !far) schirm(this, u, x, y + h, z); }
      if (u.bu > T) for (let i = 0; i < 2; i++) { const a = v.a, o = (i - .5) * 1.1, X = x + sin(a) * o, Z = z + cos(a) * o; fx.flame(X, WATER + .6, Z, .34); this.light.put(X, 1.2, Z, 4, .6); }
      if (u.uz != null && !far && u.p === me) { const k = worn(W, u); if (k > .3 && fx.rnd() < dt * (.3 + k)) fx.p(x, y + .75, z, 0, .35, 0, .9, .05, .14, 0, 0x8a8078, .5, { drag: 1, wind: .4 }); }
    }
  },
};
