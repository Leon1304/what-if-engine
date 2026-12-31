// Spezialeinheiten im Bild (js/spezial.js): Pauken schlagen, Hunde laufen, das Kamel lässt sich nieder; Netz, Schlinge, Benommenheit und Lichtzeichen am Getroffenen. Ändert nichts am Spielstand
import * as THREE from 'three';
import { LIB } from './assets.js'; import { UNITS } from './data.js'; import { stamp } from './w3aview.js';
const M = new THREE.Matrix4(), { sin, abs, min } = Math;
// Gelenke nach der gewöhnlichen Haltung (pose.js). J = [Arm R, Arm L, Bein 0–3, Arm R quer, Arm L quer]; gibt zurück, wie tief der Körper sinkt
export function limbs(w, d, T, id, v, u, mv, sw, fight, act, J) {
  const a = d.art; let low = 0; if (a.key === 'sp2a') { J[4] = mv ? sin(v.ph * 1.25) * .8 : 0; J[5] = mv ? sin(v.ph * 1.25 + 2.4) * .8 : 0; }
  if (a.tune === 'drums' && !fight) { const q = T * (mv ? 6.4 : 4.2) + id; J[0] = -.06 - abs(sin(q)) * .42; J[1] = -.06 - abs(sin(q + 1.57)) * .42; } else if (a.tune === 'horn' && !fight) { J[0] = -.05 + sin(T * 1.3 + id) * .04; J[1] = mv ? sw * .25 : -.1; } else if (a.song && !fight) { J[0] = -.1 + sin(T * 8 + id) * .05; J[1] = -.1 + sin(T * 6.3 + id) * .05; J[6] = -.18; J[7] = .18; }
  if (a.key === 'sp3b' && act === 2) { J[0] = 1.18 + sin(T * 2.1 + id) * .03; J[1] = -.45; }
  if (a.haka && u) low = Math.max(0, stamp(u, w.W, T, id, J));
  if (a.kneel) { const k = v.low = (v.low || 0) + ((act === 2 && !mv && w.W.t - (u?.mvd ?? -99) > 2 ? 1 : 0) - (v.low || 0)) * min(1, w.dt * 4.5); if (k > .01) { J[2] = J[2] * (1 - k) - 1.3 * k; J[3] = J[3] * (1 - k) - 1.3 * k; J[4] = J[4] * (1 - k) + 1.3 * k; J[5] = J[5] * (1 - k) + 1.3 * k; low = .4 * k; } }
  return low;
}
// Zustände am Getroffenen: Netz oder Schlinge, Hornissen und Sterne über Benommenen, Blinken über Angestrahlten
// Allein ausgewählt (sel): Umkreis, in dem Ruf, Trommel, Lied, Schanze oder Feldschmiede wirken
export function marks(w, u, x, y, z, sel) {
  const q = UNITS[u.t].art, t = w.W.t; if (q && sel && u.p === w.me && w.sel.size === 1) { const r = q.aura?.[1] || q.song?.[0] || q.mend?.[0] || q.dig || q.shy || q.lurk?.[1]; if (r) w.fx.range(x, z, r, 0xffd76a); } if (!u.sx) return;
  const fx = w.fx, cav = UNITS[u.t].tags.includes('cav'), h = cav ? 1.35 : .85; if (u.nt > t) { const n = u.ls > 0 && LIB.p_lasso ? 'p_lasso' : cav ? 'p_noose' : 'p_net'; if (LIB[n] && !(u.ls < 0)) w.put(n, M.makeRotationY(u.id).setPosition(x, y, z), w.col(-1)); }
  if (w.zoom > 55) return; if (u.dz > t && fx.rnd() < w.dt * 9) { const a = fx.r(0, 6.28); fx.p(x + sin(a) * .22, y + h * fx.r(.6, 1), z + Math.cos(a) * .22, fx.r(-.9, .9), fx.r(-.3, .5), fx.r(-.9, .9), .4, .022, .018, 0, 0x2a2014, .95, { drag: .5, grav: 0 }); }
  if (u.mk > t && fx.rnd() < w.dt * 3.5) fx.gleam(x + fx.r(-.1, .1), y + h + .25, z, .26, 0xe8f6ff);
}
// Ereignisse aus spezial.js; view.js ruft sie als $net, $praise, $tune
export const EVENTS = {
  $net([, id], T, fx) { const u = this.W.id.get(id); if (!u || this.zoom > 60 || !this.sees(u.x, u.y)) return; const y = fx.gy(u.x, u.y); fx.dust(u.x, y, u.y, .2, 5, 0xb5a080, .6); },
  $jet([, id, e], T, fx) { const u = this.W.id.get(id), q = this.W.id.get(e); if (!u || !this.sees(u.x, u.y)) return; const X = q?.cx ?? q?.x ?? u.x, Y = q?.cy ?? q?.y ?? u.y, D = Math.hypot(X - u.x, Y - u.y) || 1, a = (X - u.x) / D, b = (Y - u.y) / D, x = u.x + a * .95, z = u.y + b * .95, y = fx.gy(u.x, u.y) + .55; fx.glow(x, y, z, 2.2, .8, .25, 0xff9a40); if (this.zoom > 60) return; for (let i = 0; i < 9; i++) { const v = fx.r(2.5, 5.5); fx.puff(x, y, z, a * v + fx.r(-.6, .6), fx.r(-.1, .9), b * v + fx.r(-.6, .6), i % 3 ? (i % 2 ? 0xffb040 : 0xff6a1e) : 0x5a5048, fx.r(.18, .34), fx.r(.25, .5), .85); } fx.burst(x, y, z, 0xffc060, 8, 4.5, .035, .5); },
  $praise([, id], T, fx) { const u = this.W.id.get(id); if (!u || !this.sees(u.x, u.y)) return; const y = fx.gy(u.x, u.y); for (let i = 0; i < 5; i++) fx.gleam(u.x + fx.r(-.3, .3), y + fx.r(.6, 1.3), u.y + fx.r(-.3, .3), .24, 0xffd76a); },
  $tune([, id, k], T, fx) { const u = this.W.id.get(id); if (!u || this.zoom > 60 || !this.sees(u.x, u.y)) return; const y = fx.gy(u.x, u.y), c = k === 'song' ? 0xffd76a : k === 'horn' ? 0xf4e2b8 : 0xffb070; for (let i = 0; i < 4; i++) fx.gleam(u.x + fx.r(-.35, .35), y + 1.1 + i * .13, u.y + fx.r(-.35, .35), .16, c); },
};
// Mündung je Waffe: [vor, hoch, Stärke]. Das Kamel liegt beim Schuss
const MUZ = { sp37b: [.42, .78, .8], sp1b: [.95, .92, 1.7], sp4b: [.72, .93, 1], sp7b: [.72, .53, 1.9], sp10b: [.74, .53, 1.9], f41: [.62, .92, 1.5], sp41a: [.74, .53, 1.6], sp42b: [.72, .93, 1.4], sp43b: [.86, .93, 1.3] };
export const muzzle = (t, at) => at(...(MUZ[t] || [.86, .53, 1]));
