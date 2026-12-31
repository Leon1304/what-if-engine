// Formationen der Völker 45–53 (FORMS 64–72): Plätze und Wirkung. Alles steht im Feld g der Formation (voelker_w2a.js, voelker_w2b.js), hier wird es nur gelesen. arms.js fragt hier nach. Ohne DOM, bitgleich
// g.pace Tempo · g.tight Abstand · g.lay 'rows' (Standard) | 'loose' | 'ring' | 'arc' | 'wedge' · g.k [Reihen, kleinste, größte Breite] · g.db Tiefe · g.zig jede zweite Reihe versetzt
// g.gd was durchkommt: melee, cav, shot, siege von vorn (at: 1 = günstige Werte nur im Stand), flank Hiebe von Seite und Rücken, stand Hiebe im Stand · g.ed eigener Schaden: shot Schützen im Stand, move alle in Bewegung, meleeMove Nahkämpfer in Bewegung · g.charge Ansturm der Reiter
import { FORMS_W2 } from './voelker_w2.js'; import { UNITS } from './data.js';
export const W2_A = 64, G2 = FORMS_W2.map(q => q.g); const at = f => G2[f - W2_A], clamp = (v, a, b) => Math.max(a, Math.min(b, v)), each = fn => Object.fromEntries(G2.map((g, i) => [i + W2_A, fn(g)]));
export const PACE_W2 = each(g => g.pace), TIGHT_W2 = each(g => g.tight), isW2 = f => f >= W2_A;
// Plätze wie ranks() in arms.js: [Figur, seitlich, nach hinten, Blick seitlich, Blick nach hinten, Gruppe]
export function ranksW2(S, f, w) {
  const g = at(f), o = [], n = S.length, [q, a, b] = g.k || [3, 4, 20], db = g.db || 1, put = (u, s, t, key, x = 0, y = -1) => o.push([u, s, t, x, y, key]), k = w || clamp(Math.ceil(n / q), a, b);
  const mid = () => { let p = 1e9, z = -1e9; for (const c of o) { p = Math.min(p, c[2]); z = Math.max(z, c[2]); } for (const c of o) c[2] -= (p + z) / 2; return o; };
  if (g.lay === 'loose') { const m = w || clamp(Math.ceil(n / 3), 3, 12); S.forEach((u, i) => { const j = (i / m) | 0, r = i % m; put(u, (r - (Math.min(m, n - j * m) - 1) / 2) * 1.5 + ((i * 7) % 5 - 2) * .22, j * 1.6 + ((i * 11) % 7 - 3) * .18, 'f' + j); }); return mid(); }
  if (g.lay === 'ring') {      // Karree: außen, was zuschlägt, innen, was schießt
    const m = Math.max(1, n <= 6 ? n : Math.ceil(n * (n > 40 ? .45 : .62))), T = [...S.filter(u => !UNITS[u.t].rng), ...S.filter(u => UNITS[u.t].rng)], O = T.slice(0, m), I = T.slice(m), s = Math.max(1, Math.ceil(m / 4)), h = Math.max(s / 2, Math.sqrt(I.length) * .5 + .7);
    O.forEach((u, i) => { const c = i % 4, j = (i / 4) | 0, z = Math.ceil((m - c) / 4), x = (j - (z - 1) / 2) * Math.max(1, 2 * h / s); if (c === 0) put(u, x, -h, 'o0', 0, -1); else if (c === 1) put(u, x, h, 'o1', 0, 1); else if (c === 2) put(u, -h, x, 'o2', -1, 0); else put(u, h, x, 'o3', 1, 0); });
    const c = Math.max(1, Math.ceil(Math.sqrt(I.length))), r = Math.ceil(I.length / c); I.forEach((u, i) => { const j = (i / c) | 0; put(u, i % c - (Math.min(c, I.length - j * c) - 1) / 2, j - (r - 1) / 2, 'i' + j); }); return o;
  }
  if (g.lay === 'wedge') { for (let i = 0, j = 0; i < n; j++) { const m = Math.min(w || 11, 1 + j * 2), R = S.slice(i, i + m); R.forEach((u, c) => put(u, c - (R.length - 1) / 2, j, 'f' + j)); i += m; } return mid(); }
  for (let i = 0, j = 0; i < n; i += k, j++) { const R = S.slice(i, i + k), c = (R.length - 1) / 2, z = g.zig ? (j & 1 ? .25 : -.25) : 0; R.forEach((u, r) => put(u, r - c + z, j * db + (g.lay === 'arc' ? (r - c) * (r - c) / Math.max(1, c) * .28 : 0), 'f' + j)); }
  return mid();
}
// Wie viel vom Treffer durchkommt. c = 1 von vorn … −1 von hinten, shot = Geschoss, still = steht
export function guardW2(f, a, c, siege, shot, still) {
  const d = at(f).gd; if (!d) return 1; const cav = a.tags?.[0] === 'cav' && !a.rng; let v;
  if (siege) v = d.siege; else if (d.flank && c < .3) v = d.flank; else v = shot ? d.shot : cav && d.cav || d.melee;
  v = v || 1; if (v < 1 && d.at && !still) v = 1; if (d.stand && still && !siege && !shot) v *= d.stand; return v;
}
// Angriff aus der Form
export function edgeW2(f, d, hit, still) { const e = at(f).ed; if (!e) return; if (still ? e.shot && d.rng : e.move) hit.atk *= still ? e.shot : e.move; if (!still && e.meleeMove && !d.rng) hit.atk *= e.meleeMove; }
export const chargeW2 = f => at(f).charge || 0;
