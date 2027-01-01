// Eis auf der Karte „Eissee“: Bei Tauwetter reißen einige Stellen, brechen weg und frieren später wieder zu. Ohne DOM, überall bitgleich. Alles hier läuft nur, wenn die Karte Eis hat (M.ex.ice).
// Regel: WARN Sekunden vorher erscheinen Risse. Ab dann betritt niemand diese Stellen mehr, und wer dort steht, geht von selbst herunter. Wer trotzdem noch im Wasser landet, verliert ein Viertel seines Lebens und schwimmt langsam ans Ufer. Niemand geht unter.
// Die Stellen liegen für alle Völker gleich, und der See bleibt immer begehbar: Jede Lösung, die ein Ufer oder die Insel abschneidet, wird verworfen.
//   W.ice  { n: wievieltes Tauwetter, t0 Risse, t1 Bruch, t2 wieder fest (Takte), st 0 fest · 1 Risse · 2 offen, L: [Zellen], S: [[x, y, Radius]] }     W.thin  1 = gerissen oder offen (gesperrt)
import { C } from './data.js'; import { hash, noise, dist, clamp, sin, cos, TAU } from './num.js'; import { hardy } from './w3b.js';
const HZ = 10; export const THAW = { first: 210, warn: 25, open: 60, pause: 150, hurt: .25 };
const seedOf = W => (W.cfg.seed | 0) ^ 0x2f6b1a;
export function iceInit(W) { if (!W.M.ex?.ice) return; W.thin = new Uint8Array(W.N * W.N); W.ice = { n: 0, t0: THAW.first * HZ, t1: 0, t2: 0, st: 0, L: [], S: [] }; }
export function iceLoad(W, s) { if (!W.ice || !s) return; W.ice = s; if (s.st) shut(W); }
export function iceSum(W, m) { if (!W.ice) return; const I = W.ice; m(I.n * 4 + I.st); m(I.L.length); m(I.L[0] || 0); }
const shut = W => { for (const c of W.ice.L) { W.thin[c] = 1; if (!W.deck[c]) W.pf.block[c] = 1; } };
// Wie viele begehbare Zellen hängen am ersten Startplatz (ohne die gesperrten)? Bäume und Vorkommen sperren, Gebäude nicht
function reach(W, off) { const N = W.N, on = new Uint8Array(N * N), ok = c => !off[c] && (W.deck[c] || W.ter[c] === 0 || W.ter[c] === 2) && !(W.res[c] && W.res[c] !== 5), q = [W.P[0].base[1] * N + W.P[0].base[0]]; on[q[0]] = 1; for (let h = 0; h < q.length; h++) for (const d of [1, -1, N, -N]) { const j = q[h] + d; if (j >= 0 && j < N * N && !on[j] && ok(j)) { on[j] = 1; q.push(j); } } return [on, q.length]; }
function choose(W) {
  const N = W.N, { rl, ri, ice } = W.M.ex, n = W.P.length, K = n < 3 ? n * 2 : n, s = seedOf(W) + W.ice.n * 131, mid = N / 2, none = new Uint8Array(N * N), [on0, n0] = reach(W, none);
  for (let k = 0; k < 14; k++) {
    const a0 = hash(k, 1, s) * TAU, big = clamp((rl - ri) * (.3 + hash(k, 2, s) * .1), 2.8, 8.5) * (k > 6 ? .75 : 1), r = ri + big * .72 + 1.6 + hash(k, 3, s) * Math.max(0, rl - ri - big * 1.6 - 2), off = new Uint8Array(N * N), S = [], L = [];
    for (let i = 0; i < K; i++) { const a = a0 + i / K * TAU, x = mid + cos(a) * r, y = mid + sin(a) * r; S.push([x, y, big]); for (let j = Math.floor(y - big - 1); j <= y + big + 1; j++) for (let q = Math.floor(x - big - 1); q <= x + big + 1; q++) { const c = j * N + q; if (c >= 0 && c < N * N && ice[c] && !W.deck[c] && !off[c] && dist(q + .5, j + .5, x, y) < big * (.78 + noise(q / 2.6, j / 2.6, s) * .4)) { off[c] = 1; L.push(c); } } }
    if (L.length < K * 6) continue; const [on, m] = reach(W, off), gone = L.reduce((v, c) => v + on0[c], 0); if (n0 - gone - m > K * 5) continue; let good = true; const more = []; for (let c = 0; c < N * N && good; c++) if (on0[c] && !on[c] && !off[c]) { if (ice[c]) more.push(c); else good = false; } if (!good) continue;      // kleine Reste aus Eis brechen mit weg, Land wird nie abgeschnitten
    for (const c of more) L.push(c); L.sort((a, b) => a - b); return [L, S];
  } return null;
}
export function iceTick(W) {
  const I = W.ice; if (!I || W.t % HZ) return;
  if (!I.st && W.t >= I.t0) { const q = choose(W); if (!q) { I.n++; I.t0 = W.t + 20 * HZ; return; } [I.L, I.S] = q; I.st = 1; I.t1 = W.t + THAW.warn * HZ; I.t2 = I.t1 + THAW.open * HZ; shut(W); W.pf.ver++; W._regions(); const [x, y] = I.S[0]; W.E.cur.push({ k: 'thaw', x: x * C, y: y * C, t0: I.t1, t1: I.t2, st: 0 }); W.ev.push(['event', 'thaw', 0, x * C, y * C, -1, THAW.warn]); W.ev.push(['ice', 0]); return; }
  if (I.st === 1 && W.t >= I.t1) { I.st = 2; W.ev.push(['ice', 1]); for (const u of W.U) if (wet(W, u)) { u.hp = Math.max(1, u.hp - W.P[u.p].st[u.t].hp * THAW.hurt); W.ev.push(['splash', u.x, u.y]); } }
  if (I.st === 2) { if (W.t >= I.t2) { for (const c of I.L) { W.thin[c] = 0; if (!W.deck[c]) W.pf.block[c] = 0; } I.L = []; I.S = []; I.st = 0; I.n++; I.t0 = W.t + THAW.pause * HZ; W.pf.ver++; W._regions(); W.ev.push(['ice', 2]); } else for (const u of W.U) if (wet(W, u) && !hardy(W, u)) u.slow = Math.max(u.slow || 0, W.t + HZ + 2); }
}
const wet = (W, u) => { if (u.dead || u.in || u.on || u.air || W.ship(u) || W.swims(u)) return false; const c = W.pf.cell(u.x, u.y); return !!W.thin[c] && !W.deck[c]; };
