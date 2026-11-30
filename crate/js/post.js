// Nachbearbeitung je Grafikstufe: Szene (MSAA + Tiefentextur) → AO (hoch) → durchscheinende Effekte (fx.scene, weich an Geometrie)
//   → weicher Bloom nur für helle Lichter → Abschluss (AgX, Farbkorrektur, Vignette, Filmkorn, Randfarbsaum, Abblende).
// Niedrig: kein Composer, Szene + fx.scene direkt (Hardware-Tiefentest), keine Nachbearbeitung.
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

// Standardwerte der neuen Grafik-Schalter je Stufe (app.gfx(k) liest Einstellung, sonst diese)
export const GFX_DEF = {
  low: { post: false, rays: false, life: true, intro: true, camBob: true, dayCycle: true },
  mid: { post: true, rays: true, life: true, intro: true, camBob: true, dayCycle: true },
  high: { post: true, rays: true, life: true, intro: true, camBob: true, dayCycle: true },
};

const FINAL = {
  uniforms: { tDiffuse: { value: null }, toneMappingExposure: { value: 1 }, uRes: { value: new THREE.Vector2(1, 1) }, uTime: { value: 0 },
    uGrade: { value: 1 }, uVig: { value: .3 }, uGrain: { value: .02 }, uCA: { value: .0 }, uFade: { value: 0 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
  fragmentShader: /* glsl */`
    #include <tonemapping_pars_fragment>
    uniform sampler2D tDiffuse; uniform vec2 uRes; uniform float uTime, uGrade, uVig, uGrain, uCA, uFade; varying vec2 vUv;
    float h12(vec2 p) { vec3 p3 = fract(vec3(p.xyx) * .1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
    vec3 tm(vec3 c) { return sRGBTransferOETF(vec4(AgXToneMapping(c), 1.)).rgb; }
    void main() {
      vec2 d = vUv - .5; vec3 c;
      if (uCA > 0.) {   // Randfarbsaum: nur am Bildrand, sehr fein
        vec2 o = d * dot(d, d) * uCA;
        c = vec3(texture2D(tDiffuse, vUv - o).r, texture2D(tDiffuse, vUv).g, texture2D(tDiffuse, vUv + o).b);
      } else c = texture2D(tDiffuse, vUv).rgb;
      c = tm(max(c, 0.));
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

// merkt sich die Tiefentextur der Szene (für weiche Partikel), zeichnet nichts
class DepthTap extends Pass { constructor(fx) { super(); this.fx = fx; this.needsSwap = false; } render(r, w, read) { this.fx.U.tDepth.value = read.depthTexture; } }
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
    this.composer?.dispose?.(); this.composer = null; this.gtao = null; this.bloom = null; this.final = null; this.q = q;
    if (q === 'low') { fx?.setSoft(false); return; }
    const pr = R.getPixelRatio(), w = Math.max(1, innerWidth * pr | 0), h = Math.max(1, innerHeight * pr | 0);
    const rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: this.samples ?? 0 });   // MSAA auf Halbfloat-Puffern ist sehr teuer → FXAA am Ende
    rt.depthTexture = new THREE.DepthTexture(w, h); rt.depthTexture.type = THREE.UnsignedIntType;
    const C = this.composer = new EffectComposer(R, rt);
    // zweiter Puffer braucht eine eigene Tiefentextur (clone() teilt sie sonst → Rückkopplung/überschriebene Tiefe)
    C.renderTarget2.depthTexture = new THREE.DepthTexture(w, h); C.renderTarget2.depthTexture.type = THREE.UnsignedIntType;
    C.addPass(new RenderPass(scene, camera));
    if (fx) { C.addPass(new DepthTap(fx)); fx.setSoft(true); }
    if (q === 'high') {
      const g = this.gtao = new GTAOPass(scene, camera, w, h); g.updateGtaoMaterial({ radius: .45, distanceExponent: 1.4, thickness: 1, scale: 1.15 }); g.blendIntensity = .9;
      // halbe Auflösung für AO (spart viel GPU-Zeit, weich genug)
      const ss = g.setSize.bind(g); g.setSize = (W, H) => ss(Math.ceil(W / 2), Math.ceil(H / 2)); g.setSize(w, h);
      g.updatePdMaterial?.({ samples: 8, rings: 2, radius: 6 });
      // Punkte/Linien/Sprites anderer Module nicht in den AO-Normalen-Durchlauf
      g.overrideVisibility = function () { const c = this._visibilityCache; this.scene.traverse(o => { c.set(o, o.visible); if (o.isPoints || o.isLine || o.isSprite || o.userData.noAO) o.visible = false; }); };
      C.addPass(g);
    }
    if (fx) C.addPass(new FXPass(fx, camera));
    if (on) {
      // Bloom: Startauflösung verkleinert (hoch 1/2, mittel 1/4), nur sehr helle Pixel (Lampen, Neon, Glut)
      const div = q === 'high' ? 2 : 3, b = this.bloom = new UnrealBloomPass(new THREE.Vector2(w / div, h / div), q === 'high' ? .24 : .2, .5, 1.45);
      const bs = b.setSize.bind(b); b.setSize = (W, H) => bs(Math.ceil(W / div), Math.ceil(H / div)); b.setSize(w, h);
      // grobe untere Stufen kaum gewichten (sonst eckige Lichthöfe)
      // sehr helle Stellen (Leuchtenrahmen direkt am Punktlicht) deckeln → keine eckigen Höfe
      const hp = b.materialHighPassFilter; hp.fragmentShader = hp.fragmentShader.replace('vec4 texel = texture2D( tDiffuse, vUv );', 'vec4 texel = texture2D( tDiffuse, vUv ); texel.rgb *= min(1., 5. / max(1e-4, luminance(texel.rgb)));'); hp.needsUpdate = true;
      b.bloomFactors = q === 'high' ? [1, .75, .4, .14, .04] : [1, .6, .25, .06, 0]; b.compositeMaterial.uniforms.bloomFactors.value = b.bloomFactors;
      C.addPass(b);
    }
    const f = this.final = new FinalPass(); C.addPass(f);
    if (this.fxaa !== false) { const fx2 = this.fxaaPass = new ShaderPass(FXAAShader); fx2.uniforms.resolution.value.set(1 / w, 1 / h); C.addPass(fx2); } else this.fxaaPass = null;
    const u = f.mat.uniforms;
    u.uGrade.value = on ? 1 : 0; u.uVig.value = on ? .32 : 0; u.uGrain.value = on ? (q === 'high' ? .022 : .016) : 0; u.uCA.value = on && q === 'high' ? .006 : 0;
    C.setPixelRatio(1); C.setSize(w, h);
  }
  setSize(w, h) { if (this.composer) { const pr = this.app.renderer.getPixelRatio(), W = w * pr | 0, H = h * pr | 0; this.composer.setSize(W, H); this.fxaaPass?.uniforms.resolution.value.set(1 / W, 1 / H); } }
  render(dt = 0) {
    const { renderer: R, scene, camera, fx } = this.app; this.t += dt;
    if (fx) { fx.U.uNear.value = camera.near; fx.U.uFar.value = camera.far; }
    // Schatten nur jedes zweite Bild neu (Sonne wandert langsam; spart einen ganzen Szenen-Durchlauf je zweitem Bild)
    const sm = R.shadowMap; if (sm.enabled) { sm.autoUpdate = false; if ((this.n = (this.n || 0) + 1) % 2 === 0 || this.q === 'low' || this.forceShadow) sm.needsUpdate = true; }
    if (this.composer) {
      const u = this.final.mat.uniforms; u.uTime.value = this.t; u.uFade.value = this.fade;
      this.composer.render(dt);
    } else {
      R.render(scene, camera);
      if (fx && fx.scene2.children.some(o => o.visible)) { const ac = R.autoClear; R.autoClear = false; R.render(fx.scene2, camera); R.autoClear = ac; }
    }
  }
}
