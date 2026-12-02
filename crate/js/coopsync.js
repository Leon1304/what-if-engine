// Koop Etappe 2/3: gemeinsame Welt. Der Host rechnet alles (Physik, Wirtschaft, Personal, Automaten), die Gäste spiegeln.
//   Host → Gäste  w {e, i, ir, c, cr, st, h, f}  (10×/s nur Geändertes): e = Wirtschaft (eco.S ohne Uhr, ≤ 2×/s), i/ir = Ware (geändert/weg),
//                 c/cr = Auftragskisten, st = Schacht/Hebel/Werkbank, h = Hände aller Spieler, f = Figuren (Personal, Kundschaft, Polizei)
//                 tk {k, v, kind} = Meldung als Textschlüssel (Lieferung, bezahlt …) · toast/sfx = Rückmeldung zur eigenen Aktion · lt = Laptop öffnen
//   Gast → Host   a {a, o, d, p, y, code}: Aktion (primary, secondary, use, throw, pour, put1, unmod, tidy, key) mit Blickstrahl und Standort;
//                 der Host führt sie mit den Händen dieses Gasts aus (Spieler-Tausch: Hand, Kiste, Lage, Strahl – danach zurück)
//                 rpc {n, fn, args} → rpcR {n, r}: Laptop (Auftrag annehmen, bestellen, Ausbau, Lkw, Personal, Regeln, Preise, Bestechung)
// Beim Gast: Ware/Kisten sind kinematisch (folgen weich der Host-Lage), eigene Simulation steht still (Schacht, Werkbank-Ende, Auto-Einräumen,
// Personal/Laden/Polizei/Automaten/Labor/Fahrzeuge); Figuren kommen als Puppen vom Host. Fahrzeuge und Labor-Stationen bleiben dem Host (Hinweis).
import * as THREE from 'three';
import { kind } from './assets.js';
import { G } from './physics.js';
import { makePerson, placePerson, removePerson } from './people.js';

const RAY = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK), REACH = 3.2, TICK = .1, ECO_T = .5;
const r3 = v => Math.round(v * 1000) / 1000, r4 = v => Math.round(v * 10000) / 10000;
const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
const _v = new THREE.Vector3(), _q = new THREE.Quaternion();
// Lage für den Vergleich: auf mm / 1e-3 gerundet
const poseOf = o => [r3(o.p.x), r3(o.p.y), r3(o.p.z), r4(o.q.x), r4(o.q.y), r4(o.q.z), r4(o.q.w)];

export class Sync {
  constructor(coop) {
    this.coop = coop; this.app = coop.app;
    this.sent = { i: new Map(), c: new Map(), e: '', st: '', h: '' }; this.t = 0; this.eT = 0; this.figIds = new WeakMap(); this.figN = 1;
    this.mv = new Map();          // Gast: Ware → Ziel-Lage (weich nachführen)
    this.cmv = new Map();         // Gast: Kiste → Ziel-Lage
    this.puppets = new Map();     // Gast: Figuren-Id → Puppe
    this.rpcN = 0; this.rpcWait = new Map();
  }

  // =====================================================================
  // Host: Zustand einsammeln und Änderungen schicken
  // =====================================================================
  hostTick(dt, force = false) {
    this.t += dt; this.eT += dt;
    if (!force && this.t < TICK) return; this.t = 0;
    const a = this.app, m = { t: 'w' };
    // Wirtschaft (ohne Uhr; die kommt 1×/s mit „s“ und läuft beim Gast weiter)
    if (force || this.eT >= ECO_T) {
      this.eT = 0; const { time, ...rest } = a.eco.S, s = JSON.stringify(rest);
      if (s !== this.sent.e) { this.sent.e = s; m.e = rest; }
    }
    // Ware
    const seen = new Set(), ich = [];
    for (const it of a.items.map.values()) {
      if (it.state === 'gone') continue; seen.add(it.id);
      const vis = it.slot >= 0 || it.state === 'free' || it.state === 'mount' || it.state === 'display' || it.state === 'auto';
      const row = [it.id, it.key, it.mods.join(','), it.state, it.ref ? JSON.stringify(it.ref) : '', ...(vis ? poseOf(it.pose) : [])];
      const sig = row.join('|'); if (this.sent.i.get(it.id) !== sig) { this.sent.i.set(it.id, sig); ich.push(row); }
    }
    const ir = []; for (const id of this.sent.i.keys()) if (!seen.has(id)) { ir.push(id); this.sent.i.delete(id); }
    if (ich.length) m.i = ich; if (ir.length) m.ir = ir;
    // Kisten
    const cseen = new Set(), cch = [];
    for (const C of a.cases.all()) {
      if (C.state === 'gone') continue; cseen.add(C.id);
      const by = this.carrier(C), wp = C.obj.getWorldPosition(new THREE.Vector3()), wq = C.obj.getWorldQuaternion(new THREE.Quaternion());
      const row = [C.id, C.cid, C.sealed ? 1 : 0, C.want, JSON.stringify(C.contents || []), C.state, C.truck ?? -1, by, ...(by >= 0 || C.state === 'truck' ? [] : poseOf({ p: wp, q: wq }))];
      const sig = row.join('|'); if (this.sent.c.get(C.id) !== sig) { this.sent.c.set(C.id, sig); if (by >= 0 || C.state === 'truck') row.push(...poseOf({ p: wp, q: wq })); cch.push(row); }
    }
    const cr = []; for (const id of this.sent.c.keys()) if (!cseen.has(id)) { cr.push(id); this.sent.c.delete(id); }
    if (cch.length) m.c = cch; if (cr.length) m.cr = cr;
    // Schacht, Hebel, Werkbänke
    const S = a.stations, st = { q: S.chuteQueue.map(d => d.key), dr: S.dropping ? 1 : 0, au: S.chuteAuto ? 1 : 0, lh: r3(S.lever?.hold || 0),
      b: S.benches.map(b => b.asm ? [b.asm.wid, b.asm.step] : b.parts?.have.length ? { p: b.parts.wid, h: b.parts.have.slice() } : 0) };
    const sts = JSON.stringify(st); if (sts !== this.sent.st) { this.sent.st = sts; m.st = st; }
    // Hände aller Spieler: {id: [Ware-Ids, Kisten-Id]}
    const hv = (list, C, act) => [list.map(it => it.id), C?.id ?? -1, list.map(it => it.side ? 1 : 0), act ? 1 : 0];   // beide Hände: Ids, Kiste, Seite je Teil, aktive Hand
    const h = { 0: hv(a.interact.allHand(), a.interact.carry, a.interact.act) };
    for (const P of this.coop.players.values()) if (P.name) h[P.id] = hv(P.hand || [], P.carry, P.act);
    const hs = JSON.stringify(h); if (hs !== this.sent.h) { this.sent.h = hs; m.h = h; }
    // Figuren (bewegen sich ständig → immer)
    m.f = this.figs();
    this.coop._toAll(m);
  }
  carrier(C) {
    if (this.app.interact.carry === C) return 0;
    for (const P of this.coop.players.values()) if (P.carry === C) return P.id;
    return -1;
  }
  // alle Figuren des Hosts (Personal, Kundschaft, Verkäufer, Polizei) als Puppen-Zeilen
  figs() {
    const a = this.app, out = [], add = w => {
      if (!w?.obj?.parent || !w.obj.visible) return;
      let id = this.figIds.get(w); if (!id) this.figIds.set(w, id = this.figN++);
      const act = w.act, keys = (w.carry || []).map(x => x.key).join(',');
      out.push([id, w.role, r3(w.pos.x), r3(w.obj.position.y), r3(w.pos.z), r3(w.heading), r3(w.dist || 0), act?.kind || '', r3(act?.t || 0), act?.h ?? 1, w.sit ? r3(w.sit.k) : 0, w.sit ? r3(w.sit.seat) : 0, keys, w.case ? 1 : 0]);
    };
    for (const w of a.staff?.workers || []) add(w);
    for (const c of a.shop?.customers || []) add(c.w);
    if (a.shop?.clerk) add(a.shop.clerk.w);
    for (const w of a.police?.R?.cops || []) add(w);
    return out;
  }
  // für einen neuen Gast: alles als „geändert“ (welcome enthält den Spielstand; das hier gleicht Hände/Kisten/Stationen sofort ab)
  resetSent() { this.sent = { i: new Map(), c: new Map(), e: '', st: '', h: '' }; }
  // Speichern beim Host: Ware in Gast-Händen liegt danach vor ihm auf dem Boden, getragene Gast-Kiste steht vor ihm
  saveFix(d) {
    const byId = new Map((d.items || []).map(s => [s.id, s]));
    for (const P of this.coop.players.values()) {
      if (!P.w) continue; const p = P.w.pos, f = new THREE.Vector3(Math.sin(P.w.heading), 0, Math.cos(P.w.heading));
      (P.hand || []).forEach((it, k) => { const s = byId.get(it.id); if (s) { s.s = 'free'; s.p = [r3(p.x + f.x * .7), r3(p.y + .3 + k * .15), r3(p.z + f.z * .7)]; s.q = [0, 0, 0, 1]; } });
      if (P.carry) { const c = (d.cases || []).find(x => x.id === P.carry.id); if (c) { c.carried = false; c.p = [r3(p.x + f.x * 1.2), r3(p.y + .05), r3(p.z + f.z * 1.2)]; c.q = [0, 0, 0, 1]; } }
    }
  }

  // =====================================================================
  // Host: Aktion eines Gasts mit dessen Händen ausführen
  // =====================================================================
  act(P, m) {
    const a = this.app, ia = a.interact;
    if (!P?.w || !Array.isArray(m.o) || !Array.isArray(m.d)) return;
    if (!P.hand) P.hand = [];
    P.hand = P.hand.filter(it => a.items.map.get(it.id) === it && it.state === 'hand');   // Ware, die inzwischen anders verwendet wurde, fällt aus der Hand
    if (Array.isArray(m.p)) { P.tgt.p.set(+m.p[0], +m.p[1], +m.p[2]); P.tgt.y = +m.y || 0; }
    const o = new THREE.Vector3().fromArray(m.o), d = new THREE.Vector3().fromArray(m.d).normalize();
    if (o.distanceTo(P.tgt.p) > 4) return;   // Strahl muss vom Gast ausgehen
    const hooks = a.hooks;
    this.asActor(P, () => {
      ia.origin = o; ia.dir = d;
      const hit = a.phys.ray(o, d, REACH + .6, RAY); ia.target = hit && hit.toi <= REACH ? hit : null; ia.far = hit;
      // Fahrzeuge und Labor-Stationen bleiben im Koop beim Host
      if ((['primary', 'secondary', 'use'].includes(m.a) || (m.a === 'key' && m.code === 'KeyE')) && this.reserved(ia, hooks)) { a.ui.toast(a.t('coop.hostOnly'), 'info'); return; }
      switch (m.a) {
        case 'primary': ia.primary(); break;
        case 'secondary': ia.secondary(); break;
        case 'use': ia.use(); break;
        case 'throw': ia.throwOne(); break;
        case 'put1': if (ia.hand.length) ia.placeOne(ia.hand[ia.hand.length - 1]); break;
        case 'pour': P.pour = ia.hand.length; P.pourT = 0; break;
        case 'unmod': ia.unmod(); break;
        case 'tidy': ia.tidy(); break;
        case 'key': {   // wie der Tastendruck beim Host selbst: erst Erweiterungen, dann Grundaktionen
          const c = String(m.code || ''); if (!/^Key[A-Z]$/.test(c) || ia._hook('key', c)) break;
          if (c === 'KeyE') ia.use(); else if (c === 'KeyG') ia.throwOne(); else if (c === 'KeyQ') { P.pour = ia.hand.length; P.pourT = 0; } else if (c === 'KeyF') ia.unmod(); else if (c === 'KeyT') ia.tidy(); else if (c === 'KeyX') ia.switchHand();
          break;
        }
      }
    });
    this.hostTick(0, true);
  }
  // Ausschütten (Q) eines Gasts: alle 0,06 s ein Teil (wie beim Host selbst)
  pourStep(dt) {
    for (const P of this.coop.players.values()) {
      if (!(P.pour > 0) || !P.w) continue;
      P.pourT = (P.pourT || 0) + dt;
      while (P.pourT > .06 && P.pour > 0 && P.hand?.length) {
        P.pourT -= .06; P.pour--;
        this.asActor(P, () => { const ia = this.app.interact; ia.origin = P.w.pos.clone().add(new THREE.Vector3(0, 1.5, 0)); ia.dir = new THREE.Vector3(Math.sin(P.w.heading), -.5, Math.cos(P.w.heading)).normalize();
          const hit = this.app.phys.ray(ia.origin, ia.dir, REACH + .6, RAY); ia.target = hit && hit.toi <= REACH ? hit : null; ia.placeOne(ia.hand[ia.hand.length - 1]); });
      }
      if (!P.hand?.length) P.pour = 0;
    }
  }
  // zielt der Gast auf ein Fahrzeug oder eine Labor-Station?
  reserved(ia, hooks = this.app.hooks) {
    const P = { title: '', sub: '', keys: [] };
    for (const h of hooks) if ((h.owner === 'vehicles' || h.owner === 'lab') && h.prompt?.(ia, P)) return true;
    return false;
  }
  // Spieler-Tausch: Hand/Kiste/Lage des Gasts einsetzen, Rückmeldungen (Meldung, Geräusch, Laptop) an ihn umleiten, danach alles zurück
  asActor(P, fn) {
    const a = this.app, ia = a.interact, pl = a.player, ui = a.ui, au = a.audio;
    const keep = { hands: ia.hands, act: ia.act, carry: ia.carry, target: ia.target, far: ia.far, origin: ia.origin, dir: ia.dir, pos: pl.pos, yaw: pl.yaw, slow: pl.slow, viewKind: ia.viewKind };
    const hooks = a.hooks;
    ia.hand = P.hand || []; if (P.act === 0 || P.act === 1) { if (ia.hands[P.act].length || !ia.hands[1 - P.act].length) ia.act = P.act; } ia.carry = P.carry || null; pl.pos = P.tgt.p.clone(); pl.yaw = P.tgt.y; pl.slow = P.slow || 1;
    a.hooks = hooks.filter(h => h.owner !== 'vehicles' && h.owner !== 'lab');   // Fahrzeug-/Labor-Haken lesen den Zustand des Hosts (fährt er gerade?)
    ia._view = () => {}; if (a.hands) a.hands._event = () => {};
    if (ui) { ui.toast = (text, kind) => this.coop._send(P.id, { t: 'toast', text: String(text), kind }); ui.openLaptop = () => this.coop._send(P.id, { t: 'lt', tab: ui.tab }); }
    if (au) au.play = (name, o) => { this.coop._send(P.id, { t: 'sfx', name, vol: o?.vol }); };
    this.coop.acting = P;
    try { fn(); }
    catch (e) { console.error('[coop act]', e); }
    finally {
      P.hand = ia.allHand(); P.act = ia.act; P.carry = ia.carry; P.slow = pl.slow;
      // getragene Kiste hängt an der Figur des Gasts, nicht an der Host-Kamera
      if (P.carry && P.carry.obj.parent === a.camera) { a.camera.remove(P.carry.obj); this.hold(P.w, P.carry); }
      Object.assign(ia, { hands: keep.hands, act: keep.act, carry: keep.carry, target: keep.target, far: keep.far, origin: keep.origin, dir: keep.dir, viewKind: keep.viewKind });
      pl.pos = keep.pos; pl.yaw = keep.yaw; pl.slow = keep.slow; a.hooks = hooks;
      delete ia._view; if (a.hands) delete a.hands._event;
      if (ui) { delete ui.toast; delete ui.openLaptop; } if (au) delete au.play;
      this.coop.acting = null;
      this.avatarCarry(P);
    }
  }
  // Kiste vor dem Bauch der Figur (an der Figur selbst: die Tragegruppe leert staff._carryView)
  hold(w, C) { w.obj.add(C.obj); C.obj.position.set(0, .62, .5); C.obj.quaternion.identity(); }
  // Figur zeigt, was der Spieler trägt (Ware im Arm, Kiste vor dem Bauch)
  avatarCarry(P, items = P.hand || [], C = P.carry || null) {
    const w = P.w; if (!w) return;
    const key = items.map(it => it.id).join(',') + '|' + (C?.id ?? '');
    if (key === P.carryKey) return; P.carryKey = key;
    w.carry = items.slice(0, 8); w.case = C;
    this.app.staff?._carryView(w);
  }
  // Gast weg: Ware aus seinen Händen fällt vor ihm auf den Boden, Kiste wird abgestellt
  dropFor(P) {
    const a = this.app; if (!P?.w) return;
    const p = P.w.pos, f = new THREE.Vector3(Math.sin(P.w.heading), 0, Math.cos(P.w.heading));
    (P.hand || []).forEach((it, k) => { if (a.items.map.get(it.id) === it && it.state === 'hand') a.items.free(it, p.clone().addScaledVector(f, .7).add(new THREE.Vector3(0, .4 + k * .18, 0)), new THREE.Quaternion()); });
    if (P.carry) { const C = P.carry; C.obj.parent?.remove(C.obj); a.scene.add(C.obj); a.cases.drop(C, p.clone().addScaledVector(f, 1.2).add(new THREE.Vector3(0, .05, 0)), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), P.w.heading)); }
    P.hand = []; P.carry = null; P.pour = 0;
  }

  // ---------- Laptop eines Gasts (rpc) ----------
  rpc(P, m) {
    const a = this.app, eco = a.eco, A = Array.isArray(m.args) ? m.args : [];
    const F = {
      acceptOffer: id => a.acceptOffer(+id), cancelContract: id => a.cancelContract(+id), order: cart => a.order(cart && typeof cart === 'object' ? cart : {}),
      buyUpgrade: id => a.buyUpgrade(String(id)), dispatchTruck: i => a.dispatchTruck(+i), bribe: () => (a.bribe ? a.bribe() : eco.bribe()),
      hire: role => { const r = eco.hire(String(role)); if (r.ok) { a.refresh(); a.events('hire', { role }); } return r; },
      fire: role => { const r = eco.fire(String(role)); if (r.ok) { a.refresh(); a.events('fire', { role }); } return r; },
      setRule: (n, v) => eco.setRule(String(n), v),
      setShopPrice: (k, f) => { const r = eco.setShopPrice(String(k), +f); if (r?.ok) a.events('shopPrice', { key: k, f: r.f }); return r; },
    };
    let r = { ok: false, err: 'x' };
    if (F[m.fn]) this.asActor(P, () => { r = F[m.fn](...A); });
    this.hostTick(0, true);   // neuer Stand vor der Antwort (Reihenfolge im Kanal bleibt)
    let out; try { out = JSON.parse(JSON.stringify(r ?? { ok: false })); } catch (e) { out = { ok: !!r?.ok }; }
    this.coop._send(P.id, { t: 'rpcR', n: m.n, r: out });
  }

  // =====================================================================
  // Gast: Spiegel anwenden
  // =====================================================================
  apply(m) {
    const a = this.app;
    if (m.e) {
      const up0 = JSON.stringify([a.eco.S.upgrades, a.eco.S.staff, a.eco.S.hired]), time = a.eco.S.time;
      a.eco.S = Object.assign(m.e, { time });
      if (JSON.stringify([a.eco.S.upgrades, a.eco.S.staff, a.eco.S.hired]) !== up0) { a.refresh(); this.hideLocal(); }
    }
    if (m.st) this.applyStations(m.st);
    if (m.i) for (const row of m.i) this.applyItem(row);
    if (m.ir) for (const id of m.ir) { const it = a.items.map.get(id); if (it) { this.mv.delete(it); a.items.remove(it); } }
    if (m.c) for (const row of m.c) this.applyCase(row);
    if (m.cr) for (const id of m.cr) { const C = a.cases.list.get(id); if (C) { this.cmv.delete(C); if (a.interact.carry === C) a.interact.carry = null; a.cases.remove(C); } }
    if (m.i || m.ir) this.rehang();
    if (m.h) { this.hands = m.h; this.applyHands(); } else if (m.c || m.i) this.applyHands();
    if (m.f) this.applyFigs(m.f);
  }
  // nach dem Übernehmen eines Spielstands: alle freien Teile und Kisten kinematisch (nur der Host rechnet Physik)
  kinAll() {
    const a = this.app;
    for (const it of a.items.map.values()) if (it.state === 'free' && it.body) this.kin(it.body);
    for (const C of a.cases.all()) if (C.body) this.kin(C.body);
  }
  kin(body) { if (body) body.setBodyType(this.app.phys.R.RigidBodyType.KinematicPositionBased, true); }
  applyItem(row) {
    const a = this.app, I = a.items, [id, key, mods, s, ref] = row, pose = row.length > 5 ? row.slice(5) : null;
    let it = I.map.get(id);
    const ms = mods ? mods.split(',') : [];
    if (it && (it.key !== key || it.mods.join(',') !== mods)) { if (it.key !== key) { this.mv.delete(it); I.remove(it); it = null; } else { I.remodel(it, ms); if (it.state === 'free') this.kin(it.body); } }
    if (!it) it = I.create(key, ms, id);
    const R = ref ? JSON.parse(ref) : null, p = pose ? new THREE.Vector3(pose[0], pose[1], pose[2]) : null, q = pose ? new THREE.Quaternion(pose[3], pose[4], pose[5], pose[6]) : null;
    if (s === 'free') {
      if (it.state !== 'free' || !it.body) { I.free(it, p || it.pose.p.clone(), q || it.pose.q.clone()); this.kin(it.body); this.mv.delete(it); }
      else if (p) this.mv.set(it, { p, q });
    } else if (s === 'mount' || s === 'display') {
      if (it.state !== s || JSON.stringify(it.ref) !== ref || (p && it.pose.p.distanceTo(p) > .002)) I.fixed(it, p || it.pose.p.clone(), q || it.pose.q.clone(), s, R);
      this.mv.delete(it);
    } else if (pose) {   // sichtbar ohne Physik (Förderband, Greifer …)
      if (it.state !== s || it.slot < 0) { I.show(it, p, q, s, R); this.mv.delete(it); } else this.mv.set(it, { p, q, show: true });
    } else { if (it.state !== s || it.slot >= 0 || it.body) I.stash(it, s, R); else it.ref = R; this.mv.delete(it); }
  }
  // Haken der Werkbänke aus der Ware ableiten (Prompt „Mod anbauen“, Montage)
  rehang() {
    const S = this.app.stations;
    for (const b of S.benches) b.hang = [];
    for (const it of this.app.items.map.values()) if (it.state === 'mount' && it.ref?.bench != null) { const b = S.benches[it.ref.bench]; if (b) b.hang[it.ref.hang ?? 0] = it; }
  }
  applyCase(row) {
    const a = this.app, K = a.cases, [id, cid, sealed, want, contents, state, truck, by] = row, pose = row.slice(8);
    const p = pose.length ? new THREE.Vector3(pose[0], pose[1], pose[2]) : null, q = pose.length ? new THREE.Quaternion(pose[3], pose[4], pose[5], pose[6]) : null;
    let C = K.list.get(id);
    if (!C) { if (state === 'truck' && truck < 0) return; C = K.create(cid, p || new THREE.Vector3(), q || new THREE.Quaternion(), { id, sealed: !!sealed, contents: JSON.parse(contents) }); this.kin(C.body); }
    C.want = want; C.contents = JSON.parse(contents);
    if (!!sealed !== C.sealed) { C.sealed = !!sealed; if (C.body) { K._rebody(C); this.kin(C.body); } }
    if (state === 'truck' && C.state !== 'truck') {
      const T = a.stations.trucks[truck]; this.cmv.delete(C); this.unattach(C);
      if (p) { C.obj.position.copy(p); C.obj.quaternion.copy(q); }
      if (T) K.attach(C, T); else K.remove(C); return;
    }
    if (by >= 0) { this.cmv.delete(C); C.by = by; return; }   // getragen: hängt an Kamera/Figur (applyHands)
    if (C.by != null && C.by >= 0) { C.by = -1; this.unattach(C); if (p) { C.obj.position.copy(p); C.obj.quaternion.copy(q); } if (!C.body) { K._body(C, C.obj.position.clone(), C.obj.quaternion.clone()); this.kin(C.body); } C.carried = false; }
    if (!C.body && C.state === 'world' && p) { C.obj.position.copy(p); C.obj.quaternion.copy(q); K._body(C, p, q); this.kin(C.body); }
    if (p && C.body) this.cmv.set(C, { p, q });
  }
  unattach(C) { if (C.obj.parent !== this.app.scene) { C.obj.parent?.remove(C.obj); this.app.scene.add(C.obj); } }
  applyStations(st) {
    const S = this.app.stations;
    S.chuteQueue = (st.q || []).map(key => ({ key, mods: [] })); S.dropping = !!st.dr; S.chuteAuto = !!st.au;
    if (S.lever) { if (st.lh > S.lever.hold + .05) S.lever.hold = st.lh; S.lever.act = null; }
    (st.b || []).forEach((bd, i) => {
      const b = S.benches[i]; if (!b) return;
      const pk = bd && !Array.isArray(bd) ? bd.p + ':' + bd.h.join(',') : '';   // Einzelteile auf der Ablage
      if (pk !== (b.partsSig || '')) { b.partsSig = pk; S._clearPartsVis(b); b.parts = pk ? { wid: bd.p, have: bd.h.slice() } : null; if (b.parts) S._partsVis(b); }
      if (!Array.isArray(bd)) { if (b.asm) S.finishKit(b); b.doneWid = null; return; }
      const [wid, step] = bd;
      if (b.asm && b.asm.wid !== wid) S.finishKit(b);
      if (!b.asm && b.doneWid !== wid) { S.startKit(b, wid); if (b.asm) b.asm.auto = false; }
      while (b.asm && b.asm.step < step) S.stepKit(b);
    });
  }
  applyHands() {
    const a = this.app, H = this.hands; if (!H) return;
    const items = ids => (ids || []).map(id => a.items.map.get(id)).filter(Boolean);
    // eigene Hände
    const mine = H[this.coop.myId]; if (mine) {
      const ia = a.interact, hand = items(mine[0]), C = mine[1] >= 0 ? a.cases.list.get(mine[1]) : null;
      const sd = mine[2] || [], ah = mine[3] ? 1 : 0, all = (mine[0] || []).map((id, k) => [a.items.map.get(id), sd[k]]).filter(x => x[0]);
      const hk = all.map(([it, s]) => it.id + (s ? 'L' : '')).join(',') + '|' + ah;
      if (hk !== this.myHand) { this.myHand = hk; for (const [it, s] of all) it.side = s ? 1 : 0; ia.hand = hand; if (ia.hands[ah].length || !ia.hands[1 - ah].length) ia.act = ah; ia.viewKind = null; ia._view(); }
      if (C !== ia.carry) {
        const old = ia.carry; ia.carry = C;
        if (C) { this.cmv.delete(C); if (C.body) { a.phys.removeBody(C.body); C.body = null; } C.carried = true; C.obj.parent?.remove(C.obj); a.camera.add(C.obj); C.obj.position.set(0, -.72, -1.05); C.obj.quaternion.identity(); a.player.slow = .72; a.events('carry'); }
        else { a.player.slow = 1; if (old) { if (old.obj.parent === a.camera) this.unattach(old); a.events('placeCase', { C: old }); } }
      }
    }
    // Figuren der anderen
    for (const [id, P] of this.coop.players) {
      const h = H[id]; if (!h || !P.w) continue;
      const C = h[1] >= 0 ? a.cases.list.get(h[1]) : null;
      if (C && C.obj.parent !== P.w.obj) { this.cmv.delete(C); if (C.body) { a.phys.removeBody(C.body); C.body = null; } C.carried = true; C.obj.parent?.remove(C.obj); this.hold(P.w, C); }
      this.coop.sync.avatarCarry(P, items(h[0]), C);
    }
  }
  // Puppen für Personal/Kundschaft/Polizei des Hosts
  applyFigs(rows) {
    const a = this.app, seen = new Set();
    for (const r of rows) {
      const [id, role, x, y, z, hd, dist, ak, at, ah, sk, ss, keys, cs] = r; seen.add(id);
      let w = this.puppets.get(id);
      if (!w || w.role !== role) { if (w) removePerson(w); w = makePerson(a, role); placePerson(a, w, new THREE.Vector3(x, y, z), hd); w.obj.position.y = y; w.tgt = { p: new THREE.Vector3(x, y, z), h: hd, dist }; this.puppets.set(id, w); }
      w.tgt.p.set(x, y, z); w.tgt.h = hd; w.tgt.dist = dist;
      w.act = ak ? { kind: ak, t: at, dur: .3, h: ah } : null; w.sit = sk ? { k: sk, seat: ss } : null; w.case = cs ? {} : null;
      if (keys !== w.carryKeys) { w.carryKeys = keys; w.carry = keys ? keys.split(',').map(k => ({ key: k, K: kind(k, []) })) : []; a.staff?._carryView(w); }
    }
    for (const [id, w] of this.puppets) if (!seen.has(id)) { removePerson(w); this.puppets.delete(id); }
  }
  // eigene (stillstehende) Figuren des Gasts ausblenden – die Puppen kommen vom Host
  hideLocal() {
    const a = this.app, off = w => { if (w?.obj) w.obj.visible = false; };
    for (const w of a.staff?.workers || []) off(w);
    for (const c of a.shop?.customers || []) off(c.w);
    off(a.shop?.clerk?.w); for (const w of a.police?.R?.cops || []) off(w);
  }
  // pro Bild beim Gast: Ware/Kisten/Puppen weich nachführen, Uhr weiterlaufen lassen
  guestFrame(dt) {
    const a = this.app, k = 1 - Math.exp(-dt * 16);
    if (!a.paused && a.eco) a.eco.S.time += dt;
    for (const [it, T] of this.mv) {
      if (a.items.map.get(it.id) !== it) { this.mv.delete(it); continue; }
      const far = it.pose.p.distanceTo(T.p) > 2, p = far ? T.p : _v.copy(it.pose.p).lerp(T.p, k), q = far ? T.q : _q.copy(it.pose.q).slerp(T.q, k);
      if (T.show) a.items.move(it, p, q);
      else if (it.body) { it.body.setNextKinematicTranslation({ x: p.x, y: p.y, z: p.z }); it.body.setNextKinematicRotation({ x: q.x, y: q.y, z: q.z, w: q.w }); it.pose.p.copy(p); it.pose.q.copy(q); a.items._write(it); }
      if (it.pose.p.distanceTo(T.p) < .0005) this.mv.delete(it);
    }
    for (const [C, T] of this.cmv) {
      if (!C.body || C.state !== 'world') { this.cmv.delete(C); continue; }
      const far = C.obj.position.distanceTo(T.p) > 2, p = far ? T.p : _v.copy(C.obj.position).lerp(T.p, k), q = far ? T.q : _q.copy(C.obj.quaternion).slerp(T.q, k);
      C.body.setNextKinematicTranslation({ x: p.x, y: p.y, z: p.z }); C.body.setNextKinematicRotation({ x: q.x, y: q.y, z: q.z, w: q.w }); C.obj.position.copy(p); C.obj.quaternion.copy(q);
      if (C.obj.position.distanceTo(T.p) < .0005) this.cmv.delete(C);
    }
    for (const w of this.puppets.values()) {
      const T = w.tgt, ox = w.pos.x, oz = w.pos.z;
      if (w.pos.distanceTo(T.p) > 3) w.pos.copy(T.p); else w.pos.lerp(T.p, k);
      const dh = wrap(T.h - w.heading); w.heading = wrap(w.heading + dh * k);
      const mv = Math.hypot(w.pos.x - ox, w.pos.z - oz); w.speedNow = dt > 0 ? mv / dt : 0; w.turning = Math.abs(dh) > .2;
      w.dist += (T.dist - w.dist) * k; if (Math.abs(T.dist - w.dist) > 3) w.dist = T.dist;
      w.obj.position.copy(w.pos); w.obj.rotation.y = w.heading;
      a.staff?._animate(w, Math.max(dt, 1e-4));
    }
    if ((this.hideT = (this.hideT || 0) + dt) > 1) { this.hideT = 0; this.hideLocal(); }
  }

  // ---------- Gast: eigene Welt-Simulation abschalten / wieder an ----------
  patchGuest() {
    const a = this.app, S = a.stations, K = a.cases;
    if (this.patched) return; this.patched = true;
    S._updateChute = dt => { const want = S.dropping ? 1 : 0; S.flap += (want - S.flap) * Math.min(1, dt * 6); const fl = S.chute?.parts?.flap; if (fl) fl.quaternion.copy(fl.userData.rest).multiply(_q.setFromAxisAngle(new THREE.Vector3(1, 0, 0), -S.flap * 1.2)); };
    S.releaseChute = () => false;
    S.finishKit = b => { if (b.asm?.grp) a.scene.remove(b.asm.grp); b.doneWid = b.asm?.wid; b.asm = null; };   // fertige Waffe kommt als Ware vom Host
    K._autoTidy = () => {};
    // Laptop: verändernde Aufrufe gehen als Anfrage an den Host (ui.js wartet mit await auf die Antwort)
    const R = (fn, local) => (...args) => { if (local) try { local(...args); } catch (e) { /* nur Anzeige */ } return this.call(fn, args); };
    this.saved = { acceptOffer: a.acceptOffer, cancelContract: a.cancelContract, order: a.order, buyUpgrade: a.buyUpgrade, dispatchTruck: a.dispatchTruck, bribe: a.bribe };
    Object.assign(a, { acceptOffer: R('acceptOffer'), cancelContract: R('cancelContract'), order: R('order'), buyUpgrade: R('buyUpgrade'), dispatchTruck: R('dispatchTruck'), bribe: R('bribe') });
    this.patchEco();
  }
  // nach jedem neuen Spielstand (applySnapshot erzeugt eine neue Economy)
  patchEco() {
    const eco = this.app.eco; if (!eco || eco.coopPatched) return; eco.coopPatched = true;
    const P = Object.getPrototypeOf(eco);
    eco.hire = role => this.call('hire', [role]); eco.fire = role => this.call('fire', [role]); eco.bribe = () => this.call('bribe', []);
    eco.setRule = (n, v) => { const r = P.setRule.call(eco, n, v); this.call('setRule', [n, v]); return r; };            // sofort anzeigen, Host bestätigt
    eco.setShopPrice = (k, f) => { const r = P.setShopPrice.call(eco, k, f); this.call('setShopPrice', [k, f]); return r; };
  }
  unpatchGuest() {
    if (!this.patched) return; this.patched = false;
    const a = this.app, S = a.stations, K = a.cases;
    delete S._updateChute; delete S.releaseChute; delete S.finishKit; delete K._autoTidy;
    Object.assign(a, this.saved || {});
    for (const w of this.puppets.values()) removePerson(w); this.puppets.clear(); this.mv.clear(); this.cmv.clear(); this.hands = null; this.myHand = null;
    for (const [, r] of this.rpcWait) r({ ok: false, err: 'x' }); this.rpcWait.clear();
  }
  call(fn, args) {
    const n = ++this.rpcN;
    return new Promise(res => {
      this.rpcWait.set(n, res); this.coop._send(0, { t: 'rpc', n, fn, args: JSON.parse(JSON.stringify(args ?? [])) });
      setTimeout(() => { if (this.rpcWait.delete(n)) res({ ok: false, err: 'x' }); }, 8000);
    });
  }
  rpcReply(m) { const r = this.rpcWait.get(m.n); if (r) { this.rpcWait.delete(m.n); r(m.r || { ok: false }); } }
  // Gast: Aktion an den Host (Blickstrahl, Standort)
  send(act, code) {
    const a = this.app, ia = a.interact, pl = a.player;
    if (!ia.origin) ia.aim();
    this.coop._send(0, { t: 'a', a: act, code, o: ia.origin.toArray().map(r4), d: ia.dir.toArray().map(r4), p: pl.pos.toArray().map(r3), y: r3(pl.yaw) });
  }
}
