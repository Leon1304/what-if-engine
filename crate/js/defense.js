// Verteidigung (Leon 02.12.2026): echte Waffen aus dem Lager, Magazine & Nachladen mit echter Munition, Gürtel (Holster + 4 Taschen),
// kugelsichere Westen, Lebenspunkte, Bewusstlos statt Game Over. Einbrecher/Leichen/Container: burglars.js · Blut/Putzen: blood.js.
//
// Steuerung (eigene Haken in app.hooks direkt nach coop, interact.js bleibt unverändert):
//   H  Waffe ziehen / wegstecken: Holster leer → Waffe aus der Hand in den Anschlag (der Rest des Stapels wird abgestellt);
//      im Anschlag → ins Holster (Gürtel); Holster belegt → ziehen (Hände werden frei gemacht). Während eines Einbruchs reicht LMB mit Waffe in der Hand.
//   LMB im Anschlag = schießen (Strahl, Streuung je Klasse × Visier × Zielen), RMB = zielen (Sichtfeld je Visier), R = nachladen
//      (volles Magazin der passenden Familie aus der Gürteltasche; das leere kommt in dieselbe Tasche) – Röhre/Trommel/Kipplauf: Patrone für Patrone aus einer Schachtel am Gürtel.
//   B  Magazine/Munitionsschachteln aus der Hand in die Gürteltaschen (4 Plätze); mit leerer Hand: aus den Taschen zurück in die Hand.
//   E halten (Magazine in der Hand, Blick auf eine passende Munitionsschachtel): Patronen ins Magazin (7/s); Schachtel leer → verschwindet.
//   E auf/mit Weste: anziehen (eigener Platz, nicht in der Hand) · K: Weste ausziehen (zurück in die Hand, mit Zustand) bzw. anziehen
// Zustand je Spieler (Host = 0, Koop-Gast = seine Id): hp, Weste {id, ap}, armed, Holster/Gürtel (Ware-Ids, Zustand 'belt'), Nachladen, Zielen.
// Je Ware zusätzlich (xd, gespeichert): n = Patronen (Schachtel, Magazin, Röhrenwaffe), mag = eingesetztes Magazin (Waffe), cond = Westenzustand.
// Koop: Host maßgeblich; Gast schickt H/R/B/K als Tasten (sync.send('key')), LMB/RMB/E laufen schon über coop; Zustand + Treffer-Effekte
//   gehen 10×/s als Nachricht 'dx' an die Gäste (coop.js → app.events('coopDefense')).
// Tests: app.defense.state(aid) · arm(it) · give(key, n) · fire() · reloadNow() · hurt(aid, n) · fillFrom(box)
import * as THREE from 'three';
import * as A from './assets.js';
import { G } from './physics.js';
import { kindOf, WEAPONS, MODS, MAGS, AMMO, AMMO_BOX, gunOf, VESTS, PLAYER_HP, BURGLARY, hasFx } from './data.js';
import { itemName } from './interact.js';

const BELT = 4, FILL_RATE = 7, REACH = 3.2, RAY = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK);
const UP = new THREE.Vector3(0, 1, 0), _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _e = new THREE.Euler();
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const OPTIC = { rmr: [.7, .8], reddot: [.65, .78], holo: [.62, .75], scope4: [.4, .45], scope8: [.28, .3], scope12: [.2, .22] };   // [Streuung ×, Sichtfeld ×]
export const isGun = it => !!it && it.key.startsWith('w:');

export class Defense {
  constructor() { this.name = 'defense'; this.xd = new Map(); this.st = new Map(); this.fxq = []; this.marks = []; this.sendT = 0; this.flashT = 0; this.hurtFx = 0; this.parked = new Map(); }
  init(app) {
    this.app = app; app.defense = this;
    this._sounds();
    const hook = { owner: 'defense',
      primary: ia => this._primary(ia), secondary: ia => this._secondary(ia), use: ia => this._use(ia),
      key: (code, ia) => this._key(code, ia), prompt: (ia, P) => this._prompt(ia, P) };
    const i = app.hooks.findIndex(h => h.owner === 'coop'); app.hooks.splice(i + 1, 0, hook);
    app.on((name, d) => {
      if (name === 'coopDefense') this._mirror(d);
      if (name === 'vestEquip' && d?.key?.startsWith('v:')) this.wear(d);   // Waffenraum (vault.js): E am Westenbügel = anziehen
    });
    // Ego-Körper: Weste + Gürtel mit Taschen und Holster (sichtbar beim Blick nach unten, wirft Schatten)
    this.body = new THREE.Group(); this.body.name = 'df_body'; app.scene.add(this.body);
    this.vestG = new THREE.Group(); this.beltG = new THREE.Group(); this.body.add(this.vestG, this.beltG); this.bodyKey = '';
    // Mündungsfeuer (Sprite an der Kamera) und Laser
    const fc = document.createElement('canvas'); fc.width = fc.height = 64; const g = fc.getContext('2d'), gr = g.createRadialGradient(32, 32, 2, 32, 32, 30);
    gr.addColorStop(0, 'rgba(255,250,220,1)'); gr.addColorStop(.25, 'rgba(255,200,90,.95)'); gr.addColorStop(.6, 'rgba(255,120,30,.35)'); gr.addColorStop(1, 'rgba(255,80,0,0)');
    g.fillStyle = gr; g.beginPath(); for (let k = 0; k < 16; k++) { const a = k / 16 * Math.PI * 2, r = k % 2 ? 13 : 31; g.lineTo(32 + Math.cos(a) * r, 32 + Math.sin(a) * r); } g.fill();
    const ft = new THREE.CanvasTexture(fc); ft.colorSpace = THREE.SRGBColorSpace;
    this.flashTex = ft;
    this.flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: ft, transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
    this.flash.scale.setScalar(.16); this.flash.renderOrder = 9; this.flash.visible = false; this.flash.userData.noAO = true; app.camera.add(this.flash);
    this.laser = new THREE.Mesh(new THREE.CylinderGeometry(.0025, .0025, 1, 5, 1, true).translate(0, .5, 0).rotateX(Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: 0xff2a20, transparent: true, opacity: .55, depthWrite: false, toneMapped: false }));
    this.laser.visible = false; this.laser.userData.noAO = true; app.scene.add(this.laser);
    this.dot = new THREE.Mesh(new THREE.CircleGeometry(.012, 10), new THREE.MeshBasicMaterial({ color: 0xff3020, toneMapped: false, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 }));
    this.dot.visible = false; app.scene.add(this.dot);
    this.torch = new THREE.PointLight('#fff4dc', 0, 9, 1.6); this.torch.visible = false; app.scene.add(this.torch);
    this.tracers = []; this.holeMat = A.flatMat('df_hole', 0x151515, .9);
    this.holeGeo = new THREE.CircleGeometry(.014, 8);
    this._hud();
  }
  // Eigene Klänge (an die Audio-Klasse angehängt: app.audio.play('df_…'), Bausteine aus audio.js)
  _sounds() {
    const au = this.app.audio; if (!au) return; const P = Object.getPrototypeOf(au); if (P.s_df_dry) return;
    const v = o => Math.min(1.5, o?.vol ?? 1);
    Object.assign(P, {
      s_df_dry(t, o) { const b = this._bus(.5 * v(o), .05); this._nz(b, t, .02, { type: 'highpass', f: 3500, gain: .8 }); this._metal(b, t + .004, 1900, .05, .12); return .1; },
      s_df_draw(t, o) { const b = this._bus(.35 * v(o), .08); this._nz(b, t, .16, { f: 1400, f2: 3200, q: 1.5, gain: .25, a: .03 }); this._metal(b, t + .14, 1250, .08, .1); return .3; },
      s_df_holster(t, o) { const b = this._bus(.3 * v(o), .05); this._nz(b, t, .2, { f: 900, f2: 500, q: 1, gain: .3, a: .04 }); this._nz(b, t + .18, .05, { type: 'lowpass', f: 400, gain: .5 }); return .3; },
      s_df_pouch(t, o) { const b = this._bus(.3 * v(o), .04); this._nz(b, t, .09, { f: 600, q: .8, gain: .4 }); this._nz(b, t + .07, .05, { type: 'highpass', f: 2500, gain: .15 }); return .2; },
      s_df_reload(t, o) {
        const b = this._bus(.45 * v(o), .08), k = o?.kind || 'in';
        if (k === 'out') { this._metal(b, t, 1500, .06, .14); this._nz(b, t, .05, { f: 2400, q: 2, gain: .3 }); this._nz(b, t + .12, .12, { f: 700, f2: 300, gain: .2 }); }
        else if (k === 'open') { this._metal(b, t, 900, .1, .15); this._nz(b, t, .08, { f: 1600, q: 2, gain: .25 }); }
        else { this._nz(b, t, .03, { type: 'highpass', f: 2000, gain: .6 }); this._metal(b, t, 1100, .07, .18); this._metal(b, t + .16, 1700, .05, .14); this._nz(b, t + .16, .03, { f: 3000, q: 3, gain: .35 }); }
        return .35;
      },
      s_df_shell(t, o) { const b = this._bus(.3 * v(o), .05); this._metal(b, t, 2600 + Math.random() * 300, .05, .1); this._nz(b, t, .025, { f: 3200, q: 3, gain: .2 }); return .1; },
      s_df_shot_sup(t, o) { const b = this._bus(.45 * v(o), .15); this._nz(b, t, .05, { type: 'lowpass', f: 1800, f2: 400, gain: .7 }); this._nz(b, t, .015, { type: 'highpass', f: 3000, gain: .35 }); this._metal(b, t + .03, 1400, .05, .08); return .2; },
      s_df_ric(t, o) { const b = this._bus(.25 * v(o), .3, (Math.random() - .5) * .6); this._nz(b, t, .04, { f: 2200, q: 2, gain: .5 }); if (Math.random() < .3) this._osc(b, 'sine', 4200, t + .01, .25, { gain: .06, f2: 1900 }); return .3; },
      s_df_hit(t, o) { const b = this._bus(.4 * v(o), .05); this._nz(b, t, .07, { type: 'lowpass', f: 600, gain: .8 }); this._osc(b, 'sine', 120, t, .09, { gain: .4, f2: 60 }); return .15; },
      s_df_hurt(t, o) { const b = this._bus(.5 * v(o), .02); this._osc(b, 'sine', 90, t, .25, { gain: .6, f2: 40 }); this._nz(b, t, .12, { type: 'lowpass', f: 500, gain: .5 }); this._osc(b, 'sine', 3000, t + .05, .6, { gain: .025, curve: 'lin' }); return .7; },
      s_df_vest(t, o) { const b = this._bus(.4 * v(o), .05); this._nz(b, t, .25, { f: 800, f2: 400, q: .7, gain: .4, a: .05 }); this._nz(b, t + .2, .08, { type: 'highpass', f: 3000, gain: .2 }); this._nz(b, t + .26, .06, { type: 'highpass', f: 3400, gain: .2 }); return .4; },
      s_df_glass(t, o) { const b = this._bus(.4 * v(o), .4); this._nz(b, t, .3, { type: 'highpass', f: 2500, gain: .5 }); for (let i = 0; i < 6; i++) this._metal(b, t + Math.random() * .25, 2500 + Math.random() * 2500, .12, .05); return .6; },
      s_df_pry(t, o) { const b = this._bus(.45 * v(o), .4); this._osc(b, 'sawtooth', 70, t, 1.2, { gain: .12, f2: 140, curve: 'lin', a: .2 }); this._nz(b, t, 1.3, { f: 600, f2: 1800, q: 4, gain: .25, a: .3 }); this._metal(b, t + 1.2, 300, .4, .25); return 1.7; },
      s_df_safe(t, o) { const b = this._bus(.45 * v(o), .2); this._metal(b, t, 420, .6, .25); this._nz(b, t + .1, .5, { f: 300, gain: .3 }); return .8; },
      s_df_dump(t, o) { const b = this._bus(.55 * v(o), .35); this._metal(b, t, 140, .6, .35, [1, 1.9, 3.1]); this._nz(b, t, .25, { type: 'lowpass', f: 300, gain: .8 }); this._osc(b, 'sine', 70, t, .35, { gain: .6, f2: 40 }); return .8; },
      s_df_lid(t, o) { const b = this._bus(.5 * v(o), .3); this._metal(b, t, 210, .5, .35, [1, 2.2, 3.7]); this._nz(b, t, .1, { type: 'lowpass', f: 900, gain: .6 }); return .6; },
      s_df_mop(t, o) { const b = this._bus(.3 * v(o), .08); this._nz(b, t, .2, { f: 1100, f2: 600, q: .6, gain: .35, a: .04 }); return .25; },
      s_df_splash(t, o) { const b = this._bus(.4 * v(o), .2); this._nz(b, t, .45, { f: 900, f2: 2600, q: .8, gain: .4, a: .04 }); for (let i = 0; i < 4; i++) this._osc(b, 'sine', 600 + Math.random() * 900, t + Math.random() * .3, .08, { gain: .05, f2: 1400 }); return .5; },
    });
  }
  // ---------- Zustand ----------
  aid() { return this.app.remoteActor ? this.app.remoteActor.id : 0; }
  S(aid = this.aid()) {
    let s = this.st.get(aid);
    if (!s) this.st.set(aid, s = this._fresh());
    return s;
  }
  _fresh() { return { hp: PLAYER_HP.hp, vest: null, armed: false, holster: null, belt: Array(BELT).fill(null), reload: null, shotT: -9, hurtT: -99, ads: false, lowT: -9, ko: null, fill: null, emptyMsg: 0 }; }
  // ---------- Koop: Ausrüstung eines Gasts beim Verlassen unter seinem Namen merken, beim Wiedereinstieg zurückgeben (Leon 06.12.2026) ----------
  // Holster, Gürtel und Weste bleiben beim Host verwahrt (Ware im Zustand 'belt', ref.o = -1); eine Waffe in der Hand kommt ins Holster, wenn es frei ist.
  // Gespeichert wird das im Spielstand des Hosts (save().parked), überlebt also auch einen Neustart.
  park(P) {
    const app = this.app; if (!P?.name || !app.coop?.host) return;
    const S = this.st.get(P.id) || this._fresh(), live = id => { const it = this.item(id); return it && it.state === 'belt' ? it : null; };
    const gun = (P.hand || []).find(it => isGun(it) && app.items.map.get(it.id) === it && it.state === 'hand');
    if (gun && !live(S.holster)) { P.hand.splice(P.hand.indexOf(gun), 1); app.items.stash(gun, 'belt', { o: -1, s: 'h' }); S.holster = gun.id; }
    for (const [k, id] of [['h', S.holster], ...S.belt.map((x, i) => [i, x])]) { const it = live(id); if (it) it.ref = { o: -1, s: k }; else if (k === 'h') S.holster = null; else S.belt[k] = null; }
    Object.assign(S, { armed: false, ads: false, reload: null, ko: null, fill: null });
    this.st.delete(P.id);
    if (S.holster != null || S.belt.some(id => id != null) || S.vest) this.parked.set(P.name, S);
  }
  unpark(id, name) {
    const S = this.parked.get(name); if (!S) return false; this.parked.delete(name);
    for (const [k, iid] of [['h', S.holster], ...S.belt.map((x, i) => [i, x])]) { const it = this.item(iid); if (it && it.state === 'belt') it.ref = { o: id, s: k }; else if (k === 'h') S.holster = null; else S.belt[k] = null; }
    S.hp = clamp(S.hp || PLAYER_HP.hp, 1, PLAYER_HP.hp); S.hurtT = -99; this.st.set(id, S);
    this.app.events?.('coopGear', { id, name }); return true;
  }
  x(it) { let d = this.xd.get(it.id); if (!d) this.xd.set(it.id, d = {}); return d; }
  rounds(it) {
    if (!it) return 0; const d = this.xd.get(it.id), k = kindOf(it.key);
    if (d?.n != null) return d.n;
    return k.t === 'a' ? (AMMO_BOX[k.id] || 20) : 0;
  }
  setRounds(it, n) { this.x(it).n = Math.max(0, Math.round(n)); }
  item(id) { const it = id == null ? null : this.app.items.map.get(id); return it && it.state !== 'gone' ? it : null; }
  // Waffe im Anschlag (oberstes Teil der aktiven Hand), sonst null
  gun(ia = this.app.interact, s = this.S()) {
    const h = ia.hand, it = h[h.length - 1];
    if (!s.armed || !isGun(it) || h.length !== 1) { if (s.armed && !(isGun(it) && h.length === 1)) { s.armed = false; s.reload = null; s.ads = false; } return null; }
    return it;
  }
  magIn(w) { const id = this.xd.get(w.id)?.mag; const m = this.item(id); return m && m.state === 'inwpn' ? m : null; }
  loaded(w) { const g = gunOf(w.key.slice(2)); if (!g) return 0; return g.tube ? this.rounds(w) : this.rounds(this.magIn(w)); }
  capOf(w) { const g = gunOf(w.key.slice(2)); return g.tube || (g.mag ? MAGS[g.mag].cap : 0); }
  // Anschlag: eigene Waffe gezogen (hands.js legt sie dann nach vorn statt quer) – Gast: aus dem Spiegel
  aims() {
    const app = this.app, ia = app.interact; if (!ia) return false;
    if (app.coop?.guest) return !!this.mir?.P?.[app.coop.myId]?.g && ia.hand.length === 1 && isGun(ia.hand[0]);
    const s = this.st.get(0); return !!s?.armed && ia.hand.length === 1 && isGun(ia.hand[0]);
  }
  _relayout(ia) { if (ia === this.app.interact && !this.app.remoteActor) {   // Koop: im Namen eines Gasts nie die eigene Ansicht umbauen
    ia.viewKind = null; ia._view(); this.aimShown = this.aims(); } }
  // ---------- Stapel abstellen (Waffe ziehen: Hände frei machen) ----------
  _freeHands(ia, keep = null) {
    if (ia.carry || this.app.burglars?.carrying()) { this.app.ui?.toast(this.app.t('df.handsBusy'), 'bad'); this.app.audio?.play('deny'); return false; }
    for (const it of [...ia.hand]) if (it !== keep) ia.placeOne(it);   // Rest des Stapels wird vor dem Spieler abgestellt
    return true;
  }
  arm(it, ia = this.app.interact) {
    const s = this.S(); if (!isGun(it)) return false;
    if (ia.hand.indexOf(it) < 0) return false;
    if (!this._freeHands(ia, it)) return false;
    s.armed = true; s.ads = false; s.reload = null; this._relayout(ia);
    this.app.audio?.play('df_draw'); this.app.events?.('draw', { key: it.key });
    return true;
  }
  toggleDraw(ia = this.app.interact) {
    const s = this.S(), app = this.app, t = app.t, cur = this.gun(ia, s);
    if (cur) {   // wegstecken
      if (s.holster != null && this.item(s.holster)) { s.armed = false; s.ads = false; s.reload = null; app.ui?.toast(t('df.lowered'), ''); return true; }
      ia._fromHand(cur); app.items.stash(cur, 'belt', { o: this.aid(), s: 'h' }); s.holster = cur.id; s.armed = false; s.ads = false; s.reload = null; this._relayout(ia);
      app.audio?.play('df_holster'); app.events?.('holster', { key: cur.key }); return true;
    }
    const hold = this.item(s.holster);
    if (hold) {   // ziehen
      if (!this._freeHands(ia)) return false;
      app.items.stash(hold, 'hand'); ia.hand.push(hold); s.holster = null;
      s.armed = true; this._relayout(ia); app.audio?.play('df_draw'); app.events?.('draw', { key: hold.key }); return true;
    }
    const top = ia.hand[ia.hand.length - 1];
    if (isGun(top)) return this.arm(top, ia);
    app.ui?.toast(t('df.noGun'), 'bad'); app.audio?.play('deny'); return false;
  }
  // ---------- Gürtel ----------
  beltItems(s = this.S()) { return s.belt.map(id => this.item(id)).map(it => it && it.state === 'belt' ? it : null); }
  toBelt(ia = this.app.interact) {
    const s = this.S(), app = this.app, h = ia.hand, top = h[h.length - 1];
    if (top && /^[ga]:/.test(top.key)) {
      let n = 0;
      for (const it of [...h].reverse()) {
        if (!/^[ga]:/.test(it.key)) break;
        const i = s.belt.findIndex(id => !this.item(id) || this.item(id).state !== 'belt'); if (i < 0) break;
        ia._fromHand(it); app.items.stash(it, 'belt', { o: this.aid(), s: i }); s.belt[i] = it.id; n++;
      }
      if (!n) { app.ui?.toast(app.t('df.beltFull'), 'bad'); app.audio?.play('deny'); return false; }
      app.audio?.play('df_pouch'); app.events?.('belt', { n }); return true;
    }
    if (!h.length) {   // zurück in die Hand: alle Taschen mit der Art der ersten belegten
      const items = this.beltItems(s), first = items.find(Boolean); if (!first) { app.ui?.toast(app.t('df.beltEmpty'), ''); return false; }
      let n = 0;
      items.forEach((it, i) => { if (!it || it.key !== first.key || ia._room(it)) return;
        app.items.stash(it, 'hand'); ia.hand.push(it); s.belt[i] = null; n++; });
      this._relayout(ia); app.audio?.play('df_pouch'); return n > 0;
    }
    app.ui?.toast(app.t('df.beltOnly'), 'bad'); app.audio?.play('deny'); return false;
  }
  // ---------- Nachladen ----------
  reload(ia = this.app.interact) {
    const s = this.S(), app = this.app, t = app.t, w = this.gun(ia, s); if (!w) return false;
    if (s.reload) return false;
    const g = gunOf(w.key.slice(2)), cap = this.capOf(w);
    if (g.tube) {
      if (this.rounds(w) >= cap) return false;
      const box = this.beltItems(s).find(it => it && it.key === 'a:' + g.ammo && this.rounds(it) > 0);
      if (!box) { app.ui?.toast(t('df.noShells', { cal: AMMO[g.ammo].name }), 'bad'); app.audio?.play('deny'); return false; }
      s.reload = { kind: 'tube', t: 0, per: g.reload, box: box.id, w: w.id }; app.audio?.play('df_reload', { kind: 'open' }); app.events?.('reloadStart', { tube: true }); return true;
    }
    const cur = this.magIn(w), list = this.beltItems(s).map((it, i) => ({ it, i })).filter(x => x.it && x.it.key === 'g:' + g.mag && this.rounds(x.it) > 0)
      .sort((a, b) => this.rounds(b.it) - this.rounds(a.it));
    if (!list.length) { app.ui?.toast(t('df.noMag', { name: t('mag.' + g.mag) }), 'bad'); app.audio?.play('deny'); return false; }
    if (cur && this.rounds(cur) >= this.rounds(list[0].it)) { app.ui?.toast(t('df.magFullAlready'), ''); return false; }
    s.reload = { kind: 'mag', t: 0, dur: g.reload, mag: list[0].it.id, slot: list[0].i, w: w.id };
    app.audio?.play('df_reload', { kind: 'out' }); app.events?.('reloadStart', { tube: false }); return true;
  }
  _reloadStep(aid, s, dt) {
    const R = s.reload; if (!R) return;
    const w = this.item(R.w), app = this.app; if (!w || w.state !== 'hand' || !s.armed) { s.reload = null; return; }
    R.t += dt * this._cfx(aid, 'reload', 1);   // Zigarette: schneller nachladen
    if (R.kind === 'mag') {
      if (R.t < R.dur) return;
      const nm = this.item(R.mag); if (!nm || nm.state !== 'belt') { s.reload = null; return; }
      const old = this.magIn(w);
      app.items.stash(nm, 'inwpn', { w: w.id }); this.x(w).mag = nm.id; s.belt[R.slot] = null;
      if (old) { app.items.stash(old, 'belt', { o: aid, s: R.slot }); s.belt[R.slot] = old.id; }
      s.reload = null; this._play(aid, 'df_reload', { kind: 'in' }); app.events?.('reloaded', { n: this.rounds(nm) });
    } else {
      while (R.t >= R.per) {
        R.t -= R.per;
        const box = this.item(R.box), cap = this.capOf(w);
        if (!box || this.rounds(box) <= 0 || this.rounds(w) >= cap) { s.reload = null; break; }
        this.setRounds(w, this.rounds(w) + 1); this.setRounds(box, this.rounds(box) - 1); this._play(aid, 'df_shell');
        if (this.rounds(box) <= 0) { const i = s.belt.indexOf(box.id); if (i >= 0) s.belt[i] = null; this.xd.delete(box.id); app.items.remove(box); s.reload = null; app.events?.('boxEmpty'); break; }
        if (this.rounds(w) >= cap) { s.reload = null; app.events?.('reloaded', { n: this.rounds(w) }); break; }
      }
    }
  }
  // ---------- Schießen ----------
  spreadOf(w, s) {
    const g = gunOf(w.key.slice(2)); let k = g.spread;
    for (const m of w.mods) if (OPTIC[m]) k *= s.ads ? OPTIC[m][0] : 1;
    if (s.ads) k *= .45; if (hasFx(w.mods, 'laser') && !s.ads) k *= .75;
    if (w.mods.some(m => MODS[m]?.slot === 'under')) k *= .85;
    return k * this._cfx(this._aidOf(s), 'spread', 1);   // Zigarette: ruhige Hand · Kaffee-Zittern: unruhig
  }
  // Wirkung eines Konsumguts für Spieler aid (consume.js; ohne Modul neutral)
  _cfx(aid, name, def) { const c = this.app.consume; return c ? c.fx(name, aid, def) : def; }
  _aidOf(s) { for (const [a, v] of this.st) if (v === s) return a; return 0; }
  // Blick frei? Polizei/Personal/Kundschaft/Mitspieler in der Schusslinie → Waffe senkt sich
  _friendly(o, d, max) {
    const a = this.app, list = [];
    for (const C of a.police?.R?.cops || []) list.push([C.w.pos, 'cop']);
    for (const w of a.staff?.workers || []) list.push([w.pos, 'staff']);
    for (const c of a.shop?.customers || []) list.push([c.w.pos, 'staff']);
    if (a.shop?.clerk) list.push([a.shop.clerk.w.pos, 'staff']);
    for (const P of a.coop?.players?.values?.() || []) if (P.w && P !== a.remoteActor) list.push([P.w.pos, 'player']);
    if (a.remoteActor && this.hostPos) list.push([this.hostPos, 'player']);   // Gast schießt: Host steht vielleicht im Weg (im asActor ist a.player.pos die Gast-Lage → Lage aus dem letzten Bild)
    for (const [p, kind] of list) {
      const t = (p.x - o.x) * d.x + (p.z - o.z) * d.z; if (t < .3 || t > max) continue;
      const y = o.y + d.y * t / Math.max(.05, Math.hypot(d.x, d.z)), hd = Math.hypot(o.x + d.x * t - p.x, o.z + d.z * t - p.z);
      if (hd < .45 && y > p.y && y < p.y + 1.95) return kind;
    }
    return null;
  }
  fire(ia = this.app.interact) {
    const app = this.app, aid = this.aid(), s = this.S(aid), w = this.gun(ia, s), now = app.time; if (!w) return false;
    const g = gunOf(w.key.slice(2));
    if (now - s.shotT < g.rof * .98) return true;
    if (s.reload?.kind === 'mag') return true;
    if (s.reload?.kind === 'tube') s.reload = null;   // Röhre: Schießen unterbricht das Nachladen
    const o = ia.origin.clone(), d = ia.dir.clone();
    const fr = this._friendly(o, d, 40);
    if (fr) { s.lowT = now + .7; if (now - (s.friendMsg || -9) > 2) { s.friendMsg = now; app.ui?.toast(app.t(fr === 'cop' ? 'df.noCop' : 'df.noFriend'), 'bad'); } return true; }
    s.lowT = -9;
    // Schießstand: ohne eigene Munition schießt man mit Hausmunition (kostet nichts, verbraucht keinen Bestand)
    const S = app.stations, range = !!S.range && S.canShoot(app.player.pos), house = range && this.loaded(w) <= 0;
    const n = house ? 1e9 : this.loaded(w);
    if (n <= 0) { s.shotT = now; this._play(aid, 'df_dry'); if (now - s.emptyMsg > 1.5) { s.emptyMsg = now; app.ui?.toast(app.t('df.empty'), 'bad'); } app.events?.('dryFire'); return true; }
    if (house) {} else if (g.tube) this.setRounds(w, n - 1); else this.setRounds(this.magIn(w), n - 1);
    s.shotT = now;
    const sup = hasFx(w.mods, 'supp');
    // Klang: beim Schützen voll, bei allen anderen nach Entfernung (Host hört Gast-Schüsse über die echte Wiedergabe)
    this._play(aid, sup ? 'df_shot_sup' : 'shot', { cls: g.cls });
    this.noise = { p: o.clone(), t: now, r: (sup ? 8 : 30) * g.loud };
    const spread = this.spreadOf(w, s), pel = g.pellets || 1, hits = [];
    const right = new THREE.Vector3().crossVectors(d, UP).normalize(), up = new THREE.Vector3().crossVectors(right, d).normalize();
    const rnd = () => (Math.random() + Math.random() - 1);
    for (let k = 0; k < pel; k++) {
      const dd = d.clone().addScaledVector(right, rnd() * spread).addScaledVector(up, rnd() * spread).normalize();
      hits.push(this._ray(o, dd, g, w));
    }
    // Rückstoß: Blick springt (Gast: über den Spiegel)
    const rec = g.recoil * (hasFx(w.mods, 'comp') ? .7 : 1) * (w.mods.some(m => MODS[m]?.slot === 'under') ? .8 : 1) * (s.ads ? .7 : 1);
    if (!aid) { app.player.kick = Math.min(1.6, (app.player.kick || 0) + rec); app.player.pitch = clamp(app.player.pitch + rec * .025, -1.45, 1.45); app.player.yaw += (Math.random() - .5) * rec * .012; }
    const mz = this._muzzle(o, d);
    app.fx?.flash(mz); if (!aid) { this.flashT = .05; this.flash.material.rotation = Math.random() * 6; }
    this.fxq.push(['s', ...mz.toArray().map(r2), ...hits.slice(0, 3).flatMap(h => h.p.toArray().map(r2)), sup ? 1 : 0, aid]);
    app.events?.('shot', { key: w.key, hits: hits.filter(h => h.b).length, n: house ? -1 : n - 1, aid, house });
    if (n - 1 === 0 && !aid) app.ui?.toast(app.t('df.lastRound'), '');
    // Schießstand: Scheibe wertet wie bisher (nur der Punkt, kein zweiter Knall)
    if (range) { const au = app.audio, pl = au?.play; if (au) au.play = () => {}; try { S.shoot(o, d, w); } finally { if (au) au.play = pl; } }
    return true;
  }
  _muzzle(o, d) { return o.clone().addScaledVector(d, .75).addScaledVector(new THREE.Vector3().crossVectors(d, UP).normalize(), .12).add(new THREE.Vector3(0, -.1, 0)); }
  // Ein Strahl: Einbrecher (Körperteile) gegen Welt; Einbrecher → Schaden + Blut, sonst Einschlag
  _ray(o, d, g, w) {
    const app = this.app, max = 60, hw = app.phys.ray(o, d, max, RAY), hb = app.burglars?.ray(o, d, max) || null;
    if (hb && (!hw || hb.dist < hw.toi)) {
      const dmg = g.dmg * (hb.part === 'head' ? 2 : 1) * (g.splash ? 1 : 1);
      app.burglars.damage(hb.b, dmg, hb, d, this.aid());
      return { p: hb.point, b: hb.b };
    }
    if (!hw) return { p: o.clone().addScaledVector(d, max) };
    const p = hw.point.clone(), n = hw.normal ? hw.normal.clone() : d.clone().negate();
    if (g.splash) app.burglars?.blast(p, g.splash, g.dmg, this.aid());
    const it = app.items.ofCollider?.(hw.owner);
    if (it?.body && it.state === 'free') { it.body.wakeUp(); it.body.applyImpulse({ x: d.x * .6, y: d.y * .6 + .2, z: d.z * .6 }, true); }
    this._impact(p, n, !!it);
    return { p };
  }
  _impact(p, n, onItem) {
    const app = this.app;
    app.fx?.sparks?.(p.clone().addScaledVector(n, .02), 5, { flash: 1.5 });
    app.fx?.emit?.('dust', p.clone().addScaledVector(n, .03));
    if (!onItem) {   // Einschussloch (max. 60, die ältesten verschwinden)
      const m = new THREE.Mesh(this.holeGeo, this.holeMat); m.position.copy(p).addScaledVector(n, .004); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), n);
      m.userData.noBatch = 1; this.app.scene.add(m); this.marks.push(m); if (this.marks.length > 60) this.app.scene.remove(this.marks.shift());
    }
    this._play(-1, 'df_ric', { vol: .35 });
  }
  // Klang abspielen: Host hört alles (auch wenn gerade ein Gast handelt), Gast bekommt den eigenen Klang über asActor
  _play(aid, name, o = {}) {
    const au = this.app.audio; if (!au) return;
    au.play(name, o);
    if (this.app.remoteActor && au.constructor.prototype.play !== au.play) au.constructor.prototype.play.call(au, name, { ...o, vol: (o.vol ?? 1) * .6 });
  }
  // ---------- Treffer am Spieler ----------
  hurt(aid, dmg, from = null) {
    const s = this.S(aid), app = this.app; if (s.ko || dmg <= 0) return 0;
    dmg *= this._cfx(aid, 'dmg', 1);   // Whisky: 30 % weniger Schaden
    let rest = dmg;
    if (s.vest && s.vest.ap > 0) { const V = VESTS[s.vest.id], take = Math.min(s.vest.ap, dmg * V.absorb); s.vest.ap -= take; rest -= take; }
    s.hp = Math.max(0, s.hp - rest); s.hurtT = app.time;
    if (!aid) { this.hurtFx = Math.min(1, this.hurtFx + .35 + rest / 60); app.player.kick = Math.min(1.6, (app.player.kick || 0) + .5); }
    this._play(aid, 'df_hurt', { vol: .8 });
    if (from && !aid) this.lastFrom = from.clone();
    app.events?.('hurt', { aid, dmg: rest, hp: s.hp, ap: s.vest?.ap || 0 });
    if (s.hp <= 0) this.knockout(aid);
    return rest;
  }
  // Bewusstlos: Abblende, Einbrecher nehmen Beute und fliehen (burglars.koLoot), Aufwachen im Büro, Bericht
  knockout(aid) {
    const s = this.S(aid), app = this.app; if (s.ko) return;
    s.ko = { t: 0, rep: null }; s.armed = false; s.reload = null; s.ads = false;
    const rep = app.burglars?.koLoot(aid) || null; s.ko.rep = rep;
    app.events?.('knockout', { aid, rep });
  }
  _wake(aid, s) {
    const app = this.app, W = app.world, d = W.spots.spot_desk, p = d ? d.p.clone().add(new THREE.Vector3(1.1, 0, -.3)) : W.spawnPose().p;
    s.hp = Math.round(PLAYER_HP.hp * .6); s.ko = null;
    if (!aid) { app.player.spawn(p, Math.PI / 2); this.hurtFx = 0; }
    else { const P = app.coop?.players?.get(aid); if (P) app.coop.sync.teleport(P, p, Math.PI / 2); }
    app.events?.('wake', { aid });
  }
  // ---------- Weste ----------
  wear(it, ia = this.app.interact) {
    const s = this.S(), app = this.app; if (!it || !it.key.startsWith('v:')) return false;
    if (s.vest) { app.ui?.toast(app.t('df.vestOn'), 'bad'); return false; }
    const id = it.key.slice(2), V = VESTS[id], cond = this.xd.get(it.id)?.cond ?? 1;
    if (ia.hand.includes(it)) ia._fromHand(it);
    else if ((it.state === 'mount' || it.state === 'display') && !it.ref?.vault) app.stations.unhang?.(it);   // Westenständer im Waffenraum: einfach abnehmen
    else if (it.state === 'bench') app.stations.releaseBench?.(it);
    this.xd.delete(it.id); app.items.remove(it);
    s.vest = { id, ap: V.ap * cond }; app.audio?.play('df_vest'); app.events?.('vestOn', { id, ap: s.vest.ap });
    app.ui?.toast(app.t('df.vestWorn', { name: app.t('vest.' + id), n: Math.round(s.vest.ap) }), 'good'); return true;
  }
  unwear(ia = this.app.interact) {
    const s = this.S(), app = this.app; if (!s.vest) return false;
    const V = VESTS[s.vest.id], k = kindOf('v:' + s.vest.id);
    if (ia.hand.length && (ia.hand[0].key !== 'v:' + s.vest.id || ia.handWeight() + k.hand > app.eco.handCap())) { app.ui?.toast(app.t('df.handsBusy'), 'bad'); return false; }   // ein Stapel, eine Warenart
    const it = app.items.create('v:' + s.vest.id, []); this.x(it).cond = clamp(s.vest.ap / V.ap, 0, 1);
    app.items.stash(it, 'hand'); ia.hand.push(it); this._relayout(ia);
    s.vest = null; app.audio?.play('df_vest'); app.events?.('vestOff', { id: it.key }); return true;
  }
  // Westenständer: gehört dem Waffenraum (vault.js, Bügel vest_0..3); E am Bügel → Ereignis 'vestEquip' → wear()
  // ---------- Magazin füllen ----------
  _startFill(ia, box) {
    const s = this.S(), app = this.app, h = ia.hand, mag = h.find(it => it.key.startsWith('g:') && this.rounds(it) < kindOf(it.key).cap);
    if (!mag) { app.ui?.toast(app.t('df.magsFull'), ''); return true; }
    if (kindOf(mag.key).cal !== box.key.slice(2)) { app.ui?.toast(app.t('df.wrongCal', { cal: AMMO[kindOf(mag.key).cal].name }), 'bad'); app.audio?.play('deny'); return true; }
    s.fill = { box: box.id, t: 0 };
    if (app.remoteActor) { this.fillFrom(box, ia); s.fill = null; }   // Koop-Gast: E-Halten kommt nicht über das Netz → ein Druck füllt
    app.events?.('fillStart'); return true;
  }
  // so viele Patronen wie möglich (Tests/Gast) – gibt Zahl zurück
  fillFrom(box, ia = this.app.interact, max = 1e9) {
    let n = 0;
    for (const mag of ia.hand) {
      if (!mag.key.startsWith('g:') || kindOf(mag.key).cal !== box.key.slice(2)) continue;
      while (n < max && this.rounds(mag) < kindOf(mag.key).cap && this.rounds(box) > 0 && this.app.items.map.get(box.id) === box) {
        this.setRounds(mag, this.rounds(mag) + 1); this.setRounds(box, this.rounds(box) - 1); n++;
        if (this.rounds(box) <= 0) { this._boxGone(box); break; }
      }
    }
    if (n) this._play(this.aid(), 'df_shell', { vol: .6 });
    return n;
  }
  _boxGone(box) { this.xd.delete(box.id); if (box.state === 'hand') this.app.interact._fromHand(box); this.app.items.remove(box); this.app.ui?.toast(this.app.t('df.boxEmpty'), ''); this.app.events?.('boxEmpty'); }
  _fillStep(s, dt, ia) {
    const F = s.fill; if (!F) return;
    const box = this.item(F.box);
    if (!box || !ia.eHeld || ia.tItem() !== box) { s.fill = null; return; }
    F.t += dt * this._cfx(0, 'work', 1);   // Kaffee: Magazine schneller füllen
    while (F.t > 1 / FILL_RATE) { F.t -= 1 / FILL_RATE; if (!this.fillFrom(box, ia, 1)) { s.fill = null; break; } }
  }
  // ---------- Haken ----------
  _primary(ia) {
    const app = this.app, B = app.burglars, s = this.S();
    if (s.ko) return true;
    if (B?.primary(ia)) return true;
    if (app.blood?.primary(ia)) return true;
    if (this.gun(ia, s)) return this.fire(ia);
    const top = ia.hand[ia.hand.length - 1];
    // Einbruch läuft oder am Schießstand: LMB mit Waffe im Stapel → genau eine Waffe in den Anschlag (Rest wird abgestellt) und schießen
    const range = app.stations?.canShoot?.(app.player.pos);
    if (isGun(top) && (B?.active() || range) && !ia.tItem()) { if (this.arm(top, ia)) return this.fire(ia); }
    return false;
  }
  _secondary(ia) {
    const s = this.S(); if (s.ko) return true;
    if (this.app.burglars?.secondary(ia)) return true;
    if (this.gun(ia, s)) { s.ads = !s.ads; this.app.audio?.play('df_pouch', { vol: .25 }); return true; }
    return false;
  }
  _use(ia) {
    const app = this.app, s = this.S(); if (s.ko) return true;
    if (app.burglars?.use(ia)) return true;
    if (app.blood?.use(ia)) return true;
    const it = ia.tItem(), top = ia.hand[ia.hand.length - 1];
    if (it?.key.startsWith('a:') && top?.key.startsWith('g:')) return this._startFill(ia, it);
    if (it?.key.startsWith('v:') && !ia.hand.length && !this.gun(ia, s)) return this.wear(it, ia);
    if (top?.key.startsWith('v:') && !it && !ia.tCase() && !ia.tStation()) return this.wear(top, ia);
    return false;
  }
  _key(code, ia) {
    const app = this.app;
    if (!/^Key[RHBK]$/.test(code) || app.player.ride) return false;
    if (app.coop?.guest) { app.coop.sync.send('key', code); return true; }
    if (this.S().ko) return true;
    if (code === 'KeyR') { if (this.gun(ia)) { this.reload(ia); return true; } return false; }
    if (code === 'KeyH') { this.toggleDraw(ia); return true; }
    if (code === 'KeyB') { this.toBelt(ia); return true; }
    if (code === 'KeyK') { const top = ia.hand[ia.hand.length - 1]; if (this.S().vest) this.unwear(ia); else if (top?.key.startsWith('v:')) this.wear(top, ia); else app.ui?.toast(app.t('df.noVest'), ''); return true; }
    return false;
  }
  _prompt(ia, P) {
    const app = this.app, t = app.t, s = this.S();
    if (app.burglars?.prompt(ia, P)) return true;
    if (app.blood?.prompt(ia, P)) return true;
    // Koop-Gast: gezogene Waffe steht im Spiegel des Hosts (kein eigener Zustand) → Tafel aus dem Spiegel (Leon 04.12.2026 „hält sie falsch“)
    if (app.coop?.guest) { const me = this._me(), gw = me.gun, m = me.mir || {};
      if (gw) { const g = gunOf(gw.key.slice(2)), want = g.tube ? 'a:' + g.ammo : 'g:' + g.mag, mags = (m.b || []).filter(k => k && k.split(':').slice(0, 2).join(':') === want).length;
        P.title = itemName(t, gw); P.sub = t('df.ammo', { n: m.n ?? 0, cap: m.c ?? this.capOf(gw) }) + ' · ' + t(g.tube ? 'df.beltBoxes' : 'df.beltMags', { n: mags });
        P.keys.push(['LMB', t('key.shoot')], ['RMB', t(me.s.ads ? 'df.k.hip' : 'df.k.aim')], ['R', t('df.k.reload')], ['H', t('df.k.holster')]); P.low = true; return true; } }
    const w = this.gun(ia, s), top = ia.hand[ia.hand.length - 1], it = ia.tItem();
    if (w) {
      const g = gunOf(w.key.slice(2)), mags = this.beltItems(s).filter(x => x && (g.tube ? x.key === 'a:' + g.ammo : x.key === 'g:' + g.mag));
      P.title = itemName(t, w); P.sub = t('df.ammo', { n: this.loaded(w), cap: this.capOf(w) }) + ' · ' + t(g.tube ? 'df.beltBoxes' : 'df.beltMags', { n: mags.length });
      P.keys.push(['LMB', t('key.shoot')], ['RMB', t(s.ads ? 'df.k.hip' : 'df.k.aim')], ['R', t('df.k.reload')], ['H', t('df.k.holster')]);
      P.low = true;   // Waffe im Anschlag: Tafel unten statt unter dem Fadenkreuz (Sicht frei, Leons Wunsch)
      return true;
    }
    if (it?.key.startsWith('a:')) { P.sub = t('df.rounds', { n: this.rounds(it), cap: AMMO_BOX[it.key.slice(2)] }); if (top?.key.startsWith('g:')) P.keys.push(['E', t('df.k.fill')]); }
    if (it?.key.startsWith('g:')) P.sub = t('df.rounds', { n: this.rounds(it), cap: kindOf(it.key).cap });
    if (it?.key.startsWith('v:')) { P.sub = t('df.cond', { n: Math.round((this.xd.get(it.id)?.cond ?? 1) * 100) }); if (!ia.hand.length) P.keys.push(['E', t('df.k.wear')]); }
    if (top?.key.startsWith('g:') && !it) P.sub = t('df.magsInHand', { n: ia.hand.filter(x => x.key.startsWith('g:')).reduce((a, x) => a + this.rounds(x), 0), cap: ia.hand.filter(x => x.key.startsWith('g:')).reduce((a, x) => a + kindOf(x.key).cap, 0) });
    if (top && /^[ga]:/.test(top.key)) P.keys.push(['B', t('df.k.belt')]);
    else if (!ia.hand.length && !ia.carry && this.beltItems(s).some(Boolean)) P.keys.push(['B', t('df.k.unbelt')]);   // leere Hände: zurück vom Gürtel (Leon: „wie nehme ich das wieder weg?“)
    if (top?.key.startsWith('v:')) P.keys.push(['K', t('df.k.wear')]);
    if (isGun(top)) P.keys.push(['H', t('df.k.draw')]);
    else if (!top && this.item(s.holster)) P.keys.push(['H', t('df.k.draw')]);
    return false;
  }
  // ---------- pro Schritt ----------
  update(dt) {
    const app = this.app; if (!app.eco || app.coop?.guest) return;
    const ia = app.interact, now = app.time, busy = app.burglars?.active();
    for (const [aid, s] of this.st) {
      if (aid && !app.coop?.players?.get(aid)) { this._dropGuest(aid, s); this.st.delete(aid); continue; }
      this._reloadStep(aid, s, dt);
      if (!aid) this._fillStep(s, dt, ia);
      if (s.ko) { s.ko.t += dt; if (s.ko.t > 4.5) this._wake(aid, s); continue; }
      // Erholung: nach regenDelay ohne Treffer, ohne Einbruch schnell
      // Schmerztabletten: Erholung schon nach 2 s und doppelt so schnell · Snack: +1,5 Leben je s, auch mitten im Kampf
      const rd = Math.min(PLAYER_HP.regenDelay, this._cfx(aid, 'regenDelay', PLAYER_HP.regenDelay)), rx = this._cfx(aid, 'regenX', 1), sn = this._cfx(aid, 'regen', 0);
      if (s.hp < PLAYER_HP.hp && now - s.hurtT > rd) s.hp = Math.min(PLAYER_HP.hp, s.hp + dt * (busy ? PLAYER_HP.regen : 12) * rx);
      if (sn > 0 && s.hp < PLAYER_HP.hp) s.hp = Math.min(PLAYER_HP.hp, s.hp + dt * sn);
    }
    if (!aid0(this)) this.S(0);
    this.sendT += dt;
    if (app.coop?.host && this.sendT > .1) { this.sendT = 0; this._broadcast(); }
  }
  // Gast weg: sein Gürtel/Holster fällt vor ihm auf den Boden, Weste als Ware
  _dropGuest(aid, s) {
    const app = this.app, p = this.lastGuestPos?.get(aid) || app.player.pos;
    const drop = (it, k) => { if (it) app.items.free(it, p.clone().add(new THREE.Vector3(.4 + k * .1, .4, .3)), new THREE.Quaternion()); };
    this.beltItems(s).forEach(drop); drop(this.item(s.holster), 5);
    if (s.vest) { const it = app.items.create('v:' + s.vest.id, []); this.x(it).cond = s.vest.ap / VESTS[s.vest.id].ap; drop(it, 6); }
  }
  // ---------- Bild ----------
  frame(dt) {
    const app = this.app, ia = app.interact, cam = app.camera, p = app.player; if (!ia || !p) return;
    if (!app.remoteActor) (this.hostPos ||= new THREE.Vector3()).copy(p.pos);
    this._avatarGuns();
    const me = this._me(), s = me.s, playing = app.ui?.mode === 'play' && !app.paused;
    const w = me.gun;
    // Zielen: Sichtfeld je Visier
    let fz = 1; if (w && s.ads) { fz = .82; for (const m of w.mods) if (OPTIC[m]) fz = Math.min(fz, OPTIC[m][1]); }
    const fov = (app.settings.fov || 72) * fz; if (Math.abs(cam.fov - fov) > .05 && !app.laptop3d?.on) { cam.fov += (fov - cam.fov) * Math.min(1, dt * 14); cam.updateProjectionMatrix(); }
    // Anschlag an/aus → Ware neu anordnen (hands.js: Anschlag statt quer getragen)
    if (this.aims() !== !!this.aimShown) this._relayout(ia);
    // Hände: Nachladen (Waffe kippt nach unten/innen), gesenkt (Polizei im Weg), Zielen (Visierlinie in die Bildmitte, hands.hold.ads)
    const H = app.hands?.root, views = [H, ia.view].filter(Boolean), hold = app.hands?.hold?.mode === 'aim' ? app.hands.hold : null;
    if (w && views.length) {
      const R = s.reload, rk = R ? (R.kind === 'mag' ? Math.sin(Math.min(1, R.t / R.dur) * Math.PI) : .5 + .2 * Math.sin(R.t / R.per * Math.PI * 2)) : 0;
      const low = app.time < s.lowT ? 1 : 0, ads = s.ads ? 1 : 0;
      this.pose = this.pose || { r: 0, l: 0, a: 0 }; const kk = 1 - Math.exp(-dt * 12);
      this.pose.r += (rk - this.pose.r) * kk; this.pose.l += (low - this.pose.l) * kk; this.pose.a += (ads - this.pose.a) * kk;
      for (const g of views) {
        if (hold) g.position.addScaledVector(hold.ads, this.pose.a); else { g.position.x += -.11 * this.pose.a; g.position.y += .035 * this.pose.a; }
        g.position.y += -.08 * this.pose.l - .05 * this.pose.r; g.position.z += .03 * Math.min(1, p.kick || 0);
        g.quaternion.multiply(_q.setFromEuler(new THREE.Euler(-.55 * this.pose.r - .7 * this.pose.l + .05 * Math.min(1, p.kick || 0), .4 * this.pose.r, .5 * this.pose.r)));
      }
    } else if (this.pose) this.pose = null;
    // Mündungsfeuer
    this.flashT -= dt; this.flash.visible = this.flashT > 0 && !!w;
    if (this.flash.visible) { if (hold) {   // Mündung der Waffe in der Hand (eigene Projektion der Hände, hands.js) → gleiche Bildstelle in der Kamera-Projektion
        const D = THREE.MathUtils.DEG2RAD * .5, k = Math.tan(D * cam.fov) / Math.tan(D * Math.min(cam.fov, app.hands.hfov || 66));
        this.flash.position.copy(hold.muzzle).addScaledVector(hold.ads, this.pose?.a || 0).add(_v.set(0, 0, -.04)); this.flash.position.x *= k; this.flash.position.y *= k; } else this.flash.position.set(.13 - .11 * (this.pose?.a || 0), -.06, -.62); }
    // Laser + Licht der Waffe (sichtbar für alle: Host zeichnet eigene, Gäste über den Spiegel)
    this._attachFx(w, s);
    // Ego-Körper (Weste, Gürtel)
    this._bodyFrame(s, playing);
    // Treffer-Rand, Abblende, Anzeige
    this.hurtFx = Math.max(0, this.hurtFx - dt * .9);
    for (const T of this.tracers) { T.t += dt; T.m.material.opacity = Math.max(0, .9 - T.t * 9); }
    this.tracers = this.tracers.filter(T => { if (T.t > .12) { app.scene.remove(T.m); T.m.geometry.dispose(); return false; } return true; });
    this._hudFrame(me, playing, dt);
  }
  // Koop-Figuren mit gezogener Waffe: Waffe in der rechten Hand statt im Ware-Stapel, Arme im Anschlag (nach coop.frame → überschreibt die Lauf-Pose)
  // Host: eigener Zustand je Spieler; Gast: Spiegel (mir.P[id].g). Waffe = einzige Ware in der Hand (w.carry, mit Aufsätzen)
  _avatarGuns() {
    const C = this.app.coop; if (!C?.players?.size) return;
    for (const P of C.players.values()) {
      const w = P.w; if (!w?.parts) continue;
      const on = C.guest ? !!this.mir?.P?.[P.id]?.g : !!this.st.get(P.id)?.armed, it = on && w.carry?.length === 1 && isGun(w.carry[0]) ? w.carry[0] : null;
      const key = it ? it.key + '|' + (it.mods || []).join('+') : '';
      if (key !== (w.dfGunKey || '')) {
        w.dfGunKey = key; if (w.dfGun) { w.dfGun.parent?.remove(w.dfGun); w.dfGun = null; }
        if (it) { const m = A.kindMesh(it.K || A.kind(it.key, it.mods || [])); m.rotation.set(0, -Math.PI / 2, 0); m.position.set(0, -.04, .05); (w.marks?.m_hand_r || w.parts.forearm_r || w.obj).add(m); w.dfGun = m; }
      }
      if (w.carryGrp) w.carryGrp.visible = !it;
      if (!it) continue;
      const pr = (n, x, y, z) => { const b = w.parts[n]; if (b?.userData.rest) b.quaternion.copy(b.userData.rest).multiply(_q.setFromEuler(_e.set(x, y, z))); };
      pr('arm_r', -1.45, 0, -.1); pr('forearm_r', -.05, 0, 0); pr('arm_l', -1.3, 0, .5); pr('forearm_l', -.35, 0, 0);   // beidhändig, linke Hand stützt
    }
  }
  // eigener Zustand (Host: st[0]; Gast: Spiegel)
  _me() {
    const app = this.app;
    if (app.coop?.guest) { const m = this.mir?.P?.[app.coop.myId] || {}; return { s: { hp: m.hp ?? 100, vest: m.v ? { id: m.v, ap: m.ap } : null, ads: !!m.ads, reload: m.rl ? { kind: 'mag', t: .5, dur: 1 } : null, lowT: -9, ko: m.ko ? { t: m.ko } : null, belt: [] }, gun: m.g ? app.interact.hand.find(isGun) || null : null, mir: m }; }
    const s = this.S(0); return { s, gun: this.gun(app.interact, s) };
  }
  _attachFx(w, s) {
    const app = this.app, ia = app.interact, laser = !!w && hasFx(w.mods, 'laser'), light = !!w && hasFx(w.mods, 'light');
    this.laser.visible = this.dot.visible = false; this.torch.visible = false; this.torch.intensity = 0;
    if (!w || !ia.origin) return;
    const o = ia.origin, d = ia.dir, mz = this._muzzle(o, d), hit = app.phys.ray(o, d, 40, RAY), end = hit ? hit.point : o.clone().addScaledVector(d, 40);
    if (laser) {
      const L = end.distanceTo(mz); this.laser.position.copy(mz); this.laser.lookAt(end); this.laser.scale.set(1, 1, L); this.laser.visible = true;
      if (hit) { this.dot.position.copy(hit.point).addScaledVector(hit.normal || d.clone().negate(), .005); this.dot.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), hit.normal || d.clone().negate()); this.dot.visible = true; }
    }
    if (light) { const dd = Math.min(hit ? hit.toi : 8, 6); this.torch.position.copy(o).addScaledVector(d, Math.max(.6, dd - .4)); this.torch.intensity = 14; this.torch.visible = true; }
  }
  _bodyFrame(s, playing) {
    const app = this.app, p = app.player, show = playing && !p.ride && !app.cine?.run;
    this.body.visible = show; if (!show) return;
    this.body.position.set(p.pos.x, p.pos.y, p.pos.z); this.body.rotation.set(0, p.yaw, 0);
    const belt = app.coop?.guest ? (this.mir?.P?.[app.coop.myId]?.b || []) : this.beltItems(s).map(it => it ? it.key + ':' + Math.min(9, Math.round(this.rounds(it) / Math.max(1, kindOf(it.key).cap || AMMO_BOX[it.key.slice(2)] || 1) * 9)) : '');
    const hol = app.coop?.guest ? (this.mir?.P?.[app.coop.myId]?.h || '') : (this.item(s.holster)?.key || '');
    const key = (s.vest?.id || '') + '|' + belt.join(',') + '|' + hol;
    if (key === this.bodyKey) return; this.bodyKey = key;
    this.vestG.clear(); this.beltG.clear();
    if (s.vest) { const m = vestMesh(s.vest.id); m.rotation.y = Math.PI; m.position.set(0, .97, .01); this.vestG.add(m); }   // Modell getragen gebaut (Brust +z) → Blickrichtung −z
    const r = A.tpl('belt_rig'), bg = (r && A.bodyGroup('belt_rig')) || fallbackBelt(); bg.position.set(0, .98, 0); this.beltG.add(bg);
    const mk = r ? A.marks(r) : {};
    belt.forEach((k, i) => { if (!k) return; const key2 = k.split(':').slice(0, 2).join(':'), K = A.kind(key2, []), m = A.kindMesh(K), at = mk['m_pouch_' + i];
      const sc = Math.min(1, .16 / Math.max(K.size.x, K.size.y, K.size.z)); m.scale.setScalar(sc);
      if (at) { m.position.copy(at.p); m.quaternion.copy(at.q); } else { const a = -Math.PI * .75 + i * .5; m.position.set(Math.sin(a) * .2, .02, -Math.cos(a) * .16); m.rotation.y = -a; }
      m.position.y += .98; this.beltG.add(m); });
    if (hol) { const K = A.kind(hol, []), m = A.kindMesh(K), at = mk.m_holster; const sc = Math.min(1, .55 / Math.max(K.size.x, K.size.y, K.size.z)); m.scale.setScalar(sc);
      if (at) { m.position.copy(at.p); m.quaternion.copy(at.q); } else { m.position.set(.22, .0, .02); m.rotation.set(0, Math.PI / 2, -Math.PI / 2.3); }
      m.position.y += .98; this.beltG.add(m); }
  }
  // ---------- Anzeige (DOM) ----------
  _hud() {
    const el = this.hudEl = document.createElement('div'); el.id = 'dfHud';
    el.innerHTML = `<style>
#dfHud{position:fixed;inset:0;pointer-events:none;z-index:4;font-family:"Barlow Condensed","Arial Narrow",sans-serif;color:#efe6cf}
#dfHud .vig{position:absolute;inset:0;opacity:0;background:radial-gradient(ellipse at center,rgba(0,0,0,0) 45%,rgba(150,10,8,.75) 100%)}
#dfHud .ko{position:absolute;inset:0;background:#050505;opacity:0}
#dfHud .hp{position:absolute;left:22px;bottom:84px;width:230px;display:none;gap:5px;flex-direction:column}
#dfHud .bar{height:12px;background:rgba(10,12,14,.7);border:1px solid rgba(255,255,255,.18);position:relative}
#dfHud .bar i{position:absolute;left:0;top:0;bottom:0;background:#d2453a;transition:width .12s}
#dfHud .bar.ap i{background:#5f8fc8}
#dfHud .lab{display:flex;justify-content:space-between;font:700 13px var(--cond,inherit);letter-spacing:.1em;text-transform:uppercase;text-shadow:0 1px 2px #000}
#dfHud .gun{position:absolute;right:24px;bottom:96px;text-align:right;display:none;text-shadow:0 1px 3px #000}
#dfHud .gun b{font:700 44px "Black Ops One",Impact,sans-serif;letter-spacing:.02em} #dfHud .gun b small{font-size:22px;opacity:.75}
#dfHud .gun .nm{font:700 15px inherit;letter-spacing:.12em;text-transform:uppercase;color:#e7b21e}
#dfHud .gun .mags{display:flex;gap:4px;justify-content:flex-end;margin-top:4px}
#dfHud .gun .mags span{width:9px;height:22px;border:1px solid rgba(255,255,255,.5);position:relative;background:rgba(0,0,0,.4)}
#dfHud .gun .mags span i{position:absolute;left:0;right:0;bottom:0;background:#e7b21e}
#dfHud .gun .rl{font:700 14px inherit;letter-spacing:.14em;color:#ffd34d}
#dfHud .alarm{position:absolute;top:84px;left:50%;transform:translateX(-50%);padding:7px 16px;background:rgba(140,18,14,.86);border:2px solid #ff6b4f;font:700 20px inherit;letter-spacing:.12em;text-transform:uppercase;display:none}
#dfHud .cam{position:absolute;right:22px;top:200px;width:230px;height:170px;background:rgba(8,12,10,.82);border:2px solid #4f6a55;display:none}
#dfHud .cam canvas{width:100%;height:100%} #dfHud .cam em{position:absolute;left:6px;top:3px;font:700 11px inherit;letter-spacing:.14em;color:#8fe39a;font-style:normal}
#dfHud .rep{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:430px;padding:18px 22px;background:#efe9dc;color:#1b1c1a;box-shadow:0 10px 40px rgba(0,0,0,.6);display:none;pointer-events:auto}
#dfHud .rep h3{margin:0 0 4px;font:28px "Black Ops One",Impact,sans-serif} #dfHud .rep p{margin:2px 0;font:600 17px inherit} #dfHud .rep small{display:block;margin-top:10px;color:#666;font:600 13px inherit}
#dfHud .xh{position:absolute;left:50%;top:50%;width:0;height:0;display:none}
#dfHud .xh i{position:absolute;background:rgba(255,255,255,.85);box-shadow:0 0 2px #000}
#dfHud .scope{position:absolute;inset:0;display:none;background:radial-gradient(circle at center,rgba(0,0,0,0) 0,rgba(0,0,0,0) 33vh,rgba(0,0,0,.94) 33.6vh,#000 40vh)}
#dfHud .scope i{position:absolute;background:#000}
#dfHud .rdot{position:absolute;left:50%;top:50%;width:6px;height:6px;margin:-3px 0 0 -3px;border-radius:50%;background:#ff3a26;box-shadow:0 0 6px 2px rgba(255,40,20,.7);display:none}
</style><div class="vig"></div><div class="ko"></div>
<div class="hp"><div class="lab"><span data-t="hp"></span><span class="hpn"></span></div><div class="bar hpb"><i></i></div>
<div class="lab apl"><span data-t="ap"></span><span class="apn"></span></div><div class="bar ap apb"><i></i></div></div>
<div class="gun"><div class="nm"></div><b></b><div class="mags"></div><div class="rl"></div></div>
<div class="alarm"></div><div class="cam"><canvas width="230" height="170"></canvas><em>CAM</em></div><div class="xh"><i></i><i></i><i></i><i></i></div>
<div class="scope"><i style="left:0;right:0;top:50%;height:2px;margin-top:-1px"></i><i style="top:0;bottom:0;left:50%;width:2px;margin-left:-1px"></i><i style="left:calc(50% - 22vh);width:16vh;top:50%;height:6px;margin-top:-3px"></i><i style="right:calc(50% - 22vh);width:16vh;top:50%;height:6px;margin-top:-3px"></i><i style="top:calc(50% + 6vh);height:30vh;left:50%;width:6px;margin-left:-3px"></i></div>
<div class="rdot"></div><div class="rep"></div>`;
    document.body.appendChild(el);
    this.q = s => el.querySelector(s);
    this.q('.rep').addEventListener('click', () => { this.repUntil = 0; });
  }
  report(rep) { this.rep = rep; this.repUntil = performance.now() / 1000 + 12; this._repDraw(); }
  _repDraw() {
    const t = this.app.t, r = this.rep, el = this.q('.rep'); if (!r) return;
    const money = n => '$' + Math.round(n).toLocaleString(this.app.getLang() === 'de' ? 'de-DE' : 'en-US');
    el.innerHTML = `<h3>${t(r.ko ? 'df.rep.ko' : r.escaped ? 'df.rep.lost' : 'df.rep.won')}</h3>
      <p>${t('df.rep.burglars', { n: r.n, down: r.down, fled: r.escaped })}</p>
      <p>${t('df.rep.goods', { n: r.items, v: money(r.value) })}</p><p>${t('df.rep.cash', { v: money(r.money) })}</p>
      ${r.refund ? `<p>${t('df.rep.ins', { v: money(r.refund) })}</p>` : ''}${r.bodies ? `<p>${t('df.rep.bodies', { n: r.bodies })}</p>` : ''}
      <small>${t('df.rep.close')}</small>`;
  }
  _hudFrame(me, playing, dt) {
    const app = this.app, t = app.t, s = me.s, el = this.hudEl, q = this.q;
    el.style.display = app.ui?.mode === 'play' || app.ui?.mode === 'pause' ? '' : 'none';
    const ko = s.ko ? Math.min(1, s.ko.t / .6) * (s.ko.t > 3.8 ? Math.max(0, 1 - (s.ko.t - 3.8) / .7) : 1) : 0;
    q('.ko').style.opacity = ko.toFixed(3);
    const low = 1 - s.hp / PLAYER_HP.hp;
    q('.vig').style.opacity = Math.min(1, this.hurtFx + (low > .5 ? (low - .5) * .9 : 0)).toFixed(3);
    const show = app.burglars?.active() || s.hp < PLAYER_HP.hp || !!s.vest || !!me.gun;
    q('.hp').style.display = show ? 'flex' : 'none';
    if (show) {
      if (!this.lbl) { this.lbl = 1; q('[data-t=hp]').textContent = t('df.hud.hp'); q('[data-t=ap]').textContent = t('df.hud.ap'); }
      q('.hpb i').style.width = (s.hp / PLAYER_HP.hp * 100).toFixed(1) + '%'; q('.hpn').textContent = Math.ceil(s.hp);
      const V = s.vest ? VESTS[s.vest.id] : null; q('.apl').style.display = q('.apb').style.display = V ? '' : 'none';
      if (V) { q('.apb i').style.width = (s.vest.ap / V.ap * 100).toFixed(1) + '%'; q('.apn').textContent = Math.ceil(s.vest.ap); }
    }
    const w = me.gun, a = this.pose?.a || 0, opt = w ? w.mods.find(m => OPTIC[m]) : null, scoped = !!w && a > .85 && /^scope/.test(opt || '') && playing;
    q('.gun').style.display = w ? 'block' : 'none'; q('.xh').style.display = w && playing && a < .6 ? 'block' : 'none';
    // Zielen: Zielfernrohr = schwarzer Rand + Absehen (Waffe ausgeblendet), Leuchtpunkt/Holo = roter Punkt, Kimme/Korn = Waffe in der Bildmitte
    q('.scope').style.display = scoped ? 'block' : 'none'; q('.rdot').style.display = w && a > .85 && opt && !scoped && playing ? 'block' : 'none';
    if (scoped !== !!this.scoped) { this.scoped = scoped; app.interact.view.visible = !scoped; }
    if (scoped && app.hands?.root) app.hands.root.visible = false;
    if (w) {
      const g = gunOf(w.key.slice(2)), m = me.mir;
      const n = m ? m.n : this.loaded(w), cap = m ? m.c : this.capOf(w);
      const key = w.id + '|' + n + '|' + cap + '|' + (m ? m.bm : this.beltItems(s).map(x => x ? x.key + this.rounds(x) : '').join()) + '|' + !!s.reload + '|' + app.getLang();
      if (key !== this.gunKey) {
        this.gunKey = key; q('.gun .nm').textContent = itemName(t, w);
        q('.gun b').innerHTML = `${n}<small> / ${cap}</small>`;
        const ms = m ? (m.bm || []) : this.beltItems(s).filter(x => x && (g.tube ? x.key === 'a:' + g.ammo : x.key === 'g:' + g.mag)).map(x => this.rounds(x) / (g.tube ? AMMO_BOX[g.ammo] : MAGS[g.mag].cap));
        q('.gun .mags').innerHTML = ms.map(f => `<span><i style="height:${Math.round(f * 100)}%"></i></span>`).join('');
        q('.gun .rl').textContent = s.reload ? t('df.reloading') : n === 0 ? t('df.hud.empty') : '';
      }
      // Fadenkreuz: Streuung
      const sp = m ? m.sp : this.spreadOf(w, s), px = Math.max(4, Math.tan(sp) / Math.tan(app.camera.fov * Math.PI / 360) * innerHeight / 2);
      const xs = q('.xh').children;
      [[-px - 8, -1, 8, 2], [px, -1, 8, 2], [-1, -px - 8, 2, 8], [-1, px, 2, 8]].forEach(([x, y, ww, hh], i) => { const st = xs[i].style; st.left = x + 'px'; st.top = y + 'px'; st.width = ww + 'px'; st.height = hh + 'px'; });
    }
    // Einbruch-Banner, Kamera-Karte
    const B = app.burglars, info = B?.hud() || null;
    q('.alarm').style.display = info?.text ? 'block' : 'none'; if (info?.text) q('.alarm').textContent = info.text;
    const camOn = !!info?.cam; q('.cam').style.display = camOn ? 'block' : 'none'; if (camOn) B.drawCam(q('.cam canvas'));
    // Bericht
    const now = performance.now() / 1000; q('.rep').style.display = this.rep && now < this.repUntil && !s.ko ? 'block' : 'none';
  }
  // ---------- Koop-Spiegel ----------
  _broadcast() {
    const app = this.app, P = {};
    for (const [aid, s] of this.st) {
      const ia = app.interact, hand = aid ? (app.coop.players.get(aid)?.hand || []) : ia.hand;
      const w = s.armed ? hand.find(isGun) : null, g = w ? gunOf(w.key.slice(2)) : null;
      P[aid] = { hp: Math.round(s.hp), v: s.vest?.id || '', ap: Math.round(s.vest?.ap || 0), ads: s.ads ? 1 : 0, rl: s.reload ? 1 : 0, ko: s.ko ? +s.ko.t.toFixed(2) : 0,
        g: w ? 1 : 0, n: w ? this.loaded(w) : 0, c: w ? this.capOf(w) : 0, sp: w ? +this.spreadOf(w, s).toFixed(4) : 0,
        bm: w ? this.beltItems(s).filter(x => x && (g.tube ? x.key === 'a:' + g.ammo : x.key === 'g:' + g.mag)).map(x => +(this.rounds(x) / (g.tube ? AMMO_BOX[g.ammo] : MAGS[g.mag].cap)).toFixed(2)) : [],
        b: this.beltItems(s).map(it => it ? it.key + ':' + Math.min(9, Math.round(this.rounds(it) / Math.max(1, kindOf(it.key).cap || AMMO_BOX[it.key.slice(2)] || 1) * 9)) : ''),
        h: this.item(s.holster)?.key || '', rep: s.ko?.rep && s.ko.t > 4 ? s.ko.rep : null, f: s.fill ? s.fill.box : 0 };   // f: Schachtel wird gefüllt (ammobox.js beim Gast)
      // Mitspieler-Figur mit Weste
      if (aid) this._avatarVest(app.coop.players.get(aid), s.vest?.id);
    }
    this._avatarVest(null, this.S(0).vest?.id);
    const rounds = {}; for (const [id, d] of this.xd) if (d.n != null) rounds[id] = d.n;
    const m = { t: 'dx', P, fx: this.fxq.splice(0), r: rounds, b: app.burglars?.coopState() || null, bl: app.blood?.coopState() || null };
    // nur bei Änderung (Schüsse/Treffer immer), sonst 1×/s – vorher 10×/s derselbe Stand (~90 % des Koop-Verkehrs in ruhigen Zeiten)
    const sig = JSON.stringify([m.P, m.r, m.b, m.bl]), now = performance.now();
    if (!m.fx.length && sig === this.dxSig && now - (this.dxAt || 0) < 1000) return;
    this.dxSig = sig; this.dxAt = now;
    app.coop._toAll(m);
  }
  _avatarVest(P, id) {
    const w = P?.w; if (!w || !w.parts?.torso) return;
    if ((w.vestId || '') === (id || '')) return; w.vestId = id || '';
    w.vestObj?.parent?.remove(w.vestObj); w.vestObj = null; if (!id) return;
    // Weste sitzt auf Taillenhöhe (Unterkante ≈ 0,97 m über dem Boden der Figur), Brust zeigt wie die Figur nach +z
    const T = w.parts.torso; w.obj.updateMatrixWorld(true); const tp = w.obj.worldToLocal(T.getWorldPosition(new THREE.Vector3()));
    const m = vestMesh(id); m.position.set(-tp.x, .97 - tp.y, -tp.z + .005); m.scale.setScalar(1.04); T.add(m); w.vestObj = m;
  }
  _mirror(m) {
    const app = this.app; this.mir = m; if (!app.coop?.guest) return;
    for (const [id, n] of Object.entries(m.r || {})) this.x({ id: +id }).n = n;
    for (const f of m.fx || []) if (f[0] === 's') {
      const mz = new THREE.Vector3(f[1], f[2], f[3]); app.fx?.flash(mz);
      if (+f[f.length - 1] === app.coop.myId) { this.flashT = .05; continue; }
      for (let k = 4; k + 2 < f.length - 2; k += 3) this._tracer(mz, new THREE.Vector3(f[k], f[k + 1], f[k + 2]));
      app.audio?.play(f[f.length - 2] ? 'df_shot_sup' : 'shot', { cls: 'pistol', vol: .7, pos: mz });
    }
    for (const [aid, pm] of Object.entries(m.P || {})) {
      if (+aid === app.coop.myId) { if (pm.rep && !this.rep) this.report(pm.rep); continue; }
      const P = +aid === 0 ? app.coop.players.get(0) : app.coop.players.get(+aid); this._avatarVest(P, pm.v);
    }
    app.burglars?.coopApply(m.b); app.blood?.coopApply(m.bl);
  }
  _tracer(a, b) {
    const L = a.distanceTo(b); if (L < .5) return;
    const m = new THREE.Mesh(new THREE.CylinderGeometry(.006, .006, L, 4, 1, true).rotateX(Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0xffd98a, transparent: true, opacity: .9, depthWrite: false, toneMapped: false }));
    m.position.copy(a).lerp(b, .5); m.lookAt(b); this.app.scene.add(m); this.tracers.push({ m, t: 0 });
  }
  // ---------- Speichern ----------
  saveItems(list) {
    // Gürtel/Holster/eingesetzte Magazine des Hosts speichert save(); Gast-Ausrüstung fällt vor ihm auf den Boden
    const host = new Set(), gp = new Map();
    for (const [aid, s] of this.st) {
      const ids = [...s.belt, s.holster].filter(id => id != null);
      if (!aid) ids.forEach(id => host.add(id));
      else { const P = this.app.coop?.players?.get(aid); for (const id of ids) gp.set(id, P?.w?.pos || this.app.player.pos); }
    }
    for (const S of this.parked.values()) [...S.belt, S.holster].forEach(id => { if (id != null) host.add(id); });   // verwahrte Gast-Ausrüstung bleibt
    const out = [];
    for (const s of list) {
      if (s.s === 'inwpn') { host.add(s.id); continue; }
      if (host.has(s.id) && s.s === 'belt') continue;
      if (s.s === 'belt') { const p = gp.get(s.id) || this.app.player.pos; out.push({ ...s, s: 'free', ref: null, p: [p.x + .4, p.y + .5, p.z + .3] }); continue; }
      out.push(s);
    }
    this._extra = [...this.app.items.map.values()].filter(it => host.has(it.id) && (it.state === 'belt' || it.state === 'inwpn')).map(it => ({ id: it.id, key: it.key, mods: it.mods, s: it.state, ref: it.ref }));
    return out;
  }
  save() {
    const s = this.S(0), xd = {};
    for (const [id, d] of this.xd) if (this.app.items.map.get(id) && Object.keys(d).length) xd[id] = d;
    const parked = {}; for (const [n, S] of this.parked) parked[n] = { hp: Math.round(S.hp), vest: S.vest ? { id: S.vest.id, ap: Math.round(S.vest.ap) } : null, holster: S.holster, belt: S.belt };
    return { xd, items: this._extra || [], parked, hp: Math.round(s.hp), vest: s.vest ? { id: s.vest.id, ap: Math.round(s.vest.ap) } : null, holster: s.holster, belt: s.belt, armed: s.armed };
  }
  load(d) {
    this.st.clear(); this.xd.clear(); this.parked.clear(); const s = this.S(0); if (!d) return;
    for (const r of d.items || []) { const it = this.app.items.create(r.key, r.mods || [], r.id); this.app.items.stash(it, r.s, r.ref); }
    for (const [id, x] of Object.entries(d.xd || {})) if (this.app.items.map.get(+id)) this.xd.set(+id, { ...x });
    s.hp = clamp(+d.hp || PLAYER_HP.hp, 1, PLAYER_HP.hp); s.vest = d.vest && VESTS[d.vest.id] ? { id: d.vest.id, ap: clamp(+d.vest.ap || 0, 0, VESTS[d.vest.id].ap) } : null;
    s.holster = this.item(d.holster) ? d.holster : null; s.belt = Array.from({ length: BELT }, (_, i) => this.item(d.belt?.[i]) ? d.belt[i] : null);
    s.armed = !!d.armed;
    for (const [n, p] of Object.entries(d.parked || {})) {   // verwahrte Ausrüstung von Koop-Gästen (ältere Spielstände: keine)
      const S = this._fresh(); S.hp = clamp(+p.hp || PLAYER_HP.hp, 1, PLAYER_HP.hp); S.vest = p.vest && VESTS[p.vest.id] ? { id: p.vest.id, ap: clamp(+p.vest.ap || 0, 0, VESTS[p.vest.id].ap) } : null;
      S.holster = this.item(p.holster) ? p.holster : null; S.belt = Array.from({ length: BELT }, (_, i) => this.item(p.belt?.[i]) ? p.belt[i] : null);
      if (S.holster != null || S.belt.some(x => x != null) || S.vest) this.parked.set(n, S);
    }
  }
  clear() { this.st.clear(); this.xd.clear(); this.parked.clear(); for (const m of this.marks) this.app.scene.remove(m); this.marks = []; this.rep = null; this.bodyKey = ''; }
  // ---------- Tests ----------
  state(aid = 0) {
    const s = this.S(aid), ia = this.app.interact, w = !aid ? this.gun(ia, s) : null;
    return { hp: s.hp, vest: s.vest ? { ...s.vest } : null, armed: s.armed, ads: s.ads, ko: s.ko ? { t: s.ko.t } : null, reload: s.reload ? { ...s.reload } : null,
      gun: w ? { key: w.key, n: this.loaded(w), cap: this.capOf(w), mag: this.magIn(w)?.id ?? null } : null,
      belt: this.beltItems(s).map(it => it ? { id: it.id, key: it.key, n: this.rounds(it) } : null), holster: this.item(s.holster)?.key || null };
  }
  // Ware direkt in die Hand (Tests)
  give(key, n = 1, rounds = null) {
    const ia = this.app.interact, out = [];
    for (let i = 0; i < n; i++) { const it = this.app.items.create(key, []); if (rounds != null) this.setRounds(it, rounds); this.app.items.stash(it, 'hand'); ia.hand.push(it); out.push(it); }
    ia._view?.(); return out;
  }
  reloadNow(ia = this.app.interact) { if (!this.reload(ia)) return false; const s = this.S(); for (let k = 0; k < 400 && s.reload; k++) this._reloadStep(this.aid(), s, .05); return true; }
}
const r2 = v => Math.round(v * 100) / 100;
const aid0 = d => d.st.has(0);
// Westen-Modell (vest_<id>, sonst Ersatz-Quader), getragen gebaut: Unterkante = Ursprung, Brust Blender −y = three +z
const _vm = new Map();
function vestMesh(id) {
  const K = A.kind('v:' + id, []); return A.kindMesh(K);
}
function fallbackBelt() {
  const g = new THREE.Group(), m = A.flatMat('df_belt', 0x2a2620, .8);
  const b = new THREE.Mesh(new THREE.TorusGeometry(.17, .022, 4, 18), m); b.rotation.x = Math.PI / 2; b.scale.set(1.05, .8, 1); g.add(b); return g;
}
void _vm; void _w; void _v; void BURGLARY; void WEAPONS; void REACH;
