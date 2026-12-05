// Koop Etappe 2/3: gemeinsame Welt. Der Host rechnet alles (Physik, Wirtschaft, Personal, Automaten), die Gäste spiegeln.
//   Host → Gäste  w {e, i, ir, c, cr, st, h, f}  (10×/s nur Geändertes): e = Wirtschaft (eco.S ohne Uhr, ≤ 2×/s), i/ir = Ware (geändert/weg),
//                 c/cr = Auftragskisten, st = Schacht/Hebel/Werkbank, h = Hände aller Spieler, f = Figuren (Personal, Kundschaft, Polizei)
//                 v = Fahrzeuge (Lage, Gabel, wer schiebt/fährt, Ladung der Sackkarre), pl/pi = Paletten (geändert/alle Ids),
//                 tt = Sammelkisten (Lage oder Träger + Inhalt), lb = Labor (Tür, Stationen, Minispiel, Qualität), wc = Holzkisten (woodcrate.coopState), car = Luxusautos (cars.coopRows)
//                 tk {k, v, kind} = Meldung als Textschlüssel (Lieferung, bezahlt …) · toast/sfx = Rückmeldung zur eigenen Aktion · lt = Laptop öffnen
//                 tp {p, y} = Gast versetzen (aus dem Stapler gestiegen)
//   Gast → Host   a {a, o, d, p, y, code, mt}: Aktion (primary, lhold, secondary, use, throw, pour, put1, unmod, tidy, key) mit Blickstrahl und Standort;
//                 lhold = LMB gehalten (alle 0,2 s): Host sammelt gleiche Ware nach (interact.holdStep; Sammel-Zustand je Gast P.gather/P.holdMode);
//                 der Host führt sie mit den Händen dieses Gasts aus (Spieler-Tausch: Hand, Kiste, Lage, Strahl, Fahrzeug, Sammelkiste – danach zurück);
//                 mt = Minispiel-Zeit beim Gast (Presse: gewertet wird, was er gesehen hat) · a {a:'hold', on, spot}: Packtisch (E halten)
//                 p {…, k} (coop.js): Tasten beim Staplerfahren (Bitmaske KEYS)
//                 rpc {n, fn, args} → rpcR {n, r}: Laptop (Auftrag annehmen, bestellen, Ausbau, Lkw, Personal, Regeln, Preise, Bestechung)
// Beim Gast: Ware/Kisten sind kinematisch (folgen weich der Host-Lage), eigene Simulation steht still (Schacht, Werkbank-Ende, Auto-Einräumen,
// Personal/Laden/Polizei/Automaten/Labor/Fahrzeuge/Sammelkisten); Figuren kommen als Puppen vom Host. Fahrzeuge, Labor und Sammelkisten
// rechnet der Host für alle (Gast schiebt/fährt mit seiner Lage bzw. seinen Tasten); der Gast sieht seinen Stapler aus dem eigenen Sitz.
import * as THREE from 'three';
import { kind } from './assets.js';
import { MODS } from './data.js';
import { G } from './physics.js';
import { makePerson, placePerson, removePerson } from './people.js';

const RAY = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK), REACH = 3.2, TICK = .1, ECO_T = .5;
const r3 = v => Math.round(v * 1000) / 1000, r4 = v => Math.round(v * 10000) / 10000;
const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
const _v = new THREE.Vector3(), _q = new THREE.Quaternion();
// Lage für den Vergleich: auf mm / 1e-3 gerundet
const poseOf = o => [r3(o.p.x), r3(o.p.y), r3(o.p.z), r4(o.q.x), r4(o.q.y), r4(o.q.z), r4(o.q.w)];
const objPose = obj => poseOf({ p: obj.position, q: obj.quaternion });
// Staplertasten des Gasts als Bitmaske (coop.js schickt sie mit „p“)
export const KEYS = ['KeyW', 'KeyS', 'KeyA', 'KeyD', 'KeyR', 'KeyF', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space', 'KeyH'];   // Space/H: Handbremse/Hupe im Luxusauto (cars.js)
export const keyBits = k => KEYS.reduce((b, c, i) => b | (k[c] ? 1 << i : 0), 0);
export const fromBits = b => Object.fromEntries(KEYS.map((c, i) => [c, !!(b & (1 << i))]));
const newSent = () => ({ i: new Map(), c: new Map(), v: new Map(), pl: new Map(), tt: new Map(), e: '', st: '', h: '', pi: '', lb: '', wc: '', av: '', car: '' });

export class Sync {
  constructor(coop) {
    this.coop = coop; this.app = coop.app;
    this.sent = newSent(); this.t = 0; this.eT = 0; this.figIds = new WeakMap(); this.figN = 1;
    this.mv = new Map();          // Gast: Ware → Ziel-Lage (weich nachführen)
    this.pred = new Map(); this.mute = {};   // Gast: vorhergesagte eigene Aktionen (Id → {kind, t, row}) · Geräusche, die schon lokal kamen
    this.cmv = new Map();         // Gast: Kiste → Ziel-Lage
    this.puppets = new Map();     // Gast: Figuren-Id → Puppe
    this.vmv = new Map(); this.pmv = new Map(); this.tmv = new Map();   // Gast: Fahrzeug/Palette/Sammelkiste → Ziel-Lage
    this.toteIds = new Set();     // Gast: Ware in getragenen Sammelkisten (Lage rechnet der Gast selbst aus der Kiste)
    this.pend = new Map();        // Gast: Zeilen für Fahrzeuge/Sammelkisten, die es hier noch nicht gibt ('v:kind' / 't:i' → Zeile).
                                  // Der Host schickt nur Änderungen und Fahrzeuge (10×/s) vor der Wirtschaft (2×/s): nach einem Ausbau kommt die Lage,
                                  // bevor der Gast das Fahrzeug aufgestellt hat – ohne Vormerken stünde es beim Gast am Parkplatz, bis es sich bewegt.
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
      const vis = it.slot >= 0 || it.state === 'free' || it.state === 'mount' || it.state === 'display' || it.state === 'bench' || it.state === 'auto';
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
      const held = by >= 0 || by === -2 || C.state === 'truck';
      const row = [C.id, C.cid, C.sealed ? 1 : 0, C.want, JSON.stringify(C.contents || []), C.state, C.truck ?? -1, by, ...(held ? [] : poseOf({ p: wp, q: wq }))];
      const sig = row.join('|'); if (this.sent.c.get(C.id) !== sig) { this.sent.c.set(C.id, sig); if (held) row.push(...poseOf({ p: wp, q: wq })); cch.push(row); }
    }
    const cr = []; for (const id of this.sent.c.keys()) if (!cseen.has(id)) { cr.push(id); this.sent.c.delete(id); }
    if (cch.length) m.c = cch; if (cr.length) m.cr = cr;
    // Schacht, Hebel, Werkbänke
    const S = a.stations, st = { q: S.chuteQueue.map(d => d.key), dr: S.dropping ? 1 : 0, fw: S.flapWant ? 1 : 0, pf: S.padFull ? 1 : 0, au: S.chuteAuto ? 1 : 0, lh: r3(S.lever?.hold || 0),
      b: S.benches.map(b => b.asm ? [b.asm.wid, b.asm.step, (b.asm.mods || []).join('+')] : b.parts?.have.length ? { p: b.parts.wid, h: b.parts.have.slice() } : 0),
      bc: S.benches.map(b => b.cur ? [b.cur.wid, b.cur.used ? 1 : 0] : 0) };   // offenes Tablett auf der Platte
    const sts = JSON.stringify(st); if (sts !== this.sent.st) { this.sent.st = sts; m.st = st; }
    // Fahrzeuge, Paletten, Sammelkisten, Labor
    this._hostWorld(m);
    // Hände aller Spieler: {id: [Ware-Ids, Kisten-Id]}
    const hv = (list, C) => [list.map(it => it.id), C?.id ?? -1];   // Stapel zwischen den Händen: Ids, Kiste
    const h = { 0: hv(a.interact.allHand(), a.interact.carry) };
    for (const P of this.coop.players.values()) if (P.name) h[P.id] = hv(P.hand || [], P.carry);
    const hs = JSON.stringify(h); if (hs !== this.sent.h) { this.sent.h = hs; m.h = h; }
    // Figuren (bewegen sich ständig → immer)
    m.f = this.figs();
    this.coop._toAll(m);
  }
  _diff(map, key, row, out) { const sig = row.join('|'); if (map.get(key) !== sig) { map.set(key, sig); out.push(row); } }
  _hostWorld(m) {
    const a = this.app, veh = a.vehicles, tote = a.tote, lab = a.lab;
    if (veh) {
      const v = [];
      for (const V of Object.values(veh.V)) this._diff(this.sent.v, V.kind, [V.kind, r3(V.pos.x), r3(V.pos.y), r3(V.pos.z), r4(V.yaw), r3(V.h), r3(V.lift), r3(V.tilt), r3(V.handle), r3(V.steer), r3(V.roll),
        V.by ?? -1, V.mode === 'push' ? 1 : V.mode === 'drive' ? 2 : 0, V.load.map(C => C.id).join(','), V.liftT ? 1 : 0, V.carry ? 1 : 0, r3(V.v || 0)], v);
      if (v.length) m.v = v;
      const pl = [], ids = veh.pallets.map(P => P.id);
      for (const P of veh.pallets) this._diff(this.sent.pl, P.id, [P.id, ...objPose(P.obj), P.truck ?? -1, P.del ? 1 : 0], pl);
      if (pl.length) m.pl = pl;
      const pi = ids.join(','); if (pi !== this.sent.pi) { this.sent.pi = pi; m.pi = ids; for (const k of [...this.sent.pl.keys()]) if (!ids.includes(k)) this.sent.pl.delete(k); }
    }
    if (tote) {
      const tt = [];
      for (const T of tote.list) {
        const carried = T.by != null, load = carried ? T.load.filter(e => !e.fly).map(e => [e.it.id, ...e.lp.toArray().map(r4), ...e.lq.toArray().map(r4)]) : [];
        this._diff(this.sent.tt, T.i, [T.i, carried ? T.by : -1, r3(carried ? T.tilt || 0 : 0), ...(carried ? [] : objPose(T.obj)), JSON.stringify(load)], tt);
      }
      if (tt.length) m.tt = tt;
    }
    if (lab?.st.length || lab?.door.open || lab?.door.hold || this.sent.lb) { const ls = JSON.stringify(lab.coopState()); if (ls !== this.sent.lb) { this.sent.lb = ls; m.lb = JSON.parse(ls); } }
    if (a.woodcrate) { const wc = a.woodcrate.coopState(), ws = JSON.stringify(wc); if (ws !== this.sent.wc) { this.sent.wc = ws; m.wc = wc; } }   // Holzkisten (Lage, Deckel, Lkw)
    if (a.automation?.coopVis) { const av = a.automation.coopVis(), s = JSON.stringify(av); if (s !== this.sent.av) { this.sent.av = s; m.av = av; } }   // Automaten: Arme, Klappe, Blitz, Presse, Lampen, Drohnen
    if (a.cars?.list?.length) { const cr = a.cars.coopRows(), cs = JSON.stringify(cr); if (cs !== this.sent.car) { this.sent.car = cs; m.car = cr; } }   // Luxusautos (Lage, Tempo, Lenkung, Türen, Licht, Fahrer)
  }
  carrier(C) {
    if (C.onCart) return -2;   // auf der Sackkarre (Ladung kommt mit dem Fahrzeug)
    if (this.app.interact.carry === C) return 0;
    for (const P of this.coop.players.values()) if (P.carry === C) return P.id;
    return -1;
  }
  // alle Figuren des Hosts (Personal, Kundschaft, Verkäufer, Polizei) als Puppen-Zeilen
  figs() {
    const a = this.app, out = [], add = w => {
      if (!w?.obj?.parent || !w.obj.visible) return;
      let id = this.figIds.get(w); if (!id) this.figIds.set(w, id = this.figN++);
      const act = w.act, keys = (w.carry || []).map(x => x.key + (x.mods?.length ? '|' + x.mods.join('+') : '')).join(',');   // Aufsätze mitschicken (Gast zeigt sonst die nackte Waffe)
      out.push([id, w.role, r3(w.pos.x), r3(w.obj.position.y), r3(w.pos.z), r3(w.heading), r3(w.dist || 0), act?.kind || '', r3(act?.t || 0), act?.h ?? 1, w.sit ? r3(w.sit.k) : 0, w.sit ? r3(w.sit.seat) : 0, keys, w.case ? 1 : 0]);
    };
    for (const w of a.staff?.workers || []) add(w);
    for (const c of a.shop?.customers || []) add(c.w);
    if (a.shop?.clerk) add(a.shop.clerk.w);
    for (const w of a.police?.R?.cops || []) add(w);
    for (const w of a.randomEvents?.figs?.() || []) add(w);   // Figuren der Zufallsereignisse (Schwarzhändler am Lieferwagen – events.js)
    for (const w of a.guards?.figs?.() || []) add(w);   // Wachleute (guards.js, laufen nur beim Host)
    return out;
  }
  // für einen neuen Gast: alles als „geändert“ (welcome enthält den Spielstand; das hier gleicht Hände/Kisten/Stationen sofort ab)
  resetSent() { this.sent = newSent(); }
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
    if (m.a === 'hold' && P?.w) { P.hold = m.on ? String(m.spot) : null; return; }   // Packtisch: E gehalten
    if (!P?.w || !Array.isArray(m.o) || !Array.isArray(m.d)) return;
    P.mt = Number.isFinite(+m.mt) && m.mt != null ? +m.mt : undefined;
    if (!P.hand) P.hand = [];
    P.hand = P.hand.filter(it => a.items.map.get(it.id) === it && it.state === 'hand');   // Ware, die inzwischen anders verwendet wurde, fällt aus der Hand
    if (Array.isArray(m.p)) { P.tgt.p.set(+m.p[0], +m.p[1], +m.p[2]); P.tgt.y = +m.y || 0; }
    const o = new THREE.Vector3().fromArray(m.o), d = new THREE.Vector3().fromArray(m.d).normalize();
    if (o.distanceTo(P.tgt.p) > 4) return;   // Strahl muss vom Gast ausgehen
    this.asActor(P, () => {
      ia.origin = o; ia.dir = d;
      const hit = a.phys.ray(o, d, REACH + .6, RAY); ia.target = hit && hit.toi <= REACH ? hit : null; ia.far = hit;
      switch (m.a) {
        case 'primary': ia.primary(true); break;   // Mausdruck des Gasts (legt die Umgebung fürs Sammeln fest)
        case 'lhold': ia.holdStep(); break;         // LMB gehalten: Sammeln bzw. Wiederholen (alle 0,2 s vom Gast)
        case 'secondary': ia.secondary(); break;
        case 'use': ia.use(); break;
        case 'throw': ia.throwOne(); break;
        case 'put1': if (ia.hand.length) ia.placeOne(ia.hand[ia.hand.length - 1]); break;
        case 'pour': P.pour = ia.hand.length; P.pourT = 0; break;
        case 'unmod': ia.unmod(); break;
        case 'tidy': ia.tidy(); break;
        case 'key': {   // wie der Tastendruck beim Host selbst: erst Erweiterungen, dann Grundaktionen
          const c = String(m.code || ''); if (!/^(Key[A-Z]|Space)$/.test(c) || ia._hook('key', c)) break;
          if (c === 'KeyE') ia.use(); else if (c === 'KeyG') ia.throwOne(); else if (c === 'KeyQ') { P.pour = ia.hand.length; P.pourT = 0; } else if (c === 'KeyF') ia.unmod(); else if (c === 'KeyT') ia.tidy();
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
  // Fahrzeug, das ein Gast schiebt/fährt: ein Schritt mit seiner Lage bzw. seinen Tasten (vehicles.update ruft das beim Host)
  vehStep(V, dt) {
    const P = this.coop.players.get(V.by); if (!P?.w) return false;
    const veh = this.app.vehicles;
    this.asActor(P, () => { if (V.mode === 'push') veh._updatePush(V, dt); else if (V.mode === 'drive') veh._updateDrive(V, dt, P.keys || {}); }, true);
    return true;
  }
  // Gast an eine Stelle versetzen (Ausstieg aus dem Stapler)
  teleport(P, p, yaw) { P.tgt.p.copy(p); this.coop._send(P.id, { t: 'tp', p: p.toArray().map(r3), y: r3(yaw) }); }
  // hält ein Gast am Packtisch E gedrückt? (lab.update)
  holding(st) {
    if (!this.coop.host) return false;
    for (const P of this.coop.players.values()) if (P.hold === st.spot && P.w && P.w.pos.distanceTo(_v.copy(st.obj.position).setY(P.w.pos.y)) < 3.5) return true;
    return false;
  }
  // Spieler-Tausch: Hand/Kiste/Lage des Gasts einsetzen, Rückmeldungen (Meldung, Geräusch, Laptop) an ihn umleiten, danach alles zurück
  // quiet: Schritt je Bild (Fahrzeug) – Hände bleiben, wie sie sind
  asActor(P, fn, quiet = false) {
    const a = this.app, ia = a.interact, pl = a.player, ui = a.ui, au = a.audio, veh = a.vehicles, tote = a.tote;
    const keep = { hand: ia.hand, carry: ia.carry, gather: ia.gather, holdMode: ia.holdMode, target: ia.target, far: ia.far, origin: ia.origin, dir: ia.dir, pos: pl.pos, yaw: pl.yaw, slow: pl.slow, viewKind: ia.viewKind,
      push: veh?.push, drive: veh?.drive, tcarry: tote?.carry, tAt: tote?.actAt };
    const mine = (V, mode) => Object.values(veh.V).find(V => V.by === P.id && V.mode === mode) || null;
    ia.hand = quiet ? [] : P.hand || [];
    ia.carry = P.carry || null; ia.gather = P.gather || null; ia.holdMode = P.holdMode || null; pl.pos = P.tgt.p.clone(); pl.yaw = P.tgt.y; pl.slow = P.slow || 1;
    if (veh) { veh.push = mine(null, 'push'); veh.drive = mine(null, 'drive'); }
    if (tote) { tote.carry = tote.list.find(T => T.by === P.id) || null; tote.actAt = P.toteAt ?? -9; }
    ia._view = () => {}; if (a.hands) a.hands._event = () => {};
    if (ui) { ui.toast = (text, kind) => this.coop._send(P.id, { t: 'toast', text: String(text), kind }); ui.openLaptop = () => this.coop._send(P.id, { t: 'lt', tab: ui.tab }); }
    if (au) au.play = (name, o) => { this.coop._send(P.id, { t: 'sfx', name, vol: o?.vol }); };
    this.coop.acting = P;
    try { this.app.remoteActor = P; fn(); }
    catch (e) { console.error('[coop act]', e); }
    finally { this.app.remoteActor = null;
      if (!quiet) P.hand = ia.allHand(); P.carry = ia.carry; P.slow = pl.slow; P.gather = ia.gather; P.holdMode = ia.holdMode;
      if (tote) P.toteAt = tote.actAt;
      // getragene Kiste hängt an der Figur des Gasts, nicht an der Host-Kamera
      if (P.carry && P.carry.obj.parent === a.camera) { a.camera.remove(P.carry.obj); this.hold(P.w, P.carry); }
      ia.hand = keep.hand; Object.assign(ia, { carry: keep.carry, gather: keep.gather, holdMode: keep.holdMode, target: keep.target, far: keep.far, origin: keep.origin, dir: keep.dir, viewKind: keep.viewKind });
      pl.pos = keep.pos; pl.yaw = keep.yaw; pl.slow = keep.slow;
      if (veh) { veh.push = keep.push; veh.drive = keep.drive; }
      if (tote) { tote.carry = tote.list.find(T => T.by === 0) || null; tote.actAt = keep.tAt; }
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
    P.hand = []; P.carry = null; P.pour = 0; P.hold = null;
    // Fahrzeug loslassen, Sammelkiste vor ihm abstellen
    for (const V of Object.values(a.vehicles?.V || {})) if (V.by === P.id) { if (V.kind === 'jack' && V.mode === 'push') V.liftT = 0; V.v = 0; V.by = null; V.mode = null; }
    const T = a.tote?.list.find(x => x.by === P.id);
    if (T) this.asActor(P, () => { const tt = a.tote; if (T.pour) { T.pour = null; } tt.place(T, tt._dropPose(null)); });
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
      assign: (id, who) => a.coop.assign(+id, String(who || '')),   // Auftrag einem Spieler zuweisen
      evAct: (n, x) => (a.evAct ? a.evAct(String(n), x) : { ok: false }),
      consAct: (n, k) => (a.consume ? a.consume.act(String(n), String(k)) : { ok: false }),
      empAct: (n, id, v) => (a.empAct ? a.empAct(String(n), String(id ?? ''), String(v ?? '')) : { ok: false }),   // Imperium (empire.js)   // Pausen-Reiter: Lieferdienst, Nachfüllsets (consume.js)
      styleAct: (n, ...x) => (a.styleAct ? a.styleAct(String(n), ...x.map(v => v && typeof v === 'object' ? v : String(v ?? ''))) : { ok: false }),   // Gestaltung (custom.js; Name/Logo als Objekt, act prüft alles)   // Hallen-Ereignisse: Knöpfe der Pinnwand (ev_board.js)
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
      if (JSON.stringify([a.eco.S.upgrades, a.eco.S.staff, a.eco.S.hired]) !== up0) {
        a.refresh(); this.hideLocal(); this.kinAll();
        if (this.lastLb && !m.lb) a.lab?.coopApply(this.lastLb);   // Labor-Stand kam vor dem Ausbau (Stationen gab es noch nicht)
      }
    }
    if (m.st) this.applyStations(m.st);
    if (m.tt) for (const row of m.tt) if (!this.applyTote(row)) this.pend.set('t:' + row[0], row);
    if (m.i) for (const row of m.i) this.applyItem(row);
    if (m.ir) for (const id of m.ir) { const it = a.items.map.get(id); if (it) { this.mv.delete(it); a.items.remove(it); } }
    if (m.pl) for (const row of m.pl) this.applyPallet(row);
    if (m.pi) this.prunePallets(m.pi);
    if (m.v) for (const row of m.v) if (!this.applyVehicle(row)) this.pend.set('v:' + row[0], row);
    this.retryPending();
    if (m.lb) { this.lastLb = m.lb; a.lab?.coopApply(m.lb); }
    if (m.wc) a.woodcrate?.coopApply(m.wc);
    if (m.av) a.automation?.applyVis?.(m.av);
    if (m.car) a.cars?.coopApply(m.car);
    if (m.c) for (const row of m.c) this.applyCase(row);
    if (m.cr) for (const id of m.cr) { const C = a.cases.list.get(id); if (C) { this.cmv.delete(C); if (a.interact.carry === C) a.interact.carry = null; a.cases.remove(C); } }
    if (m.i || m.ir) { this.rehang(); this.app.stations.rebind?.(); }
    if (m.h) { this.hands = m.h; this.applyHands(); } else if (m.c || m.i) this.applyHands();
    if (m.f) this.applyFigs(m.f);
  }
  // nach dem Übernehmen eines Spielstands: alle freien Teile und Kisten kinematisch (nur der Host rechnet Physik)
  kinAll() {
    const a = this.app;
    for (const it of a.items.map.values()) if (it.state === 'free' && it.body) this.kin(it.body);
    for (const C of a.cases.all()) if (C.body) this.kin(C.body);
    for (const P of a.vehicles?.pallets || []) if (P.body) this.kin(P.body);
    for (const T of a.tote?.list || []) if (T.body && T.by == null) this.kin(T.body);
    a.woodcrate?.kinAll();
  }
  kin(body) { if (body) body.setBodyType(this.app.phys.R.RigidBodyType.KinematicPositionBased, true); }
  applyItem(row) {
    const a = this.app, I = a.items, [id, key, mods, s, ref] = row, pose = row.length > 5 ? row.slice(5) : null;
    const PR = this.pred.get(id); if (PR?.kind === 'pick') { PR.row = row; if (s !== 'hand') return; }   // vorhergesagt in der Hand: letzten Host-Stand merken (fürs Zurückspringen)
    let it = I.map.get(id);
    const ms = mods ? mods.split(',') : [];
    if (it && (it.key !== key || it.mods.join(',') !== mods)) { if (it.key !== key) { this.mv.delete(it); I.remove(it); it = null; } else { I.remodel(it, ms); if (it.state === 'free') this.kin(it.body); } }
    if (!it) it = I.create(key, ms, id);
    const R = ref ? JSON.parse(ref) : null, p = pose ? new THREE.Vector3(pose[0], pose[1], pose[2]) : null, q = pose ? new THREE.Quaternion(pose[3], pose[4], pose[5], pose[6]) : null;
    if (s === 'free') {
      if (it.state !== 'free' || !it.body) { I.free(it, p || it.pose.p.clone(), q || it.pose.q.clone()); this.kin(it.body); this.mv.delete(it); }
      else if (p) this.mv.set(it, { p, q });
    } else if (s === 'mount' || s === 'display' || s === 'bench') {
      if (it.state !== s || JSON.stringify(it.ref) !== ref || (p && it.pose.p.distanceTo(p) > .002)) I.fixed(it, p || it.pose.p.clone(), q || it.pose.q.clone(), s, R);
      this.mv.delete(it);
    } else if (pose) {   // sichtbar ohne Physik (Förderband, Greifer, getragene Sammelkiste …)
      if (it.state !== s || it.slot < 0) { I.show(it, p, q, s, R); this.mv.delete(it); } else if (this.toteIds.has(it.id)) { it.ref = R; this.mv.delete(it); } else this.mv.set(it, { p, q, show: true });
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
    if (by >= 0 || by === -2) { this.cmv.delete(C); C.by = by; return; }   // getragen (applyHands) bzw. auf der Sackkarre (applyVehicle)
    if (C.by != null && C.by !== -1) { C.by = -1; C.onCart = false; this.unattach(C); if (p) { C.obj.position.copy(p); C.obj.quaternion.copy(q); } if (!C.body) { K._body(C, C.obj.position.clone(), C.obj.quaternion.clone()); this.kin(C.body); } C.carried = false; }
    if (!C.body && C.state === 'world' && p) { C.obj.position.copy(p); C.obj.quaternion.copy(q); K._body(C, p, q); this.kin(C.body); }
    if (p && C.body) this.cmv.set(C, { p, q });
  }
  unattach(C) { if (C.obj.parent !== this.app.scene) { C.obj.parent?.remove(C.obj); this.app.scene.add(C.obj); } }
  // ---------- Gast: Fahrzeuge, Paletten, Sammelkisten ----------
  // vorgemerkte Zeilen anwenden, sobald es das Fahrzeug/die Sammelkiste gibt (nach dem Ausbau); neuere Zeilen ersetzen ältere
  retryPending() {
    for (const [k, row] of [...this.pend]) {
      if (k[0] === 'v' ? this.applyVehicle(row) : this.applyTote(row)) this.pend.delete(k);
    }
  }
  applyVehicle(row) {
    const a = this.app, veh = a.vehicles, [kind, x, y, z, yaw, h, lift, tilt, handle, steer, roll, by, mode, load, liftT, loaded, v] = row, V = veh?.V[kind]; if (!V) return false;
    this.pend.delete('v:' + kind);
    const T = this.vmv.get(V) || {}; T.p = new THREE.Vector3(x, y, z); T.yaw = yaw; T.h = h; T.lift = lift; this.vmv.set(V, T);
    V.tilt = tilt; V.handle = handle; V.steer = steer; V.roll = roll; V.liftT = liftT; V.loaded = !!loaded; V.v = v;
    V.by = by < 0 ? null : by; V.mode = mode === 1 ? 'push' : mode === 2 ? 'drive' : null;
    if (load !== (V.loadKey ?? '')) {   // Sackkarre: Kisten auf der Schaufel
      V.loadKey = load; const K = a.cases;
      V.load = (load ? load.split(',').map(Number) : []).map(id => K.list.get(id)).filter(Boolean);
      V.load.forEach((C, i) => {
        this.cmv.delete(C); if (C.body) { a.phys.removeBody(C.body); C.body = null; } C.carried = true; C.onCart = true; C.by = -2;
        const mk = veh._loadMark(V, i); C.obj.parent?.remove(C.obj); V.inner.add(C.obj); C.obj.position.copy(mk.p); C.obj.quaternion.copy(mk.q);
      });
      veh._rebody(V); veh._apply(V, true);
    }
    return true;
  }
  applyPallet(row) {
    const veh = this.app.vehicles; if (!veh) return;
    const [id, x, y, z, qx, qy, qz, qw, truck, del] = row, p = new THREE.Vector3(x, y, z), q = new THREE.Quaternion(qx, qy, qz, qw);
    let P = veh.pallets.find(o => o.id === id);
    if (!P) { P = veh._makePallet(p, q, id); this.kin(P.body); }
    P.del = !!del;
    if (truck >= 0) {   // auf der Pritsche (Lage relativ zum Lkw)
      const T = this.app.stations.trucks[truck]; this.pmv.delete(P);
      if (P.body) { this.app.phys.removeBody(P.body); P.body = null; }
      if (T?.obj && P.obj.parent !== T.obj) { P.obj.parent?.remove(P.obj); T.obj.add(P.obj); }
      P.truck = truck; P.obj.position.copy(p); P.obj.quaternion.copy(q); return;
    }
    if (P.truck != null || !P.body) { P.truck = null; P.obj.parent?.remove(P.obj); this.app.scene.add(P.obj); if (!P.body) { veh._palBody(P, p, q); this.kin(P.body); } P.obj.position.copy(p); P.obj.quaternion.copy(q); this.pmv.delete(P); return; }
    this.pmv.set(P, { p, q });
  }
  prunePallets(ids) {
    const veh = this.app.vehicles; if (!veh) return; const keep = new Set(ids);
    for (const P of [...veh.pallets]) if (!keep.has(P.id)) { veh._removePallet(P); veh.pallets.splice(veh.pallets.indexOf(P), 1); this.pmv.delete(P); }
  }
  applyTote(row) {
    const a = this.app, tote = a.tote; if (!tote) return false;
    const [i, by, tilt] = row, load = JSON.parse(row[row.length - 1] || '[]'), T = tote.list.find(x => x.i === i); if (!T) return false;
    this.pend.delete('t:' + i);
    if (by < 0) {
      const pose = row.slice(3, 10), p = new THREE.Vector3(pose[0], pose[1], pose[2]), q = new THREE.Quaternion(pose[3], pose[4], pose[5], pose[6]);
      if (T.by != null) {   // abgestellt
        if (tote.carry === T) { tote.carry = null; a.player.slow = 1; }
        T.by = null; T.cam = false; T.load = []; T.obj.parent?.remove(T.obj); a.scene.add(T.obj); T.obj.position.copy(p); T.obj.quaternion.copy(q);
        if (!T.body) { tote._body(T); this.kin(T.body); } this.tmv.delete(T);
      } else this.tmv.set(T, { p, q });
    } else {
      const cam = by === this.coop.myId;
      if (T.by !== by || T.cam !== cam || (!cam && !this.coop.players.get(by)?.w)) {
        if (T.body) { a.phys.removeBody(T.body); T.body = null; } this.tmv.delete(T);
        T.by = by; tote._attach(T, cam);
        if (cam) { tote.carry = T; a.player.slow = .78; } else if (tote.carry === T) { tote.carry = null; a.player.slow = 1; }
      }
      T.tiltT = tilt;
      T.load = load.map(r => ({ it: a.items.map.get(r[0]), lp: new THREE.Vector3(r[1], r[2], r[3]), lq: new THREE.Quaternion(r[4], r[5], r[6], r[7]) })).filter(e => e.it);
    }
    this.toteIds = new Set(tote.list.flatMap(X => X.by != null ? X.load.map(e => e.it.id) : []));
    return true;
  }
  applyStations(st) {
    const S = this.app.stations;
    S.chuteQueue = (st.q || []).map(key => ({ key, mods: [] })); S.dropping = !!st.dr; S.flapWant = st.fw == null ? S.dropping : !!st.fw; S.padFull = !!st.pf; S.chuteAuto = !!st.au;
    if (S.lever) { if (st.lh > S.lever.hold + .05) S.lever.hold = st.lh; S.lever.act = null; }
    (st.bc || []).forEach((c, i) => {   // offenes Tablett (nur Bild; Fächer/Schale/Leergut sind Ware mit Zustand 'bench')
      const b = S.benches[i]; if (!b) return;
      if (!c) { if (b.cur && !b.cur.used) S._closeCur(b); return; }
      if (!b.cur || b.cur.wid !== c[0]) S.openTray(b, c[0], null, true);
      if (c[1] && !b.cur.used) { b.cur.used = true; b.cur.vis.parts.visible = false; }
    });
    (st.b || []).forEach((bd, i) => {
      const b = S.benches[i]; if (!b) return;
      const pk = bd && !Array.isArray(bd) ? bd.p + ':' + bd.h.join(',') : '';   // Einzelteile auf der Ablage
      if (pk !== (b.partsSig || '')) { b.partsSig = pk; S._clearPartsVis(b); b.parts = pk ? { wid: bd.p, have: bd.h.slice() } : null; if (b.parts) S._partsVis(b); }
      if (!Array.isArray(bd)) { if (b.asm) S.finishKit(b); b.doneWid = null; return; }
      const [wid, step, mods] = bd; b.hostMods = mods ? mods.split('+') : null;   // Aufsätze, die der Host gerade anbaut (Montage-Animation beim Gast)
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
      const ia = a.interact, C = mine[1] >= 0 ? a.cases.list.get(mine[1]) : null;
      let ids = (mine[0] || []).slice();
      // Host hat's übernommen → bestätigt; sonst bis zur Antwort so zeigen, als wäre es schon passiert.
      // Host nahm/legte ein anderes Stück derselben Art (Nachbar im Haufen): gilt auch als Antwort – Vorhersage fällt weg, das Stück zurück an seinen Platz
      const n = (mine[0] || []).length;
      for (const [id, P] of [...this.pred]) {
        if (P.kind === 'pick') {
          if (ids.includes(id)) this.pred.delete(id);
          else if (n > P.base) { this.pred.delete(id); if (P.row) this.applyItem(P.row); }
          else ids.push(id);
        } else if (!ids.includes(id) || n < P.base) this.pred.delete(id); else ids = ids.filter(x => x !== id);
      }
      const hand = items(ids);
      const hk = hand.map(it => it.id).join(',');
      if (hk !== this.myHand) { this.myHand = hk; ia.hand = hand; ia.viewKind = null; ia._view(); }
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
  // ---------- Vorhersage (Gast, Leon 04.12.2026: „Sofort-Reaktion“): Aufheben/Ablegen sofort zeigen statt eine Netz-Rundreise zu warten ----------
  // Nur die häufigen, sicheren Fälle: ein Stück aufheben (passt in die Hände, keine Waffe im Anschlag, nichts getragen) und ein Stück ablegen
  // (nicht an der Werkbank – dort entscheidet der Host über Fächer/Schraubstock). Der Host bleibt maßgeblich: seine Hände bestätigen;
  // kommt in PRED_T nichts, springt es zurück (Ware wieder an den letzten Platz vom Host).
  predictPick(ia) {
    const a = this.app; if (ia.carry || a.vehicles?.drive || a.vehicles?.push || a.tote?.carry) return false;
    if (a.defense?.mir?.P?.[this.coop.myId]?.g) return false;   // Waffe im Anschlag: LMB schießt
    const it = ia.tItem(); if (!it || this.pred.has(it.id) || !['free', 'display', 'mount'].includes(it.state)) return false;
    if (it.state === 'mount' && it.ref?.bench == null) return false;
    if (ia._room(it)) return false;   // passt nicht: Host meldet es
    const row = [it.id, it.key, it.mods.join(','), it.state, it.ref ? JSON.stringify(it.ref) : '', ...poseOf(it.pose)];
    this.mv.delete(it); a.items.stash(it, 'hand'); ia._hand.push(it); ia._view(); this.myHand = null;
    this.pred.set(it.id, { kind: 'pick', t: performance.now(), row, base: this.hostCount() + this.predN('pick') });
    a.audio?.play('pick', { key: it.key }); this.mute.pick = performance.now() + this.predT(); a.events?.('pick', { key: it.key, pred: true });
    return true;
  }
  predictPut(ia) {
    const a = this.app, h = ia.handKind(); if (!h || ia.carry || a.vehicles?.drive || a.tote?.carry || ia.benchFor() || ia.tStation()?.type === 'pegwall') return false;
    if (this.pred.has(h.id)) return false;
    ia._fromHand(h); this.myHand = null;
    this.pred.set(h.id, { kind: 'put', t: performance.now(), base: this.hostCount() - this.predN('put') });
    a.audio?.play('put', { key: h.key }); this.mute.put = performance.now() + this.predT();
    return true;
  }
  predN(k) { let n = 0; for (const P of this.pred.values()) if (P.kind === k) n++; return n; }   // schnell hintereinander: jede Vorhersage zählt ab dem Stand nach den vorigen
  hostCount() { return (this.hands?.[this.coop.myId]?.[0] || []).length; }   // so viele Stücke hält man laut Host
  predT() { const rtt = this.coop.players.get(0)?.rtt || 120; return Math.min(4000, Math.max(1200, rtt * 2.5 + 500)); }
  predTick() {
    if (!this.pred.size) return; const now = performance.now(); let changed = false;
    for (const [id, P] of [...this.pred]) {
      if (now - P.t < this.predT()) continue;
      this.pred.delete(id); changed = true;
      if (P.kind === 'pick' && P.row) { const it = this.app.items.map.get(id); if (it && !(this.hands?.[this.coop.myId]?.[0] || []).includes(id)) this.applyItem(P.row); }   // Host hat nicht mitgemacht → zurück
    }
    if (changed) { this.myHand = null; this.applyHands(); if (!this.hands) { const ia = this.app.interact; ia._view(); } }
  }
  muted(name) { const u = this.mute[name]; if (u && performance.now() < u) { delete this.mute[name]; return true; } return false; }   // Geräusch vom Host zur schon gezeigten Aktion
  // Puppen für Personal/Kundschaft/Polizei des Hosts
  applyFigs(rows) {
    const a = this.app, seen = new Set();
    for (const r of rows) {
      const [id, role, x, y, z, hd, dist, ak, at, ah, sk, ss, keys, cs] = r; seen.add(id);
      let w = this.puppets.get(id);
      if (!w || w.role !== role) { if (w) removePerson(w); w = makePerson(a, role); placePerson(a, w, new THREE.Vector3(x, y, z), hd); w.obj.position.y = y; w.tgt = { p: new THREE.Vector3(x, y, z), h: hd, dist }; this.puppets.set(id, w); }
      w.tgt.p.set(x, y, z); w.tgt.h = hd; w.tgt.dist = dist;
      w.act = ak ? { kind: ak, t: at, dur: .3, h: ah } : null; w.sit = sk ? { k: sk, seat: ss } : null; w.case = cs ? {} : null;
      if (keys !== w.carryKeys) { w.carryKeys = keys; w.carry = keys ? keys.split(',').map(s => { const [k, m] = s.split('|'), mods = m ? m.split('+') : []; return { key: k, mods, K: kind(k, mods) }; }) : []; a.staff?._carryView(w); }
    }
    for (const [id, w] of this.puppets) if (!seen.has(id)) { removePerson(w); this.puppets.delete(id); }
  }
  // eigene (stillstehende) Figuren des Gasts ausblenden – die Puppen kommen vom Host
  hideLocal() {
    const a = this.app, off = w => { if (w?.obj) w.obj.visible = false; };
    for (const w of a.staff?.workers || []) off(w);
    for (const c of a.shop?.customers || []) off(c.w);
    off(a.shop?.clerk?.w); for (const w of a.police?.R?.cops || []) off(w); for (const w of a.randomEvents?.figs?.() || []) off(w);   // events.js
    a.guards?.clear?.();   // Wachleute laufen nur beim Host; der Gast sieht sie als Puppen (figs)
  }
  // pro Bild beim Gast: Ware/Kisten/Puppen weich nachführen, Uhr weiterlaufen lassen
  guestFrame(dt) {
    const a = this.app, k = 1 - Math.exp(-dt * 16);
    this.predTick();
    if (!a.paused && a.eco) a.eco.S.time += dt;
    // Lkw-Bordwände: vehicles.update läuft beim Gast nicht (GUEST_SKIP) – Klappe samt Kollision hier mitführen (Phase aus eco.S vom Host).
    // Vorher blieb die Klappe beim Gast stehen: offene Rampe nicht begehbar, unsichtbare Wand am Heck, Aufheben neben dem Lkw scheiterte beim Host
    if (!a.paused) a.vehicles?._gates?.(dt);
    if ((this.tkT = (this.tkT || 0) - dt) < 0) { this.tkT = .5; try { a.vehicles?._checkTrucks?.(); } catch (e) { console.warn('[coop trucks]', e); } }   // Lkw-Modell nach Ausbau (schwer/gepanzert) wie beim Host tauschen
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
    // Fahrzeuge, Paletten, Sammelkisten weich nachführen
    const veh = a.vehicles;
    for (const [V, T] of this.vmv) {
      const own = V.by === this.coop.myId && V.mode === 'push', far = V.pos.distanceTo(T.p) > (own ? 1.2 : 3);   // eigene Karre: rechnet der Gast selbst voraus (ownVehicle)
      if (far) { V.pos.copy(T.p); V.yaw = T.yaw; } else if (!own) { V.pos.lerp(T.p, k); V.yaw += wrap(T.yaw - V.yaw) * k; }
      V.h += (T.h - V.h) * k; V.lift += (T.lift - V.lift) * k;
      veh._apply(V); veh._animate(V, 0); V.carrier.position.y = veh._off(V);
    }
    for (const [P, T] of this.pmv) {
      if (!P.body) { this.pmv.delete(P); continue; }
      const far = P.obj.position.distanceTo(T.p) > 2, p = far ? T.p : _v.copy(P.obj.position).lerp(T.p, k), q = far ? T.q : _q.copy(P.obj.quaternion).slerp(T.q, k);
      P.body.setNextKinematicTranslation(p); P.body.setNextKinematicRotation(q); P.obj.position.copy(p); P.obj.quaternion.copy(q);
      if (P.obj.position.distanceTo(T.p) < .0005) this.pmv.delete(P);
    }
    for (const [T, X] of this.tmv) {
      if (!T.body || T.by != null) { this.tmv.delete(T); continue; }
      const far = T.obj.position.distanceTo(X.p) > 2, p = far ? X.p : _v.copy(T.obj.position).lerp(X.p, k), q = far ? X.q : _q.copy(T.obj.quaternion).slerp(X.q, k);
      T.body.setNextKinematicTranslation(p); T.body.setNextKinematicRotation(q); T.obj.position.copy(p); T.obj.quaternion.copy(q);
      if (T.obj.position.distanceTo(X.p) < .0005) this.tmv.delete(T);
    }
    for (const T of a.tote?.list || []) if (T.by != null) { const tl = T.tilt ?? 0; a.tote._carryPose(T, tl + ((T.tiltT ?? 0) - tl) * k); a.tote._syncLoad(T); }
    if (veh) this.ownVehicle(dt);
    if (!a.paused) { a.lab?.update(dt, true); this.packHold(); }
    if ((this.hideT = (this.hideT || 0) + dt) > 1) { this.hideT = 0; this.hideLocal(); }
  }
  // eigener Stapler/eigenes Schiebefahrzeug (Zustand vom Host): Sitz-Kamera, Körper aus, Hände weg, langsamer schieben
  ownVehicle(dt) {
    const a = this.app, veh = a.vehicles, me = this.coop.myId, pl = a.player, ia = a.interact;
    const D = Object.values(veh.V).find(V => V.by === me && V.mode === 'drive') || null, Pu = Object.values(veh.V).find(V => V.by === me && V.mode === 'push') || null;
    if (D !== veh.drive) {
      if (veh.drive && !D) { veh.drive = null; pl.ride = null; a.phys.pCol.setEnabled(true); ia.view.visible = true; pl.spawn(pl.pos.clone(), pl.yaw); }
      if (D) { veh.drive = D; D.look = 0; pl.yaw = D.yaw; D.lastYaw = pl.yaw; pl.pitch = -.12; pl.ride = () => {}; a.phys.pCol.setEnabled(false); ia.view.visible = false; }
    }
    if (D) { veh._driveCam(D); a.audio?.hum?.('forklift_engine', .55 + Math.abs(D.v) / 5, .85 + Math.abs(D.v) / 3.5); }
    if (Pu !== veh.push) { veh.push = Pu; ia.view.visible = !Pu && !D; if (!Pu) pl.slow = 1; }
    if (Pu) { veh._updatePush(Pu, dt); pl.slow = Pu.load.length || Pu.loaded ? Pu.S.slowL : Pu.S.slow; }   // Karre läuft ohne Verzögerung mit (der Host rechnet dasselbe nach)
  }
  // Packtisch: E gehalten und darauf geschaut → dem Host melden
  packHold() {
    const L = this.app.lab; if (!L) return;
    const o = this.app.interact.target?.owner, st = o && L.st.includes(o) && o.type === 'packtable' ? o : null;
    const want = L.eHeld && st && L.ready(st) ? st.spot : null;
    if (want !== (this.holdSent ?? null)) { this.holdSent = want; this.coop._send(0, { t: 'a', a: 'hold', on: !!want, spot: want }); }
  }

  // ---------- Gast: eigene Welt-Simulation abschalten / wieder an ----------
  patchGuest() {
    const a = this.app, S = a.stations, K = a.cases;
    if (this.patched) return; this.patched = true;
    S._updateChute = dt => { const want = S.flapWant ? 1 : 0; S.flap += (want - S.flap) * Math.min(1, dt * 6); const fl = S.chute?.parts?.flap; if (fl) fl.quaternion.copy(fl.userData.rest).multiply(_q.setFromAxisAngle(new THREE.Vector3(1, 0, 0), -S.flap * (S._chuteFrame?.()?.open ?? 1.2))); };   // Klappe wie beim Host (fw), Ware kommt vom Host
    S.releaseChute = () => false;
    S.finishKit = b => { if (b.asm?.grp) a.scene.remove(b.asm.grp); b.doneWid = b.asm?.wid; b.asm = null; };   // fertige Waffe kommt als Ware vom Host
    S._retireCur = b => S._closeCur(b); S._nextTray = () => false; S._planMods = b => { if (!b.asm || b.asm.mods) return; b.asm.mods = []; for (const mid of b.hostMods || []) if (MODS[mid]) S._modStep(b, mid, null); };   // Leergut und Nachrücken macht der Host; Aufsätze nur als Animation
    K._autoTidy = () => {};
    if (a.vehicles) a.vehicles._defaultPallets = () => {};   // Paletten kommen vom Host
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
    delete S._updateChute; delete S.releaseChute; delete S.finishKit; delete S._retireCur; delete S._nextTray; delete S._planMods; delete K._autoTidy; if (a.vehicles) delete a.vehicles._defaultPallets;
    // eigener Stapler/Karre/Sammelkiste: loslassen (die Welt bleibt als Kopie stehen)
    const veh = a.vehicles, pl = a.player;
    if (veh?.drive) { veh.drive = null; pl.ride = null; a.phys.pCol.setEnabled(true); pl.spawn(pl.pos.clone(), pl.yaw); }
    if (veh) { veh.push = null; for (const V of Object.values(veh.V)) { V.by = null; V.mode = null; } }
    if (a.interact) a.interact.view.visible = true; pl.slow = 1;
    this.vmv.clear(); this.pmv.clear(); this.tmv.clear(); this.toteIds.clear(); this.pend.clear(); this.holdSent = null;
    Object.assign(a, this.saved || {});
    for (const w of this.puppets.values()) removePerson(w); this.puppets.clear(); this.mv.clear(); this.cmv.clear(); this.hands = null; this.myHand = null;
    for (const [, r] of this.rpcWait) r({ ok: false, err: 'x' }); this.rpcWait.clear();
  }
  // Gast: neue Welt (Beitritt, Host lädt anderen Stand) – alte Fahrzeuge/Paletten/Kisten sind weg
  resetGuest() { this.pred.clear(); this.pend.clear(); this.lastLb = null; this.mv.clear(); this.cmv.clear(); this.vmv.clear(); this.pmv.clear(); this.tmv.clear(); this.toteIds.clear(); this.hands = null; this.myHand = null; }
  // Gast: Koop-Kopie – der gespiegelte Stand als eigener Spielstand (Ware/Kisten der anderen liegen vor ihnen, man selbst behält, was man hält)
  copySnapshot() {
    const a = this.app; let d;
    try { d = JSON.parse(JSON.stringify(a.snapshot())); } catch (e) { console.error('[coop copy]', e); return null; }
    const mine = new Set(a.interact.allHand().map(it => it.id)), H = this.hands || {}, me = a.player.pos;
    const holder = id => { for (const [pid, h] of Object.entries(H)) if (+pid !== this.coop.myId && (h[0] || []).includes(id)) return this.coop.players.get(+pid)?.w; return null; };
    for (const s of d.items || []) {
      if (s.s !== 'hand' || mine.has(s.id)) continue;
      const w = holder(s.id), p = w ? w.pos : me, f = w ? new THREE.Vector3(Math.sin(w.heading), 0, Math.cos(w.heading)) : new THREE.Vector3();
      s.s = 'free'; s.ref = null; s.p = [r3(p.x + f.x * .7), r3(p.y + .3), r3(p.z + f.z * .7)]; s.q = [0, 0, 0, 1];
    }
    for (const c of d.cases || []) {
      const C = a.cases.list.get(c.id); if (!c.carried || !C || C === a.interact.carry || C.onCart) continue;
      const wp = C.obj.getWorldPosition(new THREE.Vector3()), w = this.coop.players.get(C.by)?.w;
      c.carried = false; c.p = [r3(wp.x), r3(w ? w.pos.y + .05 : wp.y), r3(wp.z)]; c.q = [0, 0, 0, 1];
    }
    if (d.mods?.coop) d.mods.coop = { players: {} };
    d.at = Date.now(); d.coopCopy = this.coop.code || true;
    return d;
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
    const M = a.lab?.mini;
    this.coop._send(0, { t: 'a', a: act, code, o: ia.origin.toArray().map(r4), d: ia.dir.toArray().map(r4), p: pl.pos.toArray().map(r3), y: r3(pl.yaw), ...(M ? { mt: r3(M.t) } : {}) });
  }
}
