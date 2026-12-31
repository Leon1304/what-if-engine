// Was man vom Helden und den eroberbaren Orten sieht: Ringe, Schein, Feldlager, Pfeilhagel, Einnahme. Reines Bild, ändert nichts an der Partie
import * as THREE from 'three'; import { ABIL, heroUnit } from './hero.js'; import { PLACE, isPlace, placeR } from './places.js'; import { COLORS } from './data.js'; import { LIB } from './assets.js'; import { J } from './figs.js';
const M = new THREE.Matrix4(), V = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0), GOLD = 0xffcf5a, HEAL = 0x8ff0a0;
export const heroView = {
  $heroUse([, p, id, k, x, z, X, Z], T, fx) {
    const y = fx.gy(x, z), low = this.o.low; if (this.sees(x, z)) {
      if (k === 'cry') { this.waves.push({ x, z, r: ABIL.cry.rad, t: T, c: GOLD }); fx.glow(x, y + .6, z, 5, 1, .9, GOLD); fx.dust(x, y, z, .8, 12, 0xd8c090, 1.2); for (let i = 0; i < (low ? 5 : 12); i++) fx.gleam(x + fx.r(-1, 1), y + fx.r(.4, 1.8), z + fx.r(-.8, .8), fx.r(.3, .6)); }
      else if (k === 'camp') { fx.dust(x, y, z, 1.4, 16, 0xc9b690, 1.2); this.waves.push({ x, z, r: ABIL.camp.rad, t: T, c: HEAL }); }
      else if (k === 'shot') { const l = Math.hypot(X - x, Z - z) || 1, a = (X - x) / l, b = (Z - z) / l; fx.muzzle(x + a * .8, y + .8, z + b * .8, a, b, 1.6, 0); fx.glow(x, y + .8, z, 3, 1, .3, GOLD); } }
    if (k === 'ambush' && this.sees(X, Z)) this.waves.push({ x: X, z: Z, r: ABIL.ambush.rad, t: T + .5, c: 0xff7a4a });
    if (k === 'ambush') this.hops.push({ t: T + .9, fn: () => { if (!this.sees(X, Z)) return; const h = fx.gy(X, Z); fx.dust(X, h, Z, 2.2, 22, 0xb9a27c, 1.3); fx.burst(X, h + .3, Z, 0x8a6a42, 14, 3, .06, 1.6); } });
  },
  $heroLv([, p, id], T, fx) { const v = this.us.get(id); if (!v || !this.sees(v.x, v.y)) return; const y = fx.gy(v.x, v.y); fx.glow(v.x, y + .8, v.y, 5, 1.2, 1.4, GOLD); this.waves.push({ x: v.x, z: v.y, r: 2.6, t: T, c: GOLD }); for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; fx.gleam(v.x + Math.cos(a) * .6, y + .2 + i * .1, v.y + Math.sin(a) * .6, .45); } },
  $place([, p, id], T, fx) { const s = this.bs.get(id), b = s?.b; if (!b || !this.seesB(b)) return; fx.dust(b.cx, s.y, b.cy, 2.2, 14, 0xd8c8a8, 1); fx.gleam(b.cx, s.y + 2.8, b.cy, 1.2); this.waves.push({ x: b.cx, z: b.cy, r: placeR(b), t: T, c: COLORS[this.W.P[p]?.color] || GOLD }); },
  // Ort: eigenes Modell mit Fahnen in der Farbe des Besitzers, Einnahme als Ring, Quelle dampft und glitzert
  _place(b, s, n, m, col, dt, live) {
    this.put(n, m, col, 0, 0, b.id); if (!live) return; const fx = this.fx, B = this.bars, W = this.W; if (b.t === 'pspring') { if (fx.rnd() < dt * (this.o.low ? 2 : 5)) fx.gleam(b.cx + fx.r(-.8, .8), s.y + .25, b.cy + .2 + fx.r(-.7, .7), fx.r(.15, .35), 0xd8ffff); this.light.put(b.cx, s.y + .4, b.cy, 3.4, .35, 0x7fe0e8, 0); }
    for (const q of LIB[n].fire || []) { const y = s.y + q[1]; fx.flame(b.cx + q[0], y, b.cy + q[2], .28); this.light.put(b.cx + q[0], y + .2, b.cy + q[2], 3.4, .5); }
    const sel = this.sel.has(b.id); if (sel || (b.pr > 0 && b.cap >= 0)) B.range(b.cx, b.cy, placeR(b), 0xffffff, fx.gy, sel ? .5 : .3); if (sel && b.t === 'pspring') B.range(b.cx, b.cy, PLACE.pspring.rad, HEAL, fx.gy, .4); if (sel && b.t === 'pking') B.range(b.cx, b.cy, PLACE.pking.rad, HEAL, fx.gy, .4); if (sel && b.t === 'plight') B.range(b.cx, b.cy, 25 * 1.5, 0xffe9a0, fx.gy, .4); if (sel && b.t === 'pburg') B.range(b.cx, b.cy, PLACE.pburg.rad, HEAL, fx.gy, .4); if (sel && b.t === 'pwatch') B.range(b.cx, b.cy, PLACE.pwatch.rng, 0xffb060, fx.gy, .4);
    if (b.pr > 0 && b.cap >= 0) { const c = COLORS[W.P.find(p => p.team === b.cap)?.color] || GOLD, k = Math.min(1, b.pr / 100), N = 40; for (let i = 0; i < N * k; i++) { const a = i / N * 6.2832 - 1.5708, x = b.cx + Math.cos(a) * 3.1, z = b.cy + Math.sin(a) * 3.1; B._mark(x, fx.gy(x, z) + .05, z, -a - 1.5708, .2, .09, 3, 0, c, .95); } }
  },
  // Jedes Bild: laufende Fähigkeiten und Zielhilfe
  _held(dt, on) {
    const W = this.W, fx = this.fx, B = this.bars, t = fx.t, low = this.o.low; for (const u of W.U) if (u.cry > W.t && !u.dead && !u.in && on(u.x, u.y) && this.sees(u.x, u.y)) { const v = this.us.get(u.id); if (!v) continue; const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix, y = fx.gy(x, z); B.ring(x, y, z, .36 + Math.sin(t * 5 + u.id) * .03, GOLD, .75, 0); if (!low && fx.rnd() < dt * .9) fx.gleam(x + fx.r(-.2, .2), y + fx.r(.4, 1), z + fx.r(-.2, .2), .22); }
    for (const p of W.P) {
      const h = p.hero; if (!h) continue; const u = heroUnit(W, p); if (u && !u.in && on(u.x, u.y) && this.sees(u.x, u.y) && h.lv > 1) { const v = this.us.get(u.id); if (v) { const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix; B.ring(x, fx.gy(x, z), z, u.t === 'pathr' ? .74 : .5, GOLD, .3 + h.lv * .09, 1); } }
      const c = h.camp; if (c && c.T > W.t && this.sees(c.x, c.y) && on(c.x, c.y)) { const y = fx.gy(c.x, c.y); if (LIB.feldlager) { J.fill(0); const k = Math.min(1, (ABIL.camp.time * 10 - (c.T - W.t)) / 5 + .2, (c.T - W.t) / 5 + .1); M.compose(V.set(c.x, y, c.y - 1.2), Q.setFromAxisAngle(Y, .15), S.set(k, k, k)); this.put('feldlager', M, this.col(p.i), 0, 0, 1); } for (const q of LIB.feldlager?.fire || []) { fx.flame(c.x + q[0], y + q[1], c.y - 1.2 + q[2], .26); this.light.put(c.x + q[0], y + .3, c.y - 1.2 + q[2], 4, .7); } B.range(c.x, c.y, ABIL.camp.rad, HEAL, fx.gy, .6); if (fx.rnd() < dt * (low ? 3 : 8)) { const a = fx.r(0, 6.28), r = fx.r(1, ABIL.camp.rad); fx.gleam(c.x + Math.cos(a) * r, y + fx.r(.2, 1), c.y + Math.sin(a) * r, .28, HEAL); } }
      const q = h.vol; if (q && this.sees(q.x, q.y)) B.range(q.x, q.y, ABIL.ambush.rad, 0xff7a4a, fx.gy, .8);
    }
    this.waves = this.waves.filter(w => t - w.t < .9); for (const w of this.waves) { const k = (t - w.t) / .9; if (k >= 0) B.ring(w.x, fx.gy(w.x, w.z), w.z, w.r * (1 - (1 - k) ** 2) + .2, w.c, 1 - k, 0); }
    const a = this.heroAim?.(); if (a) { const A = ABIL[a.k]; B.range(a.u.x, a.u.y, A.r, 0xffffff, fx.gy, .45); if (a.g) B.range(a.g[0], a.g[1], A.rad || 1, 0xff7a4a, fx.gy, .9); }
  },
};
