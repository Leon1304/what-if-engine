// Laufwege fürs Personal: A* über das Laufwege-Netz nav_<n> (hall.glb, Prop links) + nav_h2_<n> (hall2.glb, nur mit Halle 2).
// Fehlt das Netz (oder findet es keinen Weg), läuft A* über ein Raster aus den festen Kollisionsquadern (Halle, Möbel, Zäune).
// Freiraum = Quader in Körperbreite zwischen 0,2 und 1,7 m Höhe schneidet keine feste Kollision (Rolltore, Labortür und Hoftür zählen nicht:
// die Tür hält lab.js für Figuren auf, deren Weg hindurchführt).
import * as THREE from 'three';
import * as A from './assets.js';
import { G } from './physics.js';

const CELL = .4, R_CELL = .3, Y0 = .2, Y1 = 1.7;
const QG = ((0xffff) << 16) | G.STATIC;     // nur feste Welt
const _v = new THREE.Vector3();

// Binärer Heap für A*
class Heap {
  constructor() { this.k = []; this.v = []; }
  push(key, val) { const k = this.k, v = this.v; let i = k.length; k.push(key); v.push(val); while (i > 0) { const p = (i - 1) >> 1; if (v[p] <= v[i]) break; [k[p], k[i]] = [k[i], k[p]]; [v[p], v[i]] = [v[i], v[p]]; i = p; } }
  pop() {
    const k = this.k, v = this.v, top = k[0], last = k.pop(), lv = v.pop();
    if (k.length) { k[0] = last; v[0] = lv; let i = 0; for (;;) { const l = 2 * i + 1, r = l + 1; let m = i; if (l < k.length && v[l] < v[m]) m = l; if (r < k.length && v[r] < v[m]) m = r; if (m === i) break; [k[m], k[i]] = [k[i], k[m]]; [v[m], v[i]] = [v[i], v[m]]; i = m; } }
    return top;
  }
  get size() { return this.k.length; }
}
const parseLinks = l => { if (!l) return []; if (Array.isArray(l)) return l; try { const j = JSON.parse(l); return Array.isArray(j) ? j : []; } catch (e) { return String(l).split(/[ ,;]+/).filter(Boolean); } };

export class Nav {
  constructor(app) { this.app = app; this.nodes = []; this.grid = null; this.shapes = new Map(); this.version = 0; }
  // ---------- Freiraum ----------
  _shape(r) { if (!this.shapes.has(r)) this.shapes.set(r, new this.app.phys.R.Cuboid(r, (Y1 - Y0) / 2, r)); return this.shapes.get(r); }
  free(p, r = .25) {
    const ph = this.app.phys, own = ph.owner; let hit = false;
    ph.world.intersectionsWithShape({ x: p.x, y: (Y0 + Y1) / 2, z: p.z }, { x: 0, y: 0, z: 0, w: 1 }, this._shape(r), () => { hit = true; return false; }, undefined, QG, undefined, undefined,
      c => { const o = own.get(c.handle); return !(o && (o.type === 'shutter' || o.type === 'labdoor' || o.type === 'halldoor')) && c.parent()?.isFixed?.() !== false; });
    return !hit;
  }
  // gerade Strecke frei? (Raster, wenn vorhanden; sonst Physik)
  clear(a, b, r = .25) {
    const d = Math.hypot(b.x - a.x, b.z - a.z), n = Math.max(1, Math.ceil(d / (this.grid ? .1 : .2)));
    for (let i = 0; i <= n; i++) {
      const x = a.x + (b.x - a.x) * i / n, z = a.z + (b.z - a.z) * i / n;
      if (this.grid) { const c = this._cell(x, z); if (c < 0 || !this.grid.s[c]) return false; }
      else if (!this.free(_v.set(x, 0, z), r)) return false;
    }
    return true;
  }
  // gerade Strecke frei, exakt über die Physik (für End- und Anfangsstücke abseits der Rastermitten)
  clearExact(a, b, r = .2) {
    const d = Math.hypot(b.x - a.x, b.z - a.z), n = Math.max(1, Math.ceil(d / .15));
    for (let i = 0; i <= n; i++) if (!this.free(_v.set(a.x + (b.x - a.x) * i / n, 0, a.z + (b.z - a.z) * i / n), r)) return false;
    return true;
  }
  // ---------- Aufbau (nach Kauf/Laden) ----------
  build() {
    const W = this.app.world, eco = this.app.eco, pw = this.app.phys.world;
    this.version++;
    // Rapier sieht neue Kollisionen (Möbel, Zäune) erst nach einem Schritt: winziger Schritt aktualisiert die Broad-Phase
    const ts = pw.timestep; pw.timestep = 1e-6; pw.step(); pw.timestep = ts;
    // Netz aus Marken
    const marks = {};
    for (const [n, s] of Object.entries(W.spots)) if (/^nav_/.test(n)) marks[n] = s;
    const h2 = A.tpl('hall2');
    if (h2 && eco?.zone?.('hall2')) for (const [n, m] of Object.entries(A.marks(h2))) if (/^nav_/.test(n)) marks[n] = { p: m.p.clone().applyMatrix4(h2.matrixWorld), ud: m.ud };
    if (!eco?.zone?.('hall2')) for (const n of Object.keys(marks)) if (n.startsWith('nav_h2_')) delete marks[n];
    const names = Object.keys(marks);
    this.nodes = names.map(n => ({ n, p: new THREE.Vector3(marks[n].p.x, 0, marks[n].p.z), links: new Set(), ok: true }));
    const idx = new Map(names.map((n, i) => [n, i]));
    this.nodes.forEach((nd, i) => { const z = marks[nd.n].ud?.zone; nd.ok = (!z || !!eco?.zone?.(z)) && this.free(nd.p, .22); for (const l of parseLinks(marks[nd.n].ud?.links)) { const j = idx.get(l); if (j != null && j !== i) { nd.links.add(j); this.nodes[j].links.add(i); } } });
    // Verbindungen, die ein Zaun/Möbel versperrt, fallen weg
    for (const [i, nd] of this.nodes.entries()) for (const j of [...nd.links]) if (j > i && (!nd.ok || !this.nodes[j].ok || !this.clearExact(nd.p, this.nodes[j].p, .22))) { nd.links.delete(j); this.nodes[j].links.delete(i); }
    this._buildGrid();
  }
  _buildGrid() {
    const W = this.app.world, bb = new THREE.Box3();
    for (const [n, s] of Object.entries(W.spots)) if (/^(spot_|nav_)/.test(n) && n !== 'spot_gate' && Math.abs(s.p.x) < 60 && Math.abs(s.p.z) < 60) bb.expandByPoint(s.p);
    for (const st of W.stations) bb.expandByPoint(st.obj.position);
    for (const nd of this.nodes) bb.expandByPoint(nd.p);
    if (bb.isEmpty()) bb.set(new THREE.Vector3(-17, 0, -12), new THREE.Vector3(17, 0, 12));
    bb.expandByVector(new THREE.Vector3(2.5, 0, 2.5));
    const x0 = bb.min.x, z0 = bb.min.z, nx = Math.ceil((bb.max.x - x0) / CELL), nz = Math.ceil((bb.max.z - z0) / CELL);
    const s = new Uint8Array(nx * nz), p = new THREE.Vector3();
    for (let iz = 0; iz < nz; iz++) for (let ix = 0; ix < nx; ix++) s[ix + iz * nx] = this.free(p.set(x0 + (ix + .5) * CELL, 0, z0 + (iz + .5) * CELL), R_CELL) ? 1 : 0;
    // Zellen direkt neben Hindernissen kosten mehr (Wege laufen in Gangmitte)
    const near = new Uint8Array(nx * nz);
    for (let iz = 0; iz < nz; iz++) for (let ix = 0; ix < nx; ix++) {
      if (!s[ix + iz * nx]) continue;
      let k = 0; for (let dz = -1; dz <= 1 && !k; dz++) for (let dx = -1; dx <= 1; dx++) { const x = ix + dx, z = iz + dz; if (x < 0 || z < 0 || x >= nx || z >= nz || !s[x + z * nx]) { k = 1; break; } }
      near[ix + iz * nx] = k;
    }
    this.grid = { x0, z0, nx, nz, s, near };
  }
  _cell(x, z) { const g = this.grid, ix = Math.floor((x - g.x0) / CELL), iz = Math.floor((z - g.z0) / CELL); return ix < 0 || iz < 0 || ix >= g.nx || iz >= g.nz ? -1 : ix + iz * g.nx; }
  _center(c, out = new THREE.Vector3()) { const g = this.grid; return out.set(g.x0 + (c % g.nx + .5) * CELL, 0, g.z0 + (Math.floor(c / g.nx) + .5) * CELL); }
  // nächste freie Rasterzelle, von der aus p auf gerader Linie erreichbar ist
  _snap(p) {
    const g = this.grid, c0 = this._cell(p.x, p.z), cx = Math.floor((p.x - g.x0) / CELL), cz = Math.floor((p.z - g.z0) / CELL);
    if (c0 >= 0 && g.s[c0]) return c0;
    let best = -1, bd = 1e9;
    for (let r = 1; r <= 8 && best < 0; r++) for (let dz = -r; dz <= r; dz++) for (let dx = -r; dx <= r; dx++) {
      if (Math.max(Math.abs(dx), Math.abs(dz)) !== r) continue;
      const x = cx + dx, z = cz + dz; if (x < 0 || z < 0 || x >= g.nx || z >= g.nz) continue;
      const c = x + z * g.nx; if (!g.s[c]) continue;
      const q = this._center(c), d = q.distanceTo(_v.set(p.x, 0, p.z));
      if (d < bd && this.clearExact(q, p, .18)) { bd = d; best = c; }
    }
    return best;
  }
  // ---------- Weg ----------
  // Weg von a nach b: Liste von Punkten (y = 0), letzter Punkt = b. null = kein Weg.
  path(a, b) {
    a = new THREE.Vector3(a.x, 0, a.z); b = new THREE.Vector3(b.x, 0, b.z);
    if (a.distanceTo(b) < .05) return [b];
    if (this.clearExact(a, b, .2) && a.distanceTo(b) < 12) return [b];
    const viaNet = this.nodes.length >= 4 ? this._netPath(a, b) : null;
    const pts = viaNet || this._gridPath(a, b);
    if (!pts) return null;
    return this._smooth([a, ...pts, b]).slice(1);
  }
  _netPath(a, b) {
    const near = p => this.nodes.map((nd, i) => ({ i, d: nd.p.distanceTo(p) })).filter(x => this.nodes[x.i].ok && x.d < 9).sort((x, y) => x.d - y.d).slice(0, 6).filter(x => this.clearExact(p, this.nodes[x.i].p, .2));
    const S = near(a), T = near(b); if (!S.length || !T.length) return null;
    const goal = new Map(T.map(x => [x.i, x.d])), N = this.nodes, gs = new Map(), from = new Map(), h = new Heap();
    for (const s of S) { gs.set(s.i, s.d); h.push(s.i, s.d + N[s.i].p.distanceTo(b)); }
    let end = -1;
    while (h.size) {
      const i = h.pop();
      if (goal.has(i)) { end = i; break; }
      for (const j of N[i].links) { const g = gs.get(i) + N[i].p.distanceTo(N[j].p); if (g < (gs.get(j) ?? 1e9)) { gs.set(j, g); from.set(j, i); h.push(j, g + N[j].p.distanceTo(b)); } }
    }
    if (end < 0) return null;
    const out = []; for (let i = end; i != null; i = from.get(i)) out.unshift(N[i].p.clone());
    return out;
  }
  _gridPath(a, b) {
    const g = this.grid; if (!g) return null;
    const s = this._snap(a), t = this._snap(b); if (s < 0 || t < 0) return null;
    const gs = new Float32Array(g.nx * g.nz).fill(1e9), from = new Int32Array(g.nx * g.nz).fill(-1), done = new Uint8Array(g.nx * g.nz), h = new Heap();
    const tx = t % g.nx, tz = Math.floor(t / g.nx), H = c => { const dx = Math.abs(c % g.nx - tx), dz = Math.abs(Math.floor(c / g.nx) - tz); return (Math.max(dx, dz) + .414 * Math.min(dx, dz)) * CELL; };
    gs[s] = 0; h.push(s, H(s)); let found = false;
    while (h.size) {
      const c = h.pop(); if (done[c]) continue; done[c] = 1;
      if (c === t) { found = true; break; }
      const cx = c % g.nx, cz = Math.floor(c / g.nx);
      for (let dz = -1; dz <= 1; dz++) for (let dx = -1; dx <= 1; dx++) {
        if (!dx && !dz) continue; const x = cx + dx, z = cz + dz; if (x < 0 || z < 0 || x >= g.nx || z >= g.nz) continue;
        const n = x + z * g.nx; if (!g.s[n] || done[n]) continue;
        if (dx && dz && (!g.s[cx + dx + cz * g.nx] || !g.s[cx + (cz + dz) * g.nx])) continue;   // keine Ecken schneiden
        const cost = (dx && dz ? 1.414 : 1) * CELL * (g.near[n] ? 2.2 : 1), ng = gs[c] + cost;
        if (ng < gs[n]) { gs[n] = ng; from[n] = c; h.push(n, ng + H(n)); }
      }
    }
    if (!found) return null;
    const out = []; for (let c = t; c >= 0; c = from[c]) { out.unshift(this._center(c)); if (c === s) break; }
    return out;
  }
  // Strecke kreuzt eine Rasterzelle direkt neben einem Hindernis?
  _nearObs(a, b) {
    const g = this.grid; if (!g) return true;
    const d = Math.hypot(b.x - a.x, b.z - a.z), n = Math.max(1, Math.ceil(d / .1));
    for (let i = 0; i <= n; i++) { const c = this._cell(a.x + (b.x - a.x) * i / n, a.z + (b.z - a.z) * i / n); if (c < 0 || g.near[c]) return true; }
    return false;
  }
  // Wegpunkte glätten: so weit wie frei sichtbar geradeaus
  _smooth(pts) {
    const out = [pts[0]]; let i = 0;
    // Raster allein reicht nicht: eine freie 0,4-m-Zelle hat nur in der Mitte 0,3 m Abstand – schräg durch die Zellecke streift die Figur
    // z. B. einen Stuhl der Pausenecke. Abkürzungen, die eine Zelle direkt neben einem Hindernis kreuzen, daher zusätzlich exakt prüfen.
    const ok = (x, y) => (x === 0 || y === pts.length - 1) ? this.clearExact(pts[x], pts[y], .2) && this.clear(pts[x], pts[y])
      : this.clear(pts[x], pts[y]) && (!this._nearObs(pts[x], pts[y]) || this.clearExact(pts[x], pts[y], .2));
    while (i < pts.length - 1) {
      let j = i + 1;
      while (j + 1 < pts.length && ok(i, j + 1)) j++;
      out.push(pts[j]); i = j;
    }
    return out;
  }
  // nächster freier Punkt um p (Ringe bis max), sonst null
  nearFree(p, r = .26, max = 1.4) {
    if (this.free(p, r)) return new THREE.Vector3(p.x, 0, p.z);
    for (let d = .1; d <= max + 1e-6; d += .1) for (let k = 0; k < 16; k++) {
      const a = k / 16 * Math.PI * 2, q = new THREE.Vector3(p.x + Math.cos(a) * d, 0, p.z + Math.sin(a) * d);
      if (this.free(q, r)) return q;
    }
    return null;
  }
  // Standpunkt vor einem Ziel: von p aus in Richtung dir den ersten freien Punkt (mind. min, höchstens max)
  approach(p, dir, min = .5, max = 2.6, r = .26) {
    const d = new THREE.Vector3(dir.x, 0, dir.z).normalize(), q = new THREE.Vector3();
    for (let s = min; s <= max; s += .08) { q.set(p.x + d.x * s, 0, p.z + d.z * s); if (this.free(q, r)) return q.clone(); }
    return null;
  }
}
