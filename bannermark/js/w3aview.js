// Was man von den Völkern 54–60 sieht: Haka und Zögernde, Aufprall der Streitwagen, Beute, Fyrd, gezeichnete Karten, Umkreis von Baray, Gestüt und Königsthegn. Reines Bild (Regeln in w3a.js)
import { FACTIONS, UNITS } from './data.js';
const { sin, cos, min } = Math, CLAY = 0xb5a080, GOLD = 0xffd76a, WATERY = 0x6fc4e8, PAPER = 0xffe2a0;
// Haka: beide Arme heben und senken sich, der Körper geht in die Knie. J wie in spezview.js; gibt zurück, wie tief er sinkt
export function stamp(u, W, T, id, J) { const a = UNITS[u.t].art; if (!a?.haka || !(u.hak > W.t + a.haka[2] - a.haka[1])) return 0; const q = sin(T * 9 + id); J[0] = -1.1 + q * .9; J[1] = -1.1 - q * .9; J[2] = -.35 + q * .25; J[3] = .35 + q * .25; return .09 + .07 * q; }
export const w3aView = {
  $haka([, id], T, fx) { const u = this.W.id.get(id); if (!u || !this.sees(u.x, u.y) || this.hid(u)) return; const r = UNITS[u.t].art.haka[0]; this.waves.push({ x: u.x, z: u.y, r, t: T, c: 0xff9a5a }); if (this.zoom < 62) for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283, d = 1 + fx.rnd() * (r - 2), x = u.x + cos(a) * d, z = u.y + sin(a) * d; fx.dust(x, fx.gy(x, z), z, .3, 3, CLAY, .6); } },
  $ramm([, , x, z], T, fx) { if (this.zoom > 62 || !this.sees(x, z)) return; const y = fx.gy(x, z); fx.dust(x, y, z, .7, 12, CLAY, 1); fx.burst(x, y + .3, z, 0x8a6a48, 7, 2.6, .07); void T; },
  $raub([, p, x, z], T, fx) { if (this.zoom > 62 || !this.sees(x, z)) return; const y = fx.gy(x, z); fx.burst(x, y + .5, z, 0xe8b93c, 5, 2.2, .06); if (p === this.me) for (let i = 0; i < 4; i++) fx.gleam(x + fx.r(-.3, .3), y + fx.r(.4, 1.2), z + fx.r(-.3, .3), .24, GOLD); void T; },
  $fyrd([, id, , up], T, fx) { const u = this.W.id.get(id); if (!u || this.zoom > 62 || !this.sees(u.x, u.y)) return; const y = fx.gy(u.x, u.y); fx.dust(u.x, y, u.y, .25, 5, CLAY, .5); if (up) for (let i = 0; i < 3; i++) fx.gleam(u.x + fx.r(-.2, .2), y + fx.r(.7, 1.2), u.y + fx.r(-.2, .2), .2, 0xe6edf5); void T; },
  $karte([, p, , x, y, r], T) { if (p === this.me || this.me >= 0 && this.W.ally(this.me, p)) this.waves.push({ x, z: y, r, t: T, c: PAPER }); },
  // Jedes Bild
  _w3a(dt, on) {
    const W = this.W; if (!W.w3a) return; const fx = this.fx, B = this.bars, T = W.t, me = this.me, t = fx.t, far = this.zoom > 62;
    for (const k of W.kas || []) if ((k.p === me || me < 0 || W.ally(me, k.p)) && on(k.x, k.y)) B.range(k.x, k.y, k.r, PAPER, (x, z) => fx.gy(x, z), .7 * min(1, (k.t - T) / 15));
    if (this.sel.size === 1) { const e = W.id.get([...this.sel][0]); if (e && !e.dead && (e.p === me || me < 0)) { const a = e.k === 'u' ? UNITS[e.t].art : null, q = e.k === 'b' && e.t === 'uniq' && e.p >= 0 ? FACTIONS[W.P[e.p].f].uniq : null, r = a?.haka?.[0] || a?.thegn?.[0]; if (r) fx.range(e.x, e.y, r, GOLD); const b = q?.baray?.[0] || q?.stud?.[0]; if (b) fx.range(e.cx, e.cy, b, q.baray ? WATERY : GOLD); const h = e.k === 'b' && e.t === 'hall' && e.p >= 0 && FACTIONS[W.P[e.p].f].mod.kaffee; if (h) fx.range(e.cx, e.cy, h[0], 0xc98a4a); } }
    if (far) return; for (const b of W.B) if (b.ba && !b.dead && on(b.cx, b.cy) && this.seesB(b) && fx.rnd() < dt * 1.4) { const x = b.cx + fx.r(-1.6, 1.6), z = b.cy + fx.r(-1.6, 1.6); fx.gleam(x, fx.gy(x, z) + .12, z, .16, WATERY); }
    for (const u of W.U) { if (!(u.hzg > T || u.tgz > T) || u.dead || u.in || !on(u.x, u.y) || !this.sees(u.x, u.y) || this.hid(u)) continue; const v = this.us.get(u.id); if (!v) continue; const x = v.px + (v.x - v.px) * this.mix, z = v.py + (v.y - v.py) * this.mix, y = fx.gy(x, z), h = UNITS[u.t].tags[0] === 'cav' ? 1.6 : 1.15;
      if (u.hzg > T && fx.rnd() < dt * 7) { const a = t * 4 + u.id; fx.p(x + cos(a) * .2, y + h, z + sin(a) * .2, 0, .5, 0, .45, .05, .1, 0, 0xffb27a, .85, { drag: .5 }); } if (u.tgz > T && u.act === 2 && fx.rnd() < dt * 1.5) fx.gleam(x + fx.r(-.2, .2), y + h, z + fx.r(-.2, .2), .18, GOLD); }
  },
};
