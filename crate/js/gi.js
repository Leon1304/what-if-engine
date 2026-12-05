// Vorberechnetes indirektes Licht (Lightmaps) für die statischen Gebäude hall/hall2/lab/shop.
// Gebacken in Blender/Cycles (crate/blender/bake_gi.py, Rahmen crate/tools/gi.mjs) in getrennte Kanäle je Datei:
//   sky (Himmel direkt + indirekt) · sun (Sonne nur indirekt) · lamp (Lampen-Bounce) · night (Außenlampen, nur hall)
// Hier werden die Kanäle je nach Tageszeit/Ausbau auf der GPU zu EINER Lightmap je Datei gemischt (Halbfloat-Puffer mit Mipmaps,
// nur wenn sich die Gewichte ändern) und als material.lightMap (uv1) auf die Lightmap-Materialien aus assets.js (giMat) gelegt.
// Echtzeit-Sonne mit Schatten und Punktlichter bleiben; die Lightmap ersetzt das flache Umgebungslicht (Hemisphere + Environment,
// Anteil gain.flat wird abgezogen) durch gebackenes, verdecktes indirektes Licht → Ecken dunkler, Farbbluten, keine Laufzeitkosten.
// Modul (app.use): init · refresh · applySettings (Grafik-Schalter app.gfx('gi')) · frame(dt)
// Gewichte kommen automatisch aus light.js (Sonnenfarbe/-stärke, hour → Himmelshelligkeit, lampK → Außenlampen, hemi/environmentIntensity)
// Schnittstelle: app.gi.setDay(k) – feste Vorgabe 0 (Abend) … 1 (Mittag), null = automatisch (Standard)
//                app.gi.gain = { sky, sun, lamp, night, flat, sat, all } (Abstimmung), app.gi.info() (Tests)
import * as THREE from 'three';
import { FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
import * as A from './assets.js';

const lerp = (a, b, k) => a + (b - a) * k;
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const CH = ['sky', 'sun', 'lamp', 'night', 'ny'];
// Sonnenstand wie light.js (Light.sunAt): Uhrzeit → Höhe (Grad); Tageslicht k (0 = tief/Abendrot, 1 = hoch)
const sunEl = h => { const d = h - 6.7; return d >= 0 && d <= 12 ? 50 * Math.sin(Math.PI * d / 12) : -30 * Math.sin(Math.PI * (((d - 12) % 24 + 24) % 24) / 12); };
export const dayK = tod => sstep(8, 36, sunEl(6 + tod * 14));
const sunRGB = (k, out = new THREE.Vector3()) => { const I = lerp(1.7, 3.9, k); return out.set(I, I * lerp(.55, .9, k), I * lerp(.3, .74, k)); };
// Mittel der drei gebackenen Sonnen (9:00, 12:42, 16:24 – bake_gi.py SUN_HOURS)
const SUN_BAKED = [9, 12.7, 16.4].reduce((s, h) => s.add(sunRGB(sstep(8, 36, sunEl(h)))), new THREE.Vector3()).multiplyScalar(1 / 3);

const VS = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const FS = /* glsl */`
uniform sampler2D tSky, tSun, tLamp, tNight, tNy; uniform vec3 kSky, kSun, kLamp, kNight, uHemiSky, uHemiGround; uniform float uEnv, uSat; varying vec2 vUv;
void main() {
  vec3 c = texture2D(tSky, vUv).rgb * kSky + texture2D(tSun, vUv).rgb * kSun + texture2D(tLamp, vUv).rgb * kLamp + texture2D(tNight, vUv).rgb * kNight;
  // Farbbluten dosiert (rote Wände/warme Lampen sollen den grauen Boden nur leicht färben)
  c = mix(vec3(dot(c, vec3(.2126, .7152, .0722))), c, uSat);
  // flaches Himmelslicht (HemisphereLight) hier abziehen: auf Lightmap-Flächen ersetzt das gebackene, verdeckte Himmelslicht das flache
  // (sonst blieben Ecken/Innenräume gleich hell). Gewicht nach Flächenrichtung (Stellvertreter-Normale, 1 Boden … 0 Decke) wie three.js.
  // ebenso den diffusen Anteil der Umgebungs-Map (RoomEnvironment, gemessen: Boden 5,10 · Wand 4,64 · Decke 2,19 je Stärke 1)
  float w = texture2D(tNy, vUv).r;
  c -= mix(uHemiGround, uHemiSky, w) + uEnv * (w < .5 ? mix(2.19, 4.64, w * 2.) : mix(4.64, 5.10, w * 2. - 1.));
  gl_FragColor = vec4(c, 1.);
}`;

export class GI {
  constructor() {
    this.name = 'gi'; this.files = {}; this.on = true; this.day = null; this.ready = false;
    // Stärken der Kanäle (Abstimmung mit Echtzeit-Sonne/Punktlichtern; sky/sun/lamp/night × gebackene Einheit)
    this.gain = { sky: .55, sun: 1.2, lamp: .6, night: 1, flat: .85, sat: .45, all: 1 };   // flat: Anteil des flachen Himmelslichts, der abgezogen wird
  }
  init(app) {
    this.app = app; app.gi = this; this.on = app.gfx('gi');
    this.black = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); this.black.needsUpdate = true;
    this._load().catch(e => console.warn('[gi] keine Lightmaps:', e.message));
  }
  async _load() {
    const v = window.__CC_BUILD || 1, r = await fetch(`assets/gi.json?v=${v}`); if (!r.ok) throw new Error('gi.json fehlt');
    const man = await r.json(), loader = new THREE.TextureLoader();
    await Promise.all(Object.entries(man.files || {}).map(async ([f, d]) => {
      const F = this._file(f, d.res);
      await Promise.all(CH.map(async ch => {
        const m = d.maps?.[ch]; if (!m) return;
        const t = await loader.loadAsync(`assets/${m.file}?v=${v}`);
        t.flipY = false; t.colorSpace = ch === 'ny' ? THREE.NoColorSpace : THREE.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = t.magFilter = THREE.LinearFilter;
        F.tex[ch] = t; F.scale[ch] = m.scale * Math.PI * (d.gain?.[ch] ?? 1);   // gebackener Wert × π = Bestrahlungsstärke in three.js
        F.mat.uniforms['t' + ch[0].toUpperCase() + ch.slice(1)].value = t;
      }));
      F.loaded = true; F.key = '';
    }));
    this.ready = true; this._assign(true);
  }
  // Mischpuffer je Datei (Halbfloat, Mipmaps gegen Flimmern in der Ferne)
  _file(f, res) {
    if (this.files[f]) return this.files[f];
    const rt = new THREE.WebGLRenderTarget(res, res, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, depthBuffer: false });
    rt.texture.channel = 1;   // uv1 (TEXCOORD_1)
    rt.texture.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
    const uniforms = { uHemiSky: { value: new THREE.Vector3() }, uHemiGround: { value: new THREE.Vector3() }, uEnv: { value: 0 }, uSat: { value: 1 } }; for (const ch of CH) { uniforms['t' + ch[0].toUpperCase() + ch.slice(1)] = { value: this.black }; uniforms['k' + ch[0].toUpperCase() + ch.slice(1)] = { value: new THREE.Vector3() }; }
    const mat = new THREE.ShaderMaterial({ uniforms, vertexShader: VS, fragmentShader: FS, depthTest: false, depthWrite: false });
    const F = this.files[f] = { f, rt, mat, quad: new FullScreenQuad(mat), tex: {}, scale: {}, loaded: false, key: null };
    return F;
  }
  // Lightmap auf alle Lightmap-Materialien (auch später gebaute: Labor, Laden) legen
  _assign(force = false) {
    const on = this.on && this.ready;
    for (const m of A.giMaterials()) {
      const F = on ? this.files[m.userData.gi] : null, want = F?.loaded ? F.rt.texture : null;
      if (m.lightMap === want && !force) continue;
      if (m.lightMap !== want) { m.lightMap = want; m.needsUpdate = true; }
      m.lightMapIntensity = this.gain.all;
    }
    this.nMats = A.giMaterials().length;
  }
  refresh() { this._assign(); }
  applySettings() { const on = this.app.gfx('gi'); if (on !== this.on) { this.on = on; this._assign(true); } }
  setDay(k) { this.day = k == null ? null : Math.min(1, Math.max(0, k)); }
  // Ist ein Gebäudeteil mit Lampen eingeschaltet? (Lampen-Kanal)
  _lampOn(f) {
    const a = this.app;
    if (f === 'hall2') return a.zones?.h2open ? 1 : 0;
    if (f === 'lab') return a.lab?.lights?.some(L => L.userData.want) || a.lab?.avail?.() ? 1 : 0;
    if (f === 'shop') return a.shop?.lights?.some(L => L.userData.want) || a.eco?.has?.('shop') ? 1 : 0;
    return 1;
  }
  // Gewichte aus dem Licht-Modul (light.js: Sonne, Himmelshelligkeit, Außenlampen lampK, Bewölkung) – sonst aus der Tageszeit
  _weights() {
    const L = this.app.light, W = this.app.weather, R = this.app.renderer, sun = this._s || (this._s = new THREE.Vector3());
    if (this.day != null || !L?.sun) {   // feste Vorgabe (setDay) oder kein Licht-Modul
      const k = this.day ?? dayK(Math.min(1, Math.max(0, L?.tod ?? .62)));
      return { k, sky: lerp(.3, 1, k), sun: sunRGB(k, sun).divide(SUN_BAKED), night: Math.pow(1 - k, 1.5), over: 0 };
    }
    const el = L.constructor.sunAt ? L.constructor.sunAt(L.hour ?? 14).el : 30, k = sstep(8, 36, el), over = Math.min(1, Math.max(0, W?.cover ?? 0));
    // direkte Sonne aus light.js (ohne den Schatten-Ausgleich der niedrigen Stufe), Mond zählt nicht
    const sh = R.shadowMap.enabled ? 1 : .45, moon = el < -2, I = moon ? 0 : L.sun.intensity / sh;
    sun.set(L.sun.color.r * I, L.sun.color.g * I, L.sun.color.b * I).divide(SUN_BAKED);
    const sky = (.07 + .93 * sstep(-9, 12, el)) * lerp(.3, 1, k) * (1 + .35 * over);   // Himmelslicht: dämmert mit der Sonne, bedeckt etwas heller/diffuser
    return { k, sky, sun, night: L.lampK ?? Math.pow(1 - k, 1.5), over };
  }
  frame() {
    if (!this.ready || !this.on) return;
    if (A.giMaterials().length !== this.nMats) this._assign();
    const w = this._weights(), G = this.gain, R = this.app.renderer, H = this.app.light?.hemi;
    const hs = this._hs || (this._hs = new THREE.Vector3()), hg = this._hg || (this._hg = new THREE.Vector3());
    if (H) { const i = H.intensity * G.flat; hs.set(H.color.r, H.color.g, H.color.b).multiplyScalar(i); hg.set(H.groundColor.r, H.groundColor.g, H.groundColor.b).multiplyScalar(i); } else { hs.setScalar(0); hg.setScalar(0); }
    const envI = (this.app.scene.environment ? this.app.scene.environmentIntensity : 0) * G.flat;
    for (const F of Object.values(this.files)) {
      if (!F.loaded) continue;
      const lamp = this._lampOn(F.f), key = `${envI.toFixed(4)}|${hs.x.toFixed(4)}|${hs.z.toFixed(4)}|${hg.x.toFixed(4)}|${G.flat}|${w.sky.toFixed(3)}|${w.sun.x.toFixed(3)}|${w.sun.y.toFixed(3)}|${w.sun.z.toFixed(3)}|${w.night.toFixed(3)}|${lamp}|${G.sky}|${G.sun}|${G.lamp}|${G.night}|${G.sat}`;
      if (key === F.key) continue;
      F.key = key; const U = F.mat.uniforms, s = F.scale, k = w.k;
      U.kSky.value.set(1, lerp(.9, 1, k), lerp(.78, 1, k)).multiplyScalar(w.sky * G.sky * (s.sky || 0));   // abends wärmerer Himmel
      U.kSun.value.copy(w.sun).multiplyScalar(G.sun * (s.sun || 0));
      U.kLamp.value.setScalar(G.lamp * lamp * (s.lamp || 0));
      U.kNight.value.setScalar(G.night * w.night * (s.night || 0)); U.uSat.value = G.sat;
      if (F.tex.ny) { U.uHemiSky.value.copy(hs); U.uHemiGround.value.copy(hg); U.uEnv.value = envI; } else { U.uHemiSky.value.setScalar(0); U.uHemiGround.value.setScalar(0); U.uEnv.value = 0; }
      const prev = R.getRenderTarget(); R.setRenderTarget(F.rt); F.quad.render(R); R.setRenderTarget(prev);
    }
  }
  info() { return { ready: this.ready, on: this.on, files: Object.fromEntries(Object.entries(this.files).map(([f, F]) => [f, { loaded: F.loaded, res: F.rt.width, maps: Object.keys(F.tex) }])), mats: A.giMaterials().length, withMap: A.giMaterials().filter(m => m.lightMap).length }; }
}
