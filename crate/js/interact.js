// Zielen und Handeln: Strahl aus der Bildmitte, Hand (Stapel einer Warenart), Kiste tragen.
// Linke Maus = aufheben (halten: gleiche Ware aus derselben Umgebung nachsammeln, siehe „Sammeln“) · Rechte Maus = ablegen/einsetzen (halten: weiter) · G = werfen · Q = alles ausschütten
// E = benutzen (Laptop, Schacht, Deckel, Montage, Lkw) · F = Mod abnehmen · T = ordentlich einräumen · Tab = Laptop · V = ansehen (hands.js)
// Tragen (Leon 02.12.2026): ein Stapel zwischen beiden Händen, nur eine Warenart (groupKey; Waffen mit verschiedenen Mods = eine Art),
// Platz eco.handCap() (gleiche Waffen als Bündel, data.js handLoad/bundleMax). `hand` = der Stapel (Liste), `allHand()` = Kopie davon.
// (Früher zwei Hände mit je einer Art und Taste X – entfallen; alte Stände mit zwei Arten: loadHand legt die zweite vor den Spieler.)
// Ereignisse für die Hände (hands.js): pick, put, throw, carry, placeCase, lid {open}, asmStep, attach, unmod, lever
import * as THREE from 'three';
import * as A from './assets.js';
import { G } from './physics.js';
import { kindOf, WEAPONS, MODS, fitsMod, groupKey, partOf, handLoad, slotLabel } from './data.js';
import { restQuat } from './stations.js';
import { sameKind } from './items.js';
import { moving } from './tidy.js';

const GATHER_T = .2, GATHER_R = 1.0, VIEW_W = 5;   // Sammeln: Takt je Stück (s), Umkreis auf dem Boden (m)
const REACH = 3.2, RAY_GROUPS = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK);
const _v = new THREE.Vector3(), _q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0);

export class Interact {
  constructor(app) {
    this.app = app; this._hand = []; this.carry = null; this.target = null; this.lmb = false; this.rmb = false; this.rep = 0; this.pour = 0;
    this.view = new THREE.Group(); app.camera.add(this.view); this.viewKind = null; this.sway = 0;
    const dom = app.renderer.domElement;
    dom.addEventListener('mousedown', e => {
      if (!app.player.locked) return;
      if (e.button === 0) { this.lmb = true; this.rep = 0; this.lmbN = this.handCount(); this.primary(true); }
      if (e.button === 2) { this.rmb = true; this.rep = 0; this.secondary(); }
    });
    addEventListener('keyup', e => { if (e.code === 'KeyE') this.eHeld = false; });
    addEventListener('blur', () => { this.eHeld = false; });
    addEventListener('mouseup', e => { if (e.button === 0) { this.lmb = false; this.gather = null; this.holdMode = null; } if (e.button === 2) this.rmb = false; });
    addEventListener('blur', () => { this.lmb = false; this.gather = null; this.holdMode = null; });
    dom.addEventListener('contextmenu', e => e.preventDefault());
    addEventListener('keydown', e => {
      if (!app.player.locked || e.repeat) return;
      if (this._hook('key', e.code)) return;
      if (e.code === 'KeyE') { this.eHeld = true; this.app.hands?.poke?.(); this.use(); }   // Hand zum Bedienten (hands.js)
      else if (e.code === 'KeyG') this.throwOne();
      else if (e.code === 'KeyQ') this.pour = this.hand.length;
      else if (e.code === 'KeyF') this.unmod();
      else if (e.code === 'KeyT') this.tidy();
    });
  }
  // Erweiterungen zuerst fragen (app.hooks); true = erledigt
  _hook(fn, arg) { for (const h of this.app.hooks) if (h[fn] && (arg !== undefined ? h[fn](arg, this) : h[fn](this))) return true; return false; }
  // ---------- Stapel zwischen den Händen ----------
  get hand() { return this._hand; }
  set hand(v) { this._hand = (v || []).slice(); this.viewKind = null; }   // Koop/Neues Spiel/Spieler-Tausch: Liste übernehmen
  // Laden: nur die erste Warenart bleibt in den Händen, alles andere (alte Stände mit zwei Händen) liegt danach vor dem Spieler
  loadHand(v) {
    const list = v || [], g = list.length ? groupKey(list[0].key) : null, keep = list.filter(it => groupKey(it.key) === g), rest = list.filter(it => groupKey(it.key) !== g);
    this.hand = keep;
    const pl = this.app.player, f = new THREE.Vector3(-Math.sin(pl.yaw || 0), 0, -Math.cos(pl.yaw || 0));
    rest.forEach((it, k) => this.app.items.free(it, pl.pos.clone().addScaledVector(f, .8).add(new THREE.Vector3((k % 3 - 1) * .25, .3 + Math.floor(k / 3) * .2, 0)), new THREE.Quaternion()));
    return rest.length;
  }
  allHand() { return this._hand.slice(); }   // Kopie (Koop, Speichern)
  handCount() { return this._hand.length; }
  handWeight() { return handLoad(this._hand); }   // gleiche Waffen als Bündel (data.js handLoad)
  handKind() { return this._hand[0] || null; }
  // ---------- Zielen ----------
  aim() {
    const cam = this.app.camera, o = cam.getWorldPosition(new THREE.Vector3()), d = cam.getWorldDirection(new THREE.Vector3());
    const hit = this.app.phys.ray(o, d, REACH + .6, RAY_GROUPS);
    this.origin = o; this.dir = d;
    this.target = hit && hit.toi <= REACH ? hit : null; this.far = hit;
    return this.target;
  }
  tItem() { const o = this.target?.owner; return o && o.K && this.app.items.map.get(o.id) === o ? o : null; }
  tCase() { const o = this.target?.owner; return o?.type === 'case' ? o.C : null; }
  tStation() { const o = this.target?.owner; return o && o.type && o.obj ? o : null; }
  tTruck() { const o = this.target?.owner; return o?.type === 'truck' ? o.T : null; }
  benchFor() {
    const it = this.tItem(), st = this.tStation();
    if (it && (it.state === 'mount' || it.state === 'bench')) return this.app.stations.benches[it.ref.bench];
    if (st?.type === 'bench') return this.app.stations.benchOf(st);
    return null;
  }
  // ---------- Linke Maus: aufheben / schießen ----------
  // arm = Mausdruck: was dabei aufgehoben wird, legt die Umgebung für das Sammeln fest (LMB halten)
  primary(arm = false) {
    if (arm) { this.gather = null; this.holdMode = null; }
    this._arm = arm;
    try { return this._primary(); } finally { this._arm = false; if (arm) this.holdMode = this.gather ? 'gather' : 'repeat'; }
  }
  // gehaltene LMB, ein Schritt (eigener Takt in update; Koop-Gast: Host ruft das mit 'lhold' auf):
  // nach einem Aufheben mit Umgebung wird gesammelt, sonst wie früher wiederholt (Schießstand: Dauerfeuer, Ware im Ziel aufheben)
  holdStep() {
    if (this.holdMode === 'gather') return this.gatherStep();
    if (this.holdMode === 'done') return false;
    return this.primary();
  }
  _primary() {
    if (this._hook('primary')) return;
    const S = this.app.stations, h = this.handKind();
    if (h && h.key.startsWith('w:') && S.canShoot(this.app.player.pos) && !this.tItem()) { S.shoot(this.origin, this.dir, h); this.rep = -.12; return; }
    if (this.carry) return;
    const it = this.tItem();
    if (it) return this.take(it);
    this._arm = false;   // Tablett/Teil von der Werkbank: kein Sammeln
    { const b = this.benchFor(); if (b?.cur && !b.cur.used && !b.asm && !it) { const tr = S.takeTray(b); if (tr) { this.app.items.free(tr, this.app.player.pos.clone().setY(1), new THREE.Quaternion()); if (!this.take(tr)) S.addTray(b, tr, true); } return; } }   // offenes Tablett zuklappen und mitnehmen
    { const b = this.benchFor(); if (b?.parts && !b.asm) { const p = S.takePart(b); if (p) { this.app.items.free(p, this.app.player.pos.clone().setY(1), new THREE.Quaternion()); if (!this.take(p)) S.addPart(b, p, true); } return; } }
    const C = this.tCase();
    if (C && C.sealed && !this.handCount() && !C.truck) {
      if (this.app.cases.pick(C)) { this.carry = C; this.app.camera.add(C.obj); C.obj.position.set(0, -.72, -1.05); C.obj.quaternion.identity(); this.app.player.slow = .72; this.app.audio?.play('lift'); this.app.events?.('carry'); }
      return;
    }
    if (C && C.sealed) this.app.ui?.toast(this.app.t('toast.handsFull'), 'bad');
  }
  take(it, quiet = false) {
    if (this._reserved(it)) { if (!quiet) { this.app.ui?.toast(this.app.t('toast.reserved'), 'bad'); this.app.audio?.play('deny'); } return false; }   // gerade von Automat/Personal unterwegs
    const err = this._room(it);
    if (err) { this.app.ui?.toast(this.app.t(err.k, err.v), 'bad'); this.app.audio?.play('deny'); return false; }
    const src = this._arm ? this._srcOf(it) : null;   // Umgebung vor dem Aufheben merken (Sammeln)
    if (it.state === 'mount') this.app.stations.unhang(it);
    if (it.state === 'bench') this.app.stations.releaseBench(it);   // Tablett-Fach, Mod-Schale, Leergut
    this.app.items.stash(it, 'hand'); this._hand.push(it); this._view(); this.app.events?.('pick', { key: it.key });
    this.app.audio?.play('pick', { n: this.gather?.n, key: it.key });
    if (this._arm) { this._arm = false; this.gather = src ? { g: groupKey(it.key), src, n: 0, t: 0, at: it.pose.p.clone() } : null; }
    return true;
  }
  _reserved(it) { return !!(this.app.automation?.busyIt?.has(it.id) || this.app.staff?.res?.has('i' + it.id)); }
  // passt das Stück noch auf den Stapel? null = ja, sonst Meldung {k, v}: andere Warenart (Einzelteile einer Waffe = eine Art, Mods egal),
  // Platz voll (eco.handCap), Waffen-Bündel voll (eco.bundleMax). list = Stapel, gegen den geprüft wird (fitMax)
  _room(it, list = this._hand) {
    if (list.length && groupKey(list[0].key) !== groupKey(it.key)) return { k: 'toast.oneKind' };
    const eco = this.app.eco, cap = eco.handCap(), k = kindOf(it.key), next = list.concat(it);
    if (k.t === 'w' && next.every(x => x.key === it.key) && eco.bundleMax && next.length > eco.bundleMax(k.cls)) return { k: 'toast.bundleFull', v: { n: eco.bundleMax(k.cls) } };
    if (handLoad(next) > cap + 1e-6) return { k: 'toast.handFull', v: { n: cap } };
    return null;
  }
  // wie viele Stücke dieser Art der Stapel höchstens fassen kann – für den Zähler „3 / 8“ (0 = andere Art in den Händen)
  fitMax(it) {
    if (this._hand.length && groupKey(this._hand[0].key) !== groupKey(it.key)) return 0;
    const tmp = this._hand.slice(); while (tmp.length < 64 && !this._room(it, tmp)) tmp.push(it);
    return tmp.length;
  }
  // ---------- Sammeln (Leon 02.12.2026): LMB halten nimmt nacheinander gleiche Ware aus derselben Umgebung ----------
  // Umgebung eines Stücks (vor dem Aufheben bestimmt) → Funktion, die die Ware dieser Umgebung liefert:
  //   Werkbank-Fach/Mod-Schale/Leergut (gleiche Liste) · Lochwand der Werkbank · Holzkiste · Sammelkiste · offene Auftragskiste (nur dieselbe) ·
  //   Regalfach · Abladefläche · sonst Boden im Umkreis GATHER_R. Ware in Kisten/Fächern zählt nie zur Abladefläche oder zum Boden.
  _srcOf(it) {
    const a = this.app, all = () => a.items.map.values();
    if (it.state === 'bench') { const r = it.ref || {}; return () => [...all()].filter(x => x.state === 'bench' && x.ref?.bench === r.bench && x.ref?.at === r.at); }
    if (it.state === 'mount') { const b = it.ref?.bench; return () => [...all()].filter(x => x.state === 'mount' && x.ref?.bench === b); }
    if (it.state !== 'free') return null;
    const WC = a.woodcrate, W = WC?.crateOf(it); if (W) return () => WC.itemsIn(W);
    const TO = a.tote, T = TO?.list?.find(T => TO._inside(T, it)); if (T) return () => TO.itemsIn(T);
    const CS = a.cases, C = CS?.all().find(C => !C.sealed && C.state === 'world' && CS.itemsIn(C).includes(it)); if (C) return () => C.sealed || C.state !== 'world' ? [] : CS.itemsIn(C);
    const Z = a.zones, sl = Z && Z.slots().concat(Z.xslots?.() || []).find(s => Z._inside(s, it)); if (sl) return () => Z.itemsIn(sl).filter(x => !CS?.all().some(C => CS.itemsIn(C).includes(x)));
    const inBox = x => WC?.holds(x) || TO?.holds(x) || (CS && CS.all().some(C => !C.sealed && C.state === 'world' && C.obj.position.distanceTo(x.pose.p) < 1.2 && CS.itemsIn(C).includes(x))) || (Z && Z.slots().some(s => Z._inside(s, x)));
    const pad = a.world.spots?.spot_pad, R = +(pad?.ud?.r || 2.5) + .3, p = it.pose.p;
    if (pad && Math.hypot(p.x - pad.p.x, p.z - pad.p.z) < R && p.y < 1.2)
      return () => [...all()].filter(x => x.state === 'free' && Math.hypot(x.pose.p.x - pad.p.x, x.pose.p.z - pad.p.z) < R && x.pose.p.y < 1.2 && !inBox(x));
    const c = p.clone();
    return () => [...all()].filter(x => x.state === 'free' && Math.hypot(x.pose.p.x - c.x, x.pose.p.z - c.z) < GATHER_R && Math.abs(x.pose.p.y - c.y) < .45 && !inBox(x));
  }
  // nächstes gleiches Stück der Umgebung: frei (nicht reserviert, nicht im Fall), in Reichweite, oben liegendes und nahes zuerst
  _nextGather(G) {
    const a = this.app, eye = this.origin || a.camera.getWorldPosition(_v), air = new Set((a.stations?.chuteAir || []).map(x => x.it));
    let best = null, bs = 1e9;
    for (const x of G.src()) {
      if (groupKey(x.key) !== G.g || this._reserved(x) || air.has(x) || (x.state === 'free' && moving(x))) continue;
      const d = x.pose.p.distanceTo(eye); if (d > REACH + .6) continue;
      const sc = x.pose.p.distanceTo(G.at) - x.pose.p.y * .5;
      if (sc < bs) { bs = sc; best = x; }
    }
    return best;
  }
  // ein Sammelschritt (gehaltene LMB): true = ein Stück genommen; hört auf, wenn nichts mehr da ist oder die Hand voll ist
  gatherStep() {
    const G = this.gather; if (!G || this.carry) return false;
    const end = () => { this.gather = null; this.holdMode = 'done'; return false; };
    const x = this._nextGather(G); if (!x) return end();
    const err = this._room(x);
    if (err) { this.app.ui?.toast(this.app.t(err.k, err.v), 'bad'); this.app.audio?.play('deny'); return end(); }   // Hand voll: Meldung einmal, dann Schluss
    G.n++; if (!this.take(x, true)) return end();
    G.at.copy(x.pose.p); this.app.events?.('gather', { key: x.key, n: G.n });
    return true;
  }
  // Zähler fürs HUD, solange LMB nach einem Sammel-Aufheben gehalten wird: { n (Stück in den Händen), max }
  gatherHud() {
    if (!this.lmb) return null;
    const h = this._hand;
    if (!h.length || !(this.gather || this.holdMode === 'done' || this.app.coop?.guest && this.handCount() > (this.lmbN ?? 1e9))) return null;   // bleibt stehen, bis losgelassen wird
    return { n: h.length, max: this.fitMax(h[0]) };
  }
  // ---------- Rechte Maus: ablegen / einsetzen ----------
  secondary() {
    if (this._hook('secondary')) return;
    if (this.carry) return this.placeCase();
    const h = this.handKind(); if (!h) return;
    const S = this.app.stations, b = this.benchFor(), st = this.tStation(), k = kindOf(h.key);
    if (b && !b.asm) {
      // Lochwand: Bausatz → Schraubstock (fertig hängt sie sich auf), Waffe → nächster freier Haken, Mod → angezielte Waffe
      const tw = this.tItem(), tgt = tw?.state === 'mount' ? tw : null;
      // Teilesatz-Tablett: Platte frei → aufklappen, sonst in ein freies Fach darunter (bei vollen Händen alle, solange Platz)
      if (k.t === 'k') {
        let n = 0; for (const x of this.hand.filter(y => y.key.startsWith('k:'))) { if (!S.addTray(b, x, n > 0)) break; this._fromHand(x); n++; }
        if (!n) { this.app.ui?.toast(this.app.t('bench.traysFull'), 'bad'); this.app.audio?.play('deny'); }
        return;
      }
      if (k.t === 'm' && !tgt) {   // Aufsatz in die Mod-Schale (wird nach dem Bau passend zum Auftrag angebaut)
        if (S.addMod(b, h)) { this._fromHand(h); this.app.events?.('modTray'); } else { this.app.ui?.toast(this.app.t('bench.modsFull'), 'bad'); this.app.audio?.play('deny'); }
        return;
      }
      if (k.t === 'p') {   // Einzelteil auf die Ablage; vollständiger Satz → Montage startet
        // aus der Hand das Teil wählen, das noch fehlt (Hand trägt die Teile einer Waffe)
        const pick = b.parts && b.parts.wid === k.wid ? this.hand.find(x => !b.parts.have.includes(partOf(x.key).part)) || h : h;
        const r = S.addPart(b, pick);
        if (!r.ok) { this.app.ui?.toast(this.app.t('bench.part.' + r.err, { name: WEAPONS[r.wid || b.parts?.wid]?.name || '' }), 'bad'); this.app.audio?.play('deny'); return; }
        this._fromHand(pick); this.app.events?.(r.done ? 'kit' : 'part', { wid: r.wid });
        return;
      }
      if (k.t === 'w') { if (S.hangOn(b, h)) this._fromHand(h); return; }
      if (k.t === 'm' && tgt) { if (S.attachMod(b, h, tgt)) { this._fromHand(h); this.app.items.remove(h); this.app.events?.('attach'); } return; }
    }
    if (st?.type === 'pegwall' && k.t === 'w') { const wall = S.walls.find(w => w.st === st); if (wall && S.hang(wall, h)) this._fromHand(h); return; }
    this.placeOne(h);
  }
  _fromHand(it) {
    const i = this._hand.indexOf(it); if (i >= 0) this._hand.splice(i, 1);
    this._view();
  }
  // Ablageort vor dem Spieler (Treffer oder 1,2 m vor den Füßen)
  // Offene Auftragskiste, auf die (oder knapp daneben/auf den Deckel) gezielt wird → Ware landet sicher darin
  _caseMagnet() {
    const t = this.target, tc = this.tCase(); if (tc && !tc.sealed) return tc;
    const ray = new THREE.Ray(this.origin, this.dir); let best = null, bd = 1e9;
    for (const C of this.app.cases.all()) {
      if (C.sealed || C.carried || C.state !== 'world' || !C.body) continue;
      const I = this.app.cases.inner(C); if (I.c.distanceTo(this.app.player.pos) > 4) continue;
      const inv = I.q.clone().invert(), P = t ? t.point : this.origin.clone().addScaledVector(this.dir, 2);
      const l = P.clone().sub(I.c).applyQuaternion(inv);
      const near = Math.abs(l.x) < I.h.x + .4 && Math.abs(l.z) < I.h.z + .4 && P.y < I.c.y + 1.7;   // Treffer auf Kiste, Deckel oder knapp dahinter
      const rd = ray.distanceToPoint(I.c);                                                           // Blick knapp über die Kiste
      if (!near && rd > .55) continue;
      const d = near ? 0 : rd; if (d < bd) { bd = d; best = C; }
    }
    return best;
  }
  _spot(it, yawJ = 0) {
    const t = this.target || null, yaw = this.app.player.yaw + yawJ;
    const MC = !this.carry && this._caseMagnet();
    if (MC) {
      // über dem Innenraum, längs zur Kiste ausgerichtet, leicht gestreut, dann hineinfallen lassen
      const I = this.app.cases.inner(MC), cy = new THREE.Euler().setFromQuaternion(I.q, 'YXZ').y, f0 = it.K.size;
      const q = restQuat(it.key, cy + (Math.random() < .5 ? 0 : Math.PI)), hh = (kindOf(it.key).rest === 'side' ? f0.z : f0.y) / 2;
      const jx = Math.max(0, I.h.x - .06 - f0.x / 2) * (Math.random() * 2 - 1), jz = Math.max(0, I.h.z - .06 - (kindOf(it.key).rest === 'side' ? f0.y : f0.z) / 2) * (Math.random() * 2 - 1);
      const p = new THREE.Vector3(jx, 0, jz).applyQuaternion(I.q).add(I.c); p.y = I.floor.y + I.h.y * 2 + hh + .05;
      p.sub(it.K.center.clone().applyQuaternion(q));
      for (let k = 0; k < 12 && this.app.phys.overlaps(it.K.boxes, p, q); k++) p.y += Math.max(.03, hh * .6);
      return { p, q, case: MC };
    }
    const q = restQuat(it.key, yaw), f = it.K.size, hh = (kindOf(it.key).rest === 'side' ? f.z : f.y) / 2;
    let p, n, wn = null;
    if (t) { p = t.point.clone(); n = t.normal.clone(); if (n.y < .5) { wn = n.clone().setY(0).normalize(); p.addScaledVector(n, Math.max(f.x, f.z) * .5 + .05); n = UP; } }
    else { p = this.origin.clone().addScaledVector(this.dir, 1.4); p.y = Math.max(p.y, .3); n = UP; }
    p.addScaledVector(n, hh + .02).sub(it.K.center.clone().applyQuaternion(q));
    // an einer Wand mit Einbauten davor (Westenständer, Ecke, Regal): erst zum Spieler hin (dort ist sicher Platz) statt hochzuheben –
    // sonst wandert die Ware über Bord/Decke und ist verschwunden; danach fällt sie davor zu Boden
    const solid = x => this.app.phys.overlaps(it.K.boxes, x, q, (0xffff << 16) | G.STATIC);
    if (wn && solid(p)) {   // auch seitlich suchen (Ecken: Seitenwand)
      const to = this.origin.clone().sub(p).setY(0), max = to.length() - .35; to.normalize(); const side = new THREE.Vector3(-to.z, 0, to.x);
      let ok = null;
      for (let d = 0; d <= max && !ok; d += .1) for (const sd of [0, .1, -.1, .2, -.2, .3, -.3, .45, -.45]) { const c = p.clone().addScaledVector(to, d).addScaledVector(side, sd); if (!solid(c)) { ok = c; break; } }
      if (ok) p.copy(ok);
    }
    // nicht in andere Ware hinein ablegen: so lange anheben, bis frei
    for (let k = 0; k < 12 && this.app.phys.overlaps(it.K.boxes, p, q); k++) p.y += Math.max(.03, hh * .6);
    return { p, q };
  }
  placeOne(it, vel = null) {
    const s = this._spot(it, (Math.random() - .5) * .25), p = this._clear(it, s.p, s.q);
    this._fromHand(it); this.app.items.free(it, p, s.q, vel ? { lin: vel, ang: { x: (Math.random() - .5) * 6, y: (Math.random() - .5) * 6, z: (Math.random() - .5) * 6 } } : {});
    this.app.audio?.play('put', { key: it.key }); this.app.events?.('put', { key: it.key });
  }
  throwOne() {
    const it = this.hand[this.hand.length - 1]; if (!it) return;
    const q = restQuat(it.key, this.app.player.yaw);
    const want = this.origin.clone().addScaledVector(this.dir, .7).add(new THREE.Vector3(0, -.15, 0)).sub(it.K.center.clone().applyQuaternion(q));
    const p = this._clear(it, want, q);
    // dicht vor einer Wand: nicht hineinschleudern, nur fallen lassen (sonst prallt es durch die dünne Kollision)
    const room = p.distanceTo(want) < .05, v = room ? this.dir.clone().multiplyScalar(7.5).add(new THREE.Vector3(0, 1.2, 0)) : new THREE.Vector3(0, -.5, 0);
    this._fromHand(it);
    this.app.items.free(it, p, q, { lin: v, ang: room ? { x: (Math.random() - .5) * 10, y: (Math.random() - .5) * 10, z: (Math.random() - .5) * 10 } : null });
    this.app.audio?.play('whoosh'); this.app.events?.('throw', { key: it.key });
  }
  // Startlage ohne feste Geometrie (Leon 03.12.2026: geworfene Ware verschwand – sie entstand 0,7 m vor dem Auge in der Wand und blieb
  // darin stecken oder fiel dahinter). Strahl vom Auge zur Teilmitte; liegt davor eine Wand/Regal/Kiste/Lkw, näher heran; schneidet das Teil
  // dort noch etwas, schrittweise zum Auge und zuletzt vor die Füße.
  _clear(it, p, q) {
    const SOLID = (0xffff << 16) | (G.STATIC | G.CASE | G.TRUCK), O = this.origin, c = it.K.center.clone().applyQuaternion(q), solid = x => this.app.phys.overlaps(it.K.boxes, x, q, SOLID);
    const mid = p.clone().add(c), d = mid.clone().sub(O), L = d.length(); if (L < 1e-4) return p; d.normalize();
    const r = Math.min(.6, Math.max(it.K.size.x, it.K.size.y, it.K.size.z) * .5);
    let out = p.clone();
    const hit = this.app.phys.ray(O, d, L + r, SOLID);
    if (hit && hit.toi < L + r) out = O.clone().addScaledVector(d, Math.max(.05, hit.toi - r - .03)).sub(c);
    if (!solid(out)) return out;
    for (let k = 1; k <= 6; k++) { const x = out.clone().lerp(O.clone().sub(c), k / 6); if (!solid(x)) return x; }
    // Kopf steckt quasi in der Wand: vor die Füße, ein Stück zurück
    const pl = this.app.player, back = new THREE.Vector3(Math.sin(pl.yaw), 0, Math.cos(pl.yaw));
    for (const k of [0, .3, .6, .9]) { const x = pl.pos.clone().addScaledVector(back, k).setY(.35 + it.K.size.y).sub(c); if (!solid(x)) return x; }
    return out;
  }
  placeCase() {
    const C = this.carry, t = this.target;
    let p;
    if (t && t.normal.y > .55) p = t.point.clone().add(new THREE.Vector3(0, .04, 0));
    else { p = this.app.player.pos.clone().add(new THREE.Vector3(-Math.sin(this.app.player.yaw), 0, -Math.cos(this.app.player.yaw)).multiplyScalar(1.3)); p.y += .05; }
    if (p.distanceTo(this.app.player.pos) < .75) { this.app.ui?.toast(this.app.t('toast.tooClose'), 'bad'); return; }
    const q = new THREE.Quaternion().setFromAxisAngle(UP, this.app.player.yaw);
    // nicht unter/in den Lkw, unter Regalböden oder in Wände (sonst klemmt die Kiste unter der Pritsche)
    if (this.app.cases.fits && !this.app.cases.fits(p, q)) { this.app.ui?.toast(this.app.t('toast.noRoom'), 'bad'); this.app.audio?.play('deny'); return; }
    this.app.camera.remove(C.obj); this.app.scene.add(C.obj); this.app.cases.drop(C, p, q);
    this.carry = null; this.app.player.slow = 1; this.app.audio?.play('thud'); this.app.events?.('placeCase', { C });
  }
  // ---------- Tasten ----------
  use() {
    if (this._hook('use')) return;
    const S = this.app.stations, st = this.tStation(), C = this.tCase(), T = this.tTruck(), b = this.benchFor();
    if (b && (b.asm || b.cur) && !this.app.eco.has('driver')) { b.hold = this.app.remoteActor ? 1e9 : .3; this.app.events?.('asmStep'); return; }   // Koop-Gast: ein Druck baut die ganze Waffe (E-Halten kommt nicht über das Netz)   // E halten baut (stations._updateBench liest eHeld)
    if (C) {
      const r = this.app.cases.toggle(C); if (r.ok) this.app.events?.('lid', { open: !r.sealed });
      if (!r.ok && r.err) { this.app.ui?.toast(this.app.t(r.err === 'extra' ? 'toast.caseExtra' : 'toast.caseMissing'), 'bad'); this.app.audio?.play('deny'); }
      else if (r.sealed) { this.app.ui?.toast(this.app.t('toast.sealed'), 'good'); this.app.events?.('sealed', { C }); }
      return;
    }
    if (T) { const r = S.dispatch(T); this.app.ui?.toast(this.app.t(r.ok ? 'toast.dispatched' : 'toast.dispatch.' + (r.err || 'x'), r), r.ok ? 'good' : 'bad'); if (r.ok) this.app.events?.('dispatched'); return; }
    if (!st) return;
    if (st.type === 'desk') return this.app.ui?.openLaptop();
    if (st.type === 'chute') { if (!S.releaseChute()) this.app.ui?.toast(this.app.t(S.dropping ? 'toast.dropping' : 'toast.chuteEmpty'), ''); else this.app.events?.('lever'); return; }
    if (st.type === 'chutepanel') {   // Schaltpult: Hebel ziehen bzw. mit Band Automatik ↔ Hand (stations.pullLever)
      const r = S.pullLever();
      if (r.mode) this.app.ui?.toast(this.app.t(r.mode === 'auto' ? 'panel.toast.auto' : 'panel.toast.hand'), 'info');
      else if (!r.ok && r.err !== 'busy') this.app.ui?.toast(this.app.t(r.err === 'dropping' ? 'toast.dropping' : 'toast.chuteEmpty'), '');
      return;
    }
  }
  unmod() { const it = this.tItem(), b = this.benchFor(); if (b && it?.state === 'mount') { this.app.stations.removeMod(b, it); this.app.events?.('unmod'); } }
  tidy() {
    const C = this.tCase(); if (C) return this.app.cases.tidy(C);
    const st = this.tStation(), it = this.tItem();
    const rack = st?.type === 'rack' ? st : it ? this.app.stations.racks.find(r => r.obj.position.distanceTo(it.pose.p) < 2.2) : null;
    if (rack && this.target) { const n = this.app.stations.tidySlot(rack, this.target.point); if (n) this.app.audio?.play('tidy'); }
  }
  // ---------- Ansicht in der Hand ----------
  _view() {
    const h = this.handKind(), nv = h ? Math.min(this.hand.length, h.key.startsWith('w:') ? VIEW_W : 4) : 0;   // Waffen-Bündel: bis VIEW_W sichtbar
    const id = h ? h.K.id + '#' + nv : '-';
    if (id === this.viewKind) return; this.viewKind = id;
    this.view.clear(); if (!h) { this.app.hands?.layout(null); return; }
    const k = kindOf(h.key), n = nv, ms = [];
    for (let i = 0; i < n; i++) { const m = A.kindMesh(h.K); m.traverse(o => { if (o.isMesh) { o.castShadow = false; o.renderOrder = 2; } }); ms.push(m); this.view.add(m); }
    if (this.app.hands?.layout(ms, h.K, k)) return;   // eigene Hände (hands.js) halten die Ware
    for (let i = 0; i < n; i++) {
      const m = ms[i], s = k.t === 'w' ? .85 : 1;
      m.scale.setScalar(s);
      if (k.t === 'w') { m.rotation.set(.04, Math.PI / 2 + .1, -i * .12); m.position.set(.2 + i * .03, -.24 - i * .025, -.42 - i * .03); }
      else { m.rotation.set(.25, .4, 0); m.position.set(.3 - i * .02, -.3 + i * (h.K.size.y + .005), -.55); m.position.sub(h.K.center.clone().multiplyScalar(s)); }
    }
  }
  // ---------- pro Bild ----------
  update(dt) {
    this.aim();
    this.rep += dt * (this.app.consume ? this.app.consume.fx('work', 0, 1) : 1);   // Kaffee: Einsammeln/Ablegen beim Halten 25 % schneller
    if (this.lmb && this.app.coop?.guest) { if (this.rep > GATHER_T) { this.rep = 0; this.app.coop.sync?.send('lhold'); } }   // Koop-Gast: Host sammelt/wiederholt
    else if (this.lmb && this.holdMode === 'gather') { if (this.rep > GATHER_T) { this.rep = 0; this.gatherStep(); } }
    else if (this.rep > .14) {
      if (this.lmb) { this.rep = 0; this.holdStep(); }
      else if (this.rmb && !this.carry) { this.rep = 0; this.secondary(); }
    }
    if (this.pour > 0) { this.pourT = (this.pourT || 0) + dt; while (this.pourT > .06 && this.pour > 0 && this.hand.length) { this.pourT -= .06; this.pour--; this.placeOne(this.hand[this.hand.length - 1]); } if (!this.hand.length) this.pour = 0; }
    // Handbewegung (mit eigenen Händen übernimmt hands.js Wippen, Nachziehen und Kistenlage)
    if (this.app.hands) return;
    const p = this.app.player; this.sway += dt; const bob = Math.sin(p.bob) * .012;
    this.view.position.set(0, bob - (p.kick || 0) * .03, p.kick * .06);
    if (this.carry) this.carry.obj.position.set(0, -.72 + bob, -1.05);
  }
  // Text für die Hinweiszeile: {title, sub, keys:[[taste, text]]}
  prompt() { const P = this._prompt(); for (const hk of this.app.hooks) hk.promptAdd?.(this, P); return P; }   // promptAdd: Zusatztasten anderer Module (consume.js: F essen)
  _prompt() {
    const t = this.app.t, S = this.app.stations, h = this.handKind(), it = this.tItem(), C = this.tCase(), T = this.tTruck(), st = this.tStation(), b = this.benchFor();
    const keys = [], P = { title: '', sub: '', keys };
    for (const hk of this.app.hooks) if (hk.prompt && hk.prompt(this, P)) return P;
    if (this.carry) { P.title = t('hud.carrying'); keys.push(['RMB', t('key.placeCase')]); return P; }
    if (h && h.key.startsWith('w:') && S.canShoot(p(this.app))) keys.push(['LMB', t('key.shoot')]);
    if (it) {
      P.title = itemName(t, it); if (it.state === 'mount') P.sub = benchSlots(t, it);
      if (it.state === 'bench') P.sub = t(it.ref.at === 'bay' ? 'bench.inBay' : it.ref.at === 'mt' ? 'bench.inModTray' : 'bench.inEmpties', { n: it.ref.i + 1 });
      keys.push(['LMB', t(!h || groupKey(h.key) === groupKey(it.key) ? 'key.takeHold' : 'key.take')]);
      if (it.state === 'mount' && h && kindOf(h.key).t === 'm') keys.push(['RMB', fitsMod(it.key.slice(2), kindOf(h.key).id) ? t('key.attach') : t('key.noFit')]);
      if (it.state === 'mount' && it.mods.length) keys.push(['F', t('key.unmod')]);
    } else if (C) {
      const s = this.app.cases.status(C), c = this.app.eco.contract(C.cid);
      P.title = t('hud.case', { n: String(C.cid).padStart(3, '0') }) + (c ? ' · ' + t('client.' + c.client) : '');
      P.sub = C.sealed ? t('hud.sealed') : s.done ? t('hud.caseReady') : t('hud.caseMissing', { n: s.rem.reduce((a, r) => a + r.qty, 0) });
      P.list = C.sealed ? null : s.rem.map(r => r.qty + '× ' + lineName(t, r)).concat(s.extra.map(e => '✕ ' + lineName(t, e)));
      keys.push(['E', C.sealed ? t('key.open') : t('key.close')]);
      if (C.sealed && !this.handCount()) keys.push(['LMB', t('key.carry')]);
      if (!C.sealed) keys.push(['T', t('key.tidy')]);
    } else if (T) {
      const on = S.casesOnBed(T), tr = this.app.eco.S.trucks[T.i];
      P.title = t('hud.truck', { n: T.i + 1 }); P.sub = t('hud.truckLoad', { n: on.filter(c => c.sealed).length, cap: this.app.eco.truckCap() });
      if (tr?.status === 'dock') keys.push(['E', t('key.dispatch')]);
    } else if (st) {
      // Titel nur, wenn kein Haken ihn schon gesetzt hat (Labor setzt Titel/Tasten und gibt weiter) – nie den rohen Schlüssel zeigen
      if (!P.title) { const k = st.up ? 'up.' + st.up : 'st.' + st.type, s = t(k); P.title = s === k ? '' : s; }
      if (st.type === 'desk') keys.push(['E', t('key.laptop')]);
      if (st.type === 'chute') { P.sub = t('hud.chute', { n: S.chuteQueue.length }); if (S.chuteQueue.length) keys.push(['E', t('key.lever')]); }
      if (st.type === 'chutepanel') {
        const n = S.chuteQueue.length, belt = !!this.app.automation?.belt;
        P.sub = (belt ? t(S.chuteAuto ? 'panel.auto' : 'panel.hand') + ' · ' : '') + (S.dropping ? t('panel.running', { n }) : t('hud.chute', { n }));
        keys.push(['E', belt ? t(S.chuteAuto ? 'panel.key.hand' : 'panel.key.auto') : t('key.lever')]);
      }
      if (st.type === 'bench') { const bb = S.benchOf(st); if (bb && !bb.asm) P.sub = bb.cur ? t('bench.trayOpen', { name: WEAPONS[bb.cur.wid].name, n: bb.bays.filter(Boolean).length, cap: S.bayCount(bb) }) : bb.parts ? t('bench.part.missing', { name: WEAPONS[bb.parts.wid].name, list: S.missingParts(bb).map(x => t('part.' + x)).join(', ') }) : t('bench.hooks', { n: S.hung(bb).length, cap: S.hookList(bb).length }); if (bb?.parts && !h) keys.push(['LMB', t('bench.key.takePart')]); if (bb?.asm) { P.sub = t('hud.asm', { a: bb.asm.step, b: bb.asm.list.length }); if (!bb.asm.auto) keys.push(['E', t('key.holdAssemble')]); }
        else if (bb?.cur && !bb.cur.used) { if (!this.app.eco.has('driver')) keys.push(['E', t('key.holdAssemble')]); if (!h) keys.push(['LMB', t('bench.key.takeTray')]); } }
      if (st.type === 'pegwall' && h && kindOf(h.key).t === 'w') keys.push(['RMB', t('key.hang')]);
      if (st.type === 'rack') keys.push(['T', t('key.tidy')]);
    }
    if (b && !b.asm && h) {
      const k = kindOf(h.key);
      const free = S.freeHook(b) >= 0;
      if (k.t === 'k') keys.push(['RMB', !b.cur ? t('key.openKit') : S.freeBay(b) >= 0 ? t('bench.key.bay') : t('bench.traysFull')]);
      else if (k.t === 'm' && !(it?.state === 'mount')) keys.push(['RMB', S.freeMt(b) >= 0 ? t('bench.key.modTray') : t('bench.modsFull')]);
      else if (k.t === 'p') keys.push(['RMB', b.parts && b.parts.wid !== k.wid ? t('bench.part.other', { name: WEAPONS[b.parts.wid].name }) : !b.parts && !free ? t('bench.full') : t('bench.key.part')]);
      else if (k.t === 'w') keys.push(['RMB', free ? t('bench.key.hang') + (this.hand.length > 1 ? ' ' + t('bench.holdAll') : '') : t('bench.full')]);
    }
    if (h && !keys.find(x => x[0] === 'RMB')) keys.push(['RMB', !this.carry && this._caseMagnet() ? t('key.putCase') : t('key.put')]);
    if (h) keys.push(['G', t('key.throw')], ['Q', t('key.pour')]);
    if (h && this.app.hands) keys.push(['V', t('key.inspect')]);
    return P;
  }
  save() { return { hand: this.hand.map(it => ({ key: it.key, mods: it.mods })), carry: this.carry ? this.carry.id : null }; }
}
const p = app => app.player.pos;
export function itemName(t, it) {
  const k = kindOf(it.key);
  const base = k.t === 'w' ? WEAPONS[k.id].name : k.t === 'p' ? (k.part ? t('partName', { name: WEAPONS[k.wid].name, part: t('part.' + k.part) }) : t('partSet', { name: WEAPONS[k.wid].name })) : k.t === 'k' ? t('kit', { name: WEAPONS[k.id].name }) : k.t === 'e' ? t('empty.' + k.id) : k.t === 'm' ? t('mod.' + k.id) : k.t === 'g' ? t('mag.' + k.id) : k.t === 'v' ? t('vest.' + k.id) : k.t === 'c' ? t('clean.' + k.id) : k.t === 'f' ? t('cons.name.' + k.id) : k.t === 'r' ? t('cons.refillName', { name: t('cons.st.' + k.at) }) : k.ev ? t('evgood.' + k.id) : k.lab ? t('good.' + k.t + '_' + k.id) : t('ammo', { name: k.name });
  return base + (it.mods?.length ? ' + ' + it.mods.map(m => t('mod.' + m)).join(' + ') : '');
}
// Hinweis an der Lochwand: freie, passende Mod-Plätze der Waffe
function benchSlots(t, it) {
  const W = WEAPONS[it.key.slice(2)]; if (!W) return '';
  const free = W.mounts.filter(s => !it.mods.some(m => MODS[m]?.slot === s));
  return free.length ? t('bench.slots', { name: free.map(s => t('mslot.' + slotLabel(s, W.cls))).join(', ') }) : t('bench.noSlots');
}
export const lineName = (t, l) => itemName(t, { key: l.key, mods: l.mods || [] });
