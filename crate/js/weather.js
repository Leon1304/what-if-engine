// Wetter + kleine Atmosphäre-Effekte.
// Regen als Wetterlage: kommt zufällig (Pause 7–18 Spielminuten, Dauer 2,5–6 Spielminuten), zieht mit dunklerem Himmel auf, wird im Spielstand
// gespeichert (alte Stände ohne Wetter laden trocken). Darstellung: Regenstriche draußen (ein Draw-Call, Instancing, reine Funktion der Zeit),
// Spritzer am Boden, Tropfen an offenen Toren, nasse Außenflächen mit Pfützen (light.js über uWet), Regenrauschen (draußen hell, unterm Hallendach dumpf).
// Kleine Effekte: Funken an der Werkbank (Mod angebracht / Bausatz fertig), Dampf am Reaktor, Atemwölkchen nachts draußen.
// Modul (app.use): init · update(dt) (Spielzeit) · frame(dt) · applySettings · save/load/clear
//   Lesen: rain (0..1 aktuell), rainVis (dargestellt), wet (0..1 Nässe), cover (0..1 Bewölkung)  ·  Tests: set(k, wet)
import * as THREE from 'three';
import { GLSL, GLSL_FS, GLSL_OUT } from './fx.js';

const RAIN = { first: 540, gap: [420, 1080], dur: [150, 360], k: [.5, 1], ramp: 22 };   // Spielsekunden
const rr = (a, b) => a + Math.random() * (b - a);
const _v = new THREE.Vector3(), _v2 = new THREE.Vector3();

// Regenstriche: Säulen im Weltraster um die Kamera, fallen mit leichtem Wind, nur draußen; Licht von Himmel und Laternen
const RAIN_VS = /* glsl */`
attribute vec4 aR;
uniform float uK, uS, uH; uniform vec3 uWind;
varying vec2 vUv; varying float vA, vZ; varying vec3 vCol;
${GLSL}
${GLSL_OUT}
void main() {
  vUv = uv; vec3 C = cameraPosition;
  float sp = 8.5 + aR.w * 3.5, fy = mod(aR.y * uH + uTime * sp, uH), age = fy / sp;
  vec3 p = vec3(aR.x * uS + uWind.x * age, C.y + uH * .62 - fy, aR.z * uS + uWind.z * age);
  p.xz = C.xz + mod(p.xz - C.xz + uS * .5, uS) - uS * .5;
  float on = step(fract(aR.w * 7.31 + aR.x * 3.1), uK) * (1. - ccIn(p)) * step(0., p.y);
  vec3 dir = normalize(vec3(uWind.x, -sp, uWind.z)), tc = C - p; float dist = length(tc);
  vec3 side = normalize(cross(dir, tc / max(dist, 1e-3)));
  float w = max(.004, dist * .0012);
  vec3 wp = p + dir * sp * .055 * position.y + side * w * position.x;
  vA = on * .26 * smoothstep(.6, 2.2, dist) * smoothstep(uS * .5, uS * .3, length(p.xz - C.xz)) * min(1., .004 / w * 1.6 + .3);
  vCol = uSkyHor * .55 + uAmb * .8 + uSunCol * .12 + ccLampAt(p) * .5;
  vec4 mv = viewMatrix * vec4(wp, 1.); vZ = -mv.z;
  gl_Position = on > 0. ? projectionMatrix * mv : vec4(2., 2., 2., 1.);
}`;
const RAIN_FS = /* glsl */`
varying vec2 vUv; varying float vA, vZ; varying vec3 vCol;
${GLSL_FS}
void main() {
  float a = vA * (1. - abs(vUv.x * 2. - 1.)) * smoothstep(0., .3, vUv.y) * smoothstep(1., .55, vUv.y) * ccSoft(vZ, .06);
  if (a < .002) discard;
  gl_FragColor = vec4(vCol * a, 0.);
}`;
// Spritzer: flacher Ring + kleine Krone, je Zyklus an neuer Stelle um die Kamera (nur draußen auf dem Boden)
const SPL_VS = /* glsl */`
attribute vec4 aR; attribute float aK;
uniform float uK, uS;
varying vec2 vUv; varying float vA, vZ, vF, vKind; varying vec3 vCol;
${GLSL}
${GLSL_OUT}
void main() {
  vUv = uv; vKind = aK; vec3 C = cameraPosition;
  float per = .45 + aR.w * .35, ph = uTime / per + aR.x * 13.7, cy = floor(ph); vF = fract(ph);
  vec2 hp = fract(sin(vec2(cy * 12.9898 + aR.y * 78.233, cy * 39.346 + aR.z * 11.135)) * vec2(43758.5453, 24634.6345));
  vec3 p = vec3(C.x + (hp.x - .5) * uS, .012, C.z + (hp.y - .5) * uS);
  float d = length(p.xz - C.xz), on = step(fract(aR.w * 5.3 + aR.y * 2.7), uK) * (1. - ccIn(p)) * step(d, uS * .5);
  vec3 wp;
  if (aK < .5) { float r = mix(.03, .17, sqrt(vF)); wp = p + vec3(position.x, 0., position.y) * r * 2.; }
  else { vec3 tc = normalize(C - p), rt = normalize(cross(vec3(0., 1., 0.), tc)); wp = p + rt * position.x * .16 + vec3(0., 1., 0.) * (position.y + .5) * .11; }
  vA = on * (1. - vF) * smoothstep(1.2, 3., distance(C, p)) * smoothstep(uS * .5, uS * .3, d);
  vCol = uSkyHor * .5 + uAmb * .8 + uSunCol * .15 + ccLampAt(p) * .6;
  vec4 mv = viewMatrix * vec4(wp, 1.); vZ = -mv.z;
  gl_Position = on > 0. ? projectionMatrix * mv : vec4(2., 2., 2., 1.);
}`;
const SPL_FS = /* glsl */`
varying vec2 vUv; varying float vA, vZ, vF, vKind; varying vec3 vCol;
${GLSL_FS}
void main() {
  vec2 c = vUv * 2. - 1.; float a;
  if (vKind < .5) a = smoothstep(.12, .0, abs(length(c) - .8)) * .35 * smoothstep(1., .9, length(c));
  else { // Krone: 3 Tröpfchen fliegen auf und fallen zurück
    float t = vF * 2.2, y = -1. + 2.4 * (t - t * t * .55); a = 0.;
    for (int i = 0; i < 3; i++) { float x = (float(i) - 1.) * (.25 + t * .3); vec2 q = (c - vec2(x, y - abs(float(i) - 1.) * .3)) * vec2(1., .55); a += smoothstep(.13, .0, length(q)); }
    a *= step(vF, .55) * .45;
  }
  a *= vA * ccSoft(vZ, .05); if (a < .002) discard;
  gl_FragColor = vec4(vCol * a, 0.);
}`;

export class Weather {
  constructor() { this.name = 'weather'; this.S = this._fresh(0); this.rainVis = 0; this.cover = 0; this.wet = 0; this.breathT = 3; this.steamT = 1; this.dripAcc = 0; }
  get rain() { return this.S.r; }
  _fresh(now) { return { on: false, k: 0, t1: 0, next: now + RAIN.first, r: 0, wet: 0 }; }
  init(app) {
    this.app = app;
    this._build();
    app.on((name, d) => {
      if ((name === 'modded' || name === 'built') && !d?.auto) this._benchSparks(name === 'built' ? 22 : 14);
    });
    this.applySettings();
  }
  applySettings() { this.on = this.app.gfx('weather'); this._mesh(); }
  _build() {
    const fx = this.app.fx, U = fx.U, q = this.app.settings.quality;
    const n = q === 'high' ? 9000 : q === 'mid' ? 5200 : 2500, ns = q === 'high' ? 1400 : 700;
    // Striche: ein Viereck je Tropfen (instanziert)
    const pl = new THREE.PlaneGeometry(1, 1), g = new THREE.InstancedBufferGeometry();
    g.index = pl.index; g.setAttribute('position', pl.getAttribute('position')); g.setAttribute('uv', pl.getAttribute('uv'));
    const r = new Float32Array(n * 4); for (let i = 0; i < r.length; i++) r[i] = Math.random();
    g.setAttribute('aR', new THREE.InstancedBufferAttribute(r, 4)); g.instanceCount = n;
    this.u = { uK: { value: 0 }, uS: { value: 34 }, uH: { value: 16 }, uWind: { value: new THREE.Vector3(.9, 0, .4) } };
    const mk = (vs, fs, u) => fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...U, ...u }, vertexShader: vs, fragmentShader: fs, transparent: true, depthWrite: false,
      blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
    if (this.rainM) { fx.scene2.remove(this.rainM, this.splM); for (const M of [this.rainM, this.splM]) { M.geometry.dispose(); fx.removeMaterial(M.material); } }
    this.rainM = new THREE.Mesh(g, mk(RAIN_VS, RAIN_FS, this.u)); this.rainM.frustumCulled = false; this.rainM.renderOrder = 2;
    // Spritzer: zwei Vierecke je Spritzer (Ring flach, Krone aufrecht)
    const sg = new THREE.InstancedBufferGeometry(), P = [], UV = [], K = [], I = [];
    for (let k = 0; k < 2; k++) { const b = k * 4; P.push(-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, .5, 0); UV.push(0, 0, 1, 0, 1, 1, 0, 1); K.push(k, k, k, k); I.push(b, b + 1, b + 2, b, b + 2, b + 3); }
    sg.setIndex(I); sg.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); sg.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2)); sg.setAttribute('aK', new THREE.Float32BufferAttribute(K, 1));
    const sr = new Float32Array(ns * 4); for (let i = 0; i < sr.length; i++) sr[i] = Math.random();
    sg.setAttribute('aR', new THREE.InstancedBufferAttribute(sr, 4)); sg.instanceCount = ns;
    this.su = { uK: { value: 0 }, uS: { value: 22 } };
    this.splM = new THREE.Mesh(sg, mk(SPL_VS, SPL_FS, this.su)); this.splM.frustumCulled = false; this.splM.renderOrder = 2;
    fx.scene2.add(this.rainM, this.splM); this.q = q;
  }
  _mesh() {
    if (!this.rainM) return;
    if (this.q !== this.app.settings.quality) this._build();
    const vis = this.on && this.rainVis > .01;
    this.rainM.visible = vis; this.splM.visible = vis;
  }
  // ---------- Wetterlage (Spielzeit) ----------
  update(dt) {
    const eco = this.app.eco; if (!eco) return;
    const S = this.S, now = eco.S.time;
    if (!S.on && now >= S.next) { S.on = true; S.k = rr(...RAIN.k); S.t1 = now + rr(...RAIN.dur); if (this.app.started) this.app.ui?.toast?.(this.app.t('weather.rain'), 'info'); }
    else if (S.on && now >= S.t1) { S.on = false; S.next = now + rr(...RAIN.gap); }
    const want = S.on ? S.k : 0; S.r += Math.max(-dt / RAIN.ramp, Math.min(dt / RAIN.ramp, want - S.r));
    S.wet = Math.min(1, Math.max(0, S.wet + dt * (S.r > .05 ? S.r / 40 : -1 / 150)));
  }
  // Tests/Bilder: Regen sofort (k 0 = trocken), Nässe direkt setzen
  set(k, wet = k > 0 ? 1 : 0) {
    const S = this.S, now = this.app.eco?.S.time ?? 0;
    if (k > 0) Object.assign(S, { on: true, k, r: k, t1: now + 300, wet }); else Object.assign(S, { on: false, k: 0, r: 0, wet, next: now + RAIN.gap[0] });
    this.frame(0);
  }
  // ---------- Darstellung (läuft auch im Menü) ----------
  frame(dt) {
    const app = this.app, U = app.fx.U, S = this.S, now = app.eco?.S.time ?? 0;
    this.rainVis = S.r; this.wet = S.wet;
    const pre = !S.on && S.next - now < 70 ? (1 - Math.max(0, S.next - now) / 70) * .7 : 0;
    this.cover = Math.min(1, Math.max(S.r * 1.5, pre));
    U.uRain.value = this.on ? S.r : 0; U.uWet.value = this.on ? S.wet : 0;
    this.u.uK.value = S.r; this.su.uK.value = S.r;
    const t = app.fx.t; this.u.uWind.value.set(.8 + .5 * Math.sin(t * .13), 0, .35 + .3 * Math.sin(t * .09 + 1));
    this._mesh();
    const cam = app.camera.position, inside = indoor(cam, U);
    // Regenrauschen: draußen hell und breit, drinnen dumpf (Trommeln auf dem Blechdach)
    if (S.r > .01) app.audio?.hum?.('rain', S.r * (inside ? .8 : 1), inside ? 2.1 : 7);
    if (!dt) return;
    // Tropfen an offenen Toren
    if (this.on && S.r > .05) {
      this.dripAcc += dt * 14 * S.r;
      const T = app.stations?.trucks || [], W = app.world.spots;
      while (this.dripAcc > 1) {
        this.dripAcc--;
        const open = T.filter(x => x && x.open > .4); if (!open.length) { this.dripAcc = 0; break; }
        const x = open[Math.floor(Math.random() * open.length)], s = W['spot_shutter_' + (x.i + 1)]; if (!s || s.p.distanceTo(cam) > 30) continue;
        app.fx.emit('drip', _v.set(s.p.x + .62, s.p.y - .03, s.p.z + rr(-1.7, 1.7)));
      }
    }
    this._reactorSteam(dt);
    this._breath(dt, inside);
  }
  // Werkbank: Funken am Werkstück (nächste Werkbank zur Kamera)
  _benchSparks(n) {
    const app = this.app, S = app.stations, cam = app.camera.position; if (!S?.benches?.length) return;
    const pos = x => (x.st || x).obj.position, b = S.benches.reduce((a, x) => pos(x).distanceTo(cam) < pos(a).distanceTo(cam) ? x : a);
    if (pos(b).distanceTo(cam) > 8) return;
    const w = S.hung?.(b)?.[0], p = w?.pose?.p ? _v.copy(w.pose.p) : app.world.markWorld(b.st || b, 'm_vise').p.add(_v2.set(0, .15, 0));
    const top = app.world.markWorld(b.st || b, 'm_vise').p;
    app.fx.sparks(p, n, { dir: _v2.set(0, 0, 1).applyQuaternion((b.st || b).obj.quaternion), floor: { x: top.x, y: top.y + .005, z: top.z, r: .95 } }); app.audio?.play('spark');
  }
  // Reaktor dampft leise vor sich hin (lab.js macht die großen Stöße beim Minispiel)
  _reactorSteam(dt) {
    const lab = this.app.lab; if (!lab?.avail?.()) return;
    const st = lab.byType?.('reactor')?.[0]; if (!st || st.obj.position.distanceTo(this.app.camera.position) > 14) return;
    if ((this.steamT -= dt) > 0) return;
    const run = lab.mini?.st === st; this.steamT = run ? rr(.1, .25) : rr(.22, .5);
    const m = this.app.world.markWorld(st, st.marks.m_steam ? 'm_steam' : 'm_in').p;
    for (let i = 0; i < (run ? 2 : 1); i++) this.app.fx.emit('steam', _v.copy(m).add(_v2.set(rr(-.12, .12), 0, rr(-.12, .12))), run ? { a: .24, s1: 1 } : { a: .17, s1: .75 });
  }
  // Atemwölkchen nachts draußen (kalt), selten und zart
  _breath(dt, inside) {
    const app = this.app, L = app.light; if (!this.on || inside || !app.started || (L?.night ?? 0) < .5) return;
    if ((this.breathT -= dt) > 0) return; this.breathT = rr(3.2, 4.8);
    const cam = app.camera, f = _v.set(0, -.13, -.36).applyQuaternion(cam.quaternion).add(cam.position), d = _v2.set(0, 0, -.35).applyQuaternion(cam.quaternion);
    app.fx.emit('breath', f, { v: [d.x, .04, d.z] });
  }
  // ---------- Spielstand ----------
  save() { const S = this.S; return { on: S.on, k: +S.k.toFixed(3), t1: Math.round(S.t1), next: Math.round(S.next), r: +S.r.toFixed(3), wet: +S.wet.toFixed(3) }; }
  load(d) {
    const now = this.app.eco?.S.time ?? 0;
    if (!d || typeof d !== 'object') { this.S = this._fresh(now); this.S.next = now + rr(240, 600); return; }   // alter Spielstand ohne Wetter: trocken, Regen später
    const num = (v, f) => Number.isFinite(+v) ? +v : f;
    this.S = { on: !!d.on, k: num(d.k, .7), t1: num(d.t1, now), next: num(d.next, now + RAIN.first), r: Math.min(1, Math.max(0, num(d.r, 0))), wet: Math.min(1, Math.max(0, num(d.wet, 0))) };
  }
  clear() { this.S = this._fresh(0); }   // neues Spiel beginnt bei Zeit 0 (Laden überschreibt mit load)
}

// Punkt unter einem Dach (Halle 1/2, Labor, Laden)? Gleiche Boxen wie im Shader (light.js → fx.U.uRoof)
export function indoor(p, U) {
  for (let i = 0; i < 6; i++) { const b = U.uRoof.value[i]; if (p.x > b.x && p.x < b.z && p.z > b.y && p.z < b.w && p.y < U.uRoofY.value[i]) return true; }
  return false;
}
