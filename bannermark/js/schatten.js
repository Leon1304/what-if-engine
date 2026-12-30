// Sonnenschatten in zwei Lagen: Unbewegtes (Bäume, Felsen, Häuser, Mauern) steht in einer gespeicherten Tiefenkarte, jedes Bild wird sie kopiert (kostet fast nichts) und nur Bewegtes kommt frisch dazu.
// Die gespeicherte Karte reicht über das Bild hinaus. Eine neue entsteht nebenher in kleinen Teilen über mehrere Bilder und löst die alte auf einmal ab: wenn die Kamera auf den Rand zuläuft, die Sonne ein Stück weiter ist oder sich etwas Unbewegtes ändert.
// Bis dahin gilt die alte ganz, auch für das Bewegte: Sonnenstand und Texelraster beider Lagen passen immer zusammen, nichts springt. Nur wenn die Kamera weiter springt, als die Karte reicht, entsteht sie in einem Bild.
// Was unbewegt ist, wird nicht angemeldet, sondern verglichen: Boden (alles unter ter.root) immer (reihum, je Bild ein Achtel), Häuser und Mauern, sobald sich ihre Werte je Exemplar REIF Bilder lang nicht geändert haben. Ändern sie sich, werden sie sofort wieder frisch gezeichnet.
// Das Zeichnen selbst macht weiter three (WebGLShadowMap, mit onBeforeShadow und customDepthMaterial), es bekommt nur kürzere Listen
import * as THREE from 'three';
import { SHAD, SUND } from './assets.js';
const REIF = 30, TEILE = 8, VOR = .3, RAND = 1.25, HAUS = /^(?!u_|hi_|a_|t_|c_|p_|d_|w_|g_|s_|k_|x_|rt_|ship)/, V = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), KUGEL = new THREE.Sphere();
const liste = L => ({ visible: true, layers: { test: () => false }, children: L }), menge = m => (m.isInstancedMesh ? m.count : m.geometry.instanceCount ?? 1), gross = m => Math.min(m.geometry.drawRange.count, m.geometry.index?.count ?? m.geometry.attributes.position.count) / 3 * menge(m);
// Felder aus streu.js sind unsichtbar, solange keine ihrer Kacheln geladen ist; für die Karte zählen sie trotzdem
const da = o => o.feld ? !o.feld.hid && o.feld.len > 0 : o.visible;
// Bewegt sich ein Netz von selbst, ohne dass sich seine Werte ändern? Uhr als Gelenk oder wehendes Tuch (figs.js: Kanal 8, Achse 5), Trümmer (physik.js: aPc), Baustellen (Schnittebene)
const UHR = new WeakMap(), lebt = m => { const A = m.geometry.attributes, a = A.aAx?.array; if (A.aPc || m.material.clippingPlanes?.length) return true; if (!a) return false; let q = UHR.get(a); if (q == null) { q = false; for (let i = 0; i < a.length && !q; i += 2) q = a[i + 1] !== 0 && (a[i] % 8 === 5 || a[i] >> 3 === 8); UHR.set(a, q); } return q; };
// Abbild dessen, was den Schatten eines Netzes bestimmt; Farbe, Ruß und Glut zählen nicht (Ruß nur dort, wo er Löcher macht)
function nimm(m) {
  if (m.feld) return { ver: m.feld.ver };
  const g = m.geometry, n = menge(m), b = [], voll = m.customDepthMaterial?.customProgramCacheKey() !== 'figd', da = new Map(), auf = (o, k) => { let q = da.get(o); if (!q) { da.set(o, q = { o, v: o.version, k, c: o.array.slice(0, n * k), aus: new Uint8Array(k) }); b.push(q); } return q; };
  if (m.isInstancedMesh) auf(m.instanceMatrix, 16); for (const k in g.attributes) { const a = g.attributes[k]; if (a.isInterleavedBufferAttribute && a.data.isInstancedInterleavedBuffer) { const q = auf(a.data, a.data.stride); if (k === 'iC') q.aus.fill(1, a.offset, a.offset + (voll ? 3 : 4)); else if (k === 'iX') q.aus[a.offset + 2] = 1; } else if (a.isInstancedBufferAttribute) auf(a, a.itemSize); else if (!a.isInterleavedBufferAttribute) b.push({ o: a, v: a.version, c: null }); } return { g, n, mat: m.material, M: m.matrixWorld.clone(), b };
}
// tol: Zittern beim Hacken zählt am Boden nicht als Änderung (sonst entstünde die Karte bei jedem Axthieb neu)
function gleich(m, s, tol) {
  if (m.feld) return s.ver === m.feld.ver;
  if (s.g !== m.geometry || s.mat !== m.material || s.n !== menge(m) || !s.M.equals(m.matrixWorld)) return false;
  for (const q of s.b) { if (q.o.version === q.v) continue; if (!q.c) return false; const a = q.o.array, c = q.c, k = q.k, l = s.n * k; for (let i = 0; i < l; i++) if (a[i] !== c[i] && !q.aus[i % k] && !(Math.abs(a[i] - c[i]) < tol)) return false; q.v = q.o.version; } return true;
}
export class Schatten {
  constructor(r, sun, low) {
    this.r = r; this.sun = sun; this.low = low; this.stufe = 0; this.t = 0; this.A = this.B = null; this.rec = new WeakMap(); this.M = []; this.H = []; this.K = []; this.bl = null; this.vel = [0, 0, 0, 0]; this.alt = null; this.zahl = { sofort: 0, eilig: 0, ruhig: 0 }; this.fest = new Set(); this.frei = []; this.F = null; this.go = 0; this.ter = null;
    const s = this.s2 = new THREE.DirectionalLight(); this.cam(s.shadow.camera); this.cam(sun.shadow.camera); sun.castShadow = true; const sm = r.shadowMap, o = this.orig = sm.render; sm.autoUpdate = false; sm.needsUpdate = false; sm.render = (L, scene, cam) => { if (!L.length) return; if (sm.needsUpdate) { o.call(sm, L, scene, cam); this.zwang = 1; return; } if (this.go) { this.go = 0; this._bild(scene, cam); } };
    this.F = sun.shadow.map = this._rt(); SHAD.value = this.F.depthTexture;
  }
  cam(c) { c.near = 1; c.far = 260; }
  // Unter Last (view.js _pace) Stufe 1: seltener erneuert (Bewegtes jedes zweite Bild, Sonnenstand in größeren Schritten). Halb so feine Karten bringen gemessen fast nichts dazu, sehen aber schlechter aus
  get spare() { return !this.stufe; } get cut() { return this.stufe > 0; } less() { this.stufe = 1; } more() { this.stufe = 0; }
  get n() { return (this.low ? 1024 : 2048) * RAND; } get takt() { return (this.low ? 2 : 1) + this.stufe; }
  // Tiefenkarte ohne Farbe: three legt immer ein Farbbild an, hier braucht es keiner
  _rt() { if (this.frei.length) return this.frei.pop(); const n = this.n, d = new THREE.DepthTexture(n, n, THREE.FloatType); d.magFilter = d.minFilter = THREE.LinearFilter; d.compareFunction = THREE.LessEqualCompare; const t = new THREE.WebGLRenderTarget(n, n, { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthTexture: d }), { r } = this, g = r.getContext(), a = r.state; r.initRenderTarget(t); a.bindFramebuffer(g.FRAMEBUFFER, this._fb(t)); g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, null, 0); g.deleteTexture(r.properties.get(t.texture).__webglTexture); a.bindFramebuffer(g.FRAMEBUFFER, null); return t; }
  _fb(t) { return this.r.properties.get(t).__webglFramebuffer; } _weg(t) { t.depthTexture.dispose(); t.dispose(); }
  // Bildausschnitt [x0, x1, y0, y1] von der Sonne aus; E = Ecken am Boden (light.js), q = Lage mit Achsen X, Y
  _eng(q, P) { let a = 1e9, b = -1e9, c = 1e9, d = -1e9; for (const [x, z] of P.E) for (const y of [-1, 6]) { V.set(x + P.x, y, z + P.z); const u = V.dot(q.X), v = V.dot(q.Y); a = Math.min(a, u); b = Math.max(b, u); c = Math.min(c, v); d = Math.max(d, v); } return [a, b, c, d]; }
  _drin(q, e) { return e[0] >= q.u - q.w && e[1] <= q.u + q.w && e[2] >= q.v - q.h && e[3] <= q.v + q.h; }
  _lage() { const Z = SUND.value.clone(), X = new THREE.Vector3().crossVectors(UP, Z).normalize(); return { Z, X, Y: new THREE.Vector3().crossVectors(Z, X) }; }
  // Neue Lage um den Ausschnitt: Feinheit wie bisher (2048 Felder auf den gerundeten Ausschnitt), dazu ein Rand, der in Laufrichtung vorausliegt; am Texelraster eingerastet
  _plan(P) {
    const q = this._lage(), n = this.n, e = this._eng(q, P), l = this._vor(e), G = v => { const s = v > 40 ? 8 : v > 16 ? 4 : 2; return Math.ceil(v / s) * s; }; q.qw = G(Math.max(e[1] - e[0], l[1] - l[0]) / 2); q.qh = G(Math.max(e[3] - e[2], l[3] - l[2]) / 2); q.w = q.qw * RAND; q.h = q.qh * RAND; q.n = n; q.k = 2 * Math.max(q.w, q.h) / n;
    const mitte = (a, b, c, d, R) => { const m = (a + b) / 2, f = Math.max(0, R - (b - a) / 2) * .9; return m + Math.max(-f, Math.min(f, (c + d) / 2 - m)); }, kx = 2 * q.w / n, ky = 2 * q.h / n; q.u = Math.round(mitte(e[0], e[1], l[0], l[1], q.w) / kx) * kx; q.v = Math.round(mitte(e[2], e[3], l[2], l[3], q.h) / ky) * ky; return q;
  }
  _vor(e) { return e.map((v, i) => v + this.vel[i] * VOR); }
  _setz(L, q) { const c = L.shadow.camera; c.left = -q.w; c.right = q.w; c.top = q.h; c.bottom = -q.h; c.updateProjectionMatrix(); L.shadow.mapSize.setScalar(q.n); L.target.position.set(0, 0, 0).addScaledVector(q.X, q.u).addScaledVector(q.Y, q.v); L.position.copy(L.target.position).addScaledVector(q.Z, 130); L.updateMatrixWorld(); L.target.updateMatrixWorld(); L.shadow.bias = -.0004; L.shadow.intensity = .83; L.shadow.normalBias = .02 + q.k * .9; }
  // Je Bild vor dem Zeichnen: Reicht die Karte noch, oder braucht es eine neue? P = { x, z, E }
  update(P, dt) {
    this.go = 1; this.P = P; const A = this.A; if (!A) { this.soll = 2; this.vel.fill(0); this.alt = P; this._setz(this.sun, this._plan(P)); return; }
    const e = this._eng(A, P), o = this._eng(A, this.alt); this.alt = P; if (dt > 0) for (let i = 0; i < 4; i++) { const v = (e[i] - o[i]) / dt; this.vel[i] = Math.abs(v) > 200 ? 0 : this.vel[i] + (v - this.vel[i]) * .35; } this.ruht = this.vel.every(v => Math.abs(v) < .5);
    const w = Math.acos(Math.min(1, A.Z.dot(SUND.value))), G = Math.max((e[1] - e[0]) / 2 / A.qw, (e[3] - e[2]) / 2 / A.qh), eng = this._plan(P); if (!this._drin(A, e) || w > .05) this.soll = 2; else if (!this._drin(A, this._vor(e)) || (G < .9 && eng.qw * eng.qh < A.qw * A.qh) || w > Math.max(.0015, .05 * A.k) * (this.stufe ? 3 : 1)) this.soll = 1; else this.soll = 0;
  }
  // Stimmt das gemerkte Abbild noch? Sonst neu nehmen
  _nimm(o, tol) { let q = this.rec.get(o); if (!q) this.rec.set(o, q = { s: null, t: 0 }); if (!q.s || !gleich(o, q.s, tol)) { q.s = nimm(o); q.t = this.t; } return q; }
  // Boden (über tausend Netze) reihum durchsehen, je Bild ein Achtel. 1 = am Ende einer Runde passt etwas nicht mehr zur Karte
  _boden(alles) {
    const root = this.ter?.root, A = this.A; if (!root) return 0; if (!this.bl) { const L = this.bl = [], geh = o => { if (!da(o)) return; if (o.isMesh && o.castShadow) L.push(o); for (const c of o.children) geh(c); }; geh(root); this.bi = this.bh = this.bn = 0; }
    const L = this.bl, end = alles ? L.length : Math.min(L.length, this.bi + Math.ceil(L.length / 8)); for (; this.bi < end; this.bi++) { const o = L[this.bi], q = this._nimm(o, .08), s = A?.s.get(o); if (s) { if (s === q.s) this.bh++; } else if (A && (!o.frustumCulled || A.f.intersectsObject(o))) this.bn = 1; }
    if (end < L.length) return 0; this.K = L; this.bl = null; return A && (this.bh < A.s.size - A.haus || this.bn) ? 1 : 0;
  }
  // Alles andere: M = in diesem Bild frisch zu zeichnen, H = unbewegte Häuser und Mauern. 1 = neue Karte lohnt sich, 2 = alte Schatten müssen schnell weg
  _lies(scene) {
    const { t, A, M, H, fest } = this, v = this.ter?.view, root = this.ter?.root; M.length = H.length = 0; fest.clear(); if (v?.figs) for (const [k, f] of v.figs) if (f.o.house && HAUS.test(k)) fest.add(f.m); for (const L of [v?.walls?.arms, v?.walls?.posts]) if (L) for (const a of L.values()) fest.add(a.m);
    let haus = 0, reif = 0; const geh = o => { if (!o.visible || o === root) return; if (o.isMesh && o.castShadow) { if (!fest.has(o) || lebt(o)) M.push(o); else { const q = this._nimm(o, 0), alt = t - q.t > REIF; if (alt) H.push(o); if (A?.s.get(o) === q.s) haus++; else { M.push(o); if (alt) reif = 1; } } } const L = o.children; for (let i = 0; i < L.length; i++) geh(L[i]); }; geh(scene); if (!A) return 0;
    if (A.haus > haus && this.ruht && t - (this.te ?? -99) > 12) { this.te = t; return 2; } return A.haus > haus || (reif && t - A.t > 60) ? 1 : 0;
  }
  _beginn(k) {
    const { s2 } = this, q = this.B = Object.assign(this._plan(this.P), { s: new Map(), i: 0, haus: 0, rt: this._rt(), T: [] }); this._setz(s2, q); s2.shadow.map = q.rt; s2.shadow.updateMatrices(s2); q.f = s2.shadow.getFrustum().clone(); this.ter?.streu?.sonne(s2.shadow.camera);
    const L = [...this.H, ...this.K.filter(o => da(o) && o.parent && (!o.frustumCulled || q.f.intersectsObject(o)))], G = L.map(o => gross(o) + 1500), all = G.reduce((a, b) => a + b, 0); let g = 0; for (let i = 0; i < k; i++) q.T.push([]); L.forEach((o, i) => { q.T[Math.min(k - 1, Math.floor((g + G[i] / 2) / all * k))].push(o); g += G[i]; });
  }
  _male(licht, L, cam, leer) { const { r } = this, sm = r.shadowMap, c = r.clear; r.clear = leer; sm.needsUpdate = true; try { this.orig.call(sm, [licht], liste(L), cam); } finally { r.clear = c; sm.needsUpdate = false; } }
  _teil(cam) { const q = this.B, { r } = this, L = q.T[q.i].filter(o => da(o) && o.parent); for (const o of L) o.feld?.sorge(); if (L.length || !q.i) this._male(this.s2, L, cam, q.i ? () => {} : r.clear.bind(r)); for (const o of L) { const h = this.fest.has(o); q.s.set(o, this._nimm(o, h ? 0 : .08).s); if (h) q.haus++; } return ++q.i >= q.T.length; }
  _tausch() { const q = this.B; if (this.A) this.frei.push(this.A.rt); this.A = q; this.B = null; q.t = this.t; q.T = null; this.bl = null; this._setz(this.sun, q); }
  _bild(scene, cam) {
    const t = ++this.t, dran = !this.A || this.zwang || this.soll === 2 || t % this.takt === 0; let neu = 0; if (dran) { neu = this._lies(scene); this.wunsch = Math.max(this.wunsch || 0, neu, this._boden(this.soll === 2)); }
    if (this.soll === 2) { const e = this.B && this._eng(this.B, this.P); if (!e || !this._drin(this.B, e) || this.B.Z.dot(SUND.value) < .9987) { if (this.B) { this.frei.push(this.B.rt); this.B = null; } this._beginn(1); this.zahl.sofort++; } while (this.B.i < this.B.T.length) this._teil(cam); this._tausch(); this.wunsch = 0; this._lies(scene); }      // Kamera- oder Zeitsprung
    else { if (!this.B && dran && (this.soll || this.wunsch)) { const eil = this.wunsch === 2; this.zahl[eil ? 'eilig' : 'ruhig']++; this._beginn(eil ? 3 : this.stufe ? 12 : TEILE); this.wunsch = 0; } if (this.B && (this.B.i >= this.B.T.length || this._teil(cam)) && dran) { this._tausch(); this.wunsch = 0; this._lies(scene); } }
    if (dran) { this.zwang = 0; this._male(this.sun, this.M, cam, () => this._kopie()); }
  }
  _kopie() { const { r, F, A } = this, g = r.getContext(), a = r.state, n = F.width; a.bindFramebuffer(g.READ_FRAMEBUFFER, this._fb(A.rt)); a.bindFramebuffer(g.DRAW_FRAMEBUFFER, this._fb(F)); g.blitFramebuffer(0, 0, n, n, 0, 0, n, n, g.DEPTH_BUFFER_BIT, g.NEAREST); a.bindFramebuffer(g.READ_FRAMEBUFFER, null); }
  drop() { SHAD.value = null; const sm = this.r.shadowMap; sm.render = this.orig; sm.autoUpdate = true; for (const t of [this.F, this.A?.rt, this.B?.rt, ...this.frei]) if (t) this._weg(t); this.sun.shadow.map = this.s2.shadow.map = null; this.A = this.B = this.F = null; this.frei = []; }
}
