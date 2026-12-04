// Licht & Atmosphäre: Sonnenstand nach Spieluhr (Morgen → Tag → Abend → Nacht, Mond), Himmel mit Sonnenscheibe, ziehenden Wolken,
// Sternen und Stadtschein, Wolkenschatten auf dem Sonnenlicht, schummrige Hallenbeleuchtung (warme Lichtpfützen, dunkle Ecken),
// volumetrische Sonnenstrahlen durch Fenster/Oberlichter/offene Tore von Halle 1 und Halle 2 (Strahl wird im Shader durchlaufen:
// weiche Kanten, Schatten von Bindern/Regalen im Strahl, treibender Staub), glitzernde Staubkörnchen, Raumdunst in Halle/Labor
// (Lampen leuchten im Dunst, im Labor violettes Grow-Licht), Lichtkegel unter Strahlern und nachts unter den Hoflampen.
// Nachts/bei Regen: Laternen, Hoflampen, Neon an; Außenflächen nass (dunkler, glänzend, Pfützen mit Himmel- und Lampenspiegelung).
// Strahlen und Staub prüfen die Schattenkarte der Sonne → Rolltor zu, Lkw davor, Wolke drüber = kein Strahl.
// Modul (app.use): init · frame(dt) (läuft auch im Menü) · applySettings() · setTime(x 0..1 = 6..20 Uhr) · setHour(h 0..24) · tod · hour · night · lampK
import * as THREE from 'three';
import * as A from './assets.js';
import { GLSL, GLSL_FS, GLSL_OUT, noiseTex } from './fx.js';

const D2R = Math.PI / 180;
const HALL = { x0: -16.05, x1: 16.05, z0: -11.05, z1: 11.05 };   // Innenraum Halle 1 (Strahlen enden an Boden/Wänden)
const HALL2 = { x0: -36.55, x1: -16.45, z0: -11.3, z1: 11.3 };   // Halle 2 (Anbau, hall2.glb)
// überdachte Flächen (x0, z0, x1, z1, Dachhöhe): dort kein Regen, keine Nässe, keine künstlichen Außenlampen
const ROOFS = [[-16.1, -11.1, 16.1, 11.1, 9.6], [-36.95, -11.65, -16.1, 11.65, 7.7], [-48.65, -4.65, -36.7, 4.65, 3.5], [32.7, 16.35, 37.2, 20.05, 2.95]];
// Dunst-Räume (min, max, Dichte je m, Farbe): Halle 1, Halle 2, Labor
// Dichte je Meter (Leon 05.12.2026 „was weiter weg ist, soll scharf sein“): .011 → .0045 – vorher lag über der gegenüberliegenden Hallenwand (30 m)
// ein Drittel Grauschleier; der Lampenschein im Dunst (scat) bleibt unverändert
const HAZE = [[[-16.05, 0, -11.05], [16.05, 7.6, 11.05], .0045], [[-36.55, 0, -11.3], [-16.45, 7, 11.3], .0045], [[-48.2, 0, -4.4], [-36.8, 2.95, 4.4], .009]];
const lerp = (a, b, k) => a + (b - a) * k, sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const col = h => new THREE.Color(h);
// Himmelsfarben je Sonnenhöhe (Grad): oben, Mitte, Horizont/unten, Stadtschein
const SKY = [
  [-14, col('#03060f'), col('#0a1222'), col('#111827'), col('#3a2a1c')],
  [-6, col('#0f1c3c'), col('#363c5e'), col('#574856'), col('#3a2818')],
  [-1, col('#2b4884'), col('#c27458'), col('#e0956a'), col('#1a1008')],
  [5, col('#3d6cae'), col('#eea986'), col('#f2bd8c'), col('#000000')],
  [14, col('#5189cc'), col('#c6d6e4'), col('#e6e2da'), col('#000000')],
  [30, col('#5d9be0'), col('#a8cdef'), col('#dfe9ee'), col('#000000')],
];
const GREY = [col('#6f7880'), col('#9ba2a8'), col('#adb2b5')];

// ---------- Wolkenschatten + Nässe/Außenlampen auf allen Oberflächen ----------
const CLOUD_FN = /* glsl */`
varying vec3 vCcW; uniform sampler2D tCloud; uniform vec4 uCloud; uniform vec3 uSunDir, uAmb; uniform float uTime;
float ccCloudM(vec3 wp) { vec2 p = (wp.xz - uSunDir.xz / max(.08, uSunDir.y) * wp.y) * uCloud.w + uCloud.xy;
  float n = texture2D(tCloud, p).r * .7 + texture2D(tCloud, p * 2.3 + .37).g * .3; return 1. - uCloud.z * smoothstep(.38, .62, n); }
${GLSL_OUT}
float ccOut = 0., ccPud = 0., ccWetA = 0.; vec3 ccNw = vec3(0., 1., 0.);
float ccH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
`;
// nach color_fragment: draußen? Flächennormale (Welt), Nässe, Pfützenmaske → Grundfarbe dunkler
const WET_A = /* glsl */`
#ifndef CC_DRY
if (uWet > .001 || uLampK > .001) {
  ccOut = 1. - ccIn(vCcW);
  if (ccOut > .5) {
    vec3 cn = cross(dFdx(vCcW), dFdy(vCcW)); float cl = length(cn); ccNw = cl > 1e-12 ? cn / cl : vec3(0., 1., 0.);
    if (uWet > .001) {
      float up = abs(ccNw.y);
    #ifdef CC_PUDDLE
      ccPud = smoothstep(.1, .6, uWet);
    #else
      vec2 pp = vCcW.xz; float n = texture2D(tCloud, pp * .053).b * .55 + texture2D(tCloud, pp * .21 + .31).g * .3 + texture2D(tCloud, pp * .6 + .7).r * .15, th = .73 - uWet * .08;
      ccPud = smoothstep(th, th + .025, n) * smoothstep(.92, .985, up) * smoothstep(.35, .08, vCcW.y) * smoothstep(.2, .75, uWet);
    #endif
      ccWetA = uWet * mix(.55, 1., up);
      diffuseColor.rgb *= mix(1., .6, ccWetA) * mix(1., .55, ccPud);
    }
  }
}
#endif
`;
const WET_R = /* glsl */`
if (ccWetA > 0.) roughnessFactor = mix(roughnessFactor, mix(min(roughnessFactor, .42), .03, ccPud), ccWetA);
`;
// nasse Außenflächen spiegeln den Himmel statt der (Innenraum-)Umgebungskarte
const WET_E = /* glsl */`
#if defined( RE_IndirectSpecular ) && !defined( CC_DRY )
if (ccWetA > .01) radiance = mix(radiance, uSkyHor * .35, ccWetA);
#endif
`;
// vor opaque_fragment: Außenlampen (künstlich, nur draußen), Lampen-Spiegelstreifen auf Nässe, Himmel in Pfützen, Regenringe
const WET_O = /* glsl */`
#ifndef CC_DRY
if (ccOut > .5) {
  vec3 V = normalize(cameraPosition - vCcW), N = ccNw * (dot(ccNw, V) < 0. ? -1. : 1.);
  if (ccPud > .01 && uRain > .01) {
    vec2 g = vCcW.xz * 3.2, ci = floor(g), f = fract(g) - .5; float h = ccH(ci), ph = fract(uTime * (.9 + h * .7) + h * 7.);
    vec2 o = (vec2(ccH(ci + 3.1), ccH(ci + 5.7)) - .5) * .5; vec2 df = f - o; float r = length(df), w = r - ph * .42;
    float ring = sin(w * 75.) * smoothstep(.05, .0, abs(w)) * (1. - ph) * step(h, uRain);
    N = normalize(N + vec3(df.x, 0., df.y) / max(r, .01) * ring * .3);
  }
  vec3 R = reflect(-V, N); float fr = .04 + .96 * pow(1. - max(dot(N, V), 0.), 5.);
  vec3 lamp = vec3(0.), spec = vec3(0.);
  if (uLampK > .001) for (int i = 0; i < 12; i++) {
    if (i >= uLampN) break;
    vec3 L = uLampP[i].xyz - vCcW; float d2 = dot(L, L), r2 = uLampP[i].w * uLampP[i].w; vec3 Ln = L * inversesqrt(d2);
    if (d2 < r2) lamp += uLampC[i] * max(dot(N, Ln), 0.) * (.2 + .8 * smoothstep(.15, .85, Ln.y)) / (1. + d2 * .045) * (1. - d2 / r2);   // Leuchten strahlen nach unten
    if (ccWetA > .01) { float dh = 1. - dot(normalize(R.xz + 1e-4), normalize(Ln.xz + 1e-4)), dv = R.y - Ln.y;
      spec += uLampC[i] * exp(-dh * mix(1400., 5000., ccPud) - dv * dv * mix(30., 90., ccPud)) * mix(.1, .45, ccPud) / (1. + d2 * .01); }
  }
  outgoingLight += (diffuseColor.rgb * lamp + spec * ccWetA * uLampK) * uLampK;
  if (ccWetA > .01) {
    vec3 sky = mix(uSkyHor, uSkyTop, smoothstep(.0, .55, R.y));
    sky = mix(uAmb * .5 + lamp * .05, sky, smoothstep(.04, .3, R.y));   // knapp über dem Horizont stehen Häuser: dunkler
    outgoingLight += sky * fr * ccWetA * (1. - ccPud) * .12 * abs(ccNw.y);
    outgoingLight = mix(outgoingLight, outgoingLight * .45 + sky * fr * .85, ccPud * .9);
  }
}
#endif
`;
// Laternen/Wandleuchten (hall_lamp): nur die nach unten zeigenden Flächen leuchten (Mast/Gehäuse bleiben dunkel)
const LAMP_DOWN = /* glsl */`
#ifdef CC_LAMPDOWN
{ vec3 ln = cross(dFdx(vCcW), dFdy(vCcW)); ln *= dot(ln, cameraPosition - vCcW) < 0. ? -1. : 1.; totalEmissiveRadiance *= smoothstep(-.35, -.75, ln.y / max(length(ln), 1e-12)); }
#endif
`;
const U_KEYS = ['tCloud', 'uCloud', 'uSunDir', 'uAmb', 'uTime', 'uWet', 'uRain', 'uLampK', 'uLampN', 'uLampP', 'uLampC', 'uRoof', 'uRoofY', 'uSkyTop', 'uSkyHor'];
export function cloudShader(sh, U) {
  for (const k of U_KEYS) if (U[k]) sh.uniforms[k] = U[k];
  sh.vertexShader = 'varying vec3 vCcW;\n' + sh.vertexShader.replace('#include <worldpos_vertex>', `#include <worldpos_vertex>
    { vec4 cw = vec4(transformed, 1.);
    #ifdef USE_INSTANCING
      cw = instanceMatrix * cw;
    #endif
      vCcW = (modelMatrix * cw).xyz; }`);
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + CLOUD_FN)
    .replace('#include <lights_fragment_begin>', THREE.ShaderChunk.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', 'getDirectionalLightInfo( directionalLight, directLight ); directLight.color *= ccCloudM(vCcW);'))
    .replace('#include <color_fragment>', '#include <color_fragment>\n' + WET_A)
    .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n' + WET_R)
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + LAMP_DOWN)
    .replace('#include <lights_fragment_end>', WET_E + '\n#include <lights_fragment_end>')
    .replace('#include <opaque_fragment>', WET_O + '\n#include <opaque_fragment>');
}
export function patchMaterial(m, U) {
  if (m.userData.ccCloud || !(m.isMeshStandardMaterial || m.isMeshLambertMaterial || m.isMeshPhongMaterial)) return;
  m.userData.ccCloud = true;
  if (m.name === 'hall_puddle') m.defines = { ...(m.defines || {}), CC_PUDDLE: '' };   // gemalte Pfützen im Hof: ganze Fläche spiegelt bei Nässe
  if (m.name === 'hall_lamp') m.defines = { ...(m.defines || {}), CC_LAMPDOWN: '' };
  if (m.transparent && m.name === 'glass') m.defines = { ...(m.defines || {}), CC_DRY: '' };
  const prev = m.onBeforeCompile && m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile ? m.onBeforeCompile : null;
  m.onBeforeCompile = (sh, r) => { prev?.(sh, r); cloudShader(sh, U); };
  const pk = m.customProgramCacheKey.bind(m); m.customProgramCacheKey = () => pk() + '|ccCloud2'; m.needsUpdate = true;
}

// ---------- Himmel ----------
const SKY_VS = 'varying vec3 vW; void main(){ vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }';
const SKY_FS = /* glsl */`
uniform vec3 top, mid, bot, uSunV, uSunC, uGlow; uniform float uNight, uOver, uTime, uDisc;
varying vec3 vW;
float h1(vec3 p) { p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float h(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
float n(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
void main() {
  vec3 d = normalize(vW - cameraPosition); float y = d.y;
  vec3 c = y > .0 ? mix(mid, top, smoothstep(.0, .6, y)) : mix(mid, bot, smoothstep(.0, -.2, y));
  c += uGlow * exp(-max(y, 0.) * 6.) * smoothstep(-.25, .0, y);           // Stadtschein am Horizont
  if (uNight > .01) {                                                       // Sterne (funkeln leicht)
    vec3 sp = d * 150., ci = floor(sp); float r = h1(ci);
    if (r > .962) { vec3 o = vec3(h1(ci + 7.1), h1(ci + 3.3), h1(ci + 5.9)) - .5; float dd = length(fract(sp) - .5 - o * .6);
      float tw = .55 + .45 * sin(uTime * (1. + r * 4.) + r * 80.);
      c += vec3(.8, .87, 1.) * smoothstep(.1, .0, dd) * (r - .962) / .038 * tw * uNight * smoothstep(.03, .3, y) * (1. - uOver) * 2.2; }
  }
  float sd = max(dot(d, uSunV), 0.);                                       // Sonne/Mond: Hof + Scheibe
  c += uSunC * (pow(sd, 7.) * .16 + pow(sd, 90.) * .55) * (1. - uOver * .85) + uSunC * smoothstep(.99982, .9999, sd) * uDisc * (1. - uOver);
  vec2 uv = d.xz / max(.06, y) * 1.6 + vec2(uTime * .005, uTime * .002);   // Wolken ziehen; bei Regen dicht und grau
  float cl = n(uv) * .6 + n(uv * 2.3) * .3 + n(uv * 5.1) * .1, cv = mix(.55, .18, uOver);
  cl = smoothstep(cv, cv + .25, cl) * smoothstep(.0, .22, y);
  vec3 cc = mix(vec3(1.), mid, .3) * mix(1., .1, uNight) + uSunC * pow(sd, 4.) * .3 * (1. - uOver) + uGlow * .8;
  cc = mix(cc, mix(mid, bot, .5) * .82 + uGlow * 1.2, uOver);
  c = mix(c, cc, cl * mix(.85, .97, uOver));
  gl_FragColor = vec4(c, 1.);
}`;

// ---------- Sonnenstrahlen: Strahlkörper (Prisma Fenster → Boden) wird im Shader durchlaufen ----------
const HITB = /* glsl */`
float ccHitB(vec3 c, vec3 T, vec4 B) {
  float t = 60.;
  if (T.y < -1e-3) t = min(t, (c.y - .02) / -T.y);
  if (T.x > 1e-3) t = min(t, (B.y - c.x) / T.x); else if (T.x < -1e-3) t = min(t, (B.x - c.x) / T.x);
  if (T.z > 1e-3) t = min(t, (B.w - c.z) / T.z); else if (T.z < -1e-3) t = min(t, (B.z - c.z) / T.z);
  return max(t, 0.);
}`;
const RAY_VS = /* glsl */`
attribute vec3 aC0, aE1, aE2, aN; attribute vec4 aBox; attribute vec2 aUV; attribute float aEnd;
varying vec3 vW, vC0, vI0, vI1, vI2; varying vec4 vBox; varying vec2 vLen; varying float vOn, vCl;
${GLSL}
${HITB}
void main() {
  vec3 T = -uSunDir; float f = dot(aN, T);
  vec3 c = aC0 + aE1 * aUV.x + aE2 * aUV.y;
  float len = f > .03 ? ccHitB(c, T, aBox) : 0.;
  vec3 wp = c + T * len * aEnd;
  mat3 Mi = inverse(mat3(aE1, aE2, T)); vI0 = Mi[0]; vI1 = Mi[1]; vI2 = Mi[2];
  vC0 = aC0; vBox = aBox; vLen = vec2(length(aE1), length(aE2));
  vOn = smoothstep(.03, .15, f) * smoothstep(.0, 1., len); vCl = ccCloud(aC0 + (aE1 + aE2) * .5);
  vW = wp; gl_Position = projectionMatrix * viewMatrix * vec4(wp, 1.);
}`;
const RAY_FS = /* glsl */`
uniform float uRayK;
varying vec3 vW, vC0, vI0, vI1, vI2; varying vec4 vBox; varying vec2 vLen; varying float vOn, vCl;
${GLSL_FS}
void slab(float o, float d, float lo, float hi, inout float t0, inout float t1) {
  if (abs(d) < 1e-6) { if (o < lo || o > hi) t1 = -1.; return; }
  float a = (lo - o) / d, b = (hi - o) / d; t0 = max(t0, min(a, b)); t1 = min(t1, max(a, b));
}
void main() {
  if (vOn * vCl < .01) discard;
  vec3 T = -uSunDir, O = cameraPosition, D = vW - O; float tf = length(D); D /= tf;
  mat3 Mi = mat3(vI0, vI1, vI2); vec3 q0 = Mi * (O - vC0), qd = Mi * D;
  float t0 = 0., t1 = 1e4;
  slab(q0.x, qd.x, 0., 1., t0, t1); slab(q0.y, qd.y, 0., 1., t0, t1); slab(q0.z, qd.z, 0., 1e3, t0, t1);
  slab(O.y, D.y, .02, 1e3, t0, t1); slab(O.x, D.x, vBox.x, vBox.y, t0, t1); slab(O.z, D.z, vBox.z, vBox.w, t0, t1);
  if (t1 <= t0) discard;
#ifdef SOFT
  if (tf < (t0 + t1) * .5) discard;   // Vorder- und Rückseite decken sich: nur die hintere rechnet
  float dz = texture2D(tDepth, gl_FragCoord.xy / uRes).x, sz = (uNear * uFar) / ((uFar - uNear) * dz - uFar);
  vec3 fw = vec3(viewMatrix[0][2], viewMatrix[1][2], viewMatrix[2][2]);   // -Blickrichtung (Welt)
  t1 = min(t1, -sz / max(1e-3, -dot(D, fw)));
  if (t1 <= t0) discard;
#else
  if (tf > (t0 + t1) * .5) discard;
#endif
  t0 = max(t0, .45); if (t1 <= t0) discard;   // nicht direkt vor der Kamera (Hände, gehaltene Ware)
  // Versatz je Pixel (IGN) nur mit TAA – das mittelt ihn über die Bilder weg. Ohne TAA (SMAA/MSAA) blieb er als festes Punktraster
  // über allem hinter dem Strahl stehen (Leon 05.12.2026 „weiter weg unscharf“): dort mehr Schritte, Versatz nur schwach (JIT)
  float L = t1 - t0, j = .5 + JIT * (fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))) - .5), acc = 0.;
  for (int i = 0; i < STEPS; i++) {
    float t = t0 + L * (float(i) + j) / float(STEPS);
    vec3 p = O + D * t, q = q0 + qd * t;
    float s = max(q.z, 0.), ma = (.05 + s * .022) / vLen.x, mb = (.05 + s * .022) / vLen.y;   // Halbschatten wächst mit dem Abstand zum Fenster
    float e = smoothstep(0., ma, q.x) * smoothstep(1., 1. - ma, q.x) * smoothstep(0., mb, q.y) * smoothstep(1., 1. - mb, q.y);
    float fall = smoothstep(.0, .5, s) * exp(-s * .075);
    float dn = texture2D(tNoise, p.xz * .1 + p.y * .06 + vec2(uTime * .009, uTime * .005)).r;
    acc += e * fall * (.35 + 1.3 * dn * dn) * ccShadow1(p + T * .06) * smoothstep(.45, 1.2, t);
  }
  float phase = 1. + 2.4 * pow(max(0., dot(D, -T)), 5.);
  float a = uRayK * acc * L / float(STEPS) * phase * vOn * vCl;
  gl_FragColor = vec4(uSunCol * max(a, 0.), 0.);
}`;
// Staub im Licht: Körnchen treiben langsam im Strahl, glitzern ab und zu auf, leuchten nur, wo Sonne ist
const MOTE_VS = /* glsl */`
attribute vec3 aC0, aE1, aE2, aN, aR; attribute vec4 aBox; attribute float aSz;
uniform float uPx;
varying float vB, vZ, vG;
${GLSL}
${HITB}
void main() {
  vec3 T = -uSunDir; float f = dot(aN, T);
  float a = fract(aR.x + uTime * .0022 * (aR.z - .5)), b = fract(aR.y + uTime * .0017 * (aR.x - .5));
  vec3 st = aC0 + aE1 * a + aE2 * b;
  float len = f > .03 ? ccHitB(st, T, aBox) : 0.;
  float c = fract(aR.z * 7.13 + uTime * .0045 * (.4 + aR.x));
  vec3 wob = vec3(sin(uTime * .21 + aR.x * 30.), sin(uTime * .17 + aR.y * 20.) * .7, cos(uTime * .19 + aR.z * 25.)) * .11
           + vec3(sin(uTime * .9 + aR.y * 40.), cos(uTime * .7 + aR.x * 50.), sin(uTime * .8 + aR.z * 45.)) * .012;
  vec3 wp = st + T * len * c + wob;
  float ends = smoothstep(.0, .1, a) * smoothstep(1., .9, a) * smoothstep(.0, .1, b) * smoothstep(1., .9, b) * smoothstep(.0, .06, c) * smoothstep(1., .75, c);
  float tw = .4 + .5 * pow(.5 + .5 * sin(uTime * (.8 + aR.y * 1.6) + aR.x * 60.), 3.);
  vG = pow(max(0., sin(uTime * (.35 + aR.z * .5) + aR.y * 90.)), 40.);   // Glitzern: kurzes Aufblitzen (Körnchen dreht sich ins Licht)
  vB = smoothstep(.03, .12, f) * ends * (tw + vG * 2.2) * ccShadow(wp, 1.) * ccCloud(wp);
  vec4 mv = viewMatrix * vec4(wp, 1.); vZ = -mv.z;
  gl_PointSize = vB > .01 ? clamp(aSz * (1. + vG * .6) * uPx / vZ, 1.5, 8.) : 0.;
  gl_Position = projectionMatrix * mv;
}`;
const MOTE_FS = /* glsl */`
uniform float uMoteK;
varying float vB, vZ, vG;
${GLSL_FS}
void main() {
  vec2 c = gl_PointCoord * 2. - 1.; float r = dot(c, c); if (r > 1.) discard;
  float core = exp(-r * 5.), star = vG * max(0., 1. - abs(c.x) * 6.) * max(0., 1. - abs(c.y) * 1.2) + vG * max(0., 1. - abs(c.y) * 6.) * max(0., 1. - abs(c.x) * 1.2);
  float a = (core + star * .6) * vB * uMoteK * ccSoft(vZ, .05) * smoothstep(.45, 1.1, vZ);
  gl_FragColor = vec4(uSunCol * vec3(1., .96, .9) * a, 0.);
}`;
// Lichtkegel unter Strahlern (offener Kegel, weich)
const CONE_VS = /* glsl */`
varying vec3 vW; varying float vS, vZ;
void main() { vS = uv.y; vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; vec4 mv = viewMatrix * w; vZ = -mv.z; gl_Position = projectionMatrix * mv; }`;
const CONE_FS = /* glsl */`
uniform vec3 uCol; uniform float uK;
varying vec3 vW; varying float vS, vZ;
${GLSL_FS}
void main() {
  vec3 cr = cross(dFdx(vW), dFdy(vW)), V = normalize(cameraPosition - vW); float cl = length(cr);
  float fres = cl > 1e-14 ? pow(abs(dot(cr / cl, V)), 1.6) : 0.;
  float fall = pow(clamp(vS, 0., 1.), 1.6) * smoothstep(1., .93, vS);
  float n = .6 + .8 * texture2D(tNoise, vW.xz * .15 + vW.y * .07 + uTime * .01).g;
  float a = uK * fres * fall * n * ccSoft(vZ, .5) * smoothstep(.3, 1.5, vZ);
  gl_FragColor = vec4(uCol * max(a, 0.), 0.);
}`;
// Raumdunst: Vollbild, Weg des Blickstrahls durch Halle/Labor (Tiefe der Szene), Lampen streuen analytisch ins Volumen
const HAZE_VS = 'void main() { gl_Position = vec4(position.xy, 0., 1.); }';
const HAZE_FS = /* glsl */`
uniform mat4 uInvProj; uniform vec4 uBMin[3], uBMax[3]; uniform vec3 uBCol[3]; uniform vec4 uHP[10]; uniform vec3 uHC[10]; uniform int uHN; uniform float uOutK;
${GLSL_FS}
${GLSL_OUT}
vec2 boxSeg(vec3 o, vec3 d, vec3 mn, vec3 mx) { vec3 i = 1. / d, a = (mn - o) * i, b = (mx - o) * i, lo = min(a, b), hi = max(a, b);
  return vec2(max(max(lo.x, lo.y), max(lo.z, 0.)), min(min(hi.x, hi.y), hi.z)); }
// ∫ 1 / Abstand² entlang des Strahls [t0, t1] (Punktlicht im Dunst)
float scat(vec3 o, vec3 d, vec3 L, float t0, float t1) { vec3 w = L - o; float m = dot(w, d), h = sqrt(max(dot(w, w) - m * m, 0.) + .05);
  return (atan((t1 - m) / h) - atan((t0 - m) / h)) / h; }
void main() {
  vec2 uv = gl_FragCoord.xy / uRes; vec4 v = uInvProj * vec4(uv * 2. - 1., 1., 1.); vec3 dv = normalize(v.xyz / v.w);
  vec3 D = normalize((vec4(dv, 0.) * viewMatrix).xyz), O = cameraPosition;
  float z = texture2D(tDepth, uv).x, sz = (uNear * uFar) / ((uFar - uNear) * z - uFar), dist = z >= 1. ? 300. : sz / dv.z;
  vec2 seg[3]; float od = 0.; vec3 hc = vec3(0.), sc = vec3(0.);
  for (int b = 0; b < 3; b++) { vec2 s = boxSeg(O, D, uBMin[b].xyz, uBMax[b].xyz); s.x = max(s.x, .6); s.y = min(s.y, dist); seg[b] = s;   // erst ab 0,6 m vor der Kamera
    if (s.y > s.x) { float k = (s.y - s.x) * uBMin[b].w; od += k; hc += uBCol[b] * k; } }
  for (int i = 0; i < 10; i++) {
    if (i >= uHN) break;
    int b = int(uHP[i].w); vec2 s = seg[b]; if (s.y <= s.x) continue;
    vec3 L = uHP[i].xyz; float m = clamp(dot(L - O, D), s.x, s.y), dy = O.y + D.y * m - L.y;
    sc += uHC[i] * scat(O, D, L, s.x, s.y) * (.3 + .7 * smoothstep(.3, -1.4, dy)) * uBMin[b].w;   // Pendelleuchten strahlen nach unten
  }
  if (uOutK > 0.) for (int i = 0; i < 12; i++) {   // draußen: Lampen im Regen/Nachtdunst
    if (i >= uLampN) break;
    sc += uLampC[i] * scat(O, D, uLampP[i].xyz, .6, max(.6, min(dist, 160.))) * uOutK;
  }
  if (od <= 0. && dot(sc, vec3(1.)) < 1e-4) discard;   // Blick geht an allen Räumen vorbei, keine Lampe: nichts mischen
  float a = 1. - exp(-od);
  gl_FragColor = vec4((od > 0. ? hc / od * a : vec3(0.)) + sc, a);
}`;

export class Light {
  constructor() { this.name = 'light'; this.tod = .62; this.hour = 14.7; this.night = 0; this.lampK = 0; this.cycleT = 0; this.fixed = null; this.windows = []; this.cones = []; this.yardCones = []; this.outLamps = []; this.hazeL = []; this.flick = null; }
  init(app) {
    this.app = app; const { scene, world, fx } = app; this.U = fx.U;
    this.U.tCloud.value = noiseTex(256, 11, 3, 3.2);   // kontrastreich: klare Wolkenränder
    this.sun = world.sun; scene.traverse(o => { if (o.isHemisphereLight) this.hemi = o; });
    this._roofs();
    this._mood();
    this._sky();
    this._findWindows();
    this._buildRays(); this._buildMotes(); this._buildCones(); this._buildHaze(); this._outdoor();
    this.patchAll();
    this.applySettings();
    this.frame(0);
  }
  // alle Materialien (auch später geladene) mit Wolkenschatten/Nässe versehen
  patchAll() { for (const m of A.allMaterials()) patchMaterial(m, this.U); this.app.scene.traverse(o => { if (o.isMesh) for (const m of [].concat(o.material)) patchMaterial(m, this.U); }); }
  refresh() { this.patchAll(); }
  _roofs() {
    ROOFS.forEach((r, i) => { this.U.uRoof.value[i].set(r[0], r[1], r[2], r[3]); this.U.uRoofY.value[i] = r[4]; });
  }
  // ---------- Stimmung: weniger Grundlicht, warme Pfützen unter den Lampen ----------
  _mood() {
    const { scene, world } = this.app;
    for (const L of world.lights) scene.remove(L);
    world.lights.length = 0;
    const add = L => { scene.add(L); world.lights.push(L); if (L.target) scene.add(L.target); return L; };
    const sp = world.spots, want = ['light_hall_1', 'light_hall_2', 'light_hall_3', 'light_hall_4', 'light_hall_5', 'light_hall_6', 'light_pad', 'light_racks', 'light_pack', 'light_office', 'light_office_2', 'light_door_aisle'];   // light_door_aisle: Gang zur Hoftür
    for (const n of want) {
      const s = sp[n]; if (!s) continue;
      const col = new THREE.Color(s.ud?.color || '#ffd9a0').lerp(new THREE.Color('#ffb36a'), .25);
      if (s.ud?.kind === 'spot') {
        const L = add(new THREE.SpotLight(col, 70, 14, +(s.ud.angle || .9) * .62, .75, 2)); L.position.copy(s.p);
        try { const a = JSON.parse(s.ud.aim); L.target.position.set(a[0], a[1], a[2]); } catch (e) { L.target.position.set(s.p.x, 0, s.p.z); }
        L.userData.base = L.intensity; L.userData.spot = n;
      } else {
        const big = n.startsWith('light_hall'), pw = +(s.ud?.power || 600);
        const L = add(new THREE.PointLight(col, big ? 24 : Math.min(18, pw / 55), big ? 10 : 8, 2)); L.position.copy(s.p); L.userData.base = L.intensity; L.userData.spot = n;
      }
    }
    if (!world.lights.length) for (const [x, z] of [[-8, -4], [0, -4], [8, -4], [-8, 5], [0, 5], [8, 5]]) { const L = add(new THREE.PointLight('#ffc98a', 34, 13, 2)); L.position.set(x, 6, z); L.userData.base = 34; }
    scene.environmentIntensity = .14; this.app.renderer.toneMappingExposure = .74;
    if (this.hemi) { this.hemi.color.set('#c4d2e6'); this.hemi.groundColor.set('#5a4334'); }
    this.hemiDay = this.hemi?.color.clone(); this.hemiNight = new THREE.Color('#41507a');
    // Lampen-Leuchtflächen etwas heller → weicher Bloom
    for (const m of A.allMaterials()) if (m.name === 'light_warm' || m.name === 'hall_exit' || m.name === 'hall_red_lamp') m.emissiveIntensity = Math.max(m.emissiveIntensity, m.name === 'light_warm' ? 2.6 : 1.8);
    // Außenleuchten/Fenster/Neon: Tageswert merken, nachts heller (frame)
    this.nightMats = [];
    for (const m of A.allMaterials()) {
      if (m.name === 'hall_lamp') { m.emissive.set('#ffcf8a'); this.nightMats.push({ m, day: 0, night: 3.2 }); }
      else if (m.name === 'hall_window_l') this.nightMats.push({ m, day: m.emissiveIntensity * .7, night: m.emissiveIntensity * 1.9 });
      else if (m.name === 'hall_neon_b' || m.name === 'neon') this.nightMats.push({ m, day: m.emissiveIntensity, night: m.emissiveIntensity * 1.5, neon: true });
    }
    const sun = this.sun; sun.shadow.bias = -.00025; sun.shadow.normalBias = .035;
  }
  // ---------- Himmel: eigener Shader auf der Himmelskugel aus world.js ----------
  _sky() {
    const sky = this.app.world.sky; if (!sky) return;
    const u = this.skyU = { top: { value: SKY[5][1].clone() }, mid: { value: SKY[5][2].clone() }, bot: { value: SKY[5][3].clone() }, uGlow: { value: new THREE.Color(0) },
      uSunV: { value: new THREE.Vector3(0, 1, 0) }, uSunC: { value: new THREE.Color(1, .9, .7) }, uNight: { value: 0 }, uOver: { value: 0 }, uTime: this.U.uTime, uDisc: { value: 20 } };
    sky.material.dispose(); sky.material = new THREE.ShaderMaterial({ uniforms: u, vertexShader: SKY_VS, fragmentShader: SKY_FS, side: THREE.BackSide, depthWrite: false, fog: false });
    this.sky = u;
  }
  // ---------- Fensterflächen aus dem glass-Material von Halle 1 und Halle 2 ----------
  _findWindows() {
    const out = this.windows; out.length = 0;
    const add = (c0, e1, e2, n, kind, box, extra = {}) => out.push({ c0, e1, e2, n, kind, box, mid: c0.clone().addScaledVector(e1, .5).addScaledVector(e2, .5), area: e1.length() * e2.length(), ...extra });
    const scan = (name, H, sides) => {
      const r = A.tpl(name); if (!r) return;
      const box = [H.x0, H.x1, H.z0, H.z1];
      r.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(r.matrixWorld).invert(), m = new THREE.Matrix4(), v = new THREE.Vector3();
      r.traverse(o => {
        if (!o.isMesh || (Array.isArray(o.material) ? o.material[0] : o.material).name !== 'glass') return;
        if (name === 'hall' && !/shell|roof/.test(o.name)) return;
        m.multiplyMatrices(inv, o.matrixWorld);
        for (const bb of islands(o.geometry, m, v)) {
          const s = bb.getSize(new THREE.Vector3()), c = bb.getCenter(new THREE.Vector3());
          if (c.x < H.x0 - .6 || c.x > H.x1 + .6 || c.z < H.z0 - .6 || c.z > H.z1 + .6) continue;
          if (s.y < .5 && c.y > 6) {   // Oberlicht (leicht schräg → waagrecht knapp darunter)
            if (s.x * s.z < 1) continue;
            add(new THREE.Vector3(bb.min.x + .05, bb.min.y - .06, bb.min.z + .05), new THREE.Vector3(s.x - .1, 0, 0), new THREE.Vector3(0, 0, s.z - .1), new THREE.Vector3(0, -1, 0), 'sky', box);
          } else if (s.z < .2 && s.x * s.y > 1) {   // Südwand (Nordfenster bekommen nie Sonne, Sonne steht im Süden)
            if (c.z < 0 || !sides.includes('s')) continue;
            add(new THREE.Vector3(bb.min.x + .04, bb.min.y + .04, c.z), new THREE.Vector3(s.x - .08, 0, 0), new THREE.Vector3(0, s.y - .08, 0), new THREE.Vector3(0, 0, -1), 'wall', box);
          } else if (s.x < .2 && s.z * s.y > 1) {   // Ost-/Westwand (nur Seiten ohne Nachbarhalle)
            const east = c.x > (H.x0 + H.x1) / 2; if (!sides.includes(east ? 'e' : 'w')) continue;
            add(new THREE.Vector3(c.x, bb.min.y + .04, bb.min.z + .04), new THREE.Vector3(0, 0, s.z - .08), new THREE.Vector3(0, s.y - .08, 0), new THREE.Vector3(east ? -1 : 1, 0, 0), 'wall', box);
          }
        }
      });
    };
    scan('hall', HALL, 'se');      // Westwand grenzt an Halle 2
    scan('hall2', HALL2, 'sw');    // Ostwand grenzt an Halle 1 (Labor vor der Westwand wirft selbst Schatten)
    // offene Rolltore als Lichtöffnungen (Rolltor/Lkw werfen Schatten → Strahl verschwindet beim Schließen von selbst)
    for (let i = 1; i <= 3; i++) {
      const s = this.app.world.spots['spot_shutter_' + i]; if (!s) continue;
      add(new THREE.Vector3(s.p.x + .55, .02, s.p.z - 1.75), new THREE.Vector3(0, 0, 3.5), new THREE.Vector3(0, s.p.y - .05, 0), new THREE.Vector3(-1, 0, 0), 'door', [HALL.x0, HALL.x1 + .6, HALL.z0, HALL.z1], { dock: i - 1 });
    }
  }
  _buildRays() {
    const q = this.app.settings.quality, taa = this.app.post?.aa === 'taa', B = { position: [], aC0: [], aE1: [], aE2: [], aN: [], aBox: [], aUV: [], aEnd: [] }, idx = [];
    const UV = [[0, 0], [1, 0], [1, 1], [0, 1]];
    for (const w of this.windows) {
      const base = B.aEnd.length;
      for (const e of [0, 1]) for (const [u, v] of UV) {
        const p = w.c0.clone().addScaledVector(w.e1, u).addScaledVector(w.e2, v);
        B.position.push(p.x, p.y, p.z); B.aC0.push(w.c0.x, w.c0.y, w.c0.z); B.aE1.push(w.e1.x, w.e1.y, w.e1.z); B.aE2.push(w.e2.x, w.e2.y, w.e2.z);
        B.aN.push(w.n.x, w.n.y, w.n.z); B.aBox.push(...w.box); B.aUV.push(u, v); B.aEnd.push(e);
      }
      for (let f = 0; f < 4; f++) { const a = base + f, b = base + (f + 1) % 4; idx.push(a, b, b + 4, a, b + 4, a + 4); }
      idx.push(base, base + 1, base + 2, base, base + 2, base + 3, base + 4, base + 6, base + 5, base + 4, base + 7, base + 6);
    }
    const g = new THREE.BufferGeometry(), sz = { position: 3, aC0: 3, aE1: 3, aE2: 3, aN: 3, aBox: 4, aUV: 2, aEnd: 1 };
    for (const [k, v] of Object.entries(B)) g.setAttribute(k, new THREE.Float32BufferAttribute(v, sz[k]));
    g.setIndex(idx);
    if (this.rays) { this.app.fx.scene2.remove(this.rays); this.rays.geometry.dispose(); this.app.fx.removeMaterial(this.rays.material); }
    const m = this.app.fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...this.U, uRayK: { value: .02 } }, vertexShader: RAY_VS, fragmentShader: RAY_FS, defines: { STEPS: taa ? (q === 'high' ? 5 : 3) : (q === 'high' ? 12 : 8), JIT: taa ? '1.' : '.35' },
      transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
    this.rays = new THREE.Mesh(g, m); this.rays.frustumCulled = false; this.rays.renderOrder = 1; this.app.fx.scene2.add(this.rays); this.raysQ = q + (taa ? ':taa' : '');
  }
  _buildMotes() {
    const q = this.app.settings.quality, per = q === 'high' ? 18 : 10;
    const A_ = { aC0: [], aE1: [], aE2: [], aN: [], aR: [], aSz: [], aBox: [] }, pos = [];
    for (const w of this.windows) {
      const n = Math.round(w.area * per * (w.kind === 'door' ? .6 : 1));
      for (let i = 0; i < n; i++) {
        A_.aC0.push(w.c0.x, w.c0.y, w.c0.z); A_.aE1.push(w.e1.x, w.e1.y, w.e1.z); A_.aE2.push(w.e2.x, w.e2.y, w.e2.z); A_.aN.push(w.n.x, w.n.y, w.n.z); A_.aBox.push(...w.box);
        A_.aR.push(Math.random(), Math.random(), Math.random()); A_.aSz.push(.011 + Math.random() ** 3 * .03); pos.push(0, 0, 0);
      }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    for (const [k, v] of Object.entries(A_)) g.setAttribute(k, new THREE.Float32BufferAttribute(v, k === 'aSz' ? 1 : k === 'aBox' ? 4 : 3));
    this.px = this.px || { value: 600 };
    const m = this.app.fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...this.U, uPx: this.px, uMoteK: { value: 1.6 } }, vertexShader: MOTE_VS, fragmentShader: MOTE_FS,
      transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
    if (this.motes) { this.app.fx.scene2.remove(this.motes); this.motes.geometry.dispose(); this.app.fx.removeMaterial(this.motes.material); }
    this.motes = new THREE.Points(g, m); this.motes.frustumCulled = false; this.motes.renderOrder = 2; this.app.fx.scene2.add(this.motes); this.motesQ = q;
  }
  _cone(pos, aim, angle, color, list) {
    const h = pos.distanceTo(aim), r = Math.tan(angle) * h * .9;
    const g = new THREE.CylinderGeometry(.12, r, h, 28, 1, true); g.translate(0, -h / 2, 0);
    const m = this.app.fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...this.U, uCol: { value: new THREE.Vector3(color.r, color.g, color.b) }, uK: { value: .05 } }, vertexShader: CONE_VS, fragmentShader: CONE_FS,
      transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
    const c = new THREE.Mesh(g, m); c.position.copy(pos); c.lookAt(aim); c.rotateX(-Math.PI / 2); c.renderOrder = 1;
    list.push(c); this.app.fx.scene2.add(c); return c;
  }
  _buildCones() {
    for (const L of this.app.world.lights) if (L.isSpotLight) this._cone(L.position, L.target.position, L.angle, L.color, this.cones).userData.L = L;
    // Hoflampen (keine echten Lichter): Kegel nur nachts / bei Regen
    for (const [n, s] of Object.entries(this.app.world.spots)) {
      if (!/^light_(yard|dock)_/.test(n) || s.ud?.kind !== 'spot') continue;
      let aim; try { const a = JSON.parse(s.ud.aim); aim = new THREE.Vector3(a[0], a[1], a[2]); } catch (e) { aim = s.p.clone().setY(0); }
      this._cone(s.p, aim, .5, new THREE.Color(s.ud.color || '#ffe6c0'), this.yardCones);
    }
  }
  // ---------- Raumdunst ----------
  _buildHaze() {
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3));
    const u = this.hazeU = { ...this.U, uInvProj: { value: new THREE.Matrix4() }, uBMin: { value: HAZE.map(h => new THREE.Vector4(...h[0], h[2])) }, uBMax: { value: HAZE.map(h => new THREE.Vector4(...h[1], 0)) },
      uBCol: { value: HAZE.map(() => new THREE.Vector3()) }, uHP: { value: Array.from({ length: 10 }, () => new THREE.Vector4()) }, uHC: { value: Array.from({ length: 10 }, () => new THREE.Vector3()) }, uHN: { value: 0 }, uOutK: { value: 0 } };
    const m = this.app.fx.addMaterial(new THREE.ShaderMaterial({ uniforms: u, vertexShader: HAZE_VS, fragmentShader: HAZE_FS, transparent: true, depthWrite: false, depthTest: false,
      blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor }));
    this.haze = new THREE.Mesh(geo, m); this.haze.frustumCulled = false; this.haze.renderOrder = 0; this.app.fx.scene2.add(this.haze);
  }
  // Lampen für den Dunst: echte Punkt-/Spotlichter in Halle 1/2/Labor, die nächsten 10 zur Kamera (jede Sekunde neu)
  _hazeLamps() {
    const cam = this.app.camera.position, list = [];
    this.app.scene.traverse(o => {
      if (!(o.isPointLight || o.isSpotLight) || o === this.app.fx.flashL) return;
      const p = o.getWorldPosition(new THREE.Vector3());
      const b = HAZE.findIndex(h => p.x > h[0][0] - .3 && p.x < h[1][0] + .3 && p.z > h[0][2] - .3 && p.z < h[1][2] + .3 && p.y < h[1][1] + .5);
      if (b >= 0) list.push({ L: o, p, b, d: p.distanceTo(cam) });
    });
    list.sort((a, b) => a.d - b.d); this.hazeL = list.slice(0, 10);
  }
  // ---------- Außenlampen (Laternen, Hof-/Torlampen): künstliches Licht auf Außenflächen, nur nachts ----------
  _outdoor() {
    for (const [n, s] of Object.entries(this.app.world.spots)) {
      if (!/^light_(street|yard|dock)_/.test(n)) continue;
      const pw = +(s.ud?.power || 1000), c = new THREE.Color(s.ud?.color || '#ffcf8a');
      this.outLamps.push({ p: s.p.clone().add(new THREE.Vector3(0, -.35, 0)), r: Math.sqrt(pw) * .55, c: c.multiplyScalar(pw / 1400 * 4.8) });
    }
  }
  _outdoorPick() {   // o.off: Lampe eines (noch) nicht gekauften Ausbaus (estate.js)
    const cam = this.app.camera.position, U = this.U;
    const l = this.outLamps.filter(o => !o.off).map(o => ({ o, d: o.p.distanceTo(cam) - o.r })).sort((a, b) => a.d - b.d).slice(0, 12);
    l.forEach((x, i) => { U.uLampP.value[i].set(x.o.p.x, x.o.p.y, x.o.p.z, x.o.r); U.uLampC.value[i].set(x.o.c.r, x.o.c.g, x.o.c.b); });
    U.uLampN.value = l.length;
  }
  applySettings() {
    const on = this.app.gfx('rays'), q = this.app.settings.quality;
    if (this.rays && this.raysQ !== q + (this.app.post?.aa === 'taa' ? ':taa' : '')) this._buildRays();
    if (this.motes && this.motesQ !== q) this._buildMotes();
    this.raysOn = on; this.hazeOn = this.app.gfx('haze');
    if (this.rays) this.rays.visible = on; if (this.motes) this.motes.visible = on;
    for (const c of this.cones) c.visible = on;
    this.patchAll();
  }
  // Tageszeit setzen (0 = 6 Uhr Morgen, .5 = 13 Uhr, 1 = 20 Uhr Abend); fest = ohne Verlauf
  setTime(x, fixed = true) { this.setHour(6 + Math.min(1, Math.max(0, x)) * 14, fixed); }
  // Uhrzeit direkt (0..24, auch Nacht), fest = ohne Verlauf
  setHour(h, fixed = true) { this.hour = ((h % 24) + 24) % 24; this.tod = (this.hour - 6) / 14; this.fixed = fixed ? this.hour : null; this.frame(0); }
  isNight() { return this.lampK > .5; }
  // Sonnenhöhe (Grad) und Richtung (Grad, 0 = Süden, − = Osten) zur Uhrzeit: Aufgang 6:12, Mittag 12:36, Untergang 19:00
  // (die Spieluhr pendelt 7–19 Uhr: Morgensonne flach, abends Sonnenuntergang mit Lampen an; Nacht über setHour)
  static sunAt(h) {
    const d = h - 6.2, el = d >= 0 && d <= 12.8 ? 50 * Math.sin(Math.PI * d / 12.8) : -30 * Math.sin(Math.PI * (((d - 12.8) % 24 + 24) % 24) / 11.2);
    return { el, az: Math.max(-110, Math.min(110, (h - 12.6) / 6.4 * 90)) };
  }
  // ---------- pro Bild ----------
  frame(dt) {
    const app = this.app, U = this.U, sun = this.sun, W = app.weather;
    if (this.fixed == null) {
      if (app.gfx('dayCycle') && app.started && app.eco?.hour) { this.hour = app.eco.hour(); this.tod = Math.min(1, Math.max(0, (this.hour - 6) / 14)); }   // im Spiel: Uhr der Wirtschaft (voller 24-h-Tag, wie Laden/HUD)
      else { if (app.gfx('dayCycle')) { this.cycleT += dt; this.tod = .5 + .42 * Math.sin(this.cycleT * 2 * Math.PI / 960 + Math.asin((.62 - .5) / .42)); } else this.tod = .62;   // Menü: sanftes Pendeln am Tag
        this.hour = 6 + this.tod * 14; }
    } else { this.hour = this.fixed; this.tod = (this.hour - 6) / 14; }
    const over = Math.min(1, Math.max(0, W?.cover ?? 0)), rain = W?.rainVis ?? 0;
    const { el: elD, az } = Light.sunAt(this.hour), el = elD * D2R;
    const k = sstep(8 * D2R, 36 * D2R, el), hz = sstep(-1, 5, elD);
    this.night = sstep(-2, -10, elD);
    this.lampK = this.lampOv ?? Math.max(sstep(7, 1, elD), over * .55);   // lampOv: Tests
    // Sonne bzw. (nachts) Mond als gerichtetes Licht
    const moon = elD < -2, T = U.uSunDir.value;
    if (!moon) { const th = az * D2R, e = Math.max(el, 2 * D2R); T.set(-Math.sin(th) * Math.cos(e), Math.sin(e), Math.cos(th) * Math.cos(e)).normalize(); }
    else T.set(-.35, .78, .52).normalize();
    const shadow = app.renderer.shadowMap.enabled ? 1 : .45;   // ohne Schatten schiene die Sonne durchs Dach
    if (!moon) { sun.color.setRGB(1, lerp(.55, .9, k), lerp(.3, .74, k)); sun.intensity = lerp(1.7, 3.9, k) * hz * (1 - .85 * over) * shadow; }
    else { sun.color.set('#9db4e0'); sun.intensity = .3 * sstep(-2, -9, elD) * (1 - .75 * over) * shadow; }
    if (this.hemi) {
      this.hemi.color.copy(this.hemiDay).lerp(this.hemiNight, this.night).lerp(col('#a9b2bb'), over * .5);
      this.hemi.intensity = lerp(.07, .22, k) * (1 + .5 * over * (1 - this.night)) * lerp(1, .55, this.night) + .02;
    }
    app.scene.environmentIntensity = lerp(.06, .14, k) * lerp(1, .35, this.night) + .02;
    // Augen gewöhnen sich: abends/nachts etwas mehr Belichtung (Lampen bleiben die hellsten Stellen)
    app.renderer.toneMappingExposure = .74 * lerp(1, 1.4, 1 - sstep(-8, 14, elD)) * (1 + over * .12);
    // Wolken: ziehen langsam, Bedeckung schwankt (meist klar, ab und zu Schatten); bei Regen dicht
    const t = app.fx.t, cov = .5 + .5 * Math.sin(t * .021) * Math.sin(t * .0077 + 1.3);
    U.uCloud.value.set(t * .0011, t * .0004, lerp(lerp(.15, .68, sstep(.25, .85, cov)), .2, over), .011);
    if (this.cloudOv) U.uCloud.value.copy(this.cloudOv);   // Tests: feste Wolkenlage
    U.uSunCol.value.set(sun.color.r, sun.color.g, sun.color.b).multiplyScalar(sun.intensity / Math.PI);
    const ai = (this.hemi?.intensity || .3) / Math.PI * 1.1; U.uAmb.value.set(ai * .95, ai * .97, ai * 1.05);
    U.uLampK.value = this.lampK;
    // vorberechnetes indirektes Licht: gi.js liest Sonne/Himmel/Lampen selbst aus diesem Modul (Automatik inkl. Nacht);
    // setDay(k) wäre eine feste Vorgabe und würde die Automatik abschalten – daher hier nicht aufrufen
    // Himmel/Nebel
    this._skyColors(elD, over, T, moon, sun);
    // Sonne + Schattenkamera auf Halle und Hof ausrichten (Ausschnitt gerastert gegen Flimmern)
    this._fitShadow(T);
    if (sun.shadow.map) { U.tShadow.value = sun.shadow.map.texture; U.uShadowOn.value = app.renderer.shadowMap.enabled ? 1 : 0; U.uShadowSize.value.set(sun.shadow.mapSize.x, sun.shadow.mapSize.y); U.uShadowMat.value = sun.shadow.matrix; }
    else U.uShadowOn.value = 0;
    // Strahlen/Staub: tiefere Sonne → sichtbarer; nachts/bedeckt aus
    const sunVis = !moon && sun.intensity > .05;
    if (this.rays) { this.rays.material.uniforms.uRayK.value = lerp(.05, .032, k); this.rays.visible = this.raysOn && sunVis; }
    if (this.motes) { this.motes.material.uniforms.uMoteK.value = lerp(1.4, .85, k); this.motes.visible = this.raysOn && sunVis; this.px.value = app.renderer.getDrawingBufferSize(this._v2 || (this._v2 = new THREE.Vector2())).y / (2 * Math.tan(app.camera.fov * D2R / 2)); }
    const dim = 1 - k * .7;
    for (const c of this.cones) { const L = c.userData.L; c.material.uniforms.uK.value = .028 * dim * (L.intensity / (L.userData.base || 1)); }
    for (const c of this.yardCones) { c.visible = this.raysOn && this.lampK > .02; c.material.uniforms.uK.value = .045 * this.lampK * (1 + rain * 1.5); }
    // Außenlampen + Leuchtflächen
    if ((this._ot = (this._ot || 0) - dt) <= 0) { this._ot = .5; this._outdoorPick(); }
    this._nightMats(dt);
    this._hazeFrame(dt, k, over, rain);
  }
  _skyColors(elD, over, T, moon, sun) {
    const app = this.app, s = this.sky; if (!s) return;
    let i = 0; while (i < SKY.length - 2 && elD > SKY[i + 1][0]) i++;
    const a = SKY[i], b = SKY[i + 1], f = Math.min(1, Math.max(0, (elD - a[0]) / (b[0] - a[0])));
    const bright = .07 + .93 * sstep(-9, 12, elD);
    for (const [j, key] of [[1, 'top'], [2, 'mid'], [3, 'bot']]) s[key].value.copy(a[j]).lerp(b[j], f).lerp(GREY[j - 1].clone().multiplyScalar(bright), over * .88);
    s.uGlow.value.copy(a[4]).lerp(b[4], f).lerp(this._gc || (this._gc = col('#2a2a33')), over * .6).multiplyScalar(1 + over * .3);
    s.uNight.value = this.night; s.uOver.value = over;
    s.uSunV.value.copy(T);
    if (moon) { s.uSunC.value.set(.5, .58, .75).multiplyScalar(.5 * sstep(-2, -9, elD)); s.uDisc.value = 3; }
    else { s.uSunC.value.setRGB(sun.color.r, sun.color.g, sun.color.b).multiplyScalar(sstep(-3, 4, elD) * 1.1); s.uDisc.value = 22; }
    const fog = app.scene.fog;
    if (fog) { fog.color.copy(s.mid.value).lerp(s.bot.value, .5); const r = app.weather?.rainVis ?? 0; fog.near = lerp(70, 18, r); fog.far = lerp(220, 120, r); }
    this.U.uSkyTop.value.set(s.top.value.r, s.top.value.g, s.top.value.b);
    this.U.uSkyHor.value.set(s.mid.value.r, s.mid.value.g, s.mid.value.b).lerp(this.U.uSkyTop.value, .25);
  }
  // Leuchtflächen: Laternenköpfe, Fenster der Nachbarhäuser, Neon nachts heller; Neon flackert selten kurz
  _nightMats(dt) {
    const k = this.lampK;
    if (!this.flick && Math.random() < dt / 40) { const n = this.nightMats.filter(x => x.neon); if (n.length) this.flick = { x: n[Math.floor(Math.random() * n.length)], t: .25 + Math.random() * .6, sw: 0, v: 1 }; }
    if (this.flick) { const F = this.flick; F.t -= dt; F.sw -= dt; if (F.sw <= 0) { F.sw = .04 + Math.random() * .09; F.v = Math.random() < .5 ? .08 + Math.random() * .2 : 1; } if (F.t <= 0) this.flick = null; }
    for (const x of this.nightMats) x.m.emissiveIntensity = lerp(x.day, x.night, k) * (this.flick?.x === x ? this.flick.v : 1);
  }
  _hazeFrame(dt, k, over, rain) {
    const app = this.app, H = this.haze; if (!H) return;
    H.visible = !!this.hazeOn && app.fx.soft;
    if (!H.visible) return;
    if ((this._hl = (this._hl || 0) - dt) <= 0) { this._hl = 1; this._hazeLamps(); }
    const u = this.hazeU; u.uInvProj.value.copy(app.camera.projectionMatrixInverse);
    // Grundfarbe des Dunsts: Tageslicht durch Fenster (warm-grau), nachts fast nur Lampen; Labor violett
    const day = lerp(.012, .03, k) * (1 - this.night * .8) * (1 - over * .3) + .004;
    u.uBCol.value[0].set(day * 1.05, day, day * .9); u.uBCol.value[1].set(day, day * .97, day * .9); u.uBCol.value[2].set(.012, .007, .018);
    let n = 0;
    for (const h of this.hazeL) {
      const L = h.L; if (!L.visible || L.intensity <= 0 || !L.parent) continue;
      const kk = .1 * L.intensity * (L.isSpotLight ? .25 : 1);
      u.uHP.value[n].set(h.p.x, h.p.y, h.p.z, h.b); u.uHC.value[n].set(L.color.r * kk, L.color.g * kk, L.color.b * kk); n++;
    }
    u.uHN.value = n;
    u.uOutK.value = this.lampK > .02 ? (.003 + rain * .009) * .35 * this.lampK : 0;
  }
  _fitShadow(T) {
    const sun = this.sun, cam = sun.shadow.camera, C = this._c || (this._c = new THREE.Vector3(2, 2, 0));
    sun.target.position.copy(C); sun.position.copy(C).addScaledVector(T, 70); sun.target.updateMatrixWorld(); sun.updateMatrixWorld();
    // Bereich: Halle 1+2 und Hof bis zur Straße
    const m = new THREE.Matrix4().lookAt(sun.position, sun.target.position, new THREE.Vector3(0, 1, 0)), inv = m.clone().transpose();
    let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
    const v = new THREE.Vector3();
    for (const x of [-42, 44]) for (const y of [-.5, 12.5]) for (const z of [-24, 24]) { v.set(x, y, z).sub(sun.position).applyMatrix4(inv); x0 = Math.min(x0, v.x); x1 = Math.max(x1, v.x); y0 = Math.min(y0, v.y); y1 = Math.max(y1, v.y); }
    const q = 4, tx = (Math.ceil((x1 - x0) / q) * q) / sun.shadow.mapSize.x;
    const cx = Math.round((x0 + x1) / 2 / tx) * tx, cy = Math.round((y0 + y1) / 2 / tx) * tx, hw = Math.ceil((x1 - x0) / 2 / q) * q, hh = Math.ceil((y1 - y0) / 2 / q) * q;
    cam.left = cx - hw; cam.right = cx + hw; cam.bottom = cy - hh; cam.top = cy + hh; cam.near = 10; cam.far = 140; cam.updateProjectionMatrix();
  }
}

// zusammenhängende Teilflächen eines Meshes → Bounding-Boxen (Fenster einzeln)
function islands(geo, m, v) {
  const pos = geo.getAttribute('position'), n = pos.count, idx = geo.index ? geo.index.array : null;
  const key = new Map(), id = new Int32Array(n), par = [];
  for (let i = 0; i < n; i++) { const k = `${Math.round(pos.getX(i) * 500)},${Math.round(pos.getY(i) * 500)},${Math.round(pos.getZ(i) * 500)}`; let j = key.get(k); if (j === undefined) { j = par.length; par.push(j); key.set(k, j); } id[i] = j; }
  const f = x => { while (par[x] !== x) { par[x] = par[par[x]]; x = par[x]; } return x; };
  const tri = idx ? idx.length : n;
  for (let t = 0; t < tri; t += 3) { const a = f(id[idx ? idx[t] : t]), b = f(id[idx ? idx[t + 1] : t + 1]), c = f(id[idx ? idx[t + 2] : t + 2]); par[b] = a; par[f(c)] = a; }
  const boxes = new Map();
  for (let i = 0; i < n; i++) { const r = f(id[i]); if (!boxes.has(r)) boxes.set(r, new THREE.Box3()); boxes.get(r).expandByPoint(v.fromBufferAttribute(pos, i).applyMatrix4(m)); }
  return [...boxes.values()];
}
