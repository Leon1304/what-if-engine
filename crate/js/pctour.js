// PC-Führung (Leons Wunsch: „damit man weiß, was man am PC alles machen kann“): beim ersten Öffnen des Laptops im Tutorial
// geht eine Karte nacheinander durch alle Reiter – der Reiter wird geöffnet und hervorgehoben, die Karte erklärt, was man dort tun kann.
// Weiter/Zurück/Überspringen (auch → / Enter / ←). Laptop schließen = Pause, beim nächsten Öffnen geht es dort weiter.
// „?“ oben rechts startet die Führung jederzeit neu. Stand: eco.S.pcTour (undefined = nie gesehen, Zahl = Schritt, 'done').
// Texte: 'tour.<id>' (Titel) und 'tour.<id>.1' … (Punkte), Knöpfe 'tour.next' usw. (i18n.js).
import { padDom } from './gamepad.js';   // Controller: Tastennamen → Symbole

export const TOUR = [
  { id: 'intro', n: 2 },
  { id: 'contracts', tab: 'contracts', n: 3 },
  { id: 'shop', tab: 'shop', n: 3 },
  { id: 'fleet', tab: 'fleet', n: 3 },
  { id: 'upgrades', tab: 'upgrades', n: 3 },
  { id: 'staff', tab: 'staff', n: 2 },
  { id: 'software', tab: 'software', n: 2 },
  { id: 'lab', tab: 'lab', n: 2 },
  { id: 'store', tab: 'store', n: 2 },
  { id: 'books', tab: 'books', n: 2 },
  { id: 'top', hl: 'top', n: 3 },
  { id: 'end', n: 1 },
];
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export class PcTour {
  constructor(app, ui) { this.app = app; this.ui = ui; }
  get S() { return this.app.eco?.S; }
  active() { const s = this.S?.pcTour; return Number.isInteger(s) && s >= 0 && s < TOUR.length; }
  step() { return this.active() ? this.S.pcTour : -1; }
  // Laptop geöffnet: im Tutorial beim allerersten Mal von selbst starten
  onOpen() {
    const S = this.S; if (!S) return;
    if (S.pcTour === undefined && this.ui.tut?.active?.()) S.pcTour = 0;
    if (this.active()) this.go(S.pcTour, false);
    else this.render();
  }
  start() { if (!this.S) return; this.S.pcTour = 0; this.go(0); }
  go(i, sound = true) {
    const S = this.S; if (!S) return;
    if (i >= TOUR.length) return this.finish();
    S.pcTour = Math.max(0, i);
    const st = TOUR[S.pcTour];
    if (st.tab) this.ui.tab = st.tab;
    if (sound) this.app.audio?.play('ui_click');
    if (this.ui.mode === 'laptop') this.ui.renderLaptop(); else this.render();
  }
  next() { if (this.active()) this.go(this.S.pcTour + 1); }
  back() { if (this.active() && this.S.pcTour > 0) this.go(this.S.pcTour - 1); }
  finish() {
    const S = this.S; if (!S) return;
    S.pcTour = 'done'; this.ui.tab = this.ui.tut?.tab?.() || 'contracts';
    this.app.audio?.play('ui_ok'); this.app.events?.('pcTour', { done: true });
    if (this.ui.mode === 'laptop') this.ui.renderLaptop(); else this.render();
  }
  // Tasten im Laptop: true = verbraucht
  key(e) {
    if (!this.active()) return false;
    if (e.code === 'ArrowRight' || e.code === 'Enter' || e.code === 'NumpadEnter') { e.preventDefault(); this.next(); return true; }
    if (e.code === 'ArrowLeft') { e.preventDefault(); this.back(); return true; }
    return false;
  }
  // Karte + Hervorhebung (nach jedem renderLaptop: Reiter werden neu gezeichnet)
  render() {
    const scr = this.ui.$('.lt-screen'); if (!scr) return;
    let el = scr.querySelector('.tour');
    for (const b of scr.querySelectorAll('.tour-on')) b.classList.remove('tour-on');
    if (!this.active()) { el?.remove(); return; }
    const t = this.app.t, i = this.S.pcTour, st = TOUR[i];
    if (st.tab) scr.querySelector(`.lt-tabs [data-tab="${st.tab}"]`)?.classList.add('tour-on');
    if (st.hl === 'top') { scr.querySelector('.lt-stat')?.classList.add('tour-on'); scr.querySelector('.lt-help')?.classList.add('tour-on'); }
    if (!el) { el = document.createElement('div'); el.className = 'tour'; scr.appendChild(el); }
    el.className = 'tour' + (st.tab || st.hl ? '' : ' mid');
    const pts = []; for (let k = 1; k <= st.n; k++) pts.push(`<li>${esc(t(`tour.${st.id}.${k}`, { tut: this.ui.tut?.active?.() ? 1 : 0 }))}</li>`);
    const dots = TOUR.map((_, k) => `<i class="${k === i ? 'on' : k < i ? 'was' : ''}"></i>`).join('');
    el.innerHTML = `<div class="tour-h"><b>${esc(t('tour.' + st.id))}</b><span>${i + 1} / ${TOUR.length}</span></div><ul>${pts.join('')}</ul>
      <div class="tour-f"><div class="tour-dots">${dots}</div>
        ${i < TOUR.length - 1 ? `<button class="btn ghost sm" data-act="tourSkip">${esc(t('tour.skip'))}</button>` : ''}
        ${i > 0 ? `<button class="btn ghost sm" data-act="tourBack">${esc(t('tour.back'))}</button>` : ''}
        <button class="btn hz sm" data-act="tourNext">${esc(t(i < TOUR.length - 1 ? 'tour.next' : 'tour.done'))}</button></div>`;
    padDom(el.querySelector('ul'));
  }
}
