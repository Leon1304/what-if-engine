// Mannschaften an Geschützen und der Händler neben seinem Wagen: Leute des eigenen Volkes, die schieben, laden, zünden und kurbeln. Reines Bild, die Simulation kennt nur das Geschütz.
// Je mehr das Geschütz einsteckt, desto weniger stehen noch. Fällt es, fallen auch sie.
import * as THREE from 'three'; import { LIB } from './assets.js'; import { J } from './figs.js'; import { DT } from './sim.js'; import { hash } from './num.js';
const M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), M3 = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), S = new THREE.Vector3(), E = new THREE.Euler(), FS = 1.18, PI = Math.PI, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), ease = t => t * t * (3 - 2 * t), lerp = (a, b, t) => a + (b - a) * t;
// Je Mann: [Aufgabe, Platz im Stand [x, z, Blick], Platz im Marsch [x, z], Platz beim Laden [x, z, Blick] oder 0, Geschoss in der Hand, Einheit]. z zeigt in Schussrichtung
export const CREW = {
  ram: [['push', [.21, -1, 0], [.21, -1]], ['push', [-.21, -1, 0], [-.21, -1]], ['push', [.66, -.25, 0], [.66, -.25]], ['push', [-.66, -.25, 0], [-.66, -.25]]],
  cat: [['wind', [.2, -.98, 0], [.2, -1]], ['lay', [.74, -.3, -1], [.66, -.2], [.56, -.62, -1.4], 'p_stone'], ['wind', [-.2, -.98, 0], [-.2, -1]]],
  bal: [['wind', [.02, -1.02, 0], [.02, -1.05]], ['lay', [.56, -.3, -.9], [.5, -.3], [.36, -.05, -1.1], 'p_bolt']],
  treb: [['wind', [.24, -1.22, 0], [.24, -1.25]], ['lay', [.86, -.5, -1], [.78, -.3], [.46, -1.05, -2], 'p_stone'], ['wind', [-.24, -1.22, 0], [-.24, -1.25]]],
  can: [['fire', [.44, -.34, -.35], [.17, -1]], ['wipe', [-.46, -.16, .15], [-.17, -1], [-.1, 1.22, PI - .1]]],
  bomb: [['fire', [.64, -.46, -.5], [.2, -1]], ['lay', [-.66, -.2, .2], [-.2, -1], [-.12, 1.0, PI], 'p_stone'], ['post', [-.95, -.85, 0], [.7, -.2], 0, 0, 'gunner']],
  how: [['fire', [-.56, -.34, .3], [.18, -1.06]], ['lay', [.5, -.62, -.4], [-.18, -1.06], [.2, .86, PI + .2], 'p_ball'], ['post', [-.95, -.95, 0], [-.7, -.2], 0, 0, 'gunner']],
  gat: [['turn', [.42, -.32, -.35], [.17, -1.06]], ['feed', [-.42, -.42, .35], [-.17, -1.06]]],
  f21: [['fire', [.44, -.42, -.35], [.17, -1]], ['lay', [-.52, -.5, .3], [-.17, -1], [-.44, .3, 2.2], 'p_arrow']],      // Hwacha: einer zündet, einer steckt neue Raketenpfeile in den Kasten
  trader: [['lead', [.42, .6, -.9], [.36, .74]]],
  wagon: [['pack', [.44, .8, -.9], [.38, .94], [.42, 1.4, 0]], ['pack', [-.42, -1.4, .3], [-.3, -1.4], [-.44, 1.34, .1]]],      // Bauwagen: einer führt den Esel, einer geht hinterher; beim Aufschlagen hämmern beide vorn
  yurt: [['pack', [.42, .7, -.9], [.36, .84], [.42, 1.3, 0]]],      // Jurtenkarren: einer führt das Zugtier und baut die Jurte wieder auf
  zelt: [['pack', [.52, .8, -.9], [.46, .94], [.52, 1.5, 0]], ['pack', [-.52, .8, .9], [-.46, .94], [-.52, 1.5, 0]]]
};
const SHOT = { can: ['c_shot', .42, .5], bomb: ['c_stones', .72, .3], how: ['c_shells', .68, -.16], gat: ['c_ammo', -.76, .1], cat: ['c_stones', .86, .3], treb: ['c_stones', .98, .25], bal: ['c_bolts', .62, .32], f21: ['c_bolts', -.7, .1] };
export const men = (t, hp) => { const n = CREW[t]?.length || 0; return n && Math.max(1, Math.ceil(n * Math.min(1, hp * 1.25))); };
const unit = q => q[5] || 'worker', spot = (x, z, a, X, Z) => [x + Math.cos(a) * X + Math.sin(a) * Z, z - Math.sin(a) * X + Math.cos(a) * Z];
// Ein Mann fällt: aus dem Stand oder mit dem Geschütz
function down(w, t, p, id, x, z, v, i, how) { const q = CREW[t][i], [X, Z] = spot(x, z, v.a, q[1][0], q[1][1]), e = unit(q), a = hash(id, i, 5) * 6.283; w.gore.fall({ t: e, p, id: id * 8 + i + 1, x: X, z: Z, a: v.a + q[1][2], how, n: w.model(e, p, id + i), col: w.col(p), gear: w.gear(p, e), v: 0, dx: v.hx ?? Math.sin(a), dz: v.hz ?? Math.cos(a), by: v.by, fly: 0 }); }
export function disband(w, t, p, id, x, z, v, how) { const n = v.men ?? CREW[t]?.length ?? 0; for (let i = 0; i < n; i++) if (w.zoom < 70) down(w, t, p, id, x, z, v, i, t === 'trader' ? 0 : how); }
// Gerät in der rechten Hand, tilt: 0 = aufrecht, 1,5 = waagerecht nach vorn
function tool(w, n, name, tilt, col) { const R = LIB[n]?.parts.find(q => q.name === 'armR')?.p || [.1, .39, 0], a = J[0], b = J[6]; M2.copy(M).multiply(M3.makeRotationFromEuler(E.set(a, b, 0, 'YXZ')).setPosition(R[0], R[1], R[2])).multiply(M3.makeRotationX(tilt - a).setPosition(0, -.165, .026)); J.fill(0); w.put(name, M2, col); }
// w = Ansicht, v = Anzeigezustand des Geschützes (go = Marsch 0–1, wk = am Rohr 0–1, men = wie viele noch stehen)
export function crew(w, t, p, id, x, z, v, mv, sp, act, u, col, hp) {
  const L = CREW[t]; if (!L) return; const n = men(t, hp), T = w.fx.t, hit = T - v.h, f = act === 2, cd = f && u ? u.cd - w.mix * DT : 9, show = w.zoom < (w.o.low ? 38 : 66); if (v.men > n && show) for (let i = n; i < v.men; i++) down(w, t, p, id, x, z, v, i, 0); v.men = n; if (!show) return;
  const g0 = v.go || 0, k0 = v.wk || 0; v.go = clamp(g0 + (mv ? 1 : -1) * w.dt * 2.2, 0, 1); v.wk = clamp(k0 + (!mv && (t === 'wagon' || t === 'yurt' || t === 'zelt' ? act === 1 : f && hit > .45 && cd > 1.15) ? 1 : -1) * w.dt * 1.5, 0, 1); const go = ease(v.go), wk = ease(v.wk), a = v.a; v.cp = (v.cp || 0) + w.dt * (mv ? Math.max(sp, .5) * 4.4 : 5.2); const pace = mv ? 1 : 0, gy = w.fx.gy;
  // Munition liegt daneben, sobald das Geschütz steht
  const H = SHOT[t]; if (H && go < .4 && LIB[H[0]]) { const [X, Z] = spot(x, z, a, H[1], H[2]), s = ease(clamp(1 - go * 2.5, 0, 1)); J.fill(0); w.put(H[0], M2.compose(V.set(X, gy(X, Z), Z), Q.setFromEuler(E.set(0, a, 0)), S.setScalar(s * 1.05)), col); }
  for (let i = 0; i < n; i++) {
    const q = L[i], r = q[0], P = q[3], k = P ? wk * (1 - go) : 0, [X, Z] = spot(x, z, a, lerp(lerp(q[1][0], q[2][0], go), P ? P[0] : 0, k), lerp(lerp(q[1][1], q[2][1], go), P ? P[1] : 0, k)), e = unit(q), m = w.model(e, p, id + i), o = hash(id, i, 2) * 6.283;
    const step = pace || (v.go !== 0 && v.go !== 1) || (P && v.wk !== 0 && v.wk !== 1), ph = v.cp + o, sw = step ? Math.sin(ph) : 0; J.fill(0); let lean = 0, bob = step ? Math.abs(Math.cos(ph)) * .026 : Math.sin(T * 1.6 + o) * .004, face = lerp(q[1][2], 0, go), kit = '', tilt = 0, ball = 0; if (k) { let d = P[2] - face; face += d * k; } J[2] = sw * .62; J[3] = -sw * .62;
    if (go > .5 && r !== 'lead' && r !== 'post' && r !== 'pack') { const b = q[2][1] < -.6; J[0] = -1.28 + sw * .06; J[1] = -1.28 - sw * .06; lean = b ? .3 : .12; if (!b) J[0] = -.45 + sw * .3; }      // schieben oder nebenher
    else switch (r) {
      case 'push': { const s = f || hit < .6 ? (cd < .5 ? -.12 * ease(1 - clamp(cd / .5, 0, 1)) : hit < .5 ? .16 * (1 - hit * 2) : 0) : 0; J[0] = J[1] = f ? -1.2 : -.25 + Math.sin(T + o) * .05; lean = (f ? .16 : 0) + s; if (f) { J[2] = -.35; J[3] = .4; } break; }
      case 'wind': { const w1 = f && hit > .5 && cd > .4; J[0] = w1 ? -.95 + Math.sin(T * 5.5 + o) * .55 : -.2; J[1] = w1 ? -.95 + Math.cos(T * 5.5 + o) * .55 : -.15; lean = w1 ? .2 + Math.sin(T * 5.5 + o) * .06 : 0; if (w1) { J[2] = -.25; J[3] = .28; } break; }
      case 'turn': { const w1 = f || hit < .4; J[0] = w1 ? -1 + Math.sin(T * 13) * .28 : -.3; J[6] = w1 ? Math.cos(T * 13) * .25 : 0; J[1] = w1 ? -1.15 : -.2; lean = w1 ? .12 : 0; break; }
      case 'feed': { const w1 = f || hit < .4, s = (T * 1.4 + o) % 1; J[0] = J[1] = w1 ? lerp(-.5, -1.9, s < .4 ? ease(s / .4) : 1 - ease((s - .4) / .6)) : -.15; lean = w1 ? .1 : 0; break; }
      case 'fire': { const c = f && cd < .5 ? ease(1 - clamp(cd / .5, 0, 1)) : 0, b = hit < .9 ? 1 - ease(clamp((hit - .1) / .8, 0, 1)) : 0; J[0] = lerp(-.75, -1.25, c) - b * .2; J[1] = b ? -2.5 * b : -.1; lean = c * .16 - b * .2; if (b) face += .5 * b; kit = 't_torch'; tilt = .25 + c * .95; break; }
      case 'wipe': { const at = k > .9, s = Math.sin(T * 5 + o), b = hit < .8 ? 1 - ease(clamp((hit - .1) / .7, 0, 1)) : 0; J[0] = at ? -1.15 + s * .35 : -.5; J[1] = at ? -1.15 + s * .35 : b ? -2.5 * b : -.3; lean = at ? .14 + s * .12 : -b * .15; kit = 't_wisch'; tilt = at ? 1.42 : lerp(.05, .5, k); break; }
      case 'lay': { const c = f && hit > .4 && k < .97 && cd > 1.15, b = hit < .8 && (t === 'bomb' || t === 'how') ? 1 - ease(clamp((hit - .1) / .7, 0, 1)) : 0; ball = c; J[0] = J[1] = c ? -1.05 : k > .9 ? -1.35 + Math.sin(T * 4 + o) * .12 : b ? -2.5 * b : -.12; lean = c ? -.06 : k > .9 ? .18 : -b * .15; break; }
      case 'lead': J[0] = -.15 - sw * .35; J[1] = -.85; break;
      case 'pack': if (k > .9) { const q = (T * 1.12 + o) % 1, g = q < .5 ? lerp(-.42, -2.1, ease(q / .5)) : q < .62 ? lerp(-2.1, -.42, Math.pow((q - .5) / .12, 1.8)) : -.42; J[0] = g; J[1] = g * .5 - .4; lean = lerp(.26, -.1, (g + .42) / -1.68); J[2] = -.24; J[3] = .28; kit = 't_hammer'; tilt = 1.8; } else if (i) { J[0] = -sw * .45; J[1] = sw * .45; } else { J[0] = -.15 - sw * .35; J[1] = -.85; } break;
      case 'post': J[0] = mv ? -.95 - sw * .05 : -.82; J[1] = J[0]; break;
    }
    if (f === false && !mv && !step && r !== 'lead') face += (hash(id, i, 3) - .5) * .7; E.set(lean, a + face, sw * .02, 'YXZ'); const y = gy(X, Z); M.compose(V.set(X, y + bob, Z), Q.setFromEuler(E), S.setScalar(FS)); w.put(m, M, col, 0, 0, id * 8 + i + 1);
    if (ball && LIB[q[4]]) { J.fill(0); w.put(q[4], M2.copy(M).multiply(M3.makeScale(q[4] === 'p_bolt' ? 1 : .95, 1, 1).setPosition(0, .4, .2)), col); }
    if (kit && LIB[kit]) { tool(w, m, kit, tilt, col); if (kit === 't_torch' && w.zoom < 50) { V.set(0, .4, .03).applyMatrix4(M2); w.light.flame(V.x, V.y - .04, V.z, .13, 1); } }
  }
}
