// Oberfläche der Himmelsinseln: Namen der Winde, Anzeige des nächsten Windes, Karten des Windtempels, Brücken auf der Minikarte. Liest nur W.wan, Befehle gehen über a.cmd({c:'wind'}). Regeln: himmel.js
import { C } from './data.js'; import { tx, t } from './lang.js'; import { svg } from './icons.js'; import { isSky, linked, WIND } from './himmel.js'; import { STATES } from './maps_himmel.js'; import { noise } from './num.js'; import { play } from './audio.js';
const HZ = 10; export const WINDS = [
  { i: 'wind0', n: ['Ostwind', 'East wind'], d: ['Jede Heimatinsel hängt an der Garteninsel zur einen Seite, die Garteninseln hängen an der Mitte', 'Each home island is joined to the garden island on its one side, and the garden islands to the middle'] },
  { i: 'wind1', n: ['Westwind', 'West wind'], d: ['Jede Heimatinsel hängt an der Garteninsel zur anderen Seite, die Garteninseln hängen an der Mitte', 'Each home island is joined to the garden island on its other side, and the garden islands to the middle'] },
  { i: 'wind2', n: ['Wirbelwind', 'Whirlwind'], d: ['Alle äußeren Inseln bilden einen Ring, die Mitte ist abgeschnitten', 'All outer islands form a ring, the middle is cut off'] },
  { i: 'wind3', n: ['Südwind', 'South wind'], d: ['Jede Heimatinsel hängt direkt an der Mitte und an ihrer Garteninsel', 'Each home island is joined straight to the middle and to its garden island'] },
  { i: 'wind4', n: ['Nordwind', 'North wind'], d: ['Jede Heimatinsel hängt direkt an der Mitte und an der Garteninsel zur anderen Seite', 'Each home island is joined straight to the middle and to the garden island on its other side'] }];
export const windName = i => tx(WINDS[i].n);
const mmss = s => `${(s / 60) | 0}:${String(Math.round(s) % 60).padStart(2, '0')}`;
// Ruhige Zeit: kleine Anzeige, welcher Wind als Nächstes kommt. Während Warnung und Treiben zeigt das Ereignis selbst die Zeit (W.E.cur)
export function windChip(W) { if (!isSky(W) || W.wan.st) return ''; const w = W.wan, s = Math.max(0, (w.t0 - W.t) / HZ + WIND.warn); return `<button class="chip" data-a="sky" data-t="${t('windNow', windName(w.cur), windName(w.nx), mmss(s))}">${svg(WINDS[w.nx].i)}<span>${windName(w.nx)}</span><b>${mmss(s)}</b></button>`; }
// Karten des gehaltenen Windtempels: ein Feld je Wind. Der jetzige ist gesperrt, der nächste leuchtet
export function windCards(H, o, b) {
  const { W, a } = H, w = W.wan; if (!isSky(W)) return o; const S = STATES(W.land.sky.m); S.forEach((_, i) => { o[i] = { html: svg(WINDS[i].i), n: windName(i), d: tx(WINDS[i].d), act: i === w.nx, badge: i === w.nx ? '✓' : '', why: i === w.cur && !w.st ? 'windcur' : w.st ? 'windlate' : '', on: () => { a.cmd({ c: 'wind', b: b.id, i }); play('tech'); } }; }); return o;
}
export function windInfo(H) { const w = H.W.wan; if (!isSky(H.W)) return ''; const s = Math.max(0, ((w.st ? w.t1 : w.t0 + WIND.warn * HZ) - H.W.t) / HZ); return `<p>${t(w.st === 2 ? 'windDrift' : 'windNext', windName(w.nx), mmss(s))}</p>`; }
// Farbe des Himmels auf der Karte: Wolken, unter dem Südrand der Inseln ein Streifen Fels
export function skyTone(M, i) { const N = M.N, O = M.land.sky.own, y = (i / N) | 0; if (y && O[i - N]) return [112, 96, 84]; if (y > 1 && O[i - 2 * N]) return [128, 126, 134]; const x = i % N, k = Math.min(1, Math.max(0, (noise(x / 9, y / 6, 5) * .65 + noise(x / 3.5, y / 2.5, 6) * .35 - .3) * 2.4)); return [92 + k * 134, 140 + k * 94, 190 + k * 54]; }
// Vorschau im Menü: alle Kettenbrücken, die der Reihe nach einrasten
export function skyPre(M, g, s) { const S = M.land?.sky; if (!S) return; g.save(); for (const [c, b, d] of [['#1a110a', 2.6, []], ['#d8a868', 1.7, []], ['#7a522c', 1.7, [1.2, 2.6]]]) { g.strokeStyle = c; g.lineWidth = Math.max(1.2, b * s); g.setLineDash(d); g.beginPath(); for (const k of S.links) { g.moveTo(k.x * s, k.y * s); g.lineTo(k.X * s, k.Y * s); } g.stroke(); } g.restore(); }
// Brücken über dem Nebel: offene als Steg, kommende gestrichelt in Gold, gehende während der Warnung blinkend. Man sieht jede Verbindung, von der man ein Ende kennt
export function windMap(W, g, s, knows, now) {
  if (!isSky(W)) return; const w = W.wan, L = W.land.sky.links; g.save(); g.lineCap = 'butt'; const line = (k, c, b, d = []) => { g.setLineDash(d); g.strokeStyle = c; g.lineWidth = b; g.beginPath(); g.moveTo(k.x * s, k.y * s); g.lineTo(k.X * s, k.Y * s); g.stroke(); };
  L.forEach((k, z) => { if (!knows(k.x * C, k.y * C) && !knows(k.X * C, k.Y * C)) return; const a = linked(W, z, w.cur) && w.st !== 2, b = linked(W, z, w.nx), q = Math.max(3.2, 2.1 * s); if (a) { const weg = w.st && !b; line(k, '#1a110a', q + 2.4); line(k, weg ? (now % 700 < 350 ? '#ff6a3c' : '#7a3a22') : '#d8a868', q); line(k, '#7a522c', q, [1.4, 3.2]); } else if (b) { g.lineDashOffset = -now / 90; line(k, '#1a110ab0', q + 1.4, [6, 5]); line(k, w.st ? '#ffe08a' : '#ffd45ecc', q * .62, [6, 5]); g.lineDashOffset = 0; } }); g.restore();
}
