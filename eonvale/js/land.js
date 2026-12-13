// Die Landschaft zum Anfassen: Boden (unter Gebäuden eben, Wege eingefärbt), Wald mit Stümpfen, Kleinzeug, Wege, Laternen,
// Verbindungen zwischen Nachbargebäuden (Hecken, Beete, Leinen, Bögen, Stege) und Brücken. Baut sich neu auf, wenn sich die Bebauung ändert.
import * as THREE from 'three';
import { LIB, MAT, Inst } from './assets.js';
import { MAP, C, W, H, X0, Z0, dims, mid, door, DIR, cellOf, center, kind, taken, field, path } from './grid.js';
import { MON } from './sim.js';
const G = MAP.ground, NX = G.nx, NZ = G.nz, O = new THREE.Object3D(), DIRT = [[178, 146, 98], [222, 203, 160], [172, 163, 148]], PAVE = [0xb08a58, 0xe6d8b8, 0xa8a094], COL = new THREE.Color();
export const hash = (a, b = 0) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
export const sm = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
export const riverX = z => { const t = Math.min(MAP.river.length - 1.01, Math.max(0, z + 30)), i = Math.floor(t); return MAP.river[i] + (MAP.river[i + 1] - MAP.river[i]) * (t - i); };
export const boxD = (b, x, z) => { const [cx, cz] = mid(b), [w, h] = dims(b.t, b.r); return Math.hypot(Math.max(0, Math.abs(x - cx) - w * C / 2), Math.max(0, Math.abs(z - cz) - h * C / 2)); };
export const ROT = [0, 1, 2, 3].map(r => Math.atan2(DIR[r][0], DIR[r][1]));      // Drehung der Modelle: Vorderseite +z zeigt zur Tür

export class Land {
  constructor(scene) {
    this.s = scene; this.base = Float32Array.from(G.h, v => v / 100); this.cur = this.base.slice(); this.key = ''; this.feet = []; this.fires = []; this.roads = []; this.linkI = [];
    const g = LIB.ground.v.toNonIndexed(), p = g.attributes.position, n = p.count; this.g = g; this.gi = new Int32Array(n); this.col = g.attributes.color.array.slice(); for (let i = 0; i < n; i++) { const u = (p.getX(i) - G.x0) / G.st, v = (p.getZ(i) - G.z0) / G.st, a = Math.round(u), b = Math.round(v); this.gi[i] = Math.abs(u - a) < .06 && Math.abs(v - b) < .06 && a >= 0 && b >= 0 && a < NX && b < NZ ? b * NX + a : -1; }
    g.computeBoundingSphere(); this.mesh = new THREE.Mesh(g, MAT.ground); this.mesh.receiveShadow = true; scene.add(this.mesh); this.water = new THREE.Mesh(LIB.water.v, MAT.water); this.water.receiveShadow = true; scene.add(this.water);
    const cnt = {}; for (const q of [...MAP.tree, ...MAP.deco]) cnt[q[0]] = (cnt[q[0]] || 0) + 1; this.nat = {}; for (const k in cnt) this.nat[k] = ['v', 'g'].filter(m => LIB['n' + k][m]).map(m => new Inst(scene, LIB['n' + k][m], [10, 11, 13, 15, 16].includes(+k) || k < 10 ? MAT.leaf : MAT[m], cnt[k], { cast: ![10, 11, 15, 16].includes(+k) })); this.stump = new Inst(scene, LIB.n30.v, MAT.v, 260, { cast: false });
    const pg = new THREE.CylinderGeometry(.5, .55, 1, 6).toNonIndexed(); pg.setAttribute('color', new THREE.BufferAttribute(new Uint8Array(pg.attributes.position.count * 4).fill(255), 4, true)); this.pave = new Inst(scene, pg, MAT.t, 1800, { color: true, cast: false });
  }
  // Höhe des Bodens, mit derselben Dreiecksteilung wie das Netz; mit Brücken für alle, die laufen
  h(x, z) { const u = Math.min(NX - 1.001, Math.max(0, (x - G.x0) / G.st)), v = Math.min(NZ - 1.001, Math.max(0, (z - G.z0) / G.st)), i = u | 0, j = v | 0, a = u - i, b = v - j, q = this.cur, k = j * NX + i; return a + b <= 1 ? q[k] + a * (q[k + 1] - q[k]) + b * (q[k + NX] - q[k]) : q[k + NX + 1] + (1 - a) * (q[k + NX] - q[k + NX + 1]) + (1 - b) * (q[k + 1] - q[k + NX + 1]); }
  gy(x, z) {
    const bx = x - MAP.bridge[0], bz = z - MAP.bridge[1]; if (Math.abs(bz) < .75 && Math.abs(bx) < 2.7) return this.age ? .1 + .42 * Math.max(0, 1 - (bx / 2.5) ** 2) : .33; for (const f of this.feet) if (Math.abs(x - f[0]) < .6 && Math.abs(z - f[1]) < 1.5) return [.16, .14, .1][this.age] + (this.age ? .2 * (1 - ((z - f[1]) / 1.5) ** 2) : 0); return this.h(x, z);
  }
  update(S, age) {
    const key = age + '|' + S.run + '|' + S.b.map(b => `${b.id}.${b.x}.${b.y}.${b.r}.${b.l}.${b.d}`).join() + '|' + (S.mon.paid || S.mon.done ? 1 : 0); if (key === this.key) return; this.key = key; this.age = age; this._flat(S); this._roads(S, age); this._paint(S, age); this._nature(S); this._links(S, age);
  }
  _flat(S) {
    const c = this.cur; c.set(this.base); for (const b of S.b) {
      const [cx, cz] = mid(b), [w, h] = dims(b.t, b.r), hw = w * C / 2 + 1.5, hh = h * C / 2 + 1.5, i0 = Math.max(0, Math.ceil((cx - hw - G.x0) / G.st)), i1 = Math.min(NX - 1, (cx + hw - G.x0) / G.st | 0), j0 = Math.max(0, Math.ceil((cz - hh - G.z0) / G.st)), j1 = Math.min(NZ - 1, (cz + hh - G.z0) / G.st | 0); let y = 0, n = 0;
      for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) if (boxD(b, G.x0 + i * G.st, G.z0 + j * G.st) < .1) { y += this.base[j * NX + i]; n++; } y = Math.max(-.08, y / n); b._y = y;
      for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const d = boxD(b, G.x0 + i * G.st, G.z0 + j * G.st), k = j * NX + i; if (c[k] > -.2 || d < .1) c[k] += (y - c[k]) * (1 - sm(.05, 1.3, d)); }
    } this.yOf = new Map(S.b.map(b => [b.id, b._y])); for (const b of S.b) delete b._y;
  }
  _roads(S, age) {
    const D = field(S, [cellOf(...MAP.plaza)]), out = []; const add = (c, from) => { if (D[c[1] * W + c[0]] > 1e8) return; const cs = path(D, ...c); let P = [...(from ? [from] : []), ...cs.map(([i, j], n) => { const [x, z] = center(i, j), k = kind(i, j) === 'k' || kind(i, j) === 'b' || !n ? 0 : .34; return [x + (hash(i, j) - .5) * k, z + (hash(j, i + 9) - .5) * k]; })]; const e = P.findIndex(p => Math.hypot(p[0] - MAP.plaza[0], p[1] - MAP.plaza[1]) < 1.9); if (e > 0) P = P.slice(0, e + 1); for (let q = 0; q < 2; q++) P = P.flatMap((p, i) => i === P.length - 1 ? [p] : i === 0 ? [p, [p[0] * .4 + P[1][0] * .6, p[1] * .4 + P[1][1] * .6]] : [[p[0] * .75 + P[i + 1][0] * .25, p[1] * .75 + P[i + 1][1] * .25], [p[0] * .25 + P[i + 1][0] * .75, p[1] * .25 + P[i + 1][1] * .75]]); out.push({ P, cs }); };
    for (const b of S.b) { const d = door(b), [dx, dy] = DIR[b.r], [cx, cz] = center(...d); add(d, [cx - dx * C * .55, cz - dy * C * .55]); } if (S.mon.paid || S.mon.done) { const m = MAP.mon[age]; add(cellOf(m[0] + (age ? .1 : -2.6), m[1] + (age === 2 ? -3.9 : 3.6)), null); } this.roads = out;
    // Stege dort, wo ein Weg den Bach quert
    const f = new Map(); for (const r of out) for (const [i, j] of r.cs) if (kind(i, j) === 'k') f.set(i, [center(i, j)[0], MAP.brook[i]]); this.feet = [...f.values()]; this.onRoad = new Set(out.flatMap(r => r.cs.map(([i, j]) => j * W + i)));
  }
  _paint(S, age) {
    const pd = this.pd ||= new Float32Array(NX * NZ); pd.fill(9); for (const r of this.roads) for (let n = 1; n < r.P.length; n++) {
      const [ax, az] = r.P[n - 1], [bx, bz] = r.P[n], i0 = Math.max(0, (Math.min(ax, bx) - 1 - G.x0) / G.st | 0), i1 = Math.min(NX - 1, (Math.max(ax, bx) + 1.4 - G.x0) / G.st | 0), j0 = Math.max(0, (Math.min(az, bz) - 1 - G.z0) / G.st | 0), j1 = Math.min(NZ - 1, (Math.max(az, bz) + 1.4 - G.z0) / G.st | 0), dx = bx - ax, dz = bz - az, l = dx * dx + dz * dz || 1;
      for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const x = G.x0 + i * G.st, z = G.z0 + j * G.st, t = Math.min(1, Math.max(0, ((x - ax) * dx + (z - az) * dz) / l)), d = Math.hypot(x - ax - dx * t, z - az - dz * t), k = j * NX + i; if (d < pd[k]) pd[k] = d; } }
    const pos = this.g.attributes.position, c = this.g.attributes.color, a = c.array, d = DIRT[age], near = new Float32Array(NX * NZ); for (const b of S.b) { const [cx, cz] = mid(b), [w, h] = dims(b.t, b.r); for (let j = Math.max(0, (cz - h * C / 2 - 1 - G.z0) / G.st | 0); j <= Math.min(NZ - 1, (cz + h * C / 2 + 1 - G.z0) / G.st); j++) for (let i = Math.max(0, (cx - w * C / 2 - 1 - G.x0) / G.st | 0); i <= Math.min(NX - 1, (cx + w * C / 2 + 1 - G.x0) / G.st); i++) near[j * NX + i] = Math.max(near[j * NX + i], .55 * (1 - sm(0, .8, boxD(b, G.x0 + i * G.st, G.z0 + j * G.st)))); }
    for (let i = 0; i < this.gi.length; i++) { const k = this.gi[i]; if (k < 0) continue; pos.setY(i, this.cur[k]); const w = this.cur[k] < -.2 ? 0 : Math.max(near[k], .92 * (1 - sm(.28, .78, pd[k]))), o = i * 4; for (let q = 0; q < 3; q++) a[o + q] = this.col[o + q] + (d[q] * (.95 + hash(k, 3) * .1) - this.col[o + q]) * w; } pos.needsUpdate = c.needsUpdate = true;
    this.pave.begin(); const seen = new Set(); for (const r of this.roads) { let left = 0; for (let n = 1; n < r.P.length; n++) { const [ax, az] = r.P[n - 1], [bx, bz] = r.P[n], l = Math.hypot(bx - ax, bz - az); for (; left < l; left += [.62, .2, .17][age]) { const t = left / l, s = (hash(left * 9.1 + n, ax) - .5) * [.5, .62, .7][age], x = ax + (bx - ax) * t - (bz - az) / l * s, z = az + (bz - az) * t + (bx - ax) / l * s, q = Math.round(x * 5.5) * 999 + Math.round(z * 5.5); if (seen.has(q) || kind(...cellOf(x, z)) === 'k' || kind(...cellOf(x, z)) === 'b') continue; seen.add(q); const u = hash(x, z); O.position.set(x, this.h(x, z) + .004, z); O.rotation.set(0, u * 6, 0); O.scale.set(.13 + u * .1, .05, .11 + hash(z, x) * .08); O.updateMatrix(); this.pave.put(O.matrix, COL.set(age ? PAVE[age] : 0x9a8f7c).multiplyScalar(.82 + u * .3)); } left -= l; } } this.pave.end();
  }
  _near(S, x, z, m) { for (const b of S.b) if (boxD(b, x, z) < m) return true; return false; }
  _nature(S) {
    const all = Object.values(this.nat).flat(); for (const i of all) i.begin(); this.stump.begin(); const cut = S.b.filter(b => b.t === 'wood').map(b => [...mid(b), 2.4 + b.l * .55 + this.age * .4]), pdAt = (x, z) => { const i = Math.round((x - G.x0) / G.st), j = Math.round((z - G.z0) / G.st); return i < 0 || j < 0 || i >= NX || j >= NZ ? 9 : this.pd[j * NX + i]; };
    for (const q of MAP.tree) { const [k, x, z, s, a] = q; if (this._near(S, x, z, .35) || pdAt(x, z) < .62) continue; const y = Math.abs(x) < 31 && z > -21 && z < 22 ? this.h(x, z) : q[5]; O.position.set(x, y - .04, z); O.rotation.set(0, a, 0); if (cut.some(c => Math.hypot(c[0] - x, c[1] - z) < c[2]) && hash(x, z) < .78) { O.scale.setScalar(s); O.updateMatrix(); this.stump.put(O.matrix); continue; } O.scale.setScalar(s); O.updateMatrix(); for (const i of this.nat[k]) i.put(O.matrix); }
    for (const q of MAP.deco) { const [k, x, z, s, a] = q; if (this._near(S, x, z, k === 10 ? .02 : .25) || pdAt(x, z) < (k > 16 && k < 21 ? .8 : .5)) continue; O.position.set(x, k === 16 ? 0 : Math.abs(x) < 31 ? this.h(x, z) : q[5], z); O.rotation.set(0, a, 0); O.scale.setScalar(s); O.updateMatrix(); for (const i of this.nat[k]) i.put(O.matrix); } for (const i of all) i.end(); this.stump.end();
  }
  _links(S, age) {
    for (const l of this.linkI) l.drop(); this.linkI = []; this.fires = []; const L = [[], [], [], [], []], occ = taken(S), free = (i, j) => !occ.has(j * W + i) && '.sT'.includes(kind(i, j)), done = new Set(), B = S.b.filter(b => !b.d);
    const put = (n, x, z, ry, s = 1) => { O.position.set(x, this.h(x, z), z); O.rotation.set(0, ry, 0); O.scale.setScalar(s); O.updateMatrix(); L[n].push(O.matrix.clone()); if (n === 4) for (const f of LIB[`link_${age}_4`].fire) this.fires.push([x + f[0], this.h(x, z) + f[1] + .05, z + f[2], .28]); };
    for (const a of B) for (const b of B) {
      if (a.id >= b.id || done.size > 46) continue; const [aw, ah] = dims(a.t, a.r), [bw, bh] = dims(b.t, b.r); for (const ax of [0, 1]) {       // 0 = nebeneinander (Lücke entlang x), 1 = hintereinander
        const [p, q] = (ax ? a.y < b.y : a.x < b.x) ? [a, b] : [b, a], pe = ax ? p.y + (p === a ? ah : bh) : p.x + (p === a ? aw : bw), gap = (ax ? q.y : q.x) - pe, lo = Math.max(ax ? a.x : a.y, ax ? b.x : b.y), hi = Math.min(ax ? a.x + aw : a.y + ah, ax ? b.x + bw : b.y + bh); if (gap < 0 || gap > 2 || hi <= lo) continue;
        const lv = Math.min(a.l, b.l), u = hash(a.id * 7 + b.id, ax), m = lo + (hi - lo > 2 ? 1 : 0), cell = k => (ax ? [m, pe + k] : [pe + k, m]); done.add(a.id + '.' + b.id);
        if (gap === 0) { for (let k = lo; k < hi; k++) { const [x, z] = ax ? [X0 + (k + .5) * C, Z0 + pe * C] : [X0 + pe * C, Z0 + (k + .5) * C]; if (k === lo && lv > 1 && a.t === 'home' && b.t === 'home' && !ax) put(2, x, z, 0, .74); else put(u < .5 ? 3 : 0, x, z, ax ? 0 : Math.PI / 2, .84); } }
        else if ([...Array(gap).keys()].every(k => free(...cell(k)) || this.onRoad.has(cell(k)[1] * W + cell(k)[0]))) for (let k = 0; k < gap; k++) { const c = cell(k), [x, z] = center(...c), road = this.onRoad.has(c[1] * W + c[0]); put((road && u > .45) || (!road && lv > 1 && u > .75) ? 2 : road ? 1 : lv > 1 || u < .45 ? 1 : u < .7 ? 3 : 0, x, z, ax ? Math.PI / 2 : 0); }
      } }
    // Laternen entlang der Wege, abwechselnd links und rechts
    const lit = []; for (const r of this.roads) { let d = 1.2, side = 1; for (let n = 1; n < r.P.length; n++) { const [ax, az] = r.P[n - 1], [bx, bz] = r.P[n], l = Math.hypot(bx - ax, bz - az); d -= l; if (d > 0) continue; d = [4.6, 3.6, 3.1][age]; side = -side; const x = bx - (bz - az) / l * .62 * side, z = bz + (bx - ax) / l * .62 * side; if (!free(...cellOf(x, z)) || lit.some(q => Math.hypot(q[0] - x, q[1] - z) < 2.6) || this._near(S, x, z, .15)) continue; lit.push([x, z]); put(4, x, z, side > 0 ? 0 : Math.PI); } }
    for (const [i, f] of this.feet.entries()) { const m = `foot_${age}`; O.position.set(f[0], 0, f[1]); O.rotation.set(0, 0, 0); O.scale.setScalar(1); O.updateMatrix(); if (!i) this.footI = []; if (!this.footI[0]) { this.footI[0] = new Inst(this.s, LIB[m].v, MAT.v, 24); this.linkI.push(this.footI[0]); } this.footI[0].put(O.matrix); } if (!this.feet.length) this.footI = []; 
    L.forEach((l, n) => { if (!l.length) return; for (const m of ['v', 'g']) if (LIB[`link_${age}_${n}`][m]) { const q = new Inst(this.s, LIB[`link_${age}_${n}`][m], MAT[m], l.length); for (const x of l) q.put(x); this.linkI.push(q); } }); for (const l of this.linkI) l.end();
  }
}
