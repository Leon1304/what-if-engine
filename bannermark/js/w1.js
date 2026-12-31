// Eigenheiten der Völker 37–44, die in der Simulation mitrechnen: Hochwasser, Fallen, Lasso, Wagenburg, Großzelt, Sarissen, Kontermarsch, Pfähle, Verstecken … Ohne DOM, bitgleich, kein rnd (nur hash).
// sim.js ruft die Funktionen an festen Stellen auf (W.w1 = eines dieser Völker spielt mit, sonst läuft fast nichts davon). Daten und Texte: voelker_w1.js, Bild: w1view.js, Knöpfe: w1ui.js, Computer: w1ai.js
// Befehl { c: 'w1', k: 'flut' b · 'falle' u x y · 'zelt' b }
// Felder der Figuren: ls = wer ihn am Lasso hält, lt seit wann · wb = Stärke der Wagenburg (1–4) · hw = neben einer Wagenburg bis · fd = Flanke gedeckt bis · mc = Kontermarsch läuft · lu = versteckt, lm = Teams, die ihn trotzdem sehen · ld = an Land gegangen · wv = Nachbarn im Keil
// Am Gebäude: ft = Takt, in dem das Hochwasser befohlen wurde · bl = Glocke läutet bis.  W.gr = Fallen { id, p, x, y, s: zugeschnappt, sn: Teams, die sie kennen }
import { spied } from './w2b.js';
import { C, UNITS, BUILDINGS, FACTIONS, baseLook } from './data.js'; import { dist, hash } from './num.js'; import { WINTER } from './season.js'; import { SLOW } from './maps_a.js';
const HZ = 10, near = (W, u, r, fn) => W.near(u.x, u.y, r, fn), still = (W, u, n) => W.t - (u.mvd ?? -99) > n, tags = u => UNITS[u.t].tags, ship = u => tags(u)[0] === 'ship', foot = u => tags(u)[0] === 'inf';
const give = (u, k, t) => { u[k] = Math.max(u[k] || 0, t); u.sx = 1; };
export const FLUT = { r: 13.5, warn: 60, last: 600, rest: 1200, slow: .35, ice: .6, near: 14 }, FALLE = { cost: [0, 15, 0, 0], dig: 30, r: .62, gap: 1.3, hit: 46, max: 3, slow: 22, open: 150, see: 2.5, spot: 6 }, PFAHL = 5, ZELT = 16;
export const isW1 = f => f > 36 && f < 45;
const modOf = (W, p) => FACTIONS[W.P[p]?.f]?.mod, uniqOf = (W, b) => (b.t === 'uniq' && b.p >= 0 ? FACTIONS[W.P[b.p].f].uniq : null);
// ---------- Anfang jedes Takts: Wer spielt mit, wo steht Wasser? Beides folgt aus dem Stand und wird nicht gespeichert ----------
export function w1Start(W) {
  W.w1 = W.P.some(p => isW1(p.f)); W.flut = null; if (!W.w1) return;
  for (const b of W.B) if (b.ft != null && !b.dead) { const a = W.t - b.ft; if (a >= FLUT.warn && a < FLUT.warn + FLUT.last) (W.flut ||= []).push(b); if (a === FLUT.warn) W.ev.push(['flut', b.p, b.id, b.cx, b.cy]); if (a === FLUT.warn + FLUT.last) W.ev.push(['ebbe', b.p, b.id, b.cx, b.cy]); if (a >= FLUT.warn + FLUT.last + FLUT.rest) delete b.ft; }
}
// Steht hier das Wasser eines Beckens? Höher gelegenes Land bleibt trocken
export const under = (W, b, x, y) => dist(x, y, b.cx, b.cy) < FLUT.r && W.hgt(x, y) - W.hgt(b.cx, b.cy) < 1;
export const flutState = (W, b) => { if (b.ft == null) return [0, 0]; const a = W.t - b.ft; return a < FLUT.warn ? [1, FLUT.warn - a] : a < FLUT.warn + FLUT.last ? [2, FLUT.warn + FLUT.last - a] : [3, FLUT.warn + FLUT.last + FLUT.rest - a]; };      // [0 bereit · 1 Warnung · 2 Wasser · 3 Becken läuft voll, noch Takte]
const sandy = W => (W.sandy ??= baseLook(W.cfg.look ?? 0) === 3 ? 1 : 0);
// ---------- Tempo und Schlagfolge (jeden Takt aus _unit) ----------
export function w1Pace(W, u, d) {
  const t = W.t, a = d.art, T = d.tags, m = W.w1 ? modOf(W, u.p) : null;
  if (m?.sand && sandy(W) && (T[0] === 'inf' || T[0] === 'cav')) u.sp *= m.sand;
  if (W.flut && !u.on && T[0] !== 'ship' && !a?.wade) for (const b of W.flut) if (W.foe(b.p, u.p) && under(W, b, u.x, u.y) && !W.deck[W.pf.cell(u.x, u.y)]) { u.sp *= T.includes('siege') ? .03 : W.jz?.s === WINTER ? FLUT.ice : FLUT.slow; break; }
  if (a?.wade && W.M.ex?.slow && !u.on) { const c = W.pf.cell(u.x, u.y); if (!W.deck[c]) u.sp /= SLOW[W.M.ex.slow[c]]; }      // Wassergeusen: Furt und Sumpf bremsen nicht
  if (u.ls) rope(W, u);
  if (!a) return;
  if (a.burg) { if (still(W, u, a.burg)) { if (!u.wb || (t + u.id) % 5 === 0) { let n = 1; near(W, u, 2.6, v => { if (v !== u && v.t === u.t && W.ally(u.p, v.p) && still(W, v, a.burg)) n++; }); if (!u.wb) W.ev.push(['burg', u.id]); u.wb = Math.min(4, n); u.sx = 1; } } else if (u.wb) u.wb = 0; }
  if (a.march) { if ((t + u.id) % 5 === 0) { let n = 0; if (still(W, u, 8)) near(W, u, a.march[1], v => { if (v !== u && v.t === u.t && v.p === u.p) n++; }); u.mc = n >= a.march[0] ? 1 : 0; if (u.mc) u.sx = 1; } if (u.mc && still(W, u, 8)) u.hs *= a.march[2]; }
  if (a.lurk) { const on = still(W, u, a.lurk[0]) && t - (u.la ?? -99) > a.lurk[0] && !u.on; if (on && (!u.lu || (t + u.id) % 5 === 0)) { let k = 0; near(W, u, a.lurk[1], v => { if (W.foe(u.p, v.p)) k |= 1 << Math.min(30, W.P[v.p].team); }); u.lm = k; u.lu = 1; u.sx = 1; } else if (!on && u.lu) u.lu = u.lm = 0; }
}
// Sieht Spieler pi die Figur e nicht, obwohl sie im Sichtfeld steht? (Plastun im Gras)
export const unseen = (W, pi, e) => !!e.lu && !!W.P[pi] && W.foe(pi, e.p) && !(e.lm & (1 << Math.min(30, W.P[pi].team))) && !(W.w2b && spied(W, pi, e));      // Ballons sehen auch Getarnte (w2b.js)
// ---------- Lasso ----------
const freed = (W, u) => { u.ls = 0; u.nt = Math.min(u.nt || 0, W.t); W.ev.push(['frei', u.id]); };
function rope(W, u) {
  if (u.ls < 0) { if (!(u.nt > W.t)) u.ls = 0; return; }      // steckt in der Fallgrube
  const h = W.id.get(u.ls); if (!(u.nt > W.t)) { u.ls = 0; return; } if (!h || h.dead || h.in || dist(h.x, h.y, u.x, u.y) > 6) return freed(W, u);
  if (W.t - u.lt > 8 && (W.t + u.id) % 4 === 0) { let ok = 0; near(W, u, 1.15, v => { if (v !== u && !v.ls && W.ally(u.p, v.p) && !ship(v) && UNITS[v.t].atk) ok = 1; }); if (ok) freed(W, u); }      // ein Kamerad schneidet das Seil durch
}
// ---------- Schaden: Angreifer ohne Blick aufs Ziel ----------
export function w1Mettle(W, u, d) {
  let k = 1; const a = d.art, m = W.w1 ? modOf(W, u.p) : null; if (a?.last) k *= 1 + a.last * Math.max(0, 1 - u.hp / W.P[u.p].st[u.t].hp); if (a?.land && u.ld != null && W.t - u.ld < a.land[0]) k *= a.land[1];
  if (m && d.tags[0] === 'inf' && u.t !== 'worker') { if (m.grove && !d.wood && W.grove(u)) k *= 1.12; if (m.phal && u.fm > 0 && d.tags.includes('melee')) { let n = 0; near(W, u, 3.4, v => { if (v.p === u.p && v.fm === u.fm && foot(v)) n++; }); if (n >= 8) k *= m.phal; } }
  if (u.inn?.length && W.w1) { let n = 0; for (const i of u.inn) { const v = W.id.get(i); if (v && UNITS[v.t].art?.crew) n += UNITS[v.t].art.crew; } k *= 1 + Math.min(.2, n); } return k;      // Seesoldaten an Bord
}
// ---------- Der einzelne Schlag ----------
export function w1Strike(W, u, e, d, at) {
  const a = d.art; if (!a) return; if (u.lu) u.lu = u.lm = 0; if (a.wedge && (u.run || 0) > 5) { let n = 0; near(W, u, a.wedge[0], v => { if (v !== u && v.t === u.t && v.p === u.p) n++; }); u.wv = Math.min(n, a.wedge[2]); at.atk += u.wv * a.wedge[1] * at.k; }
  if (a.hunt && e.k === 'u' && !still(W, e, 2) && (e.vx || 0) * (e.x - u.x) + (e.vy || 0) * (e.y - u.y) > 0) { at.atk *= a.hunt; at.k *= a.hunt; }
}
// Ungenaue Schüsse: wo es wirklich einschlägt
export function scatter(W, u, d, X, Y) { const r = (1 - d.acc) * 3.4, a = hash(u.id, W.t, 5) - .5, b = hash(u.id, W.t, 6) - .5; return [X + a * r, Y + b * r]; }
// ---------- Was vom Treffer durchkommt. s.x, s.y = woher er kommt ----------
export function w1Soak(W, e, D, a, s) {
  const t = W.t, q = D.art, m = W.w1 ? modOf(W, e.p) : null; let k = 1; if (e.wb && still(W, e, 20)) { const n = e.wb - 1, sg = a.tags?.includes('siege') || a.boom || a.blast; k *= sg ? 1.25 : a.rng ? .56 - .05 * n : (a.tags?.[0] === 'cav' ? .6 : .85) - .05 * n; } else if (e.hw > t && a.rng && !a.tags?.includes('siege')) k *= .72;
  const fl = m?.flank && D.tags[0] === 'inf' && D.tags.includes('melee'); if (!q?.front && !fl) return k; if (s?.x == null) return k; const fx = e.fp === 1 ? e.fx : e.vx, fy = e.fp === 1 ? e.fy : e.vy; if (fx == null) return k; const x = s.x - e.x, y = s.y - e.y, L = Math.sqrt((x * x + y * y) * (fx * fx + fy * fy)); if (L < .01) return k; const c = (x * fx + y * fy) / L;
  if (c < .3) { if (e.fd > t) return k; if (q?.front) k *= q.front[2]; if (fl) k *= m.flank; } else if (q?.front && c > .55 && !a.tags?.includes('ele')) k *= a.rng ? q.front[1] : q.front[0]; return k;
}
// ---------- Nach dem Treffer ----------
export function w1After(W, a, pi, e, at) {
  const q = a.art, t = W.t; if (!q) return; if (e.k === 'b') { if (q.sack) sack(W, q, pi, e); return; } if (e.hp <= 0) return; const T = tags(e);
  if (q.panic && T[0] === 'cav' && !T.includes('ele')) { e.slow = Math.max(e.slow || 0, t + q.panic); give(e, 'dz', t + q.panic); }
  if (q.lasso && !e.on && !(e.nx > t) && T[0] !== 'ship' && !T.includes('siege') && !T.includes('ele') && !UNITS[e.t].art?.burg) { let h = null, bd = 9; W.near(at.x ?? e.x, at.y ?? e.y, 1.2, (v, D) => { if (v.p === pi && UNITS[v.t].art === q && D < bd) { bd = D; h = v; } }); if (h) { give(e, 'nt', t + q.lasso[0]); e.nx = t + q.lasso[1]; e.ls = h.id; e.lt = t; W.ev.push(['lasso', e.id, h.id]); } }
}
// Plünderer: Beute je Treffer am Gebäude, auch mit der Fackel. Ein Agadir schützt davor
export function sack(W, q, pi, b) { if (b.p < 0 || !W.P[pi] || BUILDINGS[b.t].wall || BUILDINGS[b.t].trap || !b.done || kept(W, b.p)) return; const g = W.P[pi].res; q.sack.forEach((v, i) => { g[i] += v; }); }
export const kept = (W, p) => !!W.P[p] && !!FACTIONS[W.P[p].f].uniq.keep && W.B.some(b => b.p === p && b.t === 'uniq' && b.done && !b.dead);
// Arsenal: Söldner billiger, solange es steht
export const hireW1 = (W, p) => { const k = FACTIONS[p.f].uniq.hire; return k && W.B.some(b => b.p === p.i && b.t === 'uniq' && b.done && !b.dead) ? k : 1; };
// ---------- Einmal je Sekunde ----------
export function w1Second(W) {
  if (!W.w1 && !W.U.some(u => isW1(UNITS[u.t].f))) return; const t = W.t;
  for (const u of W.U) { const a = UNITS[u.t].art; if (!a || u.dead || u.in) continue; if (a.shy) near(W, u, a.shy, v => { if (W.foe(u.p, v.p) && tags(v)[0] === 'cav' && !tags(v).includes('ele') && !UNITS[v.t].art?.burg && !camel(W, v)) give(v, 'dz', t + 13); }); if (u.wb) near(W, u, 3.5, v => { if (v !== u && W.ally(u.p, v.p) && !ship(v)) give(v, 'hw', t + 13); }); }
  if (!W.w1) return; for (const b of W.B) { const q = b.done && !b.dead && uniqOf(W, b); if (!q) continue;
    if (q.cheer) W.near(b.cx, b.cy, 13, v => { if (W.ally(b.p, v.p) && UNITS[v.t].atk && v.t !== 'worker') give(v, 'mu', t + 13); });
    if (q.bell) { let on = 0; W.near(b.cx, b.cy, q.bell, v => { if (!on && UNITS[v.t].atk && v.t !== 'worker' && v.t !== 'scout' && W.foe(b.p, v.p) && !unseen(W, b.p, v)) on = 1; }); if (on) { if (!(b.bl > t)) W.ev.push(['glocke', b.p, b.id, b.cx, b.cy]); b.bl = t + 60; } if (b.bl > t) W.near(b.cx, b.cy, q.bell, v => { if (v.p === b.p && UNITS[v.t].atk) { give(v, 'ms', t + 13); give(v, 'mu', t + 13); } }); } }
}
const camel = (W, v) => v.t === 'camel' || v.t === 'f36' || v.t === 'f43' || v.t === 'sp23b' || v.t === 'sp15b';
// ---------- Ende jedes Takts: Fallen und Pfähle im Wasser ----------
export function w1Tick(W) {
  for (const u of W.U) if (u.fm > 55 && !u.o && (!u.tgt || UNITS[u.t].rng) && !u.dead && !u.in && !u.on && u.mvd < W.t - 1 && u.hx != null) { const dx = u.hx - u.x, dy = u.hy - u.y, d = dx * dx + dy * dy; if (d > 1e-6 && d < 1) { const q = Math.sqrt(d), k = q > .06 ? .06 / q : 1; u.x += dx * k; u.y += dy * k; } }      // vom Nachbarn weggeschoben: zurück auf den Platz
  if (!W.w1) return; const t = W.t;
  if (W.gr?.length) { let del = 0; for (const g of W.gr) {
    if (g.s) { if (t - g.s > FALLE.open) del = g.id = -1; continue; } const land = W.occ[W.pf.cell(g.x, g.y)]; if (land) { del = g.id = -1; continue; }      // überbaut
    if ((t + g.id) % 10 === 0) W.near(g.x, g.y, FALLE.spot, (v, q) => { if (W.foe(g.p, v.p) && (q < FALLE.see * FALLE.see || v.t === 'scout' || v.t === 'falc' || v.t === 'pathf' || v.t === 'pathr' || v.t === 'worker')) g.sn |= 1 << Math.min(30, W.P[v.p].team); });
    let L = null; W.near(g.x, g.y, FALLE.r, v => { if (!v.on && !ship(v) && !tags(v).includes('siege') && W.foe(g.p, v.p)) (L ||= []).push(v); }); if (!L) continue; g.s = t; g.sn = -1; W.ev.push(['grube', g.p, g.x, g.y, L[0].id]);
    for (const v of L.sort((a, b) => a.id - b.id).slice(0, FALLE.max)) { v.mv = null; v.slow = Math.max(v.slow || 0, t + FALLE.slow); give(v, 'nt', t + 12); v.ls = -1; W._harm(v, tags(v)[0] === 'cav' ? FALLE.hit * 1.5 : FALLE.hit, g.p); }
  } if (del) W.gr = W.gr.filter(g => g.id > 0); }
  if (t % 5 === 0) for (const u of W.U) if (u.t === 'war' && !u.dead && W.P[u.p].f === 44 && still(W, u, 20)) near(W, u, PFAHL, v => { if (ship(v) && W.foe(u.p, v.p)) v.slow = Math.max(v.slow || 0, t + 7); });
}
// ---------- Falle legen: Auftrag 'falle' ----------
export const trapsOf = (W, p) => (W.gr || []).filter(g => g.p === p && !g.s).length;
export function trapWhy(W, pi, x, y) { const c = W.pf.cell(x, y), v = W.vis[pi]; if (!v[c]) return 'dark'; if (W.ter[c] === 1 || W.ter[c] === 2) return 'water'; if (W.pf.block[c] || W.occ[c] || W.way[c]) return 'taken'; if ((W.gr || []).some(g => g.p === pi && dist(g.x, g.y, x, y) < FALLE.gap)) return 'taken'; return null; }
export function trapStep(W, u, o, spd) {
  const p = W.P[u.p], a = UNITS[u.t].art; if (!a?.trapper) return W._next(u); if (dist(u.x, u.y, o.x, o.y) > .9) { u.act = 0; o.w = 0; if (W.go(u, o.x, o.y, .6, null, spd) && dist(u.x, u.y, o.x, o.y) > 1.2) W._next(u); return; }
  u.mv = null; if (!o.w) { if (trapWhy(W, u.p, o.x, o.y) || trapsOf(W, u.p) >= a.trapper || !W.can(p, FALLE.cost)) { W.ev.push(['nofalle', u.p, trapsOf(W, u.p) >= a.trapper ? 'trapMax' : W.can(p, FALLE.cost) ? 'taken' : 'poor']); return W._next(u); } W._pay(p, FALLE.cost); o.w = W.t; }
  u.act = 1; u.vx = o.x - u.x || .01; u.vy = o.y - u.y; if (W.t - o.w < FALLE.dig) return; (W.gr ||= []).push({ id: W.nid++, p: u.p, x: o.x, y: o.y, s: 0, sn: 0 }); W.ev.push(['falle', u.p, o.x, o.y]); W._next(u);
}
// ---------- Befehle. Rückgabe: Grund oder null ----------
export function w1Act(W, pi, a, mine, b) {
  const p = W.P[pi], q = b?.t === 'uniq' && b.p === pi && !b.dead ? FACTIONS[p.f].uniq : null;
  if (a.k === 'flut') { if (!q?.sluice || !b.done) return 'no'; if (b.ft != null) return 'flutWait'; b.ft = W.t; W.ev.push(['flutw', pi, b.id, b.cx, b.cy]); return null; }
  if (a.k === 'zelt') { if (!q || !FACTIONS[p.f].mod.tent || !b.done) return 'no'; if (b.fi) return 'burn'; const u = W._spawn('zelt', pi, b.cx, b.cy + b.h * C / 2 + .7); u.hp = p.st.zelt.hp * Math.max(.3, Math.min(1, b.hp / W.maxHp(b))); W._raze(b, 2); W.ev.push(['yurt', pi, u.id, b.cx, b.cy]); return null; }
  if (a.k === 'falle') { const L = mine.filter(u => UNITS[u.t].art?.trapper), x = Math.max(0, Math.min(W.N * C, +a.x || 0)), y = Math.max(0, Math.min(W.N * C, +a.y || 0)); if (!L.length) return 'no'; const why = trapWhy(W, pi, x, y); if (why) return why; if (trapsOf(W, pi) >= UNITS[L[0].t].art.trapper) return 'trapMax'; if (!W.can(p, FALLE.cost)) return 'poor'; let u = null, bd = 1e9; for (const v of L) { const d = dist(v.x, v.y, x, y) + (v.o?.k === 'falle' ? 40 * (1 + v.q.length) : 0); if (d < bd) { bd = d; u = v; } } W._order(u, { k: 'falle', x, y }, a.q || u.o?.k === 'falle'); return null; }
  return 'no';
}
// Bauplatz: Die Schleuse gehört in die Nähe eigener Gebäude. Das Zelt steht nur einmal
export function w1Check(W, pi, x, y, w, h) { if (!FACTIONS[W.P[pi].f].uniq.sluice) return null; const X = x + w / 2, Y = y + h / 2; for (const b of W.B) if (b.p === pi && !b.dead && b.done && !BUILDINGS[b.t].wall && !BUILDINGS[b.t].trap && b.t !== 'farm' && Math.max(Math.abs(b.x + b.w / 2 - X), Math.abs(b.y + b.h / 2 - Y)) < FLUT.near) return null; return 'sluice'; }
// ---------- Prüfsumme und Speichern ----------
// Angekommen in einer eigenen Formation: genau auf den Platz, damit Wand an Wand und Glied an Glied schließt
export const settleW1 = (W, u, o) => { if (o.fm > 55 && !(u.q?.length) && dist(u.x, u.y, o.x, o.y) < .4) { u.x = o.x; u.y = o.y; } };
export const w1Sum = (W, m) => { if (!W.w1) return; for (const g of W.gr || []) m(g.x + g.y * 3 + (g.s || 0) + g.sn * 7); for (const b of W.B) if (b.ft != null || b.bl) m((b.ft || 0) + (b.bl || 0) * 3); for (const u of W.U) if (u.sx) m((u.ls || 0) + (u.wb || 0) * 3 + (u.lu || 0) * 5 + (u.lm || 0) * 7 + (u.mc || 0) * 11 + (u.hw || 0) * 13 + (u.fd || 0) * 17); };
export const w1Save = W => (W.gr?.length ? { gr: W.gr } : {}), w1Load = (W, s) => { if (s.gr) W.gr = s.gr; W.w1 = W.P.some(p => isW1(p.f)); };
