// Eigenheiten der Völker 45–49, die in der Simulation mitrechnen: Giftwolken, Ratten, Karren, wachsende Gebäude, Wurzeln, Tarnung, Diebstahl, Rauch, Schwimmen, Kristallbecken, Auferstehung. Ohne DOM, bitgleich, kein rnd (nur hash).
// sim.js ruft die Funktionen an festen Stellen auf. W.w2 = eines der Völker 45–53 spielt mit, W.w2a = eines von 45–49, W.w2s = Atlanter (dann gibt es die Wegeebene W.pw). Sonst läuft davon nichts. Daten: voelker_w2a.js, Bild: w2aview.js, Knöpfe: w2aui.js, Computer: w2aai.js
// Befehl { c: 'w2a', k: 'ratten' u b · 'rauch' u · 'ruhe' b }
// Felder der Figuren: gif = in der Giftwolke bis · bli = geblendet bis · wur = verwurzelt, wux, wuy wo · pau = Fähigkeit ruht bis · rau = im Rauch bis · wdg = schon einmal auferstanden · lu, lm (w1.js) = versteckt, wer ihn trotzdem sieht
// Am Gebäude: rat = Ratten bis · grab = Wartende im Hügel, grN = nächster Aufstieg, grZ = Hügel ruht · kenn = Teams, die die Zitadelle entdeckt haben.  Am Spieler: dieb = [seit, gestohlen].  W.wo = Wolken { id, p, k: 0 Gift · 1 Rauch, x, y, r, t: bis }
import { C, UNITS, BUILDINGS, FACTIONS, hero } from './data.js'; import { dist, hash } from './num.js'; import { WINTER } from './season.js'; import { grove } from './nation.js';
const HZ = 10, tags = u => UNITS[u.t].tags, ship = u => tags(u)[0] === 'ship', still = (W, u, n) => W.t - (u.mvd ?? -99) > n, fresh = (v, t, n) => t - (v ?? -99) <= n, bit = (W, p) => 1 << Math.min(30, W.P[p].team), rectD = (x, y, b) => { const dx = Math.max(b.x * C - x, 0, x - (b.x + b.w) * C), dy = Math.max(b.y * C - y, 0, y - (b.y + b.h) * C); return Math.sqrt(dx * dx + dy * dy); };
export const isW2A = f => f > 44 && f < 50, GIFT = { weak: .8, last: 30, max: 40 }, RATTEN = { yield: .5, clean: 40, heal: 7 }, KLAU = { cap: 150, per: 600, guard: 5, at: ['market', 'windmill', 'vkorn', 'vmarkt'] }, NACHT = { from: .83, to: .2, see: 6, scout: 9, tower: 9 }, RAUCH = { shot: .35, see: 2.5 }, WUCHS = { rate: .5, wood: 40, max: 26, r: 9, every: 12 }, BECKEN = { douse: 12, mend: 1.5 }, GRAB = { hp: .6 };
const modOf = (W, p) => FACTIONS[W.P[p]?.f]?.mod, uniqOf = (W, b) => (b.t === 'uniq' && b.p >= 0 ? FACTIONS[W.P[b.p].f].uniq : null);
const fire = a => !!(a.fire || a.heat || a.art?.brand), heavy = a => !!(a.tags?.includes('siege') || a.boom || a.blast || a.gun);
// ---------- Wer spielt mit? Folgt aus den Spielern und wird nicht gespeichert ----------
export function w2aInit(W) { W.w2 = W.P.some(p => p.f > 44 && p.f < 54); W.w2a = W.P.some(p => isW2A(p.f)) || (!!W.cfg.sand && W.U.some(u => isW2A(UNITS[u.t].f))); W.w2s = !dry(W) && W.P.some(p => FACTIONS[p.f].mod.swim); if (W.w2s && !W.pw) W.pw = deep(W); }
// Karten, auf denen „Wasser“ keines ist: Lava und offener Himmel
const dry = W => W.M.land?.k === 'lavaplain' || !!W.M.land?.sky;
// Dritte Wegeebene für alle, die schwimmen: Sperren und Tore stehen in W.pf und gelten sofort mit, nur Wasser ist offen. Eigene Rechenfelder, damit sich die Ebenen nicht stören
function deep(W) {
  const P = W.pf, n = W.N * W.N, D = Object.create(P), base = Object.getPrototypeOf(P).pass; Object.assign(D, { g: new Float64Array(n), from: new Int32Array(n), mark: new Int32Array(n), heap: new Int32Array(n * 8 + 16), key: new Float64Array(n * 8 + 16), flows: new Map(), bk: [], run: 0, pk: null });
  D.pass = function (i, team) { const t = W.ter[i]; return (t === 1 || (t === 2 && !!W.flood)) && !W.occ[i] && !W.shut?.[i] ? true : base.call(P, i, team); }; return D;
}
// Wer schwimmt: Fußvolk, Heiler und Bannerträger der Atlanter, keine Siedler, Reiter, Geschütze
export const swims = (W, u) => { const d = UNITS[u.t]; return !!modOf(W, u.p)?.swim && u.t !== 'worker' && (d.tags[0] === 'inf' || !!d.heal || u.t === 'banner'); };
export const inWater = (W, u) => { const c = W.pf.cell(u.x, u.y); return W.ter[c] === 1 && !W.deck[c]; };
// ---------- Tag und Nacht, wie light.js sie zeigt ----------
export const hourOf = W => W.sb?.hour ?? ((W.cfg.day ?? 1) ? (W.t / 6000 + .35) % 1 : .43), endless = W => W.sb?.hour == null && !(W.cfg.day ?? 1), night = W => { const h = hourOf(W); return h < NACHT.to || h > NACHT.from; };
export function w2aStart(W) {
  if (W.cfg.sand && W.t % 10 === 0) w2aInit(W); if (!W.w2a) return; W.nacht = night(W); W.ewig = endless(W); W.tw = null;
  if (W.P.some(p => p.f === 47) || W.cfg.sand) W.tw = W.B.filter(b => b.p >= 0 && b.done && !b.dead && (BUILDINGS[b.t].arrows || BUILDINGS[b.t].gun || uniqOf(W, b)?.arrows || uniqOf(W, b)?.mg));
}
// ---------- Tempo, Tarnung, Wurzeln (jeden Takt aus _unit) ----------
export function w2aPace(W, u, d) {
  const t = W.t, a = d.art, m = modOf(W, u.p);
  if (a?.root) { if (still(W, u, a.root[0]) && !u.on) { if (!u.wur) { u.wur = 1; u.wux = u.x; u.wuy = u.y; W.ev.push(['wurz', u.id, 1]); } } else if (u.wur) { u.wur = 0; W.ev.push(['wurz', u.id, 0]); } }
  if (a?.veil || m?.night || u.rau > t || (u.lu && !a?.lurk)) veil(W, u, a, m);
}
function veil(W, u, a, m) {
  const t = W.t, smoke = u.rau > t, own = !!a?.veil, dark = !!m?.night && tags(u)[0] === 'inf' && u.t !== 'worker' && (W.nacht || (W.ewig && still(W, u, 40)));
  const on = !u.on && (smoke ? !fresh(u.la, t, 10) : (own || dark) && !fresh(u.la, t, 40) && !fresh(u.ht, t, 30)); if (!on) { if (u.lu && !a?.lurk) u.lu = u.lm = 0; return; }
  if (u.lu && (t + u.id) % 5) return; const r = smoke ? RAUCH.see : own ? a.veil[1] : NACHT.see; let k = 0;
  W.near(u.x, u.y, NACHT.scout, (v, q) => { if (!W.foe(u.p, v.p)) return; const s = v.t === 'scout' || v.t === 'falc' || hero(v.t) || v.t === 'sp2a' ? NACHT.scout : UNITS[v.t].art?.reveal || r; if (q <= s * s) k |= bit(W, v.p); }); for (const b of W.tw || []) if (W.foe(u.p, b.p) && rectD(u.x, u.y, b) < NACHT.tower) k |= bit(W, b.p);
  u.lm = k; u.lu = 1; u.sx = 1;
}
// ---------- Schaden: Angreifer ohne Blick aufs Ziel ----------
export function w2aMettle(W, u, d) {
  let k = 1; const t = W.t, a = d.art, m = modOf(W, u.p); if (u.gif > t) k *= GIFT.weak; if (u.bli > t && d.rng) k *= .6; if (a?.calm && still(W, u, 8)) k *= a.calm;
  if (m) { if (m.frost && W.jz?.s === WINTER && !ship(u) && u.t !== 'worker') k *= m.frost; if (m.day && !W.nacht && !W.ewig && d.tags[0] === 'inf' && u.t !== 'worker') k *= m.day; if (a?.shore && !nearSea(W, u) && pool(W, u)) k *= a.shore; } return k;
}
const nearSea = (W, u) => { const N = W.N, c = W.pf.cell(u.x, u.y), x = c % N, y = (c / N) | 0; for (let j = Math.max(0, y - 2); j <= Math.min(N - 1, y + 2); j++) for (let i = Math.max(0, x - 2); i <= Math.min(N - 1, x + 2); i++) if (W.ter[j * N + i] === 1) return true; return false; };
export const pool = (W, u) => W.B.some(b => b.t === 'uniq' && b.done && !b.dead && uniqOf(W, b)?.pool && W.ally(b.p, u.p) && dist(b.cx, b.cy, u.x, u.y) < uniqOf(W, b).pool);
// ---------- Der einzelne Schlag, vor allen anderen Regeln (dort endet die Tarnung) ----------
export function w2aStrike(W, u, e, d, at) {
  const a = d.art, t = W.t; if (W.w2a) u.la = t; if (!a) return;
  if (a.stab && u.lu && !(e.k === 'u' && u.lm & (e.p >= 0 ? bit(W, e.p) : 0))) { at.atk *= a.stab; W.ev.push(['dolch', u.id, e.id]); } if (u.lu && !a.lurk) u.lu = u.lm = 0;
  if (e.k !== 'u') return; const T = tags(e), big = T[0] === 'ship' || T.includes('siege') || T.includes('ele');
  if (a.snare && !(u.pau > t) && !(e.nx > t) && !big && !e.on && !e.air) { u.pau = t + a.snare[0]; u.sx = e.sx = 1; e.nt = Math.max(e.nt || 0, t + a.snare[1]); e.nx = t + 60; W.ev.push(['wurzel', e.id, u.id]); }
  if (a.surf && !(u.pau > t) && !e.air) {
    const [cd, way, r] = a.surf, D = dist(u.x, u.y, e.x, e.y) || 1, x = (e.x - u.x) / D, y = (e.y - u.y) / D, L = []; u.pau = t + cd; u.sx = 1; W.near(u.x, u.y, d.rng + .6, v => { if (v.on || v.dead || !W.foe(u.p, v.p) || v.wur) return; const q = tags(v); if (q[0] === 'ship' || q.includes('siege') || q.includes('ele') || (q[0] === 'cav' && q.includes('heavy'))) return; const X = v.x - u.x, Y = v.y - u.y, s = X * x + Y * y; if (s > 0 && Math.abs(X * y - Y * x) < r * (.45 + s * .25)) L.push(v); });
    for (const v of L) { const T = W.pt(v); for (let i = 0; i < 4; i++) W._shift(v, x * way / 4, y * way / 4, T); v.slow = Math.max(v.slow || 0, t + 12); v.mv = null; } W.ev.push(['welle', u.id, x, y, L.length]);
  }
}
// ---------- Was vom Treffer durchkommt ----------
export const w2aPlate = (e, D, ar) => (e.wur && D.art?.root ? ar + D.art.root[1] : ar);
export function w2aSoak(W, e, D, a) { let k = 1; const m = modOf(W, e.p); if (e.rau > W.t && a.rng && !a.area && !heavy(a)) k *= RAUCH.shot; if (m?.tinder && fire(a)) k *= e.wur ? 1.5 : m.tinder; if (m?.brittle && heavy(a) && !ship(e)) k *= m.brittle; return k; }
export function w2aAfter(W, a, pi, e) { const q = a.art, t = W.t; if (e.k === 'b') { if (q.steal) steal(W, q, pi, e); return; } if (e.hp <= 0) return; if (q.blind && UNITS[e.t].rng) { if (!(e.bli > t)) W.ev.push(['blend', e.id]); e.bli = t + q.blind[0]; e.sx = 1; } }
// ---------- Diebstahl: höchstens KLAU.cap je Minute und Opfer, Wächter daneben verhindern ihn ----------
export function guarded(W, b, pi) { let on = false; W.near(b.cx, b.cy, b.w * C / 2 + KLAU.guard, v => { if (!on && W.foe(pi, v.p) && UNITS[v.t].atk && v.t !== 'worker' && v.t !== 'scout' && !ship(v)) on = true; }); return on; }
export function steal(W, q, pi, b) {
  const p = W.P[pi], o = W.P[b.p]; if (!p || !o || pi < 0 || b.p < 0 || !b.done || !W.foe(pi, b.p) || !(KLAU.at.includes(b.t) || BUILDINGS[b.t].drop) || b.t === 'harbor') return; if (guarded(W, b, pi)) { if (!fresh(b.klT, W.t, 80)) { b.klT = W.t; W.ev.push(['wache', pi, b.id]); } return; }
  if (!o.dieb || W.t - o.dieb[0] >= KLAU.per) o.dieb = [W.t, 0]; let r = 0; for (let i = 1; i < 4; i++) if (o.res[i] > o.res[r]) r = i; const n = Math.min(q.steal, KLAU.cap - o.dieb[1], Math.floor(o.res[r])); if (n < 1) return; o.dieb[1] += n; o.res[r] -= n; p.res[r] += n; W.ev.push(['klau', pi, b.p, r, n, b.cx, b.cy]);
}
// ---------- Wolken ----------
const cloud = (W, k, p, x, y, r, last) => { const L = W.wo ||= []; for (const c of L) if (c.k === k && c.p === p && dist(c.x, c.y, x, y) < .8) { c.t = Math.max(c.t, W.t + last); return; } if (L.length >= GIFT.max) L.shift(); L.push({ id: W.nid++, p, k, x, y, r, t: W.t + last }); W.ev.push(['wolke', k, x, y, r, last]); };
export function w2aLand(W, s, d) { const [r, last] = d.art.cloud; if (s.p >= 0) cloud(W, 0, s.p, s.X, s.Y, r, last); }
// ---------- Jemand ist gefallen: Karren des Totengräbers, Grabhügel ----------
export function w2aDie(W, u, how) {
  const T = tags(u); if (T[0] === 'ship' || T.includes('siege') || u.air || T[0] === 'worker' && how === 2) return; const D = [];
  W.near(u.x, u.y, 8, v => { if (v !== u && UNITS[v.t].art?.reap && !(v.pau > W.t)) D.push(v); });
  for (const v of D) { const [r, hp, n] = UNITS[v.t].art.reap, L = []; W.near(v.x, v.y, r, w => { if (w === u || !W.ally(v.p, w.p) || ship(w) || tags(w).includes('siege')) return; const m = W.P[w.p].st[w.t].hp; if (w.hp < m) L.push([w.hp / m, w, m]); }); if (!L.length) continue; L.sort((a, b) => a[0] - b[0] || a[1].id - b[1].id); L.length = Math.min(n, L.length); for (const [, w, m] of L) { w.hp = Math.min(m, w.hp + hp / L.length); W.ev.push(['kraft', w.id, v.id]); } v.pau = W.t + 5; v.sx = 1; }
  const F = modOf(W, u.p) && FACTIONS[W.P[u.p].f]; if (!F?.uniq.tomb || !W.P[u.p].alive || !riser(u)) return; let b = null, bd = 1e9; for (const q of W.B) { if (q.p !== u.p || q.t !== 'uniq' || !q.done || q.dead || (q.grab?.length || 0) >= F.uniq.tomb[0]) continue; const d = dist(q.cx, q.cy, u.x, u.y); if (d < bd) { bd = d; b = q; } } if (!b) return;
  if (!b.grab?.length) b.grN = W.t + F.uniq.tomb[1]; (b.grab ||= []).push(u.t); W.ev.push(['grabein', u.id, b.id, u.x, u.y]);
}
const riser = u => { const d = UNITS[u.t], T = d.tags; return (T[0] === 'inf' || T[0] === 'cav') && d.atk > 0 && !d.boom && !hero(u.t) && !u.ttl && u.t !== 'worker' && u.t !== 'scout'; };
export const riseCost = (W, p, k) => { const q = FACTIONS[p.f].uniq.tomb[2] / W.squad(p, k); return W.cost(p, 'u', k).map(v => Math.round(v * q)); };
function rise(W, b, q) {
  if (!b.grab?.length || b.grZ || W.t < b.grN) return; const p = W.P[b.p], k = b.grab[0], c = riseCost(W, p, k); b.grN = W.t + 10; if (p.pop + UNITS[k].pop > p.cap || !W.can(p, c)) return; b.grN = W.t + q.tomb[1]; b.grab.shift(); W._pay(p, c); W._born(b, k, p); const u = W.U[W.U.length - 1]; u.hp *= GRAB.hp; u.wdg = 1; W.ev.push(['auferst', b.p, u.id, b.id]);
}
// ---------- Ratten ----------
export const ratBait = b => b.k === 'b' && !b.dead && b.done && (b.t === 'farm' || b.t === 'well' || b.t === 'pasture'), ratYield = (W, f) => (f.rat > W.t ? RATTEN.yield : 1);
const spoil = (W, b) => { if (b.t === 'well') for (const p of W.P) if (W.ally(p.i, b.p)) W._fields(p); };
export function w2aStep(W, u, o, spd) {
  const a = UNITS[u.t].art, b = W.id.get(o.id); if (o.a !== 'ratten' || !a?.rats || !b || !ratBait(b) || !W.foe(u.p, b.p) || u.pau > W.t) return W._next(u); if (rectD(u.x, u.y, b) > a.rats[2]) { u.act = 0; if (W.go(u, b.cx, b.cy, a.rats[2] - .5, [b.x, b.y, b.x + b.w - 1, b.y + b.h - 1], spd) && u.jam === W.t) W._next(u); return; }
  u.mv = null; u.vx = b.cx - u.x || .01; u.vy = b.cy - u.y; const was = b.rat > W.t; b.rat = Math.max(b.rat || 0, W.t + a.rats[0]); u.pau = W.t + a.rats[1]; u.sx = 1; if (!was) spoil(W, b); W.ev.push(['ratten', u.p, u.id, b.id, b.cx, b.cy, b.p]); W._next(u);
}
// ---------- Einmal je Sekunde ----------
export function w2aSecond(W) {
  if (!W.w2a) return; const t = W.t;
  for (const u of W.U) {
    if (u.dead || u.in || !(u.p >= 0)) continue; const d = UNITS[u.t], m = modOf(W, u.p);
    if (d.heal) { W.near(u.x, u.y, 5, v => { if (v.gif > t && W.ally(u.p, v.p)) v.gif = 0; }); for (const c of W.wo || []) if (!c.k && W.foe(c.p, u.p) && dist(c.x, c.y, u.x, u.y) < 5) c.t -= 10; for (const b of W.B) if (b.rat > t && !b.dead && W.ally(u.p, b.p) && rectD(u.x, u.y, b) < RATTEN.heal) { b.rat -= RATTEN.clean; if (b.rat <= t) b.rat = t; } }
    if (m?.grow) { if (ship(u)) { if (u.t === 'war' && t - (u.ht ?? -99) > 80) u.hp = Math.min(W.P[u.p].st[u.t].hp, u.hp + 3); } else if (t - (u.ht ?? -99) > 20 && u.hp < W.P[u.p].st[u.t].hp && grove(W, u)) W._mend(u, .8); }
    if (u.wur && d.art?.root) u.hp = Math.min(W.P[u.p].st[u.t].hp, u.hp + d.art.root[2]);
    if (m?.swim && !ship(u) && inWater(W, u)) W._mend(u, .5); if (d.art?.douse && (t / HZ + u.id) % 2 === 0) douse(W, u.p, u.x, u.y, d.art.douse, 1);
  }
  for (const b of W.B.slice()) {
    if (b.dead || b.p < 0) continue; const p = W.P[b.p], q = uniqOf(W, b), m = FACTIONS[p.f].mod;
    if (b.rat != null && b.rat <= t) { delete b.rat; spoil(W, b); W.ev.push(['rattenweg', b.p, b.id]); }
    if (m.grow) { if (!b.done && !b.pack) { const k = WUCHS.rate / W.bTime(b) * (m.buildSpd || 1) * p.eff.xbuild * W._hurry(p), h = W.maxHp(b); b.pr += k; b.hp = Math.min(h, b.hp + k * h * .96); if (b.pr >= 1) W._finish(b); } if (b.fi > t) { W._harm(b, (3 + W.maxHp(b) * .004) * (.35 + (b.he || 0)) * (m.tinder - 1), b.fb ?? -1); if (b.dead) continue; } }
    if (!b.done || !q) continue;
    if (b.t === 'uniq' && p.f === 45) W.near(b.cx, b.cy, 13, u => { if (W.ally(b.p, u.p)) { if (u.gif > t) u.gif = 0; if (u.tox > t) u.tox = 0; } });
    if (q.sprout && (t / HZ + b.id) % WUCHS.every === 0) sprout(W, b); if (q.pool) { W.near(b.cx, b.cy, q.pool, u => { if (u.p === b.p) W._mend(u, BECKEN.mend); }); douse(W, b.p, b.cx, b.cy, BECKEN.douse, 2); } if (q.tomb) rise(W, b, q);
  }
}
function douse(W, p, x, y, r, n) { for (const b of W.B) if (b.fi > W.t && !b.dead && W.ally(p, b.p) && rectD(x, y, b) < r) { b.fi = b.he = 0; W.ev.push(['douse', b.cx, b.cy]); if (--n <= 0) return; } }
// Der Weltenbaum sät: nur jede zweite Zelle, nie neben Gebäuden oder unter Füßen, damit niemand eingeschlossen wird
function sprout(W, b) {
  const N = W.N, x = Math.floor(b.cx / C), y = Math.floor(b.cy / C), L = [], R = WUCHS.r; let n = 0; for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const X = x + i, Y = y + j, d = i * i + j * j; if (d > R * R || X < 4 || Y < 4 || X > N - 5 || Y > N - 5) continue; const c = Y * N + X; if (W.res[c] === 1) n++; if (d < 16 || (X & 1) || (Y & 1) || W.res[c] || W.ter[c]) continue; let ok = 1; for (let v = -1; v < 2 && ok; v++) for (let u = -1; u < 2; u++) { const k = c + v * N + u; if (W.occ[k] || W.way[k] || W.deck[k] || (W.res[k] && W.res[k] !== 1)) { ok = 0; break; } } if (ok) L.push(c); }
  if (n >= WUCHS.max || !L.length) return; for (let k = 0; k < 4; k++) { const c = L[Math.floor(hash(b.id, W.t, k) * L.length)], X = (c % N + .5) * C, Y = (((c / N) | 0) + .5) * C; let free = true; W.near(X, Y, 1.3, () => { free = false; }); if (free && W._grow(c, 1, WUCHS.wood)) return; }
}
// ---------- Ende jedes Takts ----------
export function w2aTick(W) {
  if (!W.w2a) return; const t = W.t; for (const u of W.U) if (u.wur && !u.dead && !((u.mvd ?? -99) >= t - 1)) { u.x = u.wux; u.y = u.wuy; }      // verwurzelt: niemand schiebt ihn
  if (W.wo?.length && t % 5 === 0) { W.wo = W.wo.filter(c => c.t > t); for (const c of W.wo) W.near(c.x, c.y, c.r, v => { if (v.air || ship(v)) return; if (c.k) { if (W.ally(c.p, v.p) && !tags(v).includes('siege')) { v.rau = t + 7; v.sx = 1; } } else if (W.foe(c.p, v.p) && !tags(v).includes('siege')) { if (!(v.gif > t)) W.ev.push(['hust', v.id]); v.gif = t + GIFT.last; v.sx = 1; } }); }
  if (t % 5 === 0) for (const b of W.B) { const q = !b.dead && uniqOf(W, b); if (!q?.veil) continue; let k = b.kenn || 0; const far = b.cd > 0 ? 14 : 0; W.near(b.cx, b.cy, Math.max(far, q.veil), (v, d) => { if (W.foe(b.p, v.p) && (far || d <= q.veil * q.veil)) k |= bit(W, v.p); }); if (fresh(b.ht, t, 10) && b.hb >= 0 && W.P[b.hb]) k |= bit(W, b.hb); if (k !== (b.kenn || 0)) { for (const p of W.P) if (W.foe(p.i, b.p) && (k & ~(b.kenn || 0)) & bit(W, p.i)) W.ev.push(['entdeckt', p.i, b.id, b.cx, b.cy]); b.kenn = k; } }
}
// Weiß Spieler p nichts von dieser Zitadelle?
export const veiled = (W, p, b) => b.t === 'uniq' && b.p >= 0 && !!uniqOf(W, b).veil && !!W.P[p] && W.foe(p, b.p) && !((b.kenn || 0) & bit(W, p));
// ---------- Befehle. Rückgabe: Grund oder null ----------
export function w2aAct(W, pi, a, mine, b, e) {
  const t = W.t; if (a.k === 'ruhe') { if (!b || !uniqOf(W, b)?.tomb) return 'no'; b.grZ = b.grZ ? 0 : 1; return null; }
  if (a.k === 'rauch') { const L = mine.filter(u => UNITS[u.t].art?.smoke && !u.in), u = L.find(u => !(u.pau > t)); if (!L.length) return 'no'; if (!u) return 'w2aWait'; const [r, last, cd] = UNITS[u.t].art.smoke; u.pau = t + cd; u.sx = 1; cloud(W, 1, pi, u.x, u.y, r, last); W.ev.push(['rauch', pi, u.id, u.x, u.y]); return null; }
  if (a.k === 'ratten') { const L = mine.filter(u => UNITS[u.t].art?.rats && !u.in); if (!L.length || !e || !ratBait(e) || !W.foe(pi, e.p) || !W.seen(pi, e)) return 'w2aBait'; const R = L.filter(u => !(u.pau > t)).sort((p, q) => dist(p.x, p.y, e.cx, e.cy) - dist(q.x, q.y, e.cx, e.cy) || p.id - q.id); if (!R.length) return 'w2aWait'; W._order(R[0], { k: 'w2a', a: 'ratten', id: e.id }, a.q); return null; }
  return 'no';
}
// ---------- Prüfsumme und Speichern (Felder an Figuren, Gebäuden und Spielern stehen ohnehin im Spielstand) ----------
export const w2aSum = (W, m) => { if (!W.w2a) return; for (const c of W.wo || []) m(c.x + c.y * 3 + c.t + c.k * 7); for (const b of W.B) if (b.grab || b.rat != null || b.kenn) m((b.rat || 0) + (b.grab?.length || 0) * 3 + (b.grN || 0) * 5 + (b.kenn || 0) * 7 + (b.grZ || 0) * 11); for (const p of W.P) if (p.dieb) m(p.dieb[0] + p.dieb[1] * 3); for (const u of W.U) if (u.sx || u.wur) m((u.gif || 0) + (u.bli || 0) * 3 + (u.wur || 0) * 5 + (u.pau || 0) * 7 + (u.rau || 0) * 11 + (u.lu || 0) * 13 + (u.lm || 0) * 17); };
export const w2aSave = W => (W.wo?.length ? { wo: W.wo } : {}), w2aLoad = (W, s) => { W.wo = s.wo || null; w2aInit(W); };
