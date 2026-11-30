// Lebendigkeit: flackernde Leuchtstoffröhren, Rundumleuchten an Toren/Einfahrt, blinkende Status-LEDs,
// vorbeifahrende Lkw auf der Straße, Tauben unter dem Dach, Feuerkörbe (light_fire-Marken), drehende Ventilatoren/Überwachungskameras.
// Alles prozedural (keine neuen Modelle). Abschaltbar über app.gfx('life').
// Modul (app.use): init · refresh · frame(dt) (läuft auch im Menü) · applySettings()
// Haken für andere Module: life.spin(obj, speed, axis) (Ventilatorblätter) · life.watch(obj) (Überwachungskamera schwenkt)
//   Automatisch erkannt (bei refresh, alle paar Sekunden): Objekte mit userData.part bzw. userData.spin === 'blades' | 'cam'.
import * as THREE from 'three';
import * as A from './assets.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { GLSL_FS } from './fx.js';
import { cloudShader } from './light.js';

const HALL = { x0: -15.6, x1: 15.6, z0: -10.6, z1: 10.6, y0: 4.2, y1: 7.4 };
const R = Math.random, rr = (a, b) => a + R() * (b - a), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const _v = new THREE.Vector3(), _v2 = new THREE.Vector3(), _q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0);

// Strahl der Rundumleuchte: additiver Fächer, weich
const BEAM_VS = 'varying vec2 vUv; varying float vZ; void main(){ vUv = uv; vec4 mv = modelViewMatrix * vec4(position, 1.); vZ = -mv.z; gl_Position = projectionMatrix * mv; }';
const BEAM_FS = /* glsl */`
uniform vec3 uCol; uniform float uK; varying vec2 vUv; varying float vZ;
${GLSL_FS}
void main() { float a = pow(1. - vUv.x, 2.2) * smoothstep(0., .5, vUv.y) * smoothstep(1., .5, vUv.y) * uK * ccSoft(vZ, .3);
  gl_FragColor = vec4(uCol * max(a, 0.), 0.); }`;

export class Life {
  constructor() { this.name = 'life'; this.t = 0; this.spins = []; this.watches = []; this.hands = []; this.beacons = []; this.leds = []; this.cars = []; this.birds = []; this.fires = []; this.flicks = []; this.scanT = 0; }
  init(app) {
    this.app = app; this.root = new THREE.Group(); this.root.name = 'life'; app.scene.add(this.root);
    this._flickers(); this._beacons(); this._leds(); this._traffic(); this._birds();
    this.refresh(); this.applySettings();
  }
  applySettings() {
    this.on = this.app.gfx('life');
    this.root.visible = this.on; for (const b of this.beacons) b.beam.visible = this.on;
    if (!this.on) { for (const f of this.flicks) this._glow(f, 1); for (const F of this.fires) if (F.L) F.L.intensity = F.own ? 0 : F.base; }
  }
  refresh() { this._scan(); this._fires(); }

  // ---------- Positionsklang (Lautstärke nach Abstand, Stereo nach Richtung) ----------
  snd(name, p, vol = 1, range = 40) {
    const a = this.app.audio, cam = this.app.camera; if (!a) return;
    const d = cam.position.distanceTo(p), v = vol * Math.pow(clamp(1 - d / range, 0, 1), 1.5); if (v < .03) return;
    const right = _v2.set(1, 0, 0).applyQuaternion(cam.quaternion), dir = _v.copy(p).sub(cam.position).normalize();
    a.play(name, { vol: v, pan: clamp(right.dot(dir), -.85, .85) });
  }

  // ---------- Leuchtstoffröhren: einzelne Röhren der Halle flackern (Emission je Röhre über eigenes Vertex-Attribut) ----------
  _flickers() {
    const W = this.app.world, mesh = W.hall?.children.find(m => m.material?.name === 'light_warm'); if (!mesh) return;
    const g = mesh.geometry, pos = g.getAttribute('position'), isl = islandIds(g);
    const glow = new Float32Array(pos.count).fill(1); g.setAttribute('aGlow', new THREE.BufferAttribute(glow, 1));
    const m = mesh.material.clone(); m.userData = { ccCloud: true };
    m.onBeforeCompile = sh => { cloudShader(sh, this.app.fx.U);
      sh.vertexShader = 'attribute float aGlow; varying float vGlow;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvGlow = aGlow;');
      sh.fragmentShader = 'varying float vGlow;\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance *= vGlow;'); };
    m.customProgramCacheKey = () => 'ccGlow1'; mesh.material = m;
    this.glowAttr = g.getAttribute('aGlow');
    // Röhre je Lampe: nächste Insel zur Lampen-Marke; zwei Arten: „stirbt“ (oft) und „ab und zu“
    for (const [spot, kind] of [['light_racks', 'dying'], ['light_hall_6', 'rare'], ['light_hall_1', 'rare']]) {
      const s = W.spots[spot]; if (!s) continue;
      let best = -1, bd = 2.5; for (const [id, bb] of isl.boxes) { const d = bb.getCenter(_v).distanceTo(s.p); if (d < bd) { bd = d; best = id; } }
      if (best < 0) continue;
      const verts = []; for (let i = 0; i < pos.count; i++) if (isl.id[i] === best) verts.push(i);
      const L = W.lights.find(l => l.userData.spot === spot);
      this.flicks.push({ kind, verts, L, p: s.p.clone(), next: rr(2, kind === 'dying' ? 6 : 25), burst: 0, sw: 0, level: 1 });
    }
  }
  _glow(f, v) {
    if (f.level === v) return; f.level = v;
    const a = this.glowAttr.array; for (const i of f.verts) a[i] = v; this.glowAttr.needsUpdate = true;
    if (f.L) f.L.intensity = (f.L.userData.base || f.L.intensity) * (.08 + .92 * v);
  }
  _updFlicker(dt) {
    for (const f of this.flicks) {
      if (f.burst > 0) {
        f.burst -= dt; f.sw -= dt;
        if (f.sw <= 0) { f.sw = rr(.03, .11); const on = R() < (f.kind === 'dying' ? .45 : .6); this._glow(f, on ? rr(.75, 1) : rr(.02, .15)); if (on && R() < .5) this.snd('buzz', f.p, .55, 26); }
        if (f.burst <= 0) { this._glow(f, f.kind === 'dying' ? .82 : 1); f.next = f.kind === 'dying' ? rr(3, 9) : rr(18, 45); }
      } else if ((f.next -= dt) <= 0) { f.burst = f.kind === 'dying' ? rr(.4, 1.6) : rr(.2, .6); f.sw = 0; }
    }
  }

  // ---------- Rundumleuchten (Tore + Einfahrt): drehen, solange sich dort etwas bewegt ----------
  _beacons() {
    const sp = this.app.world.spots;
    const base = new THREE.MeshStandardMaterial({ color: '#2b2d30', roughness: .6, metalness: .3 });
    const mk = (p, dock, pole = 0) => {
      const g = new THREE.Group(); g.position.copy(p);
      if (pole) { const pm = new THREE.Mesh(new THREE.CylinderGeometry(.05, .06, pole, 10), base); pm.position.y = -pole / 2; pm.castShadow = true; g.add(pm); }
      const b = new THREE.Mesh(new THREE.CylinderGeometry(.085, .095, .07, 16), base); b.position.y = .035; b.castShadow = true; g.add(b);
      const dm = new THREE.MeshStandardMaterial({ color: '#ffb02e', emissive: '#ff8a00', emissiveIntensity: .3, roughness: .25, transparent: true, opacity: .92 });
      const dome = new THREE.Mesh(new THREE.SphereGeometry(.078, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), dm); dome.position.y = .07; dome.scale.y = 1.5; g.add(dome);
      const grill = new THREE.Mesh(new THREE.TorusGeometry(.08, .006, 4, 16), base); grill.rotation.x = Math.PI / 2; grill.position.y = .12; g.add(grill);
      this.root.add(g);
      // Strahl: zwei gegenüberliegende Fächer (eigene Szene, additiv)
      const bm = this.app.fx.addMaterial(new THREE.ShaderMaterial({ uniforms: { ...this.app.fx.U, uCol: { value: new THREE.Vector3(1, .45, .05) }, uK: { value: 0 } }, vertexShader: BEAM_VS, fragmentShader: BEAM_FS,
        transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor }));
      const beam = new THREE.Group(); beam.position.copy(p).add(new THREE.Vector3(0, .12, 0));
      for (const s of [1, -1]) {
        const pg = new THREE.PlaneGeometry(2.6, .9); pg.translate(1.3, 0, 0);
        for (const rx of [0, Math.PI / 2]) { const q = new THREE.Mesh(pg, bm); q.rotation.set(rx, s > 0 ? 0 : Math.PI, 0); beam.add(q); }
      }
      this.app.fx.scene2.add(beam);
      this.beacons.push({ g, dome, beam, bm, dock, a: R() * 6, on: 0, p: p.clone().add(new THREE.Vector3(0, .12, 0)) });
    };
    for (let i = 1; i <= 3; i++) { const s = sp['spot_shutter_' + i]; if (s) mk(new THREE.Vector3(s.p.x - .25, s.p.y + .55, s.p.z - 2.2), i - 1); }
    const gt = sp.spot_gate; if (gt) mk(new THREE.Vector3(gt.p.x + .4, 2.6, gt.p.z - 4.6), 'gate', 2.6);
  }
  _updBeacons(dt) {
    const st = this.app.stations, eco = this.app.eco;
    let anyMove = false;
    for (let i = 0; i < 3; i++) { const T = st?.trucks?.[i], tr = eco?.S?.trucks?.[i]; if (!T || !tr) continue; const ph = eco.truckPhase(tr).phase; T._mv = ph === 'leaving' || ph === 'arriving' || (T.open > .04 && T.open < .96); anyMove ||= ph === 'leaving' || ph === 'arriving'; }
    const cam = this.app.camera.position;
    for (const b of this.beacons) {
      const want = this.on && (b.dock === 'gate' ? anyMove : !!st?.trucks?.[b.dock]?._mv) ? 1 : 0;
      b.on += (want - b.on) * Math.min(1, dt * 4);
      if (b.on > .01) b.a += dt * 7.5;
      b.beam.rotation.y = b.a; b.beam.visible = b.on > .01;
      // Kuppel blitzt, wenn ein Strahl zur Kamera zeigt
      const dx = cam.x - b.p.x, dz = cam.z - b.p.z, ang = Math.atan2(-dz, dx), face = Math.pow(Math.abs(Math.cos(ang - b.a)), 12);
      b.dome.material.emissiveIntensity = .3 + b.on * (2.5 + 9 * face);
      b.bm.uniforms.uK.value = b.on * .2;
    }
  }

  // ---------- Status-LEDs (eine InstancedMesh) ----------
  _leds() {
    const sp = this.app.world.spots, list = this.leds;
    for (let i = 1; i <= 3; i++) { const s = sp['spot_shutter_' + i]; if (!s) continue;
      list.push({ p: new THREE.Vector3(s.p.x - .12, 1.55, s.p.z + 2.05), f: t => this._dockLed(i - 1, t, 'g') }, { p: new THREE.Vector3(s.p.x - .12, 1.42, s.p.z + 2.05), f: t => this._dockLed(i - 1, t, 'r') }); }
    const geo = new THREE.BoxGeometry(.012, .045, .045), mat = new THREE.MeshBasicMaterial({ color: '#ffffff' });
    this.ledMesh = new THREE.InstancedMesh(geo, mat, 16); this.ledMesh.count = 0; this.ledMesh.frustumCulled = false; this.root.add(this.ledMesh);
    this._ledPlace();
  }
  _ledPlace() {
    // Schacht: Lampe an der Seite des Gehäuses (neben der Mündung)
    const ch = this.app.stations?.chute;
    if (ch && !this.leds.some(l => l.chute)) {
      const bb = new THREE.Box3().setFromObject(ch.obj), d = this.app.world.markWorld(ch, 'm_drop').p;
      for (const k of [0, 1]) this.leds.push({ chute: true, p: new THREE.Vector3(bb.max.x + .006, d.y + .35 - k * .12, d.z + .5), f: t => this._chuteLed(t, k) });
    }
    const m = new THREE.Matrix4(); let n = 0;
    for (const l of this.leds) { m.makeTranslation(l.p.x, l.p.y, l.p.z); this.ledMesh.setMatrixAt(n++, m); }
    this.ledMesh.count = n; this.ledMesh.instanceMatrix.needsUpdate = true;
  }
  _dockLed(i, t, c) {
    const eco = this.app.eco, tr = eco?.S?.trucks?.[i];
    const ph = tr ? eco.truckPhase(tr).phase : 'none';
    if (c === 'g') return ph === 'dock' ? [0, 3, .6] : [0, .05, .01];
    return ph === 'dock' ? [.06, 0, 0] : ph === 'none' ? [.4, 0, 0] : (Math.sin(t * 6) > 0 ? [4, .2, .05] : [.08, 0, 0]);
  }
  _chuteLed(t, k) {
    const st = this.app.stations, wait = st?.chuteQueue?.length > 0;
    if (k === 0) return st?.dropping ? (Math.sin(t * 14) > 0 ? [4, 1.6, 0] : [.2, .05, 0]) : wait ? (Math.sin(t * 3) > -.2 ? [3.6, 1.4, 0] : [.2, .05, 0]) : [.12, .04, 0];
    return wait || st?.dropping ? [.05, .3, .05] : [0, 2.6, .5];
  }
  _updLeds() {
    if (!this.ledMesh) return; const c = new THREE.Color();
    this.leds.forEach((l, i) => { const v = l.f(this.t); c.setRGB(v[0], v[1], v[2]); this.ledMesh.setColorAt(i, c); });
    if (this.ledMesh.instanceColor) this.ledMesh.instanceColor.needsUpdate = true;
  }

  // ---------- Verkehr auf der Straße (x ≈ 48, längs z) ----------
  _traffic() {
    const names = ['p_truck', 'p_truck_heavy', 'p_truck_armor', 'p_truck'].filter(n => A.has(n));
    for (const nm of names) {
      const obj = this.app.world._meshOf(nm); if (!obj) continue;
      const r = A.tpl(nm), wheels = [];
      if (r) for (const [pn, node] of Object.entries(A.partNodes(nm))) {
        const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
        m.decompose(g.position, g.quaternion, g.scale); obj.add(g); if (pn.startsWith('wheel')) { g.userData.rest = g.quaternion.clone(); wheels.push(g); }
      }
      obj.visible = false; this.root.add(obj);
      this.cars.push({ obj, wheels, on: false, z: 0, dir: 1, v: 10, passed: false });
    }
    this.carT = rr(2, 8);
  }
  _updTraffic(dt) {
    if ((this.carT -= dt) <= 0) {
      this.carT = rr(6, 22); const c = this.cars.filter(c => !c.on)[Math.floor(R() * this.cars.length)];
      if (c) { c.on = true; c.dir = R() < .5 ? 1 : -1; c.z = -c.dir * 140; c.v = rr(8.5, 13); c.passed = false; c.obj.visible = true;
        c.obj.position.set(c.dir > 0 ? 46.4 : 50.1, 0, c.z); c.obj.rotation.set(0, c.dir > 0 ? -Math.PI / 2 : Math.PI / 2, 0); }
    }
    const cam = this.app.camera.position;
    for (const c of this.cars) {
      if (!c.on) continue;
      c.z += c.dir * c.v * dt; c.obj.position.z = c.z;
      const roll = c.z * c.dir / .52; for (const w of c.wheels) w.quaternion.copy(w.userData.rest).multiply(_q.setFromAxisAngle(_v.set(0, 0, 1), -roll));
      if (!c.passed && (c.z - cam.z) * c.dir > -6) { c.passed = true; this.snd('passby', _v.set(c.obj.position.x, 1, cam.z), 1, 90); }
      if (Math.abs(c.z) > 145) { c.on = false; c.obj.visible = false; }
    }
  }

  // ---------- Tauben ----------
  _birds() {
    const col = (g, hex) => { const c = new THREE.Color(hex), n = g.getAttribute('position').count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) c.toArray(a, i * 3); g.setAttribute('color', new THREE.BufferAttribute(a, 3)); return g; };
    const part = (geo, hex, s, p, r = [0, 0, 0]) => { const g = geo.index ? geo.toNonIndexed() : geo; g.scale(...s); g.rotateX(r[0]); g.rotateY(r[1]); g.rotateZ(r[2]); g.translate(...p); g.deleteAttribute('uv'); return col(g, hex); };
    const body = mergeGeometries([
      part(new THREE.IcosahedronGeometry(1, 1), '#6b727d', [.075, .07, .14], [0, 0, 0]),
      part(new THREE.IcosahedronGeometry(1, 1), '#6d8a7c', [.05, .05, .055], [0, .05, .08]),          // Hals (grün schimmernd)
      part(new THREE.IcosahedronGeometry(1, 0), '#5d6570', [.04, .04, .045], [0, .085, .125]),        // Kopf
      part(new THREE.ConeGeometry(.012, .035, 4), '#3a3633', [1, 1, 1], [0, .08, .17], [Math.PI / 2, 0, 0]),
      part(new THREE.BoxGeometry(.06, .012, .11), '#4c535d', [1, 1, 1], [0, .015, -.16], [-.15, 0, 0]),
      part(new THREE.ConeGeometry(.008, .05, 4), '#b8665a', [1, 1, 1], [.03, -.07, .01]), part(new THREE.ConeGeometry(.008, .05, 4), '#b8665a', [1, 1, 1], [-.03, -.07, .01]),
    ].map(g => { for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'color'].includes(k)) g.deleteAttribute(k); return g; }));
    body.computeVertexNormals();
    const wingG = s => { const g = new THREE.BufferGeometry(); const v = [0, 0, .06, 0, 0, -.06, .2 * s, 0, -.1, 0, 0, .06, .2 * s, 0, -.1, .17 * s, 0, .03];
      g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.computeVertexNormals(); return col(g, '#69717c'); };
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: .9, side: THREE.DoubleSide });
    const ob = mat.onBeforeCompile; mat.onBeforeCompile = sh => { cloudShader(sh, this.app.fx.U);
      sh.fragmentShader = sh.fragmentShader.replace('getPointLightInfo( pointLight, geometryPosition, directLight );', 'getPointLightInfo( pointLight, geometryPosition, directLight ); directLight.color = min(directLight.color, vec3(1.3));'); };
    mat.userData.ccCloud = true; mat.customProgramCacheKey = () => 'ccBird1'; void ob;
    const n = this.app.settings.quality === 'low' ? 3 : 6;
    for (let i = 0; i < n; i++) {
      const g = new THREE.Group(), b = new THREE.Mesh(body, mat); b.castShadow = true; g.add(b);
      const wl = new THREE.Mesh(wingG(1), mat), wr = new THREE.Mesh(wingG(-1), mat); wl.position.set(.05, .04, .02); wr.position.set(-.05, .04, .02); wl.castShadow = wr.castShadow = true; g.add(wl, wr);
      g.scale.setScalar(1.15); g.visible = false; this.root.add(g);
      this.birds.push({ g, b, wl, wr, st: 'wait', t: rr(.5, 4), perch: -1, fl: 0, path: null, yaw: R() * 6, peck: 0 });
    }
    this.perches = null; this._pq = [];
    setTimeout(() => this._findPerches(), 1500);   // Raycasts erst nach dem Start, je Bild einer (kostet etwas)
  }
  _findPerches() {
    const hall = this.app.world.hall; if (!hall) return;
    const rc = new THREE.Raycaster(), out = [];
    const tryAt = (x, z) => { rc.set(_v.set(x, 7.55, z), _v2.set(0, -1, 0)); rc.far = 3.6; const h = rc.intersectObject(hall, true)[0];
      if (!h || h.point.y < HALL.y0 || !h.face || Math.abs(h.face.normal.y) < .6) return;
      if (out.some(p => p.distanceTo(h.point) < .5)) return;
      out.push(h.point.clone().add(_v.set(0, .005, 0))); };
    // auf den Deckenleuchten (Tauben sitzen gern auf Lampen) und auf Bindern (Zufallspunkte); je Bild ein Raycast
    for (const [n, s] of Object.entries(this.app.world.spots)) if (/^light_(hall|racks|pack)/.test(n)) for (const dx of [-.5, .55]) this._pq.push(() => tryAt(s.p.x + dx, s.p.z + rr(-.05, .05)));
    for (let i = 0; i < 24; i++) this._pq.push(() => tryAt(rr(-14.5, 14.5), rr(-10, 10)));
    this._pq.push(() => {
    this.perches = out.map(p => ({ p, used: false }));
    for (const b of this.birds) { const f = this.perches.filter(q => !q.used); if (!f.length) break; const q = f[Math.floor(R() * f.length)]; q.used = true; b.perch = this.perches.indexOf(q); b.st = 'perch'; b.t = rr(5, 40); b.g.position.copy(q.p); b.g.visible = true; }
    });
  }
  _fly(b, scare = false) {
    const P = this.perches; if (!P?.length) return;
    const free = P.filter((q, i) => !q.used && i !== b.perch); if (!free.length) return;
    const to = free[Math.floor(R() * free.length)], from = b.g.position.clone();
    if (b.perch >= 0) P[b.perch].used = false; to.used = true; b.perch = P.indexOf(to);
    const c1 = from.clone().add(_v.set(rr(-3, 3), rr(.6, 1.4), rr(-3, 3))), c2 = to.p.clone().add(_v.set(rr(-3, 3), rr(.7, 1.5), rr(-3, 3)));
    for (const c of [c1, c2]) { c.x = clamp(c.x, HALL.x0, HALL.x1); c.z = clamp(c.z, HALL.z0, HALL.z1); c.y = clamp(c.y, HALL.y0, HALL.y1); }
    const len = from.distanceTo(c1) + c1.distanceTo(c2) + c2.distanceTo(to.p);
    b.path = new THREE.CubicBezierCurve3(from, c1, c2, to.p.clone()); b.dur = Math.max(1.5, len / rr(4.5, 6.5)); b.fl = scare ? -rr(0, .35) : 0; b.st = 'fly';
    this.snd('flap', from, scare ? 1 : .7, 30);
  }
  _updBirds(dt) {
    if (!this.perches) return;
    const scare = this.app.fx.flashT > 0 || (this.app.stations?.dropping && !this._drop);
    this._drop = !!this.app.stations?.dropping;
    for (const b of this.birds) {
      if (b.st === 'perch') {
        b.t -= dt; b.peck = Math.max(0, b.peck - dt);
        if (R() < dt * .25) b.peck = .35; if (R() < dt * .12) b.yaw += rr(-1.2, 1.2);
        b.g.rotation.set(Math.sin(b.peck / .35 * Math.PI) * .35, b.yaw, 0);
        b.wl.rotation.z = .05; b.wr.rotation.z = -.05;
        if (R() < dt * .02) this.snd('coo', b.g.position, .8, 28);
        if (b.t <= 0 || (scare && b.g.position.distanceTo(this.app.camera.position) < 40)) { this._fly(b, scare); b.t = rr(10, 45); }
      } else if (b.st === 'fly') {
        b.fl += dt; if (b.fl < 0) continue;
        const k = Math.min(1, b.fl / b.dur), e = k < .5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2;
        b.path.getPoint(e, b.g.position); b.path.getTangent(Math.min(.999, e + .001), _v);
        const yaw = Math.atan2(_v.x, _v.z), pitch = -Math.asin(clamp(_v.y, -1, 1)) * .7;
        const turn = ((yaw - b.yaw + Math.PI * 3) % (Math.PI * 2)) - Math.PI; b.yaw = yaw;
        b.g.rotation.set(pitch, yaw, clamp(-turn / Math.max(dt, .001) * .02, -.6, .6));
        const glide = k > .3 && k < .75 && _v.y < .1, flap = glide ? .25 + Math.sin(b.fl * 3) * .08 : Math.sin(b.fl * 34) * 1.05;
        b.wl.rotation.z = flap; b.wr.rotation.z = -flap;
        if (k >= 1) { b.st = 'perch'; b.yaw = yaw; }
      }
    }
  }

  // ---------- Feuerkörbe (light_fire*-Marken aus Halle oder decor.glb) ----------
  _fires() {
    const marks = [];
    for (const [n, s] of Object.entries(this.app.world.spots)) if (n.startsWith('light_fire')) marks.push(s.p.clone());
    const d = A.tpl('decor'); if (d) { d.updateMatrixWorld(true); for (const [n, m] of Object.entries(A.marks(d))) if (n.startsWith('light_fire')) marks.push(m.p.clone().applyMatrix4(d.matrixWorld)); }
    for (const p of marks.slice(0, 3)) {
      if (this.fires.some(F => F.p.distanceTo(p) < .3)) continue;
      // vorhandenes Licht an der Marke übernehmen, sonst eigenes
      let L = null; this.app.scene.traverse(o => { if (!L && o.isPointLight && o.getWorldPosition(_v).distanceTo(p) < .4) L = o; });
      const own = !L; if (own) { L = new THREE.PointLight('#ff7a2e', 16, 7.5, 2); L.position.copy(p).add(_v.set(0, .25, 0)); this.root.add(L); }
      this.fires.push({ p, L, own, base: own ? 16 : L.intensity, acc: 0, sacc: 0 });
    }
  }
  _updFires(dt) {
    for (const F of this.fires) {
      const t = this.t + F.p.x;
      F.L.intensity = F.base * (.72 + .18 * Math.sin(t * 9.1) * Math.sin(t * 3.7 + 1) + .12 * Math.sin(t * 23.3) + .1 * (R() - .5));
      F.acc += dt * 9; while (F.acc > 1) { F.acc--; this.app.fx.emit('ember', _v.copy(F.p).add(_v2.set(rr(-.2, .2), rr(.1, .35), rr(-.2, .2)))); }
      F.sacc += dt * 2.2; while (F.sacc > 1) { F.sacc--; this.app.fx.emit('puff', _v.copy(F.p).add(_v2.set(rr(-.1, .1), .5, rr(-.1, .1))), { s0: .2, s1: 1.4, a: .12, life: 3.2, col: [.25, .23, .22] }); }
    }
  }

  // ---------- Ventilatoren / Überwachungskameras ----------
  spin(obj, speed = 6, axis = 'y') { if (!obj || this.spins.some(s => s.obj === obj)) return; this.spins.push({ obj, rest: obj.quaternion.clone(), speed, axis: axis.isVector3 ? axis : new THREE.Vector3(axis === 'x' ? 1 : 0, axis === 'y' ? 1 : 0, axis === 'z' ? 1 : 0), ph: R() * 6 }); }
  watch(obj, sweep = .6, speed = .25, axis = UP) { if (!obj || this.watches.some(s => s.obj === obj)) return; this.watches.push({ obj, rest: obj.quaternion.clone(), ph: R() * 20, sp: speed * rr(.8, 1.2), sweep, axis }); }
  // bewegliche Deko-Teile aus decor.glb (Welt-Koordinaten) einzeln einsetzen: blades drehen, cam schwenkt, hand_h/hand_m = Uhr (Tageszeit)
  _decorParts() {
    const r = A.tpl('decor'); if (!r || this.decorDone || !this.app.stations?.decor?.grp) return; this.decorDone = true;
    r.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(r.matrixWorld).invert();
    const ax = ud => { try { const a = JSON.parse(ud.axis3); return new THREE.Vector3(a[0], a[1], a[2]); } catch (e) { return new THREE.Vector3(0, 1, 0); } };
    r.traverse(o => {
      const ud = o.userData || {}, k = ud.part; if (!k || o === r) return;
      for (let p = o.parent; p && p !== r; p = p.parent) if (p.userData?.part) return;   // nur oberste Teile
      const g = A.nodeGroup(o), m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld);
      m.decompose(g.position, g.quaternion, g.scale); this.app.stations.decor.grp.add(g);
      if (k === 'blades') this.spin(g, (+ud.spin || 1) * Math.PI * 2, ax(ud));
      else if (k === 'cam') this.watch(g, +ud.sweep || .6, +ud.speed || .25, ax(ud));
      else if (k === 'hand_h' || k === 'hand_m') this.hands.push({ obj: g, rest: g.quaternion.clone(), axis: ax(ud), cw: +ud.cw || -1, h: k === 'hand_h' });
    });
  }
  _scan() {
    this._decorParts();
    this.app.scene.traverse(o => { const k = o.userData?.spin || o.userData?.part; if (k === 'blades') this.spin(o, +(o.userData.speed || 7)); else if (k === 'cam') this.watch(o); });
    this.spins = this.spins.filter(s => s.obj.parent); this.watches = this.watches.filter(s => s.obj.parent);
  }
  _updSpin() {
    const t = this.t;
    for (const s of this.spins) s.obj.quaternion.copy(s.rest).multiply(_q.setFromAxisAngle(s.axis, t * s.speed + s.ph));
    for (const w of this.watches) { const x = Math.sin((t + w.ph) * w.sp), a = Math.sign(x) * Math.pow(Math.abs(x), .45) * w.sweep; w.obj.quaternion.copy(w.rest).multiply(_q.setFromAxisAngle(w.axis, a)); }
    // Wanduhr zeigt die Tageszeit (Morgen 6 Uhr → Abend 20 Uhr)
    const hr = 6 + (this.app.light?.tod ?? .5) * 14;
    for (const h of this.hands) h.obj.quaternion.copy(h.rest).multiply(_q.setFromAxisAngle(h.axis, h.cw * (h.h ? hr / 12 : hr) * Math.PI * 2));
  }

  // ---------- pro Bild ----------
  frame(dt) {
    if (!this.on) return;
    this.t += dt;
    if (this._pq?.length) this._pq.shift()();
    if ((this.scanT -= dt) <= 0) { this.scanT = 3; this._scan(); if (this.app.stations?.chute && !this.leds.some(l => l.chute)) this._ledPlace(); }
    this._updFlicker(dt); this._updBeacons(dt); this._updLeds(); this._updTraffic(dt); this._updBirds(dt); this._updFires(dt); this._updSpin();
  }
}

// Insel-Nummer je Vertex (zusammenhängende Flächen) + Box je Insel
function islandIds(geo) {
  const pos = geo.getAttribute('position'), n = pos.count, idx = geo.index ? geo.index.array : null, key = new Map(), id = new Int32Array(n), par = [];
  for (let i = 0; i < n; i++) { const k = `${Math.round(pos.getX(i) * 500)},${Math.round(pos.getY(i) * 500)},${Math.round(pos.getZ(i) * 500)}`; let j = key.get(k); if (j === undefined) { j = par.length; par.push(j); key.set(k, j); } id[i] = j; }
  const f = x => { while (par[x] !== x) { par[x] = par[par[x]]; x = par[x]; } return x; };
  const tri = idx ? idx.length : n;
  for (let t = 0; t < tri; t += 3) { const a = f(id[idx ? idx[t] : t]), b = f(id[idx ? idx[t + 1] : t + 1]), c = f(id[idx ? idx[t + 2] : t + 2]); par[b] = a; par[f(c)] = a; }
  const boxes = new Map(), v = new THREE.Vector3();
  for (let i = 0; i < n; i++) { id[i] = f(id[i]); if (!boxes.has(id[i])) boxes.set(id[i], new THREE.Box3()); boxes.get(id[i]).expandByPoint(v.fromBufferAttribute(pos, i)); }
  return { id, boxes };
}
