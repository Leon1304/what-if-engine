// Sicherheitsprüfung (Hallen-Ereignis „inspector“): ein Prüfer mit Schutzhelm und Klemmbrett geht eine Runde durch die Halle,
// kommentiert trocken (Untertitel) und prüft an jeder Station. Zustand in eco.S.hx.insp = { t0, track, said, defects: [], done } und .last (Bericht).
//   Prüfpunkte: Ware auf dem Boden (≥ 3 lose Teile außerhalb der Fächer und des Abladeplatzes), zugestellte Tore (Ware/Kisten/Fahrzeuge
//   direkt vor einem Rolltor), Flecken (≥ 3 verschmutzte Teile, Pfütze vom Dachleck, Taubendreck am Boden), kaputtes Licht (flackernde Röhre,
//   Stromausfall), Stapler falsch geparkt (> 2,5 m vom Stellplatz), vereister Hof (Schnee nicht geschippt).
//   Ergebnis: keine Mängel → Bonus 400 $ + 40 XP; sonst je Mangel 150 $ (höchstens 4), jeder Mangel als eigene Zeile im Logbuch (why.ev.insp_<k>).
import * as THREE from 'three';
import { hx, h01, stat, note, sub, first, live, makeTrack, trackAt, trackDur } from './ev_common.js';

export const INSP = { bonus: 400, xp: 40, fine: 150, maxFines: 4, wait: 3.2, spd: 1.15 };
const CHECKS = ['floor', 'blocked', 'stains', 'light', 'forklift', 'ice'];
const _v = new THREE.Vector3();

export class EvInspect {
  constructor() { this.name = 'evinsp'; }
  init(app) {
    this.app = app;
    app.hallEvents?.register({ id: 'inspector', weight: 5, cooldown: 2400, when: c => c.level >= 2 && !this.H.insp,
      start: c => this._start(c), update: () => this._tick(), end: () => { if (this.H) this.H.insp = null; this.app.evVisit?.remove('inspector'); } });
    app.evInspect = this;
  }
  get H() { return hx(this.app); }
  _now() { return this.app.eco?.S.time ?? 0; }
  // Runde: Eingang → Regale → Tore → Abladeplatz → Pausenraum/Sicherungskasten → Ausgang; je Halt ein Prüfpunkt
  _route() {
    const W = this.app.world.spots, sp = W.spot_spawn?.p || new THREE.Vector3(-13, 0, -9.3), racks = this.app.stations.racks || [];
    const pt = (p, dx = 0, dz = 0) => [+(p.x + dx).toFixed(2), +(p.z + dz).toFixed(2)];
    const nav = this.app.staff?.nav, free = (x, z) => { const q = nav?.nearFree(_v.set(x, 0, z), .3, 2); return q ? [+q.x.toFixed(2), +q.z.toFixed(2)] : [x, z]; };
    const r0 = racks[0]?.obj.position || new THREE.Vector3(-8.7, 0, -9.3), r1 = racks[Math.min(1, racks.length - 1)]?.obj.position || r0;
    const sh = W.spot_shutter_2?.p || new THREE.Vector3(15.7, 0, 0), fb = W.spot_fusebox?.p || new THREE.Vector3(-14.55, 0, -10.88);
    return [
      [...free(...pt(sp, 1, 1.2)), 0, null],
      [...free((r0.x + r1.x) / 2, r0.z + 1.6), INSP.wait, 'floor'],
      [...free(sh.x - 2.2, sh.z), INSP.wait, 'blocked'],
      [...free(sh.x - 3.5, sh.z + 4.5), INSP.wait, 'ice'],
      [...free(0, 1.5), INSP.wait, 'stains'],
      [...free(-6.6, -2.4), INSP.wait, 'forklift'],
      [...free(fb.x + .6, fb.z + 1.4), INSP.wait, 'light'],
      [...free(...pt(sp, 1, 1.2)), 0, null],
    ];
  }
  _start(c) {
    const app = this.app, R = this._route();
    const track = makeTrack(app, R.map(r => [r[0], r[1], r[2]]));
    // Prüfpunkt je Halt (Index im fertigen Weg: Halte mit Wartezeit, in Reihenfolge)
    const stops = []; let k = 1; track.forEach((p, i) => { if (p[2] > 0) { stops.push([i, R[k]?.[3] || null]); k++; } });
    const acts = {}, look = {}; for (const [i, chk] of stops) { acts[i] = chk === 'floor' ? 'bend' : 'reach'; }
    this.H.insp = { t0: c.now, track, stops, said: -1, defects: [], done: false, dur: trackDur(track, INSP.spd) };
    app.evVisit?.add({ id: 'inspector', kit: 'inspector', track, t0: c.now, spd: INSP.spd, acts, look });
    stat(app, 'inspections');
    if (live(app)) { app.ui?.toast(app.t('ev.insp.arrive'), 'info'); first(app, 'ev.inspector'); sub(app, app.t('ev.insp.hello'), { who: app.t('ev.who.insp'), dur: 4.5 }); }
    app.events('inspectorArrive', {}); return true;
  }
  _tick() {
    const app = this.app, I = this.H?.insp; if (!I) return true;
    const now = this._now(), r = trackAt(I.track, now - I.t0, INSP.spd);
    // an jedem Halt einmal: prüfen + trockener Kommentar
    const si = I.stops.findIndex(([i]) => i === r.i && !r.moving && !r.done);
    if (si >= 0 && si > I.said) {
      I.said = si; const chk = I.stops[si][1];
      if (chk && !app.coop?.guest) { const bad = this.check(chk); if (bad) I.defects.push(chk); if (live(app)) sub(app, app.t(`ev.insp.${chk}.${bad ? 'bad' : 'ok'}`), { who: app.t('ev.who.insp'), dur: 4 }); }
    }
    if (r.done && !I.done && !app.coop?.guest) { I.done = true; this._verdict(); return true; }
    return false;
  }
  // ein Prüfpunkt: true = Mangel
  check(k) {
    const app = this.app, H = this.H;
    if (k === 'floor') {
      const drop = app.stations.chute ? app.world.markWorld(app.stations.chute, 'm_drop').p : null;
      let n = 0; for (const it of app.items.map.values()) {
        if (it.state !== 'free' || it.pose.p.y > .3) continue;
        if (drop && Math.hypot(it.pose.p.x - drop.x, it.pose.p.z - drop.z) < 3.6) continue;
        if (app.zones?.slotAt?.(it.pose.p)) continue;
        if (it.key === 't:bucket') continue;
        n++;
      }
      return n >= 3;
    }
    if (k === 'blocked') {
      const W = app.world.spots, pts = [1, 2, 3].map(i => W['spot_shutter_' + i]?.p).filter(Boolean);
      const near = p => pts.some(s => p.x > s.x - 2 && p.x < s.x && Math.abs(p.z - s.z) < 1.9);
      for (const it of app.items.map.values()) if (it.state === 'free' && near(it.pose.p)) return true;
      for (const C of app.cases.all()) if (!C.sealed && C.obj && near(C.obj.position)) return true;
      for (const V of Object.values(app.vehicles?.V || {})) if (near(V.pos)) return true;
      return false;
    }
    if (k === 'stains') return Object.keys(H.dirty).length >= 3 || (H.leak?.pud || 0) > .3 || (H.pig?.floor?.length || 0) >= 3;
    if (k === 'light') return !!H.power?.out || !this.app.evHall?.tubeOk?.();
    if (k === 'forklift') {
      const V = app.vehicles?.V?.forklift; if (!V) return false;
      const s = app.world.spots.spot_forklift?.p || new THREE.Vector3(-4.6, 0, 5.8);
      return Math.hypot(V.pos.x - s.x, V.pos.z - s.z) > 2.5 || app.vehicles.drive === V;
    }
    if (k === 'ice') { const E = app.evWeather; return !!E && E.snowK() > .5 && (H.wx?.sn?.clr?.length || 0) < 6; }
    return false;
  }
  checkAll() { return CHECKS.filter(k => this.check(k)); }
  _verdict() {
    const app = this.app, I = this.H.insp, D = I.defects, eco = app.eco;
    let money = 0;
    if (!D.length) {
      eco.earn(INSP.bonus, 'event:inspector'); money = INSP.bonus;
      const lv0 = eco.level(); eco.S.xp += INSP.xp; for (let l = lv0 + 1; l <= eco.level(); l++) { app.ui?.toast(app.t('toast.level', { n: l }), 'level'); app.audio?.play('level'); app.events('levelUp', { level: l }); }
      app.ui?.toast(app.t('ev.insp.pass', { n: INSP.bonus }), 'money'); stat(app, 'inspPassed');
      if (live(app)) sub(app, app.t('ev.insp.byePass'), { who: app.t('ev.who.insp'), dur: 4.5 });
    } else {
      for (const k of D.slice(0, INSP.maxFines)) { eco._charge(INSP.fine, 'event:insp_' + k); money -= INSP.fine; }
      app.ui?.toast(app.t('ev.insp.fail', { n: -money, k: D.length }), 'bad'); stat(app, 'inspFailed');
      if (live(app)) sub(app, app.t('ev.insp.byeFail'), { who: app.t('ev.who.insp'), dur: 4.5 });
    }
    this.H.inspLast = { t: Math.round(this._now()), defects: D.slice(), money };
    note(app, D.length ? 'ev.log.inspFail' : 'ev.log.inspPass', { n: Math.abs(money), list: D.slice() });
    app.events('inspection', { ok: !D.length, defects: D.slice(), money });
  }
}
