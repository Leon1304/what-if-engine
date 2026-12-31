// Bild zu flug.js: Flieger mit Schwingen und Propellern, Schatten senkrecht darunter (macht die Höhe lesbar), Feuerstrahl, Bomben, Treffer in der Luft, Absturz mit Trümmern. Liest nur, was die Logik sagt.
// ---------- Teilnamen im Modell (blender/luft.py, js/figs.js CH) und die Gelenkwerte J ----------
//   flapL, flapR  Schwinge: J[0] Schlag um z an der Schulter, J[1] Biegung nach außen   · neck Hals und Kopf: J[6] nicken, J[7] in die Kurve schauen (gegen den Schwanz) · tail Schwanz: J[7] · claw Beine: J[2] angelegt
//   prop, prop1, prop2  Luftschraube oder Schaufelrad: J[4] dreht um z · rudder Ruder: J[7] · basket Korb: J[3] nicken, J[5] rollen um die Aufhängung · bag Hülle: neigt sich schwächer dagegen
// Was ein Modell nicht hat, bleibt ohne Wirkung. Zusätzlich drehen Teile mit `spin` (Kit.part) von allein.
// Feld look in air (data.js): head [Höhe, vorn] Austritt des Feuers · drop Höhe des Abwurfs · top Höhe des Lebensbalkens · span halbe Breite des Schattens · soft 1 = Ballon (fällt in sich zusammen, brennt)
import * as THREE from 'three'; import { J } from './figs.js'; import { LIB, loadFile } from './assets.js'; import { C, UNITS } from './data.js'; import { SPOT } from './gore.js'; import { T as TILE } from './fx.js'; import { hash } from './num.js'; import { aa } from './flug.js'; import { t } from './lang.js';
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), V = new THREE.Vector3(), S = new THREE.Vector3(), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a) * k, ease = k => k * k * (3 - 2 * k), turn = d => d - Math.round(d / 6.2832) * 6.2832;
const LOOK = { head: [.4, 1.2], drop: 0, top: 2, span: 1, soft: 0 }, of = t => ({ ...LOOK, ...UNITS[t].air.look }), MODELS = new Set(Object.values(UNITS).filter(d => d.air).flatMap(d => d.m)), AIRT = Object.keys(UNITS).filter(t => UNITS[t].air), FIRE = { drag: 1.6, grav: .5, heat: 1.35, spin: 1, keep: .5 }, SMOKE = { drag: 2.4, grav: .3, wind: 1, spin: .3, heat: .7 };
// Flieger werfen keinen gewöhnlichen Schatten: Der fiele bei tiefer Sonne weit daneben und müsste jedes Bild neu gerechnet werden
export const flies = n => MODELS.has(n) || AIRT.some(t => n.startsWith(`u_${t}_`));
const shade = (B, x, y, z, r, a, soft = .5) => B._mark(x, y + .02, z, 0, r, r, 6, soft, 0x05070a, a);
// Höhe über dem Boden für Geschosse: Start bei einem Flieger, Ziel ein Flieger
export const from = a => (UNITS[a]?.air ? UNITS[a].air.h : 0), to = (v, s) => { const e = s.e && v.W.id.get(s.e); return e?.air ? (v.us.get(e.id)?.fy ?? UNITS[e.t].air.h) + .7 : 0; };
export const own = (v, s, k, fx) => {      // Feuerstöße und Trümmer zeichnen sich selbst, Bomben fallen immer schneller
  if (s.fi || s.cr) return true; if (!s.fl) return false; const y0 = fx.gy(s.x, s.y) + s.fl + of(s.a).drop, y1 = fx.gy(s.X, s.Y) + .1, q = k * k; J.fill(0); fx.shot(LIB.p_bomb ? 'p_bomb' : 'p_stone', lerp(s.x, s.X, k), lerp(y0, y1, q), lerp(s.y, s.Y, k), s.X, y1, s.Y, 0, 0, s.id, 2); shade(v.bars, s.X, y1, s.Y, .3 + .35 * k, .35 + .45 * k); return true;
};
export const flugView = {
  // Ein Flieger, je Bild einmal
  _fly(u, v, dt, on) {
    const W = this.W, fx = this.fx, B = this.bars, t = fx.t, me = this.me, d = UNITS[u.t], A = d.air, L = of(u.t), k = this.mix, x = v.px + (v.x - v.px) * k, z = v.py + (v.y - v.py) * k, raw = Math.hypot(v.x - v.px, v.y - v.py) * 10, soft = Math.min(1, dt * 5);
    v.sp = (v.sp || 0) + (raw - (v.sp || 0)) * Math.min(1, dt * 4); v.al = v.al == null ? u.al : v.al + (u.al - v.al) * Math.min(1, dt * 7); const da = turn(Math.atan2(u.vx, u.vy) - v.a), st = da * Math.min(1, dt * 7); v.a += st; v.bk = (v.bk || 0) + (clamp(dt > 0 ? -st / dt * .42 : 0, -.62, .62) - (v.bk || 0)) * Math.min(1, dt * 3.5); v.cl = (v.cl || 0) + ((u.al < 1 && raw < .4 ? 0 : clamp(v.sp * .05, 0, .16)) - (v.cl || 0)) * soft;
    const g = this.ter.gy(x, z), hb = this.bs.get(W.occ[W.pf.cell(clamp(x + u.vx * v.sp * .5, .1, W.N * C - .1), clamp(z + u.vy * v.sp * .5, .1, W.N * C - .1))]), hg = hb && !hb.gone && LIB[hb.n] ? Math.max(g, hb.y + LIB[hb.n].top + .9 - A.h) : g; v.gg = v.gg == null ? hg : v.gg + (hg - v.gg) * Math.min(1, dt * 1.8);      // über hohe Bauten steigt er etwas
    const up = ease(clamp(v.al, 0, 1)), bob = Math.sin(t * (L.soft ? .7 : 1.3) + u.id) * (L.soft ? .16 : .1) * up, y = Math.max(g, lerp(g, v.gg + A.h, up)) + bob, hp = u.hp / W.P[u.p].st[u.t].hp, sel = this.sel.has(u.id); v.fy = y - g; v.lag = v.lag > hp ? Math.max(hp, v.lag - dt * .5) : hp; if (!on(x, z) && !on(x, z - v.fy)) return; this.shown++;
    const ally = u.p === me || W.ally(me, u.p), c = u.p === me ? 0x9be05f : ally ? 0x7fc8f0 : 0xff5a3c, hot = this.hov === u.id;
    // Schatten: Rumpf und beide Flügel, blasser und weicher mit der Höhe
    const sn = Math.sin(v.a), cs = Math.cos(v.a), w = .55 + .45 * Math.cos(J0(v, t)), R = d.r * (.95 + .25 * up), a = 1 - .25 * up; shade(B, x, g, z, R, a, up); if (L.span > 1.3) for (const s of [-1, 1]) { const q = L.span * .62 * w * s, X = x + cs * q, Z = z - sn * q; shade(B, X, this.ter.gy(X, Z), Z, L.span * .42, a * .7, up); }
    // Auswahl: Ring am Boden, ein Lot aus Punkten bis zum Flieger
    if (sel || hot) { B.ring(x, g, z, d.r + .25, hot && !sel ? (ally ? 0xbfe08a : 0xff8a6a) : c, 1, sel ? 0 : 1); if (v.fy > 1) for (let i = 1; i < 9; i++) fx.put(x, g + v.fy * i / 9, z, .1, [(c >> 16) / 255, (c >> 8 & 255) / 255, (c & 255) / 255], .9, 0, TILE.dot, 0, .4); if (sel && u.p === me && d.rng && A.att !== 'bomb' && this.sel.size === 1) B.range(x, z, W.P[u.p].st[u.t].rng, 0xffffff, fx.gy, .3); }
    const ba = sel || hot ? 1 : hp < .999 ? clamp((20 - W.t + (u.ht ?? -99)) / 7, 0, 1) : 0; if (this.bars2 && ba) fx.bar('unit', x, y + L.top, z, hp, v.lag, true, ba);
    const n = this.model(u.t, u.p, u.id); if (!LIB[n] || !flies(n)) { loadFile('luft').catch(() => null); if (!LIB[n]) return; }
    this._joints(u, v, dt, t, up, L); E.set(v.cl - (u.al < 1 && u.o ? .06 : 0), v.a, v.bk * (L.soft ? .3 : 1) * up, 'YXZ'); M.compose(V.set(x, y, z), Q.setFromEuler(E), S.set(1, 1, 1)); this.put(n, M, this.col(u.p), 0, 0, u.id % 50);
    if (hp < .5 && this.zoom < 70) { fx.smoke(x - sn * .3, y + 1, z - cs * .3, 0x3a3634, .9, u.id, .55, .4); if (L.soft && hp < .3) { fx.flame(x + sn * .4, y + 1.5, z + cs * .4, .35); this.light.put(x, y + 1.5, z, 3.4, .5); } }
    if (up < .9 && up > .04 && raw < 1.5 && fx.rnd() < dt * 9) fx.dust(x, g, z, d.r, 3, 0xbba884, .6);
  },
  // Gelenke: Flügelschlag mit Gleitphasen, im Stehen und Steigen kräftig; Schraube nach Tempo; Korb pendelt nach
  _joints(u, v, dt, t, up, L) {
    J.fill(0); const sp = v.sp, glide = sp > 1.5 ? clamp(Math.sin(t * .55 + u.id * 1.7) * 2.2 - .7, 0, 1) : 0; v.gl = (v.gl || 0) + (glide - (v.gl || 0)) * Math.min(1, dt * 2); v.ph += dt * (6.8 - Math.min(2, sp * .45) + (1 - up) * 2.5) * (1 - v.gl * .75); const amp = (up > .06 ? .62 - Math.min(.16, sp * .04) : 0) * (1 - v.gl * .85), rest = 1 - ease(clamp(up / .15, 0, 1));
    v.fl = Math.sin(v.ph) * amp + .1 + v.gl * .08; J[0] = lerp(v.fl, .95, rest); J[1] = lerp(Math.sin(v.ph - 1.05) * amp * .85, -.75, rest); J[2] = up * .95; J[7] = Math.sin(v.ph * .5) * .12 - v.bk * .55; J[6] = u.act === 2 ? .38 : -.04 + Math.sin(v.ph - .6) * .05 * (1 - v.gl) + v.cl * .5;
    v.pr = ((v.pr || 0) + dt * (3 + sp * 7) * (up > .02 ? 1 : .15)) % 6.2832; J[4] = v.pr; J[3] = clamp((sp - (v.sq ?? sp)) * -1.2, -.2, .2) + Math.sin(t * 1.1 + u.id) * .03 * up; v.sq = (v.sq ?? sp) + (sp - (v.sq ?? sp)) * Math.min(1, dt * 1.2); J[5] = Math.sin(t * .9 + u.id * 2) * .035 * up - v.bk * .25;
  },
  // Nach den Figuren: Feuerstrahlen und Abstürze
  _air(dt, on) {
    if (this.fW !== this.W) { this.fW = this.W; this.jets = []; this.falls = []; } const fx = this.fx, T = fx.t;
    this.jets = this.jets.filter(j => T < j.t0 + j.T); for (const j of this.jets) { const v = this.us.get(j.id), u = v?.u; if (!u || u.dead) { j.T = 0; continue; } const L = of(u.t), k = this.mix, a = v.a, sn = Math.sin(a), cs = Math.cos(a), x = v.px + (v.x - v.px) * k, z = v.py + (v.y - v.py) * k, y = this.ter.gy(x, z) + (v.fy || 0) + L.head[0], hx = x + sn * L.head[1], hz = z + cs * L.head[1], e = j.e && this.us.get(j.e), q = (T - j.t0) / j.T, X = e ? e.x : j.X + sn * (q - .35) * 3, Z = e ? e.y : j.Z + cs * (q - .35) * 3, Y = e ? this.ter.gy(X, Z) + (e.fy || 0) + 1 : fx.gy(X, Z) + .1; if (!on(x, z)) continue;
      const D = Math.hypot(X - hx, Y - y, Z - hz) || 1, n = Math.ceil(D * 3.2), f = Math.min(1, q * 5) * Math.min(1, (1 - q) * 5), sx = (X - hx) / D, sy = (Y - y) / D, sz = (Z - hz) / D;
      for (let i = 0; i < n; i++) { const w = (i + (T * 7) % 1) / n, h = hash(i - Math.floor(T * 7) + 9e4, j.id); if (w > Math.min(1, q * 6)) continue; const o = w * w * .5; fx.put(lerp(hx, X, w) + Math.sin(h * 40) * o, lerp(y, Y, w) + Math.sin(h * 71) * o * .5, lerp(hz, Z, w) + Math.cos(h * 53) * o, (.12 + w * .36) * (.7 + h * .6) * (.4 + .6 * f), [1, .72 - w * .42, .3 - w * .25], .7 - w * .3, h * 6.28 + T * 3, TILE.ball, 1.1 - w * .55, .25); }
      for (let i = 0; i < 4; i++) if (fx.rnd() < dt * 40) fx.p(X + fx.r(-.5, .5), Y + .1, Z + fx.r(-.5, .5), sx * 2.5 + fx.r(-1.4, 1.4), fx.r(.6, 2), sz * 2.5 + fx.r(-1.4, 1.4), fx.r(.3, .5), .14, fx.r(.3, .55), TILE.ball, 0x3a302a, .6, FIRE); this.light.put(lerp(hx, X, .7), lerp(y, Y, .7), lerp(hz, Z, .7), 6, 1.1 * f); }
    for (const f of this.falls) this._falling(f, dt, T, on); this.falls = this.falls.filter(f => T < f.end);
  },
  _falling(f, dt, T, on) {
    const fx = this.fx, L = f.L, k = clamp((T - f.t0) / f.T, 0, 1), x = lerp(f.x, f.X, k), z = lerp(f.z, f.Z, k), g1 = f.wet ? 0 : this.ter.gy(f.X, f.Z), y1 = f.wet ? this.ter.gy(f.X, f.Z) : g1 + f.roof; if (!on(x, z) && !on(x, z - f.y)) return; const low = f.t0 + f.T, down = T > low, q = down ? T - low : 0, sink = f.wet ? clamp(q / 2.6, 0, 1) * 2.6 : clamp((T - f.end + 3) / 3, 0, 1) * 1.3, y = lerp(f.y, y1, k * k) - sink;
    if (down && !f.hit) { f.hit = 1; this._aufschlag(f, y1); } J.fill(0); if (L.soft) { const c = ease(clamp(q / 1.4, 0, 1)); J[3] = -.25 * k; J[5] = Math.sin(T * 5) * .12 * (1 - c); E.set(.35 * k + c * .25, f.a + k * .8, .3 * k, 'YXZ'); S.set(1 + c * .25, 1 - .3 * k * (1 - c) - c * .74, 1 + c * .25); if (T < f.end - 4) { for (let i = 0; i < 3; i++) { const r = i * 2.1 + f.id; fx.flame(x + Math.sin(r) * .6, y + (1 + i * .9) * S.y, z + Math.cos(r) * .6, .5 - Math.min(.3, q * .02)); } this.light.put(x, y + 1, z, 5, .8); } }
    else { const lie = ease(clamp(q / .35, 0, 1)); J[0] = lerp(.7 + Math.sin(T * 11) * .3, -.18, lie); J[1] = lerp(.9, -.35, lie); J[2] = 1; J[6] = lerp(-.4, .55, lie); J[7] = lerp(Math.sin(T * 7) * .4, .35, lie); E.set(lerp(.1 + k * .75, 0, lie), f.a + k * 1.1, lerp(f.s * k * 1.5, f.s * .16, lie), 'YXZ'); S.set(1, 1, 1); }
    M.compose(V.set(x, y - (down && !f.wet && !L.soft ? .42 : 0), z), Q.setFromEuler(E), S); this.put(f.n, M, f.col, down ? .25 : 0, 0, f.id % 50); if (!down) { shade(this.bars, x, this.ter.gy(x, z), z, 1.3, .6 + .5 * k); if (fx.rnd() < dt * 40) fx.p(x, y + .8, z, fx.r(-.3, .3), .5, fx.r(-.3, .3), fx.r(1.2, 2.2), .3, fx.r(.8, 1.4), 0, 0x3f3936, .7, SMOKE); if (fx.rnd() < dt * 25) fx.ember(x, y + .8, z, 1.5); } else if (!f.wet && q < f.end - low - 5) fx.smoke(x, y1 + .5, z, 0x4a4440, 1.3, f.id, .5, .3);
  },
  _aufschlag(f, y) { const fx = this.fx, x = f.X, z = f.Z; if (f.roof) { fx.boom(x, y, z, 1); fx.burst(x, y, z, 0x8a6a48, 22, 5, .13, 2); return; } if (f.wet) { fx.splash(x, y, z, 2.6); fx.steam?.(x, y, z, 1.4); return; } fx.dust(x, y, z, 1.4, 20, 0xb5a080, 1.4); fx.earth(x, y, z, 1.4); this.gore.spot(x, z, 1.5, SPOT.scorch, 1, 0, 240, .8); this.gore.spot(x, z, 1.1, SPOT.crater, 2, 0, 200); this.jolt(x, z, .3); if (f.L.soft) { fx.burst(x, y + .5, z, 0xa87c48, 16, 4.6, .13, 1.8); fx.burst(x, y + .7, z, 0xe9dcc0, 10, 3.4, .16, 1.6); fx.boom(x, y, z, .8); for (let i = 0; i < 3; i++) this.fires.push({ x: x + fx.r(-1.1, 1.1), z: z + fx.r(-1.1, 1.1), s: fx.r(.3, .55), t0: fx.t, end: fx.t + fx.r(5, 10) }); } else { fx.burst(x, y + .4, z, 0x8c3a2c, 14, 4, .1, 1.7); fx.burst(x, y + .3, z, 0x7d766c, 10, 3.6, .13, 1.6, 1); } },
  $crash([, id, t, p, x, z, X, Z, n, al, wet], T) { const v = this.us.get(id); if (!v || !(this.sees(x, z) || this.sees(X, Z))) return; if (this.fW !== this.W) this._air(0, () => false); const W = this.W, hb = !wet && this.bs.get(W.occ[W.pf.cell(X, Z)]), roof = hb && !hb.gone && LIB[hb.n]?.top > 1 ? LIB[hb.n].top * .7 : 0;      // auf einem Dach zerbricht er
    this.falls.push({ id, n: this.model(t, p, id), col: this.col(p), L: of(t), x, z, X, Z, y: this.ter.gy(x, z) + (v.fy ?? UNITS[t].air.h * al), a: v.a, s: hash(id, 3) < .5 ? -1 : 1, t0: T, T: n * .1, end: T + n * .1 + (wet ? 2.6 : roof ? 3 : 26), wet, roof }); if (this.falls.length > 24) this.falls.shift(); },
  $flame([, id, X, Z, n, e], T) { if (this.fW !== this.W) this._air(0, () => false); if (this.jets.length < 40) this.jets.push({ id, X, Z, t0: T, T: n * .1, e }); },
};
const J0 = (v) => (v.fl || 0) * 1.1;
// Treffer eines Geschosses: am Flieger in der Luft oder einer Bombe am Boden. true = hier erledigt
export function landed(v, [, a, x, z, , , wet, to, sid], T) {
  const fx = v.fx, e = to && v.us.get(to), d = UNITS[a]; if (e?.u?.air || (e && UNITS[e.u?.t]?.air)) { if (!v.sees(x, z)) return true; const y = v.ter.gy(e.x, e.y) + (e.fy ?? 5) + .8, S = of(e.u.t).soft; e.hurt = T; if (v.zoom < 60) { fx.burst(e.x, y, e.y, S ? 0xe9dcc0 : 0x8c3a2c, d?.tags?.includes('siege') ? 8 : 3, 2, .06); if (d?.tags?.includes('siege')) fx.sparks(e.x, y, e.y, 0, 1, 4); } if (d?.air) fx.glow(e.x, y, e.y, 3, 1, .3, 0xffa040); return true; }
  if (!d?.air) return false; if (!v.sees(x, z)) return true; if (v.falls?.some(f => Math.abs(f.X - x) < .01 && Math.abs(f.Z - z) < .01)) return true; const y = fx.gy(x, z); if (d.air.att === 'shot') return false; if (wet) { fx.splash(x, y, z, d.air.att === 'bomb' ? 2 : .5); return true; }
  if (d.air.att === 'bomb') { const k = 1.1; fx.boom(x, y, z, k); v.phys?.blast(x, y, z, k); v.gore.spot(x, z, 1 * k, SPOT.scorch, 1, 0, 240, .85); v.gore.spot(x, z, .6 * k, SPOT.crater, 2, 0, 240); v.jolt(x, z, .3); return true; }
  if (v.fires.length < 70) for (let i = 0; i < 2; i++) v.fires.push({ x: x + fx.r(-.6, .6), z: z + fx.r(-.6, .6), s: fx.r(.24, .46), t0: T, end: T + fx.r(2, 4) }); fx.glow(x, y + .4, z, 4, .9, .4, 0xffa040); if (sid % 2) v.gore.spot(x, z, .85, SPOT.scorch, 1, .2, 200, .75); return true;
}
// Hinweis in Auswahl und Karte: Flieger, und ab dem Augenblick, in dem es Flieger geben kann, wer sie besonders gut trifft
export const flugInfo = d => (d.air ? `<p class="dim">${t('airUp')}</p>` : d.tags && aa(d) >= 1.2 && Object.values(UNITS).some(u => u.air && !u.test) ? `<p class="good">${t('airAA')}</p>` : '');
// Geräusche (hear.js): E = Ears
export function flugHear(E, e, W, me) {
  if (e[0] === 'flame') { const u = W.id.get(e[1]); if (u) { E.at('fire', u.x, u.y, 1); if (E.free('roar', 1)) E.at('growl', u.x, u.y, .9); } } else if (e[0] === 'bomb') E.at('fling', e[2], e[3], .5);
  else if (e[0] === 'crash') { E.at(e[10] ? 'bwater' : 'ruins', e[6], e[7], .9, e[8] * .1); if (!of(e[2]).soft) E.at('eleph', e[4], e[5], .8); else E.at('creak', e[4], e[5], .8); }
}
