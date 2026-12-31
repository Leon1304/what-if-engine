// Was man von den Völkern 37–44 sieht: Hochwasser, Fallgruben, Pfähle, Setzschild, Seil des Lassoreiters, Wagenburg. Reines Bild (Regeln in w1.js). Fehlt ein Modell, steht an seiner Stelle ein Zeichen am Boden
import * as THREE from 'three'; import { LIB, TIME, FOG, FOGS, DARK, SUN, SUND, AMB, HAZE, HAZEC, EDGE, BANK, NOISET, NIGHT } from './assets.js'; import { UNITS, C } from './data.js'; import { J } from './figs.js'; import { WATER } from './terrain.js'; import { FLUT, FALLE, flutState } from './w1.js';
const M = new THREE.Matrix4(), V = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(1, 1, 1), Y = new THREE.Vector3(0, 1, 0), WOOD = 0xc9a56a, DEEP = .26, { min, max, sin, cos } = Math;
// Drehung, die eine Fläche an den Hang legt (r = halbe Breite)
const N0 = new THREE.Vector3(), QN = new THREE.Quaternion(), QH = new THREE.Quaternion(), hang = (fx, x, z, r) => QN.setFromUnitVectors(Y, N0.set(fx.gy(x - r, z) - fx.gy(x + r, z), 2 * r, fx.gy(x, z - r) - fx.gy(x, z + r)).normalize());
const VS = 'attribute float aP; varying float vP; varying vec3 vWq; uniform float uK; void main() { vP = aP; vec4 w = modelMatrix * vec4( position, 1. ); w.y += uK * ' + DEEP.toFixed(2) + ' - .04; vWq = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }';
const FS = `varying float vP; varying vec3 vWq; uniform sampler2D uFog; uniform float uFogS, uT, uK; uniform vec3 uSun, uSunD, uAmb;
${EDGE}${BANK}
void main() { vec2 p = vWq.xz; float m = smoothstep( .02, .3, vP * uK - ( 1. - uK ) * .3 + ( bn( p * 1.1 ) - .5 ) * .12 ); if ( m < .01 ) discard; vec2 g = vec2( bn( p * 1.9 + vec2( uT * .5, 0. ) ) - .5, bn( p * 1.9 + vec2( 9., uT * .42 ) ) - .5 ) * .34; vec3 N = normalize( vec3( g.x, 1., g.y ) ), V = normalize( cameraPosition - vWq ), L = normalize( uSunD ); float fr = pow( 1. - max( 0., dot( N, V ) ), 3. ), cl = bn( p * .12 + uT * .03 );
 vec3 sky = mix( uAmb * vec3( .5, .68, .95 ), uAmb * 1.05 + uSun * .22, cl ), c = mix( vec3( .23, .22, .14 ), vec3( .12, .21, .22 ), smoothstep( .1, .8, vP ) ) * ( uAmb + uSun * .5 ); c = mix( c, sky, .26 + .5 * fr ); c += uSun * pow( max( 0., dot( N, normalize( V + L ) ) ), 160. ) * 1.3; float f = smoothstep( .62, .75, bn( p * 2.6 + uT * .35 ) ) * ( 1. - smoothstep( .1, .5, vP ) ); c = mix( c, ( uAmb + uSun * .6 ) * .8, f * .6 );
 gl_FragColor = vec4( c, m * .74 );
 { float fv = texture2D( uFog, p * uFogS ).r, ke = smoothstep( .04, .7, edge( p * uFogS ) ); vec3 e = gl_FragColor.rgb; float l = dot( e, vec3( .3, .59, .11 ) ), a = gl_FragColor.a; e = mix( mix( e, vec3( l ) * vec3( .86, .95, 1.12 ), .5 ) * .5, e, smoothstep( .5, 1., fv ) ); e = haze( e, length( cameraPosition - vWq ) ); float u = smoothstep( .04, .46, fv ) * ke; if ( u < 1. ) e = mix( bank( p ), e, u ); gl_FragColor = vec4( e, a ); }
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
// Wasserfläche eines Beckens: folgt dem Gelände, spart höheres Land aus und wird zum Rand hin dünn
export function sheet(v, b, R = FLUT.r) {
  const n = v.o.low ? 26 : 44, pos = [], att = [], ix = [], W = v.W, T = v.ter, h0 = W.hgt(b.cx, b.cy), q = R * 2 / n, m = W.N * C; for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) { const x = b.cx - R + i * q, z = b.cy - R + j * q, X = min(m - .01, max(0, x)), Z = min(m - .01, max(0, z)), d = Math.hypot(x - b.cx, z - b.cy) / R, up = W.hgt(X, Z) - h0; pos.push(x, T.gy(X, Z), z); att.push(x !== X || z !== Z ? 0 : max(0, min(1, (1 - d) * 3.2) * min(1, max(0, (1.05 - up) * 4)))); }
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i; if (att[a] + att[a + 1] + att[a + n + 1] + att[a + n + 2] > 0) ix.push(a, a + n + 1, a + 1, a + 1, a + n + 1, a + n + 2); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('aP', new THREE.BufferAttribute(new Float32Array(att), 1)); g.setIndex(ix); g.computeBoundingSphere();
  const mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, transparent: true, depthWrite: false, uniforms: { uK: { value: 0 }, uT: TIME, uNz: NOISET, uFog: FOG, uFogS: FOGS, uDark: DARK, uHaze: HAZE, uHazeC: HAZEC, uSun: SUN, uSunD: SUND, uAmb: AMB, uNight: NIGHT } })); mesh.renderOrder = 2; mesh.userData.w1 = 1; v.scene.add(mesh); return mesh;
}
export const gone = (v, m) => { v.scene.remove(m); m.geometry.dispose(); m.material.dispose(); };
// Wagenburg: Die Bretterwand dreht nicht mit jedem Ziel mit. Im Ring bleibt sie ganz stehen, sonst schwenkt sie erst, wenn der Feind weit an der Seite steht
export function wall(v, u, want) { if (!u.wb) { v.wa = null; return want; } if (u.fm === 60 && !u.o && (u.fx || u.fy)) return v.wa = Math.atan2(u.fx, u.fy); let d = want - (v.wa ??= want); d -= Math.round(d / 6.2832) * 6.2832; if (Math.abs(d) > 1.05) v.wa = want; return v.wa; }
export function w1Drop(v) { for (const m of v.seen1?.values() || []) gone(v, m); v.seen1 = null; }
export const w1View = {
  $flutw([, , , x, z], T, fx) { this.waves.push({ x, z, r: FLUT.r, t: T, c: 0x5fb4e8 }); if (this.sees(x, z)) { fx.splash(x, fx.gy(x, z) + .3, z, 2); fx.dust(x, fx.gy(x, z), z, 1, 8, 0xd8e4ea, .8); } },
  $grube([, , x, z], T, fx) { if (!this.sees(x, z)) return; const y = fx.gy(x, z); fx.dust(x, y, z, .6, 12, 0x9a8a5c, .9); fx.burst(x, y + .15, z, 0x7a8a46, 10, 2.6, .09, .8); void T; },
  $falle([, p, x, z], T, fx) { if (p !== this.me && this.me >= 0) return; fx.dust(x, fx.gy(x, z), z, .5, 6, 0x9a8a5c, .5); void T; },
  $lasso([, id, h], T, fx) { const u = this.W.id.get(id); if (u && this.sees(u.x, u.y)) { fx.dust(u.x, fx.gy(u.x, u.y), u.y, .35, 6, 0xb5a080, .7); (this.ropes ||= new Map()).set(id, h); } void T; },
  $burg([, id], T, fx) { const u = this.W.id.get(id); if (u && this.zoom < 60 && this.sees(u.x, u.y)) fx.dust(u.x, fx.gy(u.x, u.y), u.y, .7, 7, 0xb9a27c, .6); void T; },
  $glocke([, , , x, z], T) { this.waves.push({ x, z, r: 22, t: T, c: 0xffcf5a }); },
  // Jedes Bild
  _w1(dt, on) {
    const W = this.W; if (!W.w1) return; const fx = this.fx, B = this.bars, t = fx.t, T = W.t, low = this.o.low, far = this.zoom > 62, me = this.me, at = u => { const v = this.us.get(u.id); if (!v) return null; const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix; return [x, fx.gy(x, z), z, v]; };
    // Hochwasser: steigt in den ersten vier Sekunden, fällt in den letzten sechs
    const S1 = this.seen1 ||= new Map(); for (const b of W.B) if (b.ft != null && !b.dead) { const [z, n] = flutState(W, b), m0 = S1.get(b.id); if (z === 1 && n < 14 || z === 2) { const m = m0 || sheet(this, b); if (!m0) S1.set(b.id, m); m.material.uniforms.uK.value = z === 1 ? 0 : min(1, (FLUT.last - n + this.mix) / 40, (n - this.mix + 1) / 60); if (z === 2 && !far) for (let i = 0, k = dt * (low ? 5 : 14); i < 3; i++) if (fx.rnd() < k / 3) { const a = fx.r(0, 6.283), r = fx.r(1.5, FLUT.r - 1), x = b.cx + cos(a) * r, y = b.cy + sin(a) * r; if (on(x, y) && this.sees(x, y) && W.hgt(x, y) - W.hgt(b.cx, b.cy) < .9) fx.gleam(x, fx.gy(x, y) + DEEP + .02, y, .16, 0xdfeff5); } } if (z === 1 && b.p >= 0) B.range(b.cx, b.cy, FLUT.r, 0x5fb4e8, fx.gy, .5 + .4 * sin(t * 6)); }
    for (const [id, m] of S1) { const b = W.id.get(id); if (!b || b.dead || b.ft == null || flutState(W, b)[0] !== 2 && flutState(W, b)[0] !== 1) { gone(this, m); S1.delete(id); } }
    if (W.flut?.length && !far) for (const u of W.U) { if (u.dead || u.in || u.mvd !== T || u.on || fx.rnd() > dt * 5 || !on(u.x, u.y) || !this.sees(u.x, u.y) || UNITS[u.t].tags[0] === 'ship') continue; for (const b of W.flut) if (Math.hypot(u.x - b.cx, u.y - b.cy) < FLUT.r - .6) { const p = at(u); if (p) fx.splash(p[0], p[1] + DEEP, p[2], .6); break; } }
    // Fallgruben: die eigenen immer, fremde erst, wenn man sie bemerkt hat
    const mt = W.P[me]?.team; for (const g of W.gr || []) { const mine = me < 0 || (g.p >= 0 && W.ally(me, g.p)); if (!mine && !g.s && !((g.sn || 0) >> min(30, mt) & 1) || !on(g.x, g.y) || !(mine || this.sees(g.x, g.y))) continue; const n = g.s ? 'p_grube_1' : 'p_grube_0', y = fx.gy(g.x, g.y), k = g.s ? min(1, (FALLE.open - (T - g.s)) / 20) : 1; if (LIB[n]) { J.fill(0); M.compose(V.set(g.x, y - (1 - k) * .1, g.y), hang(fx, g.x, g.y, .5).multiply(QH.setFromAxisAngle(Y, g.id * 1.7)), S.setScalar(max(.05, k))); this.put(n, M); } else B.ring(g.x, y, g.y, .55, g.s ? 0x6a4a2c : 0x7fa84a, .9 * k, g.s ? 0 : 1); if (!g.s && !far) B.ring(g.x, y + .02, g.y, .62, mine ? 0x8fd06a : 0xff7a4a, .45, 1); }
    const c = this.a1?.(); if (c) B.range(c[0], c[1], FALLE.r, c[2] ? 0xff5a4a : 0x8fd06a, fx.gy, .95);
    if (far) return; for (const u of W.U) {
      const war = u.t === 'war' && W.P[u.p].f === 44, pav = u.t === 'f40', own = W.ally(me, u.p); if (!(war || pav || u.ls > 0 || u.lu && own || u.fd > T) || u.dead || u.in || !on(u.x, u.y) || !this.sees(u.x, u.y)) continue; const p = at(u); if (!p) continue; const [x, y, z, v] = p;
      if (war && T - (u.mvd ?? -99) > 20 && LIB.p_pfahl) for (let i = 0; i < 6; i++) { const a = i / 6 * 6.2832 + .4, X = x + cos(a) * 3, Z = z + sin(a) * 3, k = W.pf.cell(X, Z); if (W.ter[k] !== 2 && W.ter[k] !== 1) continue; J.fill(0); M.compose(V.set(X, WATER, Z), Q.setFromAxisAngle(Y, a), S.setScalar(1)); this.put('p_pfahl', M); }
      if (pav && T - (u.mvd ?? -99) > 12 && LIB.p_pavese) { const k = min(1, (T - (u.mvd ?? -99) - 12 + this.mix) / 4), a = v.a; J.fill(0); const X = x + sin(a) * .36, Z = z + cos(a) * .36; M.compose(V.set(X, (u.on ? y : fx.gy(X, Z)) - (1 - k) * .5, Z), Q.setFromAxisAngle(Y, a), S.setScalar(1)); this.put('p_pavese', M, this.col(u.p)); }
      if (u.lu && own) B.ring(x, y, z, .4, u.lm ? 0xff7a4a : 0x8fd06a, .7, 1);
      if (u.ls > 0) { const h = W.id.get(u.ls), q = h && at(h); if (q) { const dx = q[0] - x, dz = q[2] - z, D = Math.hypot(dx, dz), n = max(2, Math.round(D * 5)); for (let i = 1; i < n; i++) { const k = i / n; B._mark(x + dx * k, y + .4 + .25 * k - sin(k * 3.14) * .14, z + dz * k, Math.atan2(dz, -dx), D / n * .55, .02, 3, 0, WOOD, 1); } } }
    }
  },
};
