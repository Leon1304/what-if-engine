// Rechnen, das auf jedem Gerät bitgenau gleich ausfällt (nur + − × ÷ und Wurzel): Grundlage für Spielstände, KI und Partien übers Netz.
export const PI = 3.141592653589793, TAU = PI * 2;
export const clamp = (v, a, b) => (v < a ? a : v > b ? b : v), lerp = (a, b, t) => a + (b - a) * t, smooth = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
export function sin(x) { x -= Math.floor(x / TAU) * TAU; let s = 1; if (x > PI) { x -= PI; s = -1; } if (x > PI / 2) x = PI - x; const q = x * x; return s * x * (1 - q / 6 * (1 - q / 20 * (1 - q / 42 * (1 - q / 72 * (1 - q / 110))))); }
export const cos = x => sin(x + PI / 2);
export const dist = (a, b, c, d) => Math.sqrt((a - c) * (a - c) + (b - d) * (b - d));
// Zufall mit Zustand in einem Objekt (S.rs), damit er mitgespeichert wird
export function rnd(S) { let t = (S.rs = (S.rs + 0x6D2B79F5) | 0); t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }
export const hash = (x, y, s) => { let h = Math.imul(x | 0, 374761393) + Math.imul(y | 0, 668265263) + Math.imul(s | 0, 1274126177) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); h ^= h >>> 16; return (h >>> 0) / 4294967296; };
export function noise(x, y, s) { const i = Math.floor(x), j = Math.floor(y), u = smooth(x - i), v = smooth(y - j); return lerp(lerp(hash(i, j, s), hash(i + 1, j, s), u), lerp(hash(i, j + 1, s), hash(i + 1, j + 1, s), u), v); }
export const fbm = (x, y, s, n = 3) => { let a = 0, k = 1, t = 0; for (let o = 0; o < n; o++) { a += noise(x, y, s + o * 17) * k; t += k; k *= .5; x *= 2.03; y *= 2.03; } return a / t; };
