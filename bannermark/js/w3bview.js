// Was man von den Völkern 61–67 sieht: Schiffe auf Rollen, Scheinflucht, eingemeißelte Namen, neue Siedlungen, Sternenlicht, Fahnen, ruhige Händler und die Umkreise der Gebäude und Führer. Reines Bild (Regeln in w3b.js)
import * as THREE from 'three'; import { LIB, lam } from './assets.js'; import { J } from './figs.js'; import { C, FACTIONS, UNITS } from './data.js'; import { SCHLEPP } from './w3b.js';
const { sin, cos, min } = Math, CLAY = 0xb5a080, GOLD = 0xffd76a, STAR = 0xbfd4ff, SEA = 0x6fc4e8, WOOD = 0x8a6a48, FLAG = 0xff9a5a;
const M = new THREE.Matrix4(), V = new THREE.Vector3(), Q = new THREE.Quaternion(), E = new THREE.Euler(), S = new THREE.Vector3(1, 1, 1), MAX = 96, GAP = .8, R = .13;
// Rollen unter den Schiffen: liegen fest am Boden, das Schiff gleitet darüber hinweg. Mit dem Modell p_rollen kommt dessen Bild dazu
const logs = v => { if (v.logs) return v.logs; const g = new THREE.CylinderGeometry(R, R, 1.9, 7).rotateZ(Math.PI / 2), n = g.attributes.position.count, c = new Float32Array(n * 3), k = new THREE.Color(WOOD); for (let i = 0; i < n; i++) c.set([k.r, k.g, k.b], i * 3); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); const m = v.logs = new THREE.InstancedMesh(g, lam(), MAX); m.count = 0; m.castShadow = m.receiveShadow = true; m.frustumCulled = false; v.scene.add(m); return m; };
export const w3bDrop = v => { const m = v.logs; if (m) { v.scene.remove(m); m.geometry.dispose(); m.material.dispose(); m.dispose(); } v.logs = null; };
export const w3bView = {
  $finte([, id], T, fx) { const u = this.W.id.get(id); if (!u || this.zoom > 62 || !this.sees(u.x, u.y) || this.hid(u)) return; fx.dust(u.x, fx.gy(u.x, u.y), u.y, .45, 9, CLAY, .8); },
  $schlepp([, , , x, z], T, fx) { if (!this.sees(x, z)) return; const y = fx.gy(x, z); fx.splash(x, y, z, .6); fx.burst(x, y + .3, z, WOOD, 6, 2.2, .07); },
  $flott([, , , x, z], T, fx) { if (this.sees(x, z)) fx.splash(x, fx.gy(x, z), z, 1); },
  $ahnen([, p], T) { if (p !== this.me) return; for (const b of this.W.B) if (b.p === p && b.t === 'uniq' && b.done && !b.dead) this.waves.push({ x: b.cx, z: b.cy, r: 7, t: T, c: GOLD }); },
  $sied([, , , , x, z], T, fx) { if (!this.sees(x, z)) return; this.waves.push({ x, z, r: 6, t: T, c: SEA }); fx.dust(x, fx.gy(x, z), z, .8, 14, CLAY, 1); },
  // Jedes Bild
  _w3b(dt, on) {
    const W = this.W; if (!W.w3b) return; const fx = this.fx, T = W.t, me = this.me, t = fx.t, far = this.zoom > 62;
    if (this.sel.size === 1) { const e = W.id.get([...this.sel][0]); if (e && !e.dead && (e.p === me || me < 0)) { const a = e.k === 'u' ? UNITS[e.t].art : null, q = e.k === 'b' && e.t === 'uniq' && e.p >= 0 ? FACTIONS[W.P[e.p].f].uniq : null; if (a?.navi) fx.range(e.x, e.y, a.navi[0], SEA); if (q?.serai) fx.range(e.cx, e.cy, q.serai, GOLD); if (q?.fahnen) fx.range(e.cx, e.cy, q.fahnen[0], FLAG); if (q?.wolok) fx.range(e.cx, e.cy, SCHLEPP.r, WOOD);
      if (e.shl) { const L = e.shl.L, N = W.N; for (let i = e.shl.i + 2; i < L.length; i += 3) { const x = (L[i] % N + .5) * C, z = (((L[i] / N) | 0) + .5) * C; if (on(x, z)) fx.gleam(x, fx.gy(x, z) + .1, z, .16, SEA); } } } }
    let k = 0; if (this.logs) this.logs.count = 0; if (far) return; for (const u of W.U) {
      if (u.dead || u.in || !(u.shl || u.stn > T || u.srg > T || u.fhn > T || u.knw || u.fnt > T)) continue; if (!on(u.x, u.y) || !this.sees(u.x, u.y) || this.hid(u)) continue; const v = this.us.get(u.id); if (!v) continue; const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix, y = fx.gy(x, z), h = UNITS[u.t].tags[0] === 'cav' ? 1.6 : 1.15;
      if (u.shl) { const a = v.a, sn = sin(a), cs = cos(a); if (LIB.p_rollen) { J.fill(0); for (const d of [-1.15, 1.15]) { const X = x + sn * d, Z = z + cs * d; M.compose(V.set(X, fx.gy(X, Z), Z), Q.setFromEuler(E.set(v.pit || 0, a, v.rol || 0, 'YXZ')), S); this.put('p_rollen', M); } } else { const s = ((x * sn + z * cs) % GAP + GAP) % GAP, m = logs(this); for (let i = -2; i <= 2 && k < MAX; i++) { const d = i * GAP - s + GAP / 2, X = x + sn * d, Z = z + cs * d; M.compose(V.set(X, fx.gy(X, Z) + R, Z), Q.setFromEuler(E.set(0, a, 0)), S); m.setMatrixAt(k++, M); } m.count = k; m.instanceMatrix.needsUpdate = true; }
        if (fx.rnd() < dt * 9) fx.dust(x + fx.r(-.8, .8), y, z + fx.r(-.8, .8), .28, 2, CLAY, .5); continue; }
      if (u.fnt > T && fx.rnd() < dt * 12) fx.dust(x, y, z, .22, 2, CLAY, .6);
      if (u.stn > T && u.act === 2 && fx.rnd() < dt * 1.5) fx.gleam(x + fx.r(-.2, .2), y + h, z + fx.r(-.2, .2), .18, STAR);
      if ((u.srg > T || u.fhn > T) && fx.rnd() < dt * 1.2) { const a = t * 2 + u.id; fx.gleam(x + cos(a) * .35, y + h * .6, z + sin(a) * .35, .16, u.srg > T ? GOLD : FLAG); }
      if (u.knw && fx.rnd() < dt * min(2, u.knw)) fx.gleam(x + fx.r(-.5, .5), y + 1.3, z + fx.r(-.5, .5), .2, GOLD);
    }
  },
};
