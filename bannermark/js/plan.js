// Planung am Boden: Raster mit freien und gesperrten Zellen, durchscheinende Gebäude, Mauerzug, Brücke, Wirkungskreise, geplante Aufstellung. Nur Bild, entscheidet nichts.
import * as THREE from 'three';
import { C, BUILDINGS, NEAR_R, NEAR_SEA, UPS } from './data.js'; import { ghost, model, MAT } from './assets.js'; import { look, yaw } from './view.js'; import { GATE_K } from './sim.js'; import { Marken } from './aufstellen.js';
let Walls = null; import('./walls.js').then(m => { Walls = m; }).catch(() => {});
const COL = { ok: 0xd9ffc4, bad: 0xff8f7c }, GR = 10, S = GR * 2 + 1, flat = o => new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, toneMapped: false, fog: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -6, side: THREE.DoubleSide, ...o });
// Umkreise beim Bauen, in Welteinheiten: [Radius, Farbe]
export function circles(W, p, t) {
  const d = BUILDINGS[t], o = []; if (d.rng) o.push([d.rng + (p.eff.ballistics ? 1 : 0) + d.w * .5, 0xffb15c]); if (d.drop && W.direct) o.push([t === 'harbor' ? NEAR_SEA : NEAR_R, 0xffe08a]); if (d.healAura) o.push([d.healAura, 0x9bd163]); if (t === 'windmill') o.push([NEAR_R, 0xffe08a]); if (t === 'well') o.push([4 * C, 0x7fc8f0]); if (t === 'lighthouse') o.push([d.sight * C * .6, 0x7fc8f0]); return o;
}
export class Plan {
  constructor(view) {
    this.v = view; this.pool = {}; this.dots = [];
    // Raster: je Zelle ein Viereck, folgt dem Gelände
    const g = new THREE.BufferGeometry(), n = S * S, ix = new Uint16Array(n * 6); for (let i = 0; i < n; i++) ix.set([i * 4, i * 4 + 2, i * 4 + 1, i * 4 + 1, i * 4 + 2, i * 4 + 3], i * 6); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 12), 3)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 16), 4)); g.setIndex(new THREE.BufferAttribute(ix, 1)); this.grid = new THREE.Mesh(g, flat({ vertexColors: true })); this.grid.frustumCulled = false; this.grid.renderOrder = 2; this.grid.visible = false;
    const a = new THREE.Shape([[0, 1.5], [.95, 0], [.34, .2], [.34, -.9], [-.34, -.9], [-.34, .2], [-.95, 0]].map(q => new THREE.Vector2(...q))); this.arrow = new THREE.Mesh(new THREE.ShapeGeometry(a).rotateX(Math.PI / 2), flat({ color: 0xffd97a, opacity: .92 })); this.arrow.renderOrder = 3; this.arrow.visible = false;
  }
  get W() { return this.v.W; }
  // Geisterbilder für ein Gebäude vorbereiten
  begin(t, p, path) { this.end(); this.t = t; this.mat = { ok: ghost(COL.ok), bad: ghost(COL.bad) }; this.base = { id: 0, t, p: p.i, path, step: p.age, lv: UPS[t] ? 0 : undefined }; this.pl = p; this.n = look(this.base, p); this.nv = []; this.v.scene.add(this.grid); this.key = this.wkey = ''; }
  // Modell eines Vorhabens: Wohnhäuser zeigen die ausgewürfelte Variante v (0–2)
  name(v) { return v == null ? this.n : (this.nv[v] ??= look({ ...this.base, v }, this.pl)); }
  end() { if (!this.mat) return; for (const k in this.pool) { for (const g of this.pool[k]) g.removeFromParent(); this.pool[k].length = 0; } for (const k of ['ok', 'bad']) for (const m of Object.values(this.mat[k])) m.dispose(); this._wall(null); this.grid.removeFromParent(); this.grid.visible = false; this.mat = null; }
  hide() { for (const k in this.pool) for (const g of this.pool[k]) g.visible = false; if (this.wg) this.wg.visible = false; this.grid.visible = false; }
  // Gebäude an ihre Plätze stellen: [{ x, y, w, h, r, dg, ok }] (dg = schräges Tor)
  pieces(L) { const n = {}; let good = 0; for (const q of L) { const s = q.ok ? 'ok' : 'bad', nm = this.name(q.v), k = s + ':' + nm, P = this.pool[k] ||= []; n[k] ||= 0; if (q.ok) good++; let g = P[n[k]++]; if (!g) { g = model(nm, this.mat[s], false); if (!g) return; P.push(g); this.v.scene.add(g); } const x = (q.x + q.w / 2) * C, z = (q.y + q.h / 2) * C; g.visible = true; g.position.set(x, this.v.ter.top(x, z, BUILDINGS[this.t].shore ? -.3 : 0), z); g.rotation.y = yaw(q); g.scale.x = q.dg ? GATE_K : 1; if (q.dir != null && q.ok && (L.length < 2 || good % 3 === 1)) this.v.lane(this.t, x, z, q.dir); } for (const k in this.pool) for (let i = n[k] || 0; i < this.pool[k].length; i++) this.pool[k][i].visible = false; }
  // Raster rund um (x, y): own = Zellen des Vorhabens (Zelle → 1 gut, 0 schlecht)
  cells(x, y, own, free) {
    const W = this.W, N = W.N, ter = this.v.ter, P = this.grid.geometry.attributes.position, K = this.grid.geometry.attributes.color, p = P.array, c = K.array, X = Math.round(x) - GR, Y = Math.round(y) - GR; let i = 0; for (let j = 0; j < S; j++) for (let k = 0; k < S; k++, i++) {
      const cx = X + k, cy = Y + j, q = cy * N + cx, in_ = cx > 0 && cy > 0 && cx < N - 1 && cy < N - 1, o = own.get(q), f = in_ && free(q, cx, cy), d = Math.hypot(k - GR, j - GR) / GR, fade = Math.max(0, 1 - d * d), a = !in_ ? 0 : o != null ? (o ? .5 : .62) : f ? .1 * fade : .24 * fade, R = o != null ? (o ? [.62, .95, .4] : [1, .24, .14]) : f ? [1, .93, .72] : [1, .3, .18], e = .045;
      for (let m = 0; m < 4; m++) { const u = (cx + (m & 1 ? 1 - e : e)) * C, v = (cy + (m & 2 ? 1 - e : e)) * C, b = (i * 4 + m) * 3, g = (i * 4 + m) * 4; p[b] = u; p[b + 1] = a ? ter.top(u, v, -.3) + .07 : -9; p[b + 2] = v; c[g] = R[0]; c[g + 1] = R[1]; c[g + 2] = R[2]; c[g + 3] = a; }
    } P.needsUpdate = K.needsUpdate = true; this.grid.visible = true;
  }
  // Mauerzug als ein Stück: gute und gesperrte Zellen getrennt
  wall(L, p) { if (!Walls || BUILDINGS[this.t].face) return this.pieces(L.map(q => ({ ...q, w: 1, h: 1 }))); const key = L.map(q => q.x + ',' + q.y + (q.ok ? '' : '!')).join(); if (key === this.wkey) { if (this.wg) this.wg.visible = true; return; } this.wkey = key; this._wall(null); const G = new THREE.Group(); for (const k of ['ok', 'bad']) { const A = L.filter(q => !!q.ok === (k === 'ok')).map(q => [q.x, q.y]); if (!A.length) continue; const g = Walls.wallMesh(this.W, A, this.t, p); if (!g) continue; g.traverse(o => { if (o.isMesh) { o.material = this.mat[k][o.material === MAT.t ? 't' : o.material === MAT.g ? 'g' : 'v']; o.castShadow = o.receiveShadow = false; } }); G.add(g); } this._wall(G); }
  _wall(G) { if (this.wg) { this.wg.removeFromParent(); this.wg.traverse(o => { if (o.isMesh && !o.userData.keep) o.geometry.dispose(); }); } this.wg = G; if (G) this.v.scene.add(G); }
  ring(x, z, L) { const fx = this.v.fx; for (const [r, c] of L) fx.range(x, z, r, c); }
  // Aufstellung: je Platz eine Bodenmarke (aufstellen.js), beim Ziehen dazu die Frontlinie und der Pfeil in Blickrichtung. P = Plätze aus World.layout, L = laufender Zug, war = Angriffsmarsch
  form(P, L, al = 1, war = 0) { (this.marks ||= new Marken(this.v)).show(P, L, al, war); if (!L) return; const k = L.solo ? .2 : .5; this.point(L.m[0] + L.D[0] * k, L.m[1] + L.D[1] * k, L.D, war, L.solo ? .7 : 1); }
  noForm() { this.marks?.hide(); }
  // Pfeil am Boden ab (x, y) in Richtung dir
  point(x, y, dir, war = 0, s = 1) { const a = this.arrow, X = x + dir[0] * 1.6 * s, Y = y + dir[1] * 1.6 * s; if (!a.parent) this.v.scene.add(a); a.visible = true; a.scale.setScalar(s); a.material.color.setHex(war ? 0xff7a3c : 0xffd97a); a.position.set(X, this.v.ter.top(X, Y) + .12, Y); a.rotation.y = Math.atan2(dir[0], dir[1]); }
  noArrow() { if (this.arrow.parent) { this.arrow.removeFromParent(); this.arrow.visible = false; } }
}
