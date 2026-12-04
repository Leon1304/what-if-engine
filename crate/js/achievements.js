// Erfolge mit lustigen Titeln (Hallen-Ereignisse). Gespeichert in eco.S.hx.ach {id: Spielzeit}; Zähler in hx.st (ev_common.stat).
// Freigeschaltet → Meldung (Toast „level“), Fanfare, XP (Stufenaufstieg wie bei Lieferungen), app.events('achievement', {id}).
// Anzeige: Laptop-Pinnwand (ev_board.js). Texte: ach.<id> (Titel) und achd.<id> (Bedingung) in i18n_hall.js.
import { hx, stat, first, live } from './ev_common.js';

// [id, Zähler, Schwelle, XP]
export const ACH = [
  ['chickenMogul', 'chickensSold', 20, 60], ['chickenKeeper', 'chickensKept', 40, 25], ['squeaker', 'squeaks', 25, 15], ['chickenFlight', 'chickenThrows', 10, 15],
  ['pigeonWhisperer', 'pigScared', 15, 30], ['applause', 'claps', 20, 15], ['spotless', 'wiped', 15, 25], ['complaints', 'complaints', 3, 15],
  ['catAdopt', 'catAdopted', 1, 40], ['petZoo', 'catPets', 10, 25], ['gravity', 'catKnock', 10, 15], ['catHunter', 'catHunts', 5, 30],
  ['letThereBeLight', 'fastFix', 1, 30], ['ecoMode', 'outages', 3, 20], ['torchHero', 'torch', 10, 10], ['lightning', 'stormOutages', 1, 25],
  ['bucketEngineer', 'bucketSaves', 1, 25], ['roofOver', 'roofFixed', 1, 20], ['waterDamage', 'wetRuined', 1, 10],
  ['muscle', 'pushStarts', 1, 30], ['breakdown', 'trucksFreed', 3, 30], ['satnav', 'lostDrivers', 2, 15], ['noRefunds', 'wrongDeliveries', 2, 15],
  ['stormProof', 'storms', 1, 20], ['winterService', 'shoveled', 20, 30],
  ['model', 'inspPassed', 1, 40], ['showcase', 'inspPassed', 3, 60], ['defects', 'inspFailed', 1, 10],
  ['powerNap', 'naps', 3, 15], ['alarmClock', 'wokeUp', 3, 15], ['cakeBoss', 'cakes', 2, 25], ['butterfingers', 'oops', 5, 15],
  ['earworm', 'radioSwitch', 10, 15], ['stationHunter', 'stations', 3, 25], ['newsJunkie', 'radioHeard', 15, 20], ['busyDay', 'eventKinds', 10, 50],
];

export class Achievements {
  constructor() { this.name = 'ach'; }
  init(app) {
    this.app = app; app.achievements = this;
    app.on((n, d) => {
      const H = hx(app); if (!H) return;
      if (n === 'randomEvent' && (d?.on || d?.phase === 'start')) { H.seen ||= {}; if (!H.seen[d.id]) { H.seen[d.id] = 1; H.st.eventKinds = Object.keys(H.seen).length; } }
      if (n === 'torch') stat(app, 'torch');
      if (n === 'radio') { const R = H.radio; H.st.stations = R ? [0, 1, 2, 3, 4, 5].filter(i => R.heard & (1 << i)).length : 0; }
    });
  }
  list() { const H = hx(this.app) || { ach: {}, st: {} }; return ACH.map(([id, k, n, xp]) => ({ id, k, n, xp, have: Math.min(n, H.st[k] || 0), at: H.ach[id] ?? null })); }
  count() { const H = hx(this.app); return H ? Object.keys(H.ach).length : 0; }
  update() {
    const app = this.app, H = hx(app); if (!H || app.coop?.guest) return;
    const S = app.eco.S;
    for (const [id, k, n, xp] of ACH) {
      if (H.ach[id] != null || (H.st[k] || 0) < n) continue;
      H.ach[id] = Math.round(S.time);
      const lv0 = app.eco.level(); S.xp += xp;
      if (live(app) || app.started) {
        app.ui?.toast(app.t('ach.toast', { name: app.t('ach.' + id), n: xp }), 'level'); app.audio?.play('achieve');
        if (this.count() === 1) first(app, 'achievements');
      }
      for (let l = lv0 + 1; l <= app.eco.level(); l++) { app.ui?.toast(app.t('toast.level', { n: l }), 'level'); app.audio?.play('level'); app.events('levelUp', { level: l }); }
      app.events('achievement', { id, xp, name: app.t('ach.' + id) });
    }
  }
}
