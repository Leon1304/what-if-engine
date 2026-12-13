// Raster des Tals: Wohin darf welches Gebäude, wer steht wo, wie läuft man. Ohne Grafik; sim.js prüft damit, scene.js zeigt damit an.
import MAP from './map.js';
export { MAP };
export const { C, W, H, X0, Z0 } = MAP;
// Grundfläche in Zellen (ungedreht) und Platzregel; je Typ höchstens n Stück
export const PLOT = { home: { s: [2, 2], n: 8 }, food: { s: [3, 3], n: 1 }, wood: { s: [3, 2], n: 1 }, stone: { s: [3, 2], n: 1 }, know: { s: [2, 2], n: 1 }, tower: { s: [2, 2], n: 3 }, mill: { s: [2, 2], n: 1 }, bakery: { s: [2, 2], n: 1 }, mine: { s: [3, 2], n: 1 }, smith: { s: [2, 2], n: 1 } };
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
function count(b, kinds, d) { const [w, h] = dims(b.t, b.r); let n = 0; for (let j = b.y - d; j < b.y + h + d; j++) for (let i = b.x - d; i < b.x + w + d; i++) if (kinds.includes(kind(i, j))) n++; return n; }
const gap = (a, b) => { const [w, h] = dims(a.t, a.r), [w2, h2] = dims(b.t, b.r); return Math.max(b.x - a.x - w, a.x - b.x - w2, b.y - a.y - h, a.y - b.y - h2) + 1; };     // 1 = Wand an Wand
const near = (S, b, t, d) => S.b.some(o => o.t === t && o.id !== b.id && gap(b, o) <= d);
// null = passt, sonst der Grund (Schlüssel place.<grund> in lang.js). Gründe am Boden zuerst, dann die Regel des Gebäudes.
export function check(S, b, occ = taken(S, b.id)) {
  const ground = b.t === 'wood' ? '.sT' : '.s'; for (const [i, j] of cells(b)) { const k = kind(i, j); if (!ground.includes(k)) return k === 'w' || k === 'k' ? 'water' : k === 'T' ? 'tree' : k === 'r' || k === 'o' ? 'rock' : k === 'p' || k === 'b' ? 'reserved' : 'hill'; if (occ.has(j * W + i)) return 'taken'; }
  switch (b.t) {
    case 'home': { const [w, h] = dims(b.t, b.r), d = Math.max(Math.abs(b.x + w / 2 - PC[0] - .5), Math.abs(b.y + h / 2 - PC[1] - .5)); return d <= 6 || near(S, b, 'home', 3) ? null : 'village'; }
    case 'food': return cells(b).filter(([i, j]) => kind(i, j) === 's').length >= 5 ? null : 'soil';
    case 'wood': return count(b, 'T', 1) >= 4 ? null : 'forest';
    case 'stone': return count(b, 'r', 1) >= 1 ? null : 'stones';
    case 'mine': return count(b, 'o', 1) >= 1 ? null : 'ore';
    case 'smith': return count(b, 'wk', 2) >= 2 ? null : 'nearwater';
    case 'mill': return near(S, b, 'food', 6) ? null : 'field';
    case 'bakery': return near(S, b, 'home', 4) ? null : 'homes';
    case 'know': return ['wood', 'stone', 'smith', 'mine'].some(t => near(S, b, t, 2)) ? 'quiet' : null;
  } return null;
}
// Alle Plätze, an denen der Typ in dieser Drehung stehen könnte: Set der linken oberen Zellen
export function spots(S, t, r, skip) { const occ = taken(S, skip), o = []; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (!check(S, { t, x, y, r, id: skip }, occ)) o.push([x, y]); return o; }
// Passender Platz möglichst nah am Dorfplatz (Umrechnung alter Stände, Bot, Startbild). rnd mischt etwas Unordnung hinein.
export function auto(S, t, rnd = () => .5) {
  let best = null, bd = 1e9; for (let r = 0; r < 4; r++) for (const [x, y] of spots(S, t, r)) { const b = { t, x, y, r }, [dx, dy] = door(b), k = kind(dx, dy), [cx, cz] = mid(b); if ('wxro'.includes(k)) continue; const crowd = S.b.filter(o => gap(b, o) <= 1).length; const d = Math.hypot(cx - MAP.plaza[0], cz - MAP.plaza[1]) + Math.hypot(...center(dx, dy).map((v, i) => v - MAP.plaza[i])) * .35 + crowd * 1.6 + rnd() * 1.5; if (d < bd) { bd = d; best = b; } } return best;
}
// ---------- Laufen ----------
// Über den Bach geht es nur gerade hinüber (dort liegt dann ein Steg)
const COST = { '.': 1, s: 1.15, T: 1.5, p: 1, b: .8, k: 4 };
export const walkable = (i, j) => kind(i, j) in COST;
// Entfernungsfeld zu einem oder mehreren Zielen (Dijkstra). block: Gebäude sind Hindernisse (Zielzellen ausgenommen)
export function field(S, goals, extra) {
  const N = W * H, D = new Float32Array(N).fill(1e9), occ = taken(S), Q = []; for (const [i, j] of goals) if (i >= 0 && j >= 0 && i < W && j < H) { D[j * W + i] = 0; Q.push([0, j * W + i]); }
  while (Q.length) {
    let m = 0; for (let k = 1; k < Q.length; k++) if (Q[k][0] < Q[m][0]) m = k; const [d, c] = Q[m]; Q[m] = Q.at(-1); Q.pop(); if (d > D[c]) continue; const i = c % W, j = c / W | 0;
    for (let a = 0; a < 8; a++) { const u = i + [1, -1, 0, 0, 1, 1, -1, -1][a], v = j + [0, 0, 1, -1, 1, -1, 1, -1][a]; if (!walkable(u, v) || (u !== i && (kind(u, v) === 'k' || kind(i, j) === 'k'))) continue; if (a > 3 && (!walkable(u, j) || !walkable(i, v) || occ.has(j * W + u) || occ.has(v * W + i))) continue; const n = v * W + u, e = d + (COST[kind(u, v)] + (occ.has(n) ? 9 : 0)) * (a > 3 ? 1.414 : 1) * (extra?.(n) ?? 1); if (e < D[n]) { D[n] = e; Q.push([e, n]); } }
  } return D;
}
export function down(D, i, j) { let b = null, bd = D[j * W + i] ?? 1e9; for (let a = 0; a < 8; a++) { const u = i + [1, -1, 0, 0, 1, 1, -1, -1][a], v = j + [0, 0, 1, -1, 1, -1, 1, -1][a]; if (u < 0 || v < 0 || u >= W || v >= H || (u !== i && (kind(u, v) === 'k' || kind(i, j) === 'k'))) continue; if (a > 3 && (!walkable(u, j) || !walkable(i, v))) continue; const d = D[v * W + u]; if (d < bd - 1e-4) { bd = d; b = [u, v]; } } return b; }
export function path(D, i, j, max = 90) { const o = [[i, j]]; while (max-- > 0) { const n = down(D, i, j); if (!n) break; o.push(n); [i, j] = n; } return o; }
