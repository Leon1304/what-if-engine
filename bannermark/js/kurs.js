// Wohin ein Belagerungsgerät im Bild schaut (nur Bild, keine Regel). Schweres Gerät dreht nicht bei jedem Schubser:
// - Fahrtrichtung aus der geglätteten Bewegung (v.kx, v.ky), nicht aus dem einzelnen Takt
// - Wer ohne Befehl auf seinem Platz steht und nur zurechtgerückt wird, behält die Blickrichtung und rollt notfalls rückwärts
// - Nach dem letzten Schuss bleibt das Rohr noch HALT Takte auf dem Ziel, statt zwischen Ziel und Aufstellung zu pendeln
export const HALT = 50, NAH = 2.6, ROLLT = .45;
export function kurs(v, u, t, dt, hz) {
  const k = Math.min(1, dt * 2.5); v.kx = (v.kx || 0) + ((v.x - v.px) * hz - (v.kx || 0)) * k; v.ky = (v.ky || 0) + ((v.y - v.py) * hz - (v.ky || 0)) * k;
  if (u.act === 2 && (u.vx || u.vy)) { v.zt = t; return Math.atan2(u.vx, u.vy); }
  const home = !u.o && Math.hypot(u.x - u.hx, u.y - u.hy) < NAH;
  if (!home && Math.hypot(v.kx, v.ky) > ROLLT) { v.zt = -99; return Math.atan2(v.kx, v.ky); }
  if (t - (v.zt ?? -99) < HALT) return v.a;
  if (!u.o && (u.fx || u.fy)) return Math.atan2(u.fx, u.fy);
  if (u.act && (u.vx || u.vy)) return Math.atan2(u.vx, u.vy);
  return v.a;
}
