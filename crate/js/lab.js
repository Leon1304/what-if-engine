// Geheimes Labor (crate/LABOR.md): Raum aus lab.glb mit Geheimtür, Stationen aus labkit.glb nach Ausbau, Abläufe mit Minispielen.
// Alles erfunden und abstrakt: Zutaten einlegen (RMB) → Station bedienen (E) / Minispiel → Qualität → Zwischenprodukt → Packtisch → Ware.
// Modul (app.use): init · refresh · update · save/load/clear. Schnittstelle für Laptop/Tests: app.lab.state() · insert · use · press · hold · water
//   Growbox: wächst über Spielzeit (eco.S.time), Pflege-Hinweise (Tropfen) → E gießen = Treffer → Qualität; Ernte (E) ans Trockengestell
//   Reaktor: Zeiger driftet, E/Leertaste gegensteuern, im grünen Bereich halten (30 s) · Presse: Takt (8 Schläge, Ring) · Packtisch: E halten
//   Versteck: Bodenluke; Ware darin gilt bei Razzien als sicher (inStash). Qualität je Zwischenprodukt: this.qual[item.id]
// Koop: Der Host rechnet (Gast-Eingaben laufen über coopsync), der Gast zeigt nur an: update(dt, true) bewegt Teile/HUD ohne Ergebnis.
import * as THREE from 'three';
import * as A from './assets.js';
import { LAB_RECIPES, BATCHES, PRIME_Q, LAB_YIELD, kindOf } from './data.js';
import { restQuat } from './stations.js';
import { itemName } from './interact.js';

const UP = new THREE.Vector3(0, 1, 0), X = new THREE.Vector3(1, 0, 0), Y = UP, Z = new THREE.Vector3(0, 0, 1);
const _v = new THREE.Vector3(), _q = new THREE.Quaternion();
const TYPES = ['growbox', 'dryrack', 'reactor', 'press', 'packtable', 'stash'];
// Ausbau → [Stationsart, Spot, Modell]
const UPS = { growbox1: ['growbox', 'spot_growbox_1'], growbox2: ['growbox', 'spot_growbox_2'], dryrack: ['dryrack', 'spot_dryrack'], reactor: ['reactor', 'spot_reactor'],
  press: ['press', 'spot_press'], packtable: ['packtable', 'spot_packtable'], stash: ['stash', 'spot_stash'] };
const REACT = { dur: 30, lo: .4, hi: .7, push: .11 };      // Reaktor-Minispiel: Dauer, grüner Bereich, Stoß je Tastendruck
const PRESS = { beats: 8, period: 1.5, target: .42 };       // Presse: Schläge, Takt (s), Zielring
const DRY_CAP = 4, CARE = [.14, .34, .54, .74], CARE_WIN = .07;   // Trockengestell-Plätze; Pflege-Zeitpunkte (Anteil der Wachstumszeit) und Fenster
const HOLD = 2.2;                                            // Packtisch: E halten (s)
const wrapY = q => new THREE.Euler().setFromQuaternion(q, 'YXZ').y;
const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const R = LAB_RECIPES || {};

export class Lab {
  constructor() { this.name = 'lab'; this.st = []; this.qual = {}; this.door = { a: 0, open: false, cols: [] }; this.mini = null; this.eHeld = false; this.racks = []; this.fx = []; }
  init(app) {
    this.app = app; this._room();
    app.hooks.push({ owner: 'lab',
      use: ia => this._use(ia), secondary: ia => this._secondary(ia), primary: ia => this._primary(ia),
      key: code => code === 'Space' && this.mini?.type === 'reactor' && this._near(this.mini.st, 3.2) ? (this.press(), true) : false,
      prompt: (ia, P) => this._prompt(ia, P),
    });
    // E halten (Packtisch), Leertaste beim Reaktor nicht springen
    addEventListener('keydown', e => { if (e.code === 'KeyE') this.eHeld = true; if (e.code === 'Space' && this.mini?.type === 'reactor' && this._near(this.mini.st, 3.2) && app.player) app.player.keys.Space = false; });
    addEventListener('keyup', e => { if (e.code === 'KeyE') this.eHeld = false; });
    addEventListener('blur', () => { this.eHeld = false; });
    app.lab = this;
    app.on?.((name, d) => { if (name === 'upgrade' && (d?.id === 'z_lab' || UPS[d?.id])) app.ui?.toast(app.t(d.id === 'z_lab' ? 'lab.toast.room' : 'lab.toast.station', { name: app.t('up.' + d.id) }), 'good'); });
  }

  // ---------- Raum + Geheimtür ----------
  // Nur echte Marken/Kollision aus lab.glb (Anbau an Halle 2). Sichtbar + fest erst mit hall2 UND z_lab (avail()).
  _room() {
    const app = this.app, W = app.world, r = A.tpl('lab');
    const isPart = p => p !== r && !!p.userData?.part;
    this.box = new THREE.Box3();
    if (r) {
      const grp = this.grp = A.staticGroup('lab', isPart); app.scene.add(grp); grp.updateMatrixWorld(true); grp.visible = false;
      const doorNode = A.partNodes('lab').door, inDoor = p => !!doorNode && p === doorNode;
      this.cols = app.phys.addStatic(A.colBoxes(r, r, inDoor), grp, { type: 'wall' });
      for (const [pn, node] of Object.entries(A.partNodes('lab'))) {
        const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
        m.decompose(g.position, g.quaternion, g.scale); grp.add(g); g.userData.rest = g.quaternion.clone(); g.userData.ud = node.userData;
        if (pn === 'door') this.door.obj = g;
      }
      if (doorNode && this.door.obj) {
        const boxes = A.colSplit('lab').parts.door || [];
        this.door.obj.updateMatrixWorld(true);
        this.door.cols = app.phys.addStatic(boxes.length ? boxes : [{ c: [0, 1.1, 0], h: [.6, 1.1, .1], q: [0, 0, 0, 1] }], this.door.obj, { type: 'labdoor', obj: this.door.obj });
      }
      for (const [n, m] of Object.entries(A.marks(r))) if (!W.spots[n]) W.spots[n] = { p: m.p.clone(), q: m.q.clone(), ud: m.ud };
      this.box.setFromObject(grp);
      for (const c of [...this.cols, ...this.door.cols]) c.setEnabled(false);
    } else console.warn('[lab] lab.glb fehlt – Labor nicht verfügbar');
    // Innenraum für „im Labor?“ (Razzia): Raum-Box etwas kleiner, Boden bis 3 m
    this.inner = this.box.clone(); this.inner.min.y = -.2; this.inner.max.y = Math.min(this.inner.max.y, 3.5);
    // Lichter: höchstens 2 echte (Shader bleiben gleich, weil sie gleich zu Beginn entstehen)
    this.lights = [];
    const ls = Object.entries(W.spots).filter(([n]) => /^light_lab/.test(n)).sort((a, b) => +(b[1].ud?.power || 0) - +(a[1].ud?.power || 0)).slice(0, 3);
    for (const [, s] of ls) { const L = new THREE.PointLight(s.ud?.color || '#e8dcff', 0, 9, 1.7); L.position.copy(s.p); L.visible = false; L.userData.on = s.ud?.power ? 6 * Math.min(3, +s.ud.power / 60) : 12; app.scene.add(L); this.lights.push(L); }
    this.door.rest = this.door.obj?.quaternion.clone();
    // Drehachse in Blender-Achsen (z = senkrecht), Ersatztür dreht um y
    const da = this.door.obj?.userData.ud?.axis; this.door.axis = da === 'x' ? X : da === 'y' ? Z : Y;
    this.door.ang = +(this.door.obj?.userData.ud?.open ?? -1.65) * (da === 'y' ? -1 : 1);
  }
  // Labor da? (lab.glb geladen, Halle 2 und Laborraum gekauft)
  avail() { const e = this.app.eco; return !!this.grp && !!e?.has('hall2') && !!e?.has('z_lab'); }
  doorOpen() { return this.avail() && this.door.a > .25; }
  setDoor(open) {
    const app = this.app; if (!this.door.obj) return false;
    if (open && !this.avail()) return false;
    if (this.door.open === open) return true;
    this.door.open = open; app.audio?.play('secret_door');
    if (open) for (const c of this.door.cols) c.setEnabled(false);
    app.events?.('labDoor', { open }); return true;
  }
  // Punkt im Laborraum?
  inLab(p) { return this.avail() && !!this.inner && this.inner.containsPoint(p); }

  // ---------- Stationen aufstellen ----------
  refresh() {
    const app = this.app, eco = app.eco; if (!eco) return;
    const on = this.avail();
    if (this.grp && this.shown !== on) {   // Raum zeigen/verstecken samt Kollision
      this.shown = on; this.grp.visible = on;
      for (const c of this.cols || []) c.setEnabled(on);
      if (!on) { this.door.open = false; this.door.a = 0; this._doorPose(); }
      for (const c of this.door.cols) c.setEnabled(on && !this.door.open);
    }
    for (const L of this.lights) { L.intensity = on ? L.userData.on : 0; L.userData.want = !!on; }   // sichtbar nur in der Nähe (_lightLod)
    this._lightLod();
    for (const [id, [type, spot]] of Object.entries(UPS)) if (on && eco.has(id) && !this.st.find(s => s.spot === spot)) this._place(type, spot);
    if (on) for (const n of ['spot_lab_rack_1', 'spot_lab_rack_2']) if (app.world.spots[n] && !this.racks.find(s => s.spot === n)) {
      const st = app.world.place('xshelf', 'p_rack', n); if (st) this.racks.push(st);
    }
    app.zones?.dirty?.();
  }
  _place(type, spot) {
    const app = this.app, W = app.world, sp = W.spots[spot]; if (!sp) return null;
    const name = 'p_' + type, r = A.tpl(name);
    let obj, parts = {}, marks;
    if (r) {
      r.traverse(o => { if (o !== r && o.userData?.stage != null && !o.userData.part) o.userData.part = 'stage_' + o.userData.stage; });   // Wachstumsstufen einzeln schaltbar
      obj = W._meshOf(name) || new THREE.Group(); parts = buildParts(r, obj); marks = A.marks(r);
    }
    else { const f = fbStation(type); obj = f.obj; parts = f.parts; marks = f.marks; }
    obj.position.copy(sp.p); obj.quaternion.copy(sp.q); app.scene.add(obj); obj.updateMatrixWorld(true);
    const st = { type, name, spot, obj, parts, marks, idx: this.st.filter(s => s.type === type).length, cols: [] };
    // Kollision: Körper fest, bewegliche Teile (Luke, Deckel, Stempel) eigene Quader am Teil (Luke: aus, solange offen)
    st.partCols = {};
    if (r) {
      const sp2 = A.colSplit(name); st.cols = app.phys.addStatic(sp2.body, obj, st);
      for (const [pn, boxes] of Object.entries(sp2.parts)) { const g = parts[pn]; if (!g || !boxes.length) continue; g.updateMatrixWorld(true); const c = app.phys.addStatic(boxes, g, st); st.partCols[pn] = c; st.cols.push(...c); }
    } else st.cols = app.phys.addStatic(fbBoxes(type), obj, st);
    W.stations.push(st); (W.byType[type] ||= []).push(st);
    st.S = this._fresh(type); st.vis = []; this.st.push(st);
    if (type === 'growbox') this._plants(st);
    if (type === 'stash') st.S.open = false;
    return st;
  }
  _fresh(type) {
    if (type === 'growbox') return { load: {}, phase: 'idle', t0: 0, care: [], q: 0 };
    if (type === 'dryrack') return { batches: [] };
    if (type === 'stash') return { open: false, a: 0 };
    return { load: {}, phase: 'idle', q: 0 };
  }
  // Pflanzen der Growbox: Teile plant_0..3 mit Stufen stage_0..3 (Teil oder Kind), sonst Ersatz
  _plants(st) {
    st.plants = [];
    for (let i = 0; i < 4; i++) {
      const pg = st.parts['plant_' + i]; if (!pg) continue;
      const stages = [];
      for (let k = 0; k < 4; k++) stages.push(st.parts['plant_' + i + '/stage_' + k] || pg.getObjectByName?.('stage_' + k) || null);
      const drop = new THREE.Sprite(new THREE.SpriteMaterial({ map: dropTex(), transparent: true, depthTest: true })); drop.scale.set(.16, .2, 1); drop.position.set(0, .9, 0); drop.visible = false; drop.renderOrder = 3; pg.add(drop);
      st.plants.push({ g: pg, stages, drop });
    }
  }
  _unplace(st) {
    const W = this.app.world; this._clearVis(st);
    st.obj.parent?.remove(st.obj); this.app.phys.removeColliders(st.cols);
    W.stations = W.stations.filter(s => s !== st); if (W.byType[st.type]) W.byType[st.type] = W.byType[st.type].filter(s => s !== st);
  }
  byType(type) { return this.st.filter(s => s.type === type); }

  // ---------- Bedienung ----------
  _labSt(ia) { const o = ia.target?.owner; return o && this.st.includes(o) ? o : null; }
  _near(st, d = 3) { return !!st && this.app.player.pos.distanceTo(_v.copy(st.obj.position).setY(this.app.player.pos.y)) < d; }
  // benötigte Zutaten: {key: Anzahl}; Packtisch: ein beliebiges Zwischenprodukt (b:*) + Verpackung
  needs(st) {
    const rc = R[st.type]; if (!rc?.in) return {};
    const out = {}, L = st.S.load || {};
    for (const [k, n] of Object.entries(rc.in)) {
      if (k === 'b:*') { const have = Object.keys(L).find(x => x.startsWith('b:')); out[have || 'b:*'] = n - (have ? L[have] : 0); }
      else out[k] = n - (L[k] || 0);
    }
    for (const k of Object.keys(out)) if (out[k] <= 0) delete out[k];
    return out;
  }
  accepts(st, key) {
    if (!st.S.load || st.S.phase !== 'idle') return false;
    const need = this.needs(st); return (need[key] || 0) > 0 || (key.startsWith('b:') && (need['b:*'] || 0) > 0);
  }
  ready(st) { return !!st.S.load && Object.keys(R[st.type]?.in || {}).length > 0 && !Object.keys(this.needs(st)).length; }
  // Ware in die Station legen (RMB). it = Teil in der Hand oder frei; gibt true zurück, wenn genommen
  insert(st, it) {
    if (!st || !it || !this.accepts(st, it.key)) return false;
    const ia = this.app.interact; if (ia.hand.includes(it)) ia._fromHand(it);
    const L = st.S.load; L[it.key] = (L[it.key] || 0) + 1;
    if (it.key.startsWith('b:')) st.S.q = this.qual[it.id] ?? .6;
    delete this.qual[it.id]; this.app.items.remove(it);
    this._loadVis(st); this.app.audio?.play('put');
    if (this.ready(st)) this.app.ui?.toast(this.app.t('lab.toast.ready', { name: this.app.t('lab.st.' + st.type) }), 'info');
    this.app.events?.('labInsert', { type: st.type, key: it.key });
    return true;
  }
  // eingelegte Zutaten zurück (LMB bei stehender Station) → in die Hand bzw. vor die Station
  takeBack(st) {
    const L = st.S.load; if (!L || st.S.phase !== 'idle') return false;
    const k = Object.keys(L).find(x => L[x] > 0); if (!k) return false;
    L[k]--; if (!L[k]) delete L[k];
    const it = this.app.items.create(k); if (k.startsWith('b:')) this.qual[it.id] = st.S.q;
    if (!this.app.interact.take(it)) this._out(st, it, 0);
    this._loadVis(st); return true;
  }
  _secondary(ia) {
    const st = this._labSt(ia), h = ia.handKind(); if (!st || !h || ia.carry) return false;
    if (st.type === 'stash' || st.type === 'dryrack') return false;
    if (!this.accepts(st, h.key)) {
      if (st.S.phase !== 'idle') { this.app.ui?.toast(this.app.t('lab.toast.busy'), 'bad'); this.app.audio?.play('deny'); return true; }
      if (kindOf(h.key).lab) { this.app.ui?.toast(this.app.t('lab.toast.wrong'), 'bad'); this.app.audio?.play('deny'); return true; }
      return false;
    }
    this.insert(st, h); return true;
  }
  _primary(ia) {
    const st = this._labSt(ia); if (!st || ia.carry || ia.tItem()) return false;
    if (st.S.load && st.S.phase === 'idle' && Object.keys(st.S.load).length) return this.takeBack(st);
    return false;
  }
  _use(ia) {
    const o = ia.target?.owner;
    if (o?.type === 'labdoor') { if (!this.avail()) return false; this.setDoor(!this.door.open); return true; }
    const st = this._labSt(ia); if (!st) return false;
    this.use(st); return true;
  }
  // E an einer Station (auch Tests): starten, gießen, ernten, Takt, Luke
  use(st) {
    const app = this.app, t = app.t, S = st.S, now = app.eco.S.time;
    if (st.type === 'stash') { S.open = !S.open; app.audio?.play('lid'); return { ok: true, open: S.open }; }
    if (st.type === 'growbox') {
      if (S.phase === 'grow') { const r = this.water(st); if (!r.ok) app.ui?.toast(t('lab.toast.noWater'), ''); return r; }
      if (S.phase === 'ready') return this.harvest(st);
    }
    if (st.type === 'dryrack') { app.ui?.toast(t('lab.toast.dry', { n: S.batches.length }), 'info'); return { ok: false, err: 'auto' }; }
    if (this.mini?.st === st) { if (st.type === 'press' || st.type === 'reactor') { this.press(); return { ok: true }; } }
    if (S.phase !== 'idle') return { ok: false, err: 'busy' };
    if (!this.ready(st)) { app.ui?.toast(t('lab.toast.missing', { list: this._needText(st) }), 'bad'); app.audio?.play('deny'); return { ok: false, err: 'missing' }; }
    if (this.mini && st.type !== 'growbox' && st.type !== 'packtable') { app.ui?.toast(t('lab.toast.oneMini'), 'bad'); return { ok: false, err: 'mini' }; }
    if (st.type === 'packtable') { app.ui?.toast(t('lab.toast.hold'), 'info'); return { ok: false, err: 'hold' }; }
    return this.start(st);
  }
  start(st) {
    const app = this.app, S = st.S, now = app.eco.S.time;
    if (S.phase !== 'idle' || !this.ready(st)) return { ok: false };
    S.used = { ...S.load }; S.load = {}; this._loadVis(st);
    if (st.type === 'growbox') {
      const dur = R.growbox?.dur || 240;
      S.phase = 'grow'; S.t0 = now; S.dur = dur;
      S.care = CARE.map((f, i) => ({ at: now + f * dur, plant: (i * 3 + Math.floor(now)) % 4, hit: false }));
      app.audio?.play('water'); app.events?.('labStart', { type: 'growbox' });
      return { ok: true };
    }
    if (st.type === 'reactor') {
      let g = st.marks.m_gauge?.ud?.green; if (typeof g === 'string') { try { g = JSON.parse(g); } catch (e) { g = null; } }   // grüner Bereich der Skala (Modell)
      const [lo, hi] = Array.isArray(g) && g.length === 2 ? g.map(Number) : [REACT.lo, REACT.hi];
      S.phase = 'run'; this.mini = { type: 'reactor', st, t: 0, v: (lo + hi) / 2, vel: 0, green: 0, vent: 0, n: 0, lo, hi }; app.audio?.play('valve');
    }
    else if (st.type === 'press') { S.phase = 'run'; this.mini = { type: 'press', st, t: 0, beat: 0, score: 0, judged: false, hit: -1, ram: 0 }; app.audio?.play('click'); }
    app.events?.('labStart', { type: st.type });
    return { ok: true };
  }
  // Pflege (Growbox): offenes Tropfen-Fenster → Treffer
  water(st) {
    const S = st.S, now = this.app.eco.S.time; if (S.phase !== 'grow') return { ok: false };
    const c = S.care.find(c => !c.hit && now >= c.at && now <= c.at + CARE_WIN * S.dur);
    if (!c) return { ok: false, err: 'early' };
    c.hit = true; this.app.audio?.play('water');
    const pl = st.plants?.[c.plant]; if (pl) this.app.fx?.emit('puff', pl.g.getWorldPosition(new THREE.Vector3()).add(new THREE.Vector3(0, .3, 0)), { col: [.6, .75, .9], s0: .05, s1: .3, life: 1.2, a: .2 });
    this.app.events?.('labWater', { hits: S.care.filter(x => x.hit).length });
    return { ok: true, hits: S.care.filter(x => x.hit).length };
  }
  careQ(S) { const n = S.care?.length || 4; return .45 + .55 * (S.care || []).filter(c => c.hit).length / n; }
  harvest(st) {
    const app = this.app, S = st.S;
    if (S.phase !== 'ready') return { ok: false };
    const rack = this.byType('dryrack').find(d => d.S.batches.length < DRY_CAP);
    if (!rack) { app.ui?.toast(app.t(this.byType('dryrack').length ? 'lab.toast.dryFull' : 'lab.toast.noDry'), 'bad'); app.audio?.play('deny'); return { ok: false, err: 'dryrack' }; }
    const q = this.careQ(S);
    rack.S.batches.push({ t0: app.eco.S.time, q: +q.toFixed(3), n: R.growbox?.yield || R.dryrack?.yield || 4 });   // ein Bündel je Pflanze
    Object.assign(S, this._fresh('growbox')); this._growVis(st, 0);
    app.audio?.play('rattle', { vol: .5 }); app.ui?.toast(app.t('lab.toast.harvest', { q: Math.round(q * 100) }), 'good');
    this._dryVis(rack); app.events?.('labHarvest', { q });
    return { ok: true, q };
  }
  // Minispiel-Eingabe (E/Leertaste). Koop-Gast: gewertet wird mit seiner Minispiel-Zeit (mt, was er gesehen hat), wenn sie plausibel ist
  press() {
    const M = this.mini; if (!M) return false;
    const mt = this.app.coop?.acting?.mt, t = Number.isFinite(mt) && Math.abs(mt - M.t) < .8 && Math.floor(mt / PRESS.period) === M.beat ? mt : M.t;
    if (M.type === 'reactor') { M.vel -= REACT.push * 6; M.n++; this.app.audio?.play('valve', { vol: .4 }); return true; }
    if (M.type === 'press') {
      if (M.judged) return false;
      const ring = 1 - (t % PRESS.period) / PRESS.period, d = Math.abs(ring - PRESS.target);
      M.judged = true; const s = d < .07 ? 1 : d < .15 ? .5 : 0; M.score += s; M.hit = s; M.ram = 1;
      this.app.audio?.play('pill_press'); return true;
    }
    return false;
  }
  _needText(st) { const t = this.app.t; return Object.entries(this.needs(st)).map(([k, n]) => n + '× ' + (k === 'b:*' ? t('lab.anyBatch') : itemName(t, { key: k, mods: [] }))).join(', '); }

  // ---------- Ergebnis ----------
  _outPose(st, i = 0) {
    const m = this.app.world.markWorld(st, st.marks.m_out ? 'm_out' : 'm_in');
    if (!st.marks.m_out && !st.marks.m_in) m.p.copy(st.obj.position).add(new THREE.Vector3(0, 1, .6).applyQuaternion(st.obj.quaternion));
    m.p.add(new THREE.Vector3(((i % 3) - 1) * .09, .04 + Math.floor(i / 3) * .05, ((i % 2) - .5) * .06).applyQuaternion(m.q));
    return m;
  }
  _out(st, it, i = 0) {
    const m = this._outPose(st, i), yaw = new THREE.Euler().setFromQuaternion(m.q, 'YXZ').y + (Math.random() - .5) * .4, q = restQuat(it.key, yaw);
    const p = m.p.clone().addScaledVector(UP, it.K.size.y / 2 + .02).sub(it.K.center.clone().applyQuaternion(q));
    for (let k = 0; k < 10 && this.app.phys.overlaps(it.K.boxes, p, q); k++) p.y += .04;
    this.app.items.free(it, p, q); return it;
  }
  _finish(st, key, q, n = 1) {
    const app = this.app; let it;
    for (let i = 0; i < n; i++) { it = app.items.create(key); this.qual[it.id] = +q.toFixed(3); this._out(st, it, i); }
    app.eco.noteLab?.(st.type); app.audio?.play('done');
    app.ui?.toast(app.t('lab.toast.done', { name: itemName(app.t, it), q: Math.round(q * 100) }), 'good');
    app.events?.('labDone', { type: st.type, key, q, id: it.id });
    return it;
  }
  _pack(st) {
    const app = this.app, S = st.S, b = Object.keys(S.used || {}).find(k => k.startsWith('b:')); if (!b) return;
    const q = S.q ?? .6, out = app.eco.labResult?.('packtable', q, b) || ('d:' + (BATCHES?.[b.slice(2)]?.ware || b.slice(2)) + (q >= (PRIME_Q ?? .8) ? '_p' : ''));
    const n = app.eco.packYield?.() || LAB_YIELD || 5, its = [];
    for (let i = 0; i < n; i++) { const it = app.items.create(out); this._out(st, it, i); its.push(it.id); }
    app.eco.noteLab?.('packtable'); app.audio?.play('done'); app.audio?.play('rattle', { vol: .6 });
    app.ui?.toast(app.t('lab.toast.packed', { n, name: itemName(app.t, { key: out, mods: [] }) }), 'good');
    Object.assign(S, this._fresh('packtable'), { prog: 0 }); this._loadVis(st);
    app.events?.('labPacked', { key: out, n, ids: its });
  }

  // ---------- pro Bild ----------
  // Lampen kosten in jedem Shader Zeit: Laborlampen nur, wenn die Kamera im/am Labor ist (aus = unsichtbar).
  // three.js hält beide Shader-Varianten im Cache – Umschalten kostet nach dem ersten Mal fast nichts.
  _lightLod() {
    const near = !!this.inner && (this._lb ||= new THREE.Box3()).copy(this.inner).expandByScalar(7).containsPoint(this.app.camera.position);
    for (const L of this.lights) L.visible = !!L.userData.want && near;
  }
  // view = Koop-Gast: nur Darstellung (Zustand kommt vom Host)
  update(dt, view = false) {
    const app = this.app, eco = app.eco; if (!eco) return;
    const now = eco.S.time;
    this._lightLod();
    this._doorStep(dt);
    for (const st of this.st) {
      const S = st.S;
      if (st.type === 'growbox' && S.phase === 'grow') {
        const k = clamp((now - S.t0) / S.dur, 0, 1); this._growVis(st, k);
        for (const [i, pl] of (st.plants || []).entries()) pl.drop.visible = S.care.some(c => c.plant === i && !c.hit && now >= c.at && now <= c.at + CARE_WIN * S.dur);
        if (k >= 1 && !view) { S.phase = 'ready'; for (const pl of st.plants || []) pl.drop.visible = false; eco.noteLab?.('growbox'); app.audio?.play('done'); app.ui?.toast(app.t('lab.toast.grown'), 'good'); app.events?.('labGrown', {}); }
      }
      if (st.type === 'dryrack' && S.batches.length) {
        const dur = R.dryrack?.dur || 60;
        if (!view) for (const b of [...S.batches]) if (now - b.t0 >= dur) { S.batches.splice(S.batches.indexOf(b), 1); this._finish(st, eco.labResult?.('dryrack', b.q) || R.dryrack?.out || 'b:haze', b.q, b.n || 1); this._dryVis(st); }
        this._dryVis(st, now);
      }
      if (st.type === 'stash') { S.a += ((S.open ? 1 : 0) - S.a) * Math.min(1, dt * 5); const h = st.parts.hatch; if (h) rot(h, ease(S.a) * angOf(h, -1.75), X); for (const c of st.partCols?.hatch || []) if (c.isEnabled() !== S.a < .08) c.setEnabled(S.a < .08); }
      if (st.type === 'packtable' && this.ready(st) && !view) {
        const looking = app.interact?.target?.owner === st && app.player.locked !== false;
        if (this.eHeld && looking || st.S.autoHold || app.coop?.sync?.holding(st)) { S.prog = (S.prog || 0) + dt / HOLD; if (Math.random() < dt * 6) app.audio?.play('pick', { vol: .25 }); if (S.prog >= 1) { S.used = { ...S.load }; S.load = {}; this._pack(st); } }
        else S.prog = Math.max(0, (S.prog || 0) - dt * .5);
      }
    }
    this._mini(dt, view);
    this._hud();
  }
  // Pause/Menü/Laptop: update() läuft nicht (bzw. ohne HUD) → Minispiel-Anzeige ausblenden, sonst bliebe sie über dem Menü stehen
  frame() { if (this.hudEl && this.hudEl.style.display !== 'none' && this.app.ui?.mode !== 'play') this.hudEl.style.display = 'none'; }
  _doorStep(dt) {
    const D = this.door; if (!D.obj) return;
    const want = D.open ? 1 : 0, a0 = D.a; D.a += (want - D.a) * Math.min(1, dt * 3.2); if (Math.abs(want - D.a) < .002) D.a = want;
    if (a0 !== D.a) this._doorPose();
    if (!D.open && D.a < .03 && D.cols[0] && !D.cols[0].isEnabled()) for (const c of D.cols) c.setEnabled(true);
  }
  _doorPose() { const D = this.door; D.obj.quaternion.copy(D.rest || new THREE.Quaternion()).multiply(_q.setFromAxisAngle(D.axis || Y, ease(D.a) * (D.ang ?? -1.65))); }
  _mini(dt, view = false) {
    const M = this.mini; if (!M) return;
    const app = this.app, st = M.st; M.t += dt;
    if (view) {   // Koop-Gast: Zeiger/Stempel nach dem Stand vom Host
      if (M.type === 'reactor') { const nd = st.parts.gauge_needle; if (nd) rot(nd, -M.v * +(nd.userData.ud?.sweep ?? 2.4), Z); const vv = st.parts.valve; if (vv) rot(vv, M.n * .6, Z); }
      else { M.ram = Math.max(0, M.ram - dt * 3.5); const ram = st.parts.ram; if (ram) { const tr = +(ram.userData.ud?.travel ?? -.18); ram.position.copy(ram.userData.restP).addScaledVector(axisOf(ram, Y).clone().applyQuaternion(ram.userData.rest), ease(M.ram) * tr * sgnOf(ram)); } const lv = st.parts.lever; if (lv) rot(lv, ease(M.ram) * angOf(lv, .8), X); }
      return;
    }
    if (M.type === 'reactor') {
      // Druck steigt, schwankt; Tastendruck senkt ihn (weich über vel)
      const drift = .045 + .03 * Math.sin(M.t * .7) + .025 * Math.sin(M.t * 2.3 + 1);
      M.vel += drift * dt * 6; M.vel *= Math.exp(-dt * 3); M.v = clamp(M.v + M.vel * dt, 0, 1.02);
      if (M.v >= 1) { M.v = .8; M.vel = 0; M.vent++; app.audio?.play('hiss'); this._steam(st, 1); }
      if (M.v >= M.lo && M.v <= M.hi) M.green += dt;
      const nd = st.parts.gauge_needle; if (nd) rot(nd, -M.v * +(nd.userData.ud?.sweep ?? 2.4), Z);
      const lid = st.parts.lid; if (lid) lid.position.copy(lid.userData.restP).addScaledVector(UP, Math.max(0, M.v - .85) * .03 * Math.sin(M.t * 40));
      const vv = st.parts.valve; if (vv) rot(vv, M.n * .6, Z);
      if (Math.random() < dt * 3) this._steam(st, .2);
      if ((M.bub = (M.bub || 0) - dt) <= 0) { M.bub = .7 + Math.random() * .5; app.audio?.play('bubble', { vol: .5 }); }
      if (M.t >= REACT.dur) { const q = clamp(M.green / REACT.dur, 0, 1); this.mini = null; st.S.phase = 'idle'; st.S.used = null; this._finish(st, app.eco.labResult?.('reactor', q) || 'b:ice', q); this._steam(st, 1.5); app.audio?.play('hiss'); }
    } else if (M.type === 'press') {
      const b = Math.floor(M.t / PRESS.period);
      if (b !== M.beat) { if (!M.judged) M.hit = 0; M.beat = b; M.judged = false; }
      M.ram = Math.max(0, M.ram - dt * 3.5);
      const ram = st.parts.ram; if (ram) { const tr = +(ram.userData.ud?.travel ?? -.18); ram.position.copy(ram.userData.restP).addScaledVector(axisOf(ram, Y).clone().applyQuaternion(ram.userData.rest), ease(M.ram) * tr * sgnOf(ram)); }
      const lv = st.parts.lever; if (lv) rot(lv, ease(M.ram) * angOf(lv, .8), X);
      if (M.beat >= PRESS.beats) { const q = clamp(M.score / PRESS.beats, 0, 1); this.mini = null; st.S.phase = 'idle'; st.S.used = null; this._finish(st, app.eco.labResult?.('press', q) || 'b:pills', q); }
    }
  }
  _steam(st, amount) {
    const m = this.app.world.markWorld(st, st.marks.m_steam ? 'm_steam' : st.parts.lid ? 'm_in' : 'm_out').p;
    if (!st.marks.m_steam && !st.marks.m_in) m.copy(st.obj.position).setY(1.4);
    for (let i = 0; i < Math.ceil(amount * 4); i++) this.app.fx?.emit('puff', m, { v: [(Math.random() - .5) * .3, .8 + Math.random() * .6, (Math.random() - .5) * .3], col: [.85, .88, .92], s0: .1, s1: .6 + amount * .4, life: 1.6, a: .18 });
  }

  // ---------- Darstellung ----------
  _clearVis(st) { for (const m of st.vis || []) { m.parent?.remove(m); m.userData.mat?.dispose(); } st.vis = []; }
  // eingelegte Zutaten sichtbar auf/in der Station (an m_in nebeneinander)
  _loadVis(st) {
    this._clearVis(st); const L = st.S.load || {}; let i = 0;
    const mn = ['m_in', 'm_water', 'm_out'].find(n => st.marks[n]), base = this.app.world.markWorld(st, mn || 'm_in');
    if (!mn) base.p.copy(st.obj.position).add(new THREE.Vector3(0, 1, 0));
    for (const [k, n] of Object.entries(L)) for (let j = 0; j < n; j++, i++) {
      const K = A.kind(k), m = A.kindMesh(K), q = restQuat(k, 0);
      m.quaternion.copy(st.obj.quaternion).multiply(q);
      m.position.copy(base.p).add(new THREE.Vector3((i % 3 - 1) * .22, 0, Math.floor(i / 3) * .2 - .1).applyQuaternion(st.obj.quaternion)).sub(K.center.clone().applyQuaternion(m.quaternion)).addScaledVector(UP, K.size.y / 2 + .01);
      this.app.scene.add(m); st.vis.push(m);
    }
  }
  // Wachstum: Stufe = floor(k·4), innerhalb der Stufe leicht wachsen
  _growVis(st, k) {
    const s = Math.min(3, Math.floor(k * 4)), f = k * 4 - s;
    for (const pl of st.plants || []) {
      const grown = st.S.phase !== 'idle';
      pl.stages.forEach((g, j) => { if (!g) return; g.visible = grown && j === s; if (j === s) g.scale.setScalar(.82 + .18 * (s === 3 && k >= 1 ? 1 : f)); });
      if (!pl.stages.some(Boolean)) { pl.g.visible = grown; pl.g.scale.setScalar(.15 + .85 * k); }
    }
  }
  // Trockengestell: Bündel hängen, werden mit der Zeit braun
  _dryVis(st, now = this.app.eco.S.time) {
    const B = st.S.batches, dur = R.dryrack?.dur || 60; st.vis ||= [];
    while (st.vis.length < B.length) {   // je Ernte ein Boden mit n Bündeln (1 je Pflanze); Kegel-Geometrie geteilt, Farbe je Boden (Material wird beim Abbau freigegeben)
      const g = new THREE.Group(), mat = new THREE.MeshStandardMaterial({ color: 0x5f9b3c, roughness: .85 });
      for (let j = 0; j < 4; j++) { const c = new THREE.Mesh(bundleGeo(), mat); c.rotation.z = Math.PI / 2; c.position.set((j - 1.5) * .3, .08, (j % 2 - .5) * .12); c.castShadow = true; g.add(c); }
      g.userData.mat = mat; this.app.scene.add(g); st.vis.push(g);
    }
    while (st.vis.length > B.length) { const m = st.vis.pop(); m.parent?.remove(m); m.userData.mat?.dispose(); }
    const top = this.app.world.markWorld(st, st.marks.m_in ? 'm_in' : 'm_out');
    if (!st.marks.m_in && !st.marks.m_out) top.p.copy(st.obj.position).setY(1.5);
    B.forEach((b, i) => {
      const g = st.vis[i], k = clamp((now - b.t0) / dur, 0, 1), tn = 'm_tray_' + (DRY_CAP - 1 - i);
      g.quaternion.copy(st.obj.quaternion);
      if (st.marks[tn]) g.position.copy(this.app.world.markWorld(st, tn).p);
      else g.position.copy(top.p).add(new THREE.Vector3(0, -.3 * i, 0));
      g.children.forEach((c, j) => { c.visible = j < (b.n || 4); });
      g.userData.mat.color.setRGB(.37 + .2 * k, .6 - .22 * k, .24 - .08 * k);
    });
  }

  // HUD der Minispiele (eigenes DOM-Element, nur in der Nähe)
  _hud() {
    let el = this.hudEl;
    const M = this.mini, pk = this.st.find(s => s.type === 'packtable' && (s.S.prog || 0) > 0 && this.ready(s));
    const show = this.app.ui?.mode === 'play' && ((M && this._near(M.st, 5)) || (pk && this._near(pk, 4)));   // nicht über Pause/Menü/Laptop
    if (!show) { if (el) el.style.display = 'none'; return; }
    if (!el) {
      el = this.hudEl = document.createElement('div'); el.id = 'labhud';
      el.style.cssText = 'position:fixed;left:50%;bottom:150px;transform:translateX(-50%);min-width:300px;padding:12px 16px;border-radius:12px;background:rgba(18,20,24,.86);color:#f2efe6;font:600 15px "Barlow Condensed",Arial,sans-serif;z-index:30;pointer-events:none;text-align:center;letter-spacing:.02em;box-shadow:0 6px 24px rgba(0,0,0,.35)';
      document.body.appendChild(el);
    }
    el.style.display = 'block';
    const t = this.app.t;
    if (M?.type === 'reactor') {
      const left = Math.max(0, REACT.dur - M.t), q = Math.round(M.green / Math.max(1, M.t) * 100);
      el.innerHTML = `<div style="font-size:18px;margin-bottom:6px">${t('lab.mini.reactor')}</div>`
        + `<div style="position:relative;height:22px;border-radius:6px;background:#3a2020;overflow:hidden">`
        + `<div style="position:absolute;left:${M.lo * 100}%;width:${(M.hi - M.lo) * 100}%;top:0;bottom:0;background:#2f7d45"></div>`
        + `<div style="position:absolute;left:calc(${clamp(M.v, 0, 1) * 100}% - 3px);width:6px;top:-2px;bottom:-2px;background:#ffd34d;box-shadow:0 0 6px #ffd34d"></div></div>`
        + `<div style="margin-top:6px;opacity:.9">${t('lab.mini.reactorHelp')} · ${Math.ceil(left)} s · ${t('lab.mini.q', { n: q })}</div>`;
    } else if (M?.type === 'press') {
      const ring = 1 - (M.t % PRESS.period) / PRESS.period, R0 = 56, beat = Math.min(M.beat + 1, PRESS.beats);
      const col = M.hit === 1 ? '#5fd17a' : M.hit === .5 ? '#ffd34d' : M.hit === 0 ? '#e5544a' : '#cfd3d8';
      el.innerHTML = `<div style="font-size:18px;margin-bottom:4px">${t('lab.mini.press')} · ${beat}/${PRESS.beats}</div>`
        + `<svg width="120" height="120" viewBox="-60 -60 120 120"><circle r="${R0 * PRESS.target}" fill="none" stroke="#2f7d45" stroke-width="8"/>`
        + `<circle r="${Math.max(2, R0 * ring)}" fill="none" stroke="${col}" stroke-width="4"/></svg>`
        + `<div style="opacity:.9">${t('lab.mini.pressHelp')} · ${t('lab.mini.q', { n: Math.round(M.score / Math.max(1, M.beat) * 100) })}</div>`;
    } else if (pk) {
      el.innerHTML = `<div style="font-size:18px;margin-bottom:6px">${t('lab.mini.pack')}</div><div style="height:14px;border-radius:7px;background:#333;overflow:hidden"><div style="height:100%;width:${Math.round(clamp(pk.S.prog, 0, 1) * 100)}%;background:#e0b040"></div></div>`;
    }
  }

  // ---------- Hinweiszeile ----------
  _prompt(ia, P) {
    const t = this.app.t, o = ia.target?.owner, eco = this.app.eco;
    if (o?.type === 'labdoor') {
      if (!this.avail()) { P.title = t('lab.door.shelf'); return true; }
      P.title = t('lab.door'); P.sub = t(this.door.open ? 'lab.door.isOpen' : 'lab.door.isClosed'); P.keys.push(['E', t(this.door.open ? 'lab.key.close' : 'lab.key.open')]); return true;
    }
    const st = this._labSt(ia); if (!st) return false;
    const S = st.S, now = eco.S.time, h = ia.handKind();
    P.title = t('lab.st.' + st.type);
    if (st.type === 'stash') { P.sub = t(S.open ? 'lab.stash.open' : 'lab.stash.closed'); P.keys.push(['E', t(S.open ? 'lab.key.close' : 'lab.key.open')]); return false; }
    if (st.type === 'dryrack') { P.sub = S.batches.length ? t('lab.dry.n', { n: S.batches.length, cap: DRY_CAP, s: Math.ceil(Math.max(0, (R.dryrack?.dur || 60) - (now - Math.min(...S.batches.map(b => b.t0))))) }) : t('lab.dry.empty'); return true; }
    if (st.type === 'growbox' && S.phase === 'grow') {
      const k = clamp((now - S.t0) / S.dur, 0, 1), care = S.care.some(c => !c.hit && now >= c.at && now <= c.at + CARE_WIN * S.dur);
      P.sub = t('lab.grow', { n: Math.round(k * 100), s: Math.min(4, Math.floor(k * 4) + 1), h: S.care.filter(c => c.hit).length }); if (care) P.keys.push(['E', t('lab.key.water')]);
      return true;
    }
    if (st.type === 'growbox' && S.phase === 'ready') { P.sub = t('lab.grow.ready', { q: Math.round(this.careQ(S) * 100) }); P.keys.push(['E', t('lab.key.harvest')]); return true; }
    if (this.mini?.st === st) { P.sub = t('lab.running'); P.keys.push(['E', t(st.type === 'reactor' ? 'lab.key.vent' : 'lab.key.beat')]); return true; }
    const need = this.needs(st);
    P.sub = Object.keys(need).length ? t('lab.needs', { list: this._needText(st) }) : t('lab.ready');
    P.list = Object.entries(S.load || {}).map(([k, n]) => n + '× ' + itemName(t, { key: k, mods: [] }));
    if (h && this.accepts(st, h.key)) P.keys.push(['RMB', t('lab.key.insert')]);
    if (!Object.keys(need).length) P.keys.push(['E', t(st.type === 'packtable' ? 'lab.key.hold' : 'lab.key.start')]);
    if (Object.keys(S.load || {}).length && !h) P.keys.push(['LMB', t('lab.key.takeBack')]);
    return false;
  }

  // ---------- Versteck ----------
  stashBoxes() {
    return this.byType('stash').map(st => {
      const mn = ['m_inside', 'm_in', 'm_stash', 'm_out'].find(n => st.marks[n]), m = this.app.world.markWorld(st, mn || 'm_in');
      if (!mn) m.p.copy(st.obj.position);
      const ud = st.marks[mn]?.ud || {}, w = +(ud.w || .9), d = +(ud.d || .7), h = +(ud.h || .6);
      return { p: m.p, q: m.q, h: new THREE.Vector3(w / 2 + .08, h / 2 + .25, d / 2 + .08), c: m.p.clone().add(new THREE.Vector3(0, h / 2 - .2, 0)) };
    });
  }
  inStash(p) {
    for (const B of this.stashBoxes()) { const l = p.clone().sub(B.c).applyQuaternion(B.q.clone().invert()); if (Math.abs(l.x) <= B.h.x && Math.abs(l.y) <= B.h.y && Math.abs(l.z) <= B.h.z) return true; }
    return false;
  }

  // ---------- Schnittstelle (Laptop, Tests) ----------
  state() {
    const eco = this.app.eco, now = eco?.S.time || 0;
    return {
      room: this.avail(), door: this.door.open, model: !!A.tpl('lab'),
      stations: this.st.map(st => {
        const S = st.S, o = { type: st.type, spot: st.spot };
        if (st.type === 'growbox') Object.assign(o, { phase: S.phase, load: { ...S.load }, progress: S.phase === 'grow' ? clamp((now - S.t0) / S.dur, 0, 1) : S.phase === 'ready' ? 1 : 0, care: S.care.filter(c => c.hit).length, careOpen: S.phase === 'grow' && S.care.some(c => !c.hit && now >= c.at && now <= c.at + CARE_WIN * S.dur), q: S.phase === 'idle' ? null : this.careQ(S) });
        else if (st.type === 'dryrack') Object.assign(o, { batches: S.batches.map(b => ({ q: b.q, progress: clamp((now - b.t0) / (R.dryrack?.dur || 60), 0, 1) })), cap: DRY_CAP });
        else if (st.type === 'stash') Object.assign(o, { open: S.open, items: [...this.app.items.map.values()].filter(it => it.state === 'free' && this.inStash(it.pose.p)).length });
        else Object.assign(o, { phase: S.phase, load: { ...S.load }, needs: this.needs(st), progress: st.type === 'packtable' ? S.prog || 0 : this.mini?.st === st ? this.mini.t / (st.type === 'reactor' ? REACT.dur : PRESS.beats * PRESS.period) : 0 });
        return o;
      }),
      mini: this.mini ? { type: this.mini.type, t: this.mini.t, v: this.mini.v, green: this.mini.green, beat: this.mini.beat, score: this.mini.score, ring: this.mini.type === 'press' ? 1 - (this.mini.t % PRESS.period) / PRESS.period : null, target: PRESS.target, lo: this.mini.lo, hi: this.mini.hi } : null,
    };
  }
  hold(on, st = this.byType('packtable')[0]) { if (st) st.S.autoHold = !!on; return !!st; }
  quality(it) { return this.qual[it?.id ?? it] ?? null; }

  // ---------- Koop: Zustand für Gäste / beim Gast übernehmen ----------
  coopState() {
    const M = this.mini;
    // Stationen nach Spot (die Reihenfolge hängt davon ab, in welcher Folge gekauft wurde)
    return { d: this.door.open ? 1 : 0, q: this.qual, s: Object.fromEntries(this.st.map(st => { const S = { ...st.S }; delete S.autoHold; delete S.a; return [st.spot, S]; })),
      m: M ? { type: M.type, s: M.st.spot, t: +M.t.toFixed(3), v: M.v, lo: M.lo, hi: M.hi, green: M.green, n: M.n, beat: M.beat, score: M.score, judged: M.judged, hit: M.hit, ram: M.ram } : null };
  }
  coopApply(d) {
    if (!d) return;
    if (this.avail() && !!d.d !== this.door.open) this.setDoor(!!d.d);
    this.qual = d.q || {};
    for (const [spot, S] of Object.entries(d.s || {})) {
      const st = this.st.find(x => x.spot === spot); if (!st) continue;
      const lk = JSON.stringify(S.load || {}), a = st.S.a;
      st.S = { ...S, a: a ?? (S.open ? 1 : 0) };
      if (st.type !== 'dryrack' && lk !== st.loadKey) { st.loadKey = lk; this._loadVis(st); }
      if (st.type === 'growbox' && S.phase === 'idle') this._growVis(st, 0);
      if (st.type === 'growbox' && S.phase === 'ready') { this._growVis(st, 1); for (const pl of st.plants || []) pl.drop.visible = false; }
    }
    const m = d.m, mst = m && this.st.find(x => x.spot === m.s);
    if (!mst) { this.mini = null; return; }
    const keepT = this.mini && this.mini.st === mst && Math.abs(this.mini.t - m.t) < .3 ? this.mini.t : m.t;   // Zeit läuft lokal weich weiter
    this.mini = { ...m, st: mst, t: keepT, ram: Math.max(m.ram || 0, this.mini?.ram || 0) };
  }

  // ---------- Speichern ----------
  save() {
    for (const id of Object.keys(this.qual)) if (!this.app.items.map.has(+id)) delete this.qual[id];
    return { v: 1, door: this.door.open, qual: this.qual,
      st: this.st.map(st => { const S = { ...st.S }; delete S.autoHold; delete S.prog;
        if (S.phase === 'run') { S.load = { ...(S.used || {}) }; S.phase = 'idle'; S.aborted = true; }   // laufendes Minispiel: Zutaten zurück
        delete S.used; return { spot: st.spot, S }; }) };
  }
  load(d) {
    this.refresh(); if (!d) return;
    this.qual = { ...(d.qual || {}) };
    if (d.door && this.avail()) { this.door.open = true; this.door.a = 1; this._doorPose(); for (const c of this.door.cols) c.setEnabled(false); }
    for (const s of d.st || []) {
      const st = this.st.find(x => x.spot === s.spot); if (!st) continue;
      const S = st.S = { ...this._fresh(st.type), ...s.S };
      if (S.aborted) {   // abgebrochenes Minispiel: Zutaten liegen vor der Station
        delete S.aborted; let i = 0;
        for (const [k, n] of Object.entries(S.load || {})) for (let j = 0; j < n; j++) { const it = this.app.items.create(k); if (k.startsWith('b:')) this.qual[it.id] = S.q ?? .6; this._out(st, it, i++); }
        S.load = {};
      }
      if (st.type === 'stash') S.a = S.open ? 1 : 0;
      if (st.type === 'growbox') this._growVis(st, S.phase === 'ready' ? 1 : S.phase === 'grow' ? clamp((this.app.eco.S.time - S.t0) / S.dur, 0, 1) : 0);
      if (st.type === 'dryrack') this._dryVis(st); else this._loadVis(st);
    }
  }
  clear() {
    this.mini = null; for (const st of this.st) this._unplace(st); this.st = [];
    for (const st of this.racks) this.app.world.unplace(st); this.racks = [];
    this.qual = {}; this.door.open = false; this.door.a = 0; if (this.door.obj) this._doorPose();
    this.shown = null; if (this.grp) this.grp.visible = false; for (const c of [...(this.cols || []), ...this.door.cols]) c.setEnabled(false);
    if (this.hudEl) this.hudEl.style.display = 'none';
  }
}

// ---------- Helfer ----------
// Achse eines Teils (Prop axis in Blender-Achsen: x → x, y → −z, z → y); Vorzeichen in sgnOf
const axisOf = (g, def) => { const a = g.userData.ud?.axis; return a === 'x' ? X : a === 'y' ? Z : a === 'z' ? Y : def; };
const sgnOf = g => g.userData.ud?.axis === 'y' ? -1 : 1;
const rot = (g, ang, def) => g.quaternion.copy(g.userData.rest).multiply(_q.setFromAxisAngle(axisOf(g, def), ang * sgnOf(g)));
const angOf = (g, def) => { const v = g.userData.ud?.open ?? g.userData.ud?.pull ?? g.userData.ud?.angle; return Number.isFinite(+v) && v !== undefined ? +v : def; };
// Bewegliche Teile eines Modells als verschachtelte Gruppen (Ursprung = Drehpunkt). Schlüssel: part bzw. elternteil/part
function buildParts(r, obj) {
  r.updateMatrixWorld(true);
  const grpOf = new Map([[r, obj]]), parts = {}, list = [], m = new THREE.Matrix4();
  r.traverse(o => { if (o !== r && o.userData?.part) list.push(o); });
  const partParent = o => { let p = o.parent; while (p && p !== r && !p.userData?.part) p = p.parent; return p || r; };
  for (const node of list) {
    const pn = partParent(node), g = A.nodeGroup(node, true);
    m.copy(pn.matrixWorld).invert().multiply(node.matrixWorld); m.decompose(g.position, g.quaternion, g.scale);
    (grpOf.get(pn) || obj).add(g); grpOf.set(node, g);
    let key = pn === r ? node.userData.part : pn.userData.part + '/' + node.userData.part;
    if (parts[key]) key += '#' + list.indexOf(node);
    g.name = node.userData.part; g.userData.rest = g.quaternion.clone(); g.userData.restP = g.position.clone(); g.userData.ud = node.userData;
    parts[key] = g;
  }
  return parts;
}
let _bundle = null;
const bundleGeo = () => _bundle ||= new THREE.ConeGeometry(.08, .38, 7);
let _drop = null;
function dropTex() {
  if (_drop) return _drop;
  const c = document.createElement('canvas'); c.width = 64; c.height = 80; const g = c.getContext('2d');
  g.fillStyle = '#3aa0ff'; g.strokeStyle = '#ffffff'; g.lineWidth = 5;
  g.beginPath(); g.moveTo(32, 6); g.bezierCurveTo(32, 6, 8, 40, 8, 52); g.arc(32, 52, 24, Math.PI, 0, true); g.bezierCurveTo(56, 40, 32, 6, 32, 6); g.fill(); g.stroke();
  _drop = new THREE.CanvasTexture(c); _drop.colorSpace = THREE.SRGBColorSpace; return _drop;
}
// Ersatz-Stationen (labkit.glb fehlt): einfache Formen mit denselben Teilen/Marken
const FB_SIZE = { growbox: [1.2, 2, 1.2], dryrack: [1.4, 1.8, .6], reactor: [1.1, 1.5, 1.1], press: [1, 1.5, .8], packtable: [1.6, .9, .8], stash: [1, .06, .8] };
function fbBoxes(type) {
  const s = FB_SIZE[type]; if (type === 'stash') return [];
  if (type === 'growbox') return [{ c: [0, .1, 0], h: [.6, .1, .6], q: [0, 0, 0, 1] }, { c: [0, 1, -.58], h: [.6, 1, .02], q: [0, 0, 0, 1] }, { c: [-.58, 1, 0], h: [.02, 1, .6], q: [0, 0, 0, 1] }, { c: [.58, 1, 0], h: [.02, 1, .6], q: [0, 0, 0, 1] }];
  return [{ c: [0, s[1] / 2, 0], h: [s[0] / 2, s[1] / 2, s[2] / 2], q: [0, 0, 0, 1] }];
}
function fbStation(type) {
  const obj = new THREE.Group(), parts = {}, marks = {};
  const M = (n, hex, r = .6, m = 0) => A.flatMat('fb_lab_' + n, hex, r, m);
  const box = (par, mat, w, h, d, x, y, z) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; par.add(b); return b; };
  const cyl = (par, mat, r0, r1, h, x, y, z, seg = 16) => { const b = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), mat); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; par.add(b); return b; };
  const part = (name, x, y, z, par = obj) => { const g = new THREE.Group(); g.position.set(x, y, z); par.add(g); g.name = name; g.userData.rest = g.quaternion.clone(); g.userData.restP = g.position.clone(); g.userData.ud = {}; parts[name] = g; return g; };
  const mark = (n, x, y, z) => { marks[n] = { p: new THREE.Vector3(x, y, z), q: new THREE.Quaternion(), ud: {} }; };
  const steel = M('steel', 0x9aa1a8, .4, .6), dark = M('dark', 0x2a2c30, .7), white = M('white', 0xe8e6e0, .6);
  if (type === 'growbox') {
    const tent = M('tent', 0x1d1f22, .9), foil = M('foil', 0xcfd3d6, .3, .7), soil = M('soil', 0x3b2a1e, .95), pot = M('pot', 0x2f2f33, .8);
    box(obj, tent, 1.2, .2, 1.2, 0, .1, 0); box(obj, foil, 1.16, 2, .02, 0, 1, -.58); box(obj, foil, .02, 2, 1.16, -.58, 1, 0); box(obj, foil, .02, 2, 1.16, .58, 1, 0); box(obj, tent, 1.2, .04, 1.2, 0, 2, 0);
    box(obj, M('lamp', 0xfff4d8, .3), .9, .05, .5, 0, 1.85, 0).material.emissive?.setHex(0x665522);
    const green = M('leaf', 0x4f9a3a, .8);
    [[-.27, -.27], [.27, -.27], [-.27, .27], [.27, .27]].forEach(([x, z], i) => {
      const pg = part('plant_' + i, x, .2, z); cyl(pg, pot, .13, .1, .22, 0, .11, 0, 12); cyl(pg, soil, .12, .12, .02, 0, .22, 0, 12);
      for (let k = 0; k < 4; k++) { const sg = part('plant_' + i + '/stage_' + k, 0, .23, 0, pg); const h = .12 + k * .22; const c = new THREE.Mesh(new THREE.ConeGeometry(.06 + k * .07, h, 7), green); c.position.y = h / 2; c.castShadow = true; sg.add(c); sg.visible = false; }
    });
    mark('m_in', 0, .25, .45); mark('m_out', 0, .25, .75);
  } else if (type === 'dryrack') {
    for (const x of [-.65, .65]) box(obj, steel, .04, 1.8, .04, x, .9, 0); box(obj, steel, 1.34, .03, .03, 0, 1.75, 0); box(obj, steel, 1.34, .03, .5, 0, .05, 0);
    mark('m_in', 0, 1.74, 0); mark('m_out', 0, .1, .45);
  } else if (type === 'reactor') {
    cyl(obj, steel, .42, .42, 1.1, 0, .65, 0, 20); box(obj, dark, 1.1, .1, 1.1, 0, .05, 0);
    const lid = part('lid', 0, 1.2, 0); cyl(lid, steel, .45, .45, .08, 0, 0, 0, 20); cyl(lid, dark, .05, .05, .3, 0, .18, 0, 8);
    const gb = new THREE.Group(); gb.position.set(0, 1.05, .43); obj.add(gb); cyl(gb, white, .12, .12, .03, 0, 0, 0, 20).rotation.x = Math.PI / 2;
    const nd = part('gauge_needle', 0, 1.05, .46); box(nd, M('red', 0xd0302a, .5), .012, .1, .01, 0, .045, 0);
    const vv = part('valve', .42, .8, .2); const wh = new THREE.Mesh(new THREE.TorusGeometry(.08, .012, 6, 14), M('valve', 0xc23a2a, .5)); vv.add(wh); wh.rotation.y = Math.PI / 2;
    mark('m_in', 0, 1.26, 0); mark('m_out', .75, .02, .2); mark('m_steam', 0, 1.6, 0);
  } else if (type === 'press') {
    box(obj, dark, 1, .8, .8, 0, .4, 0); for (const x of [-.4, .4]) box(obj, steel, .08, .7, .08, x, 1.15, 0); box(obj, steel, .9, .12, .4, 0, 1.46, 0);
    const ram = part('ram', 0, 1.2, 0); box(ram, steel, .3, .3, .3, 0, 0, 0);
    const lv = part('lever', .5, 1.1, .2); box(lv, M('lever', 0xd8b030, .5), .04, .04, .45, 0, 0, .22);
    mark('m_in', 0, .82, .1); mark('m_out', -.3, .82, .25);
  } else if (type === 'packtable') {
    box(obj, M('top', 0xb8b4aa, .7), 1.6, .05, .8, 0, .88, 0); for (const [x, z] of [[-.75, -.35], [.75, -.35], [-.75, .35], [.75, .35]]) box(obj, steel, .05, .86, .05, x, .43, z);
    box(obj, white, .3, .06, .25, -.5, .94, -.1); box(obj, M('tray', 0x3a5a7a, .6), .5, .06, .35, .45, .93, .1);
    mark('m_in', -.15, .91, 0); mark('m_out', .45, .96, .1);
  } else if (type === 'stash') {
    box(obj, M('frame', 0x55504a, .8), 1, .04, .8, 0, .02, 0);
    const h = part('hatch', 0, .045, -.38); box(h, M('hatch', 0x6b6358, .8, .2), .94, .03, .74, 0, 0, .37);
    mark('m_in', 0, .05, 0);
  }
  return { obj, parts, marks };
}
export const LAB_TYPES = TYPES;
