// Lebendige Welt, nur Bild: Vogelschwärme fliegen aus dem Wald auf, wenn ein Heer vorbeizieht oder nahebei gekämpft wird; Fische springen in Seen und Flüssen; tagsüber flattern Schmetterlinge über Blumenwiesen.
// Spuren im Schnee und am Strand, Pfützen nach dem Regen (Himmel im Spiegel, Tropfenringe) und manchmal ein Regenbogen, der fest in der Welt steht, Wetterleuchten im Gewitter, Nebel in Tälern und Senken am Morgen;
// nach der Schlacht zerbrochene Schilde, Speere und Pfeile, darüber Krähen; kleine Fischerboote vor eigenen Häfen, ab und zu segelt eine Kogge aus der Nebelbank am Kartenrand vorbei. Liest nur aus W und der Ansicht und ändert dort nichts; Zufall nur aus fx.rnd() und hash(). Nichts davon ist anwählbar oder steht im Weg.
// view.js ruft tick() nach jedem Takt und frame(dt, on) in jedem Bild. Obergrenzen in CAP ([normal, low]); calm (weniger Bewegung) ohne Blitzlicht.
import * as THREE from 'three';
import { C, UNITS, baseLook } from './data.js'; import { LIB, FOG, FOGS, SUN, SUND, AMB, HAZEC, TIME } from './assets.js'; import { hash, noise } from './num.js'; import { like } from './looks_b.js'; import { J, Quads } from './figs.js'; import { WATER } from './terrain.js'; import { tris } from './shore.js'; import { craft } from './gore.js'; import { T } from './fx.js'; import { play } from './audio.js';
const M = new THREE.Matrix4(), V = new THREE.Vector3(), V2 = new THREE.Vector3(), V3 = new THREE.Vector3(), Q = new THREE.Quaternion(), E = new THREE.Euler(), S = new THREE.Vector3(), YA = new THREE.Vector3(0, 1, 0), WHITE = new THREE.Color(1, 1, 1);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), sm = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }, has = (t, k) => !!UNITS[t]?.tags.includes(k), turn = (a, b, k) => { let d = b - a; d -= Math.round(d / 6.2832) * 6.2832; return a + d * k; };
// Obergrenzen [normal, low]: gleichzeitige Schwärme und Vögel je Schwarm, Spuren, Pfützen, Fische in der Luft, Schmetterlinge, Reste, Krähen, Fischerboote, Talnebel, Regenbogen, Handelsschiffe
export const CAP = { flocks: [4, 2], birds: [14, 6], prints: [900, 0], pools: [140, 40], fish: [3, 1], flies: [18, 0], debris: [160, 50], crows: [9, 4], boats: [6, 2], mist: [1, 0], bow: [1, 0], trader: [1, 1] };

// ---------- Modelle aus Dreiecken (wie die Möwe in shore.js) ----------
const quad = (L, a, b, c, d, col) => { L.push([a, b, c, col], [a, c, d, col]); return L; };
// Quader: Mitte, Größe, Farbe (oben eigene Farbe)
const box = (L, x, y, z, w, h, d, col, top = col) => { const P = i => [x + ((i & 1) - .5) * w, y + ((i >> 1 & 1) - .5) * h, z + ((i >> 2 & 1) - .5) * d]; for (const [f, c] of [[[0, 2, 6, 4], col], [[1, 3, 7, 5], col], [[0, 1, 5, 4], col], [[2, 3, 7, 6], top], [[0, 1, 3, 2], col], [[4, 5, 7, 6], col]]) quad(L, P(f[0]), P(f[1]), P(f[2]), P(f[3]), c); return L; };
// Vierkantstab von a nach b (Ruder, Arme)
const bar = (L, a, b, w, col) => { V.set(b[0] - a[0], b[1] - a[1], b[2] - a[2]); const s = V2.crossVectors(V, Math.abs(V.y) > .9 * V.length() ? V3.set(1, 0, 0) : V3.set(0, 1, 0)).normalize().multiplyScalar(w / 2), t = V3.crossVectors(V, s).normalize().multiplyScalar(w / 2), P = (p, i, j) => [p[0] + s.x * i + t.x * j, p[1] + s.y * i + t.y * j, p[2] + s.z * i + t.z * j]; for (const [i, j, k, l] of [[1, 1, 1, -1], [1, -1, -1, -1], [-1, -1, -1, 1], [-1, 1, 1, 1]]) quad(L, P(a, i, j), P(b, i, j), P(b, k, l), P(a, k, l), col); return L; };
// Handelsschiff: Fahrrinne RD Felder vom Kartenrand; edge(N, Seite, k, d) = Feld k entlang der Seite (0 oben, 1 unten, 2 links, 3 rechts), d Felder vom Rand
export const RD = 5, SC = 1.25; const edge = (N, side, k, d) => side === 0 ? d * N + k : side === 1 ? (N - 1 - d) * N + k : side === 2 ? k * N + d : k * N + N - 1 - d;
const part = (name, p, L) => ({ name, p, v: tris(L) }), lib = (n, L, parts = [], top = .1) => { LIB[n] = { name: n, v: tris(L), parts, smoke: [], fire: [], top }; };
// Krähe im Flug (Flügel wingL/wingR, J[0] hebt beide) und am Boden (Flügel angelegt, Beine)
function crows() {
  if (LIB.a_crow) return; const K = 0x17171c, D = 0x24252d, G = 0x343845, B = 0x2b2622, n = [0, .012, .085], t = [0, .014, -.07], u = [0, .03, .01], r = [.026, .008, 0], b = [0, -.018, 0], l = [-.026, .008, 0];
  const body = () => [[n, r, u, D], [n, u, l, D], [n, l, b, K], [n, b, r, K], [t, u, r, D], [t, l, u, D], [t, b, l, K], [t, r, b, K], [[0, .018, .078], [.013, .01, .085], [-.013, .01, .085], K], [[0, .014, .088], [.008, .007, .09], [0, .003, .125], B], [[0, .014, .088], [-.008, .007, .09], [0, .003, .125], B], [[0, .012, -.055], [.032, .009, -.12], [-.032, .009, -.12], K], [[.032, .009, -.12], [-.032, .009, -.12], [0, .01, -.13], K]];
  const wing = s => [[[0, 0, .034], [0, 0, -.026], [s * .12, .01, -.03], D], [[0, 0, .034], [s * .12, .01, -.03], [s * .12, .01, .028], G], [[s * .12, .01, .028], [s * .12, .01, -.03], [s * .19, .002, -.04], D], [[s * .12, .01, .028], [s * .19, .002, -.04], [s * .2, .002, .008], K], [[s * .2, .002, .008], [s * .19, .002, -.04], [s * .25, -.006, -.03], K], [[s * .19, .002, -.04], [s * .23, -.004, -.055], [s * .25, -.006, -.03], K]];
  lib('a_crow', body(), [part('wingL', [.02, .014, 0], wing(1)), part('wingR', [-.02, .014, 0], wing(-1))], .05);
  const g = body().map(([a, b, c, col]) => [[a[0], a[1] + .05, a[2]], [b[0], b[1] + .05, b[2]], [c[0], c[1] + .05, c[2]], col]); for (const s of [1, -1]) g.push([[s * .024, .072, .04], [s * .03, .06, -.1], [s * .012, .08, -.11], G], [[s * .024, .072, .04], [s * .012, .08, -.11], [s * .006, .082, .02], D]); bar(g, [.012, .035, 0], [.014, 0, .005], .007, 0x3a3226); bar(g, [-.012, .035, 0], [-.014, 0, -.005], .007, 0x3a3226); lib('a_crowg', g, [], .1);
}
// Fisch: silbern, dunkler Rücken, Schwanzflosse als Teil tail (J[7])
function fishes() {
  if (LIB.a_fish) return; const S = 0x9fb0b6, B = 0xe4eaec, D = 0x4a5a62, h = [0, 0, .12], a = [.03, .01, .02], b = [-.03, .01, .02], u = [0, .042, .01], d = [0, -.034, .01], t = [0, .004, -.09];
  lib('a_fish', [[h, a, u, S], [h, u, b, S], [h, d, a, B], [h, b, d, B], [t, u, a, D], [t, b, u, D], [t, a, d, S], [t, d, b, S], [u, [0, .064, -.025], [0, .036, -.055], D], [[.03, .006, .03], [.06, -.012, .0], [.03, -.008, -.01], S], [[-.03, .006, .03], [-.06, -.012, .0], [-.03, -.008, -.01], S]], [part('tail', [0, .004, -.09], [[[0, .004, 0], [0, .055, -.065], [0, .014, -.048], D], [[0, .004, 0], [0, -.045, -.065], [0, -.004, -.048], D]])], .07);
}
// Schmetterlinge: Kohlweißling, Zitronenfalter, Fuchs, Bläuling (im Regenwald groß und blau)
const FLY = [[0xf4f1e6, 0x2c2a28], [0xf2dc4a, 0xc9a42a], [0xe07a2a, 0x2a1e18], [0x5a8ee8, 0x2a4fa8]];
// Größe der Falter und der Spuren (halbe Länge × halbe Breite in m) beim üblichen Spielabstand gut sichtbar; features.mjs (Teil natur) rechnet die Bildpunkte nach
export const FLYS = 1.4, PRINT = { foot: [.12, .2], hoof: [.16, .16], wheel: [.4, .3] };
function flies() {
  if (LIB.a_fly0) return; const B = 0x2a2420; FLY.forEach(([c1, c2], k) => {
    const body = [[[0, .004, .03], [.006, 0, 0], [-.006, 0, 0], B], [[0, .004, -.034], [-.006, 0, 0], [.006, 0, 0], B], [[0, .006, .03], [.003, .008, .05], [.01, .008, .06], B], [[0, .006, .03], [-.003, .008, .05], [-.01, .008, .06], B]];
    const wing = s => [[[0, 0, .012], [s * .05, 0, .05], [s * .092, 0, .022], c1], [[0, 0, .012], [s * .092, 0, .022], [s * .064, 0, -.008], c1], [[0, 0, -.004], [s * .06, 0, -.012], [s * .042, 0, -.056], c1], [[s * .092, 0, .022], [s * .074, 0, .044], [s * .05, 0, .05], c2], [[s * .042, 0, -.056], [s * .06, 0, -.012], [s * .056, 0, -.04], c2]];
    lib('a_fly' + k, body, [part('wingL', [.005, .004, 0], wing(1)), part('wingR', [-.005, .004, 0], wing(-1))], .02);
  });
}
// Ruderboot mit Fischer: Rumpf aus Planken (oben farbig), Bodenbretter, Duchten, Netz und Korkschwimmer am Bug, Ruder als Teile oarL/oarR (J[0] holt durch, J[1] hebt)
function skiff() {
  if (LIB.a_skiff) return; const L = [], Z = [-.46, -.32, -.1, .14, .36, .54], Wd = [.11, .17, .2, .19, .12, 0], G = [.2, .18, .17, .175, .2, .26], K = [.03, .02, .02, .025, .05, .12], P = 0x2f6178, P2 = 0x8c3b2a, Wo = 0x6e4c2e, Dk = 0x4a3424, Rl = 0x3a2818, at = (i, s, k) => [s * Wd[i] * (1 - k * .3), G[i] + (K[i] + .03 - G[i]) * k, Z[i]];
  for (let i = 0; i < 5; i++) for (const s of [1, -1]) { quad(L, at(i, s, 0), at(i + 1, s, 0), at(i + 1, s, .42), at(i, s, .42), i === 4 ? P2 : P); quad(L, at(i, s, .42), at(i + 1, s, .42), at(i + 1, s, 1), at(i, s, 1), Wo); quad(L, at(i, s, 1), at(i + 1, s, 1), [0, K[i + 1], Z[i + 1]], [0, K[i], Z[i]], Dk); const a = at(i, s, 0), b = at(i + 1, s, 0); quad(L, a, b, [b[0] * .86, b[1] + .006, b[2]], [a[0] * .86, a[1] + .006, a[2]], Rl); }
  quad(L, at(0, 1, 0), at(0, -1, 0), at(0, -1, 1), at(0, 1, 1), 0x5a3d26); quad(L, [-.12, .07, -.38], [.12, .07, -.38], [.12, .07, .3], [-.12, .07, .3], 0x8b6a45); for (let i = -2; i <= 2; i++) bar(L, [i * .05, .075, -.38], [i * .05, .075, .3], .006, 0x5e4430);
  box(L, 0, .15, -.03, .38, .025, .08, 0x9a7a50); box(L, 0, .15, .26, .3, .025, .07, 0x9a7a50); box(L, 0, .17, -.4, .2, .02, .06, 0x9a7a50);
  box(L, 0, .25, -.03, .13, .15, .09, 0x6a5a3c, 0x7a6a48); box(L, 0, .185, -.03, .135, .02, .095, 0x3a3026); box(L, 0, .375, -.03, .075, .075, .075, 0xd6a27a); box(L, 0, .42, -.03, .17, .018, .17, 0xd2b46a); box(L, 0, .445, -.03, .085, .04, .085, 0xc4a458); box(L, 0, .175, -.15, .11, .05, .16, 0x4a4a52); box(L, 0, .14, -.24, .1, .07, .05, 0x3a3430);
  for (const s of [1, -1]) bar(L, [s * .07, .3, -.03], [s * .13, .22, -.13], .03, 0x6a5a3c);
  for (const [x, z] of [[-.05, .36], [.04, .4], [0, .32]]) box(L, x, .1, z, .09, .05, .08, 0x5c564a, 0x6a6456); for (const [x, z] of [[.07, .42], [-.08, .3], [.03, .28]]) box(L, x, .14, z, .035, .03, .035, 0xd9b85a);
  const oar = s => bar(bar([], [-s * .16, .03, -.1], [s * .44, -.16, .02], .022, 0x9a7a50), [s * .4, -.14, .0], [s * .52, -.2, .04], .02, 0x8a6a44).concat(box([], s * .48, -.18, .025, .1, .012, .055, 0x8a6a44));
  lib('a_skiff', L, [part('oarL', [.19, .19, -.06], oar(1)), part('oarR', [-.19, .19, -.06], oar(-1))], .45);
}
// Handelsschiff (Kogge): bauchiger Rumpf mit hohem Heck- und Bugkastell, Ladung an Deck, großes helles Rahsegel mit zwei roten Bahnen, schräg angebraßt (von oben auch
// längs der Fahrt gut zu sehen), Wimpel am Topp als Teil cloth (flattert von selbst). Etwa 4 m lang (gezeichnet mit SC = 1,25), Kiel unter der Wasserlinie
function cog() {
  if (LIB.a_trade) return; const L = [], Z = [-1.95, -1.55, -.85, 0, .85, 1.5, 2.02], Wd = [.4, .56, .64, .66, .62, .46, .04], G = [1.02, .9, .78, .74, .8, .95, 1.12], K = [-.1, -.22, -.3, -.32, -.3, -.22, .02], at = (i, s, k) => [s * Wd[i] * (1 - k * .4), G[i] + (K[i] - G[i]) * k, Z[i]];
  for (let i = 0; i < 6; i++) for (const s of [1, -1]) { quad(L, at(i, s, 0), at(i + 1, s, 0), at(i + 1, s, .1), at(i, s, .1), 0x9a6a3a); quad(L, at(i, s, .1), at(i + 1, s, .1), at(i + 1, s, .5), at(i, s, .5), 0x6a4426); quad(L, at(i, s, .5), at(i + 1, s, .5), at(i + 1, s, .62), at(i, s, .62), 0x2f2a26); quad(L, at(i, s, .62), at(i + 1, s, .62), at(i + 1, s, 1), at(i, s, 1), 0x3c2a1c); quad(L, at(i, s, 1), at(i + 1, s, 1), [0, K[i + 1], Z[i + 1]], [0, K[i], Z[i]], 0x2c1e14); }
  quad(L, at(0, 1, 0), at(0, -1, 0), at(0, -1, 1), at(0, 1, 1), 0x5a3a22); quad(L, [-.58, .6, -1.55], [.58, .6, -1.55], [.56, .6, 1.5], [-.56, .6, 1.5], 0x7e5e3a); for (let i = -4; i <= 4; i++) bar(L, [i * .12, .61, -1.5], [i * .12, .61, 1.45], .012, 0x7a5a36);
  box(L, 0, .98, -1.5, 1.02, .4, .78, 0x7a5232, 0xb08a58); for (const s of [1, -1]) bar(L, [s * .5, 1.3, -1.88], [s * .5, 1.3, -1.12], .04, 0x5a3a22); bar(L, [-.5, 1.3, -1.12], [.5, 1.3, -1.12], .04, 0x5a3a22); for (const [x, z] of [[.5, -1.85], [-.5, -1.85], [.5, -1.15], [-.5, -1.15]]) bar(L, [x, 1.18, z], [x, 1.32, z], .04, 0x5a3a22);
  box(L, 0, 1.0, 1.55, .66, .3, .5, 0x7a5232, 0xb08a58); box(L, 0, .45, -2.0, .06, .7, .14, 0x4a3020); bar(L, [0, 1.15, 1.75], [0, 1.45, 2.55], .07, 0x6a4a2c);
  for (const [x, z, w, h, d, c] of [[-.28, .7, .34, .26, .34, 0x9c7a4a], [.18, .62, .3, .2, .3, 0x8a6a3c], [.25, -.55, .36, .3, .4, 0x9c7a4a], [-.3, -.6, .3, .22, .3, 0x7a5a34]]) box(L, x, .6 + h / 2, z, w, h, d, c, c + 0x101008);
  for (const [x, z] of [[.3, .2], [.42, .02], [-.36, -.1]]) box(L, x, .72, z, .16, .22, .16, 0x6a4a2c, 0x8a6a40); quad(L, [-.48, .9, .35], [-.1, .9, .35], [-.1, .9, .95], [-.48, .9, .95], 0x6f7a5a);
  for (const [x, z, y] of [[.05, -1.45, 1.18], [-.3, .3, .6]]) { box(L, x, y + .15, z, .14, .3, .1, 0x4a5a72); box(L, x, y + .35, z, .1, .1, .1, 0xd6a27a); }
  bar(L, [0, .55, .1], [0, 3.55, .1], .1, 0x5a3d26); box(L, 0, 3.22, .1, .26, .16, .26, 0x4a3020);
  const br = .7, cb = Math.cos(br), sb = Math.sin(br), rot = ([x, y, z]) => [x * cb + (z - .1) * sb, y, .1 + (z - .1) * cb - x * sb]; bar(L, rot([-1.32, 3.06, .2]), rot([1.32, 3.06, .2]), .07, 0x6a4a2c); bar(L, rot([-1.22, 1.16, .2]), rot([1.22, 1.16, .2]), .045, 0x6a4a2c);
  const nx = 6, ny = 4, P = (i, j) => { const u = i / nx, w = j / ny; return rot([-1.2 + u * 2.4, 3.02 - w * 1.86, .22 + Math.sin(u * Math.PI) * Math.sin((w * .85 + .12) * Math.PI) * .46]); };
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) quad(L, P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1), i === 1 || i === 4 ? 0xb4472e : (i + j) % 2 ? 0xf4eedf : 0xece4d0);
  for (const s of [1, -1]) { bar(L, [0, 3.5, .1], [s * .62, .95, -.2], .015, 0x3a2a1c); bar(L, rot([s * 1.2, 1.16, .2]), [s * .55, .95, -.9], .015, 0x3a2a1c); } bar(L, [0, 3.5, .1], [0, 1.45, 2.5], .015, 0x3a2a1c);
  lib('a_trade', L, [part('cloth', [0, 3.52, .1], [[[0, .06, 0], [.95, 0, 0], [0, -.08, 0], 0xc0392b], [[0, .06, 0], [.5, .02, 0], [.5, -.02, 0], 0xe0b040]])], 1.2);
}
// Reste nach der Schlacht (50–80 s, wie die Gefallenen): zerbrochene Schilde in drei Farben, gebrochene Speere, geknickte Pfeile (Holz 8, Metall 14, Leder 13 wie in gore.js)
const PAINT = [0x8a3a2c, 0x3a5878, 0xa88a3e], WOOD = 0x6f4a2a, PALE = 0xb08a5a, STEEL = 0xb9c0c6;
function props() {
  PAINT.forEach((p, i) => craft('w_shard' + i, [[-.085, .012, .02, .09, .02, .3, p, 8, .05], [.012, .012, -.01, .09, .02, .26, 0x8a6238, 8, -.04], [.105, .012, .05, .08, .02, .15, p, 8, .12], [.12, .01, -.06, .02, .014, .09, PALE, 8, .5], [-.07, .01, -.17, .016, .014, .07, PALE, 8, -.4], [-.02, .03, .02, .08, .03, .08, STEEL, 14, 0, 1], [-.135, .02, 0, .022, .022, .26, 0x5a4030, 13, .15], [.15, .016, .12, .016, .01, .06, PALE, 8, 1.1]]));
  craft('w_spear2', [[0, .014, .05, .018, .018, .5, WOOD, 8], [0, .016, .34, .035, .012, .1, STEEL, 14], [.006, .013, -.21, .008, .012, .05, PALE, 8, .3], [-.006, .013, -.22, .006, .01, .04, PALE, 8, -.35], [.14, .014, -.24, .018, .018, .3, WOOD, 8, .9], [.25, .013, -.15, .008, .012, .05, PALE, 8, .6]]);
  const arrow = (x, z, r, l = .26) => { const s = -Math.sin(r), c = Math.cos(r); return [[x, .01, z, .008, .008, l, 0x9a7a50, 8, r], [x + s * l * .5, .011, z + c * l * .5, .012, .008, .03, STEEL, 14, r], [x - s * l * .46, .012, z - c * l * .46, .03, .004, .05, 0xe8e2d4, 13, r]]; };
  craft('w_arrows', [...arrow(0, 0, .3), ...arrow(.09, .05, -.5, .2), ...arrow(-.08, -.04, 1.2, .14), [-.04, .01, .09, .008, .008, .12, 0x9a7a50, 8, 1.9], [.02, .01, -.12, .008, .008, .1, 0x9a7a50, 8, -1.3]]);
}

// ---------- Bodenbilder: Fußspuren und Pfützen. Bogen 4 × 4: 0 linker Fuß, 1 rechter Fuß, 2 Huf, 3 Radspur, 4–7 Pfützen (Höhe, der Schwellwert lässt sie trocknen) ----------
let sheet = null; function atlas() {
  if (sheet) return sheet; const n = 64, w = n * 4, px = new Uint8Array(w * w * 4), ell = (x, y, cx, cy, rx, ry) => Math.hypot((x - cx) / rx, (y - cy) / ry);
  const foot = s => (x, y) => { x *= s; return Math.max(sm(1, .55, ell(x, y, .05, .2, .62, .62)), sm(1, .5, ell(x, y, -.02, -.55, .5, .36))) * (.8 + .2 * sm(.7, -.4, y)); };
  const hoof = (x, y) => sm(.2, .05, Math.abs(Math.hypot(x, y * 1.08) - .6)) * sm(-.6, -.25, y) + sm(.45, .2, Math.hypot(x, y + .05)) * .35, track = (x, y) => Math.max(sm(.2, .06, Math.abs(x - .55)), sm(.2, .06, Math.abs(x + .55))) * sm(1, .75, Math.abs(y));
  const pool = k => { const L = []; for (let i = 0; i < 6; i++) { const a = hash(k, i, 1) * 6.283, d = hash(k, i, 2) * .4; L.push([Math.cos(a) * d, Math.sin(a) * d, .3 + hash(k, i, 3) * .28]); } return (x, y) => { let h = 0; for (const [u, v, r] of L) h = Math.max(h, 1 - Math.hypot(x - u, y - v) / (r * 1.7)); return clamp(h + (noise(x * 5 + k * 7, y * 5, 31) - .5) * .16, 0, 1) * sm(1, .8, Math.max(Math.abs(x), Math.abs(y))); }; };
  [foot(1), foot(-1), hoof, track, pool(1), pool(2), pool(3), pool(4)].forEach((f, k) => { const ox = k % 4 * n, oy = (k >> 2) * n; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const v = clamp(f((i + .5) / n * 2 - 1, (j + .5) / n * 2 - 1), 0, 1) * 255, q = ((oy + j) * w + ox + i) * 4; px[q] = px[q + 1] = px[q + 2] = v; px[q + 3] = 255; } });
  const t = sheet = new THREE.DataTexture(px, w, w, THREE.RGBAFormat); t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t;
}
// aA = Ort und Drehung, aB = halbe Größe, Bild, Art (0 Schnee, 1 Sand), aC = Geburt, Dauer, Stärke, aD = Neigung des Bodens
const DVS = `attribute vec4 aA, aB, aC; attribute vec2 aD; uniform float uT; varying vec2 vU, vQ; varying vec3 vS, vW;
void main() { float age = uT - aC.x; if ( age < 0. || age > aC.y ) { gl_Position = vec4( 2., 2., 2., 1. ); return; } vec2 q = position.xy * aB.xy; float a = cos( aA.w ), b = sin( aA.w ); q = vec2( a * q.x + b * q.y, a * q.y - b * q.x ); vW = vec3( aA.x + q.x, aA.y + dot( q, aD ) + .012, aA.z + q.y ); vQ = position.xy; vU = ( vec2( mod( aB.z, 4. ), floor( aB.z / 4. ) ) + ( position.xy * .97 * .5 + .5 ) ) / 4.; vS = vec3( age / aC.y, aC.z, aB.w );
 vec4 c = viewMatrix * vec4( vW, 1. ); gl_Position = projectionMatrix * c; vec4 e = projectionMatrix * ( c + vec4( 0., 0., .07, 0. ) ); gl_Position.z = e.z / e.w * gl_Position.w; }`;
// Spur: dunkelt den Boden darunter ab (Mischung dst × src), im Schnee blaugrau, im Sand dunkelbraun (beim üblichen Abstand deutlich, aber nicht schwarz); vergeht zum Ende hin
const PFS = `uniform sampler2D uA, uFog; uniform float uFogS; varying vec2 vU, vQ; varying vec3 vS, vW;
void main() { float h = texture2D( uA, vU ).r, k = h * vS.y * ( 1. - smoothstep( .45, 1., vS.x ) ) * smoothstep( .2, .9, texture2D( uFog, vW.xz * uFogS ).r ); if ( k < .01 ) discard; vec3 t = vS.z < .5 ? vec3( .5, .58, .76 ) : vec3( .58, .47, .35 ); gl_FragColor = vec4( mix( vec3( 1. ), t, min( 1., k * 1.15 ) ), 1. ); }`;
// Pfütze: spiegelt den Himmel (Dunst am Horizont, Blau nach oben, ziehende Wolken, im Regen grau verhangen) und den Sonnenglanz; am flachen Rand scheint der Schlamm durch, darum ein dunkler nasser Rand.
// Trocknet von außen (uPud): erst schrumpft das Wasser (th), der nasse Fleck (tw) bleibt länger. Im Regen (uRain) setzen Tropfen Ringe, die sich ausbreiten und vergehen
const WFS = `uniform sampler2D uA, uFog; uniform float uFogS, uPud, uT, uRain; uniform vec3 uSun, uSunD, uAmb, uSky; varying vec2 vU, vQ; varying vec3 vS, vW;
float hs( vec2 p ) { return fract( sin( dot( p, vec2( 127.1, 311.7 ) ) ) * 43758.5453 ); } float ns( vec2 p ) { vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3. - 2. * f ); return mix( mix( hs( i ), hs( i + vec2( 1., 0. ) ), f.x ), mix( hs( i + vec2( 0., 1. ) ), hs( i + 1. ), f.x ), f.y ); }
vec3 drop( vec2 p, float s ) { vec2 i = floor( p ), f = fract( p ) - .5; float t = uT * .9 + hs( i + s ) * 9., a = fract( t ), m = floor( t ); vec2 q = f - ( vec2( hs( i + m + s ), hs( i - m + 7.3 ) ) - .5 ) * .5; float r = length( q ), e = r - .04 - a * .36, w = smoothstep( .075, .01, abs( e ) ) * ( 1. - a ) * ( 1. - a ); return vec3( q / max( r, .02 ) * w * sign( e ), w ); }
void main() { float h = texture2D( uA, vU ).r, d = clamp( uPud * vS.y, 0., 1. ), th = mix( .88, .42, d ), tw = mix( .94, .02, sqrt( d ) ), a = smoothstep( th, th + .04, h ), wet = smoothstep( tw, max( tw + .03, th ), h ) * ( 1. - a ), fv = smoothstep( .2, .9, texture2D( uFog, vW.xz * uFogS ).r ); if ( ( a + wet ) * fv < .01 ) discard;
 vec3 rr = ( drop( vW.xz * 1.7, 0. ) + drop( vW.xz * 2.3 + 5.7, 3. ) * .85 + drop( vW.xz * 2.9 - 3.1, 6. ) * .7 ) * uRain; vec2 g = rr.xy * .8 + ( vec2( ns( vW.xz * 1.7 + uT * .15 ), ns( vW.zx * 1.9 - uT * .12 ) ) - .5 ) * .05;
 vec3 v = normalize( cameraPosition - vW ), n = normalize( vec3( g.x, 1., g.y ) ), r = reflect( - v, n ); float fr = .42 + .5 * pow( 1. - max( 0., dot( v, n ) ), 3. ), sp = pow( max( 0., dot( r, uSunD ) ), 240. ), L = length( uAmb ) * .62 + .1;
 vec2 cp = r.xz / max( r.y, .2 ) * .8 + vW.xz * .7 + uT * vec2( .03, .012 ); float cl = smoothstep( .36, .72, ns( cp ) * .65 + ns( cp * 2.3 + 4.1 ) * .35 ) * ( 1. - uRain * .7 );
 vec3 sky = mix( uSky * .8 + .02, vec3( .34, .55, .9 ) * L * .85, smoothstep( .1, .95, r.y ) ); sky = mix( sky, vec3( .96, .97, 1. ) * L * .95 + uSun * .04, cl * .85 ); sky = mix( sky, vec3( .3, .35, .42 ) * L * .85, uRain * .8 );
 vec3 c = mix( vec3( .15, .115, .08 ) * uAmb, sky, fr * ( .3 + .7 * smoothstep( th, th + .3, h ) ) ) + uSun * sp * 2.4 + sky * rr.z * .9; c = mix( vec3( .05, .038, .026 ) * uAmb, c, a / max( a + wet, .001 ) ); gl_FragColor = vec4( c, ( a * .94 + wet * sqrt( wet ) * .55 ) * fv );
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`;
// Talnebel: Fläche über den Senken (y = geglätteter Boden + Saum, aK = Tiefe der Senke), zwei Lagen, zieht langsam
const MVS = `attribute float aK; uniform float uL; varying vec3 vW; varying float vK; void main() { vec3 p = position; p.y -= uL * aK * .45; vK = aK * ( 1. - uL * .45 ); vec4 w = modelMatrix * vec4( p, 1. ); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`;
const MFS = `uniform sampler2D uFog; uniform float uFogS, uT, uM, uL; uniform vec3 uSun, uAmb; varying vec3 vW; varying float vK;
float hs( vec2 p ) { return fract( sin( dot( p, vec2( 127.1, 311.7 ) ) ) * 43758.5453 ); } float ns( vec2 p ) { vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3. - 2. * f ); return mix( mix( hs( i ), hs( i + vec2( 1., 0. ) ), f.x ), mix( hs( i + vec2( 0., 1. ) ), hs( i + 1. ), f.x ), f.y ); }
void main() { vec2 p = vW.xz; float n = ns( p * .09 + vec2( uT * .012, uT * .007 ) + uL * 3.7 ) * .62 + ns( p * .27 - vec2( uT * .02, - uT * .015 ) ) * .38, a = smoothstep( .1, .75, vK ) * smoothstep( .28, .72, n ) * uM * .5 * smoothstep( .2, .7, texture2D( uFog, p * uFogS ).r ); if ( a < .01 ) discard;
 vec3 c = mix( vec3( .9, .92, .95 ), vec3( 1., .93, .84 ), .35 ) * ( uAmb * .7 + uSun * .35 ); gl_FragColor = vec4( c, a );
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`;
// Regenbogen als Ding in der Welt: Ring in einer senkrechten Ebene, Mitte unter dem Boden (nur ein Bogenstück ragt heraus). Innen violett, außen rot, darüber schwach der
// Nebenbogen mit umgekehrten Farben, innen etwas heller. Die Füße blenden zum Boden hin aus (uY = Boden, uR = Halbmesser); Hügel, Bäume und Häuser davor verdecken ihn
const BVS = 'varying vec2 vP; varying vec3 vW; void main() { vP = position.xy; vec4 w = modelMatrix * vec4( position, 1. ); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }';
const BFS = `uniform float uK, uY, uR; varying vec2 vP; varying vec3 vW; vec3 hue( float h ) { return clamp( abs( mod( h * 6. + vec3( 0., 4., 2. ), 6. ) - 3. ) - 1., 0., 1. ); }
void main() { float r = length( vP ), u = ( r - .925 ) / .075, u2 = ( r - 1.11 ) / .1; vec3 c = vec3( 0. ); if ( u > 0. && u < 1. ) c += hue( ( 1. - u ) * .78 ) * sin( u * 3.1416 ) * .3; if ( u2 > 0. && u2 < 1. ) c += hue( u2 * .78 ) * sin( u2 * 3.1416 ) * .1;
 c += vec3( .85, .9, 1. ) * smoothstep( .925, .7, r ) * smoothstep( .45, .85, r ) * .03; float f = smoothstep( uY - .3, uY + uR * .2, vW.y ); if ( f * uK < .003 ) discard; gl_FragColor = vec4( c * uK * f, 1. ); }`;

export class Nature {
  constructor(v) {
    this.v = v; this.low = !!v.o.low; this.s = v.scene; crows(); fishes(); flies(); skiff(); cog(); props();
    this.flocks = []; this.quiet = []; this.stir = []; this.jumps = []; this.fishT = 0; this.sites = []; this.debris = []; this.boats = new Map(); this.lanes = []; this.laneT = 0; this.trader = null; this.tradeT = 30; this.boltT = 3; this.later = []; this.wasRain = 0; this.pud = 0; this.rk = 0; this.bowT = -99; this.foot = new Map(); this.poolT = -9; this.at = [0, 0, 0]; this.meadows = null; this.mT = 0;
    const U = (o = {}) => ({ uA: { value: atlas() }, uT: TIME, uFog: FOG, uFogS: FOGS, ...o });
    this.prints = this.cap('prints') ? new Quads(this.s, { aA: 4, aB: 4, aC: 4, aD: 2 }, new THREE.ShaderMaterial({ vertexShader: DVS, fragmentShader: PFS, uniforms: U(), transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, side: THREE.DoubleSide }), 64, 1) : null; this.pi = 0;
    this.pools = new Quads(this.s, { aA: 4, aB: 4, aC: 4, aD: 2 }, new THREE.ShaderMaterial({ vertexShader: DVS, fragmentShader: WFS, uniforms: U({ uPud: { value: 0 }, uRain: { value: 0 }, uSun: SUN, uSunD: SUND, uAmb: AMB, uSky: HAZEC }), transparent: true, depthWrite: false, side: THREE.DoubleSide }), 32, 1);
    this.bow = this.cap('bow') ? new THREE.Mesh(new THREE.RingGeometry(.9, 1.24, 160, 1, 0, Math.PI), new THREE.ShaderMaterial({ vertexShader: BVS, fragmentShader: BFS, uniforms: { uK: { value: 0 }, uY: { value: 0 }, uR: { value: 1 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })) : null; if (this.bow) { this.bow.visible = false; this.bow.renderOrder = 8; this.s.add(this.bow); } this.bowA = null;
    this.mist = this.cap('mist') ? this._mist() : null;
  }
  get W() { return this.v.W; }
  // low gilt ab Spielstart (Puffer), wird es mitten im Spiel eingeschaltet, fällt trotzdem gleich alles Schwere weg; calm gilt sofort
  get lo() { return this.low || !!this.v.o.low; }
  get calm() { return !!this.v.o.calm; }
  cap(k) { return CAP[k][this.lo ? 1 : 0]; }
  drop() { this.prints?.drop(); this.pools.drop(); if (this.bow) { this.bow.removeFromParent(); this.bow.geometry.dispose(); this.bow.material.dispose(); } if (this.mist) { for (const m of this.mist.L) m.removeFromParent(); this.mist.L[0].geometry.dispose(); for (const m of this.mist.L) m.material.dispose(); } }

  // ---------- nach jedem Takt: Unruhe sammeln, Spuren setzen, Gefallene zählen ----------
  tick() {
    const W = this.W, v = this.v, fx = v.fx, t = fx.t, ter = v.ter; if (!W || !ter) return; const reach = v.span * 1.1 + 9, up = v.zoom * 1.25 + 10, near = (x, z) => Math.abs(x - v.tx) < reach && z - v.tz < up * .62 && v.tz - z < up;
    for (const e of W.ev) {
      if (e[0] === 'die') { const [, , k, p, x, z] = e; if (has(k, 'ship') || W.ter[W.pf.cell(x, z)] === 1) continue; this._fallen(k, x, z); if (near(x, z)) this.stir.push([x, z]); }
      else if (e[0] === 'bang' || e[0] === 'boom') { const x = e[0] === 'bang' ? e[3] : e[1], z = e[0] === 'bang' ? e[4] : e[2]; if (near(x, z)) this.stir.push([x, z]); }
      else if (e[0] === 'hit' && W.t % 3 === 0) { const u = W.id.get(e[1]); if (u && near(u.x, u.y)) this.stir.push([u.x, u.y]); }
    }
    // Heer auf dem Marsch: sechs und mehr Truppen in Bewegung auf einem Fleck von 6 × 6 Feldern
    const snow = baseLook(W.cfg.look) === 2 || v.jahr?.now?.snow > .6, march = W.t % 10 === 0 ? new Map() : null, P = this.prints, dense = v.zoom < 62;
    for (const u of W.U) {
      if (u.dead || u.in || u.mvd !== W.t || has(u.t, 'ship')) continue; const foot = !has(u.t, 'cav') && !has(u.t, 'beast') && !has(u.t, 'siege') && u.t !== 'trader' && u.t !== 'yurt' && u.t !== 'zelt' && u.t !== 'wagon';
      if (u.t !== 'worker' && foot && W.t % 8 === 0) ter.roads?.tread(W.pf.cell(u.x, u.y), 1);
      if (!near(u.x, u.y)) continue; if (march && u.t !== 'worker' && UNITS[u.t]?.atk) { const k = ((u.y / 9) | 0) * 4096 + ((u.x / 9) | 0), q = march.get(k); if (q) { q[0] += u.x; q[1] += u.y; q[2]++; } else march.set(k, [u.x, u.y, 1]); }
      if (!P || !dense || this.lo) continue; const c = W.pf.cell(u.x, u.y); if (W.ter[c] || W.deck[c] || W.occ[c] || !v.sees(u.x, u.y)) continue; const sand = !snow && this._sand(u.x, u.y); if (!snow && !sand) { this.foot.delete(u.id); continue; }
      let f = this.foot.get(u.id); if (!f) { this.foot.set(u.id, f = { x: u.x, z: u.y, s: 0 }); continue; } const dx = u.x - f.x, dz = u.y - f.z, d = Math.hypot(dx, dz), wheel = !foot && !has(u.t, 'cav') && !has(u.t, 'beast'), step = foot ? .42 : wheel ? .45 : .6; if (d < step) continue; if (d > 2.5) { f.x = u.x; f.z = u.y; continue; }
      const a = Math.atan2(dx, dz), side = foot ? (f.s ? 1 : -1) * .1 : 0, x = u.x + Math.cos(a) * side, z = u.y - Math.sin(a) * side; f.x = u.x; f.z = u.y; f.s ^= 1; this._print(x, z, a, foot ? f.s : wheel ? 3 : 2, foot ? PRINT.foot : wheel ? PRINT.wheel : PRINT.hoof, sand ? 1 : 0, snow ? 55 : 32);
    }
    if (march) for (const [, [x, z, n]] of march) if (n >= 6) this.stir.push([x / n, z / n, 1]);
    if (W.t % 50 === 0) for (const id of this.foot.keys()) if (!W.id.get(id)) this.foot.delete(id);
    if (this.stir.length) this._scare(t);
  }
  // Liegt hier Sand (Ufer und Strand)? Wie der Boden in terrain.js: nasses Feld in Ufernähe, in der Karibik breiter
  _sand(x, z) { const T = this.v.ter, k = Math.round(z / C * 2) * T.nx + Math.round(x / C * 2), w = Math.max(T.wt[k] || 0, (T.wb?.[k] || 0) * 1.5); return w > .22; }
  _print(x, z, a, tile, [sx, sz], kind, life) { const P = this.prints, n = CAP.prints[0], i = this.pi, gy = this.v.fx.gy, e = .25; this.pi = (i + 1) % n; while (P.n <= i) P.next(); const k = i * P.k, A = P.a; A[k] = x; A[k + 1] = gy(x, z); A[k + 2] = z; A[k + 3] = a; A[k + 4] = sx; A[k + 5] = sz; A[k + 6] = tile; A[k + 7] = kind; A[k + 8] = this.v.fx.t; A[k + 9] = life; A[k + 10] = .85 + hash(i, 3) * .15; A[k + 11] = 0; A[k + 12] = (gy(x + e, z) - gy(x - e, z)) / (2 * e); A[k + 13] = (gy(x, z + e) - gy(x, z - e)) / (2 * e); this.plo = Math.min(this.plo ?? i, i); this.phi = Math.max(this.phi ?? 0, i + 1); }

  // ---------- Vögel fliegen auf: Wald in der Nähe der Unruhe, je Gegend höchstens alle 40 s ----------
  _scare(t) {
    const W = this.W, N = W.N, v = this.v; this.quiet = this.quiet.filter(q => t - q[2] < 40); let n = 0;
    for (const [x, z, army] of this.stir.splice(0)) {
      if (this.flocks.length >= this.cap('flocks') || n++ > 6) break; if (this.quiet.some(q => Math.hypot(q[0] - x, q[1] - z) < 12)) continue; const cx = (x / C) | 0, cz = (z / C) | 0; let best = -1, bd = 1e9;
      for (let j = -5; j <= 5; j++) for (let i = -5; i <= 5; i++) { const X = cx + i, Y = cz + j, c = Y * N + X; if (X < 1 || Y < 1 || X >= N - 1 || Y >= N - 1 || W.res[c] !== 1) continue; const d = Math.abs(Math.hypot(i, j) - (army ? 2.5 : 3)) + hash(c, t | 0, 5); if (d < bd) { bd = d; best = c; } }
      if (best < 0) continue; const fx0 = (best % N + .5) * C, fz = (((best / N) | 0) + .5) * C; if (!v.sees(fx0, fz)) continue; this.quiet.push([fx0, fz, t]); let dx = fx0 - x, dz = fz - z; const l = Math.hypot(dx, dz) || 1; dx /= l; dz /= l; const m = Math.min(this.cap('birds'), 7 + Math.floor(v.fx.rnd() * 9));
      this.flocks.push({ x: fx0, z: fz, y: v.fx.gy(fx0, fz) + 2.2, dx, dz, t0: t, n: m, id: best });
    }
  }
  // Ein Schwarm: steigt gestaffelt aus den Kronen, fliegt mit schnellen Schlägen davon und breitet sich aus
  _flocks(on) {
    const v = this.v, t = v.fx.t; this.flocks = this.flocks.filter(f => t - f.t0 < 12); for (const f of this.flocks) {
      if (!on(f.x, f.z) && !on(f.x + f.dx * 20, f.z + f.dz * 20)) continue; for (let i = 0; i < f.n; i++) {
        const h = k => hash(f.id, i, k), a = t - f.t0 - h(1) * .9; if (a < 0) continue; const sp = 3.2 + h(2) * 1.6, sx = (h(3) - .5) * 1.4, w = h(4) * 6.28, ox = -f.dz * (sx + (h(5) - .5) * a * .9), oz = f.dx * (sx + (h(5) - .5) * a * .9), dist = sp * a + a * a * .25, x = f.x + f.dx * dist + ox + Math.sin(t * 2.1 + w) * .25, z = f.z + f.dz * dist + oz + Math.cos(t * 1.7 + w) * .25, y = f.y + (h(6) - .5) * .8 + Math.min(a * 2.6, 2.2 + a * .7) + Math.sin(t * 3 + w) * .12;
        J.fill(0); J[0] = Math.sin(t * (15 + h(7) * 4) + w) * .75; M.compose(V.set(x, y, z), Q.setFromEuler(E.set(-.18, Math.atan2(f.dx + ox * .05, f.dz + oz * .05), Math.sin(t * 2 + w) * .15, 'YXZ')), S.setScalar(1.6 + h(8) * .4)); v.put('a_bird', M, WHITE, 0, 0, f.id + i);
      }
    } J.fill(0);
  }
  // ---------- Fische springen in Seen, Flüssen und Fischgründen ----------
  _fish(on) {
    const v = this.v, W = this.W, fx = v.fx, t = fx.t, N = W.N, T = v.ter; this.jumps = this.jumps.filter(q => t - q.t0 < q.d);
    if (t > this.fishT && v.zoom < 60 && !W.jz?.st) { this.fishT = t + (this.lo ? fx.r(4, 8) : fx.r(1.2, 3.2)); if (this.jumps.length < this.cap('fish')) for (let k = 0; k < 14; k++) {
      const x = v.tx + fx.r(-1, 1) * v.span, z = v.tz + fx.r(-.9, .5) * v.zoom, c = W.pf.cell(x, z); if (x < 2 || z < 2 || x > N * C - 2 || z > N * C - 2 || W.ter[c] !== 1 || W.deck[c] || !on(x, z) || !v.sees(x, z)) continue; if (T.seaC?.[c] && W.res[c] !== 6) continue; if (![1, -1, N, -N, N + 1, N - 1, -N + 1, -N - 1].every(d => W.ter[c + d] === 1 && !W.deck[c + d])) continue;
      const a = fx.rnd() * 6.283, s = .9 + fx.rnd() * .5; this.jumps.push({ x, z, a, s, t0: t, d: .7 + s * .12, h: .32 + fx.rnd() * .28, l: .55 + fx.rnd() * .35, id: c }); fx.splash(x - Math.sin(a) * .3, WATER, z - Math.cos(a) * .3, .2); break; } }
    for (const q of this.jumps) {
      const k = (t - q.t0) / q.d, sa = Math.sin(q.a), ca = Math.cos(q.a), u = (k - .5) * q.l, x = q.x + sa * u, z = q.z + ca * u, y = WATER - .05 + Math.sin(k * Math.PI) * q.h, pitch = -Math.atan2(Math.cos(k * Math.PI) * Math.PI * q.h, q.l);
      if (!q.in && k > .9) { q.in = 1; fx.splash(x, WATER, z, .24); } J.fill(0); J[7] = Math.sin(t * 30 + q.id) * .5; M.compose(V.set(x, y, z), Q.setFromEuler(E.set(pitch, q.a, Math.sin(k * 6) * .2, 'YXZ')), S.setScalar(1.35 * q.s)); v.put('a_fish', M, WHITE, 0, 0, q.id);
    } J.fill(0);
  }
  // ---------- Schmetterlinge: tagsüber, ohne Regen, nicht im Winter, über Blumen (im Regenwald über Farn) ----------
  // Beim üblichen Abstand (Zoom 34) knapp 10 Bildpunkte Spannweite: leicht vergrößert, aber deutlich kleiner als ein Mann, Flügel meist offen (kurze Schläge, längeres Gleiten), damit sie von oben als Farbtupfer lesbar sind
  _flies(on) {
    const v = this.v, W = this.W, L = v.light, t = v.fx.t, look = baseLook(W.cfg.look), n = this.cap('flies'); if (!n || look === 2 || look === 3 || v.jahr?.now?.snow > .2 || v.zoom > 50 || L.night > .04 || L.gloom > .15 || L.hour < .26 || L.hour > .74) return;
    if (!this.meadows || t > this.mT) { this.mT = t + 60; const B = new Map(), want = look === 4 ? /^f_fern/ : /^f_flower/; for (const [, A] of v.ter.at) for (const e of A) if (want.test(e.name)) { const k = ((e.q[1] / 6) | 0) * 4096 + ((e.q[0] / 6) | 0), b = B.get(k); if (b) { b[0] += e.q[0]; b[1] += e.q[1]; b[2]++; } else B.set(k, [e.q[0], e.q[1], 1, k]); } this.meadows = [...B.values()].filter(b => b[2] >= 2).map(b => ({ x: b[0] / b[2], z: b[1] / b[2], id: b[3] })); }
    const S2 = this.meadows.filter(m => on(m.x, m.z) && v.sees(m.x, m.z)).sort((a, b) => Math.hypot(a.x - v.tx, a.z - v.tz) - Math.hypot(b.x - v.tx, b.z - v.tz)); let k = 0;
    for (const m of S2) for (let i = 0; i < (look === 1 ? 2 : 3) && k < n; i++, k++) {
      const h = j => hash(m.id, i, j), p = h(1) * 6.28, w1 = .35 + h(2) * .3, w2 = .5 + h(3) * .4, r = 1 + h(4) * 1.4, x = m.x + Math.sin(t * w1 + p) * r + Math.sin(t * 1.7 + p * 2) * .25, z = m.z + Math.cos(t * w2 + p) * r * .8 + Math.cos(t * 2.3 + p) * .25, dx = Math.cos(t * w1 + p) * w1 * r, dz = -Math.sin(t * w2 + p) * w2 * r * .8, glide = Math.sin(t * .9 + p * 3) > .35;
      J.fill(0); J[0] = glide ? .22 + Math.sin(t * 2.2 + p) * .08 : Math.sin(t * 17 + p * 9) * .75 + .2; const y = v.fx.gy(x, z) + .45 + h(5) * .4 + Math.sin(t * 3.1 + p) * .16 + Math.max(0, Math.sin(t * 13 + p)) * .06; M.compose(V.set(x, y, z), Q.setFromEuler(E.set(-.2, Math.atan2(dx, dz), Math.sin(t * 1.3 + p) * .12, 'YXZ')), S.setScalar(FLYS * (look === 4 ? 1.25 : 1)));
      v.put('a_fly' + (look === 4 ? 3 : Math.floor(h(6) * 3)), M, WHITE, 0, 0, m.id + i);
    } J.fill(0);
  }

  // ---------- Schlachtfeld: Gefallene zählen, Reste verstreuen, Krähen kreisen danach ----------
  _fallen(k, x, z) {
    const v = this.v, t = v.fx.t; let s = this.sites.find(q => Math.hypot(q.x - x, q.z - z) < 7); if (!s) { if (this.sites.length > 7) this.sites.shift(); this.sites.push(s = { x, z, n: 0, t0: t, last: t, id: (x * 7 + z * 13) | 0 }); } s.x += (x - s.x) / (s.n + 1); s.z += (z - s.z) / (s.n + 1); s.n++; s.last = t;
    const u = UNITS[k], fx = v.fx; if (!u || has(k, 'beast') || has(k, 'siege') || has(k, 'wagon') || has(k, 'trader')) return; const L = [];
    // Fußvolk mit Schild verliert Schildstücke, Speerträger und Lanzenreiter Schaft und Spitze, überall liegen ein paar abgeknickte Pfeile
    if (has(k, 'inf') && has(k, 'melee') && k !== 'lands' && fx.rnd() < .55) L.push('w_shard' + Math.floor(fx.rnd() * 3)); if ((k === 'spear' || k === 'f13' || has(k, 'cav') && has(k, 'melee')) && fx.rnd() < .45) L.push('w_spear2'); if (fx.rnd() < .25) L.push('w_arrows');
    for (const n of L) { if (this.debris.length >= this.cap('debris')) this.debris.shift(); const a = v.fx.rnd() * 6.283, d = .3 + v.fx.rnd() * .55, X = x + Math.cos(a) * d, Z = z + Math.sin(a) * d, c = this.W.pf.cell(X, Z); if (this.W.ter[c] === 1 || this.W.ter[c] === 2 || this.W.deck[c] || this.W.occ[c]) continue; this.debris.push({ n, x: X, z: Z, r: v.fx.rnd() * 6.283, t0: t + .6, end: t + 15 + v.fx.rnd() * 10, c, id: (v.fx.rnd() * 1e6) | 0 }); }
  }
  _debris(on) {
    const v = this.v, W = this.W, t = v.fx.t, g = v.fx.gy, check = t > (this.dT || 0); if (check) this.dT = t + 1; this.debris = this.debris.filter(q => t < q.end + 8 && !(check && (W.occ[q.c] || W.flood && W.ter[q.c] === 2)));
    if (v.zoom > 70) return; J.fill(0); for (const q of this.debris) { if (t < q.t0 || !on(q.x, q.z) || !v.knows(q.x, q.z)) continue; const e = .3, sx = (g(q.x + e, q.z) - g(q.x - e, q.z)) / (2 * e), sz = (g(q.x, q.z + e) - g(q.x, q.z - e)) / (2 * e), sink = Math.max(0, t - q.end) * .012; M.compose(V.set(q.x, g(q.x, q.z) - sink, q.z), Q.setFromEuler(E.set(Math.atan(sz), q.r, -Math.atan(sx), 'YXZ')), S.setScalar(1.18)); v.put(q.n, M, WHITE, 0, 0, q.id); }
  }
  // Krähen: nach ruhigen drei Sekunden über einem Feld mit mindestens vier Gefallenen, gut zwanzig Sekunden lang (so lange liegen die Gefallenen, KEEP in gore.js); ein Teil landet und pickt
  _crows(on) {
    const v = this.v, t = v.fx.t, max = this.cap('crows'); this.sites = this.sites.filter(s => t - s.last < 32); let k = 0; if (v.zoom > 75) return;
    for (const s of [...this.sites].sort((a, b) => b.last - a.last)) {
      const a = t - s.last; if (s.n < 4 || a < 3 || !on(s.x, s.z) || !v.sees(s.x, s.z)) continue; const m = Math.min(max - k, 2 + Math.floor(s.n / 3)), fade = sm(3, 7, a) * (1 - sm(18, 28, a)); if (m <= 0) break;
      for (let i = 0; i < m; i++, k++) {
        const h = j => hash(s.id, i, j), w = (.32 + h(1) * .22) * (h(2) < .5 ? 1 : -1), g = t * w + h(3) * 6.28, r = 2.2 + h(4) * 2.4, cy = v.fx.gy(s.x, s.z), land = i % 3 === 2 && a > 6 + h(5) * 5 && a < 20 + h(5) * 3, down = land ? sm(0, 3, a - 6 - h(5) * 5) * (1 - sm(0, 3, a - 17 - h(5) * 3)) : 0;
        if (down >= 1) { const px = s.x + (h(6) - .5) * 3, pz = s.z + (h(7) - .5) * 3, hop = Math.max(0, Math.sin(t * 2.3 + i * 3)) > .96 ? .05 : 0, peck = Math.max(0, Math.sin(t * 3.4 + i * 2)) ** 6 * .7, yaw = h(8) * 6.28 + Math.floor(t * .3 + h(9) * 4) * 1.7; J.fill(0); M.compose(V.set(px, v.fx.gy(px, pz) + hop, pz), Q.setFromEuler(E.set(peck, yaw, 0, 'YXZ')), S.setScalar(1.25)); v.put('a_crowg', M, WHITE, 0, 0, s.id + i); continue; }
        const fx0 = s.x + Math.cos(g) * r, fz = s.z + Math.sin(g) * r, fy = cy + 3.6 + h(10) * 2 + Math.sin(t * .7 + i) * .3 + (1 - fade) * 6, x = down ? fx0 + (s.x + (h(6) - .5) * 3 - fx0) * down : fx0, z = down ? fz + (s.z + (h(7) - .5) * 3 - fz) * down : fz, y = down ? fy + (v.fx.gy(x, z) - fy) * down : fy;
        const flap = down > 0 || Math.sin(t * .5 + i * 2.1 + h(11) * 6) > .55; J.fill(0); J[0] = flap ? .1 + Math.sin(t * 11 + i) * .6 : .18 + Math.sin(t * 1.3 + i) * .05; M.compose(V.set(x, y, z), Q.setFromEuler(E.set(flap ? -.08 : .04, Math.atan2(-Math.sin(g) * w, Math.cos(g) * w), w > 0 ? -.3 : .3, 'YXZ')), S.setScalar(1.25)); v.put('a_crow', M, WHITE, 0, 0, s.id + i);
      }
    } J.fill(0);
  }

  // ---------- Fischerboote vor eigenen Häfen (beim Zuschauen vor allen): rudern von Fangplatz zu Fangplatz, liegen dort still und fischen ----------
  _spots(b) {
    const W = this.W, N = W.N, cx = (b.cx / C) | 0, cz = (b.cy / C) | 0, L = [], open = c => { for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const e = c + j * N + i; if (W.ter[e] !== 1 || W.deck[e]) return false; } return true; };
    for (let j = -11; j <= 11; j++) for (let i = -11; i <= 11; i++) { const X = cx + i, Y = cz + j, c = Y * N + X, d = Math.hypot(i, j); if (d < 3 || d > 11 || X < 2 || Y < 2 || X > N - 3 || Y > N - 3 || !open(c)) continue; if (L.some(q => Math.hypot(q.i - X, q.j - Y) < 3)) continue; L.push({ i: X, j: Y, x: (X + .5) * C, z: (Y + .5) * C, c }); }
    const clear = (a, b) => { const n = Math.ceil(Math.hypot(b.x - a.x, b.z - a.z) / .5); for (let k = 0; k <= n; k++) { const c = W.pf.cell(a.x + (b.x - a.x) * k / n, a.z + (b.z - a.z) * k / n); if (W.ter[c] !== 1 || W.deck[c]) return false; } return true; }; for (const a of L) a.to = L.filter(q => q !== a && clear(a, q)); return L.filter(q => q.to.length);
  }
  _boats(on) {
    const v = this.v, W = this.W, fx = v.fx, t = fx.t, dt = v.dt, max = this.cap('boats'); if (t > (this.hT || 0)) { this.hT = t + 2; const seen = new Set(); let n = 0; for (const b of W.B) { if (b.t !== 'harbor' || !b.done || b.dead || !(b.p === v.me || v.me < 0 && b.p >= 0)) continue; seen.add(b.id); let H = this.boats.get(b.id); if (!H) { const sp = this._spots(b); H = { sp, L: [] }; this.boats.set(b.id, H); for (let i = 0; i < Math.min(sp.length, this.lo ? 1 : 2); i++) { const a = sp[Math.floor(hash(b.id, i, 4) * sp.length)]; H.L.push({ at: a, x: a.x, z: a.z, a: hash(b.id, i, 5) * 6.28, fish: t + 4 + i * 7, row: 0, id: b.id * 7 + i }); } } H.on = n < max; n += H.L.length; } for (const k of this.boats.keys()) if (!seen.has(k)) this.boats.delete(k); }
    for (const [, H] of this.boats) { if (!H.on) continue; for (const q of H.L) {
      if (t > q.fish) { if (!q.to) { const L = q.at.to; q.to = L[Math.floor(fx.rnd() * L.length)]; } const dx = q.to.x - q.x, dz = q.to.z - q.z, l = Math.hypot(dx, dz); if (l < .25) { q.at = q.to; q.to = null; q.fish = t + 12 + fx.rnd() * 14; } else { const s = Math.min(l, dt * .6); q.x += dx / l * s; q.z += dz / l * s; q.a = turn(q.a, Math.atan2(dx, dz), Math.min(1, dt * 1.5)); q.row += dt * 3.2; } }
      else q.a += dt * .05 * Math.sin(t * .1 + q.id);
      if (!on(q.x, q.z) || !v.sees(q.x, q.z)) continue; const go = t > q.fish && q.to; J.fill(0); J[0] = go ? Math.sin(q.row) * .5 : .5; J[1] = go ? Math.cos(q.row) * .18 - .02 : .32;
      M.compose(V.set(q.x, WATER + .01 + Math.sin(t * 1.3 + q.id) * .025, q.z), Q.setFromEuler(E.set(Math.sin(t * 1.1 + q.id) * .03, q.a, Math.sin(t * 1.5 + q.id * 2) * .05, 'YXZ')), S.setScalar(1.15)); v.put('a_skiff', M, WHITE, 0, 0, q.id);
      if (go && v.zoom < 60) { fx.put(q.x - Math.sin(q.a) * .5, WATER + .03, q.z - Math.cos(q.a) * .5, .7, [.9, .95, .97], .35, q.a + Math.PI, 15, 0, 0, 1); if (Math.sin(q.row) > .97 && fx.rnd() < .5) for (const s of [1, -1]) fx.foam(q.x + Math.cos(q.a) * .55 * s, WATER + .03, q.z - Math.sin(q.a) * .55 * s, .05, .18, .9, .5); }
    } } J.fill(0);
  }
  // ---------- Handelsschiff: kommt aus der Nebelbank jenseits des Kartenrands, segelt in der Fahrrinne am Rand entlang und verschwindet wieder darin ----------
  // Fahrrinne RD Felder vom Rand; frei ist ein Stück, wo vom Rand bis RD + 2 nur offenes Meer liegt (kein Land, keine Brücke, kein Hafen). Alle 10 s neu geprüft; unterwegs
  // prüft das Schiff den Rumpf voraus und kehrt um, wenn dort inzwischen gebaut wurde
  _lanes() {
    const W = this.W, N = W.N, S = this.v.ter.seaC, L = []; if (!S) return L; const sea = c => S[c] && W.ter[c] === 1 && !W.deck[c] && !W.occ[c];
    for (let side = 0; side < 4; side++) { let k0 = -1; for (let k = 1; k <= N - 1; k++) { let ok = k < N - 1; for (let d = 0; d <= RD + 2 && ok; d++) ok = sea(edge(N, side, k, d)); if (ok && k0 < 0) k0 = k; else if (!ok && k0 >= 0) { if (k - k0 >= 24) L.push({ side, k0, k1: k - 1 }); k0 = -1; } } }
    return L;
  }
  // Weg (in Weltkoordinaten): aus der Nebelbank herein, in die Rinne einschwenken, am Rand entlang, wieder hinaus
  _route(l, back) {
    const m = this.W.N * C, c = (RD + .5) * C, a0 = (l.k0 + 1.5) * C, a1 = (l.k1 - .5) * C, A = [], q = (P0, P1, P2) => { for (let i = 0; i <= 14; i++) { const t = i / 14, u = 1 - t; A.push([u * u * P0[0] + 2 * u * t * P1[0] + t * t * P2[0], u * u * P0[1] + 2 * u * t * P1[1] + t * t * P2[1]]); } };
    q([a0, -6], [a0, c], [a0 + 11, c]); q([a1 - 11, c], [a1, c], [a1, -6]); if (back) A.reverse(); const P = A.map(([a, k]) => l.side === 0 ? [a, k] : l.side === 1 ? [a, m - k] : l.side === 2 ? [k, a] : [m - k, a]), D = [0];
    for (let i = 1; i < P.length; i++) D.push(D[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); return { P, D };
  }
  // Ort und Richtung bei Weglänge s
  _at(q, s) { const { P, D } = q; let i = 1; while (i < P.length - 1 && D[i] < s) i++; const a = P[i - 1], b = P[i], f = clamp((s - D[i - 1]) / (D[i] - D[i - 1] || 1), 0, 1); return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, Math.atan2(b[0] - a[0], b[1] - a[1])]; }
  // Rumpf frei? Bug, Mitte und Heck (und je eine Rumpfbreite daneben) liegen über offenem Meer oder jenseits der Karte
  _free(x, z, a) { const W = this.W, m = W.N * C, sn = Math.sin(a), cs = Math.cos(a); for (const f of [-2.6, -1.3, 0, 1.3, 2.7]) for (const g of [-.9, 0, .9]) { const X = x + sn * f + cs * g, Z = z + cs * f - sn * g; if (X < 0 || Z < 0 || X >= m || Z >= m) continue; const c = W.pf.cell(X, Z); if (W.ter[c] !== 1 || W.deck[c] || W.occ[c]) return false; } return true; }
  _trade(on) {
    const v = this.v, fx = v.fx, t = fx.t, dt = v.dt; if (t > this.laneT) { this.lanes = this._lanes(); this.laneT = t + 10; } if (!this.lanes.length && !this.trader) return;
    if (!this.trader && t > this.tradeT && this.lanes.length && this.cap('trader')) { const l = this.lanes[Math.floor(fx.rnd() * this.lanes.length)], r = this._route(l, fx.rnd() < .5); this.trader = { ...r, s: 0, sp: 1, dir: 1, a: null, id: (fx.rnd() * 1e6) | 0, chk: 0 }; }
    const q = this.trader; if (!q) return; const end = q.D[q.D.length - 1]; q.sp += (q.dir - q.sp) * Math.min(1, dt * .45); q.s += q.sp * dt; if (q.s >= end || q.s <= 0 && q.dir < 0) { this.trader = null; this.tradeT = t + 70 + fx.rnd() * 110; return; }
    const [x, z, h] = this._at(q, Math.max(0, q.s)); if (q.dir > 0 && t > q.chk) { q.chk = t + .5; const [X, Z, H] = this._at(q, q.s + 4.5); if (!this._free(X, Z, H) || !this._free(x, z, h)) q.dir = -1; }
    const want = q.sp < 0 ? h + Math.PI : h; q.a = q.a == null ? want : turn(q.a, want, Math.min(1, dt * (q.dir < 0 ? .7 : 1.6))); if (!on(x, z) || !v.knows(x, z)) return;
    const sn = Math.sin(q.a), cs = Math.cos(q.a), k = clamp(Math.abs(q.sp), 0, 1); J.fill(0); M.compose(V.set(x, WATER + .01 + Math.sin(t * 1.1 + q.id) * .035, z), Q.setFromEuler(E.set(Math.sin(t * .9) * .025 - .015 * k, q.a, Math.sin(t * 1.2) * .04 + .05 * k, 'YXZ')), S.setScalar(SC)); v.put('a_trade', M, WHITE, 0, 0, q.id);
    // Bugwelle, Kielwasser und Schaum am Heck
    if (v.zoom < 70 && k > .05) { fx.put(x - sn * 1.4 * SC, WATER + .035, z - cs * 1.4 * SC, 3.2 * SC, [.92, .96, .98], .4 * k, q.a + Math.PI, 15, 0, 0, 1);
      if (fx.rnd() < dt * 14 * k) for (const s of [1, -1]) fx.foam(x + (sn * 1.95 + cs * .3 * s) * SC, WATER + .04, z + (cs * 1.95 - sn * .3 * s) * SC, .16, .6, 1.8, .8); }
  }

  // ---------- Wetter fürs Auge: Wetterleuchten mit Donner, Pfützen, Regenbogen, Talnebel ----------
  _storm(on) {
    const v = this.v, W = this.W, fx = v.fx, t = fx.t, L = v.light; for (let i = this.later.length - 1; i >= 0; i--) { const q = this.later[i]; if (t < q[0]) continue; this.later.splice(i, 1); play('thunder', q[1]); }
    if (!W.rain || L.gloom < .55 || t < this.boltT) return; this.boltT = t + fx.r(4.5, 11); const x = v.tx + fx.r(-.6, .6) * v.span, z = v.tz + v.zoom * fx.r(-.15, .3), d = Math.hypot(x - v.tx, z - v.tz), y = fx.gy(x, z) + 11, far = this.near ? false : fx.rnd() < .45; this.near = 0;
    // Wolkenblitz: kriecht gezackt unter den Wolken entlang und verzweigt sich, schlägt nicht ein (keine Spur am Boden)
    if (!this.calm) L.flash(far ? .3 : .55); if (!far) { const arm = (X, Y, Z, a, n, w) => { for (let i = 0; i < n; i++) { a += fx.r(-.7, .7); const X1 = X + Math.sin(a) * fx.r(.8, 1.5), Y1 = Y + fx.r(-.45, .25), Z1 = Z + Math.cos(a) * fx.r(.8, 1.5); for (const [s, l, k] of [[w * 4.5, .3, .26], [w * 1.6, .24, .55], [w, .2, 1]]) fx.p(X1, Y1, Z1, X1 - X, Y1 - Y, Z1 - Z, l, s, s * .6, T.streak, k > .5 ? 0xf4f8ff : 0x9db8ff, k, { heat: -1, add: 1, mode: 4 }); if (n > 4 && i === 3) arm(X1, Y1, Z1, a + fx.r(.8, 1.4) * (fx.rnd() < .5 ? 1 : -1), 3, w * .6); X = X1; Y = Y1; Z = Z1; } }; const a = fx.rnd() * 6.283; arm(x, y, z, a, 6, .1); arm(x, y, z, a + Math.PI, 5, .085); fx.glow(x, y - 3, z, 14, 1.2, .3, 0xc8d8ff); }
    this.later.push([t + .35 + d / 28, far ? .25 : .45]);
  }
  _pools(moved) {
    const v = this.v, W = this.W, t = v.fx.t, L = v.light, P = this.pools, U = P.m.material.uniforms, look = baseLook(W.cfg.look); if (W.rain) { this.pud = Math.min(1, this.pud + v.dt / 35); this.wasRain = 1; } else this.pud = Math.max(0, this.pud - v.dt / 160); this.rk += ((W.rain ? 1 : 0) - this.rk) * Math.min(1, v.dt * .8); U.uPud.value = this.pud; U.uRain.value = this.rk * Math.min(1, L.gloom * 1.5);
    if (this.pud < .01 || look === 2) { if (P.n) { P.begin(); P.end(); } return; } if (!moved && t < this.poolT) return; this.poolT = t + 1.5;
    const N = W.N, T = v.ter, R = v.roads || T.roads, reach = v.span * 1.1 + 4, up = v.zoom * 1.25 + 4, x0 = Math.max(1, ((v.tx - reach) / C) | 0), x1 = Math.min(N - 2, ((v.tx + reach) / C) | 0), y0 = Math.max(1, ((v.tz - up) / C) | 0), y1 = Math.min(N - 2, ((v.tz + up * .62) / C) | 0), cap = this.cap('pools'), seed = W.cfg.seed | 0, gy = v.fx.gy; P.begin();
    for (let y = y0; y <= y1 && P.n < cap; y++) for (let x = x0; x <= x1 && P.n < cap; x++) {
      const c = y * N + x; if (W.ter[c] || W.occ[c] || W.deck[c] || (W.res[c] && W.res[c] !== 5) || W.pf.block[c]) continue; const worn = Math.min(1, (R?.tr[c] || 0) / 80), way = R ? R.px[((y * 4 + 2) * R.n + x * 4 + 2) * 4 + 3] / 255 : 0, p = .03 + worn * .2 + way * .18; if (hash(x, y, seed + 71) > p) continue;
      const X = (x + .2 + hash(x, y, seed + 72) * .6) * C, Z = (y + .2 + hash(x, y, seed + 73) * .6) * C, k = Math.round(Z / C * 2) * T.nx + Math.round(X / C * 2); if ((T.wt[k] || 0) > .3) continue; const e = .35, sx = (gy(X + e, Z) - gy(X - e, Z)) / (2 * e), sz = (gy(X, Z + e) - gy(X, Z - e)) / (2 * e); if (Math.hypot(sx, sz) > .14) continue;
      const s = (.45 + hash(x, y, seed + 74) * .45 + way * .25) * C * .5, j = P.next(), A = P.a; A[j] = X; A[j + 1] = gy(X, Z); A[j + 2] = Z; A[j + 3] = hash(x, y, seed + 75) * 6.283; A[j + 4] = s * (1 + way * .5); A[j + 5] = s; A[j + 6] = 4 + Math.floor(hash(x, y, seed + 76) * 4); A[j + 7] = 0; A[j + 8] = -1; A[j + 9] = 1e9; A[j + 10] = .75 + hash(x, y, seed + 77) * .5; A[j + 11] = 0; A[j + 12] = sx; A[j + 13] = sz;
    } P.end();
  }
  // Regenbogen nach dem Regen: entsteht dort, wohin man gerade schaut, der Sonne gegenüber (von der Bildmitte aus) und jenseits der Mitte; steht dann fest in der Welt.
  // Die Spielkamera blickt steil hinab und zeigt keinen Horizont: der Bogen wölbt sich darum über dem fernen Teil des Bildes, groß wie das halbe Land im Blick
  _rainbow() {
    const v = this.v, W = this.W, L = v.light, t = v.fx.t, B = this.bow; if (W.rain) this.wasRain = 1; else if (this.wasRain && L.gloom < .5) { this.wasRain = 0; if (L.night < .1 && L.hour > .24 && L.hour < .76 && v.fx.rnd() < .65) this.bowT = t; }
    if (!B) return; const a = t - this.bowT, k = sm(3, 12, a) * (1 - sm(40, 58, a)) * (1 - L.gloom) * (1 - sm(.05, .2, L.night)); B.visible = k > .01; if (!B.visible) return; B.material.uniforms.uK.value = k * (this.calm ? .8 : 1);
    if (this.bowA === this.bowT) return; this.bowA = this.bowT; const z = clamp(v.zoom, 26, 60), d = SUND.value, l = Math.hypot(d.x, d.z) || 1, ax = -d.x / l, az = -d.z / l, R = z * .75, h = R * .62, x = v.tx + ax * z * .22, Z = v.tz - z * .1, g = Math.max(WATER, v.fx.gy(x, Z));
    B.position.set(x, g - h, Z); B.rotation.set(0, clamp(Math.atan2(-ax, -az) * .25, -.3, .3), 0); B.scale.setScalar(R); B.updateMatrixWorld(); const U = B.material.uniforms; U.uY.value = g; U.uR.value = R;
  }
  _mist() {
    const v = this.v, T = v.ter, W = this.W, N = W.N, st = N > 140 ? 2 : 1, n = Math.floor(N / st) + 1, h = new Float32Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = Math.min(N * C - .01, i * st * C), z = Math.min(N * C - .01, j * st * C); h[j * n + i] = Math.max(T.h(x, z), WATER); }
    // Mittel über rund fünf Felder (zweimal hin und her geglättet): der Nebel füllt, was tiefer liegt als die Umgebung
    let a = h.slice(); const R = Math.max(2, Math.round(5 / st)); for (let pass = 0; pass < 2; pass++) for (const dir of [1, n]) { const b = new Float32Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { let s = 0, k = 0; for (let o = -R; o <= R; o++) { const ii = dir === 1 ? i + o : i, jj = dir === 1 ? j : j + o; if (ii < 0 || jj < 0 || ii >= n || jj >= n) continue; s += a[jj * n + ii]; k++; } b[j * n + i] = s / k; } a = b; }
    const pos = new Float32Array(n * n * 3), dep = new Float32Array(n * n), ix = []; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const q = j * n + i, top = a[q] + .16; pos[q * 3] = i * st * C; pos[q * 3 + 1] = top; pos[q * 3 + 2] = j * st * C; dep[q] = top - h[q]; } for (let j = 0; j < n - 1; j++) for (let i = 0; i < n - 1; i++) { const q = j * n + i; ix.push(q, q + n, q + 1, q + 1, q + n, q + n + 1); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('aK', new THREE.BufferAttribute(dep, 1)); g.setIndex(n * n > 65535 ? new THREE.Uint32BufferAttribute(ix, 1) : new THREE.Uint16BufferAttribute(ix, 1)); g.computeBoundingSphere();
    const uM = { value: 0 }, L = [0, 1].map(l => { const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: MVS, fragmentShader: MFS, uniforms: { uL: { value: l }, uM, uT: TIME, uFog: FOG, uFogS: FOGS, uSun: SUN, uAmb: AMB }, transparent: true, depthWrite: false })); m.renderOrder = 3 - l; m.visible = false; m.frustumCulled = false; this.s.add(m); return m; }); return { L, uM };
  }

  // ---------- je Bild ----------
  frame(dt, on) {
    const v = this.v, W = this.W; if (!W) return; const a = this.at, moved = Math.abs(a[0] - v.tx) + Math.abs(a[1] - v.tz) > 3 || Math.abs(a[2] / v.zoom - 1) > .08; if (moved) { a[0] = v.tx; a[1] = v.tz; a[2] = v.zoom; }
    this._flocks(on); this._fish(on); this._flies(on); this._debris(on); this._crows(on); this._boats(on); this._trade(on); this._storm(on); this._pools(moved); this._rainbow();
    if (this.prints && this.phi > this.plo) { this.prints.end(this.plo, this.phi); this.plo = this.phi = undefined; }
    if (this.mist) { const h = v.light.hour, k = this.lo ? 0 : sm(.19, .24, h) * (1 - sm(.3, .37, h)) * (1 - v.light.gloom * .5); this.mist.uM.value = k; for (const m of this.mist.L) m.visible = k > .01; }
  }
  // Für Prüfungen und Bilder: Schwarm, Schlachtfeld, Regenbogen sofort
  test(k, x = this.v.tx, z = this.v.tz) { const t = this.v.fx.t; if (k === 'bow') this.bowT = t - 4; else if (k === 'bolt') { this.boltT = 0; this.near = 1; } else if (k === 'birds') { this.quiet.length = 0; this.stir.push([x, z, 1]); this._scare(t); } else if (k === 'battle') { for (let i = 0; i < 9; i++) this._fallen(['sword', 'spear', 'archer'][i % 3], x + this.v.fx.r(-2, 2), z + this.v.fx.r(-2, 2)); for (const s of this.sites) s.last = t - 10; } else if (k === 'trade') { this.tradeT = this.laneT = 0; this.trader = null; } }
}
