// Aussehen der vier Landschaften aus data.js mit Namen: Wüste, Kirschblüte, Kaiserland, schwarzer Sand. Angesprochen wird immer über den Namen (lookOf), nie über die Platznummer.
// Jede Tabelle eines anderen Moduls (Boden, Wasser, Licht, Minikarte …) bekommt ihren Eintrag mit extend(tabelle, feld) angehängt.
import { skyTone } from './himmelui.js';
import { lookOf, lookKey, baseLook } from './data.js'; export { lookOf }; import { hash, noise, fbm } from './num.js';
const sm = (a, b, v) => { v = Math.min(1, Math.max(0, (v - a) / (b - a))); return v * v * (3 - 2 * v); };
export const LOOK_B = {
  // pal = [Wiese, Wiese 2, trocken, Waldboden, Ufer, Fels, Weg] · sea = [flach, tief] · dry = Anteil trockener Flecken · rock = [Fels, bemoost] · mood = [Umgebungslicht, Sonne, Stärke]
  // map/wood = Minikarte Land und Wald · sand = Sand statt Wiese, außer auf fruchtbarem Boden und an Wasser · foe = Tiere
  desert: { pal: ['#7f9a4a', '#97a95a', '#c9b274', '#a8925c', '#dfbf88', '#c09468', '#c9a674'], sea: ['#4fb3a4', '#0f5c70'], dry: .35, rock: [0xc79a6c, 0], mood: [0xfff0d6, 0xfff2dc, 1.02], map: [224, 192, 132], wood: [112, 132, 62], green: [146, 170, 84], sand: 1, beast: ['a_oryx', 'a_oryx', 'a_varan'] },
  sakura: { pal: ['#6b8f4a', '#86a85a', '#a8a268', '#c39a92', '#c9b592', '#958f88', '#b79c76'], sea: ['#5fa39c', '#1a4c5c'], dry: .06, rock: [0x99948c, 1], mood: [0xfff8f4, 0xfff4ec, 1.03], map: [142, 178, 98], wood: [232, 158, 184], green: [122, 186, 108], beast: ['a_sika', 'a_sika', 'a_boar'] },
  imperial: { pal: ['#7c9050', '#98a05a', '#b8a26c', '#8c8550', '#d0b98e', '#b0a48e', '#bda27a'], sea: ['#5a9c96', '#174a5c'], dry: .3, rock: [0xb8ab94, 1], mood: [0xfff6e4, 0xfff2da, 1.02], map: [166, 172, 98], wood: [70, 104, 56], green: [150, 176, 92], beast: ['a_boar', 'a_deer', 'a_sheep'] },
  ash: { pal: ['#5f8a44', '#7da04e', '#8c8a58', '#55564a', '#3e3e42', '#6a625e', '#6d645c'], sea: ['#4f8f96', '#143c4c'], dry: .1, rock: [0x57504e, 1], mood: [0xfff4ea, 0xffeedd, 1.05], map: [104, 98, 92], wood: [66, 92, 52], green: [112, 146, 78], sand: 1, beast: ['a_varan', 'a_boar', 'a_sheep'] },
};
export const extend = (arr, k, f = v => v) => { for (const n in LOOK_B) arr[lookOf(n)] = f(LOOK_B[n][k]); return arr; };
export const lookAs = (T, i) => (T[i | 0] ? i | 0 : 0);
// Ältere Landschaft, die einer neuen am nächsten kommt; ältere bleiben, wie sie sind
export const like = baseLook;
export const beast = (i, k) => { const L = LOOK_B[lookKey(i)]?.beast; return L ? L[Math.floor(k * L.length)] : null; };

// ---------- Pflanzen: Blattbilder (ersetzen auf der zweiten Blattfläche Kacheln, die hier niemand braucht) und Arten ----------
export const ART_B = {
  // Kirschblüten: dichte helle Büschel mit dunkleren Kelchen
  6: ({ R }) => x => { for (let i = 0; i < 150; i++) { const r = Math.sqrt(R()) * 104, a = R(6.28), X = 128 + Math.cos(a) * r, Y = 128 + Math.sin(a) * r, s = R(5, 8.5), t = R(6.28), c = ['#ffffff', '#fbeef2', '#f3dfe6', '#ffffff', '#e6ccd6'][i % 5]; for (let k = 0; k < 5; k++) { x.fillStyle = c; x.beginPath(); x.ellipse(X + Math.cos(t + k * 1.257) * s * .8, Y + Math.sin(t + k * 1.257) * s * .8, s * .72, s * .52, t + k * 1.257, 0, 7); x.fill(); } x.fillStyle = '#d9a7b6'; x.beginPath(); x.arc(X, Y, s * .28, 0, 7); x.fill(); } },
  // Bambus: lange schmale Blätter, die in Fächern hängen
  13: ({ R, leaf }) => x => { x.strokeStyle = '#8a9a55'; x.lineWidth = 2; for (let b = 0; b < 13; b++) { const X = 128 + R(-86, 86), Y = 50 + R(150), q = R(6.28); x.beginPath(); x.moveTo(X, Y); x.lineTo(X + Math.cos(q) * 30, Y + Math.sin(q) * 30); x.stroke(); for (let i = 0; i < 6; i++) leaf(x, X + Math.cos(q) * i * 5, Y + Math.sin(q) * i * 5, 1.57 + (i - 2.5) * .42 + R(-.15, .15), R(44, 66), R(4.5, 6.5), [0x9db06a, 0x86995a, 0xb4c680, 0x73864c][i & 3], 0); } },
};
export function plants({ Geo, broad, grown, palm, tuft, bush, crown, puffs, trunk, join, rgb, R, stones }) {
  // Dattelpalme: kräftiger geringelter Stamm, volle Krone, darunter orange Fruchtstände
  const date = (h, r, lean) => k => { const [g] = palm(h, r, lean)(k), tx = h * lean, P = [[0, -.1, 0, .17]]; for (let i = 1; i <= 9; i++) { const f = i / 9; P.push([tx * f * f, h * f - .05, 0, .115 - f * .02], [tx * f * f, h * f, 0, .092 - f * .015]); } const B = []; for (let i = 0; i < 5; i++) { const a = i / 5 * 6.283 + .4; B.push([tx + Math.cos(a) * .2, h - .22, Math.sin(a) * .2, .1, 1.7]); } crown(g, B, 14, 6, .1, 0xffb050, k); return [g, trunk(P, 0x9c7a55, 7)]; };
  const bamboo = (n, h) => k => { const g = new Geo(), L = [], B = []; for (let i = 0; i < n; i++) { const a = i * 2.4, r = .16 + .1 * Math.sqrt(i), x = Math.cos(a) * r, z = Math.sin(a) * r, H = h * R(.78, 1.08), lx = Math.cos(a) * .24, lz = Math.sin(a) * .24, P = []; for (let j = 0; j <= 6; j++) { const f = j / 6; P.push([x + lx * f * f, H * f, z + lz * f * f, .042 * (1 - f * .45)]); } L.push(trunk(P, [0x9fb45a, 0x86a24c, 0xb8bf6a][i % 3], 5)); for (const f of [.55, .74, .95]) B.push([x + lx * f * f * 1.3, H * f, z + lz * f * f * 1.3, .26 + f * .1, .8]); } crown(g, k < .7 ? B.filter((_, i) => i % 2) : B, 13, 6, .34, 0xc3dc7c, k); return [g, join(L)]; };
  const spire = (h, r, col, n = 5) => k => { const g = new Geo(), B = []; for (let i = 0; i < n; i++) { const f = i / (n - 1); B.push([0, h * (.16 + f * .72), 0, r * (1 - Math.abs(f - .3) * .85), 1.45]); } crown(g, B, 7, 13, r * .95, col, k); return [g, trunk([[0, -.1, 0, .1], [0, h * .4, 0, .06]], 0x6b5743, 6)]; };
  return {
    date: date(3.1, 1.35, .05), date2: date(2.4, 1.2, .16), tama: grown(2.1, 7, 0xb7c08a, 0x7c654c, { id: 12, t0: .2, sp: .8, up: .14, first: 1, len: .8, w: .06, pr: .17, n: 7, s: .3 }), thorny: grown(2.3, 7, 0xc6c070, 0x7a6046, { id: 14, t0: .36, sp: .9, up: .06, len: .72, w: .055, pr: .18, flat: .34, n: 8, s: .32 }),
    aloe: tuft(8, .4, .26, 6, 0x9fbf8a, .12), spiny: bush(.36, 7, 0xd2bd84, .24),
    cherry: grown(2.5, 6, 0xffc4d6, 0x5a4440, { id: 21, t0: .26, sp: .82, up: .16, first: 1, len: .78, w: .07, pr: .175, flat: .74, n: 9, s: .3 }), cherry2: grown(2.2, 6, 0xfff0f2, 0x664d46, { id: 22, t0: .3, sp: .74, up: .2, first: 1, len: .76, w: .065, pr: .17, n: 9, s: .28 }), cherry3: grown(2.8, 6, 0xf79bbb, 0x54403c, { id: 25, t0: .24, sp: .9, up: .08, first: 1, len: .76, w: .07, pr: .17, flat: .66, n: 9, s: .3, tilt: .14 }),
    bamboo: bamboo(7, 3.3), bamboo2: bamboo(5, 2.7), matsu: grown(2.5, 7, 0x88ac74, 0x6a5040, { id: 23, t0: .26, sp: .98, up: .05, first: 1, len: .78, w: .075, pr: .2, flat: .36, n: 9, s: .32, tilt: .2 }), azalea: bush(.42, 6, 0xf07aa4, .2), azalea2: bush(.38, 6, 0xffd9e6, .19),
    spire: spire(3.1, .34, 0x86a06a), spire2: spire(2.5, .28, 0x94ab72), stonep: grown(3.0, 7, 0x8fae62, 0x7d5f48, { id: 31, t0: .46, sp: .62, up: .12, first: 1, len: .62, w: .055, pr: .19, flat: .5, n: 10, s: .34 }), laurel: bush(.5, 14, 0x9ab46c, .24), shrub: bush(.5, 14, 0x8fb45c, .26), rice: tuft(9, .5, .16, 5, 0xc8f07a, .16), lavend: tuft(15, .42, .18, 7, 0xb592e0, .24),
    char: grown(2.6, 12, 0x5d5250, 0x37302e, { id: 41, t0: .3, sp: .6, up: .24, first: 1, len: .76, pr: .16, n: 4, s: .34 }), char2: grown(2.0, 12, 0x6a5c56, 0x413835, { id: 43, t0: .34, sp: .8, up: .1, len: .74, w: .075, pr: .16, n: 4, s: .32, tilt: .22 }), kauri: broad(2.9, .9, 0, 0x9cc060, 0x6a5a4e, { b: 11 }), ohia: grown(2.4, 14, 0xa3be66, 0x6b5a50, { id: 44, t0: .3, sp: .7, up: .2, first: 1, len: .76, pr: .15, n: 7, s: .32 }), rata: grown(2.3, 14, 0xf0644a, 0x5f4e46, { id: 46, t0: .28, sp: .8, up: .16, first: 1, len: .78, pr: .16, n: 7, s: .32 }),
  };
}
extendPlants.WOODS = { desert: [['date', 5], ['date2', 4], ['thorny', 3], ['tama', 3], ['acacia', 2]], sakura: [['cherry', 5], ['cherry2', 3], ['cherry3', 3], ['matsu', 3], ['bamboo', 4], ['bamboo2', 3]], imperial: [['spire', 4], ['olive', 3], ['stonep', 4], ['oak', 3], ['spire2', 2], ['beech', 1]], ash: [['kauri', 3], ['ohia', 4], ['rata', 1], ['char', 2], ['char2', 2]] };
extendPlants.UNDER = { desert: { g: ['dryl', 'grass', 'dryg'], b: ['spiny', 'aloe'], x: ['rice'], f: 'dryg', m: .8 }, sakura: { g: ['grass', 'grass', 'tall'], b: ['azalea', 'fern', 'azalea2'], x: ['rice'], f: 'flower', m: 1.25 }, imperial: { g: ['dryl', 'grass', 'grass'], b: ['laurel', 'lavend', 'bush2'], f: 'lavend', m: 1.1 }, ash: { g: ['grass', 'tall', 'grass'], b: ['fern', 'shrub', 'fern'], f: 'fern', m: 1 } };
export function extendPlants(arr, k) { const T = extendPlants[k]; for (const n in T) arr[lookOf(n)] = T[n]; return arr; }

// ---------- Boden: fruchtbare Erde, Terrassen, Kaiserstraße, Lavabetten und schwarzer Sand als Gewichte und Farbton je Netzpunkt ----------
// soft und S kommen aus terrain.js (weiches Feld aus Zellen); gibt null zurück, wenn die Karte nichts davon braucht
// Kanten zwischen Terrassenstufen je Netzpunkt
function edges(T, N, S) { const n = N * S + 1, o = new Float32Array(n * n), at = (x, y) => (x < 0 || y < 0 || x >= N || y >= N ? 0 : T[y * N + x]); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const u = i / S, v = j / S; let lo = 99, hi = 0; for (const [a, b] of [[-.3, -.3], [.3, -.3], [-.3, .3], [.3, .3]]) { const q = at(Math.floor(u + a), Math.floor(v + b)); lo = Math.min(lo, q); hi = Math.max(hi, q); } o[j * n + i] = hi > lo ? 1 : 0; } return o; }
export function groundB(W, look, soft, S, H) {
  const L = W.M.land, B = LOOK_B[lookKey(look)], N = W.N, ter = W.M.ter; if (!L && !B?.sand) return null;
  const of = f => { const a = new Float32Array(N * N); let any = 0; for (let c = 0; c < N * N; c++) if ((a[c] = f(c))) any = 1; return any ? a : null; }, fld = (f, r) => { const a = of(f); return a ? soft(a, r) : null; }, seed = (W.cfg.seed | 0) + 300;
  // Ohne eigene Bodenkarte ist grün, was an Wasser, Wald, Beeren oder einem Startplatz liegt
  const base = W.P.map(p => p.base).filter(Boolean), soil = L?.soil ? fld(c => L.soil[c], 2.2) : B?.sand ? fld(c => (ter[c] === 1 || ter[c] === 2 || ter[c] === 4 ? 1 : W.res0[c] === 1 || W.res0[c] === 4 ? .8 : base.some(([x, y]) => Math.hypot(c % N - x, ((c / N) | 0) - y) < 8) ? .8 : 0), 4) : null;
  const nx = N * S + 1, step = L?.step ? fld(c => (L.step[c] ? 1 : 0), 1.2) : null, wall = step ? edges(L.step, N, S) : null, road = L?.pfl ? fld(c => L.pfl[c], 1.1) : L?.fast ? fld(c => L.fast[c], 1.1) : null, bed = L?.bed && !L.wan ? fld(c => (L.bed[c] ? 1 : 0), 1.6) : null, hot = L?.cov ? fld(c => (L.cov[c] === 2 ? 1 : 0), 1.9) : null, old = L?.cov ? fld(c => (L.cov[c] === 1 ? 1 : 0), 2) : null, T = [1, 1, 1], ash = lookKey(look) === 'ash';
  return {
    soil, step, wall, road, bed, hot,
    // Halme und Blumen nur, wo etwas wächst
    bare(k) { if ((hot && hot[k] > .1) || (bed && bed[k] > .25) || (road && road[k] > .3)) return true; return !!B?.sand && !(soil && soil[k] > (ash ? .1 : .3)) && !(ash && this.moss(k) > .5); },
    // Was auf dem kahlen Sand liegt: Steine, vereinzelt Dornbüsche oder Farn. add aus terrain.js; true = Zelle ist erledigt
    litter(add, c, X, Z, k, a, b, d, e) {
      // Reis in Reihen auf den Terrassen, an den Kanten Mauersteine
      if (L?.step?.[c]) { if (wall[k] > .3) { if (a < .55) add(c, b < .5 ? 'f_peb' : 'f_peb2', X + (b - .5), Z + (d - .5), .7 + e * .5, e * 6.28, null, .02, true); } else for (let i = 0; i < 4; i++) add(c, 'f_rice', X + (i % 2 ? .37 : -.37) + (b - .5) * .1, Z + (i > 1 ? .37 : -.37) + (d - .5) * .1, .62 + a * .25, (e - .5) * .5, null, 0, true); return true; }
      if (!this.bare(k) || (road && road[k] > .05)) return false; if ((hot && hot[k] > .1) || (bed && bed[k] > .2)) { if (a < .12) add(c, 'f_peb', X + (b - .5), Z + (d - .5), .7 + e * .7, e * 6.28, null, .03, true); return true; } if (a < .03) add(c, b < .5 ? 'f_peb2' : 'f_peb', X + (b - .5), Z + (d - .5), .8 + e, e * 6.28, null, .02, true); else if (a < .042) { add(c, ash ? 'f_fern' : b < .6 ? 'f_spiny' : 'f_aloe', X + (d - .5), Z + (e - .5), .7 + d * .5, e * 6.28, null, 0, true); add(c, 'f_peb', X + (d - .5) + .4, Z + (e - .5) + .3, .7, b * 6.28, null, .02, true); } else if (a < .056) for (let i = 0; i < 3; i++) add(c, ash ? 'f_tall' : 'f_dryg', X + Math.cos(i * 2.1 + e * 6) * .3, Z + Math.sin(i * 2.1 + e * 6) * .3, .6 + d * .4, (e - .5) * .8, null, 0, true); return true; },
    moss(k) { const n = N * S + 1, u = (k % n) / S, v = ((k / n) | 0) / S; return sm(.5, .62, fbm(u / 9, v / 9, seed + 1, 3)); },
    // Pflaster der Kaiserstraße in die Wegekarte (roads.js): verwittert, stellenweise von Erde und Gras überwachsen
    pave(A, n, px) { if (!road) return; const m = N * S + 1, q = S / px; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const u = (i + .5) * q, v = (j + .5) * q, a = u | 0, b = v | 0, k = b * m + a, x = u - a, y = v - b, r = (road[k] * (1 - x) + road[k + 1] * x) * (1 - y) + (road[k + m] * (1 - x) + road[k + m + 1] * x) * y; if (r < .06) continue; const o = noise(i / 11, j / 11, seed + 4), w = noise(i / 4, j / 4, seed + 5), e = Math.min(235, (r * 1.02 + (w - .5) * .22) * 255), p = (j * n + i) * 4; if (A[p + 3] < e) A[p + 3] = e; if (o + w * .25 < .78 && A[p + 1] < 205) A[p + 1] = 205; } },
    // w = [trocken, Waldboden, Sand, Fels] 0–255 ab i, c = Farbton 127 = unverändert
    paint(w, c, i, k, u, v) {
      let g = soil ? soil[k] : 0; const rk = w[i + 3] / 255, n2 = noise(u / 1.9, v / 1.9, seed + 2) - .5; T[0] = T[1] = T[2] = 1;
      if (B?.sand) { let e = sm(.24, .66, g + n2 * .3); if (ash) e = Math.max(e * .85, this.moss(k) * (1 - (bed ? sm(.05, .3, bed[k]) : 0)) * .95); const s = (1 - e) * (1 - rk); w[i + 2] = Math.max(w[i + 2] * (ash ? 1 : 1), s * 255); w[i] *= 1 - s; w[i + 1] *= 1 - s; }
      else if (soil && !step) { const e = sm(.2, .7, g + n2 * .2); T[0] *= 1 - e * .1; T[1] *= 1 + e * .08; if (L.k === 'oasis') w[i] = Math.max(w[i] * (1 - e * .7), (1 - e) * (1 - rk) * 235); }      // karger Boden bleibt auch in anderen Landschaften zu erkennen
      if (step) { const e = sm(.2, .7, step[k]), m = sm(.2, .6, wall[k] + n2 * .15); w[i] *= 1 - e; T[0] *= 1 - e * .12; T[1] *= 1 + e * .1; T[2] *= 1 - e * .1; if (m > 0) { w[i + 1] *= 1 - m; w[i + 2] *= 1 - m; w[i + 3] = Math.max(w[i + 3], m * 215); T[0] *= 1 - m * .16; T[1] *= 1 - m * .2; T[2] *= 1 - m * .2; } }
      // Dünen: Licht- und Schattenseite, feine Streifen quer zum Wind
      if (B?.sand && !ash && rk < .3) { const x = k % nx, q = (x > 0 && x < nx - 1 ? H[k + 1] - H[k - 1] : 0) * .5 + ((H[k + nx] ?? H[k]) - (H[k - nx] ?? H[k])) * .35, s = w[i + 2] / 255 * Math.max(-.3, Math.min(.16, -q * 1.1)); T[0] *= 1 + s * .8; T[1] *= 1 + s; T[2] *= 1 + s * 1.25; }
      if (old) { const e = sm(.12, .6, old[k] + n2 * .25) * (1 - rk); w[i] = Math.max(w[i], e * 190); }
      if (road) { const e = sm(.25, .6, road[k]); w[i] *= 1 - e * .5; }
      // Rand der Lava und Lavabett: dunkles, geborstenes Gestein
      const h = Math.max(hot ? sm(.08, .5, hot[k] + n2 * .16) : 0, bed ? sm(.18, .6, bed[k] + n2 * .3) * .85 : 0); if (h > 0) { w[i] *= 1 - h; w[i + 1] *= 1 - h; w[i + 2] *= 1 - h; w[i + 3] = Math.max(w[i + 3], h * 235); T[0] *= 1 - h * .5; T[1] *= 1 - h * .55; T[2] *= 1 - h * .55; }
      if (T[0] !== 1 || T[1] !== 1) for (let q = 0; q < 3; q++) c[i + q] = Math.min(255, c[i + q] * T[q]);
    },
  };
}
// Der schlafende Riese auf der Minikarte: Wasser unter den Händen, heller Stein für alles Feste, der Leib als grüner Rücken; Spalten schimmern als Naht
const rieseTone = (L, t, i, r, q) => (t === 2 ? [66, 128, 160] : t === 3 && L.cov[i] ? [172, 160, 132] : t || r === 1 ? q : L.bed?.[i] === 1 || L.bed?.[i] === 2 ? q.map(v => v * .72) : q);
// ---------- Minikarte: Bauwerke, Lava, Straße und fruchtbarer Boden; q = Farbe ohne das alles ----------
export function landTone(M, i, look, r, q) {
  const L = M.land, B = LOOK_B[lookKey(look)], t = M.ter[i]; if (!L) return q; if (L.so) return L.ridge?.[i] ? [104 + L.ridge[i] * 9, 98 + L.ridge[i] * 9, 112 + L.ridge[i] * 9].map(v => Math.min(214, v)) : L.dach?.[i] && !t ? [38, 84, 34] : L.fort && t === 3 && L.cov[i] ? [112, 72, 38] : q; if (L.riese) return rieseTone(L, t, i, r, q); if (L.sky) return L.sky.own[i] ? q : skyTone(M, i); if (L.wan && L.bed?.[i] && t === 2) return [168, 150, 112]; if (L.wan && L.k === 'avalanche' && t === 3 && L.cov[i]) return L.ridge[i] ? [198 + L.ridge[i] * 8, 206 + L.ridge[i] * 7, 216 + L.ridge[i] * 6].map(v => Math.min(252, v)) : [120, 126, 136]; if (t === 3 && L.cov[i]) return L.cov[i] === 2 ? [238, 104, 38] : [150, 128, 104]; if (t || r === 1) return q;
  if (L.fast?.[i]) return [222, 206, 174]; if (L.pfl?.[i]) return [196, 180, 148]; if (L.wan) return L.bed?.[i] ? (L.k === 'avalanche' ? q.map(v => v * .82 + 30) : L.k === 'tide' ? [168, 150, 112] : L.bed[i] > 1 ? [q[0] * .82, q[1] * 1.02, q[2] * .7] : [70, 124, 150]) : q; if (L.bed?.[i]) return [126, 58, 46]; if (L.step?.[i]) return [118, 196, 112].map(v => v * (.86 + L.step[i] * .06)); if (L.soil?.[i]) return B?.green || [q[0] * .82, q[1] * .98, q[2] * .74]; return q;
}
