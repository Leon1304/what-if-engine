// Platz auf dem Schirm: Meldungen, Kurzmeldung und Rohstoffleiste so einrichten, dass nichts Bedienbares verdeckt ist. Prüfung: tools/ui.mjs
const $ = s => document.querySelector(s), seen = s => { const e = $(s), r = e && !e.hidden && e.getBoundingClientRect(); return r && r.height ? r : null; };
// Handy quer oder hoch (gleiche Grenzen wie der Block „Handy“ in style.css)
export const tight = () => matchMedia('(max-height: 480px), (max-width: 640px)').matches;
// Unterkante des tiefsten dieser Teile, soweit sie waagerecht zwischen x0 und x1 liegen
export const under = (L, x0 = 0, x1 = innerWidth) => L.reduce((y, s) => { const r = seen(s); return r && r.right > x0 && r.left < x1 ? Math.max(y, r.bottom) : y; }, 0);
const TOP = ['#res', '#dipb', '#prod', '#age', '#goals', '#task', '#evs', '#steps'];
// Am Handy so viele ganze Meldungen, wie zwischen Kopfzeile und Schnellleiste passen; die Warenfrage steht immer unten und bleibt
export function fitFeed(hud) {
  const F = hud.el.feed; if (!tight()) { if (F.style.maxHeight) F.style.maxHeight = ''; return; } if (!hud.al.length) return; const r = F.getBoundingClientRect(), ask = F.querySelector('.al.ask'), h = Math.round(r.bottom - under([...TOP, '#hpick', '#toast'], r.left, r.right) - 5);
  F.style.maxHeight = Math.max(h, ask ? ask.offsetHeight : 0, 0) + 'px';
}
// Kurzmeldung am Handy unter Zielen, Aufgabe, Ereignissen und offener Heldenwahl
export function fitToast(T) { T.style.top = T.style.bottom = ''; if (!tight() && !$('#hud').hidden && $('#menu').hidden) {      // Rechner: über Auswahl und Befehlen, bei offener Heldenwahl darunter
    const q = T.getBoundingClientRect(), h = q.height, over = ['#info', '#cards'].map(seen).filter(r => r && r.right > q.left && r.left < q.right).map(r => r.top), p = seen('#hpick'); let y = Math.min(innerHeight - 200, ...over) - h - 14; if (p && p.bottom > y && p.top < y + h && p.right > q.left && p.left < q.right) y = p.bottom + 9; T.style.top = Math.max(4, Math.min(innerHeight - h - 4, y)) + 'px'; T.style.bottom = 'auto'; return; }
  if (!tight() || $('#hud').hidden || !$('#menu').hidden) return; T.style.top = Math.min(innerHeight - T.offsetHeight - 2, under(['#age', '#dipb', '#goals', '#task', '#evs', '#hint', '#hpick']) + 2) + 'px'; T.style.bottom = 'auto'; }
// Reicht die Rohstoffleiste bis ans Banner oder über den Rand, rückt sie zusammen (ohne die kleinen Siedlerzahlen, hoch auch kleiner)
export function fitRes(hud) { const E = hud.el.res; E.classList.remove('eng'); const a = seen('#age button'), r = seen('#res'); if (a && r && (E.scrollWidth > E.clientWidth + 1 || (r.top < a.bottom && r.bottom > a.top && r.right > a.left - 8 && r.left < a.left))) E.classList.add('eng'); }
// Jahreszeitenschild am Handy: klein (Symbol und Restzeit) neben dem Zeitalter, damit es keine eigene Zeile braucht. Passt es dort nicht, bleibt es bei den Ereignissen
export function fitSea() {
  const e = $('#evs .sea'); if (!e) return; e.classList.remove('klein'); if (!tight()) return; const a = seen('#age button'), z = seen('#tools'); if (!a || !z) return; e.classList.add('klein');
  const hoch = innerHeight > innerWidth, w = e.offsetWidth, h = e.offsetHeight, y = z.bottom + 4, g = hoch ? null : seen('#goals'), x = Math.max(a.right, g && g.top < y + h && g.bottom > y ? g.right : 0) + 6;
  const zu = ['#dipb', '#goals', '#prod', '#res', '#steps', '#task'].some(s => { const r = seen(s); return r && r.left < x + w + 3 && r.right > x - 3 && r.top < y + h && r.bottom > y; });
  if (zu || x + w > innerWidth - 4) e.classList.remove('klein'); else { e.style.left = x + 'px'; e.style.top = y + 'px'; }
}
