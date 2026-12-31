// Was man von den Völkern 61–67 sieht: Schiffe auf Rollen, Scheinflucht, eingemeißelte Namen, neue Siedlungen, Sternenlicht, Fahnen, ruhige Händler und die Umkreise der Gebäude und Führer. Reines Bild (Regeln in w3b.js)
import { C, FACTIONS, UNITS } from './data.js'; import { SCHLEPP } from './w3b.js';
const { sin, cos, min } = Math, CLAY = 0xb5a080, GOLD = 0xffd76a, STAR = 0xbfd4ff, SEA = 0x6fc4e8, WOOD = 0x8a6a48, FLAG = 0xff9a5a;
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
    if (far) return; for (const u of W.U) {
      if (u.dead || u.in || !(u.shl || u.stn > T || u.srg > T || u.fhn > T || u.knw || u.fnt > T)) continue; if (!on(u.x, u.y) || !this.sees(u.x, u.y) || this.hid(u)) continue; const v = this.us.get(u.id); if (!v) continue; const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix, y = fx.gy(x, z), h = UNITS[u.t].tags[0] === 'cav' ? 1.6 : 1.15;
      if (u.shl) { if (fx.rnd() < dt * 9) fx.dust(x + fx.r(-.8, .8), y, z + fx.r(-.8, .8), .28, 2, CLAY, .5); continue; }
      if (u.fnt > T && fx.rnd() < dt * 12) fx.dust(x, y, z, .22, 2, CLAY, .6);
      if (u.stn > T && u.act === 2 && fx.rnd() < dt * 1.5) fx.gleam(x + fx.r(-.2, .2), y + h, z + fx.r(-.2, .2), .18, STAR);
      if ((u.srg > T || u.fhn > T) && fx.rnd() < dt * 1.2) { const a = t * 2 + u.id; fx.gleam(x + cos(a) * .35, y + h * .6, z + sin(a) * .35, .16, u.srg > T ? GOLD : FLAG); }
      if (u.knw && fx.rnd() < dt * min(2, u.knw)) fx.gleam(x + fx.r(-.5, .5), y + 1.3, z + fx.r(-.5, .5), .2, GOLD);
    }
  },
};
