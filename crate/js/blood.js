// Blut und Putzen (Leon 02.12.2026): Treffer hinterlassen Spritzer an Wand/Boden, unter Liegenden wächst eine Lache, beim Tragen tropft es.
// Putzen: Eimer am Waschbecken füllen (E, Eimer in den Händen), Eimer abstellen, Mopp im Eimer tränken (E, Blick auf den Eimer), wischen mit LMB halten
// (oder E) auf den Fleck. Der Fleck verblasst in Prozent; der Mopp trocknet und wird schmutzig (erneut eintauchen), das Eimerwasser wird rot
// (am Waschbecken ausleeren und neu füllen, E). Trockener Mopp wischt nicht.
// Folgen: sichtbares Blut bei einer Razzia kostet (burglars._raidFine), Kundschaft im Laden sieht Blut in Ladennähe → Straßenruf sinkt,
// Personal macht einen Bogen. Je ein Mopp und Eimer liegen ab Spielbeginn in der Putzecke am Waschbecken (spot_sink).
// Flecken: { p, n, r, a (Stärke 0..1), k ('splat'|'drop'|'pool'), t0 (Spielzeit, Lache wächst), v (Muster 0..3) } – gespeichert, Koop gespiegelt.
// Darstellung: ein InstancedMesh (Atlas mit 4 Mustern, Stärke je Instanz über eigenes Attribut), höchstens MAX Flecken (die schwächsten fallen weg).
// Schnittstelle: app.blood.splat(p, n, r, kind) · pool(p, r, t0) · stains · visibleCount() · avoidList() · clean(stain, eff) · gear(it)
import * as THREE from 'three';
import * as A from './assets.js';
import { BURGLARY } from './data.js';

const MAX = 400, REACH = 2.8, WIPE = .25, SWEEP = .45, DIP_R = 3.2, UP = new THREE.Vector3(0, 1, 0), Z = new THREE.Vector3(0, 0, 1);
const SINK_FALLBACK = [15.62, 0, -2.6, -Math.PI / 2];   // Putzecke an der Ostwand zwischen Tor 2 und Tor 3 (Rampe), Front zur Halle
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _v = new THREE.Vector3();
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));

export class Blood {
  constructor() { this.name = 'blood'; this.stains = []; this.cx = new Map(); this.ver = 1; this.drawn = 0; this.sentVer = 0; this.sendT = 0; this.repT = 0; this.sink = null; }
  init(app) {
    this.app = app; app.blood = this;
    // Atlas: 4 Muster (Spritzer, Tropfen, Lache, Wischspur) als Graustufen-Alpha
    const S = 256, cv = document.createElement('canvas'); cv.width = cv.height = S * 2; const g = cv.getContext('2d');
    let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const blob = (cx, cy, r, a = 1) => { const gr = g.createRadialGradient(cx, cy, r * .2, cx, cy, r); gr.addColorStop(0, `rgba(255,255,255,${a})`); gr.addColorStop(.75, `rgba(255,255,255,${a * .9})`); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fill(); };
    // 0 Spritzer: Kern + Strahlen + Tröpfchen
    blob(128, 128, 42); for (let i = 0; i < 26; i++) { const a = rnd() * 6.28, L = 40 + rnd() * 80; for (let k = 0; k < 6; k++) blob(128 + Math.cos(a) * L * k / 6, 128 + Math.sin(a) * L * k / 6, (1 - k / 7) * (6 + rnd() * 6)); blob(128 + Math.cos(a) * L * 1.05, 128 + Math.sin(a) * L * 1.05, 3 + rnd() * 5); }
    // 1 Tropfen: wenige runde Punkte
    for (let i = 0; i < 9; i++) blob(S + 50 + rnd() * 156, 50 + rnd() * 156, 7 + rnd() * 16);
    // 2 Lache: große unregelmäßige Fläche
    for (let i = 0; i < 22; i++) { const a = rnd() * 6.28, d = rnd() * 70; blob(128 + Math.cos(a) * d, S + 128 + Math.sin(a) * d, 38 + rnd() * 40); }
    // 3 Wischspur: Bogen aus Schlieren
    for (let i = 0; i < 40; i++) { const t = i / 40, a = -1.2 + t * 2.4; blob(S + 128 + Math.sin(a) * 85, S + 150 - Math.cos(a) * 60, 16 + rnd() * 8, .5 + rnd() * .3); }
    const tex = new THREE.CanvasTexture(cv); tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY; tex.userData.crisp = false;
    const mat = new THREE.MeshStandardMaterial({ color: 0x5a0606, roughness: .25, metalness: 0, alphaMap: tex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 });
    mat.name = 'blood';
    mat.onBeforeCompile = sh => {
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float aA; attribute float aV; varying float vA;')
        .replace('#include <uv_vertex>', '#include <uv_vertex>\nvA = aA; vAlphaMapUv = vAlphaMapUv * .5 + vec2(mod(aV, 2.), floor(aV / 2.)) * .5;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vA;')
        .replace('#include <alphamap_fragment>', '#include <alphamap_fragment>\ndiffuseColor.a *= vA; diffuseColor.rgb *= mix(1.0, .55, vA);');
    };
    mat.customProgramCacheKey = () => 'blood1';
    const geo = new THREE.PlaneGeometry(1, 1); geo.setAttribute('aA', new THREE.InstancedBufferAttribute(new Float32Array(MAX), 1)); geo.setAttribute('aV', new THREE.InstancedBufferAttribute(new Float32Array(MAX), 1));
    this.mesh = new THREE.InstancedMesh(geo, mat, MAX); this.mesh.count = 0; this.mesh.frustumCulled = false; this.mesh.renderOrder = 2;
    this.mesh.userData.noBatch = 1; this.mesh.userData.noAO = 1; this.mesh.receiveShadow = true; app.scene.add(this.mesh);
    // Wasser im Eimer (für frei stehende Eimer): Scheibe, Farbe je Rotanteil
    this.waterMat = new THREE.MeshStandardMaterial({ color: 0x6f8fa0, roughness: .08, transparent: true, opacity: .85 });
    this.waters = [];
    app.on((name) => { if (name === 'newGame') this._starter(); });
  }
  refresh() {
    const W = this.app.world;
    if (!W.spots.spot_sink) { const [x, y, z, r] = SINK_FALLBACK; W.spots.spot_sink = { p: new THREE.Vector3(x, y, z), q: new THREE.Quaternion().setFromAxisAngle(UP, r), ud: {} }; }
    if (!this.sink) { const st = W.place('sink', 'p_sink', 'spot_sink'); if (st) { this.sink = st; if (!A.tpl('p_sink')) this._fallbackSink(st); } }
  }
  _fallbackSink(st) {
    st.obj.clear(); const m = A.flatMat('df_sink', 0xd8dcdc, .3, .4), b = new THREE.Mesh(new THREE.BoxGeometry(.5, .2, .7), m); b.position.set(.25, .85, 0); st.obj.add(b);
    st.cols = this.app.phys.addStatic([{ c: [.25, .85, 0], h: [.25, .1, .35], q: [0, 0, 0, 1] }], st.obj, st);
  }
  // Mopp + Eimer neben dem Waschbecken (neues Spiel)
  _starter() {
    const app = this.app, s = app.world.spots.spot_sink; if (!s) return;
    // Marken m_bucket / m_mop des Waschbeckens (b_defense.py), sonst feste Abstände; der Mopp lehnt aufrecht an der Wand (Kopf unten)
    const st = this.sink, mk = n => st?.marks?.[n] ? app.world.markWorld(st, n).p : null;
    const loc = (x, z) => new THREE.Vector3(x, 0, z).applyQuaternion(s.q).add(s.p);
    const pb = mk('m_bucket') || loc(.56, .2), pm = mk('m_mop') || loc(.51, -.16);
    const b = app.items.create('c:bucket', []), m = app.items.create('c:mop', []);
    app.items.free(b, pb.clone().setY(.01), s.q.clone(), { sleep: true });
    const qm = s.q.clone().multiply(new THREE.Quaternion().setFromAxisAngle(Z, -Math.PI / 2 + .08));   // Stiel (+x) nach oben → Kopf unten, leicht zur Wand geneigt
    app.items.free(m, pm.clone().setY(.75), qm, { sleep: true });
  }
  // ---------- Flecken ----------
  splat(p, n, r = .2, k = 'splat') {
    if (this.app.coop?.guest) return null;
    const st = { p: p.clone(), n: n.clone().normalize(), r, a: k === 'drop' ? .85 : 1, k, t0: this.app.eco?.S.time ?? 0, v: k === 'pool' ? 2 : k === 'drop' ? 1 : 0, rot: Math.random() * 6.28 };
    if (st.n.y > .7) st.p.y = Math.max(st.p.y, .004);
    // Tropfen auf einen vorhandenen Fleck: diesen verstärken statt einen neuen
    if (k === 'drop') { const o = this.stains.find(x => x.k !== 'splat' && x.p.distanceTo(st.p) < x.r * .5); if (o) { o.a = Math.min(1, o.a + .2); this.ver++; return o; } }
    this.stains.push(st); if (this.stains.length > MAX) { this.stains.sort((a, b) => b.a - a.a); this.stains.length = MAX; }
    this.ver++; this.app.events?.('bloodSplat', { k }); return st;
  }
  pool(p, r, t0) { const st = this.splat(new THREE.Vector3(p.x, .005, p.z), UP, r, 'pool'); if (st) st.t0 = t0; return st; }
  size(st, now = this.app.eco?.S.time ?? 0) { return st.k === 'pool' ? st.r * 2 * clamp(.3 + (now - st.t0) / 40, .3, 1) : st.r * 2; }
  visibleCount(min = .15) { return this.stains.filter(s => s.a > min).length; }
  avoidList() { return this.stains.filter(s => s.a > .2 && s.n.y > .7).map(s => ({ p: s.p, r: Math.max(.5, s.r + .25) })); }
  // ---------- Zubehör ----------
  gear(it) { let d = this.cx.get(it.id); if (!d) this.cx.set(it.id, d = it.key === 'c:bucket' ? { water: 1, red: 0 } : { wet: 0, dirt: 0 }); return d; }
  _target(ia) {   // Fleck in Blickrichtung
    if (!ia.origin) return null; const hit = this.app.phys.ray(ia.origin, ia.dir, REACH, ((0xffff) << 16) | 1); if (!hit) return null;
    let best = null, bd = 1e9;
    for (const s of this.stains) { if (s.a <= .01) continue; const d = s.p.distanceTo(hit.point); const R = this.size(s) * .5 + .3; if (d < R && d < bd) { bd = d; best = s; } }   // großzügig: der Mopp ist breit, Spritzer neben dem Fleck zählen mit
    return best;
  }
  _inHand(ia, key) { return ia.hand.find(it => it.key === key) || null; }   // ein Stapel, eine Warenart: Mopp ODER Eimer in den Händen
  atSink(ia) { const st = ia.tStation?.(); return st?.type === 'sink' || (this.sink && this.app.player.pos.distanceTo(this.sink.obj.position) < 1.6 && ia.target?.toi < 2.2 && st?.obj === this.sink.obj); }
  _near(ia) {   // Eimer mit Wasser in der Nähe (abgestellt oder in eigener Hand) – Mopp taucht ein, ohne genau zielen zu müssen
    const p = ia?.origin || this.app.player.pos, own = ia?.hand || []; let best = null, bd = DIP_R;   // origin: auch Koop-Gast (Host führt dessen Tasten aus)
    for (const b of this.app.items.map.values()) {
      if (b.key !== 'c:bucket' || (b.state !== 'free' && !own.includes(b))) continue;
      const d = b.state === 'free' ? Math.hypot(b.pose.p.x - p.x, b.pose.p.z - p.z) : 0; if (d < bd && this.gear(b).water >= .1) { bd = d; best = b; }
    }
    return best;
  }
  clean(st, eff) { const before = st.a; st.a = Math.max(0, st.a - WIPE * eff); if (st.a <= .1) st.a = 0; this.ver++; return before - st.a; }   // Rest unter 10 % ist kaum zu sehen: weg (sonst blieb ein blasser Saum, auf den man extra zielen musste)
  wipe(ia) {
    const app = this.app, t = app.t, mop = this._inHand(ia, 'c:mop'); if (!mop) return false;
    const st = this._target(ia); if (!st) return false;
    const d = this.gear(mop);
    if (d.wet < .05 || d.dirt > .8) {   // trocken/voller Blut: von selbst im nahen Eimer bzw. am Waschbecken tränken (Leon 05.12.2026: „Tunken soll einfacher sein“)
      if (this.atSink(ia)) return this.rinse(ia);
      const b = this._near(ia); if (b) return this.dip(ia, b);
      this._msg(t(d.wet < .05 ? 'bl.dry' : 'bl.dirty')); app.audio?.play('deny'); return true;
    }
    // ein Wischzug nimmt alle Flecken um die Mopp-Stelle mit (Spritzer, Tropfen, Pfütze) – vorher nur einen Fleck, ~14 Züge je Fleck
    const eff = (.45 + .55 * d.wet) * (1 - d.dirt * .5); let got = 0;
    for (const s of this.stains) { if (s.a <= 0) continue; const k = s === st ? 1 : clamp(3 - 2 * s.p.distanceTo(st.p) / SWEEP, 0, 1); if (k > 0) got += this.clean(s, eff * k); }
    d.wet = Math.max(0, d.wet - .025); d.dirt = Math.min(1, d.dirt + got * .12 + .003);
    const gone = this.stains.filter(x => x.a <= 0).length;
    if (gone) { this.stains = this.stains.filter(x => x.a > 0); this.ver++; for (let i = 0; i < gone; i++) app.events?.('bloodClean', {}); }
    app.audio?.play('df_mop', { vol: .5 }); app.events?.('wipe', { a: st.a, eff }); return true;
  }
  dip(ia, bucket) {
    const app = this.app, mop = this._inHand(ia, 'c:mop'); if (!mop || !bucket) return false;
    const b = this.gear(bucket), m = this.gear(mop);
    if (b.water < .1) { this._msg(app.t('bl.noWater')); app.audio?.play('deny'); return true; }
    b.red = Math.min(1, b.red + m.dirt * .12 + .01); b.water = Math.max(0, b.water - .03);
    m.wet = 1; m.dirt = clamp(b.red * .35, 0, 1);
    app.audio?.play('df_splash'); app.events?.('dip', { red: b.red }); this._msg(app.t(b.red > .6 ? 'bl.redWater' : 'bl.dipped')); return true;
  }
  rinse(ia) { const m = this.gear(this._inHand(ia, 'c:mop')); m.wet = 1; m.dirt = 0; this.app.audio?.play('df_splash'); this.app.events?.('dip', { red: 0 }); this._msg(this.app.t('bl.rinsed')); return true; }
  fill(ia) {
    const app = this.app, bucket = this._inHand(ia, 'c:bucket'); if (!bucket) return false;
    const b = this.gear(bucket), had = b.red > .05;
    b.water = 1; b.red = 0; app.audio?.play('df_splash', { vol: 1 }); app.events?.('bucketFill', { emptied: had });
    this._msg(app.t(had ? 'bl.emptied' : 'bl.filled')); return true;
  }
  _msg(s) { const now = this.app.time; if (s === this._lastMsg && now - this._lastMsgT < 1.5) return; this._lastMsg = s; this._lastMsgT = now; this.app.ui?.toast(s, ''); }
  // ---------- Haken (über defense.js) ----------
  primary(ia) { return !!this._inHand(ia, 'c:mop') && this.wipe(ia); }
  use(ia) {
    const it = ia.tItem?.();
    if (this._inHand(ia, 'c:bucket') && ia.tStation?.()?.type === 'sink') return this.fill(ia);
    if (this._inHand(ia, 'c:mop')) {
      if (it?.key === 'c:bucket') return this.dip(ia, it);
      if (ia.tStation?.()?.type === 'sink') return this.rinse(ia);
      const b = !it && this._near(ia); if (b) return this.dip(ia, b);   // E irgendwo in Eimer-Nähe: eintauchen
      if (this._target(ia)) return this.wipe(ia);
    }
    return false;
  }
  prompt(ia, P) {
    const app = this.app, t = app.t, mop = this._inHand(ia, 'c:mop'), bucket = this._inHand(ia, 'c:bucket'), it = ia.tItem?.(), st = ia.tStation?.();
    if (st?.type === 'sink') { P.title = t('st.sink'); if (bucket) { const b = this.gear(bucket); P.sub = t('bl.bucketState', { w: Math.round(b.water * 100), r: Math.round(b.red * 100) }); P.keys.push(['E', t(b.red > .05 ? 'bl.k.empty' : 'bl.k.fill')]); } else if (mop) P.keys.push(['E', t('bl.k.rinse')]); else P.sub = t('bl.sinkHint'); return true; }
    if (it?.key === 'c:bucket') { const b = this.gear(it); P.sub = t('bl.bucketState', { w: Math.round(b.water * 100), r: Math.round(b.red * 100) }); if (mop) P.keys.push(['E', t('bl.k.dip')]); }
    if (it?.key === 'c:mop') { const m = this.gear(it); P.sub = t('bl.mopState', { w: Math.round(m.wet * 100), d: Math.round(m.dirt * 100) }); }
    const s = this._target(ia);
    if (s && (mop || !ia.handCount())) {
      P.title = t('bl.stain'); P.sub = t('bl.stainSub', { n: Math.round(s.a * 100) }) + (mop ? ' · ' + t('bl.mopState', { w: Math.round(this.gear(mop).wet * 100), d: Math.round(this.gear(mop).dirt * 100) }) : ' · ' + t('bl.needMop'));
      if (mop) P.keys.push(['LMB', t('bl.k.wipe')]); if (mop && !it && this._near(ia)) P.keys.push(['E', t('bl.k.dip')]);
      return true;
    }
    if (mop && !it && !st) { const m = this.gear(mop); P.sub = t('bl.mopState', { w: Math.round(m.wet * 100), d: Math.round(m.dirt * 100) }); if (this._near(ia)) P.keys.push(['E', t('bl.k.dip')]); }
    return false;
  }
  // ---------- pro Schritt ----------
  update(dt) {
    const app = this.app; if (!app.eco || app.coop?.guest) return;
    // Laden: Kundschaft sieht Blut (Flecken < 9 m von einer Kundin) → Straßenruf sinkt (je Spielminute)
    this.repT += dt; if (this.repT > 60) { this.repT = 0; const cs = app.shop?.customers || [];
      if (cs.length && this.stains.some(s => s.a > .2 && cs.some(c => c.w && c.w.pos.distanceTo(s.p) < 9))) { app.eco._rep?.(-BURGLARY.stainRep * 2); app.events?.('bloodSeen'); app.ui?.toast(app.t('bl.customerSaw'), 'bad'); } }
    if (app.coop?.host) { this.sendT += dt; if (this.ver !== this.sentVer) this.sendT = Math.max(this.sendT, .5); }
  }
  frame() {
    const app = this.app, now = app.eco?.S.time ?? 0;
    // Instanzen nur bei Änderung neu schreiben (Lachen wachsen 40 s lang: dann je Bild)
    const growing = this.stains.some(s => s.k === 'pool' && now - s.t0 < 42);
    if (this.ver !== this.drawn || growing) {
      this.drawn = this.ver; const aA = this.mesh.geometry.attributes.aA, aV = this.mesh.geometry.attributes.aV; let n = 0;
      for (const s of this.stains) {
        if (s.a <= .005) continue; const sz = this.size(s, now);
        _q.setFromUnitVectors(Z, s.n).multiply(new THREE.Quaternion().setFromAxisAngle(Z, s.rot || 0));
        _m.compose(_v.copy(s.p).addScaledVector(s.n, .004 + n * 1e-6), _q, _s.set(sz, sz, 1)); this.mesh.setMatrixAt(n, _m);
        aA.array[n] = clamp(s.a, 0, 1); aV.array[n] = s.v ?? 0; n++;
      }
      this.mesh.count = n; this.mesh.instanceMatrix.needsUpdate = true; aA.needsUpdate = true; aV.needsUpdate = true;
    }
    // Wasser in frei stehenden Eimern
    let k = 0;
    for (const it of app.items.map.values()) {
      if (it.key !== 'c:bucket' || it.state !== 'free' || !this.cx.get(it.id)?.water) continue;
      const d = this.cx.get(it.id); let m = this.waters[k]; if (!m) { m = new THREE.Mesh(new THREE.CircleGeometry(.13, 18).rotateX(-Math.PI / 2), this.waterMat.clone()); m.userData.noBatch = 1; app.scene.add(m); this.waters[k] = m; }
      const mw = it.K?.marks?.m_water, h = +(mw?.ud?.h ?? .2), R = +(mw?.ud?.r ?? .13);   // Wasserspiegel: Marke m_water (Boden innen), h = volle Füllhöhe
      m.visible = true; m.position.copy(it.pose.p).add((mw ? mw.p.clone() : new THREE.Vector3(0, .015, 0)).add(new THREE.Vector3(0, h * d.water, 0)).applyQuaternion(it.pose.q)); m.quaternion.copy(it.pose.q);
      m.scale.setScalar((R / .13) * (.86 + .14 * d.water));
      m.material.color.setRGB(.44 + .2 * d.red, .56 * (1 - d.red * .85), .63 * (1 - d.red * .85)); k++;
    }
    for (let i = k; i < this.waters.length; i++) this.waters[i].visible = false;
  }
  // ---------- Koop ----------
  coopState() {
    if (!(this.ver !== this.sentVer || this.sendT > 2)) return null; this.sentVer = this.ver; this.sendT = 0;
    const r = v => Math.round(v * 1000) / 1000;
    return { s: this.stains.map(s => [r(s.p.x), r(s.p.y), r(s.p.z), r(s.n.x), r(s.n.y), r(s.n.z), r(s.r), r(s.a), s.k[0], r(s.t0), s.v, r(s.rot || 0)]), g: Object.fromEntries(this.cx) };
  }
  coopApply(m) {
    if (!m || !this.app.coop?.guest) return;
    const K = { s: 'splat', d: 'drop', p: 'pool' };
    this.stains = m.s.map(a => ({ p: new THREE.Vector3(a[0], a[1], a[2]), n: new THREE.Vector3(a[3], a[4], a[5]), r: a[6], a: a[7], k: K[a[8]], t0: a[9], v: a[10], rot: a[11] }));
    this.cx = new Map(Object.entries(m.g || {}).map(([k, v]) => [+k, v])); this.ver++;
  }
  // ---------- Speichern ----------
  save() {
    const r = v => Math.round(v * 1000) / 1000, g = {};
    for (const [id, d] of this.cx) if (this.app.items.map.get(id)) g[id] = d;
    return { s: this.stains.map(s => ({ p: s.p.toArray().map(r), n: s.n.toArray().map(r), r: r(s.r), a: r(s.a), k: s.k, t0: r(s.t0), v: s.v, rot: r(s.rot || 0) })), g };
  }
  load(d) {
    this.clear(); if (!d) return;
    this.stains = (d.s || []).map(s => ({ p: new THREE.Vector3().fromArray(s.p), n: new THREE.Vector3().fromArray(s.n), r: s.r, a: s.a, k: s.k, t0: s.t0, v: s.v ?? 0, rot: s.rot ?? 0 }));
    for (const [id, x] of Object.entries(d.g || {})) if (this.app.items.map.get(+id)) this.cx.set(+id, { ...x });
    this.ver++;
  }
  clear() { this.stains = []; this.cx.clear(); this.ver++; }
  state() { return { n: this.stains.length, stains: this.stains.map(s => ({ p: s.p.toArray(), a: s.a, k: s.k, r: s.r })), gear: Object.fromEntries(this.cx) }; }
}
