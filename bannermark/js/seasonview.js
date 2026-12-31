// Jahreszeiten zeigen: stellt je Bild die gemeinsamen Werte (seasonfx.js) nach der Uhr von W.jz ein, dazu Licht, Schneefall, Blätter und Minikarte. Ändert nichts an der Simulation und baut nichts neu.
import * as THREE from 'three';
import { C, baseLook } from './data.js'; import { HZ } from './sim.js'; import { SNOW, BLUM } from './assets.js'; import { JAHR, KAHL, EIS, EISK, EISM, noIce } from './seasonfx.js'; import { SPRING, SUMMER, AUTUMN, WINTER, DRY, WET, YEAR, left } from './season.js';
const sm = (a, b, v) => { v = Math.min(1, Math.max(0, (v - a) / (b - a))); return v * v * (3 - 2 * v); }, KEYS = ['snow', 'aut', 'bloom', 'dry', 'bare'];
// Zielwerte zur Zeit t in der Jahreszeit s (Sekunden seit Anfang, r = bis zum Ende)
function want(s, t, r, cold) {
  const o = { snow: 0, aut: 0, bloom: 0, dry: 0, bare: 0 };
  if (s === SPRING) { const k = 1 - sm(0, 40, t); o.snow = k * .55; o.bare = 1 - sm(8, 55, t); o.aut = (1 - sm(0, 30, t)) * .6; o.bloom = sm(18, 60, t) * sm(0, 45, r); }
  if (s === SUMMER) { o.dry = sm(20, 120, t) * .28 * sm(0, 40, r); o.aut = (1 - sm(0, 25, r)) * .22; }
  if (s === AUTUMN) { o.aut = .22 + .78 * sm(0, 70, t); o.bare = .15 * sm(60, 140, t) + .5 * (1 - sm(0, 70, r)); o.snow = 0; }
  if (s === WINTER) { o.aut = 1 - .4 * sm(20, 170, t); o.bare = .65 + .35 * sm(0, 30, t); o.snow = sm(0, 38, t) * (1 - .45 * (1 - sm(0, 28, r))); }
  if (s === DRY) o.dry = sm(0, 60, t) * .8 * sm(-20, 25, r); if (s === WET) o.dry = -sm(0, 50, t) * sm(-20, 40, r);
  if (cold) { o.snow = s === WINTER ? .74 + .26 * sm(0, 40, t) : s === SPRING ? .62 : s === SUMMER ? .52 : .74; o.bloom = o.dry = 0; o.aut *= .4; o.bare = Math.min(.25, o.bare * .3); } return o;
}
export class SeasonView {
  constructor(v) {
    const W = this.W = v.W; this.v = v; this.cold = baseLook(W.cfg.look) === 2; this.now = null; this.key = ''; this.fall = 0; this.blum = BLUM.value; this.on = !!W.jz; JAHR.value.set(0, 0, 0, 0); KAHL.value = 0; noIce(); if (!this.on) return; const N = W.N;
    this.tex = new THREE.DataTexture(new Uint8Array(N * N), N, N, THREE.RedFormat); this.tex.magFilter = this.tex.minFilter = THREE.LinearFilter; this.tex.unpackAlignment = 1; EIS.value = this.tex; this.base = SNOW.value; this.step(0, true);
  }
  // Welche Zellen sind gerade Eis? Furten gehören dazu, wenn sie an gefrierendem Wasser liegen
  _mask() {
    const { W } = this, J = W.jz, N = W.N, key = `${J.s === WINTER || J.st}|${J.X.length}|${J.st > 0}`; if (key === this.key) return; this.key = key; const d = this.tex.image.data; d.fill(0); if (!W.fzL.length || !(J.s === WINTER || J.st)) { this.tex.needsUpdate = true; return; }
    const Q = [...W.fzL]; for (const c of Q) d[c] = 255; for (let h = 0; h < Q.length; h++) for (const i of [1, -1, N, -N]) { const e = Q[h] + i; if (e < 0 || e >= N * N || d[e]) continue; if (W.ter[e] === 2 && !W.M.ex?.ice) { d[e] = 255; Q.push(e); } }
    // Ufer mitnehmen, damit das Eis bis an die Wasserlinie reicht; den Rand der Karte ebenso
    const R = d.slice(); for (let c = 0; c < N * N; c++) if (!R[c] && (W.ter[c] !== 1 || !(c % N > 2 && c % N < N - 3 && c > N * 3 && c < N * (N - 3)))) for (const i of [1, -1, N, -N, N + 1, N - 1, -N + 1, -N - 1]) if (R[c + i] && Math.abs((c + i) % N - c % N) < 2) { d[c] = 255; break; }
    for (let k = 0; k < 3; k++) for (let c = 0; c < N * N; c++) { const x = c % N, y = (c / N) | 0; if ((x < 3 || y < 3 || x > N - 4 || y > N - 4) && !d[c] && W.ter[c] === 1) for (const i of [1, -1, N, -N]) if (d[c + i]) { d[c] = 255; break; } }
    for (const c of J.X) d[c] = 0; this.tex.needsUpdate = true;
  }
  step(dt, hard) {
    const { W, v } = this; if (!this.on) return; const J = W.jz, T = W.t + (v.mix || 0), q = want(J.s, (T - J.t0) / HZ, (J.t1 - T) / HZ, this.cold), n = this.now ||= { ...q }; for (const k of KEYS) { const d = q[k] - n[k], m = hard ? 9 : dt * .35; n[k] += Math.max(-m, Math.min(m, d)); }
    if (dt > 0 && !hard && Math.abs(q.snow - n.snow) + Math.abs(q.aut - n.aut) > 1.2) for (const k of KEYS) n[k] = q[k];      // Sprung (Laden, Prüfung)
    SNOW.value = this.cold ? n.snow : n.snow * .78; JAHR.value.set(this.cold ? n.snow * .8 : n.snow, n.aut, n.bloom, n.dry); KAHL.value = n.bare; BLUM.value = this.blum * Math.max(0, 1 + n.bloom * .7 - n.aut * .8 - n.snow * 2 - Math.max(0, n.dry) * .5);
    this._mask(); const K = EISK.value, t = (T - J.t0) / HZ, r = left(W) - (v.mix || 0) / HZ; if (J.s === WINTER || J.st) { K.x = J.st === 2 ? 1 : sm(-2, YEAR.set + 5, t); K.y = J.st === 2 ? Math.min(1, 1 - r / YEAR.warn) : 0; K.z = 0; this.melt = 0; if (J.st === 2 && r < .5) K.z = .1; } else if (J.s === SPRING && t < 24 && W.fzL.length && this.key) { K.x = 1; K.y = 1; K.z = Math.min(1, .12 + t / 24); this._keep(); } else K.x = K.y = K.z = 0;
    const S = v.light?.sun?.shadow; if (S?.matrix && v.light.sun.castShadow !== false) { EISM.value.copy(S.matrix); K.w = v.o.low ? 0 : 1; }
    // Schneefall: am Winteranfang dicht, danach in Schauern. Nieselregen in der Regenzeit
    const sn = J.s === WINTER ? Math.max(sm(-4, 6, t) * (1 - sm(30, 48, t)) * .9, .55 * sm(.62, .8, .5 + .5 * Math.sin(t * .11 + 2)) * sm(20, 40, r)) : 0, dr = J.s === WET ? .34 * sm(.35, .7, .5 + .5 * Math.sin(t * .09)) * sm(5, 25, t) * sm(0, 15, r) : 0; this.snowing = sn; this.drizzle = dr; if (dt > 0) this._air(dt, n);
  }
  // Nach dem Aufbrechen treiben die Schollen noch kurz, obwohl die Zellen schon frei sind
  _keep() { if (this.melt) return; this.melt = 1; const { W } = this, d = this.tex.image.data; for (const c of W.fzL) d[c] = 255; this.tex.needsUpdate = true; this.key = `false|0|false`; }
  // Einzelne Blätter und Blüten unter Laubbäumen im Bild
  _air(dt, n) {
    const { W, v } = this, fx = v.fx; if (!fx || v.zoom > 62 || this.cold || v.o.low) return; const k = n.aut * (1 - n.snow) * .9 + n.bloom * .8; if (k < .1) return; for (let i = 0, m = dt * 90 * k + fx.rnd() | 0; i < Math.min(6, m); i++) { const x = v.tx + fx.r(-1, 1) * v.span * .8, z = v.tz + fx.r(-1, 1) * v.span * .6, c = W.pf.cell(x, z); if (W.res[c] !== 1 || !v.sees(x, z)) continue; const y = fx.gy(x, z); fx.leafs(x, y + fx.r(1, 2.6), z, n.bloom > n.aut); }
  }
  // Farbton fürs Licht: Winter kühl und etwas matter, Herbst warm
  light(sun, sky) { const n = this.now; if (!n || this.cold) return 1; const a = n.aut * (1 - n.snow), s = n.snow; sun.r *= 1 + a * .05 - s * .04; sun.g *= 1 - a * .02; sun.b *= 1 - a * .12 + s * .05; sky.b *= 1 + s * .05; return 1 - s * .09; }
  drop() { this.tex?.dispose(); noIce(); JAHR.value.set(0, 0, 0, 0); KAHL.value = 0; }
}
// Minikarte: Farbschleier über dem Land und die Eisflächen
export function miniSeason(M, W, ter) { const J = W.jz; if (!J || M.eis === J.st) return; const old = M.eis | 0; M.eis = J.st; const N = W.N, X = new Set(J.st ? J.X : M.eisX || []); if (J.st) M.eisX = J.X.slice(); if (!old && !J.st) return; M.bg.fillStyle = `rgb(${J.st === 1 ? [206, 228, 238] : J.st === 2 ? [150, 192, 212] : ter})`; for (const c of W.fzL) if (!X.has(c) && !W.deck[c]) M.bg.fillRect(c % N, (c / N) | 0, 1, 1); }
export function miniTint(g, Z, v) { const n = v.jahr?.now; if (!n) return; for (const [k, c] of [[v.jahr.cold ? 0 : n.snow * .42, '236,242,250'], [n.aut * (1 - n.snow) * .2, '196,120,30'], [Math.max(0, n.dry) * .14, '214,180,90'], [n.bloom * .08, '120,220,90']]) if (k > .01) { g.fillStyle = `rgba(${c},${k.toFixed(3)})`; g.fillRect(0, 0, Z, Z); } }
