// Eigenheiten der Völker 50–53, die in der Simulation mitrechnen: Horst und Ankerturm, feuerfeste Knappen, brennende Schiffe, Fallschirme, aufgezogene Uhrwerke, Große Uhr, Schrott, Federsprünge, Tunnel. Ohne DOM, bitgleich, kein rnd (nur hash).
// sim.js und flug.js rufen die Funktionen an festen Stellen auf (W.w2b = eines dieser Völker spielt mit oder eine ihrer Figuren steht auf der Karte, sonst läuft nichts davon). Daten und Texte: voelker_w2b.js, Bild: w2bview.js, Knöpfe: w2bui.js, Computer: w2bai.js
// Befehl { c: 'w2b', k: 'tunnel' u x y (Gräber und Begleiter) · 'durch' u id (durch einen offenen Tunnel) }
// Felder der Figuren: uz = zuletzt aufgezogen · mf = zuletzt geflickt · cf = hängt bis dahin am Fallschirm · hj = [x, y, X, Y, Anfang, Takte] Sprung · hn = nächster Sprung ab · bu = Schiff brennt bis, bh = von wem angezündet
// Am Stand: W.tn = Tunnel { id, p, x, y, X, Y, t0, o: offen ab, e: Ende, n: nächster darf hinein ab, z: so weit zugeschüttet } · W.tr = unterwegs darin { u, g, r: Richtung, t: Ankunft } · W.sc = Schrott { x, y, w, g, s, t }
import { C, UNITS, BUILDINGS, FACTIONS } from './data.js'; import { dist, hash, clamp } from './num.js'; import { WINTER } from './season.js'; import { wind } from './sonder.js'; import { gust, spot, steer, lift, put, FLUG } from './flug.js';
const HZ = 10, tags = u => UNITS[u.t].tags, walks = T => T[0] === 'inf' || T[0] === 'cav', give = (u, k, t) => { u[k] = Math.max(u[k] || 0, t); u.sx = 1; };
export const isW2b = f => f > 49 && f < 54;
export const HORST = { r: 14, rest: 30, k: .025 }, FEST = .15, BRAND = { last: 40, dmg: 3 }, SCHIRM = { fall: 25, drift: .05 };
// WERK: r Umkreis der Uhren, frisch bis fresh Takte, dann müde bis worn · sp, hs: so viel verliert ein ganz Abgelaufener · top: Schlagfolge frisch aufgezogen · wet: Regen und Winter (Tempo, Schlagfolge)
export const WERK = { r: 13, fresh: 900, worn: 1800, sp: .18, hs: .15, top: 1.06, wet: [.9, .92], fix: 5, quiet: 20 }, STUNDE = { each: 1200, last: 200, hs: 1.15, sp: 1.12, train: 1.5 }, SCHROTT = { k: .2, max: 120, last: 1200, r: 1 };
export const SPRUNG = { far: 5.2, near: 1.3, n: 8, rest: 120, daze: 10 }, TUNNEL = { cost: [0, 40, 0, 0], max: 2, far: 22, near: 4, dig: 30, speed: 2, last: 600, fill: 30, hurt: .25, gap: 3 };
const modOf = (W, p) => FACTIONS[W.P[p]?.f]?.mod, uniqOf = (W, b) => (b.t === 'uniq' && b.p >= 0 ? FACTIONS[W.P[b.p].f].uniq : null);
// ---------- Anfang jedes Takts ----------
export function w2bStart(W) {
  if (!W.w2b) { if (W.t % HZ !== 1) return; if (!W.P.some(p => isW2b(p.f)) && !W.U.some(u => !u.dead && isW2b(own(u.t)))) return; W.w2b = 1; } W.w2 = 1;
  W.chm = null; const a = W.t % STUNDE.each; if (W.t >= STUNDE.each && a < STUNDE.last) for (const p of W.P) if (FACTIONS[p.f].uniq.chime && p.alive) { const b = clock(W, p.i); if (!b) continue; (W.chm ||= []).push(p.i); if (!a) W.ev.push(['schlag', p.i, b.id, b.cx, b.cy]); }
}
const own = t => { const m = /^(?:f|sp)(\d+)/.exec(t); return m ? +m[1] : -1; }, clock = (W, p) => W.B.find(b => b.p === p && b.t === 'uniq' && b.done && !b.dead);
export const chimeT = (W, p) => (W.chm?.includes(p.i) ? STUNDE.train : 1), chimeIn = W => (W.t < STUNDE.each ? STUNDE.each - W.t : W.t % STUNDE.each < STUNDE.last ? 0 : STUNDE.each - W.t % STUNDE.each);
// Uhrwerker essen nicht: Nahrung wird zu Holz und Gold, ab der Säulenzeit auch zu Stein. Siedler, Händler und Schiffe kosten wie bei allen
export const brass = (c, key) => { const d = UNITS[key], F = c[0]; if (!F || key === 'worker' || !walks(d.tags)) return c; const r = v => Math.round(v / 5) * 5, late = d.age > 0; return [0, r(c[1] + F * (late ? .42 : .5)), r(c[2] + F * (late ? .28 : .32)), r(c[3] + (late ? F * .15 : 0))]; };
// ---------- Tempo und Schlagfolge (jeden Takt aus _unit). true = diesen Takt tut er sonst nichts ----------
const runs = (W, u, d) => (modOf(W, u.p)?.brass || d.art?.wound) && walks(d.tags) && !!d.atk && u.t !== 'worker' && u.t !== 'scout';
export const worn = (W, u) => clamp((W.t - (u.uz ?? W.t) - WERK.fresh) / (WERK.worn - WERK.fresh), 0, 1);
export function w2bPace(W, u, d) {
  const t = W.t; if (u.cf) { if (t < u.cf) return hang(W, u); u.cf = 0; u.ld = t; u.sx = 1; u.hx = u.x; u.hy = u.y; W.ev.push(['landung', u.id]); }
  if (u.hj) return leap(W, u);
  if (runs(W, u, d)) { u.uz ??= t; const k = worn(W, u); if (k) { u.sp *= 1 - WERK.sp * k; u.hs *= 1 - WERK.hs * k; } else if (t - u.uz < 30) u.hs *= WERK.top; if (W.rain || W.jz?.s === WINTER) { u.sp *= WERK.wet[0]; u.hs *= WERK.wet[1]; } if (W.chm?.includes(u.p)) { u.hs *= STUNDE.hs; u.sp *= STUNDE.sp; } }
  return !!d.art?.hop && (t + u.id) % 3 === 0 && !(u.hn > t) && !u.on && !(u.nt > t) && !(u.net > t) && over(W, u, d);
}
// ---------- Federspringer: über Mauer, Tor, Spieße oder Graben, wenn das Ziel gerade dahinter liegt ----------
function goal(W, u) { const o = u.o, e = u.tgt && W.id.get(u.tgt); if (e && !e.dead && !e.in && e.k === 'u' && o?.k !== 'move') return [e.x, e.y]; if (!o) return null; if (o.k === 'atk') { const q = W.id.get(o.id); return q && !q.dead ? (q.k === 'b' ? [q.cx, q.cy] : [q.x, q.y]) : null; } return (o.k === 'move' || o.k === 'amove') && o.x != null ? [o.gx ?? o.x, o.gy ?? o.y] : null; }
// 0 frei · 1 darüber geht es · 2 zu hoch (Haus, Fels, Baum)
function bar(W, c, T) { if (W.pf.pass(c, T) && !W.shut?.[c]) return 0; if (W.shut?.[c]) return 1; const b = W.occ[c] && W.id.get(W.occ[c]); if (b) { const B = BUILDINGS[b.t]; return B?.wall || B?.gate || B?.spiky || B?.trap ? 1 : 2; } return W.ter[c] === 1 && !W.res[c] ? 1 : 2; }
export function over(W, u) {
  const g = goal(W, u); if (!g) return false; const dx = g[0] - u.x, dy = g[1] - u.y, D = Math.sqrt(dx * dx + dy * dy); if (D < 1.4) return false; const T = W.pt(u), X = dx / D, Y = dy / D, M = W.N * C - 1; let at = 0;
  for (let s = .4; s <= SPRUNG.far; s += .25) { const x = u.x + X * s, y = u.y + Y * s; if (x < 1 || y < 1 || x > M || y > M || s > D + .3) return false; const c = W.pf.cell(x, y), k = bar(W, c, T); if (k === 2) return false; if (k) { at ||= s; continue; } if (!at) { if (s > SPRUNG.near) return false; continue; }
    const lx = x + X * .3, ly = y + Y * .3, l = W.pf.cell(lx, ly); if (bar(W, l, T) || W.reg[l] !== W.reg[W.pf.cell(g[0], g[1])]) return false; u.hj = [u.x, u.y, lx, ly, W.t, SPRUNG.n]; u.hn = W.t + SPRUNG.rest; u.sx = 1; u.mv = null; W.ev.push(['hopp', u.id]); return leap(W, u); } return false;
}
function leap(W, u) { const [x, y, X, Y, t0, n] = u.hj, k = Math.min(1, (W.t - t0 + 1) / n), L = dist(x, y, X, Y) || 1; u.x = x + (X - x) * k; u.y = y + (Y - y) * k; u.vx = (X - x) / L; u.vy = (Y - y) / L; u.mvd = W.t; u.act = 0; if (k >= 1) { u.hj = undefined; u.mv = null; if (!u.o) { u.hx = X; u.hy = Y; } u.slow = Math.max(u.slow || 0, W.t + SPRUNG.daze); u.cd = Math.max(u.cd, .6); W.ev.push(['landung', u.id]); } return true; }
// ---------- Fallschirm ----------
const rough = W => (W.rain ? 1 : wind(W) < 1 ? 1.2 : .25);
function hang(W, u) { const [gx, gy] = gust(W), k = rough(W) * SCHIRM.drift, x = clamp(u.x + gx * k, 1, W.N * C - 1), y = clamp(u.y + gy * k, 1, W.N * C - 1); if (W.pf.pass(W.pf.cell(x, y), W.pt(u))) { u.x = x; u.y = y; } u.act = 0; u.tgt = 0; u.cd = Math.max(u.cd, .3); return true; }
const open = (W, v, n) => { v.cf = W.t + n; v.sx = 1; W.ev.push(['schirm', v.id]); };
// Entladen über dem Ziel, ohne zu landen: alle Springer hintereinander. Wer keinen Schirm hat, steigt danach unten aus
export function jump(W, u, o, spd) {
  const i = u.inn.findIndex(q => UNITS[W.id.get(q)?.t]?.art?.chute); if (i < 0) return false; if (o.jx === undefined) { const g = spot(W, W.team(u.p), o.x, o.y, 8); o.jx = g ? g[0] : null; o.jy = g ? g[1] : null; } if (o.jx === null) return false; lift(u, 1); if (!steer(W, u, o.jx, o.jy, 1.5, spd) && dist(u.x, u.y, o.jx, o.jy) > 2.5) return true; if (u.al < .7 || (W.t + u.id) % 4) return true;
  const v = W.id.get(u.inn[i]), n = (o.out ||= []).length, a = hash(v.id, 3, 1) - .5, b = hash(v.id, 4, 1) - .5; u.inn.splice(i, 1); put(W, v, u.x + a * (2 + n * .4), u.y + b * (2 + n * .4)); o.out.push(v.id); open(W, v, SCHIRM.fall); if (u.inn.length) return true;
  const L = o.out.map(q => W.id.get(q)).filter(q => q && !q.dead && !q.in && !q.o); o.out = null; if (L.length) W._group(L, ...W.reachable(L[0], o.x, o.y), 'amove', false, 0, {}); W._next(u); return true;
}
// Der Ballon stürzt: Springer kommen heil heraus, solange Land darunter ist
export const bail = (W, v, al) => { if (!W.w2b || !UNITS[v.t].art?.chute || al < FLUG.low) return false; open(W, v, 8 + Math.round(17 * al)); return true; };
// ---------- Was vom Treffer durchkommt ----------
export function w2bSoak(W, e, D, a) { if (e.cf > W.t && !a.rng && !a.area && !a.blast) return 0; return D.art?.fireproof && a.fire ? FEST : 1; }
// Drachenkopfschiff: sein Feuer greift auf Häuser und fremde Schiffe über
export function w2bAfter(W, a, pi, e) { if (a.shot !== 'p_flame' || a.tags?.[0] !== 'ship') return; if (e.k === 'b') { if (!e.dead) W._kindle(e, pi, .15); return; } if (e.hp > 0 && tags(e)[0] === 'ship' && !W.rain) { if (!(e.bu > W.t)) W.ev.push(['brand', e.id]); give(e, 'bu', W.t + BRAND.last); e.bh = pi; } }
// Zerstörte Uhrwerke lassen Schrott liegen (aus _die, u ist schon aus dem Spiel)
export function scrap(W, u, how) {
  if (!modOf(W, u.p)?.brass || u.in || u.air || how === 2 || u.ttl || u.t === 'worker') return; const T = tags(u); if (T[0] === 'ship' || T[0] === 'wagon') return; const c = brass(UNITS[u.t].cost, u.t), k = SCHROTT.k, q = { x: u.x, y: u.y, w: Math.round(c[1] * k), g: Math.round(c[2] * k), s: Math.round(c[3] * k), t: W.t }; if (!(q.w + q.g + q.s) || W.ter[W.pf.cell(u.x, u.y)] === 1) return; const L = W.sc ||= []; L.push(q); if (L.length > SCHROTT.max) L.shift();
}
// ---------- Einmal je Sekunde ----------
// Ballon: sieht aus der Luft Getarnte (unseen in w1.js) und Fallgruben
export const spied = (W, pi, e) => W.AU.some(u => !u.dead && !u.in && UNITS[u.t].art?.eye && W.ally(pi, u.p) && dist(u.x, u.y, e.x, e.y) < UNITS[u.t].art.eye);
function spy(W) { for (const u of W.AU) { const r = UNITS[u.t].art?.eye; if (r && !u.dead && !u.in) for (const b of W.B) if (BUILDINGS[b.t].trap === 2 && !b.dead && W.hidden(u.p, b) && dist(u.x, u.y, b.cx, b.cy) < r) b.sn = (b.sn || 0) | 1 << W.P[u.p].team; } }
export function w2bSecond(W) {
  if (!W.w2b) return; const t = W.t; spy(W);
  for (const b of W.B) { if (!b.done || b.dead || b.p < 0) continue; const p = W.P[b.p], m = FACTIONS[p.f];
    if (b.t === 'uniq' && m.uniq.roost) for (const u of W.AU) { if (u.dead || u.in || u.p !== b.p || t - (u.ht || -999) < HORST.rest || u.nf === t) continue; const s = W.P[u.p].st[u.t].hp; if (u.hp < s && dist(u.x, u.y, b.cx, b.cy) < HORST.r) { u.hp = Math.min(s, u.hp + s * HORST.k); u.nf = t; } }
    if (m.mod.brass && (b.t === 'hall' || b.t === 'castle' || b.t === 'tower' || b.t === 'gtower' || b.t === 'uniq')) { W.near(b.cx, b.cy, WERK.r + b.w * C / 2, u => { if (u.p === b.p) u.uz = t; }); for (const i of b.inn || []) { const u = W.id.get(i); if (u) u.uz = t; } } }
  for (const u of W.U) { const a = UNITS[u.t].art; if (!a?.winder || u.dead || u.in) continue; u.uz = t; W.near(u.x, u.y, a.winder, v => { if (!W.ally(u.p, v.p)) return; v.uz = t; const T = tags(v), m = T[0] === 'ship' || T.includes('siege') || v.t !== 'worker' && walks(T) && modOf(W, v.p)?.brass; if (!m || v.mf === t || t - (v.ht ?? -99) < WERK.quiet) return; const s = W.P[v.p].st[v.t].hp; if (v.hp < s) { v.hp = Math.min(s, v.hp + WERK.fix); v.mf = t; v.sx = 1; } }); }
  for (const u of W.U) if (u.bu > t && !u.dead) { if (W.rain) u.bu = 0; else W._harm(u, BRAND.dmg, u.bh); }
}
// ---------- Ende jedes Takts: Schrott aufsammeln, Tunnel ----------
export function w2bTick(W) {
  if (!W.w2b) return; const t = W.t;
  if (W.sc?.length && t % 5 === 0) { let del = 0; for (const q of W.sc) { if (t - q.t > SCHROTT.last) { q.t = -1; del = 1; continue; } if (t - q.t < 15) continue; let b = null, bd = 9; W.near(q.x, q.y, SCHROTT.r, (u, d) => { if (d < bd && u.p !== 'w' && W.P[u.p]?.alive && walks(tags(u)) && !u.on && !(u.cf > t)) { bd = d; b = u; } }); if (!b) continue; const p = W.P[b.p]; [0, q.w, q.g, q.s].forEach((v, i) => { p.res[i] += v; p.sum.got[i] += v; }); W.ev.push(['schrott', b.p, q.x, q.y, q.w, q.g, q.s]); q.t = -1; del = 1; } if (del) W.sc = W.sc.filter(q => q.t >= 0); }
  if (W.tr?.length) { const keep = []; for (const q of W.tr) { const u = W.id.get(q.u), g = W.tn.find(g => g.id === q.g); if (!u || u.dead) continue; if (!g || t < q.t) { keep.push(q); continue; } if (!out(W, u, g, q.r)) { q.t = t + 10; keep.push(q); } } W.tr = keep; }
  if (W.tn?.length && t % 5 === 0) { let del = 0; for (const g of W.tn) { const busy = (W.tr || []).some(q => q.g === g.id); if (t >= g.e && !busy) { g.id = -1; del = 1; W.ev.push(['tunzu', g.p, g.x, g.y, g.X, g.Y, 0]); continue; }
    let k = -1; for (let i = 0; i < 2; i++) { let foe = 0, own = 0; W.near(i ? g.X : g.x, i ? g.Y : g.y, 1.4, u => { if (W.ally(g.p, u.p)) own = 1; else if (W.foe(g.p, u.p) && UNITS[u.t].atk && tags(u)[0] === 'inf') foe = 1; }); if (foe && !own) k = i; } g.z = k < 0 ? Math.max(0, g.z - 5) : g.z + 5; if (g.z < TUNNEL.fill) continue;
    del = 1; W.ev.push(['tunzu', g.p, g.x, g.y, g.X, g.Y, 1]); for (const q of W.tr || []) if (q.g === g.id) { const u = W.id.get(q.u); if (u && !u.dead) { out(W, u, g, k ? 1 : 0, 1); W._harm(u, W.P[u.p].st[u.t].hp * TUNNEL.hurt); } } W.tr = (W.tr || []).filter(q => q.g !== g.id); g.id = -1; }      // verschüttet: wer drin ist, kommt angeschlagen am anderen Ende heraus
    if (del) W.tn = W.tn.filter(g => g.id > 0); }
}
// Heraus am Ende (r = 0: von x, y nach X, Y). must = auf jeden Fall
function out(W, u, g, r, must) { const x = r ? g.x : g.X, y = r ? g.y : g.Y, c = W.pf.near(Math.floor(x / C), Math.floor(y / C), W.team(u.p)); if (c < 0 && !must) return false; const L = dist(g.x, g.y, g.X, g.Y) || 1, s = r ? -1 : 1, dx = (g.X - g.x) / L * s, dy = (g.Y - g.y) / L * s, k = hash(u.id, 5, 3) - .5, l = hash(u.id, 6, 3) - .5; u.in = 0; u.x = c < 0 ? x : (c % W.N + .5 + k * .6) * C; u.y = c < 0 ? y : (((c / W.N) | 0) + .5 + l * .6) * C; u.vx = dx; u.vy = dy; u.mv = null; W._next(u); [u.hx, u.hy] = W.reachable(u, u.x + dx * 2 + k * 3, u.y + dy * 2 + l * 3); W.ev.push(['tunaus', g.p, x, y]); return true; }
// ---------- Tunnel graben ----------
export const tunnelsOf = (W, p) => (W.tn || []).filter(g => g.p === p).length + W.U.filter(u => u.p === p && !u.dead && u.o?.k === 'grab').length;
export const digger = (W, L, x, y) => { let b = null, bd = 1e9; for (const u of L) { if (!UNITS[u.t].art?.tunnel || u.in || u.on) continue; const d = dist(u.x, u.y, x, y); if (d < bd) { bd = d; b = u; } } return b; };
export function tunWhy(W, pi, x0, y0, x, y) {
  const D = dist(x0, y0, x, y), c = W.pf.cell(x, y), T = W.team(pi), N = W.N; if (D > TUNNEL.far) return 'tunFar'; if (D < TUNNEL.near) return 'tunNear'; if (!W.vis[pi][c]) return 'dark'; if (W.ter[c] === 1 || W.ter[c] === 2) return 'water'; if (W.pf.block[c] || W.occ[c] || W.way[c] || W.shut?.[c] || W.deck[c]) return 'taken'; void T; void N;
  for (let i = 1, n = Math.ceil(D); i < n; i++) { const q = W.pf.cell(x0 + (x - x0) * i / n, y0 + (y - y0) * i / n); if (W.ter[q] === 1 || W.shut?.[q]) return 'tunWet'; } return (W.tn || []).some(g => dist(g.x, g.y, x, y) < TUNNEL.gap || dist(g.X, g.Y, x, y) < TUNNEL.gap) ? 'taken' : null;
}
export function digStep(W, u, o, spd) {
  const p = W.P[u.p]; if (dist(u.x, u.y, o.sx, o.sy) > .9) { u.act = 0; o.w = 0; if (W.go(u, o.sx, o.sy, .6, null, spd) && dist(u.x, u.y, o.sx, o.sy) > 1.2) W._next(u); return; }
  u.mv = null; if (!o.w) { const why = tunWhy(W, u.p, o.sx, o.sy, o.x, o.y) || (W.can(p, TUNNEL.cost) ? null : 'poor'); if (why) { W.ev.push(['notun', u.p, why]); return W._next(u); } W._pay(p, TUNNEL.cost); o.w = W.t; W.ev.push(['tungrab', u.p, o.sx, o.sy]); }
  u.act = 1; u.vx = o.x - u.x || .01; u.vy = o.y - u.y; if (W.t - o.w < TUNNEL.dig) return; const D = dist(o.sx, o.sy, o.x, o.y); (W.tn ||= []).push({ id: o.id, p: u.p, x: o.sx, y: o.sy, X: o.x, Y: o.y, t0: W.t, o: W.t + Math.round(D * 2), e: W.t + Math.round(D * 2) + TUNNEL.last, n: 0, z: 0 }); W.ev.push(['tunnel', u.p, o.sx, o.sy, o.x, o.y]); u.act = 0; u.o = { k: 'tunl', id: o.id, e: 0, x: o.sx, y: o.sy };
}
export const crawls = (W, u) => (W.fits(u) || u.t === 'worker') && UNITS[u.t].r < .7;
export function tunStep(W, u, o, spd) {
  const g = (W.tn || []).find(g => g.id === o.id), wait = (x, y, r) => { if (dist(u.x, u.y, x, y) > r) W.go(u, x, y, r - .3, null, spd); else { u.mv = null; u.act = 0; } };
  if (!g) { if (!W.U.some(v => v.o?.k === 'grab' && v.o.id === o.id && !v.dead)) return W._next(u); return wait(o.x, o.y, 2.6); } if (!W.ally(g.p, u.p)) return W._next(u); o.e ??= dist(u.x, u.y, g.x, g.y) <= dist(u.x, u.y, g.X, g.Y) ? 0 : 1; const x = o.e ? g.X : g.x, y = o.e ? g.Y : g.y;
  if (dist(u.x, u.y, x, y) > 1.3) { if (W.go(u, x, y, 1, null, spd) && dist(u.x, u.y, x, y) > 2.4) W._next(u); return; } u.mv = null; u.act = 0; if (W.t < g.o || W.t < g.n) return; g.n = W.t + 3; u.in = g.id; u.tgt = 0; (W.tr ||= []).push({ u: u.id, g: g.id, r: o.e, t: W.t + 5 + Math.round(dist(g.x, g.y, g.X, g.Y) / TUNNEL.speed * HZ) }); W.ev.push(['tunein', g.p, x, y]);
}
// ---------- Befehle. Rückgabe: Grund oder null ----------
export function w2bAct(W, pi, a, mine) {
  const p = W.P[pi], x = clamp(+a.x || 0, 0, W.N * C - .1), y = clamp(+a.y || 0, 0, W.N * C - .1), L = mine.filter(u => !u.in && crawls(W, u));
  if (a.k === 'durch') { const g = (W.tn || []).find(g => g.id === (a.id | 0)); if (!g || !W.ally(g.p, pi) || !L.length) return 'no'; const e = dist(L[0].x, L[0].y, g.x, g.y) <= dist(L[0].x, L[0].y, g.X, g.Y) ? 0 : 1; for (const u of L) W._order(u, { k: 'tunl', id: g.id, e, x: e ? g.X : g.x, y: e ? g.Y : g.y }, a.q); return null; }
  if (a.k === 'tunnel') { const u = digger(W, L, x, y); if (!u) return 'no'; const c = W.pf.cell(u.x, u.y), N = W.N, sx = (c % N + .5) * C, sy = (((c / N) | 0) + .5) * C; if (W.deck[c] || W.ter[c] === 2 || W.occ[c]) return 'taken'; if (tunnelsOf(W, pi) >= TUNNEL.max) return 'tunMax'; const why = tunWhy(W, pi, sx, sy, x, y); if (why) return why; if (!W.can(p, TUNNEL.cost)) return 'poor'; const id = W.nid++; W._order(u, { k: 'grab', id, x, y, sx, sy, w: 0 }); for (const v of L) if (v !== u) W._order(v, { k: 'tunl', id, e: 0, x: sx, y: sy }); return null; }
  return 'no';
}
// ---------- Prüfsumme und Speichern ----------
export const w2bSum = (W, m) => { if (!W.w2b) return; for (const u of W.U) { m((u.uz || 0) + (u.cf || 0) * 3 + (u.hn || 0) * 5 + (u.bu || 0) * 7 + (u.mf || 0) * 11); if (u.hj) m(u.hj[4] + u.hj[2]); } for (const q of W.sc || []) m(q.x + q.y * 3 + q.t); for (const g of W.tn || []) m(g.X + g.Y * 3 + g.id * 5 + g.z * 7 + g.e); for (const q of W.tr || []) m(q.u + q.t * 3 + q.r); };
export const w2bSave = W => (W.w2b ? { w2b: { ...(W.sc?.length ? { sc: W.sc } : {}), ...(W.tn?.length ? { tn: W.tn } : {}), ...(W.tr?.length ? { tr: W.tr } : {}) } } : {});
export const w2bLoad = (W, s) => { if (!s.w2b) return; W.w2b = W.w2 = 1; if (s.w2b.sc) W.sc = s.w2b.sc; if (s.w2b.tn) W.tn = s.w2b.tn; if (s.w2b.tr) W.tr = s.w2b.tr; };
