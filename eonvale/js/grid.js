// Raster des Tals: Wohin darf welches Gebäude, wer steht wo, wie läuft man. Ohne Grafik; sim.js prüft damit, scene.js zeigt damit an.
import MAP from './map.js';
export { MAP };
export const { C, W, H, X0, Z0 } = MAP;
// Grundfläche in Zellen (ungedreht) und Platzregel; je Typ höchstens n Stück
export const PLOT = { home: { s: [2, 2], n: 8 }, food: { s: [3, 3], n: 1 }, wood: { s: [3, 2], n: 1 }, stone: { s: [3, 2], n: 1 }, know: { s: [2, 2], n: 1 }, tower: { s: [2, 2], n: 3 }, mill: { s: [2, 2], n: 1 }, bakery: { s: [2, 2], n: 1 }, mine: { s: [3, 2], n: 1 }, smith: { s: [2, 2], n: 1 }, saw: { s: [3, 2], n: 1 }, arms: { s: [2, 2], n: 1 }, store: { s: [3, 2], n: 3 } };
export const kind = (i, j) => (i >= 0 && j >= 0 && i < W && j < H ? MAP.rows[j][i] : 'x');
export const cellOf = (x, z) => [Math.floor((x - X0) / C), Math.floor((z - Z0) / C)];
export const center = (i, j) => [X0 + (i + .5) * C, Z0 + (j + .5) * C];
export const dims = (t, r) => (r % 2 ? [PLOT[t].s[1], PLOT[t].s[0]] : PLOT[t].s);
export const mid = b => { const [w, h] = dims(b.t, b.r); return [X0 + (b.x + w / 2) * C, Z0 + (b.y + h / 2) * C]; };
export function cells(b) { const [w, h] = dims(b.t, b.r), o = []; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) o.push([b.x + i, b.y + j]); return o; }
// Tür: Zelle vor der Vorderseite (r = 0 schaut nach unten zur Kamera, dann im Uhrzeigersinn von oben gesehen gegen die Drehung der Szene)
export const DIR = [[0, 1], [1, 0], [0, -1], [-1, 0]];
export function door(b) { const [w, h] = dims(b.t, b.r), [dx, dy] = DIR[b.r]; return [dx > 0 ? b.x + w : dx < 0 ? b.x - 1 : b.x + (w >> 1), dy > 0 ? b.y + h : dy < 0 ? b.y - 1 : b.y + (h >> 1)]; }
export function taken(S, skip) { const o = new Map(); for (const b of S.b) if (b.id !== skip) for (const [i, j] of cells(b)) o.set(j * W + i, b); return o; }
const PC = cellOf(...MAP.plaza);
// ---------- Gebiet ----------
// Das Tal besteht aus sechs Gebieten, getrennt durch Fluss, Bach und Hänge. Bauen darf man nur auf eigenem Land; ein Vorposten (post = Zelle) nimmt das nächste dazu.
// adj = von dort aus erreichbar, mon = Bauwerk dieses Zeitalters steht hier
export const SECT = [{ k: 'home', adj: [1, 2, 3, 4, 5] }, { k: 'rocks', adj: [0, 2], post: [4, 10] }, { k: 'north', adj: [0, 1], post: [18, 3], mon: 1 }, { k: 'circle', adj: [0, 4], post: [25, 4], mon: 0 }, { k: 'lake', adj: [0, 3], post: [31, 12] }, { k: 'south', adj: [0], post: [14, 19], mon: 2 }];
const RIVER = MAP.rows.map(r => { const i = [...r].findIndex((c, n) => n > 17 && (c === 'w' || c === 'b')); return i < 0 ? 22 : i + 1; }), BROOK = Array.from({ length: W }, (_, i) => Math.floor(((MAP.brook[i] ?? 8) - Z0) / C));
export const sector = (i, j) => (i >= RIVER[Math.min(H - 1, Math.max(0, j))] ? (j < 8 ? 3 : 4) : j > BROOK[Math.min(W - 1, Math.max(0, i))] ? 5 : j < 5 ? 2 : i < (j > 12 ? 5 : 6) ? 1 : 0);
export const owns = (S, i, j) => !S.land || S.land.includes(sector(i, j));
const POST = new Set(SECT.filter(s => s.post).map(s => s.post[1] * W + s.post[0]));
function count(b, kinds, d) { const [w, h] = dims(b.t, b.r); let n = 0; for (let j = b.y - d; j < b.y + h + d; j++) for (let i = b.x - d; i < b.x + w + d; i++) if (kinds.includes(kind(i, j))) n++; return n; }
const gap = (a, b) => { const [w, h] = dims(a.t, a.r), [w2, h2] = dims(b.t, b.r); return Math.max(b.x - a.x - w, a.x - b.x - w2, b.y - a.y - h, a.y - b.y - h2) + 1; };     // 1 = Wand an Wand
const near = (S, b, t, d) => S.b.some(o => o.t === t && o.id !== b.id && gap(b, o) <= d);
// Vier Gassen vom Dorfplatz nach außen bleiben immer frei, sonst mauern Häuser ihn ein
const LANES = new Set([...[11, 12, 13, 14, 19, 20, 21].map(i => 12 * W + i), ...[7, 8, 9, 10, 14, 15].map(j => j * W + 17)]);
// ---------- Türen und Wege bleiben frei ----------
// Vom Dorfplatz aus muss jede Tür zu Fuß erreichbar bleiben, ohne durch Häuser zu laufen. Was schon vorher zugebaut war (alte Stände), zählt nicht.
const open = (i, j, occ) => i >= 0 && j >= 0 && i < W && j < H && kind(i, j) in COST && !occ.has(j * W + i);
function flood(occ, more) {
  const R = new Uint8Array(W * H), Q = [PC[1] * W + PC[0]], ok = (i, j) => open(i, j, occ) && !more?.has(j * W + i); R[Q[0]] = 1;
  while (Q.length) { const c = Q.pop(), i = c % W, j = c / W | 0; for (let a = 0; a < 4; a++) { const u = i + [1, -1, 0, 0][a], v = j + [0, 0, 1, -1][a], n = v * W + u; if (!ok(u, v) || R[n] || (a < 2 && (kind(u, v) === 'k' || kind(i, j) === 'k'))) continue; R[n] = 1; Q.push(n); } } return R;
}
const REACH = new WeakMap(), reach = occ => { let r = REACH.get(occ); if (!r) REACH.set(occ, r = flood(occ)); return r; };
function shuts(S, b, occ) {
  const mine = new Set(cells(b).map(([i, j]) => j * W + i)); for (const n of mine) if (LANES.has(n)) return 'blocks'; const d = door(b), base = reach(occ), dn = d[1] * W + d[0]; if (!open(...d, occ)) return 'door'; const D = S.b.filter(o => o.id !== b.id).map(o => door(o)).filter(([i, j]) => i >= 0 && j >= 0 && i < W && j < H).map(([i, j]) => j * W + i).filter(n => base[n]); if (D.some(n => mine.has(n))) return 'blocks';
  // Nur wenn der Rand um das neue Haus in mehrere freie Stücke zerfällt, kann es einen Weg abschneiden
  const [w, h] = dims(b.t, b.r), ring = []; for (let i = -1; i <= w; i++) ring.push([i, -1]); for (let j = 0; j <= h; j++) ring.push([w, j]); for (let i = w - 1; i >= -1; i--) ring.push([i, h]); for (let j = h - 1; j >= 0; j--) ring.push([-1, j]); const f = ring.map(([i, j]) => open(b.x + i, b.y + j, occ) && kind(b.x + i, b.y + j) !== 'k'), runs = f.filter((v, k) => v && !f[(k + f.length - 1) % f.length]).length; if (runs < 2 && !ring.some(([i, j]) => kind(b.x + i, b.y + j) === 'k')) return base[dn] ? null : 'door';
  const now = flood(occ, mine); return !now[dn] ? 'door' : D.some(n => !now[n]) || (base[at(monCell(S.age || 0))] && !now[at(monCell(S.age || 0))]) ? 'blocks' : null;
}
// null = passt, sonst der Grund (Schlüssel place.<grund> in lang.js). Gründe am Boden zuerst, dann die Regel des Gebäudes.
export const check = (S, b, occ = taken(S, b.id)) => rule(S, b, occ) || shuts(S, b, occ);
function rule(S, b, occ) {
  const ground = b.t === 'wood' ? '.sT' : '.s'; for (const [i, j] of cells(b)) { const k = kind(i, j); if (!ground.includes(k)) return k === 'w' || k === 'k' ? 'water' : k === 'T' ? 'tree' : k === 'r' || k === 'o' ? 'rock' : k === 'p' || k === 'b' ? 'reserved' : 'hill'; if (!owns(S, i, j)) return 'land'; if (occ.has(j * W + i)) return 'taken'; if (POST.has(j * W + i)) return 'post'; }
  switch (b.t) {
    case 'home': { const [w, h] = dims(b.t, b.r), d = Math.max(Math.abs(b.x + w / 2 - PC[0] - .5), Math.abs(b.y + h / 2 - PC[1] - .5)); return d <= 6 || near(S, b, 'home', 3) || near(S, b, 'store', 4) ? null : 'village'; }
    case 'food': return cells(b).filter(([i, j]) => kind(i, j) === 's').length >= 5 ? null : 'soil';
    case 'wood': return count(b, 'T', 1) >= 4 ? null : 'forest';
    case 'stone': return count(b, 'r', 1) >= 1 ? null : 'stones';
    case 'mine': return count(b, 'o', 2) >= 1 ? null : 'ore';
    case 'smith': return count(b, 'wk', 2) >= 2 ? null : 'nearwater';
    case 'saw': return near(S, b, 'wood', 7) || near(S, b, 'store', 4) ? null : 'timber';
    case 'mill': return near(S, b, 'food', 6) ? null : 'field';
    case 'bakery': return near(S, b, 'home', 4) ? null : 'homes';
    case 'know': return ['wood', 'stone', 'smith', 'mine'].some(t => near(S, b, t, 2)) ? 'quiet' : null;
  } return null;
}
// Alle Plätze, an denen der Typ in dieser Drehung stehen könnte: Set der linken oberen Zellen
export function spots(S, t, r, skip) { const occ = taken(S, skip), o = []; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (!check(S, { t, x, y, r, id: skip }, occ)) o.push([x, y]); return o; }
// Passender Platz möglichst nah am Dorfplatz (Umrechnung alter Stände, Bot, Startbild). rnd mischt etwas Unordnung hinein.
export function auto(S, t, rnd = () => .5) {
  let best = null, bd = 1e9; for (let r = 0; r < 4; r++) for (const [x, y] of spots(S, t, r)) { const b = { t, x, y, r }, [dx, dy] = door(b), k = kind(dx, dy), [cx, cz] = mid(b); if ('wxro'.includes(k)) continue; const crowd = S.b.filter(o => gap(b, o) <= 1 && !(t === 'home' && o.t === 'home')).length, far = t === 'store' ? S.b.filter(o => 'food wood stone mine'.includes(o.t)).reduce((a, o) => a + Math.hypot(...mid(o).map((v, n) => v - [cx, cz][n])), 0) * .5 + Math.max(0, 9 - Math.hypot(cx - MAP.plaza[0], cz - MAP.plaza[1])) * 2 + count(b, 'ro', 3) * 4 + crowd * 3 : 0; const d = far + Math.hypot(cx - MAP.plaza[0], cz - MAP.plaza[1]) + Math.hypot(...center(dx, dy).map((v, i) => v - MAP.plaza[i])) * .35 + crowd * 1.6 + (t === 'mine' ? 0 : count(b, 'o', 3) * 5) + rnd() * 1.5;      // Plätze am Erz bleiben für die Mine frei
    if (d < bd) { bd = d; best = b; } } return best;
}
// ---------- Laufen ----------
// Über den Bach geht es nur gerade hinüber (dort liegt dann ein Steg)
const COST = { '.': 1, s: 1.15, T: 1.5, p: 1, b: .8, k: 4 };
export const walkable = (i, j) => kind(i, j) in COST;
// Entfernungsfeld zu einem oder mehreren Zielen (Dijkstra). block: Gebäude sind Hindernisse (Zielzellen ausgenommen)
export function field(S, goals, extra) {
  const N = W * H, D = new Float64Array(N).fill(1e9), occ = taken(S), Q = []; for (const [i, j] of goals) if (i >= 0 && j >= 0 && i < W && j < H) { D[j * W + i] = 0; Q.push([0, j * W + i]); }
  while (Q.length) {
    let m = 0; for (let k = 1; k < Q.length; k++) if (Q[k][0] < Q[m][0]) m = k; const [d, c] = Q[m]; Q[m] = Q.at(-1); Q.pop(); if (d > D[c]) continue; const i = c % W, j = c / W | 0;
    for (let a = 0; a < 8; a++) { const u = i + [1, -1, 0, 0, 1, 1, -1, -1][a], v = j + [0, 0, 1, -1, 1, -1, 1, -1][a]; if (!walkable(u, v) || (u !== i && (kind(u, v) === 'k' || kind(i, j) === 'k'))) continue; if (a > 3 && (!walkable(u, j) || !walkable(i, v) || occ.has(j * W + u) || occ.has(v * W + i))) continue; const n = v * W + u, e = d + (COST[kind(u, v)] + (occ.has(n) ? 9 : 0)) * (a > 3 ? 1.414 : 1) * (extra?.(n) ?? 1); if (e < D[n]) { D[n] = e; Q.push([e, n]); } }
  } return D;
}
export function down(D, i, j) { let b = null, bd = D[j * W + i] ?? 1e9; for (let a = 0; a < 8; a++) { const u = i + [1, -1, 0, 0, 1, 1, -1, -1][a], v = j + [0, 0, 1, -1, 1, -1, 1, -1][a]; if (u < 0 || v < 0 || u >= W || v >= H || (u !== i && (kind(u, v) === 'k' || kind(i, j) === 'k'))) continue; if (a > 3 && (!walkable(u, j) || !walkable(i, v))) continue; const d = D[v * W + u]; if (d < bd - 1e-4) { bd = d; b = [u, v]; } } return b; }
export function path(D, i, j, max = 90) { const o = [[i, j]]; while (max-- > 0) { const n = down(D, i, j); if (!n) break; o.push(n); [i, j] = n; } return o; }

// ---------- Wege und Lager ----------
// Trampelpfade entstehen von selbst (von jeder Tür zum nächsten Lager), Steinstraßen (S.road, Zellnummern) bauen die Spieler: dort geht es doppelt so schnell und mit Handkarren.
// Orte für Träger: 0 = Dorfplatz (immer ein Lager), sonst Gebäude-Id, -1 = Bauwerk, -2 = Vorposten, der gerade entsteht
const NET = new WeakMap(), ROAD = .5, TRAIL = .8, at = ([i, j]) => j * W + i;
export const stores = S => [0, ...S.b.filter(b => b.t === 'store' && !b.d && !(b.c && !b.c.up)).map(b => b.id)];
export const monCell = age => { const m = MAP.mon[age]; return cellOf(m[0] + (age ? .1 : -2.6), m[1] + (age === 2 ? -3.9 : 3.6)); };
export function hub(S, id) { if (id === -1) return monCell(S.age); if (id === -2 && S.claim) return SECT[S.claim.s].post; const b = id > 0 && S.b.find(b => b.id === id); return b ? door(b) : PC; }
export const netKey = S => [S.run, S.bv, S.b.length, S.road?.length, S.age, S.claim?.s, S.mon?.paid || S.mon?.done, S.land?.length].join('.');      // ändert sich, sobald sich Wege ändern können
export function net(S) {
  const k = netKey(S); let m = NET.get(S); if (m?.k === k) return m; NET.set(S, m = { k, F: new Map(), P: new Map(), road: new Set(S.road), trail: new Set(), list: [] });
  const ex = n => (m.road.has(n) ? ROAD : 1), st = stores(S), all = field(S, st.map(i => hub(S, i)), ex), home = field(S, [PC], ex), add = (D, c, b) => { if (D[at(c)] > 1e8) return; const cs = path(D, ...c); m.list.push({ cs, b }); for (const q of cs) m.trail.add(at(q)); };
  for (const b of S.b) add(b.t === 'store' ? home : all, door(b), b); if (S.mon?.paid || S.mon?.done) add(all, monCell(S.age), null); if (S.claim) add(home, SECT[S.claim.s].post, null); for (const s of S.land || []) if (SECT[s].post) add(home, SECT[s].post, null); return m;
}
// Entfernungsfeld zu einer Zelle mit Wegekosten; gilt, bis sich die Bebauung ändert
export function fieldTo(S, c) { const m = net(S), k = at(c); let D = m.F.get(k); if (!D) m.F.set(k, D = field(S, [c], n => (m.road.has(n) ? ROAD : m.trail.has(n) ? TRAIL : 1))); return D; }
// Laufweg von Ort a nach Ort b: { p: Zellen, d: Länge (Straße zählt halb), s: Anteil Steinstraße }
export function way(S, a, b) {
  const m = net(S), A = hub(S, a), B = hub(S, b), k = at(A) + '.' + at(B); let w = m.P.get(k); if (w) return w; const p = path(fieldTo(S, B), ...A); let d = 0, on = 0;
  p.forEach((c, i) => { const n = at(c), r = m.road.has(n) || 'bp'.includes(kind(...c)); on += r; if (i) d += (p[i - 1][0] !== c[0] && p[i - 1][1] !== c[1] ? 1.414 : 1) * (m.road.has(n) ? ROAD : m.trail.has(n) ? TRAIL : 1); }); m.P.set(k, w = { p, d: Math.max(.5, d), s: on / p.length }); return w;
}
export const dist = (S, a, b) => way(S, a, b).d;
export const nearStore = (S, id) => stores(S).filter(s => s !== id).reduce((a, s) => { const d = dist(S, id, s); return d < a[1] ? [s, d] : a; }, [0, 1e9])[0];
// Zellen für eine neue Steinstraße von Zelle a nach Zelle b: günstigster Weg, vorhandene Wege werden bevorzugt, Gebäude umgangen
export function paveable(S, i, j, occ = taken(S)) { return walkable(i, j) && !'bp'.includes(kind(i, j)) && owns(S, i, j) && !occ.has(j * W + i); }
export function roadPath(S, a, b) { const m = net(S), occ = taken(S), D = field(S, [b], n => (m.road.has(n) ? ROAD : !paveable(S, n % W, n / W | 0, occ) ? ('bp'.includes(kind(n % W, n / W | 0)) ? ROAD : 9) : m.trail.has(n) ? TRAIL : 1)); if (D[at(a)] > 1e8) return []; return path(D, ...a).filter(c => paveable(S, ...c, occ) && !m.road.has(at(c))); }
