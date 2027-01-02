// Dorfleben, reines Bild: Kinder spielen zwischen den Häusern (Fangen, Ball, Reifen), Leute plaudern am Brunnen, abends sitzen einige am Feuer,
// Händler stehen hinter den Theken der Marktstände, in der Schmiede sprühen ab und zu Funken, nachts schweben Glühwürmchen über den Wiesen nahe der Kamera.
// Die Simulation kennt nichts davon, nichts ist anwählbar, kein Zustand geht zurück. Wie viele unterwegs sind, wächst mit den Wohnhäusern (feste Obergrenzen CAP,
// bei geringer Grafik LOW, Glühwürmchen und Funken dann aus). Wer kommt oder geht, läuft von der Tür des nächsten Hauses los, wenn der Weg frei ist. Kinder machen Truppen
// (und allen anderen, die vorbeikommen) Platz; kommen Feinde ins Dorf, rennen sie ins nächste Haus oder in die Halle und bleiben drinnen, bis die Feinde fort sind.
// Modelle: assets/life.glb (blender/dorf.py), Erwachsene sind die Arbeiter des jeweiligen Volkes in ungefärbter Alltagskleidung (kleid). Aufruf je Bild aus view.js: life(view, dt, on).
// Arbeit in den Höfen, Gänge durchs Dorf, Tiere, Wäsche, Türen und Läden: hof.js.
import { TONE_W1 } from './voelker_w1.js'; import { TONE_W2 } from './voelker_w2.js';
import * as THREE from 'three'; import { LIB, loadFile } from './assets.js'; import { J, fuse } from './figs.js'; import { T as TILE } from './fx.js'; import { C, UNITS, baseLook } from './data.js'; import { hash } from './num.js'; import { HZ } from './sim.js'; import { hof, hofplan, ladeHof, kleid } from './hof.js';
const M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), M3 = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), V2 = new THREE.Vector3(), S = new THREE.Vector3(), E = new THREE.Euler(), UP = new THREE.Vector3(0, 1, 0);
const FS = 1.18, PI = Math.PI, TAU = PI * 2, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), ease = t => t * t * (3 - 2 * t), lerp = (a, b, t) => a + (b - a) * t, sm = (a, b, x) => ease(clamp((x - a) / (b - a), 0, 1));
export const yaw = b => (b.dir != null ? b.dir * PI / 4 : (b.r || 0) * PI / 2), turn = (a, b, k) => { let d = (b - a) % TAU; if (d > PI) d -= TAU; if (d < -PI) d += TAU; return a + d * Math.min(1, k); };
// Obergrenzen je Dorf: Kinder, Leute am Brunnen, am Feuer, Händler je Markt, Kunden je Markt; Glühwürmchen gesamt
export const CAP = { kid: 8, well: 4, fire: 5, sell: 3, buy: 2, fly: 22 }, LOW = { kid: 3, well: 2, fire: 2, sell: 1, buy: 0, fly: 0 };
// Hautton der Kinder je Volk (0 hell, 1 mittel, 2 dunkel), passend zu den Trachten in blender/volk_*.py
const TONE = [[0], [1], [0], [1], [1], [1], [1], [0], [0], [0], [0], [1], [1], [1, 2], [0], [0], [1, 2], [1, 2], [1], [2], [0], [0, 1], [0], [1], [0], [0], [0, 1], [0],
  [0], [0], [0, 1], [0], [0], [0], [0], [1], [1, 2], ...TONE_W1, ...TONE_W2];
// Spiele der Kindergruppen in dieser Reihenfolge, Größe je Gruppe
const GAMES = [['ball', 2], ['chase', 3], ['hoop', 1], ['ball', 2]];
// Arm der Kinder (blender/dorf.py): Schulter rechts, Armlänge
const KSH = [.066, .235, 0], KARM = .106;
// Uhrzeit (light.hour): Kinder draußen, Markt offen, Plausch am Brunnen, Feuer brennt
const DAY = h => h > .26 && h < .74, OPEN = h => h > .28 && h < .78, CHAT = h => h > .24 && h < .8, EVE = h => h > .74 || h < .07;
const RING = [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1], [.7, .7], [-.7, .7], [.7, -.7], [-.7, -.7], [.45, 0], [-.45, 0], [0, .45], [0, -.45]];

export function life(v, dt, on) {
  const W = v.W; if (!W || !v.ter) return; let L = v.life; if (!L || L.W !== W) L = v.life = { W, vil: new Map(), next: 0, ld: 0, ff: [], fc: null, kids: 0, ads: 0, fires: 0, flies: 0, sparks: 0 };
  if (!L.ld) { L.ld = 1; loadFile('life').then(() => { L.ld = 2; }, () => { L.ld = 3; }); } ladeHof(L);
  L.kids = L.ads = L.fires = L.flies = L.wins = 0; L.leute = L.geher = L.tier = L.ding = L.waesche = L.blatt = 0; if (L.probe) { L.kxz = []; L.hxz = []; } const low = !!v.o.low, cap = low ? LOW : CAP; if (v.zoom > (low ? 30 : 44)) return;
  const t = v.fx.t; if (t >= L.next) { L.next = t + .9; plan(v, L, cap); }
  for (const q of L.vil.values()) if (q.near) village(v, L, q, dt, on, cap);
  if (cap.fly) flies(v, L, on, cap);
}

// ---------- Planung (knapp jede Sekunde, die teuren Teile seltener) ----------
function plan(v, L, cap) {
  const W = v.W, by = new Map(), R = v.zoom * 1.5 + 30;
  for (const b of W.B) { if (b.dead || !b.done || !(b.p >= 0)) continue; let g = by.get(b.p); if (!g) by.set(b.p, g = { hall: null, houses: [], wells: [], shops: [], forges: [] }); if (b.t === 'hall') { if (!g.hall) g.hall = b; } else if (b.t === 'house') g.houses.push(b); else if (b.t === 'well') g.wells.push(b); else if (b.t === 'market') g.shops.push(b); else if (b.t === 'smithy') g.forges.push(b); }
  for (const p of L.vil.keys()) if (!by.has(p)) L.vil.delete(p);
  for (const [p, g] of by) {
    const c = g.hall || g.houses[0]; if (!c) { L.vil.delete(p); continue; } let q = L.vil.get(p); const near = Math.hypot(c.cx - v.tx, c.cy - v.tz) < R; if (!q) { if (!near) continue; L.vil.set(p, q = { p, t0: v.fx.t, crews: {}, spots: [], fire: null, at: -99, sig: '' }); }
    // In den ersten Sekunden (Wege und Dinge am Wegrand entstehen noch) wird neu aufgestellt, ohne dass jemand erst heim- und wieder herausläuft
    q.near = near; if (!near) continue; q.fresh = v.fx.t - q.t0 < 12 ? 1 : 0; Object.assign(q, g); q.cx = c.cx; q.cz = c.cy; q.f = W.P[p]?.f ?? 0; q.n = g.houses.length;
    // Feinde im Dorf: nah an der Halle, an einem Spielplatz oder an einem Haus
    let foe = 0; const fo = u => { if (!foe && W.foe(p, u.p)) foe = 1; }; W.near(q.cx, q.cz, 13, fo); for (const s of q.spots || []) if (!foe) W.near(s.x, s.z, 9, fo); for (const b of g.houses) if (!foe) W.near(b.cx, b.cy, 5, fo); q.foe = foe;
    const sig = [q.n, c.id, ...g.wells.map(b => b.id), ...g.shops.map(b => b.id), W.B.length].join('|'); if (sig !== q.sig || v.fx.t - q.at > (q.fresh ? 2 : 6)) { q.sig = sig; q.at = v.fx.t; spots(v, q, cap); } hofplan(v, L, q, !!v.o.low);
  }
}
// Freier, ebener Boden im Umkreis r (kein Haus, Wasser, Baum, Feld, Ding am Wegrand)
function free(v, x, z, r, road = 0) {
  const W = v.W, ter = v.ter, rd = ter.roads, Z = W.N * C; if (x < r + 1 || z < r + 1 || x > Z - r - 1 || z > Z - r - 1) return false; let lo = 1e9, hi = -1e9;
  for (const [i, j] of RING) { const px = x + i * r, pz = z + j * r, c = W.pf.cell(px, pz); if (W.ter[c] || W.occ[c] || W.pf.block[c] || (W.res[c] && W.res[c] !== 5)) return false; if (ter.wt && ter.wt[Math.round(pz / C * 2) * ter.nx + Math.round(px / C * 2)] > .2) return false; if (road && (!i || !j) && Math.abs(i + j) < .5 && rd?.px && rd.px[(Math.floor(pz / C * 4) * rd.n + Math.floor(px / C * 4)) * 4 + 3] > 100) return false; const h = ter.h(px, pz); lo = Math.min(lo, h); hi = Math.max(hi, h); }
  if (hi - lo > .3) return false; for (const q of rd?.items || []) if (Math.abs(q.x - x) < r + .6 && Math.abs(q.y - z) < r + .6) return false; return true;
}
// Kinder-Spielplätze, Feuerstelle, Brunnen, Marktplätze und Mannschaften festlegen
function spots(v, q, cap) {
  const W = v.W, hR = q.hall ? Math.max(q.hall.w, q.hall.h) * C / 2 : 1.5, K = Math.min(cap.kid, Math.floor(q.n / 2)), G = []; let k = K;
  for (let i = 0; k > 0 && i < 8; i++) { const [n, s] = GAMES[i % GAMES.length], m = n === 'hoop' || k === 1 ? 1 : Math.min(k, s); G.push([m === 1 ? 'hoop' : n, m]); k -= m; }
  const near = (x, z) => { let d = 1e9; for (const b of q.houses) d = Math.min(d, Math.hypot(b.cx - x, b.cy - z) - Math.max(b.w, b.h) * C / 2); return d; };
  const fit = (x, z, r, road) => free(v, x, z, r, road) && near(x, z) < 7.5 && Math.hypot(x - q.cx, z - q.cz) > hR + r + .8;
  // Feuerstelle: nah an der Halle, nicht auf dem Weg; bleibt, solange der Platz frei ist
  if (!(q.fire && fit(q.fire.x, q.fire.z, 1.25, 1))) { q.fire = null; let best = 1e9; for (let j = -12; j <= 12; j++) for (let i = -12; i <= 12; i++) { const x = (Math.floor(q.cx / C) + i + .5) * C, z = (Math.floor(q.cz / C) + j + .5) * C, d = Math.hypot(x - q.cx, z - q.cz); if (d > hR + 13) continue; const s = d + hash(i, j, q.p + 71) * 1.5; if (s < best && fit(x, z, 1.25, 1)) { best = s; q.fire = { x, z, a: hash(i, j, 72) * TAU }; } } }
  // Spielplätze: bisherige behalten, solange frei; je Gruppe einer, mit Abstand zueinander und zur Feuerstelle
  const old = q.spots, S = []; for (let g = 0; g < G.length; g++) { const o = old[g], away = (x, z) => (!q.fire || Math.hypot(x - q.fire.x, z - q.fire.z) > 3.6) && S.every(s => Math.hypot(s.x - x, s.z - z) > 4.2); if (o && away(o.x, o.z) && fit(o.x, o.z, 1.6)) { S.push({ ...o, kind: G[g][0], n: G[g][1] }); continue; } let best = null, bs = 1e9; for (let j = -11; j <= 11; j++) for (let i = -11; i <= 11; i++) { const x = (Math.floor(q.cx / C) + i + .5) * C, z = (Math.floor(q.cz / C) + j + .5) * C, d = Math.hypot(x - q.cx, z - q.cz); if (d > hR + 15) continue; const s = d * .25 + hash(i, j, q.p + g * 13) * 2.2; if (s < bs && away(x, z) && fit(x, z, 1.6)) { bs = s; best = { x, z, a: hash(i, j, 74) * TAU }; } } if (!best) break; S.push({ ...best, kind: G[g][0], n: G[g][1] }); }
  q.spots = S;
  // Brunnen: eigener Brunnen, sonst der auf dem Platz vor der Halle (roads.js)
  let well = null, wd = 1e9; for (const b of q.wells) { const d = Math.hypot(b.cx - q.cx, b.cy - q.cz), s = v.bs.get(b.id); if (d < wd && s) { wd = d; well = { x: b.cx, z: b.cy, r: rad(s.n) + .32, id: b.id }; } }
  if (!well) for (const it of v.ter.roads?.items || []) if (it.n === 'd_well' && it.p === q.p) { const d = Math.hypot(it.x - q.cx, it.y - q.cz); if (d < wd && d < 16) { wd = d; well = { x: it.x, z: it.y, r: rad('d_well') * (it.s || 1) * 1.06 + .3, id: 0 }; } }
  q.well = well;
  // Marktstände: Plätze aus der Form des Marktes (stalls), höchstens zwei Märkte je Dorf
  const mk = []; for (const b of q.shops.slice(0, 2)) { const s = v.bs.get(b.id); if (!s || !LIB[s.n]) continue; const o = stalls(s.n), a = yaw(b), cs = Math.cos(a), sn = Math.sin(a), w = p => ({ x: b.cx + p[0] * cs + p[1] * sn, z: b.cy - p[0] * sn + p[1] * cs, y: p[2], f: p[3] + a, b, cx: b.cx + p[4] * cs + p[5] * sn, cz: b.cy - p[4] * sn + p[5] * cs, via: p[6] === p[6] && p.length > 6 ? [b.cx + p[6] * cs + p[7] * sn, b.cy - p[6] * sn + p[7] * cs] : null }); mk.push({ b, sell: o.sell.slice(0, cap.sell).map(w), buy: o.buy.slice(0, cap.buy).map(w) }); }
  q.mk = mk;
  // Mannschaften: wer wohin gehört. Ändert sich etwas, gehen erst alle heim, dann kommt die neue Aufstellung
  const h = v.light.hour, N = v.light.night, kid = []; let ki = 0; for (const s of S) for (let j = 0; j < s.n; j++) kid.push({ s, j, i: ki++ });
  crew(v, q, 'kid', S.map(s => [s.kind, s.n, s.x, s.z].join()).join(';'), () => kid.map(o => ({ ...o, m: kidModel(q, o.i), x: o.s.x, z: o.s.z, a: 0, e: 0, cp: 0, sd: q.p * 31 + o.i })), DAY(h) && N < .3 && !q.foe);
  const nw = well ? Math.min(cap.well, 1 + Math.floor(q.n / 4)) : 0; crew(v, q, 'well', well ? [nw, well.x, well.z].join() : '', () => Array.from({ length: nw }, (_, j) => ({ j, n: nw, w: well, x: well.x, z: well.z, a: 0, e: 0, cp: 0, sd: q.p * 37 + j })), CHAT(h) && N < .45 && !q.foe);
  const nf = q.fire ? Math.min(cap.fire, 1 + Math.floor(q.n / 3)) : 0; crew(v, q, 'fire', q.fire ? [nf, q.fire.x, q.fire.z].join() : '', () => Array.from({ length: nf }, (_, j) => ({ j, x: q.fire.x, z: q.fire.z, a: 0, e: 0, cp: 0, sd: q.p * 41 + j })), EVE(h) && !q.foe);
  const sh = []; for (const m of mk) { for (const p of m.sell) sh.push({ p, buy: 0 }); for (const p of m.buy) sh.push({ p, buy: 1 }); } crew(v, q, 'shop', sh.map(o => [o.p.x.toFixed(2), o.p.z.toFixed(2), o.buy].join()).join(';'), () => sh.map((o, j) => ({ ...o, j, x: o.p.x, z: o.p.z, a: o.p.f, e: 0, cp: 0, sd: q.p * 43 + j, via: o.p.via })), OPEN(h) && N < .35 && !q.foe);
}
// Beim ersten Blick auf ein Dorf (fresh) steht schon jeder an seinem Platz, sofern er gerade draußen wäre
function crew(v, q, k, key, make, now) { const c = q.crews[k] || (q.crews[k] = { key: null, L: [] }); if (c.key === key) { c.go = 0; return; } if (q.fresh || !c.L.some(a => a.e > 0)) { c.key = key; c.L = make(); c.go = 0; for (const a of c.L) { a.home = door(v, q, a.x, a.z); a.e = q.fresh && now ? 1 : 0; } } else c.go = 1; }
function kidModel(q, i) { const T = TONE[q.f] || [0], t = T[Math.floor(hash(q.p, i, 47) * T.length)]; return `u_kid_${t * 2 + (hash(q.p, i, 48) < .5 ? 1 : 0)}`; }
// Tür des nächsten Hauses mit freiem, geradem Weg zum Ziel, sonst keine (dann taucht die Figur am Ziel auf)
function door(v, q, x, z) {
  const W = v.W, own = W.occ[W.pf.cell(x, z)], L = q.houses.map(b => [Math.hypot(b.cx - x, b.cy - z), b]).sort((a, b) => a[0] - b[0]).slice(0, 4);
  for (const [d, b] of L) { if (d > 26) break; const dx = x - b.cx, dz = z - b.cy, hw = b.w * C / 2, hh = b.h * C / 2, k = Math.min(hw / (Math.abs(dx) || 1e-6), hh / (Math.abs(dz) || 1e-6)), l = Math.hypot(dx, dz) || 1, X = b.cx + dx * k + dx / l * .3, Z = b.cy + dz * k + dz / l * .3; if (!W.occ[W.pf.cell(X, Z)] && way(W, X, Z, x, z, own)) return [X, Z]; }
  return null;
}
function way(W, x0, z0, x1, z1, own) { const d = Math.hypot(x1 - x0, z1 - z0), n = Math.ceil(d / .4); for (let i = 1; i < n; i++) { const c = W.pf.cell(x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * i / n), o = W.occ[c]; if ((o && o !== own) || W.ter[c] === 1 || W.ter[c] === 3 || (!o && W.pf.block[c])) return false; } return true; }
// Halbmesser eines Modells am Boden (Brunnen)
const RAD = new Map(); function rad(n) { let r = RAD.get(n); if (r != null) return r; r = .5; if (LIB[n]) { const P = fuse(n).pos; r = 0; for (let i = 0; i < P.length; i += 3) if (P[i + 1] < 1.2) r = Math.max(r, Math.hypot(P[i], P[i + 2])); r = Math.min(1.4, r); } RAD.set(n, r); return r; }
// Marktstände aus der Form des Modells, Raster 10 cm, Höhen im Maß der Figuren (Erwachsene gut 0,7 m): Boden bis 0,14 m, Hindernis in Körperhöhe bis 0,62 m (Tische, Fässer,
// Kisten, Pfosten, Wände), Theke = Tischplatte 0,24–0,8 m, Kopfhöhe 0,62–0,82 m (hohe Theken, tiefe Planen, Bretter); Planen und Dächer darüber stören nicht. Stand = zusammenhängendes
// Hindernis mit Theke; Platzmitte = Mitte des Modells. Der Händler steht hinter der Theke (auf der von der Platzmitte abgewandten Seite) mit Blick über sie, Kunden stehen
// davor mit Blick auf die Theke. Ergebnis je Modell: sell [x, z, Bodenhöhe, Blick, Theke x, Theke z, Zugang x, Zugang z] (Theke = Stelle, über die er schaut; Zugang = Platz
// am Thekenende, über den er kommt und geht, NaN ohne), buy [x, z, Bodenhöhe, Blick, Theke x, Theke z] im Modell
const SHOP = new Map(); export function stalls(n) {
  let o = SHOP.get(n); if (o) return o; o = { sell: [], buy: [] }; SHOP.set(n, o); if (!LIB[n]) return o; const { pos: P, ix: I, pv } = fuse(n), G = .1; let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9;
  for (let i = 0; i < P.length; i += 3) { x0 = Math.min(x0, P[i]); x1 = Math.max(x1, P[i]); z0 = Math.min(z0, P[i + 2]); z1 = Math.max(z1, P[i + 2]); }
  const nx = Math.ceil((x1 - x0) / G) + 1, nz = Math.ceil((z1 - z0) / G) + 1, fl = new Float32Array(nx * nz), bk = new Uint8Array(nx * nz), ct = new Uint8Array(nx * nz), hd = new Uint8Array(nx * nz), cv = new Uint8Array(nx * nz), cell = (x, z) => clamp(Math.round((z - z0) / G), 0, nz - 1) * nx + clamp(Math.round((x - x0) / G), 0, nx - 1);
  for (let t = 0; t < I.length; t += 3) {
    const a = I[t] * 3, b = I[t + 1] * 3, c = I[t + 2] * 3; if (pv[I[t] * 4 + 3] !== 128) continue; const ax = P[a], ay = P[a + 1], az = P[a + 2], bx = P[b], by = P[b + 1], bz = P[b + 2], cx = P[c], cy = P[c + 1], cz = P[c + 2], A = (bx - ax) * (cz - az) - (cx - ax) * (bz - az);
    // steile Flächen (Wände, Bretter, Planenränder) zählen auf ihrer ganzen Grundlinie, auch wenn sie zwischen zwei Rasterpunkte fallen
    const T3 = Math.hypot((by - ay) * (cz - az) - (bz - az) * (cy - ay), (bz - az) * (cx - ax) - (bx - ax) * (cz - az), A); if (Math.abs(A) < .35 * T3) { const lo = Math.min(ay, by, cy), hi = Math.max(ay, by, cy), wb = hi > .14 && lo < .62, wh = hi > .62 && lo < .82; if (wb || wh) for (const [p, r] of [[a, b], [b, c], [c, a]]) { const l = Math.hypot(P[r] - P[p], P[r + 2] - P[p + 2]), m = Math.ceil(l / (G * .5)) + 1; for (let i = 0; i <= m; i++) { const j = cell(lerp(P[p], P[r], i / m), lerp(P[p + 2], P[r + 2], i / m)); if (wb) bk[j] = 1; if (wh) hd[j] = 1; } } if (Math.abs(A) < 1e-4) continue; }
    const i0 = Math.floor((Math.min(ax, bx, cx) - x0) / G), i1 = Math.ceil((Math.max(ax, bx, cx) - x0) / G), k0 = Math.floor((Math.min(az, bz, cz) - z0) / G), k1 = Math.ceil((Math.max(az, bz, cz) - z0) / G);
    for (let k = Math.max(0, k0); k <= Math.min(nz - 1, k1); k++) for (let i = Math.max(0, i0); i <= Math.min(nx - 1, i1); i++) {
      const px = x0 + i * G, pz = z0 + k * G, w1 = ((bx - px) * (cz - pz) - (cx - px) * (bz - pz)) / A, w2 = ((cx - px) * (az - pz) - (ax - px) * (cz - pz)) / A, w3 = 1 - w1 - w2; if (w1 < -1e-4 || w2 < -1e-4 || w3 < -1e-4) continue; const y = w1 * ay + w2 * by + w3 * cy, j = k * nx + i;
      if (y < .14) fl[j] = Math.max(fl[j], y); else if (y < .82) { if (y < .62) bk[j] = 1; else hd[j] = 1; if (y > .24 && y < .8) ct[j] = 1; } else if (y < 1.6) cv[j] = 1;
    }
  }
  // Stände: längliche zusammenhängende Flächen in Körperhöhe (Theke, Auslage, Kisten) mit genug Theke darin, nicht in der Platzmitte (Brunnen, Maibaum; runde Becken und Türme sind nicht länglich);
  // zu große (Stände an Halle oder Mauer) zerfallen in ihre Thekenflächen.
  // Je Stand Lage, Längsachse u, Rückseite v (von der Platzmitte weg) und Ausdehnung längs (u0–u1) und quer (e0 vorn – e1 hinten); own = Stand jeder Zelle
  const at = (i, k) => i >= 0 && k >= 0 && i < nx && k < nz, own = new Int32Array(nx * nz).fill(-1), St = []; let nid = 0;
  const flood = (j, ok, id) => { const L = [j]; own[j] = id; for (let h = 0; h < L.length; h++) { const q = L[h], i = q % nx, k = (q - i) / nx; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const r = (k + b) * nx + i + a; if (at(i + a, k + b) && own[r] !== id && ok(r)) { own[r] = id; L.push(r); } } } return L; };
  const stall = (L, id) => { let sx = 0, sz = 0, xx = 0, zz = 0, xz = 0, m = 0; for (const q of L) { const i = q % nx, x = x0 + i * G, z = z0 + (q - i) / nx * G; sx += x; sz += z; xx += x * x; zz += z * z; xz += x * z; m += ct[q]; }
    const n = L.length, x = sx / n, z = sz / n, f = .5 * Math.atan2(2 * (xz / n - x * z), (xx / n - x * x) - (zz / n - z * z)), u = [Math.cos(f), Math.sin(f)], g = x * -u[1] + z * u[0] < 0 ? -1 : 1, v = [-u[1] * g, u[0] * g]; let u0 = 1e9, u1 = -1e9, e0 = 1e9, e1 = -1e9;
    for (const q of L) { const i = q % nx, dx = x0 + i * G - x, dz = z0 + (q - i) / nx * G - z, a = dx * u[0] + dz * u[1], b = dx * v[0] + dz * v[1]; u0 = Math.min(u0, a); u1 = Math.max(u1, a); e0 = Math.min(e0, b); e1 = Math.max(e1, b); } return { id, m, x, z, u, v, u0, u1, e0, e1 }; };
  for (let j = 0; j < nx * nz; j++) { if (!(bk[j] || ct[j]) || own[j] >= 0) continue; const L = flood(j, r => bk[r] || ct[r], nid), s = stall(L, nid++);
    if (s.u1 - s.u0 <= 3.4 && s.e1 - s.e0 <= 2) { if (s.m >= 12 && s.u1 - s.u0 >= .5 && s.u1 - s.u0 >= 1.15 * (s.e1 - s.e0) && Math.hypot(s.x, s.z) > .6) St.push(s); continue; }
    for (const q of L) if (ct[q] && own[q] === s.id) { const t = stall(flood(q, r => ct[r] && own[r] === s.id, nid), nid++); if (t.m >= 15 && t.u1 - t.u0 >= .5 && t.e1 - t.e0 <= 1.2) St.push(t); } }
  // Platz für eine Figur: im Umkreis von 16 cm weder Hindernis noch Theke, in Kopfhöhe 10 cm frei, nicht ganz am Modellrand
  const free = (x, z) => { if (x < x0 + .1 || x > x1 - .1 || z < z0 + .1 || z > z1 - .1) return false; const i = Math.round((x - x0) / G), k = Math.round((z - z0) / G); for (let b = -2; b <= 2; b++) for (let a = -2; a <= 2; a++) { if (a * a + b * b > 2.6 || !at(i + a, k + b)) continue; const j = (k + b) * nx + i + a; if (bk[j] || ct[j] || (a * a + b * b < 1.5 && hd[j])) return false; } return true; };
  // Genauer Freiraum: nichts in Körperhöhe näher als 9 cm (Dreiecke fein abgetastet; das Raster allein kann Kanten um eine halbe Zelle verfehlen)
  const BT = []; for (let t = 0; t < I.length; t += 3) { if (pv[I[t] * 4 + 3] !== 128) continue; const a = I[t] * 3, b = I[t + 1] * 3, c = I[t + 2] * 3; if (Math.max(P[a + 1], P[b + 1], P[c + 1]) < .14 || Math.min(P[a + 1], P[b + 1], P[c + 1]) > .62) continue; BT.push([a, b, c, Math.min(P[a], P[b], P[c]), Math.max(P[a], P[b], P[c]), Math.min(P[a + 2], P[b + 2], P[c + 2]), Math.max(P[a + 2], P[b + 2], P[c + 2])]); }
  const room = (x, z, r = .09) => { for (const [a, b, c, ax, bx, az, bz] of BT) { if (ax > x + r || bx < x - r || az > z + r || bz < z - r) continue; const e = Math.max(Math.hypot(P[b] - P[a], P[b + 1] - P[a + 1], P[b + 2] - P[a + 2]), Math.hypot(P[c] - P[a], P[c + 1] - P[a + 1], P[c + 2] - P[a + 2]), Math.hypot(P[c] - P[b], P[c + 1] - P[b + 1], P[c + 2] - P[b + 2])), k = Math.min(60, Math.ceil(e / .025));
    for (let i = 0; i <= k; i++) for (let j = 0; j <= k - i; j++) { const u = i / k, w = j / k, y = P[a + 1] + (P[b + 1] - P[a + 1]) * u + (P[c + 1] - P[a + 1]) * w; if (y >= .14 && y <= .62 && Math.hypot(P[a] + (P[b] - P[a]) * u + (P[c] - P[a]) * w - x, P[a + 2] + (P[b + 2] - P[a + 2]) * u + (P[c + 2] - P[a + 2]) * w - z) < r) return false; } } return true; };
  // Blick von (x, z) in Richtung (dx, dz): erste Thekenzelle dieses Standes; über den eigenen Stand (Auslage, Thekenwand) hinweg, an allem anderen endet der Blick (-1)
  const sees = (s, x, z, dx, dz, l) => { for (let t = .1; t <= l; t += .05) { const j = cell(x + dx * t, z + dz * t); if (ct[j] && own[j] === s.id) return j; if ((bk[j] || ct[j]) && own[j] !== s.id) { const k = cell(x + dx * (t + .1), z + dz * (t + .1)); if (!(ct[k] && own[k] === s.id)) return -1; } } return -1; };
  const cx = j => x0 + j % nx * G, cz = j => z0 + Math.floor(j / nx) * G, ground = (x, z) => fl[cell(x, z)], took = (x, z, d) => [...o.sell, ...o.buy].some(q => Math.hypot(q[0] - x, q[1] - z) < d), line = (ax, az, bx, bz) => { const l = Math.hypot(bx - ax, bz - az); for (let t = 0; t <= l; t += .1) { const j = cell(lerp(ax, bx, t / l), lerp(az, bz, t / l)); if (bk[j] || ct[j]) return false; } return true; };
  // Händler: hinter der Theke, gleich hinter der vorderen Theke (im Stand) oder hinter dem ganzen Stand, erst mittig, dann seitlich versetzt; immer weiter von der Platzmitte weg
  // als die Theke, über die er schaut. Ist hinten kein Platz (Stand an der Wand), am Thekenende mit Blick auf die Theke und etwas zum Platz. Wer hinter der Theke steht, kommt und geht über ein freies Thekenende
  for (const s of St.sort((a, b) => b.m - a.m)) { if (o.sell.length >= 4) break; const [ux, uz] = s.u, [vx, vz] = s.v, mid = (s.u0 + s.u1) / 2, half = Math.max(0, (s.u1 - s.u0) / 2 - .12), to = (a, e) => [s.x + ux * a + vx * e, s.z + uz * a + vz * e]; let got = null;
    const pick = (a, e, dx, dz, l, f, bh) => { const [x, z] = to(a, e); if (!free(x, z) || took(x, z, .5)) return; const j = sees(s, x, z, dx, dz, l); if (j < 0 || Math.hypot(x, z) < Math.hypot(cx(j), cz(j)) + .1 || !room(x, z)) return; const g = bh ? f : Math.atan2(cx(j) - x - vx * .3, cz(j) - z - vz * .3), d = Math.atan2(cx(j) - x, cz(j) - z) - g; if (Math.cos(d) < .58) return; /* höchstens 54° an der Theke vorbei: am Ende eines Felsens oder Stapels stünde er sonst mit dem Rücken zur Ware */ got = [x, z, a, e, g, cx(j), cz(j), bh]; };
    for (let e = s.e0 + .18; e <= s.e1 + .36 && !got; e += .04) for (const k of [0, .12, -.12, .24, -.24, .36, -.36]) if (Math.abs(k) <= half && !got) pick(mid + k, e, -vx, -vz, .55, Math.atan2(-vx, -vz), 1);
    for (const e of [(s.e0 + s.e1) / 2, s.e1 - .1, s.e0 + .15]) for (const g of [1, -1]) if (!got) pick(g > 0 ? s.u1 + .22 : s.u0 - .22, e, -ux * g, -uz * g, .4, Math.atan2(-vx - ux * g * .7, -vz - uz * g * .7), 0);
    if (!got) continue; const [x, z, a, e, f, X, Z, bh] = got; let wx = NaN, wz = NaN; if (bh) for (const b of [s.u1 + .3, s.u0 - .3].sort((p, q) => Math.abs(p - a) - Math.abs(q - a))) { const [px, pz] = to(b, e); if (free(px, pz) && room(px, pz) && line(x, z, px, pz)) { wx = px; wz = pz; break; } }
    s.sell = 1; o.sell.push([x, z, ground(x, z), f, X, Z, wx, wz]); }
  // Markt ohne Tische (Waren am Boden unter Sonnendächern): der Händler steht unter dem Dach auf der hinteren Hälfte, Kunden kommen an die vordere Kante
  if (!o.sell.length) for (let j = 0; j < nx * nz && o.sell.length < 4; j++) { if (!cv[j] || own[j] >= 0) continue; const L = flood(j, r => cv[r], nid), s = stall(L, nid++); if (L.length < 30 || s.u1 - s.u0 > 3 || s.e1 - s.e0 > 2 || Math.hypot(s.x, s.z) < .6) continue;
    const [ux, uz] = s.u, [vx, vz] = s.v, to = (a, e) => [s.x + ux * a + vx * e, s.z + uz * a + vz * e], mid = (s.u0 + s.u1) / 2; let p = null; for (const e of [s.e1 * .5, s.e1 * .25, s.e1 * .75]) for (const k of [0, .2, -.2]) { const q = to(mid + k, e); if (!p && free(...q) && !took(...q, .5) && room(...q)) p = q; } if (!p) continue;
    s.sell = 1; o.sell.push([p[0], p[1], ground(...p), Math.atan2(-vx, -vz), s.x, s.z, NaN, NaN]); for (const k of [-.25, .25]) { const q = to(mid + k, s.e0 + .12); if (free(...q) && !took(...q, .45) && room(...q) && o.buy.length < 4) o.buy.push([q[0], q[1], ground(...q), Math.atan2(vx, vz), s.x, s.z]); } }
  // Kunden: vor dem Stand (zur Platzmitte hin) an zufälliger Stelle längs der Theke, mit Blick auf sie; reihum je Stand einer, die Stände mit Händler zuerst
  const S2 = [...St.filter(s => s.sell), ...St.filter(s => !s.sell)]; for (let r = 0; r < 2; r++) for (const s of S2) for (let j = 0; j < 6 && o.buy.length < 4; j++) { const [ux, uz] = s.u, [vx, vz] = s.v, half = Math.max(0, (s.u1 - s.u0) / 2 - .12), k = (s.u0 + s.u1) / 2 + (hash(Math.round(s.x * 10), Math.round(s.z * 10), j + r * 7 + 9) * 2 - 1) * half, d = .2 + (j % 3) * .06, x = s.x + ux * k + vx * (s.e0 - d), z = s.z + uz * k + vz * (s.e0 - d);
    if (!free(x, z) || took(x, z, .45)) continue; const h = sees(s, x, z, vx, vz, d + .15); if (h < 0 || !room(x, z)) continue; o.buy.push([x, z, ground(x, z), Math.atan2(vx, vz), cx(h), cz(h)]); break; }
  // Fand die zufällige Suche niemanden (das Raster liegt je nach Anbau anders, der Tisch dann etwas tiefer hinter der Standkante), der Reihe nach alle Plätze vor jedem Stand, von der Mitte nach außen; je Stand einer
  if (!o.buy.length) for (const s of S2) { const [ux, uz] = s.u, [vx, vz] = s.v, half = Math.max(0, (s.u1 - s.u0) / 2 - .12), mid = (s.u0 + s.u1) / 2; let ok = 0; for (let d = .2; d < .46 && !ok; d += .04) for (let i = 0; i * .06 <= half && !ok; i++) for (const g of i ? [1, -1] : [1]) { const k = mid + g * i * .06, x = s.x + ux * k + vx * (s.e0 - d), z = s.z + uz * k + vz * (s.e0 - d); if (!free(x, z) || took(x, z, .45) || !room(x, z)) continue; const h = sees(s, x, z, vx, vz, d + .35); if (h < 0) continue; o.buy.push([x, z, ground(x, z), Math.atan2(vx, vz), cx(h), cz(h)]); ok = 1; break; } if (o.buy.length > 3) break; }
  return o;
}

// ---------- Je Bild ----------
function village(v, L, q, dt, on, cap) {
  const W = v.W, fx = v.fx, t = fx.t, h = v.light.hour, N = v.light.night, col = v.col(q.p), K = L.ld === 2, adult = j => v.model('worker', q.p, q.p * 7 + j); q.thr = threats(v, q); hof(v, L, q, dt, on, !!v.o.low);
  // Feuerstelle mit Sitzstämmen, abends mit Flamme und Licht
  const F = q.fire, lit = EVE(h) || N > .45; if (F && K && LIB.d_campfire && on(F.x, F.z) && v.sees(F.x, F.z)) { const y = fx.gy(F.x, F.z); J.fill(0); M.compose(V.set(F.x, y - .01, F.z), Q.setFromAxisAngle(UP, F.a), S.setScalar(1.05)); v.put('d_campfire', M, col, 0, 0, q.p); L.fires++; if (lit) { const k = sm(0, .3, N + (EVE(h) ? .3 : 0)); fx.flame(F.x, y + .07, F.z, .3, k); v.light.put(F.x, y + .55, F.z, 3.8, .85 * k); } }
  if (N > .3 && v.zoom < 32 && !v.o.low) glow(v, L, q, N, on);
  // Kinder
  // Kinder: spielen und machen Platz; bei Feinden im Dorf (oder wer schon losgerannt ist) ins nächste Haus
  const kc = q.crews.kid, kw = !kc?.go && DAY(h) && N < .3 && !q.foe; if (kc && K) { const G = new Map(); for (const a of kc.L) { if (q.foe || a.run) { flee(v, L, q, a, dt, on, col); continue; } let g = G.get(a.s); if (!g) G.set(a.s, g = []); g.push(a); } for (const [s, A] of G) play(v, L, q, s, A, kw, dt, on, col); }
  // Plausch am Brunnen
  const wc = q.crews.well; if (wc) { const w = !wc.go && CHAT(h) && N < .45 && !q.foe; for (const a of wc.L) { const r = a.w.r, b = Math.atan2(q.cx - a.w.x, q.cz - a.w.z) + .9, n = a.n, f = b + (a.j - (n - 1) / 2) * (.62 / r), x = a.w.x + Math.sin(f) * r, z = a.w.z + Math.cos(f) * r; const m = go(v, a, w, x, z, dt, 1); if (m === 1 || !show(v, a, on)) continue; if (m === 2) { walker(v, L, a, adult(a.j), kleid(a.sd)); continue; }
    const sp = Math.floor((t + q.p * 3.7) / 3.4) % n, me = sp === a.j, o = a.sd; J.fill(0); let face, lean = .02 + Math.sin(t * 1.3 + o) * .015;
    if (n === 1 || a.j === 0 && n > 2) { face = Math.atan2(a.w.x - x, a.w.z - z); const c = Math.sin(t * 2.6 + o); J[0] = -1.05 + c * .3; J[1] = -1.05 - c * .3; lean = .14; }
    else { const gx = a.w.x + Math.sin(b) * r * .4, gz = a.w.z + Math.cos(b) * r * .4, ox = a.w.x + Math.sin(b + (sp - (n - 1) / 2) * (.62 / r)) * r, oz = a.w.z + Math.cos(b + (sp - (n - 1) / 2) * (.62 / r)) * r; face = me ? Math.atan2(gx - x, gz - z) : Math.atan2(lerp(gx, ox, .6) - x, lerp(gz, oz, .6) - z); if (me) { J[0] = -.55 + Math.sin(t * 4.3 + o) * .32; J[6] = Math.sin(t * 2.1 + o) * .22; J[1] = -.25 + Math.sin(t * 3.1 + o) * .14; } else { J[0] = -.08; J[1] = a.j % 2 ? -.9 : -.06; J[7] = a.j % 2 ? .5 : 0; } }
    a.a = turn(a.a, face, dt * 4); body(v, adult(a.j), a.x, a.z, a.a, lean, 0, kleid(a.sd), a.sd, FS * .96); L.ads++; } }
  // Abends am Feuer: im Kreis auf den Stämmen, Füße zur Glut
  const fc = q.crews.fire; if (fc && F) { const w = !fc.go && EVE(h) && !q.foe, ORD = [0, 2, 4, 1, 3, 5]; for (const a of fc.L) { const s = ORD[a.j % 6], g = [.4, 2.5, 4.6][s >> 1] + F.a, e = (s & 1 ? .17 : -.17), x = F.x + Math.sin(g) * .65 + Math.cos(g) * e, z = F.z + Math.cos(g) * .65 - Math.sin(g) * e; const m = go(v, a, w, x, z, dt, 1); if (m === 1 || !show(v, a, on)) continue; if (m === 2) { walker(v, L, a, adult(a.j + 2), kleid(a.sd)); continue; }
    const o = a.sd, me = Math.floor((t + q.p) / 4.1) % fc.L.length === a.j; J.fill(0); J[2] = J[3] = -1.0; J[0] = me ? -.7 + Math.sin(t * 3.7 + o) * .35 : -.72 + Math.sin(t * .7 + o) * .05; J[1] = me ? -.4 : -.74; J[6] = me ? Math.sin(t * 2 + o) * .2 : 0; a.a = turn(a.a, Math.atan2(F.x - x, F.z - z) + (me ? Math.sin(t * .9) * .15 : 0), dt * 5); body(v, adult(a.j + 2), x, z, a.a, .14, .12 - .19 * FS, kleid(a.sd), a.sd, FS * .96); L.ads++; } }
  // Markt: Händler hinter ihrer Theke mit Blick über sie zum Platz (sie kommen und gehen über das Thekenende), Kunden davor kommen und gehen
  const sc = q.crews.shop; if (sc) for (const a of sc.L) { const P = a.p, w = !sc.go && OPEN(h) && N < .35 && !q.foe && (!a.buy || hash(Math.floor((t + a.j * 11) / 24), a.j, q.p) < (h > .42 && h < .58 ? .95 : .6)); const m = go(v, a, w, P.x, P.z, dt, 1); if (m === 1 || !show(v, a, on)) continue; if (m === 2) { walker(v, L, a, adult(a.j + 4), kleid(a.sd)); continue; }
    const o = a.sd, st = v.bs.get(P.b.id), dy = st ? st.y + P.y - fx.gy(a.x, a.z) : 0; J.fill(0); if (a.buy) { const p = Math.sin(t * .8 + o) > .55; J[0] = p ? -1.35 : -.1; J[1] = -.08; } else { const c = Math.sin(t * 1.3 + o); J[0] = c > .45 ? -1.25 + Math.sin(t * 6 + o) * .3 : -.12; J[1] = c < -.6 ? -.9 : -.1; J[7] = c < -.6 ? .4 : 0; } a.a = turn(a.a, P.f, dt * 4); body(v, adult(a.j + 4), a.x, a.z, a.a, 0, dy, kleid(a.sd), a.sd, FS * .96); L.ads++; }
  // Schmiede: ab und zu ein Funkenschauer an der Esse (nicht bei ruhiger Darstellung)
  if (!cap.fly || v.o.calm || v.zoom > 40) return; for (const b of q.forges) { const s = v.bs.get(b.id), e = s && LIB[s.n]; if (!e?.fire || !on(b.cx, b.cy) || !v.seesB(b)) continue; if (t < (s.spk ?? 0)) continue; s.spk = t + 1.6 + fx.rnd() * 2.6; const f = e.fire[0], a = yaw(b), cs = Math.cos(a), sn = Math.sin(a), X = b.cx + f[0] * cs + f[2] * sn, Z = b.cy - f[0] * sn + f[2] * cs, r = fx.r(0, TAU); fx.sparks(X, s.y + f[1] + .1, Z, Math.sin(r) * .4, Math.cos(r) * .4, 2 + (fx.rnd() < .4 ? 1 : 0)); L.sparks++; }
}
// Fensterschein: weicher, warmer Lichthof vor jedem erleuchteten Fenster, Haus für Haus zur selben Zeit wie die Scheiben (WIN in figs.js)
// Häuser und Halle ohne (nennenswerte) Fenster und Öffnungen (Jurte, Zelt, Rundhütte) glimmen am Eingang wie Herdfeuer durch den Türspalt (porch)
function glow(v, L, q, N, on) {
  const fx = v.fx, t = fx.t; for (const b of q.hall ? [...q.houses, q.hall] : q.houses) { const k = sm(0, .3, N - .1 - (b.id * .6180339 + .31) % 1 * .35); if (k < .03 || L.wins > 180 || !on(b.cx, b.cy) || !v.seesB(b)) continue; const s = v.bs.get(b.id); if (!s) continue; const a = yaw(b), cs = Math.cos(a), sn = Math.sin(a), P = panes(s.n);
    for (const [x, y, z] of P) { const l = Math.hypot(x, z) || 1, X = x + x / l * .07, Z = z + z / l * .07, f = 1 + Math.sin(t * 2.3 + b.id * 1.7) * .06; fx.put(b.cx + X * cs + Z * sn, s.y + y, b.cy - X * sn + Z * cs, .3, [1, .64, .3], .3 * k * f, 0, TILE.dot, -1, 1); L.wins++; }
    const e = P.A < .02 && porch(s.n); if (e) { const [x, y, z] = e, f = 1 + Math.sin(t * 7.3 + b.id) * .09 + Math.sin(t * 13.1 + b.id * 2) * .05, X = b.cx + x * cs + z * sn, Z = b.cy - x * sn + z * cs; fx.put(X, s.y + y, Z, .6, [1, .5, .18], .4 * k * f, 0, TILE.dot, -1, 1); fx.put(X, s.y + y - .05, Z, .2, [1, .78, .42], .6 * k * f, 0, TILE.dot, -1, 1); L.wins++; } }
}
// Eingang eines Modells: von der Mitte in Türhöhe nach vorn (+z) bis zur ersten Wand (höher als ein Zaun), knapp davor; trifft der Blick nach vorn nichts (Hof zwischen Hütten),
// dann zur Seite oder nach hinten, bei Pfahlbauten eine Etage höher. Ohne Wand (offener Bau) keiner
const PORCH = new Map(); export function porch(n) {
  let o = PORCH.get(n); if (o !== undefined) return o; o = null; if (LIB[n]) { const q = fuse(n), P = q.pos, I = q.ix;
    // Strahl (0, y, 0) + s·(dx, 0, dz) ab s0: Schnitt mit der Ebene des Dreiecks, dann Schwerpunktkoordinaten → [s, Fläche von außen getroffen]
    const ray = (y, dx, dz, s0) => { let r = 1e9, out = 0; for (let t = 0; t < I.length; t += 3) { const a = I[t] * 3, b = I[t + 1] * 3, c = I[t + 2] * 3; if (q.pv[I[t] * 4 + 3] !== 128 || Math.max(P[a + 1], P[b + 1], P[c + 1]) < y || Math.min(P[a + 1], P[b + 1], P[c + 1]) > y) continue; const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, dn = dx * nx + dz * nz; if (Math.abs(dn) < 1e-9) continue; const s = (P[a] * nx + (P[a + 1] - y) * ny + P[a + 2] * nz) / dn; if (s < s0 || s >= r) continue;
      const wx = dx * s - P[a], wy = y - P[a + 1], wz = dz * s - P[a + 2], uu = ux * ux + uy * uy + uz * uz, uv = ux * vx + uy * vy + uz * vz, vv = vx * vx + vy * vy + vz * vz, wu = wx * ux + wy * uy + wz * uz, wv = wx * vx + wy * vy + wz * vz, D = uv * uv - uu * vv, p = (uv * wv - vv * wu) / D, k = (uv * wu - uu * wv) / D; if (p >= 0 && k >= 0 && p + k <= 1) { r = s; out = dn < 0 ? 1 : 0; } } return [r, out]; };
    // Wand: auch 0,15 höher steht sie fast an derselben Stelle (ein Zaun, Fass oder Schaf nicht); der Schein liegt knapp vor ihrer Außenseite
    for (const y of [.27, .75]) for (const [dx, dz] of [[0, 1], [1, 0], [-1, 0], [0, -1]]) { if (o) break; const [h] = ray(y + .15, dx, dz, .05); if (h > 2.5) continue; const [r, out] = ray(y, dx, dz, Math.max(.05, h - .25)); if (r < 2.5 && r - h < .25) { const d = out ? r - .06 : r + .06; o = [dx * d, y, dz * d]; } } } PORCH.set(n, o); return o;
}
// Mitten der Fensterscheiben eines Modells (leuchtende Flächen mit gelblicher Farbe, keine Glut, oder dunkle Öffnungen, holes in figs.js), höchstens 10
const PANE = new Map(); function panes(n) {
  let o = PANE.get(n); if (o) return o; o = []; PANE.set(n, o); if (!LIB[n]) return o; const q = fuse(n), P = q.pos, c = q.col, G = [];
  for (let i = 0; i < P.length / 3; i++) { const f = q.fl[i * 2 + 1]; if (!f || q.pv[i * 4 + 3] !== 128 || (f === 1 && c[i * 4 + 1] < c[i * 4] * .65)) continue; const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2]; let g = G.find(g => Math.abs(g[0] / g[3] - x) < .3 && Math.abs(g[1] / g[3] - y) < .3 && Math.abs(g[2] / g[3] - z) < .3); if (!g) G.push(g = [0, 0, 0, 0]); g[0] += x; g[1] += y; g[2] += z; g[3]++; }
  for (const g of G.slice(0, 10)) o.push([g[0] / g[3], g[1] / g[3], g[2] / g[3]]);
  // leuchtende Fläche in m² (zu wenig, und das Haus glimmt zusätzlich am Eingang); die Flammen der Herdstelle im Hof zählen wie oben nicht, sonst bliebe ein Haus mit Feuer, aber ohne Fenster dunkel
  o.A = 0; for (let t = 0; t < q.ix.length; t += 3) { const i = q.ix[t], f = q.fl[i * 2 + 1]; if (!f || q.pv[i * 4 + 3] !== 128 || (f === 1 && c[i * 4 + 1] < Math.max(150, c[i * 4] * .65))) continue; const a = i * 3, b = q.ix[t + 1] * 3, d = q.ix[t + 2] * 3, ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[d] - P[a], vy = P[d + 1] - P[a + 1], vz = P[d + 2] - P[a + 2]; o.A += Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / 2; } return o;
}
// Kommen und gehen: e = 0 daheim, 1 am Ziel, über a.via (Händler: Thekenende), wenn gesetzt. Ergebnis 0 = am Ziel, 1 = nicht zu sehen (daheim oder ohne Weg), 2 = unterwegs (Gelenke für den Schritt gesetzt)
function go(v, a, want, x, z, dt, sp) {
  const H = a.home, V = H && a.via, d1 = V ? Math.hypot(V[0] - H[0], V[1] - H[1]) : 0, d2 = H ? (V ? Math.hypot(x - V[0], z - V[1]) : Math.hypot(x - H[0], z - H[1])) : 0, d = d1 + d2; a.e = clamp(a.e + (want ? 1 : -1) * dt * (H && d > .3 ? sp / d : 1.5), 0, 1);
  if (!(a.e > 0 && a.e < 1 && H)) { a.x = x; a.z = z; return a.e < 1 ? 1 : 0; } const s = a.e * d, [fx, fz, tx, tz, k] = !V ? [H[0], H[1], x, z, a.e] : s < d1 ? [H[0], H[1], V[0], V[1], s / d1] : [V[0], V[1], x, z, (s - d1) / (d2 || 1)];
  a.x = lerp(fx, tx, k); a.z = lerp(fz, tz, k); a.a = turn(a.a, want ? Math.atan2(tx - fx, tz - fz) : Math.atan2(fx - tx, fz - tz), dt * 8); a.cp += dt * sp * 6.5;
  const sw = Math.sin(a.cp); J.fill(0); J[2] = sw * .62; J[3] = -sw * .62; J[0] = -sw * .4; J[1] = sw * .4; return 2;
}
// Erwachsener unterwegs: Schritt aus go()
function walker(v, L, a, n, col) { body(v, n, a.x, a.z, a.a, .04, Math.abs(Math.cos(a.cp)) * .022, col, a.sd, FS * .96); L.ads++; }
function show(v, a, on) { return on(a.x, a.z) && v.sees(a.x, a.z); }
function body(v, n, x, z, f, lean, dy, col, sd, s = FS) { E.set(lean, f, 0, 'YXZ'); M.compose(V.set(x, v.fx.gy(x, z) + dy, z), Q.setFromEuler(E), S.setScalar(s)); v.put(n, M, col, 0, 0, sd); return M; }
// Eine Kindergruppe: s = Spielplatz, A = Kinder
function play(v, L, q, s, A, want, dt, on, col) {
  const t = v.fx.t, fx = v.fx, n = A.length, ca = Math.cos(s.a), sa = Math.sin(s.a), W2 = (lx, lz) => [s.x + lx * ca + lz * sa, s.z - lx * sa + lz * ca], g = s.g || (s.g = { u: hash(q.p, s.x | 0, 3) * TAU, d: 1 });
  // Laufbahn und Takt der Gruppe
  let spd = 0; if (s.kind === 'chase') { const c = (t + s.x) % 9; spd = sm(0, .6, c) * sm(6.4, 5.7, c); g.d = Math.floor((t + s.x) / 9) % 2 ? -1 : 1; g.u += dt * spd * g.d * 2.2 / 1.25; } else if (s.kind === 'hoop') { spd = 1; g.u += dt * 1.5 / 1.25; }
  const P = (u) => s.kind === 'chase' ? [Math.sin(u) * 1.25, Math.sin(2 * u) * .7] : [Math.sin(u) * 1.25, Math.cos(u) * 1.25];
  s.dg = A.some(a => Math.hypot(a.ox || 0, a.oz || 0) > .12); for (const a of A) {
    const j = a.j, u = g.u - j * .95 * (s.kind === 'chase' ? g.d : 1); let face;
    const [x, z] = dodge(a, ...(s.kind === 'ball' ? spot(s, j, n) : W2(...P(u))), q.thr, dt);
    const halt = a.e > 0 && a.e < 1 && q.thr.length && [0, .6, 1.2].some(k => push(a.x + Math.sin(a.a) * k, a.z + Math.cos(a.a) * k, q.thr)[2] > 0), m = go(v, a, want, x, z, halt ? 0 : dt, 1.5);      // Truppen kreuzen den Weg: erst vorbeilassen
    // Auch auf dem Weg zwischen Haus und Spielplatz ausweichen (a.w = Versatz dort); wer ankommt, behält ihn und geht von da auf seinen Platz
    if (m === 2) { a.w ||= {}; [a.x, a.z] = dodge(a.w, a.x, a.z, q.thr, dt); } else if (a.w) { if (!m) { a.ox = (a.ox || 0) + (a.w.ox || 0); a.oz = (a.oz || 0) + (a.w.oz || 0); a.sd2 ||= a.w.sd2; } a.w = null; }
    if (m === 1 || !show(v, a, on)) continue; if (L.probe) L.kxz.push([a.x, a.z, m]); if (m === 2) { J[2] *= 1.3; J[3] *= 1.3; body(v, a.m, a.x, a.z, a.a, .1, Math.abs(Math.cos(a.cp)) * .03, col, a.sd); L.kids++; continue; }
    // Beim Ausweichen: ein paar schnelle Schritte zur Seite, beim Ballspiel bleiben alle stehen und schauen den Truppen nach
    if (a.dv > .5 || (s.kind === 'ball' && s.dg)) { const f = a.dv > .5 ? Math.atan2(a.vx, a.vz) : look(q.thr, x, z, a.a); a.a = turn(a.a, f, dt * 8); a.cp += dt * a.dv * 5.5; const sw = Math.sin(a.cp) * Math.min(1, a.dv / 1.5); J.fill(0); J[2] = sw * .9; J[3] = -sw * .9; J[0] = -sw * .7 - .2; J[1] = sw * .7 - .2; body(v, a.m, x, z, a.a, .12 * Math.min(1, a.dv / 2), Math.abs(Math.cos(a.cp)) * .03 * Math.min(1, a.dv), col, a.sd); L.kids++; continue; }
    J.fill(0); let lean = 0, bob = 0;
    if (s.kind === 'chase' || s.kind === 'hoop') {
      const du = .01 * (s.kind === 'chase' ? g.d : 1), [x2, z2] = W2(...P(u + du)), k = s.kind === 'hoop' ? 1 : spd; face = Math.atan2(x2 - x, z2 - z); const cp = u * 3.6 * (s.kind === 'chase' ? g.d : 1), sw = Math.sin(cp) * Math.min(1, k * 1.3);
      J[2] = sw * .95; J[3] = -sw * .95; J[0] = -sw * .8 - .25; J[1] = sw * .8 - .25; lean = .2 * k; bob = Math.abs(Math.cos(cp)) * .04 * k;
      if (s.kind === 'chase' && k < .3) { const c = 1 - k / .3; if (j === 0) { lean = .3 * c; J[0] = J[1] = -.55 * c; } else if (j === 1) { J[0] = lerp(J[0], -2.7, c); } }
      if (s.kind === 'chase' && k < .5) { const o = A.find(b => b.j === (j === 0 ? 1 : 0)); if (o) face = turn(face, Math.atan2(o.x - x, o.z - z), 1 - k * 2); }
      if (s.kind === 'hoop') { J[0] = -.95 + sw * .1; a.a = face; const M0 = body(v, a.m, x, z, face, lean, bob, col, a.sd); hoop(v, M0, x, z, face, u, col); L.kids++; continue; }
    } else {
      // Ball: werfen (oder schießen) im Kreis, die anderen warten mit Händen bereit
      const per = 1.7, kick = hash(q.p, s.x | 0, 5) < .45, ph = (t + s.x * .37) / per, i = Math.floor(ph), k = ph - i, th = ((i % n) + n) % n, ct = (th + 1) % n, [tx, tz] = spot(s, th, n), [cx, cz] = spot(s, ct, n);
      face = j === th ? Math.atan2(cx - x, cz - z) : Math.atan2(lerp(tx, cx, .5) - x, lerp(tz, cz, .5) - z); if (j === ct) face = Math.atan2(tx - x, tz - z);
      if (kick) { if (j === th) { J[2] = k < .18 ? lerp(0, .9, k / .18) : k < .26 ? lerp(.9, -1.1, (k - .18) / .08) : lerp(-1.1, 0, clamp((k - .26) / .3, 0, 1)); J[0] = -.3; J[1] = .3; lean = k < .26 ? -.05 : .1; } else if (j === ct && k > .8) { J[3] = -.45 * sm(.8, .95, k); J[0] = J[1] = -.35; } else { J[0] = J[1] = -.2; bob = Math.abs(Math.sin(t * 5 + j)) * .015; } }
      else { if (j === th) { const up = k < .17 ? ease(k / .17) : k < .25 ? 1 - (k - .17) / .08 : 0; J[0] = J[1] = k < .25 ? lerp(-1.25, -2.8, up) : lerp(-1, -.3, clamp((k - .25) / .3, 0, 1)); lean = k < .17 ? -.08 * up : k < .3 ? .12 : 0; } else if (j === ct) { const r = sm(.55, .85, k); J[0] = J[1] = lerp(-.3, -1.3, r); lean = .05 * r; } else { J[0] = J[1] = -.45; bob = Math.abs(Math.sin(t * 4 + j)) * .02; } }
      a.a = turn(a.a, face, (j === th || j === ct) ? 1 : v.dt * 4); const M0 = body(v, a.m, x, z, a.a, lean, bob, col, a.sd); L.kids++;
      if (j === th && LIB.t_kball) { const gy = v.fx.gy, sx = tx + Math.sin(a.a) * .17, sz = tz + Math.cos(a.a) * .17, ex = cx - Math.sin(a.a) * .17, ez = cz - Math.cos(a.a) * .17; let bx, by, bz; if (kick) { const u = clamp((k - .24) / .62, 0, 1), e2 = 1 - (1 - u) * (1 - u); bx = lerp(sx, ex, e2); bz = lerp(sz, ez, e2); by = gy(bx, bz) + Math.abs(Math.sin(u * PI * 2)) * .06 * (1 - u); } else if (k < .25) { V.set(0, KSH[1] - Math.cos(J[0]) * KARM + .02, -Math.sin(J[0]) * KARM + .07).applyMatrix4(M0); bx = V.x; by = V.y - .045; bz = V.z; } else { const u = (k - .25) / .75; bx = lerp(sx, ex, u); bz = lerp(sz, ez, u); by = lerp(gy(sx, sz), gy(ex, ez), u) + .2 + Math.sin(u * PI) * .55; } J.fill(0); M2.compose(V.set(bx, by, bz), Q.setFromAxisAngle(V2.set(Math.cos(a.a), 0, -Math.sin(a.a)), k * 9), S.setScalar(1)); v.put('t_kball', M2, col, 0, 0, 1); }
    }
  }
}
// Wer im Dorf unterwegs ist (alle Einheiten an Land, wie sie gerade zu sehen sind): Lage, Geschwindigkeit in m/s, Halbmesser, Spieler
function threats(v, q) {
  const T = []; v.W.near(q.cx, q.cz, 30, u => { const d = UNITS[u.t], s = v.us.get(u.id); if (!d || !s || d.tags.includes('ship')) return; const k = v.mix; T.push([s.px + (s.x - s.px) * k, s.py + (s.y - s.py) * k, (s.x - s.px) * HZ, (s.y - s.py) * HZ, d.r || .3, u.p]); }); return T;
}
// Ausweichen: Abstand zu jeder Einheit und zu ihrem Weg der nächsten 1,3 s mindestens Halbmesser + 0,6 m (einige Runden, damit es auch neben einer ganzen Kolonne passt).
// Ist der eigene Platz frei, geht es dorthin zurück; sonst bleibt das Kind auf der Seite, auf der es schon steht (läuft also nicht quer durch die Kolonne, wenn sein Spiel es
// hinüberträgt). Tempo bis 3,4 m/s, steht es schon zu nah, bis 5 m/s. a.ox/a.oz = Versatz, a.dv = Tempo, a.vx/a.vz = Richtung
// Einer Kolonne weichen alle zur selben Seite aus (a.sd2 = 1 oder -1, gewählt nach der Mitte der Kolonne, solange sie da ist): sonst schieben zwei Reihen ein Kind
// dazwischen hin und her, oder es läuft vor der Spitze her
function push(X, Z, T, side = 0) {
  let mx = 0, mz = 0, top = 0, bx = 0, bz = 0, bl = 0; for (const [ux, uz, vx, vz, r] of T) { const sx = vx * 1.3, sz = vz * 1.3, l2 = sx * sx + sz * sz, k = l2 > 1e-4 ? clamp(((X - ux) * sx + (Z - uz) * sz) / l2, 0, 1) : 0; let dx = X - ux - sx * k, dz = Z - uz - sz * k; const d = Math.hypot(dx, dz), e = r + .6 - d; if (e <= 0) continue; top = Math.max(top, e);
    if (side && l2 > .1) { const l = Math.sqrt(l2), nx = -sz / l * side, nz = sx / l * side, w = r + .62 - (dx * nx + dz * nz); if (w > bl) { bl = w; bx = nx * w; bz = nz * w; } continue; }
    if (d > 1e-3) { dx /= d; dz /= d; } else { const l = Math.hypot(vx, vz); if (l > 1e-3) { dx = -vz / l; dz = vx / l; } else { dx = 1; dz = 0; } } mx += dx * (e + .02); mz += dz * (e + .02); }
  return [mx + bx, mz + bz, top];
}
// Seite der Kolonne, auf der (x, z) liegt: quer zu ihrer mittleren Richtung, gemessen an ihrer Mitte; 0 = niemand marschiert
function sideOf(x, z, T) { let n = 0, cx = 0, cz = 0, vx = 0, vz = 0; for (const t of T) if (Math.hypot(t[2], t[3]) > .25) { n++; cx += t[0]; cz += t[1]; vx += t[2]; vz += t[3]; } return n ? ((z - cz / n) * vx - (x - cx / n) * vz < 0 ? -1 : 1) : 0; }
export function dodge(a, x, z, T, dt) {
  const ox = a.ox || 0, oz = a.oz || 0; let tx = 0, tz = 0; if (T.length && push(x, z, T)[2] > 0) { a.sd2 ||= sideOf(x + ox, z + oz, T); tx = ox; tz = oz; for (let it = 0; it < 6; it++) { const [mx, mz, e] = push(x + tx, z + tz, T, a.sd2); if (!e) break; tx += mx; tz += mz; } }
  else if (T.length && Math.hypot(ox, oz) > .05 && [0, .25, .5, .75].some(k => push(x + ox * (1 - k), z + oz * (1 - k), T)[2] > 0)) { a.sd2 ||= sideOf(x + ox, z + oz, T); tx = ox; tz = oz; for (let it = 0; it < 6; it++) { const [mx, mz, e] = push(x + tx, z + tz, T, a.sd2); if (!e) break; tx += mx; tz += mz; } }      // der eigene Platz ist frei, der Weg dorthin nicht: bei den Truppen warten, statt zwischen ihnen durchzulaufen
  else if (!ox && !oz || Math.hypot(ox, oz) < .05) a.sd2 = 0;
  const l = Math.hypot(tx, tz); if (l > 5) { tx *= 5 / l; tz *= 5 / l; } const ex = tx - ox, ez = tz - oz, el = Math.hypot(ex, ez), st = Math.min(el, dt * (T.length && push(x + ox, z + oz, T)[2] > .35 ? 5 : 3.4));
  a.dv = dt > 0 ? lerp(a.dv || 0, st / dt, Math.min(1, dt * 10)) : 0; if (el > 1e-4) { a.ox = ox + ex / el * st; a.oz = oz + ez / el * st; a.vx = ex; a.vz = ez; } return [x + (a.ox || 0), z + (a.oz || 0)];
}
// Blick zur nächsten Einheit (zum Nachschauen), sonst wie bisher
function look(T, x, z, f) { let b = 1e9; for (const [ux, uz] of T) { const d = Math.hypot(ux - x, uz - z); if (d < b && d < 8) { b = d; f = Math.atan2(ux - x, uz - z); } } return f; }
// Flucht vor Feinden: ins nächste Haus oder die Halle, deren Tür nicht bei einem Feind liegt, im Laufschritt (3,2 m/s); an der Tür ist das Kind drinnen (e = 0).
// Sind die Feinde fort, kommt es wie gewohnt aus seiner Haustür wieder heraus
function flee(v, L, q, a, dt, on, col) {
  if (!(a.e > 0)) { a.run = null; return; } if (!a.run) { const R = refuge(v, q, a.x, a.z); if (!R) { a.e = 0; return; } a.run = { x: R[0], z: R[1] }; }
  const dx = a.run.x - a.x, dz = a.run.z - a.z, d = Math.hypot(dx, dz); if (d < .08) { a.e = 0; a.run = null; a.ox = a.oz = 0; return; } const st = Math.min(d, dt * 3.2); a.x += dx / d * st; a.z += dz / d * st; a.a = turn(a.a, Math.atan2(dx, dz), dt * 10); a.cp += dt * 3.2 * 5;
  if (!show(v, a, on)) return; if (L.probe) L.kxz.push([a.x, a.z, 3]); const sw = Math.sin(a.cp); J.fill(0); J[2] = sw * 1.05; J[3] = -sw * 1.05; J[0] = -sw * .9 - .3; J[1] = sw * .9 - .3; body(v, a.m, a.x, a.z, a.a, .22, Math.abs(Math.cos(a.cp)) * .04, col, a.sd); L.kids++;
}
function refuge(v, q, x, z) {
  const W = v.W, own = W.occ[W.pf.cell(x, z)], T = q.thr || []; let best = null, bs = 1e9;
  for (const b of [...q.houses, q.hall].filter(Boolean)) { const dx = x - b.cx, dz = z - b.cy, hw = b.w * C / 2, hh = b.h * C / 2, k = Math.min(hw / (Math.abs(dx) || 1e-6), hh / (Math.abs(dz) || 1e-6)), l = Math.hypot(dx, dz) || 1, X = b.cx + dx * Math.min(1, k) + dx / l * .15, Z = b.cy + dz * Math.min(1, k) + dz / l * .15, d = Math.hypot(X - x, Z - z);
    if (d > 40 || T.some(([ux, uz, , , , p]) => W.foe(q.p, p) && Math.hypot(ux - X, uz - Z) < 2.5)) continue; const s = d + (way(W, X, Z, x, z, own) ? 0 : 6); if (s < bs) { bs = s; best = [X, Z]; } }
  return best;
}
// Platz eines Kindes im Ballkreis
function spot(s, j, n) { const f = s.a + j * TAU / n + (n === 2 ? 0 : .3); return [s.x + Math.sin(f) * 1.05, s.z + Math.cos(f) * 1.05]; }
// Reifen vor dem Kind, rollt mit, der Stock reicht von der Hand zur Nabe
function hoop(v, M0, x, z, face, u, col) {
  if (!LIB.t_hoop) return; const hx = x + Math.sin(face) * .34 + Math.cos(face) * .1, hz = z + Math.cos(face) * .34 - Math.sin(face) * .1, y = v.fx.gy(hx, hz); J.fill(0);
  M2.compose(V.set(hx, y, hz), Q.setFromEuler(E.set(0, face, -.08, 'YXZ')), S.setScalar(1)).multiply(M3.makeTranslation(0, .14, 0)).multiply(M3.makeRotationX(u * 1.25 / .14)).multiply(M3.makeTranslation(0, -.14, 0)); v.put('t_hoop', M2, col, 0, 0, 2);
  if (!LIB.t_hstick) return; const a = -.95; V.set(KSH[0], KSH[1] - Math.cos(a) * KARM, -Math.sin(a) * KARM).applyMatrix4(M0); V2.set(hx, y + .14, hz).sub(V); const d = V2.length(); if (d < .05) return; Q.setFromUnitVectors(UP, V2.normalize()); M2.compose(V, Q, S.set(1, d / .25, 1)); v.put('t_hstick', M2, col, 0, 0, 3);
}
// Glühwürmchen: nachts, nur nah an der Kamera, über freiem Land, blinken einzeln auf
function flies(v, L, on, cap) {
  const W = v.W, N = v.light.night, fx = v.fx, t = fx.t; if (N < .55 || v.zoom > 26 || baseLook(W.cfg.look) === 2 || W.rain) return; const k0 = sm(.55, .78, N), cx = v.tx, cz = v.tz;
  if (!L.fc || Math.hypot(L.fc[0] - cx, L.fc[1] - cz) > 6) { L.fc = [cx, cz]; L.ff = []; const r = Math.min(16, v.zoom * .75); for (let i = 0; i < 90 && L.ff.length < cap.fly; i++) { const x = cx + fx.r(-r, r), z = cz + fx.r(-r, r), c = W.pf.cell(x, z); if (W.ter[c] || W.occ[c] || (W.res[c] && W.res[c] !== 1)) continue; L.ff.push({ x, z, h: fx.r(.25, 1.1), p: fx.r(0, TAU), s: fx.r(.7, 1.3) }); } }
  const calm = v.o.calm; for (const f of L.ff) {
    const m = calm ? .3 : 1, x = f.x + Math.sin(t * .31 * f.s * m + f.p) * .9 + Math.sin(t * .83 * f.s * m + f.p * 2) * .25, z = f.z + Math.cos(t * .27 * f.s * m + f.p * 1.3) * .9 + Math.cos(t * .71 * f.s * m + f.p) * .25; if (!on(x, z) || !v.sees(x, z)) continue;
    const b = calm ? .55 + Math.sin(t * .6 + f.p) * .25 : sm(.35, 1, Math.sin(t * (.9 + f.s * .6) + f.p * 3)), k = b * k0; if (k < .03) continue; const y = fx.gy(x, z) + f.h + Math.sin(t * .9 * m + f.p) * .15;
    fx.put(x, y, z, .055, [.85, 1, .45], .95 * k, 0, TILE.dot, -1, 1); fx.put(x, y, z, .24, [.55, .85, .3], .22 * k, 0, TILE.dot, -1, 1); L.flies++;
  }
}
