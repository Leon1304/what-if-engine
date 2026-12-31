// Eigenheiten der Völker 61–67, die in der Simulation mitrechnen: Kaffeehaus und Windbüchse, Wolok, Ziegelmeister, Sterndeuter und Hängende Gärten, Scheinflucht und Karawanserei, Pyramidenfeld, Schnee und Höhe, Navigator und Doppelrumpfkanu. Ohne DOM, bitgleich, kein rnd (nur hash).
// sim.js ruft die Funktionen an festen Stellen auf (W.w3b = eines dieser Völker spielt mit oder eine ihrer Figuren steht auf der Karte, sonst läuft nichts davon). Daten und Texte: voelker_w3b.js, Bild: w3bview.js, Knöpfe: w3bui.js, Computer: w3bai.js
// Befehl { c: 'w3b', k: 'schlepp' u x y (Schiffe über Land; ohne x, y ins nächste andere Gewässer) · 'ausb' u (Doppelkanu bildet Keulenkrieger aus) · 'siedeln' u x y (Zelle: Doppelkanu gründet eine Siedlung) }
// Felder der Figuren: shl = Schiff auf Rollen { L: Zellen, i } · rol = am Wolok bis · stn = beim Sterndeuter bis · fnt = Scheinflucht bis, fnx = nächste ab, fnp = wohin · srg = in der Karawanserei bis (calm = niemand greift an) · fhn = unter den Fahnen bis · nvg = beim Navigator bis · vsl = Schläge bis zum Veteranen · knu = Ausbildung an Bord { T, n } · knw = Krieger an Bord
// Am Gebäude: sal = zahlende Freunde · fern = kein Wasser in der Nähe · kan = vom Kanu gegründet. Am Spieler: zgl = Ziegelmeister lebt · pyr = Pyramidenfeld steht · ahn = eingemeißelte Namen
import { C, UNITS, BUILDINGS, FACTIONS, baseLook } from './data.js'; import { dist, hash, clamp } from './num.js'; import { WINTER } from './season.js'; import { SLOW } from './maps_a.js'; import { partners } from './diplo.js'; import { night } from './w2a.js'; import { KRAFT } from './spezial.js';
const HZ = 10, tags = u => UNITS[u.t].tags, ship = u => tags(u)[0] === 'ship', own = t => { const m = /^(?:f|sp)(\d+)/.exec(t); return m ? +m[1] : -1; }, uniqOf = (W, b) => (b.t === 'uniq' && b.p >= 0 ? FACTIONS[W.P[b.p].f].uniq : null), still = (W, u, n) => W.t - (u.mvd ?? -99) > n, stands = (W, p, k) => W.B.some(b => b.p === p.i && b.t === 'uniq' && b.done && !b.dead && FACTIONS[p.f].uniq[k]);
export const isW3b = f => f > 60 && f < 68;
// LEISE: so lange still, von so nah doch gesehen, nach einem Treffer so lange sichtbar · SCHLEPP: Anteil des Fahrtempos, Schaden unterwegs, kleinstes Gewässer, längster Weg in Zellen, Umkreis und Tempo der Rollen · ZIEGEL: so weit sucht er selbst Arbeit · FINTE: Auslöser, Weg · AHNEN: Schläge bis zum Veteranen · KANU: Plätze, Dauer, Siedlungen, Bauzeit, Holzanteil · FERN: Nahrung des Kanuhauses ohne Wasser · KALT: Tempo der Tibeter im Schnee
export const LEISE = { wait: 20, see: 4.5, hurt: 30 }, SCHLEPP = { v: .36, hurt: 1.5, min: 40, max: 420, r: 14, roll: 1.4 }, ZIEGEL = 18, FINTE = { see: 2.8, way: 9.5, v: 1.12 }, AHNEN = 40, KANU = { hold: 6, time: 1.25, max: 3, build: 80, wood: .5, reach: 9 }, FERN = { r: 20, food: .7 }, KALT = 1.06;
const paid = p => p.zgl ? UNITS.sp63a.art.ziegel[1] : 1, bricks = t => !!BUILDINGS[t] && (!!BUILDINGS[t].wall || !!BUILDINGS[t].gate || t === 'tower');
export const mason = (u, t) => !!UNITS[u.t].art?.ziegel && bricks(t), masonry = (u, b) => (mason(u, b.t) ? UNITS[u.t].art.ziegel[0] : 1), brick = (p, d) => (d.wall || d.gate ? paid(p) : 1);
export const garden = (W, b) => !!uniqOf(W, b)?.garten;      // Hängende Gärten wirken wie ein Brunnen
export const saloon = p => FACTIONS[p.f].uniq.salon?.[2] ?? 1;
// ---------- Anfang jedes Takts ----------
export function w3bStart(W) { if (W.w3b || W.t % 10 !== 1) return; if (!W.P.some(p => isW3b(p.f)) && !W.U.some(u => !u.dead && isW3b(own(u.t)))) return; W.w3b = 1; W.w2 = 1; if (W.t < 11) w3bSecond(W); }
// ---------- Schnee und Kälte ----------
export const hardy = (W, u) => !!W.w3b && (!!FACTIONS[W.P[u.p]?.f]?.mod.hoch || !!UNITS[u.t].art?.schnee) && !ship(u);
const frost = W => baseLook(W.cfg.look ?? 0) === 2 || W.jz?.s === WINTER;
// ---------- Tempo und Schlagfolge (jeden Takt aus _unit). true = erledigt ----------
export function w3bPace(W, u, d) {
  const t = W.t, a = d.art; if (u.nvg > t && ship(u)) u.sp *= UNITS.sp67b.art.navi[1]; if (u.rol > t) u.sp *= SCHLEPP.roll;
  if (hardy(W, u) && u.t !== 'worker') { if (W.M.ex?.slow && !u.on) { const c = W.pf.cell(u.x, u.y); if (!W.deck[c] && W.M.ex.slow[c] === 2) u.sp /= SLOW[2]; } if (frost(W)) u.sp *= KALT; }
  if (!a) return false;
  if (a.leise) { const on = !u.on && still(W, u, LEISE.wait) && t - (u.ht ?? -99) > LEISE.hurt; if (on && (!u.lu || (t + u.id) % 5 === 0)) hush(W, u); else if (!on && u.lu) u.lu = u.lm = 0; }
  if (a.finte) { if (u.fnt > t) return feint(W, u, d); if (!(u.fnx > t) && (t + u.id) % 2 === 0 && !u.on && u.st < 2 && u.o?.k !== 'move' && !(u.nt > t)) return wheel(W, u, a.finte); }
  return false;
}
// Windbüchse: Wer sie nicht aus nächster Nähe sieht, weiß nicht, woher die Kugeln kommen (u.lu, u.lm wie in w1.js)
function hush(W, u) { let k = 0; W.near(u.x, u.y, LEISE.see, v => { if (W.foe(u.p, v.p)) k |= 1 << Math.min(30, W.P[v.p].team); }); u.lm = k; u.lu = 1; u.sx = 1; }
// Scheinflucht: Nahkämpfer zu nah, Pferd herum. Fünf Richtungen, die erste freie zählt; ist keine frei, bleibt er stehen
const TURN = [[1, 0], [.8, .6], [.8, -.6], [.3, .954], [.3, -.954]];
function wheel(W, u, [last, , rest]) {
  let e = null, bd = 1e9; W.near(u.x, u.y, FINTE.see, (v, q) => { if (q < bd && W.foe(u.p, v.p) && UNITS[v.t].atk && !UNITS[v.t].rng && v.t !== 'worker' && !ship(v) && !v.on) { bd = q; e = v; } }); if (!e) return false;
  let x = u.x - e.x, y = u.y - e.y; const l = Math.sqrt(x * x + y * y) || 1, T = W.pt(u), me = W.regOf(u), m = W.N * C - 1; x /= l; y /= l; if (l < .05) x = 1;
  for (const [c, s] of TURN) { const X = u.x + (x * c - y * s) * FINTE.way, Y = u.y + (x * s + y * c) * FINTE.way; if (X < 1 || Y < 1 || X > m || Y > m) continue; const k = W.pf.cell(X, Y); if (!W.pf.pass(k, T) || W.reg[k] !== me || !W.pf.clear(u.x, u.y, X, Y, T)) continue; u.fnt = W.t + last; u.fnx = W.t + last + rest; u.fnp = [X, Y]; u.mv = null; W.ev.push(['finte', u.id, e.id]); return true; }
  return false;
}
function feint(W, u, d) { const s = W.P[u.p].st[u.t]; u.act = 0; if (W.go(u, u.fnp[0], u.fnp[1], .5, null, s.spd * u.sp * FINTE.v)) u.fnt = W.t; if (u.cd <= 0) W._loose(u, s, d); return true; }
// ---------- Schaden ----------
export function w3bMettle(W, u, d) {
  const t = W.t, p = W.P[u.p]; let k = 1; if (!p || u.t === 'worker') return k; if (p.ahn) k *= 1 + p.ahn * FACTIONS[65].uniq.ahnen[0];
  if (u.stn > t && u.mu > t && (!W.rain || night(W))) k *= UNITS.sp63b.art.stern[1] / KRAFT.mu;
  const h = FACTIONS[p.f]?.mod.hoch; if (h && (d.tags[0] === 'inf' || d.tags[0] === 'cav') && W._hill(u.x, u.y)) k *= h; return k;
}
// Der einzelne Schlag, nach allen anderen Regeln
export function w3bStrike(W, u, e, d, at) {
  const a = d.art; if (a?.finte && u.fnt > W.t && e.k === 'u' && (e.tgt === u.id || e.o?.id === u.id)) { at.atk *= a.finte[1]; at.k *= a.finte[1]; }
  if (a?.leise && !u.on && still(W, u, LEISE.wait) && W.t - (u.ht ?? -99) > LEISE.hurt) hush(W, u);
  if (W.P[u.p]?.pyr && !u.vet && u.t !== 'worker' && !ship(u)) { u.vsl = (u.vsl || 0) + 1; if (u.vsl >= AHNEN) { u.vet = 1; u.sx = 1; W.ev.push(['praise', u.id, u.p]); } }
}
// Was vom Treffer durchkommt: niemand greift Händler in der Karawanserei an, ein Schiff auf Rollen ist wehrlos
export const w3bWard = (W, e) => (e.srg > W.t ? 0 : e.shl ? SCHLEPP.hurt : 1), flags = (W, u) => (u.fhn > W.t ? FACTIONS[66].uniq.fahnen[1] : 1);
export function w3bDie(W, u) { const p = W.P[u.p], n = (u.knw || 0) + (u.knu?.n || 0); if (n) p.pop -= n * UNITS.f67.pop; const q = p.pyr && u.vet && FACTIONS[p.f].uniq.ahnen; if (q && (p.ahn || 0) < q[1]) { p.ahn = (p.ahn || 0) + 1; W.ev.push(['ahnen', u.p, u.id, p.ahn]); } }
export const aboard = (W, p) => { let n = 0; if (p.f === 67) for (const u of W.U) if (u.p === p.i && !u.dead) n += (u.knw || 0) + (u.knu?.n || 0); return n * UNITS.f67.pop; };
// Lastkahn: Flusskrieger springen in zwei von drei Takten, andere in einem
export const swift = (W, u) => { const v = W.id.get(u.inn[0]); return !!v && UNITS[v.t].art?.flott > 1 && (W.t + u.id) % 3 === 1; };
// ---------- Wolok ----------
// Zellen je Gewässer; folgt aus der Karte und wird nicht gespeichert
const size = (W, r) => { if (W._gw?.rv !== W.rv) { const m = new Map(); for (const q of W.sreg) if (q) m.set(q, (m.get(q) || 0) + 1); W._gw = { rv: W.rv, m }; } return W._gw.m.get(r) || 0; };
const mid = (W, c) => [(c % W.N + .5) * C, (((c / W.N) | 0) + .5) * C];
// Weg des Schiffs: vom eigenen Gewässer an Land, zum Wolok und von dort ins Ziel. Antwort { S: Wasserzelle am Anfang, L: Zellen über Land bis ins Wasser } oder { why }
export function haulWay(W, u, b, x, y) {
  const N = W.N, P = W.pf, T = W.team(u.p), me = W.sreg[P.cell(u.x, u.y)], g = P.near(Math.floor(b.cx / C), Math.floor(b.cy / C), T); if (!me || g < 0) return { why: 'w3bWay' }; const D = P.flow(g, T, W.t); let to = 0;
  if (x != null) { const c = P.cell(x, y), cx = c % N, cy = (c / N) | 0; let bd = 1e9; for (let j = -5; j <= 5; j++) for (let i = -5; i <= 5; i++) { const X = cx + i, Y = cy + j, q = i * i + j * j; if (X < 0 || Y < 0 || X >= N || Y >= N || q >= bd || !W.sreg[Y * N + X]) continue; bd = q; to = W.sreg[Y * N + X]; } if (!to) return { why: 'w3bDry' }; }
  let S = null, E = null, ss = 1e9, es = 1e9; for (let c = 0; c < N * N; c++) {
    const r = W.sreg[c]; if (!r || W.sea.block[c]) continue; const home = r === me, goal = to ? r === to : !home && size(W, r) >= SCHLEPP.min; if (!home && !goal) continue; const cx = c % N, cy = (c / N) | 0; let l = -1, ld = 1e9;
    for (let j = -3; j <= 3; j++) for (let i = -3; i <= 3; i++) { const X = cx + i, Y = cy + j; if (X < 0 || Y < 0 || X >= N || Y >= N) continue; const k = Y * N + X, q = D[k] + (Math.abs(i) + Math.abs(j)) * 10; if (D[k] < 1e9 && q < ld) { ld = q; l = k; } } if (l < 0) continue; const [X, Y] = mid(W, c), w = ld / 10 * C;
    if (home) { const s = w + dist(u.x, u.y, X, Y) * .6; if (s < ss) { ss = s; S = [c, l]; } } if (goal) { const s = w + (to ? dist(x, y, X, Y) * 1.5 : 0); if (s < es) { es = s; E = [c, l]; } }
  }
  if (!S || !E) return { why: 'w3bWay' }; if (dist(...mid(W, S[0]), ...mid(W, E[0])) < 6) return { why: 'w3bNear' };
  const walk = c => { const L = [c]; while (c !== g && L.length < SCHLEPP.max) { const n = P.down(D, c, T); if (n === c) break; L.push(c = n); } return L; }, A = walk(S[1]), Z = walk(E[1]), at = new Map(Z.map((c, i) => [c, i])), i = A.findIndex(c => at.has(c)); if (i < 0) return { why: 'w3bWay' };      // beide Wege laufen zum Wolok; wo sie sich treffen, geht es gleich weiter
  const L = [...A.slice(0, i + 1), ...Z.slice(0, at.get(A[i])).reverse(), E[0]]; return L.length > SCHLEPP.max ? { why: 'w3bWay' } : { S: S[0], L };
}
// Auftrag 'schl': ans Ufer fahren, dann auf die Rollen. Ist der Weg inzwischen verbaut, neu suchen; geht es gar nicht mehr, bleibt das Schiff im Wasser
export function haulStep(W, u, o, spd) {
  const [x, y] = mid(W, o.S); if (!W.go(u, x, y, .8, null, spd)) return; if (dist(u.x, u.y, x, y) > 3) { W.ev.push(['nohaul', u.p, u.id]); return W._next(u); }
  const T = W.team(u.p), b = W.id.get(o.b); if (!b || b.dead) { W.ev.push(['nohaul', u.p, u.id]); return W._next(u); } let L = o.L; if (L.some((c, i) => i < L.length - 1 && !W.pf.pass(c, T))) { const q = haulWay(W, u, b, o.X, o.Y); if (q.why) { W.ev.push(['nohaul', u.p, u.id]); return W._next(u); } if (dist(u.x, u.y, ...mid(W, q.S)) > 3) { o.S = q.S; o.L = q.L; return; } L = q.L; }
  W._next(u); u.shl = { L, i: 0 }; u.mv = null; u.ve = 0; u.tgt = 0; W.ev.push(['schlepp', u.id, u.p, u.x, u.y]);
}
// Unterwegs über Land: Zelle für Zelle, nichts hält das Schiff auf. Aufträge warten, bis es wieder schwimmt
export function haul(W, u) {
  const h = u.shl; if (u.cd > 0) u.cd -= 1 / HZ; let v = W.P[u.p].st[u.t].spd * SCHLEPP.v / HZ * (u.slow > W.t ? .55 : 1); u.act = 0; u.mv = null; u.mvd = W.t;
  while (v > 0 && h.i < h.L.length) { const [x, y] = mid(W, h.L[h.i]), dx = x - u.x, dy = y - u.y, l = Math.sqrt(dx * dx + dy * dy); if (l > 1e-6) { u.vx = dx / l; u.vy = dy / l; } if (l <= v) { u.x = x; u.y = y; v -= l; h.i++; } else { u.x += dx / l * v; u.y += dy / l * v; v = 0; } } u.hx = u.x; u.hy = u.y; if (h.i < h.L.length) return;
  const c = W.pf.cell(u.x, u.y); if (W.sea.block[c]) { const n = W.sea.near(c % W.N, (c / W.N) | 0, 0, 8); if (n >= 0) { [u.x, u.y] = mid(W, n); u.hx = u.x; u.hy = u.y; } } u.shl = undefined; if (u.o) { u.o.rv = -1; u.o.gx = u.o.gy = null; } W.ev.push(['flott', u.id, u.p, u.x, u.y]);
}
// ---------- Einmal je Sekunde ----------
export function w3bSecond(W) {
  if (!W.w3b) return; const t = W.t, till = t + 13, earn = (p, i, v) => { p.res[i] += v; p.sum.got[i] += v; }, sal = new Set(); for (const p of W.P) { p.zgl = 0; if (p.f === 65) p.pyr = 0; }
  for (const b of W.B) {
    const q = uniqOf(W, b); if (b.kan && !b.done && !b.dead) { const k = 1 / KANU.build, m = W.maxHp(b); b.pr += k; b.hp = Math.min(m, b.hp + k * m * .96); if (b.pr >= 1) W._finish(b); continue; } if (!q || b.dead || !b.done || !isW3b(W.P[b.p].f)) continue; const p = W.P[b.p];
    if (q.salon && !sal.has(p.i)) { sal.add(p.i); const n = W.P.filter(o => o !== p && o.alive && W.ally(p.i, o.i)).length + (W.dip ? partners(W, p.team).length : 0); b.sal = Math.min(q.salon[1], n); if (b.sal) earn(p, 2, b.sal * q.salon[0]); }
    if (q.wolok) W.near(b.cx, b.cy, SCHLEPP.r, u => { const T = tags(u); if (W.ally(b.p, u.p) && T[0] !== 'ship' && (T.includes('siege') || T[0] === 'trader' || T[0] === 'wagon')) u.rol = till; });
    if (q.garten) { let k = 0; for (const f of W.B) if (f.fi > t && !f.dead && W.ally(b.p, f.p) && dist(f.cx, f.cy, b.cx, b.cy) < 13) { f.fi = f.he = 0; W.ev.push(['douse', f.cx, f.cy]); if (++k > 1) break; } }
    if (q.serai) W.near(b.cx, b.cy, q.serai, u => { const T = tags(u)[0]; if ((T === 'trader' || T === 'wagon') && W.ally(b.p, u.p)) { u.srg = till; u.calm = 1; } });
    if (q.ahnen) p.pyr = 1;
    if (q.fahnen) W.near(b.cx, b.cy, q.fahnen[0], u => { if (UNITS[u.t].heal && W.ally(b.p, u.p)) u.fhn = till; });
    if (q.kanu) { b.fern ??= far(W, b) ? 1 : 0; if (b.fern) earn(p, 0, FERN.food); }
  }
  for (const u of W.U) {
    if (u.dead) continue; if (u.srg != null && u.srg <= t) { u.srg = undefined; u.calm = undefined; } if (u.knu || u.knw) canoe(W, u); const a = UNITS[u.t].art; if (!a) continue;
    if (a.navi) { const h = u.in ? W.id.get(u.in) : u; if (h) { if (h.k === 'u' && ship(h)) h.nvg = till; W.near(h.x ?? h.cx, h.y ?? h.cy, a.navi[0], v => { if (ship(v) && W.ally(u.p, v.p)) v.nvg = till; }); } } if (u.in) continue;
    if (a.ziegel) { W.P[u.p].zgl = 1; lay(W, u); } if (a.stern) { u.stn = till; W.near(u.x, u.y, a.stern[0], v => { if (W.ally(u.p, v.p) && !ship(v)) v.stn = till; }); }
  }
}
const far = (W, b) => { const N = W.N, r = Math.round(FERN.r / C), x = Math.floor(b.cx / C), y = Math.floor(b.cy / C); for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const X = x + i, Y = y + j; if (i * i + j * j <= r * r && X >= 0 && Y >= 0 && X < N && Y < N && W.sm[Y * N + X]) return false; } return true; };
// Ziegelmeister ohne Auftrag: geht auf die nächste Baustelle an Mauer, Tor oder Turm, sonst flickt er, was Schaden hat. Nicht, solange ihn jemand trifft
function lay(W, u) { if (u.o || u.on || u.act === 2 || W.t - (u.ht ?? -99) < 50) return; let g = null, bd = ZIEGEL; for (const b of W.B) { if (b.p !== u.p || b.dead || !bricks(b.t) || (b.done && (b.hp > W.maxHp(b) * .9 || W.t - (b.ht ?? -99) < 100))) continue; const d = dist(u.x, u.y, b.cx, b.cy) + (b.done ? 6 : 0); if (d < bd && W.touches(u, [b.x, b.y, b.x + b.w - 1, b.y + b.h - 1])) { bd = d; g = b; } } if (g) W._order(u, { k: 'build', id: g.id }); }
// Doppelrumpfkanu: Wer an Bord ausgebildet ist, springt an Land, sobald das Kanu am Ufer still liegt, einer je Sekunde
function canoe(W, u) {
  if (u.knu && W.t >= u.knu.T) { u.knw = Math.min(KANU.hold, (u.knw || 0) + u.knu.n); u.knu = undefined; W.ev.push(['kanuB', u.id, u.p, u.knw]); } if (!u.knw || u.in || u.shl || !still(W, u, 8)) return;
  const N = W.N, T = W.team(u.p), c = W.pf.cell(u.x, u.y), cx = c % N, cy = (c / N) | 0; let g = null, bd = 5; for (let j = -4; j <= 4; j++) for (let i = -4; i <= 4; i++) { if (!W.pf.free(cx + i, cy + j, T)) continue; const x = (cx + i + .5) * C, y = (cy + j + .5) * C, d = dist(u.x, u.y, x, y) + hash(u.id, W.t, i * 9 + j) * .8; if (d < bd) { bd = d; g = [x, y]; } } if (!g) return;
  u.knw--; if (!u.knw) u.knw = undefined; const v = W._spawn('f67', u.p, ...g); v.ld = W.t; W.P[u.p].sum.made++; W.ev.push(['board', v.id, u.id], ['born', v.id, u.p, 'f67']);
}
// Auftrag 'sied': ans Ufer, dann wird aus dem Kanu die Haupthalle. Sie baut sich selbst auf und fällt leicht, solange sie nicht steht
export function settleStep(W, u, o, spd) {
  const [x, y] = mid(W, o.S); if (!W.go(u, x, y, .8, null, spd)) return; const p = W.P[u.p], c = colony(W, p), why = dist(u.x, u.y, x, y) > 3 ? 'w3bCoast' : siedWhy(W, u.p, o.x, o.y) || (W.can(p, c) ? null : 'poor'); if (why === 'poor' && p.ai > 0 && (o.w = (o.w || 0) + 1) < 900) return;      // Computer: liegt am Ufer und wartet auf Vorräte
  if (why) { W.ev.push(['nosied', u.p, u.id, why]); return W._next(u); }
  W._pay(p, c); const n = u.knw || 0, b = W._put('hall', u.p, o.x, o.y, 0, false, { kan: 1, re: 1 }); W.ev.push(['found', b.id, u.p], ['sied', u.p, b.id, u.id, b.cx, b.cy]); for (let i = 0; i < n; i++) { const v = W._spawn('f67', u.p, b.cx + (i % 3 - 1) * .8, b.cy + b.h * C / 2 + .8 + ((i / 3) | 0) * .8); v.ld = W.t; }
  W._drop(u); u.dead = true; W.id.delete(u.id); if (u.gr) W._leave(u); W._cap(p);
}
export const colony = (W, p) => W.cost(p, 'b', 'hall').map((v, i) => (i === 1 ? Math.round(v * KANU.wood) : v)), colonies = (W, p) => W.B.filter(b => b.kan && b.p === p && !b.dead).length;
export const siedWhy = (W, pi, x, y) => { const p = W.P[pi]; if (p.age < BUILDINGS.hall.age) return 'age'; if (colonies(W, pi) >= KANU.max) return 'max'; return W.check(pi, 'hall', x, y); };
// Ankerplatz für die Siedlung: nächste Wasserzelle des Kanus, höchstens KANU.reach von der Halle
export function landing(W, u, x, y) { const N = W.N, me = W.regOf(u), [w, h] = W.dims('hall', 0), X = (x + w / 2) * C, Y = (y + h / 2) * C, r = Math.ceil((KANU.reach + 2) / C), cx = Math.floor(X / C), cy = Math.floor(Y / C); let b = -1, bd = KANU.reach + w * C / 2; for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const a = cx + i, q = cy + j; if (a < 0 || q < 0 || a >= N || q >= N) continue; const c = q * N + a; if (!me || W.sreg[c] !== me || W.sea.block[c]) continue; const d = dist((a + .5) * C, (q + .5) * C, X, Y); if (d < bd) { bd = d; b = c; } } return b; }
// ---------- Sicht: Schiffe beim Navigator sehen durch Regen und Dunst (aus _fog). dm = Trübung ----------
export function w3bFog(W, T, see, dm) { for (const u of W.U) if (u.nvg > W.t && !u.dead && !u.in && W.kin(T, W.P[u.p].team)) see(Math.floor(u.x / C), Math.floor(u.y / C), Math.round((W.P[u.p].st[u.t].sight + 1) / dm)); }
// ---------- Befehle. Rückgabe: Grund oder null ----------
export const canoes = (W, L) => L.filter(u => u.t === 'war' && W.P[u.p].f === 67);
export function w3bAct(W, pi, a, mine) {
  const p = W.P[pi], m = W.N * C - .1, num = v => (Number.isFinite(+v) ? +v : 0);
  if (a.k === 'schlepp') {
    const H = W.B.filter(b => b.p === pi && b.done && !b.dead && uniqOf(W, b)?.wolok), L = mine.filter(u => ship(u) && !u.shl).slice(0, 24); if (!H.length || !L.length) return 'no'; let n = 0, why = 'w3bWay';
    for (const u of L) { const b = H.slice().sort((x, y) => dist(x.cx, x.cy, u.x, u.y) - dist(y.cx, y.cy, u.x, u.y) || x.id - y.id)[0], X = a.x == null ? null : clamp(num(a.x), 0, m), Y = a.x == null ? null : clamp(num(a.y), 0, m), q = haulWay(W, u, b, X, Y); if (q.why) { why = q.why; continue; } W._order(u, { k: 'schl', b: b.id, S: q.S, L: q.L, X, Y }, a.q); n++; } return n ? null : why;
  }
  if (a.k === 'ausb') {
    const L = canoes(W, mine); if (!L.length || !stands(W, p, 'kanu')) return 'no'; if (p.age < UNITS.f67.age) return 'age'; const c = W.cost(p, 'u', 'f67'), n = W.squad(p, 'f67'), F = L.filter(u => !u.knu && !u.shl && (u.knw || 0) + n <= KANU.hold); if (!F.length) return 'w3bFull'; let k = 0, why = 'poor';
    for (const u of F) { if (!W.can(p, c)) break; if (p.pop + n * UNITS.f67.pop > p.cap) { why = 'pop'; break; } W._pay(p, c); p.pop += n * UNITS.f67.pop; u.knu = { T: W.t + Math.round(UNITS.f67.time * KANU.time * HZ / W._hurry(p)), n }; k++; } return k ? null : why;
  }
  if (a.k === 'siedeln') { const x = num(a.x) | 0, y = num(a.y) | 0, L = canoes(W, mine).filter(u => !u.shl); if (!L.length || !stands(W, p, 'kanu')) return 'no'; const why = siedWhy(W, pi, x, y); if (why) return why; if (!W.can(p, colony(W, p))) return 'poor'; let g = null, bd = 1e9, S = -1; for (const u of L) { const c = landing(W, u, x, y), d = c < 0 ? 1e9 : dist(u.x, u.y, ...mid(W, c)); if (d < bd) { bd = d; g = u; S = c; } } if (!g) return 'w3bCoast'; W._order(g, { k: 'sied', x, y, S }, a.q); return null; }
  return 'no';
}
// ---------- Prüfsumme und Speichern (Felder an Figuren, Gebäuden und Spielern stehen ohnehin im Spielstand) ----------
export const w3bSum = (W, m) => { if (!W.w3b) return; for (const u of W.U) m((u.shl ? u.shl.i + u.shl.L.length * 3 : 0) + (u.fnt || 0) * 3 + (u.fnx || 0) * 5 + (u.srg || 0) * 7 + (u.stn || 0) * 11 + (u.vsl || 0) * 13 + (u.fhn || 0) * 17 + (u.nvg || 0) * 19 + (u.rol || 0) * 23 + (u.knw || 0) * 29 + (u.knu ? u.knu.T + u.knu.n : 0) * 31 + (u.lu || 0) * 37 + (u.lm || 0) * 41); for (const p of W.P) m((p.ahn || 0) + (p.zgl || 0) * 3 + (p.pyr || 0) * 5); for (const b of W.B) if (b.sal || b.fern || b.kan) m((b.sal || 0) + (b.fern || 0) * 3 + (b.kan ? b.pr * 99 : 0)); };
export const w3bSave = W => (W.w3b ? { w3b: 1 } : {}), w3bLoad = (W, s) => { if (s.w3b) W.w3b = W.w2 = 1; };
