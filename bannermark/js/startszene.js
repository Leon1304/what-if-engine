// Die Szene hinter dem Hauptmenü: Abend in einem Dorf von Aldermark. Dorf, Truppen und Landschaft sind echte Spielmodelle aus assets/demo.bin (tools/demo.mjs), neue Modelle erscheinen also von selbst.
// Hier stehen nur Kamera (Lage aus introcam.js), Abendlicht, Himmel hinter den Bergen, Feldzeichen und Feuerkörbe. an() hängt sich in eine laufende Ansicht (view.js) ein, weg() gibt alles zurück.
import * as THREE from 'three';
import { ruhe, ort } from './introcam.js'; import { UP, HAZE, HAZEC, SUN, SUND, AMB, NIGHT, GLOWM, TIME, LIB, DARK } from './assets.js'; import { J } from './figs.js'; import { COLORS } from './data.js';
// Abendlicht: Sonne tief von links vorn, lange Schatten nach rechts hinten, Fenster und Laternen brennen schon
const SONNE = new THREE.Color(0xffad62), HIMMEL = new THREE.Color(0x9db4f4), BODEN = new THREE.Color(0x8d6f58), DUNST = new THREE.Color(0xf0b184), AZ = -64 * Math.PI / 180, EL = 22 * Math.PI / 180, NACHT = .34;
// Feldzeichen [x, z, Höhe, Drehung] und Feuerkörbe [x, z]
const ZEICHEN = [], FEUER = [];
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), E = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0);
export class Startszene {
  n = 0;
  constructor(v, W) {
    this.v = v; this.e = 0; this.q = null; const L = v.light, N = W.N * 1.5; this.zeug = W.cfg.buehne || {}; v._cam = () => this._cam(); this.asp = () => v.cam.aspect;
    const sky = L._sky.bind(L), up = L.update.bind(L), sh = L._shadow.bind(L); const la = L._lamps.bind(L); L.fix(.77); L._lamps = (...a) => { L.night = NACHT; la(...a); L.night = .15; };      // über .16 trügen die Truppen Fackeln (pose.js)
    L._dir = () => SUND.value.set(Math.sin(AZ) * Math.cos(EL), Math.sin(EL), Math.cos(AZ) * Math.cos(EL));
    L._sky = () => { sky(); NIGHT.value = NACHT; L.night = .15; L.sun.color.copy(SONNE); L.sun.intensity = 5.2; L.hemi.color.copy(HIMMEL); L.hemi.groundColor.copy(BODEN); L.hemi.intensity = 1.12; L.r.toneMappingExposure = 1.2; SUN.value.copy(SONNE).multiplyScalar(5.2 / 3); AMB.value.copy(HIMMEL).multiplyScalar(1.12 * .62); HAZEC.value.copy(DUNST).multiplyScalar(.8); HAZE.value.y = .46; DARK.value.copy(DUNST).multiplyScalar(.42); GLOWM.value.w = .45 + NACHT * 2; };
    L._shadow = (x, z, s, zo, dt) => { const p = this.q; if (!p || p.d > 60) return sh(x, z, v.span, Math.min(120, p ? p.d / 1.35 : zo), dt); sh(this.mx, this.mz, 54, 30, dt); }; L.update = (dt, o) => { up(dt, o); HAZE.value.x = Math.max(34, (this.q?.d || 30) * 1.25); };
    L._sky(); L._dir(); this._himmel(N); this._fahnen(W);
  }
  // Lage aus introcam.js
  lage(q) { this.q = q; }
  _cam() {
    const v = this.v, q = this.q ||= ruhe(0, v.cam.aspect), c = v.cam, g = v.ter ? v.ter.top(q.x, q.z) : 0, [x, y, z] = ort(q); v.gy = g; c.position.set(x, y + g, z); c.lookAt(q.x, q.y + g, q.z); c.updateMatrixWorld(); c.matrixWorldInverse.copy(c.matrixWorld).invert(); UP.value.set(0, 1, 0).transformDirection(c.matrixWorldInverse);
    // view.js blendet nach tx, tz, zoom und span aus: bei flachem Blick reicht das Bild weiter nach hinten, deshalb liegt die Mitte hinter dem Blickpunkt. Nicht unter 25: sonst lädt view.js die Nahmodelle (4 MB je Volk), die man hier nicht vom Fernmodell unterscheiden kann
    const flach = Math.min(1, Math.max(0, (.75 - q.p) / .4)), w = c.aspect; v.zoom = q.d < 45 ? 26 : q.d / 1.35; v.tx = this.mx = q.x; v.tz = q.z - 9 * flach; this.mz = q.z - 4 * flach; v.span = Math.max(v.zoom * .75 * Math.max(1, w), 46 * flach);
  }
  // Abendhimmel: eine Wand hinter den Bergen am Kartenrand, mit Glut, Wolken und zwei blassen Bergketten
  _himmel(N) {
    const m = new THREE.ShaderMaterial({ depthWrite: false, toneMapped: false, fog: false, uniforms: { uT: TIME }, vertexShader: 'varying vec2 u; void main() { u = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1. ); }', fragmentShader: `varying vec2 u; uniform float uT; float h( vec2 p ) { return fract( sin( dot( p, vec2( 127.1, 311.7 ) ) ) * 43758.5453 ); } float n( vec2 p ) { vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3. - 2. * f ); return mix( mix( h( i ), h( i + vec2( 1., 0. ) ), f.x ), mix( h( i + vec2( 0., 1. ) ), h( i + 1. ), f.x ), f.y ); } float f( vec2 p ) { return n( p ) * .5 + n( p * 2.1 + 3. ) * .27 + n( p * 4.3 + 8. ) * .15 + n( p * 8.7 ) * .08; }
      void main() { float y = u.y, x = u.x * 7.; vec3 c = mix( vec3( 1., .72, .42 ), vec3( .93, .52, .42 ), smoothstep( .12, .4, y ) ); c = mix( c, vec3( .5, .42, .62 ), smoothstep( .32, .68, y ) ); c = mix( c, vec3( .24, .28, .5 ), smoothstep( .6, 1., y ) ); float s = length( vec2( ( u.x - .36 ) * 3.2, y - .2 ) ); c += vec3( .5, .3, .1 ) * exp( - s * s * 9. );
        float w = f( vec2( x * 1.1 + uT * .006, y * 7. ) ); w = smoothstep( .5, .78, w ) * smoothstep( .1, .35, y ); c = mix( c, mix( vec3( 1., .74, .5 ), vec3( .74, .5, .58 ), smoothstep( .2, .8, y ) ), w * .75 );
        float a = .17 + .17 * f( vec2( x * 1.3 + 4., 1. ) ) + .03 * n( vec2( x * 9., 2. ) ), b = .1 + .16 * f( vec2( x * 1.9 + 9., 5. ) ) + .025 * n( vec2( x * 14., 7. ) ); c = mix( c, vec3( .72, .48, .5 ), smoothstep( .004, - .004, y - a ) * .8 ); c = mix( c, vec3( .5, .38, .46 ), smoothstep( .004, - .004, y - b ) * .85 ); gl_FragColor = vec4( c, 1. ); }` });
    const q = this.sky = new THREE.Mesh(new THREE.PlaneGeometry(360, 62), m); q.position.set(N / 2, 27, -26); q.renderOrder = -5; q.frustumCulled = false; this.v.scene.add(q);
  }
  // Feldzeichen: lange Banner in Spielerfarbe mit goldenem Stern, Stange mit runder Spitze; Stoff weht im Schattierer
  _fahnen(W) {
    const L = this.zeug.fahnen || ZEICHEN; this.feuer = this.zeug.feuer || FEUER; this.G = new THREE.Group(); this.v.scene.add(this.G); if (!L.length) return; const c = document.createElement('canvas'); c.width = 128; c.height = 256; const g = c.getContext('2d'); g.fillStyle = COLORS[W.P[0].color]; g.fillRect(0, 0, 128, 256); const k = g.createLinearGradient(0, 0, 0, 256); k.addColorStop(0, 'rgba(255,255,255,.1)'); k.addColorStop(1, 'rgba(0,0,30,.35)'); g.fillStyle = k; g.fillRect(0, 0, 128, 256);
    g.strokeStyle = '#f2bd45'; g.lineWidth = 9; g.strokeRect(9, -20, 110, 330); g.fillStyle = '#f2bd45'; g.beginPath(); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 15 : i % 4 ? 30 : 42; g.lineTo(64 + Math.cos(a) * r, 92 + Math.sin(a) * r); } g.fill(); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
    const tuch = new THREE.PlaneGeometry(.78, 1.7, 8, 16).translate(0, -.85, 0), p = tuch.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), x = p.getX(i); if (y < -1.35) p.setY(i, -1.35 + (y + 1.35) * (Math.abs(x) / .39 * .95 + .05)); } const licht = (f, v = '') => new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { uT: TIME, uSun: SUN, uSunD: SUND, uAmb: AMB, tB: { value: t } }, vertexShader: `varying vec2 u; varying vec3 n; uniform float uT; void main() { u = uv; vec3 p = position, m = normal; ${v} vec4 w = modelMatrix * instanceMatrix * vec4( p, 1. ); n = mat3( instanceMatrix ) * m; gl_Position = projectionMatrix * viewMatrix * w; }`, fragmentShader: `varying vec2 u; varying vec3 n; uniform sampler2D tB; uniform vec3 uSun, uSunD, uAmb; void main() { vec3 m = normalize( n ); if ( ! gl_FrontFacing ) m = - m; float d = dot( m, normalize( uSunD ) ), sh = 0.; vec3 c; ${f} gl_FragColor = vec4( c * ( uAmb * ( .5 + .2 * m.y ) + uSun * max( 0., d * .4 + .06 ) ) + sh * uSun, 1. );
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` });
    const mt = licht('c = texture2D( tB, u ).rgb;', 'float ph = instanceMatrix[3].x * 1.7, k = 2.795 - p.y; float a = uT * 2.1 + ph + k * 2.6 + p.x * 2.; p.z += sin( a ) * .075 * k + sin( uT * 1.1 + ph ) * .08 * k; p.x += sin( uT * 1.3 + ph + k * 1.4 ) * .035 * k; m = normalize( vec3( - cos( a ) * .15 * k, cos( a ) * .2 * k, 1. ) );'), ho = licht('c = vec3( .15, .055, .018 );'), go = licht('c = vec3( .95, .5, .07 ); sh = pow( max( 0., d ), 12. ) * .5;'); const teil = (geo, mat) => { const q = new THREE.InstancedMesh(geo, mat, L.length); q.frustumCulled = false; this.G.add(q); return q; };
    const T = [teil(new THREE.CylinderGeometry(.035, .045, 3, 8).translate(0, 1.5, 0), ho), teil(new THREE.CylinderGeometry(.028, .028, .96, 8).rotateZ(Math.PI / 2).translate(0, 2.72, .05), ho), teil(new THREE.SphereGeometry(.085, 12, 10).scale(1, 1.5, 1).translate(0, 3.1, 0), go), teil(tuch.translate(0, 2.72, .075), mt)]; for (const [i, [x, z, s, a]] of L.entries()) { M.compose(V.set(x, this.v.ter.top(x, z) - .05, z), Q.setFromAxisAngle(Y, a), E.set(s, s, s)); for (const q of T) q.setMatrixAt(i, M); }
  }
  // je Bild aus view.overlay: Feuerkörbe brennen
  // Gras und Blumen weit hinten im Dunst oder hinter der Kamera weglassen: unsichtbar, kostet aber eine bis zwei Millisekunden je Bild
  _gras() {
    const { x, z } = this.q, m = new THREE.Matrix4(); this.v.scene.traverse(o => { if (!o.isInstancedMesh || o.count < 150 || o.castShadow || !o.geometry.attributes.uv) return; let n = 0; const c = o.instanceColor, k = c?.itemSize;
      for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, m); const e = m.elements; if (e[14] > z + 30 || e[14] < z - 34 || Math.abs(e[12] - x) > 52) continue; o.setMatrixAt(n, m); for (let j = 0; j < k; j++) c.array[n * k + j] = c.array[i * k + j]; n++; } o.count = n; o.instanceMatrix.needsUpdate = true; if (c) c.needsUpdate = true; });
  }
  frame() { const v = this.v; if (this.q && ++this.n === 40) this._gras(); for (const [x, z] of this.feuer) { const y = v.ter.top(x, z); J.fill(0); M.compose(V.set(x, y, z), Q.identity(), E.set(.9, .9, .9)); if (LIB.d_brazier) v.put('d_brazier', M); v.light.flame(x, y + .62, z, .42); v.light.put(x, y + .9, z, 5.5, .8); } }
  weg() { const v = this.v; delete v._cam; for (const o of [this.sky, this.G]) { o.removeFromParent(); o.traverse(q => { q.geometry?.dispose(); q.material?.uniforms?.tB?.value.dispose(); q.material?.dispose(); }); } }
}
