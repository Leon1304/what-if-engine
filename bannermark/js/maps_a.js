// Vier Karten mit eigenem Gelände: Versunkene Stadt (sunken), Große Mauer (wall), Wasserfälle (falls), Eissee (ice). mapgen.js ruft nur auf, was hier steht. Ohne DOM, auf jedem Gerät gleich.
// Was über Boden, Wasser und Fels hinausgeht, steht in M.ex (nur auf diesen Karten, sonst fehlt es ganz):
//   skin  je Zelle: 1 Ruinenmauer · 2 Tempel · 3 Säule · 4 Große Mauer (alles ter 3, aber gebaut statt gewachsen)     slow  je Zelle: 1 knietiefes Wasser · 2 Geröll (Tempo SLOW)
//   lane  1 = Tor oder Bresche: Häuser haben hier keinen Platz, Mauern und Tore schon        mist  1 = Gischt: Pulver zündet schlecht, Feuer geht aus
//   ice   1 = Eis (ter 2), rl = Radius des Sees, ri = Insel        lots [x, y, dx, dy, halbe Breite, Art]  Ruinen der Stadt        wall [x, y, dx, dy, Art]  Stücke der Mauer        falls [x, y, dx, dy, halbe Breite, x unten, y unten]
import { noise, fbm, sin, cos, TAU, dist, clamp, hash } from './num.js';
export const SLOW = [1, .62, .75];                            // Tempo je Klasse von ex.slow
export const TRAIT_A = {
  sunken: { amp: 1.8, ridges: 0, lim: .55, form: 'sunken' }, wall: { amp: 2.6, ridges: 0, lim: .63, form: 'wall' },
  falls: { amp: 1.8, ridges: 0, lim: .6, form: 'falls', dry: 1, step: 1 }, ice: { amp: 2.2, ridges: 2, lim: .6, form: 'ice' },
};
// Karten, die es nur mit Anhöhen gibt
export const stepped = map => map === 'table' || !!TRAIT_A[map]?.step;
const inCut = (cuts, t, e) => cuts.some(c => Math.abs(t - c[0]) < c[1] + e);
const layer = g => new Uint8Array(g.N * g.N);
// Kleine Seen abseits von Startplätzen und Bauwerken
function ponds(g, m, r0, t = 1) { const { N, R, mid, dBase } = g; for (let i = 0, k = 0; i < m && k < 80; k++) { const x = R(14, N - 14), y = R(14, N - 14); if (dBase(x, y) < 22 || dist(x, y, mid, mid) < r0) continue; i++; for (let q = 0; q < 5; q++) g.wet(x + R(-4, 4), y + R(-3, 3), R(2.2, 3.9), t); } }
// Felsrücken, bevor ein Bauwerk darüber gesetzt wird (die Rücken aus mapgen.js kämen danach und könnten Tore verstopfen)
function rocks(g, m, r0) { const { N, R, mid, dBase, ter } = g; for (let i = 0, k = 0; i < m && k < 120; k++) { let x = R(10, N - 10), y = R(10, N - 10), a = R(0, TAU); if (dBase(x, y) < 20 || dist(x, y, mid, mid) < r0) continue; i++; const L = R(5, 9); for (let q = 0; q < L; q += .7) { x += cos(a) * .7; y += sin(a) * .7; a += R(-.22, .22); if (dBase(x, y) < 15) break; const w = 1.2 + sin(q / L * TAU / 2) * 1.1; each(g, x, y, w, (c, X, Y) => { if (dist(X, Y, x, y) < w && !ter[c]) ter[c] = 3; }); } } }
const each = (g, x, y, r, fn) => { for (let j = Math.floor(y - r - 1); j <= y + r + 1; j++) for (let i = Math.floor(x - r - 1); i <= x + r + 1; i++) if (g.inn(i, j)) fn(g.at(i, j), i + .5, j + .5); };
export const FORM_A = {
  // Rund um einen Tempelplatz liegen Ringe aus Höfen, Tempeln und Säulenhallen. Dazwischen stehen die Straßen unter Wasser
  sunken(g) {
    const { N, n, ter, at, mid, turn, seed } = g, ex = g.ex = { skin: layer(g), slow: layer(g), lots: [] }, rc = clamp(Math.min(N * .205, g.rad - 15.5), 15, 46), rp = 5.4; ponds(g, Math.round(N / 80), rc + 9); rocks(g, Math.round(N / 50), rc + 9);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const d = dist(x + .5, y + .5, mid, mid) + (noise(x / 5, y / 5, seed + 201) - .5) * 5; if (d < rc && g.dBase(x, y) > g.clr) ter[at(x, y)] = fbm(x / 7, y / 7, seed + 202, 2) > .3 ? 2 : 0; }
    g.disk(mid, mid, rp, 0); g.gold = [];
    const rings = Math.max(1, Math.floor((rc - rp - 1) / 12.5)), w = (rc - rp - 1) / rings, h = clamp(w / 2 - 1.9, 3.4, 4.6);
    for (let q = 0; q < rings; q++) {
      const r = rp + 1.2 + w * (q + .5), room = Math.floor(TAU * r / (h * 2 + 3.4)), half = n > 3 && n % 2 === 0 ? n / 2 : n, m = room >= n ? n * Math.min(3, Math.floor(room / n)) : room >= half ? half : 0, s = m / n, off = s && s < 1 ? .25 : q & 1 && s > 1 ? .5 : 0, /* halb so viele wie Völker: jedes Bauwerk genau zwischen zwei Nachbarn */ pos = i => { const a = turn + (i + off) / m * TAU; return [mid + cos(a) * r, mid + sin(a) * r, cos(a), sin(a)]; }, fits = u => { for (let i = s < 1 ? 0 : u; i < m; i += s < 1 ? 1 : s) { const p = pos(i); if (g.dBase(p[0], p[1]) < g.clr + h + .4) return false; } return true; };      // eine Art Bauwerk steht bei allen Völkern oder bei keinem
      for (let i = 0; i < m; i++) { const [x, y, dx, dy] = pos(i), u = s >= 1 ? i % s : 0, kind = q === 0 ? (u ? 1 + (u + 1) % 2 : 0) : [2, 1, 0][(u + q) % 3]; if (!fits(u)) continue; lot(g, x, y, dx, dy, h, kind); if (!kind) { g.hold(x + dx * 1.4, y + dy * 1.4, 2); g.gold.push([Math.floor(x + dx * 1.4), Math.floor(y + dy * 1.4), 2, q ? 90 : 140]); } }
    }
    // Tiefe Zisternen am Stadtrand, für alle gleich
    for (let i = 0; i < n; i++) { const a = g.at1 + i / n * TAU + .16, x = mid + cos(a) * (rc - .5), y = mid + sin(a) * (rc - .5); if (ex.lots.every(l => dist(l[0], l[1], x, y) > l[4] * 1.42 + 3.6)) { g.disk(x, y, 3.4, 2); g.disk(x, y, 2.3, 1); } }
    g.hole = rc + 1; g.hold(mid, mid, 5);
  },
  // Die Mauer läuft in jeder Lücke zwischen zwei Völkern vom Kartenrand zum runden Bollwerk in der Mitte. In jedem Arm: ein Tor nah an der Mitte, eine Bresche weiter draußen
  wall(g) {
    const { N, n, ter, at, mid, turn, seed } = g, ex = g.ex = { skin: layer(g), slow: layer(g), lane: layer(g), wall: [] }, rr = 9 + Math.max(0, n - 4) * .9 + N * .006, arms = n === 1 ? [turn + TAU / 4, turn - TAU / 4] : Array.from({ length: n }, (_, i) => g.at1 + i / n * TAU); ponds(g, Math.round(N / 60), rr + 8); rocks(g, Math.round(N / 28), rr + 6);
    const gates = n === 1 ? [turn, turn + TAU / 2] : Array.from({ length: n }, (_, i) => turn + i / n * TAU), rim = [], M = Math.round(rr * TAU * 2); for (let i = 0; i < M; i++) { const a = arms[0] + i / M * TAU; rim.push([mid + cos(a) * rr, mid + sin(a) * rr, -sin(a), cos(a), i / M * TAU * rr]); }
    const cut = gates.map(a => { let d = (a - arms[0]) % TAU; if (d < 0) d += TAU; return [d * rr, 2.3, 1]; }); track(g, rim, cut, arms.map(a => { let d = (a - arms[0]) % TAU; if (d < 0) d += TAU; return d * rr; }));
    for (const p of rim) if (inCut(cut, p[4], 1)) g.hold(p[0], p[1], 3);
    // Handelsposten stehen am Tor, reihum immer auf derselben Seite. Bei vielen Völkern an jedem zweiten Arm
    const step = n > 5 && n % 2 === 0 ? 2 : 1; g.isles = [];
    arms.forEach((a, i) => {
      const L = g.line([g.pt(a, (rr + .5) / N), g.pt(a, .27), g.pt(a, .75)], 2.4), far = N * .5 - 5, r1 = clamp(N * .17, rr + 7, 32), r2 = Math.min(N * .375, far - 5), near = r => { let b = L[0], bd = 1e9; for (const p of L) { const d = Math.abs(dist(p[0], p[1], mid, mid) - r); if (d < bd) { bd = d; b = p; } } return b; }, p1 = near(r1), p2 = near(r2), C = [[p1[4], 2.3, 1], [p2[4], 3.1, 2]];
      if (N > 150) C.push([near((r1 + r2) / 2)[4], 2.6, 2]); track(g, L, C, null); for (const p of L) if (inCut(C, p[4], 1)) g.hold(p[0], p[1], 3);
      if (i % step === 0 && g.isles.length < 5) { const q = near(r1 + 5.5); g.isles.push([q[0] - q[3] * 7, q[1] + q[2] * 7]); if (n === 1) g.isles[i] = [q[0] - cos(turn) * 7, q[1] - sin(turn) * 7]; }
    }); for (const q of [[mid, mid], ...g.isles]) g.hold(q[0], q[1], 4);
  },
  // Auf der Hochfläche in der Mitte (relief.js) entspringen Bäche, stürzen über die Felskante und laufen als Flüsse zum Kartenrand. Drüber führen Hängebrücken, oben kommt man überall zu Fuß hin
  falls(g) {
    const { N, n, mid } = g, rm = g.rm = Math.min(Math.max(15, N * .2), N * .35 - clamp(g.near * .2, 12.5, 16) - 4), step = n > 5 && n % 2 === 0 ? 2 : 1, K = n === 1 ? 2 : n / step, r0 = Math.max(6.6, K * 1.15); g.ex = { mist: layer(g), falls: [] }; g.river = new Uint8Array(N * N); g.runs = []; g.isles = [];
    for (let i = 0; i < K; i++) {
      const a = g.at1 + i / K * TAU, w = t => (t < rm - r0 - 1 ? 1.75 + Math.min(.35, t * .05) : 2.35 + Math.min(.6, (t - rm + r0) * .03)), L = g.stream([g.pt(a, r0 / N), g.pt(a, rm / N), g.pt(a, .36), g.pt(a, .78)], w, 2.6); g.runs.push([L, w]);
      const low = L.filter(p => dist(p[0], p[1], mid, mid) > rm + 5.5 && Math.min(p[0], p[1], N - p[0], N - p[1]) > 7); if (!low.length) return; g.cross.push([low, [.22, .3, .15, .4, .5, .08, .6], 12, 2]); if (N > 110) g.cross.push([low, [.78, .85, .7, .92, .62], 12, 0]);
      if (g.isles.length < 5) { const p = low[Math.floor(low.length * .48)]; g.isles.push([p[0] - p[3] * 8, p[1] + p[2] * 8]); }
    } for (let c = 0; c < N * N; c++) g.river[c] = g.ter[c] === 1 ? 1 : 0; for (const q of [[mid, mid], ...g.isles]) g.hold(q[0], q[1], 4);
    g.no = layer(g); for (const q of g.isles) each(g, q[0], q[1], 6, c => { g.no[c] = 1; });      // hier entsteht kein Hügel
  },
  // Zugefrorener See mit einer Insel. Alles Wasser dieser Karte ist Eis (ter 2); wo es bricht, entscheidet ice.js
  ice(g) {
    const { N, ter, at, mid, seed } = g, rl = clamp(Math.min(N * .215, g.rad - 14.8), 15, 48), ri = 5.6 + N * .008; ponds(g, Math.round(N / 60), rl + 11, 2);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const d = dist(x + .5, y + .5, mid, mid) + (fbm(x / 9, y / 9, seed + 211, 2) - .5) * 7; if (d < rl && g.dBase(x, y) > g.clr) ter[at(x, y)] = 2; else if (d < rl + 6 && ter[at(x, y)]) ter[at(x, y)] = 0; }
    g.dry(mid, mid, ri); for (let i = 0; i < g.n; i++) { const a = g.at1 + i / g.n * TAU, r = (ri + rl) / 2; g.disk(mid + cos(a) * r, mid + sin(a) * r, 1.7, 3); }      // Felsen im Eis, für alle gleich
    g.ex = { ice: null, rl, ri }; g.hole = rl + 1.5; g.hold(mid, mid, 4);
  },
};
// Ein Bauwerk der Stadt, gedreht um (dx, dy) = Richtung nach außen. Art 0 Hof mit zwei Eingängen · 1 Stufentempel · 2 Säulenhalle
function lot(g, x, y, dx, dy, h, kind) {
  const { ter, ex } = g; ex.lots.push([x, y, dx, dy, h, kind]); each(g, x, y, h * 1.5, (c, X, Y) => {
    const u = (X - x) * dx + (Y - y) * dy, v = (Y - y) * dx - (X - x) * dy, m = Math.max(Math.abs(u), Math.abs(v)); if (m > h + 1 || g.dBase(X, Y) < g.clr) return; ter[c] = 0; if (m > h) return; let s = 0;
    if (kind === 0) s = m > h - 1.3 && !(Math.abs(v) < 1.9 && u < 0) && !(v > 0 && v > Math.abs(u) - .01 && Math.abs(u - h * .1) < 1.5) ? 1 : 0;
    else if (kind === 1) s = m < h - .7 ? 2 : 0; if (s) { ter[c] = 3; ex.skin[c] = s; }
  });
  if (kind === 2) for (const i of [-1, 0, 1]) for (const j of [-1, 0, 1]) if (i || j) { const p = h * .74, X = Math.floor(x + dx * i * p - dy * j * p), Y = Math.floor(y + dy * i * p + dx * j * p); if (g.inn(X, Y) && g.dBase(X, Y) > g.clr) { ter[g.at(X, Y)] = 3; ex.skin[g.at(X, Y)] = 3; } }
}
// Mauer entlang der Linie L [x, y, dx, dy, Weg]. cuts [Weg, halbe Breite, 1 Tor | 2 Bresche], ends = Wege, an denen ein Turm steht. Stücke: 0 Mauer · 1 Tor · 2 Bresche · 3 Turm · 4 abgebrochenes Ende
function track(g, L, cuts, ends) {
  const { ter, ex } = g, len = L[L.length - 1][4], loop = !!ends, off = (t, q) => { const d = Math.abs(t - q); return loop ? Math.min(d, len - d) : d; }, inC = (t, e = 0) => cuts.find(c => off(t, c[0]) < c[1] + e);
  for (const [x, y, , , t] of L) if (!inC(t)) each(g, x, y, 1.45, (c, X, Y) => { if (dist(X, Y, x, y) < 1.45 && !ex.lane[c]) { ter[c] = 3; ex.skin[c] = 4; } });
  for (const [x, y, dx, dy, t] of L) { const q = inC(t); if (!q || off(t, q[0]) > q[1] - .3) continue; each(g, x, y, 6.2, (c, X, Y) => { const u = (X - x) * dx + (Y - y) * dy, v = Math.abs((Y - y) * dx - (X - x) * dy); if (Math.abs(u) > .5 || v > 6) return; if (ter[c] === 1 || (ter[c] === 3 && (v < 2 || !ex.skin[c]))) { ter[c] = 0; ex.skin[c] = 0; } if (v < 3) { ex.lane[c] = 1; if (q[2] === 2 && v < 1.9) ex.slow[c] = 2; } }); }
  const put = (p, k) => { if (g.inn(Math.floor(p[0]), Math.floor(p[1]))) ex.wall.push([p[0], p[1], p[2], p[3], k]); }, at = t => L[Math.min(L.length - 1, Math.max(0, Math.round(t / len * (L.length - 1))))];
  for (let t = .75; t < len; t += 1.5) { const q = inC(t, 1.4); if (!q || (q[2] !== 2 && off(t, q[0]) >= q[1] + .55)) put(at(t), 0); } for (const c of cuts) { put(at(c[0]), c[2]); if (c[2] === 2) for (const s of [-1, 1]) { const p = at(c[0] + s * (c[1] + .4)); put(s < 0 ? p : [p[0], p[1], -p[2], -p[3]], 4); if (!inC(c[0] + s * (c[1] + 1.7))) put(at((c[0] + s * (c[1] + 1.7) + len) % len), 0); } }
  for (const t of ends || Array.from({ length: Math.floor(len / 11) }, (_, i) => 11 * (i + 1) - 2)) if (!inC(t, 3)) { const p = at(t); put(p, 3); each(g, p[0], p[1], 2.1, (c, X, Y) => { if (dist(X, Y, p[0], p[1]) < 2.05 && !ex.lane[c]) { ter[c] = 3; ex.skin[c] = 4; } }); }
}
// Nach Glätten und Anhöhen: Wasserfälle an der Felskante suchen. false = Karte taugt nichts, neuer Versuch
export function after(g, E) {
  if (g.map !== 'falls') return true; const { N, ter, mid, ex, river } = g; if (!E || !g.runs) return false;
  for (const [L, w] of g.runs) { let i = L.findIndex(p => { const c = g.at(Math.floor(p[0]), Math.floor(p[1])); return E.lvl[c] !== 2; }); if (i < 6) return false; const p = L[i], q = L[Math.min(L.length - 1, i + 4)], a = L[Math.max(0, i - 4)], d = dist(a[0], a[1], q[0], q[1]) || 1; ex.falls.push([p[0], p[1], (q[0] - a[0]) / d, (q[1] - a[1]) / d, w(p[4]), q[0], q[1]]); }
  for (let c = 0; c < N * N; c++) if (river[c] && ter[c] === 0) ter[c] = 1;      // Reste, die relief.js zugeschüttet hat
  return ex.falls.every(f => dist(f[0], f[1], mid, mid) > g.rm * .7);
}
// Ganz am Schluss: Ebenen aufräumen. open(c) = begehbar, D = Wege vom ersten Startplatz
export function finish(g, res, deck, bases, marks, tries) {
  const { N, ter, ex, mid } = g; if (ex.skin) for (let c = 0; c < N * N; c++) if (ter[c] !== 3) ex.skin[c] = 0; if (ex.slow && g.map === 'sunken') for (let c = 0; c < N * N; c++) ex.slow[c] = ter[c] === 2 ? 1 : 0;
  if (ex.lane) for (let c = 0; c < N * N; c++) if (ter[c]) ex.lane[c] = ex.slow[c] = 0;
  if (g.map === 'ice') { ex.ice = new Uint8Array(N * N); for (let c = 0; c < N * N; c++) if (ter[c] === 2) ex.ice[c] = 1; else if (ter[c] === 1) return false; }
  if (g.map === 'falls') {
    // Beide Teile jedes Flusses sind groß genug, und jedes Volk kommt ohne Brücke zur Mitte
    const seen = new Uint8Array(N * N); for (let s = 0; s < N * N; s++) { if (seen[s] || ter[s] !== 1) continue; const q = [s]; seen[s] = 1; for (let h = 0; h < q.length; h++) for (const d of [1, -1, N, -N]) { const j = q[h] + d; if (j >= 0 && j < N * N && !seen[j] && ter[j] === 1) { seen[j] = 1; q.push(j); } } if (q.length < 20) return false; }
    const on = new Uint8Array(N * N), q = [marks[0][1] * N + marks[0][0] - 1]; on[q[0]] = 1; for (let h = 0; h < q.length; h++) for (const d of [1, -1, N, -N]) { const j = q[h] + d; if (!on[j] && !ter[j] && !res[j]) { on[j] = 1; q.push(j); } } if (tries < 22 && bases.some(b => !on[b.y * N + b.x])) return false;
    for (const f of ex.falls) each(g, f[5], f[6], 5.6, (c, X, Y) => { if ((ter[c] !== 1 || deck[c]) && dist(X, Y, f[5], f[6]) < 5.6) ex.mist[c] = 1; });
  }
  return true;
}
// Kein offener Schatz liegt eingeschlossen im Wald: Wo kein Weg hinführt, fällt die kürzeste Reihe Bäume weg
export function clearing(g, res, amt, deck, bases, chests) {
  const { N, ter } = g, go = c => deck[c] || ter[c] === 0 || ter[c] === 2, D4 = [1, -1, N, -N], on = new Uint8Array(N * N), flood = q => { for (const c of q) on[c] = 1; for (let h = 0; h < q.length; h++) for (const d of D4) { const e = q[h] + d; if (e >= 0 && e < N * N && !on[e] && go(e) && (!res[e] || res[e] === 5)) { on[e] = 1; q.push(e); } } }; flood([bases[0].y * N + bases[0].x]);
  for (const q of chests) { if (q[4]) continue; const s = q[1] * N + q[0]; if (on[s]) continue; const from = new Int32Array(N * N).fill(-1), Q = [s]; from[s] = s; let hit = -1; for (let h = 0; h < Q.length && hit < 0; h++) for (const d of D4) { const e = Q[h] + d; if (e < 0 || e >= N * N || from[e] >= 0 || !go(e) || res[e] > 1 && res[e] !== 5) continue; from[e] = Q[h]; if (on[e]) { hit = e; break; } Q.push(e); } if (hit < 0) continue; const way = []; for (let c = hit; ; c = from[c]) { if (res[c] === 1) res[c] = amt[c] = 0; way.push(c); if (c === s) break; } flood(way); }
}
