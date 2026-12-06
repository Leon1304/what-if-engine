// Grundstück Süd, Garage, Chef-Lounge, Wachhaus in 3D (EMPIRE.md Phase 2/3; Modelle assets/estate.glb aus blender/b_estate.py).
// Wurzeln (Custom-Props → userData): estate_base (immer: Mauern, Torpfeiler, Schiebetor), estate_old (until 'lot_south': verwilderte Gasse),
//   estate_lot (upgrade lot_south), estate_garage (garage3), estate_lounge (lounge), estate_guard (guardhouse).
// Je Wurzel eine statische Gruppe (bewegliche Teile einzeln), Kollision (col-Quader) nur aktiv, solange die Gruppe sichtbar ist.
// Sichtbarkeit = reine Funktion der Ausbauten (eco.has) → stimmt nach Kauf, Laden und im Koop (Gast spiegelt die Wirtschaft des Hosts).
// Bewegliche Teile (Blender-Achsen: x → x, y → −z, z → y):
//   lot_gate        Schiebetor (axis y, slide): öffnet automatisch bei Spieler/Koop-Mitspieler/Auto in der Nähe; vor lot_south abgeschlossen (Hinweis, Rütteln)
//   gdoor_0..2      Garagentore (axis x, open −π/2, Drehpunkt oben innen): öffnen bei Nähe innen/außen. Bewegung wie ein Deckenlauf-/Sektionaltor
//                   (nicht mehr als Schwingtor um die Oberkante – das schwenkte in ein geparktes Auto): die Unterkante läuft senkrecht in der
//                   Torebene nach oben, die Oberkante gleitet waagrecht in den Schienen gdoor_track_* unter der Decke nach innen; Endlage
//                   waagrecht unter der Decke. Torblatt = starre Platte der Länge L (Drehpunkt → Unterkante): Kippwinkel φ = |open|·v,
//                   Oberkante um L·sin φ nach innen, Unterkante bleibt in der Torebene auf Höhe L·(1 − cos φ). Kollision fährt mit.
//   ldoor_l/_r      Glastüren der Lounge (axis z, open ±π/2): Automatiktür
//   slot_reel_0..2, slot_lever   Spielautomat an m_slot_0 (E = Hebel ziehen, T = Einsatz 100/1 000/10 000) → app.empAct('slot') bzw. Koop-RPC;
//                   Walzen halten auf dem Ergebnis (Symbol-Farben wie im Bauskript: SYM), m_slot_1 ist Deko
// Marken: m_tv (Fernseher: Canvas mit Imperiums-Zahlen + Börsenlaufband, E schaltet; kein Spielstand), troph_<waffe> (goldene Waffe, sobald im
//   Imperium gekauft: empire.S.troph), light_* (innen: Punktlichter über lightpool; außen: Außenlampen-Uniforms von light.js, nachts),
//   car_0..2 (Stellplätze, Autos folgen später: carSpot(i)), spot_guard_post (Wachmann später: guardPost()).
// Türen/Tor: Öffnungsgrad v ∈ 0…1 läuft mit fester Geschwindigkeit auf das Ziel (jemand nah → 1, sonst nach Haltezeit 0); Bild = f(v), Kollision fährt mit.
// Kein Spielstand: alles folgt aus Ausbauten + Imperiums-Zustand. Fehlt estate.glb, tut das Modul nichts.
// Schnittstelle: app.estate.state() (Tests) · spin(bet) · setBet(i) · tv(on) · carSpot(i) · guardPost() · addOpener(fn → [Vector3])
import * as THREE from 'three';
import * as A from './assets.js';
import { Audio } from './audio.js';
import { SLOT, LUX_TROPHY_IDS, EMP_PROP_IDS, WEAPONS } from './data.js';

const ROOTS = ['estate_base', 'estate_old', 'estate_lot', 'estate_garage', 'estate_lounge', 'estate_guard'];
const AX = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1), z: new THREE.Vector3(0, 1, 0) };   // Blender-Achse → three.js
// Türarten: r = Öffnungsradius (m), tOpen/tClose = Laufzeit (s), hold = Haltezeit nach dem letzten Kontakt (s), snd = Klang
const DOOR = {
  lot_gate: { r: 4.6, tOpen: 3.4, tClose: 4.2, hold: 3, snd: 'est_gate' },
  garage_door: { r: 3.6, tOpen: 2.2, tClose: 2.8, hold: 2.5, snd: 'est_garage' },
  lounge_door: { r: 2.3, tOpen: .7, tClose: 1.1, hold: 1.2, snd: 'est_glass' },
};
const SYM = { cherry: 0, bell: 1, bar: 2, gold: 3, seven: 4, gun: 5 };   // Walzen-Symbol → Farbfeld (b_estate.py SYM: rot, gelb, schwarz, gold, grün, weiß)
const SYM_N = 6, STEP = Math.PI * 2 / SYM_N;
const SPIN = { stop: [1.3, 1.85, 2.4], turns: 3 };   // s bis Walze k steht, volle Umdrehungen
const INDOOR = /^light_(lounge|garage_\d)/;
const GOLD = { color: '#e6b843', metalness: 1, roughness: .25 };
const money = n => '$' + Math.round(n).toLocaleString('en-US');
const ease = x => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
const sstep = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _p = new THREE.Vector3(), _s = new THREE.Vector3(), _m = new THREE.Matrix4(), _i = new THREE.Matrix4();

// ---------- Klänge (synthetisch, wie sfx_events.js) ----------
const AP = Audio.prototype;
AP.s_est_gate = function (t, o) {   // Schiebetor: Motor brummt, Rollen rumpeln auf der Schiene, Anschlag
  const b = this._bus(.4 * (o.vol ?? 1), .2), d = 3.2;
  this._osc(b, 'sawtooth', 62, t, d, { gain: .12, f2: 70, a: .2, curve: 'lin' }); this._nz(b, t, d, { type: 'lowpass', f: 380, gain: .35, a: .3, brown: true });
  for (let i = 0; i < 9; i++) this._nz(b, t + .2 + i * .33 + Math.random() * .08, .06, { f: 900 + Math.random() * 500, q: 2, gain: .12 });
  this._metal(b, t + d - .05, 240, .35, .18, [1, 2.3, 3.7]); return d + .4;
};
AP.s_est_garage = function (t, o) {   // Sektionaltor: Kettenantrieb surrt, Paneele klappern in der Führung
  const b = this._bus(.38 * (o.vol ?? 1), .25), d = 2.4;
  this._osc(b, 'square', 118, t, d, { gain: .05, f2: 124, a: .15, curve: 'lin' }); this._nz(b, t, d, { f: 1400, q: 3, gain: .12, a: .2 });
  for (let i = 0; i < 5; i++) this._metal(b, t + .3 + i * .42, 520 + Math.random() * 160, .12, .06); return d + .3;
};
AP.s_est_glass = function (t, o) {   // Automatik-Glastür: leises pneumatisches Zischen
  const b = this._bus(.28 * (o.vol ?? 1), .2); this._nz(b, t, .6, { f: 2600, f2: 900, q: .8, gain: .25, a: .08 }); this._osc(b, 'sine', 180, t, .5, { gain: .05, f2: 140 }); return .7;
};
AP.s_est_reels = function (t, o) {   // Walzen surren und klickern
  const b = this._bus(.32 * (o.vol ?? 1), .15), d = o.d || 2.4;
  this._nz(b, t, d, { f: 1700, q: 1.5, gain: .14, a: .05 });
  for (let i = 0; i < d / .045; i++) this._nz(b, t + i * .045, .012, { type: 'highpass', f: 4200, gain: .12 * (1 - i * .045 / d) + .03 }); return d;
};
AP.s_est_stop = function (t, o) {   // Walze rastet ein
  const b = this._bus(.45 * (o.vol ?? 1), .2); this._osc(b, 'sine', 140, t, .12, { gain: .5, f2: 70 }); this._metal(b, t, 900, .12, .12); return .2;
};
AP.s_est_win = function (t, o) {   // kleine Gewinnmelodie (bei großem Gewinn länger)
  const b = this._bus(.34 * (o.vol ?? 1), .35), big = !!o.big, N = big ? [523, 659, 784, 1047, 784, 1047, 1319] : [659, 784, 1047];
  N.forEach((f, i) => { this._osc(b, 'square', f, t + i * .11, .16, { gain: .1 }); this._osc(b, 'triangle', f * 2, t + i * .11, .2, { gain: .06 }); });
  return N.length * .11 + .3;
};

export class Estate {
  constructor() {
    this.name = 'estate'; this.ok = false; this.G = {}; this.doors = []; this.lamps = []; this.outs = []; this.key = null; this.clock = 0;
    this.spinS = null; this.reelA = []; this.betI = 0; this.tvOn = true; this.tvT = 0; this.troph = {}; this.openers = [];
  }
  init(app) {
    this.app = app; app.estate = this;
    // Haken vorn (vor coop): Spielautomat und Fernseher laufen auch beim Koop-Gast lokal (Einsatz per RPC an den Host)
    app.hooks.unshift({ owner: 'estate', use: ia => this._use(ia), key: (code, ia) => this._key(code, ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.on((n, d) => { if (n === 'slotSpin' && d?.reels) this._spinStart(d.reels, d.win, false); });
    if (!A.has('estate_base')) { console.info('[estate] estate.glb fehlt – Grundstück ohne 3D'); return; }
    for (const name of ROOTS) { const r = A.tpl(name); if (r) this._build(name, r); }
    this.ok = true;
    this._gold = new THREE.MeshStandardMaterial({ name: 'est_trophy_gold', color: GOLD.color, metalness: GOLD.metalness, roughness: GOLD.roughness, vertexColors: true, envMap: app.scene.environment, envMapIntensity: .9 });
    this._sync(true);
  }
  // ---------- Aufbau ----------
  _build(name, r) {
    const app = this.app, ud = r.userData || {}, short = ud.group || name.replace(/^estate_/, '');
    const body = A.bodyGroup(name); r.matrixWorld.decompose(body.position, body.quaternion, body.scale);
    app.scene.add(body); body.updateMatrixWorld(true);
    const G = { name, short, upgrade: ud.upgrade || null, until: ud.until || null, root: r, body, on: null, parts: {}, cols: [], marks: A.marks(r) };
    G.cols = app.phys.addStatic(A.colBoxes(r, r, p => p !== r && !!p.userData?.part), body, { type: 'wall', estate: short });
    const inv = new THREE.Matrix4().copy(r.matrixWorld).invert();
    for (const [pn, node] of Object.entries(A.partNodes(name))) {
      const g = A.nodeGroup(node, true); _m.multiplyMatrices(inv, node.matrixWorld).decompose(g.position, g.quaternion, g.scale);
      body.add(g); g.updateMatrixWorld(true);
      const pud = node.userData || {}, P = { name: pn, obj: g, ud: pud, restP: g.position.clone(), restQ: g.quaternion.clone(), axis: AX[pud.axis] || AX.z, cols: [], boxes: [] };
      const kind = pud.kind || (pn === 'lot_gate' ? 'lot_gate' : null);
      if (DOOR[kind]) {   // Tür/Tor: eigene Kollision, fährt mit
        P.boxes = A.colBoxes(node, node);
        const bb = new THREE.Box3().setFromObject(g), sz = bb.getSize(new THREE.Vector3());
        Object.assign(P, { kind, door: true, v: 0, hold: 0, mid: bb.getCenter(new THREE.Vector3()).setY(0), half: Math.max(sz.x, sz.z) / 2, G,   // half: halbe Öffnungsbreite (guards.js: Laufraster)
          amount: kind === 'lot_gate' ? +(pud.slide ?? -5.35) : +(pud.open ?? (Math.PI / 2)) });   // slide entlang der Achse (y → −z: −5,35 heißt +5,35 m in z)
        if (kind === 'garage_door') this._trackSetup(P);
        P.cols = P.boxes.length ? app.phys.addStatic(P.boxes, g, { type: 'estdoor', est: P }) : [];
        this.doors.push(P);
      }
      G.parts[pn] = P;
    }
    // Glastür-Paar: gemeinsame Mitte (beide Flügel öffnen zusammen)
    const pair = Object.values(G.parts).filter(P => P.kind === 'lounge_door');
    if (pair.length > 1) { const c = pair.reduce((a, P) => a.add(P.mid), new THREE.Vector3()).multiplyScalar(1 / pair.length), h = Math.max(...pair.map(P => P.mid.distanceTo(c) + P.half)); for (const P of pair) { P.mid = c.clone(); P.half = h; } }
    // Lichter: innen echte Punktlichter (lightpool wählt die nächsten), außen Außenlampen von light.js (nachts, ohne Lichterzahl)
    for (const [mn, m] of Object.entries(G.marks)) {
      if (!mn.startsWith('light_')) continue;
      const col = m.ud?.color || '#ffd9a0', pw = +(m.ud?.power || 60);
      if (INDOOR.test(mn)) {
        const L = new THREE.PointLight(col, 0, Math.min(14, 5 + Math.sqrt(pw) * .45), 1.8); L.position.copy(m.p); L.visible = false;
        L.userData.on = 6 * Math.min(3, pw / 60); L.userData.mark = mn; body.add(L); this.lamps.push({ L, G });
      } else if (app.light?.outLamps) {
        const o = { p: m.p.clone().applyMatrix4(r.matrixWorld).add(new THREE.Vector3(0, -.2, 0)), r: Math.max(5, Math.sqrt(pw) * .6), c: new THREE.Color(col).multiplyScalar(pw / 1400 * 4.8 * 2.2), off: true, est: mn };
        app.light.outLamps.push(o); this.outs.push({ o, G });
      }
    }
    // Lounge: Fernseher, Spielautomat, Trophäen
    if (short === 'lounge') this._lounge(G);
    this.G[short] = G;
  }
  _lounge(G) {
    const tv = G.marks.m_tv;
    if (tv) {
      const w = +(tv.ud?.w || 2.36), h = +(tv.ud?.h || 1.27), cv = document.createElement('canvas'); cv.width = 1024; cv.height = Math.round(1024 * h / w);
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
      const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w * .985, h * .975), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2 }));
      mesh.position.copy(tv.p).add(_v.set(0, 0, 1).applyQuaternion(tv.q).multiplyScalar(.006)); mesh.quaternion.copy(tv.q); mesh.name = 'est_tv_screen';
      G.body.add(mesh); this.tvS = { mesh, cv, g: cv.getContext('2d'), tex, w, h, mark: tv, last: -1 };
    }
    for (const id of LUX_TROPHY_IDS) { const m = G.marks['troph_' + id]; if (m) this.troph[id] = { m, mesh: null }; }
    this.slotP = { reels: [0, 1, 2].map(k => G.parts['slot_reel_' + k]).filter(Boolean), lever: G.parts.slot_lever || null, m0: G.marks.m_slot_0, m1: G.marks.m_slot_1 };
    this.reelA = this.slotP.reels.map((P, k) => this._symAngle(k, ['cherry', 'bell', 'bar'][k]));   // Startbild
  }
  // ---------- Sichtbarkeit (Ausbau) ----------
  groupOn(G) { const e = this.app.eco; if (!e) return !G.upgrade; return G.upgrade ? e.has(G.upgrade) : G.until ? !e.has(G.until) : true; }
  _sync(force = false) {
    if (!this.ok) return;
    const k = Object.values(this.G).map(G => this.groupOn(G) ? 1 : 0).join('') + (this.app.eco?.has('lot_south') ? 'L' : '');
    if (!force && k === this.key) return; this.key = k;
    for (const G of Object.values(this.G)) {
      const on = this.groupOn(G); if (G.on === on && !force) continue; G.on = on;
      G.body.visible = on; for (const c of G.cols) c.setEnabled(on);
      for (const P of Object.values(G.parts)) for (const c of P.cols) c.setEnabled(on);
    }
    for (const { L, G } of this.lamps) { L.visible = !!G.on; L.intensity = G.on ? L.userData.on : 0; }
    for (const { o, G } of this.outs) o.off = !G.on;
    this.app.warmShaders?.();
  }
  refresh() { this._sync(true); this._trophies(); }
  // ---------- pro Spielschritt ----------
  update(dt) {
    if (!this.ok) return;
    this.clock += dt; this._sync();
    for (const D of this.doors) this._door(D, dt);
    this._slotFrame();
    this._trophies();
    this._tv(dt);
  }
  // Wer ist in der Nähe? Spieler, Koop-Mitspieler, Autos (später: addOpener bzw. app.cars.positions())
  _near(p, r) {
    const app = this.app, d = q => Math.hypot(q.x - p.x, q.z - p.z) < r;
    if (d(app.camera.position)) return true;
    for (const P of app.coop?.players?.values?.() || []) if (P.w?.pos && d(P.w.pos)) return true;
    for (const f of this.openers) for (const q of f() || []) if (q && d(q)) return true;
    for (const q of app.cars?.positions?.() || []) if (q && d(q)) return true;   // Hook für fahrbare Autos (Phase 3)
    return false;
  }
  addOpener(fn) { this.openers.push(fn); }
  locked(D) { return D.kind === 'lot_gate' && !this.app.eco?.has('lot_south'); }
  _door(D, dt) {
    const spec = DOOR[D.kind]; if (!D.G.on) { if (D.v) { D.v = 0; D.hold = 0; this._pose(D); } return; }
    const lock = this.locked(D), near = !lock && this._near(D.mid, spec.r);
    D.hold = near ? spec.hold : lock ? 0 : Math.max(0, D.hold - dt);
    const tgt = D.hold > 0 ? 1 : 0, prev = D.v;
    D.v = tgt > D.v ? Math.min(1, D.v + dt / spec.tOpen) : Math.max(0, D.v - dt / spec.tClose);
    if (D.v === prev) return;
    this._pose(D);
    if ((prev === 0 && D.v > 0) || (prev === 1 && D.v < 1)) this.app.audio?.play?.(spec.snd, { pos: D.mid, range: 24 });
  }
  // Deckenlauf: Vektor Drehpunkt → Unterkante (Teil-Rahmen) und die Endlage dieser Unterkante (Rahmen der Gruppe = „nach innen“ · L)
  _trackSetup(P) {
    const g = P.obj, bb = new THREE.Box3(); g.updateMatrixWorld(true); _i.copy(g.matrixWorld).invert();
    g.traverse(o => { if (o.isMesh) { o.geometry.computeBoundingBox(); bb.union(o.geometry.boundingBox.clone().applyMatrix4(_m.multiplyMatrices(_i, o.matrixWorld))); } });
    const down = new THREE.Vector3(0, bb.isEmpty() ? -2.42 : bb.min.y, 0);
    P.track = { down, L: down.length(), inL: down.clone().applyQuaternion(_q.setFromAxisAngle(P.axis, P.amount)).applyQuaternion(P.restQ) };
  }
  _pose(D) {
    const e = sstep(D.v), g = D.obj;
    if (D.kind === 'lot_gate') { g.position.copy(D.restP).addScaledVector(D.axis, D.amount * e); g.quaternion.copy(D.restQ); }
    else if (D.track) {   // Deckenlauf: kippen um die Oberkante (Gegenrichtung zum alten Schwenk), Oberkante gleitet nach innen
      const phi = Math.abs(D.amount) * e;
      g.position.copy(D.restP).addScaledVector(D.track.inL, Math.sin(phi) / Math.max(1e-3, Math.sin(Math.abs(D.amount))));
      g.quaternion.copy(D.restQ).multiply(_q.setFromAxisAngle(D.axis, -D.amount * e));
    }
    else { g.position.copy(D.restP); g.quaternion.copy(D.restQ).multiply(_q.setFromAxisAngle(D.axis, D.amount * e)); }
    g.updateMatrixWorld(true);
    D.cols.forEach((c, i) => {
      const b = D.boxes[i] || D.boxes[0];
      _m.compose(_p.fromArray(b.c), _q.fromArray(b.q), _s.set(1, 1, 1)).premultiply(g.matrixWorld).decompose(_p, _q, _s);
      c.setTranslationWrtParent({ x: _p.x, y: _p.y, z: _p.z }); c.setRotationWrtParent({ x: _q.x, y: _q.y, z: _q.z, w: _q.w });
    });
  }
  // ---------- Zielen: was ist im Blick? ----------
  _hit(ia) { const h = ia.target || ia.far; return h && h.toi <= 4 ? h : null; }
  _local(m, p) { return _w.copy(p).sub(m.p).applyQuaternion(_q.copy(m.q).invert()); }   // Punkt im Rahmen einer Marke
  _slotAt(ia) {
    const S = this.slotP; if (!S || !this.G.lounge?.on) return null;
    const h = this._hit(ia); if (!h) return null;
    for (const [m, live] of [[S.m0, true], [S.m1, false]]) { if (!m) continue; const l = this._local(m, h.point); if (Math.abs(l.x) < .48 && l.z > .15 && l.z < 1.25 && h.point.y < 2.3) return { live }; }
    return null;
  }
  _tvAt(ia) {
    const T = this.tvS; if (!T || !this.G.lounge?.on) return false;
    const h = this._hit(ia); if (!h) return false;
    const l = this._local(T.mark, h.point); return Math.abs(l.x) < T.w / 2 + .12 && Math.abs(l.y) < T.h / 2 + .12 && Math.abs(l.z) < .45;
  }
  // abgeschlossenes Tor im Blick – auch die Bauzaun-Verschalung davor (estate_old) zählt
  _gateAt(ia) {
    const h = ia.target, o = h?.owner; if (!o) return null;
    if (o.type === 'estdoor' && o.est?.kind === 'lot_gate') return this.locked(o.est) ? o.est : null;
    if (o.type === 'wall' && o.estate === 'old') { const D = this.doors.find(x => x.kind === 'lot_gate'); return D && this.locked(D) && Math.hypot(h.point.x - D.mid.x, h.point.z - D.mid.z) < 4 ? D : null; }
    return null;
  }
  _prompt(ia, P) {
    if (!this.ok || this.app.remoteActor) return false;
    const t = this.app.t, sl = this._slotAt(ia);
    if (sl) {
      P.title = t(sl.live ? 'est.slot.title' : 'est.slot.deco');
      if (!sl.live) { P.sub = t('est.slot.decoSub'); return true; }
      P.sub = this.spinS && !this.spinS.done ? t('est.slot.spinning') : t('est.slot.sub', { bet: money(this.bet), top: SLOT.pay3.gold });
      P.keys.push(['E', t('est.slot.k.spin', { bet: money(this.bet) })], ['T', t('est.slot.k.bet')]); return true;
    }
    if (this._tvAt(ia)) { P.title = t('est.tv.title'); P.sub = t(this.tvOn ? 'est.tv.onSub' : 'est.tv.offSub'); P.keys.push(['E', t(this.tvOn ? 'est.tv.k.off' : 'est.tv.k.on')]); return true; }
    const D = this._gateAt(ia);
    if (D) { P.title = t('est.gate.title'); P.sub = t('est.locked', { up: t('up.lot_south') }); return true; }
    return false;
  }
  _use(ia) {
    if (!this.ok || this.app.remoteActor) return false;
    const sl = this._slotAt(ia);
    if (sl) { if (sl.live) this.spin(this.bet); else this.app.audio?.play?.('click'); return true; }
    if (this._tvAt(ia)) { this.tv(!this.tvOn); return true; }
    const D = this._gateAt(ia);
    if (D) { const t = this.app.t; this.app.audio?.play?.('rattle', { vol: .7 }); this.app.ui?.toast(t('est.locked', { up: t('up.lot_south') }), 'bad'); return true; }
    return false;
  }
  _key(code, ia) {
    if (code !== 'KeyT' || !this.ok || this.app.remoteActor) return false;
    const sl = this._slotAt(ia); if (!sl?.live) return false;
    this.setBet(this.betI + 1); this.app.audio?.play?.('ui_click'); this.app.ui?.toast(this.app.t('est.slot.betSet', { bet: money(this.bet) }), 'info'); return true;
  }
  // ---------- Spielautomat ----------
  get bet() { return SLOT.bets[this.betI % SLOT.bets.length]; }
  setBet(i) { this.betI = ((i | 0) % SLOT.bets.length + SLOT.bets.length) % SLOT.bets.length; return this.bet; }
  busy() { return !!(this.spinS && !this.spinS.done); }
  // Einsatz setzen und Hebel ziehen: Host rechnet selbst (empire.slot), Koop-Gast fragt den Host
  async spin(bet = this.bet) {
    const app = this.app, t = app.t;
    if (this.busy()) return { ok: false, err: 'busy' };
    const r = app.coop?.guest ? await app.coop.sync.call('empAct', ['slot', String(bet), '']) : app.empAct?.('slot', String(bet), '');
    if (!r?.ok) { const k = 'emp.err.' + (r?.err || 'x'); app.ui?.toast(t(k), 'bad'); app.audio?.play?.('deny'); return r || { ok: false }; }
    if (!this.busy() || this.spinS.reels.join() !== r.reels.join()) this._spinStart(r.reels, r.win, true);   // Host: läuft schon über das Ereignis slotSpin
    this.spinS.mine = true; this.spinS.mult = r.mult;
    return r;
  }
  _symAngle(k, sym) { const j = (((SYM[sym] ?? 0) - 2 * k) % SYM_N + SYM_N) % SYM_N; return Math.PI / 2 - j * STEP; }
  _spinStart(reels, win, mine) {
    if (!this.ok || !this.slotP?.reels.length || this.busy()) return;
    const from = this.reelA.slice(), to = reels.map((s, k) => {
      const a = this._symAngle(k, s), base = a + Math.ceil((from[k] - a) / (2 * Math.PI)) * 2 * Math.PI;
      return base + 2 * Math.PI * (SPIN.turns + k);
    });
    this.spinS = { t0: this.clock, from, to, reels: reels.slice(), win: win || 0, mine, done: false, stopped: 0 };
    const at = this._slotPos();
    this.app.audio?.play?.('lever', { pos: at, range: 14 }); this.app.audio?.play?.('est_reels', { pos: at, range: 14, d: SPIN.stop[2] });
  }
  _slotPos() { const R = this.slotP?.reels[1]; return R ? R.obj.getWorldPosition(new THREE.Vector3()) : null; }
  // Walzen + Hebel = reine Funktion der Zeit seit dem Ziehen
  _slotFrame() {
    const S = this.slotP; if (!S || !S.reels.length) return;
    const sp = this.spinS, tau = sp ? this.clock - sp.t0 : 1e9;
    S.reels.forEach((P, k) => {
      if (sp && !sp.done) { const T = SPIN.stop[k]; this.reelA[k] = tau >= T ? sp.to[k] : sp.from[k] + (sp.to[k] - sp.from[k]) * ease(tau / T); }
      P.obj.quaternion.copy(P.restQ).multiply(_q.setFromAxisAngle(AX.x, this.reelA[k]));
    });
    if (S.lever) {
      const pull = +(S.lever.ud.pull ?? .9), f = !sp ? 0 : tau < .18 ? tau / .18 : tau < .8 ? 1 - sstep((tau - .18) / .62) : 0;
      S.lever.obj.quaternion.copy(S.lever.restQ).multiply(_q.setFromAxisAngle(AX.x, pull * f));
    }
    if (!sp || sp.done) return;
    const n = SPIN.stop.filter(T => tau >= T).length;
    if (n > sp.stopped) { sp.stopped = n; this.app.audio?.play?.('est_stop', { pos: this._slotPos(), range: 14 }); }
    if (n === S.reels.length) {
      sp.done = true; for (let k = 0; k < this.reelA.length; k++) this.reelA[k] = ((sp.to[k] % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
      if (sp.win > 0) this.app.audio?.play?.('est_win', { pos: this._slotPos(), range: 16, big: sp.win >= this.bet * 20 });
      if (sp.mine) { const t = this.app.t; this.app.ui?.toast(sp.win > 0 ? t('est.slot.win', { n: money(sp.win), m: sp.mult ?? Math.round(sp.win / Math.max(1, this.bet)) }) : t('est.slot.lose'), sp.win > 0 ? 'money' : 'info'); if (sp.win > 0) this.app.audio?.play?.('cash'); }
    }
  }
  // angezeigtes Symbol je Walze (aus dem Winkel; Tests)
  shown() { return this.reelA.map((a, k) => { const j = ((Math.round((Math.PI / 2 - a) / STEP) % SYM_N) + SYM_N) % SYM_N, s = (j + 2 * k) % SYM_N; return Object.keys(SYM).find(n => SYM[n] === s); }); }
  // ---------- Trophäen: goldene Kopie je gekaufter Waffe in ihrer Nische ----------
  _trophies() {
    const E = this.app.empire?.S, on = !!this.G.lounge?.on;
    for (const [id, T] of Object.entries(this.troph)) {
      const want = on && !!E?.troph?.[id];
      if (want && !T.mesh) T.mesh = this._goldGun(id, T.m);
      if (T.mesh) T.mesh.visible = want;
    }
  }
  _goldGun(id, m) {
    if (!WEAPONS[id]) return null;
    const K = A.kind('w:' + id), g = new THREE.Group(); g.name = 'est_troph_' + id;
    for (const p of K.parts) { const me = new THREE.Mesh(p.geometry, this._gold); me.castShadow = false; me.receiveShadow = true; g.add(me); }
    const sz = K.size, ctr = K.center, inner = new THREE.Group(); inner.add(...g.children); g.add(inner);
    const rot = sz.z > sz.x;   // Lauf entlang x (Nischenbreite); sonst um die Hochachse drehen
    const len = rot ? sz.z : sz.x, dep = rot ? sz.x : sz.z, w = +(m.ud?.w || 1.9), h = +(m.ud?.h || .7);
    const k = Math.min(w * .84 / Math.max(.05, len), h * .78 / Math.max(.05, sz.y), .11 / Math.max(.01, dep));   // Breite, Höhe, Tiefe der Nische (Samt bis Glas ~0,12 m)
    if (rot) inner.rotation.y = Math.PI / 2;
    inner.position.copy(ctr).applyEuler(inner.rotation).negate();   // Mitte der Waffe auf die Marke
    g.scale.setScalar(k); g.position.copy(m.p); g.quaternion.copy(m.q);
    this.G.lounge.body.add(g); this.app.warmShaders?.(); return g;
  }
  // ---------- Fernseher: Imperiums-Zahlen, Nachrichten, Börsenlaufband ----------
  tv(on) { this.tvOn = !!on; this.app.audio?.play?.('click'); if (this.tvS) { this.tvS.last = -1; this.tvS.mesh.visible = this.tvOn; } return this.tvOn; }
  _tv(dt) {
    const T = this.tvS; if (!T) return;
    T.mesh.visible = this.tvOn && !!this.G.lounge?.on; if (!T.mesh.visible) return;
    const cam = this.app.camera.position; if (cam.distanceTo(T.mark.p) > 16) return;
    this.tvT += dt; const fr = Math.floor(this.clock * 12); if (fr === T.last) return; T.last = fr;
    this._drawTv(T);
  }
  _drawTv(T) {
    const app = this.app, t = app.t, g = T.g, W = T.cv.width, H = T.cv.height, E = app.empire, S = E?.S, eco = app.eco, now = this.clock;
    const bg = g.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, '#0b1b33'); bg.addColorStop(1, '#050b16'); g.fillStyle = bg; g.fillRect(0, 0, W, H);
    // Kopfzeile
    g.fillStyle = '#c8102e'; g.fillRect(0, 0, W, 62); g.fillStyle = '#fff'; g.font = '800 40px "Barlow Condensed","Arial Narrow",sans-serif'; g.textBaseline = 'middle'; g.textAlign = 'left';
    g.fillText(t('est.tv.channel'), 24, 33);
    const hr = eco?.hour?.() ?? 12, hh = Math.floor(hr), mm = Math.floor((hr - hh) * 60);
    g.textAlign = 'right'; g.fillText(String(hh).padStart(2, '0') + ':' + String(mm).padStart(2, '0'), W - 24, 33);
    if (Math.floor(now * 1.5) % 2) { g.fillStyle = '#fff'; g.beginPath(); g.arc(W - 150, 33, 9, 0, Math.PI * 2); g.fill(); }
    g.font = '700 24px "Barlow Condensed","Arial Narrow",sans-serif'; g.fillText(t('est.tv.live'), W - 166, 34);
    // Imperiums-Zahlen
    const nOwn = S ? EMP_PROP_IDS.filter(id => S.own[id]).length : 0;
    const rows = [[t('est.tv.inc'), money(E?.incDay?.() || 0) + ' / ' + t('emp.dayU')], [t('est.tv.cost'), money(E?.costDay?.() || 0) + ' / ' + t('emp.dayU')],
      [t('est.tv.props'), nOwn + ' / ' + EMP_PROP_IDS.length], [t('est.tv.cash'), money(eco?.S.money || 0)], [t('est.tv.turf'), (S?.stats.won || 0) + ' : ' + (S?.stats.lost || 0)],
      [t('est.tv.guards'), String(S?.guards || 0)]];
    g.textAlign = 'left'; g.fillStyle = '#ffd34d'; g.font = '800 34px "Barlow Condensed","Arial Narrow",sans-serif'; g.fillText(t('est.tv.empire'), 28, 100);
    rows.forEach(([a, b], i) => { const y = 148 + i * 44; g.fillStyle = 'rgba(255,255,255,.06)'; g.fillRect(24, y - 20, 460, 38);
      g.fillStyle = '#9fb3c8'; g.font = '600 26px "Barlow Condensed","Arial Narrow",sans-serif'; g.fillText(a, 36, y);
      g.fillStyle = '#fff'; g.font = '700 28px "Barlow Condensed","Arial Narrow",sans-serif'; g.textAlign = 'right'; g.fillText(b, 474, y); g.textAlign = 'left'; });
    // Kurve „C&C-Index“: Verlauf aus festem Zufall je Minute Spielzeit (gleich für alle, ändert sich langsam)
    const cx = 520, cy = 86, cw = W - cx - 28, ch = 230, n = 40, minute = Math.floor((eco?.S.time || 0) / 60);
    g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(cx, cy, cw, ch); g.fillStyle = '#9fb3c8'; g.font = '700 24px "Barlow Condensed","Arial Narrow",sans-serif'; g.fillText(t('est.tv.index'), cx + 12, cy + 22);
    const val = i => { let v = 100; for (let j = 0; j <= i; j++) v += (hash(minute - n + j) - .47) * 6; return v + nOwn * 3; };
    const vs = Array.from({ length: n }, (_, i) => val(i)), lo = Math.min(...vs) - 2, hi = Math.max(...vs) + 2, up = vs[n - 1] >= vs[0];
    g.strokeStyle = up ? '#3ddc84' : '#ff5a4d'; g.lineWidth = 4; g.beginPath();
    vs.forEach((v, i) => { const x = cx + 12 + i / (n - 1) * (cw - 24), y = cy + ch - 16 - (v - lo) / (hi - lo) * (ch - 56); i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke();
    g.fillStyle = up ? '#3ddc84' : '#ff5a4d'; g.textAlign = 'right'; g.font = '800 30px "Barlow Condensed","Arial Narrow",sans-serif';
    g.fillText((up ? '▲ ' : '▼ ') + (vs[n - 1] / vs[0] * 100 - 100).toFixed(1).replace('.', app.getLang?.() === 'de' ? ',' : '.') + ' %', cx + cw - 12, cy + 24); g.textAlign = 'left';
    // Schlagzeile (letztes Imperiums-Ereignis)
    const l = S?.log?.[0], head = l ? t('emp.log.' + l.k, { name: l.id ? (t('emp.p.' + l.id) !== 'emp.p.' + l.id ? t('emp.p.' + l.id) : t('emp.c.' + l.id) !== 'emp.c.' + l.id ? t('emp.c.' + l.id) : WEAPONS[l.id]?.name || l.id) : '', n: l.n }) : t('est.tv.quiet');
    g.fillStyle = '#ffd34d'; g.fillRect(cx, cy + ch + 14, 8, 64); g.fillStyle = '#fff'; g.font = '700 28px "Barlow Condensed","Arial Narrow",sans-serif';
    g.fillText(t('est.tv.breaking'), cx + 20, cy + ch + 32); g.font = '600 26px "Barlow Condensed","Arial Narrow",sans-serif'; g.fillStyle = '#d7e2ee'; g.fillText(fit(g, head, cw - 24), cx + 20, cy + ch + 64);
    // Laufband unten: Kurse (fester Zufall je Spielminute) + Hinweise
    const by = H - 46; g.fillStyle = '#ffd34d'; g.fillRect(0, by - 24, W, 48); g.fillStyle = '#0b1b33'; g.fillRect(0, by - 24, 150, 48);
    const items = TICK.map((c, i) => { const d = (hash(minute * 7 + i) - .48) * 6; return c + ' ' + (d >= 0 ? '▲' : '▼') + Math.abs(d).toFixed(2); }).concat(t('est.tv.tick'));
    const txt = items.join('   •   ') + '   •   ';
    g.font = '700 28px "Barlow Condensed","Arial Narrow",sans-serif'; const tw = g.measureText(txt).width, off = (now * 80) % tw;
    g.save(); g.beginPath(); g.rect(150, by - 24, W - 150, 48); g.clip(); g.fillStyle = '#0b1b33';
    for (let x = 160 - off; x < W; x += tw) g.fillText(txt, x, by + 1); g.restore();
    g.fillStyle = '#ffd34d'; g.font = '800 26px "Barlow Condensed","Arial Narrow",sans-serif'; g.fillText(t('est.tv.market'), 14, by + 1);
    T.tex.needsUpdate = true;
  }
  // ---------- Hooks für später (Autos, Wachleute) ----------
  // Stellplatz i der Garage (Marke car_i, Fahrzeugfront zeigt zum Tor hinaus): {p, q, bay} in Weltkoordinaten oder null (Garage nicht gekauft)
  carSpot(i) { const G = this.G.garage, m = G?.marks['car_' + i]; return m && G.on ? { p: m.p.clone(), q: m.q.clone(), bay: +(m.ud?.bay ?? i) } : null; }
  // Posten des Wachmanns am Wachhaus (Marke spot_guard_post): {p, q} oder null (kein Wachhaus)
  guardPost() { const G = this.G.guard, m = G?.marks.spot_guard_post; return m && G.on ? { p: m.p.clone(), q: m.q.clone() } : null; }
  // ---------- Tests ----------
  state() {
    const groups = {};
    for (const [k, G] of Object.entries(this.G)) groups[k] = { on: !!G.on, vis: G.body.visible, cols: G.cols.length, colsOn: G.cols.filter(c => c.isEnabled()).length };
    const doors = {}; for (const D of this.doors) doors[D.name] = { v: +D.v.toFixed(3), locked: this.locked(D), mid: D.mid.toArray().map(x => +x.toFixed(2)), cols: D.cols.length, colsOn: D.cols.filter(c => c.isEnabled()).length,
      colAt: D.cols[0] ? (({ x, y, z }) => [+x.toFixed(2), +y.toFixed(2), +z.toFixed(2)])(D.cols[0].translation()) : null };
    return { ok: this.ok, groups, doors, bet: this.bet, busy: this.busy(), reels: this.spinS?.reels || null, shown: this.slotP?.reels.length ? this.shown() : null,
      tv: { on: this.tvOn, has: !!this.tvS, vis: !!this.tvS?.mesh.visible }, troph: Object.entries(this.troph).filter(([, T]) => T.mesh?.visible).map(([id]) => id),
      lamps: this.lamps.filter(x => x.L.visible).length, outs: this.outs.filter(x => !x.o.off).length };
  }
}
const TICK = ['CNC', 'RACN', 'PORT', 'KWSK', 'NEON', 'GOLD', 'FRT7', 'OPGC'];
function hash(i) { let x = Math.imul((i | 0) ^ 0x9e3779b9, 0x85ebca6b); x ^= x >>> 13; x = Math.imul(x, 0xc2b2ae35); x ^= x >>> 16; return (x >>> 0) / 4294967296; }
function fit(g, s, w) { if (g.measureText(s).width <= w) return s; while (s.length > 3 && g.measureText(s + '…').width > w) s = s.slice(0, -1); return s + '…'; }
