// Anzeige der letzten Stadt: Leiste mit allen Vierteln und ihren Besitzern über der Minikarte, gefärbte Viertel auf der Karte, Zusatz im Auswahlfeld. Gerechnet wird in stadt.js
import { BUILDINGS, COLORS } from './data.js'; import { t, tx } from './lang.js'; import { svg } from './icons.js'; import { VIER, PALAST, isStadt } from './stadt.js';
export const MARKE = { vmarkt: '#ffcf4a', vschmied: '#ff8a5a', vtempel: '#7fdc9a', vkorn: '#e0b25a', vbau: '#c98f5a', vstern: '#7fb7ea', vwache: '#c9d2dc', vbuch: '#f4e3c0', vpalast: '#ffd45e' };
const esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`), col = (W, i) => (i >= 0 ? COLORS[W.P[i].color] : null), hex = c => (typeof c === 'number' ? '#' + c.toString(16).padStart(6, '0') : c);
// Leiste: je Viertel ein Knopf in der Farbe des Besitzers, ein Klick springt hin. Reihenfolge wie im Uhrzeigersinn auf der Karte, der Palast zuletzt
export function stadtBar(H) {
  const W = H.W; if (!W.vt) return ''; const me = H.a.me, T = W.P[me]?.team; return W.places.filter(b => isStadt(b.t)).map(b => {
    const n = tx(BUILDINGS[b.t].n), cap = b.pr > 0 && b.cap >= 0 ? W.P.find(p => p.team === b.cap) : null, wer = cap ? t('vCap', cap.name, Math.floor(b.pr)) : b.own >= 0 ? t('vOf', W.P[b.own].name) : t('vFree'), c = hex(col(W, b.own)) || '#5b4a3a', k = cap ? hex(col(W, cap.i)) : '';
    return `<button class="vq${b.own >= 0 ? ' own' : ''}${b.own >= 0 && W.P[b.own].team === T ? ' us' : ''}${cap && cap.team !== T && b.own >= 0 && W.P[b.own].team === T ? ' alarm' : ''}${b.t === PALAST ? ' pal' : ''}" style="--c:${c}${cap ? `;--k:${k};--p:${Math.round(b.pr / 5) * 5}%` : ''}" data-a="at:${b.cx},${b.cy}" data-t="${esc(`${n}. ${wer}`)}" aria-label="${esc(n)}">${svg(b.t)}</button>`; }).join('');
}
export function stadtInfo(H, b) {
  const W = H.W; if (!W.vt || !isStadt(b.t)) return ''; const me = H.a.me, T = W.P[me]?.team, own = b.own >= 0 ? W.P[b.own] : null; let s = ''; if (b.t === PALAST && me >= 0) { const n = Math.min(VIER.most, W.vt[me].n); s += own?.i === me ? `<p class="good">${t('vPal', n, Math.round(n * VIER.je * 60))}</p>` : `<p class="dim">${t('vPal0', n)}</p>`; }
  if (own && me >= 0 && own.team !== T && W.vt[own.i].n - W.vt[me].n >= 2) s += `<p class="good">${t('vFast')}</p>`; return s;
}
// Minikarte: ein durchsichtiges Bild mit einem Punkt je Zelle, neu gemalt nur bei einem Wechsel des Besitzers
const rgb = c => { const v = parseInt(hex(c).slice(1), 16); return [v >> 16, v >> 8 & 255, v & 255]; };
export class StadtKarte {
  constructor(W) { this.W = W; this.sig = null; const c = this.c = document.createElement('canvas'); c.width = c.height = W.N; }
  draw(g, Z) {
    const { W } = this, L = W.land, N = W.N, Q = L.quart, O = [...L.qs.map((_, i) => W.places[i]?.own ?? -1), W.places.find(b => b.t === PALAST)?.own ?? -1], sig = O.join(); if (sig !== this.sig) {
      this.sig = sig; const x = this.c.getContext('2d'), im = x.createImageData(N, N), F = O.map(o => (o >= 0 ? rgb(col(W, o)) : [240, 224, 190])); for (let c = 0; c < N * N; c++) { const q = Q[c]; if (!q) continue; let edge = 0; for (const d of [1, -1, N, -N]) if (Q[c + d] !== q) edge = 1; const own = O[q - 1] >= 0, f = F[q - 1], i = c * 4; im.data[i] = f[0]; im.data[i + 1] = f[1]; im.data[i + 2] = f[2]; im.data[i + 3] = W.M.ter[c] === 1 ? 0 : edge ? (own ? 235 : 120) : own ? (W.M.ter[c] ? 175 : 120) : 0; } x.putImageData(im, 0, 0); }
    g.imageSmoothingEnabled = false; g.drawImage(this.c, 0, 0, Z, Z); g.imageSmoothingEnabled = true;
  }
}
