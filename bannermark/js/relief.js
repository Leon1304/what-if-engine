// Anhöhen und Schluchten (cfg.relief): begehbare Hochflächen mit Felskanten und Rampen, Schluchten zwischen hohen Wänden. Ohne DOM, auf jedem Gerät gleich.
// Jede Zelle liegt auf einer von drei Ebenen: lvl 0 = Grabenschlucht · 1 = gewöhnlicher Boden (auch der Grund einer Schlucht zwischen zwei Hochflächen) · 2 = Anhöhe. lift = wie weit sie über oder unter dem Boden liegt.
// Wo eine Ebene mehr als STEP über der Nachbarzelle liegt, wird die obere Zelle zur Felskante (edge, in ter 3 = unbegehbar). Rampen gehören zu einer der beiden Ebenen und laufen mit ihrer Höhe in die andere aus.
import { rnd, noise, smooth, dist, clamp, sin, cos, TAU } from './num.js';
export const HI = 3.2, DEEP = 3.1, DIP = .8, STEP = .6, RAMP = 7;      // Höhe der Anhöhen, Tiefe der Gräben, Senke in Schluchten zwischen Anhöhen, höchste Stufe ohne Kante (Welteinheiten), Länge der Rampen (Zellen)
// Je Karte: hills = Hügel je Volk · crown = Anhöhe in der Mitte · mesa = Hochebene in der Mitte (Anteil der Kartengröße), von Schluchten zerschnitten: cut 'base' = auf die Völker zu, 'gap' = dazwischen hindurch, 'all' = beides · ditch = Grabenschluchten je Volk · rock = Fels der Karte wird zur Hochfläche
const PLAN = {
  plain: { hills: 1, ditch: 1 }, forest: { hills: 1, ditch: 1 }, river: { hills: 1 }, high: { hills: 1, mesa: .17, cut: 'gap' }, coast: { hills: 1, ditch: 1 }, ring: { hills: 1 }, canyon: { rock: 1 }, pass: { rock: 1, hills: 1 }, glade: { hills: 1, crown: 1 }, twin: { hills: 1 }, table: { hills: 1, mesa: .225, cut: 'all' },
  falls: { hills: 1, mesa: .2, cut: 'none', whole: 1 },      // whole = ungeteilte Hochfläche mit einer Rampe je Volk, Bäche laufen oben weiter (maps_a.js)
};
export const hasRelief = map => !!PLAN[map];
// g = { N, n, map, mid, ter, inn, at, bases, dBase, at1, seed, line, pt }. Ändert ter. Antwort: Ebenen, Höhen, Rampen, Schluchten oder null, wenn nichts Platz hatte
export function relief(g) {
  const P = PLAN[g.map]; if (!P) return null; const { N, n, mid, ter, inn, at, bases, dBase, seed } = g, NN = N * N, Z = { rs: seed ^ 0x51ed270b }, R = (a, b) => a + (b - a) * rnd(Z);
  const lvl = new Uint8Array(NN).fill(1), lift = new Float32Array(NN), edge = new Uint8Array(NN), ramp = new Uint8Array(NN), gorge = new Uint8Array(NN), ramps = [], hills = [], ditches = [], safe = clamp(g.near * .2, 12.5, 16);
  // Abstand jeder Zelle zur nächsten, für die is() gilt (gerade 1, schräg 1,4; der Kartenrand zählt mit, wenn rim)
  const far = (is, rim = 0) => { const D = new Float32Array(NN); for (let c = 0; c < NN; c++) D[c] = is(c) ? 0 : 99; for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const c = y * N + x; let d = D[c]; if (!d) continue; if (rim) d = Math.min(d, x + 1, y + 1, N - x, N - y); if (x) d = Math.min(d, D[c - 1] + 1); if (y) { d = Math.min(d, D[c - N] + 1); if (x) d = Math.min(d, D[c - N - 1] + 1.4); if (x < N - 1) d = Math.min(d, D[c - N + 1] + 1.4); } D[c] = d; } for (let c = NN - 1; c >= 0; c--) { const x = c % N; let d = D[c]; if (!d) continue; if (x < N - 1) d = Math.min(d, D[c + 1] + 1); if (c + N < NN) { d = Math.min(d, D[c + N] + 1); if (x) d = Math.min(d, D[c + N - 1] + 1.4); if (x < N - 1) d = Math.min(d, D[c + N + 1] + 1.4); } D[c] = d; } return D; };
  const blob = (cx, cy, r, a, el, s, fn) => { const ca = cos(a), sa = sin(a), m = Math.ceil(r * 1.5); for (let y = Math.max(0, Math.floor(cy - m)); y <= Math.min(N - 1, cy + m); y++) for (let x = Math.max(0, Math.floor(cx - m)); x <= Math.min(N - 1, cx + m); x++) { const dx = x + .5 - cx, dy = y + .5 - cy, u = (dx * ca + dy * sa) / el, v = (dy * ca - dx * sa) * el; if (Math.sqrt(u * u + v * v) < r * (.84 + .32 * noise(x / 3.4, y / 3.4, s))) fn(y * N + x, x, y); } };
  const parts = is => { const lab = new Int32Array(NN).fill(-1), L = []; for (let c = 0; c < NN; c++) { if (lab[c] >= 0 || !is(c)) continue; const q = [c]; lab[c] = L.length; for (let h = 0; h < q.length; h++) { const i = q[h], x = i % N; for (const j of [x ? i - 1 : -1, x < N - 1 ? i + 1 : -1, i - N, i + N]) if (j >= 0 && j < NN && lab[j] < 0 && is(j)) { lab[j] = L.length; q.push(j); } } L.push(q); } return L; };
  // Plätze suchen, die für alle Völker gleich liegen: gleicher Winkel und Abstand von der Mitte, höchstens ein Stück verschoben
  let room = null; const open = () => { room = far(c => ter[c] || lvl[c] !== 1 || gorge[c] || ramp[c] || g.no?.[c], 1); }, even = (ang, need, want, tries) => {
    let best = null, bs = 1e9; for (let t = 0, hit = 0; t < tries && hit < 9; t++) { const da = R(-1, 1) * TAU / ang.length * .5, r = R(.07, .42) * N, L = []; for (const a of ang) { let p = null; for (let j = 0; j < 7 && !p; j++) { const b = a + da + (j ? R(-.2, .2) : 0), q = r + (j ? R(-.05, .05) * N : 0), x = mid + cos(b) * q, y = mid + sin(b) * q; if (x < 6 || y < 6 || x > N - 7 || y > N - 7 || room[at(Math.floor(x), Math.floor(y))] < need || dBase(x, y) < need + safe - 2 || L.some(o => dist(o[0], o[1], x, y) < need * 2 + 5)) continue; p = [x, y, b]; } if (!p) break; L.push(p); } if (L.length < ang.length) continue; hit++; const s = Math.abs(dBase(L[0][0], L[0][1]) - want) + R(0, 5) + L.reduce((v, p) => v + Math.max(0, need + 8 - room[at(Math.floor(p[0]), Math.floor(p[1]))]), 0) * 2.4; if (s < bs) { bs = s; best = L; } } return best;
  };
  // Wie viele getrennte Ausgänge hat eine Schlucht (Liste ihrer Zellen)?
  const mouths = q => { const out = new Set(); for (const c of q) for (const d of [1, -1, N, -N]) { const e = c + d; if (!gorge[e] && lvl[e] === 1 && ter[e] !== 3) out.add(e); } let n = 0; while (out.size) { n++; const s = [out.values().next().value]; out.delete(s[0]); while (s.length) { const c = s.pop(); for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) { const e = c + j * N + i; if (out.delete(e)) s.push(e); } } } return n; };
  // ---------- Hochflächen ----------
  const A = bases.map(b => b.a), size = clamp(N / 18, 5.6, 8.6);
  if (P.rock) for (let c = 0; c < NN; c++) if (ter[c] === 3 && inn(c % N, (c / N) | 0)) lvl[c] = 2;
  if (P.mesa) {
    const rm = Math.min(Math.max(15, N * P.mesa), N * .35 - safe - 4), E = []; blob(mid, mid, rm, g.at1, 1.04, seed + 81, c => { if (!ter[c] || ter[c] === 3) { lvl[c] = 2; ter[c] = 0; } else if (P.whole) lvl[c] = 2; }); if (!P.whole) {
    // Schluchten laufen vom Rand in einen offenen Kessel in der Mitte
    const gaps = A.map((a, i) => a + (n === 1 ? TAU / 2 : ((bases[(i + 1) % n].a - a + TAU) % TAU) / 2)), arms = P.cut === 'all' ? (n < 3 ? [...A, ...gaps] : A) : gaps, few = arms.length > 4 && rm < 30 ? arms.filter((_, i) => i % 2 === 0) : arms; for (const a of few) E.push(a); const pot = Math.min(7.8, rm * .42);
    for (const a of E) for (const [x, y] of g.line([g.pt(a, (rm * 1.25 + 4) / N), g.pt(a + .12, rm * .6 / N), [mid, mid]], 2.2)) for (let j = Math.floor(y - 5); j <= y + 5; j++) for (let i = Math.floor(x - 5); i <= x + 5; i++) if (inn(i, j) && dist(i + .5, j + .5, x, y) < 3.5 * (.88 + noise(i / 3, j / 3, seed + 82) * .3)) lvl[at(i, j)] = 1;
    blob(mid, mid, pot, 0, 1, seed + 83, c => { lvl[c] = 1; }); }
  }
  // ---------- Grabenschluchten im offenen Land: an beiden Enden läuft der Boden sanft hinunter ----------
  if (P.ditch) { open(); const gaps = A.map(a => a + TAU / n / 2), hl = clamp(N / 8.5, 12, 19); for (const h of [hl, 12, 10]) { const L = even(gaps, h * .62 + 3, safe + h * .6 + 6, 110); if (!L) continue; const tw = R(-.5, .5), bend = R(-3, 3); const D = L.map(([x, y, b]) => { const a = b + TAU / 4 + tw, ca = cos(a), sa = sin(a); return [x, y, ca, sa]; }); let good = true; const cut = []; for (const [x, y, ca, sa] of D) for (let j = Math.floor(y - h - 4); j <= y + h + 4; j++) for (let i = Math.floor(x - h - 4); i <= x + h + 4; i++) { const dx = i + .5 - x, dy = j + .5 - y, t = dx * ca + dy * sa, q = t / h, s = Math.abs(dy * ca - dx * sa - bend * (1 - q * q)); if (Math.abs(t) > h + 3 || s > 6.4) continue; const c = at(i, j); if (!inn(i, j) || ter[c] || lvl[c] !== 1 || ramp[c] || dBase(i, j) < safe) { good = false; break; } if (Math.abs(t) <= h && s < 3.5 + (noise(i / 3, j / 3, seed + 88) - .5) * .9 * smooth((h - Math.abs(t)) / 6)) cut.push([c, (h - Math.abs(t)) / 7]); } if (!good) continue; for (const [c, t] of cut) { lvl[c] = 0; gorge[c] = 1; lift[c] = -DEEP * Math.min(1, t); ramp[c] = t < 1.08 ? 1 : 0; } for (const [x, y, ca, sa] of D) ditches.push([x - ca * (h + 1), y - sa * (h + 1), x + ca * (h + 1), y + sa * (h + 1)]); break; } }
  open();
  if (P.crown) { const r = clamp(N / 13, 7.4, 12); if (room[at(mid | 0, mid | 0)] > r + 3) blob(mid, mid, r, g.at1, 1.08, seed + 84, c => { lvl[c] = 2; }); open(); }
  for (let k = 0; k < (P.hills || 0); k++) for (const r of [size * 1.24, size, size * .84]) { const L = even(A, r * 1.12 + 2.6, safe + r + 5, 70); if (!L) continue; const el = R(1.02, 1.2), tw = R(0, TAU); for (const [x, y, b] of L) blob(x, y, r, b + tw, el, seed + 85 + k, c => { if (!ter[c]) lvl[c] = 2; }); open(); break; }
  // Zu schmale Zungen fallen weg, zu schmale Spalten werden zugeschüttet, danach sind Flächen und Gänge breit genug
  const thin = (v, r) => { const D = far(c => (lvl[c] === 2) !== (v === 2), v === 2), E = far(c => D[c] > r); for (let c = 0; c < NN; c++) if ((lvl[c] === 2) === (v === 2) && E[c] >= r + .3) { lvl[c] = v === 2 ? 1 : 2; if (ter[c] === 3 && inn(c % N, (c / N) | 0)) ter[c] = 0; } };
  if (lvl.includes(2)) {
    if (P.rock) { const D = far(c => lvl[c] !== 2); for (let c = 0; c < NN; c++) if (lvl[c] === 2 && D[c] > 0) ter[c] = 0; }
    thin(2, 2.4); if (P.rock || P.mesa) thin(1, 2.2); for (const q of parts(c => lvl[c] === 2)) if (q.length < 46) for (const c of q) { lvl[c] = 1; if (P.rock && q.length > 9 && inn(c % N, (c / N) | 0)) ter[c] = 3; } 
    // Kessel ohne Ausgang werden zugeschüttet
    if (P.rock || P.mesa) { const home = new Set(bases.map(b => at(b.x, b.y))); for (const q of parts(c => lvl[c] === 1 && inn(c % N, (c / N) | 0))) if (!q.some(c => home.has(c) || ter[c] === 1)) for (const c of q) { lvl[c] = 2; ter[c] = 0; } } for (let c = 0; c < NN; c++) if (lvl[c] === 2) lift[c] = HI;
    // Am Kartenrand stößt die Hochfläche an den Randfels
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) if (!inn(x, y)) { const c = at(clamp(x, 3, N - 4), clamp(y, 3, N - 4)); if (lvl[c] === 2 && ter[at(x, y)] === 3) { lvl[at(x, y)] = 2; lift[at(x, y)] = HI; } }
    // Schlucht = Boden, der zwischen den Hochflächen enger als elf Zellen ist. Zur Mitte hin senkt er sich
    if (P.rock || (P.mesa && !P.whole)) { const D = far(c => lvl[c] === 2), E = far(c => D[c] > 5.4); for (let c = 0; c < NN; c++) if (lvl[c] === 1 && E[c] >= 5.6 && inn(c % N, (c / N) | 0)) gorge[c] = 1; for (const q of parts(c => gorge[c])) { const m = q.length < 34 ? 2 : mouths(q); for (const c of q) if (q.length < 34) gorge[c] = 0; else if (m < 2) { gorge[c] = 0; lvl[c] = 2; lift[c] = HI; ter[c] = 0; } }      // Sackgassen werden zugeschüttet, jede Schlucht hat mindestens zwei Ausgänge
      const F = far(c => lvl[c] === 1 && !gorge[c]); for (let c = 0; c < NN; c++) if (gorge[c]) lift[c] = -DIP * smooth((F[c] - 1) / 7); }
    // ---------- Rampen: nach außen angeschüttet oder in die Hochfläche eingeschnitten ----------
    const inside = far(c => lvl[c] !== 2 || ramp[c]), used = []; for (const q of parts(c => lvl[c] === 2 && inn(c % N, (c / N) | 0))) {
      const rim = [], big = new Set(q), top = P.whole && big.has(at(mid | 0, mid | 0)), want = top ? Math.max(2, n) : q.length < 190 ? 2 : 3; for (let i = 0; i < q.length; i++) { const c = q[i], x = c % N, y = (c / N) | 0; if (inside[c] > 1.2 || x < 6 || y < 6 || x > N - 7 || y > N - 7) continue; let nx = 0, ny = 0; for (let v = -3; v <= 3; v++) for (let u = -3; u <= 3; u++) if (big.has(c + v * N + u)) { nx -= u; ny -= v; } const l = Math.sqrt(nx * nx + ny * ny); if (l < 20) continue; rim.push([x + .5, y + .5, nx / l, ny / l]); }
      const near = bases.map((b, i) => [i, Math.min(...rim.map(r => dist(r[0], r[1], b.x, b.y)))]).sort((a, b) => a[1] - b[1] || a[0] - b[0]), mine = []; let w = 0; for (let k = 0; k < want; k++) {
        const b = k < (top ? n : 2) && near[k] && near[k][1] < near[0][1] * 1.5 + 6 ? bases[near[k][0]] : null, L = rim.map(r => { let s = 0; if (b) s = dist(r[0] + r[2] * 8, r[1] + r[3] * 8, b.x, b.y); for (const m of mine) { const d = dist(r[0], r[1], m[0], m[1]); if (d < 9) s += 900; s -= b ? 0 : Math.min(d, 60); } return [s, r]; }).filter(r => r[0] < 800).sort((a, b) => a[0] - b[0] || a[1][0] - b[1][0] || a[1][1] - b[1][1]);
        let hit = null; for (let i = 0; i < L.length && !hit; i += 1 + (i >> 4)) for (const way of P.rock ? [1, 0] : [0, 1]) if (lane(L[i][1], way, big)) { hit = L[i][1]; break; } if (hit) { mine.push(hit); w++; }
      }
      if (!w) { for (const c of q) { lvl[c] = 1; lift[c] = 0; } continue; } used.push(q); let X = 0, Y = 0; for (const c of q) { X += c % N; Y += (c / N) | 0; } hills.push([Math.round(X / q.length), Math.round(Y / q.length), q.length]);
    }
    for (let c = 0; c < NN; c++) if (!inn(c % N, (c / N) | 0)) { const q = at(clamp(c % N, 3, N - 4), clamp((c / N) | 0, 3, N - 4)); if (lvl[c] === 2 && lvl[q] !== 2) { lvl[c] = 1; lift[c] = 0; } }
  }
  // Rampe am Randpunkt [x, y] mit Richtung nach außen. way 0 = davor angeschüttet (gehört zur Anhöhe), 1 = hineingeschnitten (gehört zum Boden). Acht Zellen breit, davon gut vier bis sechs begehbar
  function lane([x0, y0, dx, dy], way, big) {
    const L = RAMP, W = way ? 3 : 4.15, B = L + 5, S = [], x = x0 + dx * .5, y = y0 + dy * .5; let base = 0, m = 0; for (let j = Math.floor(y - B); j <= y + B; j++) for (let i = Math.floor(x - B); i <= x + B; i++) {
      const ex = i + .5 - x, ey = j + .5 - y, t = ex * dx + ey * dy, s = Math.abs(ey * dx - ex * dy), c = at(i, j); if (s > W + 2.1 || t < (way ? -L - 3.5 : -3) || t > (way ? 4 : L + 3.5)) continue; if (!inn(i, j) || ter[c] || ramp[c]) return false;
      if (way) { if (t <= 0) { if (s < W + 1.6 && !big.has(c) && t < -1.2) return false; if (s <= W) S.push([c, -t / L]); } else if (s <= W) { if (lvl[c] !== 1) { if (t > 1.6) return false; S.push([c, 0]); } else { base += lift[c]; m++; } } }
      else if (t <= .2) { if (s <= W && lvl[c] !== 2) S.push([c, 0]); } else if (s <= W) { if (t > L && (lvl[c] !== 1 || gorge[c])) return false; if (t <= L) { if (gorge[c] || dBase(i, j) < 9) return false; S.push([c, t / L]); } else if (dBase(i, j) < 8) return false; } else if (t < L + 1 && lvl[c] === 2) { if (t > 2.5 || !big.has(c)) return false; S.push([c, 9]); } else if (gorge[c] || lvl[c] !== 1) return false;
    }
    if (way && m < 6) return false; const b = way ? base / m : 0; for (const [c, t] of S) { if (t === 9) { lvl[c] = 1; lift[c] = 0; big.delete(c); } else if (way) { if (t < 1) { lvl[c] = 1; lift[c] = b + (HI - b) * Math.max(0, t); ramp[c] = 1; big.delete(c); } } else { lvl[c] = 2; lift[c] = HI * (1 - t); ramp[c] = t > 0 ? 1 : 0; } }
    ramps.push(way ? [x + dx * 2.2, y + dy * 2.2, x - dx * (L + 1.8), y - dy * (L + 1.8)] : [x + dx * (L + 1.8), y + dy * (L + 1.8), x - dx * 2.2, y - dy * 2.2]); return true;
  }
  // Wo gewöhnlicher Boden seitlich an eine eingeschnittene Rampe stößt, steigt er sanft zu ihr an
  { const Q = []; for (let c = 0; c < NN; c++) if (ramp[c] && lvl[c] === 1 && lift[c] > .5) Q.push(c); for (let h = 0; h < Q.length; h++) { const c = Q[h]; for (const [d, k] of [[1, .5], [-1, .5], [N, .5], [-N, .5], [N + 1, .7], [N - 1, .7], [-N + 1, .7], [-N - 1, .7]]) { const e = c + d; if (lvl[e] === 1 && !ramp[e] && !ter[e] && lift[e] < lift[c] - k - .05) { lift[e] = lift[c] - k; Q.push(e); } } } }
  // ---------- Kanten ----------
  const near8 = [1, -1, N, -N, N + 1, N - 1, -N + 1, -N - 1]; for (let y = 1; y < N - 1; y++) for (let x = 1; x < N - 1; x++) { const c = at(x, y); if (!lvl[c]) continue; for (const d of near8) if (lvl[c + d] < lvl[c] && lift[c] - lift[c + d] > STEP) { edge[c] = 1; break; } }
  for (let c = 0; c < NN; c++) if (edge[c]) { ter[c] = 3; ramp[c] = 0; }
  for (const q of parts(c => ter[c] === 1 || ter[c] === 2)) if (q.length < 20) for (const c of q) ter[c] = 0;      // abgeschnittene Reste von Seen
  if (!hills.length && !ditches.length) return null; return { lvl, lift, edge, ramp, gorge, ramps, hills, ditches, nat: null };
}
