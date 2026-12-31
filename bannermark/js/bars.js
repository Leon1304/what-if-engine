// Anzeigen, die immer scharf bleiben: schmale Lebens- und Baulinien auf dem Schirm, Auswahlringe, Reichweite und Zielmarken am Boden. Nebel und Nacht schlucken sie nicht.
import * as THREE from 'three';
import { Quads } from './figs.js';
const COL = new THREE.Color(), GLSL = 'float sd( vec2 p, vec2 b, float r ) { vec2 q = abs( p ) - b + r; return min( max( q.x, q.y ), 0. ) + length( max( q, 0. ) ) - r; }\n', BLEND = { transparent: true, depthWrite: false, toneMapped: false }, hue = f => (f > .6 ? 0x7fbf5a : f > .3 ? 0xe0b040 : 0xd2513c);
// ---------- Schlichte Linien auf dem Schirm: aA = Ort und Füllung, aB = Breite, Höhe, Versatz nach oben (Bildpunkte), eben verlorenes Leben, aC = Farbe und Deckkraft ----------
const BV = 'attribute vec4 aA, aB, aC; uniform vec2 uR; varying vec2 p; varying vec4 vB, vC; void main() { p = position.xy * ( aB.xy * .5 + 1. ); vB = vec4( aB.xy * .5, aA.w, aB.w ); vC = aC; vec4 c = projectionMatrix * viewMatrix * vec4( aA.xyz, 1. ); c.xy += ( p + vec2( 0., aB.z ) ) * 2. / uR * c.w; gl_Position = c; }';
const BF = `varying vec2 p; varying vec4 vB, vC; uniform float uD; ${GLSL}
void main() { float aa = .6 / uD, x = ( p.x + vB.x ) / ( 2. * vB.x ), px = .5 / vB.x, f = smoothstep( vB.z + px, vB.z, x ), l = smoothstep( vB.w + px, vB.w, x ); float a = smoothstep( aa, - aa, sd( p, vB.xy, vB.y ) ) * vC.a * mix( .5, 1., max( f, l * .8 ) ); if ( a < .01 ) discard; gl_FragColor = vec4( mix( mix( vec3( .06, .055, .05 ), vec3( .95, .9, .8 ), l ), vC.rgb, f ), a ); }`;
// ---------- Zeichen am Boden: aA = Mitte und Drehung, aB = halbe Breite, halbe Tiefe, Art, Zusatz, aC = Farbe, aD = Gefälle in x und z ----------
const GV = 'attribute vec4 aA, aB, aC; attribute vec2 aD; varying vec2 p; varying vec4 vB, vC; void main() { vec2 q = position.xy * ( aB.xy + .22 ); p = q; vB = aB; vC = aC; float a = cos( aA.w ), b = sin( aA.w ); q = vec2( a * q.x + b * q.y, a * q.y - b * q.x ); vec4 c = viewMatrix * vec4( aA.x + q.x, aA.y + dot( q, aD ), aA.z + q.y, 1. ); gl_Position = projectionMatrix * c; vec4 e = projectionMatrix * ( c + vec4( 0., 0., .22, 0. ) ); gl_Position.z = e.z / e.w * gl_Position.w; }';
const GF = `varying vec2 p; varying vec4 vB, vC; uniform float uT; ${GLSL}
void main() { float art = vB.z, r = length( p ), aa = fwidth( p.x ) + fwidth( p.y ), a = 0.; vec3 c = vC.rgb;
 if ( art < .5 ) { float R = vB.x - .05, d = abs( r - R ), w = .019, t = atan( p.y, p.x ); a = smoothstep( w + aa, w - aa * .2, d ) + .42 * exp( - d * d * 190. ); a *= mix( 1., .35 + .65 * smoothstep( -.2, .25, sin( t * 4. + uT * 1.4 ) ), vB.w ); a = max( a, .13 * smoothstep( R, R * .2, r ) ); float n = smoothstep( .05 + aa, .05, d ) * ( 1. - smoothstep( w + aa, w, d ) ); c = mix( c, vec3( 1. ), .3 * smoothstep( w, 0., d ) ); a = max( a, n * .3 ); }
 else if ( art < 1.5 ) { float d = sd( p, vB.xy, .34 ), l = abs( d ), k = min( vB.x, vB.y ), e = smoothstep( k * .74, k * .58, min( vB.x - abs( p.x ), vB.y - abs( p.y ) ) + max( vB.x - abs( p.x ), vB.y - abs( p.y ) ) ); a = smoothstep( .012 + aa, .012, l ) * .55 + smoothstep( .028 + aa, .028, l ) * e * .95 + .2 * exp( - l * l * 90. ); a = max( a, .07 * step( d, 0. ) ); c = mix( c, vec3( 1. ), .3 * smoothstep( .03, 0., l ) ); }
 else if ( art < 2.5 ) { float d = sd( p, vB.xy - .03, .16 ), l = abs( d + .05 ); a = .34 * smoothstep( aa, - aa, d ) + .5 * smoothstep( .03 + aa, .03, l ); }
 else if ( art < 3.5 ) { float d = sd( p, vB.xy, min( vB.x, vB.y ) ); a = smoothstep( aa, - aa, d ) * .85 + .3 * exp( - max( 0., d ) * 14. ); }
 else if ( art < 4.5 ) { float k = vB.w, R = mix( vB.x, vB.x * .34, 1. - pow( 1. - k, 2. ) ), d = abs( r - R ), f = 1. - k * k; a = ( smoothstep( .035 + aa, .035, d ) + .35 * exp( - d * d * 120. ) ) * f; vec2 q = vec2( max( abs( p.x ), abs( p.y ) ), min( abs( p.x ), abs( p.y ) ) ) - vec2( R + .12 + .2 * ( 1. - k ), 0. ); float t = max( - q.x - .02, abs( q.y ) * 1.25 - .13 + ( .13 - q.x ) * 0. + max( 0., q.x ) * - .72 ); t = max( t, q.x - .2 ); a = max( a, smoothstep( aa, - aa, t ) * f ); a = max( a, smoothstep( .07 + aa, .07, r ) * f ); }
 else if ( art < 5.5 ) { a = exp( - r * r / ( vB.x * vB.x ) * 3. ) * .5; }
 else { a = smoothstep( vB.x, vB.x * mix( .85, .45, vB.w ), r ) * .7; }      // Schatten unter Fliegern, Zusatz = Weichheit
 if ( a < .004 ) discard; gl_FragColor = vec4( c, min( 1., a ) * vC.a ); }`;
export class Bars {
  constructor(scene, o = {}) {
    this.t = 0; this.o = o; this.uR = { value: new THREE.Vector2(1, 1) }; this.uD = { value: 1 }; this.uT = { value: 0 }; this.flags = []; const mat = (v, f, x) => new THREE.ShaderMaterial({ vertexShader: v, fragmentShader: f, uniforms: { uR: this.uR, uD: this.uD, uT: this.uT }, ...BLEND, ...x });
    this.b = new Quads(scene, { aA: 4, aB: 4, aC: 4 }, mat(BV, BF, { depthTest: false }), 32, 20); this.g = new Quads(scene, { aA: 4, aB: 4, aC: 4, aD: 2 }, mat(GV, GF, { side: THREE.DoubleSide }), 128, 8);
  }
  begin(dt, w, h, ratio, zoom) { this.t += dt; this.uT.value = this.t % 600; this.uR.value.set(w, h); this.uD.value = ratio; this.k = Math.min(1.12, Math.max(.62, Math.pow(34 / zoom, .42))) * (w < 700 ? .84 : 1); this.b.begin(); this.g.begin(); }
  _bar(x, y, z, f, w, h, up, c, lag, al) { const q = this.b, i = q.next(), a = q.a; COL.set(c); a[i] = x; a[i + 1] = y; a[i + 2] = z; a[i + 3] = Math.max(0, Math.min(1, f)); a[i + 4] = w; a[i + 5] = h; a[i + 6] = up; a[i + 7] = Math.max(f, lag); a[i + 8] = Math.pow(COL.r, .4545); a[i + 9] = Math.pow(COL.g, .4545); a[i + 10] = Math.pow(COL.b, .4545); a[i + 11] = al; }
  // Leben einer Figur (big = Geschütz, Schiff) über dem Kopf; Leben oder Baufortschritt (site) eines Gebäudes am Fuß der Vorderseite
  unit(x, y, z, f, lag = f, big = 0, al = 1) { this._bar(x, y, z, f, (big ? 34 : 20) * this.k, 2.6, 0, hue(f), lag, al * .9); }
  house(x, y, z, f, lag = f, w = 3, site = 0) { this._bar(x, y, z, f, (14 + w * 15) * this.k, 2.6, -5, site ? 0xe9b44c : hue(f), lag, .9); }
  _mark(x, y, z, rot, w, d, art, ex, c, al, sx = 0, sz = 0) { const q = this.g, i = q.next(), a = q.a; COL.set(c); a[i] = x; a[i + 1] = y + .05; a[i + 2] = z; a[i + 3] = rot; a[i + 4] = w; a[i + 5] = d; a[i + 6] = art; a[i + 7] = ex; a[i + 8] = Math.pow(COL.r, .4545); a[i + 9] = Math.pow(COL.g, .4545); a[i + 10] = Math.pow(COL.b, .4545); a[i + 11] = al; a[i + 12] = sx; a[i + 13] = sz; }
  ring(x, y, z, r, c, al = 1, dash = 0, sx = 0, sz = 0) { this._mark(x, y, z, 0, r, r, 0, dash, c, al, sx, sz); }
  frame(x, y, z, w, d, c, al = 1) { this._mark(x, y, z, 0, w / 2, d / 2, 1, 0, c, al); }
  tile(x, y, z, w, d, c) { this._mark(x, y - .02, z, 0, w / 2, d / 2, 2, 0, c, 1); }
  // Reichweite als Strichkreis, folgt dem Gelände: gy(x, z) = Höhe
  range(x, z, r, c, gy, al = .8) { const n = Math.max(24, Math.round(r * 4.2)), w = r * Math.PI / n * .52; for (let i = 0; i < n; i++) { const q = (i / n) * 6.2832 + this.t * .05, X = x + Math.cos(q) * r, Z = z + Math.sin(q) * r; this._mark(X, gy(X, Z) + .03, Z, -q - 1.5708, w, .035, 3, 0, c, al); } }
  flag(x, y, z, c) { this.flags.push({ x, y, z, c, t: 0 }); if (this.flags.length > 12) this.flags.shift(); }
  end(dt) { for (let i = this.flags.length - 1; i >= 0; i--) { const m = this.flags[i]; m.t += dt / .75; if (m.t >= 1) this.flags.splice(i, 1); else this._mark(m.x, m.y + .03, m.z, .785 * m.t, .95, .95, 4, m.t, m.c, 1); } this.b.end(); this.g.end(); }
  drop() { this.b.drop(); this.g.drop(); }
}
