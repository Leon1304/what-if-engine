// Eroberbare Orte in der Kartenmitte: Mine, Steinbruch, Söldnerlager, Heilquelle, Wachturm. Jeder bringt einen anderen Vorteil, solange die eigene Fahne weht.
// Ein Ort ist ein unzerstörbares Gebäude mit p = −1 und own / cap / pr wie ein Markstein; W.places sammelt sie. Sie zählen weder für den Marksteine-Sieg noch als Gebäude ihres Besitzers.
// Gesetzt werden sie im World-Konstruktor nach allem anderen, ganz aus Kartennummer und Startplätzen (hash, nicht rnd: die übrige Zufallsfolge der Partie bleibt gleich). cfg.places 0 = ohne
import { C, UNITS, BUILDINGS, FACTIONS, MERCS, CAMPS, SQUAD } from './data.js'; import { dist, clamp, hash, rnd } from './num.js'; import { heroNear, HERO } from './hero.js'; import { held } from './diplo.js'; import { instead } from './nation.js'; import { pick, wanted } from './mercs.js'; import { windTemple } from './himmel.js';
import { rHeart, rLocked } from './riese.js';      // pherz: das Herz des schlafenden Riesen, Regeln dort
import { isStadt, STADTORT, VIER, PALAST, stadtInit, stadtSecond, wirkung, eile, wert, wache } from './stadt.js';      // Viertel der letzten Stadt
const HZ = 10, WILD = 'w', PAD = 5;
const OWN = ['adit', 'ptomb', 'plight', 'pking'];      // Orte der Karten aus maps_d.js, gesetzt von sonder.js
export const PLACES = ['pmine', 'pquarry', 'pmerc', 'pspring', 'pwatch'], isPlace = t => PLACES.includes(t) || t === 'pburg' || OWN.includes(t) || t === 'pherz' || isStadt(t) || t === 'pwind';      // pburg steht nur im Hof der Zitadelle, deshalb nicht in der Liste zum Verteilen
// pay: Rohstoffe je Sekunde [Art, Menge] · heal: Leben je Sekunde im Umkreis · back: so viel schneller kehrt der Held zurück · sight, arrows, rng, atk, cd: Wachturm · offer: Angebot wechselt nach Sekunden
export const PLACE = { r: 6.5, pmine: { pay: [2, .9] }, pquarry: { pay: [3, 1.1] }, pmerc: { offer: 90, price: .9 }, pspring: { heal: 3, rad: 14, back: .5 }, pwatch: { sight: 16, arrows: 2, rng: 12, atk: 9, cd: 2 },
  pburg: { pay: [2, .8], heal: 2, rad: 13, back: 0, sight: 15 },
  adit: { sight: 6, calm: 1 }, ptomb: { pay: [2, .3] }, plight: { sight: 25 }, pking: { pay: [2, 1], heal: 2, rad: 13, back: 0, sight: 15 }, pherz: { sight: 10 }, pwind: { pay: [2, .5], sight: 15 }, ...STADTORT };      // calm: der Computer besetzt es nicht von sich aus
export const placeR = b => (b.t === PALAST ? VIER.r : PLACE.r);
const COUNT = N => (N < 110 ? 2 : N < 150 ? 3 : N < 200 ? 4 : 5);

// ---------- Plätze suchen ----------
// Abstand eines Punktes zur Strecke a–b
export const segDist = (x, y, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], L = dx * dx + dy * dy, t = L ? clamp(((x - a[0]) * dx + (y - a[1]) * dy) / L, 0, 1) : 0; return dist(x, y, a[0] + dx * t, a[1] + dy * t); };
// Fußweg von einem Startplatz zu jeder Zelle; −1 = nicht zu erreichen (Bäume, Fels und Wasser sperren)
function steps(W, [bx, by]) { const N = W.N, D = new Int32Array(N * N).fill(-1), q = []; for (let j = -4; j <= 4; j++) for (let i = -4; i <= 4; i++) { const c = (by + j) * N + bx + i; if (bx + i > 0 && by + j > 0 && bx + i < N && by + j < N && !W.pf.block[c]) { D[c] = 0; q.push(c); } } for (let h = 0; h < q.length; h++) { const c = q[h], x = c % N; for (const e of [x ? c - 1 : -1, x < N - 1 ? c + 1 : -1, c - N, c + N]) if (e >= 0 && e < N * N && D[e] < 0 && !W.pf.block[e]) { D[e] = D[c] + 1; q.push(e); } } return D; }
const M_bed = (W, c) => !!W.M.land?.bed?.[c];      // Lavabetten der Vulkanebene bleiben frei
// Mögliche Ecken [x, y] für s × s Zellen: freier, ebener Boden mit zwei Zellen Luft ringsum, weit genug weg von allem, was schon da ist. e = 0 volle Abstände, 1 und 2 engere für kleine Karten
function spots(W, s, e) {
  const { N, M } = W, o = [], mid = M.marks.map(([x, y]) => [x + 1, y + 1]), keep = [...mid.map(q => [...q, 9 - e]), ...M.posts.map(([x, y]) => [x + 1.5, y + 1.5, 8 - e]), ...M.bridges.map(([x, y, w, h]) => [x + w / 2, y + h / 2, 5 + Math.max(w, h) / 2]), ...M.camps.map(([x, y]) => [x, y, 9 - e]), ...M.chests.map(([x, y]) => [x, y, 4]), ...M.bases.map(([x, y]) => [x, y, Math.max(19, N * .17) - e * 2]), ...(M.land?.riese ? [[...M.land.riese.heart, Math.max(11, N * .095)]] : [])];
  const at = N + 1, ok = (x, y) => { for (const [a, b, r] of keep) if (dist(x + s / 2, y + s / 2, a, b) < r + s / 2) return false; for (let i = 0; i < mid.length; i++) for (let j = 0; j < i; j++) if (segDist(x + s / 2, y + s / 2, mid[i], mid[j]) < 3.5 - e * .5 + s / 2) return false; let lo = 1e9, hi = -1e9; for (let j = -3; j < s + 3; j++) for (let i = -3; i < s + 3; i++) { const c = (y + j) * N + x + i, near = i >= -2 && j >= -2 && i < s + 2 && j < s + 2; if (W.res[c] > 1 || W.ter[c] === 1) return false; if (near && (W.ter[c] || W.res[c] || W.occ[c] || W.deck[c] || W.way[c] || W.pf.block[c] || M.land?.bed?.[c] || M.land?.fast?.[c] || M.land?.tabu?.[c] || M.rel?.ramp[c] || M.rel?.edge[c] || M.rel?.gorge[c])) return false; if (i >= -1 && j >= -1 && i <= s && j <= s) { const h = M.hgt[(y + j) * at + x + i]; lo = Math.min(lo, h); hi = Math.max(hi, h); } } return hi - lo < .7; };
  for (let y = PAD + 3; y < N - PAD - 3 - s; y++) for (let x = PAD + 3; x < N - PAD - 3 - s; x++) if (ok(x, y)) o.push([x, y]); return o;
}
// Auswahl: Wege aller Völker messen, dann der Reihe nach den Ort nehmen, der zwischen zwei Gegnern liegt und den Vorteil aller am besten ausgleicht. Auf getrennten Inseln erreicht ihn nur einer: dann gibt es keinen
export function choose(W) {
  const N = W.N, s = 3, seed = W.cfg.seed | 0, T = [...new Set(W.P.map(p => p.team))]; if (T.length < 2) return []; const D = W.P.map(p => steps(W, p.base)), want = COUNT(N), sum = W.P.map(() => 0), o = [];
  for (let e = 0; e < 3 && o.length < want; e++) {
    const Q = [], gap = Math.max(12, N * .17) - e; for (const [x, y] of spots(W, s, e)) { const c = (y + s + 1) * N + x + 1, d = D.map(q => q[c]); let a = 1e9, b = 1e9, ta = -1; W.P.forEach((p, i) => { if (d[i] < 0) return; if (d[i] < a) { if (p.team !== ta) b = a; a = d[i]; ta = p.team; } else if (p.team !== ta && d[i] < b) b = d[i]; }); if (b > 1e8 || d.some((v, i) => v < 0 && W.reg[W.pf.cell((W.P[i].base[0] + .5) * C, (W.P[i].base[1] + .5) * C)] === W.reg[c]) || a < N * .15 - e * 2) continue; Q.push({ x, y, d, off: (b - a) / (b + a), h: hash(x, y, seed + 311) }); }
    while (o.length < want) { let b = null, bs = 1e9; for (const q of Q) { if (q.off > .22 + e * .05 || o.some(p => dist(p.x, p.y, q.x, q.y) < gap)) continue; let lo = 1e9, hi = 0; q.d.forEach((v, i) => { const k = sum[i] + (v < 0 ? 0 : 100 / (v + 12)); lo = Math.min(lo, k); hi = Math.max(hi, k); }); const v = q.off * 3 + (hi - lo) / hi * 2.4 + q.h * .35; if (v < bs) { bs = v; b = q; } } if (!b) break; o.push(b); b.d.forEach((v, i) => { sum[i] += v < 0 ? 0 : 100 / (v + 12); }); }
  }
  return o.map(q => [q.x, q.y]);
}
// Reihenfolge der Arten: gemischt aus der Kartennummer, aber immer zuerst ein Ort mit Rohstoffen
function kinds(seed) { const L = PLACES.map((k, i) => [k, hash(i, 5, seed + 77)]).sort((a, b) => a[1] - b[1]).map(q => q[0]), i = L.findIndex(k => PLACE[k].pay); L.unshift(L.splice(i, 1)[0]); return L; }
export function placesInit(W) {
  W.places ||= []; if (W.cfg.places === 0) return; const S = W.land?.city ? [] : W.land?.sky ? [] : choose(W), K = kinds(W.cfg.seed | 0), guard = (W.cfg.loot ?? 1) > 0, odd = hash(3, 9, W.cfg.seed | 0) < .5 ? 1 : 0;
  // Eigener Nummernkreis für Orte und ihre Wächter: Alle übrigen Nummern (und was daraus gewürfelt wird) bleiben wie ohne Orte
  const nid = W.nid, rs = W.rs; W.nid = 1e6; if (W.land?.k === 'citadel') keep(W, guard); if (W.land?.k === 'giant') rHeart(W); if (W.land?.city) stadtInit(W, guard); if (W.land?.sky) windTemple(W, guard);
  S.forEach(([x, y], i) => { const b = W._put(K[i], -1, x, y, 0, true); Object.assign(b, { own: -1, cap: -1, pr: 0, cd: 0 }); if (K[i] === 'pmerc') { b.off = []; b.offT = 0; } W.places.push(b); });
  // Jeder zweite Ort ist bewacht: ein kleines Räuberlager direkt daneben, auf der Seite, die für alle gleich weit ist
  if (guard) W.places.forEach((b, i) => { if (i % 2 !== odd || !PLACES.includes(b.t) || b.t === 'pherz' || W.land?.city || b.t === 'pwind') return; const N = W.N, q = [[0, 4], [4, 0], [0, -4], [-4, 0], [3, 3], [-3, 3], [3, -3], [-3, -3]], k = Math.floor(hash(b.x, b.y, 12) * q.length); for (let j = 0; j < q.length; j++) { const [u, v] = q[(j + k) % q.length], X = b.x + 1 + u, Y = b.y + 1 + v; let free = true; for (let m = -1; m <= 1 && free; m++) for (let n = -1; n <= 1; n++) { const c = (Y + m) * N + X + n; if (W.pf.block[c] || W.occ[c] || W.way[c] || W.ter[c] || W.res[c] || M_bed(W, c)) { free = false; break; } } if (free) { W._camp([X, Y, 0]); W.chests.at(-1).pl = b.id; return; } } });
  W.nid = nid; W.rs = rs;
}
// Verlassene Zitadelle: der Bergfried genau in der Mitte des Hofs, bewacht
function keep(W, guard) { const m = (W.N >> 1) - 1, b = W._put('pburg', -1, m, m, 0, true); Object.assign(b, { own: -1, cap: -1, pr: 0, cd: 0 }); W.places.push(b); if (!guard) return; const [x, y] = W.M.marks[0], N = W.N, dx = W.N / 2 - x - 1, dy = W.N / 2 - y - 1, l = dist(dx, dy, 0, 0) || 1, X = Math.floor(N / 2 + dx / l * 4.6), Y = Math.floor(N / 2 + dy / l * 4.6); W._camp([X, Y, 1]); W.chests.at(-1).pl = b.id; }
// Abgerissen wird ein Ort nie; nur Prüfungen räumen sie weg
const live = W => (W.places || []).filter(b => !b.dead);
export const placesLoad = W => { W.places = W.B.filter(b => isPlace(b.t)); wirkung(W); };

// ---------- Wirkung ----------
// Jeder Takt: der Wachturm schießt für seinen Besitzer
export function placesTick(W) {
  const d = PLACE.pwatch; for (const b of live(W)) { if (b.t !== 'pwatch' || b.own < 0) continue; if (b.cd > 0) { b.cd -= 1 / HZ; continue; } if ((W.t + b.id) % 3) continue; const p = W.P[b.own], v = W.vis[b.own], L = []; W.near(b.cx, b.cy, d.rng, (u, q) => { if (W.foe(b.own, u.p) && v[W.pf.cell(u.x, u.y)] === 2) L.push([q, u]); }); if (!L.length) continue; L.sort((a, c) => a[0] - c[0] || a[1].id - c[1].id); b.cd = d.cd;
    for (let i = 0; i < d.arrows; i++) { const u = L[i % L.length][1], q = dist(b.cx, b.cy, u.x, u.y); W.shots.push({ id: W.nid++, a: 'tower', p: b.own, x: b.cx + (i - .5) * .8, y: b.cy, X: u.x, Y: u.y, e: u.id, t: W.t, T: W.t + Math.max(2, Math.round(q / 17 * HZ) + i), atk: d.atk + (p.eff.shot || 0), h: W.M.rel ? W.hgt(b.cx, b.cy) : null, hi: 3.4 }); } W.ev.push(['tow', b.id]); }
}
// Drei Söldnertrupps nach dem Zeitalter des Besitzers, etwas billiger als im Wirtshaus
function offer(W, b) { const p = W.P[b.own], L = MERCS.filter(m => p.age >= m[1] && m[1] > p.age - 4 && UNITS[m[0]].tags[0] !== 'ship' && instead(m[0], p.f) === m[0]), o = []; while (o.length < 3 && L.length) { const F = pick(L, o), [k, , g] = L.splice(L.indexOf(F[Math.floor(rnd(W) * F.length)]), 1)[0]; o.push([k, Math.round(g * PLACE.pmerc.price * (.9 + rnd(W) * .2) * (FACTIONS[p.f].mod.hire || 1) * SQUAD[W.squad(p, k)] / 5) * 5]); } b.off = o; b.offT = W.t + PLACE.pmerc.offer * HZ; }
// Jede Sekunde: Einnahme wie beim Markstein (Truppen am Ort, kein Feind und kein Räuber dabei), dann der Vorteil
export function placesSecond(W) {
  for (const b of live(W)) {
    if (b.t === 'pherz' && rLocked(W)) continue;
    const n = {}; let wild = 0; W.near(b.cx, b.cy, placeR(b), u => { if (u.in || W.ship(u)) return; if (UNITS[u.t].atk && u.t !== 'worker' || UNITS[u.t].heal) { if (u.p === WILD) { wild++; return; } const T = W.P[u.p].team; (n[T] ||= { v: 0, p: u.p }).v += u.t === 'banner' ? 2 : 1; if (u.t === 'banner') n[T].b = 1; } }); const T = W.pax ? held(W, n, b.own) : Object.keys(n); b.st = T.length > 1 || (T.length && wild) ? 1 : 0;
    if (T.length === 1 && !wild) { const t = +T[0], q = n[t]; if (b.own < 0 || W.P[b.own].team !== t) { if (b.cap !== t) { b.cap = t; b.pr = 0; } b.pr += ((q.b ? 16 : 8) + Math.min(4, q.v)) * eile(W, b, t); if (b.pr >= 100) { const was = b.own, p = W.P[q.p]; b.own = q.p; b.pr = 0; b.cap = -1; b.cd = 0; if (b.t === 'pmerc') { b.off = []; b.offT = 0; } W.ev.push(['place', q.p, b.id, was]); if (!((b.xp || 0) & 1 << t)) { b.xp = (b.xp || 0) | 1 << t; W._xp(p, 25); } heroNear(W, p, b.cx, b.cy, HERO.place); } } else b.pr = 0; } else if (!T.length && b.pr > 0) b.pr = Math.max(0, b.pr - 6);
    if (b.own < 0) continue; const p = W.P[b.own], d = PLACE[b.t]; if (!p.alive) continue; if (d.pay) { p.res[d.pay[0]] += d.pay[1]; p.sum.got[d.pay[0]] += d.pay[1]; } if (d.heal) { W.near(b.cx, b.cy, d.rad, u => { if (W.ally(b.own, u.p)) W._mend(u, d.heal); }); for (const q of W.P) if (q.back && q.team === p.team) q.back -= Math.round(d.back * HZ); } if (b.t === 'pmerc' && W.t >= b.offT) offer(W, b);
  }
  stadtSecond(W);
}
// Befehl {c:'placeHire', b, i}: Söldner im eroberten Lager anwerben. Antwort null = erledigt, sonst der Grund
export function placeHire(W, pi, id, i) { const p = W.P[pi], b = W.id.get(id), q = b && b.k === 'b' && b.t === 'pmerc' && b.own === pi ? b.off?.[i] : null; if (!q) return 'no'; if (p.res[2] < q[1]) return 'poor'; const n = W.squad(p, q[0]); if (p.pop + UNITS[q[0]].pop * n > p.cap) return 'pop'; p.res[2] -= q[1]; q[1] = Math.round(q[1] * 1.2); for (let k = 0; k < n; k++) W._born(b, q[0], p, k, n); return null; }
// Wer ausscheidet, gibt seine Orte an einen Verbündeten ab, sonst sind sie wieder frei
export function placesFree(W, p) { for (const b of live(W)) if (b.own === p.i) { const q = W.P.find(q => q.alive && q.team === p.team); b.own = q ? q.i : -1; if (b.t === 'pmerc') { b.off = []; b.offT = 0; } } wirkung(W); }
export const placeSight = b => (b.t === 'pwatch' ? PLACE.pwatch.sight : PLACE[b.t]?.sight && !PLACES.includes(b.t) ? PLACE[b.t].sight : b.t === 'pherz' ? PLACE.pherz.sight : PLACE[b.t]?.sight || 7);
export function placesSum(W, m) { for (const b of live(W)) { m(b.own * 101 + b.cap * 7 + b.pr); m(b.offT || 0); } }

// ---------- Computergegner ----------
// Ein kleiner Trupp geht auf den lohnendsten Ort, den der Gegner nicht deutlich stärker hält. Nur gesehene Orte und Feinde, nie statt Verteidigung oder Angriff: höchstens ein Viertel des Heeres. A.pl = { id, u: [Figuren], t }
export function placesAi(X, H) {
  const { W, p, A, me, T } = X, v = W.vis[me]; if (!live(W).length || p.ai < 1) return; const S = W.vt ? 1 : 0, vor = b => b.cy + (b.h > 3 ? 4.2 : 3.2), { foesNear, strength } = H, team = b => (b.own < 0 ? -1 : W.war(T, W.P[b.own].team) ? W.P[b.own].team : T), D = A.pl;
  if (D) { const b = W.id.get(D.id), L = D.u.map(i => W.id.get(i)).filter(u => u && !u.in); D.u = L.map(u => u.id); const quit = (w, home) => { A.pl = null; A.plT = W.t + w; if (home && L.length) W.act(me, { c: 'move', u: L.map(u => u.id), x: X.front[0], y: X.front[1] }); }; if (!b || !L.length) return quit(1200); if (X.threat && X.threat.w > 3) return quit(600, 1); const u = L[0], F = foesNear(X, u.x, u.y, 12); if (F.length && strength(W, F) > strength(W, L) * 1.25) return quit(1500, 1);
    if (team(b) === T && W.t - D.t > 100 && !foesNear(X, b.cx, b.cy, 11).length) return quit(S ? 60 : 450, !S || !!X.threat); if (W.t - D.t > 1500) return quit(1500, 1); const I = L.filter(u => !u.o && dist(u.x, u.y, b.cx, b.cy) > 5); if (I.length) W.act(me, { c: 'amove', u: I.map(u => u.id), x: b.cx, y: vor(b) }); return; }
  if (X.threat || p.age < 1 && W.t < 3000 || W.t < (W.cfg.grace || 0) * 600 || W.t < (A.plT || 0)) return; A.plT = W.t + 200; const busy = new Set([...A.sq, ...A.raid, ...(A.den?.u || [])]), army = X.army.filter(u => !busy.has(u.id) && !u.in && W.regOf(u) === X.reg && !UNITS[u.t].tags.includes('siege')); if (A.st !== 'home' || army.length < (S ? 7 : 9)) return;
  let b = null, bs = 1e9; for (const q of live(W)) { if (PLACE[q.t].calm || q.t === 'pherz' || !S && !v[W.pf.cell(q.cx, q.cy + 2.8)] || !X.on(q.cx, S ? vor(q) : q.cy + 3)) continue; const g = W.chests.find(c => c.pl === q.id); if (S ? wache(W, q).length && army.length < 16 : g?.g?.length && !g.got) continue; const F = foesNear(X, q.cx, q.cy, 12), mine = team(q) === T; if (mine && !F.length) continue; const s = dist(q.cx, q.cy, X.home.cx, X.home.cy) + strength(W, F) * 6 + (q.own >= 0 ? 14 : 0) + (q.t === 'pwatch' && q.own >= 0 ? 30 : 0) - (PLACE[q.t].pay ? 12 : 0) - (mine ? 25 : 0) - (S ? wert(W, me, q) : 0); if (s < bs) { bs = s; b = q; } } if (!b) return;
  const n = S ? clamp(Math.floor(army.length * .34), 3, 6 + p.ai * 2) : clamp(Math.floor(army.length * .25), 3, 4 + p.ai * 2), L = army.sort((a, c) => dist(a.x, a.y, b.cx, b.cy) - dist(c.x, c.y, b.cx, b.cy) || a.id - c.id).slice(0, n); if (strength(W, L) < strength(W, S ? [...new Set([...foesNear(X, b.cx, b.cy, 12), ...wache(W, b)])] : foesNear(X, b.cx, b.cy, 12)) * 1.2 + (b.t === 'pwatch' && b.own >= 0 ? 3 : 0)) return; A.pl = { id: b.id, u: L.map(u => u.id), t: W.t }; W.act(me, { c: 'amove', u: A.pl.u, x: b.cx, y: vor(b) });
}
// Im eigenen Söldnerlager wirbt der Computer an, was er sich gut leisten kann
export function placesBuy(X) { const { W, p, me } = X; if (p.ai < 1 || W.t % 100 >= 40) return; for (const b of live(W)) { if (b.t !== 'pmerc' || b.own !== me || !b.off?.length) continue; const keep = (X.A.need?.[2] || 0) * .6 + 80; let k = -1; b.off.forEach((q, i) => { if (p.res[2] - q[1] > keep && wanted(X, q[0]) && (k < 0 || q[1] > b.off[k][1])) k = i; }); if (k >= 0 && W.act(me, { c: 'placeHire', b: b.id, i: k }).ok) return; } }
