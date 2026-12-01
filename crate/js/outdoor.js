// Leben draußen: Tauben im Hof (picken, laufen, fliegen auf bei Spieler/Lkw/Polizei, landen auf Dachkanten), Verkehr auf der Straße
// (eigene Pkw aus traffic.glb + ab und zu ein Lkw; Scheinwerfer nachts, Bremslichter), Passanten auf dem Gehweg (people.glb f_cust_*),
// Wind in Bäumen, Pflanzen, Efeu und Planen (Vertex-Shader auf geklonten Materialien, vorhandenes onBeforeCompile wird weitergereicht).
// Verkehr weicht aus: Lkw der Firma fahren aus/ein → Autos halten an der Haltelinie, Fußgänger warten; Razzia (Streifenwagen
// unterwegs) → Autos fahren rechts ran und halten, keine neuen Autos. Alles Bild-für-Bild in frame(dt) (läuft auch im Menü).
// Modul (app.use): init · refresh · frame(dt) · applySettings()   Abschaltbar mit app.gfx('life').
// Tests/Bilder: app.outdoor.spawnCar(name, lane, z) · app.outdoor.spawnWalker(z, lane) · app.outdoor.scareAt(p) · app.outdoor.state()
import * as THREE from 'three';
import * as A from './assets.js';
import { GLSL_FS } from './fx.js';
import { birdKit } from './life.js';
import { makePerson, placePerson, removePerson, walk, stepPerson, makeVehicle } from './people.js';

const R = Math.random, rr = (a, b) => a + R() * (b - a), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const _v = new THREE.Vector3(), _v2 = new THREE.Vector3(), _q = new THREE.Quaternion(), Z = new THREE.Vector3(0, 0, 1);

// Straße vor dem Hof läuft längs z (Rechtsverkehr). Bordstein ca. x 44 / 52. Einmündung der Querstraße (Lkw-Weg) bei z −8…8.
const LANES = [{ x: 46.4, dir: 1, curb: -2.2 }, { x: 50.1, dir: -1, curb: 1.3 }];   // curb: so weit rechts ran (Streifenwagen)
const STOP = 11.5, END = 150;                     // Haltelinie (|z|) vor der Einmündung, Ende der Strecke
const WALKS = [{ x: 52.95, dir: 1 }, { x: 53.75, dir: -1 }], WALK_END = 85, XING = 8.2;   // Gehweg Ost, Fußgänger warten vor |z| < XING
const YARD = { x0: 18.5, x1: 40.6, z0: -18.8, z1: 18.8 };   // Hofboden für Tauben
const BAYS = [6, 0, -6];
const PAINTS = ['#7d2226', '#2e5f8a', '#e6e4dc', '#4f5b3a', '#1f2328', '#9aa0a6', '#b8902f', '#4a3a5e', '#2f6b5a', '#b8b2a4', '#8c3b1e', '#d6d2c4'];
const CARS = [['v_sedan', 2], ['v_hatch', 2], ['v_van', 1], ['v_pickup', 1]];

// Wind: Material-Name → Ausschlag (m), Höhe ab/bis (Welt-y, Verlauf), Tempo, n = entlang der Normale (Flattern) statt seitlich
const WIND = [
  [/^hall_leaf_[abc]$/, { a: .075, h0: 1.1, h1: 7.2, f: 1, n: 0 }],
  [/^hall_pine$/, { a: .045, h0: 1.4, h1: 6.5, f: .8, n: 0 }],
  [/^(hall_weed|labr_weed)$/, { a: .04, h0: 0, h1: .8, f: 1.7, n: 0 }],
  [/^hall_ivy_l$/, { a: .012, h0: 0, h1: 3.5, f: 2.3, n: 1 }],
  [/^(hall_tarp_k|labr_tarp_[bg])$/, { a: .022, h0: 0, h1: 2.4, f: 1.5, n: 1 }],
];
const WIND_VS = n => /* glsl */`#include <begin_vertex>
{ vec4 ww = modelMatrix * vec4(transformed, 1.);
  float hk = clamp((ww.y - uWindH.x) / max(.01, uWindH.y - uWindH.x), 0., 1.); hk *= hk;
  float ph = dot(ww.xz, vec2(.11, .07)), tt = uWindT * uWindH.z;
  float gust = .55 + .45 * sin(uWindT * .31 + ww.x * .018 - ww.z * .011) * sin(uWindT * .17 + ww.z * .021);
  ${n ? `float fl = sin(tt * 3.1 + dot(ww.xyz, vec3(1.7, 2.3, 1.3))) * .6 + sin(tt * 5.3 + dot(ww.xyz, vec3(-2.9, 1.1, 2.7))) * .4;
  transformed += objectNormal * fl * uWindA * uWindK * (.4 + gust) * hk;`
  : `vec2 sw = vec2(.8, .35) * gust * .9 + vec2(sin(tt * 1.3 + ph), sin(tt * 1.07 + ph * 1.3)) * .35 * gust + vec2(sin(tt * 4.1 + ph * 5. + ww.y * 3.), cos(tt * 4.7 + ph * 4.)) * .12;
  transformed += transpose(mat3(modelMatrix)) * (vec3(sw.x, 0., sw.y) * uWindA * uWindK * hk);`} }`;

// Scheinwerferkegel + Lichtfleck auf der Straße (eigene Szene fx.scene2, additiv, weich an Geometrie)
const BEAM_VS = 'varying vec2 vUv; varying float vZ, vF; void main(){ vUv = uv; vec4 mv = modelViewMatrix * vec4(position, 1.); vZ = -mv.z; vF = abs(dot(normalize(normalMatrix * normal), normalize(-mv.xyz))); gl_Position = projectionMatrix * mv; }';
const BEAM_FS = /* glsl */`uniform vec3 uCol; uniform float uK, uPool; varying vec2 vUv; varying float vZ, vF;
${GLSL_FS}
void main() { float a;
  if (uPool > .5) { vec2 d = (vUv - .5) * vec2(2., 2.); a = pow(max(0., 1. - dot(d, d)), 1.6) * smoothstep(0., .35, vUv.x) * .55; }
  else a = pow(vUv.y, 3.) * pow(vF, 3.) * .09;
  gl_FragColor = vec4(uCol * max(a * uK * ccSoft(vZ, .25), 0.), 0.); }`;

export class Outdoor {
  constructor() { this.name = 'outdoor'; this.t = 0; this.cars = []; this.walkers = []; this.doves = []; this.windMats = new Map(); this.windU = { uWindT: { value: 0 }, uWindK: { value: 1 } }; }
  init(app) {
    this.app = app; app.outdoor = this;
    this.root = new THREE.Group(); this.root.name = 'outdoor'; app.scene.add(this.root);
    this.carT = rr(1.5, 5); this.walkT = rr(3, 10); this.windT = 0;
    this._cars(); this._doves(); this._wind();
    this.applySettings();
  }
  applySettings() {
    this.on = this.app.gfx('life'); this.root.visible = this.on;
    if (!this.on) { for (const c of this.cars) this._park(c); for (const w of this.walkers) { removePerson(w); (this.walkPool ||= []).push(w); } this.walkers = []; }
    this.windU.uWindK.value = this.on ? 1 : 0;
  }
  refresh() { this._wind(); }
  // Dunkelheit 0..1 (Abend/Nacht): Außenlampen von light.js/weather.js, sonst Sonnenhöhe
  dark() { const U = this.app.fx?.U; return Math.max(U?.uLampK?.value || 0, 1 - sstep(.2, .42, U?.uSunDir?.value?.y ?? 1)); }
  snd(name, p, vol, range) { this.app.life?.snd?.(name, p, vol, range); }

  // =====================================================================
  // Wind
  // =====================================================================
  _wind() {
    this.app.scene.traverse(o => {
      if (!o.isMesh || Array.isArray(o.material) || !o.material?.name || o.material.userData?.wind) return;
      const cfg = WIND.find(([re]) => re.test(o.material.name))?.[1]; if (!cfg) return;
      o.material = this._windMat(o.material, cfg);
    });
  }
  _windMat(src, cfg) {
    if (this.windMats.has(src)) return this.windMats.get(src);
    const m = src.clone(), prev = src.onBeforeCompile, pk = src.customProgramCacheKey, U = this.windU;
    m.userData = { ...src.userData, wind: cfg };
    m.onBeforeCompile = (sh, r) => {
      prev?.call(src, sh, r);                         // z. B. Wolkenschatten/Lightmap anderer Module zuerst
      Object.assign(sh.uniforms, U, { uWindA: { value: cfg.a }, uWindH: { value: new THREE.Vector3(cfg.h0, cfg.h1, cfg.f) } });
      sh.vertexShader = 'uniform float uWindT, uWindK, uWindA; uniform vec3 uWindH;\n' + sh.vertexShader.replace('#include <begin_vertex>', WIND_VS(cfg.n));
    };
    m.customProgramCacheKey = () => pk.call(src) + '|wind' + cfg.n;
    m.needsUpdate = true; this.windMats.set(src, m); this.windMats.set(m, m);
    return m;
  }

  // =====================================================================
  // Verkehr
  // =====================================================================
  _cars() {
    const fx = this.app.fx, mk = (name, truck = false) => {
      if (!A.has(name)) return;
      const V = makeVehicle(this.app, name), obj = V.obj; obj.visible = false; this.root.add(obj);
      const pn = A.partNodes(name), rad = Object.values(pn).find(n => n.userData?.part === 'wheel')?.userData?.radius || (truck ? .52 : .33);
      const c = { name, obj, wheels: V.wheels, truck, rad, on: false, lane: 0, z: 0, v: 0, vmax: 10, off: 0, roll: 0, passed: false, brake: 0, mats: [] };
      // Lack je Wagen, eigene Leuchten-Materialien (nachts hell, Bremslicht)
      const paint = PAINTS[Math.floor(R() * PAINTS.length)], pm = new Map();
      obj.traverse(o => {
        if (!o.isMesh) return; const n = o.material?.name || '';
        if (n === 'trf_paint' || n === 'trf_head' || n === 'trf_tail') {
          if (!pm.has(n)) { const m = o.material.clone(); if (n === 'trf_paint') m.color.set(name === 'v_van' ? (R() < .7 ? '#e6e4dc' : paint) : paint); m.emissive ||= new THREE.Color(); pm.set(n, m); }
          o.material = pm.get(n);
        }
      });
      c.head = pm.get('trf_head'); c.tail = pm.get('trf_tail');
      if (c.head) c.headBase = c.head.emissiveIntensity || 1;
      if (c.tail) c.tailBase = c.tail.emissiveIntensity || 1;
      const bb = new THREE.Box3().setFromObject(obj); c.L = bb.max.x - bb.min.x; c.W = bb.max.z - bb.min.z;
      // Scheinwerferkegel (Marken light_l/light_r, sonst vordere Ecken)
      const r = A.tpl(name), mks = r ? A.marks(r) : {}, lamps = ['light_l', 'light_r'].map(k => mks[k]?.p?.clone() || new THREE.Vector3(bb.max.x, .7, k === 'light_l' ? -.6 : .6));
      const geos = [];
      for (const lp of lamps) { const g = new THREE.ConeGeometry(1.9, 8, 18, 1, true); g.rotateZ(Math.PI / 2); g.rotateZ(-.06); g.translate(lp.x + 4, lp.y - .25, lp.z); geos.push(g); }   // leicht nach unten
      const mat = k => fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...fx.U, uCol: { value: new THREE.Vector3(1, .9, .72) }, uK: { value: 0 }, uPool: { value: k } }, vertexShader: BEAM_VS, fragmentShader: BEAM_FS,
        transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
      const beam = new THREE.Group(); beam.matrixAutoUpdate = false; beam.visible = false;
      c.beamM = mat(0); c.poolM = mat(1);
      for (const g of geos) beam.add(new THREE.Mesh(g, c.beamM));
      const pg = new THREE.PlaneGeometry(7, 3.6); pg.rotateX(-Math.PI / 2); pg.translate(bb.max.x + 3.6, .04, 0);
      const pool = new THREE.Mesh(pg, c.poolM); beam.add(pool);
      fx.scene2.add(beam); c.beam = beam;
      this.cars.push(c);
    };
    for (const [n, k] of CARS) for (let i = 0; i < k; i++) mk(n);
    mk('p_truck_heavy', true);
  }
  _park(c) { c.on = false; c.obj.visible = false; if (c.beam) c.beam.visible = false; }
  // Auto auf eine Spur setzen (Tests/Bilder): lane 0 = Richtung +z, 1 = Richtung −z
  spawnCar(name = null, lane = null, z = null) {
    const free = this.cars.filter(c => !c.on && (!name || c.name === name)); if (!free.length) return null;
    const c = free[Math.floor(R() * free.length)], L = lane ?? (R() < .5 ? 0 : 1), dir = LANES[L].dir;
    c.on = true; c.lane = L; c.z = z ?? -dir * END; c.vmax = c.truck ? rr(8, 10.5) : rr(9.5, 13.5); c.v = c.vmax; c.off = 0; c.passed = false; c.obj.visible = true;
    c.obj.rotation.set(0, dir > 0 ? -Math.PI / 2 : Math.PI / 2, 0); this._placeCar(c);
    return c;
  }
  _placeCar(c) { const l = LANES[c.lane]; c.obj.position.set(l.x + c.off, 0, c.z); c.obj.updateMatrixWorld(true); }
  // Lkw der Firma kreuzen die Straße (Ausfahrt/Einfahrt) → Autos halten, Fußgänger warten
  crossing() {
    const st = this.app.stations, eco = this.app.eco; if (!st?.trucks || !eco?.S?.trucks) return false;
    for (const T of st.trucks) {
      if (!T?.obj?.visible) continue; const tr = eco.S.trucks[T.i]; if (!tr) continue;
      const ph = eco.truckPhase(tr).phase;
      if ((ph === 'leaving' || ph === 'arriving') && T.obj.position.x > 24 && T.obj.position.x < 66) return true;
    }
    return false;
  }
  policeMoving() { const P = this.app.police?.R; return !!P && (P.phase === 'arrive' || P.phase === 'leave'); }
  _updCars(dt) {
    const busy = this.busy = this.crossing(), pol = this.policeMoving();
    if (!pol && (this.carT -= dt) <= 0) {
      this.carT = rr(4.5, 14);
      const L = R() < .5 ? 0 : 1, dir = LANES[L].dir;
      if (!this.cars.some(c => c.on && c.lane === L && Math.abs(c.z + dir * END) < 32)) {
        const pool = this.cars.filter(c => !c.on && (!c.truck || R() < .35));
        const c = pool[Math.floor(R() * pool.length)]; if (c) this.spawnCar(c.name, L);
      }
    }
    const dark = this.dark(), cam = this.app.camera.position, lit = sstep(.3, .75, dark);
    for (const c of this.cars) {
      if (!c.on) continue;
      const l = LANES[c.lane], dir = l.dir, s = c.z * dir;
      let vT = c.vmax, gap = Infinity;
      for (const o of this.cars) { if (o === c || !o.on || o.lane !== c.lane) continue; const d = (o.z * dir - s) - (o.L + c.L) / 2; if (d > -1 && d < gap) gap = d; }
      if (busy && s + c.L / 2 < -STOP + .8) gap = Math.min(gap, -STOP - (s + c.L / 2));   // Haltelinie vor der Einmündung
      if (pol) {                                                                           // Streifenwagen unterwegs: rechts ran, halten – nicht vor der Torzufahrt
        const gz = this.app.world?.spots?.spot_gate?.p?.z ?? -3.8, a0 = (gz - 10) * dir, a1 = (gz + 4) * dir, lo = Math.min(a0, a1), hi = Math.max(a0, a1);
        if (dir > 0 && s + c.L / 2 > lo - .5 && s - c.L / 2 < hi) vT = 7;                   // in der Zufahrt: weiterfahren, bis sie frei ist
        else { vT = 0; if (dir > 0 && s + c.L / 2 <= lo - .5) gap = Math.min(gap, lo - 1 - (s + c.L / 2)); }
      }
      if (gap < Infinity) { const safe = 2.4 + c.v * 1.15; if (gap < safe) vT = Math.min(vT, gap < .6 ? 0 : Math.max(Math.min(1.6, gap), (gap - 1.6) / 1.15)); }   // zum Schluss langsam heranrollen
      const acc = vT - c.v; c.v = Math.max(0, c.v + clamp(acc, -7 * dt, 2.6 * dt)); c.brake += ((acc < -.4 || c.v < .2 ? 1 : 0) - c.brake) * Math.min(1, dt * 8);
      c.off += clamp((pol && c.v < 7.5 ? l.curb : 0) - c.off, -1.4 * dt, 1.4 * dt);
      c.z += dir * c.v * dt; this._placeCar(c);
      c.roll += c.v * dt / c.rad; for (const w of c.wheels) w.quaternion.copy(w.userData.rest).multiply(_q.setFromAxisAngle(Z, -c.roll));
      if (!c.passed && (c.z - cam.z) * dir > -7 && Math.abs(cam.x - l.x) < 45) { c.passed = true; this.snd('passby', _v.set(l.x, 1, cam.z), c.truck ? 1 : .55, 90); }
      // Licht: nachts Scheinwerfer + Kegel, Rücklicht; Bremslicht immer
      if (c.head) c.head.emissiveIntensity = c.headBase * (.12 + 2.6 * lit);
      if (c.tail) c.tail.emissiveIntensity = c.tailBase * (.15 + 1.1 * lit + 2.2 * c.brake);
      c.beam.visible = lit > .02; if (c.beam.visible) { c.beam.matrix.copy(c.obj.matrixWorld); c.beam.matrixWorldNeedsUpdate = true; c.beamM.uniforms.uK.value = lit; c.poolM.uniforms.uK.value = lit; }
      if (s > END) this._park(c);
    }
  }

  // =====================================================================
  // Passanten (Gehweg Ost, nie durch Hof/Halle)
  // =====================================================================
  spawnWalker(z = null, lane = null) {
    if (!this.app.staff?._figure || this.walkers.length >= 4) return null;
    const L = lane ?? (R() < .5 ? 0 : 1), wl = WALKS[L], pool = this.walkPool ||= [];
    const w = pool.length ? pool.splice(Math.floor(R() * pool.length), 1)[0] : makePerson(this.app, 'cust_' + Math.floor(R() * 6));   // Figuren wiederverwenden
    w.lane = L; w.speed = rr(1.15, 1.55); w.act = null; w.dist = 0;
    const z0 = z ?? -wl.dir * WALK_END;
    placePerson(this.app, w, new THREE.Vector3(wl.x + rr(-.15, .15), 0, z0), wl.dir > 0 ? 0 : Math.PI);
    if (w.obj.parent !== this.root) this.root.add(w.obj);
    walk(w, [new THREE.Vector3(wl.x, 0, wl.dir * (WALK_END + 2))]);
    this.walkers.push(w); return w;
  }
  _updWalkers(dt) {
    if ((this.walkT -= dt) <= 0) { this.walkT = rr(9, 26); if (this.walkers.length < 3) this.spawnWalker(); }
    const busy = this.busy;
    const block = w => { const wl = WALKS[w.lane], s = w.pos.z * wl.dir; return busy && s < -XING && s > -XING - 1.6; };   // vor der Einmündung warten
    for (const w of this.walkers) stepPerson(this.app, w, dt, block);
    for (const w of this.walkers.filter(w => w.arrived || Math.abs(w.pos.z) > WALK_END + 1)) { removePerson(w); this.walkers.splice(this.walkers.indexOf(w), 1); (this.walkPool ||= []).push(w); }
  }

  // =====================================================================
  // Tauben im Hof
  // =====================================================================
  _doves() {
    const { body, wingG, mat } = birdKit(this.app), n = this.app.settings.quality === 'low' ? 4 : 8;
    for (let i = 0; i < n; i++) {
      const g = new THREE.Group(), b = new THREE.Mesh(body, mat); b.castShadow = true; g.add(b);
      const wl = new THREE.Mesh(wingG(1), mat), wr = new THREE.Mesh(wingG(-1), mat); wl.position.set(.05, .04, .02); wr.position.set(-.05, .04, .02); wl.castShadow = wr.castShadow = true; g.add(wl, wr);
      g.scale.setScalar(rr(1.05, 1.2)); g.visible = false; this.root.add(g);
      this.doves.push({ g, b, wl, wr, st: 'wait', t: 0, yaw: R() * 6, peck: 0, ph: R() * 6, to: null, perch: -1, fl: 0, path: null, dur: 1, wait: 0 });
    }
    this.ground = null; this.perches = null; this._q = []; this.center = null;
    setTimeout(() => this._survey(), 2500);
  }
  // Hof vermessen: nach oben zeigende Dreiecke aus Halle/Laden im Hofbereich in ein 1-m-Raster (je Bild ein Mesh, Zeitbudget),
  // danach senkrechte Strahlen per Rasterabfrage (schnell, ohne Raycaster über die ganze Halle)
  _survey() {
    const srcs = [this.app.world?.hall, this.app.shop?.grp].filter(Boolean), list = [];
    for (const g of srcs) g.traverse(o => { if (o.isMesh && !o.material?.transparent && !/leaf|pine|weed|ivy|bark/.test(o.material?.name || '')) list.push(o); });
    const X0 = 13.5, X1 = 43.5, Z0 = -21.5, Z1 = 21.5, NX = Math.ceil(X1 - X0), NZ = Math.ceil(Z1 - Z0);
    const tri = [], cells = Array.from({ length: NX * NZ }, () => []);
    this.grid = { X0, Z0, NX, NZ, tri, cells };
    const I = new THREE.Matrix4();
    for (const o of list) { const g = o.geometry, n = g.index ? g.index.count : g.getAttribute('position').count; for (let s0 = 0; s0 < n; s0 += 30000) this._q.push(() => {   // 10 000 Dreiecke je Schritt
      o.updateMatrixWorld(); const p = g.getAttribute('position'), idx = g.index, m = o.matrixWorld, id = m.equals(I), n1 = Math.min(n, s0 + 30000);
      const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), e1 = new THREE.Vector3(), e2 = new THREE.Vector3();
      for (let i = s0; i < n1; i += 3) {
        a.fromBufferAttribute(p, idx ? idx.getX(i) : i); if (!id) a.applyMatrix4(m);
        if (a.x < X0 - 3 || a.x > X1 + 3 || a.z < Z0 - 3 || a.z > Z1 + 3) continue;
        b.fromBufferAttribute(p, idx ? idx.getX(i + 1) : i + 1); c.fromBufferAttribute(p, idx ? idx.getX(i + 2) : i + 2);
        if (!id) { b.applyMatrix4(m); c.applyMatrix4(m); }
        e1.subVectors(b, a); e2.subVectors(c, a); const nx = e1.y * e2.z - e1.z * e2.y, ny = e1.z * e2.x - e1.x * e2.z, nz = e1.x * e2.y - e1.y * e2.x, nl = Math.hypot(nx, ny, nz);
        if (nl < 1e-9 || Math.abs(ny) / nl < .3) continue;   // nur Flächen, auf denen etwas sitzen kann
        const k = tri.length / 10; tri.push(a.x, a.y, a.z, b.x, b.y, b.z, c.x, c.y, c.z, Math.abs(ny) / nl);
        const i0 = Math.max(0, Math.floor(Math.min(a.x, b.x, c.x) - X0)), i1 = Math.min(NX - 1, Math.floor(Math.max(a.x, b.x, c.x) - X0));
        const j0 = Math.max(0, Math.floor(Math.min(a.z, b.z, c.z) - Z0)), j1 = Math.min(NZ - 1, Math.floor(Math.max(a.z, b.z, c.z) - Z0));
        for (let ii = i0; ii <= i1; ii++) for (let jj = j0; jj <= j1; jj++) cells[jj * NX + ii].push(k);
      }
    }); }
    this._q.push(() => this._spots());
  }
  // höchste Fläche unter (x, z) unterhalb von y0
  _ray(x, z, y0 = 14) {
    const G = this.grid; if (!G) return null;
    const i = Math.floor(x - G.X0), j = Math.floor(z - G.Z0); if (i < 0 || j < 0 || i >= G.NX || j >= G.NZ) return null;
    const T = G.tri; let best = null, by = -1e9;
    for (const k of G.cells[j * G.NX + i]) {
      const o = k * 10, ax = T[o], az = T[o + 2], bx = T[o + 3], bz = T[o + 5], cx = T[o + 6], cz = T[o + 8];
      const d = (bz - cz) * (ax - cx) + (cx - bx) * (az - cz); if (Math.abs(d) < 1e-12) continue;
      const u = ((bz - cz) * (x - cx) + (cx - bx) * (z - cz)) / d, v = ((cz - az) * (x - cx) + (ax - cx) * (z - cz)) / d, w = 1 - u - v;
      if (u < -1e-6 || v < -1e-6 || w < -1e-6) continue;
      const y = u * T[o + 1] + v * T[o + 4] + w * T[o + 7];
      if (y <= y0 && y > by) { by = y; best = { p: new THREE.Vector3(x, y, z), ny: T[o + 9] }; }
    }
    return best;
  }
  _spots() {
    const ground = [], perch = [];
    for (let i = 0; i < 260 && ground.length < 60; i++) {
      const x = rr(YARD.x0, YARD.x1), z = rr(YARD.z0, YARD.z1);
      if (x < 27.5 && BAYS.some(b => Math.abs(z - b) < 1.9)) continue;   // Lkw-Stellplätze frei lassen
      const h = this._ray(x, z); if (h && h.p.y < .12 && h.ny > .9) ground.push(h.p);
    }
    for (let i = 0; i < 700 && perch.length < 28; i++) {
      const x = rr(14.5, 43), z = rr(-21, 21), h = this._ray(x, z);
      if (!h || h.p.y < 1.9 || h.p.y > 9.6 || h.ny < .85) continue;
      if (perch.some(q => q.p.distanceTo(h.p) < .7)) continue;
      // Kante: in einer der vier Richtungen fällt es um mehr als 0,7 m ab
      let out = null;
      for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const e = this._ray(x + dx * .42, z + dz * .42, h.p.y + .8); if (!e || e.p.y < h.p.y - .7) { out = [dx, dz]; break; } }
      if (out) perch.push({ p: h.p.clone().add(_v.set(out[0] * .22, .004, out[1] * .22)), yaw: Math.atan2(out[0], out[1]), used: false });
    }
    this.ground = ground; this.perches = perch;
    if (!ground.length) return;
    this._newCenter();
    for (const d of this.doves) {
      if (R() < .25 && this._perchFor(d)) { d.st = 'perch'; d.g.position.copy(this.perches[d.perch].p); d.yaw = this.perches[d.perch].yaw; d.t = rr(6, 30); }
      else { d.g.position.copy(this._groundNear(this.center)); d.st = 'ground'; d.t = rr(.5, 3); }
      d.g.visible = true;
    }
  }
  _threats() {
    const a = this.app, T = [];
    if (a.ui?.mode === 'play' || a.ui?.mode === 'laptop') T.push({ p: a.camera.position, r: 4.3 });
    const st = a.stations, eco = a.eco;
    for (const Tk of st?.trucks || []) { if (!Tk?.obj?.visible || !eco?.S?.trucks?.[Tk.i]) continue; const ph = eco.truckPhase(eco.S.trucks[Tk.i]).phase; if (ph === 'leaving' || ph === 'arriving') T.push({ p: Tk.obj.position, r: 11 }); }
    const pc = a.police?.car?.obj; if (a.police?.R && pc?.visible) T.push({ p: pc.position, r: 14 });
    for (const V of a.vehicles?.list?.() || []) if (V?.obj?.position) T.push({ p: V.obj.position, r: 4 });
    return T;
  }
  _danger(p, T, k = 1) { return T.some(t => (t.p.x - p.x) ** 2 + (t.p.z - p.z) ** 2 < (t.r * k) ** 2); }
  _newCenter(T = []) {
    const ok = this.ground.filter(p => !this._danger(p, T, 1.6));
    this.center = (ok.length ? ok : this.ground)[Math.floor(R() * (ok.length || this.ground.length))].clone();
  }
  _groundNear(c) {
    const near = this.ground.filter(p => p.distanceTo(c) < 3.2);
    const p = near.length ? near[Math.floor(R() * near.length)] : c;
    return p.clone().add(_v.set(rr(-.5, .5), 0, rr(-.5, .5))).setY(p.y + .004);
  }
  _perchFor(d) {
    const P = this.perches; if (!P?.length) return false;
    const free = P.filter((q, i) => !q.used && i !== d.perch); if (!free.length) return false;
    const q = free[Math.floor(R() * free.length)]; if (d.perch >= 0) P[d.perch].used = false; q.used = true; d.perch = P.indexOf(q); return true;
  }
  _flyTo(d, to, yawEnd, delay = 0) {
    const from = d.g.position.clone(), up = Math.max(from.y, to.y);
    const c1 = from.clone().add(_v.set(rr(-2, 2), rr(1.4, 2.6) + (to.y > from.y ? 1 : 0), rr(-2, 2))), c2 = to.clone().add(_v.set(rr(-2, 2), rr(1.2, 2.2) + (up - to.y) * .3, rr(-2, 2)));
    const len = from.distanceTo(c1) + c1.distanceTo(c2) + c2.distanceTo(to);
    d.path = new THREE.CubicBezierCurve3(from, c1, c2, to.clone()); d.dur = Math.max(1.4, len / rr(5, 7)); d.fl = -delay; d.st = 'fly'; d.yawEnd = yawEnd;
    if (delay < .05) this.snd('flap', from, .9, 32);
  }
  // Alle Tauben in der Nähe von p fliegen auf (Tests: app.outdoor.scareAt(p))
  scareAt(p, r = 9, T = this._threats()) {
    for (const d of this.doves) if (d.st === 'ground' && d.g.position.distanceTo(p) <= r) this._scare(d, T, rr(0, .45));
  }
  // auf eine Dachkante/einen Zaun – sind alle besetzt, zu einem ruhigen Futterplatz weiter weg
  _scare(d, T, delay = 0) {
    if (this._perchFor(d)) { const q = this.perches[d.perch]; this._flyTo(d, q.p, q.yaw, delay); d.t = rr(9, 26); return; }
    this._newCenter(T); this._flyTo(d, this._groundNear(this.center), R() * 6, delay);
  }
  _updDoves(dt) {
    if (this._q.length) { const t0 = performance.now(); while (this._q.length && performance.now() - t0 < 3) this._q.shift()(); }
    if (!this.ground?.length) return;
    const T = this._threats(), shot = this.app.fx?.flashT > 0;
    for (const d of this.doves) {
      const g = d.g, b = d.b;
      if (d.st === 'ground') {
        if (this._danger(g.position, T) || (shot && g.position.distanceTo(this.app.camera.position) < 45)) { this._scare(d, T); this.scareAt(g.position, 7, T); continue; }
        d.t -= dt; d.peck = Math.max(0, d.peck - dt);
        if (d.to) {   // trippeln: kleine Schritte, Kopfnicken
          const dx = d.to.x - g.position.x, dz = d.to.z - g.position.z, dist = Math.hypot(dx, dz);
          const yaw = Math.atan2(dx, dz), dy = ((yaw - d.yaw + Math.PI * 3) % (Math.PI * 2)) - Math.PI; d.yaw += clamp(dy, -6 * dt, 6 * dt);
          if (Math.abs(dy) < .5) { const s = Math.min(dist, .34 * dt); g.position.x += Math.sin(d.yaw) * s; g.position.z += Math.cos(d.yaw) * s; d.ph += dt * 13; }
          if (dist < .03) d.to = null;
        } else if (d.t <= 0) {
          d.t = rr(.6, 3.2); const r = R();
          if (r < .5) { const c = this.center; let p = g.position.clone().add(_v.set(rr(-.9, .9), 0, rr(-.9, .9))); if (p.distanceTo(c) > 3.4) p = this._groundNear(c); d.to = p.setY(g.position.y); }
          else if (r < .85) d.peck = .32; else d.yaw += rr(-1.4, 1.4);
        }
        const bob = d.to ? Math.sin(d.ph) : 0;
        b.position.y = Math.abs(bob) * .008; g.rotation.set(Math.sin(d.peck / .32 * Math.PI) * .55 + bob * .07, d.yaw, 0);
        d.wl.rotation.z = .05; d.wr.rotation.z = -.05;
        if (R() < dt * .015) this.snd('coo', g.position, .7, 24);
      } else if (d.st === 'perch') {
        d.t -= dt; d.peck = Math.max(0, d.peck - dt);
        if (R() < dt * .2) d.peck = .3; if (R() < dt * .08) d.yaw += rr(-.8, .8);
        g.rotation.set(Math.sin(d.peck / .3 * Math.PI) * .3, d.yaw, 0); b.position.y = 0; d.wl.rotation.z = .05; d.wr.rotation.z = -.05;
        if (d.t <= 0) {   // wieder runter, wenn der Futterplatz ruhig ist (sonst neuen suchen)
          if (this._danger(this.center, T, 1.5)) this._newCenter(T);
          if (!this._danger(this.center, T, 1.5)) { this.perches[d.perch].used = false; d.perch = -1; this._flyTo(d, this._groundNear(this.center), R() * 6); }
          d.t = rr(6, 18);
        }
      } else if (d.st === 'fly') {
        d.fl += dt; if (d.fl < 0) continue;
        if (d.fl - dt < 0 && d.fl >= 0) this.snd('flap', g.position, .6, 30);
        const k = Math.min(1, d.fl / d.dur), e = k < .5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2;
        d.path.getPoint(e, g.position); d.path.getTangent(Math.min(.999, e + .001), _v2);
        const yaw = Math.atan2(_v2.x, _v2.z), pitch = -Math.asin(clamp(_v2.y, -1, 1)) * .7, turn = ((yaw - d.yaw + Math.PI * 3) % (Math.PI * 2)) - Math.PI; d.yaw = yaw;
        g.rotation.set(pitch, yaw, clamp(-turn / Math.max(dt, .001) * .02, -.6, .6)); b.position.y = 0;
        const glide = k > .3 && k < .72 && _v2.y < .1, flap = glide ? .25 + Math.sin(d.fl * 3) * .08 : Math.sin(d.fl * 32) * 1.05;
        d.wl.rotation.z = flap; d.wr.rotation.z = -flap;
        if (k >= 1) { d.st = d.perch >= 0 ? 'perch' : 'ground'; d.yaw = d.perch >= 0 ? d.yawEnd : yaw; d.t = d.st === 'perch' ? rr(9, 26) : rr(.5, 2); d.to = null; }
      }
    }
  }

  // ---------- Zustand (Tests) ----------
  state() {
    return { cars: this.cars.filter(c => c.on).map(c => ({ name: c.name, lane: c.lane, z: +c.z.toFixed(1), x: +c.obj.position.x.toFixed(2), v: +c.v.toFixed(1) })), busy: !!this.busy,
      walkers: this.walkers.map(w => ({ z: +w.pos.z.toFixed(1), x: +w.pos.x.toFixed(2) })), doves: this.doves.map(d => ({ st: d.st, p: d.g.position.toArray().map(v => +v.toFixed(2)) })),
      ground: this.ground?.length || 0, perches: this.perches?.length || 0, wind: [...new Set(this.windMats.values())].length };
  }

  // ---------- pro Bild ----------
  frame(dt) {
    if (!this.on || dt <= 0) return;
    this.t += dt; this.windU.uWindT.value = this.t;
    this.windU.uWindK.value = this.app.weather?.wind ?? (1 + .6 * (this.app.fx?.U?.uRain?.value || 0));   // stärker bei Regen
    if ((this.windT -= dt) <= 0) { this.windT = 4; this._wind(); }
    this._updCars(dt); this._updWalkers(dt); this._updDoves(dt);
  }
}
