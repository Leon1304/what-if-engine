// Wetter-Ereignisse (Hallen-Ereignisse): Gewitter, Schnee, Wettervorhersage (Laptop-Pinnwand).
// Zustand in eco.S.hx.wx = { plan: {storm, snow} (Spielzeit der nächsten Lage, aus Seed), st: {t0, t1, out} | null, sn: {t0, t1, clr: [[x, z]]} | null, n }
//   Gewitter (storm): starker Regen (weather.set), Blitze (Bildschirm + Himmelslicht), Donner mit Laufzeit (Entfernung), Hallenlicht zuckt,
//     je Einschlag 15 % Stromausfall (höchstens einer je Gewitter, ev_hall.js). Blitze = reine Funktion der Zeit (Seed + Nummer).
//   Schnee (snow): Flocken draußen (Shader wie der Regen, ein Draw-Call), Schneedecke im Hof wächst; draußen rutscht man nach (Schwung),
//     der Stapler driftet ein wenig; E halten draußen = Schnee schippen (freie Stellen rutschen nicht). Nach dem Ende taut es.
//   Vorhersage: forecast() → Liste für die Pinnwand (Regen aus weather.js, Gewitter/Schnee aus dem Plan).
import * as THREE from 'three';
import { GLSL, GLSL_FS, GLSL_OUT } from './fx.js';
import { indoor } from './weather.js';
import { hx, h01, seedOf, stat, note, sub, first, live, clamp, sstep } from './ev_common.js';

const STORM = { dur: 150, gap: [1800, 3600], first: [900, 1800], out: .15 };
const SNOW = { dur: 240, melt: 160, gap: [2600, 5200], first: [1500, 3000], slip: .11, clrR: 1.25, clrMax: 24 };
const _v = new THREE.Vector3();

const SNOW_VS = /* glsl */`
attribute vec4 aR;
uniform float uK, uS, uH;
varying float vA, vZ; varying vec3 vCol; varying vec2 vUv;
${GLSL}
${GLSL_OUT}
void main() {
  vUv = uv; vec3 C = cameraPosition;
  float sp = .9 + aR.w * .6, fy = mod(aR.y * uH + uTime * sp, uH);
  vec3 p = vec3(aR.x * uS + sin(uTime * .7 + aR.z * 20.) * .4, C.y + uH * .55 - fy, aR.z * uS + cos(uTime * .5 + aR.x * 17.) * .4);
  p.xz = C.xz + mod(p.xz - C.xz + uS * .5, uS) - uS * .5;
  float on = step(fract(aR.w * 7.31 + aR.x * 3.1), uK) * (1. - ccIn(p)) * step(0., p.y);
  vec3 tc = normalize(C - p), rt = normalize(cross(vec3(0., 1., 0.), tc)), up = cross(tc, rt);
  float s = .025 + aR.z * .02;
  vec3 wp = p + (rt * position.x + up * position.y) * s;
  float dist = distance(C, p);
  vA = on * .85 * smoothstep(.3, 1.2, dist) * smoothstep(uS * .5, uS * .3, length(p.xz - C.xz));
  vCol = vec3(.82, .86, .92) * (uAmb * 1.6 + uSunCol * .35 + uSkyHor * .4) + ccLampAt(p) * .6;
  vec4 mv = viewMatrix * vec4(wp, 1.); vZ = -mv.z;
  gl_Position = on > 0. ? projectionMatrix * mv : vec4(2., 2., 2., 1.);
}`;
const SNOW_FS = /* glsl */`
varying float vA, vZ; varying vec3 vCol; varying vec2 vUv;
${GLSL_FS}
void main() { float a = vA * smoothstep(.5, .15, length(vUv - .5)) * ccSoft(vZ, .05); if (a < .003) discard; gl_FragColor = vec4(vCol * a, a); }`;
// Schneedecke: große Fläche um die Halle, nur draußen (ccIn), fleckig (Rauschtextur), freigeschippte Stellen dunkel
const COVER_VS = /* glsl */`
varying vec3 vW; varying float vZ;
void main() { vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; vec4 mv = viewMatrix * w; vZ = -mv.z; gl_Position = projectionMatrix * mv; }`;
const COVER_FS = /* glsl */`
uniform float uCover; uniform vec4 uClr[24]; uniform int uClrN;
varying vec3 vW; varying float vZ;
${GLSL_FS}
${GLSL_OUT}
void main() {
  if (ccIn(vW + vec3(0., .5, 0.)) > .5) discard;
  float n = texture2D(tNoise, vW.xz * .045).r * .65 + texture2D(tNoise, vW.xz * .21).r * .35;
  float a = smoothstep(.62 - uCover * .75, .78 - uCover * .7, n + uCover * .25);
  for (int i = 0; i < 24; i++) { if (i >= uClrN) break; float d = length(vW.xz - uClr[i].xy); a *= mix(.12, 1., smoothstep(uClr[i].z * .6, uClr[i].z, d)); }
  a *= smoothstep(70., 40., length(vW.xz)) * uCover;
  // hinter Wänden/Gegenständen nicht zeichnen (Nachbearbeitung: kein Tiefentest für Effekte → Szenen-Tiefe; Leon 04.12.2026 „weißes Brett durch die Halle“)
  // Vorhalt wächst mit der Entfernung (flacher Blick auf den Hof: Boden knapp unter der Decke darf sie nicht verdecken)
  a *= ccSoft(vZ - .12 - vZ * .025, .04);
  if (a < .01) discard;
  float sh = ccShadow(vW + vec3(0., .05, 0.), 1.5);
  vec3 c = vec3(.9, .93, .97) * (uAmb * 2.2 + uSunCol * max(.0, uSunDir.y) * .9 * sh + uSkyHor * .3) + ccLampAt(vW) * .8;
  gl_FragColor = vec4(c * a, a * .92);
}`;

export class EvWeather {
  constructor() { this.name = 'evweather'; this.flash = 0; this.thunderK = -1; this.slipV = new THREE.Vector3(); }
  init(app) {
    this.app = app;
    this._build();
    const R = app.hallEvents;
    R?.register({ id: 'storm', weight: 0, cooldown: 600,   // kommt nach Vorhersage (update), über den Planer nur per force
      when: c => !this.H.wx?.st && !this.H.wx?.sn, start: c => this._stormStart(c), update: dt => this._stormTick(dt), end: () => this._stormEnd() });
    R?.register({ id: 'snow', weight: 0, cooldown: 900,
      when: c => !this.H.wx?.st && !this.H.wx?.sn, start: c => this._snowStart(c), update: dt => this._snowTick(dt), end: () => this._snowEnd() });
    // Rutschen: Spieler mit Schwung (draußen auf Schnee), Stapler driftet
    const ph = app.phys, mp = ph.movePlayer.bind(ph);
    ph.movePlayer = delta => {
      const k = this._slipAt(app.player?.pos);
      if (k > 0 && delta) { const a = 1 - k; this.slipV.multiplyScalar(1 - a).add(_v.set(delta.x, 0, delta.z).multiplyScalar(a)); delta = { x: this.slipV.x, y: delta.y, z: this.slipV.z }; }
      else if (delta) this.slipV.set(delta.x, 0, delta.z);
      return mp(delta);
    };
    const veh = app.vehicles; if (veh?._move) {
      const mv = veh._move.bind(veh);
      veh._move = (V, np, ny) => {
        const k = this._slipAt(V.pos) * .8;
        if (k > 0) { V._drift ||= new THREE.Vector3(); const d = _v.set(np.x - V.pos.x, 0, np.z - V.pos.z); V._drift.multiplyScalar(k).addScaledVector(d, 1 - k); np = np.clone(); np.x = V.pos.x + V._drift.x; np.z = V.pos.z + V._drift.z; }
        else if (V._drift) V._drift.set(np.x - V.pos.x, 0, np.z - V.pos.z);
        return mv(V, np, ny);
      };
    }
    app.hooks.push({ use: ia => this._use(ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.evWeather = this;
  }
  get H() { return hx(this.app); }
  _now() { return this.app.eco?.S.time ?? 0; }
  _host() { return !this.app.coop?.guest; }
  _build() {
    const fx = this.app.fx, U = fx.U, n = 2600;
    const pl = new THREE.PlaneGeometry(1, 1), g = new THREE.InstancedBufferGeometry();
    g.index = pl.index; g.setAttribute('position', pl.getAttribute('position')); g.setAttribute('uv', pl.getAttribute('uv'));
    const r = new Float32Array(n * 4); for (let i = 0; i < r.length; i++) r[i] = h01(i, 77);
    g.setAttribute('aR', new THREE.InstancedBufferAttribute(r, 4)); g.instanceCount = n;
    this.su = { uK: { value: 0 }, uS: { value: 30 }, uH: { value: 12 } };
    this.snowM = new THREE.Mesh(g, fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...U, ...this.su }, vertexShader: SNOW_VS, fragmentShader: SNOW_FS, transparent: true, depthWrite: false,
      blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor })));
    this.snowM.frustumCulled = false; this.snowM.renderOrder = 2; this.snowM.visible = false;
    const clr = []; for (let i = 0; i < 24; i++) clr.push(new THREE.Vector4(0, 0, 0, 0));
    this.cu = { uCover: { value: 0 }, uClr: { value: clr }, uClrN: { value: 0 } };
    const cg = new THREE.PlaneGeometry(150, 150, 1, 1); cg.rotateX(-Math.PI / 2);
    this.coverM = new THREE.Mesh(cg, fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...U, ...this.cu }, vertexShader: COVER_VS, fragmentShader: COVER_FS, transparent: true, depthWrite: false,
      polygonOffset: true, polygonOffsetFactor: -2, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor })));
    this.coverM.position.set(10, .02, 0); this.coverM.frustumCulled = false; this.coverM.renderOrder = 1; this.coverM.visible = false;
    fx.scene2.add(this.snowM, this.coverM);
    // Blitz: Bildschirm kurz hell (über allem, unter der Oberfläche)
    const d = this.flashEl = document.createElement('div'); d.id = 'ev-flash';
    Object.assign(d.style, { position: 'fixed', inset: '0', background: 'radial-gradient(ellipse at 50% 20%, #eef3ff, #b9c6e6)', mixBlendMode: 'screen', opacity: '0', pointerEvents: 'none', zIndex: 4 });
    document.body.appendChild(d);
  }
  // Plan der nächsten Lagen (deterministisch aus Seed + Zähler)
  _plan() {
    const H = this.H; if (!H) return { storm: 1e12, snow: 1e12 };
    const W = H.wx || (H.wx = { n: 0 }), now = this._now(), s = seedOf(this.app);
    if (!W.plan) W.plan = { storm: Math.round(now + STORM.first[0] + h01(s, 1) * (STORM.first[1] - STORM.first[0])), snow: Math.round(now + SNOW.first[0] + h01(s, 2) * (SNOW.first[1] - SNOW.first[0])) };
    return W.plan;
  }
  _replan(kind) { const W = this.H.wx, P = this._plan(), G = kind === 'storm' ? STORM.gap : SNOW.gap, n = (W.n = (W.n || 0) + 1); P[kind] = Math.round(this._now() + G[0] + h01(seedOf(this.app), n, kind.length) * (G[1] - G[0])); }
  forecast() {   // Pinnwand: [{k: 'rain'|'storm'|'snow'|'clear', at, now}] (Spielzeit)
    const app = this.app, W = app.weather?.S, now = this._now(), P = this._plan(), H = this.H, out = [];
    if (H?.wx?.st) out.push({ k: 'storm', now: true, until: H.wx.st.t1 });
    if (H?.wx?.sn) out.push({ k: 'snow', now: true, until: H.wx.sn.t1 });
    if (W?.on && !H?.wx?.st) out.push({ k: 'rain', now: true, until: W.t1 }); else if (W && W.next > now) out.push({ k: 'rain', at: W.next });
    out.push({ k: 'storm', at: P.storm }, { k: 'snow', at: P.snow });
    return out.filter(x => x.now || x.at > now).sort((a, b) => (a.now ? -1 : a.at) - (b.now ? -1 : b.at));
  }

  // ========================================================  Gewitter
  _strike(k, t0) { const s = seedOf(this.app); return { t: t0 + 5 + k * 12 + h01(s, k, 11) * 9, d: .5 + h01(s, k, 12) * 5.5, out: h01(s, k, 13) < STORM.out }; }
  _stormStart(c) {
    const app = this.app, W = this.H.wx || (this.H.wx = { n: 0 }), now = c.now;
    W.st = { t0: now, t1: now + STORM.dur, out: 0, k: 0 };
    app.weather?.set?.(.95, Math.max(.4, app.weather.S.wet)); if (app.weather) app.weather.S.t1 = now + STORM.dur + 30;
    stat(app, 'storms'); note(app, 'ev.log.storm', {});
    if (live(app)) { app.ui?.toast(app.t('ev.storm.start'), 'info'); first(app, 'ev.storm'); }
    this._replan('storm'); app.events('storm', { on: true }); return true;
  }
  _stormTick() {
    const app = this.app, X = this.H?.wx?.st; if (!X) return true;
    const now = this._now(); if (now >= X.t1) return true;
    if (!this._host()) return false;
    for (;;) {   // Einschläge, die vorbei sind: Stromausfall?
      const s = this._strike(X.k, X.t0); if (s.t > now) break;
      if (s.out && !X.out && !app.power?.out && app.hallEvents?.force?.('power', { cause: 'storm' })) { X.out = 1; stat(app, 'stormOutages'); }
      X.k++;
    }
    return false;
  }
  _stormEnd() { const W = this.H?.wx; if (W) W.st = null; this.app.events('storm', { on: false }); }
  // Lampen-Faktor für ev_hall (Zucken bei Einschlägen) – reine Funktion der Zeit
  flick(now) {
    const X = this.H?.wx?.st; if (!X) return 1;
    const k = Math.max(0, Math.floor((now - X.t0 - 5) / 12)); let f = 1;
    for (let i = Math.max(0, k - 1); i <= k + 1; i++) { const s = this._strike(i, X.t0), e = now - s.t; if (e > 0 && e < .7) f = Math.min(f, h01(i, Math.floor(e * 18)) < .45 ? .25 : .85); }
    return f;
  }
  _flashAt(now) {
    const X = this.H?.wx?.st; if (!X) return 0;
    const k = Math.max(0, Math.floor((now - X.t0 - 5) / 12)); let f = 0;
    for (let i = Math.max(0, k - 1); i <= k + 1; i++) { const e = now - this._strike(i, X.t0).t; if (e >= 0 && e < .55) f = Math.max(f, (e < .08 ? 1 : e < .16 ? .25 : e < .26 ? .8 : .8 * (1 - (e - .26) / .29))); }
    return f;
  }
  _stormFrame() {
    const app = this.app, X = this.H?.wx?.st, now = this._now();
    const f = X ? this._flashAt(now) : 0, inside = indoor(app.camera.position, app.fx.U);
    this.flash = f;
    this.flashEl.style.opacity = String(f * (inside ? .22 : .55));
    if (app.light?.hemi && f > 0) app.light.hemi.intensity += f * (inside ? .6 : 2.2);
    if (!X) { this.thunderK = -1; return; }
    // Donner: einmal je Einschlag, nach der Laufzeit
    const k = Math.max(0, Math.floor((now - X.t0 - 5 - 6) / 12));
    for (let i = Math.max(0, k - 1); i <= k + 1; i++) { const s = this._strike(i, X.t0); if (i > this.thunderK && now >= s.t + s.d && now < s.t + s.d + 3) { this.thunderK = i; app.audio?.play('thunder', { near: s.d < 1.6 ? 1 : 0, vol: inside ? .7 : 1 }); } }
  }

  // ========================================================  Schnee
  _snowStart(c) {
    const app = this.app, W = this.H.wx || (this.H.wx = { n: 0 }), now = c.now;
    W.sn = { t0: now, t1: now + SNOW.dur, clr: [] };
    app.weather?.set?.(0, app.weather.S.wet * .5); if (app.weather) app.weather.S.next = now + SNOW.dur + SNOW.melt + 120;
    stat(app, 'snows'); note(app, 'ev.log.snow', {});
    if (live(app)) { app.ui?.toast(app.t('ev.snow.start'), 'info'); sub(app, app.t('ev.snow.sub'), { dur: 4 }); }
    this._replan('snow'); app.events('snow', { on: true }); return true;
  }
  _snowTick() { const X = this.H?.wx?.sn; if (!X) return true; return this._now() >= X.t1 + SNOW.melt; }
  _snowEnd() { const W = this.H?.wx; if (W) W.sn = null; this.app.events('snow', { on: false }); }
  snowK(now = this._now()) { const X = this.H?.wx?.sn; if (!X) return 0; return now < X.t1 ? sstep(X.t0, X.t0 + 70, now) : 1 - sstep(X.t1, X.t1 + SNOW.melt, now); }   // Decke 0..1
  fallK(now = this._now()) { const X = this.H?.wx?.sn; if (!X) return 0; return sstep(X.t0, X.t0 + 15, now) * (1 - sstep(X.t1 - 20, X.t1, now)); }
  _slipAt(p) {
    if (!p) return 0; const c = this.snowK(); if (c < .3) return 0;
    if (indoor(_v.set(p.x, .5, p.z), this.app.fx.U)) return 0;
    for (const q of this.H.wx.sn.clr) if (Math.hypot(p.x - q[0], p.z - q[1]) < SNOW.clrR) return 0;
    return clamp(.82 + c * .1, 0, .93);   // Anteil Schwung, der bleibt (je Schritt)
  }
  _shovel() {
    const app = this.app, X = this.H?.wx?.sn, p = app.player.pos; if (!X || this.snowK() < .2) return false;
    if (indoor(_v.set(p.x, .5, p.z), app.fx.U)) return false;
    const f = _v.set(-Math.sin(app.player.yaw), 0, -Math.cos(app.player.yaw)), q = [+(p.x + f.x * .9).toFixed(2), +(p.z + f.z * .9).toFixed(2)];
    if (X.clr.some(c => Math.hypot(c[0] - q[0], c[1] - q[1]) < .7)) return true;
    X.clr.push(q); if (X.clr.length > SNOW.clrMax) X.clr.shift();
    app.audio?.play('shovel'); app.fx?.emit?.('puff', _v.set(q[0], .15, q[1]), { col: [.9, .92, .95], a: .3, s0: .12, s1: .6, life: 1.2, buoy: .05 }); stat(app, 'shoveled');
    if (X.clr.length === 8) app.ui?.toast(app.t('ev.snow.cleared'), 'good');
    return true;
  }
  _use(ia) { if (ia.target || ia.hand?.length) return false; return this._shovel(); }
  _prompt(ia, P) {
    if (ia.target || this.snowK() < .2) return false; const p = this.app.player.pos;
    if (indoor(_v.set(p.x, .5, p.z), this.app.fx.U)) return false;
    P.title = this.app.t('ev.snow.title'); P.sub = this.app.t('ev.snow.slip'); P.keys.push(['E', this.app.t('ev.snow.shovel')]); return true;
  }
  _snowFrame(dt) {
    const fall = this.fallK(), cov = this.snowK();
    this.su.uK.value = fall; this.snowM.visible = fall > .01 && this.app.gfx?.('weather') !== false;
    this.cu.uCover.value = cov; this.coverM.visible = cov > .01;
    const L = this.H?.wx?.sn?.clr || []; this.cu.uClrN.value = L.length; L.forEach((c, i) => this.cu.uClr.value[i].set(c[0], c[1], SNOW.clrR, 0));
    if (fall > .01 && this.app.audio?.hum) this.app.audio.hum('wind', .25 * fall, 4);
    // E halten draußen = weiter schippen
    const ia = this.app.interact; if (ia?.eHeld && cov > .2 && !ia.target) { this.shT = (this.shT || 0) + dt; if (this.shT > .6) { this.shT = 0; this._shovel(); } } else this.shT = 0;
  }
  // Wetter nach Vorhersage (_plan): Zeitpunkt erreicht → Gewitter/Schnee direkt starten (nicht im Tutorial, bei Razzia, beim Koop-Gast; Testautomatik: nur force)
  update() {
    const app = this.app, R = app.hallEvents; if (!app.eco || !R?.auto || R.blocked() || !live(app) || this.H?.wx?.st || this.H?.wx?.sn) return;
    const P = this._plan(), now = this._now();
    for (const k of ['storm', 'snow']) if (now >= P[k] && !R.isOn(k) && R.force(k)) break;
  }
  frame(dt) { if (!this.app.eco) return; this._stormFrame(); this._snowFrame(dt); }
  clear() { this.flash = 0; this.flashEl.style.opacity = '0'; this.snowM.visible = this.coverM.visible = false; this.thunderK = -1; }
  info() { const W = this.H?.wx || {}; return { plan: W.plan, storm: !!W.st, out: W.st?.out || 0, snow: this.snowK(), fall: this.fallK(), clr: W.sn?.clr?.length || 0, flash: this.flash, fc: this.forecast().map(x => x.k) }; }
}
