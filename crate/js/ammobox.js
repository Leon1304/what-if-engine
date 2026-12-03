// Offene Munitionsschachteln (Leon 03.12.2026: „Wenn ich Magazine fülle, sollen die Munitionskisten aufgehen und die Patronen darin weniger werden.“)
// Eine Schachtel/Dose, die gerade gefüllt wird oder schon angebrochen ist (defense.rounds < AMMO_BOX), zeichnet dieses Modul selbst statt als
// Instanz (items.js: it.hide → Nullmatrix): Körper + Innenleben (Teil inner) + Deckel/Verschlusshebel (Teile lid/latch, gehen in 0,35 s auf)
// + Patronen (round_<aid> als InstancedMesh im Raster der Marke m_rounds, mods.glb / b_mods.py). Weniger Patronen → weniger sichtbar,
// zuerst vorn links aus der obersten Lage. Volle, unberührte Schachteln bleiben zu (Instanz); angebrochene bleiben offen. Der Deckel öffnet
// nur so weit, wie Platz ist (Strahlen gegen Wand, Regal, Ware darüber). Keine Instanz (Hand, Kiste, Gürtel, Waffenraum …) → eigene Darstellung weg.
// Höchstens MAX gleichzeitig (die nächsten zur Kamera, gefüllte immer); weiter als NEAR/FAR m bleiben angebrochene Schachteln zu.
// Koop: Patronenzahlen kommen über defense ('dx'.r), laufende Füllvorgänge über 'dx'.P[aid].f → der Gast sieht dasselbe.
// Speichern: nichts Eigenes (Patronen stehen in defense.xd) – nach dem Laden sind angebrochene Schachteln sofort offen.
// Tests: app.ammobox.info(id) → {open, lid, lim, shown, n, cap} oder null · views.size
import * as THREE from 'three';
import * as A from './assets.js';
import { AMMO_BOX, AMMO } from './data.js';
import { G } from './physics.js';

const MAX = 14, NEAR = 9, FAR = 11, T_OPEN = .35, SCAN = .2;
const AXIS = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1), z: new THREE.Vector3(0, 1, 0) };   // Blender-Achse → three.js
const RAYG = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK);
const UPY = new THREE.Vector3(0, 1, 0);
const _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _v = new THREE.Vector3(), _w = new THREE.Vector3(), _o = new THREE.Vector3(), _cam = new THREE.Vector3();
const ease = x => x * x * (3 - 2 * x);
const hash = n => { const s = Math.sin(n * 12.9898 + 4.1) * 43758.5453; return s - Math.floor(s); };
const meshesOf = g => (g?.children || []).filter(m => m.isMesh).map(m => ({ geometry: m.geometry, material: m.material }));

export class AmmoBox {
  constructor() { this.name = 'ammobox'; this.views = new Map(); this.tpls = new Map(); this.scanT = 0; }
  init(app) {
    this.app = app; app.ammobox = this;
    this.root = new THREE.Group(); this.root.name = 'ammobox'; this.root.userData.noBatch = true; app.scene.add(this.root);
    // Shader vorab: je Schachtel eine Darstellung weit unter dem Boden (lightPool.warm() übersetzt alles Sichtbare; im Bild nie, Frustum)
    this.warm = new THREE.Group(); this.warm.position.set(0, -500, 0); this.root.add(this.warm);
    try { for (const aid of Object.keys(AMMO)) { const T = this.tpl(aid); if (T) { const V = this._make(null, T); V.ims.forEach(im => { im.count = 1; }); this.warm.add(V.g); } } } catch (e) { console.warn('[ammobox] warm', e); }
  }
  // ---------- Vorlage je Kaliber (aus mods.glb) ----------
  tpl(aid) {
    if (this.tpls.has(aid)) return this.tpls.get(aid);
    let T = null; const name = 'ammo_' + aid, r = A.tpl(name), rr = A.tpl('round_' + aid), mk = r && A.marks(r).m_rounds;
    if (r && rr && mk) {
      const inv = new THREE.Matrix4().copy(r.matrixWorld).invert(), parts = []; let inner = [];
      for (const [pn, node] of Object.entries(A.partNodes(name))) {
        if (pn === 'fill') continue;
        if (pn === 'inner') { inner = meshesOf(A.nodeGroup(node, true)); continue; }
        const M = new THREE.Matrix4().multiplyMatrices(inv, node.matrixWorld), p = new THREE.Vector3(), q = new THREE.Quaternion(); M.decompose(p, q, new THREE.Vector3());
        const P = { name: pn, meshes: meshesOf(A.nodeGroup(node, true)), p, q, axis: AXIS[node.userData.axis || 'x'], open: +node.userData.open || 0, tip: null, len: 0, span: 0 };
        if (pn === 'lid') {   // Richtung Scharnier → Deckelende (im Deckel-Rahmen), Länge, Breite entlang der Achse: für die Platzprüfung
          const bb = new THREE.Box3(); for (const m of P.meshes) { m.geometry.computeBoundingBox(); bb.union(m.geometry.boundingBox); }
          const c = bb.getCenter(new THREE.Vector3()), s = bb.getSize(new THREE.Vector3());
          P.tip = c.clone().addScaledVector(P.axis, -c.dot(P.axis)); P.len = P.tip.length() * 2; P.tip.normalize();
          P.span = Math.abs(s.dot(P.axis));
        }
        parts.push(P);
      }
      // Patronen-Raster (Blender-Achsen in der Marke) → Matrizen in Reihenfolge des Herausnehmens rückwärts (zuletzt entnommen zuerst)
      const ud = mk.ud, nx = +ud.nx || 1, ny = +ud.ny || 1, nz = +ud.nz || 1, px = +ud.px || 0, py = +ud.py || 0, pz = +ud.pz || 0, spin = +ud.spin;
      const sl = [];
      for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) sl.push({ i, j, k });
      sl.sort((a, b) => a.k - b.k || b.j - a.j || b.i - a.i);   // oberste Lage, vorn (−y Blender), links zuletzt
      const slots = sl.map((s, n) => {
        const off = new THREE.Vector3((s.i - (nx - 1) / 2) * px, s.k * pz, -(s.j - (ny - 1) / 2) * py);
        const q = mk.q.clone(); if (spin) q.multiply(new THREE.Quaternion().setFromAxisAngle(UPY, hash(n + 7 * s.k) * Math.PI * 2));
        return new THREE.Matrix4().compose(mk.p.clone().add(off), q, new THREE.Vector3(1, 1, 1));
      });
      T = { aid, cap: AMMO_BOX[aid] || 1, body: meshesOf(A.bodyGroup(name)), inner, parts, lid: parts.find(P => P.name === 'lid') || null,
        rounds: meshesOf(A.staticGroup('round_' + aid)), slots };
    }
    this.tpls.set(aid, T); return T;
  }
  _make(it, T) {
    const g = new THREE.Group(); g.userData.noBatch = true;
    const mesh = (m, shadow = true) => { const o = new THREE.Mesh(m.geometry, m.material); o.castShadow = shadow && !m.material.transparent; o.receiveShadow = true; return o; };
    for (const m of T.body) g.add(mesh(m));
    for (const m of T.inner) g.add(mesh(m, false));
    const pv = T.parts.map(P => { const o = new THREE.Group(); o.position.copy(P.p); o.quaternion.copy(P.q); for (const m of P.meshes) o.add(mesh(m)); g.add(o); return o; });
    const N = T.slots.length;
    const ims = T.rounds.map(r => {
      const im = new THREE.InstancedMesh(r.geometry, r.material, N); for (let i = 0; i < N; i++) im.setMatrixAt(i, T.slots[i]);
      im.count = N; im.computeBoundingSphere(); im.count = 0; im.castShadow = false; im.receiveShadow = true; g.add(im); return im;
    });
    return { it, T, g, pv, ims, want: 1, u: 0, lim: 1, limS: 1, limT: 0, lp: new THREE.Vector3(1e9, 0, 0), lq: new THREE.Quaternion(), shown: -1 };
  }
  // ---------- pro Bild ----------
  frame(dt) {
    const app = this.app; if (!app.items || !app.defense) return;
    if ((this.scanT -= dt) <= 0) { this.scanT = SCAN; this._scan(); }
    for (const V of this.views.values()) this._step(V, dt);
  }
  // laufende Füllvorgänge: Host aus defense.st, Gast aus dem Spiegel ('dx'.P[aid].f)
  _fills() {
    const D = this.app.defense, out = new Set();
    if (this.app.coop?.guest) { for (const pm of Object.values(D.mir?.P || {})) if (pm?.f) out.add(+pm.f); }
    else for (const s of D.st.values()) if (s.fill) out.add(s.fill.box);
    return out;
  }
  _scan() {
    const app = this.app, D = app.defense, items = app.items, fills = this._fills(), seen = new Set(), cand = [];
    app.camera.getWorldPosition(_cam);
    const consider = id => {
      if (seen.has(id)) return; seen.add(id);
      const it = items.map.get(id); if (!it || it.slot < 0 || !it.key.startsWith('a:')) return;
      const aid = it.key.slice(2), T = this.tpl(aid); if (!T) return;
      const fill = fills.has(id); if (!fill && D.rounds(it) >= T.cap) return;
      const d = it.pose.p.distanceTo(_cam); if (!fill && d > (this.views.has(id) ? FAR : NEAR)) return;
      cand.push({ it, T, d: fill ? -1 : d, fill });
    };
    for (const id of fills) consider(id);
    for (const [id, x] of D.xd) if (x.n != null) consider(id);
    cand.sort((a, b) => a.d - b.d); if (cand.length > MAX) cand.length = MAX;
    const want = new Set(cand.map(c => c.it.id));
    for (const V of this.views.values()) V.want = want.has(V.it.id) ? 1 : 0;
    for (const c of cand) {
      if (this.views.has(c.it.id)) continue;
      const V = this._make(c.it, c.T); V.u = c.fill ? 0 : 1;   // Füllen beginnt: Deckel geht auf · angebrochen (Laden, in Sichtweite): gleich offen
      this.views.set(c.it.id, V); this.root.add(V.g);
      c.it.hide = true; app.items._write(c.it);
      this._place(V); V.lim = V.limS = this._limit(V); V.limT = 0;
    }
  }
  _place(V) { V.g.position.copy(V.it.pose.p); V.g.quaternion.copy(V.it.pose.q); }
  _step(V, dt) {
    const it = V.it, app = this.app;
    if (app.items.map.get(it.id) !== it || it.slot < 0) return this._release(V);   // in die Hand, verpackt, weg …
    this._place(V);
    // Platz für den Deckel neu prüfen, wenn die Schachtel bewegt wurde (gedrosselt) und gelegentlich (etwas daraufgestellt)
    V.limT += dt;
    const moved = V.lp.distanceToSquared(it.pose.p) > 1e-4 || Math.abs(V.lq.dot(it.pose.q)) < .9995;
    if ((moved && V.limT > .25) || V.limT > 2) { V.lim = this._limit(V); V.limT = 0; }
    V.limS += Math.sign(V.lim - V.limS) * Math.min(Math.abs(V.lim - V.limS), dt * 3);
    // Deckel/Hebel
    const T = V.T;
    if (T.parts.length) V.u = Math.max(0, Math.min(1, V.u + (V.want ? 1 : -1) * dt / T_OPEN)); else V.u = V.want;
    if (!V.want && V.u <= 0) return this._release(V);
    const e = ease(V.u);
    T.parts.forEach((P, i) => { const a = P.open * e * (P === T.lid ? V.limS : 1); V.pv[i].quaternion.copy(P.q).multiply(_q.setFromAxisAngle(P.axis, a)); });
    // Patronen: Anteil der Füllung (volle Schachtel = alle Plätze)
    const n = app.defense.rounds(it), N = T.slots.length, k = n >= T.cap ? N : n > 0 ? Math.max(1, Math.ceil(n / T.cap * N)) : 0;
    if (k !== V.shown) { V.shown = k; for (const im of V.ims) im.count = k; }
  }
  // Wie weit darf der Deckel auf? Strahlen vom Scharnier in Deckelrichtung (drei Stellen entlang der Achse), eigene Ware ausgenommen
  _limit(V) {
    const P = V.T.lid, it = V.it; V.lp.copy(it.pose.p); V.lq.copy(it.pose.q);
    if (!P || !P.len || !this.app.phys) return 1;
    const qw = _q2.copy(it.pose.q).multiply(P.q), ax = _w.copy(P.axis).applyQuaternion(qw);
    const hinge = _o.copy(P.p).applyQuaternion(it.pose.q).add(it.pose.p);
    for (const f of [1, .86, .74, .62, .5, .38]) {
      const dir = _v.copy(P.tip).applyQuaternion(_q.setFromAxisAngle(P.axis, P.open * f)).applyQuaternion(qw);
      let hit = false;
      for (const s of [-.4, 0, .4]) {
        const o = { x: hinge.x + ax.x * P.span * s + dir.x * .004, y: hinge.y + ax.y * P.span * s + dir.y * .004, z: hinge.z + ax.z * P.span * s + dir.z * .004 };
        if (this.app.phys.ray(o, dir, P.len, RAYG, it.body || null)) { hit = true; break; }
      }
      if (!hit) return f;
    }
    return 0;
  }
  _release(V) {
    const it = V.it, app = this.app;
    this.views.delete(it.id); this.root.remove(V.g); for (const im of V.ims) im.dispose();
    it.hide = false; if (app.items.map.get(it.id) === it && it.slot >= 0) app.items._write(it);
  }
  clear() { for (const V of [...this.views.values()]) this._release(V); }
  // ---------- Tests ----------
  info(id) {
    const V = this.views.get(id); if (!V) return null;
    const P = V.T.lid, i = V.T.parts.indexOf(P);
    let lid = 0; if (P) { const q = V.pv[i].quaternion.clone().premultiply(P.q.clone().invert()); lid = 2 * Math.acos(Math.min(1, Math.abs(q.w))); }
    return { open: V.want, u: V.u, lid, lim: V.lim, shown: V.shown, slots: V.T.slots.length, n: this.app.defense.rounds(V.it), cap: V.T.cap, hidden: !!V.it.hide };
  }
}
