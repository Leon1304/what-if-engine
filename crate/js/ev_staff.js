// Personal-Eigenheiten (Hallen-Ereignisse): Laune, Nickerchen auf den Paletten, Geburtstagskuchen, „Ups“ (Ware fallen lassen), Sprüche.
// Zustand in eco.S.hx.mood {role_slot: 0..100} · hx.nap {k, t0} · hx.cake {t0, name, st} (Spielstand, Koop: Host).
//   Laune: Start 60, zieht langsam zu 60 zurück; Arbeitstempo × (0,9 + Laune/100 × 0,2) → 0,9–1,1. Hoch: Kuchen +25, Katze streicheln +8,
//     Prüfung bestanden +10, Radio an +2/min. Runter: geweckt −3, Stromausfall −5, Ups −2, Radio leiser gedreht −4.
//   Nickerchen (nap): eine Figur legt sich auf den Palettenstapel (Zs, Schnarchen); E weckt, sonst nach 75 s von selbst.
//   Kuchen (cake): Kuchen auf dem Pausentisch, alle machen 25 s Pause und jubeln, danach Laune +25.
//   Ups (oops): eine Figur lässt ihre Ware fallen (Lagerist sammelt sie wieder ein) und sagt etwas Passendes.
//   Sprüche: ab und zu eine Sprechblase (je nach Laune), rein zur Unterhaltung.
import * as THREE from 'three';
import { hx, h01, seedOf, stat, note, first, live, snd, placeProp, textSprite, clamp, wrapA, UP } from './ev_common.js';

const MOOD = { base: 60, drift: 1 / 30, cake: 25, pet: 8, woke: -3, out: -5, oops: -2, insp: 10, radio: 2 / 60, radioOff: -4 };
const NAP = { max: 75, z: 3 };
const CAKE = { dur: 25 };
const QUIPS = { lo: 6, mid: 8, hi: 6 };   // Anzahl Sprüche je Laune (i18n ev.quip.<lo|mid|hi>.<n>)
const _v = new THREE.Vector3(), _w = new THREE.Vector3();

export class EvStaff {
  constructor() { this.name = 'evstaff'; this.z = []; }
  init(app) {
    this.app = app; this.root = new THREE.Group(); this.root.name = 'evstaff'; app.scene.add(this.root);
    const S = app.staff; S.poses ||= {};
    // Nickerchen: sitzt auf der Palettenkante, zurückgelehnt, Arme verschränkt, Kopf zur Seite, Atmen
    S.poses.nap = (T, t, w, a) => {
      const seat = a?.h ?? .45, br = Math.sin(t * 1.3) * .04;
      T.leg_l[0] = T.leg_r[0] = -1.45; T.shin_l[0] = T.shin_r[0] = seat > .6 ? 1.35 : 1.2; T.hy = -(.95 - seat - .12); T.leg_l[2] = .12; T.leg_r[2] = -.1;
      T.torso[0] = -.32 + br; T.head[0] = .42; T.head[2] = .38 + Math.sin(t * .21) * .05; T.head[1] = .15;
      T.arm_l[0] = -.55; T.arm_l[2] = -.55; T.forearm_l[0] = -1.6; T.forearm_l[1] = -.6;
      T.arm_r[0] = -.5; T.arm_r[2] = .55; T.forearm_r[0] = -1.55; T.forearm_r[1] = .6;
    };
    // Jubeln (Kuchen): Arme hoch, wippen
    S.poses.cheer = (T, t, w) => { const s = Math.sin(t * 6 + w.id); T.arm_l[0] = T.arm_r[0] = -2.6 - .2 * s; T.arm_l[2] = .3; T.arm_r[2] = -.3; T.forearm_l[0] = T.forearm_r[0] = -.3; T.head[0] = -.25; T.hy = -.03 + .03 * s; };
    // Ups: Hände vors Gesicht
    S.poses.oops = (T, t) => { T.arm_l[0] = T.arm_r[0] = -1.4; T.arm_l[2] = -.35; T.arm_r[2] = .35; T.forearm_l[0] = T.forearm_r[0] = -1.7; T.head[0] = .35 + Math.sin(t * 3) * .05; T.torso[0] = .15; };
    const R = app.hallEvents;
    R?.register({ id: 'nap', weight: 7, cooldown: 700, when: c => this._napCand(c).length > 0, start: c => this._napStart(c), update: () => this._napTick(), end: () => this._napEnd() });
    R?.register({ id: 'cake', weight: 3, cooldown: 2400, when: c => (app.staff.workers.length >= 2) && !this.H.cake, start: c => this._cakeStart(c), update: () => this._cakeTick(), end: () => this._cakeEnd() });
    R?.register({ id: 'oops', weight: 8, cooldown: 420, when: () => this._oopsCand().length > 0, start: c => this._oops(c), update: () => true, end: () => {} });
    app.hooks.push({ use: ia => this._use(ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.on((n, d) => {
      if (n === 'catPet') this.moodAll(MOOD.pet);
      else if (n === 'powerOut') this.moodAll(MOOD.out);
      else if (n === 'inspection' && d?.ok) this.moodAll(MOOD.insp);
      else if (n === 'radioDown') this.moodAll(MOOD.radioOff);
    });
    app.evStaff = this;
  }
  get H() { return hx(this.app); }
  _now() { return this.app.eco?.S.time ?? 0; }
  _host() { return !this.app.coop?.guest; }
  key(w) { return w.role + '_' + w.slot; }
  byKey(k) { return this.app.staff.workers.find(w => this.key(w) === k) || null; }
  // ---------- Laune ----------
  mood(w) { const M = this.H?.mood; return M?.[this.key(w)] ?? MOOD.base; }
  moodAll(d) { const H = this.H; if (!H || !this._host()) return; for (const w of this.app.staff.workers) H.mood[this.key(w)] = clamp(this.mood(w) + d, 0, 100); }
  speedF(w) { return .9 + this.mood(w) / 100 * .2; }
  // ---------- Nickerchen ----------
  _napCand() { return this.app.staff.workers.filter(w => w.role !== 'chemist' && !w.case && !w.carry.length && w.jobKind !== 'strike' && w.jobKind !== 'nap' && w.jobKind !== 'party'); }
  // Schlafplatz: oberste freie Palette eines Stapels (vehicles.pallets, nur mit Hubwagen-Ausbau vorhanden; keine Lieferpaletten, nichts auf dem Lkw
  // oder an der Gabel). Ohne Paletten: Boden im Pausenraum neben dem Tisch (ev.nap.floor). Zielpunkt muss per Laufweg erreichbar sein.
  _pallet() {
    const V = this.app.vehicles; let best = null;
    for (const P of V?.pallets || []) if (P.body && !P.del && P.truck == null && !V._coupled?.(P) && (!best || P.obj.position.y > best.obj.position.y)) best = P;
    return best;
  }
  _palletSpot() {
    const nav = this.app.staff.nav, P = this._pallet(), dirs = [[0, -1], [-1, 0], [1, 0], [0, 1]].map(([x, z]) => new THREE.Vector3(x, 0, z));
    const c0 = nav.nearFree(new THREE.Vector3(0, 0, 0), .3, 3), reach = q => !c0 || !!nav.path(c0, q);   // erreichbar von der Hallenmitte (nicht hinter Bauzaun)
    if (P) {
      const p = new THREE.Vector3(P.obj.position.x, 0, P.obj.position.z), top = clamp(P.obj.position.y + .076, 0, 1.1);
      for (const d of dirs) { const q = nav.approach(p, d, .55, 1.3); if (q && reach(q)) return { p, stand: q, seat: top > .25 ? top : .16, look: d.clone().negate(), pal: true }; }
    }
    return this._floorSpot();
  }
  _floorSpot() {
    const nav = this.app.staff.nav, f = this.app.world.spots.spot_radio_break?.p || new THREE.Vector3(-14.15, 0, 1.95), p = new THREE.Vector3(f.x + 1.3, 0, f.z + 1.2);
    const stand = nav.nearFree(p, .3, 2) || p;
    return { p: stand.clone().add(new THREE.Vector3(.4, 0, 0)), stand, seat: .02, look: new THREE.Vector3(1, 0, 0), pal: false };
  }
  *_napJob(w) {
    const S = this.app.staff; let sp = this._palletSpot();
    w.task = 'idle'; w.taskArg = '';
    // steht die Figur noch am Pausentisch (Startpunkt im Möbel-Raster), erst ein paar Schritte ins Freie, sonst findet _go keinen Weg
    if (!S.nav.path(w.pos, sp.stand)) {
      let q = null;
      for (const d of [.4, .7, 1, 1.4, 1.9, 2.5, 3.2]) { for (let a = 0; a < 12 && !q; a++) { const c = w.pos.clone().add(new THREE.Vector3(Math.cos(a * Math.PI / 6) * d, 0, Math.sin(a * Math.PI / 6) * d)); if (S.nav.free(c, .22) && S.nav.clearExact(w.pos, c, .2) && S.nav.path(c, sp.stand)) q = c; } if (q) break; }   // gerade freie Linie, kein Gang durch Möbel
      if (q) { const p0 = w.pos.clone(); w.heading = Math.atan2(q.x - p0.x, q.z - p0.z); for (let k = 0, T = Math.max(.6, p0.distanceTo(q) / 1.1); k < 1;) { yield; k = Math.min(1, k + w.dt / T); w.pos.lerpVectors(p0, q, k); } }
    }
    if (!(yield* S._go(w, sp.stand)) && sp.pal) { sp = this._floorSpot(); yield* S._go(w, sp.stand); }   // kein Weg: Pausenraum-Boden, sonst an Ort und Stelle
    yield* S._face(w, sp.stand.clone().add(sp.look));
    w.act = { kind: 'nap', t: 0, dur: 1e9, h: sp.seat }; w.napOff = sp.look.clone().multiplyScalar(-.28);
    for (;;) { yield; w.act.t += w.dt; }
  }
  _napStart(c) {
    const L = this._napCand(); if (!L.length) return false;
    const w = L[Math.floor(c.rand(3) * L.length)];
    this.H.nap = { k: this.key(w), t0: c.now };
    this.app.staff._setJob(w, 'nap', this._napJob(w));
    stat(this.app, 'naps'); if (live(this.app)) this.app.ui?.toast(this.app.t(this._pallet() ? 'ev.nap.toast' : 'ev.nap.floor', { name: w.name }), 'info');
    this.app.events('nap', { name: w.name }); return true;
  }
  _napW() { const N = this.H?.nap; return N ? this.byKey(N.k) : null; }
  _napTick() {
    const N = this.H?.nap; if (!N) return true; const w = this._napW(); if (!w) return true;
    if (w.jobKind !== 'nap') { if (this._host()) this.app.staff._setJob(w, 'nap', this._napJob(w)); return false; }   // nach dem Laden wieder hinlegen
    if (this._host() && this._now() - N.t0 > NAP.max) { this._wake(w, false); return true; }
    return false;
  }
  _wake(w, byPlayer) {
    const app = this.app; w.napOff = null; app.staff._setJob(w, null, null); w.planT = 0;
    if (byPlayer) { const H = this.H; H.mood[this.key(w)] = clamp(this.mood(w) + MOOD.woke, 0, 100); stat(app, 'wokeUp'); this._say(w, app.t('ev.nap.woke.' + Math.floor(h01(this._now()) * 4)), 3.5); app.events('napWoken', { name: w.name }); }
    if (this.H) this.H.nap = null;
  }
  _napEnd() { const w = this._napW(); if (w && w.jobKind === 'nap') this._wake(w, false); if (this.H) this.H.nap = null; }
  // ---------- Kuchen ----------
  *_partyJob(w, i) {
    const S = this.app.staff, sp = S._breakSpot(w), c = this.cake?.obj.position || new THREE.Vector3(-13.9, 0, 2.4);
    w.task = 'idle'; w.taskArg = '';
    const ang = i * 1.3 + 2.2, p = S.nav.nearFree(new THREE.Vector3(c.x + Math.cos(ang) * 1.4, 0, c.z + Math.sin(ang) * 1.4), .3, 1.5) || (sp.stand || sp.p);
    yield* S._go(w, p); yield* S._face(w, new THREE.Vector3(c.x, 0, c.z));
    w.act = { kind: 'cheer', t: i * .3, dur: 1e9 };
    for (;;) { yield; w.act.t += w.dt; }
  }
  _cakeStart(c) {
    const app = this.app, ws = app.staff.workers.filter(w => w.role !== 'chemist'); if (ws.length < 1) return false;
    const w = ws[Math.floor(c.rand(4) * ws.length)];
    this.H.cake = { t0: c.now, name: w.name, k: this.key(w) };
    this._cakeProp();
    ws.forEach((x, i) => { if (!x.case && !x.carry.length) app.staff._setJob(x, 'party', this._partyJob(x, i)); });
    stat(app, 'cakes'); note(app, 'ev.log.cake', { name: w.name });
    if (live(app)) { app.ui?.toast(app.t('ev.cake.toast', { name: w.name }), 'good'); snd(app, 'bday', this.cake?.obj.position || _v.set(-13.9, 1, 2.4), 1, 30); }
    app.events('cake', { name: w.name }); return true;
  }
  _cakeProp() { if (!this.H?.cake) return; this.cake = placeProp(this.app, 'cake', 'p_cake', 'spot_cake', [-13.9, .76, 3.62, 0]); }
  _cakeTick() {
    const C = this.H?.cake; if (!C) return true;
    const app = this.app, now = this._now();
    if (!this._host()) return false;
    for (const [i, w] of app.staff.workers.entries()) if (w.role !== 'chemist' && w.jobKind !== 'party' && !w.case && !w.carry.length && w.jobKind !== 'strike') app.staff._setJob(w, 'party', this._partyJob(w, i));
    if (now - C.t0 > CAKE.dur) {
      for (const w of app.staff.workers) if (w.jobKind === 'party') { app.staff._setJob(w, null, null); w.planT = 0; }
      this.moodAll(MOOD.cake); app.audio?.play('cheer'); app.ui?.toast(app.t('ev.cake.done'), 'good');
      return true;
    }
    return false;
  }
  _cakeEnd() { if (this.H) this.H.cake = null; if (this.cake) { this.app.world.unplace(this.cake); delete this.app.world.spots.spot_cake; this.cake = null; } }
  // ---------- Ups ----------
  _oopsCand() { return this.app.staff.workers.filter(w => w.carry.length > 0 && !w.case && w.role !== 'chemist'); }
  _oops(c) {
    const app = this.app, L = this._oopsCand(); if (!L.length) return false;
    const w = L[Math.floor(c.rand(5) * L.length)], n = w.carry.length;
    app.staff._dropAll(w); app.staff._setJob(w, null, null); w.planT = .8;
    w.act = { kind: 'oops', t: 0, dur: 1.2 }; this.oopsUntil = { w, t: this._now() + 1.4 };
    this.H.mood[this.key(w)] = clamp(this.mood(w) + MOOD.oops, 0, 100);
    snd(app, 'thud', w.pos, 1, 20); this._say(w, app.t('ev.oops.' + Math.floor(c.rand(6) * 6)), 3.5);
    stat(app, 'oops'); app.events('oops', { name: w.name, n }); return true;
  }
  // ---------- Sprechblasen ----------
  _say(w, txt, dur = 3.5) { this.app.staff._setBubble(w, txt); w.evBubbleT = this._now() + dur; w.evBubble = txt; }
  _quips() {
    const app = this.app, now = this._now(), slot = Math.floor(now / 37); if (slot === this.qSlot) return; this.qSlot = slot;
    const ws = app.staff.workers; if (!ws.length || h01(seedOf(app), slot) > .45) return;
    const w = ws[Math.floor(h01(slot, 2) * ws.length)]; if (w.bubbleTxt || w.jobKind === 'strike' || w.jobKind === 'nap') return;
    const m = this.mood(w), lv = m < 40 ? 'lo' : m > 75 ? 'hi' : 'mid', n = Math.floor(h01(slot, 3) * QUIPS[lv]);
    const fresh = h01(slot, 4) < .3 && this._newsQuip(); this._say(w, fresh || app.t(`ev.quip.${lv}.${n}`), 4);
  }
  _newsQuip() {   // passend zu dem, was gerade los ist
    const H = this.H, t = this.app.t;
    if (H.cat?.st === 'adopted' && h01(this._now()) < .5) return t('ev.quip.cat', { name: H.cat.name });
    if (H.pig) return t('ev.quip.pigeons'); if (H.power?.out) return t('ev.quip.dark'); if (H.wrong?.st === 'here') return t('ev.quip.chicken');
    if (this.app.evWeather?.snowK?.() > .3) return t('ev.quip.snow');
    return null;
  }
  // ---------- Bedienung ----------
  _hitW(ia) { if (!ia.origin || !ia.dir) return null; const h = this.app.staff._hit(ia.origin, ia.dir); return h && !(ia.target && ia.target.toi < h.dist) ? h.w : null; }
  _use(ia) { const w = this._hitW(ia); if (w?.jobKind === 'nap') { this._wake(w, true); this.app.hallEvents?.stop?.('nap'); return true; } return false; }
  _prompt(ia, P) {
    const w = this._hitW(ia); if (!w) return false; const t = this.app.t;
    if (w.jobKind === 'nap') { P.title = w.name; P.sub = t('ev.nap.sub'); P.keys.push(['E', t('ev.nap.wake')]); return true; }
    if (w.jobKind === 'party') { P.title = w.name; P.sub = t('ev.cake.sub', { name: this.H.cake?.name || '' }); return true; }
    return false;   // sonst zeigt staff._prompt Name/Aufgabe (Laune hängt ui über evStaff.moodTxt an)
  }
  moodTxt(w) { const m = this.mood(w); return this.app.t(m < 40 ? 'ev.mood.lo' : m > 75 ? 'ev.mood.hi' : 'ev.mood.mid'); }
  // ---------- pro Schritt ----------
  update(dt) {
    const app = this.app, H = this.H; if (!H || !app.staff) return;
    const now = this._now();
    for (const w of app.staff.workers) {
      if (w.baseSpeed == null) w.baseSpeed = w.speed;
      w.speed = w.baseSpeed * this.speedF(w);
      if (this._host()) { const k = this.key(w), m = this.mood(w); const g = MOOD.base - m; let d = Math.sign(g) * Math.min(Math.abs(g), MOOD.drift * dt); if (app.evRadio?.onNear?.(w.pos)) d += MOOD.radio * dt; if (Math.abs(d) > 1e-6) H.mood[k] = clamp(m + d, 0, 100); }
      if (w.evBubble && now > w.evBubbleT) { if (w.bubbleTxt === w.evBubble) app.staff._setBubble(w, ''); w.evBubble = null; }
      if (w.napOff && w.jobKind === 'nap' && w.act?.kind === 'nap' && !app.coop?.guest) w.obj.position.copy(w.pos).add(w.napOff);
      else if (w.jobKind !== 'nap') w.napOff = null;   // napOff: Figur sitzt auf der Kante (w.pos bleibt auf dem freien Laufweg)
      if (this.oopsUntil?.w === w && now > this.oopsUntil.t) { this.oopsUntil = null; if (w.act?.kind === 'oops') w.act = null; }
    }
    if (this._host() && live(app)) this._quips();
  }
  frame(dt) {
    const app = this.app; if (!app.staff || !app.eco) return;
    // Zs über Schlafenden
    const w = this._napW(), on = !!(w && w.jobKind === 'nap' && w.act?.kind === 'nap');
    while (this.z.length < NAP.z) { const s = textSprite('Z', { col: '#dfe8ff', w: 128, h: 128, font: '900 110px "Barlow Condensed","Arial Narrow",sans-serif' }); s.scale.set(.18, .18, 1); this.root.add(s); this.z.push(s); }
    const now = this._now();
    for (let i = 0; i < this.z.length; i++) {
      const s = this.z[i]; s.visible = on; if (!on) continue;
      const ph = ((now * .45 + i / NAP.z) % 1), h = w.obj.position;
      s.position.set(h.x + Math.sin(ph * 6 + i) * .12 + .15, 1.3 + w.act.h * .6 + ph * .75, h.z + .1); s.scale.setScalar(.1 + ph * .16); s.material.opacity = Math.sin(ph * Math.PI);
    }
    if (on) { const k = Math.floor(now / 3.1); if (k !== this.snK) { this.snK = k; snd(app, 'snore', w.pos, .9, 16); } }
    // Kuchen-Kerzen: kleine Flammen flackern (Marken m_flame_*)
    if (this.cake && this.H?.cake) {
      if (!this.flames) { this.flames = []; for (let i = 0; i < 6; i++) { const m = new THREE.Mesh(new THREE.ConeGeometry(.007, .025, 6), new THREE.MeshBasicMaterial({ color: 0xffc04a })); m.position.y = .012; this.flames.push(m); } }
      this.flames.forEach((m, i) => { const mk = this.cake.marks?.['m_flame_' + i]; if (!mk) { m.visible = false; return; } if (!m.parent) this.root.add(m); const P = app.world.markWorld(this.cake, 'm_flame_' + i).p; m.position.copy(P).add(_v.set(0, .012, 0)); m.scale.set(1, .8 + .4 * Math.sin(now * 23 + i * 2), 1); m.visible = true; });
    } else if (this.flames) for (const m of this.flames) m.visible = false;
  }
  load() { if (this.H?.cake) this._cakeProp(); }
  refresh() { if (this.H?.cake) this._cakeProp(); }
  clear() { for (const s of this.z) s.visible = false; if (this.cake) { this.app.world.unplace(this.cake); this.cake = null; } }
  info() { const H = this.H || {}; return { mood: { ...(H.mood || {}) }, nap: H.nap || null, cake: H.cake || null, speeds: this.app.staff.workers.map(w => +(w.speed / (w.baseSpeed || w.speed)).toFixed(3)) }; }
}
