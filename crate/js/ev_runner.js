// Ablauf der Hallen-Ereignisse (EVENTS-HALL.md). Gewürfelt wird nur im gemeinsamen Planer (events.js, app.randomEvents, EVENTS.md).
// Diese Schicht meldet jedes Hallen-Ereignis dort an (Brücke) und lässt die Folgen danach selbstständig weiterlaufen:
//   · Akutphase = das Ereignis belegt den Planer (nur eins zur Zeit), bis die Folge vorbei ist oder ACUTE[id] s verstrichen sind.
//   · Folge = Tauben auf den Regalen, Strom aus, Leck, Hühner auf dem Hof … läuft hier weiter (update je Schritt), auch wenn der Planer
//     schon das nächste Ereignis würfelt. So blockiert z. B. ein ignoriertes Dachleck nicht stundenlang alle Laden-Ereignisse.
//   · Wetter (Gewitter, Schnee) kommt nach Vorhersage (ev_weather.js startet es hier direkt); ein Blitz kann den Strom auslösen (auch direkt).
// Schnittstelle der Module (wie früher am Planer): app.hallEvents.register({ id, weight, cooldown, when(ctx), start(ctx), update(dt) → true = vorbei, end() })
//   ctx = { app, eco, S, now, hour, level, weather, heat, rand(salt), night, tutorial, raid, opt }
//   force(id, opt) startet sofort (ohne Bedingungen) · stop(id) · isOn(id) · active()
//   Über den Planer: app.events_.force('<id>', opt) (beendet dessen laufendes Ereignis und startet die Brücke).
// Zustand: eco.S.hx.run = { on: {id: {t0}}, n } (Spielstand, Koop: Host entscheidet, Gäste sehen die Folgen über eco.S.hx).
// Testautomatik (navigator.webdriver): Brücken melden „nicht möglich“, damit andere Tests ungestört bleiben; .auto = true schaltet das ab.
import { h01, hx } from './ev_common.js';
import { TUT_STEPS } from './tutorial.js';

// Akutphase je Ereignis (s Spielzeit, höchstens): solange gilt der Planer als belegt
const ACUTE = { pigeons: 150, cat: 160, power: 120, leak: 90, wrongDelivery: 60, truckStuck: 90, lostDriver: 120, storm: 60, snow: 60,
  nap: 75, cake: 30, oops: 8, inspector: 150, loudRadio: 60 };

export class HallRunner {
  constructor() { this.name = 'evrun'; this.defs = new Map(); this.run = new Map(); this.auto = !(typeof navigator !== 'undefined' && navigator.webdriver); }
  init(app) { this.app = app; app.hallEvents = this; }
  _P() { const H = hx(this.app); if (!H) return null; return H.run || (H.run = { on: {}, n: 0 }); }
  register(def) {
    if (!def?.id) return; this.defs.set(def.id, def);
    const P = this._P(); if (P?.on[def.id]) this.run.set(def.id, def);
    // Brücke zum gemeinsamen Planer: Gewicht als Zahl (Wetter kommt nach Vorhersage → 0, nur force)
    const id = def.id, w = typeof def.weight === 'function' ? 0 : def.weight ?? 1;
    this.app.randomEvents?.register({ id, weight: w, cooldown: def.cooldown ?? 300, dur: ACUTE[id] ?? 60,
      when: () => this.auto && this.app.settings?.events !== false && !this.run.has(id) && this._when(def),
      start: (c, o) => (this.isOn(id) ? true : this.force(id, o || {})),
      update: () => { const on = this._P()?.on[id]; return !on || this.app.eco.S.time - on.t0 > (ACUTE[id] ?? 60) ? 'done' : null; },
      end: () => {}, resume: () => true });
  }
  _when(def) { try { return !def.when || !!def.when(this.ctx()); } catch (e) { return false; } }
  ctx() {
    const app = this.app, eco = app.eco, S = eco.S, P = this._P(), now = S.time;
    const tutorial = (S.tut ?? TUT_STEPS.length) < TUT_STEPS.length;
    return { app, eco, S, now, hour: eco.hour(), level: eco.level(), weather: app.weather, heat: eco.heat?.() || 0, night: (app.light?.lampK ?? 0) > .5,
      rand: (salt = 0) => h01(S.seed || 1, Math.floor(now / 20), P?.n || 0, salt), tutorial, raid: !!(S.raid && !S.raid.done) };
  }
  // gemeinsamer Planer blockiert (Tutorial, Razzia, Koop-Gast)? Für Ereignisse, die hier direkt starten (Wetter, Blitz)
  blocked() { const R = this.app.randomEvents; return R?.blocked ? R.blocked() : !this.app.eco || this.app.coop?.guest; }
  active() { return [...this.run.keys()]; }
  isOn(id) { return this.run.has(id); }
  force(id, opt = {}) {
    const def = this.defs.get(id); if (!def || this.run.has(id) || this.app.coop?.guest) return false;
    const c = this.ctx(); c.forced = true; c.opt = opt;
    let r; try { r = def.start(c); } catch (e) { console.error('[evrun] start ' + id, e); return false; }
    if (r === false) return false;
    const P = this._P(); P.on[id] = { t0: c.now }; P.n++; this.run.set(id, def);
    this.app.events?.('randomEvent', { id, phase: 'start', hall: true });
    return true;
  }
  stop(id) {
    const def = this.run.get(id), P = this._P(); if (!def) return false;
    try { def.end?.(); } catch (e) { console.error('[evrun] end ' + id, e); }
    this.run.delete(id); if (P) delete P.on[id];
    this.app.events?.('randomEvent', { id, phase: 'end', hall: true });
    return true;
  }
  update(dt) {
    if (!this.app.eco) return;
    for (const [id, def] of [...this.run]) {
      let done = false; try { done = def.update?.(dt) === true; } catch (e) { console.error('[evrun] ' + id, e); done = true; }
      if (done) this.stop(id);
    }
  }
  _resume() { this.run.clear(); const P = this._P(); for (const id of Object.keys(P?.on || {})) { const d = this.defs.get(id); if (d) this.run.set(id, d); else delete P.on[id]; } }
  load() { this._resume(); }
  clear() { this.run.clear(); }
  refresh() { this._resume(); }
}
