// Fahrbare Luxusautos (EMPIRE.md Phase 3, Leon 05.12.2026): Vantage GT, Bulldog 770, Atlas Prestige, Stiletto X aus assets/cars.glb (b_cars.py).
// Modul app.cars (app.use). Gekaufte Autos (empire.S.cars, nur mit Ausbau „garage3“) stehen an estate.carSpot(i), Front zum Garagentor;
// mehr Autos als Stellplätze → fester Platz auf dem Grundstück (OVER, frei von Wegen/Türen, mit den Kollidern geprüft). Verkauf → weg.
// cars.glb wird erst geladen, wenn es ein Auto gibt (assets.loadFile) – ohne Garage kostet das Modul nichts.
//
// Rahmen je Auto C (wie vehicles.js: Pose = Position + Gier yaw, vorn = −z):
//   obj (Pose) ─ wheelM (Modell, Front +x → −z: Räder, Bremssättel; kippen nicht)
//             └ chassis (Nicken/Wanken um Drehpunkt PIV) ─ bodyM (Modell: Karosserie, Glas, Türen, Lenkrad)
//   Marken (m_seat, m_eye, m_exit_l, light_head_*, light_tail_*, m_exhaust_*) bleiben im Modellrahmen (glTF: x vorn, y oben, z rechts);
//   Welt = bodyM.localToWorld(p). Teile: wheel (Achse y = Blender → glTF −z, rollt mit Weg/Radius, 0/1 lenken mit Ackermann),
//   brake_<i> (lenkt mit, rollt nicht), steer (Lenkrad, dreht um seine lokale y = Lenksäule), door_l/_r (axis z Drehtür bzw. x Flügeltür, open rad).
// Kollision: alle col-Quader (Karosserie, Räder, Türen zu) als kinematischer Körper (Gruppe truck: Spieler läuft nicht durch, lose Ware wird geschoben).
//   Vor jeder Bewegung: Quader (ab 12 cm Höhe) gegen Wände/Zäune/Gebäude/Tore (STATIC), Lkw/Stapler/andere Autos (TRUCK), Kisten/Paletten (CASE)
//   + Fahrbereich (Grundstück Süd + Hof, nie in die Hallen: AREA/HALL) → gleiten (Achsen einzeln) oder stehen bleiben; Aufprall: Klang + Wackeln.
//   Figuren (people.live + Personal + Spieler + Koop): Bremszone voraus (Bremsweg + 0,3 m) → Vollbremsung, Berührzone → steht. Nie hindurch.
// Fahren (arcade, glaubwürdig): Fahrradmodell um die Hinterachse (Radstand aus dem Modell), Lenkwinkel sinkt mit dem Tempo, Querbeschleunigung
//   ≤ μ·g; Gänge mit Drehzahl (FEEL), Höchsttempo auf dem kleinen Gelände 70 % von LUX_CARS.vmax, Beschleunigung aus LUX_CARS.acc;
//   Karosserie nickt (Gas/Bremse) und wankt (Kurve) als gedämpfte Feder. W/S Gas/Bremse/Rückwärts, A/D lenken, Leertaste Handbremse
//   (Hinterräder blockieren, Heck kommt), H Hupe, V Cockpit ↔ Verfolgerkamera (Strahlen gegen Wände: Kamera rückt heran), E aus-/einsteigen.
// Licht: Scheinwerfer (ein SpotLight für das nächste Auto mit Licht, immer in der Szene → feste Lichterzahl, kein Schatten), Tagfahrlicht/Rücklicht
//   über eigene Materialkopien (car_led, car_tail, Rückfahrlicht = hintere car_refl-Dreiecke), Brems-/Rückfahrlicht zusätzlich als Punktlicht
//   (lightpool wählt). Nachts (light.night) automatisch an.
// Klang (synthetisch): Motor je Auto (Zylinderzahl, Drehzahl, Klangfarbe: V12 Coupé, V8 Muscle blubbernd, SUV leise, Hyper kreischend), Reifen,
//   Quietschen, Anlasser, Türen, Hupe, Aufprall, Fehlzündungen beim Gaswegnehmen.
// Spielstand: mods.cars = {p: {id: [x, z, yaw]}, drive} – fehlt der Teil (alte Stände), stehen die Autos auf ihren Stellplätzen (SAVE_VERSION unverändert).
// Koop: Host rechnet; Zeilen coopRows() → coopsync m.car → Gast coopApply (weich nachgeführt). Gast steigt per E (Aktion an den Host) ein,
//   fährt mit seinen Tasten (coopsync KEYS inkl. Leertaste/H), sieht aus dem eigenen Cockpit/Verfolger; Mitspieler sitzen sichtbar am Steuer (coop._seat).
// Schnittstelle: positions() (estate: Tore) · blocks(x, z, r) (guards/staff) · navRects() (guards: Laufraster) · driving(id) (empire: Verkauf)
//   · seat(pid) (coop) · mine() · enter(id) / exit() · state() (Tests)
import * as THREE from 'three';
import * as A from './assets.js';
import { G, GROUPS } from './physics.js';
import { Audio } from './audio.js';
import { LUX_CARS, LUX_CAR_IDS } from './data.js';
import { live as PEOPLE } from './people.js';

const UP = new THREE.Vector3(0, 1, 0);
const grp = (m, f) => ((m & 0xffff) << 16) | (f & 0xffff);
const QG_SOLID = grp(G.PLAYER, G.STATIC | G.TRUCK | G.CASE);   // was ein fahrendes Auto aufhält
const QG_EXIT = grp(G.PLAYER, G.STATIC | G.CASE | G.TRUCK);     // Platz zum Aussteigen
const QG_CAM = grp(0xffff, G.STATIC | G.TRUCK);                 // Verfolgerkamera: nicht in Wände/Fahrzeuge
const AX = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1), z: new THREE.Vector3(0, 1, 0) };   // Blender-Achse → glTF
const R_MDL = new THREE.Quaternion().setFromAxisAngle(UP, Math.PI / 2);   // Modell-Front +x → −z
const HALL = { x0: -36.7, x1: 16.4, z0: -12.5, z1: 11.0 };      // Hallen 1 + 2: dort nie hinein (wie guards.js)
const AREA = { x0: -37.4, x1: 43.4, z0: -22.6, z1: 37.4 };      // Grundstück Süd + Hof (Straße und Nachbarn: nein)
// Überzählige Autos (mehr als Stellplätze): Parkplätze auf dem Grundstück (x, z, Gier), frei von Laufwegen der Wachleute und Toren
const OVER = [[-6.5, 16.4, -Math.PI / 2], [-1.0, 16.4, -Math.PI / 2], [-12.0, 16.4, -Math.PI / 2], [4.4, 16.4, -Math.PI / 2]];
const PIV = .42, LOW = .12, MU = 9.2, BRAKE = 10.5, REV_MAX = 5.2, STEER_K = 4, MAX_STEER = .62;
// Fahrgefühl und Klang je Auto (vmax/acc aus LUX_CARS): Gänge, Leerlauf/Höchstdrehzahl, Zylinder, Klangprofil
const FEEL = {
  coupe:  { gears: 6, idle: 850, red: 7600, cyl: 12, hb: 1.35, horn: [440, 554] },
  muscle: { gears: 5, idle: 700, red: 6200, cyl: 8, hb: 1.5, horn: [370, 466], pops: true },
  suv:    { gears: 6, idle: 650, red: 5800, cyl: 8, hb: 1.15, horn: [330, 415] },
  hyper:  { gears: 7, idle: 1000, red: 9200, cyl: 12, hb: 1.45, horn: [523, 659], pops: true },
};
// Klangfarbe: harm [Verhältnis zum Zündton, Wellenform, Pegel], lp [Grund, ×Drehzahl, ×Gas], blub (Pulsieren, V8), noise, vol
const SND = {
  coupe:  { harm: [[1, 'sawtooth', .34], [2, 'sawtooth', .16], [.5, 'triangle', .26], [3, 'square', .05], [1.5, 'sine', .08]], lp: [420, 2800, 900], blub: 0, noise: .12, vol: .62, q: 1.4 },
  muscle: { harm: [[1, 'sawtooth', .42], [.5, 'square', .38], [.25, 'sine', .4], [2, 'sawtooth', .1]], lp: [240, 1500, 700], blub: .62, blubR: .25, noise: .22, vol: .78, q: 2.2 },
  suv:    { harm: [[1, 'sawtooth', .24], [.5, 'sine', .32], [2, 'triangle', .07]], lp: [200, 700, 260], blub: .12, blubR: .5, noise: .07, vol: .4, q: .9 },
  hyper:  { harm: [[1, 'sawtooth', .3], [2, 'sawtooth', .26], [3, 'square', .1], [4, 'sawtooth', .07], [.5, 'triangle', .14]], lp: [800, 5200, 1600], blub: 0, noise: .18, vol: .7, q: 2.6 },
};
const DOOR_T = { swing: [.42, .5], gull: [.85, .9] };   // s öffnen / schließen
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const ang = d => { while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return d; };
const sstep = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
const fwd = (yaw, o = new THREE.Vector3()) => o.set(-Math.sin(yaw), 0, -Math.cos(yaw));
const r2 = v => Math.round(v * 100) / 100, r3 = v => Math.round(v * 1000) / 1000, r4 = v => Math.round(v * 10000) / 10000;
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _m = new THREE.Matrix4(), _s = new THREE.Vector3();

// ---------- Klänge (synthetisch, wie estate.js) ----------
const AP = Audio.prototype;
AP.s_car_start = function (t, o) {   // Anlasser orgelt, Motor springt an
  const b = this._bus(.45 * (o.vol ?? 1), .15), n = 5;
  for (let i = 0; i < n; i++) { this._osc(b, 'square', 58 + i * 3, t + i * .13, .1, { gain: .12, f2: 40 }); this._nz(b, t + i * .13, .08, { type: 'lowpass', f: 600, gain: .25, brown: true }); }
  this._osc(b, 'sawtooth', 210, t, .7, { gain: .05, f2: 260, curve: 'lin' });
  const c = t + n * .13; this._osc(b, 'sine', 70, c, .45, { gain: .5, f2: 46 }); this._nz(b, c, .5, { type: 'lowpass', f: 900, f2: 200, gain: .55, brown: true });
  this._osc(b, 'sawtooth', (o.f || 40) * 1.8, c, .7, { gain: .14, f2: o.f || 40, a: .02 }); return n * .13 + .8;
};
AP.s_car_door = function (t, o) {   // o.shut: Tür fällt satt ins Schloss · sonst Griff/Schloss klickt · o.gull: Gasdruckfeder zischt
  const b = this._bus(.42 * (o.vol ?? 1), .12);
  if (o.shut) { this._osc(b, 'sine', 82, t, .22, { gain: .7, f2: 46 }); this._nz(b, t, .12, { type: 'lowpass', f: 700, f2: 180, gain: .55 }); this._metal(b, t + .01, 900, .08, .05); if (o.gull) this._nz(b, t - .2, .25, { type: 'highpass', f: 2400, gain: .1, a: .05 }); return .35; }
  this._nz(b, t, .03, { type: 'highpass', f: 3000, gain: .4 }); this._metal(b, t + .02, 1900, .06, .06); this._osc(b, 'sine', 160, t + .03, .08, { gain: .15, f2: 120 });
  if (o.gull) this._nz(b, t + .05, .75, { type: 'highpass', f: 2600, f2: 1800, gain: .12, a: .1 });
  return o.gull ? .85 : .2;
};
AP.s_car_horn = function (t, o) {   // zweitönige Fanfare
  const b = this._bus(.4 * (o.vol ?? 1), .2), d = o.d || .45, f = o.f || [415, 523];
  for (const x of f) { this._osc(b, 'square', x, t, d, { gain: .09, a: .01, curve: 'lin' }); this._osc(b, 'sawtooth', x * 1.004, t, d, { gain: .05, a: .01, curve: 'lin' }); }
  return d + .05;
};
AP.s_car_hit = function (t, o) {   // Aufprall: dumpfer Schlag, Blech knirscht
  const k = clamp(o.k ?? .6, .15, 1), b = this._bus(.75 * (o.vol ?? 1) * (.4 + k * .6), .25);
  this._osc(b, 'sine', 70, t, .35, { gain: .9, f2: 34 }); this._nz(b, t, .25, { type: 'lowpass', f: 1200, f2: 200, gain: .7 });
  this._nz(b, t + .02, .35 * k + .1, { f: 2400, q: .8, gain: .25 * k }); this._metal(b, t + .01, 420, .4, .2 * k, [1, 2.3, 3.9, 5.1]);
  return .6;
};
AP.s_car_pop = function (t, o) {   // Fehlzündungen im Auspuff beim Gaswegnehmen
  const b = this._bus(.5 * (o.vol ?? 1), .2), n = 2 + Math.floor(Math.random() * 3);
  for (let i = 0; i < n; i++) { const d = t + i * (.05 + Math.random() * .07); this._nz(b, d, .05, { type: 'lowpass', f: 1400, gain: .55, brown: true }); this._osc(b, 'sine', 90 + Math.random() * 40, d, .05, { gain: .4, f2: 50 }); }
  return .5;
};
// Motor als Dauerklang je Auto (key): s = { rpm 0..1, thr 0..1, on 0..1, v (m/s), skid 0..1, pos, own (Hörer sitzt drin) }. Ohne Aufruf (> 0,25 s) blendet er aus.
AP.carEngine = function (key, prof, s) {
  if (!this.ctx || this.ctx.state !== 'running') return;
  const c = this.ctx, t = c.currentTime, E = this._cars || (this._cars = {});
  let h = E[key];
  if (!h) {
    if (!(s.on > .001)) return;
    const out = c.createGain(); out.gain.value = 0;
    const pan = c.createStereoPanner ? c.createStereoPanner() : null;
    if (pan) { out.connect(pan); pan.connect(this.sfx); } else out.connect(this.sfx);
    const wet = c.createGain(); wet.gain.value = .12; out.connect(wet); wet.connect(this.verb);
    const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.Q.value = prof.q || 1.2; const am = c.createGain(); am.gain.value = 1; lp.connect(am); am.connect(out);
    h = E[key] = { out, pan, lp, am, osc: [], last: 0 };
    for (const [ratio, type, g] of prof.harm) { const o = c.createOscillator(), og = c.createGain(); o.type = type; o.frequency.value = 40 * ratio; og.gain.value = g; o.connect(og); og.connect(lp); o.start(); h.osc.push([o, ratio]); }
    if (prof.blub) { const l = c.createOscillator(), lg = c.createGain(); l.frequency.value = 10; lg.gain.value = prof.blub * .5; l.connect(lg); lg.connect(am.gain); l.start(); am.gain.value = 1 - prof.blub * .35; h.lfo = l; }
    const noise = (buf, type, f, q) => { const n = c.createBufferSource(), fl = c.createBiquadFilter(), g = c.createGain(); n.buffer = buf; n.loop = true; fl.type = type; fl.frequency.value = f; fl.Q.value = q; g.gain.value = 0; n.connect(fl); fl.connect(g); g.connect(out); n.start(); return [fl, g]; };
    [h.nf, h.ng] = noise(this.brownBuf, 'bandpass', 200, .8);   // Ansaugen/Auspuff
    [h.rf, h.rg] = noise(this.noiseBuf, 'lowpass', 420, .5);    // Reifen und Fahrtwind
    [h.sf, h.sg] = noise(this.noiseBuf, 'bandpass', 1350, 5);   // Quietschen (Handbremse, Vollbremsung)
    h.timer = setInterval(() => { if (performance.now() - h.last > 250) h.out.gain.setTargetAtTime(0, this.ctx.currentTime, .1); }, 120);
  }
  h.last = performance.now();
  let k = 1, pn = 0; const L = this.L, p = s.pos;
  if (p && L && !s.own) { const dx = p.x - L.x, dz = p.z - L.z, d = Math.hypot(dx, dz); k = Math.max(0, 1 - d / 48) ** 1.3; const rx = Math.cos(L.yaw), rz = -Math.sin(L.yaw); pn = d > .5 ? (dx * rx + dz * rz) / d * .7 : 0; }
  const f0 = prof.cyl / 2 * prof.rpm / 60;
  for (const [o, r] of h.osc) o.frequency.setTargetAtTime(Math.max(8, f0 * r), t, .035);
  if (h.lfo) h.lfo.frequency.setTargetAtTime(Math.max(2, f0 * (prof.blubR || .25)), t, .05);
  h.lp.frequency.setTargetAtTime(prof.lp[0] + prof.lp[1] * s.rpm + prof.lp[2] * s.thr - (s.own && s.ego ? 120 : 0), t, .05);
  h.nf.frequency.setTargetAtTime(Math.max(60, f0 * 2), t, .05); h.ng.gain.setTargetAtTime(s.on * prof.noise * (.25 + s.thr), t, .05);
  h.rf.frequency.setTargetAtTime(300 + Math.min(1, s.v / 20) * 900, t, .1); h.rg.gain.setTargetAtTime(Math.min(1, s.v / 18) * .22, t, .1);
  h.sg.gain.setTargetAtTime(s.skid * .16, t, .04);
  h.out.gain.setTargetAtTime(k * (s.on * prof.vol * (.5 + .5 * s.thr) + (s.v > .3 || s.skid ? .35 : 0)), t, .06);
  if (h.pan) h.pan.pan.setTargetAtTime(pn, t, .05);
};

// zwei gedrehte Rechtecke (Mitte, Achse a/b, halbe Maße) überschneiden sich? (Trennachsen)
function obb2(c1, a1, b1, ha1, hb1, c2, a2, b2, ha2, hb2) {
  const d = [c2[0] - c1[0], c2[1] - c1[1]], dot = (u, v) => u[0] * v[0] + u[1] * v[1];
  for (const ax of [a1, b1, a2, b2]) {
    const r1 = ha1 * Math.abs(dot(a1, ax)) + hb1 * Math.abs(dot(b1, ax)), r2 = ha2 * Math.abs(dot(a2, ax)) + hb2 * Math.abs(dot(b2, ax));
    if (Math.abs(dot(d, ax)) > r1 + r2) return false;
  }
  return true;
}
export class Cars {
  constructor() {
    this.name = 'cars'; this.list = []; this.by = {}; this.loading = null; this.pending = null; this.camMode = 'ego'; this.drv = null; this.figT = -1; this.figs = [];
    this.navT = 0; this.fixExit = null; this.lastKey = ''; this.towAfter = 45; this.hintAfter = 10;   // s: Abschleppen (Auto ohne Fahrer) / Hinweis an den Fahrer
  }
  init(app) {
    this.app = app; app.cars = this;
    // Haken ganz vorn (nach allen anderen eingehängt): am Steuer gehören alle Tasten dem Auto, Koop-Gast lokal (Kamera, Hupe)
    app.hooks.unshift({ owner: 'cars', use: ia => this._use(ia), key: (code, ia) => this._key(code, ia), primary: () => !!this._local(), secondary: () => !!this._local(), prompt: (ia, P) => this._prompt(ia, P) });
    // Scheinwerfer: ein SpotLight, immer in der Szene (Stärke ~0 = aus) → Lichterzahl bleibt fest, keine Shader-Neuübersetzung
    const S = this.spot = new THREE.SpotLight('#f4f1ff', 1e-4, 34, .5, .55, 1.4); S.castShadow = false; S.position.set(0, -50, 0); S.target.position.set(0, -50, -1);
    S.name = 'car_headlights'; app.scene.add(S, S.target);
    this._hud();
  }
  get R() { return this.app.phys.R; }
  // ---------- Soll-Zustand: gekaufte Autos (nur mit Garage) ----------
  want() { const app = this.app; if (!app.eco?.has?.('garage3')) return []; return Object.keys(app.empire?.S?.cars || {}).filter(id => LUX_CARS[id]); }
  spots() { const E = this.app.estate, out = []; for (let i = 0; i < 8; i++) { const s = E?.carSpot?.(i); if (!s) break; out.push(s); } return out; }
  refresh() { this._sync(); }
  _sync() {
    const want = this.want();
    for (const C of [...this.list]) if (!want.includes(C.id)) this._remove(C);
    if (!want.length) return;
    if (!A.isLoaded('cars')) { if (!this.loading) this.loading = A.loadFile('cars').then(ok => { this.loading = null; if (ok) { this._sync(); this.app.warmShaders?.(); } }); return; }
    let made = false;
    for (const id of want) if (!this.by[id] && A.has('car_' + id)) { const C = this._make(id); if (C) { this.list.push(C); this.by[id] = C; made = true; } }
    if (!made) return;
    this.list.sort((a, b) => want.indexOf(a.id) - want.indexOf(b.id));
    for (const C of this.list) if (C.fresh) { C.fresh = false; this._park(C, this.pending?.p?.[C.id]); }
    if (this.app.coop?.guest && this.lastRows) this.coopApply(this.lastRows);
    if (this.pending && want.every(id => this.by[id])) { if (this.pending.drive && this.by[this.pending.drive]) this.fixExit = this.by[this.pending.drive]; this.pending = null; }
    this.app.warmShaders?.();
  }
  // Stellplatz: Garage (Front zum nächsten Garagentor) bzw. Überlauf auf dem Grundstück
  homePose(C) {
    const sp = this.spots(), used = new Set(this.list.filter(o => o !== C).map(o => o.home));
    let k = C.home; if (k == null || used.has(k)) { k = 0; while (used.has(k)) k++; }
    C.home = k;
    if (k < sp.length) {
      const s = sp[k], E = this.app.estate, door = (E?.doors || []).filter(D => D.kind === 'garage_door').sort((a, b) => a.mid.distanceTo(s.p) - b.mid.distanceTo(s.p))[0];
      const d = door ? door.mid.clone().sub(s.p) : new THREE.Vector3(0, 0, -1);
      return { p: s.p.clone().setY(0), yaw: Math.atan2(-d.x, -d.z) };
    }
    for (let j = k - sp.length; j < OVER.length; j++) { const [x, z, y] = OVER[j], p = new THREE.Vector3(x, 0, z); if (!this._hits(C, p, y)) return { p, yaw: y }; }
    const [x, z, y] = OVER[0]; return { p: new THREE.Vector3(x, 0, z), yaw: y };
  }
  overflowFree() { const C = this.list[0]; if (!C) return null; return OVER.map(([x, z, y]) => !this._hits(C, new THREE.Vector3(x, 0, z), y)); }
  _park(C, saved) {
    const h = this.homePose(C);
    if (saved && saved.length >= 3 && saved.every(Number.isFinite)) { C.pos.set(saved[0], 0, saved[1]); C.yaw = saved[2]; C.check = 3; }   // gespeicherte Lage: nach dem nächsten Physikschritt prüfen
    else { C.pos.copy(h.p); C.yaw = h.yaw; }
    C.v = 0; C.steer = 0; this._apply(C, true); this._pose(C, 0);
  }
  // ---------- Aufbau ----------
  _make(id) {
    const app = this.app, name = 'car_' + id, r = A.tpl(name); if (!r) return null;
    const ud = r.userData || {}, obj = new THREE.Group(), chassis = new THREE.Group(), bodyM = new THREE.Group(), wheelM = new THREE.Group();
    obj.name = name; obj.userData.noBatch = true;   // fährt: nie bündeln (batch.js)
    wheelM.quaternion.copy(R_MDL); chassis.position.y = PIV; bodyM.quaternion.copy(R_MDL); bodyM.position.y = -PIV;
    obj.add(wheelM, chassis); chassis.add(bodyM);
    const body = A.bodyGroup(name); bodyM.add(body);
    const rinv = new THREE.Matrix4().copy(r.matrixWorld).invert();
    const C = { id, name: LUX_CARS[id].name, spec: LUX_CARS[id], feel: FEEL[id] || FEEL.coupe, snd: SND[id] || SND.coupe, ud, plate: ud.plate || '', obj, chassis, bodyM, wheelM, bodyG: body,
      wheels: [], brakes: [], steerW: null, doors: {}, pos: new THREE.Vector3(), yaw: 0, v: 0, steer: 0, dist: 0, pitch: 0, pv: 0, rollA: 0, rv: 0, yawRate: 0,
      gear: 1, rpm: 0, shiftT: 0, engine: 0, startT: 0, thr: 0, brk: 0, hand: 0, rev: false, lights: 0, hornT: 0, hornCd: 0, shake: 0, skid: 0, block: null,
      by: null, enterT: 0, restT: 9, rest: true, home: null, fresh: true, check: 0, vPrev: 0, look: 0, lastYaw: 0, hitCd: 0, popCd: 0 };
    for (const [, node] of Object.entries(A.partNodes(name))) {
      const pud = node.userData || {}, g = A.nodeGroup(node, true); _m.multiplyMatrices(rinv, node.matrixWorld).decompose(g.position, g.quaternion, g.scale);
      const rest = g.quaternion.clone();
      if (pud.part === 'wheel') {
        wheelM.add(g); const ax = AX[pud.axis] || AX.y;
        C.wheels.push({ g, rest, i: +pud.idx || 0, r: +pud.radius || .34, steer: !!+pud.steer, ax: ax.clone().applyQuaternion(rest.clone().invert()), x: g.position.x, z: g.position.z });
      } else if (/^brake_/.test(pud.part || '')) { wheelM.add(g); C.brakes.push({ g, rest, i: +pud.wheel || 0, steer: !!+pud.steer, z: g.position.z }); }
      else if (pud.part === 'steer') { bodyM.add(g); C.steerW = { g, rest }; }
      else if (/^door_[lr]$/.test(pud.part || '')) {
        bodyM.add(g); const kind = pud.kind || (pud.axis === 'x' ? 'gull' : 'swing');
        C.doors[pud.part.slice(5)] = { g, rest, axis: AX[pud.axis] || AX.z, open: +pud.open || 1.1, kind, v: 0, hold: 0 };
      } else bodyM.add(g);
    }
    C.wheels.sort((a, b) => a.i - b.i);
    const fr = C.wheels.filter(w => w.steer), rr = C.wheels.filter(w => !w.steer);
    C.axF = fr.length ? fr.reduce((s, w) => s + w.x, 0) / fr.length : 1.4; C.axR = rr.length ? rr.reduce((s, w) => s + w.x, 0) / rr.length : -1.4;
    C.L = Math.max(1.5, +ud.wheelbase || (C.axF - C.axR)); C.track = +ud.track || 1.6;
    C.doorKind = ud.doors || C.doors.l?.kind || 'swing';
    // Marken im Modellrahmen
    const M = A.marks(r); C.marks = M;
    C.seat = M.m_seat?.p.clone() || new THREE.Vector3(-.4, .4, -.37); C.eye = M.m_eye?.p.clone() || C.seat.clone().add(new THREE.Vector3(-.1, .65, 0));
    C.exitL = M.m_exit_l?.p.clone() || new THREE.Vector3(C.seat.x + .15, 0, -1.55);
    C.heads = Object.entries(M).filter(([n]) => /^light_head_/.test(n)).map(([, m]) => m);
    C.tails = Object.entries(M).filter(([n]) => /^light_tail_/.test(n)).map(([, m]) => m);
    C.exh = Object.entries(M).filter(([n]) => /^m_exhaust_/.test(n)).map(([, m]) => m.p.clone());
    // Kollision im obj-Rahmen; Abfrage-Quader ab LOW (Bordsteine/Matten zählen nicht)
    const Rm = new THREE.Matrix4().makeRotationFromQuaternion(R_MDL);
    C.boxes = A.colBoxes(r, r).map(b => { const c = new THREE.Vector3().fromArray(b.c).applyMatrix4(Rm), q = R_MDL.clone().multiply(new THREE.Quaternion().fromArray(b.q)); return { c: c.toArray(), h: b.h.slice(), q: q.toArray() }; });
    if (!C.boxes.length) C.boxes = [{ c: [0, .7, 0], h: [.95, .6, 2.3], q: [0, 0, 0, 1] }];
    C.qboxes = [];
    for (const b of C.boxes) {
      let lo = b.c[1] - b.h[1], hi = b.c[1] + b.h[1]; lo = Math.max(lo, LOW); if (hi - lo < .02) continue;
      const h = new THREE.Vector3(Math.max(.01, b.h[0] - .015), (hi - lo) / 2, Math.max(.01, b.h[2] - .015));
      C.qboxes.push({ c: new THREE.Vector3(b.c[0], (lo + hi) / 2, b.c[2]), h, q: new THREE.Quaternion().fromArray(b.q), shape: new this.R.Cuboid(h.x, h.y, h.z) });
    }
    // Umriss (Draufsicht) aus der sichtbaren Hülle: halbe Breite/Länge, Mitte
    obj.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(obj);
    C.hw = Math.max(.7, (bb.max.x - bb.min.x) / 2); C.hl = Math.max(1.6, (bb.max.z - bb.min.z) / 2); C.cz = (bb.max.z + bb.min.z) / 2; C.height = bb.max.y;
    // Leuchten: eigene Materialkopien (Tagfahr-/Scheinwerfer, Rück-/Bremslicht, Rückfahrlicht = hintere Reflektor-Dreiecke)
    this._lamps(C);
    C.owner = { type: 'car', C };
    C.body = app.phys.addBody({ boxes: C.boxes, pos: C.pos, quat: _q.identity(), type: 'kinematic', groups: GROUPS.truck, owner: C.owner });
    app.scene.add(obj);
    return C;
  }
  _lamps(C) {
    const cut = C.tails.length ? Math.min(...C.tails.map(m => m.p.x)) + .7 : -1.6;
    const mk = (src, n) => { const m = src.clone(); m.name = src.name; m.userData = { ...src.userData, car: C.id, lamp: n }; return m; };
    let head = null, tail = null, rev = null;
    C.bodyG.traverse(o => {
      if (!o.isMesh) return; const n = o.material?.name;
      if (n === 'car_led') { head ||= mk(o.material, 'head'); o.material = head; }
      else if (n === 'car_tail') { tail ||= mk(o.material, 'tail'); o.material = tail; }
      else if (n === 'car_refl' && o.geometry.index) {   // hintere Dreiecke → zweite Materialgruppe (Rückfahrlicht)
        const g = o.geometry, idx = g.index.array, pos = g.attributes.position, front = [], back = [];
        for (let i = 0; i + 2 < idx.length; i += 3) { const x = (pos.getX(idx[i]) + pos.getX(idx[i + 1]) + pos.getX(idx[i + 2])) / 3; (x < cut ? back : front).push(idx[i], idx[i + 1], idx[i + 2]); }
        if (!back.length) return;
        rev ||= mk(o.material, 'rev'); rev.emissive = new THREE.Color('#f4f6ff'); rev.emissiveIntensity = 0;
        g.setIndex([...front, ...back]); g.clearGroups(); g.addGroup(0, front.length, 0); g.addGroup(front.length, back.length, 1);
        o.material = [o.material, rev];
      }
    });
    C.mHead = head; C.mTail = tail; C.mRev = rev;
    C.base = { head: head?.emissiveIntensity ?? 0, tail: tail?.emissiveIntensity ?? 0 };
    // Punktlichter hinten (Bremse rot, Rückwärts weiß): Stärke 0 = aus (lightpool zählt sie dann nicht)
    const rear = C.tails.length ? C.tails.reduce((s, m) => s.add(m.p), new THREE.Vector3()).multiplyScalar(1 / C.tails.length) : new THREE.Vector3(-2.3, .8, 0);
    C.rear = rear.clone().add(new THREE.Vector3(-.25, -.1, 0));
    C.lBrake = new THREE.PointLight('#ff2418', 0, 6, 2); C.lBrake.position.copy(C.rear); C.lBrake.visible = false; C.bodyM.add(C.lBrake);
    C.lRev = new THREE.PointLight('#f2f4ff', 0, 7, 2); C.lRev.position.copy(C.rear).add(new THREE.Vector3(-.1, -.2, 0)); C.lRev.visible = false; C.bodyM.add(C.lRev);
    C.front = C.heads.length ? C.heads.reduce((s, m) => s.add(m.p), new THREE.Vector3()).multiplyScalar(1 / C.heads.length) : new THREE.Vector3(2.3, .6, 0);
    C.aim = (() => { try { const a = JSON.parse(C.heads[0]?.ud?.aim || '[1,-0.06,0]'); return new THREE.Vector3(a[0], a[1], a[2]).normalize(); } catch (e) { return new THREE.Vector3(1, -.06, 0); } })();
  }
  _remove(C) {
    if (C.by != null) this._release(C, true);
    C.obj.parent?.remove(C.obj); if (C.body) this.app.phys.removeBody(C.body); C.body = null;
    this.list = this.list.filter(x => x !== C); delete this.by[C.id];
    this.app.events?.('carGone', { id: C.id });
  }
  clear() {
    for (const C of [...this.list]) { if (C.by === 0) this._unride(); C.obj.parent?.remove(C.obj); if (C.body) this.app.phys.removeBody(C.body); }
    this.list = []; this.by = {}; this.drv = null; this.pending = null; this.fixExit = null; this.lastKey = ''; this.lastRows = null; this._showHud(null);
  }
  // ---------- Pose, Kollision ----------
  _apply(C, tele = false) {
    _q.setFromAxisAngle(UP, C.yaw); C.obj.position.copy(C.pos); C.obj.quaternion.copy(_q);
    const b = C.body; if (!b) return;
    if (tele) { b.setTranslation(C.pos, true); b.setRotation(_q, true); }
    b.setNextKinematicTranslation(C.pos); b.setNextKinematicRotation(_q); if (b.isSleeping()) b.wakeUp();
  }
  _hits(C, pos, yaw) {
    const W = this.app.phys.world; _q2.setFromAxisAngle(UP, yaw);
    for (const b of C.qboxes) {
      _w.copy(b.c).applyQuaternion(_q2).add(pos); _q.copy(_q2).multiply(b.q);
      let hit = false; W.intersectionsWithShape(_w, _q, b.shape, () => { hit = true; return false; }, undefined, QG_SOLID, undefined, C.body || undefined);
      if (hit) return true;
    }
    return !this._inArea(C, pos, yaw);
  }
  // Umriss-Punkte (Ecken + Seitenmitten) im Fahrbereich, nicht in den Hallen
  _inArea(C, pos, yaw) {
    const c = Math.cos(yaw), s = Math.sin(yaw);
    for (const [lx, lz] of [[-C.hw, C.cz - C.hl], [C.hw, C.cz - C.hl], [-C.hw, C.cz + C.hl], [C.hw, C.cz + C.hl], [-C.hw, C.cz], [C.hw, C.cz]]) {
      const x = pos.x + lx * c + lz * s, z = pos.z - lx * s + lz * c;
      if (x < AREA.x0 || x > AREA.x1 || z < AREA.z0 || z > AREA.z1) return false;
      if (x > HALL.x0 && x < HALL.x1 && z > HALL.z0 && z < HALL.z1) return false;
    }
    return true;
  }
  _local(x, z, C, out = _p) { const dx = x - C.pos.x, dz = z - C.pos.z, c = Math.cos(C.yaw), s = Math.sin(C.yaw); return out.set(dx * c - dz * s, 0, dx * s + dz * c); }
  // ---------- Figuren (nie hindurchfahren) ----------
  _figures() {
    const app = this.app; if (this.figT === app.time) return this.figs; this.figT = app.time;
    const out = this.figs; out.length = 0;
    const shown = w => { for (let o = w.obj; o; o = o.parent) { if (o.visible === false) return false; if (o === app.scene) return true; } return false; };
    const seen = new Set();
    for (const w of PEOPLE) if (w?.obj && shown(w) && !w.inCar) { out.push({ x: w.pos.x, z: w.pos.z, w }); seen.add(w); }
    for (const w of app.staff?.workers || []) if (!seen.has(w) && w?.obj && shown(w)) out.push({ x: w.pos.x, z: w.pos.z, w });
    if (!app.coop?.guest && !this._local() && app.started !== false) out.push({ x: app.player.pos.x, z: app.player.pos.z, w: null, me: true });
    return out;
  }
  // Abstand der nächsten Figur in Fahrtrichtung (dir +1 vorwärts, −1 rückwärts) innerhalb der Fahrzeugbreite (+Rand); Infinity = frei
  _figAhead(C, dir, pos = C.pos, yaw = C.yaw) {
    const m = .38, c = Math.cos(yaw), s = Math.sin(yaw); let best = Infinity;
    const driver = C.by != null && C.by !== 0 ? this.app.coop?.players?.get?.(C.by)?.w : null;
    for (const f of this._figures()) {
      if (f.w && (f.w === driver || f.w.inCar === C)) continue;
      const dx = f.x - pos.x, dz = f.z - pos.z, lx = dx * c - dz * s, lz = dx * s + dz * c;
      if (Math.abs(lx) > C.hw + m) continue;
      const front = C.cz - C.hl, back = C.cz + C.hl;
      const d = dir > 0 ? front - lz : lz - back;   // Abstand vor der Stoßstange
      if (d < -.6) continue;                       // neben/hinter der Stoßstange: zählt nur beim Einlenken (_figClash)
      best = Math.min(best, d - m);
    }
    return best;
  }
  // Figur im Umriss (+ Rand) der neuen Lage, die vorher nicht darin war → nicht bewegen
  _figClash(C, pos, yaw) {
    const m = .3, driver = C.by != null && C.by !== 0 ? this.app.coop?.players?.get?.(C.by)?.w : null;
    for (const f of this._figures()) {
      if (f.w && (f.w === driver || f.w.inCar === C)) continue;
      const inside = (p, y) => { const c = Math.cos(y), s = Math.sin(y), dx = f.x - p.x, dz = f.z - p.z, lx = dx * c - dz * s, lz = dx * s + dz * c; return Math.abs(lx) < C.hw + m && Math.abs(lz - C.cz) < C.hl + m; };
      if (inside(pos, yaw) && !inside(C.pos, C.yaw)) return f;
    }
    return null;
  }
  // ---------- Fahren (Host; keys: Tasten des Fahrers) ----------
  _drive(C, dt, keys, axis) {
    const F = C.feel, spec = C.spec, vcap = spec.vmax * .7, run = C.engine >= 1;
    let thr = (keys.KeyW || keys.ArrowUp ? 1 : 0) - (keys.KeyS || keys.ArrowDown ? 1 : 0), st = (keys.KeyA || keys.ArrowLeft ? 1 : 0) - (keys.KeyD || keys.ArrowRight ? 1 : 0);
    if (axis && (Math.abs(axis.f) > .04 || Math.abs(axis.r) > .04)) { thr = clamp(axis.f, -1, 1); st = clamp(-axis.r, -1, 1); }
    const hand = !!keys.Space; if (!run) thr = 0;
    // Lenkung: Ziel sinkt mit dem Tempo, Rückstellung schneller; Whisky (consume fx steer) macht sie träge und unruhig
    const dr = this.app.consume ? this.app.consume.fx('steer', C.by || 0, 1) : 1, wob = dr < 1 ? (1 - dr) * .25 * Math.sin((this.app.time || 0) * 1.7) * Math.min(1, Math.abs(C.v) / 3) : 0;
    const smax = MAX_STEER / (1 + (C.v / 11) ** 2), tgt = st * smax + wob, rate = (st ? 1.9 : 2.8) * dr;
    C.steer += clamp(tgt - C.steer, -rate * dt, rate * dt);
    // Längs: Gas, Bremse, Rückwärts, Ausrollen, Handbremse
    let a = 0, brk = 0, rev = false; const v = C.v;
    if (thr > 0) { if (v < -.3) { a = BRAKE * thr; brk = 1; } else a = this._thrust(C, thr, vcap); }
    else if (thr < 0) { if (v > .3) { a = -BRAKE * -thr; brk = 1; } else { rev = true; a = v > -REV_MAX ? -3.6 * -thr * (1 - (v / -REV_MAX) ** 2) : 0; } }
    if (!thr) a = -Math.sign(v) * Math.min(Math.abs(v) / dt, .55 + .018 * v * v + (run ? .5 : 0));
    if (hand) { a += -Math.sign(v) * Math.min(Math.abs(v + a * dt) / dt, 7.5); brk = Math.max(brk, .6); }
    // Figuren voraus/hinten: Bremszone → Vollbremsung, Berührzone → stehen
    const dir = Math.abs(v) > .05 ? Math.sign(v) : Math.sign(a) || 1, gap = this._figAhead(C, dir), stopD = v * v / (2 * 11) + .3;
    C.block = null;
    if (gap < stopD) { C.block = 'fig'; if (Math.sign(v) === dir && Math.abs(v) > .02) a = -dir * Math.max(11, v * v / (2 * Math.max(.05, gap))); else if (Math.sign(a) === dir) a = 0; brk = 1; }
    let nv = v + a * dt; if (v !== 0 && Math.sign(nv) !== Math.sign(v) && (brk || !thr || hand)) nv = 0;
    if (gap < .02 && Math.sign(nv) === dir) nv = 0;
    C.v = clamp(nv, -REV_MAX, vcap); C.thr = Math.max(0, thr) * (C.shiftT > 0 ? .2 : 1); C.brk = brk; C.hand = hand ? 1 : 0; C.rev = rev || C.v < -.2;
    // Gier um die Hinterachse (Fahrradmodell), Querbeschleunigung ≤ μ·g (Handbremse: Heck bricht aus → mehr Gier)
    let yr = C.v * Math.tan(C.steer) / C.L, lim = MU / Math.max(1, Math.abs(C.v));
    if (hand && Math.abs(C.v) > 3) { yr *= F.hb; lim *= F.hb; }
    yr = clamp(yr, -lim, lim); C.yawRate = yr;
    const ny = C.yaw + yr * dt, zr = -C.axR;
    const rear = _v.set(0, 0, zr).applyAxisAngle(UP, C.yaw).add(C.pos).addScaledVector(fwd((C.yaw + ny) / 2, _w), C.v * dt);
    const np = rear.clone().sub(_w.set(0, 0, zr).applyAxisAngle(UP, ny)); np.y = 0;
    if (Math.abs(C.v) > 1e-4 || Math.abs(ny - C.yaw) > 1e-6) {
      if (this._figClash(C, np, ny)) { C.v = 0; C.block = 'fig'; }
      else {
        const r = this._move(C, np, ny), sp = Math.abs(C.v);
        if (r === 0) { if (sp > 2.2 && C.hitCd <= 0) this._impact(C, sp); C.v *= -.12; }
        else if (r === 1) { C.v *= Math.max(0, 1 - 2.6 * dt); if (sp > 4 && C.hitCd <= 0) this._impact(C, sp * .5); C.skid = Math.max(C.skid, .5); }
      }
    }
    this._gearbox(C, dt, thr);
  }
  // Vortrieb aus LUX_CARS.acc: Gangfaktor, Drehmomentkurve, Luftwiderstand zum (gedeckelten) Höchsttempo; beim Schalten kurz keiner
  _thrust(C, thr, vcap) {
    if (C.shiftT > 0) return 0;
    const F = C.feel, x = C.rpm, gf = 1.3 - .55 * (C.gear - 1) / Math.max(1, F.gears - 1), tq = .78 + .3 * Math.sin(Math.PI * clamp(x, 0, 1));
    return C.spec.acc * .92 * thr * gf * tq * Math.max(0, 1 - (Math.max(0, C.v) / vcap) ** 2.2);
  }
  // Gänge: Drehzahl aus Tempo und Gang; hoch bei ~92 %, runter unter ~42 %; Schaltpause 0,18 s (Drehzahl fällt)
  _gearbox(C, dt, thr) {
    const F = C.feel, vcap = C.spec.vmax * .7, top = k => vcap * (k / F.gears) ** .78 * 1.04, v = Math.abs(C.v);
    C.shiftT = Math.max(0, C.shiftT - dt);
    if (C.v < -.2 || (thr < 0 && v < .3)) C.gear = -1;
    else if (C.gear < 1) C.gear = 1;
    if (C.gear >= 1 && C.shiftT <= 0) {
      const x = v / top(C.gear);
      if (x > .93 && C.gear < F.gears && thr > 0) { C.gear++; C.shiftT = .18; this._sfx('clack', C, .35); }
      else if (C.gear > 1 && v / top(C.gear - 1) < .62) C.gear--;
    }
    const want = C.engine < 1 ? 0 : C.gear === -1 ? clamp(v / REV_MAX, 0, 1) * .55 + .08 : Math.max(clamp(v / top(C.gear), 0, 1.02), thr > 0 && v < 2 ? .22 + .2 * thr : 0);
    const was = C.rpm; C.rpm += clamp((C.shiftT > 0 ? want * .72 : want) - C.rpm, -2.6 * dt, 3.2 * dt);
    if (F.pops && C.popCd <= 0 && was > .62 && thr <= 0 && C.thrPrev > 0) { this._sfx('car_pop', C, .8); C.popCd = 1.2; }
    C.popCd -= dt; C.thrPrev = thr;
  }
  // Bewegen mit Gleiten; 0 = blockiert, 1 = teilweise, 2 = frei
  _move(C, np, ny) {
    const stuck = this._hits(C, C.pos, C.yaw);
    const tries = [[np.x, np.z, ny], [np.x, C.pos.z, ny], [C.pos.x, np.z, ny], [np.x, np.z, C.yaw]];
    for (let i = 0; i < tries.length; i++) {
      const [x, z, y] = tries[i]; _s.set(x, 0, z);
      if (stuck || !this._hits(C, _s, y)) {
        const d = _v.set(x - C.pos.x, 0, z - C.pos.z); C.dist += d.dot(fwd(C.yaw, _w)); C.pos.copy(_s); C.yaw = y; this._apply(C); return i === 0 ? 2 : 1;
      }
    }
    return 0;
  }
  _impact(C, sp) {
    C.hitCd = .5; C.shake = Math.min(1, sp / 9);
    this._sfx('car_hit', C, 1, { k: Math.min(1, sp / 10) });
    if (C.by === 0) this.app.events?.('carHit', { id: C.id, v: sp });
  }
  _sfx(name, C, vol = 1, o = {}) { const P = C.obj.position; this.app.audio?.play?.(name, { ...o, pos: { x: P.x, y: .8, z: P.z }, range: 30, ...(C.by === 0 && !this.app.coop?.guest ? { vol } : {}) }); }
  // ---------- Bild der Teile, Licht, Klang (reine Funktion des Zustands) ----------
  _pose(C, dt) {
    // Karosserie: Nicken (Gas/Bremse) und Wanken (Kurve) als gedämpfte Feder
    const along = dt > 0 ? (C.v - C.vPrev) / dt : 0, lat = C.v * C.yawRate; C.vPrev = C.v;
    const tp = clamp(along * .0055, -.05, .045), tr = clamp(-lat * .0065, -.055, .055);
    if (dt > 0) {
      const w = 9, z = .55;
      C.pv += (w * w * (tp - C.pitch) - 2 * z * w * C.pv) * dt; C.pitch += C.pv * dt;
      C.rv += (w * w * (tr - C.rollA) - 2 * z * w * C.rv) * dt; C.rollA += C.rv * dt;
    }
    C.chassis.rotation.set(C.pitch, 0, C.rollA);
    // Räder: rollen mit dem Weg (Handbremse: hinten blockiert), vorn Ackermann-Lenkung
    const R = C.steer !== 0 ? C.L / Math.tan(Math.abs(C.steer)) : 0, sg = Math.sign(C.steer);
    const lock = C.hand && Math.abs(C.v) > .3;
    if (!C.lockD) C.lockD = C.dist; if (!lock) C.lockD = C.dist;
    for (const w of C.wheels) {
      let d = 0; if (w.steer && R) { const inner = (w.z < 0) === (sg > 0); d = sg * Math.atan(C.L / Math.max(.5, R + (inner ? -C.track / 2 : C.track / 2))); }
      w.d = d; const dist = !w.steer && lock ? C.lockD : C.dist;
      w.g.quaternion.copy(_q.setFromAxisAngle(UP, d)).multiply(_q2.copy(w.rest)).multiply(_q.setFromAxisAngle(w.ax, dist / w.r));
    }
    for (const b of C.brakes) { const w = C.wheels.find(x => x.i === b.i), d = b.steer && w ? w.d : 0; b.g.quaternion.copy(_q.setFromAxisAngle(UP, d)).multiply(b.rest); }
    if (C.steerW) C.steerW.g.quaternion.copy(C.steerW.rest).multiply(_q.setFromAxisAngle(AX.z, C.steer * STEER_K));
    for (const D of Object.values(C.doors)) { D.g.quaternion.copy(_q.setFromAxisAngle(D.axis, D.open * sstep(D.v))).multiply(D.rest); }
  }
  _doors(C, dt) {
    for (const [s, D] of Object.entries(C.doors)) {
      D.hold = Math.max(0, D.hold - dt); const tgt = D.hold > 0 ? 1 : 0, [to, tc] = DOOR_T[D.kind] || DOOR_T.swing, prev = D.v;
      D.v = tgt > D.v ? Math.min(1, D.v + dt / to) : Math.max(0, D.v - dt / tc);
      if (prev === 0 && D.v > 0) this._sfx('car_door', C, .8, { gull: D.kind === 'gull' });
      if (prev > 0 && D.v === 0) this._sfx('car_door', C, .9, { shut: true, gull: D.kind === 'gull' });
      void s;
    }
  }
  _lights(C) {
    const night = this.app.light?.night ?? 0, on = C.engine > .5, lit = on && night > .35;
    C.lights = lit ? 1 : 0;
    if (C.mHead) C.mHead.emissiveIntensity = !on ? .05 : lit ? 7 : 2.2;
    if (C.mTail) C.mTail.emissiveIntensity = !on ? .08 : C.brk || C.hand ? 5 : lit ? 1.6 : .9;
    if (C.mRev) C.mRev.emissiveIntensity = on && C.rev ? 4 : 0;
    const bI = on && (C.brk || C.hand) ? (lit ? 2.2 : 1.1) : on && lit ? .35 : 0, rI = on && C.rev ? (lit ? 2.4 : 1.2) : 0;
    C.lBrake.intensity = bI; C.lBrake.visible = bI > 0; C.lRev.intensity = rI; C.lRev.visible = rI > 0;
  }
  // Scheinwerfer-SpotLight: das nächste Auto mit Licht (das eigene zuerst)
  _spot() {
    const S = this.spot, cam = this.app.camera.position; let best = null, bd = 1e9;
    for (const C of this.list) { if (!C.lights) continue; const d = C.mine ? -1 : C.obj.position.distanceTo(cam); if (d < bd) { bd = d; best = C; } }
    if (!best || bd > 60) { S.intensity = 1e-4; S.position.set(0, -50, 0); S.target.position.set(0, -50, -1); S.target.updateMatrixWorld(); return; }
    best.bodyM.updateMatrixWorld(true);
    S.position.copy(best.front).add(_v.set(.15, 0, 0)); best.bodyM.localToWorld(S.position);
    S.target.position.copy(best.front).addScaledVector(best.aim, 14); best.bodyM.localToWorld(S.target.position); S.target.updateMatrixWorld();
    S.intensity = 90;
  }
  _sound(C, dt) {
    const au = this.app.audio; if (!au?.carEngine) return;
    const prof = { ...C.snd, cyl: C.feel.cyl, rpm: C.feel.idle + (C.feel.red - C.feel.idle) * clamp(C.rpm, 0, 1.05) };
    const own = !!C.mine, P = C.obj.position, sp = Math.abs(C.v);
    const skid = (C.hand && sp > 2) || (C.brk && sp > 8) ? Math.min(1, sp / 12) : C.skid;
    au.carEngine(C.id, prof, { rpm: clamp(C.rpm, 0, 1), thr: C.thr, on: C.engine, v: sp, skid, pos: { x: P.x, y: .7, z: P.z }, own, ego: own && this.camMode === 'ego' });
    C.skid = Math.max(0, C.skid - dt * 2);
    if (C.hornT > 0) { C.hornT -= dt; }
    void dt;
  }
  honk(C) {
    if (!C || C.hornCd > 0) return; C.hornCd = .5; C.hornT = .45;
    this._sfx('car_horn', C, .9, { f: C.feel.horn, d: .45 });
    this.app.events?.('carHorn', { id: C.id });
  }
  // ---------- Einsteigen / Aussteigen ----------
  _who() { return this.app.coop?.acting?.id ?? 0; }
  _local() { const me = this.app.coop?.guest ? this.app.coop.myId : 0; return this.list.find(C => C.by === me && C.by != null) || null; }
  mine() { return this._local(); }
  driving(id) { const C = this.by[id]; return !!C && C.by != null; }
  enter(C, who = this._who()) {
    const app = this.app, ia = app.interact, t = app.t;
    if (typeof C === 'string') C = this.by[C]; if (!C) return false;
    if (C.by != null && C.by !== who) { this._toast('car.t.busy'); return false; }
    if (who === 0 && (ia.carry || app.tote?.carry)) { this._toast('car.t.hands'); return false; }
    if (this.list.some(o => o !== C && o.by === who)) return false;
    C.by = who; C.enterT = .75; C.engine = 0; C.startT = .5; C.restT = 0; C.v = 0;
    (C.doors.l || C.doors.r) && ((C.doors.l || C.doors.r).hold = .8);
    if (who === 0 && !app.coop?.guest) this._ride(C);
    app.events?.('carIn', { id: C.id, by: who }); void t;
    return true;
  }
  _ride(C) {
    const app = this.app, P = app.player, ia = app.interact;
    this.drv = C; C.mine = true; C.look = 0; P.yaw = C.yaw; C.lastYaw = P.yaw; P.pitch = -.05;
    if (app.vehicles?.push) app.vehicles.release();
    P.ride = () => {}; app.phys.pCol.setEnabled(false); ia.view.visible = false;
    C.camFrom = app.camera.position.clone(); C.camK = 0; C.chase = null;
  }
  _unride() {
    const app = this.app, P = app.player, C = this.drv; this.drv = null; if (C) C.mine = false;
    P.ride = null; app.phys.pCol.setEnabled(true); app.interact.view.visible = true; this._showHud(null);
  }
  // Aussteigepunkt: links (m_exit_l), sonst rechts gespiegelt, sonst vorn/hinten – Kapsel frei
  _exitSpot(C) {
    C.obj.updateMatrixWorld(true);
    const cap = new this.R.Capsule(.55, .32), e = C.exitL, cand = [[e.x, e.z], [e.x, -e.z], [C.axF + C.hl * .2 + 1.4, 0], [C.axR - C.hl * .2 - 1.4, 0], [e.x + .9, e.z], [e.x - .9, e.z], [e.x + .9, -e.z]];
    for (const [x, z] of cand) {
      const w = new THREE.Vector3(x, 0, z).applyQuaternion(R_MDL).applyAxisAngle(UP, C.yaw).add(C.pos); w.y = 0;
      if (!(w.x > AREA.x0 && w.x < AREA.x1 && w.z > AREA.z0 && w.z < AREA.z1)) continue;
      let hit = false; this.app.phys.world.intersectionsWithShape({ x: w.x, y: .95, z: w.z }, { x: 0, y: 0, z: 0, w: 1 }, cap, () => { hit = true; return false; }, undefined, QG_EXIT, undefined, C.body || undefined);
      if (!hit) return { p: w, side: z * e.z > 0 ? 'l' : z !== 0 ? 'r' : 'l' };
    }
    return null;
  }
  exit(C = null, force = false) {
    const app = this.app, who = this._who(); C = C || this.list.find(o => o.by === who && o.by != null); if (!C) return false;
    if (Math.abs(C.v) > 1.2 && !force) { this._toast('car.t.slow'); app.audio?.play?.('deny'); return false; }
    const sp = this._exitSpot(C);
    if (!sp && !force) { this._toast('car.t.noRoom'); app.audio?.play?.('deny'); return false; }
    const p = sp?.p || new THREE.Vector3(C.exitL.x, 0, C.exitL.z).applyQuaternion(R_MDL).applyAxisAngle(UP, C.yaw).add(C.pos);
    const D = C.doors[sp?.side || 'l'] || C.doors.l || C.doors.r; if (D) D.hold = .7;
    this._release(C);
    if (who !== 0) { const P = app.coop?.players?.get?.(who); if (P) app.coop.sync.teleport(P, p, P.tgt?.y ?? 0); }
    else { app.player.spawn(p, C.yaw + C.look); }
    app.events?.('carOut', { id: C.id, by: who });
    return true;
  }
  _release(C, quiet = false) {
    const was = C.by; C.by = null; C.engine = 0; C.thr = 0; C.brk = 0; C.hand = 0; C.rev = false; C.v = 0; C.enterT = 0;
    if (was === 0 && this.drv === C) this._unride();
    if (!quiet) this.app.audio?.play?.('click', { vol: .3 });
  }
  _toast(k) { this.app.ui?.toast?.(this.app.t(k), 'bad'); }
  // ---------- Haken ----------
  // Auto im Blick: Treffer auf seine Kollider, sonst Strahl gegen den Umriss-Quader (Blick durchs offene Seitenfenster in den Innenraum)
  _carAt(ia) {
    const h = ia.target; if (h?.owner?.type === 'car' && h.toi <= 3.2) return h.owner.C;
    if (!ia.origin || !ia.dir) return null;
    const lim = Math.min(3.2, h ? h.toi : 3.2); let best = null, bd = lim;
    for (const C of this.list) {
      C.obj.updateMatrixWorld(true); _m.copy(C.obj.matrixWorld).invert();
      const ray = new THREE.Ray(ia.origin.clone().applyMatrix4(_m), ia.dir.clone().transformDirection(_m));
      const box = new THREE.Box3(new THREE.Vector3(-C.hw + .05, .15, C.cz - C.hl + .05), new THREE.Vector3(C.hw - .05, C.height - .05, C.cz + C.hl - .05));
      const p = ray.intersectBox(box, _s); if (!p) continue; const d = p.distanceTo(ray.origin); if (d < bd) { bd = d; best = C; }
    }
    return best;
  }
  _key(code, ia) {
    const app = this.app, R = app.remoteActor;
    if (R) { const C = this.list.find(o => o.by === R.id); if (!C) return false; if (code === 'KeyE') { this.exit(C); return true; } if (code === 'KeyH') { this.honk(C); return true; } return true; }
    const C = this._local(); if (!C) return false;
    if (code === 'Tab' || code === 'Escape') return false;
    if (code === 'KeyV') { this.camMode = this.camMode === 'ego' ? 'chase' : 'ego'; C.chase = null; app.audio?.play?.('ui_click'); return true; }
    if (code === 'KeyE') { if (app.coop?.guest) app.coop.sync.send('key', 'KeyE'); else this.exit(C); return true; }
    if (code === 'KeyH') { if (!app.coop?.guest) this.honk(C); else app.audio?.play?.('car_horn', { f: C.feel.horn, d: .45, vol: .8 }); return true; }
    void ia; return true;
  }
  _use(ia) {
    const app = this.app, R = app.remoteActor;
    if (R) { const D = this.list.find(o => o.by === R.id); if (D) { this.exit(D); return true; } const C = this._carAt(ia); if (!C) return false; this.enter(C, R.id); return true; }
    if (this._local()) { if (app.coop?.guest) { app.coop.sync.send('key', 'KeyE'); return true; } this.exit(); return true; }
    const C = this._carAt(ia); if (!C) return false;
    if (app.coop?.guest) { app.coop.sync.send('key', 'KeyE'); return true; }
    this.enter(C, 0); return true;
  }
  _prompt(ia, P) {
    const app = this.app, t = app.t; if (app.remoteActor) return false;
    const C = this._local();
    if (C) {
      return true;   // am Steuer: Bildmitte frei – Tasten stehen klein im Tacho (unten rechts, carKeys)
    }
    const T = this._carAt(ia); if (!T) return false;
    P.title = T.name;
    const mate = T.by != null ? (T.by === 0 && app.coop?.guest ? app.coop?.nameOf?.(0) : app.coop?.nameOf?.(T.by)) || '?' : null;
    if (T.by != null) { P.sub = t('car.sub.busy', { name: mate }); return true; }
    P.sub = t('car.sub.parked', { plate: T.plate }); P.keys.push(['E', t('car.k.enter')]); return true;
  }
  carKeys() { const t = this.app.t; return [['W/S', t('car.k.drive')], ['A/D', t('car.k.steer')], ['Space', t('car.k.hand')], ['H', t('car.k.horn')], ['V', t('car.k.cam')], ['E', t('car.k.exit')]]; }
  _gearTxt(C) { return C.gear === -1 ? 'R' : Math.abs(C.v) < .15 && !C.thr ? 'N' : String(C.gear); }
  // ---------- pro Schritt ----------
  update(dt) {
    const app = this.app; if (!app.eco) return;
    const key = this.want().join(',') + (app.eco.has('garage3') ? 'G' : '') + (A.isLoaded('cars') ? 'L' : '');
    if (key !== this.lastKey) { this.lastKey = key; this._sync(); }
    if (!this.list.length) { this._showHud(null); return; }
    const guest = !!app.coop?.guest;
    for (const C of this.list) {
      C.hitCd -= dt; C.hornCd -= dt;
      if (guest) { this._guestStep(C, dt); continue; }
      if (C.check > 0 && --C.check === 0 && this._hits(C, C.pos, C.yaw)) { const h = this.homePose(C); C.pos.copy(h.p); C.yaw = h.yaw; this._apply(C, true); }   // gespeicherte Lage steckt fest → Stellplatz
      if (C.by != null && C.by !== 0 && !app.coop?.players?.get?.(C.by)?.w) this._release(C, true);   // Mitspieler weg
      // Einsteigen: Tür auf, sitzen, Tür zu, Anlasser, Motor läuft
      C.driveT = C.by != null ? (C.driveT || 0) + dt : 0;
      if (C.by != null) {
        if (C.enterT > 0) { C.enterT -= dt; }
        if (C.startT > 0) { C.startT -= dt; if (C.startT <= 0) { this._sfx('car_start', C, .9, { f: C.feel.cyl / 2 * C.feel.idle / 60 }); C.engine = .01; C.runT = .95; } }
        if (C.runT > 0) { C.runT -= dt; if (C.runT <= 0) C.engine = 1; }
        const keys = C.by === 0 ? (app.player.enabled && C.enterT <= 0 ? app.player.keys : {}) : (C.enterT <= 0 ? app.coop?.players?.get?.(C.by)?.keys || {} : {});
        const axis = C.by === 0 && app.player.enabled ? app.player.axis : null;
        this._drive(C, dt, keys, axis);
        if (C.by !== 0 && keys.KeyH && C.hornCd <= 0) this.honk(C);
      } else { C.v = 0; C.steer *= Math.max(0, 1 - dt * 2); C.thr = 0; C.brk = 0; C.rev = false; C.rpm = Math.max(0, C.rpm - dt); }
      C.restT = Math.abs(C.v) < .05 ? C.restT + dt : 0; C.rest = C.restT > 1.2;
      this._doors(C, dt); this._pose(C, dt); this._lights(C); this._sound(C, dt);
      C.shake = Math.max(0, C.shake - dt * 2.2);
    }
    if (this.fixExit) { const C = this.fixExit; this.fixExit = null; const s = this._exitSpot(C); if (s && this._inside(C, app.player.pos)) app.player.spawn(s.p, app.player.yaw); }
  }
  _inside(C, p) { const l = this._local(p.x, p.z, C); return Math.abs(l.x) < C.hw + .3 && Math.abs(l.z - C.cz) < C.hl + .3; }
  // Kamera, HUD, Scheinwerfer: nach allen Modulen (frame läuft auch in der Pause)
  frame(dt) {
    if (!this.list.length) { this.spot.intensity = 1e-4; return; }
    for (const C of this.list) C.obj.updateMatrixWorld(true);
    const C = this._local();
    if (C && C.mine && this.app.started !== false) this._cam(C, dt);
    this._spot();
    this._showHud(C && this.app.ui?.mode === 'play' ? C : null);
    for (const w of PEOPLE) w.inCar = null;   // Mitspieler am Steuer (coop._seat) markiert seat()
  }
  _cam(C, dt) {
    const app = this.app, P = app.player, cam = app.camera;
    C.look = clamp(C.look + ang(P.yaw - C.lastYaw), -2.4, 2.4);
    if (Math.abs(C.v) > 4 && Math.abs(ang(P.yaw - C.lastYaw)) < 1e-4) C.look *= Math.max(0, 1 - dt * .6);   // bei Fahrt langsam zurück nach vorn
    P.yaw = C.yaw + C.look; C.lastYaw = P.yaw;
    const sh = C.shake, jx = sh ? (Math.random() - .5) * .06 * sh : 0, jy = sh ? (Math.random() - .5) * .05 * sh : 0;
    // Körperlage für Abstände/Speichern: am Sitz
    const seat = C.bodyM.localToWorld(_v.copy(C.seat)); P.pos.set(seat.x, 0, seat.z);
    if (this.camMode === 'ego') {
      const eye = C.bodyM.localToWorld(_w.copy(C.eye));
      if (C.camK < 1 && C.camFrom) { C.camK = Math.min(1, C.camK + dt / .55); eye.lerpVectors(C.camFrom, eye.clone(), sstep(C.camK)); }
      cam.position.copy(eye); cam.position.x += jx; cam.position.y += jy + Math.sin(app.time * 29) * .0025 * Math.min(1, Math.abs(C.v) / 8);
      cam.rotation.set(P.pitch + C.pitch * .7, P.yaw, -C.rollA * .5, 'YXZ');
    } else {
      // Verfolger: hinter dem Auto, Blick über die Mausbewegung; Strahlen vom Dach zur Kamera rücken sie vor Wände
      const dist = 4.6 + C.hl * .55, el = clamp(.28 - P.pitch * .6, .02, 1.05), yawC = P.yaw;
      const tgt = _p.set(0, C.height * .8 + .25, C.cz).applyAxisAngle(UP, C.yaw).add(C.pos);
      const dir = _v.set(Math.sin(yawC) * Math.cos(el), Math.sin(el), Math.cos(yawC) * Math.cos(el));
      let d = dist;
      const ph = app.phys;
      for (const [ox, oy] of [[0, 0], [.28, .2], [-.28, .2], [.28, -.15], [-.28, -.15]]) {
        const o = _w.set(Math.cos(yawC) * ox, oy, -Math.sin(yawC) * ox).add(tgt);
        const h = ph.ray(o, dir, dist, QG_CAM, C.body); if (h) d = Math.min(d, Math.max(.6, h.toi - .3));
      }
      const want = tgt.clone().addScaledVector(dir, d);
      if (!C.chase || C.chase.distanceTo(want) > 6) C.chase = want.clone(); else C.chase.lerp(want, 1 - Math.exp(-dt * 10));
      cam.position.copy(C.chase); cam.position.x += jx * 2; cam.position.y += jy * 2;
      cam.lookAt(tgt);
    }
    cam.updateMatrixWorld(true);
  }
  // ---------- HUD (Tacho, Gang, Drehzahl) ----------
  _hud() {
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    const el = this.hudEl = document.createElement('div'); el.id = 'carHud'; el.hidden = true;
    el.innerHTML = '<div class="ch-dial"><b class="ch-spd">0</b><small class="ch-u">km/h</small></div><div class="ch-gear">N</div><div class="ch-rpm"><i></i></div><div class="ch-row"><span class="ch-name"></span><span class="ch-flags"></span></div><div class="ch-keys"></div>';
  }
  _showHud(C) {
    const el = this.hudEl; if (!el) return;
    if (!el.parentNode) { const h = document.getElementById('hud'); if (h) h.appendChild(el); }
    if (!C) { if (!el.hidden) el.hidden = true; return; }
    el.hidden = false; const t = this.app.t, kmh = Math.round(Math.abs(C.v) * 3.6);
    const q = s => el.querySelector(s);
    q('.ch-spd').textContent = kmh; q('.ch-u').textContent = t('car.hud.kmh'); q('.ch-gear').textContent = this._gearTxt(C);
    q('.ch-rpm i').style.width = Math.round(clamp(C.rpm, 0, 1) * 100) + '%'; q('.ch-rpm').classList.toggle('red', C.rpm > .9);
    q('.ch-name').textContent = C.name + ' · ' + t(this.camMode === 'ego' ? 'car.hud.ego' : 'car.hud.chase');
    const kk = this.app.getLang?.() + (C.engine < 1 ? '0' : '1'); if (this.keysLang !== kk) { this.keysLang = kk;
      const ke = q('.ch-keys'); ke.textContent = ''; if (C.engine < 1) { const d = document.createElement('div'); d.className = 'ch-wait'; d.textContent = t('car.sub.enter'); ke.appendChild(d); }
      for (const [k, l] of this.carKeys()) { const d = document.createElement('div'), b = document.createElement('kbd'); b.textContent = k === 'Space' ? '␣' : k; d.append(b, ' ' + l); ke.appendChild(d); } }
    q('.ch-flags').textContent = [C.lights ? t('car.hud.lights') : '', C.hand ? t('car.hud.hand') : '', C.block === 'fig' ? t('car.hud.stop') : ''].filter(Boolean).join(' · ');
  }
  // ---------- Schnittstellen für andere Module ----------
  // Punkte, an denen Tore/Türen aufgehen sollen (estate): nur Autos mit laufendem Motor bzw. Fahrer – Front (+ voraus), Mitte, Heck
  positions() {
    const out = [];
    for (const C of this.list) {
      if (C.by == null && C.engine < .5) continue;
      const f = fwd(C.yaw), look = Math.max(0, C.v) * 1.2;
      out.push(C.pos.clone().addScaledVector(f, C.hl - C.cz + look), C.pos.clone(), C.pos.clone().addScaledVector(f, -(C.hl + C.cz) - Math.max(0, -C.v) * 1.2));
    }
    return out;
  }
  // Steht an (x, z) ein Auto (Umriss + r, fahrend zusätzlich der Bereich voraus)? → das Auto oder null (guards/staff halten an)
  blocks(x, z, r = .3) {
    for (const C of this.list) {
      const l = this._local(x, z, C), ahead = C.v > .3 ? C.v * 1.2 : 0, behind = C.v < -.3 ? -C.v * 1.2 : 0;
      if (Math.abs(l.x) < C.hw + r && l.z > C.cz - C.hl - r - ahead && l.z < C.cz + C.hl + r + behind) return C;
    }
    return null;
  }
  // Umweg um ein stehendes Auto von a nach b (Personal): zwei Ecken des Umrisses (+ m) auf der kürzeren, freien Seite → [Vector3] oder null
  detour(C, a, b, m = .65) {
    const la = this._local(a.x, a.z, C, new THREE.Vector3()), lb = this._local(b.x, b.z, C, new THREE.Vector3()), W = C.hw + m, z0 = C.cz - C.hl - m, z1 = C.cz + C.hl + m;
    const c = Math.cos(C.yaw), s = Math.sin(C.yaw), world = (lx, lz) => new THREE.Vector3(C.pos.x + lx * c + lz * s, 0, C.pos.z - lx * s + lz * c);
    const cap = new this.R.Ball(.3), free = p => { if (!this._areaPt(p)) return false; let hit = false; this.app.phys.world.intersectionsWithShape({ x: p.x, y: .9, z: p.z }, { x: 0, y: 0, z: 0, w: 1 }, cap, () => { hit = true; return false; }, undefined, QG_EXIT); return !hit; };
    const opts = [];
    // seitlich vorbei (Ecken in Reihenfolge der Längsrichtung) bzw. vorn/hinten vorbei
    const za = la.z < lb.z ? [z0, z1] : [z1, z0], xa = la.x < lb.x ? [-W, W] : [W, -W];
    for (const sx of [-W, W]) opts.push([[sx, za[0]], [sx, za[1]]]);
    for (const sz of [z0, z1]) opts.push([[xa[0], sz], [xa[1], sz]]);
    let best = null, bl = Infinity;
    for (const o of opts) {
      const pts = o.map(([x, z]) => world(x, z)); if (!pts.every(free)) continue;
      const L = a.distanceTo(pts[0]) + pts[0].distanceTo(pts[1]) + pts[1].distanceTo(b); if (L < bl) { bl = L; best = pts; }
    }
    return best;
  }
  _areaPt(p) { return p.x > AREA.x0 && p.x < AREA.x1 && p.z > AREA.z0 && p.z < AREA.z1 && !(p.x > HALL.x0 && p.x < HALL.x1 && p.z > HALL.z0 && p.z < HALL.z1); }
  // ---------- Fahrzeuge auf festen Strecken (Lkw, Lieferwagen, Polizei …): nie durch ein Auto ----------
  // pathTime(key, t, pose, opt): t = Streckenparameter des Fahrzeugs (Zeit, nur vorwärts), pose(t) → {x, z, ry} (ry = rotation.y, Modell vorn +x).
  // Liefert den Parameter, an dem das Fahrzeug gezeigt wird: Steht ein Auto im Umriss + Bremsweg (3,5 m) in Bewegungsrichtung, bremst es weich ab
  // bzw. hält (Verzögerung d wächst), hupt alle ~4 s; ist frei, holt es auf (×1,5). opt.obj: Modell für den Umriss (einmal gemessen) bzw. opt.dims {cx, hx, hz};
  // opt.stateful: Aufrufer übernimmt den Rückgabewert als neuen Parameter (keine bleibende Verzögerung). Wartet es > 45 s auf ein Auto ohne Fahrer,
  // wird das Auto auf seinen Stellplatz geschleppt (Meldung); sitzt jemand drin, nach 10 s alle 10 s ein Hinweis. Koop: Host rechnet, Gast bekommt d (coopRows).
  pathTime(key, t, pose, opt = {}) {
    const G = (this.gates ||= {})[key] || (this.gates[key] = { d: 0, last: t, p0: null, wait: 0, honk: 0, hint: 0 });
    if (this.app.coop?.guest) return opt.stateful ? t : t - (this.gd?.[key] || 0);
    if (!this.list.length) { G.d = 0; G.last = t; G.p0 = null; G.wait = 0; return t; }
    const dT = t - G.last; G.last = t;
    if (!(dT > 0) || dT > 30) { G.p0 = pose(t - G.d); return t - G.d; }   // Sprung (Laden, Neustart) → nichts prüfen
    if (opt.obj && G.obj !== opt.obj) { G.obj = opt.obj; G.dims = this._dims(opt.obj); }
    const dims = opt.dims || G.dims; if (!dims) return t - G.d;
    const now = this.app.time || 0, rdt = Math.min(.25, Math.max(0, now - (G.rt ?? now))); G.rt = now;
    const tryD = G.d > 0 ? Math.max(0, G.d - dT * .5) : 0;
    let P1 = pose(t - tryD), blk = G.p0 ? this._sweep(G.p0, P1, dims) : null;
    if (blk) {
      const k = clamp((blk.free - .7) / 2.8, 0, 1);   // unter 0,7 m frei: steht (kein endloses Heranschleichen)
      if (k <= 0) { G.d = Math.max(0, t - G.lastT0); P1 = G.p0; }   // steht: genau an der alten Stelle
      else { G.d += dT * (1 - k); P1 = pose(t - G.d); }               // bremst weich
      if (k < .25) this._waitFor(G, blk.C, rdt, P1, key); else G.wait = 0;
    } else { G.d = tryD; G.wait = 0; }
    G.lastT0 = t - G.d; G.p0 = P1;
    if (opt.stateful) { const r = t - G.d; G.d = 0; return r; }
    return t - G.d;
  }
  // Umriss eines Modells im eigenen Rahmen (vorn +x): Mitte cx, halbe Länge hx, halbe Breite hz
  _dims(obj) {
    obj.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(obj.matrixWorld).invert(), bb = new THREE.Box3(), v = new THREE.Vector3();
    obj.traverse(m => { if (!m.isMesh || !m.geometry) return; m.geometry.boundingBox || m.geometry.computeBoundingBox(); const g = m.geometry.boundingBox; _m.multiplyMatrices(inv, m.matrixWorld);
      for (const x of [g.min.x, g.max.x]) for (const y of [g.min.y, g.max.y]) for (const z of [g.min.z, g.max.z]) { v.set(x, y, z).applyMatrix4(_m); if (v.y > .05) bb.expandByPoint(v); } });
    if (bb.isEmpty()) return null;
    return { cx: (bb.max.x + bb.min.x) / 2, cz: (bb.max.z + bb.min.z) / 2, hx: (bb.max.x - bb.min.x) / 2, hz: (bb.max.z - bb.min.z) / 2 };
  }
  // Bewegung p0 → p1: Umriss an p1 und voraus (bis 3,5 m) gegen die Auto-Umrisse; → {C, free} oder null
  _sweep(p0, p1, D) {
    const mx = p1.x - p0.x, mz = p1.z - p0.z, m = Math.hypot(mx, mz); if (m < 1e-5 || m > 6) return null;
    const ux = mx / m, uz = mz / m;
    for (let s = 0; s <= 3.5; s += .35) { const C = this._rectCar(p1.x + ux * s, p1.z + uz * s, p1.ry, D); if (C) return { C, free: s }; }
    return null;
  }
  _rectCar(x, z, ry, D, m = .3) {
    const f = [Math.cos(ry), -Math.sin(ry)], sd = [Math.sin(ry), Math.cos(ry)], c = [x + f[0] * D.cx + sd[0] * (D.cz || 0), z + f[1] * D.cx + sd[1] * (D.cz || 0)];
    for (const C of this.list) {
      const cf = [-Math.sin(C.yaw), -Math.cos(C.yaw)], cs = [Math.cos(C.yaw), -Math.sin(C.yaw)], cc = [C.pos.x + Math.sin(C.yaw) * C.cz, C.pos.z + Math.cos(C.yaw) * C.cz];   // Mitte: lokal z = cz gedreht
      if (obb2(c, f, sd, D.hx + m, D.hz + m, cc, cf, cs, C.hl, C.hw)) return C;
    }
    return null;
  }
  _waitFor(G, C, rdt, P, key) {
    const app = this.app, t = app.t; G.wait += rdt; G.honk -= rdt;
    if (G.honk <= 0) { G.honk = 3.5 + Math.random() * 2; app.audio?.play?.('car_horn', { f: [196, 247], d: .6, pos: { x: P.x, y: 1.5, z: P.z }, range: 50 }); }
    if (C.by == null) {
      if (G.wait > this.towAfter) { G.wait = 0; this.tow(C, key); }
    } else if (G.wait > this.hintAfter && (G.hint -= rdt) <= 0) {
      app.events?.('carMoveHint', { id: C.id, by: C.by, key });
      G.hint = 10; const msg = { t: 'tk', k: 'car.t.moveIt', v: { name: C.name }, kind: 'bad' };
      if (C.by === 0) app.ui?.toast?.(t('car.t.moveIt', msg.v), 'bad'); else app.coop?._toAll?.(msg);
    }
  }
  // Abschleppen: Auto ohne Fahrer zurück auf seinen Stellplatz (Lkw/Polizei standen > 45 s davor)
  tow(C, why = '') {
    if (typeof C === 'string') C = this.by[C]; if (!C || C.by != null) return false;
    const h = this.homePose(C); C.pos.copy(h.p); C.yaw = h.yaw; C.v = 0; C.steer = 0; this._apply(C, true); this._pose(C, 0);
    const app = this.app, v = { name: C.name }; app.ui?.toast?.(app.t('car.t.towed', v), 'bad'); app.coop?.host && app.coop._toAll?.({ t: 'tk', k: 'car.t.towed', v, kind: 'bad' });
    app.events?.('carTowed', { id: C.id, by: why }); return true;
  }
  // Rechtecke (Weltachsen, mit Rand) stehender Autos für das Laufraster der Wachleute; Signatur ändert sich nur beim Ab-/Umparken
  navRects() {
    return this.list.filter(C => C.rest).map(C => { const c = Math.abs(Math.cos(C.yaw)), s = Math.abs(Math.sin(C.yaw)), hx = C.hw * c + C.hl * s, hz = C.hw * s + C.hl * c, m = _v.set(0, 0, C.cz).applyAxisAngle(UP, C.yaw).add(C.pos);
      return [r2(m.x - hx), r2(m.x + hx), r2(m.z - hz), r2(m.z + hz)]; });
  }
  // Sitz eines Fahrers (Koop-Figur am Steuer): {p, h, y} oder null
  seat(pid) {
    const C = this.list.find(o => o.by === pid); if (!C) return null;
    C.bodyM.updateMatrixWorld(true); const p = C.bodyM.localToWorld(C.seat.clone());
    const w = this.app.coop?.players?.get?.(pid)?.w; if (w) w.inCar = C;
    return { p: p.setY(0), h: C.yaw + Math.PI, y: Math.max(.3, C.seat.y) };
  }
  // Zustand für Tests (cars-test.mjs)
  state() {
    return { loaded: A.isLoaded('cars'), want: this.want(), cam: this.camMode, hud: !!this.hudEl && !this.hudEl.hidden, mine: this._local()?.id || null,
      spot: { on: this.spot.intensity > .01, i: this.spot.intensity },
      cars: this.list.map(C => ({ id: C.id, p: [r3(C.pos.x), r3(C.pos.z)], yaw: r4(C.yaw), by: C.by, v: r2(C.v), kmh: Math.round(Math.abs(C.v) * 3.6), engine: C.engine, gear: this._gearTxt(C), rpm: r2(C.rpm),
        steer: r3(C.steer), dist: r2(C.dist), rest: C.rest, lights: C.lights, block: C.block, home: C.home, hw: r2(C.hw), hl: r2(C.hl), cz: r2(C.cz), L: r2(C.L),
        doors: Object.fromEntries(Object.entries(C.doors).map(([k, D]) => [k, r2(D.v)])), head: r2(C.mHead?.emissiveIntensity ?? -1), tail: r2(C.mTail?.emissiveIntensity ?? -1), rev: r2(C.mRev?.emissiveIntensity ?? -1),
        lBrake: r2(C.lBrake.intensity), lRev: r2(C.lRev.intensity), hits: this._hits(C, C.pos, C.yaw), wheels: C.wheels.length, brakes: C.brakes.length, steerW: !!C.steerW, boxes: C.boxes.length })) };
  }
  // ---------- Speichern / Laden ----------
  save() {
    if (!this.list.length && this.pending) return this.pending;   // Modell noch nicht geladen: Stand unverändert weitergeben
    const p = {}; for (const C of this.list) p[C.id] = [r3(C.pos.x), r3(C.pos.z), r4(C.yaw)];
    return { p, drive: this._local()?.id || null };
  }
  load(d) {
    this.pending = d && typeof d === 'object' ? { p: d.p || {}, drive: d.drive || null } : null;
    if (!this.pending) return;
    for (const C of this.list) if (this.pending.p[C.id]) this._park(C, this.pending.p[C.id]);
    if (this.list.length && this.want().every(id => this.by[id])) { if (this.pending.drive && this.by[this.pending.drive]) this.fixExit = this.by[this.pending.drive]; this.pending = null; }
  }
  // ---------- Koop ----------
  coopRows() {
    const gd = {}; for (const [k, G] of Object.entries(this.gates || {})) if (G.d > .001) gd[k] = r3(G.d);
    return [['_gd', gd], ...this.list.map(C => [C.id, r3(C.pos.x), r3(C.pos.z), r4(C.yaw), r2(C.v), r3(C.steer), r3(C.dist), C.by ?? -1, r2(C.doors.l?.v || 0), r2(C.doors.r?.v || 0), r2(C.rpm),
      (C.engine >= 1 ? 1 : 0) | (C.brk ? 2 : 0) | (C.rev ? 4 : 0) | (C.hand ? 8 : 0) | (C.hornT > 0 ? 16 : 0) | (C.block ? 32 : 0), C.gear, r3(C.pitch), r3(C.rollA), r2(C.thr), r3(C.yawRate)])];
  }
  coopApply(rows) {
    this.lastRows = rows;   // Gast: Modell lädt evtl. erst noch → nach dem Aufbau erneut anwenden (_sync)
    for (const row of rows || []) {
      if (row[0] === '_gd') { this.gd = row[1] || {}; continue; }   // Verzögerung der Fahrzeuge auf festen Strecken (pathTime)
      const [id, x, z, yaw, v, steer, dist, by, dl, dr, rpm, fl, gear, pitch, roll, thr, yr] = row, C = this.by[id]; if (!C) continue;
      C.tgt = { x, z, yaw, dist }; C.v = v; C.steerT = steer; C.by = by < 0 ? null : by; C.rpm = rpm; C.gear = gear; C.pitchT = pitch; C.rollT = roll; C.thr = thr; C.yawRate = yr;
      C.engine = fl & 1 ? 1 : 0; C.brk = !!(fl & 2); C.rev = !!(fl & 4); C.hand = !!(fl & 8); C.block = fl & 32 ? 'fig' : null;
      if (fl & 16 && C.hornCd <= 0 && !C.mine) { C.hornCd = .5; this.app.audio?.play?.('car_horn', { f: C.feel.horn, d: .45, pos: { x: C.pos.x, y: .8, z: C.pos.z }, range: 40 }); }
      if (C.doors.l) C.doors.l.vT = dl; if (C.doors.r) C.doors.r.vT = dr;
    }
  }
  // Gast: weich nachführen (mit Tempo vorausgerechnet), eigenes Auto: Kamera/Körper wie beim Host
  _guestStep(C, dt) {
    const app = this.app, T = C.tgt, k = 1 - Math.exp(-dt * 12);
    if (T) {
      T.x += -Math.sin(T.yaw) * C.v * dt; T.z += -Math.cos(T.yaw) * C.v * dt; T.yaw += C.yawRate * dt; T.dist += C.v * dt;   // zwischen den Zeilen weiterfahren
      const far = Math.hypot(T.x - C.pos.x, T.z - C.pos.z) > 3;
      if (far) { C.pos.set(T.x, 0, T.z); C.yaw = T.yaw; C.dist = T.dist; } else { C.pos.x += (T.x - C.pos.x) * k; C.pos.z += (T.z - C.pos.z) * k; C.yaw += ang(T.yaw - C.yaw) * k; C.dist += (T.dist - C.dist) * k; }
      this._apply(C);
    }
    C.steer += ((C.steerT ?? C.steer) - C.steer) * k; C.pitch += ((C.pitchT ?? 0) - C.pitch) * k; C.rollA += ((C.rollT ?? 0) - C.rollA) * k;
    for (const D of Object.values(C.doors)) if (D.vT != null) { const prev = D.v; D.v += (D.vT - D.v) * Math.min(1, k * 1.5); if (prev === 0 && D.v > .02) this._sfx('car_door', C, .8, { gull: D.kind === 'gull' }); if (prev > .02 && D.vT === 0 && D.v < .02) { D.v = 0; this._sfx('car_door', C, .9, { shut: true }); } }
    C.chassis.rotation.set(C.pitch, 0, C.rollA);
    const pitch = C.pitch, roll = C.rollA; this._pose(C, 0); C.pitch = pitch; C.rollA = roll; C.chassis.rotation.set(C.pitch, 0, C.rollA);
    this._lights(C); this._sound(C, dt);
    // eigenes Auto (vom Host bestätigt): Sitz, Kamera
    const me = app.coop.myId, mine = C.by === me;
    if (mine && !C.mine) this._ride(C);
    if (!mine && C.mine) { const sp = this._exitSpot(C); this._unride(); app.player.spawn(sp ? sp.p : app.player.pos.clone(), app.player.yaw); }   // ausgestiegen (Host teleportiert zusätzlich)
  }
}

const CSS = `
#carHud{position:fixed;right:22px;bottom:96px;width:250px;padding:12px 14px 10px;background:linear-gradient(180deg,rgba(18,20,22,.82),rgba(12,13,15,.9));border:1px solid rgba(255,255,255,.08);
  border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.45);color:#ebe7dc;font:600 13px/1.2 var(--cond,'Barlow Condensed',sans-serif);letter-spacing:.03em;pointer-events:none}
#carHud .ch-dial{display:flex;align-items:baseline;gap:6px}
#carHud .ch-spd{font:800 46px/1 var(--cond,'Barlow Condensed',sans-serif);color:#fff;min-width:78px;text-align:right;font-variant-numeric:tabular-nums}
#carHud .ch-u{opacity:.65;font-size:14px;text-transform:uppercase}
#carHud .ch-gear{position:absolute;right:14px;top:10px;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:#e7b21e;color:#17181a;font:800 22px/1 var(--cond,'Barlow Condensed',sans-serif)}
#carHud .ch-rpm{height:6px;margin:8px 0 6px;border-radius:3px;background:rgba(255,255,255,.1);overflow:hidden}
#carHud .ch-rpm i{display:block;height:100%;width:0;background:linear-gradient(90deg,#86c255,#e7b21e 70%,#d9533b);transition:width .05s linear}
#carHud .ch-rpm.red i{box-shadow:0 0 8px #d9533b}
#carHud .ch-row{display:flex;justify-content:space-between;gap:8px;opacity:.85;font-size:12px;text-transform:uppercase}
#carHud .ch-flags{color:#e7b21e;text-align:right}
#carHud .ch-keys{display:grid;grid-template-columns:1.25fr 1fr;gap:3px 10px;margin-top:8px;padding-top:7px;border-top:1px solid rgba(255,255,255,.08);font:500 11px/1.25 var(--cond,'Barlow Condensed',sans-serif);opacity:.8;text-transform:none}
#carHud .ch-wait{grid-column:1/-1;color:#e7b21e}
#carHud kbd{display:inline-block;box-sizing:border-box;height:14px;min-width:16px;padding:0 3px;margin-right:3px;border-radius:3px;background:#ebe7dc;color:#17181a;font:700 10px/14px var(--cond,'Barlow Condensed',sans-serif);text-align:center;vertical-align:1px}
#carHud .ch-keys>div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
`;
