// Deko zum Aufstellen (Gestalten, Stufe 3; Leon 03.12.2026: Halle und Labor gestalten). Modelle hd_<id> aus assets/hdecor.glb (blender/b_hdecor.py).
//   Zustand: eco.S.style.decor = [{ id, k, x, y, z, ry }] (Speichern, Koop über den Wirtschaftsstand). Jedes Bild baut nur nach, was sich geändert hat.
//   Aufstellen: app.hdecor.begin(k) (Laptop „Gestalten“ → Deko) → Geisterbild folgt dem Blick (Boden bzw. Wand), R/Mausrad dreht, LMB stellt auf,
//   RMB/Esc bricht ab. Angeschaute Deko: E verschieben, X verkaufen (Hälfte zurück).
//   Prüfung check(k, pos, ry, skipId) (auch auf dem Host für Gäste): offener Bereich (STYLE_AREAS), keine Überschneidung mit Welt/Ware/Kisten/Lkw/Spieler,
//   Abstand ≥ 0,45 m zu allen Laufwegen des Personals und zu allen spot_/nav_-Marken (Türen, Arbeitsplätze), Wandstücke ganz an einer Wand.
//   Danach baut staff.refresh() das Laufwege-Raster neu. Uhr zeigt die Spielzeit, Boxsack schwingt bei Schlag (LMB), Vitrine zeigt einen Pokal je Erfolg,
//   Banner trägt das Firmenlogo (brand.js), Automat/Spielautomat/Neon/Vitrine leuchten (Marke light_glow).
import * as THREE from 'three';
import * as A from './assets.js';
import { DECOR, DECOR_MAX, DECOR_SELL, STYLE_AREAS } from './data.js';
import { G } from './physics.js';

const QMASK = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK | G.PLAYER);
const RAYG = ((0xffff) << 16) | G.STATIC;
const CLEAR = .45, STEP = Math.PI / 12;
const _q = new THREE.Quaternion(), _e = new THREE.Euler(), _v = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0);

export class HDecor {
  constructor() { this.name = 'hdecor'; this.built = new Map(); this.place = null; this.navT = 0; this.punch = new Map(); }
  init(app) {
    this.app = app; app.hdecor = this; this.t = app.t;
    this.ghostOk = new THREE.MeshBasicMaterial({ color: '#46e07a', transparent: true, opacity: .38, depthWrite: false });
    this.ghostBad = new THREE.MeshBasicMaterial({ color: '#ff4a3d', transparent: true, opacity: .38, depthWrite: false });
    app.hooks.push({ owner: 'hdecor', primary: ia => this._primary(ia), secondary: () => this._secondary(), use: ia => this._use(ia),
      key: code => this._key(code), prompt: (ia, P) => this._prompt(ia, P) });
    addEventListener('wheel', e => { if (this.place && app.player?.locked) this.place.ry += Math.sign(e.deltaY) * STEP; }, { passive: true });
    document.addEventListener('pointerlockchange', () => { if (!document.pointerLockElement && this.place) this.cancel(); });
  }
  get S() { return this.app.eco?.S?.style; }
  tpl(k) { return 'hd_' + k; }
  has() { return DECOR && !!A.tpl('hd_plant'); }

  // ---------- Prüfen ----------
  areaAt(p) {
    for (const [a, B] of Object.entries(STYLE_AREAS)) { const [lo, hi] = B.box; if (p.x >= lo[0] && p.x <= hi[0] && p.z >= lo[2] && p.z <= hi[2] && p.y >= lo[1] - .1 && p.y <= hi[1]) return a; }
    return null;
  }
  dims(k) { const r = A.tpl(this.tpl(k)), u = r?.userData || {}; return { w: +u.w || 1, d: +u.d || 1, h: +u.h || 1, flat: !!u.flat, kind: u.kind || DECOR[k]?.kind || 'floor', top: +u.top || 0 }; }
  // Mitte des Prüfquaders + Halbmaße (Weltlage)
  _box(k, p, ry) {
    const D = this.dims(k);
    if (D.kind === 'wall') { const f = _v.set(Math.sin(ry), 0, Math.cos(ry)); const cy = p.y + D.top - D.h / 2; return { c: new THREE.Vector3(p.x + f.x * (D.d / 2 + .015), cy, p.z + f.z * (D.d / 2 + .015)), h: [D.w / 2 - .01, D.h / 2 - .01, D.d / 2 - .01] }; }
    if (D.flat) return { c: new THREE.Vector3(p.x, .07, p.z), h: [D.w / 2 - .02, .05, D.d / 2 - .02] };   // Teppich: nichts Festes darauf (Beine, Regale)
    const hh = Math.min(D.h, 2.2) / 2; return { c: new THREE.Vector3(p.x, .04 + hh, p.z), h: [D.w / 2 - .015, hh - .02, D.d / 2 - .015] };
  }
  _local(px, pz, p, ry) { const dx = px - p.x, dz = pz - p.z, c = Math.cos(ry), s = Math.sin(ry); return [dx * c - dz * s, dx * s + dz * c]; }
  check(k, p, ry, skipId = null, isNew = true) {
    const app = this.app, eco = app.eco, def = DECOR[k]; if (!def || !A.tpl(this.tpl(k))) return { ok: false, err: 'x' };
    if (![p.x, p.y, p.z, ry].every(Number.isFinite)) return { ok: false, err: 'x' };
    if (isNew) {
      if (def.lvl > eco.level()) return { ok: false, err: 'level', lvl: def.lvl };
      if ((this.S.decor || []).length >= DECOR_MAX) return { ok: false, err: 'max' };
      if (eco.S.money < def.cost) return { ok: false, err: 'money' };
    }
    const D = this.dims(k), area = this.areaAt(p);
    if (!area || !app.custom?.open(area)) return { ok: false, err: 'area' };
    const lo = STYLE_AREAS[area].box[0], hi = STYLE_AREAS[area].box[1];
    const B = this._box(k, p, ry);
    if (B.c.y + B.h[1] > hi[1] + .05 || (D.kind === 'floor' && Math.abs(p.y) > .2)) return { ok: false, err: 'area' };
    // Platz frei? (Teppich: nur feste Welt in den untersten 12 cm, Ware/Spieler dürfen darauf)
    {
      const ph = app.phys, R = ph.R; let hit = null;
      _q.setFromAxisAngle(Y, ry);
      ph.world.intersectionsWithShape({ x: B.c.x, y: B.c.y, z: B.c.z }, { x: _q.x, y: _q.y, z: _q.z, w: _q.w }, new R.Cuboid(...B.h), c => { hit = ph.owner.get(c.handle) || { type: 'world' }; return false; },
        undefined, D.flat ? RAYG : QMASK, undefined, undefined, c => { if (c.isSensor()) return false; const o = ph.owner.get(c.handle); return !(o?.type === 'hdecor' && o.D?.id === skipId); });
      if (hit) return { ok: false, err: hit.type === 'player' || hit.type === 'mate' ? 'player' : (hit.K || hit.type === 'case') ? 'goods' : 'blocked' };
    }
    if (D.kind === 'wall') {   // ganz an einer Wand: Strahlen an beiden Enden und in der Mitte treffen feste Welt dicht hinter dem Stück
      const f = new THREE.Vector3(Math.sin(ry), 0, Math.cos(ry)), side = new THREE.Vector3(f.z, 0, -f.x), back = f.clone().negate(), cy = p.y + D.top - D.h / 2;
      for (const s of [-1, 0, 1]) for (const dy of [-.35, .35]) {
        const o = new THREE.Vector3(p.x, cy + dy * D.h, p.z).addScaledVector(side, s * (D.w / 2 - .04)).addScaledVector(f, .06);
        const h = app.phys.ray(o, back, .2, RAYG, null, own => own?.type !== 'hdecor'); if (!h) return { ok: false, err: 'wall' };
      }
      if (p.y + D.top - D.h < .35) return { ok: false, err: 'low' };
    }
    // Laufwege und Arbeitsplätze frei halten (Wandstücke nur, wenn sie in Kopfhöhe hineinragen)
    const reach = D.kind === 'wall' ? (p.y + D.top - D.h < 2.0 ? .15 : -1) : D.flat ? -1 : CLEAR;
    if (reach >= 0) {
      const ext = D.kind === 'wall' ? [D.w / 2 + reach, D.d + reach] : [D.w / 2 + reach, D.d / 2 + reach];
      const inside = (x, z) => { const [lx, lz] = this._local(x, z, D.kind === 'wall' ? B.c : p, ry); return Math.abs(lx) < ext[0] && Math.abs(lz) < (D.kind === 'wall' ? ext[1] / 2 + .1 : ext[1]); };
      const N = app.staff?.nav?.nodes || [];
      for (const [i, nd] of N.entries()) {
        if (!nd.ok) continue;
        if (inside(nd.p.x, nd.p.z)) return { ok: false, err: 'path' };
        for (const j of nd.links) if (j > i) { const q = N[j].p, n = Math.ceil(nd.p.distanceTo(q) / .2); for (let s = 1; s < n; s++) if (inside(nd.p.x + (q.x - nd.p.x) * s / n, nd.p.z + (q.z - nd.p.z) * s / n)) return { ok: false, err: 'path' }; }
      }
      for (const [n, s] of Object.entries(app.world?.spots || {})) if (/^(spot_|nav_)/.test(n) && Math.abs(s.p.y - p.y) < 2.5 && inside(s.p.x, s.p.z)) return { ok: false, err: 'path' };
    }
    return { ok: true, area };
  }

  // ---------- Aktionen (Host; Gäste per RPC styleAct('decor', …)) ----------
  act(p) {
    const S = this.S, eco = this.app.eco; if (!p || typeof p !== 'object') return { ok: false, err: 'x' };
    const pos = new THREE.Vector3(+p.x, +p.y, +p.z), ry = +p.ry || 0;
    if (p.op === 'add') {
      const k = String(p.k), r = this.check(k, pos, ry); if (!r.ok) return r;
      if (!eco.spend(DECOR[k].cost, 'style:decor.' + k)) return { ok: false, err: 'money' };
      const D = { id: S.nid++, k, x: +pos.x.toFixed(3), y: +pos.y.toFixed(3), z: +pos.z.toFixed(3), ry: +ry.toFixed(4) }; S.decor.push(D);
      this.app.events?.('style', { decor: k }); return { ok: true, id: D.id, cost: DECOR[k].cost };
    }
    const D = S.decor.find(d => d.id === +p.id); if (!D) return { ok: false, err: 'x' };
    if (p.op === 'move') {
      const r = this.check(D.k, pos, ry, D.id, false); if (!r.ok) return r;
      Object.assign(D, { x: +pos.x.toFixed(3), y: +pos.y.toFixed(3), z: +pos.z.toFixed(3), ry: +ry.toFixed(4) }); return { ok: true };
    }
    if (p.op === 'sell') {
      S.decor.splice(S.decor.indexOf(D), 1); const back = Math.round((DECOR[D.k]?.cost || 0) * DECOR_SELL);
      if (back) eco.earn(back, 'style:decorSell.' + D.k); return { ok: true, back };
    }
    return { ok: false, err: 'x' };
  }
  call(p) { const a = this.app; return a.coop?.guest ? a.coop.sync.call('styleAct', ['decor', p]) : Promise.resolve(this.act(p)); }

  // ---------- Bauen ----------
  _build(D) {
    const app = this.app, W = app.world, name = this.tpl(D.k), r = A.tpl(name); if (!r || !W) return null;
    const obj = W._meshOf(name); if (!obj) return null;
    obj.name = 'hdecor_' + D.id; obj.position.set(D.x, D.y, D.z); obj.rotation.set(0, D.ry, 0); obj.updateMatrixWorld(true);
    const B = { D, obj, parts: {}, lights: [], cols: [], sig: [D.k, D.x, D.y, D.z, D.ry].join() };
    for (const [pn, node] of Object.entries(A.partNodes(name))) {
      const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
      m.decompose(g.position, g.quaternion, g.scale); obj.add(g); B.parts[pn] = g; g.userData.rest = g.quaternion.clone();
    }
    for (const [mn, m] of Object.entries(A.marks(r))) if (mn.startsWith('light_glow')) {
      const L = new THREE.PointLight(m.ud?.color || '#ffe6c4', 3 * (+m.ud?.power || .5), 4.5, 2); L.position.copy(m.p).add(_v.set(0, 0, .5));   // etwas vor der Fläche (kein Glanzfleck) L.userData.poolBoost = -.4; obj.add(L); B.lights.push(L);
    }
    if (D.k === 'banner') this._bannerMat(obj);
    app.scene.add(obj); obj.updateMatrixWorld(true);
    B.cols = app.phys.addStatic(A.colBoxes(r), obj, { type: 'hdecor', D });
    return B;
  }
  _bannerMat(obj) {
    const tex = this.app.custom?.signs?.tex?.tall; if (!tex) return;
    this.banMat ||= new THREE.MeshStandardMaterial({ map: tex, roughness: .85, metalness: 0, side: THREE.DoubleSide });
    obj.traverse(o => {
      if (!o.isMesh || o.material?.name !== 'hd_banner') return;
      const g = o.geometry; if (!g.attributes.uv) { g.computeBoundingBox(); const b = g.boundingBox, P = g.attributes.position, uv = new Float32Array(P.count * 2);
        for (let i = 0; i < P.count; i++) { uv[i * 2] = (P.getX(i) - b.min.x) / (b.max.x - b.min.x); uv[i * 2 + 1] = (P.getY(i) - b.min.y) / (b.max.y - b.min.y); }
        g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); }
      o.material = this.banMat;
    });
  }
  _drop(B) { this.app.scene.remove(B.obj); this.app.phys.removeColliders(B.cols); }
  sync() {
    const list = this.S?.decor || [], seen = new Set(); let changed = false;
    for (const D of list) {
      seen.add(D.id); const B = this.built.get(D.id), sig = [D.k, D.x, D.y, D.z, D.ry].join();
      if (this.place?.moveId === D.id) { if (B) { this._drop(B); this.built.delete(D.id); changed = true; } continue; }
      if (B && B.sig === sig) continue;
      if (B) this._drop(B);
      const nb = this._build(D); if (nb) this.built.set(D.id, nb); else this.built.delete(D.id); changed = true;
    }
    for (const [id, B] of this.built) if (!seen.has(id)) { this._drop(B); this.built.delete(id); changed = true; }
    if (changed) this.navT = .4;   // Laufwege-Raster neu (gebündelt)
  }
  refresh() { this.sync(); }
  clear() { this.cancel(); for (const B of this.built.values()) this._drop(B); this.built.clear(); }

  // ---------- je Bild ----------
  frame(dt) {
    if (!this.S || !this.app.world) return;
    this.sync();
    if (this.navT > 0 && (this.navT -= dt) <= 0) this.app.staff?.refresh?.();
    const now = this.app.time, hr = this.app.eco?.hour?.() ?? 12, nAch = this.app.modules.find(m => m.name === 'ach')?.count?.() || 0;
    for (const B of this.built.values()) {
      const P = B.parts;
      if (P.hand_h) {   // Uhr: Spielzeit (Zeiger drehen um die Blickachse, im Uhrzeigersinn)
        const m = (hr % 12) * 60, ang = { hand_h: m / 720 * Math.PI * 2, hand_m: (m % 60) / 60 * Math.PI * 2, hand_s: (hr * 3600 % 60) / 60 * Math.PI * 2 };
        for (const k in ang) if (P[k]) P[k].quaternion.copy(P[k].userData.rest).multiply(_q.setFromAxisAngle(_v.set(0, 0, 1), -ang[k]));
      }
      if (P.bag) {      // Boxsack: gedämpftes Pendeln nach dem letzten Schlag (reine Funktion der Zeit seit dem Schlag)
        const h = this.punch.get(B.D.id), s = h ? now - h.t : 1e9, a = s < 8 ? h.a * Math.exp(-s * .7) * Math.sin(s * 3.3) : 0, idle = Math.sin(now * .7 + B.D.id) * .004;
        P.bag.quaternion.copy(P.bag.userData.rest).multiply(_q.setFromAxisAngle(h?.ax || _v.set(1, 0, 0), a + idle));
      }
      if (P.t0) for (let i = 0; i < 12; i++) if (P['t' + i]) P['t' + i].visible = i < nAch;
    }
    if (this.place) this._ghostFrame();
  }

  // ---------- Aufstellen / Verschieben ----------
  begin(k, moveId = null) {
    const app = this.app; if (!DECOR[k] || !A.tpl(this.tpl(k))) return false;
    this.cancel();
    const W = app.world, g = W._meshOf(this.tpl(k)); if (!g) return false;
    for (const [, node] of Object.entries(A.partNodes(this.tpl(k)))) { const pg = A.nodeGroup(node), r = A.tpl(this.tpl(k)), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld); m.decompose(pg.position, pg.quaternion, pg.scale); g.add(pg); }
    g.traverse(o => { if (o.isMesh) { o.material = this.ghostOk; o.castShadow = false; } }); g.name = 'hdecor_ghost'; app.scene.add(g);
    const D0 = moveId != null ? this.S.decor.find(d => d.id === moveId) : null;
    this.place = { k, moveId, ghost: g, ry: D0 ? D0.ry : null, res: { ok: false, err: 'aim' }, pos: null };
    if (moveId != null) this.sync();
    return true;
  }
  cancel() { if (!this.place) return; this.app.scene.remove(this.place.ghost); this.place = null; this.sync(); }
  _ghostFrame() {
    const app = this.app, P = this.place, ia = app.interact, cam = app.camera, D = this.dims(P.k);
    const o = cam.getWorldPosition(new THREE.Vector3()), d = cam.getWorldDirection(new THREE.Vector3());
    const hit = app.phys.ray(o, d, 7, RAYG, null, own => !(own?.type === 'hdecor' && own.D?.id === P.moveId));
    P.pos = null;
    if (hit) {
      if (D.kind === 'floor' && hit.normal.y > .7) {
        P.pos = new THREE.Vector3(hit.point.x, Math.max(0, hit.point.y), hit.point.z);
        if (P.ry == null) P.ry = Math.atan2(o.x - P.pos.x, o.z - P.pos.z);
      } else if (D.kind === 'wall' && Math.abs(hit.normal.y) < .3) {
        const n = hit.normal.clone().setY(0).normalize(); P.ry = Math.atan2(n.x, n.z);
        const area = this.areaAt(hit.point), top = area ? STYLE_AREAS[area].box[1][1] - .1 : 4;
        const y = THREE.MathUtils.clamp(hit.point.y + D.h / 2 - D.top, D.h - D.top + .4, top - D.top);
        P.pos = new THREE.Vector3(hit.point.x, y, hit.point.z).addScaledVector(n, .002);
      }
    }
    P.res = P.pos ? this.check(P.k, P.pos, P.ry, P.moveId, P.moveId == null) : { ok: false, err: 'aim' };
    P.ghost.visible = !!P.pos;
    if (P.pos) { P.ghost.position.copy(P.pos); P.ghost.rotation.set(0, P.ry, 0); }
    const m = P.res.ok ? this.ghostOk : this.ghostBad; P.ghost.traverse(x => { if (x.isMesh) x.material = m; });
  }
  async confirm() {
    const P = this.place, app = this.app, t = this.t; if (!P) return;
    if (!P.res.ok || !P.pos) { app.audio?.play('deny'); return; }
    const q = { op: P.moveId != null ? 'move' : 'add', k: P.k, id: P.moveId, x: P.pos.x, y: P.pos.y, z: P.pos.z, ry: P.ry };
    const k = P.k, mv = P.moveId; this.cancel();
    const r = await this.call(q);
    if (!r?.ok) { app.audio?.play('deny'); app.ui?.toast(t('dec.err.' + (r?.err || 'x'), { n: r?.lvl }), 'bad'); return; }
    app.audio?.play(mv != null ? 'put' : 'cash_out'); this.sync();
    if (mv == null) app.ui?.toast(t('dec.placed', { x: t('dec.k.' + k) }), 'good');
  }

  // ---------- Steuerung ----------
  _target(ia) { const o = ia.target?.owner; return o?.type === 'hdecor' ? o.D : null; }
  _primary(ia) {
    if (this.place) { this.confirm(); return true; }
    const D = this._target(ia);
    if (D?.k === 'bag' && !ia.handCount() && ia.target.point.y > .8) {   // Schlag in den Sack
      const B = this.built.get(D.id); if (!B) return false;
      const dir = ia.dir.clone().setY(0).normalize(), ax = new THREE.Vector3(dir.z, 0, -dir.x).applyQuaternion(B.obj.quaternion.clone().invert());
      this.punch.set(D.id, { t: this.app.time, a: .28, ax }); this.app.audio?.play('thud'); return true;
    }
    return false;
  }
  _secondary() { if (this.place) { this.cancel(); return true; } return false; }
  _use(ia) { if (this.place) return true; const D = this._target(ia); if (!D) return false; this.begin(D.k, D.id); return true; }
  _key(code) {
    if (this.place) { if (code === 'KeyR') { this.place.ry += STEP; return true; } if (code === 'KeyX') { this.cancel(); return true; } return false; }
    if (code !== 'KeyX') return false;
    const D = this._target(this.app.interact); if (!D) return false;
    this.call({ op: 'sell', id: D.id }).then(r => { if (r?.ok) { this.app.audio?.play('cash'); this.app.ui?.toast(this.t('dec.sold', { x: this.t('dec.k.' + D.k), n: '$' + r.back }), 'good'); this.sync(); } });
    return true;
  }
  _prompt(ia, P) {
    const t = this.t;
    if (this.place) {
      const R = this.place.res; P.title = t('dec.k.' + this.place.k);
      P.sub = R.ok ? (this.place.moveId != null ? t('dec.moveHere') : t('dec.price', { n: '$' + DECOR[this.place.k].cost })) : t('dec.err.' + R.err, { n: R.lvl });
      P.keys.push(['LMB', t(this.place.moveId != null ? 'dec.key.put' : 'dec.key.place')]); if (this.dims(this.place.k).kind === 'floor') P.keys.push(['R', t('dec.key.rot')]);
      P.keys.push(['RMB', t('dec.key.cancel')]); return true;
    }
    const D = this._target(ia); if (!D) return false;
    P.title = t('dec.k.' + D.k); P.sub = t('dec.sub');
    if (D.k === 'bag' && !ia.handCount()) P.keys.push(['LMB', t('dec.key.punch')]);
    P.keys.push(['E', t('dec.key.move')], ['X', t('dec.key.sell', { n: '$' + Math.round((DECOR[D.k]?.cost || 0) * DECOR_SELL) })]); return true;
  }

  // ---------- Vorschaubilder für den Laptop (einmal je Stück gerendert) ----------
  thumb(k) {
    (this._th ||= {}); if (this._th[k]) return this._th[k];
    const app = this.app, r = app.renderer, name = this.tpl(k), g = app.world?._meshOf(name); if (!g || !r) return '';
    for (const [, node] of Object.entries(A.partNodes(name))) { const pg = A.nodeGroup(node), rt0 = A.tpl(name), m = new THREE.Matrix4().copy(rt0.matrixWorld).invert().multiply(node.matrixWorld); m.decompose(pg.position, pg.quaternion, pg.scale); g.add(pg); }
    const sc = new THREE.Scene(); sc.add(new THREE.HemisphereLight('#ffffff', '#5a5148', 2.2)); const sun = new THREE.DirectionalLight('#fff2dc', 2.6); sun.position.set(2, 3, 4); sc.add(sun); sc.add(g);
    const box = new THREE.Box3().setFromObject(g), c = box.getCenter(new THREE.Vector3()), s = box.getSize(new THREE.Vector3()), R_ = Math.max(s.x, s.y, s.z) * .62 + .05;
    const cam = new THREE.PerspectiveCamera(30, 1, .01, 50), dir = new THREE.Vector3(.55, .42, 1).normalize();
    cam.position.copy(c).addScaledVector(dir, R_ / Math.tan(15 * Math.PI / 180)); cam.lookAt(c);
    const N = 160, rt = new THREE.WebGLRenderTarget(N, N, { samples: 4 }); rt.texture.colorSpace = THREE.SRGBColorSpace;
    const prevT = r.getRenderTarget(), prevC = r.getClearColor(new THREE.Color()), prevA = r.getClearAlpha();
    r.setRenderTarget(rt); r.setClearColor('#2b3036', 1); r.clear(); r.render(sc, cam);
    const px = new Uint8Array(N * N * 4); r.readRenderTargetPixels(rt, 0, 0, N, N, px);
    r.setRenderTarget(prevT); r.setClearColor(prevC, prevA); rt.dispose();
    const cv = document.createElement('canvas'); cv.width = cv.height = N; const cx = cv.getContext('2d'), im = cx.createImageData(N, N);
    for (let y = 0; y < N; y++) im.data.set(px.subarray((N - 1 - y) * N * 4, (N - y) * N * 4), y * N * 4);
    cx.putImageData(im, 0, 0); return (this._th[k] = cv.toDataURL('image/png'));
  }
}
