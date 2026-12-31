// KI zu wehrgang.js: eigene Mauern besetzen, fremde erstürmen. „Leicht“ stürmt nie, „Mittel“ erst nach kurzem Warten und bei klarer Übermacht, ab „Schwer“ sofort, wenn die Besatzung es zulässt. Mit Belagerungsgerät stürmt sie nur eine schwach besetzte Mauer, außer das Rammen kommt seit zwei Minuten nicht voran
import { C, UNITS } from './data.js'; import { dist } from './num.js'; import { climber, LADDER } from './wehrgang.js'; import { zug } from './belagern.js';
const rng = u => !!UNITS[u.t].rng;
// Feinde vor dem Dorf: Schützen in der Nähe steigen auf das nächste eigene Mauerstück dort
export function garrison(X, t) {
  const { W, A, p, me } = X; if (W.t < (A.gnT || 0)) return; A.gnT = W.t + 20; let b = null, bd = 17; for (const q of W.B) { if (q.p !== me || q.t !== 'walls' || !q.done || q.dead) continue; const d = dist(q.cx, q.cy, t.x, t.y); if (d < bd) { bd = d; b = q; } } if (!b) return;
  const max = [3, 6, 10, 16, 16][p.ai]; let n = 0; const L = []; for (const u of X.army) { if (u.in || !rng(u) || !climber(u)) continue; if (u.on || u.o?.k === 'man') { n++; continue; } const d = dist(u.x, u.y, b.cx, b.cy); if (d < 24 && dist(u.x, u.y, t.x, t.y) > 4) L.push([d, u]); } if (n >= max || !L.length) return;
  L.sort((a, c) => a[0] - c[0] || a[1].id - c[1].id); W.act(me, { c: 'man', u: L.slice(0, max - n).map(q => q[1].id), b: b.id });
}
export const aloft = u => u.on > 0 || u.o?.k === 'man';
// Vor einer feindlichen Steinmauer (w): 1 = Sturm läuft oder beginnt jetzt, 0 = lieber rammen
export function escalade(X, w, army, si) {
  const { W, A, p, me } = X; if (p.ai < 1 || !['walls', 'gates'].includes(w.t)) return 0; let on = 0; for (const u of army) if (u.o?.k === 'storm') on++; if (on > 2) return 1; if (W.t < (A.lsT || 0) || !W.can(p, LADDER)) return 0;
  const L = army.filter(u => climber(u) && !u.on && dist(u.x, u.y, w.cx, w.cy) < 26), M = L.filter(u => !rng(u)); if (M.length < 5) return 0; let def = 0, low = 0; W.near(w.cx, w.cy, 11, u => { if (!W.foe(me, u.p) || !UNITS[u.t].atk || u.t === 'worker') return; if (u.on && !rng(u)) def += 1.6; else if (u.on) def++; else low += .6; });
  const men = M.length + (L.length - M.length) * .4, odds = men / (def + low + 1); const lang = W.t - A.at, fest = lang > 1200 && zug(X) > 600; if (p.ai < 2 && lang < 450) return 0; if (odds < (si.length && !fest ? (p.ai < 2 ? 3 : 2.6) : p.ai < 2 ? 1.8 : 1.5)) return 0; A.lsT = W.t + 400; const r = W.act(me, { c: 'storm', u: M.map(u => u.id), b: w.id }); if (!r.ok) return 0; A.esc = (A.esc | 0) + 1; return 1;
}
// Der Weg zum Ziel führt durch eine Lücke weit um eine Steinmauer herum (l: gefundener Weg): ab „Mittel“ geht das Heer dann lieber mit Leitern darüber. 1 = Sturm läuft
export function shortcut(X, l, army, idle, c) {
  const { W, A, p, me } = X, t = A.tgt; if (p.ai < 1 || !l.length) return 0; const dx = t.x - c[0], dy = t.y - c[1], D = Math.sqrt(dx * dx + dy * dy); if (D < 6 || l.length * C < D * 1.35 + 12) return 0; let w = null, wd = 26;
  for (const b of W.B) { if (b.dead || !b.done || b.t !== 'walls' || !W.foe(me, b.p) || !W.seen(me, b)) continue; const x = b.cx - c[0], y = b.cy - c[1], a = (x * dx + y * dy) / D; if (a < 0 || a > D || a >= wd || Math.abs(x * dy - y * dx) / D > 1.6) continue; wd = a; w = b; } if (!w || !escalade(X, w, army, army.filter(u => UNITS[u.t].tags.includes('siege')))) return 0;
  const R = idle.filter(u => u.o?.k !== 'storm' && !u.on && dist(u.x, u.y, w.cx, w.cy) > 11); if (R.length) W.act(me, { c: 'amove', u: R.map(u => u.id), x: w.cx - dx / D * 8, y: w.cy - dy / D * 8 }); return 1;
}
