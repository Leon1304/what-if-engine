// Lieferungen und Lkw (Hallen-Ereignisse): Fehllieferung (40 Gummihühner), Lkw springt nicht an / klemmt im Tor, verirrter Lieferfahrer.
// Zustand in eco.S.hx.wrong / .stuck / .lost (Spielstand, Koop: Host entscheidet). Ereignisse über app.hallEvents (ev_runner.js → Planer events.js).
//   wrongDelivery: scharf bis zur nächsten Lieferung; statt der Bestellung kommen 40 x:rubberchicken. Pinnwand im Laptop:
//     behalten → 60 % der Bestellung zurück, Hühner gehören dir (im Laden als Gag verkäuflich, 15 $) · zurückschicken → Hühner weg
//     (fehlende 8 $ je Stück), die richtige Lieferung kommt 60 s später.
//   truckStuck: scharf bis zum nächsten Losschicken; der Lkw bleibt nach 1,2 s im Tor stehen (Batterie leer oder klemmt).
//     E halten am Lkw (3,5 s) = anschieben; Batterie: Starthilfe über den Laptop (200 $, Mechaniker kommt). Nach 4 min hilft sich der Fahrer selbst.
//   lostDriver: eine Bestellung kommt 40–90 s später, der Fahrer hupt beim Ankommen.
import * as THREE from 'three';
import { hx, h01, stat, note, sub, first, live, snd, makeTrack, rayDist } from './ev_common.js';
import { REGIONS } from './data.js';

const WRONG = { n: 40, keep: .6, fee: 8, redo: 60 };
const STUCK = { e0: 1.2, push: 3.5, jump: 200, jumpT: 22, self: 240 };
const _v = new THREE.Vector3();

export class EvTruck {
  constructor() { this.name = 'evtruck'; }
  init(app) {
    this.app = app;
    const R = app.hallEvents;
    R?.register({ id: 'wrongDelivery', weight: 6, cooldown: 1500,
      when: c => c.level >= 2 && !this.H.wrong && c.S.orders.some(o => o.at - c.now > 12 && !o.lines.some(l => l.key[0] === 'x')),
      start: c => { this.H.wrong = { st: 'armed', t0: c.now }; return true; },
      update: () => this._wrongTick(), end: () => { if (this.H?.wrong?.st !== 'here') this.H && (this.H.wrong = null); } });
    R?.register({ id: 'truckStuck', weight: 6, cooldown: 1200,
      when: c => c.level >= 2 && !this.H.stuck && (app.stations.trucks || []).some(T => T?.obj),
      start: c => { this.H.stuck = { st: 'armed', t0: c.now }; if (c.forced && c.opt?.now) return this._stuckNow(c.opt.i ?? 0, c.opt.kind); return true; },
      update: dt => this._stuckTick(dt), end: () => { if (this.H) this.H.stuck = null; } });
    R?.register({ id: 'lostDriver', weight: 7, cooldown: 900,
      when: c => !this.H.lost && c.S.orders.some(o => o.at - c.now > 8 && o.at - c.now < 150),
      start: c => this._lostStart(c), update: () => this._lostTick(), end: () => { if (this.H) this.H.lost = null; } });
    // Fehllieferung: die nächste Lieferung wird getauscht (stations.queueDelivery, aufgerufen in main.js onEco)
    const S = app.stations, q = S.queueDelivery.bind(S);
    S.queueDelivery = order => {
      const W = hx(app)?.wrong;
      if (W?.st === 'armed' && order?.lines?.length && !order.lines.some(l => l.key[0] === 'x')) {
        Object.assign(W, { st: 'here', orig: order, t1: app.eco.S.time });
        stat(app, 'wrongDeliveries'); note(app, 'ev.log.wrong', { n: WRONG.n });
        setTimeout(() => { app.ui?.toast(app.t('ev.wrong.toast', { n: WRONG.n }), 'bad'); app.audio?.play('squeak', { k: 1 }); }, 1200);
        if (live(app)) { sub(app, app.t('ev.wrong.sub'), { who: app.t('ev.who.driver'), dur: 5 }); first(app, 'ev.wrongDelivery'); }
        app.events('wrongDelivery', { n: WRONG.n });
        return q({ ...order, lines: [{ key: 'x:rubberchicken', qty: WRONG.n }] });
      }
      return q(order);
    };
    app.hooks.push({ use: ia => this._use(ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.on((n, d) => this._on(n, d));
  }
  get H() { return hx(this.app); }
  _now() { return this.app.eco?.S.time ?? 0; }
  _host() { return !this.app.coop?.guest; }
  _on(name, d) {
    const app = this.app, H = this.H; if (!H) return;
    if (name === 'throw' && d?.key === 'x:rubberchicken') { app.audio?.play('squeak', { k: 1.2 }); stat(app, 'chickenThrows'); }
    if (name === 'truckLoaded' && H.stuck?.st === 'armed' && d?.T && this._host()) this._stuckNow(d.T.i, null);
    if (name === 'deliveryReady' && H.lost && d?.id === H.lost.id) this._lostArrive();
    if (name === 'shopSale' && d?.key === 'x:rubberchicken') stat(app, 'chickensSold', d.n || 1);
  }

  // =====================================================================  Fehllieferung
  _wrongTick() {
    const W = this.H?.wrong; if (!W) return true;
    if (W.st === 'armed' && this._now() - W.t0 > 1200) return true;   // keine Lieferung mehr gekommen: verfällt still
    return W.st === 'done';
  }
  chickens() { return [...this.app.items.map.values()].filter(it => it.key === 'x:rubberchicken' && it.state !== 'gone'); }
  wrongKeep() {   // behalten: Teil-Erstattung, Hühner bleiben
    const app = this.app, W = this.H?.wrong; if (W?.st !== 'here') return { ok: false };
    const back = Math.round((W.orig.total || 0) * WRONG.keep); if (back > 0) app.eco.earn(back, 'event:wrongKeep');
    W.st = 'done'; stat(app, 'chickensKept', WRONG.n); app.ui?.toast(app.t('ev.wrong.kept', { n: back }), 'money'); app.audio?.play('squeak', { k: .8 });
    app.events('wrongResolved', { how: 'keep', back }); return { ok: true, back };
  }
  wrongReturn() {   // zurückschicken: Hühner weg (fehlende kosten), richtige Lieferung kommt nach
    const app = this.app, W = this.H?.wrong; if (W?.st !== 'here') return { ok: false };
    let n = 0;
    const Q = app.stations.chuteQueue; for (let i = Q.length - 1; i >= 0 && n < WRONG.n; i--) if (Q[i].key === 'x:rubberchicken') { Q.splice(i, 1); n++; }
    for (const R of app.bulk?.runs || []) if (!R.dropped && R.keys) for (let i = R.keys.length - 1; i >= 0 && n < WRONG.n; i--) if ((R.keys[i].key || R.keys[i]) === 'x:rubberchicken') { R.keys.splice(i, 1); n++; }   // Lieferwagen noch unterwegs
    for (const it of this.chickens()) { if (n >= WRONG.n) break; if (it.state === 'free' || it.state === 'display') { app.items.remove(it); n++; } }
    for (const hand of app.interact.hands || [app.interact.hand].filter(Boolean)) for (let i = hand.length - 1; i >= 0 && n < WRONG.n; i--) if (hand[i].key === 'x:rubberchicken') { app.items.remove(hand[i]); hand.splice(i, 1); n++; }
    app.interact._view?.();
    const fee = (WRONG.n - n) * WRONG.fee; if (fee > 0) app.eco._charge(fee, 'event:wrongFee');
    const S = app.eco.S, o = { ...W.orig, id: S.nextId++, at: S.time + WRONG.redo }; S.orders.push(o);
    W.st = 'done'; app.ui?.toast(app.t(fee ? 'ev.wrong.returnedFee' : 'ev.wrong.returned', { n: fee }), fee ? 'bad' : 'good');
    app.events('wrongResolved', { how: 'return', fee }); return { ok: true, fee, n };
  }

  // =====================================================================  Lkw steckt fest
  _stuckNow(i, kind) {
    const app = this.app, S = app.eco.S, tr = S.trucks?.[i];
    if (!tr) return false;
    if (tr.status !== 'out') { Object.assign(tr, { status: 'out', t0: S.time, dur: tr.dur || 60, load: tr.load || [], delay: tr.delay || 0, dest: tr.dest || Object.keys(REGIONS)[0], stops: tr.stops?.length ? tr.stops : [Object.keys(REGIONS)[0]] }); }   // Test: leerer Lkw fährt los
    const k = kind || (h01(S.seed || 1, i, Math.floor(S.time)) < .55 ? 'battery' : 'gate');
    this.H.stuck = { st: 'on', i, kind: k, t0: S.time, push: 0, jumpAt: 0 };
    stat(app, 'trucksStuck'); note(app, 'ev.log.stuck.' + k, {});
    if (live(app)) { app.ui?.toast(app.t('ev.stuck.' + k), 'bad'); first(app, 'ev.truckStuck'); sub(app, app.t('ev.stuck.sub.' + k), { who: app.t('ev.who.driver'), dur: 5 }); }
    app.events('truckStuck', { i, kind: k }); return true;
  }
  _stuckTick(dt) {
    const app = this.app, X = this.H?.stuck; if (!X) return true;
    if (X.st === 'armed') return this._now() - X.t0 > 1800;
    if (X.st !== 'on') return true;
    const S = app.eco.S, tr = S.trucks?.[X.i], now = S.time;
    if (!tr || tr.status !== 'out') return true;
    // Lkw hält im Tor: Startzeit wandert mit (Fahrt und Zwischenfall verschieben sich)
    const t0 = now - STUCK.e0; if (tr.ev && !tr.ev.done) tr.ev.at += t0 - tr.t0; tr.t0 = t0;
    if (!this._host()) return false;
    if (X.jumpAt && now >= X.jumpAt) return this._free('jump');
    if (now - X.t0 > STUCK.self) return this._free('self');
    // Anschieben: E gehalten, Blick auf den Lkw, nah dran
    const ia = app.interact, T = app.stations.trucks[X.i];
    if (ia?.eHeld && T?.obj && ia.tTruck?.() === T) { X.push += dt; if (X.push >= STUCK.push) return this._free('push'); }
    else X.push = Math.max(0, X.push - dt * .5);
    return false;
  }
  _free(how) {
    const app = this.app, X = this.H.stuck; X.st = 'free';
    app.audio?.play('start'); stat(app, 'trucksFreed'); if (how === 'push') stat(app, 'pushStarts');
    app.ui?.toast(app.t('ev.stuck.free.' + how), how === 'self' ? 'info' : 'good');
    app.evVisit?.remove('mechanic');
    app.events('truckFreed', { how }); return true;
  }
  jumpStart() {   // Laptop: Mechaniker mit Starthilfekabeln
    const app = this.app, X = this.H?.stuck; if (X?.st !== 'on' || X.jumpAt) return { ok: false, err: 'none' };
    if (!app.eco.spend(STUCK.jump, 'event:jumpstart')) return { ok: false, err: 'money' };
    const T = app.stations.trucks[X.i], now = this._now();
    const p = T?.obj ? T.obj.position : new THREE.Vector3(20, 0, 0), gate = app.world.spots.spot_gate?.p || new THREE.Vector3(41, 0, -3.7);
    const nav = app.staff?.nav, stand = nav?.nearFree(_v.set(p.x + 3.2, 0, p.z + 1.8), .3, 2.5) || new THREE.Vector3(p.x + 3, 0, p.z + 2);
    const track = [[gate.x - 2, gate.z + 2, 0], [stand.x, stand.z, STUCK.jumpT], [gate.x - 2, gate.z + 2, 0]].map(q => q.map(v => +(+v).toFixed(2)));
    const walk = Math.hypot(track[1][0] - track[0][0], track[1][1] - track[0][1]) / 1.4;
    X.jumpAt = now + walk + STUCK.jumpT * .8;
    app.evVisit?.add({ id: 'mechanic', kit: 'mechanic', track, t0: now, spd: 1.4, acts: { 1: 'screw' }, look: { 1: [p.x + 2.5, p.z] }, say: app.t('ev.stuck.mech.say') });
    return { ok: true };
  }
  stuckInfo() { const X = this.H?.stuck; return X?.st === 'on' ? { kind: X.kind, push: X.push / STUCK.push, jump: !!X.jumpAt, i: X.i } : null; }

  // =====================================================================  Verirrter Fahrer
  _lostStart(c) {
    const S = c.S, o = S.orders.filter(o => o.at - c.now > 8).sort((a, b) => a.at - b.at)[0]; if (!o) return false;
    const d = Math.round(40 + c.rand(5) * 50); o.at += d;
    this.H.lost = { id: o.id, at: o.at, d, t0: c.now };
    stat(this.app, 'lostDrivers'); note(this.app, 'ev.log.lost', { n: d });
    if (live(this.app)) { this.app.ui?.toast(this.app.t('ev.lost.toast', { n: d }), 'info'); sub(this.app, this.app.t('ev.lost.sub.' + (Math.floor(c.rand(6) * 3))), { who: this.app.t('ev.who.driver'), dur: 5 }); }
    this.app.events('lostDriver', { delay: d }); return true;
  }
  _lostTick() {
    const L = this.H?.lost; if (!L) return true;
    if (L.done) return true;
    if (!this.app.eco.S.orders.some(o => o.id === L.id)) { if (this._now() > L.at + 5) return true; }
    return false;
  }
  _lostArrive() {
    const app = this.app, L = this.H.lost; L.done = true;
    const g = app.world.spots.spot_gate?.p || _v.set(41, 0, -3.7); snd(app, 'honk', g, 1, 120); setTimeout(() => app.audio?.play('honk', { long: 1, vol: .5 }), 700);
    app.ui?.toast(app.t('ev.lost.here'), 'info'); if (live(app)) sub(app, app.t('ev.lost.excuse.' + (Math.floor(h01(L.id) * 3))), { who: app.t('ev.who.driver'), dur: 5 });
  }

  // =====================================================================  Bedienung / Bild
  _chickenAim(ia) { const it = ia.tItem?.(); return it?.key === 'x:rubberchicken' ? it : null; }
  _use(ia) {
    const app = this.app, X = this.H?.stuck;
    const T = ia.tTruck?.();
    if (T && X?.st === 'on' && T.i === X.i) {   // Anschieben (Koop-Gast: ein Druck = 1 s)
      if (app.remoteActor) X.push += 1;
      return true;
    }
    if (this._chickenAim(ia) || (!ia.target && ia.hand?.at?.(-1)?.key === 'x:rubberchicken')) { app.audio?.play('squeak', { k: .9 + Math.random() * .3 }); stat(app, 'squeaks'); app.events('squeak', {}); return true; }
    return false;
  }
  _prompt(ia, P) {
    const app = this.app, t = app.t, X = this.H?.stuck, T = ia.tTruck?.();
    if (T && X?.st === 'on' && T.i === X.i) {
      P.title = t('ev.stuck.title'); P.sub = t('ev.stuck.sub2.' + X.kind, { n: Math.round(X.push / STUCK.push * 100) });
      P.keys.push(['E', t('ev.stuck.push')]); return true;
    }
    if (this._chickenAim(ia)) { P.title = t('evgood.rubberchicken'); P.sub = t('ev.chicken.sub'); P.keys.push(['E', t('ev.chicken.squeeze')]); return true; }
    return false;
  }
  frame(dt) {
    const app = this.app, X = this.H?.stuck; if (!app.eco) return;
    if (X?.st === 'on') {   // Lkw rüttelt (Anlasser) bzw. ruckt (Tor), Geräusche
      const T = app.stations.trucks[X.i], now = this._now(); if (!T?.obj) return;
      const k = X.kind === 'battery' ? (now % 5 < 1.6 ? 1 : 0) : (now % 4 < .5 ? 1 : 0), d0 = 48 * (STUCK.e0 / 8) ** 2;   // Lage wie stations._updateTrucks (leaving)
      T.obj.position.copy(T.home.p).addScaledVector(_v.set(1, 0, 0).applyQuaternion(T.home.q), d0 + X.push / STUCK.push * .25);
      if (k) T.obj.position.y += Math.sin(now * 61) * .012 + Math.sin(now * 37) * .006;
      const slot = Math.floor(now / (X.kind === 'battery' ? 5 : 4));
      if (slot !== this._snd) { this._snd = slot; snd(app, X.kind === 'battery' ? 'crank' : 'thud', T.obj.position, .9, 40); }
    }
  }
}
