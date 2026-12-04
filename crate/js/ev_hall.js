// Hallen-Ereignisse (Leon 02.12.2026: Zufallsereignisse mit Humor): Tauben, Lagerkatze, Stromausfall + Sicherungskasten + Taschenlampe, Dachleck.
// Ereignisse laufen über app.hallEvents (ev_runner.js → Planer events.js); Zustand in eco.S.hx (Spielstand, Koop: Host entscheidet).
//   Tauben (pigeons): fliegen durch ein offenes Rolltor auf die Regale, koten auf Ware (hx.dirty[id] → „verschmutzt“, Reklamation −10 % beim Versand,
//     E zum Abwischen). Verscheuchen: E in ihre Richtung (Klatschen), unter ihnen durchlaufen, Ausbau „Taubenschutz-Netz“ (pnet) hält sie draußen,
//     adoptierte Katze jagt sie.
//   Katze (cat): kommt herein, wirft kleine Ware aus dem untersten Regalfach (Physik), lässt sich füttern (E) und adoptieren (E, Name) → Korb + Napf,
//     lebt dann in der Halle, jagt Tauben, Streicheln (E) hebt die Laune des Personals.
//   Stromausfall (power): Hallenlicht aus (Notbeleuchtung an), Automatik steht; Sicherungskasten: E Tür auf, E Hebel hoch → Strom zurück.
//     app.power { on, out, since } und app.events('powerOut' | 'powerOn') (Einbrüche werden im Dunkeln wahrscheinlicher – anderes Modul).
//   Taschenlampe: H (F/L sind belegt: Mod abnehmen, ablehnen, Geldlager, Etikett).
//   Dachleck (leak): nur bei Regen; Tropfen über einem Regalfach, Ware darunter wird nass (hx.wet[id] ≥ 14 s = Wasserschaden, −25 % beim Versand),
//     Pfütze darunter; Eimer (t:bucket) unter die Tropfen stellen fängt sie; Dachdecker über den Laptop (Pinnwand) dichtet das Dach ab.
import * as THREE from 'three';
import * as A from './assets.js';
import { makePigeon, posePigeon, makeCat, poseCat } from './animals.js';
import { hx, h01, seedOf, pickSoft, rayDist, placeProp, navRebuild, makeTrack, trackAt, trackDur, sub, note, stat, first, live, snd, clamp, sstep, lerp, wrapA, textSprite, UP } from './ev_common.js';
import { kindOf, valueOf } from './data.js';

const PIG = { n: [3, 6], fly: 3.2, leave: 2.6, drop: 17, life: 330, scare: 1.7 };
const CAT = { walk: .85, run: 2.6, visit: 160, swipe: 1.6, knock: 4, petCd: 45, huntMsg: 900 };   // huntMsg: „hat die Tauben verjagt“ höchstens alle 15 min
const LEAK = { tick: .55, wet: 14, pud: .02, dry: .006, fixCost: 450, fixT: 30, okFor: 3600 };
export const PEN = { dirt: .1, wet: .25 };
const TUBE = { cost: 60, life: 7200 };   // neue Neonröhre: 60 $, hält 6 Spieltage (Tag = 1200 s)
const FB = {   // Ersatzplätze [x, y, z, gier], solange hall.glb die Spots nicht hat (ASSETS.md)
  spot_fusebox: [-14.55, 0, -10.88, 0],
  spot_emerg_1: [-12.4, 2.55, -10.88, 0], spot_emerg_2: [-15.88, 2.7, 1.3, Math.PI / 2], spot_emerg_3: [15.62, 4.2, 3.0, -Math.PI / 2], spot_emerg_4: [1.2, 3.1, -10.88, 0],
};
const CAT_SPOTS = [[-15.25, 3.55], [-12.35, 3.3], [-15.2, -.25], [-11.6, 4.4]];
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), _bb = new THREE.Box3();

export class EvHall {
  constructor() { this.name = 'evhall'; this.pigs = []; this.cat = null; this.flash = false; this.emerg = []; this.dirtCnt = 0; }
  init(app) {
    this.app = app; app.evHall = this; this.root = new THREE.Group(); this.root.name = 'evhall'; app.scene.add(this.root);
    // Taschenlampe: SpotLight an der Kamera, immer vorhanden (Stärke 0 = aus) → Lichterzahl bleibt fest (keine Shader-Neuübersetzung)
    const F = this.torch = new THREE.SpotLight('#fff1d6', 1e-4, .01, .44, .5, 1.5); F.position.set(.14, -.12, 0); F.target.position.set(.05, -.25, -4); F.castShadow = false;
    app.camera.add(F, F.target); F.userData.torch = 1;
    // Schmutz-/Nässe-Flecken auf Ware: kleine Scheiben (ein Draw-Call je Art)
    const disc = new THREE.CircleGeometry(1, 9); disc.rotateX(-Math.PI / 2);
    this.dirtM = new THREE.InstancedMesh(disc, new THREE.MeshStandardMaterial({ color: 0xf1efe6, roughness: .9, polygonOffset: true, polygonOffsetFactor: -2 }), 160);
    this.wetM = new THREE.InstancedMesh(disc, new THREE.MeshStandardMaterial({ color: 0x1d2a33, roughness: .08, metalness: .1, transparent: true, opacity: .55, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }), 120);
    for (const M of [this.dirtM, this.wetM]) { M.count = 0; M.frustumCulled = false; this.root.add(M); }
    // Dachleck: Tropfen (fallende Striche), Ring am Aufschlag, Pfütze
    this.dropM = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 6, 4), new THREE.MeshStandardMaterial({ color: 0x9fc4dc, roughness: .05, transparent: true, opacity: .7 }), 10); this.dropM.count = 0; this.dropM.frustumCulled = false; this.root.add(this.dropM);
    this.puddle = new THREE.Mesh(new THREE.CircleGeometry(1, 28), new THREE.MeshStandardMaterial({ color: 0x15202a, roughness: .04, metalness: .2, transparent: true, opacity: .62, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 }));
    this.puddle.rotation.x = -Math.PI / 2; this.puddle.visible = false; this.puddle.renderOrder = 1; this.root.add(this.puddle);
    this.ring = new THREE.Mesh(new THREE.RingGeometry(.6, 1, 18), new THREE.MeshBasicMaterial({ color: 0xbfd8e8, transparent: true, opacity: .5, depthWrite: false }));
    this.ring.rotation.x = -Math.PI / 2; this.ring.visible = false; this.root.add(this.ring);
    // Interaktion: E (use) und H (Taschenlampe, rein lokal)
    app.hooks.push({ use: ia => this._use(ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.hooks.unshift({ owner: 'evhall', key: (code, ia) => this._key(code, ia) });
    // Strom: Schnittstelle für andere Module (Einbrüche im Dunkeln)
    const self = this;
    app.power = { get out() { return !!hx(app)?.power?.out; }, get on() { return !hx(app)?.power?.out; }, get since() { return hx(app)?.power?.t0 ?? 0; } };
    this._wraps();
    app.on((name, d) => this._onEvent(name, d));
    const R = app.hallEvents; void self;
    R?.register({ id: 'pigeons', weight: 10, cooldown: 600, when: c => this._pigWhen(c), start: c => this._pigStart(c), update: dt => this._pigUpdate(dt), end: () => this._pigEnd() });
    R?.register({ id: 'cat', weight: 7, cooldown: 900, when: c => !this._catAdopted() && c.level >= 1 && this._catSt() !== 'visit', start: c => this._catVisit(c), update: () => this._catVisitDone(), end: () => {} });
    R?.register({ id: 'power', weight: 5, cooldown: 1100, when: c => !c.app.power.out && c.level >= 2, start: c => this._powerOut(c.opt?.cause || 'overload'), update: () => !hx(this.app).power?.out && this.app.eco.S.time - (hx(this.app).power.tOn || 0) > 2, end: () => {} });
    R?.register({ id: 'leak', weight: 9, cooldown: 700, when: c => (c.app.weather?.rain ?? 0) > .3 && !(hx(c.app).roofOk > c.now) && this._slotsAll().length > 0, start: c => this._leakStart(c), update: dt => this._leakUpdate(dt), end: () => this._leakEnd() });
  }
  // flackernde Röhre über den Regalen getauscht? (Pinnwand: tube(); life.js fragt das ab)
  tubeOk() { return (this.H?.tubeOk || 0) > this._now(); }
  replaceTube() { const app = this.app; if (this.tubeOk()) return { ok: false, err: 'ok' }; if (!app.eco.spend(TUBE.cost, 'event:tube')) return { ok: false, err: 'money' }; this.H.tubeOk = this._now() + TUBE.life; app.audio?.play('click'); app.ui?.toast(app.t('ev.tube.done'), 'good'); stat(app, 'tubes'); return { ok: true }; }
  // ---------- Hilfen ----------
  get H() { return hx(this.app); }
  _now() { return this.app.eco?.S.time ?? 0; }
  _host() { return !this.app.coop?.guest; }
  _slotsAll() { try { return this.app.zones?.slots?.() || []; } catch (e) { return []; } }
  _wraps() {
    const app = this.app;
    // Kiste versiegeln: verschmutzte/nasse Ware → Reklamationsabzug merken (Inhalt verliert beim Versiegeln die Ware-Ids)
    const C = app.cases, tog = C.toggle.bind(C);
    C.toggle = Cs => {
      const H = hx(app), before = !Cs.sealed && H ? C.itemsIn(Cs) : null;
      const reopened = Cs.sealed && H?.pen?.[Cs.cid];
      const r = tog(Cs);
      if (r?.ok && r.sealed && before) {
        let pen = 0; const marks = [];
        for (const it of before) {
          const w = (H.wet[it.id] || 0) >= LEAK.wet, d = !!H.dirty[it.id]; if (!w && !d) continue;
          const v = valueOf(it.key, it.mods || []); pen += Math.round(v * (w ? PEN.wet : PEN.dirt)); marks.push({ key: it.key, w: w ? 1 : 0, d: d ? 1 : 0 });
          delete H.dirty[it.id]; delete H.wet[it.id];
        }
        if (pen > 0) { H.pen[Cs.cid] = { n: pen, m: marks }; app.ui?.toast(app.t('ev.pen.sealed', { n: pen }), 'bad'); }
      } else if (r?.ok && !r.sealed && reopened) {   // wieder geöffnet: Flecken kommen mit der Ware zurück
        const its = C.itemsIn(Cs), P = H.pen[Cs.cid];
        for (const mk of P.m || []) { const it = its.find(x => x.key === mk.key && !H.dirty[x.id] && !H.wet[x.id]); if (!it) continue; if (mk.d) H.dirty[it.id] = this._now(); if (mk.w) H.wet[it.id] = LEAK.wet; }
        delete H.pen[Cs.cid];
      }
      return r;
    };
    // Automatik steht ohne Strom
    const au = app.automation; if (au?.update) { const u = au.update.bind(au); au.update = dt => { if (hx(app)?.power?.out) return; return u(dt); }; }
    // vorberechnetes Lampenlicht (gi.js) folgt dem Strom
    const gi = app.gi; if (gi?._lampOn) { const l = gi._lampOn.bind(gi); gi._lampOn = f => { const v = l(f); return (f === 'hall' || f === 'hall2') ? v * this.lampK : v; }; }
  }
  // ---------- Modul ----------
  refresh() {
    const app = this.app; if (!app.eco || !app.world) return;
    this.box = placeProp(app, 'fusebox', 'p_fusebox', 'spot_fusebox', FB.spot_fusebox);
    if (this.box && !this.box._led) {   // eigene LED-Materialkopie (grün/rot)
      this.box.parts.led?.traverse(o => { if (o.isMesh) { o.material = o.material.clone(); this.box._led = o.material; } });
    }
    this.emerg = [];
    for (let i = 1; i <= 4; i++) {
      const st = placeProp(app, 'emerg', 'p_emerg', 'spot_emerg_' + i, FB['spot_emerg_' + i]); if (!st) continue;
      if (!st._L) { const L = new THREE.PointLight('#e9f4ff', 0, 9, 1.6); app.world.markWorld(st, 'light_0', { p: L.position, q: _q }); app.scene.add(L); st._L = L; }
      if (!st._lampM) st.obj.traverse(o => { if (o.isMesh && o.material?.name === 'ev_lamp') { o.material = o.material.clone(); st._lampM = o.material; } });
      this.emerg.push(st);
    }
    this._catProps();
    navRebuild(app);
  }
  _catProps() {
    const app = this.app, C = this.H?.cat;
    if (C?.st === 'adopted') {
      if (!C.bed) C.bed = this._catSpot();
      const [x, z] = C.bed;
      this.bed = placeProp(app, 'catbed', 'p_catbed', 'spot_catbed', [x, 0, z, 0]);
      this.bowl = placeProp(app, 'catbowl', 'p_catbowl', 'spot_catbowl', [x + (x < -14 ? .75 : -.75), 0, z + .1, 0]);
    } else { for (const st of [this.bed, this.bowl]) if (st) app.world.unplace(st); this.bed = this.bowl = null; for (const s of ['spot_catbed', 'spot_catbowl']) if (app.world.spots[s]?.ud?.fallback) delete app.world.spots[s]; }
  }
  _catSpot() {
    const W = this.app.world, s = W.spots.spot_catbed; if (s && !s.ud?.fallback) return [s.p.x, s.p.z];
    const nav = this.app.staff?.nav;
    for (const [x, z] of CAT_SPOTS) if (!nav || nav.free(_v.set(x, 0, z), .32)) return [x, z];
    return CAT_SPOTS[0];
  }
  clear() {
    for (const P of this.pigs) this.root.remove(P.obj); this.pigs = [];
    if (this.cat) { this.root.remove(this.cat.obj); this.cat = null; }
    for (const st of [this.bed, this.bowl]) if (st) this.app.world.unplace(st); this.bed = this.bowl = null;
    this.flash = false; this.lampK = 1; this._applyLights(1, true);
  }
  save() { return {}; }
  load() { this._catProps(); }
  // ---------- Ereignisse aus dem Spiel ----------
  _onEvent(name, d) {
    const app = this.app, H = hx(app); if (!H) return;
    if (name === 'paid' && this._host()) {   // Reklamation für verschmutzte/nasse Ware
      let sum = 0; for (const c of d?.contracts || []) { const id = c.id ?? c; const P = H.pen[id]; if (P) { sum += P.n; delete H.pen[id]; } }
      if (sum > 0) { app.eco._charge(sum, 'event:complaint'); setTimeout(() => app.ui?.toast(app.t('ev.pen.paid', { n: sum }), 'bad'), 900); stat(app, 'complaints'); }
    }
    if (name === 'upgrade' && d?.id === 'pnet' && H.pig?.birds?.length) for (const b of H.pig.birds) if (!b.t1) b.t1 = this._now();
    if (name === 'newGame' || name === 'loaded' || name === 'imported') { this.refresh(); }
  }

  // =====================================================================================================  Tauben
  _pigWhen(c) { if (c.eco.has('pnet')) return false; return !!this._entry(false) && (this.app.stations.racks?.length || 0) > 0; }
  _entry(force) {   // offenes Rolltor (Einflug) → Punkt draußen + Punkt im Tor
    const T = this.app.stations.trucks || [], W = this.app.world.spots;
    const open = T.map((x, i) => x && x.open > .4 ? i : -1).filter(i => i >= 0);
    const i = open.length ? open[Math.floor(h01(seedOf(this.app), this._now()) * open.length)] : force ? 1 : -1; if (i < 0) return null;
    const s = W['spot_shutter_' + (i + 1)]; if (!s) return null;
    return { out: [s.p.x + 6, 3.4, s.p.z + 1.5], gate: [s.p.x - .5, Math.min(3.1, s.p.y - .4), s.p.z] };
  }
  _rackTop(st) {
    if (st._top == null) { _bb.setFromObject(st.obj); st._top = _bb.max.y - st.obj.position.y; }
    return st._top;
  }
  _pigStart(c) {
    const app = this.app, H = this.H, racks = app.stations.racks; if (!racks?.length) return false;
    const E = this._entry(true); if (!E) return false;
    const r = c.rand, n = PIG.n[0] + Math.floor(r(11) * (PIG.n[1] - PIG.n[0] + 1)), now = c.now, birds = [];
    for (let k = 0; k < n; k++) {
      const ri = Math.floor(r(20 + k) * racks.length), x = (r(40 + k) - .5) * 2.6;
      birds.push({ r: ri, x: +x.toFixed(2), t0: +(now + k * .7 + r(60 + k) * 1.5).toFixed(2), t1: 0, v: Math.floor(r(80 + k) * 4), e: E.out, g: E.gate, d: 0 });
    }
    H.pig = { t0: now, birds, ex: E.out, eg: E.gate, scared: 0 };
    if (live(app)) { app.ui?.toast(app.t('ev.pig.in', { n }), 'info'); snd(app, 'flap', new THREE.Vector3(...E.gate), 1, 40); first(app, 'ev.pigeons'); }
    app.events('pigeons', { n }); return true;
  }
  _perch(b, out = new THREE.Vector3()) {
    const st = this.app.stations.racks[b.r]; if (!st) return out.set(0, 2.5, 0);
    st.obj.updateMatrixWorld(); return out.set(b.x, this._rackTop(st) + .005, -.05).applyMatrix4(st.obj.matrixWorld);
  }
  // Lage einer Taube als reine Funktion der Zeit: { p, h (Gier), mode, bank }
  _pigAt(b, now, out = {}) {
    const P = this._perch(b, out.p || new THREE.Vector3()); out.p = P;
    const bez = (a, m, c, k, o) => o.set((1 - k) ** 2 * a[0] + 2 * (1 - k) * k * m[0] + k * k * c.x, (1 - k) ** 2 * a[1] + 2 * (1 - k) * k * m[1] + k * k * c.y, (1 - k) ** 2 * a[2] + 2 * (1 - k) * k * m[2] + k * k * c.z);
    const mid = [(b.g[0] + P.x) / 2, Math.max(b.g[1], P.y) + 1.4, (b.g[2] + P.z) / 2];
    if (now < b.t0) { out.mode = 'gone'; return out; }
    const tA = now - b.t0;
    const st = this.app.stations.racks[b.r], face = st ? Math.atan2(_w.set(0, 0, 1).applyQuaternion(st.obj.quaternion).x, _w.z) : 0;
    if (tA < PIG.fly && !(b.t1 && b.t1 < b.t0 + PIG.fly)) {   // Einflug: draußen → Tor → Regal
      const k = tA / PIG.fly, k1 = Math.min(1, k * 2.2), k2 = Math.max(0, (k - .45) / .55);
      const p0 = new THREE.Vector3(...b.g); if (k < .45) out.p = new THREE.Vector3(b.e[0] + (b.g[0] - b.e[0]) * k1, b.e[1] + (b.g[1] - b.e[1]) * k1, b.e[2] + (b.g[2] - b.e[2]) * k1);
      else out.p = bez(b.g, mid, P, k2, new THREE.Vector3());
      const nx = k < .45 ? b.g[0] - b.e[0] : P.x - p0.x, nz = k < .45 ? b.g[2] - b.e[2] : P.z - p0.z;
      out.h = Math.atan2(nx, nz); out.mode = k > .9 ? 'glide' : 'fly'; out.bank = Math.sin(k * 6) * .25; return out;
    }
    if (!b.t1 || now < b.t1) {   // sitzt (pickt ab und zu)
      const c = Math.floor((now - b.t0) / 3.3 + b.v); out.mode = h01(c, b.v, b.x) < .3 ? 'peck' : 'sit'; out.h = face + (h01(Math.floor((now - b.t0) / 4.7), b.x) - .5) * 1.6; out.bank = 0; return out;
    }
    const tL = now - b.t1;   // Abflug: Regal → Tor → draußen
    if (tL > PIG.leave) { out.mode = 'gone'; return out; }
    const k = tL / PIG.leave;
    if (k < .6) out.p = bez([P.x, P.y, P.z], mid, new THREE.Vector3(...b.g), k / .6, new THREE.Vector3());
    else { const k2 = (k - .6) / .4; out.p = new THREE.Vector3(b.g[0] + (b.e[0] - b.g[0]) * k2, b.g[1] + (b.e[1] - b.g[1]) * k2 + k2 * 1.5, b.g[2] + (b.e[2] - b.g[2]) * k2); }
    out.h = Math.atan2(k < .6 ? b.g[0] - P.x : b.e[0] - b.g[0], k < .6 ? b.g[2] - P.z : b.e[2] - b.g[2]); out.mode = k < .1 ? 'startle' : 'fly'; out.bank = -Math.sin(k * 5) * .3;
    return out;
  }
  _pigUpdate(dt) {
    const app = this.app, H = this.H, G = H.pig; if (!G) return true;
    const now = this._now();
    if (!this._host()) return false;
    const pl = app.player.pos;
    for (const b of G.birds) {
      if (b.t1 || now < b.t0 + PIG.fly) continue;
      const P = this._perch(b, _v);
      // unter ihnen durchlaufen (Spieler oder adoptierte Katze ganz nah) → auf
      if (Math.hypot(pl.x - P.x, pl.z - P.z) < PIG.scare && pl.y < P.y) this._scare(b, 'walk');
      else if (now - G.t0 > PIG.life || app.eco.has('pnet')) b.t1 = now;
      // Kot: alle ~17 s je Taube auf die Ware im Fach darunter (sonst auf den Boden)
      const k = Math.floor((now - b.t0 - PIG.fly) / PIG.drop);
      if (k > (b.d || 0)) { b.d = k; this._poop(b, P); }
    }
    if (G.birds.every(b => b.t1 && now > b.t1 + PIG.leave)) return true;
    return false;
  }
  _scare(b, why) {
    const app = this.app, now = this._now(); if (b.t1) return;
    b.t1 = now + h01(b.x, b.v) * .4; stat(app, 'pigScared');
    if (why !== 'cat') { const G = this.H.pig; G.scared = (G.scared || 0) + 1; }
    snd(app, 'flap', this._perch(b, _v), 1, 30);
  }
  _poop(b, P) {
    const app = this.app, H = this.H, st = app.stations.racks[b.r]; if (!st) return;
    const slots = this._slotsAll().filter(s => s.st === st).sort((a, c) => c.p.y - a.p.y);
    for (const s of slots) {
      const its = app.zones.itemsIn(s).filter(it => Math.hypot(it.pose.p.x - P.x, it.pose.p.z - P.z) < .5);
      if (!its.length) continue;
      const it = its.sort((a, c) => c.pose.p.y - a.pose.p.y)[0];
      if (!H.dirty[it.id]) { H.dirty[it.id] = Math.round(this._now()); stat(app, 'dirtied'); note(app, 'ev.log.poop', { name: this._name(it) }); }
      snd(app, 'plink', it.pose.p, .35, 12); return;
    }
    const G = H.pig; (G.floor ||= []).push([+P.x.toFixed(2), +(P.z + .45).toFixed(2)]); if (G.floor.length > 12) G.floor.shift();
  }
  _pigEnd() { const G = this.H?.pig; if (G?.scared >= 3) { stat(this.app, 'pigFlocks'); } if (this.H) this.H.pig = null; }
  _clapAt(ia) {   // E in Richtung einer Taube: Klatschen, alle Tauben in 6 m um den Zielpunkt fliegen auf
    const G = this.H?.pig; if (!G) return false;
    const now = this._now(); let best = null;
    for (const b of G.birds) { if (b.t1 || now < b.t0 + PIG.fly) continue; const P = this._perch(b, new THREE.Vector3()), r = rayDist(ia, P); if (r.t < 16 && r.d < Math.max(.9, r.t * .09) && (!best || r.d < best.d)) best = { b, P, d: r.d }; }
    if (!best) return false;
    this.app.audio?.play('clap'); stat(this.app, 'claps');
    for (const b of G.birds) if (!b.t1 && this._perch(b, _w).distanceTo(best.P) < 6) this._scare(b, 'clap');
    this.app.events('pigeonsScared', { how: 'clap' });
    return true;
  }
  _pigFrame(dt) {
    const G = this.H?.pig, now = this._now(), list = G?.birds || [];
    while (this.pigs.length < list.length) { const P = makePigeon(this.pigs.length); this.root.add(P.obj); this.pigs.push(P); }
    for (let i = 0; i < this.pigs.length; i++) {
      const P = this.pigs[i], b = list[i];
      if (!b) { P.obj.visible = false; continue; }
      const s = this._pigAt(b, now, P.st || (P.st = {}));
      if (s.mode === 'gone') { P.obj.visible = false; continue; }
      P.obj.visible = true; P.obj.position.copy(s.p); P.obj.rotation.set(0, s.h, 0);
      posePigeon(P, s.mode, now + i * 1.7, { seed: i, bank: s.bank || 0 });
      if ((s.mode === 'sit' || s.mode === 'peck') && (P.cooT = (P.cooT ?? h01(i) * 8) - dt) < 0) { P.cooT = 5 + h01(i, Math.floor(now)) * 9; snd(this.app, 'coo', s.p, .8, 22); }
    }
  }

  // =====================================================================================================  Katze
  _catSt() { return this.H?.cat?.st || 'none'; }
  _catAdopted() { return this._catSt() === 'adopted'; }
  _catVisit(c) {
    const app = this.app, H = this.H, racks = app.stations.racks || [];
    const E = this._entry(true); if (!E) return false;
    const start = [E.gate[0] + 2.2, E.gate[2] + 1.2], pts = [[start[0], start[1], 0]];
    const rk = racks.length ? racks[Math.floor(c.rand(3) * racks.length)] : null;
    if (rk) { const p = this._rackFront(rk, (c.rand(4) - .5) * 1.6); pts.push([p.x, p.z, 9]); }
    const rk2 = racks.length > 1 ? racks[(racks.indexOf(rk) + 1) % racks.length] : null;
    if (rk2) { const p = this._rackFront(rk2, (c.rand(5) - .5) * 1.6); pts.push([p.x, p.z, 9]); }
    pts.push([-12.4, 3.2, 14]);   // Pausenraum: schaut, ob es was gibt
    pts.push([start[0], start[1], 0]);
    const track = makeTrack(app, pts);
    const acts = {}; const idxOf = []; track.forEach((p, i) => { if (p[2] > 0) idxOf.push(i); });
    if (idxOf[0] != null) acts[idxOf[0]] = 'swipe'; if (idxOf[1] != null) acts[idxOf[1]] = 'swipe'; if (idxOf[2] != null) acts[idxOf[2]] = 'beg';
    H.cat = { st: 'visit', coat: Math.floor(c.rand(7) * 3), t0: c.now, trust: 0, knock: 0, plan: { track, t0: c.now, spd: CAT.walk, acts, rk: [racks.indexOf(rk), racks.indexOf(rk2)] } };
    if (live(app)) { app.ui?.toast(app.t('ev.cat.in'), 'info'); first(app, 'ev.cat'); snd(app, 'meow', new THREE.Vector3(start[0], .3, start[1]), 1, 40); }
    app.events('catVisit', {}); return true;
  }
  _rackFront(st, x) { st.obj.updateMatrixWorld(); const p = new THREE.Vector3(x, 0, .95).applyMatrix4(st.obj.matrixWorld); p.y = 0; const nav = this.app.staff?.nav; return nav?.nearFree(p, .2, 1) || p; }
  _catVisitDone() {   // Besuch vorbei: weggegangen oder adoptiert
    const C = this.H?.cat; if (!C) return true;
    if (C.st === 'adopted') return true;
    if (C.st !== 'visit') return true;
    const now = this._now(), P = C.plan;
    if (P && trackAt(P.track, now - P.t0, P.spd).done && !C.stay) { this.H.cat = C.trust > 0 ? { st: 'none', trust: C.trust, coat: C.coat } : null; return true; }
    if (C.stay && now > C.stay) { C.stay = 0; this._catLeave(); }
    return false;
  }
  _catLeave() { const C = this.H.cat, now = this._now(), p = this._catPos(); const E = this._entry(true); if (!E) return; C.plan = { track: makeTrack(this.app, [[p.x, p.z, 0], [E.gate[0] + 2.2, E.gate[2] + 1.2, 0]]), t0: now, spd: CAT.walk, acts: {} }; }
  _catPos(out = new THREE.Vector3()) { const C = this.H?.cat, P = C?.plan; if (!P) return out.set(0, 0, 0); const r = trackAt(P.track, this._now() - P.t0, P.spd); return out.set(r.x, 0, r.z); }
  // Wohnkatze: nächste Beschäftigung (deterministisch aus Seed + Zähler)
  _catPlan() {
    const app = this.app, C = this.H.cat, now = this._now(), p = this._catPos(), n = (C.n = (C.n || 0) + 1), r = k => h01(seedOf(app), n, k);
    const bed = C.bed || this._catSpot(), bowl = this.bowl ? [this.bowl.obj.position.x, this.bowl.obj.position.z + .35] : [bed[0] + .6, bed[1] + .4];
    const G = this.H.pig, pig = G?.birds?.find(b => !b.t1 && now > b.t0 + PIG.fly);
    let pts, acts = {}, spd = CAT.walk;
    if (pig) {   // Tauben in der Halle: anschleichen, dann losrennen
      const st = app.stations.racks[pig.r], f = this._rackFront(st, pig.x);
      pts = [[p.x, p.z, 0], [f.x, f.z, 5]]; spd = CAT.run * .7; C.hunt = { r: pig.r };
    } else {
      const k = r(1);
      if (k < .35) pts = [[p.x, p.z, 0], [bed[0], bed[1], 40 + r(2) * 50]];                                  // schlafen im Korb
      else if (k < .5) pts = [[p.x, p.z, 0], [bowl[0], bowl[1], 6]];                                            // fressen
      else if (k < .7) { const w = app.staff?.workers?.[Math.floor(r(3) * (app.staff.workers.length || 1))]; const q = w ? app.staff.nav.nearFree(w.pos.clone().add(new THREE.Vector3(.6, 0, .3)), .2, 1.2) : null; pts = [[p.x, p.z, 0], q ? [q.x, q.z, 10] : [bed[0], bed[1], 20]]; }
      else { const racks = app.stations.racks || []; const st = racks[Math.floor(r(4) * racks.length)]; const f = st ? this._rackFront(st, (r(5) - .5) * 2) : new THREE.Vector3(-10, 0, 2); pts = [[p.x, p.z, 0], [f.x, f.z, 12]]; }
    }
    const track = makeTrack(app, pts), last = track.length - 1;
    const k = r(1), mode = pig ? 'pounce' : k < .35 ? 'sleep' : k < .5 ? 'eat' : k < .7 ? 'beg' : 'sit';
    acts[last] = mode;
    C.plan = { track, t0: now, spd, acts };
  }
  _catUpdate(dt) {
    const app = this.app, C = this.H?.cat; if (!C || !C.plan || !this._host()) return;
    const now = this._now(), P = C.plan, r = trackAt(P.track, now - P.t0, P.spd), act = !r.moving && !r.done ? P.acts?.[r.i] : null;
    // Unfug: im Wischen alle 1,6 s ein kleines Teil aus dem untersten Fach
    if (act === 'swipe' && C.st === 'visit') {
      const k = Math.floor((r.waitT - .5) / CAT.swipe); const key = r.i + ':' + k;
      if (k >= 0 && C.lastSwipe !== key && (C.knock || 0) < CAT.knock * 2) { C.lastSwipe = key; this._knock(new THREE.Vector3(r.x, 0, r.z), r.h); }
    }
    if (C.st === 'adopted') {
      if (act === 'pounce' && C.hunt && r.waitT > 2) {   // Tauben jagen
        for (const b of this.H.pig?.birds || []) if (!b.t1 && b.r === C.hunt.r) { this._scare(b, 'cat'); stat(app, 'catHunts'); }
        // Meldung nur einmal je Taubenbesuch (wenn alle weg sind) und höchstens alle CAT.huntMsg s (Leon 04.12.2026: „kommt zu oft“)
        if (r.waitT > 2.2 && C.hunt) { C.hunt = null; const left = (this.H.pig?.birds || []).some(b => !b.t1);
          if (!left && now - (C.huntSaid ?? -1e9) > CAT.huntMsg) { C.huntSaid = now; if (live(app)) sub(app, app.t('ev.cat.hunt', { name: C.name }), { who: '', dur: 3 }); } }
      }
      if (r.done || (P.acts?.[r.i] && r.waitT > 0 && !r.moving && (r.i === P.track.length - 1) && now - P.t0 > trackDur(P.track, P.spd) - .05)) this._catPlan();
      else if (this.H.pig?.birds?.some(b => !b.t1 && now > b.t0 + PIG.fly) && !C.hunt && act !== 'pounce') this._catPlan();
    }
  }
  _knock(p, h) {
    const app = this.app, C = this.H.cat;
    const slots = this._slotsAll().filter(s => s.p.y < .5 && s.p.distanceTo(_v.set(p.x, s.p.y, p.z)) < 1.6);
    for (const s of slots) {
      const its = app.zones.itemsIn(s).filter(it => it.body && kindOf(it.key).hand <= 1.5).sort((a, b) => a.pose.p.distanceTo(p) - b.pose.p.distanceTo(p));
      const it = its[0]; if (!it) continue;
      const f = new THREE.Vector3(Math.sin(h), 0, Math.cos(h)).negate();   // Katze schaut zum Regal → Ware fliegt zu ihr hin heraus
      it.body.wakeUp(); it.body.setLinvel({ x: f.x * 1.9 + (Math.random() - .5) * .4, y: 1.3, z: f.z * 1.9 + (Math.random() - .5) * .4 }, true); it.body.setAngvel({ x: Math.random() * 4, y: Math.random() * 3, z: Math.random() * 4 }, true);
      C.knock = (C.knock || 0) + 1; stat(app, 'catKnock'); snd(app, 'thud', it.pose.p, .8, 18);
      if (live(app) && C.knock === 1) sub(app, app.t('ev.cat.knock'), { dur: 3.5 });
      app.events('catKnock', { id: it.id }); return true;
    }
    return false;
  }
  _catFrame(dt) {
    const C = this.H?.cat, now = this._now();
    const want = C && C.plan && (C.st === 'visit' || C.st === 'adopted');
    if (!want) { if (this.cat) this.cat.obj.visible = false; return; }
    if (!this.cat || this.cat.coat !== C.coat) { if (this.cat) this.root.remove(this.cat.obj); this.cat = makeCat(C.coat || 0); this.cat.coat = C.coat; this.root.add(this.cat.obj); this.cat.h = 0; }
    const K = this.cat, P = C.plan, r = trackAt(P.track, now - P.t0, P.spd), act = !r.moving ? P.acts?.[r.i] : null;
    K.obj.visible = !(r.done && C.st === 'visit');
    let h = r.h; if (act === 'swipe') { const st = this.app.stations.racks[(P.rk || [])[0]]; if (st) h = Math.atan2(st.obj.position.x - r.x, st.obj.position.z - r.z); }
    if (act === 'beg') { const pl = this.app.player.pos; h = Math.atan2(pl.x - r.x, pl.z - r.z); }
    K.h += wrapA(h - K.h) * Math.min(1, dt * 7);
    K.obj.position.set(r.x, 0, r.z); K.obj.rotation.y = K.h;
    const mode = r.moving ? (P.spd > 1.5 ? 'run' : 'walk') : C.petT && now - C.petT < 4 ? 'sit' : act || (r.done ? 'sit' : 'sit');
    const lookP = this.app.camera.position, lk = wrapA(Math.atan2(lookP.x - r.x, lookP.z - r.z) - K.h);
    poseCat(K, mode, now, { dist: r.dist, seed: 1, look: mode === 'sit' || mode === 'beg' ? clamp(lk, -.9, .9) : 0 });
    // Laute: miauen beim Betteln, schnurren beim Streicheln/Schlafen in der Nähe
    if ((K.mT = (K.mT ?? 3) - dt) < 0) { K.mT = 6 + h01(Math.floor(now)) * 10; if (mode === 'beg' || (C.st === 'visit' && h01(now) < .4)) snd(this.app, 'meow', K.obj.position, .8, 20); }
    if (C.petT && now - C.petT < .1) snd(this.app, 'purr', K.obj.position, 1, 8);
    if (K.heart) K.heart.visible = !!(C.petT && now - C.petT < 2.5);
  }
  _catFeed() {
    const app = this.app, C = this.H.cat, now = this._now(); if (!C) return;
    if (C.st === 'visit') {
      if (!C.trust) {   // füttern: bleibt eine Weile, bettelt
        C.trust = 1; C.stay = now + 70; stat(app, 'catFed'); const p = this._catPos();
        C.plan = { track: [[+p.x.toFixed(2), +p.z.toFixed(2), 0], [+p.x.toFixed(2), +p.z.toFixed(2), 70]], t0: now, spd: CAT.walk, acts: { 1: 'eat' } };
        app.ui?.toast(app.t('ev.cat.fed'), 'good'); snd(app, 'meow', p, 1, 20); app.events('catFed', {});
      } else this._adoptAsk();
    } else if (C.st === 'adopted') {   // streicheln: Personal freut sich
      if (C.petT && now - C.petT < CAT.petCd) { app.ui?.toast(app.t('ev.cat.petCd', { name: C.name }), ''); return; }
      C.petT = now; stat(app, 'catPets'); app.events('catPet', { name: C.name }); snd(app, 'purr', this._catPos(), 1, 10);
      app.ui?.toast(app.t('ev.cat.pet', { name: C.name }), 'good');
    }
  }
  async _adoptAsk() {
    const app = this.app, C = this.H.cat; if (!C || C.st !== 'visit') return;
    const sugg = app.t('ev.cat.names').split(',')[Math.floor(h01(seedOf(app), 9) * 6) % 6].trim();
    const name = app.remoteActor ? sugg : await this._askName(sugg);
    if (!name || this.H.cat?.st !== 'visit') return;
    this.adopt(name);
  }
  adopt(name) {   // auch für Tests/Koop: sofort adoptieren
    const app = this.app, C = this.H.cat || (this.H.cat = { coat: 0 });
    Object.assign(C, { st: 'adopted', name: String(name).slice(0, 18) || 'Kitty', since: this._now(), stay: 0, trust: 2 });
    C.bed = this._catSpot(); this._catProps(); navRebuild(app);
    this._catPlan(); stat(app, 'catAdopted');
    app.ui?.toast(app.t('ev.cat.adopted', { name: C.name }), 'level'); app.audio?.play('achieve'); app.events('catAdopted', { name: C.name });
    app.hallEvents?.stop?.('cat');
  }
  _askName(sugg) {   // kleines Namensfenster (#modal); Spiel pausiert, Maus frei
    const app = this.app, ui = app.ui, m = document.getElementById('modal'); if (!ui || !m) return Promise.resolve(sugg);
    const t = app.t, prev = ui.mode; ui.mode = 'dialog'; app.pause(true);
    let val = sugg;
    m.innerHTML = `<div class="dlg"><div class="dlg-stripe"></div><h3>${t('ev.cat.adoptT')}</h3><p>${t('ev.cat.adoptQ')}</p>
      <input id="ev-catname" type="text" maxlength="18" value="${sugg.replace(/"/g, '')}" style="width:100%;font:600 20px 'Barlow Condensed',sans-serif;padding:6px 10px;margin:6px 0 10px;border-radius:6px;border:1px solid #555;background:#1b1c1f;color:#f2efe6">
      <div class="dlg-btns"><button class="btn ghost" data-m="0">${t('ev.cat.adoptNo')}</button><button class="btn hz" data-m="1">${t('ev.cat.adoptYes')}</button></div></div>`;
    m.hidden = false;
    const inp = m.querySelector('#ev-catname'); inp.oninput = () => { val = inp.value; }; setTimeout(() => { inp.focus(); inp.select(); }, 30);
    inp.onkeydown = e => e.stopPropagation();
    return new Promise(res => {
      ui.modal = ok => { if (ui.mode === 'dialog') ui.mode = prev; res(ok ? (val.trim() || sugg) : null); };
      m.onclick = e => { const b = e.target.closest('[data-m]'); if (b) ui.closeModal(b.dataset.m === '1'); };
      inp.addEventListener('keydown', e => { if (e.code === 'Enter') ui.closeModal(true); else if (e.code === 'Escape') ui.closeModal(false); });
    }).then(v => { ui.play?.(); return v; });
  }

  // =====================================================================================================  Strom
  _powerOut(cause) {
    const app = this.app, H = this.H; if (H.power?.out) return false;
    H.power = { out: true, t0: this._now(), cause, door: H.power?.door || 0, dT: H.power?.dT || 0, lT: this._now() };
    stat(app, 'outages');
    if (live(app)) {
      app.audio?.play('powerdown'); setTimeout(() => app.ui?.toast(app.t('ev.power.out'), 'bad'), 700); setTimeout(() => app.ui?.toast(app.t('ev.power.torch'), 'info'), 2600);
      first(app, 'ev.power');
    }
    note(app, 'ev.log.power', { why: app.t('ev.power.why.' + (cause === 'storm' ? 'storm' : 'overload')) });
    app.events('powerOut', { cause }); return true;
  }
  _powerOn(by) {
    const app = this.app, P = this.H.power; if (!P?.out) return;
    P.out = false; P.tOn = this._now(); P.lT = this._now(); P.dur = P.tOn - P.t0;
    app.audio?.play('breaker'); setTimeout(() => app.audio?.play('powerup'), 250);
    app.ui?.toast(app.t('ev.power.on', { n: Math.round(P.dur) }), 'good'); stat(app, 'fixedPower'); if (P.dur < 30) stat(app, 'fastFix');
    app.events('powerOn', { by, dur: P.dur });
  }
  // Lampen-Faktor als reine Funktion der Zeit: aus → Flackern beim Ausfall (1,2 s), Zünden beim Wiederkommen (1,5 s)
  _lampK(now) {
    const P = this.H?.power; if (!P) return 1;
    if (P.out) { const e = now - P.t0; return e < 1.2 ? (h01(Math.floor(e * 14)) < .5 ? .05 : .9) * (1 - e / 1.2) : 0; }
    const e = now - (P.tOn || -99); if (e < 0) return 0; if (e < 1.6) return h01(Math.floor(e * 11), 3) < e / 1.6 ? 1 : .08; return 1;
  }
  _applyLights(k, force = false) {
    const app = this.app, W = app.world; if (!W) return;
    if (k >= 1 && !force && this._lastK === 1) return;
    this._lastK = k;
    for (const L of W.lights) L.intensity = (L.userData.base || L.intensity) * k * (L.userData.evStorm ?? 1);
    for (const st of app.stations.racks || []) for (const L of st.lights || []) { if (L.userData.base0 == null) L.userData.base0 = L.intensity; L.intensity = L.userData.base0 * k; }
    for (const M of this._warmMats()) { if (M.userData.ev0 == null) M.userData.ev0 = M.emissiveIntensity; M.emissiveIntensity = M.userData.ev0 * k; }
    const out = !!(k < .5 && this.H?.power?.out);   // immer true/false: undefined zählt three.js als sichtbar, lightpool als unsichtbar → 22 statt 18 Lichter → alle Shader neu (Hänger beim Blitz)
    for (const st of this.emerg) { if (st._L) { st._L.intensity = out ? 3.2 : 0; st._L.visible = out; }   /* aus = unsichtbar (regress: keine Lampe mit Stärke 0) */ if (st._lampM) st._lampM.emissiveIntensity = out ? 2.5 : .05; }
    if (this.box?._led) { const blink = out && Math.floor(this._now() * 2) % 2; this.box._led.emissive?.set(out ? (blink ? 0xff2a1a : 0x330000) : 0x22ff55); this.box._led.color.set(out ? 0xff3b2a : 0x38e05a); }
  }
  _warmMats() {
    if (this._wm) return this._wm; const s = new Set();
    this.app.world.hall?.traverse(o => { if (o.isMesh && o.material?.name === 'light_warm') s.add(o.material); });
    return (this._wm = [...s]);
  }
  _powerFrame(dt) {
    const now = this._now(), k = this._lampK(now), H = this.H;
    this.lampK = k;
    const storm = this.app.evWeather?.flick?.(now) ?? 1;   // Gewitter: Lampen zucken (ev_weather.js)
    if (k < 1 || storm < 1 || this._lastK !== 1 || this._stormOn) { this._stormOn = storm < 1; this._applyLights(k * storm, true); if (k >= 1 && storm >= 1) this._lastK = 1; }
    // Sicherungskasten: Tür und Hebel (Lage aus Zustand + Zeit)
    const st = this.box; if (st) {
      const P = H?.power || {}, door = st.parts.door, lev = st.parts.lever;
      if (door) { const dk = sstep(0, .6, now - (P.dT || -9)), op = P.door ? dk : 1 - dk; door.quaternion.copy(door.userData.rest).multiply(_q.setFromAxisAngle(UP, -1.9 * op)); }
      if (lev) { const lk = sstep(0, P.out ? .25 : .55, now - (P.lT || -9)), up = P.out ? 1 - lk : lk; lev.quaternion.copy(lev.userData.rest).multiply(_q.setFromAxisAngle(_v.set(1, 0, 0), -2.6 * up)); }
    }
  }
  _torchFrame() {
    const want = this.flash && this.app.ui?.mode !== 'menu';
    // immer sichtbar (gleiche Lichterzahl → keine Shader-Neuübersetzung beim ersten Einschalten, vgl. lightpool.js); aus = winzig + kurze Reichweite
    this.torch.intensity = want ? 34 : 1e-4; this.torch.distance = want ? 22 : .01;
  }

  // =====================================================================================================  Dachleck
  _leakStart(c) {
    const app = this.app, H = this.H, slots = this._slotsAll(); if (!slots.length) return false;
    const full = slots.filter(s => app.zones.itemsIn(s).length), pool = full.length ? full : slots, s = pool[Math.floor(c.rand(3) * pool.length)];
    const x = s.p.x + (c.rand(4) - .5) * s.area.w * .5, z = s.p.z + (c.rand(5) - .5) * .15;
    const up = app.phys.ray(new THREE.Vector3(x, 3, z), new THREE.Vector3(0, 1, 0), 12), y0 = up ? Math.min(3 + up.toi - .05, 8) : 6.5;
    H.leak = { on: true, t0: c.now, x: +x.toFixed(2), z: +z.toFixed(2), y0: +y0.toFixed(2), slot: s.id, pud: 0, caught: 0, hits: 0, fixAt: 0, tick: c.now };
    this._ensureBucket();
    if (live(app)) { app.ui?.toast(app.t('ev.leak.start'), 'bad'); first(app, 'ev.leak'); }
    note(app, 'ev.log.leak', {}); app.events('roofLeak', {}); return true;
  }
  _ensureBucket() {
    const app = this.app; if ([...app.items.map.values()].some(it => it.key === 't:bucket' && it.state !== 'gone')) return;
    const it = app.items.create('t:bucket'), p = new THREE.Vector3(-12.2, .35, 3.0);
    const nav = app.staff?.nav, q = nav?.nearFree(p, .25, 1.5); if (q) { p.x = q.x; p.z = q.z; }
    app.items.free(it, p, new THREE.Quaternion()); if (live(app)) setTimeout(() => app.ui?.toast(app.t('ev.leak.bucket'), 'info'), 1600);
  }
  // Ziel der Tropfen: sichtbar landen sie auf dem obersten Ding unter der Leckstelle (Regaldach, Ware, Eimer, Boden); das Wasser sickert durch
  // bis ins Fach darunter: Eimer (≤ 0,45 m daneben, unterhalb der Aufschlagstelle) fängt es, sonst wird die nächste Ware im Leck-Fach nass, sonst Pfütze.
  _leakLand() {
    const L = this.H.leak, app = this.app;
    const hit = app.phys.ray(_v.set(L.x, L.y0 - .05, L.z), _w.set(0, -1, 0), L.y0 + 1);
    const y = hit ? L.y0 - .05 - hit.toi : 0, top = hit ? app.items.ofCollider(hit.owner) : null;
    const near = it => Math.hypot(it.pose.p.x - L.x, it.pose.p.z - L.z);
    let bucket = null; for (const it of app.items.map.values()) if (it.key === 't:bucket' && it.state === 'free' && near(it) < .45 && it.pose.p.y < y + .35) { bucket = it; break; }
    if (top?.key === 't:bucket') bucket = top;
    let it = null;
    if (!bucket) {
      const inSlot = L.slot != null ? app.zones.itemsIn(L.slot).filter(x => near(x) < .55).sort((a, b) => near(a) - near(b)) : [];
      it = top && top.key !== 't:bucket' ? top : inSlot[0] || null;
    }
    return { y, it: bucket || it, floor: !bucket && !it };
  }
  _leakUpdate(dt) {
    const app = this.app, L = this.H?.leak; if (!L) return true;
    const now = this._now(), rain = app.weather?.rain ?? 0;
    if (!this._host()) return false;
    if (L.fixAt && now >= L.fixAt && L.on) { L.on = false; this.H.roofOk = now + LEAK.okFor; app.ui?.toast(app.t('ev.leak.fixed'), 'good'); stat(app, 'roofFixed'); app.events('roofFixed', {}); }
    const dripping = L.on && rain > .08;
    if (dripping && now - L.tick >= LEAK.tick) {
      const n = Math.floor((now - L.tick) / LEAK.tick); L.tick += n * LEAK.tick;
      const g = this._leakLand();
      if (g.it?.key === 't:bucket') { L.caught += n; if (L.caught % 4 === 0) snd(app, 'plinkb', _v.set(L.x, g.y, L.z), .6, 14); if (L.caught >= 30 && !L.bucketNoted) { L.bucketNoted = 1; stat(app, 'bucketSaves'); app.events('bucketCatch', {}); } }
      else if (g.it) { const w = (this.H.wet[g.it.id] || 0) + n * LEAK.tick; this.H.wet[g.it.id] = +w.toFixed(1); L.hits += n; if (w >= LEAK.wet && w - n * LEAK.tick < LEAK.wet) { app.ui?.toast(app.t('ev.leak.ruined', { name: this._name(g.it) }), 'bad'); stat(app, 'wetRuined'); note(app, 'ev.log.wet', { name: this._name(g.it) }); } if (h01(now) < .3) snd(app, 'plink', g.it.pose.p, .5, 12); }
      else { L.pud = Math.min(1, L.pud + n * LEAK.pud); if (h01(now, 2) < .25) snd(app, 'plink', _v.set(L.x, g.y, L.z), .5, 12); }
      L.landY = +g.y.toFixed(2);
    } else if (!dripping) L.pud = Math.max(0, L.pud - dt * LEAK.dry);
    if (!dripping) L.tick = now;
    // vorbei: Dach dicht (oder kein Regen mehr) und Pfütze trocken
    return (!L.on || rain < .02) && L.pud <= 0 && now - L.t0 > 20;
  }
  _leakEnd() { if (this.H) this.H.leak = null; }
  callRoofer() {   // Laptop: Dachdecker bestellen
    const app = this.app, L = this.H?.leak; if (!L || !L.on || L.fixAt) return { ok: false, err: 'none' };
    if (!app.eco.spend(LEAK.fixCost, 'event:roofer')) return { ok: false, err: 'money' };
    const now = this._now(); L.fixAt = now + LEAK.fixT + 12;
    const gate = app.world.spots.spot_shutter_2?.p || new THREE.Vector3(15, 0, 0), stand = app.staff?.nav?.nearFree(_v.set(L.x, 0, L.z + .9), .25, 1.5) || new THREE.Vector3(L.x, 0, L.z + 1);
    const track = makeTrack(app, [[gate.x - 1.2, gate.z + 1, 0], [stand.x, stand.z, LEAK.fixT], [gate.x - 1.2, gate.z + 1, 0]]);
    const i = track.findIndex(p => p[2] === LEAK.fixT);
    app.evVisit?.add({ id: 'roofer', kit: 'roofer', track, t0: now, spd: 1.4, acts: { [i]: 'hammer' }, look: { [i]: [L.x, L.z] }, say: app.t('ev.leak.roofer.say') });
    note(app, 'ev.log.roofer', {}); return { ok: true, cost: LEAK.fixCost };
  }
  _leakFrame(dt) {
    const L = this.H?.leak, now = this._now(), rain = this.app.weather?.rain ?? 0;
    const on = !!L && L.on && rain > .08;
    const y1 = L?.landY ?? 0;
    this.dropM.count = on ? 6 : 0; this.ring.visible = on;
    if (on) {
      const H = L.y0 - y1, T = Math.sqrt(2 * H / 9.8) || .5;
      for (let i = 0; i < 6; i++) {
        const ph = ((now + i * .37) % (T * 1.6)) / T;
        const y = ph <= 1 ? L.y0 - 4.9 * (ph * T) ** 2 : -9;
        _m.compose(_v.set(L.x, y, L.z), _q.identity(), _w.set(.012, .03 + .02 * Math.min(1, ph), .012)); this.dropM.setMatrixAt(i, _m);
      }
      this.dropM.instanceMatrix.needsUpdate = true;
      const rk = ((now * 1.6) % 1); this.ring.position.set(L.x, y1 + .004, L.z); this.ring.scale.setScalar(.02 + rk * .1); this.ring.material.opacity = .5 * (1 - rk);
    }
    const pud = L?.pud || 0; this.puddle.visible = pud > .01;
    if (this.puddle.visible) { this.puddle.position.set(L.x, .006, L.z + .55); this.puddle.scale.set(.25 + pud * .75, .2 + pud * .55, 1); }
  }

  // =====================================================================================================  Flecken auf Ware
  _marksFrame() {
    const H = this.H, app = this.app, cam = app.camera.position; if (!H) return;
    let nd = 0, nw = 0;
    const put = (M, i, it, s) => {
      const K = it.K; _m.compose(it.pose.p, it.pose.q, _w.set(1, 1, 1)); _bb.copy(K.bbox).applyMatrix4(_m);
      const c = _bb.getCenter(_v); _m.compose(_w.set(c.x + Math.sin(it.id) * .03, _bb.max.y + .003, c.z + Math.cos(it.id) * .03), _q.setFromAxisAngle(UP, it.id), _v.set(s, 1, s * .8)); M.setMatrixAt(i, _m);
    };
    let cnt = 0;
    for (const id in H.dirty) {
      const it = app.items.map.get(+id); if (!it) { if (this._host()) delete H.dirty[id]; continue; } cnt++;
      if (it.state !== 'free' && it.state !== 'display' || nd >= 160 || it.pose.p.distanceTo(cam) > 22) continue;
      put(this.dirtM, nd++, it, .035 + (it.id % 3) * .008);
    }
    for (const id in H.wet) {
      const it = app.items.map.get(+id); if (!it) { if (this._host()) delete H.wet[id]; continue; }
      if (H.wet[id] < 3 || it.state !== 'free' || nw >= 120 || it.pose.p.distanceTo(cam) > 22) continue;
      put(this.wetM, nw++, it, .05 + Math.min(1, H.wet[id] / LEAK.wet) * .07);
    }
    this.dirtCnt = cnt;
    this.dirtM.count = nd; this.wetM.count = nw; this.dirtM.instanceMatrix.needsUpdate = nd > 0; this.wetM.instanceMatrix.needsUpdate = nw > 0;
  }
  _name(it) { try { return this.app.zones?.kindName?.(it.key) || it.key; } catch (e) { return it.key; } }

  // =====================================================================================================  Bedienung
  _catTarget(ia) {
    const C = this.H?.cat; if (!this.cat || !C || !this.cat.obj.visible) return null;
    return pickSoft(ia, [{ p: _v.copy(this.cat.obj.position).setY(.3), r: .38, kind: 'cat' }], 3.4);
  }
  _key(code, ia) {
    if (code !== 'KeyN' || this.app.remoteActor) return false;   // N = Taschenlampe (H = Waffe ziehen, F = Mod abnehmen/ablehnen/Geldlager, L = Etikett)
    this.flash = !this.flash; this.app.audio?.play('click', { vol: .5 }); this.app.events('torch', { on: this.flash });
    return true;
  }
  _use(ia) {
    const app = this.app, H = this.H; if (!H) return false;
    const st = ia.tStation?.();
    if (st?.type === 'fusebox') {
      const P = H.power || (H.power = { out: false });
      const now = this._now();
      if (!P.door) { P.door = 1; P.dT = now; app.audio?.play('lid', { vol: .6 }); return true; }
      if (P.out) { P.lT = now; this._powerOn(app.remoteActor ? 'guest' : 'player'); return true; }
      P.door = 0; P.dT = now; app.audio?.play('lid', { vol: .6 }); return true;
    }
    if (this._catTarget(ia)) { this._catFeed(); return true; }
    const it = ia.tItem?.();
    if (it && H.dirty[it.id] && !ia.handCount?.()) { delete H.dirty[it.id]; app.audio?.play('wipe'); stat(app, 'wiped'); app.events('wiped', { id: it.id }); return true; }
    if (!it && this._clapAt(ia)) return true;
    return false;
  }
  _prompt(ia, P) {
    const app = this.app, t = app.t, H = this.H; if (!H) return false;
    const st = ia.tStation?.();
    if (st?.type === 'fusebox') {
      const p = H.power || {};
      P.title = t('ev.fuse.title'); P.sub = p.out ? t('ev.fuse.out') : t('ev.fuse.ok');
      P.keys.push(['E', !p.door ? t('ev.fuse.open') : p.out ? t('ev.fuse.reset') : t('ev.fuse.close')]); return true;
    }
    const ct = this._catTarget(ia);
    if (ct) {
      const C = H.cat; P.title = C.st === 'adopted' ? C.name : t('ev.cat.stray');
      P.sub = C.st === 'adopted' ? t('ev.cat.sub', { n: Math.round((this._now() - (C.since || 0)) / 1200) + 1 }) : C.trust ? t('ev.cat.trust') : t('ev.cat.wild');
      P.keys.push(['E', C.st === 'adopted' ? t('ev.cat.k.pet') : C.trust ? t('ev.cat.k.adopt') : t('ev.cat.k.feed')]); return true;
    }
    const it = ia.tItem?.();
    if (it && (H.dirty[it.id] || (H.wet[it.id] || 0) >= LEAK.wet)) {   // Hinweis an verschmutzter/nasser Ware (eigener Titel + Grundtasten danach)
      this._extraSub = (H.wet[it.id] || 0) >= LEAK.wet ? t('ev.item.wet') : t('ev.item.dirty');
      if (H.dirty[it.id] && !ia.handCount?.()) this._extraKey = ['E', t('ev.item.wipe')]; else this._extraKey = null;
      return false;
    }
    this._extraSub = null; this._extraKey = null;
    return false;
  }
  // ---------- pro Bild ----------
  update(dt) { if (!this.app.eco) return; this._catUpdate(dt); }
  frame(dt) {
    const app = this.app; if (!app.eco || !app.world) return;
    navRebuild(app);
    this._powerFrame(dt); this._torchFrame(); this._pigFrame(dt); this._catFrame(dt); this._leakFrame(dt); this._marksFrame();
    // Zusatzzeile an verschmutzter Ware (Grund-Hinweis bleibt; ui liest P nach den Haken)
    const ui = app.ui; if (ui && this._extraSub && ui.evExtra !== this._extraSub) ui.evExtra = this._extraSub;
  }
  // Tests / Konsole
  info() {
    const H = this.H || {};
    return { pig: H.pig ? H.pig.birds.map(b => ({ r: b.r, t1: b.t1, d: b.d })) : null, dirty: Object.keys(H.dirty || {}).length, wet: Object.keys(H.wet || {}).length, cat: H.cat ? { st: H.cat.st, name: H.cat.name, knock: H.cat.knock, trust: H.cat.trust } : null,
      power: H.power || null, leak: H.leak ? { on: H.leak.on, pud: H.leak.pud, caught: H.leak.caught, hits: H.leak.hits } : null, lampK: this.lampK, torch: this.torch.intensity, pen: H.pen };
  }
}
