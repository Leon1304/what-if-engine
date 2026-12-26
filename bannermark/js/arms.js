// Aufstellungen je Truppenart (FORMS 18–30): Fußvolk, Bogen, Pulver, Reiter, Geschütze, Schiffe und die Schlachtordnung für gemischte Heere. Dazu die eigenen Formationen der Völker 14–19 (FORMS 31–36), Joseon (37) Polen-Litauen (38), Perser (39) und Ming (40).
// Läuft im Gleichschritt auf allen Rechnern: kein Math.random, sin, cos, pow. Alles rechnet mit der Welt W, gespeichert wird nur u.fm (Form) und u.rk (Reihe bei Salven).
import { UNITS, FORMS } from './data.js';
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
export const still = (W, u) => W.t - (u.mvd ?? -99) > 12;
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
  const shot = a.rng && !siege, at = still(W, e); switch (e.fm) {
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
    case 43: return siege ? 1.3 : c < .2 ? 1 : a.tags?.[0] === 'cav' && !a.rng ? .75 : .92;
  } return 1;
}
// Schaden von u gegen e
export function edge(W, u, e, d, at) {
  switch (u.fm) {
    case 18: if (e.k === 'u' && pike(u.t) && UNITS[e.t].tags[0] === 'cav' && still(W, u)) at.atk += 8 * at.k; return;
    case 19: if (d.rng && still(W, u)) at.atk *= 1.12; return;
    case 20: case 23: at.atk *= .9; return;
    case 24: if (e.k === 'u') { const fx = e.fx ?? e.vx ?? 0, fy = e.fy ?? e.vy ?? 0, x = u.x - e.x, y = u.y - e.y, D = Math.sqrt((x * x + y * y) * (fx * fx + fy * fy)); if (D > .01 && (x * fx + y * fy) / D < .2) at.atk *= 1.15; } return;
    case 27: if (d.side) at.atk *= 1.12; return; case 28: if (!d.side) at.atk *= 1.12; return;
    case 31: case 34: if (!d.rng && e.k === 'u' && (u.run || 0) > 4) { at.atk += (u.fm === 31 ? 6 : 5) * at.k; W.ev.push(['charge', u.id]); } return;      // Anlauf zu Fuß
    case 32: if (d.rng && e.k === 'u' && !still(W, e)) at.atk *= 1.12; return;
    case 33: if (W._hill(u.x, u.y)) at.atk *= 1.12; return;
    case 35: if (e.k === 'u' && UNITS[e.t].tags.includes('inf')) at.atk *= 1.15; return;
    case 37: if (d.rng && still(W, u)) at.atk *= 1.1; return;
    case 41: if (!d.rng && e.k === 'u' && (u.run || 0) > 4) { at.atk += 8 * at.k; W.ev.push(['charge', u.id]); } return;      // Hochlandansturm
  }
}
// Ansturm aus dem Anlauf (u.run > 5 m): Sturmkeil verstärkt ihn, ein stehender Speerwall fängt ihn ab
export function rush(W, u, e, d, at) {
  const cav = d.tags[0] === 'cav' && !d.rng, v = u.fm === 22 && cav, n = (d.charge || 0) + (v ? 12 : 0) + (u.fm === 36 && cav ? 8 : u.fm === 38 && cav ? 10 : 0); if (!n || (u.run || 0) <= 5) return; if (cav && e.k === 'u' && e.fm === 18 && !e.on && pike(e.t) && still(W, e)) { W._harm(u, 10, e.p); W.ev.push(['block', e.id, u.x, u.y]); return; }
  at.atk += n; W.ev.push(['charge', u.id]); if (v && e.k === 'u' && !e.on && !e.fp && UNITS[e.t].r < .6) { const x = e.x - u.x, y = e.y - u.y, D = Math.sqrt(x * x + y * y) || 1; W._shift(e, x / D * .7, y / D * .7, W.pt(e)); e.slow = W.t + 12; e.cd = Math.max(e.cd, 0) + .5; }
}
export const reach = (W, u) => (u.fm === 19 && still(W, u) ? 1 : 0);
// Ladezeit: Salvenreihen und Batterien laden im Stehen schneller. Etwas kürzer als der Takt, damit der nächste Schuss nicht verpasst wird
export function load(W, u, cd) { if (!still(W, u)) return cd; return u.fm === 25 || (u.fm === 21 && arm(u.t) === 'gun') ? cd / 1.15 - (u.fm === 21 ? .3 : 0) : u.fm === 19 ? cd - .3 : cd; }
// Wartet der Schütze auf das Kommando? Pfeilhagel: alle zugleich. Salvenreihen: eine Reihe nach der anderen
export function hold(W, u, s) {
  if (!still(W, u)) return false; if (u.fm === 19) { const P = Math.max(6, Math.round(s.cd * HZ / u.hs)); return (W.t + u.p * 3) % P > 2; }
  if (u.fm === 21 && arm(u.t) === 'gun') { const L = Math.max(2, Math.round(s.cd / 1.15 / u.hs * HZ / 3)); return (((W.t + u.p * 5) / L) | 0) % 3 !== (u.rk || 0) % 3; } return false;
}
// Schützenkette und Karussell: beim Laden vor Nahkämpfern zurück, die Reiter nach jedem Schuss. true = weicht gerade aus
export function evade(W, u, e, s, d, q) {
  if ((u.fm !== 20 && u.fm !== 23 && u.fm !== 32) || !d.rng || u.cd < .4 || e.k !== 'u' || u.on || W.ship(u)) return false; let f = null, bd = 1e9; const ride = u.fm === 23 || u.fm === 32; if (ride && q < s.rng * .85) f = e; else W.near(u.x, u.y, 3.6, (v, D) => { if (D < bd && W.foe(u.p, v.p) && !UNITS[v.t].rng && UNITS[v.t].atk && v.t !== 'worker') { bd = D; f = v; } }); if (!f) return false;
  let x = u.x - f.x, y = u.y - f.y; const D = Math.sqrt(x * x + y * y) || 1; x /= D; y /= D; if (ride) { const k = u.id & 1 ? .55 : -.55, X = x - y * k, Y = y + x * k, l = Math.sqrt(X * X + Y * Y); x = X / l; y = Y / l; } const T = W.pt(u), v = s.spd * u.sp * DT, pf = W.pfo(u), X = u.x + x * .9, Y = u.y + y * .9, M = W.N * 1.5 - 1.5; if (X < 1.5 || Y < 1.5 || X > M || Y > M || !pf.pass(pf.cell(X, Y), T)) return false;
  u.mv = null; u.act = 0; W._shift(u, x * v, y * v, T); u.vx = x; u.vy = y; u.mvd = W.t; return true;
}
