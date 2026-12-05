// Einbrecher in der Halle (Leon 02.12.2026): nachts, 2–4 maskierte Figuren (people.glb f_burglar_0..2) hebeln ein Rolltor auf, holen Ware aus
// Regalen/vom Boden und Geld aus dem Tresor, tragen die Beute weg und fliehen. Sie schießen zurück (begrenzte Genauigkeit), suchen Deckung,
// zucken bei Treffern (Einschusswunde am Körperteil, Blut), fliehen bei wenig LP und gehen bei 0 LP zu Boden.
// Niedergestreckte bleiben liegen (Lache) und müssen in den Müllcontainer im Hof (spot_dumpster): LMB aufheben (über die Schulter, langsamer,
// Tropfspur), RMB/E am Container hinein. Die Müllabfuhr leert ihn jeden Morgen um 6 Uhr. Liegende Körper treiben die Hitze hoch
// (je Körper und Minute), bei einer Razzia kosten Körper und sichtbares Blut ein hohes Bußgeld. Personal versteckt sich im Pausenraum
// und macht einen Bogen um Körper. Lkw-Überfälle unterwegs (economy) und gewaltfreie Razzien (police.js) bleiben unverändert.
// Häufigkeit (data.js BURGLARY): je Nacht ein Wurf aus Spieltag + Seed (gespeichert), Chance steigt mit Lagerwert und Stufe;
// nicht vor 15 Spielminuten, nicht vor Stufe 2, nicht solange der Tutorial-Auftrag läuft. Upgrades (Reiter Sicherheit): alarm, cams, gates, burg_ins.
// Speichern: geplanter Einbruch, Körper (Lage, Wunden), Container; ein laufender Einbruch beginnt nach dem Laden neu (wie die Razzia).
// Schnittstelle: app.burglars.start(n, bay) · active() · state() · ray(o, d, max) · damage(b, dmg, hit, dir, aid) · koLoot(aid) · bodies
import * as THREE from 'three';
import * as A from './assets.js';
import { G } from './physics.js';
import { kindOf, valueOf, BURGLARY, hourAt, dayAt, LEVELS } from './data.js';
import { makePerson, placePerson, removePerson, walk, stepPerson, face } from './people.js';
import { fpify, unfpify } from './hands.js';

const UP = new THREE.Vector3(0, 1, 0), LOS = ((0xffff) << 16) | (G.STATIC | G.TRUCK), TURN = 7;
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler();
const clamp = (x, a, b) => Math.max(a, Math.min(b, x)), ease = x => x * x * (3 - 2 * x);
const PARTS = ['hips', 'torso', 'head', 'arm_l', 'forearm_l', 'arm_r', 'forearm_r', 'leg_l', 'shin_l', 'leg_r', 'shin_r'];
const LOOT = /^[wamdgv]:/;          // Waffen, Munition, Mods, Labor-Ware, Magazine, Westen
const HALL = { x0: -36, x1: 16, z0: -12, z1: 12 };
const DUMP_FALLBACK = [18.9, 0, -10.3, Math.PI];   // Hof, südlich von Tor 3 (Ersatz, falls spot_dumpster fehlt)
const hash = (a, b) => { let t = (a * 374761393 + b * 668265263) | 0; t = Math.imul(t ^ (t >>> 13), 1274126177); return ((t ^ (t >>> 16)) >>> 0) / 4294967296; };

export class Burglars {
  constructor() { this.name = 'burglars'; this.R = null; this.bodies = []; this.S = this._fresh(); this.nextId = 1; this.dump = null; this.alarmT = 0; this.puppets = new Map(); }
  _fresh() { return { night: -1e9, count: 0, dumpN: 0, dumpDay: -1, seed: Math.floor(Math.random() * 1e9) }; }
  init(app) {
    this.app = app; app.burglars = this; this._register();   // Ereignis-Planer (events.js) ist schon da
    this.woundMat = A.flatMat('df_wound', 0x3a0606, .5); this.woundRim = new THREE.MeshStandardMaterial({ color: 0x5c0b0b, roughness: .7, transparent: true, opacity: .8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
    this.woundGeo = new THREE.CircleGeometry(.016, 7); this.rimGeo = new THREE.CircleGeometry(.045, 9);
    app.on((name, d) => {
      if (name === 'raidStart') this._raidFine();
      if (name === 'newGame') { this.S = this._fresh(); }
    });
  }
  // ---------- Container ----------
  refresh() {
    const W = this.app.world;
    if (!W.spots.spot_dumpster) { const [x, y, z, r] = DUMP_FALLBACK; W.spots.spot_dumpster = { p: new THREE.Vector3(x, y, z), q: new THREE.Quaternion().setFromAxisAngle(UP, r), ud: {} }; }
    if (!this.dump) { const st = W.place('dumpster', 'p_dumpster', 'spot_dumpster'); if (st) { this.dump = { st, lid: 0, want: 0, anim: [] }; if (!A.tpl('p_dumpster')) this._fallbackDump(st); } }
  }
  _fallbackDump(st) {
    st.obj.clear(); const m = A.flatMat('df_dump', 0x2f5a3a, .7), b = new THREE.Mesh(new THREE.BoxGeometry(1.9, 1.15, 1.05), m); b.position.y = .62; b.castShadow = b.receiveShadow = true; st.obj.add(b);
    const lid = new THREE.Group(); lid.position.set(0, 1.2, .52); const lm = new THREE.Mesh(new THREE.BoxGeometry(1.88, .05, 1.05), A.flatMat('df_dump_lid', 0x1d2a20, .6)); lm.position.z = -.52; lid.add(lm); st.obj.add(lid);
    st.parts.lid = lid; lid.userData.rest = lid.quaternion.clone(); lid.userData.open = -1.6;
    st.cols = this.app.phys.addStatic([{ c: [0, .62, 0], h: [.95, .58, .53], q: [0, 0, 0, 1] }], st.obj, st);
  }
  // ---------- Zeitplan ----------
  eligible() {
    const eco = this.app.eco, S = eco.S;
    if (S.time < BURGLARY.minTime || eco.level() < BURGLARY.minLvl) return false;
    if ([...S.offers, ...S.active].some(c => c.tutorial && c.status !== 'shipped')) return false;
    return true;
  }
  stockValue() { let v = 0; for (const it of this.app.items.map.values()) if (LOOT.test(it.key) && it.state !== 'gone') v += valueOf(it.key, it.mods); return v; }
  chance() {
    const eco = this.app.eco, B = BURGLARY;
    let p = Math.min(B.maxP, B.base + this.stockValue() / B.valueDiv + (eco.level() - B.minLvl) * B.lvlP);
    if (eco.has('gates')) p *= B.gates;
    return p * (this.app.empire?.guardF?.() ?? 1);   // Sicherheitsdienst (empire.js)
  }
  // Einbruch als Ereignis im gemeinsamen Planer (events.js, EVENTS.md): nie gleichzeitig mit anderen Ereignissen, nie im Tutorial, nie während einer Razzia.
  // Höchstens einer je Nacht (21:30–4 Uhr); ob diese Nacht überhaupt eingebrochen wird, entscheidet ein fester Wurf je Nacht gegen chance().
  _nightOf(t) { const h = hourAt(t); return h >= 12 ? dayAt(t) : dayAt(t) - 1; }
  _inWindow(h) { return h >= BURGLARY.from || h < BURGLARY.to; }
  tonight(t = this.app.eco.S.time) { const k = this._nightOf(t); return this.S.night !== k && this._inWindow(hourAt(t)) && this.eligible() && hash(this.S.seed, k) < this.chance(); }
  _register() {
    const RE = this.app.randomEvents; if (!RE || this._reg) return; this._reg = true;
    RE.register({
      id: 'burglary', weight: 6, cooldown: 400, dur: 150,
      when: ctx => ctx.dry ? (this._inWindow(ctx.hour) && ctx.level >= BURGLARY.minLvl && hash(this.S.seed, this._nightOf(ctx.t)) < BURGLARY.base) : !this.R && this.tonight(ctx.t),
      start: (ctx, o = {}) => {
        if (this.R || (!o.force && !this.eligible())) return false;
        const k = this._nightOf(ctx.t), n = o.n ?? BURGLARY.n[0] + Math.floor(hash(this.S.seed + 3, k) * (BURGLARY.n[1] - BURGLARY.n[0] + 1)), bay = o.bay ?? Math.floor(hash(this.S.seed + 5, k) * 3);
        if (!this.start(n, bay, !!o.quick)) return false;
        this.S.night = k; this.S.count++; Object.assign(ctx.E.cur, { n, bay });
      },
      update: () => this.R ? null : 'over',   // Ende, sobald alle unten/geflohen sind (oder der Einbruch abgebrochen wurde)
      resume: () => true,                      // burglars.load startet einen laufenden Einbruch neu; sonst endet das Ereignis im nächsten Schritt
    });
  }
  // ---------- Start ----------
  docks() { return (this.app.stations.trucks || []).filter(T => T.shutter); }
  start(n = 3, bay = 0, quick = false) {
    const app = this.app; if (this.R) return false;
    const docks = this.docks(); if (!docks.length) return false;
    const T = docks[bay % docks.length], sp = app.world.spots['spot_shutter_' + (T.i + 1)];
    const alarm = app.eco.has('alarm'), gates = app.eco.has('gates');
    const outP = new THREE.Vector3(sp.p.x + 1.27, 0, sp.p.z), inP = new THREE.Vector3(sp.p.x - 1.6, 0, sp.p.z);   // Laufnetz-Knoten direkt vor dem Tor (nav_50/55/58)
    this.R = { phase: 'warn', t: 0, n, T, outP, inP, warn: quick ? .2 : alarm ? BURGLARY.warnAlarm : BURGLARY.warnNoise, pry: quick ? .2 : gates ? 9 : 3,
      list: [], bad: new Set(), spawned: 0, loot: { items: 0, value: 0, money: 0 }, down: 0, escaped: 0, startN: n, tmax: 260 };
    app.audio?.play(alarm ? 'alarm' : 'df_glass', { vol: .9 });
    app.ui?.toast(app.t(alarm ? 'bg.alarm' : 'bg.noise', { n: T.i + 1 }), 'bad');
    this._hideStaff();
    app.events?.('burglaryStart', { n, bay: T.i, alarm }); return true;
  }
  active() { return !!this.R; }
  // ---------- Figuren ----------
  _spawn(k) {
    const app = this.app, R = this.R, role = 'burglar_' + (k % 3), w = makePerson(app, role, 2.9);
    if (!w.model) this._tintFallback(w);
    let p = R.outP.clone().add(new THREE.Vector3(.25 + (k % 2) * .45, 0, (k - 1.5) * .45)); const nav = app.staff?.nav;
    if (nav && !nav.free(p, .22)) p = nav.nearFree?.(p, .22, 1.5) || R.outP.clone();
    placePerson(app, w, p, Math.atan2(R.inP.x - p.x, R.inP.z - p.z));
    // Waffe in der rechten Hand (eigenes Modell der Pistole aus dem Sortiment)
    const gun = A.kindMesh(A.kind('w:' + (k % 2 ? 'duke45' : 'vexp9'), [])); gun.rotation.set(0, -Math.PI / 2, 0); gun.position.set(0, -.04, .05);
    (w.marks?.m_hand_r || w.parts.forearm_r)?.add(gun); w.gun = gun;
    const b = { id: this.nextId++, w, role, hp: BURGLARY.hp, st: 'enter', task: null, carry: [], money: 0, shootT: 1 + Math.random(), seeT: 0, lostT: 0, fightT: 0, hits: 0, hurtT: -9,
      wounds: [], down: null, coverT: 0, target: null, boxes: this._boxes(w) };
    R.list.push(b); this._go(b, R.inP.clone().add(new THREE.Vector3(-.6 * k, 0, (k % 2 ? .7 : -.7))));
    return b;
  }
  _tintFallback(w) {
    const dark = A.flatMat('bg_dark', 0x1b1c1f, .85), mask = A.flatMat('bg_mask', 0x111214, .95);
    w.obj.traverse(o => { if (o.isMesh && /staff_top_|staff_pants/.test(o.material?.name || '')) o.material = dark; });
    const h = new THREE.Mesh(new THREE.SphereGeometry(.125, 12, 9), mask); h.position.y = .13; h.scale.set(1, 1.08, 1); w.parts.head?.add(h);
    const eye = new THREE.Mesh(new THREE.BoxGeometry(.16, .035, .02), A.flatMat('bg_eyes', 0xd9a17c, .8)); eye.position.set(0, .16, .115); w.parts.head?.add(eye);
  }
  // Treffer-Quader je Körperteil (eigene Meshes, Teil-Koordinaten)
  _boxes(w) {
    const out = [];
    for (const n of PARTS) {
      const g = w.parts[n]; if (!g) continue; const bb = new THREE.Box3();
      for (const c of g.children) if (c.isMesh && !c.userData.wound) { c.geometry.computeBoundingBox(); c.updateMatrix(); bb.union(c.geometry.boundingBox.clone().applyMatrix4(c.matrix)); }
      if (!bb.isEmpty()) out.push({ n, g, bb });
    }
    return out;
  }
  // Weg übers Laufnetz (wie police._go: ohne Weg Ziel verkürzen statt durch Wände)
  _go(b, p) {
    const nav = this.app.staff?.nav, a = b.w.pos.clone(); let path = nav?.path?.(a, p) || null;
    if (!path?.length && nav) {
      const q = nav.nearFree?.(new THREE.Vector3(p.x, 0, p.z), .24, 2.2); if (q) path = nav.path(a, q);
      if (!path?.length) { const d = a.distanceTo(_v.set(p.x, 0, p.z)); let k = 0; for (let i = 1; i <= 40; i++) { const t = i / 40, q2 = a.clone().lerp(new THREE.Vector3(p.x, 0, p.z), t); if (!nav.free(q2, .25)) break; k = t; } path = k * d > .3 ? [a.clone().lerp(new THREE.Vector3(p.x, 0, p.z), k)] : [a]; }
    }
    walk(b.w, path?.length ? path : [p]); b.goal = p.clone();
  }
  // ---------- Beute ----------
  _clusters(taken) {
    const app = this.app, lab = app.lab, cells = new Map();
    for (const it of app.items.map.values()) {
      if (!LOOT.test(it.key) || !['free', 'display', 'mount'].includes(it.state) || taken.has(it.id)) continue;
      const p = it.pose.p; if (p.x < HALL.x0 || p.x > HALL.x1 || p.z < HALL.z0 || p.z > HALL.z1 || p.y > 2.6) continue;
      if (lab?.inLab?.(p) || lab?.inStash?.(p)) continue;
      const key = Math.floor(p.x / 1.4) + ',' + Math.floor(p.z / 1.4); let c = cells.get(key);
      if (!c) cells.set(key, c = { p: new THREE.Vector3(), n: 0, v: 0, items: [] });
      c.items.push(it); c.v += valueOf(it.key, it.mods); c.p.add(_v.set(p.x, 0, p.z)); c.n++;
    }
    return [...cells.values()].map(c => (c.p.divideScalar(c.n), c)).sort((a, b) => b.v - a.v);
  }
  _assign(b) {
    const app = this.app, R = this.R, taken = new Set([...R.bad, ...R.list.flatMap(x => x.target?.items?.map(i => i.id) || [])]);
    const safe = app.stations.safe;
    if (safe?.st && !R.list.some(x => x !== b && x.target?.safe) && app.eco.S.money > 400 && !R.safeDone && !R.safeBad) {
      const sp = safe.st.obj.position, f = new THREE.Vector3(1, 0, 0).applyQuaternion(safe.st.obj.quaternion);
      b.target = { safe: true, p: sp.clone().addScaledVector(f, 1.0).setY(0), look: sp.clone() }; return;
    }
    const c = this._clusters(taken)[0];
    b.target = c ? { p: c.p.clone(), items: c.items.slice(0, BURGLARY.carry), look: c.p.clone() } : null;
  }
  _grab(b) {
    const app = this.app, R = this.R, T = b.target; if (!T) return;
    if (T.safe) {
      const m = Math.round(Math.min(Math.max(0, app.eco.S.money) * BURGLARY.safeCut, BURGLARY.safeCap));
      b.money += m; R.safeDone = true; if (app.stations.safe) app.stations.safe.open = 1; app.audio?.play('df_safe');
      return;
    }
    for (const it of T.items) {
      if (app.items.map.get(it.id) !== it || !['free', 'display', 'mount'].includes(it.state) || b.carry.length >= BURGLARY.carry) continue;
      if (it.pose.p.distanceTo(_v.set(b.w.pos.x, it.pose.p.y, b.w.pos.z)) > 2.6) continue;
      if (it.state === 'mount' || it.state === 'display') app.stations.unhang?.(it);
      it.from = it.pose.p.clone(); app.items.stash(it, 'burglar', { b: b.id }); b.carry.push(it);
    }
    b.w.carry = b.carry; app.staff?._carryView(b.w);
    if (b.carry.length) app.audio?.play('pick', { vol: .5 });
  }
  // ---------- Treffer ----------
  // Strahl gegen alle stehenden Einbrecher (Körperteile): {b, dist, point, part, local, normal}
  ray(o, d, max = 60) {
    if (!this.R) return null; let best = null; const ray = new THREE.Ray();
    for (const b of this.R.list) {
      if (b.down || b.gone) continue;
      const dx = b.w.pos.x - o.x, dz = b.w.pos.z - o.z; if (dx * dx + dz * dz > max * max) continue;
      b.w.obj.updateMatrixWorld(true);
      for (const B of b.boxes) {
        _m.copy(B.g.matrixWorld).invert(); ray.origin.copy(o).applyMatrix4(_m); ray.direction.copy(d).transformDirection(_m);
        const scale = B.g.matrixWorld.getMaxScaleOnAxis(), hit = ray.intersectBox(B.bb, _v); if (!hit) continue;
        const wp = hit.clone().applyMatrix4(B.g.matrixWorld), dist = wp.distanceTo(o); void scale;
        if (dist > max || (best && dist >= best.dist)) continue;
        const c = B.bb.getCenter(new THREE.Vector3()), hs = B.bb.getSize(new THREE.Vector3()).multiplyScalar(.5), rel = hit.clone().sub(c);
        const ax = [0, 1, 2].reduce((a, i) => Math.abs(rel.getComponent(i) / (hs.getComponent(i) || 1)) > Math.abs(rel.getComponent(a) / (hs.getComponent(a) || 1)) ? i : a, 0);
        const nrm = new THREE.Vector3().setComponent(ax, Math.sign(rel.getComponent(ax)) || 1);
        best = { b, dist, point: wp, part: B.n, local: hit.clone(), normal: nrm };
      }
    }
    return best;
  }
  damage(b, dmg, hit, dir, aid = 0) {
    const app = this.app; if (!b || b.down) return;
    b.hp -= dmg; b.hurtT = app.time; b.hits++;
    this._wound(b, hit.part, hit.local, hit.normal);
    // Blut: Spritzer hinter dem Treffer (Wand/Boden), Tropfen darunter
    const back = app.phys.ray(hit.point, dir, 2.8, LOS);
    if (back) app.blood?.splat(back.point, back.normal || dir.clone().negate(), .16 + Math.random() * .12, 'splat');
    app.blood?.splat(new THREE.Vector3(hit.point.x + dir.x * .3, 0, hit.point.z + dir.z * .3), UP, .1 + Math.random() * .07, 'drop');
    app.fx?.emit?.('puff', hit.point.clone(), { col: [.5, .05, .04] });
    app.audio?.play('df_hit', { vol: .7 });
    if (b.st !== 'flee' && b.st !== 'fight') { b.st = 'fight'; b.fightT = 0; b.seeT = 1; }
    b.alert = this._playerPos(aid);
    if (b.hp <= 0) this._down(b, dir);
    else if (b.hp < BURGLARY.hp * BURGLARY.flee && b.st !== 'flee') { b.st = 'flee'; b.w.speed = 3.6; this._go(b, this.R.outP); app.events?.('burglarFlee', { id: b.id }); }
    app.events?.('burglarHit', { id: b.id, hp: b.hp, part: hit.part, p: hit.point.toArray() });
  }
  // Explosion (40 mm): Schaden nach Abstand
  blast(p, r, dmg, aid) {
    this.app.fx?.dustCloud?.(p, 1.5); this.app.fx?.sparks?.(p, 20, { flash: 8 }); this.app.audio?.play('shot', { cls: 'heavy' });
    for (const b of this.R?.list || []) { if (b.down) continue; const d = b.w.pos.distanceTo(_v.set(p.x, 0, p.z)); if (d > r) continue;
      this.damage(b, dmg * (1 - d / r), { part: 'torso', local: new THREE.Vector3(0, .25, .12), normal: new THREE.Vector3(0, 0, 1), point: b.w.pos.clone().setY(1.2) }, b.w.pos.clone().sub(p).setY(0).normalize(), aid); }
  }
  _wound(b, part, local, nrm) {
    const g = b.w.parts[part]; if (!g || b.wounds.length >= 8) return;
    b.wounds.push({ part, p: local.toArray().map(v => +v.toFixed(4)), n: nrm.toArray() });
    addWound(this, b.w, part, local, nrm);
  }
  _down(b, dir) {
    const app = this.app, R = this.R; b.down = { t: 0, back: 1 }; b.st = 'down'; b.w.path = null; b.w.act = null; R.down++;
    // Beute fällt neben ihn (Geld bleibt im Tresor)
    b.carry.forEach((it, k) => { if (app.items.map.get(it.id) === it) app.items.free(it, b.w.pos.clone().add(new THREE.Vector3(.4 * Math.cos(k * 2), .5 + k * .12, .4 * Math.sin(k * 2))), new THREE.Quaternion()); });
    b.carry = []; b.w.carry = []; app.staff?._carryView(b.w); b.money = 0;
    if (b.w.gun) b.w.gun.visible = false;
    const body = { id: b.id, role: b.role, w: b.w, p: b.w.pos.clone(), h: b.w.heading, wounds: b.wounds, t0: app.eco.S.time, fall: 0, by: null };
    this.bodies.push(body); body.fallFrom = app.time;
    app.blood?.pool(body.p.clone().add(new THREE.Vector3(-Math.sin(body.h) * .55, 0, -Math.cos(body.h) * .55)), .55, app.eco.S.time);
    app.audio?.play('thud', { vol: .8 }); app.events?.('burglarDown', { id: b.id });
    void dir;
  }
  // ---------- Spieler ----------
  _players() {
    const app = this.app, out = [], D = app.defense;
    if (!D?.S(0).ko) out.push({ aid: 0, p: app.player.pos, moving: !!(app.player.keys.KeyW || app.player.keys.KeyA || app.player.keys.KeyS || app.player.keys.KeyD) });
    for (const P of app.coop?.players?.values?.() || []) if (P.w && P.id && !D?.S(P.id).ko) out.push({ aid: P.id, p: P.w.pos, moving: false });
    for (const P of app.guards?.targets?.() || []) out.push(P);   // Wachleute (guards.js) sind auch Ziel: {aid: -1, p, moving, guard}
    return out;
  }
  _playerPos(aid) { if (!aid) return this.app.player.pos.clone(); return this.app.coop?.players?.get(aid)?.w?.pos.clone() || this.app.player.pos.clone(); }
  _sees(b, P) {
    const o = _v.set(b.w.pos.x, 1.5, b.w.pos.z), tp = _w.set(P.p.x, P.p.y + 1.45, P.p.z), d = tp.clone().sub(o), L = d.length(); if (L > BURGLARY.sight) return false;
    d.divideScalar(L); const h = this.app.phys.ray(o.clone(), d, L, LOS); return !h || h.toi > L - .35;
  }
  _shoot(b, P) {
    const app = this.app, d = b.w.pos.distanceTo(_v.set(P.p.x, 0, P.p.z));
    const acc = BURGLARY.acc * clamp(1.15 - d / 18, .15, 1) * (P.moving ? .7 : 1) * (b.st === 'flee' ? .5 : 1);
    const hit = Math.random() < acc, hand = (b.w.marks?.m_hand_r || b.w.parts.forearm_r || b.w.obj).getWorldPosition(new THREE.Vector3());
    const tgt = new THREE.Vector3(P.p.x, P.p.y + 1.3, P.p.z); if (!hit) tgt.add(new THREE.Vector3((Math.random() - .5) * 1.6, (Math.random() - .3) * .9, (Math.random() - .5) * 1.6));
    app.fx?.flash(hand); app.defense?._tracer(hand, tgt);
    const vol = clamp(1 - app.player.pos.distanceTo(hand) / 40, .15, 1);
    app.audio?.play('shot', { cls: 'pistol', vol, pos: hand });
    app.defense?.fxq.push(['s', ...hand.toArray().map(v => Math.round(v * 100) / 100), ...tgt.toArray().map(v => Math.round(v * 100) / 100), 0, -1]);
    const dmg = BURGLARY.dmg[0] + Math.random() * (BURGLARY.dmg[1] - BURGLARY.dmg[0]);
    if (hit && P.guard) app.guards?.hurt(P.guard, dmg, hand);   // Wachmann (Weste, Hocke bei 0 LP – guards.js)
    else if (hit) app.defense?.hurt(P.aid, dmg, hand);
    else { const h = app.phys.ray(hand, tgt.clone().sub(hand).normalize(), 40, ((0xffff) << 16) | G.STATIC); if (h) app.defense?._impact(h.point, h.normal || UP, false); }
    b.w.act = { kind: 'aim', t: 0, dur: .3 };
  }
  // Deckung: Knoten des Laufnetzes 2–9 m entfernt, ohne Sicht zum Spieler
  _cover(b, P) {
    const nav = this.app.staff?.nav; if (!nav?.nodes?.length) return null; let best = null, bd = 1e9;
    for (const nd of nav.nodes) {
      const d = nd.p.distanceTo(b.w.pos); if (d < 1.5 || d > 9) continue;
      const o = _v.set(nd.p.x, 1.2, nd.p.z), tp = _w.set(P.p.x, 1.45, P.p.z), dir = tp.clone().sub(o), L = dir.length(); dir.divideScalar(L);
      const h = this.app.phys.ray(o.clone(), dir, L, LOS); if (!h || h.toi > L - .5) continue;
      const score = d + Math.max(0, 6 - nd.p.distanceTo(P.p)) * 2; if (score < bd) { bd = score; best = nd.p.clone(); }
    }
    return best;
  }
  // ---------- pro Schritt ----------
  update(dt) {
    const app = this.app; if (!app.eco || app.coop?.guest) return;
    const S = this.S, eco = app.eco, now = eco.S.time, day = dayAt(now), hour = hourAt(now);
    this._register();   // Zeitplan: über den Ereignis-Planer (app.randomEvents)
    // Müllabfuhr: jeden Morgen ab 6 Uhr
    if (S.dumpDay !== day && hour >= 6 && hour < 12) { S.dumpDay = day; if (S.dumpN > 0) { S.dumpN = 0; this.dumpBodies = []; app.ui?.toast(app.t('bg.garbage'), 'info'); app.audio?.play('truck'); app.events?.('garbage'); } }
    // Körper: Hitze je Körper und Minute, Personal macht einen Bogen
    const lying = this.bodies.filter(B => B.by == null);
    if (lying.length) eco._addHeat?.(BURGLARY.heatBody * lying.length * dt / 60);
    this._avoid(lying, dt);
    this._bodyFrame(dt);
    this._dumpFrame(dt);
    const R = this.R; if (!R) return;
    R.t += dt;
    if (app.eco.has('alarm') && R.t < R.warn + 20) { this.alarmT -= dt; if (this.alarmT <= 0) { this.alarmT = .55; app.audio?.play('alarm', { vol: .5, pos: R.inP }); } }
    if (R.phase === 'warn') { if (R.t >= R.warn) { R.phase = 'pry'; R.t0 = R.t; app.audio?.play('df_pry', { vol: 1, pos: R.inP, range: 40 }); } return; }
    if (R.phase === 'pry') { this._shutter(Math.min(1, (R.t - R.t0) / R.pry) * .75); if (R.t - R.t0 >= R.pry) { R.phase = 'in'; app.audio?.play('df_glass', { vol: .7, pos: R.inP }); } return; }
    this._shutter(.75);
    if (R.spawned < R.n && R.t > (R.spawnT || 0)) { this._spawn(R.spawned++); R.spawnT = R.t + .9; }
    const players = this._players();
    for (const b of R.list) {
      if (b.gone || b.down) continue;
      const w = b.w;
      // Sicht auf Spieler (alle 0,25 s)
      b.losT = (b.losT || 0) - dt; if (b.losT <= 0) { b.losT = .25; b.seen = players.filter(P => this._sees(b, P)).sort((x, y) => x.p.distanceTo(w.pos) - y.p.distanceTo(w.pos))[0] || null; }
      if (b.seen) { b.seeT += dt; b.lostT = 0; } else { b.seeT = Math.max(0, b.seeT - dt * .5); b.lostT += dt; }
      if (b.st !== 'flee' && b.st !== 'fight' && b.st !== 'cover' && b.seen && b.seeT > .6) { b.resume = b.st; b.st = 'fight'; b.fightT = 0; w.path = null; }
      if (app.defense?.noise && app.defense.noise.t > (b.heardT || -1) && app.defense.noise.p.distanceTo(w.pos) < app.defense.noise.r) { b.heardT = app.defense.noise.t; b.alert = app.defense.noise.p.clone(); }
      // lange Schießerei (z. B. gegen Wachleute) → gibt auf und flieht, damit der Einbruch endet
      if (b.st === 'fight' || b.st === 'cover') { b.fightTot = (b.fightTot || 0) + dt; if (b.fightTot > 60) { w.act = null; b.st = 'flee'; w.speed = 3.6; this._go(b, R.outP); app.events?.('burglarFlee', { id: b.id }); } }
      switch (b.st) {
        case 'enter': if (w.arrived) { this._assign(b); if (b.target) { b.st = 'go'; this._go(b, b.target.p); } else { b.st = 'leave'; this._go(b, R.outP); } } break;
        case 'go': if (w.arrived && b.target && w.pos.distanceTo(_v.set(b.target.p.x, 0, b.target.p.z)) > (b.target.safe ? 1.6 : 2.5)) { b.skip = (b.skip || 0) + 1; if (b.target.safe) R.safeBad = true; else for (const it of b.target.items || []) R.bad.add(it.id); b.target = null; if (b.skip < 3) { this._assign(b, true); if (b.target) { this._go(b, b.target.p); break; } } b.st = 'leave'; this._go(b, R.outP); break; }
          if (w.arrived) { b.st = 'grab'; b.grabT = 0; w.act = { kind: 'bend', t: 0, dur: 1.4, h: b.target?.safe ? 1.0 : .6 }; } break;
        case 'grab': b.grabT += dt; w.act && (w.act.t = b.grabT); if (b.target?.look) face(w, b.target.look, dt);
          if (b.grabT > 1.6) { this._grab(b); w.act = null; b.trips = (b.trips || 0) + 1; b.st = 'leave'; this._go(b, R.outP); } break;
        case 'leave': case 'flee': if (w.arrived && w.pos.distanceTo(R.outP) < 1.2) this._escape(b); break;
        case 'fight': {
          b.fightT += dt; w.path = null; const P = b.seen;
          if (P) { face(w, P.p, dt); b.shootT -= dt; if (b.shootT <= 0) { b.shootT = BURGLARY.rof[0] + Math.random() * (BURGLARY.rof[1] - BURGLARY.rof[0]); this._shoot(b, P); } }
          if ((b.fightT > 3.5 || b.hits > (b.coverHits || 0) + 1) && P) { b.coverHits = b.hits; const c = this._cover(b, P); if (c) { b.st = 'cover'; b.coverT = 0; this._go(b, c); } else b.fightT = 0; }
          else if (b.lostT > 3) this._resume(b);
          break;
        }
        case 'cover': b.coverT += dt; if (w.arrived) { w.act = { kind: 'bend', t: 1, dur: 2, h: .55 }; if (b.coverT > 2.6 + (b.id % 3) * .4) { w.act = null; b.st = 'fight'; b.fightT = 0; } } break;
      }
      if (b.st === 'flee' && b.seen) { b.shootT -= dt; if (b.shootT <= 0) { b.shootT = 2 + Math.random(); this._shoot(b, b.seen); } }
      stepPerson(app, w, dt);
      if (app.time - b.hurtT < .35) { const k = Math.sin((app.time - b.hurtT) / .35 * Math.PI); w.parts.torso?.quaternion.multiply(_q.setFromEuler(_e.set(-.35 * k, .2 * k, 0))); w.parts.head?.quaternion.multiply(_q.setFromEuler(_e.set(-.3 * k, 0, 0))); }
      if (w.act?.kind === 'aim' || b.st === 'fight') { w.parts.arm_r?.quaternion.copy(w.parts.arm_r.userData.rest).multiply(_q.setFromEuler(_e.set(-1.45, 0, -.1))); w.parts.forearm_r?.quaternion.copy(w.parts.forearm_r.userData.rest).multiply(_q.setFromEuler(_e.set(-.05, 0, 0))); }
      if (w.act?.kind === 'aim') { w.act.t += dt; if (w.act.t > w.act.dur) w.act = null; }
    }
    // Ende: alle gestellt oder entkommen (oder Zeit um)
    if (R.spawned >= R.n && R.list.every(b => b.down || b.gone)) this._end();
    else if (R.t > R.tmax) { for (const b of R.list) if (!b.down && !b.gone) this._escape(b); this._end(); }
  }
  _resume(b) { const r = b.resume || 'enter'; b.st = r === 'grab' ? 'go' : r; if (b.st === 'go' && b.target) this._go(b, b.target.p); else if (b.st === 'enter' || !b.target) { b.st = 'leave'; this._go(b, this.R.outP); } else if (b.st === 'leave' || b.st === 'flee') this._go(b, this.R.outP); }
  _escape(b) {
    const app = this.app, R = this.R; if (b.gone) return;
    for (const it of b.carry) { R.loot.items++; R.loot.value += valueOf(it.key, it.mods); app.defense?.xd.delete(it.id); if (app.items.map.get(it.id) === it) app.items.remove(it); }
    if (b.money > 0) { app.eco._charge(b.money, 'burglary'); R.loot.money += b.money; }
    b.carry = []; b.money = 0; b.gone = true; R.escaped++; removePerson(b.w);
  }
  _end() {
    const app = this.app, R = this.R; if (!R) return;
    const lost = R.loot.value + R.loot.money;
    let refund = 0; if (app.eco.has('burg_ins') && lost > 0) { refund = Math.max(0, Math.round(lost * BURGLARY.insRefund - BURGLARY.insSelf)); if (refund) app.eco.earn(refund, 'insurance'); }
    const rep = { n: R.startN, down: R.down, escaped: R.escaped, items: R.loot.items, value: R.loot.value, money: R.loot.money, refund, bodies: this.bodies.length, ko: !!R.ko };
    this.R = null; this.last = rep;
    if (app.stations.safe) app.stations.safe.open = 0;
    app.defense?.report(rep); app.events?.('burglaryEnd', rep);
    app.ui?.toast(app.t(R.escaped ? 'bg.endLost' : 'bg.endWon', { n: R.down }), R.escaped ? 'bad' : 'good');
  }
  _shutter(k) { const T = this.R?.T; if (!T) return; T.open = Math.max(T.open, k); if (T.shutter) T.shutter.scale.y = Math.max(.06, 1 - T.open * .94); if (T.shutterCol) for (const c of T.shutterCol) c.setEnabled(T.open < .5); }
  // Spieler bewusstlos: übrige Einbrecher nehmen Beute (begrenzt) und verschwinden
  koLoot(aid) {
    const app = this.app, R = this.R; if (!R || aid) return null;
    R.ko = true;
    const cap = Math.min(BURGLARY.lootCap, this.stockValue() * BURGLARY.koLoot); let v = 0;
    const live = R.list.filter(b => !b.down && !b.gone);
    for (const b of live) {
      v += b.carry.reduce((s, it) => s + valueOf(it.key, it.mods), 0);
      for (const c of this._clusters(new Set())) { for (const it of c.items) { if (v >= cap) break; const iv = valueOf(it.key, it.mods); if (v + iv > cap * 1.1) continue; app.items.stash(it, 'burglar', { b: b.id }); b.carry.push(it); v += iv; } if (v >= cap) break; }
      if (!R.safeDone && b === live[0]) { b.money += Math.round(Math.min(Math.max(0, app.eco.S.money) * BURGLARY.safeCut, BURGLARY.safeCap)); R.safeDone = true; }
    }
    for (let i = 0; i < R.n - R.spawned; i++) R.spawned++;
    for (const b of live) this._escape(b);
    this._end();
    return this.last;
  }
  // ---------- Personal versteckt sich ----------
  _hideStaff() {
    const st = this.app.staff; if (!st?.workers?.length) return;
    const spots = st._breakSpots?.() || [];
    st.workers.forEach((w, i) => {
      if (w.jobKind === 'strike') return;
      st._dropAll(w); w.task = 'idle';
      const sp = spots[i % Math.max(1, spots.length)]?.p || this.app.world.spots.spot_desk?.p || w.pos;
      const self = this;
      st._setJob(w, 'hide', (function* () { yield* st._go(w, sp); w.act = { kind: 'bend', t: 1, dur: 1e9, h: .45 }; st._setBubble(w, '!'); while (self.R) { w.act.t = 1; yield; } st._setBubble(w, ''); w.act = null; })());
    });
  }
  _avoid(lying, dt) {
    const st = this.app.staff; if (!st?.workers?.length) return;
    const spots = lying.map(B => ({ p: B.p, r: 1.1 })).concat(this.app.blood?.avoidList?.() || []);
    for (const w of st.workers) for (const s of spots) {
      const dx = w.pos.x - s.p.x, dz = w.pos.z - s.p.z, d = Math.hypot(dx, dz); if (d > s.r || d < 1e-3) continue;
      const k = Math.min(.04, (s.r - d) * dt * 2.5), q = _v.set(w.pos.x + dx / d * k, 0, w.pos.z + dz / d * k);
      if (st.nav?.free(q, .2)) w.pos.copy(q);
    }
  }
  // ---------- Körper ----------
  _bodyFrame(dt) {
    const app = this.app;
    for (const B of this.bodies) {
      if (B.by != null) continue;
      const k = ease(clamp((app.time - (B.fallFrom ?? -9)) / .55, 0, 1)), w = B.w;
      layDown(w, B.p, B.h, k);
    }
    void dt;
  }
  carrying(aid = this.app.defense?.aid() ?? 0) { return this.bodies.find(B => B.by === aid) || null; }
  bodyAt(o, d, max = 2.6) {
    let best = null;
    for (const B of this.bodies) {
      if (B.by != null) continue;
      const c = B.p.clone().add(new THREE.Vector3(-Math.sin(B.h) * .8, .15, -Math.cos(B.h) * .8)), t = c.clone().sub(o).dot(d); if (t < 0 || t > max + .8) continue;
      const pt = o.clone().addScaledVector(d, t); if (pt.distanceTo(c) < .7 && (!best || t < best.t)) best = { B, t };
    }
    return best?.B || null;
  }
  pick(B, ia = this.app.interact) {
    const app = this.app, aid = app.defense?.aid() ?? 0;
    if (ia.handCount() || ia.carry || app.defense?.S(aid).armed) { app.ui?.toast(app.t('bg.handsFull'), 'bad'); app.audio?.play('deny'); return false; }
    B.by = aid; B.dropP = B.p.clone(); B.dist = 0; app.player.slow = .62; app.audio?.play('lift');
    const w = B.w; w.obj.parent?.remove(w.obj);
    if (!aid) { app.camera.add(w.obj); fpify(w.obj, true); w.obj.position.set(-.55, -.62, -.5); w.obj.rotation.set(0, Math.PI * .5, Math.PI * .5, 'YXZ'); w.obj.scale.setScalar(.92); }
    else { const P = app.coop?.players?.get(aid); (P?.w?.obj || app.scene).add(w.obj); w.obj.position.set(-.85, 1.42, .05); w.obj.rotation.set(0, Math.PI * .5, Math.PI * .5, 'YXZ'); w.obj.scale.setScalar(1); }
    carryPose(w);
    app.events?.('bodyPick', { id: B.id }); return true;
  }
  _release(B, p, h) {
    const app = this.app, w = B.w; unfpify(w.obj); w.obj.parent?.remove(w.obj); app.scene.add(w.obj); w.obj.scale.setScalar(1);
    B.by = null; app.player.slow = 1; if (p) { B.p.copy(p); B.h = h; B.fallFrom = app.time - .3; }
  }
  drop(B, ia = this.app.interact) {
    const app = this.app, pl = app.player, f = new THREE.Vector3(-Math.sin(pl.yaw), 0, -Math.cos(pl.yaw)), p = pl.pos.clone().addScaledVector(f, .9).setY(0);
    if (!app.staff?.nav?.free(p, .2)) { app.ui?.toast(app.t('bg.noRoom'), 'bad'); return false; }
    this._release(B, p, pl.yaw + Math.PI / 2); B.t0 = app.eco.S.time;
    app.blood?.pool(p.clone(), .4, app.eco.S.time); app.audio?.play('thud'); app.events?.('bodyDrop', { id: B.id }); void ia; return true;
  }
  nearDump(pos) { const d = this.dump; return d && d.st.obj.position.distanceTo(_v.set(pos.x, 0, pos.z)) < 2.6 ? d : null; }
  toDump(B) {
    const app = this.app, D = this.dump; if (!D) return false;
    if (this.S.dumpN >= BURGLARY.dumpCap) { app.ui?.toast(app.t('bg.dumpFull'), 'bad'); app.audio?.play('deny'); return false; }
    const top = D.st.obj.position.clone().add(new THREE.Vector3(0, 1.25, 0)), w = B.w;
    const from = w.obj.getWorldPosition(new THREE.Vector3());
    this._release(B, null, 0); w.obj.position.copy(from);
    this.bodies = this.bodies.filter(x => x !== B); this.S.dumpN++; (this.dumpBodies ||= []).push({ role: B.role, wounds: B.wounds });
    D.anim.push({ w, from, to: top, t: 0, h: B.h }); D.want = 1; D.closeAt = app.time + 1.6;
    app.audio?.play('df_dump'); app.ui?.toast(app.t('bg.dumped.' + (this.S.dumpN % 4)), 'info'); app.events?.('bodyDumped', { n: this.S.dumpN });
    return true;
  }
  _dumpFrame(dt) {
    const D = this.dump; if (!D) return; const app = this.app;
    if (D.closeAt && app.time > D.closeAt) { D.want = 0; D.closeAt = 0; app.audio?.play('df_lid'); }
    D.lid += (D.want - D.lid) * Math.min(1, dt * 6);
    const lid = D.st.parts.lid || D.st.parts.lid_l; if (lid) lid.quaternion.copy(lid.userData.rest).multiply(_q.setFromAxisAngle(new THREE.Vector3(1, 0, 0), D.lid * (+(lid.userData.open ?? -1.6) || -1.6)));
    const lr = D.st.parts.lid_r; if (lr) lr.quaternion.copy(lr.userData.rest).multiply(_q.setFromAxisAngle(new THREE.Vector3(1, 0, 0), D.lid * (+(lr.userData.open ?? -1.6) || -1.6)));
    for (const a of D.anim) {
      a.t += dt / .7; const k = Math.min(1, a.t), p = a.from.clone().lerp(a.to, ease(k)).addScaledVector(UP, Math.sin(k * Math.PI) * .6);
      a.w.obj.position.copy(p); a.w.obj.rotation.set(-Math.PI / 2 * (1 - k * .3), a.h + k * 1.5, k * .8, 'YXZ');
      if (k >= 1) { removePerson(a.w); app.audio?.play('thud', { vol: .9 }); }
    }
    D.anim = D.anim.filter(a => a.t < 1);
  }
  // ---------- Razzia: Körper/Blut = Bußgeld ----------
  _raidFine() {
    const app = this.app, n = this.bodies.length, st = Math.min(20, app.blood?.visibleCount?.() || 0);
    const fine = n * BURGLARY.raidBody + st * BURGLARY.raidStain; if (!fine) return;
    app.eco._charge(fine, 'fine'); app.eco.S.stats.fines += fine; app.eco._addHeat?.(n * 10 + st);
    app.ui?.toast(app.t('bg.raidFine', { n, s: st, v: fine.toLocaleString() }), 'bad'); app.events?.('raidBodies', { n, stains: st, fine });
  }
  // ---------- Haken (über defense.js) ----------
  primary(ia) {
    const app = this.app, aid = app.defense?.aid() ?? 0, C = this.carrying(aid); if (C) return true;
    if (ia.handCount() || ia.carry) return false;
    const B = ia.origin ? this.bodyAt(ia.origin, ia.dir) : null; if (!B) return false;
    if (ia.target && ia.target.toi < B.p.distanceTo(ia.origin) - 1.2) return false;
    return this.pick(B, ia);
  }
  secondary(ia) { const app = this.app, B = this.carrying(app.defense?.aid() ?? 0); if (!B) return false; if (this.nearDump(app.player.pos)) this.toDump(B); else this.drop(B, ia); return true; }
  use(ia) { const app = this.app, B = this.carrying(app.defense?.aid() ?? 0); if (!B) return false; if (this.nearDump(app.player.pos)) this.toDump(B); else app.ui?.toast(app.t('bg.toDumpHint'), ''); return true; }
  prompt(ia, P) {
    const app = this.app, t = app.t, B = this.carrying(0);
    if (B) { P.title = t('bg.body'); P.sub = this.nearDump(app.player.pos) ? t('bg.dumpReady', { n: this.S.dumpN, cap: BURGLARY.dumpCap }) : t('bg.toDumpHint'); P.keys.push(['RMB', t(this.nearDump(app.player.pos) ? 'bg.k.dump' : 'bg.k.drop')]); return true; }
    const st = ia.tStation(); if (st?.type === 'dumpster') { P.title = t('st.dumpster'); P.sub = t('bg.dumpFill', { n: this.S.dumpN, cap: BURGLARY.dumpCap }); return true; }
    if (!ia.handCount() && ia.origin) { const b = this.bodyAt(ia.origin, ia.dir); if (b && !(ia.target && ia.target.toi < b.p.distanceTo(ia.origin) - 1.2)) { P.title = t('bg.body'); P.sub = t('bg.bodyHint'); P.keys.push(['LMB', t('bg.k.carry')]); return true; } }
    return false;
  }
  // Tropfspur beim Tragen (alle ~0,6 m)
  frame(dt) {
    const app = this.app, B = this.carrying(0);
    if (B && app.blood) { const p = app.player.pos; if (!B.lastDrip || B.lastDrip.distanceTo(p) > .6) { B.lastDrip = p.clone(); app.blood.splat(new THREE.Vector3(p.x + (Math.random() - .5) * .3, 0, p.z + (Math.random() - .5) * .3), UP, .05 + Math.random() * .04, 'drop'); } }
    for (const B2 of this.bodies) if (B2.by && B2.by !== 0 && app.blood && !app.coop?.guest) { const P = app.coop?.players?.get(B2.by); const p = P?.w?.pos; if (p && (!B2.lastDrip || B2.lastDrip.distanceTo(p) > .6)) { B2.lastDrip = p.clone(); app.blood.splat(new THREE.Vector3(p.x, 0, p.z), UP, .06, 'drop'); } }
    if (app.coop?.guest) this._puppetFrame(dt);
  }
  // ---------- Anzeige ----------
  hud() {
    const R = this.R, t = this.app.t; if (!R) return null;
    const left = R.list.filter(b => !b.down && !b.gone).length + (R.n - R.spawned);
    const text = R.phase === 'warn' ? t(this.app.eco.has('alarm') ? 'bg.hud.warn' : 'bg.hud.noise', { n: R.T.i + 1, s: Math.ceil(R.warn - R.t) }) : t('bg.hud.active', { n: left, d: R.down });
    return { text, cam: this.app.eco.has('cams') };
  }
  drawCam(cv) {
    const g = cv.getContext('2d'), W = cv.width, H = cv.height, app = this.app, sx = x => (x - HALL.x0 + 2) / (HALL.x1 - HALL.x0 + 10) * W, sz = z => (z - HALL.z0 + 2) / (HALL.z1 - HALL.z0 + 4) * H;
    g.fillStyle = '#08100b'; g.fillRect(0, 0, W, H); g.strokeStyle = '#2f5a3a'; g.lineWidth = 2;
    g.strokeRect(sx(-16), sz(-11.5), sx(16) - sx(-16), sz(11.5) - sz(-11.5)); if (app.eco.has('hall2')) g.strokeRect(sx(-36), sz(-11.5), sx(-16) - sx(-36), sz(11.5) - sz(-11.5));
    g.fillStyle = '#1e3a26'; for (const r of app.stations.racks || []) g.fillRect(sx(r.obj.position.x) - 6, sz(r.obj.position.z) - 2, 12, 4);
    const dot = (p, c, r = 3.5) => { g.fillStyle = c; g.beginPath(); g.arc(sx(p.x), sz(p.z), r, 0, 7); g.fill(); };
    for (const w of app.staff?.workers || []) dot(w.pos, '#7fd08a', 2.5);
    for (const B of this.bodies) dot(B.p, '#888', 3);
    dot(app.player.pos, '#5fa8ff', 4);
    const blink = (performance.now() / 300 | 0) % 2;
    for (const b of this.R?.list || []) if (!b.down && !b.gone) dot(b.w.pos, blink ? '#ff3b2f' : '#b3201a', 4.5);
    g.fillStyle = '#8fe39a'; g.font = '10px monospace'; g.fillText(new Date().toISOString().slice(11, 19), W - 58, H - 6);
  }
  // ---------- Koop ----------
  coopState() {
    const r3 = v => Math.round(v * 1000) / 1000;
    return { l: (this.R?.list || []).filter(b => !b.gone && !b.down).map(b => [b.id, b.role, r3(b.w.pos.x), r3(b.w.pos.z), r3(b.w.heading), r3(b.w.dist), b.w.act?.kind || '', b.st === 'fight' ? 1 : 0, b.carry.map(i => i.key).join(','), b.wounds.length, app_hurt(this, b)]),
      B: this.bodies.map(B => [B.id, B.role, r3(B.p.x), r3(B.p.z), r3(B.h), B.by ?? -1]), w: Object.fromEntries([...(this.R?.list || []), ...this.bodies].map(x => [x.id, x.wounds])), dn: this.S.dumpN, lid: r3(this.dump?.lid || 0),
      hud: this.R ? this.hud() : null };
  }
  coopApply(m) {
    if (!m || !this.app.coop?.guest) return; this.mir = m;
    this._hudMir = m.hud; this.S.dumpN = m.dn;
    if (this.dump) { const lid = this.dump.st.parts.lid || this.dump.st.parts.lid_l; this.dump.lid = m.lid; if (lid) lid.quaternion.copy(lid.userData.rest).multiply(_q.setFromAxisAngle(new THREE.Vector3(1, 0, 0), m.lid * -1.6)); }
    const seen = new Set();
    const pup = (id, role) => { let w = this.puppets.get(id); if (!w) { w = makePerson(this.app, role, 2.9); if (!w.model) this._tintFallback(w); placePerson(this.app, w, new THREE.Vector3(), 0); w.wn = 0; this.puppets.set(id, w); } seen.add(id); return w; };
    for (const r of m.l) { const [id, role, x, z, h, dist, ak, fight] = r, w = pup(id, role); w.tgt = { x, z, h, dist }; w.act = ak ? { kind: ak, t: .5, dur: 1, h: .6 } : null; w.fight = fight; w.lying = false; }
    for (const r of m.B) { const [id, role, x, z, h, by] = r, w = pup(id, role); w.lying = { x, z, h, by }; }
    for (const [id, w] of this.puppets) {
      if (!seen.has(id)) { removePerson(w); this.puppets.delete(id); continue; }
      const wl = m.w?.[id] || []; while (w.wn < wl.length) { const x = wl[w.wn++]; addWound(this, w, x.part, new THREE.Vector3().fromArray(x.p), new THREE.Vector3().fromArray(x.n)); }
    }
  }
  _puppetFrame(dt) {
    const app = this.app, k = 1 - Math.exp(-dt * 12);
    for (const w of this.puppets.values()) {
      if (w.lying) {
        const L = w.lying; if (L.by === app.coop.myId) { if (w.obj.parent !== app.camera) { w.obj.parent?.remove(w.obj); app.camera.add(w.obj); fpify(w.obj, true); w.obj.position.set(-.55, -.62, -.5); w.obj.rotation.set(0, Math.PI * .5, Math.PI * .5, 'YXZ'); carryPose(w); } continue; }
        if (w.obj.parent === app.camera) { unfpify(w.obj); app.camera.remove(w.obj); app.scene.add(w.obj); }
        if (L.by >= 0) { const P = app.coop.players.get(L.by); if (P?.w && w.obj.parent !== P.w.obj) { w.obj.parent?.remove(w.obj); P.w.obj.add(w.obj); w.obj.position.set(-.85, 1.42, .05); w.obj.rotation.set(0, Math.PI * .5, Math.PI * .5, 'YXZ'); carryPose(w); } continue; }
        if (w.obj.parent !== app.scene) { w.obj.parent?.remove(w.obj); app.scene.add(w.obj); }
        layDown(w, new THREE.Vector3(L.x, 0, L.z), L.h, 1); continue;
      }
      const T = w.tgt; if (!T) continue;
      w.pos.x += (T.x - w.pos.x) * k; w.pos.z += (T.z - w.pos.z) * k; w.heading = T.h; w.dist = T.dist; w.obj.position.copy(w.pos); w.obj.rotation.set(0, w.heading, 0);
      w.speedNow = 1; app.staff?._animate(w, dt);
      if (w.fight) w.parts.arm_r?.quaternion.copy(w.parts.arm_r.userData.rest).multiply(_q.setFromEuler(_e.set(-1.45, 0, -.1)));
    }
  }
  // ---------- Speichern ----------
  saveItems(list) {
    const from = new Map(); for (const b of this.R?.list || []) for (const it of b.carry) from.set(it.id, it.from || b.w.pos);
    return list.map(s => s.s === 'burglar' ? { ...s, s: 'free', ref: null, p: (from.get(s.id) || new THREE.Vector3().fromArray(s.p)).toArray().map(v => +v.toFixed(4)) } : s);
  }
  save() {
    const pl = this.app.player;
    return { ...this.S, active: this.R ? { n: this.R.n, bay: this.R.T.i } : null, dumped: this.dumpBodies || [],
      bodies: this.bodies.map(B => { const p = B.by != null ? pl.pos.clone().add(new THREE.Vector3(-Math.sin(pl.yaw), 0, -Math.cos(pl.yaw))) : B.p; return { role: B.role, p: [+p.x.toFixed(3), 0, +p.z.toFixed(3)], h: +B.h.toFixed(3), wounds: B.wounds, t0: B.t0 }; }) };
  }
  load(d) {
    this.clear(); if (!d) return;
    this.S = { ...this._fresh(), ...d }; delete this.S.active; delete this.S.bodies; delete this.S.dumped; delete this.S.plan; delete this.S.day;   // alter eigener Zeitplan (vor dem Ereignis-Planer) this.dumpBodies = d.dumped || [];
    if (this.app.coop?.guest) return;   // Gast: Figuren/Körper kommen als Spiegel (coopApply)
    for (const r of d.bodies || []) this._spawnBody(r);
    if (d.active) this.start(d.active.n, d.active.bay);   // laufender Einbruch beginnt neu
  }
  _spawnBody(r) {
    const app = this.app, w = makePerson(app, r.role || 'burglar_0', 2.9); if (!w.model) this._tintFallback(w);
    const p = new THREE.Vector3().fromArray(r.p); placePerson(app, w, p, r.h || 0);
    const B = { id: this.nextId++, role: r.role, w, p, h: r.h || 0, wounds: r.wounds || [], t0: r.t0 ?? 0, by: null, fallFrom: -99 };
    for (const x of B.wounds) addWound(this, w, x.part, new THREE.Vector3().fromArray(x.p), new THREE.Vector3().fromArray(x.n));
    this.bodies.push(B); layDown(w, p, B.h, 1); return B;
  }
  clear() {
    const app = this.app;
    for (const b of this.R?.list || []) { for (const it of b.carry) if (app.items.map.get(it.id) === it) app.items.free(it, it.from || b.w.pos.clone().setY(.5), new THREE.Quaternion()); removePerson(b.w); }
    for (const B of this.bodies) { if (B.w.obj.parent === app.camera) unfpify(B.w.obj); removePerson(B.w); }
    for (const a of this.dump?.anim || []) removePerson(a.w);
    if (this.dump) this.dump.anim = [];
    this.R = null; this.bodies = []; app.player && (app.player.slow = 1);
    for (const w of this.puppets.values()) removePerson(w); this.puppets.clear();
  }
  state() {
    const R = this.R;
    return { tonight: this.app.eco ? this.tonight() : false, night: this.S.night, count: this.S.count, dumpN: this.S.dumpN, chance: this.app.eco ? +this.chance().toFixed(3) : 0,
      raid: R ? { phase: R.phase, t: R.t, n: R.n, spawned: R.spawned, down: R.down, escaped: R.escaped, loot: { ...R.loot },
        list: R.list.map(b => ({ id: b.id, st: b.st, hp: b.hp, p: [b.w.pos.x, b.w.pos.z], carry: b.carry.length, money: b.money, wounds: b.wounds.length, gone: !!b.gone, down: !!b.down })) } : null,
      bodies: this.bodies.map(B => ({ id: B.id, p: [B.p.x, B.p.z], by: B.by, wounds: B.wounds.length })), last: this.last || null };
  }
}
const app_hurt = (self, b) => self.app.time - b.hurtT < .35 ? 1 : 0;
// Einschusswunde: dunkelroter Einschuss mit blutigem Rand am Körperteil (folgt der Animation)
function addWound(self, w, part, local, nrm) {
  const g = w.parts[part]; if (!g) return;
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), nrm.clone().normalize());
  const rim = new THREE.Mesh(self.rimGeo, self.woundRim); rim.position.copy(local).addScaledVector(nrm, .003); rim.quaternion.copy(q); rim.rotateZ(Math.random() * 6); rim.scale.set(1, .7 + Math.random() * .5, 1);
  const hole = new THREE.Mesh(self.woundGeo, self.woundMat); hole.position.copy(local).addScaledVector(nrm, .005); hole.quaternion.copy(q);
  for (const m of [rim, hole]) { m.userData.wound = 1; m.userData.noBatch = 1; m.castShadow = false; g.add(m); }
}
// Liegepose: auf dem Rücken (k 0 → 1 = Fallen), Arme seitlich, Beine leicht gespreizt
function layDown(w, p, h, k) {
  const R = (n, x, y, z) => { const g = w.parts[n]; if (g) g.quaternion.copy(g.userData.rest).multiply(_q.setFromEuler(_e.set(x * k, y * k, z * k))); };
  for (const n of PARTS) { const g = w.parts[n]; if (g) { g.quaternion.copy(g.userData.rest); if (g.userData.restP) g.position.copy(g.userData.restP); } }
  R('arm_l', -.2, 0, 1.15); R('arm_r', -.2, 0, -1.25); R('forearm_l', -.5, 0, .2); R('forearm_r', -.3, 0, -.15);
  R('leg_l', .05, 0, .16); R('leg_r', 0, 0, -.12); R('shin_l', .25, 0, 0); R('shin_r', .1, 0, 0); R('head', .15, .5, 0);
  const fall = -Math.PI / 2 * k;
  w.obj.position.set(p.x, .12 * k, p.z); w.obj.rotation.set(fall, h, 0, 'YXZ');
  w.pos.set(p.x, 0, p.z); w.heading = h;
}
function carryPose(w) {
  const R = (n, x, y, z) => { const g = w.parts[n]; if (g) g.quaternion.copy(g.userData.rest).multiply(_q.setFromEuler(_e.set(x, y, z))); };
  for (const n of PARTS) { const g = w.parts[n]; if (g) g.quaternion.copy(g.userData.rest); }
  R('arm_l', .3, 0, .2); R('arm_r', .3, 0, -.2); R('torso', .5, 0, 0); R('head', .5, 0, 0); R('leg_l', -.2, 0, 0); R('shin_l', .6, 0, 0); R('shin_r', .4, 0, 0);
}
void LEVELS; void TURN; void kindOf;
