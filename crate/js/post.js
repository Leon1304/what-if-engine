// Nachbearbeitung je Grafikstufe: Szene (MSAA + Tiefentextur) → AO (hoch) → durchscheinende Effekte (fx.scene, weich an Geometrie)
//   → weicher Bloom nur für helle Lichter → Abschluss (AgX, Farbkorrektur, Vignette, Filmkorn, Randfarbsaum, Abblende).
// Niedrig: kein Composer, Szene + fx.scene direkt (Hardware-Tiefentest, MSAA des Canvas), keine Nachbearbeitung.
// Kantenglättung app.gfx('aa'): 'taa' (Kamera-Jitter + Reprojektion über die Tiefe, Varianz-Clipping gegen Geisterbilder; vor fx/Bloom),
//   'smaa' oder 'fxaa' (am Ende auf dem fertigen Bild). Niedrig: 'msaa' (Canvas).
// Schnittstelle (main.js): new Post(app) · setup() (nach Einstellungen) · setSize(w, h) · render() · fade (0..1, Abblende für Kamerafahrten)
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { Pass, FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
import { CopyShader } from 'three/addons/shaders/CopyShader.js';
import { FXAAShader } from 'three/addons/shaders/FXAAShader.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { SMAAPass } from 'three/addons/postprocessing/SMAAPass.js';

// Standardwerte der neuen Grafik-Schalter je Stufe (app.gfx(k) liest Einstellung, sonst diese)
export const GFX_DEF = {
  low: { post: false, rays: false, life: true, intro: true, camBob: true, dayCycle: true, gi: true, decals: true, grain: false, floorRefl: false, aa: 'msaa' },
  // aa SMAA statt TAA (Leon 04.12.2026 „Tiefenschärfe … bei Grafik niedrig habe ich das Problem nicht“): TAA mischt Vorbilder und
  // macht feine Ferne weich (Kantenmaß Hallenblick Full-HD: Niedrig 4051, Hoch+TAA 1869, Hoch+SMAA 3386); TAA bleibt wählbar
  mid: { post: true, rays: true, life: true, intro: true, camBob: true, dayCycle: true, gi: true, decals: true, grain: true, floorRefl: true, aa: 'smaa' },
  high: { post: true, rays: true, life: true, intro: true, camBob: true, dayCycle: true, gi: true, decals: true, grain: true, floorRefl: true, aa: 'smaa' },
};

for (const [q, on] of [['low', false], ['mid', true], ['high', true]]) GFX_DEF[q].laptop3d = on;   // Laptop auf dem Büro-Bildschirm (laptop3d.js), niedrig: flach
for (const [q, on] of [['low', true], ['mid', true], ['high', true]]) GFX_DEF[q].autoRes = on;   // Auflösung automatisch senken, wenn das Bild unter 48 fps fällt (main.js autoRes); Niedrig seit 05.12.2026 auch (rendert jetzt in voller Auflösung)
for (const [q, on] of [['low', false], ['mid', true], ['high', true]]) Object.assign(GFX_DEF[q], { weather: on, haze: on });   // Regen/Nässe + Raumdunst (weather.js, light.js), niedrig: aus

const FINAL = {
  uniforms: { tDiffuse: { value: null }, toneMappingExposure: { value: 1 }, uRes: { value: new THREE.Vector2(1, 1) }, uTime: { value: 0 },
    uGrade: { value: 1 }, uVig: { value: .3 }, uGrain: { value: .02 }, uCA: { value: .0 }, uFade: { value: 0 }, uSharp: { value: 0 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
  fragmentShader: /* glsl */`
    #include <tonemapping_pars_fragment>
    uniform sampler2D tDiffuse; uniform vec2 uRes; uniform float uTime, uGrade, uVig, uGrain, uCA, uFade, uSharp; varying vec2 vUv;
    float h12(vec2 p) { vec3 p3 = fract(vec3(p.xyx) * .1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
    vec3 tm(vec3 c) { return sRGBTransferOETF(vec4(AgXToneMapping(c), 1.)).rgb; }   // AgX klemmt selbst (nach der Kanalmischung)
    void main() {
      vec2 d = vUv - .5; vec3 c;
      if (uCA > 0.) {   // Randfarbsaum: nur am Bildrand, sehr fein
        vec2 o = d * dot(d, d) * uCA;
        c = vec3(texture2D(tDiffuse, vUv - o).r, texture2D(tDiffuse, vUv).g, texture2D(tDiffuse, vUv + o).b);
      } else c = texture2D(tDiffuse, vUv).rgb;
      // ohne Vorab-Klemmen: AgX mischt die Kanäle (Inset) und klemmt erst danach – wie Niedrig. max(c, 0) vorher machte aus leicht
      // negativen Lightmap-Ecken (−R, −G, +B winzig) dunkelblaue Punkte an Kanten
      c = tm(c);
      if (uSharp > 0.) {   // leichtes Nachschärfen nach TAA (Kreuz-Nachbarn im Anzeigeraum, begrenzt gegen Säume)
        vec2 px = 1. / uRes;
        vec3 n = tm(texture2D(tDiffuse, vUv + vec2(px.x, 0.)).rgb) + tm(texture2D(tDiffuse, vUv - vec2(px.x, 0.)).rgb)
          + tm(texture2D(tDiffuse, vUv + vec2(0., px.y)).rgb) + tm(texture2D(tDiffuse, vUv - vec2(0., px.y)).rgb);
        c = clamp(c + clamp((c - n * .25) * uSharp, -.06, .06), 0., 1.);
      }
      // Farbkorrektur im Anzeigeraum: kühle Schatten, warme Lichter, sanfte S-Kurve, etwas Sättigung
      float l = dot(c, vec3(.2126, .7152, .0722));
      vec3 g = c;
      g += uGrade * (1. - smoothstep(.0, .45, l)) * vec3(-.014, .0, .022);
      g += uGrade * smoothstep(.45, 1., l) * vec3(.03, .012, -.028);
      g = mix(g, g * g * (3. - 2. * g), .22 * uGrade);
      float l2 = dot(g, vec3(.2126, .7152, .0722));
      g = mix(vec3(l2), g, 1. + .1 * uGrade);
      c = clamp(g, 0., 1.);
      // Vignette (Seitenverhältnis-korrigiert, weich)
      vec2 v = d * vec2(uRes.x / uRes.y, 1.) * .78;
      c *= mix(1., smoothstep(.95, .2, length(v)), uVig);
      // Filmkorn: fein, in hellen Bereichen schwächer
      float n = h12(vUv * uRes + fract(uTime * 7.13) * 917.) - .5;
      c += n * uGrain * (1. - l * .6);
      c *= 1. - uFade;
      gl_FragColor = vec4(c, 1.);
    }`,
};

// Filmkorn als eigener letzter Schritt hinter SMAA/FXAA (Anzeigeraum, wie im Abschluss: fein, in hellen Bereichen schwächer)
const GRAIN = {
  uniforms: { tDiffuse: { value: null }, uTime: { value: 0 }, uGrain: { value: 0 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
  fragmentShader: /* glsl */`
    uniform sampler2D tDiffuse; uniform float uTime, uGrain; varying vec2 vUv;
    float h12(vec2 p) { vec3 p3 = fract(vec3(p.xyx) * .1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
    void main() {
      vec4 c = texture2D(tDiffuse, vUv); float l = dot(c.rgb, vec3(.2126, .7152, .0722));
      c.rgb += (h12(gl_FragCoord.xy + fract(uTime * 7.13) * 917.) - .5) * uGrain * (1. - l * .6);
      gl_FragColor = vec4(c.rgb, 1.);
    }`,
};
// Szene mit MSAA in einen eigenen Puffer, danach Farbe + Tiefe per blitFramebuffer in den Lesepuffer des Composers
// (die übrigen Durchläufe arbeiten ohne MSAA weiter; Tiefentextur/-puffer für AO, Dunst, weiche Partikel bleibt wie bei RenderPass)
class MSAAScenePass extends Pass {
  constructor(scene, camera, w, h, samples) { super(); this.scene = scene; this.camera = camera; this.needsSwap = false; this.w = w; this.h = h; this.rt = null; this.setSamples(samples); }
  // 0 = ohne MSAA direkt in den Composer-Puffer (die Automatik schaltet so um, ohne die Kette neu zu bauen)
  setSamples(n) {
    if (n === this.samples) return; this.samples = n; this.dispose();
    if (n > 0) { this.rt = new THREE.WebGLRenderTarget(this.w, this.h, { type: THREE.HalfFloatType, samples: n });
      this.rt.depthTexture = new THREE.DepthTexture(this.w, this.h); this.rt.depthTexture.type = THREE.UnsignedIntType; }   // gleiches Tiefenformat wie die Composer-Puffer (Blit verlangt es)
  }
  setSize(w, h) { this.w = w; this.h = h; this.rt?.setSize(w, h); }
  render(r, write, read) {
    if (!this.rt) { r.setRenderTarget(read); r.render(this.scene, this.camera); return; }
    r.setRenderTarget(this.rt); r.render(this.scene, this.camera);   // three löst MSAA am Ende von render() in rt.texture/rt.depthTexture auf
    r.setRenderTarget(read);
    const gl = r.getContext(), P = r.properties, src = P.get(this.rt).__webglFramebuffer, dst = P.get(read).__webglFramebuffer, w = read.width, h = read.height;
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, src); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, dst);
    gl.blitFramebuffer(0, 0, w, h, 0, 0, w, h, gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT, gl.NEAREST);
    gl.bindFramebuffer(gl.FRAMEBUFFER, dst);   // wie three es zuletzt gebunden hat (Zustands-Cache bleibt stimmig)
  }
  dispose() { this.rt?.depthTexture?.dispose(); this.rt?.dispose(); this.rt = null; }
}
// merkt sich die Tiefentextur der Szene (für weiche Partikel), zeichnet nichts
class DepthTap extends Pass { constructor(fx, post) { super(); this.fx = fx; this.post = post; this.needsSwap = false; } render(r, w, read) { if (this.fx) this.fx.U.tDepth.value = read.depthTexture; this.post.depthTex = read.depthTexture; } }
// ---------- TAA: zeitliche Kantenglättung ----------
// Jedes Bild mit Subpixel-Versatz (Halton 2/3); Verlauf per Tiefe auf das alte Bild zurückgerechnet (Kamerabewegung),
// bewegte Ware/Figuren: Verlauf wird auf die Farbspanne der 3×3-Nachbarschaft (YCoCg, Varianz) geklemmt → kein Geisterbild.
// Verlauf mit Catmull-Rom gelesen (bleibt scharf). Schnitt/Teleport → Verlauf verworfen.
const TAA_FS = /* glsl */`
  uniform sampler2D tCur, tHist, tDepth; uniform mat4 uInvVP, uPrevVP; uniform vec2 uRes; uniform float uK; uniform vec3 uCam;
  varying vec2 vUv;
  vec3 tmw(vec3 c) { return c / (1. + max(c.r, max(c.g, c.b))); }
  vec3 itm(vec3 c) { return c / max(1e-4, 1. - max(c.r, max(c.g, c.b))); }
  vec3 toY(vec3 c) { return vec3(dot(c, vec3(.25, .5, .25)), dot(c, vec3(.5, 0., -.5)), dot(c, vec3(-.25, .5, -.25))); }
  vec3 fromY(vec3 c) { return vec3(c.x + c.y - c.z, c.x + c.z, c.x - c.y - c.z); }
  vec3 cur(vec2 o) { return toY(tmw(max(texture2D(tCur, vUv + o / uRes).rgb, 0.))); }
  vec3 hist(vec2 uv) {
    vec2 sp = uv * uRes, t1 = floor(sp - .5) + .5, f = sp - t1;
    vec2 w0 = f * (-.5 + f * (1. - .5 * f)), w1 = 1. + f * f * (-2.5 + 1.5 * f), w2 = f * (.5 + f * (2. - 1.5 * f)), w3 = f * f * (-.5 + .5 * f);
    vec2 w12 = w1 + w2, t0 = (t1 - 1.) / uRes, t3 = (t1 + 2.) / uRes, t12 = (t1 + w2 / w12) / uRes;
    vec3 c = texture2D(tHist, vec2(t12.x, t0.y)).rgb * w12.x * w0.y + texture2D(tHist, vec2(t0.x, t12.y)).rgb * w0.x * w12.y
      + texture2D(tHist, t12).rgb * w12.x * w12.y + texture2D(tHist, vec2(t3.x, t12.y)).rgb * w3.x * w12.y + texture2D(tHist, vec2(t12.x, t3.y)).rgb * w12.x * w3.y;
    float ws = w12.x * w0.y + w0.x * w12.y + w12.x * w12.y + w3.x * w12.y + w12.x * w3.y;
    return max(c / ws, 0.);
  }
  void main() {
    vec3 c = cur(vec2(0.)), m1 = c, m2 = c * c, lo = c, hi = c;
    for (int i = 0; i < 8; i++) {
      vec2 o = i == 0 ? vec2(-1., -1.) : i == 1 ? vec2(0., -1.) : i == 2 ? vec2(1., -1.) : i == 3 ? vec2(-1., 0.) : i == 4 ? vec2(1., 0.) : i == 5 ? vec2(-1., 1.) : i == 6 ? vec2(0., 1.) : vec2(1., 1.);
      vec3 s = cur(o); m1 += s; m2 += s * s; lo = min(lo, s); hi = max(hi, s);
    }
    // Varianz-Box (γ 1,25) ohne zusätzliche Min/Max-Verengung: die enge Box ließ feine dunkle Details (Schrift, Griffe) mit jedem Subpixel-Versatz springen
    vec3 mu = m1 / 9., sg = sqrt(max(m2 / 9. - mu * mu, 0.));
    vec3 mn = mu - sg * 1.25, mx = mu + sg * 1.25;
    // nächste Tiefe im Kreuz (Kanten bewegter Dinge mitnehmen)
    vec2 px = 1. / uRes; float d = texture2D(tDepth, vUv).r;
    d = min(d, min(min(texture2D(tDepth, vUv + vec2(px.x, 0.)).r, texture2D(tDepth, vUv - vec2(px.x, 0.)).r), min(texture2D(tDepth, vUv + vec2(0., px.y)).r, texture2D(tDepth, vUv - vec2(0., px.y)).r)));
    vec4 wp = uInvVP * vec4(vUv * 2. - 1., d * 2. - 1., 1.); wp /= wp.w;
    vec4 pp = uPrevVP * wp; vec2 puv = pp.xy / pp.w * .5 + .5;
    // Hände/Ware in der Hand (< 0,8 m) hängen an der Kamera: nicht wie die Welt zurückrechnen (sonst flimmern sie beim Laufen/Umschauen)
    if (distance(wp.xyz, uCam) < .8) puv = vUv;
    float k = uK * step(0., puv.x) * step(puv.x, 1.) * step(0., puv.y) * step(puv.y, 1.);
    vec3 h = toY(tmw(hist(puv)));
    // in die Nachbarschafts-Box klemmen (Richtung Mitte)
    vec3 pc = .5 * (mx + mn), ec = .5 * (mx - mn) + 1e-5, v = h - pc, a = abs(v / ec);
    float ma = max(a.x, max(a.y, a.z)); if (ma > 1.) h = pc + v / ma;
    float vel = length((puv - vUv) * uRes);
    k *= 1. - .3 * clamp(vel / 24., 0., 1.);
    // Anti-Flimmern: ähneln sich Verlauf und aktuelles Bild, mehr Verlauf (ruhig); große Unterschiede (Bewegung) → schneller nachziehen
    float dl = abs(c.x - h.x) / max(max(c.x, h.x), .2), wk = 1. - dl;
    k *= mix(.94, 1.05, wk * wk); k = min(k, .96);
    gl_FragColor = vec4(itm(fromY(mix(c, h, k))), 1.);
  }`;
const HALTON = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
class TAAPass extends Pass {
  constructor(post, w, h) {
    super(); this.post = post; this.needsSwap = false; this.n = 0; this.reset = true;   // Ergebnis zurück in den Lesepuffer: Pufferfolge (und deren Tiefe) bleibt wie ohne TAA
    const opt = { type: THREE.HalfFloatType, depthBuffer: false };
    this.h = [new THREE.WebGLRenderTarget(w, h, opt), new THREE.WebGLRenderTarget(w, h, opt)];
    this.mat = new THREE.ShaderMaterial({ uniforms: { tCur: { value: null }, tHist: { value: null }, tDepth: { value: null }, uInvVP: { value: new THREE.Matrix4() }, uPrevVP: { value: new THREE.Matrix4() }, uCam: { value: new THREE.Vector3() }, uRes: { value: new THREE.Vector2(w, h) }, uK: { value: 0 } },
      vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: TAA_FS, depthTest: false, depthWrite: false });
    this.q = new FullScreenQuad(this.mat);
    this.copy = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: THREE.UniformsUtils.clone(CopyShader.uniforms), vertexShader: CopyShader.vertexShader, fragmentShader: CopyShader.fragmentShader, depthTest: false, depthWrite: false }));
    this.prevVP = new THREE.Matrix4(); this.prevPos = new THREE.Vector3(); this.prevDir = new THREE.Vector3();
  }
  setSize(w, h) { for (const t of this.h) t.setSize(w, h); this.mat.uniforms.uRes.value.set(w, h); this.reset = true; }
  // vor dem Szenen-Durchlauf: Projektion um einen Subpixel versetzen (Original in this.saved, unjitter() stellt es wieder her)
  jitter(cam, w, h) {
    const i = (this.n++ % 8) + 1, jx = (HALTON(i, 2) - .5) * 2 / w, jy = (HALTON(i, 3) - .5) * 2 / h, e = cam.projectionMatrix.elements;
    this.saved = cam.projectionMatrix.clone(); e[8] += jx; e[9] += jy; cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
  }
  unjitter(cam) { if (!this.saved) return; cam.projectionMatrix.copy(this.saved); cam.projectionMatrixInverse.copy(this.saved).invert(); this.saved = null; }
  render(r, write, read) {
    const cam = this.post.app.camera, U = this.mat.uniforms, [hr, hw] = this.h;
    cam.updateMatrixWorld();
    // Schnitt/Teleport erkennen → Verlauf verwerfen
    const pos = new THREE.Vector3().setFromMatrixPosition(cam.matrixWorld), dir = new THREE.Vector3(0, 0, -1).transformDirection(cam.matrixWorld);
    const cut = this.reset || pos.distanceTo(this.prevPos) > 1.5 || dir.dot(this.prevDir) < .9;
    U.tCur.value = read.texture; U.tHist.value = hr.texture; U.tDepth.value = this.post.depthTex || read.depthTexture;
    U.uInvVP.value.multiplyMatrices(cam.matrixWorld, cam.projectionMatrixInverse); U.uPrevVP.value.copy(this.prevVP); U.uCam.value.copy(pos); U.uK.value = cut ? 0 : .9;
    const ac = r.autoClear; r.autoClear = false;   // sonst löscht das Zurückkopieren die Szenen-Tiefe (tDepth) im Lesepuffer
    r.setRenderTarget(hw); this.q.render(r);
    this.copy.material.uniforms.tDiffuse.value = hw.texture; r.setRenderTarget(this.renderToScreen ? null : read); this.copy.render(r);
    r.autoClear = ac;
    // nächstes Bild: unversetzte Projektion × Ansicht dieses Bildes
    this.prevVP.multiplyMatrices(this.saved || cam.projectionMatrix, cam.matrixWorldInverse); this.prevPos.copy(pos); this.prevDir.copy(dir);
    this.h = [hw, hr]; this.reset = false;
  }
  dispose() { for (const t of this.h) t.dispose(); this.mat.dispose(); this.q.dispose(); this.copy.dispose(); }
}
// durchscheinende Effekte in den Puffer; liegt die Szenen-Tiefe noch am Lesepuffer, erst kopieren (keine Rückkopplung)
class FXPass extends Pass {
  constructor(fx, camera) { super(); this.fx = fx; this.camera = camera; this.copy = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: THREE.UniformsUtils.clone(CopyShader.uniforms), vertexShader: CopyShader.vertexShader, fragmentShader: CopyShader.fragmentShader, depthTest: false, depthWrite: false })); }
  render(r, write, read) {
    const sc = this.fx.scene2, same = read.depthTexture && read.depthTexture === this.fx.U.tDepth.value;
    let target = read;
    if (same) { this.copy.material.uniforms.tDiffuse.value = read.texture; r.setRenderTarget(write); this.copy.render(r); target = write; }
    this.needsSwap = same;
    if (!sc.children.some(o => o.visible)) return;
    this.fx.U.uRes.value.set(target.width, target.height);
    const ac = r.autoClear; r.autoClear = false; r.setRenderTarget(target); r.render(sc, this.camera); r.autoClear = ac;
  }
}
class FinalPass extends Pass {
  constructor() { super(); this.mat = new THREE.ShaderMaterial({ ...FINAL, uniforms: THREE.UniformsUtils.clone(FINAL.uniforms), defines: { AGX_TONE_MAPPING: '' }, toneMapped: false, depthTest: false, depthWrite: false }); this.q = new FullScreenQuad(this.mat); }
  render(r, write, read) {
    this.mat.uniforms.tDiffuse.value = read.texture; this.mat.uniforms.toneMappingExposure.value = r.toneMappingExposure;
    this.mat.uniforms.uRes.value.set(read.width, read.height);
    r.setRenderTarget(this.renderToScreen ? null : write); this.q.render(r);
  }
}

export class Post {
  constructor(app) { this.app = app; this.composer = null; this.fade = 0; this.t = 0; this.q = null; }
  setup() {
    const { renderer: R, scene, camera, fx, settings } = this.app, q = settings.quality, on = this.app.gfx('post');
    this.composer?.dispose?.(); this.taa?.dispose(); this.scenePass?.dispose?.(); this.scenePass = null; this.composer = null; this.gtao = null; this.bloom = null; this.final = null; this.taa = null; this.smaa = null; this.fxaaPass = null; this.grain = null; this.q = q;
    const aa = this.aa = q === 'low' ? 'msaa' : String(this.app.gfx('aa'));
    if (q === 'low') { fx?.setSoft(false); return; }
    const pr = R.getPixelRatio(), w = Math.max(1, innerWidth * pr | 0), h = Math.max(1, innerHeight * pr | 0);
    const rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType });
    rt.depthTexture = new THREE.DepthTexture(w, h); rt.depthTexture.type = THREE.UnsignedIntType;
    const C = this.composer = new EffectComposer(R, rt);
    // zweiter Puffer braucht eine eigene Tiefentextur (clone() teilt sie sonst → Rückkopplung/überschriebene Tiefe)
    C.renderTarget2.depthTexture = new THREE.DepthTexture(w, h); C.renderTarget2.depthTexture.type = THREE.UnsignedIntType;
    // MSAA 4× nur für den Szenen-Durchlauf (Mittel/Hoch; Leon 05.12.2026 „auch was weiter weg ist, scharf“): ohne zerfielen dünne/ferne Teile
    // (Zaungitter, Schrift auf Schildern, Regalkanten) in Pixelsplitter, die SMAA nicht mehr zusammensetzen kann. Eigener Puffer + ein Kopieren
    // (Farbe + Tiefe) in den Composer-Puffer – MSAA auf beiden Composer-Puffern verdoppelte die Bildzeit. post.samples = 0 schaltet ab.
    // Die Auflösungs-Automatik schaltet MSAA zuerst ab (setMSAA), bevor sie die Auflösung senkt – kostet auf Retina ~25 % Bildzeit, bringt dort aber wenig.
    // Retina (Pixelverhältnis ≥ 1,75): kein MSAA – gemessen gleich scharf (sharp-shots --dpr=2), spart dort ~25 % Bildzeit.
    C.addPass(this.scenePass = new MSAAScenePass(scene, camera, w, h, this.msaaOff ? 0 : this.msaaSamples));
    C.addPass(new DepthTap(fx, this)); if (fx) fx.setSoft(true);
    if (q === 'high') {
      const g = this.gtao = new GTAOPass(scene, camera, w, h); g.updateGtaoMaterial({ radius: .45, distanceExponent: 1.4, thickness: 1, scale: 1.15 }); g.blendIntensity = .9;
      // halbe Auflösung für AO (spart viel GPU-Zeit, weich genug)
      const ss = g.setSize.bind(g); g.setSize = (W, H) => ss(Math.ceil(W / 2), Math.ceil(H / 2)); g.setSize(w, h);
      g.updatePdMaterial?.({ samples: 8, rings: 2, radius: 6 });
      // Punkte/Linien/Sprites anderer Module nicht in den AO-Normalen-Durchlauf
      g.overrideVisibility = function () { const c = this._visibilityCache; this.scene.traverse(o => { c.set(o, o.visible); if (o.isPoints || o.isLine || o.isSprite || o.userData.noAO) o.visible = false; }); };
      // Normalen aus der Szenen-Tiefe statt eigenem Szenen-Durchlauf (spart ~2000 Zeichenaufrufe je Bild); Tiefe des aktuellen Lesepuffers
      g.setGBuffer(C.readBuffer.depthTexture);
      const gr = g.render.bind(g); g.render = (r, w, read, ...a) => { const d = read.depthTexture; if (d && g.depthTexture !== d) { g.depthTexture = d; g.gtaoMaterial.uniforms.tDepth.value = d; g.pdMaterial.uniforms.tDepth.value = d; } return gr(r, w, read, ...a); };
      C.addPass(g);
    }
    if (aa === 'taa') C.addPass(this.taa = new TAAPass(this, w, h));   // vor fx/Bloom: Partikel/Strahlen bleiben weich, Bloom sieht ruhige Kanten
    if (fx) C.addPass(new FXPass(fx, camera));
    if (on) {
      // Bloom: Startauflösung verkleinert (hoch 1/2, mittel 1/4), nur sehr helle Pixel (Lampen, Neon, Glut)
      const div = q === 'high' ? 2 : 3, b = this.bloom = new UnrealBloomPass(new THREE.Vector2(w / div, h / div), q === 'high' ? .24 : .2, .5, 1.45);
      const bs = b.setSize.bind(b); b.setSize = (W, H) => bs(Math.ceil(W / div), Math.ceil(H / div)); b.setSize(w, h);
      // grobe untere Stufen kaum gewichten (sonst eckige Lichthöfe)
      // sehr helle Stellen (Leuchtenrahmen direkt am Punktlicht) deckeln → keine eckigen Höfe
      const hp = b.materialHighPassFilter; hp.fragmentShader = hp.fragmentShader.replace('vec4 texel = texture2D( tDiffuse, vUv );', 'vec4 texel = texture2D( tDiffuse, vUv ); texel.rgb *= min(1., 5. / max(1e-4, luminance(texel.rgb)));'); hp.needsUpdate = true;
      // breite Stufen schwach: sie legten einen Lichtschleier über die ganze Ferne (Kontrast der gegenüberliegenden Hallenwand −10 %)
      b.bloomFactors = q === 'high' ? [1, .55, .22, .06, .01] : [1, .45, .15, .03, 0]; b.compositeMaterial.uniforms.bloomFactors.value = b.bloomFactors;
      C.addPass(b);
    }
    const f = this.final = new FinalPass(); C.addPass(f);
    if (aa === 'smaa') C.addPass(this.smaa = new SMAAPass(w, h));
    else if (aa === 'fxaa' && this.fxaa !== false) { const fx2 = this.fxaaPass = new ShaderPass(FXAAShader); fx2.uniforms.resolution.value.set(1 / w, 1 / h); C.addPass(fx2); }
    // Filmkorn erst NACH SMAA/FXAA (Leon 05.12.2026 „weiter weg unscharf“): vorher hielt SMAA das Korn für Kanten und verschmierte es
    // jedes Bild anders → flackernde türkis/blaue Säume an allen feinen Kanten (Zaun, Regale; Hallenblick 12 000 → 8 Pixel je Bild)
    const grain = on ? (q === 'high' ? .022 : .016) : 0, late = !!(this.smaa || this.fxaaPass);
    if (late && grain > 0) { const g = this.grain = new ShaderPass(GRAIN); g.uniforms.uGrain.value = grain; C.addPass(g); }
    const u = f.mat.uniforms;
    u.uSharp.value = aa === 'taa' ? .8 : 0;   // Leon 04.12.2026 „in der Tiefe unscharf“: .35 → .8 (Ferne so scharf wie SMAA, Säume bleiben durch ±0,06 begrenzt)
    u.uGrade.value = on ? 1 : 0; u.uVig.value = on ? .32 : 0; u.uGrain.value = late ? 0 : grain; u.uCA.value = 0;   // Randfarbsaum aus (Leon 05.12.2026 „alles scharf“): mischte im HDR-Bild Nachbarpixel → blaue Säume an jeder Kante
    C.setPixelRatio(1); C.setSize(w, h);
  }
  get msaaOn() { return (this.scenePass?.samples ?? 0) > 0; }
  get msaaSamples() { return this.samples ?? (Math.min(devicePixelRatio, 2) >= 1.75 ? 0 : 4); }   // post.samples setzt es fest (Tests)
  setMSAA(on) { this.msaaOff = !on; this.scenePass?.setSamples(on ? this.msaaSamples : 0); }
  setSize(w, h) { if (this.composer) { const pr = this.app.renderer.getPixelRatio(), W = w * pr | 0, H = h * pr | 0; this.composer.setSize(W, H); this.fxaaPass?.uniforms.resolution.value.set(1 / W, 1 / H); } }
  render(dt = 0) {
    const { renderer: R, scene, camera, fx } = this.app; this.t += dt;
    if (fx) { fx.U.uNear.value = camera.near; fx.U.uFar.value = camera.far; }
    // Schatten nur jedes zweite Bild neu (Sonne wandert langsam; spart einen ganzen Szenen-Durchlauf je zweitem Bild)
    const sm = R.shadowMap; if (sm.enabled) { sm.autoUpdate = false; if ((this.n = (this.n || 0) + 1) % 2 === 0 || this.q === 'low' || this.forceShadow) sm.needsUpdate = true; }
    const LP = this.app.lightPool; LP?.gate?.(); LP?.apply(camera);   // immer gleich viele Punktlichter (lightpool.js): keine Shader-Neuübersetzung beim Herumlaufen
    try { this._render(R, scene, camera, fx, dt); } finally { LP?.restore(); }
  }
  _render(R, scene, camera, fx, dt) {
    if (this.composer) {
      const u = this.final.mat.uniforms; u.uTime.value = this.t; u.uFade.value = this.fade;
      if (this.grain) this.grain.uniforms.uTime.value = this.t;
      const T = this.taa; if (T) { const rt = this.composer.readBuffer; T.jitter(camera, rt.width, rt.height); }
      try { this.composer.render(dt); } finally { T?.unjitter(camera); }
    } else {
      R.render(scene, camera);
      if (fx && fx.scene2.children.some(o => o.visible)) { const ac = R.autoClear; R.autoClear = false; R.render(fx.scene2, camera); R.autoClear = ac; }
    }
  }
}
