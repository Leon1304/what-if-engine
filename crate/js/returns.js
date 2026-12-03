// Leergut-Rückgabe (Leon 02.12.2026): Gitterbox p_returns (bench.glb) neben dem Schaltpult des Lieferschachts.
// RMB auf die Box mit Leergut ('e:tray' / 'e:tray_long') in der aktiven Hand → alle Stücke dieser Hand abgeben, Pfand (kindOf().deposit) aufs Konto
// (eco.earn, Buchungsgrund 'deposit'), Tabletts liegen sichtbar als Stapel in der Box (höchstens CAP, dann voll). Leergut, das frei in der Box
// liegt (hineingeworfen), zählt auch. Mit der nächsten Lieferung (Ereignis deliveryReady) wird die Box abgeholt = geleert.
// Zustand in eco.S.returns = { box: ['tray', 'tray_long', …], paid, n, picked } → mit dem Spielstand gespeichert und im Koop an die Gäste gespiegelt.
// Koop: Gast-RMB läuft über coopsync beim Host (hooks.secondary mit den Händen des Gasts); nur der Host bucht, leert und sammelt lose Tabletts ein.
// Modul (app.use): init · refresh (aufstellen) · update (Host: lose Tabletts) · frame (Stapel zeichnen) · Schnittstelle app.returns.state() · deposit(ia)
// Platz: Marke spot_returns der Halle; fehlt sie, westlich neben dem Schaltpult vor dem Südgitter der Abladefläche (relativ zu spot_chute_panel).
import * as THREE from 'three';
import * as A from './assets.js';
import { kindOf, EMPTIES } from './data.js';

export const RETURNS_CAP = 8;                       // Tabletts in der Box (Anzeige und Annahme), danach voll bis zur Abholung
const PANEL_OFF = new THREE.Vector3(-1.05, 0, -.09);  // Ersatz-Platz relativ zum Pult (Welt): Luft zur Pultplatte, Rückseite 0,08 m vor dem Gitter
const DROP = .32;                                    // s: neues Tablett fällt in die Box
const isEmpty = it => !!it && it.key.startsWith('e:') && !!EMPTIES[it.key.slice(2)];
const depositOf = id => kindOf('e:' + id).deposit || 0;
const _m = new THREE.Matrix4(), _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(1, 1, 1), _inv = new THREE.Matrix4();
const UP = new THREE.Vector3(0, 1, 0);

export class Returns {
  constructor() { this.name = 'returns'; this.st = null; this.vis = null; this.pools = {}; this.sig = null; this.anim = []; this.clock = 0; this.scanT = 0; this.denyT = -9; this._drawn = null; }
  init(app) {
    this.app = app; app.returns = this;
    app.hooks.push({ owner: 'returns', secondary: ia => this._secondary(ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.on?.(name => { if (name === 'deliveryReady' && !app.coop?.guest) this.pickup(); });
  }
  // Zustand im Wirtschaftsstand (wird gespeichert und an Koop-Gäste geschickt)
  get S() {
    const E = this.app.eco?.S; if (!E) return null;
    if (!E.returns || !Array.isArray(E.returns.box)) E.returns = { box: [], paid: 0, n: 0, picked: 0 };
    return E.returns;
  }
  // ---------- Aufstellen ----------
  refresh() {
    const W = this.app.world;
    if (this.st && W.stations.includes(this.st)) return;
    if (!A.has('p_returns')) return;   // Modell fehlt (alte bench.glb) → keine Station
    if (!W.spots.spot_returns) {
      const pn = W.spots.spot_chute_panel; if (!pn) return;
      W.spots.spot_returns = { p: pn.p.clone().add(PANEL_OFF).setY(0), q: new THREE.Quaternion(), ud: {} };
    }
    this.st = W.place('returns', 'p_returns', 'spot_returns'); if (!this.st) return;
    this.vis = new THREE.Group(); this.vis.name = 'returns_stack'; this.vis.userData.noBatch = true; this.st.obj.add(this.vis);
    this.pools = {}; this.sig = null; this._drawn = null; this.anim = [];
  }
  // Pose (Stationskoordinaten) der Stapelfläche und Maße des Innenraums
  _pile() {
    const m = this.st?.marks?.m_pile, ud = m?.ud || {};
    return { p: m ? m.p : new THREE.Vector3(0, .165, .02), w: +(ud.w || .9), d: +(ud.d || .65), h: +(ud.h || .685) };
  }
  // angezielt (nicht, solange Sammelkiste getragen oder Fahrzeug geschoben/gefahren wird: deren Hinweise/Tasten gehen vor)
  aimed(ia) { const a = this.app; return !!this.st && ia.target?.owner === this.st && !a.tote?.carry && !a.vehicles?.drive && !a.vehicles?.push; }
  room() { const S = this.S; return S ? Math.max(0, RETURNS_CAP - S.box.length) : 0; }
  // ---------- Abgeben ----------
  // alle Leergut-Stücke in den Händen (höchstens bis die Box voll ist) → {ok, n, pay} | {ok:false, err:'none'|'full'|'other'}
  deposit(ia = this.app.interact) {
    const S = this.S; if (!S || !this.st) return { ok: false, err: 'none' };
    const em = ia.hand.filter(isEmpty);
    if (!em.length) return { ok: false, err: ia.hand.length ? 'other' : 'none' };
    const room = this.room(); if (!room) return { ok: false, err: 'full' };
    const take = em.slice(-room);
    let pay = 0;
    for (const it of take) { ia._fromHand(it); this.app.items.remove(it); const id = it.key.slice(2); S.box.push(id); pay += depositOf(id); }
    this._book(pay, take.length);
    this.app.audio?.play('rattle', { vol: .7 }); this.app.audio?.play('cash');
    this.app.ui?.toast(this.app.t('returns.toast', { n: pay, c: take.length }), 'money');
    this.app.events?.('put', { key: take[0].key }); this.app.events?.('returnEmpties', { n: take.length, pay, rest: em.length - take.length });
    if (em.length > take.length) this.app.ui?.toast(this.app.t('returns.toast.full', { cap: RETURNS_CAP }), 'bad');
    return { ok: true, n: take.length, pay };
  }
  _book(pay, n) { const S = this.S; this.app.eco.earn(pay, 'deposit'); S.paid = (S.paid || 0) + pay; S.n = (S.n || 0) + n; }
  // Lieferung kommt: der Fahrer nimmt das Leergut mit
  pickup() {
    const S = this.S; if (!S || !S.box.length) return 0;
    const n = S.box.length; S.box = []; S.picked = (S.picked || 0) + n;
    if (this.st) { this.app.ui?.toast(this.app.t('returns.toast.pickup', { n }), 'info'); this.app.audio?.play('rattle', { vol: .5 }); }
    this.app.events?.('returnsPickup', { n });
    return n;
  }
  // ---------- Interaktion ----------
  _secondary(ia) {
    if (!this.aimed(ia) || ia.carry || !ia.hand.length) return false;
    const r = this.deposit(ia); if (r.ok) return true;
    const now = this.app.time || 0; if (now - this.denyT < .8) return true;   // RMB gehalten: nicht jede Wiederholung melden
    this.denyT = now;
    this.app.ui?.toast(this.app.t(r.err === 'full' ? 'returns.toast.full' : 'returns.toast.only', { cap: RETURNS_CAP }), 'bad');
    this.app.audio?.play('deny');
    return true;
  }
  _prompt(ia, P) {
    if (!this.aimed(ia) || ia.carry) return false;
    const t = this.app.t, S = this.S, n = S?.box.length || 0, em = ia.hand.filter(isEmpty), room = this.room();
    P.title = t('st.returns');
    P.sub = n >= RETURNS_CAP ? t('returns.full', { cap: RETURNS_CAP }) + ' · ' + t('returns.pickupNote') : n ? t('returns.count', { n, cap: RETURNS_CAP }) + ' · ' + t('returns.pickupNote')
      : t('returns.hint', { a: EMPTIES.tray.deposit, b: EMPTIES.tray_long.deposit });
    if (em.length) {
      const pay = em.slice(-room).reduce((s, it) => s + depositOf(it.key.slice(2)), 0);
      P.keys.push(['RMB', room ? t('returns.key', { n: pay }) : t('returns.keyFull')]);
    } else if (ia.hand.length) P.keys.push(['RMB', t('returns.onlyEmpty')]);
    return true;
  }
  // ---------- Host: lose ins Gitter geworfene Tabletts einsammeln ----------
  update(dt) {
    if (!this.st || this.app.coop?.guest || (this.scanT += dt) < .5) return; this.scanT = 0;
    const S = this.S; if (!S || !this.room()) return;
    const pl = this._pile(), o = this.st.obj; o.updateMatrixWorld(true); _inv.copy(o.matrixWorld).invert();
    const auto = this.app.automation?.busyIt, res = this.app.staff?.res;
    let pay = 0, n = 0;
    for (const it of [...this.app.items.map.values()]) {
      if (it.state !== 'free' || !isEmpty(it) || !it.body || auto?.has(it.id) || res?.has('i' + it.id)) continue;
      const v = it.body.linvel(); if (Math.hypot(v.x, v.y, v.z) > .25) continue;   // erst, wenn es liegt
      _p.copy(it.pose.p).applyMatrix4(_inv);
      if (Math.abs(_p.x - pl.p.x) > pl.w / 2 + .03 || Math.abs(_p.z - pl.p.z) > pl.d / 2 + .03 || _p.y < pl.p.y - .05 || _p.y > pl.p.y + pl.h + .1) continue;
      if (!this.room()) break;
      const id = it.key.slice(2); this.app.items.remove(it); S.box.push(id); pay += depositOf(id); n++;
    }
    if (!n) return;
    this._book(pay, n); this.app.audio?.play('cash');
    this.app.ui?.toast(this.app.t('returns.toast', { n: pay, c: n }), 'money'); this.app.events?.('returnEmpties', { n, pay, loose: true });
  }
  // ---------- Stapel zeichnen (läuft immer, auch beim Koop-Gast: liest nur eco.S.returns) ----------
  frame(dt) {
    if (!this.vis) return;
    this.clock += dt;
    const box = (this.S?.box || []).slice(0, RETURNS_CAP), sig = box.join(',');
    if (sig !== this.sig) {
      const old = this.sig ? this.sig.split(',').filter(Boolean) : null;
      // neu dazugekommene Tabletts fallen kurz hinein (gleicher Anfang = nur angehängt)
      if (old && box.length > old.length && old.every((x, i) => box[i] === x)) for (let i = old.length; i < box.length; i++) this.anim[i] = this.clock + (i - old.length) * .06;
      else this.anim = [];
      this.sig = sig;
    }
    const busy = this.anim.some(a => a != null && this.clock - a < DROP);
    if (!busy && this._drawn === sig) return;
    this._draw(box); this._drawn = busy ? null : sig;
  }
  _pool(id) {
    if (this.pools[id]) return this.pools[id];
    const K = A.kind('e:' + id), ims = K.parts.map(p => {
      const im = new THREE.InstancedMesh(p.geometry, p.material, RETURNS_CAP); im.count = 0; im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false;
      this.vis.add(im); return im;
    });
    return (this.pools[id] = { K, ims, n: 0 });
  }
  _draw(box) {
    for (const P of Object.values(this.pools)) P.n = 0;
    const pl = this._pile(); let y = pl.p.y;
    box.forEach((id, i) => {
      const P = this._pool(id), K = P.K, h = K.size.y;
      const yaw = (((i * 37) % 7) - 3) * .014, dx = (((i * 53) % 5) - 2) * .007, dz = (((i * 29) % 5) - 2) * .006;
      const a = this.anim[i], f = a == null ? 1 : Math.min(1, Math.max(0, (this.clock - a) / DROP));
      _q.setFromAxisAngle(UP, yaw + (1 - f) * .25);
      _p.set(pl.p.x + dx, y - K.bbox.min.y + (1 - f * f) * .55, pl.p.z + dz).sub(_s.set(K.center.x, 0, K.center.z).applyQuaternion(_q));
      _s.set(1, 1, 1); _m.compose(_p, _q, _s);
      for (const im of P.ims) im.setMatrixAt(P.n, _m);
      P.n++; y += h;
    });
    for (const P of Object.values(this.pools)) for (const im of P.ims) { im.count = P.n; im.instanceMatrix.needsUpdate = true; }
  }
  // ---------- Schnittstelle (Tests, Laptop) ----------
  state() {
    const S = this.S || { box: [] };
    return { placed: !!this.st, model: A.has('p_returns'), box: S.box.slice(), n: S.box.length, cap: RETURNS_CAP, paid: S.paid || 0, total: S.n || 0, picked: S.picked || 0,
      shown: Object.values(this.pools).reduce((s, P) => s + (P.ims[0]?.count || 0), 0),
      pos: this.st ? this.st.obj.position.toArray().map(v => +v.toFixed(3)) : null };
  }
}
