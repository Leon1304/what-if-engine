// Was man von den Fähigkeiten der Söldner sieht: Schildwall, Falke, Netz, Notverband, Lunte, Rauch, Steckbrief, Zielhilfe. Reines Bild, ändert nichts an der Partie (Regeln in mercs.js)
import * as THREE from 'three'; import { SKILL, AURA } from './mercs.js'; import { UNITS } from './data.js'; import { LIB } from './assets.js'; import { J } from './figs.js';
const M = new THREE.Matrix4(), V = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), E = new THREE.Euler(), STEEL = 0xcfe2f2, HEAL = 0x8ff0a0, FIRE = 0xff7a4a, GOLD = 0xffcf5a, HZ = 10;
const rgb = c => new THREE.Color(c).toArray(), PALE = rgb(0xe4e7e7), GREY = rgb(0xb9bfc2), cav = u => UNITS[u.t].tags.includes('cav');
export const mercView = {
  $merc([, p, id, k, x, z, X, Z, tid], T, fx) {
    const A = SKILL[k], low = this.o.low, y = fx.gy(x, z), see = this.sees(x, z), wave = (x, z, r, c, t = T) => this.waves.push({ x, z, r, t, c });
    if (k === 'shwall' && see) { wave(x, z, A.rad, STEEL); fx.dust(x, y, z, .9, 8, 0xd8c8a8, .7); fx.glow(x, y + .6, z, 4, .8, .7, STEEL); }
    else if (k === 'medic' && see) { wave(x, z, A.rad, HEAL); fx.glow(x, y + .6, z, 5, .9, 1, HEAL); for (let i = 0; i < (low ? 8 : 22); i++) { const a = fx.r(0, 6.28), r = fx.r(.3, A.rad); fx.gleam(x + Math.cos(a) * r, y + fx.r(.3, 1.2), z + Math.sin(a) * r, fx.r(.2, .4), HEAL); } }
    else if (k === 'houndm' && see) fx.dust(x, y, z, .8, 6, 0xb9a27c, .7);
    else if (k === 'netz' && this.sees(X, Z)) { wave(X, Z, A.rad, 0xe8d6a4); (this.nets ||= []).push({ x: X, z: Z, t: T, T: T + A.time, r: fx.r(0, 6.28), X: x, Z: z }); fx.dust(X, fx.gy(X, Z), Z, 1.3, 7, 0xb9a27c, .6); }
    else if (k === 'rauch') { if (see || this.sees(X, Z)) (this.pots ||= []).push({ x, z, X, Z, t: T }); }
    else if (k === 'bounty') { const v = this.us.get(tid); if (v && this.sees(v.x, v.y)) { wave(v.x, v.y, 1.4, GOLD); fx.gleam(v.x, fx.gy(v.x, v.y) + 1.3, v.y, .7); } }
    else if (k === 'sabot' && see) fx.sparks(X, fx.gy(X, Z) + .3, Z, 0, 0, 6); void p;
  },
  $bounty([, p, x, z], T, fx) { if (!this.sees(x, z)) return; const y = fx.gy(x, z); for (let i = 0; i < 12; i++) fx.gleam(x + fx.r(-.5, .5), y + fx.r(.3, 1.4), z + fx.r(-.4, .4), fx.r(.25, .45), GOLD); fx.burst(x, y + .5, z, 0xf2c040, 10, 3.4, .05, .7); void p; void T; },
  $defuse([, x, z], T, fx) { if (this.sees(x, z)) { const y = fx.gy(x, z); fx.steam(x, y + .3, z, .7, 6); fx.dust(x, y, z, .6, 8); } void T; },
  $whistle([, x, z], T, fx) { if (this.sees(x, z)) fx.dust(x, fx.gy(x, z), z, .5, 7, 0xb9a27c, .8); void T; },
  // Jedes Bild
  _mercs(dt, on) {
    const W = this.W, fx = this.fx, B = this.bars, t = fx.t, low = this.o.low, T = W.t, at = u => { const v = this.us.get(u.id); if (!v) return null; const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix; return [x, fx.gy(x, z), z]; }, ok = u => !u.dead && !u.in && on(u.x, u.y) && this.sees(u.x, u.y);
    for (const u of W.U) {
      const wac = u.wac > T, mk = u.kgt > T, sh = u.t === 'shwall' && this.sel.has(u.id); if (!(wac || mk || sh || u.net > T) || !ok(u)) continue; const p = at(u); if (!p) continue; const [x, y, z] = p;
      if (wac) { const r = cav(u) ? .7 : .44; B.ring(x, y, z, r + Math.sin(t * 4 + u.id) * .02, STEEL, .8, 0); for (let i = 0; i < 6; i++) { const a = i / 6 * 6.2832 + t * .7; B._mark(x + Math.cos(a) * r, y + .06, z + Math.sin(a) * r, -a - 1.5708, .13, .05, 3, 0, STEEL, .95); } }
      if (sh) B.range(x, z, AURA, STEEL, fx.gy, .45);
      if (u.net > T && !low && fx.rnd() < dt * 2) fx.dust(x, y, z, .3, 2, 0xb9a27c, .5);
      if (mk && LIB.x_poster) { const k = Math.min(1, (u.kgt - T) / 5 + .1), s = .95 * k; J.fill(0); M.compose(V.set(x, y + (cav(u) ? 1.75 : 1.2) + Math.sin(t * 2.4 + u.id) * .04, z), Q.setFromEuler(E.set(-.5, Math.sin(t * 1.3 + u.id) * .45, 0, 'YXZ')), S.set(s, s, s)); this.put('x_poster', M); B.ring(x, y, z, cav(u) ? .74 : .48, FIRE, .9, 1); }
    }
    // Netz: fliegt kurz, liegt dann über den Gefangenen, bis es reißt
    if (this.nets?.length) { this.nets = this.nets.filter(n => t < n.T + .3); for (const n of this.nets) { if (!on(n.x, n.z) || !this.sees(n.x, n.z)) continue; const k = Math.min(1, (t - n.t) / .22), g = Math.min(1, (n.T + .3 - t) / .3), x = n.X + (n.x - n.X) * k, z = n.Z + (n.z - n.Z) * k, r = SKILL.netz.rad * (.35 + .65 * k), y = fx.gy(n.x, n.z); J.fill(0); M.compose(V.set(x, y + (1 - k) * .8 + .3 * g, z), Q.setFromEuler(E.set(0, n.r + Math.sin(t * 9) * .02, 0)), S.set(r, 1.25 * g + .1 + Math.sin(t * 11 + n.r) * .06, r)); this.put('x_net', M); } }
    // Rauchtopf im Flug
    if (this.pots?.length) { this.pots = this.pots.filter(n => t - n.t < .6); for (const n of this.pots) { const k = (t - n.t) / .6; fx.shot('p_pot', n.x, fx.gy(n.x, n.z) + .7, n.z, n.X, fx.gy(n.X, n.Z) + .1, n.Z, k, 1.6, n.X, 1); } }
    const me = W.P[this.me]?.team, Z = W.mz; if (Z) {
      for (const c of Z.clouds) { const a = T - c.t - 6, e = c.T - T; if (a < 0 || !on(c.x, c.y) || !this.sees(c.x, c.y)) continue; const k = Math.min(1, a / 8) * Math.min(1, e / 22), R = SKILL.rauch.rad, n = low ? 14 : 28, y = fx.gy(c.x, c.y), [wx, wz] = fx.wind; for (let i = 0; i < n; i++) { const q = i * 2.39996 + t * (i % 2 ? .05 : -.04), g = (i + .5) / n, r = R * .92 * Math.sqrt(g) * (.35 + .65 * Math.min(1, a / 14)), v = t * (.11 + (i % 5) * .012) + i * .37, u = v - Math.floor(v), x = c.x + Math.cos(q) * r + wx * u * .7, z = c.y + Math.sin(q) * r + wz * u * .7; fx.put(x, fx.gy(x, z) + .3 + (1 - g) * .75 + u * .7, z, 1 + .35 * (i % 3) + u * .5, i % 4 ? PALE : GREY, .42 * k * Math.min(1, u * 5) * Math.min(1, (1 - u) * 3), i * 1.9 + t * (i % 2 ? .12 : -.1), i & 3); } B.range(c.x, c.y, R, 0xffffff, fx.gy, .32 * k); }
      for (const m of Z.bombs) { if (!on(m.x, m.y) || !this.sees(m.x, m.y) || !LIB.x_bomb) continue; const y = fx.gy(m.x, m.y), left = (m.T - T) / (SKILL.sabot.fuse * HZ), f = 1 - left; J.fill(0); M.compose(V.set(m.x, y, m.y), Q.setFromEuler(E.set(0, m.x * 7 % 6, 0)), S.setScalar(1.05)); this.put('x_bomb', M, this.col(m.p)); fx.sparks(m.x + .1, y + .1 + .28 * f, m.y + .3 * (1 - f), 0, 0, fx.rnd() < dt * 26 ? 2 : 0); this.light.put(m.x, y + .4, m.y, 2.6, .5 + .3 * Math.sin(t * (10 + f * 30)), 0xffa040); if (fx.rnd() < dt * 7) fx.puff(m.x, y + .4, m.y, 0, .5, 0, 0x8a8680, .4, .9, .5); const beat = .5 + .5 * Math.sin(t * (4 + f * 16)); B.range(m.x, m.y, SKILL.sabot.rad, FIRE, fx.gy, .3 + .6 * beat); }
      // Falke: fliegt hin, zieht dort Kreise, steigt am Ende davon. Eigene und Verbündete sehen ihn immer, andere nur, was sie sowieso sehen
      for (const q of Z.eyes) { const mine = W.P[q.p]?.team === me, now = T + this.mix, k = Math.min(1, (now - q.t) / Math.max(1, q.a - q.t)); let x, z, dx, dz, h = 5.2, roll = 0; if (k < 1) { x = q.X + (q.x - q.X) * k; z = q.Y + (q.y - q.Y) * k; dx = q.x - q.X; dz = q.y - q.Y; h *= Math.min(1, k * 4); } else { const a = t * .9 + q.t, r = 2.6; x = q.x + Math.cos(a) * r; z = q.y + Math.sin(a) * r; dx = -Math.sin(a); dz = Math.cos(a); roll = -.4; const e = (q.T - T) / 15; if (e < 1) h += (1 - e) * 6; } if (!on(x, z) || (!mine && !this.sees(x, z))) continue; const y = Math.max(fx.gy(x, z), fx.gy(q.x, q.y)) + h + .8; J.fill(0); J[0] = k < 1 ? Math.sin(t * 13) * .6 : .12 + Math.sin(t * 2.2) * .1; M.compose(V.set(x, y, z), Q.setFromEuler(E.set(0, Math.atan2(dx, dz), roll, 'YXZ')), S.setScalar(2.1)); this.put('p_falcon', M); if (mine && k >= 1) B.range(q.x, q.y, SKILL.falc.rad, 0xffffff, fx.gy, .3); }
    }
    const a = this.mercAim?.(); if (a) { const A = SKILL[a.k], n = a.L.length; if (A.r > 2 && A.r < 40) for (let i = 0; i < Math.min(n, 4); i++) { const p = at(a.L[i]); if (p) B.range(p[0], p[2], A.r, 0xffffff, fx.gy, .4); } if (A.aim === 'b') { const b = a.m?.in ? this.pick(a.m.x, a.m.y, 1.4) : null; if (b?.k === 'b' && W.foe(this.me, b.p) && b.p >= 0) B.frame(b.cx, fx.gy(b.cx, b.cy) + .04, b.cy, b.w * 1.5 + .5, b.h * 1.5 + .5, FIRE, .95); } else if (a.g) B.range(a.g[0], a.g[1], A.aim === 'u' ? 1 : A.rad || 1, FIRE, fx.gy, .9); }
  },
};
