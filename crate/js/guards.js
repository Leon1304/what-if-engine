// Wachleute als Figuren (EMPIRE.md Phase 3, Leon 04.12.2026): je eingestelltem Wachmann (empire.S.guards, nur mit Ausbau „guardhouse“)
// eine Figur aus people.glb (f_guard_0..2: Uniform, Weste SECURITY, Funkgerät, Holster).
// Ablauf (nur Host; Koop-Gast sieht Puppen über coopsync.figs, Schüsse über defense.fxq):
//   Tag (6–20 Uhr):  Wachmann 1 am Posten vor dem Wachhaus (estate.guardPost(), Marke spot_guard_post), 2 am Hoftor, 3 im Nordhof
//                    bzw. mit Grundstück Süd am Tor zum Grundstück; schauen sich langsam um.
//   Nacht:           Streife über feste Wegpunkte (Hof, mit lot_south auch Grundstück Süd: Tor, Garage, Lounge), versetzt je Wachmann,
//                    an jedem Punkt kurz umschauen. Wege über ein eigenes Laufraster (GuardNav: Hof + Grundstück, Hallen gesperrt,
//                    Lkw-Buchten teuer) aus der festen Kollision → nie durch Wände, Zäune, Gebäude. Lkw, Stapler, Autos und der Spieler
//                    direkt voraus → stehen bleiben (nie rückwärts), nach 2,5 s neuen Weg/nächsten Punkt.
//   Einbruch (burglars aktiv): zum aufgehebelten Rolltor (vor dem Tor in Deckung), dann zu den Einbrechern (in der Halle über das
//                    Personal-Laufnetz staff.nav); Sichtlinie (Strahl gegen feste Welt + Lkw) → stehen, zielen, schießen mit EMP_GUARDS
//                    (dmg, rof, acc; Kopftreffer ×1,5) über burglars.ray/damage; Mündungsfeuer, Leuchtspur, Knall, Koop über defense.fxq.
//                    Einbrecher schießen zurück (burglars._players nimmt Wachleute als Ziel): Weste fängt 40 % ab, bei 0 LP geht der
//                    Wachmann verletzt in die Hocke und kämpft nicht mehr; nach dem Einbruch ist er wieder auf den Beinen (kein Tod, kein Körper –
//                    Wachleute sind Personal mit Lohn, ein Verlust wäre ohne Spielstand-Teil nicht sauber zu führen).
//   E am Wachmann: kurzer Satz (Tag/Nacht/Einbruch, DE + EN), er dreht sich zum Spieler.
// Kein Spielstand: Figuren sind eine Funktion von Imperiums-Zustand, Ausbauten und Uhrzeit (nach dem Laden stehen sie gleich am Soll-Ort).
// Schnittstelle: app.guards.state() (Tests) · figs() (Koop) · targets() (burglars) · hurt(g, dmg, from) · list
import * as THREE from 'three';
import * as A from './assets.js';
import { G } from './physics.js';
import { Nav } from './nav.js';
import { EMP_GUARDS, hourAt } from './data.js';
import { makePerson, placePerson, removePerson, walk, stepPerson, face } from './people.js';

const LOS = ((0xffff) << 16) | (G.STATIC | G.TRUCK), WORLD = ((0xffff) << 16) | G.STATIC, TRUCKQ = ((0xffff) << 16) | G.TRUCK;
const UP = new THREE.Vector3(0, 1, 0), CELL = .4, RC = .3;
const HALL = { x0: -36.7, x1: 16.4, z0: -12.5, z1: 11.0 };        // Hallen 1 + 2 (Streife nie hinein)
const TRUCKZ = { x0: 16.4, x1: 27.8, z0: -7.8, z1: 7.8 };         // Lkw-Buchten: Wege meiden die Fläche
const DOCK = { x0: 16.0, x1: 33.0, z0: -10.5, z1: 10.5 };         // Bereich, der neu gerastert wird, wenn ein Lkw an-/abdockt
const POST0 = [37.0, -10.6];                                         // Ersatz, falls estate.glb fehlt
// Wegpunkte (x, z); Grundstück Süd nur mit lot_south
const WP = { sw: [25.0, -10.2], gate: [39.2, -7.2], ne: [40.4, 9.0], n: [31.0, 9.6],
  gy: [19.0, 15.6], gl: [14.4, 15.6], gar: [9.6, 22.2], le: [-4.0, 18.6], lw: [-22.0, 18.6] };
const ROUTE = ['post', 'sw', 'gate', 'ne', 'n', 'ne', 'gate'];
const ROUTE_LOT = ['post', 'sw', 'gate', 'ne', 'n', 'gy', 'gl', 'gar', 'le', 'lw', 'le', 'gar', 'gl', 'gy', 'n', 'ne', 'gate'];
const DAY = [null, 'gate', 'n'];                                    // Tagsüber: 0 Posten, 1 Hoftor, 2 Nordhof (mit Grundstück: 'gy')
const NAMES = ['Brandt', 'Okafor', 'Rossi'];
const HP = 100, VEST = .4, NIGHT = [20, 6], SIGHT = 24;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _e = new THREE.Euler();
const inHall = p => p.x > HALL.x0 && p.x < HALL.x1 && p.z > HALL.z0 && p.z < HALL.z1;
const V2 = a => new THREE.Vector3(a[0], 0, a[1]);

// Laufraster der Wachleute: Hof (+ Grundstück Süd). Freiraum wie nav.js (Quader 0,2–1,7 m gegen feste Kollision); Hallentüren, Labortür und
// die automatischen Tore/Türen des Grundstücks (estdoor, außer dem abgeschlossenen Tor) zählen nicht als Wand – sie öffnen für Wachleute.
class GuardNav extends Nav {
  // frei = keine feste Kollision und kein im Dock stehender Lkw (kinematisch, Gruppe TRUCK; fahrende Lkw/Stapler regelt _blocked)
  free(p, r = .25) {
    const ph = this.app.phys, own = ph.owner, E = this.app.estate; let hit = false;
    ph.world.intersectionsWithShape({ x: p.x, y: .95, z: p.z }, { x: 0, y: 0, z: 0, w: 1 }, this._shape(r), () => { hit = true; return false; }, undefined, WORLD | G.TRUCK, undefined, undefined,
      c => { const o = own.get(c.handle); if (o && (o.type === 'labdoor' || o.type === 'halldoor' || (o.type === 'estdoor' && this._inGap(p, o.est, E)))) return false;
        return o?.type === 'truck' || (o?.type === 'car' && o.C?.rest) || c.parent()?.isFixed?.() !== false; });   // geparkte Luxusautos (cars.js) wie Wände
    return !hit;
  }
  // Punkt in der Öffnung eines (nicht abgeschlossenen) Tors/einer Tür des Grundstücks? Nur dort zählt das Blatt nicht als Wand –
  // daneben (aufgeschobenes Schiebetor, offener Glasflügel) bleibt es Hindernis.
  _inGap(p, D, E) { return !!D && !E?.locked?.(D) && Math.hypot(p.x - D.mid.x, p.z - D.mid.z) < (D.half ?? 1) - .3; }
  _sync() { const pw = this.app.phys.world, ts = pw.timestep; pw.timestep = 1e-6; pw.step(); pw.timestep = ts; }   // Broad-Phase sieht frisch geschaltete Kollision
  build() {
    const lot = !!this.app.eco?.has?.('lot_south'); this.version++; this._sync();
    this.nodes = [];
    const x0 = lot ? -37.2 : 16.0, x1 = 44.8, z0 = -17.6, z1 = lot ? 37.2 : 19.6, nx = Math.ceil((x1 - x0) / CELL), nz = Math.ceil((z1 - z0) / CELL);
    this.grid = { x0, z0, nx, nz, s: new Uint8Array(nx * nz), near: new Uint8Array(nx * nz) }; this.lot = lot;
    this._fill(0, nx, 0, nz);
  }
  // nur die Lkw-Buchten neu (Lkw kommt/fährt): wenige Millisekunden statt ganzem Raster
  patchDock() {
    const g = this.grid; if (!g) return; this.version++; this._sync();
    const ix = x => clamp(Math.floor((x - g.x0) / CELL), 0, g.nx), iz = z => clamp(Math.floor((z - g.z0) / CELL), 0, g.nz);
    this._fill(ix(DOCK.x0), ix(DOCK.x1), iz(DOCK.z0), iz(DOCK.z1));
  }
  // Rechtecke [x0, x1, z0, z1] neu rastern (geparkte Luxusautos: ab-/umgeparkt)
  patchRects(rects) {
    const g = this.grid; if (!g || !rects.length) return; this.version++; this._sync();
    const ix = x => clamp(Math.floor((x - g.x0) / CELL), 0, g.nx), iz = z => clamp(Math.floor((z - g.z0) / CELL), 0, g.nz);
    for (const [x0, x1, z0, z1] of rects) this._fill(ix(x0 - 1), ix(x1 + 1) + 1, iz(z0 - 1), iz(z1 + 1) + 1);
  }
  _fill(ax, bx, az, bz) {
    const { x0, z0, nx, nz, s, near } = this.grid, p = new THREE.Vector3();
    for (let iz = az; iz < bz; iz++) for (let ix = ax; ix < bx; ix++) { p.set(x0 + (ix + .5) * CELL, 0, z0 + (iz + .5) * CELL); s[ix + iz * nx] = !inHall(p) && this.free(p, RC) ? 1 : 0; }
    for (let iz = Math.max(0, az - 1); iz < Math.min(nz, bz + 1); iz++) for (let ix = Math.max(0, ax - 1); ix < Math.min(nx, bx + 1); ix++) {
      const c = ix + iz * nx; near[c] = 0; if (!s[c]) continue;
      const x = x0 + (ix + .5) * CELL, z = z0 + (iz + .5) * CELL;
      let k = x > TRUCKZ.x0 && x < TRUCKZ.x1 && z > TRUCKZ.z0 && z < TRUCKZ.z1 ? 1 : 0;
      for (let dz = -1; dz <= 1 && !k; dz++) for (let dx = -1; dx <= 1; dx++) { const a = ix + dx, b = iz + dz; if (a < 0 || b < 0 || a >= nx || b >= nz || !s[a + b * nx]) { k = 1; break; } }
      near[c] = k;
    }
  }
}

export class Guards {
  constructor() { this.name = 'guards'; this.list = []; this.nav = null; this.key = null; this.route = []; this.spots = {}; this.shots = 0; this.hits = 0; this.taken = 0; }
  init(app) {
    this.app = app; app.guards = this;
    // Gespräch (E): vor dem Koop-Haken, damit der Gast es lokal an den Puppen sieht
    app.hooks.unshift({ owner: 'guards', use: ia => this._use(ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.estate?.addOpener?.(() => this.list.map(g => g.w.pos));   // Tor/Türen des Grundstücks öffnen für Wachleute
    app.on?.((n) => { if (n === 'newGame' || n === 'loaded') this.key = null; });
  }
  // ---------- Soll-Zustand ----------
  want() { const eco = this.app.eco; if (!eco?.has?.('guardhouse')) return 0; return clamp(this.app.empire?.S?.guards | 0, 0, EMP_GUARDS.max); }
  night(t = this.app.eco?.S.time) { const h = hourAt(t); return h >= NIGHT[0] || h < NIGHT[1]; }
  post() { const P = this.app.estate?.guardPost?.(); if (P) { const f = new THREE.Vector3(0, 0, 1).applyQuaternion(P.q); return { p: P.p.clone().setY(0), h: Math.atan2(f.x, f.z) }; } return { p: V2(POST0), h: -Math.PI / 2 }; }
  // Raster + Wegpunkte neu, wenn sich Ausbauten ändern (Grundstück, Wachhaus, Garage, Lounge, Halle 2)
  _plan() {
    // + feste Hindernisse, die zur Laufzeit kommen/gehen: Schwarzmarkt-Lieferwagen geparkt (events.js), Firmenschild-Pylon (brand.js)
    const app = this.app, eco = app.eco, van = app.randomEvents?.V?.van, vp = van?.cols ? van.obj.position : null;
    const k = ['lot_south', 'guardhouse', 'garage3', 'lounge', 'hall2'].map(id => eco?.has?.(id) ? 1 : 0).join('') + (vp ? `v${Math.round(vp.x)},${Math.round(vp.z)}` : '') + (app.custom?.signs?.on ? 's' : '');
    if (k === this.key && this.nav) return; this.key = k; this.dockSig = null; this.carSig = null; this.carRects = [];
    this.nav ||= new GuardNav(this.app); this.nav.build();
    const N = this.nav, post = this.post(), sp = { post: N.nearFree(post.p, .3, 1.2) || post.p.clone() };
    for (const [n, a] of Object.entries(WP)) { if (!N.lot && WP_LOT.has(n)) continue; const q = N.nearFree(V2(a), .34, 1.8); if (q) sp[n] = q; }
    // nur erreichbare Punkte (Weg vom Posten)
    for (const n of Object.keys(sp)) if (n !== 'post' && !N.path(sp.post, sp[n])?.length) delete sp[n];
    this.spots = sp;
    this.route = (N.lot ? ROUTE_LOT : ROUTE).filter(n => sp[n]);
    for (const g of this.list) { g.w.path = null; g.at = true; g.goalName = null; g.waitT = .3; g.replanT = 0; }   // neu planen (Tag: Platz, Nacht: nächster Punkt)
  }
  // Lkw im Dock angekommen/abgefahren → Buchten neu rastern, laufende Wege neu planen
  _dock() {
    // nur stehende Lkw im Dock (fahrende regelt _blocked); Wechsel selten → Nachrastern billig
    const sig = (this.app.stations?.trucks || []).map(T => T.obj && T.body && T.home && T.obj.position.distanceTo(T.home.p) < .5 ? 'd' : '-').join('');
    if (sig === this.dockSig) return; const first = this.dockSig == null; this.dockSig = sig; if (first || !this.nav?.grid) return;
    this.nav.patchDock();
    for (const g of this.list) if (g.w.path && g.goal) { g.replanT = 0; this._go(g, g.goal, g.w.speed); }
  }
  // Luxusautos ab-/umgeparkt (cars.navRects) → nur diese Flächen neu rastern, laufende Wege neu planen
  _cars() {
    const r = this.app.cars?.navRects?.() || [], sig = JSON.stringify(r);
    if (sig === this.carSig) return; const old = this.carRects || []; this.carSig = sig; this.carRects = r;
    if (!this.nav?.grid) return;
    this.nav.patchRects([...old, ...r]);
    for (const g of this.list) if (g.w.path && g.goal) { g.replanT = 0; this._go(g, g.goal, g.w.speed); }
  }
  _daySpot(i) { if (i === 0) return 'post'; const n = i === 2 && this.nav?.lot && this.spots.gy ? 'gy' : DAY[i]; return this.spots[n] ? n : 'post'; }
  // ---------- Figuren ----------
  _spawn(i) {
    const app = this.app, role = 'guard_' + i, w = makePerson(app, role, 1.45);
    const night = this.night(), L = this.route.length;
    const wp = night && L ? Math.floor(i * L / Math.max(1, this.want())) % L : 0;
    const n = night && L ? this.route[wp] : this._daySpot(i), p = (this.spots[n] || this.post().p).clone();
    if (i && n === 'post') p.x -= 1.1 * i;   // ohne weitere Punkte: neben dem Posten
    placePerson(app, w, p, n === 'post' ? this.post().h : 0);
    const gun = A.kindMesh(A.kind('w:vexp9', [])); gun.rotation.set(0, -Math.PI / 2, 0); gun.position.set(0, -.04, .05); gun.visible = false;
    (w.marks?.m_hand_r || w.parts.forearm_r)?.add(gun);
    const g = { i, role, w, gun, hp: HP, st: 'duty', wp, goalName: n, at: true, waitT: 1 + i, blockT: 0, losT: 0, seen: null, shootT: .6 + i * .3, hurtT: -9, aimT: 0, replanT: 0, talkT: 0, talkP: null };
    this.list.push(g); return g;
  }
  _despawn(g) { removePerson(g.w); this.list = this.list.filter(x => x !== g); }
  clear() { for (const g of this.list) removePerson(g.w); this.list = []; this.key = null; }
  refresh() { this.key = null; }
  figs() { return this.list.map(g => g.w); }
  // Ziele für die Einbrecher (burglars._players): stehende Wachleute
  targets() { return this.list.filter(g => g.st !== 'hurt').map(g => ({ aid: -1, p: g.w.pos, moving: (g.w.speedNow || 0) > .3, guard: g })); }
  // ---------- Wege ----------
  _route(a, b, skip = 0) {
    const N = this.nav, R = this.app.burglars?.R, sn = this.app.staff?.nav, aIn = inHall(a), bIn = inHall(b);
    if (!aIn && !bIn) return N.path(a, b);
    if (aIn && bIn) return sn?.path?.(a, b) || null;
    // Übergang Hof ↔ Halle: durch das aufgehebelte Rolltor (Einbruch), sonst/falls dort ein Lkw steht durch die Hoftür
    const vias = [], yard = this.app.hallDoor?.door?.('door_yard');
    if (R && R.T?.open > .5) vias.push([R.outP.clone(), R.inP.clone()]);
    vias.push(yard ? [yard.mid.clone().add(new THREE.Vector3(1.4, 0, 0)), yard.mid.clone().add(new THREE.Vector3(-1.2, 0, 0))] : [new THREE.Vector3(17.6, 0, -10.3), new THREE.Vector3(15.0, 0, -10.3)]);
    for (let k = 0; k < skip % vias.length; k++) vias.push(vias.shift());   // nach Hänger: anderen Eingang zuerst
    for (const [out, inn] of vias) {
      const o = N.nearFree(out, .3, 1.2) || out;
      if (!aIn) { const p1 = N.path(a, o), p2 = sn?.path?.(inn, b); if (p1 && p2) return [...p1, inn, ...p2]; }
      else { const p1 = sn?.path?.(a, inn), p2 = N.path(o, b); if (p1 && p2) return [...p1, o, ...p2]; }
    }
    return null;
  }
  _go(g, p, speed) {
    const path = this._route(g.w.pos, p, g.st === 'fight' ? g.viaSkip || 0 : 0); g.w.speed = speed; g.goal = p.clone();
    if (path?.length) { walk(g.w, path); g.at = false; return true; }
    g.w.path = null; g.at = true; return false;
  }
  // etwas direkt voraus (Lkw, Stapler, Auto, Spieler)? → stehen bleiben statt hindurch
  _blocked(g) {   // Grund ('player', 'coop', 'car', 'guard', 'truck', 'door') oder false
    const w = g.w; if (!w.path) return false;
    const ax = w.pos.x + Math.sin(w.heading) * .75, az = w.pos.z + Math.cos(w.heading) * .75, app = this.app;
    if (Math.hypot(app.player.pos.x - ax, app.player.pos.z - az) < .55) return 'player';
    for (const P of app.coop?.players?.values?.() || []) if (P.w?.pos && Math.hypot(P.w.pos.x - ax, P.w.pos.z - az) < .55) return 'coop';
    if (app.cars?.blocks?.(ax, az, .3)) return 'car';   // Luxusauto (Umriss, fahrend + Bereich voraus)
    for (const o of this.list) if (o !== g && Math.hypot(o.w.pos.x - ax, o.w.pos.z - az) < .45 && o.at) return 'guard';
    if (app.phys.inBox({ x: ax, y: 1.0, z: az }, { x: .28, y: .7, z: .28 }, { x: 0, y: 0, z: 0, w: 1 }, TRUCKQ).some(o => o.type === 'truck' || o.type === 'vehicle')) return 'truck';
    // Tor/Tür (Grundstück, Hallentür) noch nicht offen → warten, bis sie aufgefahren ist
    // (zwei Proben dicht vor dem Körper: auch wenn er erst kurz vor dem Tor einbiegt)
    for (const k of [.38, .8]) { const bx = w.pos.x + Math.sin(w.heading) * k, bz = w.pos.z + Math.cos(w.heading) * k;
      if (app.phys.inBox({ x: bx, y: 1.0, z: bz }, { x: .3, y: .7, z: .3 }, { x: 0, y: 0, z: 0, w: 1 }, WORLD).some(o => (o.type === 'estdoor' && o.est?.v < .97) || (o.type === 'halldoor' && this._hdShut(o.door)))) return 'door'; }
    return false;
  }
  _hdShut(name) { const D = this.app.hallDoor?.door?.(name); return !!D && Math.abs(D.ang) < Math.abs(D.max) * .9; }
  // ---------- pro Schritt ----------
  update(dt) {
    const app = this.app; if (!app.eco) return;
    if (app.coop?.guest) { if (this.list.length) this.clear(); return; }
    const n = this.want();
    if (n) { this._plan(); this._dock(); this._cars(); }
    while (this.list.length > n) this._despawn(this.list[this.list.length - 1]);
    for (let i = 0; i < n; i++) if (!this.list.some(g => g.i === i)) this._spawn(i);
    if (!n) return;
    const B = app.burglars, R = B?.R || null, raid = !!R, night = this.night();
    for (const g of this.list) {
      const w = g.w; g.talkT = Math.max(0, g.talkT - dt);
      if (g.st === 'hurt') {   // verletzt: in der Hocke, bis der Einbruch vorbei ist
        w.path = null; w.act = { kind: 'bend', t: 1, dur: 1e9, h: .45 }; g.gun.visible = false;
        if (!raid) { g.st = 'duty'; g.hp = HP; w.act = null; g.goalName = null; g.at = true; }
        stepPerson(app, w, dt); continue;
      }
      if (raid) this._fight(g, R, dt); else this._duty(g, night, dt);
      stepPerson(app, w, dt, () => { const b = this._blocked(g); g.why = b || null; if (b) g.blockT += dt; else g.blockT = 0; return !!b; });
      if (g.blockT > 2.5) { g.blockT = 0; g.replanT = 0; if (!raid) this._next(g, night); else if (g.goal) this._go(g, g.goal, w.speed); }
      if (w.arrived && !g.at) g.at = true;
      // Pose: Zielen (rechter Arm vor), kurzer Ruck bei Treffer
      if (g.aimT > 0 || g.seen || (g.st === 'fight' && !w.path)) { g.aimT = Math.max(0, g.aimT - dt);   // im Einsatz im Stand: Waffe oben
        w.parts.arm_r?.quaternion.copy(w.parts.arm_r.userData.rest).multiply(_q.setFromEuler(_e.set(-1.45, 0, -.1)));
        w.parts.forearm_r?.quaternion.copy(w.parts.forearm_r.userData.rest).multiply(_q.setFromEuler(_e.set(-.05, 0, 0))); }
      if (app.time - g.hurtT < .35) { const k = Math.sin((app.time - g.hurtT) / .35 * Math.PI); w.parts.torso?.quaternion.multiply(_q.setFromEuler(_e.set(-.3 * k, .2 * k, 0))); }
    }
  }
  // Dienst: Tag am Platz, nachts Streife
  _duty(g, night, dt) {
    const w = g.w; g.seen = null; g.gun.visible = false; w.speed = 1.45;
    if (g.st !== 'duty') { g.st = 'duty'; g.goalName = null; g.viaSkip = 0; g.progP = null; }
    const want = night && this.route.length ? null : this._daySpot(g.i);
    if (want) {   // Tag: an den Platz, dort umschauen
      if (g.goalName !== want || g.mode !== 'day') { g.mode = 'day'; g.goalName = want; const p = this._standAt(g, want); if (p.distanceTo(w.pos) > .3) this._go(g, p, 1.45); else { w.path = null; g.at = true; } }
      if (g.at && !w.path) this._look(g, dt, want === 'post' && g.i === 0 ? this.post().h : null);
      return;
    }
    if (g.mode !== 'night') { g.mode = 'night'; g.goalName = null; g.at = true; g.waitT = .2; g.wp = this._nearestWp(g); }
    if (g.at && !w.path) {
      g.waitT -= dt; this._look(g, dt, null);
      if (g.waitT <= 0) this._next(g, night);
    }
  }
  _standAt(g, name) { const p = (this.spots[name] || this.post().p).clone(); if (name === 'post' && g.i) p.x -= 1.1 * g.i; return this.nav?.nearFree(p, .3, 1.2) || p; }
  _nearestWp(g) { let best = 0, bd = 1e9; this.route.forEach((n, k) => { const d = this.spots[n].distanceTo(g.w.pos); if (d < bd) { bd = d; best = k; } }); return best; }
  _next(g, night) {
    if (!night || !this.route.length) { g.goalName = null; return; }
    const L = this.route.length;
    for (let tries = 0; tries < L; tries++) {
      g.wp = (g.wp + 1) % L; const n = this.route[g.wp], p = this.spots[n];
      if (p.distanceTo(g.w.pos) < .4) continue;
      if (this._go(g, p, 1.45)) { g.goalName = n; g.waitT = 1.6 + ((g.i * 7 + g.wp * 3) % 5) * .4; return; }
    }
  }
  // langsam umschauen (h = Grundrichtung, sonst um die aktuelle)
  _look(g, dt, h) {
    if (g.talkT > 0) return;
    const w = g.w, base = h ?? (g.lookH ??= w.heading), a = base + Math.sin(this.app.time * .35 + g.i * 2.1) * .7;
    face(w, _v.set(w.pos.x + Math.sin(a), 0, w.pos.z + Math.cos(a)), dt * .35);
  }
  // ---------- Einbruch ----------
  _fight(g, R, dt) {
    const app = this.app, w = g.w; g.mode = 'fight'; g.lookH = null;
    if (g.st !== 'fight') { g.st = 'fight'; g.replanT = 0; g.shootT = .4 + g.i * .25; app.events?.('guardAlert', { i: g.i }); }
    g.gun.visible = true;
    const live = R.list.filter(b => !b.down && !b.gone);
    g.losT -= dt; if (g.losT <= 0) { g.losT = .25; g.seen = live.filter(b => this._sees(g, b)).sort((x, y) => x.w.pos.distanceTo(w.pos) - y.w.pos.distanceTo(w.pos))[0] || null; }
    if (g.seen && (g.seen.down || g.seen.gone)) g.seen = null;
    if (g.seen) {   // stehen, zielen, schießen
      w.path = null; g.at = true; face(w, g.seen.w.pos, dt);
      g.shootT -= dt; if (g.shootT <= 0) { g.shootT = EMP_GUARDS.rof[0] + Math.random() * (EMP_GUARDS.rof[1] - EMP_GUARDS.rof[0]); this._shoot(g, g.seen); }
      return;
    }
    // hin: zum nächsten Einbrecher, vorher (noch keiner da) in Deckung vor dem aufgehebelten Tor
    // kommt er 3 s nicht voran (Rolltor verstellt, Lkw davor …) → anderen Eingang nehmen
    if (w.path) { if (!g.progP || g.progP.distanceTo(w.pos) > .5) { g.progP = w.pos.clone(); g.progT = 0; } else if ((g.progT += dt) > 3) { g.progT = 0; g.viaSkip = (g.viaSkip || 0) + 1; g.replanT = 0; } } else g.progP = null;
    g.replanT -= dt; if (g.replanT > 0 && w.path) return; g.replanT = 1.2;
    const tgt = live.sort((x, y) => x.w.pos.distanceTo(w.pos) - y.w.pos.distanceTo(w.pos))[0];
    const p = tgt ? tgt.w.pos.clone() : this._standOff(g, R);
    if (p.distanceTo(w.pos) > .6) { if (!this._go(g, p, 3.3) && tgt) this._go(g, this._standOff(g, R), 3.3); } else { w.path = null; g.at = true; this._look(g, dt, Math.atan2(R.outP.x - w.pos.x, R.outP.z - w.pos.z)); }
  }
  // Platz vor dem aufgehebelten Tor (schräg versetzt, kein Lkw dort)
  _standOff(g, R) {
    const N = this.nav, s = g.i % 2 ? -1 : 1, app = this.app;
    for (const [dx, dz] of [[3.4, 2.9 * s], [3.4, -2.9 * s], [5.5, 3.0 * s], [6.5, 0]]) {
      const q = N.nearFree(new THREE.Vector3(R.outP.x + dx + g.i * .6, 0, R.outP.z + dz), .3, 1.2); if (!q) continue;
      if (!app.phys.inBox({ x: q.x, y: 1, z: q.z }, { x: .35, y: .7, z: .35 }, { x: 0, y: 0, z: 0, w: 1 }, TRUCKQ).length) return q;
    }
    return R.outP.clone().add(new THREE.Vector3(3, 0, 0));
  }
  _eye(g) { return new THREE.Vector3(g.w.pos.x, 1.55, g.w.pos.z); }
  _sees(g, b) {
    const o = this._eye(g), tp = _w.set(b.w.pos.x, 1.2, b.w.pos.z), d = tp.clone().sub(o), L = d.length(); if (L > SIGHT) return false;
    d.divideScalar(L); const h = this.app.phys.ray(o, d, L, LOS); return !h || h.toi > L - .35;
  }
  _shoot(g, b) {
    const app = this.app, B = app.burglars, hand = (g.w.marks?.m_hand_r || g.w.parts.forearm_r || g.w.obj).getWorldPosition(new THREE.Vector3());
    const d0 = g.w.pos.distanceTo(b.w.pos), moving = (b.w.speedNow || 0) > .4;
    const acc = EMP_GUARDS.acc * clamp(1.2 - d0 / 22, .2, 1) * (moving ? .75 : 1), hit = Math.random() < acc;
    const aim = new THREE.Vector3(b.w.pos.x, 1.15 + (hit ? Math.random() * .35 : 0), b.w.pos.z);
    if (!hit) aim.add(new THREE.Vector3((Math.random() - .5) * 1.4, (Math.random() - .3) * .8, (Math.random() - .5) * 1.4));
    const dir = aim.clone().sub(hand).normalize(), max = 40;
    const hw = app.phys.ray(hand, dir, max, LOS), hb = B?.ray(hand, dir, max) || null;
    let end;
    if (hb && (!hw || hb.dist < hw.toi)) {
      const dmg = (EMP_GUARDS.dmg[0] + Math.random() * (EMP_GUARDS.dmg[1] - EMP_GUARDS.dmg[0])) * (hb.part === 'head' ? 1.5 : 1);
      B.damage(hb.b, dmg, hb, dir, -1); end = hb.point; this.hits++;
    } else if (hw) { end = hw.point; app.defense?._impact?.(hw.point, hw.normal || UP, false); }
    else end = hand.clone().addScaledVector(dir, max);
    this.shots++;
    app.fx?.flash?.(hand); app.defense?._tracer?.(hand, end);
    const vol = clamp(1 - app.player.pos.distanceTo(hand) / 45, .15, 1);
    app.audio?.play?.('shot', { cls: 'pistol', vol, pos: hand });
    const r2 = v => Math.round(v * 100) / 100;
    app.defense?.fxq?.push(['s', ...hand.toArray().map(r2), ...end.toArray().map(r2), 0, -1]);   // Koop: Gast sieht Mündungsfeuer + Spur
    g.aimT = .35; app.events?.('guardShot', { i: g.i, hit: !!hb && (!hw || hb.dist < hw.toi) });
  }
  // Treffer eines Einbrechers (burglars._shoot)
  hurt(g, dmg, from = null) {
    const app = this.app; if (!g || g.st === 'hurt') return 0;
    const take = dmg * (1 - VEST); g.hp -= take; g.hurtT = app.time; this.taken += take;
    const p = g.w.pos.clone().setY(1.25); app.fx?.emit?.('puff', p, { col: [.2, .2, .22] }); app.audio?.play?.('df_hit', { vol: .6, pos: p });
    if (g.hp <= 0) { g.hp = 0; g.st = 'hurt'; g.seen = null; app.ui?.toast?.(app.t('grd.down', { name: NAMES[g.i] }), 'bad'); app.events?.('guardDown', { i: g.i }); }
    void from; return take;
  }
  // ---------- Gespräch (E) ----------
  _cands() {
    const app = this.app;
    if (!app.coop?.guest) return this.list.map(g => ({ w: g.w, i: g.i, g }));
    const out = []; for (const w of app.coop?.sync?.puppets?.values?.() || []) { const m = /^guard_(\d)$/.exec(w.role || ''); if (m) out.push({ w, i: +m[1], g: null }); }
    return out;
  }
  _aimed(ia) {
    const o = ia.origin, d = ia.dir; if (!o || !d) return null; let best = null;
    for (const c of this._cands()) {
      const cp = _v.set(c.w.pos.x, 1.25, c.w.pos.z), t = cp.clone().sub(o).dot(d); if (t < 0 || t > 3) continue;
      const q = o.clone().addScaledVector(d, t); if (q.distanceTo(cp) > .42) continue;
      if (ia.target && ia.target.toi < t - .6) continue;   // Wand davor
      if (!best || t < best.t) best = { ...c, t };
    }
    return best;
  }
  _prompt(ia, P) {
    const app = this.app; if (app.remoteActor || app.burglars?.carrying?.()) return false;
    const c = this._aimed(ia); if (!c) return false; const t = app.t, raid = !!app.burglars?.R || !!app.burglars?.hud?.() || !!app.burglars?._hudMir;
    P.title = t('grd.title.' + c.i, { name: NAMES[c.i] });
    P.sub = t(c.g?.st === 'hurt' ? 'grd.sub.hurt' : raid ? 'grd.sub.raid' : this.night() ? 'grd.sub.night' : 'grd.sub.day');
    P.keys.push(['E', t('grd.k.talk')]); return true;
  }
  _use(ia) {
    const app = this.app; if (app.remoteActor || app.burglars?.carrying?.()) return false;
    const c = this._aimed(ia); if (!c) return false; const t = app.t;
    const kind = c.g?.st === 'hurt' ? 'hurt' : app.burglars?.R || app.burglars?._hudMir ? 'raid' : this.night() ? 'night' : 'day';
    const L = LINES[kind], k = ((this._said = (this._said || 0) + 1) + c.i) % L.length;
    app.ui?.toast?.(t('grd.say', { name: NAMES[c.i], line: t(L[k]) }), 'info');
    app.audio?.play?.('click', { vol: .4 });
    if (c.g) { c.g.talkT = 3; c.g.lookH = null; }
    app.events?.('guardTalk', { i: c.i, kind }); return true;
  }
  frame(dt) {   // beim Ansprechen zum Spieler drehen (auch tagsüber am Posten)
    for (const g of this.list) if (g.talkT > 0 && g.at && !g.w.path && g.st !== 'fight') face(g.w, this.app.player.pos, dt);
  }
  // ---------- Tests ----------
  state() {
    const r2 = v => Math.round(v * 100) / 100;
    return { want: this.want(), n: this.list.length, night: this.app.eco ? this.night() : false, route: this.route.slice(), spots: Object.fromEntries(Object.entries(this.spots).map(([k, p]) => [k, [r2(p.x), r2(p.z)]])),
      grid: this.nav?.grid ? { nx: this.nav.grid.nx, nz: this.nav.grid.nz, lot: this.nav.lot } : null, shots: this.shots, hits: this.hits, taken: Math.round(this.taken),
      list: this.list.map(g => ({ i: g.i, role: g.role, st: g.st, mode: g.mode || null, hp: Math.round(g.hp), p: [r2(g.w.pos.x), r2(g.w.pos.z)], h: r2(g.w.heading), goal: g.goalName, at: !!g.at, moving: !!g.w.path, gun: g.gun.visible, model: !!g.w.model, why: g.why || null, tgt: g.goal ? [r2(g.goal.x), r2(g.goal.z)] : null, path: g.w.path?.length || 0 })) };
  }
}
const WP_LOT = new Set(['gy', 'gl', 'gar', 'le', 'lw']);
const LINES = { day: ['grd.day.0', 'grd.day.1', 'grd.day.2', 'grd.day.3'], night: ['grd.night.0', 'grd.night.1', 'grd.night.2', 'grd.night.3'],
  raid: ['grd.raid.0', 'grd.raid.1', 'grd.raid.2'], hurt: ['grd.hurt.0', 'grd.hurt.1'] };
