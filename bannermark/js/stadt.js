// Regeln der letzten Stadt (Karte lastcity, maps_stadt.js): Jedes Viertel hat ein Wahrzeichen, das wie ein eroberbarer Ort (places.js) eingenommen wird und seinem Halter einen eigenen Vorteil bringt. Ohne DOM, bitgenau wie sim.js.
// W.vt[Volk] = Wirkung der gehaltenen Viertel { n Viertel der Seite, atk, bau, lehre, buch, heil }. Folgt allein aus den Besitzern in W.places, wird jede Sekunde und nach dem Laden neu gerechnet und steht deshalb nicht im Spielstand.
// Gegen Lawinen: Jeder Vorteil gilt nur einmal, der Palast zählt höchstens VIER.most Viertel, und wer mindestens zwei Viertel weniger hält als der Besitzer, nimmt dessen Wahrzeichen um die Hälfte schneller ein.
import { cos, sin, dist } from './num.js'; import { VIERTEL } from './maps_stadt.js';
export { VIERTEL }; export const PALAST = 'vpalast', isViertel = t => t[0] === 'v' && VIERTEL.includes(t), isStadt = t => t === PALAST || isViertel(t);
export const VIER = { atk: 1.08, bau: 1.25, lehre: 1.2, buch: 1.25, heil: 1, ruhe: 60, most: 4, je: .3, eile: 1.5, r: 8.6 };      // atk = Angriff (Schmiede) · bau, lehre, buch = Tempo beim Bauen, Ausbilden, Forschen · heil = Leben je Sekunde überall, ruhe Takte nach dem letzten Treffer · je = Gold und Nahrung je Sekunde und Viertel im Palast · r = Umkreis der Einnahme am Palast
export const STADTORT = { vmarkt: { pay: [2, .8] }, vkorn: { pay: [0, 1] }, vschmied: {}, vtempel: { heal: 2, rad: 12, back: 0 }, vbau: {}, vstern: { sight: 23 }, vwache: {}, vbuch: {}, vpalast: { sight: 13 } };
const team = (W, b) => (b.own < 0 ? -1 : W.P[b.own].team), KEIN = { n: 0, atk: 1, bau: 1, lehre: 1, buch: 1, heil: 0 };
// Wahrzeichen und Palast setzen; nur der Palast ist bewacht
export function stadtInit(W, guard) {
  const add = (t, x, y) => { const b = W._put(t, -1, x, y, 0, true); Object.assign(b, { own: -1, cap: -1, pr: 0, cd: 0 }); W.places.push(b); return b; }, m = W.N >> 1; for (const [x, y, , k] of W.land.qs) add(k, x, y);
  const b = add(PALAST, m - 2, m - 2); if (guard) { const L = W.land.city, a = L.turn + 3.14159265 / L.q; W._camp([Math.floor(m + cos(a) * 3.6), Math.floor(m + sin(a) * 3.6), 1]); W.chests.at(-1).pl = b.id; } wirkung(W);
}
export function wirkung(W) {
  if (!W.land?.city) return; const n = {}; for (const b of W.places) { const t = team(W, b); if (t >= 0 && isViertel(b.t)) (n[t] ||= new Set()).add(b.t); }
  W.vt = W.P.map(p => { const S = n[p.team]; return S ? { n: S.size, atk: S.has('vschmied') ? VIER.atk : 1, bau: S.has('vbau') ? VIER.bau : 1, lehre: S.has('vwache') ? VIER.lehre : 1, buch: S.has('vbuch') ? VIER.buch : 1, heil: S.has('vtempel') ? VIER.heil : 0 } : KEIN; });
}
// Faktor der Art k für Volk i; auf allen anderen Karten genau 1
export const vier = (W, i, k) => (W.vt ? W.vt[i]?.[k] ?? 1 : 1);
export const eile = (W, b, t) => { if (!W.vt || b.own < 0) return 1; const q = W.P.find(p => p.team === t); return W.vt[b.own].n - W.vt[q.i].n >= 2 ? VIER.eile : 1; };
// Jede Sekunde nach der Einnahme: Palast zahlt, Tempel heilt Truppen im ganzen Land
export function stadtSecond(W) {
  if (!W.vt) return; wirkung(W); for (const b of W.places) if (b.t === PALAST && b.own >= 0 && W.P[b.own].alive) { const p = W.P[b.own], v = Math.min(VIER.most, W.vt[p.i].n) * VIER.je; for (const r of [0, 2]) { p.res[r] += v; p.sum.got[r] += v; } }
  if (W.vt.some(v => v.heil)) for (const u of W.U) { if (u.dead || u.in || u.p === 'w' || !W.vt[u.p]?.heil || W.t - (u.ht || -999) <= VIER.ruhe) continue; W._mend(u, W.vt[u.p].heil); }
}
// ---------- Computergegner ---------- Wert eines Orts als Wegstrecke, die er dafür in Kauf nimmt: Der Palast lohnt erst mit mehreren Vierteln
export function wert(W, i, b) { const v = W.vt[i]; if (b.t === PALAST) return v.n >= 2 ? 22 : -30; return ({ vmarkt: 16, vkorn: 12, vschmied: 12, vtempel: 9, vwache: 8, vbau: 7, vbuch: 6, vstern: 2 })[b.t] || 0; }
// Lebende Wächter eines Orts
export const wache = (W, b) => { const c = W.chests.find(c => c.pl === b.id); return c && !c.got && c.g ? c.g.map(i => W.id.get(i)).filter(u => u && !u.dead) : []; };
// Bauverbot in der Stadt: nur Mauern, Tore und Fallen
export const stadtCheck = (W, d, c) => (W.land.quart[c] && (!d.wall && !d.gate && !d.trap && !d.spiky || W.land.walls.some(w => w[4] === 7 && dist(w[0], w[1], c % W.N + .5, (c / W.N | 0) + .5) < w[6] / 2 + 1.2)) ? 'ruins' : null);
export const viertelAt = (W, x, y) => { const L = W.land; if (!L?.city) return -1; return L.quart[W.pf.cell(x, y)] - 1; };
