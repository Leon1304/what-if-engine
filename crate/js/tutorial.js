// Geführter Einstieg: erster Auftrag vom PC bis zum ersten Ausbau.
// Schritte rücken über app.on(name, data)-Ereignisse vor; zusätzlich prüft done(app) den Zustand (Fortsetzen nach Laden, andere Wege).
// Fortschritt = app.eco.S.tut (Zahl, ≥ Anzahl Schritte = fertig/übersprungen). Texte: 'tut.<id>' (Ziel) und 'tuth.<id>' (Hinweis).
const items = app => [...app.items.map.values()];
const sealedOnBed = app => app.stations.trucks.some(T => T?.obj && app.stations.casesOnBed(T).some(C => C.sealed));
const status = (app, s) => app.eco.contracts().some(c => s.includes(c.status));

export const TUT_STEPS = [
  { id: 'pc', on: ['laptop'] },
  { id: 'accept', on: ['accept'], done: a => a.eco.contracts().length > 0 },
  { id: 'order', on: ['order'], done: a => a.eco.S.orders.length > 0 || a.stations.chuteQueue.length > 0 || items(a).length > 0 },
  { id: 'lever', on: ['lever', 'delivered'], done: a => !a.eco.S.orders.length && !a.stations.chuteQueue.length && items(a).length > 0 },
  { id: 'kit', on: ['kit'], done: a => a.stations.benches.some(b => b.asm || b.mounted) || items(a).some(it => it.key.startsWith('w:')) },
  { id: 'build', on: ['built'], done: a => items(a).some(it => it.key.startsWith('w:')) },
  { id: 'mod', on: ['modded'], done: a => items(a).some(it => it.mods?.length) || status(a, ['sealed', 'loaded']) },
  { id: 'pack', on: ['sealed'], done: a => status(a, ['sealed', 'loaded']) || a.cases.all().some(C => !C.sealed && a.cases.status(C).done) },
  { id: 'seal', on: ['sealed'], done: a => status(a, ['sealed', 'loaded']) || a.cases.all().some(C => C.sealed) },
  { id: 'carry', on: ['carry'], done: a => !!a.interact.carry || sealedOnBed(a) || status(a, ['loaded']) },
  { id: 'load', on: [], done: a => sealedOnBed(a) || status(a, ['loaded']) },
  { id: 'dispatch', on: ['dispatched'], done: a => a.eco.S.trucks.some(x => x.status !== 'dock') || a.eco.S.stats.delivered > 0 },
  { id: 'paid', on: ['paid'], done: a => a.eco.S.stats.delivered > 0 },
  { id: 'upgrade', on: ['upgrade'], done: a => Object.keys(a.eco.S.upgrades).length > 0 },
];
// Reiter, den der Laptop bei diesem Schritt zuerst zeigt
const TAB = { pc: 'contracts', accept: 'contracts', order: 'shop', dispatch: 'fleet', paid: 'fleet', upgrade: 'upgrades' };

export class Tutorial {
  constructor(app, ui) {
    this.app = app; this.ui = ui; this.t = 0;
    app.on((name, d) => this.on(name, d));
  }
  get S() { return this.app.eco?.S; }
  step() { const S = this.S; return S ? (S.tut ?? TUT_STEPS.length) : TUT_STEPS.length; }
  active() { return !!this.S && this.app.started && this.step() < TUT_STEPS.length; }
  id() { return this.active() ? TUT_STEPS[this.step()].id : null; }
  tab() { const id = this.id(); return id ? TAB[id] || null : null; }
  skip() { if (!this.S) return; this.S.tut = TUT_STEPS.length; this.S.tutSkipped = true; }
  on(name) {
    const S = this.S;
    if (name === 'newGame') { if (S) S.tut = 0; return; }
    if (name === 'loaded') { if (S && S.tut == null) S.tut = S.stats?.delivered > 0 ? TUT_STEPS.length : 0; return; }
    if (!this.active()) return;
    if (TUT_STEPS[this.step()].on.includes(name)) this.advance();
  }
  advance() {
    const S = this.S; S.tut = this.step() + 1;
    // gleich weiter, falls die nächsten Schritte schon erledigt sind
    while (S.tut < TUT_STEPS.length && TUT_STEPS[S.tut].done?.(this.app)) S.tut++;
    const t = this.app.t;
    if (S.tut >= TUT_STEPS.length) { this.ui.toast(t('tut.done'), 'level'); this.app.audio?.play('level'); }
    else this.app.audio?.play('done');
  }
  update(dt) {
    this.t += dt; if (this.t < .5 || !this.active()) return; this.t = 0;
    const st = TUT_STEPS[this.step()];
    try { if (st.done?.(this.app)) this.advance(); } catch (e) { /* Welt noch nicht bereit */ }
  }
  // Anzeige im HUD: {i, n, title, hint, sub}
  view() {
    if (!this.active()) return null;
    const a = this.app, t = a.t, S = a.eco.S, i = this.step(), id = TUT_STEPS[i].id;
    let sub = '';
    if (id === 'lever') {
      const o = S.orders[0];
      sub = o ? t('tut.x.wait', { n: Math.max(0, Math.ceil(o.at - S.time)) }) : a.stations.chuteQueue.length ? t('tut.x.ready') : '';
    } else if (id === 'pack') {
      const C = a.cases.all().find(C => !C.sealed);
      if (C) { const s = a.cases.status(C), n = s.rem.reduce((x, r) => x + r.qty, 0); sub = n ? t('tut.x.left', { n }) : s.extra.length ? t('tut.x.extra') : ''; }
    } else if (id === 'paid') {
      const x = S.trucks.find(x => x.status === 'out');
      if (x) sub = t('tut.x.eta', { n: Math.max(0, Math.ceil(x.t0 + x.dur - S.time)) });
    }
    return { i, n: TUT_STEPS.length, id, title: t('tut.' + id), hint: t('tuth.' + id), sub };
  }
}
