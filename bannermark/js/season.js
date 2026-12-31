// Jahreszeiten: Frühling, Sommer, Herbst und Winter wechseln im Lauf einer Partie, in heißen Ländern Trocken- und Regenzeit. Ohne DOM, bitgenau wie sim.js, ohne rnd: alles folgt aus der Uhr.
// Läuft nur mit cfg.year (Regel „Jahreszeiten“ im Menü). Fehlt sie, bleibt jede Partie genau wie früher: alte Spielstände und die Vergleichsprüfungen (duel, ladder, nations) laufen ohne.
// Winter: Binnengewässer (Flüsse, Seen) frieren zu und tragen alles, was läuft, reitet oder fährt; das Meer nie. Vor dem Tauwetter gibt es Risse: Ab dann betritt niemand mehr das Eis, wer darauf steht, geht selbst ans Ufer, möglichst nach Hause. Niemand geht unter.
//   W.jz { s: Jahreszeit (SEASON), t0, t1: Anfang und Ende in Takten, st: Eis 0 offen · 1 trägt · 2 Risse, said: Wechsel angekündigt, X: Zellen, die offen bleiben, r: Restbesatz von Eis }
//   W.fz  1 = Zelle kann zufrieren (fest je Karte)     W.iced  1 = trägt gerade
import { C, UNITS, BUILDINGS, FACTIONS, baseLook, lookKey } from './data.js'; import { dist } from './num.js'; import { hardy } from './w3b.js';
const HZ = 10;
export const SPRING = 0, SUMMER = 1, AUTUMN = 2, WINTER = 3, DRY = 4, WET = 5;
// last = Sekunden, crop = Ertrag von Feldern und Beeren (Faktor). Über ein Jahr gerechnet kommt gleich viel heraus wie ohne Jahreszeiten: (210 · 1 + 240 · 1,1 + 210 · 1,32 + 180 · 0,5) / 840 = 1,00
export const SEASON = [
  { k: 'spring', last: 210, crop: 1 }, { k: 'summer', last: 240, crop: 1.1 }, { k: 'autumn', last: 210, crop: 1.32 }, { k: 'winter', last: 180, crop: .5 },
  { k: 'dry', last: 300, crop: .9 }, { k: 'rainy', last: 180, crop: 1.17 },
];
// warn = Ankündigung vor jedem Wechsel, vor dem Frühling zugleich der Beginn der Risse · set = so lange nach Winteranfang trägt das Eis · calf = Herden wachsen im Frühling schneller · spawn = Laichzug, Fang im Frühling in Flüssen und Seen · hurt = wer beim Aufbrechen noch auf dem Eis steht, verliert diesen Teil seines Lebens · run = Mindesttempo auf dem Weg vom Eis
export const YEAR = { warn: 30, set: 10, calf: 1.5, spawn: 1.45, hurt: .25, run: 2.4, hardy: .62, late: 70 };
const HARDY = 2, FISHER = 14, NB4 = N => [1, -1, N, -N], NB8 = N => [1, -1, N, -N, N + 1, N - 1, -N + 1, -N - 1];
// Klima je Landschaft: Regenwald, Karibik, Wüste und Vulkanland kennen keinen Winter
export const tropic = l => { const k = lookKey(l), b = baseLook(l); return b === 4 || b === 5 || k === 'desert' || k === 'ash'; };
export const cycle = l => (tropic(l) ? [DRY, WET] : [SPRING, SUMMER, AUTUMN, WINTER]);
export const next = (l, s) => { const L = cycle(l); return L[(L.indexOf(s) + 1) % L.length]; };
// Erste Jahreszeit passend zur Landschaft: Herbst- und Winterlandschaften beginnen im Herbst, alles andere im Frühling
export const first = l => (tropic(l) ? DRY : baseLook(l) === 1 || baseLook(l) === 2 ? AUTUMN : SPRING);

// Welche Zellen können zufrieren? Tiefes Wasser, das nicht zum Meer gehört. Nicht: Salzwasser, das den Kartenrand erreicht oder groß ist, Wasserfälle und Kanten zwischen zwei Ebenen, Wasser mit eigenen Regeln (Eissee, Stausee, Lava), der äußerste Rand
export function freshwater(W) {
  const N = W.N, t = W.ter, o = new Uint8Array(N * N), L = W.M.rel?.lvl, R = W.M.rel?.ramp, bed = W.land?.bed, own = W.M.ex?.ice, sea = new Uint8Array(N * N); if (W.land?.k === 'lavaplain') return o;
  if (W.M.salt) { const seen = new Uint8Array(N * N); for (let s = 0; s < N * N; s++) { if (seen[s] || (t[s] !== 1 && t[s] !== 2)) continue; const Q = [s]; seen[s] = 1; let rim = 0; for (let h = 0; h < Q.length; h++) { const c = Q[h], x = c % N, y = (c / N) | 0; if (!x || !y || x === N - 1 || y === N - 1) rim = 1; for (const [i, j] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = x + i, b = y + j, e = b * N + a; if (a >= 0 && b >= 0 && a < N && b < N && !seen[e] && (t[e] === 1 || t[e] === 2)) { seen[e] = 1; Q.push(e); } } } if (rim || Q.length > 160) for (const c of Q) sea[c] = 1; } }
  for (let y = 3; y < N - 3; y++) for (let x = 3; x < N - 3; x++) { const c = y * N + x; if (t[c] !== 1 || sea[c] || own?.[c] || bed?.[c]) continue; if (L && NB8(N).some(d => L[c + d] !== L[c] && !R?.[c + d])) continue; o[c] = 1; }
  for (const f of W.M.ex?.falls || []) for (let y = Math.max(0, Math.floor(f[1] - f[4] - 4)); y <= Math.min(N - 1, f[1] + f[4] + 4); y++) for (let x = Math.max(0, Math.floor(f[0] - f[4] - 4)); x <= Math.min(N - 1, f[0] + f[4] + 4); x++) o[y * N + x] = 0;
  return o;
}
export function seasonInit(W) {
  if (!(W.cfg.year | 0)) return; const s = first(W.cfg.look); W.jz = { s, t0: 0, t1: SEASON[s].last * HZ, st: 0, said: 0, X: [] }; W.iced = new Uint8Array(W.N * W.N); W.fz = tropic(W.cfg.look) ? new Uint8Array(W.N * W.N) : freshwater(W); W.fzL = []; for (let c = 0; c < W.fz.length; c++) if (W.fz[c]) W.fzL.push(c); snowy(W);
}
export function seasonLoad(W, s) { if (!W.jz || !s) return; W.jz = s; if (s.st) block(W, true); }
export function seasonSum(W, m) { const J = W.jz; if (J) { m(J.s * 8 + J.st * 2 + J.said); m(J.t1); m(J.X.length); } }
const snowy = W => { for (const p of W.P) if (FACTIONS[p.f].mod.snow) W._restat(p); };

// ---------- Abfragen ----------
export const crop = (W, p) => { const J = W.jz; return !J ? 1 : J.s === WINTER && p.f === HARDY ? YEAR.hardy : SEASON[J.s].crop; };
// Laichzug: Im Frühling fangen Fischer in Flüssen und Seen mehr. Das gleicht aus, was ihnen das Eis nimmt (180 s halber Fang, 210 s · 0,45); das Meer friert nicht und bleibt, wie es ist
export const run = (W, c) => (W.jz.s === SPRING && W.res[c] === 6 && W.fz[c] ? YEAR.spawn : 1);
export const winter = W => W.jz?.s === WINTER;
// Winter oder in weniger als sec Sekunden: Dann gibt es kein Hochwasser und kein Tauwetter auf dem Eissee
export const frosty = (W, sec) => { const J = W.jz; return !!J && (J.s === WINTER || (J.s === AUTUMN && J.t1 - W.t < sec * HZ)); };
export const left = W => Math.max(0, (W.jz.t1 - W.t) / HZ);
// Restliche Sekunden, in denen das Eis trägt (0 = trägt nicht)
export const solid = W => (W.jz?.st === 1 ? Math.max(0, left(W) - YEAR.warn) : 0);
// Liegt das Schiff im Eis fest? Friert der Hafen gerade ein?
export const bound = (W, u) => !!W.jz?.st && !!W.fz[W.pf.cell(u.x, u.y)];
export const icy = (W, b) => { if (!W.jz?.st) return false; const N = W.N; for (let j = b.y - 1; j <= b.y + b.h; j++) for (let i = b.x - 1; i <= b.x + b.w; i++) if (W.fz[j * N + i]) return true; return false; };

// ---------- Eis ----------
// Offen bleiben: das Wasser um eingefrorene Schiffe und ein Streifen um Land, das ohne Eis niemand erreicht und auf dem niemand wohnt. So sitzt nach dem Tauwetter keiner auf einer leeren Insel oder einer Lichtung hinter dichtem Wald fest
function holes(W) {
  const N = W.N, t = W.ter, L = new Int32Array(N * N), ok = c => W.deck[c] || ((t[c] === 0 || t[c] === 2) && !W.shut?.[c] && !W.thin?.[c] && !(W.res[c] && W.res[c] !== 5)), home = new Set(), X = new Set(); let n = 0;
  for (let s = 0; s < N * N; s++) { if (L[s] || !ok(s)) continue; L[s] = ++n; const Q = [s]; for (let h = 0; h < Q.length; h++) { const c = Q[h], x = c % N; for (const e of [x ? c - 1 : -1, x < N - 1 ? c + 1 : -1, c - N, c + N]) if (e >= 0 && e < N * N && !L[e] && ok(e)) { L[e] = n; Q.push(e); } } }
  for (const u of W.U) if (!u.dead && !u.in && !u.air && real(u.p) && !W.ship(u)) home.add(L[W.pf.cell(u.x, u.y)]); for (const b of W.B) if (!b.dead && real(b.p)) for (let j = b.y; j < b.y + b.h; j++) for (let i = b.x; i < b.x + b.w; i++) home.add(L[j * N + i]); for (const p of W.P) if (p.alive) home.add(L[p.base[1] * N + p.base[0]]);
  for (const c of W.fzL) for (const d of NB8(N)) if (L[c + d] && !home.has(L[c + d])) { X.add(c); break; }
  for (const u of W.U) if (!u.dead && W.ship(u) && W.fz[W.pf.cell(u.x, u.y)]) { const r = UNITS[u.t].hull * .8, x0 = Math.floor((u.x - r) / C), y0 = Math.floor((u.y - r) / C); for (let y = y0; y <= (u.y + r) / C; y++) for (let x = x0; x <= (u.x + r) / C; x++) { const c = y * N + x; if (c >= 0 && c < N * N && W.fz[c] && (dist((x + .5) * C, (y + .5) * C, u.x, u.y) < r || c === W.pf.cell(u.x, u.y))) X.add(c); } }
  return [...X].sort((a, b) => a - b);
}
const real = p => p >= 0;
// Sperren nach dem Stand des Eises setzen. raw = beim Laden: Gebäude und Brücken kommen erst danach und setzen ihre eigenen Sperren
function block(W, raw) {
  const J = W.jz; W.iced.fill(0); if (J.st === 1) { for (const c of W.fzL) W.iced[c] = 1; for (const c of J.X) W.iced[c] = 0; }
  for (const c of W.fzL) { const b = !raw && W.occ[c] ? BUILDINGS[W.id.get(W.occ[c])?.t] : null; if (b && !b.over) continue; W.sea.block[c] = J.st ? 1 : W.sm[c] ? 0 : 1; if (raw || !W.deck[c]) W.pf.block[c] = W.iced[c] ? 0 : 1; }
  W.pf.ver++; W.sea.ver++; W.run = null; if (raw) return; W._regions();
  if (J.st === 2) for (const g of W.G.values()) if (g.cx != null && W.fz[W.pf.cell(g.cx, g.cy)] && !W.deck[W.pf.cell(g.cx, g.cy)]) { const c = W.pf.near(Math.floor(g.cx / C), Math.floor(g.cy / C), W.team(g.p)); if (c >= 0) { g.cx = (c % W.N + .5) * C; g.cy = (((c / W.N) | 0) + .5) * C; g.P = null; } }
}
const onIce = (W, u) => { if (u.dead || u.in || u.on || u.air || W.ship(u) || W.swims(u)) return false; const c = W.pf.cell(u.x, u.y); return !!W.fz[c] && !W.deck[c]; };
export function seasonTick(W) {
  const J = W.jz; if (!J || W.t % HZ) return; const l = W.cfg.look;
  if (W.ice && !W.ice.st && frosty(W, 90)) W.ice.t0 = Math.max(W.ice.t0, (J.s === WINTER ? J.t1 : J.t1 + SEASON[WINTER].last * HZ) + 20 * HZ);      // Eissee: Im Winter bricht nichts auf
  if (!J.said && W.t >= J.t1 - YEAR.warn * HZ) { J.said = 1; W.ev.push(['season', 0, next(l, J.s), Math.round((J.t1 - W.t) / HZ)]); if (J.st === 1) { J.st = 2; block(W); W.ev.push(['season', 3, J.s, Math.round((J.t1 - W.t) / HZ)]); } }
  if (W.t >= J.t1) {
    if (J.st) { J.st = 0; J.X = []; block(W); W.ev.push(['season', 4, J.s, 0]); for (const u of W.U) if (onIce(W, u)) { u.hp = Math.max(Math.min(1, u.hp), u.hp - W.P[u.p].st[u.t].hp * YEAR.hurt); W.ev.push(['splash', u.x, u.y]); } }
    J.s = next(l, J.s); J.t0 = J.t1; J.t1 = J.t0 + SEASON[J.s].last * HZ; J.said = 0; snowy(W); W.ev.push(['season', 1, J.s, SEASON[J.s].last]);
  }
  if (J.s === WINTER && !J.st && !J.said && W.t >= J.t0 + YEAR.set * HZ && W.fzL.length) { J.X = holes(W); J.st = 1; block(W); W.ev.push(['season', 2, J.s, Math.round(solid(W))]); }
  if (!J.st && W.t - J.t0 < 60 * HZ) for (const u of W.U) if (onIce(W, u) && !hardy(W, u)) u.slow = Math.max(u.slow || 0, W.t + HZ + 2);
}
// Entfernung jeder Eiszelle zum Ufer, bei r > 0 nur zum Ufer der Landfläche r. Folgt allein aus den Sperren, also nach dem Laden gleich
function shore(W, r) {
  const k = `${W.pf.ver},${W.pf.cut},${W.rv}`; if (W.run?.k !== k) W.run = { k, D: new Map() }; let D = W.run.D.get(r); if (D) return D; const N = W.N, X = new Uint8Array(N * N); for (const c of W.jz.X) X[c] = 1; D = new Int32Array(N * N).fill(-1); const Q = [];
  for (const c of W.fzL) if (!X[c] && !W.deck[c] && !W.occ[c]) for (const d of NB4(N)) { const e = c + d; if ((!W.fz[e] || W.deck[e]) && !W.pf.block[e] && W.reg[e] && (!r || W.reg[e] === r)) { D[c] = 1; Q.push(c); break; } }
  for (let h = 0; h < Q.length; h++) for (const d of NB4(N)) { const e = Q[h] + d; if (W.fz[e] && !W.deck[e] && !W.occ[e] && D[e] < 0 && !X[e]) { D[e] = D[Q[h]] + 1; Q.push(e); } } W.run.D.set(r, D); return D;
}
// Vom Eis herunter: nach Hause, wenn die Zeit reicht, sonst ans nächste Ufer. true = unterwegs
export function flee(W, u, spd, c) {
  const J = W.jz, N = W.N, v0 = Math.max(spd, J.st === 2 ? Math.max(YEAR.run, spd) : spd), b = W.P[u.p].base, r = b ? W.reg[b[1] * N + b[0]] : 0, T = J.st === 2 ? left(W) : 0; let g = 0, D = r ? shore(W, r) : null; if (!D || D[c] < 0 || D[c] * C * 1.2 > v0 * T) D = shore(W, 0); else g = r; if (D[c] < 0) return false;
  let n = -1, bd = D[c]; for (const d of NB4(N)) { const e = c + d; if (D[e] >= 0 && D[e] < bd) { bd = D[e]; n = e; } } if (n < 0) for (const d of NB4(N)) { const e = c + d; if ((!W.fz[e] || W.deck[e]) && !W.pf.block[e] && W.reg[e] && (!g || W.reg[e] === g)) { n = e; break; } } if (n < 0) return false;
  const x = (n % N + .5) * C - u.x, y = (((n / N) | 0) + .5) * C - u.y, L = Math.sqrt(x * x + y * y) || 1, v = Math.min(L, v0 / HZ); u.x += x / L * v; u.y += y / L * v; u.vx = x / L; u.vy = y / L; u.hx = u.x; u.hy = u.y; u.mvd = W.t; u.mv = null; u.act = 0; return true;
}
// Schiff im Eis: liegt fest, vergisst keinen Auftrag, schießt, was in Reichweite kommt, lässt Truppen aufs Eis. Fischer am Schwarm hacken ein Loch und fangen halb so viel (Nordmänner gleich viel). true = erledigt
export function moored(W, u, p, s, d) {
  if (!W.ship(u) || !bound(W, u)) return false; const o = u.o; u.ve = 0; u.mv = null; if (u.t === 'boat') { if (o?.k === 'gather' && o.ph !== 2 && o.bx != null && o.bc === o.c && W.res[o.c] === 6 && dist(u.x, u.y, o.bx, o.by) <= .35) { if (p.f === FISHER || (W.t + u.id) & 1) W._gather(u, o, p, 0); } else u.act = 0; return true; }
  if (o?.k === 'unload' && W.jz.st === 1) { if (o.ph !== 1) { o.ph = 1; o.out = []; o.l = null; o.g = -1; o.sx = u.x; o.sy = u.y; o.rv = W.rv; } W._unload(u, o, 0); return true; }
  if (d.atk) { const e = o?.k === 'atk' ? W.id.get(o.id) : W._target(u, s, d, s.rng); if (o?.k === 'atk' && (!e || e.dead)) { W._next(u); return true; } if (e && !e.in && W._fight(u, e, s, false)) return true; } if (u.act !== 1) u.act = 0; return true;
}

// ---------- Computergegner ----------
// Vorräte: Im Herbst wird mehr Nahrung gesammelt und zurückgelegt, im Winter gehen bei vollem Speicher mehr Leute in den Wald. w = Wunschverteilung (wird geändert), Antwort = Bedarf
export function larder(W, p, w, need) {
  const J = W.jz; if (!J || !p.ai || J.s >= DRY) return need; const k = [0, 0, 250, 400, 550, 700][Math.min(5, p.age + 1)] * W.host.gain; if (J.s === AUTUMN) { w[0] *= 1.12; return [need[0] + k, need[1], need[2], need[3]]; }
  if (J.s === WINTER && p.res[0] > 400 + need[0]) w[1] *= 1.12; return need;
}
// Führt der Weg zum Ziel t übers Eis und bleibt zu wenig Zeit hinüberzukommen?
export function lateIce(X, t) { const { W, p } = X; if (W.jz?.st !== 1) return false; const N = W.N, g = W.pf.cell(t.x, t.y), L = W.pf.find(W.pf.cell(X.front[0], X.front[1]), [g % N, (g / N) | 0, g % N, (g / N) | 0], p.team, 3, 14000); let far = 0; L.forEach((c, i) => { if (W.iced[c] && !W.deck[c]) far = i + 1; }); return !!far && far * C / 1.7 + 12 > solid(W); }
// Einmal je Denkschritt: Auf neues Eis und auf Risse antworten
export function frostAi(X) {
  const { W, p, A, me } = X, J = W.jz; if (!J) return; if (A.ist !== J.st) {
    A.ist = J.st; A.wyT = 0; A.ford = null; if (J.st === 1) { A.ford = crossing(X); const L = X.cogs.filter(c => c.inn.length && bound(W, c)); if (L.length) { const t = A.tgt || { x: X.front[0], y: X.front[1] }; for (const c of L) W.act(me, { c: 'unload', u: [c.id], x: t.x, y: t.y }); if (A.st === 'ship') { A.st = 'home'; A.back = W.t; } } }
    if (J.st === 2 && A.st === 'attack' && A.tgt && !X.on(A.tgt.x, A.tgt.y)) { A.st = 'home'; A.back = W.t; const L = X.army.filter(u => !u.in && X.on(u.x, u.y)); if (L.length) W.act(me, { c: 'move', u: L.map(u => u.id), x: X.front[0], y: X.front[1] }); }
  }
  if (J.st === 1 && A.ford && solid(W) > 15) X.front = A.ford;      // das Heer wartet dort, wo der Feind übers Eis käme
}
// Wo käme der nächste Gegner übers Eis zu uns? Stelle am eigenen Ufer, ein paar Schritte zurück; null = nicht übers Eis oder zu weit weg
function crossing(X) {
  const { W, p, T } = X, N = W.N, h = W.pf.cell(X.front[0], X.front[1]); let b = null, bd = 1e9; for (const q of W.P) if (q.alive && W.war(T, q.team)) { const d = dist(q.base[0] * C, q.base[1] * C, X.home.cx, X.home.cy); if (d < bd) { bd = d; b = q.base; } } if (!b) return null;
  const L = W.pf.find(h, [b[0] - 3, b[1] - 3, b[0] + 3, b[1] + 3], p.team, 2, 14000), i = L.findIndex(c => W.iced[c] && !W.deck[c]); if (i < 0) return null; const c = L[Math.max(0, i - 4)] ?? h, x = (c % N + .5) * C, y = (((c / N) | 0) + .5) * C; return dist(x, y, X.home.cx, X.home.cy) < 36 ? [x, y] : null;
}
// Für Prüfungen und Bilder: sofort ans Ende der laufenden Jahreszeit springen (rest = Sekunden bis zum Wechsel)
export function leap(W, rest = 1) { const J = W.jz; if (!J) return; J.t1 = W.t - W.t % HZ + Math.max(1, Math.round(rest)) * HZ; J.said = rest > YEAR.warn ? 0 : J.said; }
