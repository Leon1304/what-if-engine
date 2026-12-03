// Recycling-Station (Leon 02.12.2026: „Es soll auch eine Recycling-Station geben, wo man übrige Waffenteile etc. reinwerfen kann.“)
// Schredder p_recycle (recycle.glb, Bauskript blender/b_recycle.py) nahe der Werkstatt, von Anfang an da (kein Ausbau, kostenlos).
// RMB auf die Station mit Ware in der aktiven Hand → ein Stück verschrotten (RMB halten: die ganze Hand nacheinander, ein Stück je FEED s).
// Auch Ware, die (per G geworfen) im Einwurftrichter liegen bleibt, wird verwertet (Host sammelt sie ein).
// Schrottwert = SCRAP_RATE (25 %) des Einkaufspreises (kindOf().buy, Waffe inkl. Aufsätze); lose Einzelteile anteilig vom Bausatzpreis
// (kit / partsOf(wid).length). Buchung eco.earn(n, 'recycle').
// Sicherheitsabfrage: fertige Waffen, ganze Bausätze und Ware, die ein offener Auftrag braucht, erst mit einem zweiten Klick innerhalb von
// CONFIRM_T s (Hinweis im HUD + Meldung); danach geht dieselbe Ware beim Weiterhalten ohne neue Abfrage. Geworfen wird so etwas wieder
// ausgeworfen. Leergut → Hinweis auf die Leergut-Rückgabe (returns.js), Laborware wird nicht angenommen, Kisten/Koffer auch nicht.
// Zustand in eco.S.recycle = { n, paid, bin, last } → mit dem Spielstand gespeichert und an Koop-Gäste gespiegelt (alte Stände: fehlt → leer).
//   n/paid = Stück/Erlös gesamt · bin = Stücke in der Gitterbox (Anzeige Schrotthaufen, mit der nächsten Lieferung abgeholt) · last = zuletzt (Schlüssel)
// Koop: Gast-RMB läuft über coopsync beim Host (hooks.secondary mit den Händen des Gasts), nur der Host bucht und sammelt Geworfenes ein;
// Animation/Geräusch laufen bei allen aus eco.S.recycle (n steigt → Schneidzyklus).
// Personal verschrottet nicht selbstständig. Modul (app.use): init · refresh (aufstellen) · update (Host: Trichter) · frame (Animation) ·
// Schnittstelle app.recycle.state() · value(key, mods) · scrapHand(ia)
// Platz: Marke spot_recycle der Halle; fehlt sie, vor der Werkbank 1 seitlich versetzt (relativ zu spot_bench_1, im heutigen Grundriss
// vor der Kabeltrommel zwischen Werkbank 1 und Ausstellungswand 2, Rückseite zur Wand).
import * as THREE from 'three';
import * as A from './assets.js';
import { kindOf, WEAPONS, MODS, partsOf } from './data.js';
import { itemName } from './interact.js';

export const SCRAP_RATE = .25;       // Anteil des Einkaufspreises
export const CONFIRM_T = 2;          // s: zweiter Klick bei wertvoller Ware
export const BIN_CAP = 12;           // Gitterbox: ab so vielen Stücken voll angezeigt
const FEED = .32;                    // s je Stück beim Halten
const CYCLE = 1.15;                  // s Schneidzyklus (Animation)
const GAP = .24;                     // s: Pause zwischen zwei secondary-Aufrufen = neuer Klick (Halten wiederholt alle ~0,14 s)
const BENCH_OFF = new THREE.Vector3(2.67, 0, 1.45);   // Ersatz-Platz relativ zu spot_bench_1 (lokal), gleiche Drehung wie die Werkbank
const UP = new THREE.Vector3(0, 1, 0), AX = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1), z: new THREE.Vector3(0, 1, 0) };   // Blender-Achse → three
const _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _inv = new THREE.Matrix4(), _v = new THREE.Vector3();

// ---------- Regeln (rein, auch für Tests) ----------
export function scrapValue(key, mods = []) {
  let k; try { k = kindOf(key); } catch (e) { return 0; }
  const base = k.t === 'p' ? (WEAPONS[k.wid]?.kit || 0) / Math.max(1, partsOf(k.wid).length) : (k.buy || 0);
  const add = (mods || []).reduce((s, m) => s + (MODS[m]?.buy || 0), 0);
  return Math.max(1, Math.round((base + add) * SCRAP_RATE));
}
// 'ok' | 'empty' (Leergut) | 'lab' (Laborware) | 'no'
export function scrapKind(key) {
  const t = String(key || '').split(':')[0];
  if (t === 'p' || t === 'm' || t === 'a' || t === 'w' || t === 'k') return 'ok';
  if (t === 'e') return 'empty';
  if (t === 'i' || t === 'b' || t === 'd') return 'lab';
  return 'no';
}

export class Recycle {
  constructor() { this.name = 'recycle'; this.st = null; this.arm = new Map(); this.okUntil = new Map(); this.lastCall = new Map(); this.lastFeed = new Map(); this.clock = 0; this.scanT = 0; this.denyT = -9; this.seen = null; this.cyc = -9; this.ang = [0, 0]; this.spin = 0; this.falling = []; this.light = null; this.bmat = null; this._ejT = -9; }
  init(app) {
    this.app = app; app.recycle = this;
    app.hooks.push({ owner: 'recycle', secondary: ia => this._secondary(ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.on?.(name => { if (name === 'deliveryReady' && !app.coop?.guest) { const S = this.S; if (S?.bin) S.bin = 0; } });   // Gitterbox wird mit der Lieferung geleert
  }
  get S() {
    const E = this.app.eco?.S; if (!E) return null;
    if (!E.recycle || typeof E.recycle !== 'object') E.recycle = { n: 0, paid: 0, bin: 0, last: null };
    return E.recycle;
  }
  value(key, mods = []) { return scrapValue(key, mods); }
  // ---------- Aufstellen ----------
  refresh() {
    const W = this.app.world;
    if (this.st && W.stations.includes(this.st)) return;
    if (!A.has('p_recycle')) return;   // Modell fehlt → keine Station
    if (!W.spots.spot_recycle) {
      const b = W.spots.spot_bench_1; if (!b) return;
      W.spots.spot_recycle = { p: BENCH_OFF.clone().applyQuaternion(b.q).add(b.p).setY(0), q: b.q.clone(), ud: {} };
    }
    this.st = W.place('recycle', 'p_recycle', 'spot_recycle'); if (!this.st) return;
    const P = this.st.parts, src = A.partNodes('p_recycle');
    for (const k of Object.keys(P)) { P[k].userData.noBatch = true; P[k].userData.ud = src[k]?.userData || {}; }   // bewegt sich (nicht bündeln); Props aus dem Modell (dir, open)
    // Glühlampe der Warnleuchte: eigenes Material (Leuchten an/aus), Punktlicht an der Lichtmarke (Stärke 0 = aus, lightpool)
    this.bmat = null;
    P.beacon?.traverse(o => { if (o.isMesh && o.material?.name === 'rcy_bulb') { this.bmat = this.bmat || o.material.clone(); o.material = this.bmat; } });
    if (this.bmat) { this.bmat.userData.base = this.bmat.emissive.clone(); this.bmat.emissiveIntensity = .15; }
    const lm = this.st.marks.light_warn;
    this.light = new THREE.PointLight(lm?.ud?.color || '#ff8a1e', 0, 6, 1.8); this.light.visible = false; this.light.position.copy(lm ? lm.p : new THREE.Vector3(.78, 1.7, -.34)); this.st.obj.add(this.light);
    this.seen = null; this.cyc = -9;
  }
  // angezielt (nicht, solange Sammelkiste getragen oder Fahrzeug geschoben/gefahren wird: deren Tasten gehen vor)
  aimed(ia) { const a = this.app; return !!this.st && ia.target?.owner === this.st && !a.tote?.carry && !a.vehicles?.drive && !a.vehicles?.push; }
  // Warum braucht dieses Stück die Sicherheitsabfrage? null | 'weapon' | 'kit' | 'order'
  precious(key) {
    const t = key[0]; if (t === 'w') return 'weapon'; if (t === 'k') return 'kit';
    const k = kindOf(key), want = this.app.eco?.contracts?.().filter(c => c.status === 'open') || [];
    for (const c of want) for (const l of c.lines) if (l.key === key || (k.t === 'p' && l.key === 'w:' + k.wid)) return 'order';
    return null;
  }
  _actor() { return this.app.remoteActor?.id ?? 0; }
  // ---------- Verschrotten ----------
  _book(it, pay) {
    const S = this.S; this.app.eco.earn(pay, 'recycle');
    S.n = (S.n || 0) + 1; S.paid = (S.paid || 0) + pay; S.bin = Math.min(BIN_CAP, (S.bin || 0) + 1); S.last = it.key;
    this.app.events?.('recycle', { key: it.key, pay });
  }
  // ein Stück aus der Hand (ohne Abfrage; Aufrufer prüft) → Betrag
  _scrapFromHand(ia, it) {
    const pay = scrapValue(it.key, it.mods); const name = itemName(this.app.t, it);
    ia._fromHand(it); this.app.items.remove(it); this._book(it, pay);
    this.app.ui?.toast(this.app.t('recycle.toast', { n: pay, name }), 'money'); this.app.audio?.play('cash');
    this.app.events?.('put', { key: it.key });
    return pay;
  }
  // ganze aktive Hand ohne Abfrage (Tests, Laptop) → Summe
  scrapHand(ia = this.app.interact) {
    let sum = 0; for (const it of [...ia.hand]) if (scrapKind(it.key) === 'ok') sum += this._scrapFromHand(ia, it);
    return sum;
  }
  _deny(key, v) {
    const now = performance.now() / 1000; if (now - this.denyT < .8) return true;   // RMB gehalten: nicht jede Wiederholung melden
    this.denyT = now; this.app.ui?.toast(this.app.t(key, v), 'bad'); this.app.audio?.play('deny'); return true;
  }
  _secondary(ia) {
    if (!this.aimed(ia)) return false;
    if (ia.carry) return this._deny('recycle.toast.case');
    if (!ia.hand.length) return false;
    const actor = this._actor(), now = performance.now() / 1000, prev = this.lastCall.get(actor) ?? -9; this.lastCall.set(actor, now);
    const click = now - prev > GAP;   // neuer Klick (sonst: RMB wird gehalten)
    const it = ia.hand[ia.hand.length - 1], sk = scrapKind(it.key);
    if (sk === 'empty') return this._deny('recycle.toast.empty');
    if (sk === 'lab') return this._deny('recycle.toast.lab');
    if (sk !== 'ok') return this._deny('recycle.toast.no');
    if (now - (this.lastFeed.get(actor) ?? -9) < FEED) return true;               // ein Stück je FEED s
    const why = this.precious(it.key), ok = this.okUntil.get(actor);
    if (why && !(ok && ok.key === it.key && now < ok.until)) {
      const a = this.arm.get(actor);
      if (!(a && a.key === it.key && click && now - a.t < CONFIRM_T && now - a.t > .05)) {
        if (click || !a || a.key !== it.key) {
          this.arm.set(actor, { key: it.key, t: now });
          this.app.ui?.toast(this.app.t('recycle.toast.confirm', { name: itemName(this.app.t, it), why: this.app.t('recycle.why.' + why), n: scrapValue(it.key, it.mods), s: CONFIRM_T }), 'bad');
          this.app.audio?.play('click');
        }
        return true;
      }
      this.arm.delete(actor);
    }
    if (why) this.okUntil.set(actor, { key: it.key, until: now + CONFIRM_T });       // weiter halten: dieselbe Ware ohne neue Abfrage
    this.lastFeed.set(actor, now);
    this._scrapFromHand(ia, it);
    return true;
  }
  armed(actor = 0, key = null) { const a = this.arm.get(actor), now = performance.now() / 1000; return !!a && now - a.t < CONFIRM_T && (!key || a.key === key); }
  _prompt(ia, P) {
    if (!this.aimed(ia)) return false;
    const t = this.app.t, S = this.S || {};
    P.title = t('st.recycle');
    if (ia.carry) { P.sub = t('recycle.case'); return true; }
    const it = ia.hand[ia.hand.length - 1];
    if (!it) { P.sub = t('recycle.hint', { p: Math.round(SCRAP_RATE * 100) }) + (S.n ? ' · ' + t('recycle.count', { n: S.n, paid: S.paid }) : ''); return true; }
    const sk = scrapKind(it.key);
    if (sk === 'empty') { P.sub = itemName(t, it); P.keys.push(['RMB', t('recycle.key.empty')]); return true; }
    if (sk !== 'ok') { P.sub = itemName(t, it); P.keys.push(['RMB', t('recycle.key.lab')]); return true; }
    const n = scrapValue(it.key, it.mods), why = this.precious(it.key), sum = ia.hand.reduce((s, x) => s + (scrapKind(x.key) === 'ok' ? scrapValue(x.key, x.mods) : 0), 0);
    P.sub = itemName(t, it) + ' · ' + t('recycle.value', { n }) + (why ? ' · ' + t('recycle.why.' + why) : '');
    if (why) P.keys.push(['RMB', this.armed(this._actor(), it.key) ? t('recycle.key.confirm', { n }) : t('recycle.key.ask', { n })]);
    else P.keys.push(['RMB', t('recycle.key.one', { n }) + (ia.hand.length > 1 ? ' · ' + t('recycle.key.hold', { n: sum }) : '')]);
    P.keys.push(['G', t('recycle.key.throw')]);
    return true;
  }
  // ---------- Host: Ware im Trichter (geworfen) verwerten bzw. wieder auswerfen ----------
  _hopper() {
    const m = this.st?.marks?.m_in, ud = m?.ud || {};
    return { p: m ? m.p : new THREE.Vector3(.26, 1.28, 0), w: +(ud.w || .92), d: +(ud.d || .76), h: +(ud.h || .28) };
  }
  update(dt) {
    if (!this.st || this.app.coop?.guest || (this.scanT += dt) < .25) return; this.scanT = 0;
    const S = this.S; if (!S) return;
    const H = this._hopper(), o = this.st.obj; o.updateMatrixWorld(true); _inv.copy(o.matrixWorld).invert();
    const auto = this.app.automation?.busyIt, res = this.app.staff?.res;
    for (const it of [...this.app.items.map.values()]) {
      if (it.state !== 'free' || !it.body || auto?.has(it.id) || res?.has('i' + it.id)) continue;
      _p.copy(it.pose.p).applyMatrix4(_inv);
      if (Math.abs(_p.x - H.p.x) > H.w / 2 + .06 || Math.abs(_p.z - H.p.z) > H.d / 2 + .06 || _p.y < H.p.y - H.h - .08 || _p.y > H.p.y + .45) continue;
      const v = it.body.linvel(); if (Math.hypot(v.x, v.y, v.z) > 1.2) continue;   // fliegt noch
      const sk = scrapKind(it.key), why = sk === 'ok' ? this.precious(it.key) : null;
      if (sk === 'ok' && !why) {
        const pay = scrapValue(it.key, it.mods), name = itemName(this.app.t, it);
        this.app.items.remove(it); this._book(it, pay);
        this.app.ui?.toast(this.app.t('recycle.toast', { n: pay, name }), 'money'); this.app.audio?.play('cash');
        continue;
      }
      // zurück nach vorn auswerfen (wertvoll, Leergut, Laborware)
      const q = o.quaternion, out = _v.set(H.p.x, H.p.y + .2, .62).applyMatrix4(o.matrixWorld);
      const vel = new THREE.Vector3(0, 1.4, 1.6).applyQuaternion(q);
      this.app.items.free(it, out.clone(), it.pose.q.clone(), { lin: { x: vel.x, y: vel.y, z: vel.z }, ang: { x: 2, y: 0, z: 1 } });
      this.app.audio?.play('clunk');
      const now = performance.now() / 1000;
      if (now - this._ejT > 1) { this._ejT = now; this.app.ui?.toast(this.app.t('recycle.toast.eject', { name: itemName(this.app.t, it), why: this.app.t(sk === 'empty' ? 'recycle.why.empty' : sk === 'ok' ? 'recycle.why.thrown' : 'recycle.why.lab') }), 'bad'); }
      this.app.events?.('recycleEject', { key: it.key, why: sk === 'ok' ? why : sk });
    }
  }
  // ---------- Animation (läuft bei allen, liest nur eco.S.recycle) ----------
  frame(dt) {
    if (!this.st) return;
    this.clock += dt;
    const S = this.S || { n: 0, bin: 0 }, n = S.n || 0;
    if (this.seen == null) this.seen = n;
    if (n > this.seen) {   // neues Stück → Zyklus (läuft er schon, verlängern), fallendes Stück im Trichter, Geräusch
      const fresh = this.clock - this.cyc > CYCLE * .7; this.cyc = fresh ? this.clock : Math.max(this.cyc, this.clock - CYCLE * .45);
      this.seen = n; this._drop(S.last);
      if (fresh || this.clock - (this._sndT || -9) > .6) { this._sndT = this.clock; this.app.audio?.play('shred', { vol: this._vol() }); }
      this._fxT = 0;
    } else if (n < this.seen) this.seen = n;   // neues Spiel / Laden
    const P = this.st.parts, u = (this.clock - this.cyc) / CYCLE, on = u >= 0 && u < 1;
    // Walzen: hochlaufen, schneiden, auslaufen (gegenläufig)
    const w = on ? 16 * Math.min(1, u / .15) * Math.min(1, (1 - u) / .25) : 0;
    this.spin = THREE.MathUtils.lerp(this.spin, w, Math.min(1, dt * 10));
    if (this.spin > .01) for (const [i, k] of [[0, 'roll_l'], [1, 'roll_r']]) {
      const g = P[k]; if (!g) continue; const dir = +g.userData.ud?.dir || (i ? -1 : 1);
      this.ang[i] += this.spin * dt * dir;
      g.quaternion.copy(g.userData.rest).multiply(_q.setFromAxisAngle(AX.y, this.ang[i]));
      g.position.copy(g.userData.restP).add(_v.set((Math.random() - .5) * .0015, (Math.random() - .5) * .0015, 0).multiplyScalar(Math.min(1, this.spin / 8)));   // Rütteln
    }
    // Pendelklappe: Schrott fällt in die Gitterbox (zweite Hälfte des Zyklus)
    const fl = P.flap; if (fl) {
      const f = on ? Math.max(0, Math.sin(Math.min(1, Math.max(0, (u - .45) / .5)) * Math.PI)) : 0, open = +fl.userData.ud?.open || .9;
      fl.quaternion.copy(fl.userData.rest).multiply(_q.setFromAxisAngle(AX.y, open * f * (.85 + .15 * Math.sin(this.clock * 31))));
    }
    // Warnleuchte: dreht und blinkt, solange der Zyklus läuft (und kurz danach)
    const lit = u >= 0 && u < 1.25;
    if (P.beacon && lit) P.beacon.quaternion.copy(P.beacon.userData.rest).multiply(_q.setFromAxisAngle(AX.z, this.clock * 9));
    const pulse = lit ? .55 + .45 * Math.max(0, Math.sin(this.clock * 18)) : 0;
    if (this.bmat) this.bmat.emissiveIntensity = lit ? 1 + 5 * pulse : .15;
    if (this.light) { this.light.intensity = lit ? 3.2 * pulse : 0; this.light.visible = lit && pulse > 0; }   // aus = unsichtbar (regress: keine sichtbare Lampe mit Stärke 0)
    // Funken in der Kammer, Staub an der Mündung
    if (on && this.app.fx) {
      this._fxT = (this._fxT || 0) - dt;
      if (this._fxT <= 0 && u > .12 && u < .8) {
        this._fxT = .22 + Math.random() * .12;
        const mw = this.st.marks.m_win, mo = this.st.marks.m_out, o = this.st.obj;
        if (mw) { const p = mw.p.clone().add(_v.set(0, 0, -.18)).applyMatrix4(o.matrixWorld); this.app.fx.sparks(p, 5, { up: .8, flash: 1.2 }); }
        if (mo && u > .45) { const p = mo.p.clone().applyMatrix4(o.matrixWorld); this.app.fx.emit('puff', p, { v: [(Math.random() - .5) * .2, -.15, (Math.random() - .5) * .2], s0: .05, s1: .3, life: 1.1, a: .12, col: [.45, .43, .4] }); }
      }
    }
    // Schrotthaufen in der Gitterbox: hebt sich mit dem Füllstand
    const sc = P.scrap; if (sc) {
      const f = Math.min(1, (S.bin || 0) / BIN_CAP); sc.visible = f > 0;
      const want = -.17 * (1 - f); sc.userData.y = THREE.MathUtils.lerp(sc.userData.y ?? want, want, Math.min(1, dt * 3));
      sc.position.copy(sc.userData.restP).addScaledVector(UP, sc.userData.y);
    }
    this._fall(dt);
  }
  _vol() { const c = this.app.camera, d = c ? this.st.obj.position.distanceTo(c.getWorldPosition(_v)) : 0; return Math.max(.15, Math.min(1, 1.4 - d / 10)); }
  // Stück fällt sichtbar in den Trichter (nur Darstellung)
  _drop(key) {
    if (!key || this.falling.length > 3) return;
    let K; try { K = A.kind(key); } catch (e) { return; }
    const m = A.kindMesh(K), H = this._hopper(); m.userData.noBatch = true;
    const s = Math.min(1, .5 / Math.max(K.size.x, K.size.y, K.size.z)); m.scale.setScalar(s);
    const g = new THREE.Group(); g.add(m); m.position.copy(K.center).multiplyScalar(-s); g.userData.noBatch = true;
    g.position.set(H.p.x, H.p.y + .25, H.p.z); this.st.obj.add(g);
    this.falling.push({ g, t: 0, r: Math.random() * 6 });
  }
  _fall(dt) {
    const H = this._hopper();
    for (const F of this.falling) {
      F.t += dt; const f = Math.min(1, F.t / .55);
      F.g.position.set(H.p.x, H.p.y + .25 - (H.h + .45) * f * f, H.p.z);
      F.g.rotation.set(f * 1.2, F.r + f * 2, f * .6); F.g.scale.setScalar(1 - .35 * f);
    }
    this.falling = this.falling.filter(F => { if (F.t < .55) return true; F.g.parent?.remove(F.g); return false; });
  }
  clear() { for (const F of this.falling) F.g.parent?.remove(F.g); this.falling = []; this.arm.clear(); this.okUntil.clear(); this.seen = null; }
  // ---------- Schnittstelle (Tests) ----------
  state() {
    const S = this.S || {};
    return { placed: !!this.st, model: A.has('p_recycle'), n: S.n || 0, paid: S.paid || 0, bin: S.bin || 0, last: S.last || null,
      pos: this.st ? this.st.obj.position.toArray().map(v => +v.toFixed(3)) : null, spot: !!this.app.world?.spots?.spot_recycle,
      cycling: this.clock - this.cyc < CYCLE, lit: !!this.light && this.light.visible && this.light.intensity > 0 };
  }
}
