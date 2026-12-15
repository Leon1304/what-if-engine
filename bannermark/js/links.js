// Verbindungen zwischen nahen Wohnhäusern (nur Optik): welche Häuser einen Steg, Bogen oder eine Leine bekommen. Reine Logik ohne Grafik,
// gezeichnet wird in linkview.js. Gleiche oder verbündete Besitzer, fertige Häuser, 0–3 Zellen Lücke, ungefähr in einer Linie, Zwischenraum frei.
export const GAP = 3;
// H: [{ id, x, y, w, h, p }] in Zellen, ally(p, q): gleicher Bund, busy(i, j): Zelle von einem anderen Bau belegt
// → [{ a, b, ax, g, m, w }]: a links bzw. oben, b rechts bzw. unten, ax 0 = entlang x, 1 = entlang y, g Lücke in Zellen, m Mitte quer zur Achse, w gemeinsame Breite (Zellen)
export function pairs(H, ally, busy = () => false) {
  const C = [];
  for (const A of H) for (const B of H) {
    if (A === B || !ally(A.p, B.p)) continue;
    for (let ax = 0; ax < 2; ax++) {
      const a0 = ax ? A.y : A.x, a1 = a0 + (ax ? A.h : A.w), b0 = ax ? B.y : B.x, g = b0 - a1; if (g < 0 || g > GAP) continue;
      const lo = Math.max(ax ? A.x : A.y, ax ? B.x : B.y), hi = Math.min(ax ? A.x + A.w : A.y + A.h, ax ? B.x + B.w : B.y + B.h); if (hi - lo < 1) continue;      // mindestens eine Zelle gemeinsam
      const m = (lo + hi) / 2, row = Math.floor(m - .5); let free = true;                                                                                    // die Zellen auf der Linie zwischen beiden
      for (let k = a1; k < b0 && free; k++) for (const q of hi - lo >= 2 ? [row, row + 1] : [lo]) if (busy(ax ? q : k, ax ? k : q)) free = false;
      if (free) C.push({ a: A.id, b: B.id, ax, g, m, w: hi - lo, off: Math.abs(m - ((ax ? A.x + A.w / 2 : A.y + A.h / 2) + (ax ? B.x + B.w / 2 : B.y + B.h / 2)) / 2) });
    }
  }
  // je Hausseite höchstens eine Verbindung: die kürzeste, bei Gleichstand die geradeste, dann nach Nummer
  C.sort((p, q) => p.g - q.g || p.off - q.off || p.a - q.a || p.b - q.b); const side = new Set(), out = [];
  for (const c of C) { const s = c.a + ':' + (c.ax ? 'S' : 'E'), t = c.b + ':' + (c.ax ? 'N' : 'W'); if (side.has(s) || side.has(t)) continue; side.add(s); side.add(t); out.push({ a: c.a, b: c.b, ax: c.ax, g: c.g, m: c.m, w: c.w }); }
  return out;
}
