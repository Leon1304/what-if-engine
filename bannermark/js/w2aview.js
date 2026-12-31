// Was man von den Völkern 45–49 sieht: Giftwolken, Rauch, Ratten, Wurzeln, wachsende Häuser, Tarnung, Kristallbecken, Schwimmer, Tonscherben. Reines Bild (Regeln in w2a.js). Fehlt ein Modell, steht an seiner Stelle ein Zeichen am Boden
import * as THREE from 'three'; import { LIB } from './assets.js'; import { UNITS, FACTIONS, C } from './data.js'; import { hash } from './num.js'; import { J } from './figs.js'; import { WATER } from './terrain.js'; import { sheet, gone } from './w1view.js';
const M = new THREE.Matrix4(), V = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(1, 1, 1), Y = new THREE.Vector3(0, 1, 0), { sin, cos, min, max } = Math;
const TREE = { f46: 1, sp46a: 1, sp46b: 2 }, CLAY = 0xb8693f, LEAF = 0x7fa84a, SICK = 0x86a844, DUSK = 0x5d5278, SEA = 0x5fb4e8, SOUL = 0xb8f0c0;
// Wer nicht blutet: 1 Holz, 2 Irrlicht, 3 Ton (alle Fußsoldaten und Reiter des Terrakotta-Heers, keine Siedler und Heiler)
export const stuff = (W, t, p) => TREE[t] || (W?.P[p]?.f === 49 && t !== 'worker' && !UNITS[t].heal && /^(inf|cav)$/.test(UNITS[t].tags[0]) ? 3 : 0);
export function w2aDrop(v) { for (const m of v.pools?.values() || []) gone(v, m); v.pools = null; v.shard = null; }
const seenAt = (v, id) => { const u = v.W.id.get(id); return u && v.zoom < 62 && u.x != null && v.sees(u.x, u.y) && !v.hid(u) ? u : null; };
export const w2aView = {
  // Getarntes, das der Zuschauer nicht bemerkt hat: weder zeichnen noch anklicken noch auf der Karte zeigen
  hid(u) { return !!u.lu && !this.all() && !this.W.seen(this.me, u); },
  dry(u) { return this.W.w2a ? stuff(this.W, u.t, u.p) : 0; },
  // Treffer auf Holz, Ton oder Licht: Späne, Scherben, Funken
  chips(t) { const fx = this.fx, k = this.dry(t.u), y = fx.gy(t.x, t.y) + .5; if (k === 2) fx.gleam(t.x, y + .2, t.y, .3, 0xbff5d8); else { fx.burst(t.x, y, t.y, k === 3 ? CLAY : 0x8a5f38, 4, 2.2, .055); if (k === 1 && fx.rnd() < .5) fx.leafs(t.x, y + .5, t.y, 0); } },
  // Gefallene: Ton zerspringt, ein Irrlicht verlischt. true = kein gewöhnlicher Sturz
  topple(id, t, p, x, z, how) {
    const k = this.W.w2a ? stuff(this.W, t, p) : 0; if (k < 2 || how === 2) return false; if (!this.sees(x, z)) return true; const fx = this.fx, y = fx.gy(x, z); if (k === 2) { for (let i = 0; i < 6; i++) fx.gleam(x + fx.r(-.3, .3), y + fx.r(.3, 1.1), z + fx.r(-.3, .3), .3, 0xbff5d8); return true; }
    fx.burst(x, y + .45, z, CLAY, 16, 3, .1, 1); fx.dust(x, y, z, .3, 6, 0xc08a64, .7); if (LIB.p_scherben && !this.gore.wet(x, z)) { const L = this.shard ||= []; if (L.length > 160) L.shift(); L.push({ x, z, a: hash(id, 3) * 6.283, s: UNITS[t].tags[0] === 'cav' ? 1.5 : 1, t: fx.t }); } return true;
  },
  // Höhe eines Schwimmers: bis zur Brust im Wasser, im Winter ganz unter dem Eis
  wade(u, x, z, dt, mv) { const W = this.W, g = this.ter.gy(x, z), c = W.pf.cell(x, z); if (W.ter[c] !== 1 || W.deck[c] || !W.swims(u)) return g; const ice = W.jz?.st === 1; if (!ice && mv && this.zoom < 55 && this.fx.rnd() < dt * 5) this.fx.foam(x, WATER + .02, z, .14, .5, 1, .6); return max(g, WATER - (ice ? 1.05 : .44)); },
  $wurz([, id, on], T, fx) { const u = seenAt(this, id); if (!u) return; const y = fx.gy(u.x, u.y); fx.dust(u.x, y, u.y, .4, on ? 8 : 5, 0x8a7350, .6); fx.burst(u.x, y + .1, u.y, 0x6a4a2c, on ? 8 : 4, 1.8, .07); void T; },
  $wurzel([, id], T, fx) { const u = seenAt(this, id); if (u) { fx.burst(u.x, fx.gy(u.x, u.y) + .1, u.y, 0x6a4a2c, 9, 2.2, .07); void T; } },
  $dolch([, , e], T, fx) { const u = seenAt(this, e); if (u) { const y = fx.gy(u.x, u.y); fx.gleam(u.x, y + .7, u.y, .5, 0xd9c8ff); fx.dust(u.x, y, u.y, .2, 4, DUSK, .5); void T; } },
  $blend([, id], T, fx) { const u = seenAt(this, id); if (u) for (let i = 0; i < 4; i++) fx.gleam(u.x + fx.r(-.25, .25), fx.gy(u.x, u.y) + fx.r(.7, 1.1), u.y + fx.r(-.25, .25), .3, 0xd8ffe4); void T; },
  $kraft([, id, k], T, fx) { const u = seenAt(this, id), b = this.W.id.get(k); if (!u) return; const y = fx.gy(u.x, u.y); for (let i = 0; i < 3; i++) fx.gleam(u.x + fx.r(-.25, .25), y + fx.r(.4, 1.1), u.y + fx.r(-.25, .25), .22, SOUL); if (b) fx.gleam(b.x, fx.gy(b.x, b.y) + .7, b.y, .3, SOUL); void T; },
  $welle([, id, dx, dz], T, fx) { const u = seenAt(this, id); if (!u) return; const n = this.o.low ? 9 : 16; for (let i = 0; i < n; i++) { const s = (i / (n - 1) - .5) * 3, f = .7 + fx.rnd() * .5, x = u.x + dx * f - dz * s * .6, z = u.y + dz * f + dx * s * .6; fx.p(x, fx.gy(x, z) + .15, z, dx * 4.5 - dz * s, 1.1, dz * 4.5 + dx * s, .8, .2, .55, 0, 0xcfeaf6, .75, { drag: .8, grav: -2.5 }); } (this.surge ||= []).push({ x: u.x, z: u.y, dx, dz, t: T }); fx.splash(u.x + dx, fx.gy(u.x, u.y) + .2, u.y + dz, 1.2); },
  $klau([, , , r, , x, y], T, fx) { if (this.zoom < 62 && this.sees(x, y)) fx.burst(x, fx.gy(x, y) + .9, y, [0xd8b060, 0xa8713f, 0xe8b93c, 0xa8a49a][r], 6, 2.4, .07); void T; },
  $ratten([, , , , x, y], T, fx) { if (this.zoom < 62 && this.sees(x, y)) fx.dust(x, fx.gy(x, y), y, .8, 8, 0x8a7a5a, .6); void T; },
  $rauch([, , , x, y], T, fx) { if (this.sees(x, y)) for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283; fx.puff(x, fx.gy(x, y) + .3, y, cos(a) * 3, .5, sin(a) * 3, DUSK, 1.5, 1.6, .7); } void T; },
  $entdeckt([, p, , x, y], T) { if (p === this.me) this.waves.push({ x, z: y, r: 4, t: T, c: 0xb48cff }); },
  $auferst([, , id, b], T, fx) { const q = this.W.id.get(b), u = seenAt(this, id); if (u) { const y = fx.gy(u.x, u.y); fx.dust(u.x, y, u.y, .4, 9, 0xc08a64, .8); for (let i = 0; i < 4; i++) fx.gleam(u.x + fx.r(-.2, .2), y + fx.r(.3, 1.1), u.y + fx.r(-.2, .2), .26, 0xffcf8a); } if (q && this.seesB(q)) for (let i = 0; i < 4; i++) fx.gleam(q.cx + fx.r(-1.5, 1.5), fx.gy(q.cx, q.cy) + fx.r(1, 2.6), q.cy + fx.r(-1.5, 1.5), .3, 0xffcf8a); void T; },
  $grabein([, , b, x, y], T, fx) { const q = this.W.id.get(b); if (!q || q.p !== this.me && this.me >= 0 || this.zoom > 62) return; for (let i = 0; i < 5; i++) fx.p(x, fx.gy(x, y) + .3 + i * .12, y, (q.cx - x) * .12, .7, (q.cy - y) * .12, 1.4, .07, .03, 0, 0xffcf8a, .8, { drag: .3 }); void T; },
  // Jedes Bild
  _w2a(dt, on) {
    const W = this.W; if (!W.w2a) return; const fx = this.fx, B = this.bars, t = fx.t, T = W.t, me = this.me, low = this.o.low, far = this.zoom > 62;
    // Wolken: dichter Kern aus Schwaden, am Boden der Rand
    for (const c of W.wo || []) { if (!on(c.x, c.y) || !this.sees(c.x, c.y)) continue; const k = min(1, (c.t - T) / 12), n = c.k ? (low ? 5 : 9) : low ? 2 : 4, y0 = fx.gy(c.x, c.y); for (let i = 0; i < n; i++) { const a = i * 2.4 + c.id, r = c.r * .8 * Math.sqrt((i + .3) / n), x = c.x + cos(a + t * .12) * r, z = c.y + sin(a + t * .12) * r; fx.smoke(x, fx.gy(x, z) + .12, z, c.k ? (i & 1 ? DUSK : 0x7a6f92) : i & 1 ? SICK : 0xa3bf62, c.k ? 1.7 : .9, c.id + i, (c.k ? .62 : .42) * k); } B.ring(c.x, y0, c.y, c.r, c.k ? 0xb48cff : 0xa6d04a, .45 * k, 1); }
    if (this.surge) this.surge = this.surge.filter(q => { const a = t - q.t; if (a > .9 || a < 0) return false; if (LIB.p_welle) { const x = q.x + q.dx * (.8 + a * 4.4), z = q.z + q.dz * (.8 + a * 4.4), k = min(1, a * 6, (.9 - a) * 4); J.fill(0); M.compose(V.set(x, fx.gy(x, z) - (1 - k) * .3, z), Q.setFromAxisAngle(Y, Math.atan2(q.dx, q.dz)), S.set(1 + a, max(.05, k), 1)); this.put('p_welle', M); S.set(1, 1, 1); } return true; });
    // Scherben liegen eine Minute und sinken dann ein
    if (this.shard) this.shard = this.shard.filter(q => { const a = t - q.t; if (a > 60 || a < 0) return false; if (!far && on(q.x, q.z) && this.sees(q.x, q.z)) { J.fill(0); M.compose(V.set(q.x, fx.gy(q.x, q.z) - max(0, a - 55) * .04, q.z), Q.setFromAxisAngle(Y, q.a), S.setScalar(q.s)); this.put('p_scherben', M); S.set(1, 1, 1); } return true; });
    const P = this.pools ||= new Map(); for (const b of W.B) {
      if (b.dead || b.p < 0) continue; const F = FACTIONS[W.P[b.p].f], u = b.t === 'uniq' ? F.uniq : null; if (!(b.rat > T || u && (u.pool || u.tomb || u.veil) || F.mod.grow && !b.done) || !on(b.cx, b.cy) || !this.seesB(b)) continue; const y = fx.gy(b.cx, b.cy), own = b.p === me;
      if (b.rat > T && !far) for (let i = 0; i < 6; i++) { const w = b.w * C * .46, h = b.h * C * .46, s = .5 + hash(b.id, i) * .4, a = t * s + i * 1.9, x = b.cx + sin(a * 1.3 + i) * w, z = b.cy + cos(a + i * 2) * h, d = Math.atan2(cos(a * 1.3 + i) * 1.3 * w, -sin(a + i * 2) * h), Y0 = fx.gy(x, z); if (LIB.p_ratten) { if (i > 2) break; J.fill(0); M.compose(V.set(x, Y0, z), Q.setFromAxisAngle(Y, d), S.set(1, 1, 1)); this.put('p_ratten', M); } else B._mark(x, Y0 + .05, z, d - 1.571, .16, .06, 3, 0, 0x4a3a2c, 1); }
      if (b.rat > T && (own || me < 0 || W.ally(me, b.p))) B.ring(b.cx, y, b.cy, b.w * C * .62, 0xd8a04a, .5 + .25 * sin(t * 3), 1);
      if (u?.veil && own && b.done && !b.kenn) B.ring(b.cx, y, b.cy, b.w * C * .74, 0xb48cff, .4 + .15 * sin(t * 1.6), 1);
      if (u?.tomb && b.done && b.grab?.length && !b.grZ) { if (!far && fx.rnd() < dt * min(6, b.grab.length)) fx.gleam(b.cx + fx.r(-1.6, 1.6), y + fx.r(.4, 2.2), b.cy + fx.r(-1.6, 1.6), .18, 0xffcf8a); if (own) B.ring(b.cx, y, b.cy, b.w * C * .74, 0xffcf8a, .25 + .06 * min(10, b.grab.length), 1); }
      if (u?.pool && b.done && !P.has(b.id)) { const m = sheet(this, b, b.w * C / 2 + 1.7); m.material.uniforms.uK.value = 1; P.set(b.id, m); }
      if (F.mod.grow && !b.done && !b.dg && !far) for (let i = 0; i < 5; i++) { const a = i * 1.257 + b.id, r = b.w * C * .47, x = b.cx + cos(a) * r, z = b.cy + sin(a) * r, k = min(1, .35 + b.pr); if (LIB.p_schoessling) { J.fill(0); M.compose(V.set(x, fx.gy(x, z), z), Q.setFromAxisAngle(Y, a), S.setScalar(k)); this.put('p_schoessling', M); S.set(1, 1, 1); } if (fx.rnd() < dt * .5) fx.leafs(x, y + .6 + b.pr * 1.5, z, 0); }
    }
    for (const [id, m] of P) { const b = W.id.get(id); if (!b || b.dead) { gone(this, m); P.delete(id); } else if (!far && fx.rnd() < dt * 3) { const a = fx.r(0, 6.283), r = b.w * C / 2 + fx.r(.4, 1.3); if (this.seesB(b)) fx.gleam(b.cx + cos(a) * r, fx.gy(b.cx + cos(a) * r, b.cy + sin(a) * r) + .26, b.cy + sin(a) * r, .2, 0xd8f4ff); } }
    if (far) return; for (const u of W.U) {
      const own = me >= 0 && W.ally(me, u.p); if (!(u.gif > T || u.bli > T || u.nt > T && u.nx > T || u.lu && own && !W.w1 || u.wur || W.w2s) || u.dead || u.in || !on(u.x, u.y) || !this.sees(u.x, u.y) || this.hid(u)) continue; const v = this.us.get(u.id); if (!v) continue; const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix, y = fx.gy(x, z);
      if (u.gif > T && fx.rnd() < dt * 3) fx.p(x, y + .8, z, 0, .3, 0, .9, .05, .16, 0, SICK, .5, { wind: .5 }); if (u.bli > T && fx.rnd() < dt * 5) { const a = t * 5 + u.id; fx.gleam(x + cos(a) * .2, y + 1, z + sin(a) * .2, .2, 0xd8ffe4); }
      if (u.nt > T && u.nx > T && LIB.p_wurzel) { J.fill(0); M.compose(V.set(x, y, z), Q.setFromAxisAngle(Y, u.id), S.setScalar(min(1, (u.nt - T) / 4))); this.put('p_wurzel', M); S.set(1, 1, 1); } if (u.wur && !LIB.u_f46_1) B.ring(x, y, z, .55, LEAF, .7, 1);
      if (u.lu && own && !W.w1) B.ring(x, y, z, .4, u.lm ? 0xff7a4a : 0xb48cff, .7, 1);
      if (W.w2s && W.jz?.st === 1 && W.ter[W.pf.cell(x, z)] === 1 && !W.deck[W.pf.cell(x, z)] && W.swims(u)) B.ring(x, WATER + .05, z, .34, SEA, .75, 0);
    }
  },
};
