// Sechs Karten mit eigener Regel: Titanenwald, Stollenberge, Tal der Könige, Schiffsfriedhof, Räuberkönig, Mammutsteppe. mapgen.js ruft die Formen hier nur auf. Ohne DOM, auf jedem Gerät gleich.
// Gebaut mit dem Werkzeug aus maps_b.js, Besonderes steht in M.land: so = 1 heißt: Regeln in sonder.js, Bild in mapview_d.js. Alles liegt drehsymmetrisch um die Mitte, jedes Volk findet dasselbe vor. Je Karte:
// titans: riese [x, y, Halbmesser der Krone] · fall = fällbare Riesen [Ecke x, y, Brücke x, y, w, h, r, Richtung ±1] · dach = 1 unter einer Krone, 2 … unter dem fällbaren Riesen Nr. −2
// tunnels: ridge = Tiefe im Berg je Zelle, adits = Mundlöcher [Ecke x, y, dx, dy (aus dem Berg heraus)], immer zwei hintereinander gehören zusammen, stol = Stollenlänge je Paar
// kings: tombs [Ecke x, y]     wrecks: gut = Riffe mit Strandgut [x, y], nebel = Bänke [Winkel, Abstand, Halbmesser]     banditking: fort [Abstand der Palisade, Seiten, erster Winkel], walls [x, y, dx, dy, Art] Art 0 Palisade · 1 Tor · 3 Eckturm     mammoth: zug = Wegpunkte je Herde [[x, y], …]
import { noise, fbm, sin, cos, TAU, dist, clamp, smooth } from './num.js'; import { FOOT, kit, turnTo } from './maps_b.js';
export const TRAIT_D = {
  titans: { amp: 2.4, lakes: 0, ridges: 0, lim: .555, form: 'titans' }, tunnels: { amp: 2.8, lakes: 0, ridges: 0, lim: .6, form: 'tunnels' },
  kings: { amp: 1.8, lakes: 0, ridges: 1, len: 7, lim: .63, form: 'kings' }, wrecks: { amp: 2, lakes: 0, ridges: 1, len: 7, lim: .605, form: 'wrecks', navy: 1, salt: 1, fish: 1 },
  banditking: { amp: 2.6, lakes: 0, ridges: 2, len: 8, lim: .565, form: 'banditking' }, mammoth: { amp: 2.2, lakes: 0, ridges: 1, len: 7, lim: .63, form: 'mammoth' },
};
// Grundrisse (siehe FOOT in maps_b.js). Modelle: blender/karten4.py
const F33 = ['###', '###', '###'], F22 = ['##', '##'];
Object.assign(FOOT, { kx_riese: F22, kx_stein: F22, kx_stumpf: F22, ks_mine: ['####', '####', '####'], ks_halde: F22, ks_haus: ['###', '###'], kp_pyra: Array(8).fill('########'), kp_pyra2: Array(5).fill('#####'), kp_sphinx: ['###', '###', '###', '###', '###'], kp_obel: ['#'], kp_halle: ['####', '####', '####'], kp_koloss: F22,
  kw_schiff: F33, kw_rumpf: ['###', '###', '###', '###'], kw_huette: ['###', '###'], kw_anker: ['#'], kb_zelt: F22, kb_feuer: F22, kb_kaefig: ['#'], kb_hof: ['###', '###'], kb_ausguck: F22, km_huette: F33, km_stein: F22, km_gerippe: ['###', '###', '###', '###'], km_totem: ['#'] });
const area = N => N * N / 9216, armsOf = g => (g.n === 1 ? [g.turn + TAU / 4, g.turn - TAU / 4] : Array.from({ length: g.n }, (_, i) => g.at1 + i / g.n * TAU));
const each = (g, x, y, r, fn) => { for (let j = Math.floor(y - r - 1); j <= y + r + 1; j++) for (let i = Math.floor(x - r - 1); i <= x + r + 1; i++) if (g.inn(i, j)) fn(g.at(i, j), i + .5, j + .5); };
const some = (g, K, k, m, need, away = 10, rr = [.08, .45]) => { for (let i = 0; i < Math.max(1, Math.round(m * area(g.N) / g.n)); i++) K.sym([0, TAU / g.n], rr, need, away, (x, y, q) => K.prop(k, x, y, turnTo(q)), 60); };
const box = (g, x, y, w, h, fn) => { for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) if (!g.inn(i, j) || !fn(g.at(i, j))) return false; return true; };
// Abstand zum nächsten Feld mit is(c), höchstens 9
export function fern(N, is) { const D = new Uint8Array(N * N).fill(9), q = []; for (let c = 0; c < N * N; c++) if (is(c)) { D[c] = 0; q.push(c); } for (let h = 0; h < q.length; h++) { const c = q[h], x = c % N; if (D[c] > 7) continue; for (const e of [x ? c - 1 : -1, x < N - 1 ? c + 1 : -1, c - N, c + N]) if (e >= 0 && e < N * N && D[e] > D[c] + 1) { D[e] = D[c] + 1; q.push(e); } } return D; }
export const FORM_D = {
  // ---------- Titanenwald: tiefe Schluchten mit Wildwasser zwischen den Völkern, je eine Furt, die Mitte ist offen. An den Schluchten stehen fällbare Riesen ----------
  titans(g) {
    const { N, n, mid, ter, at, inn, dBase, seed } = g, K = kit(g, 'titans'), { L } = K, r0 = 7.6 + N * .02 + Math.max(0, n - 4) * .95, w = 1.95 + N * .003, far = N * .5 - 5, rf = clamp(N * .2, r0 + 6, 38); L.so = 1; L.dach = new Uint8Array(N * N); L.riese = []; L.fall = [];
    for (const a of armsOf(g)) {
      const P = g.line([g.pt(a, r0 / N), g.pt(a, .29), g.pt(a, .8)], 2.4), near = r => { let b = P[0], bd = 1e9; for (const p of P) { const d = Math.abs(dist(p[0], p[1], mid, mid) - r); if (d < bd) { bd = d; b = p; } } return b; };
      for (const [x, y, , , t] of P) each(g, x, y, 4, (c, X, Y) => { const d = dist(X, Y, x, y); if (d < w * (.55 + .45 * smooth(t / 4)) * (.86 + noise(X / 3, Y / 3, seed + 311) * .3) && dBase(X, Y) > Math.min(g.clr, 11.5)) ter[c] = 1; if (d < w + 1.6) { K.ban[c] = 1; g.keep[c] = 1; } });
      const [fx, fy, dx, dy] = near(rf); each(g, fx, fy, 7, (c, X, Y) => { const u = Math.abs((X - fx) * dx + (Y - fy) * dy); if (u < 2.3 && ter[c] === 1) ter[c] = 2; if (u < 2.6) { K.ban[c] = 1; g.keep[c] = 1; } });
      // Fällbare Riesen: abwechselnd auf beiden Ufern; der Stamm fällt gerade über das Wasser
      const land = c => ter[c] === 0; let got = 0; const want = N > 110 ? 2 : 1; for (let r = far - 5; r > r0 + 4 && got < want; r -= .8) { if (Math.abs(r - rf) < 5.5 || (got && r > L.lastR - Math.max(8, N * .1))) continue; const p = near(r), s = got ? -1 : 1, S = strecke(g, p[0], p[1], p[2], p[3], s, land); if (!S || dBase(S[0] + 1.5, S[1] + 1.5) < 7.6 || L.fall.some(q => dist(q[0], q[1], S[0], S[1]) < 7)) continue; L.fall.push(S); L.lastR = r; got++; const b = [S[2], S[3], S[4], S[5]]; for (const [x, y, ww, h] of [[S[0], S[1], 3, 3], b, S[6] ? [b[0] - 1, S[7] > 0 ? b[1] + b[3] : b[1] - 4, 4, 4] : [S[7] > 0 ? b[0] + b[2] : b[0] - 4, b[1] - 1, 4, 4]]) for (let j = y - 1; j <= y + h; j++) for (let i = x - 1; i <= x + ww; i++) if (inn(i, j)) { g.keep[at(i, j)] = 1; K.ban[at(i, j)] = 2; } }
    }
    const crown = (x, y, r, v) => each(g, x, y, r, (c, X, Y) => { if (dist(X, Y, x, y) < r && !L.dach[c]) L.dach[c] = v; });
    for (let i = 0; i < Math.max(2, Math.round(area(N) * 21 / n)); i++) K.sym([0, TAU / n], [.045, .46], n > 5 ? 2.3 : 3, n > 5 ? 6.5 : 10, (x, y) => { const p = K.prop('kx_riese', x, y); if (p) { L.riese.push([p.x + 1, p.y + 1, 5.6]); crown(p.x + 1, p.y + 1, 5.4, 1); } }, 40);
    L.fall.forEach((q, i) => crown(q[0] + 1.5, q[1] + 1.5, 5.4, i + 2)); some(g, K, 'kx_stein', 3, 2.2); some(g, K, 'kx_stumpf', 2, 2.2); g.m0 = [mid, mid];
    g.shape = hgt => { const W1 = fern(N, c => ter[c] === 1), W2 = fern(N, c => ter[c] === 2); for (let y = 0; y <= N; y++) for (let x = 0; x <= N; x++) { let a = 0, b = 0; for (let j = -1; j <= 0; j++) for (let i = -1; i <= 0; i++) { const c = at(clamp(x + i, 0, N - 1), clamp(y + j, 0, N - 1)); a += W1[c]; b += W2[c]; } hgt[y * (N + 1) + x] += 1.05 * smooth((a / 4 - .8) / 1.9) * smooth((b / 4 - 1.2) / 5); } };
    // Ufer können sich beim Glätten verschoben haben: Brücken jetzt endgültig ausmessen
    g.check = () => L.fall.length >= armsOf(g).length && L.fall.every(q => { if (!box(g, q[0], q[1], 3, 3, c => !ter[c])) return false; const s = messen(g, q, c => ter[c] === 0); if (!s) return false; q.splice(2, 4, ...s); return true; });
  },
  // ---------- Stollenberge: geschlossene Bergketten vom Talkessel bis zum Rand, kein Pass. Hindurch führen nur alte Stollen, außen herum der Weg durch die Mitte ----------
  tunnels(g) {
    const { N, n, mid, ter, at, seed, dBase } = g, K = kit(g, 'tunnels'), { L } = K, rr = 8.8 + N * .022 + Math.max(0, n - 4) * .95, w = clamp(g.near / 2 - 9.4, 2.9, 4.1 + N * .011) - (n > 6 && N > 110 ? .9 : 0), far = N * .5 - 5, core = [], r1 = clamp(N * .24, rr + 6, 48), R = N > 150 ? [r1, Math.min(N * .4, far - 6)] : [Math.min(N * .31, far - 6)], D = L.ridge = new Uint8Array(N * N); L.so = 1; L.adits = []; L.stol = [];
    for (const a of armsOf(g)) {
      const P = g.line([g.pt(a, rr / N), g.pt(a, .29), g.pt(a, .78)], 2.2), near = r => { let b = P[0], bd = 1e9; for (const p of P) { const d = Math.abs(dist(p[0], p[1], mid, mid) - r); if (d < bd) { bd = d; b = p; } } return b; };
      for (const [x, y, , , t] of P) { const k = w * (.5 + .5 * smooth(t / 6)); each(g, x, y, k + 1.5, (c, X, Y) => { const d = dist(X, Y, x, y); if (d < k * (.84 + noise(X / 3, Y / 3, seed + 321) * .4) && dBase(X, Y) > Math.min(g.clr, 10.8)) { ter[c] = 3; L.cov[c] = 1; } if (d < k + 1.4) { K.ban[c] = 1; g.keep[c] = 1; } }); }
      for (const [x, y] of P) { const X = Math.floor(x), Y = Math.floor(y); if (g.inn(X, Y) && ter[at(X, Y)] === 3) core.push(at(X, Y)); }
      for (const r of R) { const [x, y, dx, dy] = near(r), E = []; for (const s of [1, -1]) { let q = null; for (let t = 1.5; t < w + 5 && !q; t += .25) { const X = Math.round(x - dy * s * t - 1), Y = Math.round(y + dx * s * t - 1); if (box(g, X, Y, 2, 2, c => ter[c] === 0)) q = [X, Y, -dy * s, dx * s]; } if (!q) break; E.push(q); } if (E.length < 2) { L.off = 1; continue; } L.stol.push(dist(E[0][0], E[0][1], E[1][0], E[1][1])); for (const q of E) { L.adits.push(q); (g.goal ||= []).push([Math.floor(q[0] + 1 + q[2] * 2.6), Math.floor(q[1] + 1 + q[3] * 2.6)]); each(g, q[0] + 1 + q[2] * 2, q[1] + 1 + q[3] * 2, 3.4, c => { if (ter[c] !== 3) { g.keep[c] = 1; K.ban[c] = 1; } }); } }
    }
    g.hole = rr * .7; some(g, K, 'ks_mine', 1.4, 3.2); some(g, K, 'ks_haus', 1.6, 2.6); some(g, K, 'ks_halde', 3, 2.2); for (let i = 0; i < Math.max(1, Math.round(area(N) * 1.2 / n)); i++) K.sym([0, TAU / n], [.14, .44], 5, 14, (x, y) => K.pond(x, y, 3.2), 60);
    g.shape = hgt => { const O = fern(N, c => ter[c] !== 3 || L.cov[c] !== 1 || L.props.some(p => c % N >= p.x && c % N < p.x + p.w && ((c / N) | 0) >= p.y && ((c / N) | 0) < p.y + p.h)); D.set(O); };
    g.check = () => !L.off && core.every(c => ter[c] === 3) && L.adits.every(q => box(g, q[0], q[1], 2, 2, c => !ter[c]));
  },
  // ---------- Tal der Könige: die große Pyramide in der Mitte, ringsum Grabtempel, Sphinxe und Säulenhallen, dazwischen Dünen ----------
  kings(g) {
    const { N, n, mid, at1, ter, at, seed, dBase, R } = g, K = kit(g, 'kings'), { L } = K, gap = TAU / n / 2; L.so = 1; L.tombs = []; const big = N > 110 && n < 7 || N > 150; K.prop(big ? 'kp_pyra' : 'kp_pyra2', mid, mid); K.block(mid, mid, big ? 7 : 5.4); g.hole = big ? 8.5 : 6; g.m0 = [mid + cos(at1) * (big ? 9.4 : 7.6), mid + sin(at1) * (big ? 9.4 : 7.6)]; g.hold(g.m0[0], g.m0[1], 3);
    const tomb = (x, y) => { const X = Math.round(x - 1.5), Y = Math.round(y - 1.5); if (!box(g, X - 1, Y - 1, 5, 5, c => !ter[c])) return; L.tombs.push([X, Y]); (g.goal ||= []).push([X + 1, Y + 4]); each(g, X + 1.5, Y + 1.5, 3.6, (c, u, v) => { if (dist(u, v, X + 1.5, Y + 1.5) < 3.6) { g.keep[c] = 1; K.ban[c] = 2; } }); };
    K.sym([gap - .12, gap + .12], [.17, .25], 3.6, 9, tomb, 80) || K.sym([gap - .3, gap + .3], [.17, .4], 3.2, 7, tomb, 160); if (N > 120) K.sym([0, gap * 2], [.3, .43], 3.6, 11, tomb, 120); if (N > 200) K.sym([0, gap * 2], [.2, .4], 3.6, 11, tomb, 120);
    K.sym([-.3, .3], [.12, .24], 3.4, 8.5, (x, y, q) => K.prop('kp_sphinx', x, y, turnTo(q)), 90); some(g, K, 'kp_pyra2', 1.3, 4, 9, [.18, .44]); some(g, K, 'kp_halle', 1.6, 3.1); some(g, K, 'kp_koloss', 2, 2.2); some(g, K, 'kp_obel', 5, 1.5, 8);
    const oasis = (x, y) => K.pond(x, y, 3); for (let i = 0; i < Math.max(1, Math.round(area(N) * 1.5 / n)); i++) K.sym([0, gap * 2], [.14, .44], 5, 13, oasis, 70); g.wood = (x, y) => { const d = K.near(x, y); return d < 7 ? .15 - Math.max(0, d - 3) * .03 : dBase(x, y) < 20 ? -.01 : -.035; };
    const wa = R(0, TAU), wx = cos(wa), wy = sin(wa); g.shape = hgt => { const B = fern(N, c => L.cov[c] === 1 || ter[c] === 1 || g.ban[c] === 2); for (let y = 0; y <= N; y++) for (let x = 0; x <= N; x++) { const c = at(clamp(x, 0, N - 1), clamp(y, 0, N - 1)), k = smooth((dBase(x, y) - 11) / 7) * smooth((B[c] - 1) / 4) * smooth((noise(x / 21, y / 21, seed + 331) - .3) * 2.6); if (k <= 0) continue; const u = (x * wx + y * wy) / 8.5 + (fbm(x / 17, y / 17, seed + 332, 2) - .5) * 2.4, f = u - Math.floor(u); hgt[y * (N + 1) + x] += (f < .7 ? smooth(f / .7) : 1 - smooth((f - .7) / .3)) * 1.7 * k; } };
    g.check = () => L.tombs.length >= n && L.tombs.length % n === 0 && L.tombs.every(q => box(g, q[0], q[1], 3, 3, c => !ter[c]));
  },
  // ---------- Schiffsfriedhof: eine sternförmige Insel. Zwischen den Völkern schneiden Buchten ins Land, über jede führt ein Riff voller Wracks; in der Mitte der Leuchtturm ----------
  wrecks(g) {
    const { N, n, mid, at1, ter, at, inn, seed, dBase, R } = g, K = kit(g, 'wrecks'), { L } = K, A = armsOf(g), r0 = g.near < 33 ? g.rad - 10.5 : 9.4 + N * .035 + Math.max(0, n - 4) * 1.05 + (n > 6 ? 1.6 : 0), wm = clamp(g.near / 2 - 10.6, 2.7, 3.4 + N * .035), ur = r0 + (N * .43 - r0) * .36; L.so = 1; L.gut = []; L.wrack = new Uint8Array(N * N);
    const hw = u => Math.min(wm, 2.5 + (u - r0) * .2), bay = (x, y) => { let v = 9; for (const a of A) { const X = x - mid, Y = y - mid, u = X * cos(a) + Y * sin(a), t = Math.max(u, r0); if (u < 0) continue; v = Math.min(v, (dist(X, Y, cos(a) * t, sin(a) * t) - hw(t)) / 2.6); } return v; };
    g.ocean((x, y) => bay(x, y)); for (const a of A) {
      const dx = cos(a), dy = sin(a); each(g, mid + dx * ur, mid + dy * ur, wm + 6, (c, X, Y) => { const u = (X - mid) * dx + (Y - mid) * dy - ur, v = Math.abs((Y - mid) * dx - (X - mid) * dy); if (v > wm + 5) return; if (Math.abs(u) < 1.75 + (noise(X / 2.4, Y / 2.4, seed + 341) - .5) * 1.1 && ter[c] === 1) ter[c] = 2; if (Math.abs(u) < 3) K.ban[c] = 1; }); L.gut.push([mid + dx * ur, mid + dy * ur]);
      // Wrack auf der Seeseite des Riffs, sein Bug liegt auf den Klippen
      const X = Math.round(mid + dx * (ur + 3.3) - 1.5), Y = Math.round(mid + dy * (ur + 3.3) - 1.5); for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) if (inn(X + i, Y + j)) { const c = at(X + i, Y + j); ter[c] = 3; L.cov[c] = 1; L.wrack[c] = 1; } L.props.push({ k: 'kw_schiff', x: X, y: Y, w: 3, h: 3, r: 0, s: L.gut.length * 7, a });
    }
    K.block(mid, mid, 3.2); g.hold(mid, mid, 4.6); g.m0 = [mid + cos(at1 + TAU / 2 / n) * 7, mid + sin(at1 + TAU / 2 / n) * 7]; g.hole = r0 - 2; g.isles = []; for (let i = 0; i < Math.max(2, n); i++) g.isles.push(g.pt(g.turn + i / Math.max(2, n) * TAU, Math.min(.2, (g.rad - 12.5) / N))); if (n > 4) g.isles = g.isles.filter((_, i) => i % 2 === 0 || n % 2);
    some(g, K, 'kw_rumpf', 2.4, 3, 9); some(g, K, 'kw_huette', 1.5, 2.6); some(g, K, 'kw_anker', 4, 1.4, 8); L.nebel = []; const m = Math.max(2, Math.round(N / 44)); for (let i = 0; i < m; i++) L.nebel.push([g.turn + i / m * TAU, N * (i % 2 ? .33 : .22), 8 + N * .035]);
    g.shape = hgt => { for (let y = 0; y <= N; y++) for (let x = 0; x <= N; x++) { const d = dist(x, y, mid, mid), k = smooth((8 - d) / 4); if (k) { const i = y * (N + 1) + x; hgt[i] = hgt[i] * (1 - k) + 1.5 * k; } } };
    g.check = () => box(g, Math.floor(mid) - 1, Math.floor(mid) - 1, 3, 3, c => !ter[c]) && L.gut.every(q => { const c = at(Math.floor(q[0]), Math.floor(q[1])); return ter[c] !== 1 && ter[c] !== 3; });
  },
};
// Fällbarer Riese am Ufer: von der Flussmitte (x, y) quer zum Lauf bis ans Ufer s, dort 3 × 3 Zellen Platz, der Stamm liegt danach waagerecht oder senkrecht. Ergebnis wie L.fall oder null
function strecke(g, x, y, dx, dy, s, land) {
  const r = Math.abs(dy) > Math.abs(dx) ? 0 : 1, nx = -dy * s, ny = dx * s, d = (r ? ny : nx) > 0 ? -1 : 1, { ter, at, inn } = g, u0 = Math.floor(r ? x : x), v0 = Math.floor(y), C2 = (a, b) => (r ? at(u0 + b, v0 + a) : at(u0 + a, v0 + b)), ok = (a, b) => (r ? inn(u0 + b, v0 + a) : inn(u0 + a, v0 + b));      // a = längs des Stamms, b = quer
  let a = 0; while (a > -14 && a < 14 && ok(a, 0) && ok(a, 1) && !(land(C2(a, 0)) && land(C2(a, 1)))) a -= d; if (Math.abs(a) > 13 || !ok(a, 0)) return null; if (!ter[C2(0, 0)]) return null;
  for (let i = 0; i < 4; i++) for (let j = -2; j <= 3; j++) if (!ok(a - d * i, j) || (i < 3 && j > -2 && j < 3 && !land(C2(a - d * i, j)))) return null; const e = d > 0 ? a - 2 : a, q = r ? [u0 - 1, v0 + e] : [u0 + e, v0 - 1], S = [...q, 0, 0, 0, 0, r, d], m = messen(g, S, land); if (!m) return null; S.splice(2, 4, ...m); return S;
}
// Vom Fuß des Riesen bis zum gegenüberliegenden Ufer: Rechteck der Brücke
function messen({ at, inn }, [X, Y, , , , , r, d], land) { const o = r ? X + 1 : Y + 1, s = (r ? Y : X) + (d > 0 ? 3 : -1), L = a => (r ? [at(o, a), at(o + 1, a)] : [at(a, o), at(a, o + 1)]); let a = s, wet = 0; for (; Math.abs(a - s) < 14; a += d) { if (!inn(r ? o : a, r ? a : o)) return null; const f = L(a).every(land); if (!f) wet = 1; else if (wet) break; } const n = Math.abs(a - s); if (!wet || n > 13 || n < 2 || !L(a + d).every(land)) return null; const lo = d > 0 ? s : a + 1; return r ? [o, lo, 2, n] : [lo, o, n, 2]; }
