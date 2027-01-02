// Neuer Bildstil (Probe): warmes Licht, ruhiges sattes Gras, großblättriges Laub, Dächer in Spielerfarbe, kräftigere Figuren. Nur Bild, keine Regeln.
// Die alten Modelle sind entfernt (sie stehen im Git-Verlauf vor diesem Umbau), der frühere Schalter ?stil=0 wirkt deshalb nicht mehr. Licht, Boden und Laub gelten für alle; Figuren und Dächer werden beim Laden umgebaut (assets.js ruft umbau), zunächst nur für die Völker in VOLK.
import { FIGUREN, HAEUSER, GERAETE } from './stil_liste.js';      // geschrieben von tools/pack.mjs
const q = typeof location === 'undefined' ? null : new URLSearchParams(location.search);
export const STIL = { on: true }, VOLK = new Set(FIGUREN), BAUTEN = new Set(HAEUSER), GERAET = new Set(GERAETE);      // VOLK: neue Figuren, BAUTEN: neue Häuser und Dächer in Spielerfarbe
const FIGUR = /^(?:hi_)?u_(?:\w+_)?[fv](\d+)(?:_1)?$/, HAUS = /^(?:fhome_(\d+)_|hall_\d_(\d+)$|uniq_(\d+)$|n(\d+)_(?!walls|gates))/;
const num = m => m && +m.slice(1).find(v => v != null), sm = (a, b, v) => { v = Math.min(1, Math.max(0, (v - a) / (b - a))); return v * v * (3 - 2 * v); };
export function umbau(e) { if (!STIL.on) return; const f = num(FIGUR.exec(e.name)), h = num(HAUS.exec(e.name)); if (VOLK.has(f)) figur(e); else if (BAUTEN.has(h)) dach(e); }
const MATS = ['v', 't', 'g'], pos = g => g.attributes.position.array, neu = g => { g.attributes.position.needsUpdate = true; g.computeBoundingSphere(); g.computeBoundingBox(); };
// Zusammenhängende Körper eines Netzes: Punkte an derselben Stelle gehören zusammen (Farben trennen nicht). Gibt je Körper { v: Punkte, t: Dreiecke, lo, hi }
export function teile(g) {
  const p = pos(g), x = g.index.array, n = p.length / 3, up = new Int32Array(n), at = new Map(), root = i => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (let i = 0; i < n; i++) { const k = `${Math.round(p[i * 3] * 2000)},${Math.round(p[i * 3 + 1] * 2000)},${Math.round(p[i * 3 + 2] * 2000)}`, j = at.get(k); up[i] = j ?? i; if (j == null) at.set(k, i); }
  for (let i = 0; i < x.length; i += 3) { const a = root(x[i]); up[root(x[i + 1])] = a; up[root(x[i + 2])] = a; }
  const out = new Map(); for (let i = 0; i < n; i++) { const r = root(i); let c = out.get(r); if (!c) out.set(r, c = { v: [], t: [], lo: [9, 9, 9], hi: [-9, -9, -9] }); c.v.push(i); for (let k = 0; k < 3; k++) { c.lo[k] = Math.min(c.lo[k], p[i * 3 + k]); c.hi[k] = Math.max(c.hi[k], p[i * 3 + k]); } } for (let i = 0; i < x.length; i += 3) out.get(root(x[i])).t.push(i); return [...out.values()];
}
// ---------- Figuren: breite Schultern, kräftige Arme, große Hände und Stiefel, längere Beine, kleinerer Kopf. Gelenke wandern mit, die Haltungen in pose.js bleiben gültig ----------
const SCH = 1.24, TIEF = 1.14, KOPF = .88, HUB = .07, HUFT = .19, SHO = .385, HALS = .415;
// Helles Leinen an Rumpf und Ärmeln wird Waffenrock in Spielerfarbe
function rock(e) {
  for (const t of [e, ...e.parts.filter(p => /^arm/.test(p.name))]) { const g = t.v; if (!g || !t.t && !e.t) continue; const p = pos(g), c = g.attributes.color.array, x = g.index.array, d = t === e ? e.parts.find(a => /^arm/.test(a.name)).p[1] - SHO : -9;
    const blau = new Set();      // entschieden wird je Körper, nicht je Punkt, sonst wird der Stoff fleckig
    for (const q of teile(g)) { const m = [0, 0, 0], k = { metall: 0 }; for (const i of q.v) { for (let a = 0; a < 3; a++) m[a] += c[i * 4 + a] / q.v.length; if (c[i * 4 + 3] === 14) k.metall++; } const M = Math.max(...m), X = (q.lo[0] + q.hi[0]) / 2, Y = (q.lo[1] + q.hi[1]) / 2 - d, Z = (q.lo[2] + q.hi[2]) / 2;
      if (k.metall > q.v.length * .5 || M < 150 || m[0] < m[1] || (M - Math.min(...m)) / M > .36) continue; if (t !== e ? Math.hypot(X, Y + d, Z) < .15 && Math.max(q.hi[0] - q.lo[0], q.hi[2] - q.lo[2]) < .2 && q.v.length > 11 : Y > .17 && Y < HALS + .01 && Math.hypot(X, Z) < .1 && q.hi[1] - d < HALS + .05) for (const i of q.v) blau.add(i); }
    const ja = i => blau.has(i);
    const T = t.t || (t.t = g.clone()), frisch = T.index.count === x.length && T.attributes.position.count === p.length / 3, P = frisch ? [] : [...pos(T)], K = frisch ? [] : [...T.attributes.color.array], X = frisch ? [] : [...T.index.array], rest = [], map = new Map();
    for (let i = 0; i < x.length; i += 3) { if (!ja(x[i]) || !ja(x[i + 1]) || !ja(x[i + 2])) { rest.push(x[i], x[i + 1], x[i + 2]); continue; } for (let k = 0; k < 3; k++) { const a = x[i + k]; let b = map.get(a); if (b == null) { b = P.length / 3; map.set(a, b); P.push(p[a * 3], p[a * 3 + 1], p[a * 3 + 2]); K.push(c[a * 4] * .92 | 0, c[a * 4] * .9 | 0, c[a * 4] * .94 | 0, 13); } X.push(b); } }
    if (!X.length) { delete t.t; continue; } netz(T, P, K, X); if (rest.length) netz(g, p, c, rest); else delete t.v; }
}
function figur(e) {
  const reit = e.parts.some(p => p.name === 'leg2'), arm = e.parts.find(p => p.name === 'armR' || p.name === 'armL'); if (!arm) return; rock(e); const d = arm.p[1] - SHO, hub = reit ? 0 : HUB;      // d = Sitzhöhe eines Reiters
  for (const m of MATS) { const g = e[m]; if (!g) continue; const p = pos(g); for (let i = 0; i < p.length; i += 3) {
    const x = p[i], y = p[i + 1] - d, z = p[i + 2]; let k = 1; if (reit) { k = sm(HUFT - .03, HUFT + .05, y) * (1 - sm(.15, .24, Math.abs(z))); if (!k) continue; }
    const s = sm(HALS - .01, HALS + .035, y), b = 1.1 + (SCH - 1.1) * sm(HUFT, SHO - .02, y), fx = b + (KOPF - b) * s, fz = TIEF + (KOPF - TIEF) * s, ny = y > HALS ? HALS + (y - HALS) * (KOPF + .02) : y;
    const r = Math.hypot(x, z), kr = s && r > .1 && z > -.1 ? 1 - s * .5 * (r - .1) / r : 1;      // Hutkrempen schmaler, sonst verdecken sie von oben das Gesicht
    p[i] = x * (1 + (fx * kr - 1) * k); p[i + 2] = z * (1 + (fz * kr - 1) * k); p[i + 1] = d + y + (ny - y) * k + (reit ? 0 : hub * sm(.04, HUFT, y));
  } neu(g); }
  for (const t of e.parts) {
    if (/^arm/.test(t.name)) { t.p = [t.p[0] * SCH, t.p[1] + hub, t.p[2] * TIEF]; glied(t); continue; }
    if (reit || !/^leg/.test(t.name)) continue; t.p = [t.p[0] * 1.2, t.p[1] + hub, t.p[2]];
    for (const m of MATS) { const g = t[m]; if (!g) continue; const p = pos(g), fy = (HUFT + hub) / HUFT; for (let i = 0; i < p.length; i += 3) { const u = sm(-.1, -.14, p[i + 1]), f = 1.2 + .1 * u; p[i] *= f; p[i + 2] = p[i + 2] * f + .006 * u; p[i + 1] *= fy; } neu(g); }
  }
}
// Arm: nur die Körper des Arms selbst werden dicker (je um die eigene Mitte), Hand und Finger gemeinsam um die Handfläche; Waffe und Schild bleiben, wie sie sind
function glied(t) {
  let H = [0, 0, 0], n = 0; if (t.v) { const c = t.v.attributes.color.array, p = pos(t.v); for (let i = 0; i < c.length / 4; i++) if (c[i * 4 + 3] === 18) { H[0] += p[i * 3]; H[1] += p[i * 3 + 1]; H[2] += p[i * 3 + 2]; n++; } } H = n > 8 ? H.map(v => v / n) : [t.p[0] > 0 ? .02 : -.02, -.125, .105];
  for (const m of MATS) { const g = t[m]; if (!g) continue; const p = pos(g), c = g.attributes.color.array; for (const q of teile(g)) {
    const M = [0, 1, 2].map(k => (q.lo[k] + q.hi[k]) / 2), w = [0, 1, 2].map(k => q.hi[k] - q.lo[k]), big = Math.max(...w); if (big > .17) continue; const a = Math.hypot(M[0] - H[0], M[1] - H[1], M[2] - H[2]), hand = a < .055 && big < .09, ober = Math.hypot(...M) < .13 && big > .05; if (!hand && !ober && c[q.v[0] * 4 + 3] !== 18) continue;
    const o = hand ? H : M, f = hand ? 1.34 : 1.26; for (const i of q.v) for (let k = 0; k < 3; k++) { const v = o[k] + (p[i * 3 + k] - o[k]) * f; p[i * 3 + k] = k === 1 && !hand ? Math.min(v, q.hi[1], .03) : v; } }      // nach oben nicht dicker, sonst stößt der Arm durch die Schulterplatte
    neu(g); }
}
// ---------- Dächer: Schindeln (oft eine ganze Reihe aneinander) sind flache, schräge Körper; sie wandern aus dem festen Netz in das der Spielerfarbe und bekommen die Ziegellage ----------
function dach(e) {
  const g = e.v; if (!g || !e.t) return; const p = pos(g), c = g.attributes.color.array, x = g.index.array, geh = new Map(), teil = new Map(); let nr = 0;
  for (const q of teile(g)) {
    if (q.v.length < 6 || q.hi[1] < .75) continue; let gr = 0; const N = [0, 0, 0];      // größte Fläche: ihre Neigung entscheidet
    for (const i of q.t) { const [a, b, d] = [x[i] * 3, x[i + 1] * 3, x[i + 2] * 3], u = [0, 1, 2].map(k => p[b + k] - p[a + k]), v = [0, 1, 2].map(k => p[d + k] - p[a + k]), n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], f = Math.hypot(...n); if (f > gr && n[1] > 0) { gr = f; N[0] = n[0] / f; N[1] = n[1] / f; N[2] = n[2] / f; } }
    if (!gr || N[1] < .3 || N[1] > .96) continue; let lo = 9, hi = -9, l1 = 9, h1 = -9, l2 = 9, h2 = -9; const l = Math.hypot(N[0], N[2]), A = [N[2] / l, 0, -N[0] / l], B = [-N[0] * N[1] / l, l, -N[2] * N[1] / l];
    for (const i of q.v) { const P = [p[i * 3], p[i * 3 + 1], p[i * 3 + 2]], s = (Q => P[0] * Q[0] + P[1] * Q[1] + P[2] * Q[2]), n = s(N), a = s(A), b = s(B); lo = Math.min(lo, n); hi = Math.max(hi, n); l1 = Math.min(l1, a); h1 = Math.max(h1, a); l2 = Math.min(l2, b); h2 = Math.max(h2, b); }
    const dick = hi - lo, br = h1 - l1, la = h2 - l2; if (dick > .32 || br < .12 || la < .14 || la > 1.9 || la > br * 4.5 || dick > Math.min(br, la) * .98) continue; nr++; const ton = i => { const a = Math.floor((p[i * 3] * A[0] + p[i * 3 + 2] * A[2]) * 4.3) + nr * 31; return .74 + .44 * ((Math.abs(a) * 7919 % 97) / 97); }; for (const i of q.t) { const [a, b, d] = [x[i] * 3, x[i + 1] * 3, x[i + 2] * 3], u = [0, 1, 2].map(k => p[b + k] - p[a + k]), v = [0, 1, 2].map(k => p[d + k] - p[a + k]), n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], f = Math.hypot(...n) || 1; geh.set(i, Math.abs(n[0] * N[0] + n[1] * N[1] + n[2] * N[2]) / f > .8 ? 1 : .5); } for (const i of q.v) teil.set(i, ton(i));
  }
  // First: das Moos weicht einem Holzbalken
  for (const q of teile(g)) { const w = [0, 1, 2].map(k => q.hi[k] - q.lo[k]).sort((a, b) => a - b); if (c[q.v[0] * 4 + 3] === 1 && q.hi[1] > 1 && w[2] > .9 && w[1] < .5) for (const i of q.v) { const l = (c[i * 4] + c[i * 4 + 1]) / 150; c[i * 4] = Math.min(255, 104 * l); c[i * 4 + 1] = Math.min(255, 74 * l); c[i * 4 + 2] = Math.min(255, 48 * l); c[i * 4 + 3] = 8; } }
  if (nr < 4) return; const T = e.t, tp = pos(T), tc = T.attributes.color.array, tx = T.index.array, map = new Map(), P = [...tp], K = [...tc], X = [...tx], rest = []; let L0 = 0; for (const i of teil.keys()) L0 += Math.max(c[i * 4], c[i * 4 + 1], c[i * 4 + 2]); L0 /= teil.size;
  for (let i = 0; i < x.length; i += 3) { if (!geh.has(i)) { rest.push(x[i], x[i + 1], x[i + 2]); continue; } const kante = geh.get(i); for (let k = 0; k < 3; k++) { const a = x[i + k], key = a * 2 + (kante < 1); let b = map.get(key); if (b == null) { b = P.length / 3; map.set(key, b); P.push(p[a * 3], p[a * 3 + 1], p[a * 3 + 2]); const s = kante * teil.get(a) * (.55 + .45 * Math.max(c[a * 4], c[a * 4 + 1], c[a * 4 + 2]) / L0), q = v => Math.max(0, Math.min(255, Math.round(v * s))); K.push(q(156), q(154), q(186), 11); } X.push(b); } }
  netz(T, P, K, X); netz(g, p, c, rest);
}
const netz = (G, pa, ka, xa) => { const Attr = G.attributes.position.constructor; G.setAttribute('position', new Attr(new Float32Array(pa), 3)); G.setAttribute('color', new Attr(new Uint8Array(ka), 4, true)); G.setIndex(new Attr(pa.length / 3 > 65535 ? new Uint32Array(xa) : new Uint16Array(xa), 1)); G.computeBoundingSphere(); G.computeBoundingBox(); };

// ---------- Weiche Flächen: neue Truppen aus blender/stil.py (st0, sh0) ----------
// Je Ecke eine gemittelte Richtung, scharfe Kanten (über 52°) bleiben scharf. figs.js nimmt das Feld normal, wenn es da ist, sonst schattiert es flach
// Haare tragen in Blender eine Kennfarbe (Purpur, HAAR in stil.py); daraus wird Braun mit Stoff 22 + Gruppe (0 alle, 1–3 Bart nur für ein Drittel der Männer). Die Haarfarbe je Mann mischt DETF in assets.js
// Völker mit durchweg dunklem Haar (Afrika, Orient, Steppe, Asien, Amerika, Südsee): ihre Haarfarbe wird bläulich abgelegt, DETF in assets.js lost dort nur schwarz, dunkelbraun und selten grau aus
const DUNKEL = new Set([10, 11, 12, 13, 15, 16, 17, 18, 19, 21, 23, 24, 35, 36, 37, 39, 43, 44, 54, 55, 57, 59, 63, 64, 65, 66, 67]);
export function glatt(e, datei = '') { const dk = DUNKEL.has(+(/^s[th](\d+)$/.exec(datei)?.[1] ?? -1)); for (const t of [e, ...e.parts]) for (const m of MATS) if (t[m]) { if (m === 'v') { haar(t[m].attributes.color.array, dk); marken(t[m].attributes.color.array); } t[m] = weich(t[m]); } }
// Belagerungsgeräte je Volk (sg<volk>.glb, blender/stilgkit.py): weiche Flächen, die Stoffe rät stuff() in assets.js wie bei den gemeinsamen. Dazu gelten die Farbmarken (Bronze, Gold, Fell), bläuliches Grau ist Metall, rotes und helles Holz bleibt Holz statt Ziegel und Stroh, Ziegel in Spielerfarbe ohne Gewebe
export function geraet(e) { for (const t of [e, ...e.parts]) for (const m of MATS) if (t[m]) { const c = t[m].attributes.color.array; if (m === 'v') { marken(c); for (let i = 0; i < c.length; i += 4) { const r = c[i], g = c[i + 1], b = c[i + 2], k = c[i + 3]; if (k !== 14 && k !== 19 && r > 0 && b > r * 1.07 && b < r * 1.75 && b >= g && Math.max(r, g, b) > 30) c[i + 3] = 14; else if (k === 11 || k === 10 && r - b < r * .5) c[i + 3] = 8; } } else if (m === 't') for (let i = 0; i < c.length; i += 4) if (c[i + 2] >= c[i]) c[i + 3] = 0; t[m] = weich(t[m]); } }
// Neue Gebäude (blender/stilbau.py): Schindeln sind leicht bläulich angelegt und bleiben ohne aufgelegtes Muster, Stoff (Banner, Schilde) behält sein Gewebe
export function ziegel(e) { const c = e.t?.attributes.color.array; if (c) for (let i = 0; i < c.length; i += 4) if (c[i + 2] >= c[i]) c[i + 3] = 0;
  const d = e.v?.attributes.color.array; if (d) for (let i = 0; i < d.length; i += 4) { const M = Math.max(d[i], d[i + 1], d[i + 2]), s = M ? (M - Math.min(d[i], d[i + 1], d[i + 2])) / M : 0; if (M > 40 && s < .17) d[i + 3] = 0; else if (M > 60 && s < .42 && d[i] >= d[i + 1] && d[i + 1] > d[i + 2]) d[i + 3] = 12; } }      // Steine sind einzeln geformt und brauchen kein Foto, Putz bleibt Putz
// Besondere Orte der Karten (blender/stilu_orte.py): Stoffe wie bei den Gebäuden, dazu Farbmarken (Gold, Bronze) und weiche Kanten: Quader, Polster und Felsen wirken rund statt geschnitten
export function rund(e) { ziegel(e); for (const t of [e, ...e.parts]) { if (t !== e) ziegel({ v: t.v, t: t.t }); if (t.v) marken(t.v.attributes.color.array); for (const m of MATS) if (t[m]) t[m] = weich(t[m]); } }
// Farbmarken aus blender/stil.py (M_GOLD … FELL_HELL: Rot ist 0; HAUT_OLIV … HAUT_TIEF: Blau ist 0): echte Farbe und Stoff (14 Metall, 18 Haut, 19 Fell). Sonst riete skinny (assets.js) bei Bronze Leder und bei dunkler Haut Holz
const MARKE = [[[229, 170, 54, 14], [195, 141, 43, 14], [182, 101, 58, 14], [97, 63, 44, 19], [132, 129, 127, 19], [225, 212, 187, 19]], [[195, 134, 87, 18], [160, 102, 60, 18], [138, 82, 51, 18], [102, 60, 40, 18], [75, 46, 30, 18]]];
function marken(c) { for (let i = 0; i < c.length; i += 4) { const r = c[i], g = c[i + 1], b = c[i + 2], f = r === 0 && g > 24 ? 0 : b === 0 && r > 24 && g > 0 ? 1 : 2; if (f > 1) continue; const h = f ? r : g, M = MARKE[f][Math.max(0, Math.min(MARKE[f].length - 1, Math.round((1 - (f ? g : b) / h) / .15)))]; for (let k = 0; k < 3; k++) c[i + k] = Math.min(255, M[k] * h / 180); c[i + 3] = M[3]; } }
// Grün zu Rot: Kennfarben .08–.20, Weinrot der Kleidung ab .26
function haar(c, dk) { for (let i = 0; i < c.length; i += 4) { const r = c[i], q = c[i + 2] / r; if (r < 18 || c[i + 1] > r * .23 || q < .42) continue; c[i + 3] = 22 + (q > .91 ? 0 : q > .75 ? 1 : q > .59 ? 2 : 3); c[i] = Math.min(255, r * (dk ? .226 : .56)); c[i + 1] = Math.min(255, r * (dk ? .406 : .33)); c[i + 2] = Math.min(255, r * (dk ? .689 : .184)); } }
function weich(g) {
  const p = pos(g), c = g.attributes.color.array, x = g.index.array, n = x.length, at = new Map(), id = new Int32Array(p.length / 3), F = new Float32Array(n), L = [];
  for (let i = 0; i < id.length; i++) { const k = `${Math.round(p[i * 3] * 4000)},${Math.round(p[i * 3 + 1] * 4000)},${Math.round(p[i * 3 + 2] * 4000)}`; let j = at.get(k); if (j == null) { at.set(k, j = L.length); L.push([]); } id[i] = j; }
  for (let i = 0; i < n; i += 3) { const a = x[i] * 3, b = x[i + 1] * 3, d = x[i + 2] * 3, ux = p[b] - p[a], uy = p[b + 1] - p[a + 1], uz = p[b + 2] - p[a + 2], vx = p[d] - p[a], vy = p[d + 1] - p[a + 1], vz = p[d + 2] - p[a + 2]; F[i] = uy * vz - uz * vy; F[i + 1] = uz * vx - ux * vz; F[i + 2] = ux * vy - uy * vx; for (let k = 0; k < 3; k++) L[id[x[i + k]]].push(i); }
  const P = [], K = [], N = [], X = new Uint32Array(n), da = new Map();
  for (let i = 0; i < n; i += 3) { const l = Math.hypot(F[i], F[i + 1], F[i + 2]) || 1e-12; for (let k = 0; k < 3; k++) { const v = x[i + k]; let a = 0, b = 0, d = 0; for (const f of L[id[v]]) { const q = Math.hypot(F[f], F[f + 1], F[f + 2]) || 1e-12; if ((F[i] * F[f] + F[i + 1] * F[f + 1] + F[i + 2] * F[f + 2]) / (l * q) > .615) { a += F[f]; b += F[f + 1]; d += F[f + 2]; } }
    const s = 127 / (Math.hypot(a, b, d) || 1); a = Math.round(a * s); b = Math.round(b * s); d = Math.round(d * s); const key = `${v},${a},${b},${d}`; let j = da.get(key); if (j == null) { da.set(key, j = P.length / 3); P.push(p[v * 3], p[v * 3 + 1], p[v * 3 + 2]); K.push(c[v * 4], c[v * 4 + 1], c[v * 4 + 2], c[v * 4 + 3]); N.push(a, b, d); } X[i + k] = j; } }
  const o = g.clone(), B = g.attributes.position.constructor; o.setAttribute('position', new B(new Float32Array(P), 3)); o.setAttribute('color', new B(new Uint8Array(K), 4, true)); o.setAttribute('normal', new B(new Int8Array(N), 3, true)); o.setIndex(new B(P.length / 3 > 65535 ? X : new Uint16Array(X), 1)); o.computeBoundingSphere(); o.computeBoundingBox(); return o;
}
