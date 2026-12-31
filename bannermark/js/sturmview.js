// Bild zu wehrgang.js: dicke Steinmauer mit Wehrgang und Treppe (Geometrie aus der Mauer jedes Volkes), Figuren auf Treppe, Leiter und Krone, Sturmleitern.
import * as THREE from 'three'; import { MAT, Inst } from './assets.js'; import { C } from './data.js';
// ---------- Dicke Mauer ----------
// Außen steht die Mauer des Volkes als Brustwehr (schmaler, nach außen gerückt), dahinter der Wehrgang mit niedriger Bordkante. Örtlich: x 0–0,75 längs, +z innen. Eckpunkte wie in figs.js fuse: [x, y, z, r, g, b, Stoff, fl, fl]
export const PAR = -.32, PARW = .3, OUT = -.47, IN = .42, STAIR = .34, LANE = [0, .24], WARD = .3;
const clipBy = (P, k, x, s) => { const R = []; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length], u = (a[k] - x) * s >= 0, v = (b[k] - x) * s >= 0; if (u) R.push(a); if (u !== v) { const t = (x - a[k]) / (b[k] - a[k]), r = a.slice(); for (let q = 0; q < 3; q++) r[q] = a[q] + (b[q] - a[q]) * t; R.push(r); } } return R; };
const shade = (c, k) => [Math.min(255, c[0] * k), Math.min(255, c[1] * k), Math.min(255, c[2] * k), c[3], 0, 0];
function box(out, x0, x1, y0, y1, z0, z1, c, skip = '') { const v = (x, y, z) => [x, y, z, ...c], q = (a, b, d, e) => out.push([a, b, d], [a, d, e]); if (!skip.includes('t')) q(v(x0, y1, z0), v(x0, y1, z1), v(x1, y1, z1), v(x1, y1, z0)); if (!skip.includes('i')) q(v(x0, y0, z1), v(x1, y0, z1), v(x1, y1, z1), v(x0, y1, z1)); if (!skip.includes('o')) q(v(x1, y0, z0), v(x0, y0, z0), v(x0, y1, z0), v(x1, y1, z0)); if (!skip.includes('e')) { q(v(x0, y0, z0), v(x0, y0, z1), v(x0, y1, z1), v(x0, y1, z0)); q(v(x1, y0, z1), v(x1, y0, z0), v(x1, y1, z0), v(x1, y1, z1)); } }
const memo = new WeakMap();
// Kennwerte eines Mauerarms: Höhe des Wehrgangs, häufigste Farbe der Wand (Gras und Moos nur, wenn es nichts anderes gibt)
function traits(f) {
  let o = memo.get(f); if (o) return o; let top = 0, half = 0; const C0 = new Map(); for (let i = 0; i < f.pos.length; i += 3) { top = Math.max(top, f.pos[i + 1]); half = Math.max(half, Math.abs(f.pos[i + 2])); }
  for (let i = 0; i < f.ix.length; i += 3) { const [a, b, c] = [0, 1, 2].map(k => f.ix[i + k]), p = k => [f.pos[k * 3], f.pos[k * 3 + 1], f.pos[k * 3 + 2]], A = p(a), B = p(b), D = p(c), u = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], v = [D[0] - A[0], D[1] - A[1], D[2] - A[2]], n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...n); if (l < 1e-6 || Math.abs(n[1] / l) > .6 || f.fl[a * 2]) continue; const k = [0, 1, 2, 3].map(q => f.col[a * 4 + q]), key = k.join(), e = C0.get(key) || { k, s: 0 }; e.s += l; C0.set(key, e); }
  const green = ([r, g, b]) => (g > r * 1.12 && g > b * 1.3 ? .15 : 1), body = [...C0.values()].sort((a, b) => b.s * green(b.k) - a.s * green(a.k))[0]?.k || [150, 145, 135, 9]; o = { deck: Math.max(.5, Math.min(.72, top - .38)), half, body, top }; memo.set(f, o); return o;
}
export const deckOf = f => traits(f).deck;
export function thick(f) {
  const T = traits(f), { deck, half, body } = T, out = [], vert = i => [f.pos[i * 3], f.pos[i * 3 + 1], f.pos[i * 3 + 2], f.col[i * 4], f.col[i * 4 + 1], f.col[i * 4 + 2], f.col[i * 4 + 3], f.fl[i * 2], f.fl[i * 2 + 1]], inn = []; let far = 0;
  for (let i = 0; i < f.ix.length; i += 3) { const P = [vert(f.ix[i]), vert(f.ix[i + 1]), vert(f.ix[i + 2])]; out.push(P.map(v => { const r = v.slice(); r[2] = PAR + v[2] * PARW / (2 * half); return r; })); let q = clipBy(P, 2, half * .45, 1); if (q.length > 2) q = clipBy(q, 1, deck - .04, -1); if (q.length > 2) { for (const v of q) far = Math.max(far, v[2]); inn.push(q); } }
  for (const q of inn) { const r = q.map(v => { const w = v.slice(); w[2] = v[2] - far + IN; return w; }); for (let k = 1; k < r.length - 1; k++) out.push([r[0], r[k], r[k + 1]]); }
  box(out, 0, .75, 0, deck - .02, PAR, IN - .025, shade(body, .94), 'o'); const slab = shade(body, 1.1), kerb = shade(body, .9); for (let i = 0; i < 3; i++) box(out, i * .25 + .008, i * .25 + .242, deck - .05, deck, PAR, IN + .035, i & 1 ? slab : shade(body, 1.04), 'o'); for (const x of [.05, .425]) box(out, x, x + .275, deck, deck + .075, IN - .035, IN + .03, kerb); return out;
}
// Treppe: Stufen an der Innenseite, von x = 0 (unten) nach x = 0,75 (oben), oder umgekehrt
export function steps(f, back) { const { deck, body } = traits(f), out = [], n = 6, w = .75 / n; for (let i = 0; i < n; i++) { const a = back ? .75 - (i + 1) * w : i * w; box(out, a, a + w, 0, deck * (i + 1) / n, IN - .02, IN + STAIR, shade(body, i & 1 ? 1.08 : .98)); } return out; }
export const unfuse = tris => { const n = tris.length * 3, pos = new Float32Array(n * 3), col = new Uint8Array(n * 4), fl = new Uint8Array(n * 2), ix = new Uint32Array(n); let k = 0; for (const t of tris) for (const v of t) { pos.set(v.slice(0, 3), k * 3); col.set(v.slice(3, 7), k * 4); fl.set(v.slice(7, 9), k * 2); ix[k] = k; k++; } return { pos, col, fl, ix }; };
// ---------- Leiter ----------
const LEN = 1.36; let lad = null; function ladder() {
  if (lad) return lad; const P = [], K = [], col = (h, k) => { const c = new THREE.Color(h); return [c.r * k * 255, c.g * k * 255, c.b * k * 255]; }, add = (w, h, d, x, y, z, c) => { const g = new THREE.BoxGeometry(w, h, d).translate(x, y, z).toNonIndexed(); P.push(...g.attributes.position.array); for (let i = 0; i < 36; i++) K.push(...c, 8); g.dispose(); }; for (const s of [-1, 1]) add(.042, LEN, .05, s * .135, LEN / 2, 0, col(0x9a6d3e, 1)); for (let i = 0; i < 8; i++) add(.27, .03, .034, 0, .1 + i * .165, .005, col(0xb98a55, i & 1 ? 1 : .88));
  lad = new THREE.BufferGeometry(); lad.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3)); lad.setAttribute('color', new THREE.BufferAttribute(new Uint8Array(K), 4, true)); lad.computeVertexNormals(); lad.computeBoundingSphere(); return lad;
}
const M = new THREE.Matrix4(), A = new THREE.Vector3(), B = new THREE.Vector3(), X = new THREE.Vector3(), Z = new THREE.Vector3(), ease = t => t * t * (3 - 2 * t), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t, D4 = [[1, 0], [0, 1], [-1, 0], [0, -1]];
export const sturmView = {
  // Lage einer Figur auf Treppe, Leiter oder Krone, weich nachgeführt. Liefert [x, y, z] oder null (steht am Boden)
  _onWall(u, v, x, y, z, dt) {
    if (!u.on && !v.p3) return null; const W = this.W, w = this.walls; let q = null; v.clb = 0; v.wdir = null; if (u.on) {
      const b = W.id.get(u.on); if (!b) return null; const tk = u.tk || 0; if (!u.tp) { const mv = u.mvd >= W.t - 1, fight = u.act === 2; q = w.at(b, u.td | 0, u.tf || 0, fight ? LANE[u.tl & 1] : mv ? (u.vx + u.vy > 0 ? .27 : .15) : W.foe(u.p, b.p) ? LANE[u.id & 1] : -.02); }
      else if (u.tp < 3) { const s = w.stair(b); if (s) { const g = s.foot, a = clamp(tk / .4, 0, 1), c = clamp((tk - .4) / .5, 0, 1), e = clamp((tk - .9) / .1, 0, 1); if (tk < .4) q = [mix(u.wx, g[0], a), 0, mix(u.wy, g[2], a)], q[1] = this.ter.gy(q[0], q[2]); else { q = [0, 1, 2].map(i => mix(mix(s.foot[i], s.top[i], c), s.deck[i], e)); } } }
      if (!q) { const l = u.li ? W.LD.find(l => l.id === u.li) : null, f = this._face(b, u.wx, u.wy); if (f) { const a = clamp(tk / .14, 0, 1), c = clamp((tk - .14) / .72, 0, 1), e = clamp((tk - .86) / .14, 0, 1), off = l ? .34 * (1 - c) + .1 : .16, F = [f.x + f.nx * (off + .02), f.y0, f.z + f.nz * (off + .02)], hi = f.out ? f.top - .1 : f.deck - .1; q = tk < .14 ? [mix(u.wx, F[0], a), mix(this.ter.gy(u.wx, u.wy), f.y0, a), mix(u.wy, F[2], a)] : [mix(F[0], f.dx, e), mix(f.y0 + (hi - f.y0) * c, f.deck, e * e), mix(F[2], f.dz, e)]; if (e > 0 && f.out) q[1] = mix(hi, f.deck, e) + Math.sin(e * 3.14) * .16; if (tk > .1 && tk < .95) { v.clb = 1 + tk * 9; } v.wdir = Math.atan2(-f.nx, -f.nz); } }
    }
    const p = v.p3 ||= [x, y, z], t = u.on && q ? q : [x, y, z], k = 1 - Math.exp(-dt * (u.on ? 13 : 9)), ox = p[0], oz = p[2]; if (Math.abs(t[0] - p[0]) + Math.abs(t[2] - p[2]) > 4) { p[0] = t[0]; p[1] = t[1]; p[2] = t[2]; } p[0] += (t[0] - p[0]) * k; p[2] += (t[2] - p[2]) * k; if (u.on || p[1] <= t[1] + .02) { p[1] += (t[1] - p[1]) * k; v.vy3 = 0; } else { v.vy3 = (v.vy3 || 0) + dt * 9.8; p[1] = Math.max(t[1], p[1] - v.vy3 * dt); }
    const mx = p[0] - ox, mz = p[2] - oz; if (v.wdir == null && u.on && u.act !== 2 && Math.hypot(mx, mz) > dt * .5) v.wdir = Math.atan2(mx, mz); if (!u.on && Math.abs(p[0] - x) + Math.abs(p[1] - y) + Math.abs(p[2] - z) < .03) { v.p3 = null; return null; } return p;
  },
  // Wandfläche eines Mauerstücks an der Seite des Punktes (x, z)
  _face(b, x, z) { const w = this.walls, c = w.at(b, w.dirOf(b), 0, 0); if (!c) return null; const s = (x - c[0]) * c[3] + (z - c[2]) * c[4] >= 0 ? 1 : -1, r = s > 0 ? IN : -OUT, nx = c[3] * s, nz = c[4] * s, X = c[0] + nx * r, Z = c[2] + nz * r; return { x: X, z: Z, nx, nz, y0: this.ter.gy(X + nx * .3, Z + nz * .3), deck: c[1], top: c[1] + (s < 0 ? w.crest(b) : .05), dx: c[0], dz: c[2], out: s < 0 }; },
  // Sturmleitern: über den Köpfen getragen, aufgerichtet, stehend, umgestoßen
  _ladders(dt, on) {
    const W = this.W, I = this.lads ||= new Inst(this.scene, ladder(), MAT.v, 16); I.begin(); if (W.LD.length || this.ladv?.size) { const S = this.ladv ||= new Map(), see = new Set(); for (const l of W.LD) {
      if (!this.sees(l.ph ? l.x : l.cx ?? l.x, l.ph ? l.y : l.cy ?? l.y)) continue; const b = W.id.get(l.b), f = b && this._face(b, l.x, l.y); if (!f || !on(l.x, l.y) && !on(l.cx || 0, l.cy || 0)) continue; see.add(l.id); let s = S.get(l.id); if (!s) S.set(l.id, s = { a: 0, x: l.cx, z: l.cy, h: 0, f: 0 });
      const lean = Math.atan2(.42, f.top + .1 - f.y0); if (l.ph === 0) { const u = W.U.find(u => !u.dead && !u.on && u.o?.k === 'storm' && u.o.l === l.id && !u.o.ph), v = u && this.us.get(u.id); if (!v) continue; const [px, , pz] = this.pos(u), h = v.a; X.set(Math.cos(h), 0, -Math.sin(h)); A.set(Math.sin(h), .04, Math.cos(h)).normalize(); Z.crossVectors(X, A); s.x = px; s.z = pz; s.h = .62; this._lad(I, px - A.x * LEN * .5 + X.x * .05, this.ter.gy(px, pz) + .56, pz - A.z * LEN * .5 + X.z * .05); continue; }
      // Winkel a: 0 liegt nach außen, π/2 + lean lehnt an der Mauer
      const full = Math.PI / 2 + lean, T = this.fx.t; if (l.ph === 1) { s.a += (ease(clamp(l.k, 0, 1)) * full - s.a) * Math.min(1, dt * 9); s.f = 0; } else if (l.ph === 2) s.a += (full - s.a) * Math.min(1, dt * 10); else { s.f += dt * (.6 + Math.max(0, full - s.a) * 5); s.a = Math.max(0, s.a - s.f * dt); }
      const tilt = l.ph === 2 && l.w > .05 ? Math.sin(T * 17) * .025 * Math.min(1, l.w * 2) + l.w * .12 : 0, a = s.a - tilt, bx = f.x + f.nx * .46, bz = f.z + f.nz * .46, up = Math.sin(a), ou = Math.cos(a); A.set(f.nx * ou, up, f.nz * ou); X.set(-f.nz, 0, f.nx); Z.crossVectors(X, A); this._lad(I, bx, this.ter.gy(bx, bz) + .02, bz);
    } for (const k of S.keys()) if (!see.has(k)) S.delete(k); } I.end();
  },
  _lad(I, x, y, z) { M.makeBasis(X, A, Z).setPosition(x, y, z); I.put(M); },
  $ladfall([, id, x, z], T, fx) { if (!this.sees(x, z)) return; const l = this.W.LD.find(q => q.id === id), q = l && D4[l.d]; if (q) for (let i = 0; i < 4; i++) fx.dust(x + q[0] * (.3 + i * .3), fx.gy(x, z), z + q[1] * (.3 + i * .3), .3, 3, 0xc4b08a, .6); fx.burst(x, fx.gy(x, z) + .4, z, 0x9a6d3e, 4, 2, .07); },
  $ladup([, id, x, z], T, fx) { if (this.sees(x, z)) fx.dust(x, fx.gy(x, z), z, .3, 4, 0xc4b08a, .5); },
  $sturz([, id], T, fx) { const u = this.us.get(id)?.u; if (u && this.sees(u.x, u.y)) fx.dust(u.x, fx.gy(u.x, u.y), u.y, .3, 5, 0xc4b08a, .6); },
  $stein([, id, to], T, fx) { const v = this.us.get(to), q = v?.p3; if (q && this.sees(q[0], q[2])) fx.burst(q[0], q[1] + .75, q[2], 0x8d877c, 3, 1.6, .08); },
  $tor([, id], T, fx) { const b = this.W.id.get(id); if (b && this.seesB(b)) fx.dust(b.cx, fx.gy(b.cx, b.cy), b.cy, .9, 9, 0xd8c8a8, .7); }
};
