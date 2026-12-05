// Holzkisten für Waffen und Munition (woodcrate.glb: wcrate_w / wcrate_a, Leon 02.12.2026) – Modul (app.use) mit Interaktions-Haken.
// Je Art ein Füllplatz in Halle 1 (Bodenmarkierung + Schild): dort steht immer eine leere Kiste mit offenem Deckel.
//   RMB mit Ware in der Hand: hineinlegen (Waffenkiste nur Waffen, höchstens 5; Munitionskiste nur Munition, höchstens 12 Schachteln,
//   große Kaliber weniger – entscheidet das Einräumen) · LMB: ein Teil herausnehmen · E: Deckel auf/zu · T: ordentlich einräumen.
//   Die Ware bleibt freie Ware (liegt geordnet im Innenraum, stations.lay); fährt mit, wenn Stapler/Hubwagen die Kiste heben (vehicles.js).
// „Eingelagert“: die aktuelle Kiste eines Füllplatzes steht mit Inhalt ruhig ≥ 2 m vom Platz (nicht auf der Gabel) – oder ist mit dem Lkw weg.
//   Dann erscheint am Füllplatz (sobald er frei ist) eine neue leere Kiste derselben Art.
// Lager: Inhalt eingelagerter Kisten ist Bestand – zones.stock()/findFor()/slot()/itemsIn() kennen die Kisten als Fächer 'wc:<id>'
//   (nicht in zones.slots(): Personal/Roboter räumen nichts HINEIN, nehmen aber für Aufträge heraus). holds(it): Ware liegt in einer Kiste.
// Lkw: volle Holzkisten (Deckel wird geschlossen) auf der Pritsche zählen beim Losschicken gegen offene Aufträge (stations.dispatch wird
//   ummantelt): der Inhalt aller Holzkisten auf der Pritsche muss genau einen oder mehrere offene Aufträge erfüllen (Überzähliges → Fehler wie
//   bei Koffern). Die Aufträge fahren mit, die Kisten hängen am Lkw und verschwinden mit der Lieferung.
// Platz der Füllplätze: Marken spot_fill_w / spot_fill_a in hall.glb (Halle nach Vorschlag A, lokale +z = Vorderseite zum Bedienweg), sonst FILL[k].def unten (eine Stelle zum Umstellen).
// Speichern: mods.woodcrate { n, c: [[id, k, x, y, z, qx, qy, qz, qw, offen]], cur: { w, a } } – alte Stände ohne Eintrag: neue Kisten erscheinen.
// Kistenlager (Ausbau cratestore, Halle 2): Bodenplätze spot_crate_<w|a>_<n> (Prop kind, stack = 2). Eine Kiste der passenden Art, die dort
//   (≤ 0,45 m, ≤ 26° verdreht, aufrecht, auf Boden- oder Stapelhöhe) zur Ruhe kommt, rastet exakt ein (Lage/Drehung, Inhalt wandert mit) und wird
//   ein fester Körper – Stapel bis stack Kisten stehen ohne Zittern; Stapler/Hubwagen heben sie wie gewohnt (couple macht sie kinematisch →
//   Einrasten gelöst, nach dem Absetzen rastet sie neu ein). Eine Kiste unter einer anderen bleibt zu (Deckel, Hineinlegen, Herausnehmen gesperrt).
//   Höher als stack: kein Einrasten, Meldung. W.slot = { n, l } (Platz, Ebene) wird nicht gespeichert – nach dem Laden rasten die Kisten neu ein.
// Ersatzkisten: Füllplatz leer (Kiste eingelagert, leer weggefahren, verladen, weg) → neue leere Kiste, solange weniger als EMPTY_MAX leere
//   Kisten dieser Art herumstehen (kein endloses Vermehren; es gibt immer mindestens eine leere Kiste zum Füllen).
// Darstellung: alle Kisten einer Art teilen sich je Teil-Mesh ein InstancedMesh (Körper + Deckel, ~16 000 Dreiecke je Kiste, aber feste Zahl
//   Zeichenaufrufe statt ~20 je Kiste); W.obj / W.lid sind leere Gruppen für Lage und Deckelwinkel (frame() schreibt die Instanz-Matrizen).
// Koop: Host rechnet; coopState()/coopApply() spiegeln Kisten (Lage, Deckel, Lkw, Ankauf); die Ware selbst spiegelt coopsync wie alle freie Ware.
// Ankauf (Großabnehmer, Leon 03.12.2026): M an einer Kiste mit Inhalt markiert sie „für den Ankauf“ (W.sell; Deckel geht zu, Verkaufszettel
//   vorn an m_label mit Kurs/Preis, Sprühzeichen auf dem Deckel). Markierte Kisten sind kein Bestand mehr (slots() ohne sie). Auf der Pritsche
//   fahren sie beim Losschicken mit, zählen NICHT für Aufträge (Überzähliges/wcExtra gilt nur für unmarkierte Kisten); der Preis
//   (eco.buyerQuote: Tageskurs × Einkaufspreis, volle Kiste +10 %) wird beim Losschicken festgeschrieben, Geld bei Ankunft (eco 'buyerPaid').
//   Leere Kiste → Markierung fällt weg. Gespeichert als 11. Spalte der Kistenzeile (alte Stände: unmarkiert).
import * as THREE from 'three';
import * as A from './assets.js';
import { kindId } from './assets.js';
import { GROUPS } from './physics.js';
import { pack } from './layout.js';
import { kindOf } from './data.js';
import { AutoTidy } from './tidy.js';
import { itemName } from './interact.js';
import { getLang } from './i18n.js';

const UP = new THREE.Vector3(0, 1, 0), XA = new THREE.Vector3(1, 0, 0), ZA = new THREE.Vector3(0, 0, 1);
const _v = new THREE.Vector3(), _v2 = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), _s = new THREE.Vector3(1, 1, 1);
// Füllplätze: [x, y, z, Drehung] – Kisten-Vorderseite (Gabeltaschen, Anfahrfeld) zeigt bei 0 nach +z (Süden, zum Hauptgang)
export const FILL = {
  w: { root: 'wcrate_w', cap: 5, spot: 'spot_fill_w', def: [-3.3, 0, -3.05, 0], ok: key => key.startsWith('w:'), dim: { IW: 1.22, ID: .9, IH: .34 } },
  a: { root: 'wcrate_a', cap: 12, spot: 'spot_fill_a', def: [-1.95, 0, -3.05, 0], ok: key => key.startsWith('a:'), dim: { IW: .78, ID: .54, IH: .44 } },
};
const KINDS = ['w', 'a'];
const NAME = { w: 'wc.name.w', a: 'wc.name.a' }, FILLTXT = { w: 'wc.fill.w', a: 'wc.fill.a' }, ONLY = { w: 'wc.onlyW', a: 'wc.onlyA' };
const STORE_D = 2.0, DENSITY = 900, SPAWN_WAIT = 1.0;
const SNAP_R = .45, SNAP_A = .45, SNAP_Y = .12, SNAP_REST = .25, EMPTY_MAX = 3, INST0 = 16;   // Einrasten: Abstand, Winkel, Höhe, Ruhezeit (s) · leere Kisten je Art · Startgröße Instanzen
const yawOf = q => { const f = new THREE.Vector3(0, 0, 1).applyQuaternion(q); return Math.atan2(f.x, f.z); };
const wrapA = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
const r3 = x => Math.round(x * 1000) / 1000, r5 = x => Math.round(x * 1e5) / 1e5;
const fmt = n => Math.round(n).toLocaleString(getLang() === 'de' ? 'de-DE' : 'en-US');   // Geldbetrag ohne $
const boxIn = (b, m) => { const c = new THREE.Vector3().fromArray(b.c).applyMatrix4(m), q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().extractRotation(m)).multiply(new THREE.Quaternion().fromArray(b.q)); return { c: c.toArray(), h: b.h.slice(), q: q.toArray() }; };

export class WoodCrate {
  constructor() { this.name = 'woodcrate'; this.list = []; this.nextId = 1; this.tpls = {}; this.spots = { w: { cur: null, wait: 0 }, a: { cur: null, wait: 0 } }; this.deco = []; this.auto = new AutoTidy(); this.t = 0; this.tidyT = 0; this.ims = {}; }
  init(app) {
    this.app = app;
    // vorn einreihen (vor Zonen/Regalen: eine Kiste kann auf einem Hochregal-Platz stehen); fährt/schiebt man, trägt man eine Kiste → nicht zuständig
    app.hooks.unshift({ owner: 'woodcrate', primary: ia => this._primary(ia), secondary: ia => this._secondary(ia), use: ia => this._use(ia),
      key: (code, ia) => (code === 'KeyT' && this._tidyKey(ia)) || (code === 'KeyM' && this._markKey(ia)), prompt: (ia, P) => this._prompt(ia, P) });
    // Lkw losschicken: Holzkisten auf der Pritsche mitnehmen (sonst wie bisher)
    const S = app.stations, orig = S.dispatch.bind(S); S.dispatch = T => this._dispatch(T, orig);
  }
  // ---------- Vorlage ----------
  tpl(k) {
    if (this.tpls[k]) return this.tpls[k];
    const F = FILL[k], r = A.tpl(F.root); let t;
    if (r) {
      r.updateMatrixWorld(true);
      const mk = A.marks(r), split = A.colSplit(F.root), lidNode = A.partNodes(F.root).lid;
      const lidM = lidNode ? new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(lidNode.matrixWorld) : new THREE.Matrix4();
      const ins = mk.m_inside;
      t = { body: A.bodyGroup(F.root), lid: lidNode ? A.nodeGroup(lidNode) : null, lidM, open: +(lidNode?.userData?.open ?? -1.85), boxes: split.body,
        lidBoxes: (split.parts.lid || []).map(b => boxIn(b, lidM)), marks: mk,
        floor: ins ? ins.p.clone() : new THREE.Vector3(0, .14, 0), area: { w: +(ins?.ud?.w || F.dim.IW - .02), d: +(ins?.ud?.d || F.dim.ID - .02), h: +(ins?.ud?.h || F.dim.IH - .02) } };
    } else t = this._fallback(k);
    const bb = new THREE.Box3();
    for (const b of t.boxes.concat(t.lidBoxes)) for (const s of [-1, 1]) bb.expandByPoint(_v.fromArray(b.c).add(_v2.fromArray(b.h).multiplyScalar(s)));
    t.size = bb.getSize(new THREE.Vector3()); t.top = bb.max.y;
    return (this.tpls[k] = t);
  }
  // Ersatz ohne GLB: Kufen mit Taschen, Boden, Wände, Deckel als Quader
  _fallback(k) {
    const { IW, ID, IH } = FILL[k].dim, T = .022, RH = .12, X = IW / 2 + T + .02, Z = ID / 2 + T + .02, FZ = RH + T, WT = FZ + IH;
    const bx = (cx, cy, cz, hx, hy, hz) => ({ c: [cx, cy, cz], h: [hx, hy, hz], q: [0, 0, 0, 1] }), boxes = [];
    for (const z of k === 'w' ? [-.4, 0, .4] : [-.2, .2]) {
      boxes.push(bx(-(X + .375) / 2, RH / 2, z, (X - .375) / 2, RH / 2, .045), bx(0, RH / 2, z, .075, RH / 2, .045), bx((X + .375) / 2, RH / 2, z, (X - .375) / 2, RH / 2, .045));
      for (const s of [-1, 1]) boxes.push(bx(s * .225, (RH + .095) / 2, z, .15, (RH - .095) / 2, .045));
    }
    boxes.push(bx(0, RH + T / 2, 0, X, T / 2, Z));
    for (const s of [-1, 1]) { boxes.push(bx(0, FZ + IH / 2, s * (Z - .021), X, IH / 2, .021)); boxes.push(bx(s * (X - .021), FZ + IH / 2, 0, .021, IH / 2, ID / 2)); }
    const body = new THREE.Group(), wood = A.flatMat('fb_wcrate', 0xb98b57, .8), dark = A.flatMat('fb_wcrate_d', 0x8f653b, .85);
    for (const b of boxes) { const m = new THREE.Mesh(new THREE.BoxGeometry(b.h[0] * 2, b.h[1] * 2, b.h[2] * 2), b.c[1] < RH ? dark : wood); m.position.fromArray(b.c); m.castShadow = m.receiveShadow = true; body.add(m); }
    const lid = new THREE.Group(), lm = new THREE.Mesh(new THREE.BoxGeometry(X * 2, .04, Z * 2), wood); lm.position.set(0, .02, Z); lm.castShadow = true; lid.add(lm);
    const lidM = new THREE.Matrix4().makeTranslation(0, WT, -Z);
    return { body, lid, lidM, open: -1.85, boxes, lidBoxes: [bx(0, WT + .02, 0, X, .02, Z)], marks: {}, floor: new THREE.Vector3(0, FZ, 0), area: { w: IW - .02, d: ID - .02, h: IH - .02 } };
  }
  size(W) { return this.tpl(W.k).size; }
  // ---------- Darstellung: InstancedMesh je Art und Teil-Mesh ----------
  _inst(k) {
    if (this.ims[k]) return this.ims[k];
    const t = this.tpl(k), I = { cap: 0, n: 0, free: [], parts: [], dirty: true };
    const add = (grp, lid) => {
      grp.updateMatrixWorld(true); const inv = grp.matrixWorld.clone().invert();
      grp.traverse(o => { if (o.isMesh) I.parts.push({ geo: o.geometry, mat: o.material, L: inv.clone().multiply(o.matrixWorld), lid, cast: o.castShadow !== false && !o.material.transparent, im: null }); });
    };
    add(t.body, false); if (t.lid) add(t.lid, true);
    this.ims[k] = I; this._grow(I, INST0); return I;
  }
  _grow(I, cap) {
    for (const P of I.parts) {
      const im = new THREE.InstancedMesh(P.geo, P.mat, cap); im.name = 'wcrate_inst'; im.castShadow = P.cast; im.receiveShadow = true;
      im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); im.userData.noBatch = true;
      if (P.im) { im.instanceMatrix.array.set(P.im.instanceMatrix.array); P.im.parent?.remove(P.im); P.im.dispose(); }
      else im.instanceMatrix.array.fill(0);   // freie Plätze: Nullmatrix (unsichtbar)
      im.count = I.n; this.app.scene.add(im); P.im = im;
    }
    I.cap = cap; I.dirty = true;
  }
  _slotOf(k) {
    const I = this._inst(k), ix = I.free.length ? I.free.pop() : I.n++;
    if (I.n > I.cap) this._grow(I, I.cap * 2);
    for (const P of I.parts) P.im.count = I.n;
    I.dirty = true; return ix;
  }
  _unslot(W) {
    const I = this.ims[W.k]; if (!I || W.ix < 0) return;
    _m.makeScale(0, 0, 0); for (const P of I.parts) P.im.setMatrixAt(W.ix, _m);
    I.free.push(W.ix); W.ix = -1; W.mw = null; I.dirty = true;
  }
  // Instanz-Matrizen aus W.obj / W.lid (auch auf dem Lkw: Welt-Matrix über den Lkw); nur Geänderte schreiben
  frame() {
    for (const W of this.list) {
      const I = this.ims[W.k]; if (!I || W.ix < 0) continue;
      W.obj.updateWorldMatrix(true, true);
      let vis = !!W.obj.parent; for (let o = W.obj; o && vis; o = o.parent) vis = o.visible;
      const e = W.obj.matrixWorld.elements, key = vis ? e.join(',') + '|' + W.open.toFixed(4) : 'x';
      if (key === W.mw) continue; W.mw = key; I.dirty = true;
      for (const P of I.parts) {
        if (!vis) _m.makeScale(0, 0, 0); else _m.multiplyMatrices(P.lid && W.lid ? W.lid.matrixWorld : W.obj.matrixWorld, P.L);
        P.im.setMatrixAt(W.ix, _m);
      }
    }
    for (const I of Object.values(this.ims)) {
      if (!I.dirty) continue; I.dirty = false;
      for (const P of I.parts) { P.im.instanceMatrix.needsUpdate = true; P.im.computeBoundingSphere(); }
    }
  }
  // Dreiecke einer Kiste (Körper + Deckel) und Zeichenaufrufe aller Kisten (je Art Teil-Meshes; ohne Instanzen wären es je Kiste so viele)
  stats() {
    const out = { calls: 0, crates: this.list.length };
    for (const k of KINDS) {
      const I = this.ims[k]; if (!I) continue;
      let tri = 0; for (const P of I.parts) tri += (P.geo.index ? P.geo.index.count : P.geo.attributes.position.count) / 3;
      out[k] = { tri, parts: I.parts.length, used: I.n - I.free.length, cap: I.cap }; out.calls += I.parts.length;
    }
    return out;
  }
  // ---------- Füllplätze ----------
  active() { const e = this.app.eco; return !!e && (e.has('forklift') || e.has('jack')); }
  spotPose(k) {
    const F = FILL[k], s = this.app.world?.spots?.[F.spot];
    return s ? { p: s.p.clone(), q: s.q.clone() } : { p: new THREE.Vector3(F.def[0], F.def[1], F.def[2]), q: new THREE.Quaternion().setFromAxisAngle(UP, F.def[3]) };
  }
  refresh() {
    const on = this.active();
    if (!on && this.deco.length) this._clearDeco();
    if (on && !this.deco.length) for (const k of KINDS) this._buildDeco(k);
  }
  _buildDeco(k) {
    const sp = this.spotPose(k), mk = 'wcrate_mark_' + k, sg = 'wcrate_sign_' + k, D = { k, objs: [], cols: [] };
    let paint = A.has(mk) ? A.staticGroup(mk) : null;
    if (!paint) {   // Ersatz: gelber Rahmen
      paint = new THREE.Group(); const s = this.tpl(k).size, m = A.flatMat('fb_wcmark', 0xe8b422, .7);
      for (const [w, d, x, z] of [[s.x + .3, .06, 0, s.z / 2 + .12], [s.x + .3, .06, 0, -s.z / 2 - .12], [.06, s.z + .3, s.x / 2 + .12, 0], [.06, s.z + .3, -s.x / 2 - .12, 0]]) {
        const o = new THREE.Mesh(new THREE.BoxGeometry(w, .004, d), m); o.position.set(x, .002, z); o.receiveShadow = true; paint.add(o);
      }
    }
    paint.position.copy(sp.p); paint.quaternion.copy(sp.q); paint.traverse(o => { if (o.isMesh) o.castShadow = false; });
    this.app.scene.add(paint); D.objs.push(paint);
    const sign = A.has(sg) ? A.staticGroup(sg) : null;
    if (sign) {
      const m = A.has(mk) ? A.marks(A.tpl(mk)).m_sign : null;
      sign.position.copy(m ? m.p : new THREE.Vector3(-.5, 0, -1)).applyQuaternion(sp.q).add(sp.p); sign.quaternion.copy(sp.q);
      this.app.scene.add(sign); sign.updateMatrixWorld(true); D.objs.push(sign);
      D.cols = this.app.phys.addStatic(A.colBoxes(A.tpl(sg)), sign);
    }
    this.deco.push(D);
  }
  _clearDeco() { for (const D of this.deco) { for (const o of D.objs) o.parent?.remove(o); this.app.phys.removeColliders(D.cols); } this.deco = []; }
  // ---------- Kisten ----------
  _make(k, p, q, id = null, open = 1) {
    const t = this.tpl(k), W = { id: id ?? this.nextId++, k, obj: new THREE.Group(), lid: null, body: null, open, want: open, truck: null, cids: null, moved: false, bodyLid: null, slot: null, rest: 0, ix: -1, sell: false, sold: false, tag: null };
    if (W.id >= this.nextId) this.nextId = W.id + 1;
    if (t.lid) { W.lid = new THREE.Group(); t.lidM.decompose(W.lid.position, W.lid.quaternion, W.lid.scale); W.lid.userData.rest = W.lid.quaternion.clone(); W.obj.add(W.lid); this._lidPose(W); }
    W.obj.name = 'wcrate_' + k + '_' + W.id; W.obj.position.copy(p); W.obj.quaternion.copy(q);
    this.app.scene.add(W.obj); this.list.push(W); this._body(W); W.ix = this._slotOf(k);
    return W;
  }
  _body(W, sleep = false) {
    if (W.body) this.app.phys.removeBody(W.body);
    const t = this.tpl(W.k), closed = W.want < .5, guest = !!this.app.coop?.guest, fixed = !!W.slot && !guest;   // eingerastet: fester Körper
    W.body = this.app.phys.addBody({ boxes: closed ? t.boxes.concat(t.lidBoxes) : t.boxes, pos: W.obj.position, quat: W.obj.quaternion, groups: GROUPS.case, density: DENSITY,
      owner: { type: 'wcrate', W }, friction: .9, restitution: .02, ccd: true, sleep, type: fixed ? 'fixed' : 'dynamic' });
    W.bodyLid = closed;
    if (guest) W.body.setBodyType(this.app.phys.R.RigidBodyType.KinematicPositionBased, true);
  }
  _fixed(W) { return !!W.body && W.body.bodyType() === this.app.phys.R.RigidBodyType.Fixed; }
  _remove(W) {
    this._unslot(W); this._untag(W);
    this.auto.forget(W.id); W.obj.parent?.remove(W.obj); if (W.body) this.app.phys.removeBody(W.body); W.body = null;
    const i = this.list.indexOf(W); if (i >= 0) this.list.splice(i, 1);
    for (const k of KINDS) if (this.spots[k].cur === W.id) this.spots[k].cur = null;
  }
  byId(id) { return this.list.find(W => W.id === id) || null; }
  coupled(W) { return !!this.app.vehicles?._coupled?.(W); }
  _lidPose(W) { if (W.lid) W.lid.quaternion.copy(W.lid.userData.rest).multiply(_q.setFromAxisAngle(XA, this.tpl(W.k).open * W.open)); }
  setLid(W, open) { W.want = open ? 1 : 0; this.app.audio?.play('lid', { vol: .6 }); }
  // Innenraum (Welt): Boden-Mitte, Drehung, Fläche
  inner(W) { const t = this.tpl(W.k), q = W.obj.quaternion.clone(); return { q, floor: t.floor.clone().applyQuaternion(q).add(W.obj.position), area: t.area }; }
  _inside(W, it, pad = .05) {
    if (W.truck != null) return false;
    const p = it.pose.p, o = W.obj.position; if (Math.abs(p.x - o.x) > 1.3 || Math.abs(p.z - o.z) > 1.3 || Math.abs(p.y - o.y) > 1.2) return false;
    const I = this.inner(W), c = _v.copy(it.K.center).applyQuaternion(it.pose.q).add(p).sub(I.floor).applyQuaternion(_q.copy(I.q).invert());
    return Math.abs(c.x) < I.area.w / 2 + pad && Math.abs(c.z) < I.area.d / 2 + pad && c.y > -.06 && c.y < I.area.h + .1;
  }
  itemsIn(W) { const out = []; if (W.truck != null) return out; for (const it of this.app.items.map.values()) if (it.state === 'free' && this._inside(W, it)) out.push(it); return out; }
  crateOf(it) { if (!it || it.state !== 'free') return null; for (const W of this.list) if (this._inside(W, it)) return W; return null; }
  holds(it) { return !!this.crateOf(it); }
  // passt das alles ordentlich hinein? (echte Modellmaße wie stations.lay)
  fits(W, its) {
    if (its.length > FILL[W.k].cap) return false;
    const t = this.tpl(W.k), sizes = its.map(it => { const f = it.K.size; return kindOf(it.key).rest === 'side' ? { fx: f.x, fz: f.y, fh: f.z } : { fx: f.x, fz: f.z, fh: f.y }; });
    return pack(its.map(it => it.key), t.area, sizes).top <= t.area.h + .02;
  }
  lay(W, its = this.itemsIn(W)) { const I = this.inner(W); this.app.stations.lay(I.q, I.floor, I.area, its); this.auto.mark(W.id, its); }
  // Ware hineinlegen (aus der Hand des Handelnden) – Rückgabe {ok, err}
  put(W, it, ia = this.app.interact) {
    if (!FILL[W.k].ok(it.key)) return { ok: false, err: ONLY[W.k] };
    if (this.covered(W)) return { ok: false, err: 'wc.covered' };
    const its = this.itemsIn(W).concat(it);
    if (!this.fits(W, its)) return { ok: false, err: 'wc.full' };
    if (ia.hand.includes(it)) ia._fromHand(it);
    if (W.want < .5) W.want = 1;
    this.lay(W, its); this.app.audio?.play('put'); this.app.events?.('wcPut', { k: W.k, key: it.key, n: its.length });
    return { ok: true };
  }
  // ---------- Bedienung (Haken) ----------
  _busy(ia) { const a = this.app; return !!(a.vehicles?.drive || a.vehicles?.push || ia.carry || a.tote?.carry); }
  _tCrate(ia) {
    const o = ia.target?.owner; if (!o) return null;
    if (o.type === 'wcrate') return o.W.truck == null ? o.W : null;
    if (o.K) return this.crateOf(o);
    return null;
  }
  _deny(key, v) { this.app.ui?.toast(this.app.t(key, v), 'bad'); this.app.audio?.play('deny'); }
  _primary(ia) {
    if (this._busy(ia)) return false;
    const o = ia.target?.owner; if (o?.type !== 'wcrate' || o.W.truck != null) return false;   // Ware in der Kiste: normales Aufheben
    const W = o.W, its = this.itemsIn(W); if (this.covered(W)) { this._deny('wc.covered'); return true; }
    if (!its.length) { this.app.ui?.toast(this.app.t('wc.empty'), ''); return true; }
    const h = ia.handKind(), pick = (h && its.filter(it => it.key === h.key).sort((a, b) => b.pose.p.y - a.pose.p.y)[0]) || its.sort((a, b) => b.pose.p.y - a.pose.p.y)[0];
    if (W.want < .5) W.want = 1;
    if (ia.take(pick)) this.app.events?.('wcTake', { k: W.k, key: pick.key });
    return true;
  }
  _secondary(ia) {
    if (this._busy(ia)) return false;
    const W = this._tCrate(ia), h = ia.handKind(); if (!W || !h) return false;
    if (this.coupled(W)) return true;
    const r = this.put(W, h, ia); if (!r.ok) this._deny(r.err, { n: FILL[W.k].cap });
    return true;
  }
  _use(ia) {
    if (this._busy(ia)) return false;
    const W = this._tCrate(ia); if (!W) return false;
    if (this.coupled(W)) return true;
    if (W.want < .5 && this.covered(W)) { this._deny('wc.covered'); return true; }
    this.setLid(W, W.want < .5); this.app.events?.('wcLid', { open: W.want > .5 });
    return true;
  }
  _tidyKey(ia) {
    if (this._busy(ia)) return false;
    const W = this._tCrate(ia); if (!W) return false;
    const its = this.itemsIn(W); if (its.length && this.fits(W, its) && !this.coupled(W)) { this.lay(W, its); this.app.audio?.play('tidy'); }
    return true;
  }
  _prompt(ia, P) {
    if (this._busy(ia)) return false;
    const t = this.app.t, T = ia.tTruck?.();
    if (T) {   // Lkw mit Holzkisten auf der Pritsche
      const n = this.onBed(T).length; if (!n) return false;
      const on = this.app.stations.casesOnBed(T), tr = this.app.eco.S.trucks[T.i];
      const ns = this.onBed(T).filter(W => W.sell).length;
      P.title = t('hud.truck', { n: T.i + 1 }); P.sub = t('hud.truckLoad', { n: on.filter(c => c.sealed).length, cap: this.app.eco.truckCap() }) + ' · ' + t('wc.onBed', { n }) + (ns ? ' · ' + t('wc.sell.onBed', { n: ns }) : '');
      if (tr?.status === 'dock') P.keys.push(['E', t('key.dispatch')]);
      return true;
    }
    const W = this._tCrate(ia); if (!W) return false;
    const F = FILL[W.k], its = this.itemsIn(W), h = ia.handKind(), cnt = new Map();
    for (const it of its) { const nm = itemName(t, it); cnt.set(nm, (cnt.get(nm) || 0) + 1); }
    P.title = t(NAME[W.k]); P.sub = t(FILLTXT[W.k], { n: its.length, cap: F.cap });
    P.list = [...cnt].map(([nm, n]) => n > 1 ? `${n}× ${nm}` : nm);
    if (this.coupled(W)) { P.sub += ' · ' + t('wc.onForks'); return true; }
    if (W.slot) P.sub += ' · ' + t('wc.snapped');
    if (W.sell) { const q = this.quote(W, its); P.list.unshift(t('wc.sell.tag', { pay: fmt(q.pay), pct: Math.round(q.rate * 100) })); }
    if (this.covered(W)) { P.sub += ' · ' + t('wc.covered'); return true; }
    if (h) { if (F.ok(h.key)) P.keys.push(['RMB', t('wc.k.put')]); else P.sub += ' · ' + t(ONLY[W.k]); }
    if (its.length && (!h || its.some(it => it.key === h.key))) P.keys.push(['LMB', t('wc.k.take')]);
    P.keys.push(['E', t(W.want > .5 ? 'wc.k.close' : 'wc.k.open')]);
    if (its.length > 1) P.keys.push(['T', t('key.tidy')]);
    if (W.sell || its.length) P.keys.push(['M', t(W.sell ? 'wc.k.unsell' : 'wc.k.sell')]);
    if (its.length && this._atSpot(W) && !W.sell) P.list.push(t('wc.store'));
    return true;
  }
  _atSpot(W) { const s = this.spots[W.k]; return s.cur === W.id && W.obj.position.distanceTo(this.spotPose(W.k).p) < STORE_D; }
  // ---------- Gabeln (vehicles.onForks): Taschen quer zur Kiste, Gabel mittig ----------
  forkOk(V, W) {
    const fm = V.M.marks.m_fork; if (!fm) return false;
    const lp = _v.copy(W.obj.position).applyMatrix4(_m.copy(V.obj.matrixWorld).invert());
    if (Math.abs(lp.x - fm.p.x) > .16) return false;
    const a = _v.copy(ZA).applyQuaternion(W.obj.quaternion), f = _v2.copy(ZA).applyQuaternion(V.obj.quaternion);
    return Math.abs(a.dot(f)) > .9;
  }
  // ---------- Fächer für Personal/Roboter (zones.js) ----------
  slots() {
    const key = this.app.time; if (this._sc && this._sck === key) return this._sc;
    const out = [];
    for (const W of this.list) {
      if (W.truck != null || !W.body || this.coupled(W) || W.sell) continue;   // für den Ankauf markiert: kein Bestand
      const I = this.inner(W), p = I.floor;
      out.push({ id: 'wc:' + W.id, kind: 'wcrate', st: null, mark: null, label: null, p, q: I.q, qi: I.q.clone().invert(), area: { ...I.area, front: true },
        front: ZA.clone().applyQuaternion(I.q), r: Math.hypot(I.area.w, I.area.d, I.area.h) / 2 + .6, wc: W });
    }
    this._sc = out; this._sck = key; return out;
  }
  slot(id) { return typeof id === 'string' && id.startsWith('wc:') ? this.slots().find(s => s.id === id) || null : null; }
  // steht eine Kiste auf diesem Platz (Hochregal-Palettenplatz)? Dann ist er kein Fach für Personal/Roboter
  occupies(p) { for (const W of this.list) if (W.truck == null && Math.hypot(W.obj.position.x - p.x, W.obj.position.z - p.z) < .55 && Math.abs(W.obj.position.y - p.y) < .45) return true; return false; }
  // ---------- Lkw ----------
  onBed(T) {
    if (!T?.obj) return [];
    T.obj.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(T.obj.matrixWorld).invert(), bb = this.app.stations.bedBox(T);
    return this.list.filter(W => W.truck == null && W.body && !this.coupled(W) && bb.containsPoint(W.obj.position.clone().applyMatrix4(inv)));
  }
  // Inhalt (Liste {key, mods}) → offene Aufträge, die er GENAU erfüllt. {ok, cids} oder {ok:false, err:'wcExtra'|'wcShort'|'wcNone', n[, id]}
  // Teillieferungen gibt es nicht: deckt der Inhalt einen Auftrag nur teilweise, bleibt er offen (wcShort nennt den Auftrag und was fehlt).
  alloc(items) {
    const eco = this.app.eco, pool = new Map();
    for (const it of items) { const k = kindId(it.key, it.mods || []); pool.set(k, (pool.get(k) || 0) + 1); }
    const total = items.length;
    const cands = eco.contracts().filter(c => c.status === 'open' && !eco.S.trucks.some(t => t.load.includes(c.id))).slice(0, 10);
    let best = null;
    for (let mask = 1; mask < 1 << cands.length; mask++) {
      const left = new Map(pool), cids = []; let ok = true, used = 0, pay = 0;
      for (let i = 0; i < cands.length && ok; i++) {
        if (!(mask & 1 << i)) continue;
        const c = cands[i]; cids.push(c.id); pay += c.pay;
        for (const l of c.lines) { const k = kindId(l.key, l.mods || []), n = left.get(k) || 0; if (n < l.qty) { ok = false; break; } left.set(k, n - l.qty); used += l.qty; }
      }
      if (!ok) continue;
      const rest = total - used;
      if (!best || rest < best.rest || (rest === best.rest && pay > best.pay)) best = { cids, rest, pay };
    }
    if (!best) {
      let part = null;   // Auftrag, zu dem am meisten passt
      for (const c of cands) {
        let has = 0, miss = 0;
        for (const l of c.lines) { const n = Math.min(l.qty, pool.get(kindId(l.key, l.mods || [])) || 0); has += n; miss += l.qty - n; }
        if (has && (!part || has > part.has || (has === part.has && miss < part.n))) part = { id: c.id, has, n: miss };
      }
      return part ? { ok: false, err: 'wcShort', id: part.id, n: part.n } : { ok: false, err: 'wcNone', n: total };
    }
    if (best.rest > 0) return { ok: false, err: 'wcExtra', n: best.rest };
    return { ok: true, cids: best.cids };
  }
  _dispatch(T, orig) {
    const crates = this.onBed(T); if (!crates.length) return orig(T);
    const a = this.app, S = a.stations, eco = a.eco, tr = eco.S.trucks[T.i];
    if (!tr || tr.status !== 'dock') return { ok: false, err: 'busy' };
    const on = S.casesOnBed(T), sealed = on.filter(C => C.sealed);
    const held = new Set(), contents = crates.map(W => this.itemsIn(W));
    for (const its of contents) for (const it of its) held.add(it);
    const inv = new THREE.Matrix4().copy(T.obj.matrixWorld).invert(), bb = S.bedBox(T);
    const loose = [...a.items.map.values()].some(it => it.state === 'free' && !held.has(it) && bb.containsPoint(it.pose.p.clone().applyMatrix4(inv)));
    if (loose || on.length > sealed.length || contents.some(its => !its.length)) return { ok: false, err: 'clutter' };
    // markierte Kisten gehen an den Großabnehmer (Preis jetzt festgeschrieben) – nur der Inhalt der übrigen zählt für Aufträge
    const sale = { pay: 0, n: 0, w: 0, a: 0 }, forC = [];
    crates.forEach((W, i) => { if (!W.sell) { forC.push(...contents[i]); return; } const q = this.quote(W, contents[i]); sale.pay += q.pay; sale.n += q.n; sale[W.k] += q.n; });
    const al = forC.length ? this.alloc(forC) : { ok: true, cids: [] }; if (!al.ok) return al;
    const cids = sealed.map(C => C.cid).concat(al.cids);
    if (cids.length > eco.truckCap()) return { ok: false, err: 'cap' };
    for (const C of sealed) eco.setStatus(C.cid, 'loaded');
    for (const id of al.cids) eco.setStatus(id, 'loaded');
    const res = eco.dispatch(tr.id, cids, sale.n ? sale : null);
    if (!res.ok) { for (const C of sealed) eco.setStatus(C.cid, 'sealed'); for (const id of al.cids) eco.setStatus(id, 'open'); return res; }
    for (const C of sealed) a.cases.attach(C, T);
    // offene Auftragskisten der mit Holzkisten gelieferten Aufträge: weg (Packplatz frei); was schon darin lag, wurde NICHT geliefert und bleibt als Ware liegen
    for (const id of al.cids) {
      const C = a.cases.ofContract(id); if (!C || C.sealed || C.carried || C.state !== 'world') continue;
      const left = a.cases.itemsIn(C); a.cases.remove(C); for (const it of left) it.body?.wakeUp();
    }
    crates.forEach((W, i) => this._ship(W, T, W.sell ? [] : al.cids, contents[i]));
    a.events?.('truckLoaded', { T }); a.events?.('wcShipped', { n: crates.length, cids: al.cids, items: held.size, sold: sale.n, pay: sale.pay });
    if (sale.n) { a.ui?.toast(a.t('wc.sell.shipped', { n: crates.filter(W => W.sell).length, pay: fmt(sale.pay) }), 'info'); a.events?.('wcSold', { ...sale, T: T.i }); }
    a.audio?.play('truck'); return { ok: true, n: sealed.length + crates.length, sale: sale.n ? sale : null };
  }
  _ship(W, T, cids, its) {
    for (const it of its) this.app.items.remove(it);
    if (W.body) { this.app.phys.removeBody(W.body); W.body = null; }
    W.truck = T.i; W.cids = cids.slice(); W.sold = !!W.sell; W.want = W.open = 0; this._lidPose(W);
    T.obj.updateMatrixWorld(true); _m.copy(T.obj.matrixWorld).invert().multiply(W.obj.matrixWorld);
    T.obj.add(W.obj); _m.decompose(W.obj.position, W.obj.quaternion, _v);
    for (const k of KINDS) if (this.spots[k].cur === W.id) this.spots[k].cur = null;
  }
  // ---------- Ankauf (Großabnehmer) ----------
  // voll: höchstens cap Teile – oder von keiner enthaltenen Sorte passt noch ein Stück hinein (große Kaliber)
  isFull(W, its = this.itemsIn(W)) {
    if (!its.length) return false; if (its.length >= FILL[W.k].cap) return true;
    const kinds = [...new Map(its.map(it => [it.key, it])).values()];
    return kinds.every(x => !this.fits(W, its.concat(x)));
  }
  quote(W, its = this.itemsIn(W)) { return this.app.eco.buyerQuote(W.k, its.map(it => ({ key: it.key, mods: it.mods || [] })), this.isFull(W, its)); }
  // markieren/aufheben (quiet: ohne Meldung, z. B. Kiste leer geräumt)
  mark(W, on, quiet = false) {
    on = !!on; if (W.sell === on || W.truck != null) return false;
    if (on && !this.itemsIn(W).length) return false;
    W.sell = on;
    if (on) { if (W.want > .5 && !this.coupled(W)) this.setLid(W, false); this._tagDraw(W); } else this._untag(W);
    const a = this.app;
    if (!quiet) {
      if (on) { const q = this.quote(W); a.ui?.toast(a.t('wc.sell.on', { pay: fmt(q.pay), pct: Math.round(q.rate * 100) }), 'info'); }
      else a.ui?.toast(a.t('wc.sell.off'), '');
      a.audio?.play(on ? 'clack' : 'ui_click', { vol: .6 });
    }
    a.events?.('wcMark', { k: W.k, id: W.id, on, quiet });
    return true;
  }
  _markKey(ia) {
    if (this._busy(ia)) return false;
    const W = this._tCrate(ia); if (!W) return false;
    if (this.coupled(W)) return true;
    if (!W.sell && !this.itemsIn(W).length) { this._deny('wc.sell.empty'); return true; }
    this.mark(W, !W.sell); return true;
  }
  // Verkaufszettel vorn (m_label) + Sprühzeichen auf dem Deckel (m_top); Zettel nur neu zeichnen, wenn sich Text/Preis ändern
  _tagDraw(W) {
    if (!W.sell) return;
    const a = this.app, t = a.t, its = W.truck == null ? this.itemsIn(W) : null;
    const q = its ? this.quote(W, its) : W.tag?.q || { pay: 0, rate: 0, n: 0, full: false };
    const lines = [t('wc.tag.head'), t(W.k === 'w' ? 'wc.tag.w' : 'wc.tag.a', { n: q.n }), q.full ? t('wc.tag.full', { pct: Math.round(q.rate * 100) }) : t('wc.tag.part', { pct: Math.round(q.rate * 100) }),
      '$' + fmt(q.pay), t('wc.tag.to')];
    const key = lines.join('|');
    if (!W.tag) W.tag = this._tagBuild(W);
    W.tag.q = q;
    if (W.tag.key === key) return;
    W.tag.key = key; this._tagPaint(W.tag.cv, lines, W.id); W.tag.tex.needsUpdate = true;
  }
  _tagBuild(W) {
    const t = this.tpl(W.k), grp = new THREE.Group(); grp.name = 'wc_selltag';
    // Zettel: leicht gewölbt, untere rechte Ecke hebt sich ab
    const TW = W.k === 'w' ? .23 : .18, TH = TW * .62, geo = new THREE.PlaneGeometry(TW, TH, 10, 6), pos = geo.attributes.position;
    for (let i = 0; i < pos.count; i++) {
      const u = pos.getX(i) / TW + .5, v = .5 - pos.getY(i) / TH;   // 0…1 von links oben
      pos.setZ(i, .0015 * Math.sin(u * Math.PI) + .012 * Math.max(0, u - .6) ** 2 * Math.max(0, v - .5) ** 2 * 25);
    }
    geo.computeVertexNormals();
    const cv = document.createElement('canvas'); cv.width = 512; cv.height = Math.round(512 * .62);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
    const paper = new THREE.MeshStandardMaterial({ map: tex, roughness: .88, metalness: 0, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 });
    const sheet = new THREE.Mesh(geo, paper); sheet.receiveShadow = true; sheet.castShadow = false;
    const lm = t.marks?.m_label, lp = lm ? lm.p.clone() : new THREE.Vector3(0, t.floor.y + t.area.h * .45, t.size.z / 2);
    sheet.position.copy(lp).add(new THREE.Vector3(0, 0, .0035)); sheet.rotation.z = W.k === 'w' ? -.035 : .03; grp.add(sheet);
    // zwei Heftklammern oben (Draht mit umgebogenen Beinen)
    const steel = A.flatMat('wc_staple', 0xb7bcc2, .35, .85);
    for (const sx of [-1, 1]) {
      const st = new THREE.Group();
      const bar = new THREE.Mesh(new THREE.BoxGeometry(.013, .0012, .0012), steel); st.add(bar);
      for (const ex of [-1, 1]) { const leg = new THREE.Mesh(new THREE.BoxGeometry(.0012, .0012, .003), steel); leg.position.set(ex * .006, 0, -.0015); st.add(leg); }
      st.position.set(sx * (TW / 2 - .022), TH / 2 - .012, .0024); st.rotation.z = sx * .18 + .05; sheet.add(st);
    }
    // Sprühzeichen auf dem Deckel (Kreis mit $, Sprühnebel) – folgt dem Deckel
    let spray = null;
    if (W.lid) {
      const sc = document.createElement('canvas'); sc.width = sc.height = 256; this._sprayPaint(sc, W.id);
      const st = new THREE.CanvasTexture(sc); st.colorSpace = THREE.SRGBColorSpace;
      const S = W.k === 'w' ? .25 : .19, sg = new THREE.PlaneGeometry(S, S); sg.rotateX(-Math.PI / 2);
      spray = new THREE.Mesh(sg, new THREE.MeshStandardMaterial({ map: st, transparent: true, alphaTest: .04, depthWrite: false, roughness: .7, polygonOffset: true, polygonOffsetFactor: -3 }));
      // m_top = Oberkante der Leisten; gesprüht auf die Bretter in eine freie Fläche vorn rechts (Waffenkiste: zwischen Mittelleiste und Diagonale,
      // Munitionskiste: vor dem gelben Band) – nicht unter/über den Leisten (b_woodcrate.py: Deckel)
      const tm = t.marks?.m_top, tp = tm ? tm.p.clone() : new THREE.Vector3(0, t.top, 0);
      const M = new THREE.Matrix4().copy(t.lidM).invert().multiply(new THREE.Matrix4().compose(tp.add(new THREE.Vector3(W.k === 'w' ? .2 : .17, -.0165, W.k === 'w' ? .26 : .19)), new THREE.Quaternion().setFromAxisAngle(UP, (W.id % 7 - 3) * .1), _s));
      M.decompose(spray.position, spray.quaternion, new THREE.Vector3()); spray.receiveShadow = true; spray.renderOrder = 2;
      W.lid.add(spray);
    }
    W.obj.add(grp);
    return { grp, sheet, spray, cv, tex, key: '' };
  }
  _untag(W) {
    const T = W.tag; if (!T) return; W.tag = null;
    T.grp.parent?.remove(T.grp); T.spray?.parent?.remove(T.spray);
    T.tex.dispose(); T.sheet.material.dispose(); T.sheet.geometry.dispose();
    if (T.spray) { T.spray.material.map?.dispose(); T.spray.material.dispose(); T.spray.geometry.dispose(); }
  }
  // Zettel: Kraftpapier, roter Kopf, Art/Menge, Kurs, Preis groß (Filzstift), Stempel, Lochrand
  _tagPaint(cv, L, seed) {
    const g = cv.getContext('2d'), W = cv.width, H = cv.height; let r = seed * 9301 + 49297; const rnd = () => ((r = (r * 9301 + 49297) % 233280) / 233280);
    g.fillStyle = '#efe6cf'; g.fillRect(0, 0, W, H);
    for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${rnd() < .5 ? '120,95,60' : '255,250,235'},${.04 + rnd() * .06})`; g.fillRect(rnd() * W, rnd() * H, 1 + rnd() * 2, 1 + rnd() * 2); }   // Fasern
    g.fillStyle = 'rgba(110,80,40,.10)'; g.fillRect(0, H * .58, W, 2);   // Knick
    g.strokeStyle = 'rgba(70,55,35,.55)'; g.lineWidth = 3; g.setLineDash([10, 7]); g.strokeRect(10, 10, W - 20, H - 20); g.setLineDash([]);
    g.fillStyle = '#b3261e'; g.fillRect(10, 10, W - 20, 64);
    g.fillStyle = '#f7efe0'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '400 46px "Black Ops One", Impact, sans-serif'; g.fillText(L[0], W / 2, 44);
    g.fillStyle = '#26221c'; g.textAlign = 'left'; g.font = '700 34px "Barlow Condensed", "Arial Narrow", sans-serif'; g.fillText(L[1], 30, 104);
    g.fillStyle = '#5a4c38'; g.font = '600 28px "Barlow Condensed", "Arial Narrow", sans-serif'; g.fillText(L[2], 30, 140);
    g.save(); g.translate(30, 220); g.rotate(-.04); g.fillStyle = '#1d2a6b'; g.font = 'italic 700 86px "Barlow Condensed", "Arial Narrow", sans-serif'; g.fillText(L[3], 0, 0);
    const pw = g.measureText(L[3]).width; g.strokeStyle = '#1d2a6b'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, 42); g.quadraticCurveTo(pw / 2, 50, pw + 6, 38); g.stroke(); g.restore();   // Filzstift, unterstrichen
    g.fillStyle = '#5a4c38'; g.font = '600 24px "Barlow Condensed", "Arial Narrow", sans-serif'; g.fillText(L[4], 30, H - 32);
    // Stempel rechts unten (verblasst, schief)
    g.save(); g.translate(W - 92, H - 92); g.rotate(-.35); g.globalAlpha = .55; g.strokeStyle = '#b3261e'; g.lineWidth = 6; g.beginPath(); g.arc(0, 0, 52, 0, Math.PI * 2); g.stroke();
    g.lineWidth = 2.5; g.beginPath(); g.arc(0, 0, 41, 0, Math.PI * 2); g.stroke(); g.fillStyle = '#b3261e'; g.textAlign = 'center'; g.font = '400 30px "Black Ops One", Impact, sans-serif'; g.fillText('C&C', 0, 2);
    g.globalAlpha = 1; g.restore();
  }
  // Sprühfarbe: Kreis mit Dollarzeichen, weicher Rand, Sprühnebel-Punkte (transparenter Grund)
  _sprayPaint(cv, seed) {
    const g = cv.getContext('2d'), S = cv.width; let r = seed * 7919 + 17; const rnd = () => ((r = (r * 9301 + 49297) % 233280) / 233280);
    g.clearRect(0, 0, S, S); g.lineCap = 'round'; g.lineJoin = 'round';
    const col = a => `rgba(226,74,28,${a})`;
    for (const [w, a] of [[30, .12], [20, .35], [13, .9]]) {
      g.strokeStyle = col(a); g.lineWidth = w;
      g.beginPath(); g.arc(S / 2, S / 2, S * .36, .2, Math.PI * 2 - .15); g.stroke();
      g.font = `400 ${S * .55}px "Black Ops One", Impact, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
      if (w < 25) { g.lineWidth = w * .55; g.strokeText('$', S / 2, S / 2 + 6); }
    }
    g.fillStyle = col(.95); g.font = `400 ${S * .55}px "Black Ops One", Impact, sans-serif`; g.fillText('$', S / 2, S / 2 + 6);
    for (let i = 0; i < 420; i++) { const a = rnd() * Math.PI * 2, d = S * (.2 + rnd() * .3); g.fillStyle = col(.15 + rnd() * .5); g.beginPath(); g.arc(S / 2 + Math.cos(a) * d, S / 2 + Math.sin(a) * d, .6 + rnd() * 1.6, 0, Math.PI * 2); g.fill(); }
  }
  // ---------- pro Bild ----------
  update(dt) {
    if (!this.app.eco) return;
    if (this.app.coop?.guest) { this._guestFrame(dt); return; }
    for (const W of this.list) {
      if (W.truck != null) continue;
      const cp = this.coupled(W);
      if (W.body && !cp) {
        const p = W.body.translation(), r = W.body.rotation(); W.obj.position.set(p.x, p.y, p.z); W.obj.quaternion.set(r.x, r.y, r.z, r.w);
        if (p.y < -5) { W.body.setTranslation({ x: p.x, y: 1, z: p.z }, true); W.body.setLinvel({ x: 0, y: 0, z: 0 }, true); }
      }
      if (W.slot && (cp || !this._fixed(W))) W.slot = null;   // Gabel/Hubwagen hat sie gehoben → Einrasten gelöst
      if (cp) { W.want = 0; W.moved = true; W.rest = 0; }
      else {
        if (W.want > .5 && this.covered(W)) W.want = 0;   // Kiste obendrauf: Deckel zu
        if (W.body && W.bodyLid !== (W.want < .5) && !this._moving(W)) this._body(W);   // Deckel-Kollision passend zum Deckel
      }
      W.open += (W.want - W.open) * Math.min(1, dt * 6); this._lidPose(W);
    }
    this._snapAll(dt);
    if ((this.t += dt) >= .5) { this._spots(this.t); this.t = 0; }
    if ((this.tidyT += dt) >= .25) { this._autoTidy(this.tidyT); this.tidyT = 0; }
  }
  _moving(W) { const v = W.body?.linvel(); return !!v && Math.hypot(v.x, v.y, v.z) > .15; }
  // ---------- Kistenlager: Bodenplätze spot_crate_<k>_<n> (Halle 2, Ausbau cratestore) ----------
  storeSpots() {
    const sp = this.app.world?.spots; if (!sp || !this.app.eco?.has?.('cratestore')) return [];
    const n = Object.keys(sp).length; if (this._ss && this._ssN === n) return this._ss;
    this._ssN = n;
    return (this._ss = Object.entries(sp).filter(([nm]) => /^spot_crate_[wa]_\d+$/.test(nm)).map(([nm, S]) => ({ n: nm, p: S.p, q: S.q, yaw: yawOf(S.q), k: S.ud?.kind || nm[11], stack: Math.max(1, +(S.ud?.stack || 2)) })));
  }
  // steht eine andere Kiste obendrauf?
  covered(W) {
    const t = this.tpl(W.k), p = W.obj.position;
    for (const U of this.list) {
      if (U === W || U.truck != null || this.coupled(U)) continue;
      const q = U.obj.position, dy = q.y - p.y;
      if (Math.abs(q.x - p.x) < .45 && Math.abs(q.z - p.z) < .45 && dy > t.top - .15 && dy < t.top + .3) return true;
    }
    return false;
  }
  // Zielplatz zum Einrasten: {S, l, q} | {full: stack} | null
  _snapTarget(W) {
    const t = this.tpl(W.k), p = W.obj.position, up = _v.copy(UP).applyQuaternion(W.obj.quaternion); if (up.y < .97) return null;
    let best = null, bd = SNAP_R;
    for (const S of this.storeSpots()) {
      if (S.k !== W.k) continue;
      const d = Math.hypot(S.p.x - p.x, S.p.z - p.z); if (d >= bd) continue;
      const l = Math.round((p.y - S.p.y) / t.top); if (l < 0 || Math.abs(p.y - (S.p.y + l * t.top)) > SNAP_Y) continue;
      bd = d; best = { S, l };
    }
    if (!best) return null;
    const { S, l } = best;
    let dy = wrapA(yawOf(W.obj.quaternion) - S.yaw); const flip = Math.abs(dy) > Math.PI / 2; if (flip) dy = wrapA(dy - Math.PI);   // Taschen vorn und hinten offen
    if (Math.abs(dy) > SNAP_A) return null;
    if (l >= S.stack) return { full: S.stack };
    const at = lv => this.list.find(U => U !== W && U.slot?.n === S.n && U.slot.l === lv);
    if (at(l) || (l > 0 && !at(l - 1))) return null;   // Platz belegt / darunter (noch) keine eingerastete Kiste
    const q = S.q.clone(); if (flip) q.multiply(_q.setFromAxisAngle(UP, Math.PI));
    return { S, l, q };
  }
  // Kiste exakt auf den Platz setzen (Ware darin wandert mit), fester Körper
  _snap(W, tg) {
    const t = this.tpl(W.k), its = this.itemsIn(W), p = tg.S.p.clone(); p.y += tg.l * t.top + .0005;
    const D = new THREE.Matrix4().compose(p, tg.q, _s).multiply(new THREE.Matrix4().compose(W.obj.position, W.obj.quaternion, _s).invert());
    W.obj.position.copy(p); W.obj.quaternion.copy(tg.q); W.slot = { n: tg.S.n, l: tg.l }; W.rest = 0;
    this._body(W, true);
    const pp = new THREE.Vector3(), qq = new THREE.Quaternion(), ss = new THREE.Vector3();
    for (const it of its) { _m.compose(it.pose.p, it.pose.q, _s).premultiply(D).decompose(pp, qq, ss); this.app.items.free(it, pp.clone(), qq.clone(), { sleep: true }); }
    if (tg.l > 0) for (const L of this.list) if (L.slot?.n === tg.S.n && L.slot.l === tg.l - 1) L.want = 0;   // untere Kiste: Deckel zu
    this.auto.forget(W.id); W.moved = false;
    this.app.audio?.play('clack', { vol: .5 }); this.app.events?.('wcSnap', { k: W.k, spot: tg.S.n, l: tg.l });
  }
  // ruhende Kisten in der Nähe eines Lagerplatzes einrasten (now: ohne Ruhezeit, nach dem Laden)
  _snapAll(dt, now = false) {
    if (!this.storeSpots().length) return;
    const list = this.list.filter(W => !W.slot && W.truck == null && W.body && !this.coupled(W)).sort((a, b) => a.obj.position.y - b.obj.position.y);
    for (const W of list) {
      if (!now && (this._moving(W) || (W.rest += dt) < SNAP_REST)) { if (this._moving(W)) W.rest = 0; continue; }
      const tg = this._snapTarget(W); if (!tg) { W.full = 0; continue; }
      if (tg.full) { if (!W.full) { W.full = tg.full; this.app.ui?.toast(this.app.t('wc.stackFull', { n: tg.full }), 'bad'); } continue; }
      this._snap(W, tg);
    }
  }
  // nach dem Umsetzen (Gabel, Schieben) die Ware wieder ordentlich legen; neue Ware nach dem Hineinwerfen einräumen
  _autoTidy(dt) {
    const a = this.app;
    for (const W of this.list) {
      if (W.truck != null || !W.body || this.coupled(W)) continue;
      if (this._moving(W)) { W.moved = true; continue; }
      if (W.moved) { W.moved = false; this.auto.forget(W.id); }
      this.auto.step(W.id, this.itemsIn(W), dt, its => {
        if (its.some(it => a.automation?.busyIt?.has(it.id) || a.staff?.res?.has('i' + it.id))) return false;
        if (!this.fits(W, its)) return true;
        this.lay(W, its);
      });
    }
  }
  // Füllplätze: eingelagerte Kiste erkennen, neue leere Kiste hinstellen; Kisten auf dem Lkw nach der Lieferung entfernen
  _spots(dt) {
    const eco = this.app.eco;
    for (const W of [...this.list]) {
      if (W.truck == null) continue;
      const tr = eco.S.trucks[W.truck];
      if (W.sold ? !tr || tr.status !== 'out' || !tr.sale : !tr || tr.status === 'dock' || W.cids.every(id => !eco.contract(id) || eco.contract(id).status === 'shipped')) this._remove(W);   // Ankauf: bei Ankunft/Überfall weg
    }
    for (const W of this.list) if (W.sell && W.truck == null) { if (!this.itemsIn(W).length) this.mark(W, false, true); else this._tagDraw(W); }   // leer → Markierung weg · Zettel aktuell (Kurs, Inhalt)
    if (!this.active()) return;
    for (const k of KINDS) {
      const S = this.spots[k], sp = this.spotPose(k);
      let W = S.cur != null ? this.byId(S.cur) : null;
      if (S.cur != null && !W) S.cur = null;
      if (W && W.truck == null && !this.coupled(W) && !this._moving(W) && W.obj.position.distanceTo(sp.p) >= STORE_D) {
        if (this.itemsIn(W).length) { this.app.ui?.toast(this.app.t('wc.stored'), 'info'); this.app.events?.('wcStored', { k }); }
        else this.app.events?.('wcAway', { k, id: W.id });   // leer weggefahren/verladen: Ersatz (begrenzt, siehe unten)
        S.cur = null; W = null; S.note = true;
      }
      if (W) { S.wait = 0; continue; }
      const spare = this.empties(k);
      if (spare >= EMPTY_MAX) { S.wait = 0; if (S.note) this.app.ui?.toast(this.app.t('wc.spare', { n: spare }), 'info'); S.note = false; continue; }   // genug leere Kisten unterwegs
      S.note = false;
      if (!this._spotFree(k, sp)) { S.wait = 0; continue; }
      if ((S.wait += dt) < SPAWN_WAIT) continue;
      S.wait = 0; S.cur = this._make(k, sp.p.clone().setY(sp.p.y + .01), sp.q.clone()).id; this.app.events?.('wcSpawn', { k, id: S.cur });
    }
  }
  // leere Kisten dieser Art (nicht auf dem Lkw) – höchstens EMPTY_MAX, dann kein Ersatz am Füllplatz
  empties(k) { return this.list.filter(W => W.k === k && W.truck == null && !this.itemsIn(W).length).length; }
  _spotFree(k, sp) {
    const t = this.tpl(k), h = new THREE.Vector3(t.size.x / 2 - .02, t.top / 2, t.size.z / 2 - .02);
    const c = new THREE.Vector3(0, t.top / 2 + .04, 0).applyQuaternion(sp.q).add(sp.p);
    if (this.app.phys.inBox(c, h, sp.q).length) return false;
    for (const V of Object.values(this.app.vehicles?.V || {})) if (V.pos.distanceTo(sp.p) < Math.max(t.size.x, t.size.z) / 2 + 1) return false;
    return true;
  }
  // ---------- Koop (Gast: Kisten folgen dem Host) ----------
  coopState() {
    if (!this.list.length) return [];
    return this.list.map(W => [W.id, W.k, ...W.obj.position.toArray().map(r3), ...W.obj.quaternion.toArray().map(r5), W.want > .5 ? 1 : 0, W.truck ?? -1, W.sell ? 1 : 0]);
  }
  coopApply(rows) {
    const keep = new Set();
    for (const [id, k, x, y, z, qx, qy, qz, qw, open, truck, sell] of rows || []) {
      if (!FILL[k]) continue; keep.add(id);
      const p = new THREE.Vector3(x, y, z), q = new THREE.Quaternion(qx, qy, qz, qw);
      let W = this.byId(id);
      if (!W) { W = this._make(k, p, q, id, open); }
      W.want = open; if (!!sell !== W.sell) { W.sell = !!sell; if (W.sell) this._tagDraw(W); else this._untag(W); }
      if (truck >= 0) {
        const T = this.app.stations.trucks[truck];
        if (W.body) { this.app.phys.removeBody(W.body); W.body = null; }
        if (T?.obj && W.obj.parent !== T.obj) { W.obj.parent?.remove(W.obj); T.obj.add(W.obj); }
        W.truck = truck; W.obj.position.copy(p); W.obj.quaternion.copy(q); W.tgt = null; continue;
      }
      if (W.truck != null || !W.body) { W.truck = null; W.obj.parent?.remove(W.obj); this.app.scene.add(W.obj); W.obj.position.copy(p); W.obj.quaternion.copy(q); this._body(W); }
      W.tgt = { p, q };
    }
    for (const W of [...this.list]) if (!keep.has(W.id)) this._remove(W);
  }
  _guestFrame(dt) {
    const k = Math.min(1, dt * 12);
    for (const W of this.list) {
      if (W.tgt && W.body) {
        W.obj.position.lerp(W.tgt.p, k); W.obj.quaternion.slerp(W.tgt.q, k);
        W.body.setNextKinematicTranslation(W.obj.position); W.body.setNextKinematicRotation(W.obj.quaternion);
      }
      W.open += (W.want - W.open) * Math.min(1, dt * 6); this._lidPose(W);
    }
    if ((this.t += dt) >= .5) { this.t = 0; for (const W of this.list) if (W.sell) this._tagDraw(W); }   // Zettel (Kurs/Inhalt) wie beim Host
  }
  kinAll() { for (const W of this.list) if (W.body) W.body.setBodyType(this.app.phys.R.RigidBodyType.KinematicPositionBased, true); }
  // ---------- Speichern ----------
  save() {
    return { n: this.nextId, cur: { w: this.spots.w.cur, a: this.spots.a.cur },
      c: this.list.filter(W => W.truck == null).map(W => [W.id, W.k, ...W.obj.position.toArray().map(r3), ...W.obj.quaternion.toArray().map(r5), W.want > .5 ? 1 : 0, W.sell ? 1 : 0]) };
  }
  load(d) {
    for (const W of [...this.list]) this._remove(W);
    if (!d) return;
    for (const row of d.c || []) {
      const [id, k, x, y, z, qx, qy, qz, qw, open, sell] = row; if (!FILL[k]) continue;
      const W = this._make(k, new THREE.Vector3(x, y, z), new THREE.Quaternion(qx, qy, qz, qw), id, open ? 1 : 0);
      if (sell) { W.sell = true; this._tagDraw(W); }   // Inhalt liegt schon (Ware vor den Modulen geladen)
    }
    this.nextId = Math.max(this.nextId, +d.n || 1);
    for (const k of KINDS) { const id = d.cur?.[k]; this.spots[k].cur = id != null && this.byId(id) ? id : null; this.spots[k].wait = 0; }
    if (!this.app.coop?.guest) this._snapAll(0, true);   // Kisten im Lager gleich wieder einrasten (Stapel stehen sofort fest)
  }
  clear() {
    for (const W of [...this.list]) this._remove(W);
    this.list = []; this.nextId = 1; this.auto.clear(); this._sc = null; this._clearDeco();
    for (const k of KINDS) this.spots[k] = { cur: null, wait: 0 };
    for (const I of Object.values(this.ims)) { I.n = 0; I.free = []; for (const P of I.parts) P.im.count = 0; }
  }
}
