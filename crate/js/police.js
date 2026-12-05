// Polizei (crate/LABOR.md §4): Warnung (heatWarn) mit Sirene in der Ferne; Razzia (eco-Ereignis raid): Streifenwagen v_police mit Blaulicht
// fährt über die Straße durchs Tor in den Hof, zwei Beamte (people.glb f_cop_0..1) gehen durch Laden/Halle (Labor nur bei offener Geheimtür),
// beschlagnahmen Labor-Ware und Zwischenprodukte (d:/b:) außerhalb des Verstecks (Teile fliegen sichtbar in ihre Beweiskiste), fahren wieder ab.
// Bußgeld bucht eco schon beim Ereignis; am Ende eco.raidDone(Wert). Razzia wird nicht gespeichert: nach dem Laden beginnt eine offene Razzia neu.
// Schnittstelle: app.police.state() · app.police.start() (Tests) · app.bribe(n) (→ eco.bribe)
import * as THREE from 'three';
import * as A from './assets.js';
import { kindOf, isDrug } from './data.js';
import { makePerson, placePerson, removePerson, walk, stepPerson, face, makeVehicle } from './people.js';

const UP = new THREE.Vector3(0, 1, 0), STREET_X = 46.4, MAX_T = 150;
const _v = new THREE.Vector3(), _q = new THREE.Quaternion();
const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
const drugKey = k => isDrug ? isDrug(k) : (k.startsWith('d:') || k.startsWith('b:'));

export class Police {
  constructor() { this.name = 'police'; this.R = null; this.sirenT = 0; }
  init(app) {
    this.app = app; app.police = this;
    app.bribe = n => { const r = app.eco?.bribe ? app.eco.bribe(n) : { ok: false, err: 'none' }; if (r.ok) { app.audio?.play('cash_out'); app.events?.('bribe', r); } return r; };
    app.on?.((name, d) => {
      if (name === 'heatWarn') { app.ui?.toast(app.t('police.warn'), 'bad'); this.sirenT = 0; this.far = 6; }
      else if (name === 'raid') this.start(d);
    });
    // Streifenwagen (einmal bauen, unsichtbar parken)
    const V = this.car = makeVehicle(app, 'v_police'); V.obj.visible = false; app.scene.add(V.obj);
    this.lamps = [];
    V.obj.traverse(o => { if (o.isMesh && (/red|blue|police_r|police_b|pol_glow_[rb]|light_bar_[rb]/i.test(o.material?.name || '') || /light_bar_[rb]/i.test(o.name || ''))) { o.material = o.material.clone(); o.material.userData.blue = /blue|_b$/i.test(o.material.name) || /_b$/i.test(o.name || ''); o.material.emissive ||= new THREE.Color(); if (!o.material.emissive.getHex()) o.material.emissive.copy(o.material.color); this.lamps.push(o.material); } });
    if (!this.lamps.length && V.parts.lightbar) V.parts.lightbar.traverse(o => { if (o.isMesh) { o.material = o.material.clone(); o.material.userData.blue = o.position.z < 0 || o.position.x < 0; o.material.emissive = new THREE.Color(o.material.userData.blue ? 0x1040ff : 0xff1010); this.lamps.push(o.material); } });
    this.light = new THREE.PointLight('#ff2020', 0, 14, 1.6); this.light.visible = false; app.scene.add(this.light);
  }
  // Route des Wagens: Straße → Tor → Parkplatz im Hof (Front +x)
  _route() {
    const W = this.app.world.spots, g = W.spot_gate?.p || new THREE.Vector3(41.6, 0, -3.75), sp = W.spot_shop_spawn?.p;
    const park = new THREE.Vector3(g.x - 6.5, 0, g.z);
    return { pts: [new THREE.Vector3(STREET_X, 0, -150), new THREE.Vector3(STREET_X, 0, g.z - 7), new THREE.Vector3(g.x + 2, 0, g.z - .5), new THREE.Vector3(g.x - 1.5, 0, g.z), park], park, shop: sp };
  }
  // Razzia starten (Ereignis raid oder Test)
  start(ev = {}) {
    const app = this.app; if (this.R) return false;
    const rt = this._route(); let len = 0; for (let i = 1; i < rt.pts.length; i++) len += rt.pts[i].distanceTo(rt.pts[i - 1]);
    this.R = { phase: 'arrive', t: 0, d: 0, len, rt, fine: ev.fine || 0, cops: [], value: 0, n: 0 };
    this.car.obj.visible = true; this._carAt(0);
    app.ui?.toast(app.t('police.raid', { n: Math.round(ev.fine || 0).toLocaleString() }), 'bad'); app.audio?.play('siren');
    app.events?.('raidStart', { fine: ev.fine }); return true;
  }
  // Lage bei Weglänge d (ohne Setzen) → {x, z, ry}
  _poseAt(d) {
    const P = this.R.pts || this.R.rt.pts; let acc = 0;
    for (let i = 1; i < P.length; i++) {
      const L = P[i].distanceTo(P[i - 1]);
      if (d <= acc + L || i === P.length - 1) { const k = Math.min(1, (d - acc) / L); return { x: P[i - 1].x + (P[i].x - P[i - 1].x) * k, z: P[i - 1].z + (P[i].z - P[i - 1].z) * k, ry: Math.atan2(-(P[i].z - P[i - 1].z), P[i].x - P[i - 1].x) }; }
      acc += L;
    }
    return { x: P[0].x, z: P[0].z, ry: 0 };
  }
  _carAt(d) {
    const P = this.R.pts || this.R.rt.pts; let acc = 0;
    for (let i = 1; i < P.length; i++) {
      const L = P[i].distanceTo(P[i - 1]);
      if (d <= acc + L || i === P.length - 1) { const k = Math.min(1, (d - acc) / L), p = P[i - 1].clone().lerp(P[i], k), dir = P[i].clone().sub(P[i - 1]);
        this.car.obj.position.copy(p); this.car.obj.rotation.set(0, Math.atan2(-dir.z, dir.x), 0); break; }
      acc += L;
    }
    for (const w of this.car.wheels) w.quaternion.copy(w.userData.rest).multiply(_q.setFromAxisAngle(_v.set(0, 0, 1), -d / .36));
  }
  // beschlagnahmbar: Labor-Ware/Zwischenprodukt, frei oder an der Wand, nicht im Versteck, nicht im (geschlossenen) Labor
  contraband() {
    const app = this.app, lab = app.lab, labOpen = !!lab?.doorOpen?.();
    return [...app.items.map.values()].filter(it => (it.state === 'free' || it.state === 'display') && (drugKey(it.key) || app.randomEvents?.isHot?.(it))   // isHot: heiße Ware vom Schwarzhändler (events.js)
      && !lab?.inStash?.(it.pose.p) && !(lab?.inLab?.(it.pose.p) && !labOpen));
  }
  // Wegpunkte: Haufen (6 m) der Funde, dazu Laden und – bei offener Tür – das Labor
  _plan() {
    const app = this.app, W = app.world.spots, pts = [];
    if (W.spot_shop_counter && app.eco.has('shop')) pts.push({ p: W.spot_shop_counter.p.clone(), why: 'shop' });
    for (const it of this.contraband()) { const p = it.pose.p; const c = pts.find(x => x.p.distanceTo(_v.set(p.x, 0, p.z)) < 6); if (!c) pts.push({ p: new THREE.Vector3(p.x, 0, p.z), why: 'goods' }); }
    if (app.lab?.doorOpen?.() && app.lab.inner) { const c = app.lab.inner.getCenter(new THREE.Vector3()).setY(0); pts.push({ p: c, why: 'lab' }); }
    if (!pts.length) pts.push({ p: (W.spot_pad?.p || new THREE.Vector3()).clone().setY(0), why: 'look' });
    return pts;
  }
  _spawnCops() {
    const app = this.app, R = this.R, park = R.rt.park, pts = this._plan(), nav = app.staff?.nav;
    this.car.obj.updateMatrixWorld(true);
    for (let i = 0; i < 2; i++) {
      // Ausstieg an den Türen (Marken m_exit_l/r des Wagens), sonst seitlich
      const ex = A.tpl('v_police') && A.marks(A.tpl('v_police'))[i ? 'm_exit_r' : 'm_exit_l'], w = makePerson(app, 'cop_' + i, 2.6);
      const p0 = ex ? ex.p.clone().applyMatrix4(this.car.obj.matrixWorld) : park.clone().add(new THREE.Vector3(0, 0, i ? 1.3 : -1.3));
      placePerson(app, w, p0, this.car.obj.rotation.y + (i ? 0 : Math.PI));
      // Beweiskiste in den Händen
      const box = new THREE.Mesh(this.boxGeo ||= new THREE.BoxGeometry(.42, .26, .3), A.flatMat('police_box', 0x9a7a52, .8));   // Geometrie geteilt (nicht je Razzia neu)
      box.position.y = -.05; box.castShadow = true; w.carryGrp.add(box);
      const route = pts.filter((x, j) => j % 2 === i);
      R.cops.push({ w, route, wi: -1, phase: 'next', t: 0, flying: [] });
    }
    // ohne zweiten Wegpunkt geht Beamter 2 mit
    if (!R.cops[1].route.length) R.cops[1].route = pts.slice(0, 1);
    this.nav = nav;
  }
  // Weg übers Laufnetz/Raster; ohne Weg nicht durch Wände laufen: Ziel ans Ende eines freien Stücks verkürzen bzw. stehen bleiben
  _go(C, p) {
    const nav = this.nav, a = C.w.pos.clone(); let path = nav?.path?.(a, p) || null;
    if (!path?.length && nav) {
      this.noPath = (this.noPath || 0) + 1;
      const d = a.distanceTo(_v.set(p.x, 0, p.z)); let k = 0;
      for (let i = 1; i <= 40; i++) { const t = i / 40, q = a.clone().lerp(new THREE.Vector3(p.x, 0, p.z), t); if (!nav.free(q, .25)) break; k = t; }
      path = k * d > .3 ? [a.clone().lerp(new THREE.Vector3(p.x, 0, p.z), k)] : [a];
    }
    walk(C.w, path?.length ? path : [p]);
  }
  _seizeNear(C, p, r = 7) {
    const app = this.app, list = this.contraband().filter(it => it.pose.p.distanceTo(_v.set(p.x, it.pose.p.y, p.z)) < r);
    for (const it of list) this._seize(C, it);
    // Labor offen: auch eingelegte Zwischenprodukte und das Trockengestell
    if (C.route[C.wi]?.why === 'lab' && app.lab) for (const st of app.lab.st) {
      for (const [k, n] of Object.entries(st.S.load || {})) if (drugKey(k)) { this.R.value += (kindOf(k).buy || 0) * n; this.R.n += n; delete st.S.load[k]; app.lab._loadVis(st); }
      if (st.type === 'dryrack' && st.S.batches.length) {   // je Ernte n Bündel (= n × b:haze, siehe lab.harvest), nicht 1
        const n = st.S.batches.reduce((s, b) => s + (b.n || 1), 0);
        this.R.n += n; this.R.value += n * (kindOf('b:haze').buy || 0); st.S.batches = []; app.lab._dryVis(st);
      }
    }
  }
  _seize(C, it) {
    const app = this.app; if (app.items.map.get(it.id) !== it) return;
    const k = kindOf(it.key); this.R.value += k.t === 'd' ? (k.sell || 0) : (k.buy || 0); this.R.n++;
    const from = it.pose.p.clone(), q = it.pose.q.clone(); app.items.show(it, from, q, 'police');
    C.flying.push({ it, from, t: 0 });
  }
  _seizeAll() { for (const it of this.contraband()) { const k = kindOf(it.key); this.R.value += k.t === 'd' ? (k.sell || 0) : (k.buy || 0); this.R.n++; this.app.items.remove(it); } }

  frame(dt) {
    // Blaulicht + Sirene laufen auch im Menü/Pause nicht weiter; nur Lampen
    if (!this.R) { this.light.intensity = 0; this.light.visible = false; return; }
    const t = performance.now() / 1000, blue = Math.sin(t * 14) > 0;
    for (const m of this.lamps) m.emissiveIntensity = (m.userData.blue ? blue : !blue) ? 3.5 : .1;
    this.light.position.copy(this.car.obj.position).add(new THREE.Vector3(0, 2.2, 0)); this.light.color.set(blue ? '#2050ff' : '#ff2020'); this.light.intensity = 9; this.light.visible = true;
  }
  update(dt) {
    const app = this.app;
    if (this.far > 0) { this.sirenT -= dt; if (this.sirenT <= 0) { this.sirenT = 2.2; this.far--; app.audio?.play('siren', { vol: .22 }); } }
    const R = this.R; if (!R) return;
    R.t += dt;
    // Luxusauto auf der Zufahrt → Streifenwagen bremst/wartet (cars.pathTime, Parameter = Fahrzeit)
    const gate = (key, t0, dOf) => app.cars?.pathTime ? app.cars.pathTime(key, R.t - t0, x => this._poseAt(dOf(x)), { obj: this.car.obj, stateful: true }) + t0 : R.t;
    if (R.phase === 'arrive') R.t = gate('police', 0, x => { const k = Math.min(1, x / 9); return R.len * (1 - (1 - k) * (1 - k)); });
    else if (R.phase === 'leave') R.t = gate('police_out', R.t0, x => { const k = Math.min(1, x / 12); return R.len * k * k; });
    if (R.phase === 'arrive') {
      const k = Math.min(1, R.t / 9); R.d = R.len * (1 - (1 - k) * (1 - k)); this._carAt(R.d);
      this.sirenT -= dt; if (this.sirenT <= 0) { this.sirenT = 1.8; const d = app.camera.position.distanceTo(this.car.obj.position); app.audio?.play('siren', { vol: Math.max(.15, 1 - d / 70) }); }
      if (k >= 1) { R.phase = 'search'; this._spawnCops(); app.audio?.play('secret_door', { vol: .5 }); }
      return;
    }
    if (R.phase === 'search') {
      let home = 0;
      for (const C of R.cops) {
        const w = C.w;
        if (C.phase === 'next') {
          C.wi++;
          if (C.wi >= C.route.length) { C.phase = 'back'; this._go(C, R.rt.park.clone().add(new THREE.Vector3(.2, 0, R.cops.indexOf(C) ? 1.4 : -1.4))); }
          else { C.phase = 'walk'; this._go(C, C.route[C.wi].p); }
        } else if (C.phase === 'walk' && w.arrived) { C.phase = 'look'; C.t = 0; w.act = { kind: 'bend', t: 0, dur: 1.2, h: .9 }; this._seizeNear(C, C.route[C.wi].p); }
        else if (C.phase === 'look') { C.t += dt; w.act.t = C.t; face(w, C.route[C.wi].p.clone().add(new THREE.Vector3(Math.sin(C.t), 0, Math.cos(C.t))), dt); if (C.t > 2.2 && !C.flying.length) { w.act = null; C.phase = 'next'; } }
        else if (C.phase === 'back' && w.arrived) home++;
        // Teile fliegen in die Beweiskiste
        for (const f of C.flying) {
          f.t += dt / .55; const box = C.w.carryGrp.getWorldPosition(new THREE.Vector3()), k = Math.min(1, f.t);
          const p = f.from.clone().lerp(box, ease(k)).addScaledVector(UP, Math.sin(k * Math.PI) * .6);
          app.items.move(f.it, p, f.it.pose.q.clone().multiply(_q.setFromAxisAngle(UP, dt * 8)));
          if (k >= 1) { app.items.remove(f.it); app.audio?.play('put', { vol: .4 }); }
        }
        C.flying = C.flying.filter(f => f.t < 1);
        stepPerson(app, w, dt);
      }
      if (home >= R.cops.length || R.t > MAX_T) this._leave();
      return;
    }
    if (R.phase === 'leave') {
      const k = Math.min(1, (R.t - R.t0) / 12); this._carAt(R.len * k * k);
      if (k >= 1) this._end();
    }
  }
  _leave() {
    const app = this.app, R = this.R;
    for (const C of R.cops) { for (const f of C.flying) app.items.remove(f.it); removePerson(C.w); }
    if (R.t > MAX_T) this._seizeAll();
    R.cops = []; R.phase = 'leave'; R.t0 = R.t; app.audio?.play('truck');
    // Abfahrt vorwärts: wenden im Hof, durchs Tor, Straße nach Süden
    const g = R.rt.pts[3], park = R.rt.park;
    R.pts = [park, park.clone().add(new THREE.Vector3(2.5, 0, 2.2)), g.clone().add(new THREE.Vector3(0, 0, .6)), new THREE.Vector3(STREET_X + 1.8, 0, g.z + 6), new THREE.Vector3(STREET_X + 1.8, 0, 150)];
    R.len = 0; for (let i = 1; i < R.pts.length; i++) R.len += R.pts[i].distanceTo(R.pts[i - 1]);
    const r = app.eco.raidDone?.(R.value);
    app.ui?.toast(app.t('police.done', { n: R.n, value: Math.round(R.value).toLocaleString() }), R.n ? 'bad' : 'good');
    app.events?.('raidDone', { n: R.n, value: R.value, r });
  }
  _end() { this.R = null; this.car.obj.visible = false; this.light.intensity = 0; this.light.visible = false; }
  state() {
    const eco = this.app.eco, R = this.R;
    return { heat: eco?.heat?.() ?? 0, bribeCost: eco?.bribeCost?.() ?? 0, raid: R ? { phase: R.phase, t: R.t, seized: R.n, value: R.value, cops: R.cops.map(C => ({ phase: C.phase, wp: C.wi, of: C.route.length })) } : null,
      warn: !!eco?.S.heatWarn };
  }
  // fliegende Beweisstücke: an ihrem Fundort speichern (die Razzia beginnt nach dem Laden neu)
  saveItems(list) { const from = new Map((this.R?.cops || []).flatMap(C => C.flying.map(f => [f.it.id, f.from]))); return list.map(s => s.s === 'police' ? { ...s, s: 'free', ref: null, p: (from.get(s.id) || new THREE.Vector3().fromArray(s.p)).toArray().map(v => +v.toFixed(4)) } : s); }
  save() { return null; }
  load() { if (this.app.eco?.S.raid && !this.app.eco.S.raid.done) this.start({ fine: this.app.eco.S.raid.fine }); }   // offene Razzia beginnt neu
  clear() {
    const R = this.R; if (R) { for (const C of R.cops) { for (const f of C.flying) this.app.items.remove(f.it); removePerson(C.w); } this._end(); }
    this.far = 0;
  }
}
