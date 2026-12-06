// Effekte: Dampf/Druckluft am Lieferschacht, Staub, Abgas, Mündungsfeuer, Glut – als weiche, beleuchtete Partikel.
// Alles Durchscheinende (auch Sonnenstrahlen/Staub aus light.js) liegt in einer eigenen Szene fx.scene:
//   nicht im AO-/Schattendurchlauf (keine dunklen Rechtecke), weich an Geometrie ausgeblendet („soft particles“, Tiefe aus post.js).
// Schnittstelle (unverändert): smoke(p, amount) · exhaust(T) · flash(p) · update(dt) · tex (alte Puff-Textur für andere Module)
// Neu: emit(kind, p, opt) ('ember', 'spark', 'dust', 'puff', 'steam', 'drip', 'breath') · sparks(p, n) (Funkenregen + Blitz) · dustCloud(p, k)
//   · watchImpact(item) (Staubwolke beim Aufprall, z. B. Ware aus dem Schacht) · U (gemeinsame Shader-Uniforms) · GLSL (gemeinsame Shader-Funktionen) · setSoft(on)
//   Wetter/Nacht-Uniforms in U (light.js/weather.js setzen sie): uWet, uRain, uLampK, uLampN/uLampP/uLampC (Außenlampen), uRoof/uRoofY (überdachte Flächen), uSkyTop/uSkyHor
import * as THREE from 'three';

// ---------- Rauschtexturen (kachelbar, einmal beim Start) ----------
function hash(x, y, s) { let h = (x * 374761393 + y * 668265263 + s * 2246822519) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967295; }
function vnoise(x, y, per, s) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const P = n => ((n % per) + per) % per;
  const a = hash(P(xi), P(yi), s), b = hash(P(xi + 1), P(yi), s), c = hash(P(xi), P(yi + 1), s), d = hash(P(xi + 1), P(yi + 1), s);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}
// RGBA: R/G/B = fbm mit wachsender Grundfrequenz, A = feines Korn
export function noiseTex(size = 128, seed = 1, base = 4, con = 1.6) {
  const d = new Uint8Array(size * size * 4);
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    const o = (y * size + x) * 4;
    for (let ch = 0; ch < 4; ch++) {
      let f = 0, a = .5, fr = base * (ch === 3 ? 8 : 1 << ch), sum = 0;
      for (let k = 0; k < 4; k++) { f += vnoise(x / size * fr, y / size * fr, fr, seed * 7 + ch * 13 + k) * a; sum += a; a *= .5; fr *= 2; }
      d[o + ch] = Math.round(Math.min(1, Math.max(0, (f / sum - .5) * con + .5)) * 255);
    }
  }
  const t = new THREE.DataTexture(d, size, size, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t;
}
function puffTex() {
  const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d');
  const gr = g.createRadialGradient(32, 32, 2, 32, 32, 30); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.5, 'rgba(255,255,255,.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.userData.crisp = false; return t;
}

// ---------- gemeinsame Shader-Bausteine (auch light.js) ----------
export const GLSL = /* glsl */`
#include <packing>
uniform sampler2D tDepth; uniform vec2 uRes; uniform float uNear, uFar;
uniform sampler2D tShadow; uniform mat4 uShadowMat; uniform float uShadowOn; uniform vec2 uShadowSize;
uniform vec3 uSunDir, uSunCol, uAmb; uniform float uTime;
uniform sampler2D tNoise, tCloud; uniform vec4 uCloud;
// Sonne sichtbar? (Schattenkarte der Sonne, 4 Abtastungen)
float ccShadow(vec3 wp, float r) {
  if (uShadowOn < .5) return 1.;
  vec4 sc = uShadowMat * vec4(wp, 1.); sc.xyz /= sc.w;
  if (sc.x < 0. || sc.x > 1. || sc.y < 0. || sc.y > 1. || sc.z > 1.) return 1.;
  float z = sc.z - .0012; vec2 t = r / uShadowSize;
  return .25 * (step(z, unpackRGBAToDepth(texture2D(tShadow, sc.xy + vec2(-t.x, -t.y)))) + step(z, unpackRGBAToDepth(texture2D(tShadow, sc.xy + vec2(t.x, -t.y))))
    + step(z, unpackRGBAToDepth(texture2D(tShadow, sc.xy + vec2(-t.x, t.y)))) + step(z, unpackRGBAToDepth(texture2D(tShadow, sc.xy + vec2(t.x, t.y)))));
}
// günstiger: 2 Abtastungen (für große Flächen wie Lichtstrahlen)
float ccShadow2(vec3 wp, float r) {
  if (uShadowOn < .5) return 1.;
  vec4 sc = uShadowMat * vec4(wp, 1.); sc.xyz /= sc.w;
  if (sc.x < 0. || sc.x > 1. || sc.y < 0. || sc.y > 1. || sc.z > 1.) return 1.;
  float z = sc.z - .0012; vec2 t = r / uShadowSize;
  return .5 * (step(z, unpackRGBAToDepth(texture2D(tShadow, sc.xy + vec2(-t.x, t.y * .5)))) + step(z, unpackRGBAToDepth(texture2D(tShadow, sc.xy + vec2(t.x, -t.y * .5)))));
}
// billigste Variante: 1 Abtastung (Integration entlang eines Lichtstrahls, viele Schritte)
float ccShadow1(vec3 wp) {
  if (uShadowOn < .5) return 1.;
  vec4 sc = uShadowMat * vec4(wp, 1.); sc.xyz /= sc.w;
  if (sc.x < 0. || sc.x > 1. || sc.y < 0. || sc.y > 1. || sc.z > 1.) return 1.;
  return step(sc.z - .0012, unpackRGBAToDepth(texture2D(tShadow, sc.xy)));
}
// Wolkenschatten (gleiche Maske wie auf den Oberflächen)
float ccCloud(vec3 wp) {
  vec2 p = (wp.xz - uSunDir.xz / max(.08, uSunDir.y) * wp.y) * uCloud.w + uCloud.xy;
  float n = texture2D(tCloud, p).r * .7 + texture2D(tCloud, p * 2.3 + .37).g * .3;
  return 1. - uCloud.z * smoothstep(.38, .62, n);
}
`;
// Außenlampen + überdachte Flächen (Regen bleibt draußen, Lampen leuchten nur draußen künstlich)
export const GLSL_OUT = /* glsl */`
uniform float uWet, uRain, uLampK; uniform int uLampN; uniform vec4 uLampP[12]; uniform vec3 uLampC[12]; uniform vec4 uRoof[6]; uniform float uRoofY[6]; uniform vec3 uSkyTop, uSkyHor;
float ccIn(vec3 p) { for (int i = 0; i < 6; i++) { vec4 b = uRoof[i]; if (p.x > b.x && p.x < b.z && p.z > b.y && p.z < b.w && p.y < uRoofY[i]) return 1.; } return 0.; }
// Licht der Außenlampen an einem Punkt (ohne Normale, für Partikel/Regen)
vec3 ccLampAt(vec3 p) { vec3 c = vec3(0.); for (int i = 0; i < 12; i++) { if (i >= uLampN) break; vec3 L = uLampP[i].xyz - p; float d2 = dot(L, L), r2 = uLampP[i].w * uLampP[i].w; if (d2 > r2) continue;
  c += uLampC[i] / (1. + d2 * .12) * (1. - d2 / r2); } return c * uLampK; }
`;
// nur Fragment-Shader: Abstand der Szene hinter dem Pixel (positiv) → weiche Kante an Geometrie
export const GLSL_FS = GLSL + /* glsl */`
float ccSoft(float fragZ, float k) {
#ifdef SOFT
  float d = texture2D(tDepth, gl_FragCoord.xy / uRes).x;
  float sceneZ = (uNear * uFar) / ((uFar - uNear) * d - uFar);
  return clamp((-sceneZ - fragZ) / k, 0., 1.);
#else
  return 1.;
#endif
}
`;

const VS_P = /* glsl */`
attribute vec3 iPos; attribute vec4 iP; attribute vec3 iCol; attribute float iE; attribute vec3 iVel;
varying vec2 vUv; varying vec4 vP; varying vec3 vCol; varying float vZ; varying float vSun; varying float vE; varying vec3 vSunV;
${GLSL}
void main() {
  vUv = uv; vP = iP; vCol = iCol; vE = iE;
  vec4 mv = viewMatrix * vec4(iPos, 1.);
  float c = cos(iP.y), s = sin(iP.y);
  vec2 q = vec2(c * position.x - s * position.y, s * position.x + c * position.y) * iP.x;
  // schnelle leuchtende Teilchen (Funken) als Strich in Flugrichtung (Bewegungsunschärfe)
  vec3 vv = (viewMatrix * vec4(iVel, 0.)).xyz; float sp = length(vv.xy);
  if (iE > .5 && sp > 1.2) { vec2 dd = vv.xy / sp, pp = vec2(-dd.y, dd.x); q = pp * position.x * iP.x * .7 + dd * position.y * (iP.x + sp * .05); }
  mv.xy += q; vZ = -mv.z;
  vSun = iE > .5 ? 0. : ccShadow(iPos, 1.5) * ccCloud(iPos);
  vSunV = normalize((viewMatrix * vec4(uSunDir, 0.)).xyz);
  gl_Position = projectionMatrix * mv;
}`;
// Rauch: unregelmäßiger Rand aus Rauschtextur, Pseudo-Normale für Licht von der Sonnenseite, vormultipliziertes Alpha
const FS_SMOKE = /* glsl */`
varying vec2 vUv; varying vec4 vP; varying vec3 vCol; varying float vZ; varying float vSun; varying float vE; varying vec3 vSunV;
${GLSL_FS}
void main() {
  vec2 c = vUv * 2. - 1.; float r = length(c);
  vec2 nu = vUv * .55 + vec2(vP.w * 7.31, vP.w * 3.17);
  vec4 n = texture2D(tNoise, nu); vec4 n2 = texture2D(tNoise, nu * 2.1 + vec2(uTime * .02, 0.));
  float edge = r + (n.r - .5) * .8 + (n2.g - .5) * .4;
  float shape = 1. - smoothstep(.12, .95, edge);
  float dens = shape * sqrt(shape) * (.4 + .8 * n2.r) * vP.z;
  if (dens < .002) discard;
  vec3 N = normalize(vec3(c * .85 + (n.gb - .5) * .7, .75));
  float wrap = clamp(dot(N, vSunV) * .55 + .45, 0., 1.);
  float thick = 1. - .35 * shape;   // dichter Kern etwas dunkler (Selbstschatten)
  vec3 col = vCol * thick + uSunCol * vSun * wrap * .45;
  float a = dens * ccSoft(vZ, .45 + vP.x * .25) * smoothstep(.15, .9, vZ);
  gl_FragColor = vec4(col * a, a);
}`;
// Glut/Funken/Staubkörnchen: weicher Punkt, additiv
const FS_GLOW = /* glsl */`
varying vec2 vUv; varying vec4 vP; varying vec3 vCol; varying float vZ; varying float vSun; varying float vE; varying vec3 vSunV;
${GLSL_FS}
void main() {
  vec2 c = vUv * 2. - 1.; float r = dot(c, c);
  float a = exp(-r * 4.5) * vP.z;
  if (a < .003) discard;
  vec3 col = vE > .5 ? vCol : vCol + uSunCol * vSun * .9;
  a *= ccSoft(vZ, .08) * smoothstep(.08, .4, vZ);
  gl_FragColor = vec4(col * a, 0.);
}`;

// ---------- Partikel-Pool (eine InstancedMesh je Art, keine Objekte pro Bild) ----------
const F = 26;   // Felder je Partikel
// 0-2 pos · 3-5 vel · 6 age · 7 life · 8 s0 · 9 s1 · 10 rot · 11 rotV · 12 alpha · 13 drag · 14 buoy · 15 turb · 16-18 albedo · 19 seed · 20 emissiv · 21 grav
// 22-25 eigene Auflage (Höhe, Mitte x/z, Radius: z. B. Werkbankplatte, Funken springen darauf ab)
class Pool {
  constructor(max, mat, sorted) {
    this.max = max; this.n = 0; this.d = new Float32Array(max * F); this.sorted = sorted; this.order = new Uint16Array(max); this.depth = new Float32Array(max);
    const g = new THREE.InstancedBufferGeometry(); const pl = new THREE.PlaneGeometry(1, 1);
    g.index = pl.index; g.setAttribute('position', pl.getAttribute('position')); g.setAttribute('uv', pl.getAttribute('uv'));
    const A = (name, k) => { const a = new THREE.InstancedBufferAttribute(new Float32Array(max * k), k); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(name, a); return a; };
    this.aPos = A('iPos', 3); this.aP = A('iP', 4); this.aCol = A('iCol', 3); this.aE = A('iE', 1); this.aVel = A('iVel', 3);
    g.instanceCount = 0; this.geo = g;
    this.mesh = new THREE.Mesh(g, mat); this.mesh.frustumCulled = false;
  }
  add() { if (this.n >= this.max) return -1; const i = this.n++; this.d.fill(0, i * F, i * F + F); return i * F; }
}

export class FX {
  constructor(scene, app = null) {
    this.scene = scene; this.app = app; this.tex = puffTex(); this.t = 0;
    this.scene2 = new THREE.Scene(); this.scene2.matrixWorldAutoUpdate = true;   // eigene Szene für alles Durchscheinende
    this.soft = false;
    this.U = {
      tDepth: { value: null }, uRes: { value: new THREE.Vector2(1, 1) }, uNear: { value: .03 }, uFar: { value: 600 },
      tShadow: { value: null }, uShadowMat: { value: new THREE.Matrix4() }, uShadowOn: { value: 0 }, uShadowSize: { value: new THREE.Vector2(2048, 2048) },
      uSunDir: { value: new THREE.Vector3(.4, .6, .7).normalize() }, uSunCol: { value: new THREE.Vector3(.9, .75, .55) }, uAmb: { value: new THREE.Vector3(.2, .2, .22) },
      uTime: { value: 0 }, tNoise: { value: noiseTex(128, 3, 4) }, tCloud: { value: null }, uCloud: { value: new THREE.Vector4(0, 0, 0, .012) },
      // Wetter/Nacht (GLSL_OUT): Nässe, Regen, Außenlampen (bis 12, nächste zur Kamera), überdachte Flächen (bis 6), Himmelsfarben für Spiegelungen
      uWet: { value: 0 }, uRain: { value: 0 }, uLampK: { value: 0 }, uLampN: { value: 0 },
      uLampP: { value: Array.from({ length: 12 }, () => new THREE.Vector4(0, -100, 0, 1)) }, uLampC: { value: Array.from({ length: 12 }, () => new THREE.Vector3()) },
      uRoof: { value: Array.from({ length: 6 }, () => new THREE.Vector4(1e5, 1e5, -1e5, -1e5)) }, uRoofY: { value: new Float32Array(6) },
      uSkyTop: { value: new THREE.Vector3(.2, .35, .6) }, uSkyHor: { value: new THREE.Vector3(.5, .6, .7) },
    };
    this.U.tCloud.value = this.U.tNoise.value;
    this.mats = [];
    const mk = (fs, blend) => {
      const m = new THREE.ShaderMaterial({ uniforms: this.U, vertexShader: VS_P, fragmentShader: fs, transparent: true, depthWrite: false, depthTest: true,
        blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: blend === 'add' ? THREE.OneFactor : THREE.OneMinusSrcAlphaFactor });
      this.mats.push(m); return m;
    };
    this.smokeP = new Pool(520, mk(FS_SMOKE), true); this.glowP = new Pool(900, mk(FS_GLOW, 'add'), false);
    this.glowP.mesh.renderOrder = 2; this.smokeP.mesh.renderOrder = 3;
    this.scene2.add(this.smokeP.mesh, this.glowP.mesh);
    this.flashL = new THREE.PointLight('#ffb25a', 0, 7, 2); scene.add(this.flashL); this.flashT = 0;
    this.streams = [];   // zeitlich begrenzte Emitter (Staub aus dem Schacht, Bodenstaub)
    this._v = new THREE.Vector3(); this._lights = []; this._lt = 0;
    this.falls = []; this.trucks = new Map();   // Aufprall-Beobachtung (watchImpact), Anfahr-Erkennung je Lkw (exhaust)
  }
  // Tiefenvergleich im Shader an/aus (post.js: an, wenn eine Tiefentextur der Szene da ist)
  setSoft(on) {
    if (this.soft === on) return; this.soft = on;
    for (const m of this.mats) { if (on) m.defines.SOFT = ''; else delete m.defines.SOFT; m.depthTest = !on; m.needsUpdate = true; }
  }
  addMaterial(m) { this.mats.push(m); if (this.soft) { m.defines.SOFT = ''; m.depthTest = false; } return m; }
  // Material wieder abmelden und freigeben (Neuaufbau nach Grafikstufen-Wechsel, sonst häufen sich alte Materialien in mats)
  removeMaterial(m) { const i = this.mats.indexOf(m); if (i >= 0) this.mats.splice(i, 1); m?.dispose?.(); }

  // ---------- Erzeugen ----------
  // p: Ort, opt: {v:[x,y,z], s0, s1, life, a, drag, buoy, turb, col:[r,g,b], e (emissiv), g (Schwerkraft), rot}
  _spawn(pool, p, o) {
    const k = pool.add(); if (k < 0) return; const d = pool.d;
    d[k] = p.x; d[k + 1] = p.y; d[k + 2] = p.z; d[k + 3] = o.v[0]; d[k + 4] = o.v[1]; d[k + 5] = o.v[2];
    d[k + 7] = o.life; d[k + 8] = o.s0; d[k + 9] = o.s1; d[k + 10] = o.rot ?? Math.random() * 6.28; d[k + 11] = o.rv ?? (Math.random() - .5) * 1.2;
    d[k + 12] = o.a; d[k + 13] = o.drag ?? 1.5; d[k + 14] = o.buoy ?? 0; d[k + 15] = o.turb ?? 0;
    const c = o.col || [.8, .78, .74]; d[k + 16] = c[0]; d[k + 17] = c[1]; d[k + 18] = c[2]; d[k + 19] = Math.random(); d[k + 20] = o.e || 0; d[k + 21] = o.g || 0;
    if (o.floor) { d[k + 22] = o.floor[0]; d[k + 23] = o.floor[1]; d[k + 24] = o.floor[2]; d[k + 25] = o.floor[3]; }
  }
  puff(p, o) { this._spawn(this.smokeP, p, o); }
  glow(p, o) { this._spawn(this.glowP, p, o); }
  // Druckluft-/Dampfstoß aus der Schachtmündung (amount ≥ 1) bzw. Staubwolke (kleiner)
  smoke(p, amount = 1) {
    const R = Math.random, big = amount >= 1, P = this._v;
    if (big) {
      // 1) scharfer Strahl direkt an der Mündung
      for (let i = 0; i < 18; i++) {
        const a = R() * 6.28, r = R() * .32, sp = R() * 2.6; P.set(p.x + Math.cos(a) * r, p.y - .05 - R() * .2, p.z + Math.sin(a) * r);
        this.puff(P, { v: [Math.cos(a) * sp, -6 - R() * 5, Math.sin(a) * sp], s0: .14 + R() * .16, s1: .7 + R() * .6, life: .5 + R() * .45, a: .32, drag: 4, buoy: .4, turb: .8, col: [.9, .89, .87] });
      }
      // 2) Hauptwolke: quillt nach unten/außen, breitet sich am Boden aus, steigt langsam, löst sich auf
      const n = Math.round(34 * amount);
      for (let i = 0; i < n; i++) {
        const a = R() * 6.28, r = R(), sp = .5 + r * 2.4; P.set(p.x + Math.cos(a) * r * .45, p.y - R() * .6, p.z + Math.sin(a) * r * .45);
        this.puff(P, { v: [Math.cos(a) * sp, -3 - R() * 5, Math.sin(a) * sp], s0: .3 + R() * .4, s1: 1.8 + R() * 1.8, life: 4.5 + R() * 3.5, a: .22 + R() * .16,
          drag: 1.6 + R() * .8, buoy: .18 + R() * .2, turb: 1.1, col: [.84 + R() * .05, .82 + R() * .05, .79 + R() * .05] });
      }
      // 3) Staub rieselt mit der Ware herab, danach Bodenstaub
      this.streams.push({ kind: 'chute', p: p.clone(), t: 0, dur: 1.6 + amount * .8, acc: 0 }, { kind: 'floor', p: new THREE.Vector3(p.x, .05, p.z), t: -.55, dur: 1.2, acc: 0 });
      this.app?.audio?.play('steam');
    } else {
      const n = Math.max(4, Math.round(22 * amount));
      for (let i = 0; i < n; i++) {
        const a = R() * 6.28, r = R(), sp = .8 + r * 2; P.set(p.x + Math.cos(a) * r * .5, p.y + R() * .3, p.z + Math.sin(a) * r * .5);
        this.puff(P, { v: [Math.cos(a) * sp, .3 + R() * .8, Math.sin(a) * sp], s0: .3 + R() * .4, s1: 1.2 + R() * 1.4, life: 2 + R() * 2.2, a: .18 + R() * .14, drag: 2.2, buoy: .15, turb: .6, col: [.74, .68, .6] });
      }
    }
  }
  exhaust(T) {
    const R = Math.random, q = T.obj.quaternion, P = this._v.set(-1, .5, -1.2).applyQuaternion(q).add(T.obj.position);
    const back = new THREE.Vector3(-1, 0, 0).applyQuaternion(q);
    // Anfahren (erster Aufruf nach einer Pause): dicker Dieselstoß, schwarz-grau, quillt nach hinten und oben
    const last = this.trucks.get(T) ?? -1e9; this.trucks.set(T, this.t);
    if (this.t - last > 3) for (let i = 0; i < 16; i++) this.puff(P, { v: [back.x * (1.2 + R() * 1.6) + (R() - .5) * .8, .6 + R() * 1.1, back.z * (1.2 + R() * 1.6) + (R() - .5) * .8],
      s0: .18 + R() * .14, s1: 1.4 + R() * 1.4, life: 2.4 + R() * 2.2, a: .34 + R() * .16, drag: 1.4, buoy: .4, turb: .9, col: [.2 + R() * .05, .2 + R() * .05, .21 + R() * .05] });
    for (let i = 0; i < 2; i++) this.puff(P, { v: [back.x * (.6 + R()) + (R() - .5) * .4, .5 + R() * .5, back.z * (.6 + R()) + (R() - .5) * .4], s0: .16 + R() * .1, s1: 1.1 + R() * 1, life: 1.8 + R() * 1.4, a: .26 + R() * .12, drag: 1.2, buoy: .35, turb: .7, col: [.46, .45, .44] });
  }
  flash(p) {
    const R = Math.random;
    this.flashL.position.copy(p); this.flashL.intensity = 40; this.flashT = .06;
    this.glow(p, { v: [0, 0, 0], s0: .32, s1: .5, life: .07, a: 1, e: 1, col: [9, 5.2, 2], drag: 0 });
    for (let i = 0; i < 6; i++) this.glow(p, { v: [(R() - .5) * 6, (R() - .2) * 4, (R() - .5) * 6], s0: .03, s1: .01, life: .12 + R() * .15, a: 1, e: 1, col: [6, 3.2, 1.1], drag: 1, g: 6 });
    for (let i = 0; i < 3; i++) this.puff(p, { v: [(R() - .5) * .6, .3 + R() * .4, (R() - .5) * .6], s0: .07, s1: .45 + R() * .3, life: .9 + R() * .6, a: .22, drag: 2, buoy: .3, turb: .4, col: [.72, .71, .7] });
  }
  // allgemeine kleine Emitter (Feuerkorb, Funken, Staubwölkchen)
  emit(kind, p, o = {}) {
    const R = Math.random;
    if (kind === 'ember') this.glow(p, { v: [(R() - .5) * .3, .8 + R() * 1.2, (R() - .5) * .3], s0: .035 + R() * .03, s1: .01, life: 1.2 + R() * 1.6, a: 1, e: 1, col: [4.5, 1.7, .4], drag: .6, buoy: .4, turb: 1.4 });
    else if (kind === 'spark') this.glow(p, { v: [(R() - .5) * 3, R() * 2.5, (R() - .5) * 3], s0: .025, s1: .008, life: .3 + R() * .4, a: 1, e: 1, col: [6, 3.4, 1.2], drag: .8, g: 9 });
    else if (kind === 'dust') this.glow(p, { v: [(R() - .5) * .2, -.1 - R() * .2, (R() - .5) * .2], s0: .012 + R() * .012, s1: .012, life: 3 + R() * 3, a: .5, col: [.12, .1, .08], drag: .6, turb: .6 });
    else if (kind === 'puff') this.puff(p, { v: o.v || [(R() - .5) * .3, .4 + R() * .4, (R() - .5) * .3], s0: o.s0 ?? .2, s1: o.s1 ?? 1.2, life: o.life ?? 2.5, a: o.a ?? .16, drag: 1.2, buoy: o.buoy ?? .3, turb: .8, col: o.col || [.35, .33, .31] });
    // Dampf: hell, steigt, zerfasert schnell (Reaktor, Wasserkocher)
    else if (kind === 'steam') this.puff(p, { v: o.v || [(R() - .5) * .25, .5 + R() * .5, (R() - .5) * .25], s0: o.s0 ?? .06 + R() * .05, s1: o.s1 ?? .5 + R() * .4, life: o.life ?? 1.4 + R() * .9, a: o.a ?? .14, drag: 1.6, buoy: .55, turb: 1.3, col: o.col || [.86, .88, .9] });
    // Regentropfen von einer Kante (Tor, Dachrinne): fällt, kurz sichtbar
    else if (kind === 'drip') this.glow(p, { v: [(R() - .5) * .1, -.3 - R() * .6, (R() - .5) * .1], s0: .012 + R() * .008, s1: .01, life: .7 + R() * .3, a: .55, col: o.col || [.3, .33, .36], drag: .1, g: 9.8 });
    // Atemwölkchen (kalte Nacht): klein, zart, schnell verflogen
    else if (kind === 'breath') this.puff(p, { v: o.v || [0, .05, 0], s0: .04, s1: .32 + R() * .12, life: 1.1 + R() * .4, a: .07, drag: 2.6, buoy: .12, turb: .5, col: [.8, .82, .86] });
  }
  // Funkenregen (Werkbank: Mod anbringen, Bausatz fertig): helle Striche, prallen ab, kurzer Lichtblitz
  sparks(p, n = 14, o = {}) {
    const R = Math.random, up = o.up ?? 1.6, d0 = o.dir ? Math.atan2(o.dir.z, o.dir.x) : null;   // dir: Funken fliegen bevorzugt dorthin (weg von der Wand)
    const floor = o.floor ? [o.floor.y, o.floor.x, o.floor.z, o.floor.r ?? .9] : null;   // floor: {x, y, z, r} Auflage (Werkbankplatte)
    for (let i = 0; i < n; i++) {
      const a = d0 == null ? R() * 6.28 : d0 + (R() - .5) * 2.4, sp = 1.2 + R() * 2.6;
      this.glow(p, { v: [Math.cos(a) * sp, R() * up + .3, Math.sin(a) * sp], s0: .03 + R() * .02, s1: .012, life: .45 + R() * .6, a: 1, e: 1, col: R() < .3 ? [14, 10, 5] : [12, 5.2, 1.4], drag: .5, g: 9.8, floor });
    }
    this.glow(p, { v: [0, 0, 0], s0: .16, s1: .05, life: .09, a: 1, e: 1, col: [7, 4.5, 2], drag: 0 });   // Lichtpunkt am Werkstück
    for (let i = 0; i < 2; i++) this.puff(p, { v: [(R() - .5) * .2, .25 + R() * .2, (R() - .5) * .2], s0: .03, s1: .22 + R() * .1, life: .9 + R() * .5, a: .1, drag: 2, buoy: .35, turb: .5, col: [.55, .54, .52] });
    this.flashL.position.copy(p); this.flashL.intensity = Math.max(this.flashL.intensity, o.flash ?? 5); this.flashT = Math.max(this.flashT, .05);
  }
  // Staubwolke am Boden (Aufprall): ringförmig nach außen, flach, k = Stärke 0..1
  dustCloud(p, k = 1) {
    const R = Math.random, n = this.smokeP.n > 360 ? 3 : Math.round(5 + 10 * k), P = this._v;   // deutlicher (Leons Wunsch: Staubwolke am Schacht sichtbar)
    for (let i = 0; i < n; i++) {
      const a = R() * 6.28, sp = (.5 + R() * 1.2) * (.5 + k); P.set(p.x + Math.cos(a) * .12, Math.max(.06, p.y - .05) + R() * .06, p.z + Math.sin(a) * .12);
      this.puff(P, { v: [Math.cos(a) * sp, .15 + R() * .35 * k, Math.sin(a) * sp], s0: .08 + R() * .08, s1: (.6 + R() * .7) * (.7 + k * .7), life: 1.6 + R() * 1.6, a: (.17 + R() * .1) * (.6 + k * .5), drag: 2.8, buoy: .1, turb: .6, col: [.72, .66, .58] });
    }
    for (let i = 0; i < Math.round(8 * k); i++) this.glow(p, { v: [(R() - .5) * 1.6, .4 + R() * 1.2, (R() - .5) * 1.6], s0: .01 + R() * .01, s1: .008, life: 1.4 + R() * 1.5, a: .7, col: [.14, .12, .1], drag: 1.2, turb: .8, g: 1.2 });
  }
  // Gegenstand beobachten: beim ersten harten Aufprall (Fallgeschwindigkeit bricht ab) eine Staubwolke
  watchImpact(it, k = 1) { if (it && this.falls.length < 40) this.falls.push({ it, vy: 0, t: 0, k }); }
  _falls(dt) {
    for (let i = this.falls.length - 1; i >= 0; i--) {
      const f = this.falls[i], b = f.it.body; f.t += dt;
      if (!b || f.t > 5) { this.falls.splice(i, 1); continue; }
      const v = b.linvel();
      if (f.vy < -2.2 && v.y > f.vy * .35) {   // abrupt gebremst = Aufprall
        const p = b.translation(); this.dustCloud(this._v.set(p.x, p.y, p.z), Math.min(1, -f.vy / 7) * f.k); this.falls.splice(i, 1); continue;
      }
      f.vy = v.y;
    }
  }
  _streams(dt) {
    const R = Math.random, P = this._v;
    for (const s of this.streams) {
      s.t += dt; if (s.t < 0 || s.t > s.dur) continue;
      const k = 1 - s.t / s.dur;
      if (s.kind === 'chute') {
        s.acc += dt * 90 * k;
        while (s.acc > 1) { s.acc--; const a = R() * 6.28, r = R() * .45; P.set(s.p.x + Math.cos(a) * r, s.p.y - .1 - R() * .3, s.p.z + Math.sin(a) * r);
          this.glow(P, { v: [Math.cos(a) * R() * .5, -1.2 - R() * 2.6, Math.sin(a) * R() * .5], s0: .01 + R() * .016, s1: .008, life: 1.5 + R() * 1.8, a: .8, col: [.16, .14, .12], drag: 1.1, turb: 1.1, g: .9 }); }
        if (R() < dt * 14 * k) { P.set(s.p.x + (R() - .5) * .5, s.p.y - .3 - R() * 1.2, s.p.z + (R() - .5) * .5);
          this.puff(P, { v: [(R() - .5) * .5, -1 - R() * 1.5, (R() - .5) * .5], s0: .25, s1: .9 + R() * .6, life: 1.6 + R(), a: .1, drag: 1.5, buoy: .1, turb: .9, col: [.72, .67, .6] }); }
      } else if (s.kind === 'floor') {
        s.acc += dt * 22 * k;
        while (s.acc > 1) { s.acc--; const a = R() * 6.28, r = .3 + R() * .7; P.set(s.p.x + Math.cos(a) * r, .12 + R() * .15, s.p.z + Math.sin(a) * r);
          this.puff(P, { v: [Math.cos(a) * (1 + R() * 1.6), .1 + R() * .3, Math.sin(a) * (1 + R() * 1.6)], s0: .3 + R() * .2, s1: 1.3 + R() * 1.2, life: 2.2 + R() * 1.8, a: .12 + R() * .08, drag: 2, buoy: .08, turb: .6, col: [.7, .64, .56] }); }
      }
    }
    if (this.streams.length && this.streams.every(s => s.t > s.dur)) this.streams.length = 0;
  }

  // ---------- pro Bild ----------
  // Licht am Partikel: Umgebung + nahe Hallenleuchten (CPU, wenige Lichter)
  _lightAt(x, y, z, out) {
    const A = this.U.uAmb.value; out[0] = A.x; out[1] = A.y; out[2] = A.z;
    for (const L of this._lights) {
      const dx = L.p.x - x, dy = L.p.y - y, dz = L.p.z - z, d2 = dx * dx + dy * dy + dz * dz; if (d2 > L.r2) continue;
      const f = L.i / Math.max(1, Math.pow(d2, L.dec * .5)) * (1 - d2 / L.r2);
      out[0] += L.c.r * f; out[1] += L.c.g * f; out[2] += L.c.b * f;
    }
  }
  _gatherLights() {
    this._lights.length = 0;
    this.scene.traverseVisible(o => { if ((o.isPointLight || o.isSpotLight) && o.intensity > 0 && o !== this.flashL) {
      const p = o.getWorldPosition(new THREE.Vector3()), r = o.distance || 20; this._lights.push({ p, c: o.color, i: o.intensity / Math.PI * .5, dec: o.decay || 2, r2: r * r });
    } });
  }
  _step(pool, dt, cam) {
    const d = pool.d, t = this.t; let n = pool.n;
    for (let i = 0; i < n; i++) {
      const k = i * F; d[k + 6] += dt;
      if (d[k + 6] >= d[k + 7]) { n--; if (i !== n) d.copyWithin(k, n * F, n * F + F); i--; continue; }
      const dr = Math.exp(-d[k + 13] * dt), tb = d[k + 15];
      d[k + 3] *= dr; d[k + 4] *= dr; d[k + 5] *= dr;
      d[k + 4] += (d[k + 14] - d[k + 21]) * dt;
      if (tb) { const x = d[k], y = d[k + 1], z = d[k + 2], s = d[k + 19] * 6.28;
        d[k + 3] += Math.sin(y * 1.7 + t * 1.3 + s) * tb * dt; d[k + 5] += Math.cos(x * 1.9 - t * 1.1 + s) * tb * dt; d[k + 4] += Math.sin((x + z) * 1.3 + t * .9 + s) * tb * .4 * dt; }
      d[k] += d[k + 3] * dt; d[k + 1] += d[k + 4] * dt; d[k + 2] += d[k + 5] * dt;
      // Boden: Abwärtsbewegung in seitliches Ausbreiten umlenken
      let lift = pool === this.smokeP ? d[k + 8] * .3 : .005;
      if (d[k + 25] > 0 && Math.hypot(d[k] - d[k + 23], d[k + 2] - d[k + 24]) < d[k + 25] && d[k + 1] > d[k + 22] - .08) lift = Math.max(lift, d[k + 22]);
      if (d[k + 1] < lift) { d[k + 1] = lift; if (d[k + 4] < 0) { const v = -d[k + 4] * .55, h = Math.hypot(d[k + 3], d[k + 5]) || 1e-3;
        d[k + 3] += d[k + 3] / h * v; d[k + 5] += d[k + 5] / h * v; d[k + 4] = pool === this.smokeP ? 0 : -d[k + 4] * (d[k + 20] > .5 ? .35 : .2); if (pool !== this.smokeP) { const f = d[k + 20] > .5 ? .55 : .3; d[k + 3] *= f; d[k + 5] *= f; } } }
      d[k + 10] += d[k + 11] * dt; d[k + 11] *= Math.exp(-.4 * dt);
    }
    pool.n = n;
    // in Puffer schreiben (Rauch von hinten nach vorn sortiert)
    const ord = pool.order, dep = pool.depth, e = cam.matrixWorldInverse.elements;
    for (let i = 0; i < n; i++) { ord[i] = i; const k = i * F; dep[i] = e[2] * d[k] + e[6] * d[k + 1] + e[10] * d[k + 2] + e[14]; }
    const sub = ord.subarray(0, n); if (pool.sorted && n > 1) sub.sort((a, b) => dep[a] - dep[b]);
    const P = pool.aPos.array, Q = pool.aP.array, C = pool.aCol.array, E = pool.aE.array, V = pool.aVel.array, L = [0, 0, 0];
    for (let j = 0; j < n; j++) {
      const i = sub[j], k = i * F, age = d[k + 6], life = d[k + 7], u = age / life;
      P[j * 3] = d[k]; P[j * 3 + 1] = d[k + 1]; P[j * 3 + 2] = d[k + 2];
      const g = 1 - (1 - u) * (1 - u);
      Q[j * 4] = d[k + 8] + (d[k + 9] - d[k + 8]) * g; Q[j * 4 + 1] = d[k + 10];
      Q[j * 4 + 2] = d[k + 12] * Math.min(1, age * 7) * (u < .3 ? 1 : Math.pow((1 - u) / .7, 1.6));   // erst dicht, dann langsam auflösen
      Q[j * 4 + 3] = d[k + 19];
      V[j * 3] = d[k + 3]; V[j * 3 + 1] = d[k + 4]; V[j * 3 + 2] = d[k + 5];
      const em = d[k + 20] > .5;
      if (em) { C[j * 3] = d[k + 16]; C[j * 3 + 1] = d[k + 17]; C[j * 3 + 2] = d[k + 18]; }
      else { this._lightAt(d[k], d[k + 1], d[k + 2], L); C[j * 3] = d[k + 16] * L[0]; C[j * 3 + 1] = d[k + 17] * L[1]; C[j * 3 + 2] = d[k + 18] * L[2]; }
      E[j] = em ? 1 : 0;
    }
    for (const a of [pool.aPos, pool.aP, pool.aCol, pool.aE, pool.aVel]) { a.clearUpdateRanges(); a.addUpdateRange(0, n * a.itemSize); a.needsUpdate = true; }
    pool.geo.instanceCount = n; pool.mesh.visible = n > 0;
  }
  update(dt) {
    this.t += dt; this.U.uTime.value = this.t;
    if ((this._lt -= dt) <= 0) { this._lt = 1; this._gatherLights(); }
    const cam = this.app?.camera; if (cam) cam.updateMatrixWorld();
    this._streams(dt); this._falls(dt);
    if (cam) { this._step(this.smokeP, dt, cam); this._step(this.glowP, dt, cam); }
    this.flashT -= dt; if (this.flashT <= 0) this.flashL.intensity = 0;
  }
  get count() { return this.smokeP.n + this.glowP.n; }
}
