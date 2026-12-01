// Licht & Atmosphäre: Sonnenstand mit Tageszeit-Verlauf, Wolkenschatten auf dem Sonnenlicht, schummrige Hallenbeleuchtung
// (warme Lichtpfützen, dunkle Ecken), sichtbare Sonnenstrahlen durch Fenster/Oberlichter/offene Tore mit Staub im Licht,
// Lichtkegel unter den Strahlern. Strahlen und Staub prüfen die Schattenkarte der Sonne → Rolltor zu, Lkw davor, Wolke drüber = kein Strahl.
// Modul (app.use): init · frame(dt) (läuft auch im Menü) · applySettings() · setTime(x 0..1, Morgen→Abend) · tod
import * as THREE from 'three';
import * as A from './assets.js';
import { GLSL, GLSL_FS, noiseTex } from './fx.js';

const D2R = Math.PI / 180;
const HALL = { x0: -16.05, x1: 16.05, z0: -11.05, z1: 11.05 };   // Innenraum (Strahlen enden an Boden/Wänden)
const lerp = (a, b, k) => a + (b - a) * k, sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// ---------- Wolkenschatten auf allen Oberflächen (nur das Sonnenlicht) ----------
const CLOUD_FN = /* glsl */`
varying vec3 vCcW; uniform sampler2D tCloud; uniform vec4 uCloud; uniform vec3 uSunDir;
float ccCloudM(vec3 wp) { vec2 p = (wp.xz - uSunDir.xz / max(.08, uSunDir.y) * wp.y) * uCloud.w + uCloud.xy;
  float n = texture2D(tCloud, p).r * .7 + texture2D(tCloud, p * 2.3 + .37).g * .3; return 1. - uCloud.z * smoothstep(.38, .62, n); }
`;
export function cloudShader(sh, U) {
  sh.uniforms.tCloud = U.tCloud; sh.uniforms.uCloud = U.uCloud; sh.uniforms.uSunDir = U.uSunDir;
  sh.vertexShader = 'varying vec3 vCcW;\n' + sh.vertexShader.replace('#include <worldpos_vertex>', `#include <worldpos_vertex>
    { vec4 cw = vec4(transformed, 1.);
    #ifdef USE_INSTANCING
      cw = instanceMatrix * cw;
    #endif
      vCcW = (modelMatrix * cw).xyz; }`);
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + CLOUD_FN)
    .replace('#include <lights_fragment_begin>', THREE.ShaderChunk.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', 'getDirectionalLightInfo( directionalLight, directLight ); directLight.color *= ccCloudM(vCcW);'));
}
export function patchMaterial(m, U) {
  if (m.userData.ccCloud || !(m.isMeshStandardMaterial || m.isMeshLambertMaterial || m.isMeshPhongMaterial)) return;
  m.userData.ccCloud = true;
  const prev = m.onBeforeCompile && m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile ? m.onBeforeCompile : null;
  m.onBeforeCompile = (sh, r) => { prev?.(sh, r); cloudShader(sh, U); };
  const pk = m.customProgramCacheKey.bind(m); m.customProgramCacheKey = () => pk() + '|ccCloud1'; m.needsUpdate = true;
}

// ---------- Sonnenstrahlen (Prismen aus Fensterflächen, Länge im Shader aus dem Sonnenstand) ----------
const HIT = /* glsl */`
uniform vec4 uBox;
float ccHit(vec3 c, vec3 T) {
  float t = 60.;
  if (T.y < -1e-3) t = min(t, (c.y - .02) / -T.y);
  if (T.x > 1e-3) t = min(t, (uBox.y - c.x) / T.x); else if (T.x < -1e-3) t = min(t, (uBox.x - c.x) / T.x);
  if (T.z > 1e-3) t = min(t, (uBox.w - c.z) / T.z); else if (T.z < -1e-3) t = min(t, (uBox.z - c.z) / T.z);
  return max(t, 0.);
}`;
const RAY_VS = /* glsl */`
attribute vec3 aC, aMid, aN; attribute float aEnd, aU;
varying vec3 vW, vMid; varying float vS, vU, vZ, vCl, vOn;
${GLSL}
${HIT}
void main() {
  vec3 T = -uSunDir; float f = dot(aN, T);
  float len = f > .03 ? ccHit(aC, T) : 0.;
  vec3 wp = aC + T * len * aEnd;
  vW = wp; vMid = aMid; vS = aEnd; vU = aU; vOn = smoothstep(.03, .15, f) * smoothstep(.0, 2., len);
  vCl = ccCloud(aMid);
  vec4 mv = viewMatrix * vec4(wp, 1.); vZ = -mv.z;
  gl_Position = projectionMatrix * mv;
}`;
const RAY_FS = /* glsl */`
uniform float uRayK;
varying vec3 vW, vMid; varying float vS, vU, vZ, vCl, vOn;
${GLSL_FS}
void main() {
  if (vOn < .01) discard;
  vec3 T = -uSunDir, V = normalize(cameraPosition - vW);
  vec3 cr = cross(dFdx(vW), dFdy(vW)); float cl = length(cr);
  float fres = cl > 1e-14 ? smoothstep(.0, .6, abs(dot(cr / cl, V))) : 0.;
  float edge = smoothstep(.0, .3, vU) * smoothstep(1., .7, vU);
  float fall = pow(clamp(1. - vS, 0., 1.), 1.35) * smoothstep(.0, .06, vS);
  if (fres * edge * fall * vCl < .02) discard;   // billige Tests zuerst
  vec3 ax = vMid + T * dot(vW - vMid, T);
  float lit = ccShadow2(ax + (vW - ax) * .72 + T * .12, 2.5);
  if (lit < .01) discard;
  float phase = 1. + 2.2 * pow(max(0., dot(V, T)), 6.);
  float n = texture2D(tNoise, vW.xz * .09 + vW.y * .05 + vec2(uTime * .006, uTime * .004)).r;
  float dust = .55 + .9 * n;
  float a = uRayK * vOn * lit * fres * edge * fall * phase * dust * vCl * ccSoft(vZ, .6) * smoothstep(.3, 1.5, vZ);
  gl_FragColor = vec4(uSunCol * max(a, 0.), 0.);
}`;
// Staub im Licht: Punkte treiben langsam im Strahl, leuchten nur, wo Sonne ist
const MOTE_VS = /* glsl */`
attribute vec3 aC0, aE1, aE2, aN, aR; attribute float aSz;
uniform float uPx;
varying float vB, vZ;
${GLSL}
${HIT}
void main() {
  vec3 T = -uSunDir; float f = dot(aN, T);
  float a = fract(aR.x + uTime * .0035 * (aR.z - .5)), b = fract(aR.y + uTime * .0027 * (aR.x - .5));
  vec3 st = aC0 + aE1 * a + aE2 * b;
  float len = f > .03 ? ccHit(st, T) : 0.;
  float c = fract(aR.z * 7.13 + uTime * .008 * (.4 + aR.x));
  vec3 wob = vec3(sin(uTime * .31 + aR.x * 30.), sin(uTime * .23 + aR.y * 20.) * .6, cos(uTime * .27 + aR.z * 25.)) * .09;
  vec3 wp = st + T * len * c + wob;
  float ends = smoothstep(.0, .08, a) * smoothstep(1., .92, a) * smoothstep(.0, .08, b) * smoothstep(1., .92, b) * smoothstep(.0, .06, c) * smoothstep(1., .75, c);
  float tw = .45 + .55 * pow(.5 + .5 * sin(uTime * (1.5 + aR.y * 3.) + aR.x * 60.), 3.);
  vB = smoothstep(.03, .12, f) * ends * tw * ccShadow(wp, 1.) * ccCloud(wp);
  vec4 mv = viewMatrix * vec4(wp, 1.); vZ = -mv.z;
  gl_PointSize = vB > .01 ? clamp(aSz * uPx / vZ, 1.5, 7.) : 0.;
  gl_Position = projectionMatrix * mv;
}`;
const MOTE_FS = /* glsl */`
uniform float uMoteK;
varying float vB, vZ;
${GLSL_FS}
void main() {
  vec2 c = gl_PointCoord * 2. - 1.; float r = dot(c, c); if (r > 1.) discard;
  float a = (1. - r) * (1. - r) * vB * uMoteK * ccSoft(vZ, .05) * smoothstep(.2, .8, vZ);
  gl_FragColor = vec4(uSunCol * a, 0.);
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

export class Light {
  constructor() { this.name = 'light'; this.tod = .62; this.cycleT = 0; this.fixed = null; this.windows = []; this.cones = []; }
  init(app) {
    this.app = app; const { scene, world, fx } = app; this.U = fx.U;
    this.U.tCloud.value = noiseTex(256, 11, 3, 3.2);   // kontrastreich: klare Wolkenränder
    this.sun = world.sun; scene.traverse(o => { if (o.isHemisphereLight) this.hemi = o; });
    this.sky = world.sky?.material?.uniforms;
    this.skyBase = this.sky ? { top: this.sky.top.value.clone(), mid: this.sky.mid.value.clone(), bot: this.sky.bot.value.clone() } : null;
    this._mood();
    this._findWindows();
    this._buildRays(); this._buildMotes(); this._buildCones();
    this.patchAll();
    this.applySettings();
    this.frame(0);
  }
  // alle Materialien (auch später geladene) mit Wolkenschatten versehen
  patchAll() { for (const m of A.allMaterials()) patchMaterial(m, this.U); this.app.scene.traverse(o => { if (o.isMesh) for (const m of [].concat(o.material)) patchMaterial(m, this.U); }); }
  refresh() { this.patchAll(); }
  // ---------- Stimmung: weniger Grundlicht, warme Pfützen unter den Lampen ----------
  _mood() {
    const { scene, world } = this.app;
    for (const L of world.lights) scene.remove(L);
    world.lights.length = 0;
    const add = L => { scene.add(L); world.lights.push(L); if (L.target) scene.add(L.target); return L; };
    const sp = world.spots, want = ['light_hall_1', 'light_hall_2', 'light_hall_3', 'light_hall_4', 'light_hall_5', 'light_hall_6', 'light_pad', 'light_racks', 'light_pack', 'light_office'];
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
    // Lampen-Leuchtflächen etwas heller → weicher Bloom
    for (const m of A.allMaterials()) if (m.name === 'light_warm' || m.name === 'hall_exit' || m.name === 'hall_red_lamp') m.emissiveIntensity = Math.max(m.emissiveIntensity, m.name === 'light_warm' ? 2.6 : 1.8);
    const sun = this.sun; sun.shadow.bias = -.00025; sun.shadow.normalBias = .035;
  }
  // ---------- Fensterflächen aus dem glass-Material der Halle ----------
  _findWindows() {
    const r = A.tpl('hall'), out = this.windows; out.length = 0;
    const add = (c0, e1, e2, n, kind, extra = {}) => out.push({ c0, e1, e2, n, kind, mid: c0.clone().addScaledVector(e1, .5).addScaledVector(e2, .5), area: e1.length() * e2.length(), ...extra });
    if (r) {
      r.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(r.matrixWorld).invert(), m = new THREE.Matrix4(), v = new THREE.Vector3();
      r.traverse(o => {
        if (!o.isMesh || (Array.isArray(o.material) ? o.material[0] : o.material).name !== 'glass') return;
        if (!/shell|roof/.test(o.name)) return;
        m.multiplyMatrices(inv, o.matrixWorld);
        for (const bb of islands(o.geometry, m, v)) {
          const s = bb.getSize(new THREE.Vector3()), c = bb.getCenter(new THREE.Vector3());
          if (c.x < HALL.x0 - .5 || c.x > HALL.x1 + .5 || c.z < HALL.z0 - .5 || c.z > HALL.z1 + .5) continue;
          if (s.y < .5 && c.y > 6) {   // Oberlicht (leicht schräg → waagrecht knapp darunter)
            if (s.x * s.z < 1) continue;
            add(new THREE.Vector3(bb.min.x + .05, bb.min.y - .06, bb.min.z + .05), new THREE.Vector3(s.x - .1, 0, 0), new THREE.Vector3(0, 0, s.z - .1), new THREE.Vector3(0, -1, 0), 'sky');
          } else if (s.z < .2 && s.x * s.y > 1) {   // Nord-/Südwand
            const n = new THREE.Vector3(0, 0, -Math.sign(c.z)); if (n.z < 0 && c.z < 0) continue;
            if (n.z > 0) continue;   // Nordfenster bekommen nie Sonne (Sonne steht im Süden)
            add(new THREE.Vector3(bb.min.x + .04, bb.min.y + .04, c.z), new THREE.Vector3(s.x - .08, 0, 0), new THREE.Vector3(0, s.y - .08, 0), n, 'wall');
          }
          // Westwand: grenzt an Halle 2 (überdacht) → keine Sonne
        }
      });
    }
    // offene Rolltore als Lichtöffnungen (Rolltor/Lkw werfen Schatten → Strahl verschwindet beim Schließen von selbst)
    for (let i = 1; i <= 3; i++) {
      const s = this.app.world.spots['spot_shutter_' + i]; if (!s) continue;
      add(new THREE.Vector3(s.p.x + .55, .02, s.p.z - 1.75), new THREE.Vector3(0, 0, 3.5), new THREE.Vector3(0, s.p.y - .05, 0), new THREE.Vector3(-1, 0, 0), 'door', { dock: i - 1 });
    }
  }
  _buildRays() {
    const pos = [], aC = [], aMid = [], aN = [], aEnd = [], aU = [], idx = [];
    for (const w of this.windows) {
      const cs = [w.c0.clone(), w.c0.clone().add(w.e1), w.c0.clone().add(w.e1).add(w.e2), w.c0.clone().add(w.e2)];
      for (let f = 0; f < 4; f++) {
        const a = cs[f], b = cs[(f + 1) % 4], base = aEnd.length;
        for (const [p, e, u] of [[a, 0, 0], [b, 0, 1], [a, 1, 0], [b, 1, 1]]) { pos.push(p.x, p.y, p.z); aC.push(p.x, p.y, p.z); aMid.push(w.mid.x, w.mid.y, w.mid.z); aN.push(w.n.x, w.n.y, w.n.z); aEnd.push(e); aU.push(u); }
        idx.push(base, base + 1, base + 3, base, base + 3, base + 2);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('aC', new THREE.Float32BufferAttribute(aC, 3));
    g.setAttribute('aMid', new THREE.Float32BufferAttribute(aMid, 3)); g.setAttribute('aN', new THREE.Float32BufferAttribute(aN, 3));
    g.setAttribute('aEnd', new THREE.Float32BufferAttribute(aEnd, 1)); g.setAttribute('aU', new THREE.Float32BufferAttribute(aU, 1)); g.setIndex(idx);
    this.box = { value: new THREE.Vector4(HALL.x0, HALL.x1 + .6, HALL.z0, HALL.z1) };
    const m = this.app.fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...this.U, uBox: this.box, uRayK: { value: .05 } }, vertexShader: RAY_VS, fragmentShader: RAY_FS,
      transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
    this.rays = new THREE.Mesh(g, m); this.rays.frustumCulled = false; this.rays.renderOrder = 1; this.app.fx.scene2.add(this.rays);
  }
  _buildMotes() {
    const q = this.app.settings.quality, per = q === 'high' ? 16 : 9;
    const A_ = { aC0: [], aE1: [], aE2: [], aN: [], aR: [], aSz: [] }, pos = [];
    for (const w of this.windows) {
      const n = Math.round(w.area * per * (w.kind === 'door' ? .55 : 1));
      for (let i = 0; i < n; i++) {
        A_.aC0.push(w.c0.x, w.c0.y, w.c0.z); A_.aE1.push(w.e1.x, w.e1.y, w.e1.z); A_.aE2.push(w.e2.x, w.e2.y, w.e2.z); A_.aN.push(w.n.x, w.n.y, w.n.z);
        A_.aR.push(Math.random(), Math.random(), Math.random()); A_.aSz.push(.012 + Math.random() ** 3 * .03); pos.push(0, 0, 0);
      }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    for (const [k, v] of Object.entries(A_)) g.setAttribute(k, new THREE.Float32BufferAttribute(v, k === 'aSz' ? 1 : 3));
    this.px = { value: 600 };
    const m = this.app.fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...this.U, uBox: this.box, uPx: this.px, uMoteK: { value: 1.6 } }, vertexShader: MOTE_VS, fragmentShader: MOTE_FS,
      transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
    if (this.motes) { this.app.fx.scene2.remove(this.motes); this.motes.geometry.dispose(); }
    this.motes = new THREE.Points(g, m); this.motes.frustumCulled = false; this.motes.renderOrder = 2; this.app.fx.scene2.add(this.motes); this.motesQ = q;
  }
  _buildCones() {
    for (const L of this.app.world.lights) {
      if (!L.isSpotLight) continue;
      const h = L.position.distanceTo(L.target.position), r = Math.tan(L.angle) * h * .9;
      const g = new THREE.CylinderGeometry(.12, r, h, 28, 1, true); g.translate(0, -h / 2, 0);
      const m = this.app.fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...this.U, uCol: { value: new THREE.Vector3(L.color.r, L.color.g, L.color.b) }, uK: { value: .05 } }, vertexShader: CONE_VS, fragmentShader: CONE_FS,
        transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
      const c = new THREE.Mesh(g, m); c.position.copy(L.position); c.lookAt(L.target.position); c.rotateX(-Math.PI / 2); c.renderOrder = 1;
      c.userData.L = L; this.cones.push(c); this.app.fx.scene2.add(c);
    }
  }
  applySettings() {
    const on = this.app.gfx('rays');
    if (this.rays) this.rays.visible = on; if (this.motes) this.motes.visible = on;
    for (const c of this.cones) c.visible = on;
    if (this.motes && this.motesQ !== this.app.settings.quality) this._buildMotes(), this.motes.visible = on;
    this.patchAll();
  }
  // Tageszeit setzen (0 = Morgen/Osten, .5 = Mittag/Süden, 1 = Abend/Westen); fest = ohne Verlauf
  setTime(x, fixed = true) { this.tod = Math.min(1, Math.max(0, x)); this.fixed = fixed ? this.tod : null; this.frame(0); }
  // ---------- pro Bild ----------
  frame(dt) {
    const app = this.app, U = this.U, sun = this.sun;
    if (this.fixed == null) { if (app.gfx('dayCycle')) { this.cycleT += dt; this.tod = app.started && app.eco?.tod ? app.eco.tod() : .5 + .42 * Math.sin(this.cycleT * 2 * Math.PI / 960 + Math.asin((.62 - .5) / .42)); } else this.tod = .62; }   // im Spiel: Uhr der Wirtschaft (eco.tod, wie Laden/HUD)
    const th = (this.tod * 2 - 1) * 75 * D2R, el = (8 + 34 * Math.pow(Math.cos(th), 1.4)) * D2R;
    const T = U.uSunDir.value.set(-Math.sin(th) * Math.cos(el), Math.sin(el), Math.cos(th) * Math.cos(el)).normalize();
    const k = sstep(8 * D2R, 36 * D2R, el);
    // Farbe/Stärke: tief = Bernstein, hoch = warmweiß
    sun.color.setRGB(1, lerp(.6, .9, k), lerp(.32, .74, k));
    sun.intensity = lerp(1.7, 3.9, k) * (app.renderer.shadowMap.enabled ? 1 : .45);   // ohne Schatten schiene die Sonne durchs Dach
    if (this.hemi) this.hemi.intensity = lerp(.07, .22, k);
    app.scene.environmentIntensity = lerp(.06, .14, k);
    // Wolken: ziehen langsam, Bedeckung schwankt (meist klar, ab und zu Schatten)
    const t = app.fx.t, cov = .5 + .5 * Math.sin(t * .021) * Math.sin(t * .0077 + 1.3);
    U.uCloud.value.set(t * .0011, t * .0004, lerp(.15, .68, sstep(.25, .85, cov)), .011);
    if (this.cloudOv) U.uCloud.value.copy(this.cloudOv);   // Tests: feste Wolkenlage
    U.uSunCol.value.set(sun.color.r, sun.color.g, sun.color.b).multiplyScalar(sun.intensity / Math.PI);
    const ai = (this.hemi?.intensity || .3) / Math.PI * 1.1; U.uAmb.value.set(ai * .95, ai * .97, ai * 1.05);
    // Himmel/Nebel mitfärben
    if (this.sky && this.skyBase) {
      const warm = 1 - k;
      this.sky.mid.value.copy(this.skyBase.mid).lerp(new THREE.Color('#f0c79c'), warm * .6);
      this.sky.bot.value.copy(this.skyBase.bot).lerp(new THREE.Color('#f3c391'), warm * .7);
      this.sky.top.value.copy(this.skyBase.top).lerp(new THREE.Color('#3f6fb0'), warm * .4);
      app.scene.fog?.color.copy(this.sky.mid.value).lerp(this.sky.bot.value, .5);
    }
    // Sonne + Schattenkamera auf Halle und Hof ausrichten (Ausschnitt gerastert gegen Flimmern)
    this._fitShadow(T);
    if (sun.shadow.map) { U.tShadow.value = sun.shadow.map.texture; U.uShadowOn.value = app.renderer.shadowMap.enabled ? 1 : 0; U.uShadowSize.value.set(sun.shadow.mapSize.x, sun.shadow.mapSize.y); U.uShadowMat.value = sun.shadow.matrix; }
    else U.uShadowOn.value = 0;
    // Strahlen-/Staubstärke: tiefere Sonne → sichtbarer
    const ray = lerp(.09, .055, k);
    if (this.rays) this.rays.material.uniforms.uRayK.value = ray;
    if (this.motes) { this.motes.material.uniforms.uMoteK.value = lerp(1.3, .8, k); this.px.value = app.renderer.getDrawingBufferSize(this._v2 || (this._v2 = new THREE.Vector2())).y / (2 * Math.tan(app.camera.fov * D2R / 2)); }
    const night = 1 - k * .7;
    for (const c of this.cones) { const L = c.userData.L; c.material.uniforms.uK.value = .028 * night * (L.intensity / (L.userData.base || 1)); }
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
