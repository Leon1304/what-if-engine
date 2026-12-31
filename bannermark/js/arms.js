// Aufstellungen je Truppenart (FORMS 18–30): Fußvolk, Bogen, Pulver, Reiter, Geschütze, Schiffe und die Schlachtordnung für gemischte Heere. Dazu die eigenen Formationen der Völker 14–19 (FORMS 31–36), Joseon (37) Polen-Litauen (38), Perser (39) und Ming (40), weitere Formen der Schützen (44–46), Völker 28–36 (47–55).
// Läuft im Gleichschritt auf allen Rechnern: kein Math.random, sin, cos, pow. Alles rechnet mit der Welt W, gespeichert wird nur u.fm (Form) und u.rk (Reihe bei Salven).
import { UNITS, FORMS } from './data.js'; import { ranksW1, guardW1, edgeW1, chargeW1 } from './w1form.js'; import { ranksW2, guardW2, edgeW2, chargeW2 } from './w2form.js';
const HZ = 10, DT = .1, FREE = /^(worker|trader|scout|keg|boat|cog|troop|fire)$/, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
// Truppenart: foot Nahkampf zu Fuß, bow Bogen und Armbrust, gun Pulver, horse Reiter und Elefanten, siege Geschütze, ship Schiffe. '' = zählt nicht mit (Heiler, Siedler)
const KIND = new Map(); export function arm(t) { let k = KIND.get(t); if (k == null) { const u = UNITS[t], g = u.tags; k = g[0] === 'ship' ? 'ship' : FREE.test(t) || g.includes('support') ? '' : g.includes('siege') ? 'siege' : g.includes('cav') ? 'horse' : !g.includes('inf') ? '' : !u.rng ? 'foot' : u.pow ? 'gun' : 'bow'; KIND.set(t, k); } return k; }
export const pike = t => arm(t) === 'foot' && (UNITS[t].bonus?.cav || 0) > 10;
// Art einer Auswahl: eine Truppenart oder 'mix'. Landtruppen und Schiffe gemischt zählt als Landheer
export function kind(L) { let k = '', sea = 0; for (const u of L) { const a = arm(u.t); if (a === 'ship') sea = 1; else if (a && a !== k) { if (k) return 'mix'; k = a; } } return k || (sea ? 'ship' : 'mix'); }
// Was jede Art von selbst einnimmt, solange man nichts anderes wählt
export const AUTO = { foot: 0, bow: 19, gun: 21, horse: 22, siege: 25, ship: 27, mix: 30 };
// Passt Form f zu dieser Auswahl? '' = ja
export function fits(L, f) {
  const F = FORMS[f]; if (F.pike || F.ride) { let n = 0, m = 0; for (const u of L) if (arm(u.t)) { m++; if (F.pike ? pike(u.t) : UNITS[u.t].rng && arm(u.t) === 'horse') n++; } if (!n || n < m * .5) return F.pike ? 'pike' : 'ride'; } return F.a && !F.a.includes(kind(L)) ? 'arm' : '';
}
// In der Schlachtordnung bekommt jede Waffe ihre eigene Form
export const own = (t, f) => (f !== 30 ? f : pike(t) ? 18 : { bow: 19, gun: 21, horse: 22, siege: 25 }[arm(t)] || 0);
// Formen, in denen Schützen geschlossen kämpfen (W.G in sim.js): Bei Feindkontakt halten sie in Schussweite an, richten sich aus und feuern aus den Reihen
export const SHOOT = { 19: 1, 21: 1, 44: 1, 45: 1, 46: 1, 48: 1 };
// steht die Reihe, zählen kleine Schritte zum Aufschließen nicht. g.st = seit wann sie steht
const line = (W, u) => { if (!u.gr || u.fp !== 1 || !SHOOT[u.fm]) return 0; const g = W.G.get(u.gr); return g && g.ph === 2 && g.st != null ? W.t - g.st : 0; };
export const staked = (W, u) => u.wb > 0 || (u.fm === 44 || UNITS[u.t]?.stakes) && !u.on && (W.t - (u.mvd ?? -99) > 40 || line(W, u) > 40);
export const still = (W, u) => W.t - (u.mvd ?? -99) > 12 || line(W, u) > 12;
// ---------- Plätze: [Figur, seitlich, nach hinten, Blick seitlich, Blick nach hinten, Gruppe]. Bis 26 und ab 31 in Schritten, 27–30 in Metern ----------
export function ranks(S, f, w) {
  const o = [], n = S.length, put = (u, s, b, g) => o.push([u, s, b, 0, -1, g]), mid = () => { let a = 1e9, z = -1e9; for (const q of o) { a = Math.min(a, q[2]); z = Math.max(z, q[2]); } for (const q of o) q[2] -= (a + z) / 2; return o; };
  // Reihen zu k Mann: ds Abstand, db Tiefe, zig = jede zweite Reihe versetzt
  const rows = (L, k, ds, db, b0, key, zig = 0, x = 0) => { let j = 0; for (let i = 0; i < L.length; i += k, j++) { const R = L.slice(i, i + k); R.forEach((u, q) => put(u, x + (q - (R.length - 1) / 2 + (zig ? (j & 1 ? .25 : -.25) : 0)) * ds, b0 + j * db, key + j)); } return b0 + j * db; };
  if (f === 18) { rows([...S.filter(u => pike(u.t)), ...S.filter(u => !pike(u.t))], w || Math.max(4, Math.ceil(Math.sqrt(n * 2.8))), 1, 1, 0, 'f'); return mid(); }
  if (f === 19) { rows(S, w || clamp(Math.ceil(n / (n > 44 ? 4 : n > 20 ? 3 : 2)), 4, 26), 1, 1.05, 0, 'f', 1); return mid(); }
  if (f === 20) { rows(S, w || clamp(Math.ceil(n / (n > 30 ? 3 : 2)), 4, 22), 1, .8, 0, 'f', 1); return mid(); }
  if (f === 21) { rows(S, w || clamp(Math.ceil(n / (n > 60 ? 6 : 3)), 3, 26), 1, 1.05, 0, 'g'); return mid(); }
  if (f === 22) { for (let i = 0, j = 0; i < n; j++) { const k = Math.min(w || 9, j + 1), R = S.slice(i, i + k); R.forEach((u, q) => put(u, q - (R.length - 1) / 2, j * .95, 'f' + j)); i += k; } return mid(); }
  if (f === 23) { rows(S, w || Math.max(2, Math.ceil(Math.sqrt(n * 1.3))), 1, 1.15, 0, 'f', 1); return mid(); }
  if (f === 24) { const h = Math.ceil(n / 2), k = Math.max(1, Math.ceil(Math.sqrt(h * 1.2))), x = (w ? Math.max(k, w / 2) : k / 2 + 4.5) ; rows(S.slice(0, h), k, 1, 1, 0, 'l', 0, -x); rows(S.slice(h), k, 1, 1, 0, 'r', 0, x); return mid(); }
  if (f === 25) { rows(S, w || clamp(n > 14 ? Math.ceil(n / 2) : n, 1, 14), 1, 1.25, 0, 'f'); return mid(); }
  if (f === 26) { rows(S, w || Math.max(2, Math.ceil(Math.sqrt(n * 1.6))), 1, .62, 0, 'f', 1); return mid(); }
  // Eigene Formationen der Völker 14–19 (in Schritten wie oben)
  if (f === 31) { const h = Math.ceil(n / 2), k = w ? Math.max(2, w >> 1) : 6, wedge = (L, x, key) => { for (let i = 0, j = 0; i < L.length; j++) { const R = L.slice(i, i + Math.min(k, j + 1)); R.forEach((u, q) => put(u, x + q - (R.length - 1) / 2, j * .95, key + j)); i += R.length; } }; wedge(S.slice(0, h), -(Math.min(k, h) / 2 + .6), 'l'); wedge(S.slice(h), Math.min(k, h) / 2 + .6, 'r'); return mid(); }      // Eberkopf: zwei Keile nebeneinander
  if (f === 32) { rows(S, w || clamp(Math.ceil(n / 2), 3, 18), 1.5, 1.4, 0, 'f', 1); return mid(); }      // Scheinflucht: weit auseinander
  if (f === 33) { const k = w || Math.max(4, Math.ceil(Math.sqrt(n * 2.2))); for (let i = 0, j = 0; i < n; i += k, j++) { const R = S.slice(i, i + k); R.forEach((u, q) => put(u, q - (R.length - 1) / 2 + (j % 3) * .5 - .5, j * 1.1, 'f' + j)); } return mid(); }      // Hochlandstaffel: Reihen schräg versetzt
  if (f === 34) { rows(S, w || clamp(Math.ceil(n / 2), 4, 30), 1.3, 1.6, 0, 'f', 1); return mid(); }      // Sturmwelle: zwei lockere Linien
  if (f === 35) { rows(S, w || clamp(Math.ceil(n / (n > 24 ? 3 : 2)), 3, 20), 1.6, 1.5, 0, 'f', 1); return mid(); }      // Wagenreihe: breit mit Lücken
  if (f === 36) { rows(S, w || clamp(Math.ceil(n / (n > 30 ? 3 : 2)), 3, 24), .95, 1.05, 0, 'f'); return mid(); }      // Lanzenreihe: Knie an Knie
  if (f === 37) { rows(S, w || clamp(Math.ceil(n / 2), 3, 24), 1, 1, 0, 'f', 1); return mid(); }      // Festungslinie: zwei versetzte Reihen
  if (f === 38) { rows(S, w || clamp(Math.ceil(n / (n > 30 ? 3 : 2)), 3, 22), 1.05, 1.5, 0, 'f', 1); return mid(); }      // Husarensturm: breite Front, tiefe Lücke zum zweiten Glied
  if (f === 39) { rows(S, w || clamp(Math.ceil(Math.sqrt(n * 1.4)), 4, 16), .92, .95, 0, 'f'); return mid(); }      // Zehntausendschaft: tiefer Block
  if (f === 40) { const m = Math.ceil(n / 10), k = clamp(w ? Math.max(1, Math.round(w / 3)) : Math.ceil(Math.sqrt(m * 2.2)), 1, 9); S.forEach((u, i) => { const t = i % m, j = (i / m) | 0, r = (t / k) | 0, R = Math.min(k, m - r * k); put(u, (t % k - (R - 1) / 2) * 3 + (j & 1 ? .45 : -.45), r * 6.2 + (j >> 1) * .95, 't' + t); }); return mid(); }      // Mandarin-Enten: Trupps zu zehn, je zwei Mann breit
  if (f === 41) { const m = Math.max(2, Math.round(n / 9)), k = clamp(w ? Math.max(1, Math.round(w / 4)) : Math.ceil(Math.sqrt(m * 2.4)), 1, 8); S.forEach((u, i) => { const t = i % m, j = (i / m) | 0, r = (t / k) | 0, R = Math.min(k, m - r * k); put(u, (t % k - (R - 1) / 2) * 4 + (j % 3 - 1) * 1.05 + (j / 3 & 1 ? .3 : 0), r * 4.4 + ((j / 3) | 0) * 1.1 + (t & 1) * .7, 't' + t); }); return mid(); }      // Hochlandansturm: Haufen zu neun, versetzt
  if (f === 42) { rows(S, w || clamp(Math.ceil(Math.sqrt(n * 2.6)), 4, 20), .86, .9, 0, 'f'); return mid(); }      // Foulkon: Schild an Schild
  if (f === 43) { rows(S, w || clamp(Math.ceil(Math.sqrt(n)), 4, 14), .88, .88, 0, 'f'); return mid(); }      // Gewalthaufen: Viereck, so tief wie breit
  if (f === 44) { rows(S, w || clamp(Math.ceil(n / (n > 44 ? 4 : n > 20 ? 3 : 2)), 4, 26), 1, 1, 0, 'g', 1); return mid(); }      // Spitzpfähle: Pfähle vor der ersten Reihe
  if (f === 45) { const k = w || clamp(Math.ceil(n / (n > 40 ? 3 : 2)), 4, 24); for (let i = 0, j = 0; i < n; i += k, j++) { const R = S.slice(i, i + k), m = (R.length - 1) / 2; R.forEach((u, q) => { const s = (q - m) / Math.max(1, (k - 1) / 2); put(u, q - m, j * 1.05 - s * s * k * .14, 'f' + j); }); } return mid(); }      // Halbmond: die Enden greifen vor
  if (f === 46) { rows(S, w || clamp(Math.ceil(n / 2), 3, 30), 1, 1, 0, 'g', 1); return mid(); }      // Doppelsalve: immer zwei Reihen
  // Eigene Formationen der Völker 28–36
  if (f > 55 && f < 64) return ranksW1(S, f, w);      // Völker 37–44
  if (f > 63) return ranksW2(S, f, w);      // Völker 45–53
  if (f === 47) { rows(S, w || clamp(n, 1, 40), 1.1, 1.7, 0, 'f'); return mid(); }      // En haie: eine einzige Linie
  if (f === 48) { rows(S, w || clamp(Math.ceil(n / (n > 44 ? 4 : n > 20 ? 3 : 2)), 4, 26), 1.15, .9, 0, 'g', 1); return mid(); }      // Egge: Reihen auf Lücke
  if (f === 49) {      // Tercio: Spieße in der Mitte, Schützen an den vier Ecken
    const G = S.filter(u => UNITS[u.t].rng), F = [...S.filter(u => pike(u.t)), ...S.filter(u => !UNITS[u.t].rng && !pike(u.t))]; if (!F.length || !G.length) { rows(S, w || clamp(Math.ceil(Math.sqrt(n * 1.4)), 4, 16), .95, .95, 0, 'f'); return mid(); }
    const k = w ? Math.max(2, Math.round(w * .6)) : Math.max(3, Math.ceil(Math.sqrt(F.length * 1.4))), d = rows(F, k, .95, .95, 0, 'f'), q = Math.ceil(G.length / 4), h = Math.max(1, Math.ceil(Math.sqrt(q))), l = Math.ceil(q / h) * .95, x = Math.min(k, F.length) * .475 + h * .475 + .4, B = Math.max(d - l, l - .1); [[-x, -.3], [x, -.3], [-x, B], [x, B]].forEach(([X, b], i) => rows(G.slice(i * q, (i + 1) * q), h, .95, .95, b, 'g', 0, X)); return mid();
  }
  if (f === 50) { const k = w || clamp(Math.ceil(n / (n > 24 ? 3 : 2)), 4, 24); for (let i = 0, j = 0; i < n; i += k, j++) { const R = S.slice(i, i + k); R.forEach((u, q) => put(u, q - (R.length - 1) / 2, j * 1.1 + q * .3, 'f' + j)); } return mid(); }      // Schiefe Schlachtordnung: ein Flügel voraus
  if (f === 51) { rows(S, w || clamp(Math.ceil(n / (n > 24 ? 3 : 2)), 4, 22), 1.05, 1, 0, 'f'); return mid(); }      // Guljai-Gorod: gerade Reihen hinter der Wand
  if (f === 52) { const k = w || Math.max(5, Math.ceil(Math.sqrt(n * .9))); for (let i = 0, j = 0; i < n; j++) { const R = S.slice(i, i + Math.min(k, 1 + 2 * j)); R.forEach((u, q) => put(u, (q - (R.length - 1) / 2) * .95, j * .95, 'f' + j)); i += R.length; } return mid(); }      // Schweinskopf: spitzer Keil, dahinter der Block
  if (f === 53) { const k = w || clamp(Math.ceil(n / (n > 30 ? 3 : 2)), 4, 20); for (let i = 0, j = 0; i < n; i += k, j++) { const R = S.slice(i, i + k); R.forEach((u, q) => put(u, (q - (R.length - 1) / 2) * 1.2 + (j & 1 ? .35 : -.2), j * 1.35 + ((q * 7 + j * 3) % 5 - 2) * .16, 'f' + j)); } return mid(); }      // Keltensturm: lose Haufen
  if (f === 54) { const F = S.filter(u => !UNITS[u.t].rng), R = S.filter(u => UNITS[u.t].rng), k = w || clamp(Math.ceil(n / (n > 36 ? 4 : n > 16 ? 3 : 2)), 4, 20); let b = 0; for (const [L, y] of [[F, 'f'], [R, 'b']]) for (let i = 0, j = 0; i < L.length; i += k, j++, b++) { const Q = L.slice(i, i + k); Q.forEach((u, q) => put(u, (q - (Q.length - 1) / 2) * 1.02 + (q & 1 ? -.1 : .1), b * .95, y + j)); } return mid(); }      // Schildpaare: Schilde vorn, je zwei Mann dicht beieinander
  if (f === 55) { const k = w || clamp(Math.ceil(n / (n > 30 ? 3 : 2)), 3, 16); for (let i = 0, j = 0; i < n; i += k, j++) { const R = S.slice(i, i + k), m = (R.length - 1) / 2; R.forEach((u, q) => put(u, (q - m) * 1.35 + (j & 1 ? .4 : 0), j * 1.45 + Math.abs(q - m) * .22, 'f' + j)); } return mid(); }      // Karr wa-farr: lockerer Bogen
  const hull = L => L.reduce((m, u) => Math.max(m, UNITS[u.t].hull || 1), 0);
  if (f === 27) { const h = hull(S), k = w ? clamp(w, 1, 6) : n > 18 ? 3 : n > 7 ? 2 : 1; rows(S, k, h * 2.4, h * 2.25, 0, 'f'); return mid(); }
  if (f === 28) { const h = hull(S); rows(S, w || clamp(n, 1, 9), h * 1.55, h * 2.5, 0, 'f'); return mid(); }
  if (f === 29) { const h = hull(S), k = clamp(w || (n > 16 ? Math.ceil(n / 2) : n), 1, 13); for (let i = 0, j = 0; i < n; i += k, j++) { const R = S.slice(i, i + k), m = (R.length - 1) / 2; R.forEach((u, q) => put(u, (q - m) * h * 1.6, j * h * 2.6 - (q - m) * (q - m) * h * .17, 'f' + j)); } return mid(); }
  // Schlachtordnung: Speere und Schilde vorn, Pulver und Bogen dahinter, Heiler, Geschütze hinten, Reiter auf beiden Flügeln
  const by = { foot: [], bow: [], gun: [], horse: [], siege: [], '': [], ship: [] }; for (const u of S) by[arm(u.t)].push(u); const F = by.foot.sort((a, b) => pike(b.t) - pike(a.t) || a.id - b.id), big = by.siege, m = Math.max(F.length, by.bow.length, by.gun.length, 1), k = w || clamp(Math.ceil(Math.sqrt(m * 3.4)), 4, 32); let b = 0, half = 0; const wide = (L, ds) => { half = Math.max(half, Math.min(L.length, k) * ds / 2); };
  if (F.length) { b = rows(F, k, .9, .95, b, 'f') + .5; wide(F, .9); } if (by.gun.length) { b = rows(by.gun, k, .9, .95, b, 'g') + .4; wide(by.gun, .9); } if (by.bow.length) { b = rows(by.bow, k, .95, 1, b, 'b', 1) + .4; wide(by.bow, .95); } const R = [...by[''], ...by.ship]; if (R.length) { b = rows(R, k, 1.1, 1.1, b, 'h') + .4; wide(R, 1.1); }
  if (big.length) { rows(big, Math.max(3, Math.min(k >> 1, 9)), 2.1, 2.3, b + .8, 's'); half = Math.max(half, Math.min(big.length, Math.max(3, Math.min(k >> 1, 9))) * 1.05); }
  const H = by.horse, hh = Math.ceil(H.length / 2), g = H.some(u => UNITS[u.t].r > .6) ? 2 : 1.35; for (const [L, e, key] of [[H.slice(0, hh), -1, 'l'], [H.slice(hh), 1, 'r']]) { const c = Math.max(2, Math.ceil(Math.sqrt(L.length * .8))); L.forEach((u, i) => put(u, e * (half + 1.5 + (i % c) * g), -.6 + ((i / c) | 0) * g, key)); } return mid();
}
// ---------- Wirkung ----------
// Treffer auf e: k = Anteil, der durchkommt. c = Richtung (1 von vorn, −1 von hinten)
export function guard(W, e, a, c, siege) {
  const shot = a.rng && !siege, at = still(W, e); if (e.fm > 63) return guardW2(e.fm, a, c, siege, shot, at); if (e.fm > 55) return guardW1(e.fm, a, c, siege, shot, at); switch (e.fm) {
    case 18: return at && pike(e.t) ? (shot || siege ? 1.15 : a.tags?.[0] === 'cav' && c > .1 ? .65 : 1) : 1;
    case 19: case 25: return siege && at ? 1.25 : 1;
    case 20: case 23: return shot ? .75 : 1;
    case 21: return at && c < .2 ? 1.3 : 1;
    case 22: return at ? 1.15 : 1;
    case 26: return siege ? .65 : 1;
    case 27: return c > .75 || c < -.75 ? 1.15 : 1;
    case 29: { let n = 0; W.near(e.x, e.y, 12, v => { if (v.fm === 29 && v.p === e.p) n++; }); return n > 3 ? .88 : 1; }
    case 31: return c > -.4 && c < .4 ? 1.2 : 1;
    case 32: return !a.rng && !siege ? 1.15 : 1;
    case 33: return shot && at ? .85 : 1;
    case 34: return (a.tags?.[0] === 'cav' && !a.rng ? 1.15 : 1) * (shot && !at ? .85 : 1);
    case 35: return (a.bonus?.cav || 0) > 10 && !a.rng ? 1.25 : 1;
    case 36: return shot ? 1.1 : 1;
    case 37: return (shot && at ? .85 : 1) * (c < .2 ? 1.25 : 1);
    case 38: return at ? 1.2 : shot ? .85 : 1;
    case 39: return c < .2 ? 1.2 : .88;
    case 40: return siege ? .7 : a.rng ? 1 : a.tags?.[0] === 'cav' ? 1.2 : .9;
    case 41: return at ? 1.15 : shot ? .9 : 1;
    case 42: return c < .2 ? 1.2 : !at ? 1 : shot ? .75 : a.tags?.[0] === 'cav' && !a.rng ? .8 : 1;
    case 44: return siege ? (at ? 1.25 : 1) : !a.rng && c > .1 && staked(W, e) ? .65 : 1;
    case 45: return c < 0 ? 1.25 : 1;
    case 46: return siege && at ? 1.25 : 1;
    case 47: return at ? 1.2 : 1;
    case 48: return (siege && at ? 1.25 : 1) * (c < 0 ? 1.25 : 1);
    case 49: return siege ? 1.35 : a.tags?.[0] === 'cav' && !a.rng ? .8 : 1;
    case 50: return c > -.4 && c < .4 ? 1.2 : 1;
    case 51: return siege ? 1.3 : shot && at ? .72 : 1;
    case 52: return c > -.4 && c < .4 ? 1.2 : 1;
    case 53: return at ? 1.15 : 1;
    case 54: return shot && at ? .75 : 1;
    case 55: return at ? 1.15 : shot ? .85 : 1;
    case 43: return siege ? 1.3 : c < .2 ? 1 : a.tags?.[0] === 'cav' && !a.rng ? .75 : .92;
  } return 1;
}
// Schaden von u gegen e
export function edge(W, u, e, d, at) {
  if (u.fm > 63) return edgeW2(u.fm, d, at, still(W, u)); if (u.fm > 55) return edgeW1(W, u, e, d, at, still(W, u));
  switch (u.fm) {
    case 18: if (e.k === 'u' && pike(u.t) && UNITS[e.t].tags[0] === 'cav' && still(W, u)) at.atk += 8 * at.k; return;
    case 19: if (d.rng && still(W, u)) at.atk *= 1.2; return;
    case 20: case 23: at.atk *= .9; return;
    case 24: if (e.k === 'u') { const fx = e.fx ?? e.vx ?? 0, fy = e.fy ?? e.vy ?? 0, x = u.x - e.x, y = u.y - e.y, D = Math.sqrt((x * x + y * y) * (fx * fx + fy * fy)); if (D > .01 && (x * fx + y * fy) / D < .2) at.atk *= 1.15; } return;
    case 27: if (d.side) at.atk *= 1.12; return; case 28: if (!d.side) at.atk *= 1.12; return;
    case 31: case 34: if (!d.rng && e.k === 'u' && (u.run || 0) > 4) { at.atk += (u.fm === 31 ? 6 : 5) * at.k; W.ev.push(['charge', u.id]); } return;      // Anlauf zu Fuß
    case 32: if (d.rng && e.k === 'u' && !still(W, e)) at.atk *= 1.12; return;
    case 33: if (W._hill(u.x, u.y)) at.atk *= 1.12; return;
    case 35: if (e.k === 'u' && UNITS[e.t].tags.includes('inf')) at.atk *= 1.15; return;
    case 37: if (d.rng && still(W, u)) at.atk *= 1.1; return;
    case 45: if (e.k === 'u' && d.rng && still(W, u)) { const x = e.x - u.x, y = e.y - u.y, r = W.P[u.p].st[u.t].rng * .85; if (x * x + y * y < r * r) at.atk *= 1.25; } return;
    case 46: if (d.rng && still(W, u)) { at.atk *= 1.35; if (e.k === 'u' && !e.on && !UNITS[e.t].rng && UNITS[e.t].r < .6) e.slow = Math.max(e.slow || 0, W.t + 10); } return;
    case 48: if (d.rng && still(W, u)) at.atk *= 1.2; return;
    case 49: case 54: if (d.rng && still(W, u)) at.atk *= 1.1; return;
    case 50: if (!d.rng) at.atk *= 1.08; else if (still(W, u)) at.atk *= 1.15; return;
    case 52: case 53: if (!d.rng && d.tags[0] !== 'cav' && e.k === 'u' && (u.run || 0) > 4) { at.atk += (u.fm === 53 ? 7 : 5) * at.k; W.ev.push(['charge', u.id]); } return;
    case 55: if (!still(W, u)) at.atk *= 1.1; return;
    case 41: if (!d.rng && e.k === 'u' && (u.run || 0) > 4) { at.atk += 8 * at.k; W.ev.push(['charge', u.id]); } return;      // Hochlandansturm
  }
}
// Ansturm aus dem Anlauf (u.run > 5 m): Sturmkeil verstärkt ihn, ein stehender Speerwall fängt ihn ab
export function rush(W, u, e, d, at) {
  if (e.k === 'u' && (e.fm === 44 || UNITS[e.t].stakes) && !d.rng && d.tags[0] === 'cav' && front(u, e) && staked(W, e)) { at.atk *= .6; W._harm(u, 6, e.p); }
  const cav = d.tags[0] === 'cav' && !d.rng, v = u.fm === 22 && cav, n = (d.charge || 0) + (v ? 12 : 0) + (u.fm === 36 && cav ? 8 : u.fm === 38 && cav ? 10 : u.fm === 47 && cav ? 9 : u.fm === 52 && cav ? 8 : u.fm > 63 && cav ? chargeW2(u.fm) : u.fm > 55 && cav ? chargeW1(u.fm) : 0); if (!n || (u.run || 0) <= 5) return; if (cav && e.k === 'u' && !e.on && ((e.fm === 18 && pike(e.t) && still(W, e)) || staked(W, e))) { W._harm(u, 10, e.p); W.ev.push(['block', e.id, u.x, u.y]); return; }
  at.atk += n; W.ev.push(['charge', u.id]); if (v && e.k === 'u' && !e.on && !e.fp && UNITS[e.t].r < .6) { const x = e.x - u.x, y = e.y - u.y, D = Math.sqrt(x * x + y * y) || 1; W._shift(e, x / D * .7, y / D * .7, W.pt(e)); e.slow = W.t + 12; e.cd = Math.max(e.cd, 0) + .5; }
}
const front = (u, e) => { const g = e.fp === 1, x = g ? e.fx : e.vx, y = g ? e.fy : e.vy; return (u.x - e.x) * (x || 0) + (u.y - e.y) * (y || 0) > 0; };
export const reach = (W, u) => (u.fm === 19 && still(W, u) ? 1 : u.gr && u.fp === 1 && SHOOT[u.fm] ? .8 : 0);      // in der Reihe reichen auch die hinteren Glieder bis zum Feind
// Ladezeit: Salvenreihen und Batterien laden im Stehen schneller. Etwas kürzer als der Takt, damit der nächste Schuss nicht verpasst wird
export function load(W, u, cd) { if (u.cw != null) { cd = Math.max(cd * .6, cd - Math.min(1.5, (W.t - u.cw) * DT)); u.cw = null; } if (!still(W, u)) return cd; return u.fm === 25 || (u.fm === 21 && arm(u.t) === 'gun') ? cd / (u.fm === 21 ? 1.35 : 1.15) - (u.fm === 21 ? .2 : 0) : u.fm === 19 ? cd - .3 : u.fm === 46 ? cd * 1.1 - .3 : cd; }
// Wartet der Schütze auf das Kommando? Pfeilhagel: alle zugleich. Salvenreihen: eine Reihe nach der anderen
export function hold(W, u, s) {
  if (!still(W, u)) return false; const g = u.gr && SHOOT[u.fm] ? W.G.get(u.gr) : null; if (g && g.ph === 2) { if (g.ed < 3 + (g.hd || 0) || u.fm === 44 || u.fm === 45 || u.fm === 48 || (u.fm === 21 && arm(u.t) !== 'gun')) return false; const k = W.t - (g.vt ?? -99) - (u.fm === 21 ? (u.rk || 0) * 5 : 0); if (k >= 0 && k < 4) return false; u.cw ??= W.t; return true; }
  if (u.fm === 19 || u.fm === 46) { const P = Math.max(6, Math.round(s.cd * (u.fm === 46 ? 1.1 : 1) * HZ / u.hs)); return (W.t + u.p * 3) % P > 2; }
  if (u.fm === 21 && arm(u.t) === 'gun') { const L = Math.max(2, Math.round(s.cd / 1.35 / u.hs * HZ / 3)); return (((W.t + u.p * 5) / L) | 0) % 3 !== (u.rk || 0) % 3; } return false;
}
// Kommando einer geschlossenen Reihe: Sind sieben von zehn geladen oder wartet der Erste über eine Sekunde, wird gefeuert (g.vt)
export function command(W, g, L) { let n = 0, m = 0; for (const u of L) if (u.act === 2) { m++; if (u.cd <= 0) n++; } if (!n || W.t - (g.vt ?? -99) < 14) { if (!n) g.q0 = null; return; } g.q0 ??= W.t; if (n >= m * .7 || W.t - g.q0 > (g.vt == null ? 3 : 9)) { g.vt = W.t; g.q0 = null; } }
// Schützenkette und Karussell: beim Laden vor Nahkämpfern zurück, die Reiter nach jedem Schuss. true = weicht gerade aus
export function evade(W, u, e, s, d, q) {
  const car = !!d.art?.caracole; if ((u.fm !== 20 && u.fm !== 23 && u.fm !== 32 && !car) || !d.rng || u.cd < .4 || e.k !== 'u' || u.on || W.ship(u)) return false; let f = null, bd = 1e9; const ride = u.fm === 23 || u.fm === 32 || car; if (ride && q < s.rng * .85) f = e; else W.near(u.x, u.y, 3.6, (v, D) => { if (D < bd && W.foe(u.p, v.p) && !UNITS[v.t].rng && UNITS[v.t].atk && v.t !== 'worker') { bd = D; f = v; } }); if (!f) return false;
  let x = u.x - f.x, y = u.y - f.y; const D = Math.sqrt(x * x + y * y) || 1; x /= D; y /= D; if (ride) { const k = u.id & 1 ? .55 : -.55, X = x - y * k, Y = y + x * k, l = Math.sqrt(X * X + Y * Y); x = X / l; y = Y / l; } const T = W.pt(u), v = s.spd * u.sp * DT, pf = W.pfo(u), X = u.x + x * .9, Y = u.y + y * .9, M = W.N * 1.5 - 1.5; if (X < 1.5 || Y < 1.5 || X > M || Y > M || !pf.pass(pf.cell(X, Y), T)) return false;
  u.mv = null; u.act = 0; W._shift(u, x * v, y * v, T); u.vx = x; u.vy = y; u.mvd = W.t; return true;
}
