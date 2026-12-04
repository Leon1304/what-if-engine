// Sicherheitsnetz für lose Ware (Leon 03.12.2026: „Gegenstände verschwinden, wenn man sie wegwirft“).
// Begehbarkeitskarte: Flutfüllung ab dem Startpunkt (spot_spawn) auf 0,4-m-Raster, Zelle frei, wenn die Spielfigur (Kapsel ab Stufenhöhe) dort nichts
// Festes schneidet; Türen gelten als offen. Gebaut in Stücken über mehrere Bilder, neu nach jedem Ausbau (refresh).
// Reihum (wenige je Bild) wird jedes frei liegende Teil geprüft und an die nächste begehbare Stelle gelegt, wenn es
//  · in fester Geometrie steckt (innerer Kern 50 % schneidet Wand/Zaun/Maschine, bei zwei Prüfungen ≥ 0,4 s auseinander),
//  · unter den Boden gerutscht oder weit aus der Welt geflogen ist, oder
//  · ruhig liegt und von keiner begehbaren Stelle in Griffweite aus anvisiert werden kann (hinter Regal/Packtisch an der Wand,
//    in einem geschlossenen Gitterkäfig, über einen Zaun hinweg) – 2 s lang unverändert.
// Ware in/auf Behältern (Auftragskiste, Holzkiste, Sammelkiste, Palette, Fahrzeug) bleibt unberührt.
// Modul (app.use): name · refresh() · update(dt) (Host) · clear() · stats() · reachable(p) · nearestWalk(p)
import * as THREE from 'three';
import { G } from './physics.js';

const PER_FRAME = 40, SEE_PER_FRAME = 6, MIN_GAP = .4, UNSEEN_T = 2, REACH = 3.0, EYE = 1.62;
const SOLID = (0xffff << 16) | G.STATIC, BOXES = (0xffff << 16) | (G.CASE | G.TRUCK), ANY = (0xffff << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK);
const RS = .4, DOOR = /^(halldoor|labdoor|vaultdoor|shutter|estdoor)$/, BUILD_PER_FRAME = 2500;
const _v = new THREE.Vector3(), _d = new THREE.Vector3(), _q = new THREE.Quaternion();
const SLOTTED = new WeakMap();   // Besitzer (Station) → hat Fächer
const core = it => it._core || (it._core = it.K.boxes.map(b => ({ c: b.c, q: b.q, h: b.h.map(v => v * .5) })));

export class Rescue {
  constructor() { this.name = 'rescue'; this.i = 0; this.list = []; this.sus = new Map(); this.uns = new Map(); this.n = 0; this.log = []; this.map = null; this.job = null; }
  init(app) { this.app = app; }
  stats() { return { rescued: this.n, log: this.log.slice(-20), map: !!this.map }; }
  clear() { this.sus.clear(); this.uns.clear(); this.list = []; this.i = 0; }
  refresh() { this.map = null; this.job = null; this.uns.clear(); }
  // ---------- Begehbarkeitskarte ----------
  _startBuild() {
    const W = this.app.world, bb = new THREE.Box3();
    for (const s of Object.values(W.spots)) if (Math.abs(s.p.x) < 120 && Math.abs(s.p.z) < 120) bb.expandByPoint(s.p);
    if (bb.isEmpty()) return;
    bb.expandByScalar(12);
    const x0 = bb.min.x, z0 = bb.min.z, nx = Math.ceil((bb.max.x - x0) / RS), nz = Math.ceil((bb.max.z - z0) / RS);
    const m = { x0, z0, nx, nz, w: new Uint8Array(nx * nz) }, st = W.spots.spot_spawn?.p || W.spots.spot_pad?.p || this.app.player.pos;   // Startpunkt eines neuen Spiels: sicher begehbar
    const sx = Math.floor((st.x - x0) / RS), sz = Math.floor((st.z - z0) / RS); if (sx < 0 || sz < 0 || sx >= nx || sz >= nz) return;
    m.w[sx + sz * nx] = 1; this.job = { m, q: [sx + sz * nx] };
  }
  _freeAt(x, z) {
    const P = this.app.phys, R = P.R; this._cap ||= new R.Cuboid(.28, .66, .28);
    this._pass ||= c => !DOOR.test(P.owner.get(c.handle)?.type || '');
    let hit = false; P.world.intersectionsWithShape({ x, y: 1.02, z }, { x: 0, y: 0, z: 0, w: 1 }, this._cap, () => { hit = true; return false; }, undefined, SOLID, undefined, undefined, this._pass);
    return !hit;
  }
  _build() {
    const J = this.job, m = J.m; let k = 0;
    while (J.q.length && k < BUILD_PER_FRAME) {
      const c = J.q.pop(), x = c % m.nx, z = (c - x) / m.nx;
      for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const X = x + dx, Z = z + dz; if (X < 0 || Z < 0 || X >= m.nx || Z >= m.nz) continue;
        const n = X + Z * m.nx; if (m.w[n]) continue; k++;
        m.w[n] = this._freeAt(m.x0 + (X + .5) * RS, m.z0 + (Z + .5) * RS) ? 1 : 2; if (m.w[n] === 1) J.q.push(n);
      }
    }
    if (!J.q.length) { let n = 0; for (const v of m.w) if (v === 1) n++; m.n = n; this.map = m; this.job = null; if (n < 400) this.map = { ...m, bad: true }; }   // zu klein → Start lag eingesperrt: Karte nicht für „versteckt“ nutzen
  }
  _cell(p) { const m = this.map, x = Math.floor((p.x - m.x0) / RS), z = Math.floor((p.z - m.z0) / RS); return x < 0 || z < 0 || x >= m.nx || z >= m.nz ? -1 : x + z * m.nx; }
  _center(c, out = new THREE.Vector3()) { const m = this.map; return out.set(m.x0 + (c % m.nx + .5) * RS, 0, m.z0 + (Math.floor(c / m.nx) + .5) * RS); }
  reachable(p) { if (!this.map) return true; const c = this._cell(p); return c >= 0 && this.map.w[c] === 1; }
  // nächste begehbare Zelle (Ringsuche, ≤ 16 m)
  nearestWalk(p, skip = null) {
    const m = this.map; if (!m) return null;
    const ix = Math.floor((p.x - m.x0) / RS), iz = Math.floor((p.z - m.z0) / RS);
    for (let r = 0; r < 40; r++) {
      let best = -1, bd = 1e9;
      for (let dz = -r; dz <= r; dz++) for (let dx = -r; dx <= r; dx++) {
        if (Math.max(Math.abs(dx), Math.abs(dz)) !== r) continue;
        const x = ix + dx, z = iz + dz; if (x < 0 || z < 0 || x >= m.nx || z >= m.nz) continue;
        const c = x + z * m.nx; if (m.w[c] !== 1 || skip?.has(c)) continue;
        const d = dx * dx + dz * dz; if (d < bd) { bd = d; best = c; }
      }
      if (best >= 0) return best;
    }
    return null;
  }
  // Kann der Spieler das Teil von einer begehbaren Stelle aus anvisieren (Auge 1,62 m, Strahl bis zur Teilmitte ohne Festes dazwischen)?
  _seen(it) {
    const m = this.map, P = this.app.phys, c = _v.copy(it.K.center).applyQuaternion(it.pose.q).add(it.pose.p), r = Math.min(.3, it.K.size.length() * .3);
    const ix = Math.floor((c.x - m.x0) / RS), iz = Math.floor((c.z - m.z0) / RS), R = Math.ceil(REACH / RS);
    let tries = 0;
    for (let ring = 0; ring <= R && tries < 48; ring++) for (let dz = -ring; dz <= ring; dz++) for (let dx = -ring; dx <= ring; dx++) {
      if (Math.max(Math.abs(dx), Math.abs(dz)) !== ring) continue;
      const x = ix + dx, z = iz + dz; if (x < 0 || z < 0 || x >= m.nx || z >= m.nz || m.w[x + z * m.nx] !== 1) continue;
      const o = this._center(x + z * m.nx, new THREE.Vector3()).setY(EYE), dist = o.distanceTo(c); if (dist > REACH) continue;
      if (++tries > 48) break;
      _d.subVectors(c, o).normalize();
      const hit = P.ray(o, _d, Math.max(.01, dist - r), SOLID);
      if (!hit) return true;
    }
    return false;
  }
  // Kern der Ware (halbe Größe) in fester Geometrie? shelf=false: nur Körper OHNE Fächer zählen (steckt in Wand/Maschine);
  // shelf=true: nur Körper MIT Fächern (Ladenregal, Laborregal: shop.glb hat je Regal einen massiven Quader, die Ware liegt schlafend
  // in den Fächern darin – gewollt, gilt als sichtbar und darf nicht weggelegt werden)
  _solid(it, shelf) {
    const P = this.app.phys, R = P.R, q = it.pose.q, Q = { x: q.x, y: q.y, z: q.z, w: q.w }; let hit = false;
    for (const b of core(it)) {
      const c = _v.fromArray(b.c).applyQuaternion(q).add(it.pose.p), bq = _q.fromArray(b.q).premultiply(q);
      P.world.intersectionsWithShape({ x: c.x, y: c.y, z: c.z }, { x: bq.x, y: bq.y, z: bq.z, w: bq.w }, new R.Cuboid(b.h[0], b.h[1], b.h[2]), col => {
        if (this._slotted(P.owner.get(col.handle)) === shelf) { hit = true; return false; } return true; }, undefined, SOLID);
      if (hit) return true;
    }
    return false;
  }
  _slotted(o) {
    if (!o || typeof o !== 'object') return false;
    let v = SLOTTED.get(o); if (v == null) { v = o.type === 'xshelf' || !!(o.marks && Object.keys(o.marks).some(n => /slot/i.test(n))); SLOTTED.set(o, v); }
    return v;
  }
  _onBox(it) {   // liegt in/auf einer Kiste, Palette, Sammelkiste oder einem Fahrzeug
    const P = this.app.phys, R = P.R, b = it.K.size; let hit = false;
    const c = _v.copy(it.K.center).applyQuaternion(it.pose.q).add(it.pose.p);
    P.world.intersectionsWithShape({ x: c.x, y: c.y - .05, z: c.z }, { x: it.pose.q.x, y: it.pose.q.y, z: it.pose.q.z, w: it.pose.q.w }, new R.Cuboid(b.x / 2 + .2, b.y / 2 + .2, b.z / 2 + .2), () => { hit = true; return false; }, undefined, BOXES);
    return hit || !!this.app.tote?.holds?.(it) || !!this.app.woodcrate?.holds?.(it);
  }
  // ---------- Prüfen ----------
  update(dt) {
    const app = this.app; if (app.coop?.guest) return;
    if (!this.map) { if (!this.job) this._startBuild(); if (this.job) this._build(); }
    if (this.i >= this.list.length) { this.list = [...app.items.map.values()]; this.i = 0; }
    const now = app.time, P = app.phys, busy = app.automation?.busyIt, res = app.staff?.res; let looks = 0;
    for (let k = 0; k < PER_FRAME && this.i < this.list.length; k++) {
      const it = this.list[this.i++];
      if (it.state !== 'free' || !it.body || app.items.map.get(it.id) !== it || busy?.has(it.id) || res?.has('i' + it.id)) { this.sus.delete(it.id); this.uns.delete(it.id); continue; }
      if (it.K.boxes !== it._coreOf) { it._core = null; it._coreOf = it.K.boxes; }   // nach Umbau (Mods) neuer Kern
      const p = it.pose.p;
      let why = null;
      if (p.y < -.3) why = 'floor';
      else if (Math.abs(p.x) > 140 || Math.abs(p.z) > 140 || p.y > 40) why = 'away';
      else if (this._solid(it, false)) {
        const t0 = this.sus.get(it.id);
        if (t0 == null) { this.sus.set(it.id, now); continue; }
        if (now - t0 < MIN_GAP) continue;
        why = 'stuck';
      } else {
        this.sus.delete(it.id);
        if (!this.map || this.map.bad || !it.body.isSleeping()) { this.uns.delete(it.id); continue; }
        const key = p.x.toFixed(2) + ',' + p.y.toFixed(2) + ',' + p.z.toFixed(2), U = this.uns.get(it.id);
        if (U && U.key === key) { if (U.seen || now - U.t < UNSEEN_T) continue; why = 'hidden'; }
        else { if (++looks > SEE_PER_FRAME) { this.i--; break; } const seen = this._onBox(it) || this._solid(it, true) || this._seen(it); this.uns.set(it.id, { key, t: now, seen }); continue; }   // Sichtprüfung kostet Strahlen: höchstens SEE_PER_FRAME je Bild
      }
      this.sus.delete(it.id); this.uns.delete(it.id);
      const from = p.toArray().map(v => +v.toFixed(2));   // vor put(): pose.p wird dort überschrieben
      if (this.put(it)) { this.n++; this.log.push({ id: it.id, key: it.key, why, from }); if (this.log.length > 60) this.log.shift(); }
    }
  }
  // auf die nächste begehbare Stelle legen (frei von anderer Ware), sonst vor den Spieler
  put(it) {
    const app = this.app, q = it.pose.q.clone(), c = it.K.center.clone().applyQuaternion(q), up = it.K.size.y * .5 + .1, from = it.pose.p.clone().add(c);
    const ok = x => !app.phys.overlaps(it.K.boxes, x, q, ANY), skip = new Set();
    let p = null;
    for (let k = 0; k < 12 && !p; k++) {
      const cell = this.nearestWalk(from, skip); if (cell == null) break; skip.add(cell);
      const m = this._center(cell), x = new THREE.Vector3(m.x - c.x, up - c.y, m.z - c.z);
      for (let h = 0; h < 4 && !p; h++, x.y += .12) if (ok(x)) p = x;
    }
    if (!p) { const pl = app.player; p = new THREE.Vector3(pl.pos.x - Math.sin(pl.yaw) * .9 - c.x, up - c.y + .3, pl.pos.z - Math.cos(pl.yaw) * .9 - c.z); }
    app.items.free(it, p, q, { lin: { x: 0, y: 0, z: 0 } });
    return true;
  }
}
