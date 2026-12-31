// Die vier besonderen Karten im Bild: Bauwerke, Lava und Lavabetten, Geysire, Aquädukt, Schreine, rote Brücken. Regeln in land.js, Lage in W.M.land (maps_b.js), Modelle in assets/lands_b.glb (blender/lands_b.py).
// Zeichnet nur, was es gibt; andere Karten haben kein W.M.land und kosten hier nichts. Ändert nie etwas an der Simulation.
import * as THREE from 'three';
import { C, LAND } from './data.js'; import { LIB, loadFile, TIME, FOG, FOGS, DARK, SUN, SUND, AMB, HAZE, HAZEC, EDGE, BANK, NOISET, NIGHT } from './assets.js'; import { J } from './figs.js'; import { hash } from './num.js'; import { lookOf } from './looks_b.js';
const HZ = 10, M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), S = new THREE.Vector3(1, 1, 1), Y = new THREE.Vector3(0, 1, 0), WHITE = new THREE.Color(1, 1, 1), MAXB = 32, sm = (a, b, v) => { v = Math.min(1, Math.max(0, (v - a) / (b - a))); return v * v * (3 - 2 * v); };
export const loadLand = W => (W?.M.land || W?.cfg.look >= lookOf('desert') ? loadFile('lands_b').catch(() => null) : null);
// Rote Brücken im Kirschblütental, sonst der gewöhnliche Name
export const spanOf = (W, n) => (W.M.land?.k === 'blossom' && LIB.bb_bridge_s ? 'bb_bridge_s' : n);
// Lava: dunkle Schollen treiben auf der Glut, dazwischen leuchten die Risse. vL = [Strom, Bett, Hitze des Betts]
const VS = `attribute vec3 aL; varying vec3 vL; varying vec3 vWq; uniform float uHeat[ ${MAXB} ]; void main() { vL = vec3( aL.xy, uHeat[ int( aL.z + .5 ) ] ); vec4 w = modelMatrix * vec4( position, 1. ); vWq = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`;
const FS = `varying vec3 vL; varying vec3 vWq; uniform sampler2D uFog; uniform float uFogS, uT, uNight; uniform vec3 uSun, uAmb;
${EDGE}${BANK}
float cracks( vec2 p ) { float a = abs( bn( p ) - .5 ), b = abs( bn( p * 1.9 + 7. ) - .5 ); return min( a, b * 1.25 + .012 ); }
void main() { vec2 p = vWq.xz; float n = bn( p * .8 ) * .6 + bn( p * 2.3 ) * .4 - .5, river = smoothstep( .3, .5, vL.x + n * .3 ), bed = smoothstep( .3, .52, vL.y + n * .34 ), h = vL.z; if ( max( river, bed ) < .01 ) discard;
 float heat = max( river, bed * h ), t = uT * .045 * mix( .35, 1., heat ); vec2 q = p * .62 + .5 * vec2( bn( p * .5 + t ), bn( p * .5 + 5. - t ) ) + vec2( t * .9, t * 1.6 );
 float c = cracks( q ), wide = mix( .012, .1, heat ), vein = smoothstep( wide, wide * .12, c ), pool = smoothstep( .5, .7, bn( p * .28 + t * 1.4 ) * .72 + bn( p * .9 - t * 2. ) * .28 ) * smoothstep( .55, 1., heat ), T = clamp( max( vein * ( .75 + .5 * bn( p * 1.7 + t ) ) * mix( .45, .95, heat ), pool * .85 ) * ( .86 + .14 * sin( uT * 1.3 + n * 9. ) ), 0., 1. );
 float rim = river > bed ? smoothstep( .42, .74, vL.x + n * .3 ) : smoothstep( .42, .8, vL.y + n * .34 ); T *= mix( .35, 1., rim );
 vec3 rock = vec3( .078, .064, .061 ) * ( .72 + .42 * bn( mat2( .8, .6, -.6, .8 ) * p * 1.3 ) + .3 * bn( mat2( .28, .96, -.96, .28 ) * p * 3.7 ) + .2 * bn( mat2( .6, -.8, .8, .6 ) * p * 9.1 ) ) * ( uAmb * .9 + uSun * .55 ), glow = mix( vec3( .34, .018, .002 ), vec3( .78, .13, .006 ), smoothstep( .15, .6, T ) ); glow = mix( glow, vec3( .95, .36, .03 ), smoothstep( .68, 1., T ) );
 float g = smoothstep( .05, .4, T ); vec3 col = mix( rock * ( 1. + heat * vec3( .7, .1, .0 ) ), glow * ( .95 + .35 * uNight ), g );
 float a = max( river, bed * max( smoothstep( .0, .25, h ) * .92, vein * .55 ) ); gl_FragColor = vec4( col, a );
 { float fv = texture2D( uFog, p * uFogS ).r, ke = smoothstep( .04, .7, edge( p * uFogS ) ); vec3 e = gl_FragColor.rgb; float l = dot( e, vec3( .3, .59, .11 ) ); e = mix( mix( e, vec3( l ) * vec3( .86, .95, 1.12 ), .5 ) * .5, e, smoothstep( .5, 1., fv ) ); e = haze( e, length( cameraPosition - vWq ) ); float u = smoothstep( .04, .46, fv ) * ke; if ( u < 1. ) e = mix( bank( p ), e, u ); gl_FragColor = vec4( e, a ); }
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
// Wasser der Reisfelder: spiegelt den Himmel, darin Reihen junger Pflanzen
const PV = 'attribute float aP; varying float vP; varying vec3 vWq; void main() { vP = aP; vec4 w = modelMatrix * vec4( position, 1. ); vWq = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }';
const PF = `varying float vP; varying vec3 vWq; uniform sampler2D uFog; uniform float uFogS, uT; uniform vec3 uSun, uSunD, uAmb;
${EDGE}${BANK}
void main() { vec2 p = vWq.xz; float m = smoothstep( .42, .72, vP + ( bn( p * 1.4 ) - .5 ) * .25 ); if ( m < .01 ) discard; vec2 g = vec2( bn( p * 2.6 + uT * .22 ) - .5, bn( p * 2.6 + 9. - uT * .2 ) - .5 ) * .1; vec3 N = normalize( vec3( g.x, 1., g.y ) ), V = normalize( cameraPosition - vWq ), L = normalize( uSunD ); float fr = pow( 1. - max( 0., dot( N, V ) ), 3. ), cl = bn( p * .06 + uT * .01 ) * .6 + bn( p * .15 ) * .4;
 vec3 sky = mix( uAmb * vec3( .5, .68, .95 ), uAmb * 1.05 + uSun * .22, smoothstep( .42, .7, cl ) ), c = vec3( .1, .15, .09 ) * ( uAmb + uSun * .5 ); c = mix( c, sky, .3 + .5 * fr ); c += uSun * pow( max( 0., dot( N, normalize( V + L ) ) ), 220. ) * 1.6;
 gl_FragColor = vec4( c, m * .72 );
 { float fv = texture2D( uFog, p * uFogS ).r, ke = smoothstep( .04, .7, edge( p * uFogS ) ); vec3 e = gl_FragColor.rgb; float l = dot( e, vec3( .3, .59, .11 ) ), a = gl_FragColor.a; e = mix( mix( e, vec3( l ) * vec3( .86, .95, 1.12 ), .5 ) * .5, e, smoothstep( .5, 1., fv ) ); e = haze( e, length( cameraPosition - vWq ) ); float u = smoothstep( .04, .46, fv ) * ke; if ( u < 1. ) e = mix( bank( p ), e, u ); gl_FragColor = vec4( e, a ); }
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
export class LandView {
  constructor(v) {
    this.v = v; const W = v.W, L = this.L = W.M.land || null; this.mesh = null; this.glow = []; this.heat = null; if (!L) return; const T = v.ter; this.props = L.props.map(p => this._prop(p)); this._aque(); if (T.lb?.hot || T.lb?.bed && !L.wan) this._lava(); if (T.lb?.step) this._paddy(); if (L.beds.length) { this.heat = new Float32Array(MAXB); this.cool = L.rings.map(() => -99); }
  }
  // Ort eines Bauwerks: Mitte der Grundfläche, auf dem tiefsten Boden der Ecken, damit nichts schwebt
  _prop(p) { const T = this.v.ter, x = (p.x + p.w / 2) * C, z = (p.y + p.h / 2) * C, a = p.w * C * .42, b = p.h * C * .42; let lo = 9, s = 0; for (const [i, j] of [[0, 0], [1, 1], [-1, 1], [1, -1], [-1, -1]]) { const h = T.h(x + i * a, z + j * b); lo = Math.min(lo, h); s += h / 5; } return { ...p, X: x, Z: z, Y: lo * .6 + s * .4, a: p.r * Math.PI / 2, R: Math.max(p.w, p.h) * C / 2 }; }
  // Alle Pfeiler einer Reihe schließen auf gleicher Höhe ab, sonst hätte die Rinne Stufen
  _aque() { const L = this.props.filter(p => p.k === 'eb_aque'), by = new Map(); for (const p of L) { const k = (p.r ? p.x : p.y) + '|' + p.r; if (!by.has(k)) by.set(k, []); by.get(k).push(p); } for (const R of by.values()) { R.sort((a, b) => a.X + a.Z - b.X - b.Z); let run = []; const end = () => { const y = Math.max(...run.map(p => p.Y)); for (const p of run) p.Y = y; run = []; }; for (const p of R) { run.push(p); if (!p.to) end(); } if (run.length) end(); } }
  _lava() {
    const { ter: T, W } = this.v, n = T.nx, hot = T.lb.hot, bed = T.lb.bed, N = W.N, B = this.L.bed, P = [], A = [], ix = [], id = new Int32Array(n * n).fill(-1); this.at = []; const on = k => (hot && hot[k] > .12) || (bed && bed[k] > .12);
    const near = k => { const x = (k % n) >> 1, y = ((k / n) | 0) >> 1; for (let r = 0; r < 4; r++) for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const X = x + i, Z = y + j; if (X >= 0 && Z >= 0 && X < N && Z < N && B[Z * N + X]) return B[Z * N + X]; } return 0; };
    const vert = k => { if (id[k] < 0) { id[k] = P.length / 3; P.push((k % n) / 2 * C, 0, ((k / n) | 0) / 2 * C); A.push(hot ? hot[k] : 0, bed ? bed[k] : 0, bed && bed[k] > .02 ? near(k) : 0); this.at.push(k); } return id[k]; };
    for (let j = 0; j < n - 1; j++) for (let i = 0; i < n - 1; i++) { const k = j * n + i; if (!on(k) && !on(k + 1) && !on(k + n) && !on(k + n + 1)) continue; const a = vert(k), b = vert(k + 1), c = vert(k + n), d = vert(k + n + 1); (i + j) & 1 ? ix.push(a, c, d, a, d, b) : ix.push(a, c, b, b, c, d); } if (!ix.length) return;
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3)); g.setAttribute('aL', new THREE.BufferAttribute(new Float32Array(A), 3)); g.setIndex(P.length / 3 > 65535 ? new THREE.BufferAttribute(new Uint32Array(ix), 1) : new THREE.BufferAttribute(new Uint16Array(ix), 1));
    const u = this.u = { uT: TIME, uNz: NOISET, uFog: FOG, uFogS: FOGS, uDark: DARK, uHaze: HAZE, uHazeC: HAZEC, uSun: SUN, uAmb: AMB, uNight: NIGHT, uHeat: { value: new Array(MAXB).fill(0) } }; this.mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, uniforms: u, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); this.mesh.frustumCulled = false; this.mesh.renderOrder = 0; this.v.scene.add(this.mesh); this._lay();
    for (let c = 0; c < N * N; c++) if (this.L.cov[c] === 2 && (c % N) % 3 === 0 && ((c / N) | 0) % 3 === 0) this.glow.push([(c % N + .5) * C, (((c / N) | 0) + .5) * C]);
  }
  // Reisfelder: flaches Wasser auf den Terrassen, an Kanten und unter Gebäuden keins
  _paddy() {
    const T = this.v.ter, n = T.nx, st = T.lb.step, wl = T.lb.wall, P = [], A = [], ix = [], id = new Int32Array(n * n).fill(-1), at = this.pat = [], vert = k => { if (id[k] < 0) { id[k] = at.length; P.push((k % n) / 2 * C, 0, ((k / n) | 0) / 2 * C); A.push(wl[k] ? 0 : st[k]); at.push(k); } return id[k]; };
    for (let j = 0; j < n - 1; j++) for (let i = 0; i < n - 1; i++) { const k = j * n + i; if (Math.max(st[k], st[k + 1], st[k + n], st[k + n + 1]) < .3) continue; const a = vert(k), b = vert(k + 1), c = vert(k + n), d = vert(k + n + 1); ix.push(a, c, d, a, d, b); } if (!ix.length) return;
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3)); g.setAttribute('aP', new THREE.BufferAttribute(new Float32Array(A), 1)); this.pm = A; g.setIndex(at.length > 65535 ? new THREE.BufferAttribute(new Uint32Array(ix), 1) : new THREE.BufferAttribute(new Uint16Array(ix), 1));
    this.pad = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: PV, fragmentShader: PF, uniforms: { uT: TIME, uNz: NOISET, uFog: FOG, uFogS: FOGS, uDark: DARK, uHaze: HAZE, uHazeC: HAZEC, uSun: SUN, uSunD: SUND, uAmb: AMB }, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); this.pad.frustumCulled = false; this.v.scene.add(this.pad);
  }
  _wet() { const { ter: T, W } = this.v, N = W.N, n = T.nx, g = this.pad.geometry.attributes, busy = (x, y) => x >= 0 && y >= 0 && x < N && y < N && W.occ[y * N + x]; this.pver = W.pf.ver; this.pn = W.B.length; for (let i = 0; i < this.pat.length; i++) { const k = this.pat[i], u = (k % n) / 2, v = ((k / n) | 0) / 2; g.position.setY(i, T.H[k] + .035); let m = this.pm[i]; for (const [a, b] of [[-.3, -.3], [.3, -.3], [-.3, .3], [.3, .3]]) if (busy(Math.floor(u + a), Math.floor(v + b))) m = 0; g.aP.setX(i, m); } g.position.needsUpdate = g.aP.needsUpdate = true; }
  // Höhen neu auflegen, wenn nebenan jemand den Boden geebnet hat
  _lay() { const T = this.v.ter, p = this.mesh.geometry.attributes.position; for (let i = 0; i < this.at.length; i++) p.setY(i, T.H[this.at[i]] + .03); p.needsUpdate = true; this.feet = T.foot.size; }
  // Hitze je Ring: 0 kalt, bis .55 in der Vorwarnung, 1 im Ausbruch, danach kühlt die Kruste zehn Sekunden ab
  _beds(on, dt) {
    const { v, L } = this, W = v.W, t = W.t + v.mix, fx = v.fx; L.rings.forEach((R, r) => {
      const e = W.E.cur.find(e => e.k === 'lava' && e.ring === r); let h = 0, boil = 0; if (e) { const w = LAND.warn * HZ; if (t < e.t0) { const u = 1 - (e.t0 - t) / w; h = .12 + u * .42; boil = .15 + u * .5; } else { h = Math.min(1, .55 + (t - e.t0) / 12); boil = 1; if (t > e.t1 - 30) { h = Math.max(.6, h - (t - e.t1 + 30) / 30 * .4); boil = .3; } } this.cool[r] = t; this.last = h; } else { const q = t - this.cool[r]; if (q >= 0 && q < 100) h = .6 * (1 - q / 100); }
      for (const b of R) { this.heat[b + 1] = h; if (this.u) this.u.uHeat.value[b + 1] = h; if (h < .05) continue; const [bx, by, br] = L.beds[b], x = bx * C, z = by * C; if (!on(x, z) || !v.knows(x, z)) continue; v.light.put(x, fx.gy(x, z) + .8, z, br * C * 1.7, h * h * .9, 0xff6a24, .5, 0); if (!v.sees(x, z)) continue;
        const spot = () => { const a = fx.rnd() * 6.283, q = Math.sqrt(fx.rnd()) * br * C * .8; return [x + Math.cos(a) * q, z + Math.sin(a) * q]; }, low = v.o.low ? .4 : 1;
        if (fx.rnd() < dt * 9 * boil * low) { const [X, Z] = spot(); fx.ember(X, fx.gy(X, Z) + .1, Z, 1 + boil * 1.6); } if (boil < 1 && fx.rnd() < dt * 5 * boil * low) { const [X, Z] = spot(); fx.puff(X, fx.gy(X, Z) + .1, Z, 0, fx.r(.7, 1.3), 0, 0xd8cfc6, fx.r(.8, 1.4), fx.r(1.2, 2), .4); }
        if (boil === 1 && fx.rnd() < dt * 1.5 * low) { const [X, Z] = spot(), Y0 = fx.gy(X, Z); fx.burst(X, Y0 + .1, Z, 0xff7a24, 7, fx.r(3.5, 6), .13, 1); fx.glow(X, Y0 + .6, Z, 3.4, .8, .7, 0xff8030); fx.puff(X, Y0 + .3, Z, 0, 1.4, 0, 0x4a4040, 1.7, 2.6, .5); for (let i = 0; i < 6; i++) fx.ember(X, Y0 + .2, Z, 2.4); } }
    });
  }
  frame(dt, on) {
    const L = this.L; if (!L) return; const v = this.v, W = v.W, fx = v.fx, t = fx.t, N = v.light.night; if (this.mesh && this.feet !== v.ter.foot.size) this._lay(); if (this.pad && (this.pver !== W.pf.ver || this.pn !== W.B.length)) this._wet(); if (this.heat) this._beds(on, dt);
    for (const [x, z] of this.glow) if (on(x, z) && v.knows(x, z)) v.light.put(x, v.ter.h(x, z) + .7, z, 5.2, .22 + .4 * N, 0xff6a24, .4, 0);
    if (this.glow.length && v.zoom < 50 && fx.rnd() < dt * 7) { const [x, z] = this.glow[Math.floor(fx.rnd() * this.glow.length)]; if (on(x, z) && v.sees(x, z)) fx.ember(x + fx.r(-1, 1), v.ter.h(x, z) + .15, z + fx.r(-1, 1), 1.3); }
    J.fill(0); const wide = (x, z) => on(x, z) || on(x + 4, z) || on(x - 4, z) || on(x, z - 5) || on(x, z + 4);
    for (const p of this.props) {
      const n = p.k; if (!LIB[n] || !wide(p.X, p.Z) || !this._known(p)) continue; M.compose(V.set(p.X, p.Y, p.Z), Q.setFromAxisAngle(Y, p.a), S); v.put(n, M, WHITE, 0, 0, p.s);
      if (n === 'eb_aque') { const a = p.r ? -Math.PI / 2 : 0; for (const [k, q] of [[p.to, a], [p.of, a + Math.PI]]) { if (k && q !== a) continue; M.compose(V.set(p.X, p.Y, p.Z), Q.setFromAxisAngle(Y, q), S); v.put(k ? 'eb_arch' : 'eb_stub', M, WHITE, 0, 0, p.s); } continue; }
      const see = v.sees(p.X + Math.sin(p.a) * (p.R + 1), p.Z + Math.cos(p.a) * (p.R + 1)), f = LIB[n].fire;
      if (n === 'lb_geyser') { this._geyser(p, t, dt, see); continue; } if (n === 'lb_cone') { v.light.put(p.X, p.Y + 3.6, p.Z, 6.5, .5 + .3 * N, 0xff6a24, .5, 0); if (see || v.knows(p.X, p.Z)) fx.smoke(p.X, p.Y + 3.4, p.Z, 0x6f6663, 1.7, p.s % 40, .42, .5); if (fx.rnd() < dt * 3) fx.ember(p.X + fx.r(-.5, .5), p.Y + 3.3, p.Z + fx.r(-.5, .5), 2); continue; }
      if (f?.length && N > .05) for (const q of f) { const c = Math.cos(p.a), s = Math.sin(p.a), x = p.X + q[0] * c + q[2] * s, z = p.Z - q[0] * s + q[2] * c; v.light.put(x, p.Y + q[1], z, n === 'bb_lantern' ? 3.2 : 4, .65 * N, 0xffb060, .3); }
      if (n === 'bb_shrine' && see) { if (fx.rnd() < dt * .9) fx.petals(p.X, p.Y + .6, p.Z, 3.4, 1); this._heal(p, dt); }
    }
  }
  _known(p) { const v = this.v; return v.knows(p.X, p.Z) || v.knows(p.X, p.Z + p.R + .8) || v.knows(p.X, p.Z - p.R - .8) || v.knows(p.X + p.R + .8, p.Z) || v.knows(p.X - p.R - .8, p.Z); }
  // Alle neun bis vierzehn Sekunden schießt das Wasser auf, dazwischen dampft das Becken
  _geyser(p, t, dt, see) { const fx = this.v.fx, T = 9 + (p.s % 50) / 10, u = (t + p.s) % T, y = p.Y + .5; if (!see) return; if (fx.rnd() < dt * 2.2) fx.steam(p.X, y, p.Z, .7, 1); if (u < 1.9) { const k = Math.sin(Math.min(1, u / 1.9) * Math.PI); if (fx.rnd() < dt * (this.v.o.low ? 14 : 34)) fx.p(p.X + fx.r(-.1, .1), y, p.Z + fx.r(-.1, .1), fx.r(-.35, .35), 3.2 + 4.6 * k, fx.r(-.35, .35), fx.r(.8, 1.15), .22, fx.r(.7, 1.1), 0, 0xf2f8fa, .85, { grav: -5.5, drag: .4 }); if (fx.rnd() < dt * 5) fx.puff(p.X, y + 2.4 * k, p.Z, fx.r(-.2, .2), .9, fx.r(-.2, .2), 0xf4f6f6, 1.7, 2.4, .5); } }
  // Wer am Schrein geheilt wird, schimmert
  _heal(p, dt) { const v = this.v, W = v.W, fx = v.fx; if (fx.rnd() > dt * 6) return; W.near(p.X, p.Z, LAND.shrine[0], u => { if (u.dead || u.in || u.p === 'w' || W.ship(u) || fx.rnd() > .35 || !v.sees(u.x, u.y)) return; const m = W.P[u.p].st[u.t].hp; if (u.hp < m && W.t - (u.ht || -999) > LAND.shrine[2] * HZ) fx.gleam(u.x + fx.r(-.25, .25), fx.gy(u.x, u.y) + fx.r(.4, 1.1), u.y + .1, .24, 0xffc4dc); }); }
  drop() { if (this.pad) { this.pad.removeFromParent(); this.pad.geometry.dispose(); this.pad.material.dispose(); this.pad = null; } if (this.mesh) { this.mesh.removeFromParent(); this.mesh.geometry.dispose(); this.mesh.material.dispose(); this.mesh = null; } }
}
