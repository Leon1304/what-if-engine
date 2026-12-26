// Nachtfackeln: In jedem Trupp tragen nur die vier Ecken eine Fackel, in kleinen Gruppen (unter vier Mann) einer. Nur Bild, die Simulation weiß davon nichts.
// Ein Trupp sind Soldaten eines Spielers, die dicht beieinander stehen oder in dieselbe Richtung laufen. Reine Rechnung ohne Grafik.
export const NAH = 1.9;      // so weit stehen Nachbarn im selben Trupp höchstens auseinander (Welt)
const K = [[1, 1], [1, -1], [-1, 1], [-1, -1]];
// U: Soldaten { id, p, x, y, vx, vy, mv } · alt: Träger der letzten Runde (behalten ihre Fackel, solange kaum einer weiter außen läuft) → Set der Träger
export function ecken(U, alt = new Set()) {
  const G = new Map(), out = new Set(), seen = new Set(), key = (p, i, j) => p + ',' + i + ',' + j;
  const L = U.map(u => { const l = u.mv ? Math.hypot(u.vx || 0, u.vy || 0) : 0; return { id: u.id, p: u.p, x: u.x, y: u.y, a: l > 1e-6 ? u.vx / l : 0, b: l > 1e-6 ? u.vy / l : 0, i: Math.floor(u.x / NAH), j: Math.floor(u.y / NAH) }; });
  for (const q of L) { const k = key(q.p, q.i, q.j); let g = G.get(k); if (!g) G.set(k, g = []); g.push(q); }
  for (const s of L) {
    if (seen.has(s)) continue; seen.add(s); const T = [s];
    for (let n = 0; n < T.length; n++) { const q = T[n], go = q.a || q.b; for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (const r of G.get(key(q.p, q.i + i, q.j + j)) || []) { if (seen.has(r) || Math.hypot(r.x - q.x, r.y - q.y) > NAH || !go !== !(r.a || r.b) || go && q.a * r.a + q.b * r.b < .3) continue; seen.add(r); T.push(r); } }
    if (T.length < 4) { out.add((T.find(q => alt.has(q.id)) || T.reduce((a, b) => b.id < a.id ? b : a)).id); continue; }
    let fx = 0, fy = 0, mx = 0, my = 0; for (const q of T) { fx += q.a; fy += q.b; mx += q.x / T.length; my += q.y / T.length; } const l = Math.hypot(fx, fy); if (l > 1e-6) { fx /= l; fy /= l; } else { fx = 0; fy = 1; }
    for (const [f, s2] of K) { let best = null, w = -1e9; for (const q of T) { if (out.has(q.id)) continue; const X = q.x - mx, Y = q.y - my, v = f * (X * fx + Y * fy) + s2 * (X * fy - Y * fx) + (alt.has(q.id) ? .5 : 0); if (v > w) { w = v; best = q; } } out.add(best.id); }
  }
  return out;
}
