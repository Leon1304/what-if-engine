// Logik der Stationen: Werkbank (Bausatz-Montage, Mods), Lieferschacht, Tresor, Ausstellungswand, Schießstand, Lkw + Rolltore, Neon.
// app = { scene, phys, world, items, cases, eco, audio, ui, t, fx }
import * as THREE from 'three';
import * as A from './assets.js';
import { WEAPONS, MODS, fitsMod, kindOf, partsOf, partKey, partOf } from './data.js';
import { GROUPS } from './physics.js';
import { pack } from './layout.js';

const UP = new THREE.Vector3(0, 1, 0), X = new THREE.Vector3(1, 0, 0);
const _v = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4();
const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;

// Lage „auf die Seite gelegt“ für Waffen (linke Seite oben), sonst flach; yaw = Drehung um die Hochachse
export function restQuat(key, yaw, out = new THREE.Quaternion()) {
  out.setFromAxisAngle(UP, yaw);
  if (kindOf(key).rest === 'side') out.multiply(_q.setFromAxisAngle(X, -Math.PI / 2));
  return out;
}

export class Stations {
  constructor(app) {
    this.app = app; this.benches = []; this.trucks = []; this.chuteQueue = []; this.dropT = 0; this.flap = 0; this.walls = []; this.range = null;
    this.safe = null; this.cashShown = 0; this.goldShown = 0; this.neon = null; this.desk = null; this.chute = null; this.packs = []; this.racks = [];
    this.panel = null; this.chuteAuto = true; this.lever = { f: 0, hold: 0, busy: false, act: null };   // Schaltpult am Schacht
  }
  // Aufstellen nach Ausbaustand (mehrfach aufrufbar)
  refresh() {
    const { world: W, eco } = this.app;
    for (let i = 1; i <= eco.rackCount(); i++) { const s = W.place('rack', 'p_rack', 'spot_rack_' + i, i - 1); if (s && !this.racks.includes(s)) this.racks.push(s); }
    // Werkbank: neue p_workbench (Lochwand mit 6 Haken), sonst alte p_bench; Packplatz: niedriger p_packlow, sonst Kiste auf Palette neben p_pack
    for (let i = 1; i <= eco.benchCount(); i++) { const s = W.place('bench', A.has('p_workbench') ? 'p_workbench' : 'p_bench', 'spot_bench_' + i, i - 1); if (s && !this.benches.find(b => b.st === s)) this.benches.push(this._newBench(s, i - 1)); }
    for (let i = 1; i <= eco.packCount(); i++) { const s = W.place('pack', A.has('p_packlow') ? 'p_packlow' : 'p_pack', 'spot_pack_' + i, i - 1); if (s && !this.packs.includes(s)) { this._lowCase(s); this.packs.push(s); } }
    if (!this.decor) this._decor();
    for (let i = 1; i <= eco.wallCount(); i++) { const s = W.place('pegwall', 'p_pegwall', 'spot_pegwall_' + i, i - 1); if (s && !this.walls.find(w => w.st === s)) this.walls.push({ st: s, hooks: [] }); }
    if (!this.desk) this.desk = W.place('desk', 'p_desk', 'spot_desk');
    if (!this.chute) { this.chute = W.place('chute', 'p_chute', 'spot_chute'); }
    if (!this.panel) this._placePanel();
    if (!this.safe) { this.safe = { st: W.place('safe', 'p_safe', 'spot_safe'), open: 0 }; this._safeVisual(); }
    if (eco.has('range') && !this.range) this.range = { st: W.place('range', 'p_range', 'spot_range'), holes: [], score: 0 };
    if (eco.has('neon') && !this.neon) { this.neon = W.place('neon', 'p_neon', 'spot_neon'); const L = this.neonLight = new THREE.PointLight('#ff5a3c', 6, 9, 1.8); L.position.copy(W.spots.spot_neon.p); this.app.scene.add(L); }
    for (let i = 0; i < 3; i++) {
      const has = i < eco.truckCount();
      if (!this.trucks[i]) this.trucks[i] = this._makeShutter(i);
      if (has && !this.trucks[i].obj) this._makeTruck(this.trucks[i]);
    }
  }
  // Alles abbauen, was vom Ausbau abhängt (vor dem Laden/neuen Spiel); refresh() stellt danach neu auf.
  reset() {
    const W = this.app.world;
    for (const st of this.racks) W.unplace(st);
    for (const b of this.benches) { if (b.asm?.grp) this.app.scene.remove(b.asm.grp); this._clearPartsVis(b); W.unplace(b.st); }
    for (const st of this.packs) W.unplace(st);
    for (const w of this.walls) W.unplace(w.st);
    if (this.range) { for (const h of this.range.holes) this.app.scene.remove(h); W.unplace(this.range.st); }
    if (this.neon) { W.unplace(this.neon); if (this.neonLight) this.app.scene.remove(this.neonLight); }
    for (const T of this.trucks) {
      if (!T?.obj) continue;
      for (const C of this.app.cases.all().filter(C => C.truck === T.i)) this.app.cases.remove(C);
      this.app.scene.remove(T.obj); this.app.phys.removeBody(T.body); T.obj = null; T.body = null; T.wheels = []; T.gate = null;
    }
    this.racks = []; this.benches = []; this.packs = []; this.walls = []; this.range = null; this.neon = null; this.neonLight = null;
    this.chuteQueue = []; this.dropping = false; this.cashShown = 0; this.goldShown = 0;
    this.chuteAuto = true; this.lever = { f: 0, hold: 0, busy: false, act: null };
    if (this.safe?.cash) for (const box of [this.safe.cash, this.safe.gold]) if (box) for (const im of box.ims) im.count = 0;
  }
  // ---------- Werkbank ----------
  benchOf(st) { return this.benches.find(b => b.st === st); }
  // Pose eines Teils im Schraubstock (Mündung längs der Werkbank, linke Seite zum Spieler)
  mountPose(b, K, out = { p: new THREE.Vector3(), q: new THREE.Quaternion() }) {
    const vise = this.app.world.markWorld(b.st, 'm_vise');
    out.q.copy(b.st.obj.quaternion);
    const lift = .07 - K.bbox.min.y;
    out.p.set(-K.center.x, lift, -K.center.z).applyQuaternion(out.q).add(vise.p);
    return out;
  }
  // Bausatz auf die Werkbank: Teile liegen ausgebreitet, Montage per E
  // ---------- Einzelteile an der Werkbank (lose Teile statt Bausatz-Karton) ----------
  // b.parts = { wid, have:[teil…], grp } – Teile liegen auf der Ablage; vollständig → Montage (startKit) wie beim Bausatz
  addPart(b, it, quiet = false) {
    const p = partOf(it.key); if (!p) return { ok: false, err: 'x' };
    if (b.asm) return { ok: false, err: 'busy' };
    if (b.parts && b.parts.wid !== p.wid) return { ok: false, err: 'other', wid: b.parts.wid };
    if (b.parts?.have.includes(p.part)) return { ok: false, err: 'dup' };
    if (!b.parts && this.freeHook(b) < 0) return { ok: false, err: 'full' };
    b.parts ||= { wid: p.wid, have: [] }; b.parts.have.push(p.part);
    this.app.items.remove(it); if (!quiet) this.app.audio?.play('clack');
    const need = partsOf(p.wid), missing = need.filter(x => !b.parts.have.includes(x));
    if (!missing.length) { this._clearPartsVis(b); b.parts = null; this.startKit(b, p.wid); return { ok: true, done: true, wid: p.wid }; }
    this._partsVis(b); return { ok: true, missing, wid: p.wid };
  }
  // zuletzt eingelegtes Teil zurücknehmen (→ neues Item, der Aufrufer nimmt es in die Hand)
  takePart(b) {
    if (!b.parts?.have.length) return null;
    const part = b.parts.have.pop(), it = this.app.items.create(partKey(b.parts.wid, part));
    if (!b.parts.have.length) { this._clearPartsVis(b); b.parts = null; } else this._partsVis(b);
    return it;
  }
  missingParts(b) { return b.parts ? partsOf(b.parts.wid).filter(x => !b.parts.have.includes(x)) : []; }
  _clearPartsVis(b) { if (b.parts?.grp) { b.parts.grp.parent?.remove(b.parts.grp); b.parts.grp = null; } }
  _partsVis(b) {
    this._clearPartsVis(b); if (!b.parts) return;
    const grp = new THREE.Group(); this.app.scene.add(grp); b.parts.grp = grp;
    const all = A.weaponParts(b.parts.wid), K = A.kind('w:' + b.parts.wid), mp = this.mountPose(b, K);
    all.forEach((p, i) => { if (!b.parts.have.includes(p.part)) return; const g = new THREE.Group(); for (const pp of p.parts) { const m = new THREE.Mesh(pp.geometry, pp.material); m.castShadow = true; g.add(m); }
      const s = this._trayPose(b, i, mp, p); g.position.copy(s.p); g.quaternion.copy(s.q); grp.add(g); });
  }
  // Lage eines Teils auf der Ablage (gleich wie die Startlage der Montage)
  _trayPose(b, i, mp, part = null) {
    const tray = this.app.world.markWorld(b.st, 'm_tray');
    const p = tray.p.clone().add(new THREE.Vector3((i % 3 - 1) * .32, .06 + Math.floor(i / 3) * .02, (Math.floor(i / 3) - .5) * .2).applyQuaternion(b.st.obj.quaternion));
    if (part) {   // Teil mittig auf seinen Platz (die Geometrie liegt sonst so versetzt wie in der fertigen Waffe)
      const bb = part.bb ||= part.parts.reduce((a, pp) => { pp.geometry.computeBoundingBox(); return a.union(pp.geometry.boundingBox); }, new THREE.Box3());
      const c = bb.getCenter(new THREE.Vector3()); p.sub(c.applyQuaternion(mp.q)); p.y += bb.getSize(new THREE.Vector3()).y / 2 - .04;
    }
    return { p, q: mp.q.clone() };
  }
  startKit(b, wid) {
    const parts = A.weaponParts(wid), K = A.kind('w:' + wid), mp = this.mountPose(b, K);
    const tray = this.app.world.markWorld(b.st, 'm_tray');
    const grp = new THREE.Group(); this.app.scene.add(grp);
    const list = parts.map((p, i) => {
      const g = new THREE.Group(); for (const pp of p.parts) { const m = new THREE.Mesh(pp.geometry, pp.material); m.castShadow = true; g.add(m); }
      // Endlage = Waffe im Schraubstock; Startlage = nebeneinander auf der Ablage
      const end = { p: mp.p.clone(), q: mp.q.clone() };
      const start = this._trayPose(b, i, mp, p);   // wie die eingelegten Einzelteile auf der Ablage
      if (i === 0) { start.p.copy(end.p).add(new THREE.Vector3(0, .25, .15).applyQuaternion(mp.q)); }
      g.position.copy(start.p); g.quaternion.copy(start.q); grp.add(g);
      return { g, start, end, part: p.part, t: -1 };
    });
    if (!list.length) { this.finishKit(b, wid, grp); return; }
    b.asm = { wid, step: 0, list, grp, auto: this.app.eco.has('driver') };
    if (b.asm.auto) this.stepKit(b);
  }
  stepKit(b) {
    const a = b.asm; if (!a || a.step >= a.list.length) return;
    a.list[a.step].t = 0; a.step++; this.app.audio?.play('clack');
  }
  _updateBench(b, dt) {
    const a = b.asm; if (!a) return;
    let all = true;
    for (const s of a.list) {
      if (s.t < 0) { all = false; continue; }
      if (s.t < 1) { s.t = Math.min(1, s.t + dt * (this.app.eco.has('air') ? 2 : 1) / .38); all = all && s.t >= 1;   // Druckluft: doppelt so schnell
        const e = ease(s.t); s.g.position.lerpVectors(s.start.p, s.end.p, e).addScaledVector(UP, Math.sin(e * Math.PI) * .18); s.g.quaternion.slerpQuaternions(s.start.q, s.end.q, e);
        if (s.t >= 1) this.app.audio?.play('click');
      }
    }
    if (a.auto && a.step < a.list.length && a.list[a.step - 1].t >= .7) this.stepKit(b);
    if (all && a.step >= a.list.length) this.finishKit(b, a.wid, a.grp);
  }
  finishKit(b, wid, grp) {
    if (grp) this.app.scene.remove(grp);
    b.asm = null;
    const it = this.app.items.create('w:' + wid);
    // fertige Waffe hängt sich an den nächsten freien Haken (sonst bleibt sie auf der Ablage liegen)
    if (!this.hangOn(b, it, -1, true)) { const out = this.app.world.markWorld(b.st, 'm_out'); this.app.items.free(it, out.p.clone().add(new THREE.Vector3(0, .2, 0)), restQuat(it.key, 0)); }
    this.app.eco.noteBuilt(); this.app.audio?.play('done');
    this.app.ui?.toast(this.app.t('toast.built', { name: WEAPONS[wid].name }), 'good');
    this.app.events?.('built', { wid });
  }
  // ---------- Lochwand der Werkbank: Haken hang[0..n] (Marken m_hang_*, sonst Raster) ----------
  _newBench(st, idx) {
    const b = { st, asm: null, idx, hang: [] }, S = this;
    // Verträglichkeit: b.mounted = erste hängende Waffe (Personal, Tutorial, Tests); Zuweisung hängt auf
    Object.defineProperty(b, 'mounted', { get: () => S.hung(b)[0] || null, set: v => { if (v && !S.isHung(b, v)) S.hangOn(b, v); }, enumerable: false });
    return b;
  }
  // Haken-Posen lokal zur Werkbank: [{p, q, c}] (c = Marke ist Waffenmitte; sonst Wandoberfläche)
  hookList(b) {
    if (b.hooks) return b.hooks;
    const mk = Object.keys(b.st.marks).filter(n => /^m_hang_\d+$/.test(n)).sort((x, y) => +x.split('_')[2] - +y.split('_')[2]);
    if (mk.length) b.hooks = mk.map(n => ({ p: b.st.marks[n].p.clone(), q: b.st.marks[n].q.clone(), c: true }));
    else {   // Ersatz: 2 Spalten × 3 Reihen auf der Rückwand der alten Werkbank
      b.hooks = [];
      for (let r = 0; r < 3; r++) for (const x of [-.5, .5]) b.hooks.push({ p: new THREE.Vector3(x, 1.86 - r * .3, -.33), q: new THREE.Quaternion(), c: false });
    }
    return b.hooks;
  }
  isHung(b, it) { return !!it && it.state === 'mount' && it.ref?.bench === b.idx && this.app.items.map.get(it.id) === it && b.hang[it.ref.hang ?? 0] === it; }
  hung(b) { const out = []; for (let h = 0; h < this.hookList(b).length; h++) { const it = b.hang[h]; if (it && this.isHung(b, it)) out.push(it); else b.hang[h] = null; } return out; }
  freeHook(b) { this.hung(b); return this.hookList(b).findIndex((x, h) => !b.hang[h]); }
  hookPose(b, h, K, out = { p: new THREE.Vector3(), q: new THREE.Quaternion() }) {
    const hk = this.hookList(b)[h], m = b.st.obj; m.updateMatrixWorld(true);
    out.q.copy(m.quaternion).multiply(hk.q);
    const off = new THREE.Vector3(-K.center.x, -K.center.y, hk.c ? -K.center.z : .02 + K.size.z / 2 - K.center.z).applyQuaternion(out.q);
    out.p.copy(hk.p).applyMatrix4(m.matrixWorld).add(off); return out;
  }
  // Waffe an Haken h (−1 = nächster freie); false, wenn alles belegt
  hangOn(b, it, h = -1, quiet = false) {
    if (h < 0 || h >= this.hookList(b).length || (b.hang[h] && b.hang[h] !== it && this.isHung(b, b.hang[h]))) h = this.freeHook(b);
    if (h < 0) { if (!quiet) { this.app.ui?.toast(this.app.t('bench.full'), 'bad'); this.app.audio?.play('deny'); } return false; }
    this.unhang(it);
    const mp = this.hookPose(b, h, it.K); this.app.items.fixed(it, mp.p, mp.q, 'mount', { bench: b.idx, hang: h }); b.hang[h] = it;
    if (!quiet) this.app.audio?.play('clack');
    return true;
  }
  unhang(it) { for (const b of this.benches) for (let h = 0; h < b.hang.length; h++) if (b.hang[h] === it) b.hang[h] = null; }
  // nach dem Laden: hängende Waffen aus ihren ref wieder an die Haken (alte Stände ohne hang → Haken 0)
  rehang() {
    for (const b of this.benches) b.hang = [];
    for (const it of [...this.app.items.map.values()]) {
      if (it.state !== 'mount') continue;
      const b = this.benches[it.ref?.bench] || this.benches[0];
      if (!b || !this.hangOn(b, it, it.ref?.hang ?? 0, true)) this.app.items.free(it, it.pose.p.clone().add(new THREE.Vector3(0, .3, .4)), it.pose.q.clone());
    }
  }
  mount(b, it) { return this.hangOn(b, it); }
  // Mod an eine hängende Waffe (w, sonst die erste); true = Mod verbraucht
  attachMod(b, modIt, w = this.hung(b)[0]) {
    if (!w) return false;
    const wid = w.key.slice(2), mid = modIt.key.slice(2);
    if (!fitsMod(wid, mid)) { this.app.ui?.toast(this.app.t('toast.modNoFit', { mod: MODS[mid].name, gun: WEAPONS[wid].name }), 'bad'); this.app.audio?.play('deny'); return false; }
    const slot = MODS[mid].slot, old = w.mods.find(m => MODS[m].slot === slot);
    const mods = w.mods.filter(m => m !== old).concat(mid), h = w.ref?.hang ?? -1;
    this.app.items.remodel(w, mods); this.hangOn(b, w, h, true);
    if (old) this._dropOnBench(b, 'm:' + old);
    this.app.eco.noteModded(); this.app.audio?.play('click');
    this.app.events?.('modded', { wid, mid });
    return true;
  }
  removeMod(b, w = this.hung(b)[0]) {
    if (!w || !w.mods.length) return false;
    const last = w.mods[w.mods.length - 1], h = w.ref?.hang ?? -1;
    this.app.items.remodel(w, w.mods.slice(0, -1)); this.hangOn(b, w, h, true); this._dropOnBench(b, 'm:' + last); this.app.audio?.play('click'); return true;
  }
  // ---------- Packplatz ohne p_packlow: Kiste auf flacher Palette neben dem Tisch (m_case umsetzen) ----------
  _lowCase(st) {
    if (st.name === 'p_packlow' || st.lowPal) return;
    const g = new THREE.Group(), wood = A.flatMat('fb_pallet', 0x9a7a52, .85), H = .144;
    const add = (x, y, z, w, h, d) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), wood); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; g.add(m); };
    for (const z of [-.4, 0, .4]) add(0, .05, z, 1.4, .1, .12);                        // Kufen
    for (let i = 0; i < 7; i++) add(-.6 + i * .2, .122, 0, .14, .044, .96);            // Deckbretter
    const lp = new THREE.Vector3(-1.5, 0, .05); g.position.copy(lp); st.obj.add(g); st.lowPal = g;
    st.cols.push(...this.app.phys.addStatic([{ c: [lp.x, H / 2, lp.z], h: [.7, H / 2, .48], q: [0, 0, 0, 1] }], st.obj, st));
    st.marks.m_case = { p: new THREE.Vector3(lp.x, H, lp.z), q: new THREE.Quaternion(), ud: {} };
  }
  // ---------- Deko (decor.glb, Welt-Koordinaten): statisch + bis zu 4 Lichter ----------
  _decor() {
    const r = A.tpl('decor'); this.decor = { grp: null, lights: [] }; if (!r) return;
    const grp = A.staticGroup('decor', p => !!p.userData?.part); this.app.scene.add(grp); grp.updateMatrixWorld(true); this.decor.grp = grp;   // bewegliche Teile (blades, cam) setzt life.js einzeln ein
    this.app.phys.addStatic(A.colBoxes(r), grp, { type: 'wall' });
    let n = 0;
    for (const [name, m] of Object.entries(A.marks(r))) {
      if (!name.startsWith('light_') || n >= 4) continue;
      const L = new THREE.PointLight(m.ud?.color || '#ffd9a0', 6 * Math.min(3, +(m.ud?.power || 1) / 30 || 1), 9, 1.8); L.position.copy(m.p); this.app.scene.add(L); this.decor.lights.push(L); n++;
    }
  }
  _dropOnBench(b, key) {
    const out = this.app.world.markWorld(b.st, 'm_out'), it = this.app.items.create(key);
    this.app.items.free(it, out.p.clone().add(new THREE.Vector3(0, .15, 0)), restQuat(key, Math.random() * 6));
  }
  // ---------- Regalfach ordentlich einräumen ----------
  // Fach am Trefferpunkt: nächste slot_*-Marke; Ware im Fach wird mit layout.pack sortiert
  slotAt(st, point) {
    let best = null, bd = 1e9;
    for (const n of Object.keys(st.marks)) { if (!n.startsWith('slot_')) continue; const w = this.app.world.markWorld(st, n), d = w.p.distanceTo(point) + Math.max(0, point.y - w.p.y - .7) * 3 + Math.max(0, w.p.y - point.y - .05) * 3; if (d < bd) { bd = d; best = { n, ...w, ud: st.marks[n].ud } }; }
    return best;
  }
  tidySlot(st, point) {
    const s = this.slotAt(st, point); if (!s) return 0;
    const area = { w: +(s.ud?.w || 1), d: +(s.ud?.d || .75), h: +(s.ud?.h || .62) }, inv = s.q.clone().invert(), its = [];
    for (const it of this.app.items.map.values()) {
      if (it.state !== 'free') continue;
      const c = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).sub(s.p).applyQuaternion(inv);
      if (Math.abs(c.x) < area.w / 2 + .05 && Math.abs(c.z) < area.d / 2 + .08 && c.y > -.05 && c.y < area.h + .1) its.push(it);
    }
    this.lay(s.q, s.p, area, its); return its.length;
  }
  // Ware in einen Bereich legen (Kiste, Fach): q = Lage des Bereichs, floor = Mitte Boden, area = {w, d, h}
  lay(q, floor, area, its) {
    // echte Modellmaße (abgelegte Lage) statt Tabellenwerte → keine Überlappung
    const sizes = its.map(it => { const f = it.K.size; return kindOf(it.key).rest === 'side' ? { fx: f.x, fz: f.y, fh: f.z } : { fx: f.x, fz: f.z, fh: f.y }; });
    const P = pack(its.map(it => it.key), area, sizes);
    its.forEach((it, i) => {
      const ps = P.poses[i]; if (!ps) return;
      const qq = q.clone().multiply(restQuat(it.key, ps.ry)), f = it.K.size, hh = (kindOf(it.key).rest === 'side' ? f.z : f.y) / 2;
      const y = Number.isFinite(ps.y) ? Math.min(ps.y, area.h - .05) : area.h - .05;
      const p = new THREE.Vector3(ps.x, y + hh + .006, ps.z).applyQuaternion(q).add(floor).sub(it.K.center.clone().applyQuaternion(qq));
      this.app.items.free(it, p, qq, { sleep: true });
    });
  }
  // ---------- Ausstellungswand ----------
  hang(wall, it) {
    const hooks = Object.keys(wall.st.marks).filter(n => n.startsWith('hook_')).sort((a, b) => +a.split('_')[1] - +b.split('_')[1]);
    const used = new Set([...this.app.items.map.values()].filter(x => x.state === 'display' && x.ref?.wall === wall.st.spot).map(x => x.ref.hook));
    const free = hooks.find(h => !used.has(h)); if (!free) { this.app.ui?.toast(this.app.t('toast.wallFull'), 'bad'); return false; }
    const hk = this.app.world.markWorld(wall.st, free), q = wall.st.obj.quaternion.clone();
    const p = new THREE.Vector3(-it.K.center.x, -it.K.center.y, .03 + it.K.size.z / 2 - it.K.center.z).applyQuaternion(q).add(hk.p);
    this.app.items.fixed(it, p, q, 'display', { wall: wall.st.spot, hook: free }); this.app.audio?.play('clack'); return true;
  }
  // ---------- Lieferschacht ----------
  // → 'truck' (Großlieferung per Lieferwagen, bulk.js), 'chute' (Sammellieferung: fällt in einem Schwall) oder null (normal)
  queueDelivery(order) {
    const mode = this.app.bulk?.arrive?.(order) || null; if (mode === 'truck') return mode;
    for (const l of order.lines) for (let i = 0; i < l.qty; i++) this.chuteQueue.push(...expandKit({ key: l.key, mods: l.mods || [] }).map(d => mode === 'chute' ? { ...d, bulk: true } : d));
    return mode;
  }
  releaseChute() {
    if (!this.chuteQueue.length || this.dropping) return false;
    this.dropping = true; this.dropT = -.9; this.app.audio?.play('lever'); this.app.fx?.smoke(this.app.world.markWorld(this.chute, 'm_drop').p, 1.4);
    return true;
  }
  _updateChute(dt) {
    const want = this.dropping ? 1 : 0; this.flap += (want - this.flap) * Math.min(1, dt * 6);
    const fl = this.chute?.parts?.flap; if (fl) fl.quaternion.copy(fl.userData.rest).multiply(_q.setFromAxisAngle(X, -this.flap * 1.2));
    const hold = this.app.automation?.belt && !this.chuteAuto && !this.dropping;   // Pult auf „Hand“: Ware wartet im Schacht wie ohne Band
    if (!hold && this.app.automation?.feedChute?.(dt)) return;   // Förderband: Ware fällt einzeln auf den Bandanfang (automation.js)
    this._chuteRescue(dt);
    if (!this.dropping) return;
    this.dropT += dt;
    const drop = this.app.world.markWorld(this.chute, 'm_drop');
    while (this.dropT > 0 && this.chuteQueue.length) {
      const d = this.chuteQueue.shift(), it = this.app.items.create(d.key, d.mods), sp = d.bulk ? .75 : .3;
      this.dropT -= 1 / (d.bulk ? 34 : 9);   // Sammellieferung: ein Schwall
      const p = drop.p.clone().add(new THREE.Vector3((Math.random() - .5) * sp, -.25, (Math.random() - .5) * sp));
      const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.random() * 6, Math.random() * 6, Math.random() * 6));
      this.app.items.free(it, p, q, { lin: { x: (Math.random() - .5) * .8, y: -2.5, z: (Math.random() - .5) * .8 }, ang: { x: (Math.random() - .5) * 8, y: (Math.random() - .5) * 8, z: (Math.random() - .5) * 8 } });
      this.app.fx?.watchImpact?.(it, 1.1); it.chuteT = this.app.time;   // Atmosphäre (fx.js): Staubwolke, wenn die Ware auf den Haufen schlägt; Zeit für _chuteRescue
      this.app.audio?.play('rattle', { vol: .5 });
    }
    if (!this.chuteQueue.length) { this.dropping = false; this.app.events?.('delivered'); }
  }
  // Ware, die beim Herausfallen oben am Schacht liegen bleibt (lange dünne Teile verkeilen sich auf Gehäuse/Rahmen) → auf die Abladefläche
  _chuteRescue(dt) {
    if ((this.rescueT = (this.rescueT || 0) + dt) < 1) return; this.rescueT = 0;
    const pad = this.app.world.spots.spot_pad, drop = this.chute && this.app.world.markWorld(this.chute, 'm_drop'); if (!pad || !drop) return;
    for (const it of this.app.items.map.values()) {
      if (it.state !== 'free' || !it.body || !(this.app.time - (it.chuteT ?? -1e9) < 30)) continue;   // nur frisch gefallene Ware
      const p = it.pose.p; if (p.y < 1.6 || Math.hypot(p.x - drop.p.x, p.z - drop.p.z) > 4) continue;
      const v = it.body.linvel(); if (Math.hypot(v.x, v.y, v.z) > .05) continue;
      const to = pad.p.clone().add(new THREE.Vector3((Math.random() - .5) * 1.2, 1.0, (Math.random() - .5) * 1.2));
      this.app.items.free(it, to, it.pose.q.clone()); this.app.events?.('itemRescued', { key: it.key });
    }
  }
  // ---------- Schaltpult am Schacht (p_chute_panel, Teile lever + lamp) ----------
  _placePanel() {
    const W = this.app.world;
    if (!W.spots.spot_chute_panel) {   // hall.glb ohne Marke: vor dem Südgeländer der Abladefläche, relativ zum Schacht
      const c = W.spots.spot_chute || W.spots.spot_pad; if (!c) return;
      W.spots.spot_chute_panel = { p: new THREE.Vector3(c.p.x + 1.45, 0, c.p.z + 3.55), q: new THREE.Quaternion().setFromAxisAngle(UP, -.2), ud: {} };
    }
    const st = this.panel = W.place('chutepanel', 'p_chute_panel', 'spot_chute_panel'); if (!st) return;
    this.leverPull = +(A.partNodes('p_chute_panel').lever?.userData?.pull ?? 1.05);
    this.lampMats = {};   // eigene Materialkopien, damit nur diese Signalsäule leuchtet
    st.parts.lamp?.traverse(o => { if (o.isMesh && /^prop_sig_[gy]$/.test(o.material.name)) { o.material = o.material.clone(); o.material.userData.base = o.material.color.clone(); this.lampMats[o.material.name.slice(-1)] = o.material; } });
  }
  // E am Pult. Ohne Band: Hebel ziehen (runter 0,4 s, unten Schacht freigeben, Feder zieht ihn zurück).
  // Mit Förderband: Hebel umlegen Automatik ↔ Hand (unten eingerastet = Hand, Ware wartet im Schacht).
  pullLever() {
    const L = this.lever; if (!this.panel) return { ok: false, err: 'none' };
    if (L.busy) return { ok: false, err: 'busy' };
    L.busy = true; this.app.audio?.play('ratchet');
    if (this.app.automation?.belt) {
      this.chuteAuto = !this.chuteAuto; L.act = 'mode'; this.app.events?.('lever', { mode: this.chuteAuto ? 'auto' : 'hand' });
      return { ok: true, mode: this.chuteAuto ? 'auto' : 'hand' };
    }
    const can = this.chuteQueue.length > 0 && !this.dropping;
    L.hold = .55; L.act = can ? 'release' : null;
    return { ok: can, err: can ? null : this.dropping ? 'dropping' : 'empty' };
  }
  _updatePanel(dt) {
    const st = this.panel; if (!st) return;
    const L = this.lever, belt = !!this.app.automation?.belt, latched = belt && !this.chuteAuto;
    L.hold = Math.max(0, L.hold - dt);
    const goal = L.hold > 0 || latched ? 1 : 0, f0 = L.f;
    L.f = goal >= L.f ? Math.min(goal, L.f + dt / .4) : Math.max(goal, L.f - dt / .4);
    if (f0 < 1 && L.f >= 1) {   // unten angekommen
      if (L.act === 'release') { if (this.releaseChute()) this.app.events?.('lever'); } else this.app.audio?.play('clunk');
      L.act = null;
    }
    if (f0 > 0 && L.f <= 0) this.app.audio?.play('lever_up');
    if (L.f === goal && L.hold <= 0) L.busy = false;
    const lv = st.parts.lever; if (lv) lv.quaternion.copy(lv.userData.rest).multiply(_q.setFromAxisAngle(X, this.leverPull * ease(L.f)));
    // Signalsäule: grün blinkt = Lieferung wartet · gelb = Lieferung läuft · grün an = Automatik (Band) bereit · aus = leer
    const blink = Math.sin(this.app.time * 7) > 0;
    const y = this.dropping ? 1 : 0, g = y ? 0 : this.chuteQueue.length && (!belt || !this.chuteAuto) ? (blink ? 1 : 0) : belt && this.chuteAuto ? .6 : 0;
    for (const [k, v] of [['g', g], ['y', y]]) {
      const m = this.lampMats?.[k]; if (!m || m.userData.v === v) continue;
      m.userData.v = v; m.emissive.copy(m.userData.base); m.emissiveIntensity = v * 2.8; m.color.copy(m.userData.base).multiplyScalar(.3 + .7 * v);
    }
  }
  panelState() { return { auto: this.chuteAuto, lever: this.lever.f, busy: this.lever.busy, lamp: { g: this.lampMats?.g?.userData.v ?? 0, y: this.lampMats?.y?.userData.v ?? 0 } }; }
  // ---------- Tresor: Geldbündel/Goldbarren je nach Kontostand ----------
  _safeVisual() {
    const s = this.safe; if (!s?.st) return;
    const mk = (name, cap) => {
      const grp = A.staticGroup(name); if (!grp) return null;
      const ims = grp.children.map(m => { const im = new THREE.InstancedMesh(m.geometry, m.material, cap); im.count = 0; im.castShadow = true; im.receiveShadow = true; this.app.scene.add(im); return im; });
      const bb = new THREE.Box3(); for (const m of grp.children) { m.geometry.computeBoundingBox(); bb.union(m.geometry.boundingBox); }
      return { ims, size: bb.getSize(new THREE.Vector3()), min: bb.min.clone() };
    };
    s.cash = mk('cash_stack', 96); s.gold = mk('gold_bar', 48); s.anim = [];
  }
  _safeSlot(kind, i) {
    // Ebene 0/1 = Geld, Ebene 2 = Gold; je Ebene Raster, gestapelt
    const s = this.safe, box = kind === 'gold' ? s.gold : s.cash; if (!box) return null;
    const shelf = kind === 'gold' ? 'm_shelf_2' : (i < 48 ? 'm_shelf_0' : 'm_shelf_1'), j = kind === 'gold' ? i : i % 48;
    const m = this.app.world.markWorld(s.st, shelf);
    const cols = Math.max(1, Math.floor(.7 / (box.size.x + .01))), rows = Math.max(1, Math.floor(.42 / (box.size.z + .01)));
    const per = cols * rows, L = Math.floor(j / per), k = j % per;
    const lp = new THREE.Vector3((k % cols - (cols - 1) / 2) * (box.size.x + .01), L * box.size.y - box.min.y, (Math.floor(k / cols) - (rows - 1) / 2) * (box.size.z + .01));
    return { p: lp.applyQuaternion(s.st.obj.quaternion).add(m.p), q: s.st.obj.quaternion.clone().multiply(_q.setFromAxisAngle(UP, (Math.sin(i * 7.1) * .06))) };
  }
  _updateSafe(dt) {
    const s = this.safe; if (!s?.st || !s.cash) return;
    const money = this.app.eco.S.money, wantGold = Math.min(48, Math.floor(money / 25000)), wantCash = Math.min(96, Math.floor((money - wantGold * 25000) / 1000) + (money > 0 ? 1 : 0));
    const sync = (kind, want, shownKey) => {
      const box = kind === 'gold' ? s.gold : s.cash; if (!box) return;
      let n = this[shownKey];
      while (n < want) { const sl = this._safeSlot(kind, n); if (!sl) break; s.anim.push({ kind, i: n, t: 0, p: sl.p, q: sl.q }); n++; }
      if (n > want) n = want;
      this[shownKey] = n; for (const im of box.ims) im.count = n;
    };
    sync('cash', wantCash, 'cashShown'); sync('gold', wantGold, 'goldShown');
    for (const a of s.anim) {
      a.t = Math.min(1, a.t + dt * 2.2); const box = a.kind === 'gold' ? s.gold : s.cash;
      const y = (1 - a.t * a.t) * .5; _m.compose(_v.copy(a.p).addScaledVector(UP, y), a.q, new THREE.Vector3(1, 1, 1));
      for (const im of box.ims) { im.setMatrixAt(a.i, _m); im.instanceMatrix.needsUpdate = true; }
    }
    s.anim = s.anim.filter(a => a.t < 1);
    // Tür öffnet sich, wenn man davor steht
    const d = this.app.player.pos.distanceTo(s.st.obj.position), want = d < 2.6 ? 1 : 0; s.open += (want - s.open) * Math.min(1, dt * 3);
    const door = s.st.parts.door; if (door) door.quaternion.copy(door.userData.rest).multiply(_q.setFromAxisAngle(UP, -s.open * 1.7));
  }
  // ---------- Schießstand ----------
  canShoot(pos) { if (!this.range) return false; const m = this.app.world.markWorld(this.range.st, 'm_shooter'); return pos.distanceTo(_v.set(m.p.x, pos.y, m.p.z)) < 1.4; }
  shoot(origin, dir, it) {
    const r = this.range; this.app.audio?.play('shot', { cls: WEAPONS[it.key.slice(2)]?.cls }); this.app.player.kick = 1;
    this.app.fx?.flash(origin.clone().addScaledVector(dir, .9));
    const tgt = r.st.parts.target, m = this.app.world.markWorld(r.st, 'm_target');
    const n = _v.set(0, 0, 1).applyQuaternion(r.st.obj.quaternion).clone();
    const denom = dir.dot(n); if (Math.abs(denom) < 1e-4) return;
    const t = m.p.clone().sub(origin).dot(n) / denom; if (t <= 0) return;
    const hit = origin.clone().addScaledVector(dir, t), off = hit.clone().sub(m.p);
    const spread = it.mods.includes('scope4') || it.mods.includes('scope8') || it.mods.includes('scope12') ? .01 : it.mods.includes('reddot') || it.mods.includes('holo') || it.mods.includes('rmr') ? .025 : .05;
    off.add(new THREE.Vector3((Math.random() - .5) * spread * t / 5, (Math.random() - .5) * spread * t / 5, 0));
    const dist = Math.hypot(off.x, off.y, off.z);
    if (dist < .45) {
      const hole = new THREE.Mesh(new THREE.CircleGeometry(.012, 8), A.flatMat('hole', 0x111111));
      hole.position.copy(m.p).add(off).addScaledVector(n, .012); hole.quaternion.copy(r.st.obj.quaternion); this.app.scene.add(hole); r.holes.push(hole);
      if (r.holes.length > 40) this.app.scene.remove(r.holes.shift());
      const pts = Math.max(0, 10 - Math.floor(dist / .045)); r.score += pts; this.app.ui?.toast(this.app.t('toast.hit', { n: pts }), pts >= 9 ? 'good' : '');
      if (tgt) { tgt.userData.wob = 1; }
    }
  }
  // ---------- Lkw + Rolltore ----------
  _makeShutter(i) {
    const T = { i, obj: null, shutter: null, open: 0, wheels: [], body: null, cases: [] };
    const sp = this.app.world.spots['spot_shutter_' + (i + 1)];
    if (sp) {
      const sh = this.app.world._meshOf('p_shutter') || this.app.world._fallbackProp('p_shutter');
      sh.position.copy(sp.p); sh.quaternion.copy(sp.q); this.app.scene.add(sh); T.shutter = sh;
      T.shutterCol = this.app.phys.addStatic([{ c: [0, -1.8, 0], h: [1.8, 1.8, .08], q: [0, 0, 0, 1] }], (sh.updateMatrixWorld(true), sh), { type: 'shutter' });
    }
    return T;
  }
  _makeTruck(T) {
    const sp = this.app.world.spots['spot_bay_' + (T.i + 1)]; if (!sp) return;
    // Modell nach Ausbau: std → p_truck, heavy → p_truck_heavy, armor → p_truck_armor (Tausch im Dock: vehicles.js)
    T.kind = this.app.eco.truckKind(); const want = { heavy: 'p_truck_heavy', armor: 'p_truck_armor' }[T.kind], nm = want && A.has(want) ? want : 'p_truck';
    const obj = this.app.world._meshOf(nm) || this.app.world._fallbackProp('p_truck');
    obj.position.copy(sp.p); obj.quaternion.copy(sp.q); this.app.scene.add(obj); T.obj = obj; T.home = { p: sp.p.clone(), q: sp.q.clone() }; T.wheels = []; T.gate = null;
    const r = A.tpl(nm);
    if (r) for (const [pn, node] of Object.entries(A.partNodes(nm))) {
      if (!pn.startsWith('wheel') && pn !== 'gate') continue;
      const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
      m.decompose(g.position, g.quaternion, g.scale); g.userData.rest = g.quaternion.clone(); obj.add(g);
      if (pn === 'gate') { g.userData.open = +(node.userData.open ?? -1.57); T.gate = g; } else T.wheels.push(g);
    }
    T.marks = r ? A.marks(r) : {};
    const split = r ? A.colSplit(nm) : { body: this.app.world._fallbackBoxes('p_truck') };
    T.body = this.app.phys.addBody({ boxes: split.body, pos: obj.position, quat: obj.quaternion, type: 'kinematic', groups: GROUPS.truck, owner: { type: 'truck', T } });
  }
  // Kistenplätze: Bereich der Pritsche (lokal) aus bed_*-Marken
  bedBox(T) {
    const bb = new THREE.Box3(); for (const [n, m] of Object.entries(T.marks || {})) if (n.startsWith('bed_')) bb.expandByPoint(m.p);
    if (bb.isEmpty()) bb.set(new THREE.Vector3(-4, 1, -1.1), new THREE.Vector3(-.5, 1, 1.1));
    bb.expandByVector(new THREE.Vector3(.8, 0, .55)); bb.max.y += 1.6; bb.min.y -= .3; return bb;
  }
  casesOnBed(T) {
    if (!T.obj) return [];
    const inv = new THREE.Matrix4().copy(T.obj.matrixWorld).invert(), bb = this.bedBox(T);
    return this.app.cases.all().filter(C => !C.carried && C.state === 'world' && bb.containsPoint(C.obj.position.clone().applyMatrix4(inv)));
  }
  dispatch(T) {
    const eco = this.app.eco, tr = eco.S.trucks[T.i]; if (!tr || tr.status !== 'dock') return { ok: false, err: 'busy' };
    const on = this.casesOnBed(T), sealed = on.filter(C => C.sealed).slice(0, eco.truckCap());
    if (!sealed.length) return { ok: false, err: on.length ? 'notSealed' : 'empty' };
    // nichts Loses mitnehmen: offene/überzählige Kisten oder freie Ware auf der Pritsche → erst aufräumen
    const inv = new THREE.Matrix4().copy(T.obj.matrixWorld).invert(), bb = this.bedBox(T);
    const loose = [...this.app.items.map.values()].some(it => it.state === 'free' && bb.containsPoint(it.pose.p.clone().applyMatrix4(inv)));
    if (loose || on.length > sealed.length) return { ok: false, err: 'clutter' };
    for (const C of sealed) eco.setStatus(C.cid, 'loaded');
    const res = eco.dispatch(tr.id, sealed.map(C => C.cid));
    if (!res.ok) { for (const C of sealed) eco.setStatus(C.cid, 'sealed'); return res; }
    for (const C of sealed) this.app.cases.attach(C, T);
    this.app.events?.('truckLoaded', { T });   // Paletten auf der Pritsche fahren mit (vehicles.js)
    this.app.audio?.play('truck'); return { ok: true, n: sealed.length };
  }
  _updateTrucks(dt) {
    const eco = this.app.eco;
    for (const T of this.trucks) {
      if (!T) continue;
      const tr = eco.S.trucks?.[T.i];
      let d = 0, vis = !!T.obj, want = 0;
      if (T.obj && tr) {
        const ph = eco.truckPhase(tr);
        if (ph.phase === 'dock') { d = 0; want = 1; }
        else if (ph.phase === 'leaving') { d = 48 * ph.p * ph.p; want = ph.p < .4 ? 1 : 0; }
        else if (ph.phase === 'away') { d = 48; vis = false; want = 0; }
        else { d = 48 * (1 - ph.p) ** 2; want = ph.p > .45 ? 1 : 0; }
        const fwd = _v.set(1, 0, 0).applyQuaternion(T.home.q);
        T.obj.position.copy(T.home.p).addScaledVector(fwd, d); T.obj.visible = vis;
        const roll = d / .52; for (const w of T.wheels) w.quaternion.copy(w.userData.rest).multiply(_q.setFromAxisAngle(new THREE.Vector3(0, 0, 1), -roll));
        const p = vis ? T.obj.position : _v.set(T.home.p.x, -50, T.home.p.z);
        T.body.setNextKinematicTranslation({ x: p.x, y: p.y, z: p.z });
        if ((ph.phase === 'leaving' || ph.phase === 'arriving') && Math.random() < dt * 3) this.app.fx?.exhaust?.(T);
      }
      T.open += (want - T.open) * Math.min(1, dt * 1.6);
      if (T.shutter) { T.shutter.scale.y = Math.max(.06, 1 - T.open * .94); }
      if (T.shutterCol) for (const c of T.shutterCol) c.setEnabled(T.open < .5);
    }
  }
  update(dt) {
    for (const b of this.benches) this._updateBench(b, dt);
    this._updateChute(dt); this._updatePanel(dt); this._updateSafe(dt); this._updateTrucks(dt);
    if (this.range?.st.parts.target) { const t = this.range.st.parts.target; t.userData.wob = Math.max(0, (t.userData.wob || 0) - dt * 2.5); t.quaternion.copy(t.userData.rest).multiply(_q.setFromAxisAngle(X, Math.sin(t.userData.wob * 18) * t.userData.wob * .12)); }
  }
  save() {
    return {
      chute: this.chuteQueue.slice(),
      benches: this.benches.map(b => ({ asm: b.asm ? { wid: b.asm.wid } : null, parts: b.parts ? { wid: b.parts.wid, have: b.parts.have.slice() } : null, hang: this.hung(b).map(it => it.id) })),
      range: this.range ? this.range.score : 0,
      chuteAuto: this.chuteAuto,
    };
  }
  load(d) {
    if (!d) return;
    this.chuteQueue = (d.chute || []).flatMap(expandKit);   // alte Stände: Bausätze im Schacht → Teile
    this.chuteAuto = d.chuteAuto !== false;
    (d.benches || []).forEach((bd, i) => { const b = this.benches[i]; if (!b) return; if (bd.asm) this.startKit(b, bd.asm.wid); else if (bd.parts?.have?.length) { b.parts = { wid: bd.parts.wid, have: bd.parts.have.slice() }; this._partsVis(b); } });
    this.rehang();   // Waffen an der Lochwand (auch alte Stände mit nur einer Waffe im Schraubstock)
    if (this.range) this.range.score = d.range || 0;
  }
}
// Bausatz 'k:<wid>' → lose Einzelteile 'p:<wid>.<teil>' (eine Lieferzeile je Teil)
export const expandKit = d => d.key.startsWith('k:') ? partsOf(d.key.slice(2)).map(pt => ({ key: partKey(d.key.slice(2), pt), mods: [] })) : [d];
