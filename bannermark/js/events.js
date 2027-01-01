// Ereignisse auf der Karte: Schatz, Söldner, Wildherde, reiche Ernte, Unwetter, Hochwasser, Waldbrand, Wölfe, Plünderer. Läuft im Takt der Simulation, also überall gleich.
// W.E = { next, cur: laufende Ereignisse, burn: brennende Waldzellen }. Meldungen: ['event', art, 0 Warnung | 1 beginnt | 2 vorbei, x, y, spieler, sekunden]
import { C, UNITS, BUILDINGS, EVENTS, COLORS, SPOT, baseLook } from './data.js';
import { rnd, dist, clamp } from './num.js'; import { frosty } from './season.js';
const HZ = 10, sec = s => Math.round(s * HZ);
export const wild = () => ({ i: 'w', name: '', f: 0, team: 15, color: COLORS.length, ai: -1, res: [0, 0, 0, 0], age: 3, tech: {}, pop: 0, cap: 0, up: {}, alive: true, wild: 1, st: {}, eff: {}, hurt: null, ad: null, sum: { got: [0, 0, 0, 0], kill: 0, lost: 0, razed: 0, made: 0, ages: [], xp: 0 }, rate: [0, 0, 0, 0] });
const say = (W, e, ph, s = 0) => W.ev.push(['event', e.k, ph, e.x, e.y, e.p ?? -1, s]);
const live = W => W.P.filter(p => p.alive), isles = W => !!W.M.apart;
// Ein Platz, der für alle Völker möglichst gleich weit weg ist. ok(c) entscheidet, welche Zellen taugen
function fair(W, ok, tries = 90) {
  const N = W.N, B = live(W); let b = null, bs = 1e9; for (let i = 0; i < tries; i++) { const x = 7 + Math.floor(rnd(W) * (N - 14)), y = 7 + Math.floor(rnd(W) * (N - 14)), c = y * N + x; if (!ok(c, x, y)) continue; const D = B.map(p => dist(x, y, p.base[0], p.base[1])).sort((a, b) => a - b), s = (D.length > 1 ? D[1] - D[0] : 0) + (D[0] < 20 ? (20 - D[0]) * 5 : 0) + rnd(W) * 9; if (s < bs) { bs = s; b = [x, y, c]; } } return b;
}
const ground = W => { const r = W.reg[W.pf.cell(W.P[0].base[0] * C, W.P[0].base[1] * C)]; return (c, x, y) => !W.ter[c] && !W.res[c] && !W.occ[c] && !W.pf.block[c] && !W.land?.bed?.[c] && (isles(W) || W.reg[c] === r) && [1, -1, W.N, -W.N].every(d => !W.pf.block[c + d]); };
const at = q => [(q[0] + .5) * C, (q[1] + .5) * C], mins = W => W.t / 600;
const chest = (W, x, y, o) => { W.chests.push({ i: W.chests.length, x, y, r: 2, n: 0, exp: W.t + sec(260), ...o }); };
// Art → [Gewicht, Bedingung, Start]. Start gibt das Ereignis zurück oder null, wenn es hier nicht geht
const KIND = {
  treasure: [3, () => true, W => { const sea = W.M.navy && (isles(W) || rnd(W) < .4), q = fair(W, sea ? c => W.sm[c] && !W.res[c] : ground(W)); if (!q) return null; const [x, y] = at(q); chest(W, x, y, { k: sea ? 'wreck' : 'treasure', n: Math.min(700, 220 + Math.floor(mins(W) / 4) * 70) }); return { x, y, t1: W.t + sec(260), c: W.chests.length - 1 }; }],
  merc: [2, W => mins(W) > 4 && !isles(W), W => { const q = fair(W, ground(W)); if (!q) return null; const [x, y] = at(q), m = mins(W); chest(W, x, y, { k: 'merc', n: m < 10 ? 180 : m < 20 ? 300 : m < 34 ? 460 : 640, L: m < 10 ? ['sling', 'sling', 'sling', 'spear', 'spear', 'archer'] : m < 20 ? ['lands', 'lands', 'pavis', 'pavis', 'camel', 'camel', 'sling'] : m < 34 ? ['corsair', 'corsair', 'lands', 'lands', 'pavis', 'pavis', 'camel'] : ['sniper', 'sniper', 'corsair', 'corsair', 'corsair', 'lands', 'lands'], exp: W.t + sec(240) }); return { x, y, t1: W.t + sec(240), c: W.chests.length - 1 }; }],
  herd: [2, () => true, W => { const sea = W.M.navy && rnd(W) < .5, N = W.N, q = fair(W, sea ? c => W.sm[c] && !W.res[c] : ground(W)); if (!q) return null; const [x, y] = at(q); let n = 0; for (let k = 0; k < 90 && n < (sea ? 6 : 9); k++) { const c = q[2] + Math.floor(rnd(W) * 7 - 3) * N + Math.floor(rnd(W) * 7 - 3); if (sea) { if (W.sm[c] && !W.res[c]) { W.res[c] = 6; W.amt[c] = W.amt0[c] = SPOT[6].amt; W.ev.push(['grow', c, 6]); n++; } } else if (c >= 0 && c < N * N && (c % N > 4) && W._grow(c, 5, 260)) n++; } return n > 2 ? { x, y, t1: W.t + 1, sea: sea ? 1 : 0, k2: sea ? 'shoal' : 'herd' } : null; }],
  feast: [2, W => mins(W) > 4, W => { const p = live(W)[0]; W.feast = 1; return { x: p.base[0] * C, y: p.base[1] * C, t1: W.t + sec(75), all: 1 }; }],
  storm: [2, W => mins(W) > 5, W => ({ x: W.N * C / 2, y: W.N * C / 2, t0: W.t + sec(20), t1: W.t + sec(95), all: 1 })],
  flood: [2.5, W => mins(W) > 5 && W.ter.some(t => t === 2) && !W.M.ex && !W.M.land?.wan && !frosty(W, 135), W => { const L = []; for (let c = 0; c < W.N * W.N; c++) if (W.ter[c] === 2) L.push(c); const c = L[Math.floor(rnd(W) * L.length)]; return { x: (c % W.N + .5) * C, y: (((c / W.N) | 0) + .5) * C, t0: W.t + sec(25), t1: W.t + sec(105) }; }],
  fire: [1.6, W => mins(W) > 5 && [0, 1, 3].includes(baseLook(W.cfg.look)), W => { const N = W.N, q = fair(W, (c, x, y) => { if (W.res[c] !== 1) return false; let n = 0; for (let j = -3; j <= 3; j++) for (let i = -3; i <= 3; i++) n += W.res[c + j * N + i] === 1; return n > 18; }, 400); if (!q) return null; const [x, y] = at(q); W.E.burn.push([q[2], W.t + sec(14)]); return { x, y, t1: W.t + sec(70) }; }],
  wolves: [1.5, W => mins(W) > 5 && calm(W), W => pack(W, Math.min(9, 3 + Math.floor(mins(W) / 5)), 24, 20, () => 'wolf', 110)],
  raid: [1.1, W => mins(W) > 10 && calm(W), W => { const m = mins(W); return pack(W, Math.round(Math.min(16, 5 + Math.floor(m / 3)) * (1 + (W.host.b[W.P[0].age] - 1) * .5)), 34, 45, i => (!i && m > 14 ? 'chief' : m > 22 ? ['bandit', 'bandbow', 'rider', 'bandit', 'gunner'][i % 5] : m > 14 ? ['bandit', 'bandbow', 'rider', 'bandit'][i % 4] : ['bandit', 'bandbow', 'bandit'][i % 3]), 170); }],
};
const calm = W => W.t > (W.cfg.grace || 0) * 600 + 600;
// Rudel oder Bande sammelt sich außer Sichtweite eines Volkes auf derselben Landfläche
function pack(W, n, far, warn, kind, last) {
  const L = live(W), p = L[Math.floor(rnd(W) * L.length)], N = W.N, r = W.reg[W.pf.cell(p.base[0] * C, p.base[1] * C)]; let b = null, bs = 1e9; for (let i = 0; i < 120; i++) { const x = 6 + Math.floor(rnd(W) * (N - 12)), y = 6 + Math.floor(rnd(W) * (N - 12)), c = y * N + x; if (W.ter[c] || W.pf.block[c] || W.land?.bed?.[c] || W.occ[c] || W.reg[c] !== r || (!W.cfg.sand && W.P.some((q, k) => W.vis[k][c] === 2))) continue; const s = Math.abs(dist(x, y, p.base[0], p.base[1]) - far) + rnd(W) * 4; if (s < bs) { bs = s; b = [x, y]; } } if (!b || bs > 22) return null;
  const [x, y] = at(b); return { x, y, p: p.i, t0: W.t + sec(warn), t1: W.t + sec(warn + last), n, L: Array.from({ length: n }, (_, i) => kind(i)), u: null };
}
function start(W) {
  const E = W.E, L = Object.keys(KIND).filter(k => k !== E.last && KIND[k][1](W)); for (let g = 0; g < 4 && L.length; g++) { let s = 0; for (const k of L) s += KIND[k][0]; let r = rnd(W) * s, k = L[0]; for (const q of L) { r -= KIND[q][0]; if (r <= 0) { k = q; break; } } const e = KIND[k][2](W); if (!e) { L.splice(L.indexOf(k), 1); continue; } e.k = e.k2 || k; E.last = k; e.st = e.t0 ? 0 : 1; E.cur.push(e); say(W, e, e.st, Math.round(((e.t0 || e.t1) - W.t) / HZ)); return; }
}
// Ein bestimmtes Ereignis sofort auslösen (Prüfungen, Cheats)
export function trigger(W, k) { const e = KIND[k]?.[2](W); if (!e) return false; e.k = e.k2 || k; e.st = e.t0 ? 0 : 1; W.E.cur.push(e); say(W, e, e.st, Math.round(((e.t0 || e.t1) - W.t) / HZ)); return true; }
export const KINDS = Object.keys(KIND);
const water = (W, on) => { W.flood = on; for (let c = 0; c < W.N * W.N; c++) if (W.ter[c] === 2 && !W.deck[c] && !W.occ[c]) W.pf.block[c] = on ? 1 : W.res[c] ? 2 : 0; W.pf.ver++; W._regions(); };
export function events(W) {
  const E = W.E, lv = EVENTS[W.cfg.events | 0]; if (E.burn.length && W.t % 5 === 0) burning(W, E); if (W.t % HZ) return; if (lv) { if (E.next < 0) E.next = W.t + sec(lv[0]); if (W.t >= E.next) { E.next = W.t + sec(lv[1] + rnd(W) * lv[2]); if (E.cur.filter(e => e.k !== 'treasure' && e.k !== 'merc' && e.k !== 'lava' && e.z == null).length < 2) start(W); } }
  if (!E.cur.length) return; const keep = []; for (const e of E.cur) {
    if (e.c != null) { const c = W.chests[e.c]; if (c.got) continue; if (W.t >= e.t1) { c.got = 1; say(W, e, 2); continue; } keep.push(e); continue; }
    if (!e.st && W.t >= e.t0) { e.st = 1; say(W, e, 1, Math.round((e.t1 - W.t) / HZ)); if (e.k === 'storm') W.rain = 1; if (e.k === 'flood') water(W, 1); if (e.L) e.u = e.L.map((t, i) => W._spawn(t, 'w', e.x + (i % 5 - 2) * .8, e.y + ((i / 5) | 0) * .8).id); }
    if (e.st && e.k === 'storm' && W.t < e.t1 && rnd(W) < .34) strike(W);
    if (e.u) { if (!hunt(W, e)) { say(W, e, 2); continue; } keep.push(e); continue; }
    if (W.t >= e.t1) { if (e.k === 'storm') W.rain = 0; if (e.k === 'flood') water(W, 0); if (e.k === 'feast') W.feast = 0; if (e.k !== 'herd' && e.k !== 'shoal') say(W, e, 2); continue; } keep.push(e);
  } E.cur = keep;
}
// Blitz: meist irgendwo, manchmal in ein Gebäude oder den Wald
function strike(W) {
  const N = W.N, b = rnd(W) < .3 ? W.B.filter(b => b.p >= 0 && !b.dead && b.done && !BUILDINGS[b.t].flat && !BUILDINGS[b.t].wall) : []; let x, y; if (b.length) { const q = b[Math.floor(rnd(W) * b.length)]; x = q.cx; y = q.cy; W._harm(q, Math.min(q.hp * .25, 160)); if (!q.dead) W._kindle(q); } else { x = (4 + rnd(W) * (N - 8)) * C; y = (4 + rnd(W) * (N - 8)) * C; }
  W.ev.push(['bolt', x, y]); W.near(x, y, 1.5, u => { if (!(u.nvg > W.t)) W._harm(u, 55); }); if (W.air) W.bolt(x, y); const c = W.pf.cell(x, y); if (W.res[c] === 1 && W.E.burn.length < 30) W.E.burn.push([c, W.t + sec(12)]);
}
function burning(W, E) {
  const N = W.N, on = new Set(E.burn.map(b => b[0])), keep = [], wet = W.rain, full = E.burn.length > 70 || (E.n = (E.n || 0) + 1) > 260; for (const b of E.burn) {
    const [c, t] = b; if (W.res[c] !== 1) continue; if (W.t >= t) { W._deplete(c); continue; } keep.push(b); if (!full && !wet) for (const d of [1, -1, N, -N, N + 1, -N - 1]) if (W.res[c + d] === 1 && !on.has(c + d) && rnd(W) < .045) { on.add(c + d); keep.push([c + d, W.t + sec(9 + rnd(W) * 9)]); }
    const x = (c % N + .5) * C, y = (((c / N) | 0) + .5) * C; W.near(x, y, 1.9, u => W._harm(u, 2)); for (const d of [1, -1, N, -N]) { const b = W.id.get(W.occ[c + d]); if (b && b.k === 'b' && b.p >= 0 && !b.dead) { W._harm(b, 4); if (!b.dead) W._kindle(b); } }
  } E.burn = keep; if (!keep.length) E.n = 0;
}
// Rudel und Banden: suchen sich das nächste Opfer, am Ende ziehen sie ab. false = niemand mehr da
function hunt(W, e) {
  const L = e.u.map(i => W.id.get(i)).filter(Boolean); e.u = L.map(u => u.id); if (!L.length) return false; const off = W.t >= e.t1; for (const u of L) {
    if (off) { if (!e.off) W._order(u, { k: 'move', x: e.x, y: e.y }); if (dist(u.x, u.y, e.x, e.y) < 4 || W.t > e.t1 + sec(45)) { W._drop(u); u.dead = true; W.id.delete(u.id); W.ev.push(['fade', u.id]); } continue; } if (u.o || u.tgt) continue;
    let b = null, bd = 1e9; const beast = UNITS[u.t].tags.includes('beast'), me = W.regOf(u); for (const v of W.U) { if (v.dead || v.in || v.p === 'w' || v.air || W.regOf(v) !== me || W.ship(v)) continue; const d = dist(u.x, u.y, v.x, v.y) * (v.t === 'worker' ? .7 : beast ? 1.2 : 1) * (v.p === e.p ? .7 : 1); if (d < bd) { bd = d; b = [v.x, v.y]; } } if (!beast) for (const q of W.B) { if (q.dead || q.p < 0 || BUILDINGS[q.t].wall || !W.touches(u, [q.x, q.y, q.x + q.w - 1, q.y + q.h - 1])) continue; const d = dist(u.x, u.y, q.cx, q.cy) * (q.p === e.p ? .8 : 1.2); if (d < bd) { bd = d; b = [q.cx, q.cy + q.h * C / 2 + .5]; } }
    if (b) W._order(u, { k: 'amove', x: clamp(b[0] + (rnd(W) - .5) * 2, 1, W.N * C - 1), y: clamp(b[1] + (rnd(W) - .5) * 2, 1, W.N * C - 1) });
  } if (off) e.off = 1; return true;
}
