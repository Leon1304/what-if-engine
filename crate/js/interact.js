// Zielen und Handeln: Strahl aus der Bildmitte, Hand (Stapel einer Warenart), Kiste tragen.
// Linke Maus = aufheben (halten: weiter aufheben) · Rechte Maus = ablegen/einsetzen (halten: weiter) · G = werfen · Q = alles ausschütten
// E = benutzen (Laptop, Schacht, Deckel, Montage, Lkw) · F = Mod abnehmen · T = ordentlich einräumen · Tab = Laptop · V = ansehen (hands.js)
// Zwei Hände (Leon 01.12.2026): je Hand eine Warenart (rechts = 0, links = 1), Platz in den Händen gemeinsam; `hand` = aktive Hand
// (ablegen, werfen, ausschütten, einsetzen), X wechselt die Hand; ist die aktive Hand leer, gilt die andere.
// Ereignisse für die Hände (hands.js): pick, put, throw, carry, placeCase, lid {open}, asmStep, attach, unmod, lever
import * as THREE from 'three';
import * as A from './assets.js';
import { G } from './physics.js';
import { kindOf, WEAPONS, MODS, fitsMod, groupKey, partOf } from './data.js';
import { restQuat } from './stations.js';
import { sameKind } from './items.js';
import { fpify } from './hands.js';

const REACH = 3.2, RAY_GROUPS = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK);
const _v = new THREE.Vector3(), _q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0);

export class Interact {
  constructor(app) {
    this.app = app; this.hands = [[], []]; this.act = 0; this.carry = null; this.target = null; this.lmb = false; this.rmb = false; this.rep = 0; this.pour = 0;
    this.view = new THREE.Group(); app.camera.add(this.view); this.viewKind = null; this.sway = 0;
    const dom = app.renderer.domElement;
    dom.addEventListener('mousedown', e => {
      if (!app.player.locked) return;
      if (e.button === 0) { this.lmb = true; this.rep = 0; this.primary(); }
      if (e.button === 2) { this.rmb = true; this.rep = 0; this.secondary(); }
    });
    addEventListener('mouseup', e => { if (e.button === 0) this.lmb = false; if (e.button === 2) this.rmb = false; });
    dom.addEventListener('contextmenu', e => e.preventDefault());
    addEventListener('keydown', e => {
      if (!app.player.locked || e.repeat) return;
      if (this._hook('key', e.code)) return;
      if (e.code === 'KeyE') this.use();
      else if (e.code === 'KeyG') this.throwOne();
      else if (e.code === 'KeyQ') this.pour = this.hand.length;
      else if (e.code === 'KeyF') this.unmod();
      else if (e.code === 'KeyT') this.tidy();
      else if (e.code === 'KeyX') this.switchHand();
    });
  }
  // Erweiterungen zuerst fragen (app.hooks); true = erledigt
  _hook(fn, arg) { for (const h of this.app.hooks) if (h[fn] && (arg !== undefined ? h[fn](arg, this) : h[fn](this))) return true; return false; }
  // ---------- zwei Hände ----------
  get hand() { return this.hands[this.act]; }
  // Laden/Koop/Neues Spiel: Liste auf beide Hände verteilen (gemerkte Seite it.side, je Hand eine Art); [] leert beide
  set hand(v) {
    this.hands = [[], []]; this.act = 0;
    for (const it of v || []) {
      let s = it.side === 1 ? 1 : 0;
      if (this.hands[s].length && groupKey(this.hands[s][0].key) !== groupKey(it.key)) s = this.hands.findIndex(h => !h.length || groupKey(h[0].key) === groupKey(it.key));
      if (s < 0) s = 0;
      it.side = s; this.hands[s].push(it);
    }
    if (!this.hands[0].length && this.hands[1].length) this.act = 1;
    this.viewKind = null;
  }
  allHand() { return this.hands[0].concat(this.hands[1]); }   // beide Hände als eine Liste (it.side = Seite; Koop, Speichern)
  handCount() { return this.hands[0].length + this.hands[1].length; }
  handWeight() { return this.hands.reduce((s, h) => s + h.reduce((x, it) => x + kindOf(it.key).hand, 0), 0); }
  handKind() { return this.hand[0] || null; }
  otherKind() { return this.hands[1 - this.act][0] || null; }
  switchHand() {
    if (this.carry || !this.hands[1 - this.act].length && !this.hand.length) return false;
    this.act = 1 - this.act; this.viewKind = null; this._view(); this.app.audio?.play('pick', { vol: .4 }); this.app.events?.('switchHand', { act: this.act });
    return true;
  }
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
    if (it && it.state === 'mount') return this.app.stations.benches[it.ref.bench];
    if (st?.type === 'bench') return this.app.stations.benchOf(st);
    return null;
  }
  // ---------- Linke Maus: aufheben / schießen ----------
  primary() {
    if (this._hook('primary')) return;
    const S = this.app.stations, h = this.handKind();
    if (h && h.key.startsWith('w:') && S.canShoot(this.app.player.pos) && !this.tItem()) { S.shoot(this.origin, this.dir, h); this.rep = -.12; return; }
    if (this.carry) return;
    const it = this.tItem();
    if (it) return this.take(it);
    { const b = this.benchFor(); if (b?.parts && !b.asm) { const p = S.takePart(b); if (p) { this.app.items.free(p, this.app.player.pos.clone().setY(1), new THREE.Quaternion()); if (!this.take(p)) S.addPart(b, p, true); } return; } }
    const C = this.tCase();
    if (C && C.sealed && !this.handCount() && !C.truck) {
      if (this.app.cases.pick(C)) { this.carry = C; this.app.camera.add(C.obj); C.obj.position.set(0, -.72, -1.05); C.obj.quaternion.identity(); this.app.player.slow = .72; this.app.audio?.play('lift'); this.app.events?.('carry'); }
      return;
    }
    if (C && C.sealed) this.app.ui?.toast(this.app.t('toast.handsFull'), 'bad');
  }
  take(it) {
    if (this.app.automation?.busyIt?.has(it.id) || this.app.staff?.res?.has('i' + it.id)) { this.app.ui?.toast(this.app.t('toast.reserved'), 'bad'); this.app.audio?.play('deny'); return false; }   // gerade von Automat/Personal unterwegs
    const cap = this.app.eco.handCap(), w = kindOf(it.key).hand;
    // Hand wählen: die mit derselben Ware (Mods dürfen sich unterscheiden), sonst die aktive, wenn leer, sonst die freie
    let s = this.hands.findIndex(h => h.length && groupKey(h[0].key) === groupKey(it.key));   // Einzelteile einer Waffe = eine Art
    if (s < 0) s = !this.hand.length ? this.act : this.hands.findIndex(h => !h.length);
    if (s < 0) { this.app.ui?.toast(this.app.t('toast.oneKind'), 'bad'); this.app.audio?.play('deny'); return false; }
    if (this.handWeight() + w > cap + 1e-6) { this.app.ui?.toast(this.app.t('toast.handFull', { n: cap }), 'bad'); this.app.audio?.play('deny'); return false; }
    if (it.state === 'mount') this.app.stations.unhang(it);
    this.app.items.stash(it, 'hand'); it.side = s; this.hands[s].push(it); this.act = s; this.app.audio?.play('pick'); this._view(); this.app.events?.('pick', { key: it.key, hand: s });
    return true;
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
      if (k.t === 'k') { if (S.freeHook(b) < 0) { this.app.ui?.toast(this.app.t('bench.full'), 'bad'); this.app.audio?.play('deny'); return; } this._fromHand(h); this.app.items.remove(h); S.startKit(b, k.id); this.app.events?.('kit', { wid: k.id }); return; }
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
    for (const h of this.hands) { const i = h.indexOf(it); if (i >= 0) h.splice(i, 1); }
    if (!this.hand.length && this.hands[1 - this.act].length) this.act = 1 - this.act;   // aktive Hand leer → die andere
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
    let p, n;
    if (t) { p = t.point.clone(); n = t.normal.clone(); if (n.y < .5) { p.addScaledVector(n, Math.max(f.x, f.z) * .5 + .05); n = UP; } }
    else { p = this.origin.clone().addScaledVector(this.dir, 1.4); p.y = Math.max(p.y, .3); n = UP; }
    p.addScaledVector(n, hh + .02).sub(it.K.center.clone().applyQuaternion(q));
    // nicht in andere Ware hinein ablegen: so lange anheben, bis frei
    for (let k = 0; k < 12 && this.app.phys.overlaps(it.K.boxes, p, q); k++) p.y += Math.max(.03, hh * .6);
    return { p, q };
  }
  placeOne(it, vel = null) {
    const s = this._spot(it, (Math.random() - .5) * .25);
    this._fromHand(it); this.app.items.free(it, s.p, s.q, vel ? { lin: vel, ang: { x: (Math.random() - .5) * 6, y: (Math.random() - .5) * 6, z: (Math.random() - .5) * 6 } } : {});
    this.app.audio?.play('put'); this.app.events?.('put', { key: it.key });
  }
  throwOne() {
    const it = this.hand[this.hand.length - 1]; if (!it) return;
    const p = this.origin.clone().addScaledVector(this.dir, .7).add(new THREE.Vector3(0, -.15, 0)).sub(it.K.center.clone().applyQuaternion(restQuat(it.key, this.app.player.yaw)));
    this._fromHand(it); const v = this.dir.clone().multiplyScalar(7.5).add(new THREE.Vector3(0, 1.2, 0));
    this.app.items.free(it, p, restQuat(it.key, this.app.player.yaw), { lin: v, ang: { x: (Math.random() - .5) * 10, y: (Math.random() - .5) * 10, z: (Math.random() - .5) * 10 } });
    this.app.audio?.play('whoosh'); this.app.events?.('throw', { key: it.key });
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
    if (b && b.asm && !b.asm.auto) { this.app.events?.('asmStep'); return S.stepKit(b); }
    if (C) {
      const r = this.app.cases.toggle(C); if (r.ok) this.app.events?.('lid', { open: !r.sealed });
      if (!r.ok && r.err) { this.app.ui?.toast(this.app.t(r.err === 'extra' ? 'toast.caseExtra' : 'toast.caseMissing'), 'bad'); this.app.audio?.play('deny'); }
      else if (r.sealed) { this.app.ui?.toast(this.app.t('toast.sealed'), 'good'); this.app.events?.('sealed', { C }); }
      return;
    }
    if (T) { const r = S.dispatch(T); this.app.ui?.toast(this.app.t(r.ok ? 'toast.dispatched' : 'toast.dispatch.' + (r.err || 'x'), { n: r.n }), r.ok ? 'good' : 'bad'); if (r.ok) this.app.events?.('dispatched'); return; }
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
    const h = this.handKind(), o = this.otherKind(), id = (h ? h.K.id + '#' + Math.min(this.hand.length, 4) : '-') + '|' + (o ? o.K.id : '-') + '|' + this.act;
    if (id === this.viewKind) return; this.viewKind = id;
    this.view.clear(); this._offView(o); if (!h) { this.app.hands?.layout(null); return; }
    const k = kindOf(h.key), n = Math.min(this.hand.length, k.t === 'w' ? 2 : 4), ms = [];
    for (let i = 0; i < n; i++) { const m = A.kindMesh(h.K); m.traverse(o => { if (o.isMesh) { o.castShadow = false; o.renderOrder = 2; } }); ms.push(m); this.view.add(m); }
    if (this.app.hands?.layout(ms, h.K, k)) return;   // eigene Hände (hands.js) halten die Ware
    for (let i = 0; i < n; i++) {
      const m = ms[i], s = k.t === 'w' ? .85 : 1;
      m.scale.setScalar(s);
      if (k.t === 'w') { m.rotation.set(.04, Math.PI / 2 + .1, 0); m.position.set(.2 + i * .05, -.24 - i * .03, -.42); }
      else { m.rotation.set(.25, .4, 0); m.position.set(.3 - i * .02, -.3 + i * (h.K.size.y + .005), -.55); m.position.sub(h.K.center.clone().multiplyScalar(s)); }
    }
  }
  // Ware der anderen Hand: ein Stück gesenkt am Bildrand (rechte Hand rechts, linke links), wie die Hände vor der Welt gezeichnet
  _offView(o) {
    if (!o) return;
    const m = A.kindMesh(o.K), sz = o.K.size, big = Math.max(sz.x, sz.y, sz.z), s = Math.min(1, .2 / big), side = this.act === 0 ? -1 : 1;   // andere Hand = andere Seite (Hand-Projektion: ±33° waagerecht, ±20° senkrecht)
    m.traverse(x => { if (x.isMesh) { x.castShadow = false; x.renderOrder = 2; } });
    const g = new THREE.Group(); g.name = 'offhand'; m.position.copy(o.K.center).multiplyScalar(-s); m.scale.setScalar(s); g.add(m);
    g.position.set(side * .3, -.245, -.48); g.rotation.set(.45, side * -.6, side * .18);   // halb am unteren Bildrand: seitlich getragen
    if (this.app.hands) fpify(g);
    this.view.add(g); this.offG = g;
  }
  // ---------- pro Bild ----------
  update(dt) {
    this.aim();
    this.rep += dt;
    if (this.rep > .14) {
      if (this.lmb) { this.rep = 0; this.primary(); }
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
  prompt() {
    const t = this.app.t, S = this.app.stations, h = this.handKind(), it = this.tItem(), C = this.tCase(), T = this.tTruck(), st = this.tStation(), b = this.benchFor();
    const keys = [], P = { title: '', sub: '', keys };
    for (const hk of this.app.hooks) if (hk.prompt && hk.prompt(this, P)) return P;
    if (this.carry) { P.title = t('hud.carrying'); keys.push(['RMB', t('key.placeCase')]); return P; }
    if (h && h.key.startsWith('w:') && S.canShoot(p(this.app))) keys.push(['LMB', t('key.shoot')]);
    if (it) {
      P.title = itemName(t, it); if (it.state === 'mount') P.sub = benchSlots(t, it);
      keys.push(['LMB', t('key.take')]);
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
      P.title = t('st.' + st.type);
      if (st.type === 'desk') keys.push(['E', t('key.laptop')]);
      if (st.type === 'chute') { P.sub = t('hud.chute', { n: S.chuteQueue.length }); if (S.chuteQueue.length) keys.push(['E', t('key.lever')]); }
      if (st.type === 'chutepanel') {
        const n = S.chuteQueue.length, belt = !!this.app.automation?.belt;
        P.sub = (belt ? t(S.chuteAuto ? 'panel.auto' : 'panel.hand') + ' · ' : '') + (S.dropping ? t('panel.running', { n }) : t('hud.chute', { n }));
        keys.push(['E', belt ? t(S.chuteAuto ? 'panel.key.hand' : 'panel.key.auto') : t('key.lever')]);
      }
      if (st.type === 'bench') { const bb = S.benchOf(st); if (bb && !bb.asm) P.sub = bb.parts ? t('bench.part.missing', { name: WEAPONS[bb.parts.wid].name, list: S.missingParts(bb).map(x => t('part.' + x)).join(', ') }) : t('bench.hooks', { n: S.hung(bb).length, cap: S.hookList(bb).length }); if (bb?.parts && !h) keys.push(['LMB', t('bench.key.takePart')]); if (bb?.asm) { P.sub = t('hud.asm', { a: bb.asm.step, b: bb.asm.list.length }); if (!bb.asm.auto) keys.push(['E', t('key.assemble')]); } }
      if (st.type === 'pegwall' && h && kindOf(h.key).t === 'w') keys.push(['RMB', t('key.hang')]);
      if (st.type === 'rack') keys.push(['T', t('key.tidy')]);
    }
    if (b && !b.asm && h) {
      const k = kindOf(h.key);
      const free = S.freeHook(b) >= 0;
      if (k.t === 'k') keys.push(['RMB', free ? t('key.openKit') : t('bench.full')]);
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
  const base = k.t === 'w' ? WEAPONS[k.id].name : k.t === 'p' ? (k.part ? t('partName', { name: WEAPONS[k.wid].name, part: t('part.' + k.part) }) : t('partSet', { name: WEAPONS[k.wid].name })) : k.t === 'k' ? t('kit', { name: WEAPONS[k.id].name }) : k.t === 'm' ? t('mod.' + k.id) : k.lab ? t('good.' + k.t + '_' + k.id) : t('ammo', { name: k.name });
  return base + (it.mods?.length ? ' + ' + it.mods.map(m => t('mod.' + m)).join(' + ') : '');
}
// Hinweis an der Lochwand: freie, passende Mod-Plätze der Waffe
function benchSlots(t, it) {
  const W = WEAPONS[it.key.slice(2)]; if (!W) return '';
  const free = W.mounts.filter(s => !it.mods.some(m => MODS[m]?.slot === s));
  return free.length ? t('bench.slots', { name: free.map(s => t('mslot.' + s)).join(', ') }) : t('bench.noSlots');
}
export const lineName = (t, l) => itemName(t, { key: l.key, mods: l.mods || [] });
