// Laptop im Bild + Klemmbrett.
// Laptop3D: Beim Öffnen fährt die Kamera weich vor den Büro-Bildschirm (p_desk, Marke m_screen, Props w/h), die Oberfläche
//   „Caliber OS“ (DOM #laptop aus ui.js) liegt perspektivisch auf der Bildschirmfläche – Klicks, Regler, Suche wie bisher.
//   Technik: die 4 Bildschirmecken werden projiziert und die Oberfläche per CSS matrix3d (Homographie) genau darauf gelegt –
//   ein einzelnes 2D-Element ohne preserve-3d/CSS3DRenderer (der wurde nicht in jedem Browser gezeichnet: leerer blauer Bildschirm).
//   Leichter Bildschirmschein (Punktlicht vor dem Monitor, nur in der Nähe aktiv), dezente Spiegelung/Ränder (CSS), Schließen fährt zurück.
//   Weit weg vom Schreibtisch: kurze Abblende statt Fahrt durch Wände. Flach (wie bisher) bei: Einstellung laptop3d aus (Standard „niedrig“),
//   kleinem Fenster, Gabelstapler, automatischen Tests (navigator.webdriver), außer settings.laptop3d === true.
//   Schnittstelle (ui.js): open() → true = 3D · active · st ('off'|'cut'|'in'|'on'|'out'|'cutOut') · docked (0..1, für Hände/Ton)
// Clipboard: die Auftragskarte (HUD oben rechts) zusätzlich als Klemmbrett an der Lochwand der ersten Werkbank – Canvas-Textur mit
//   Kunde, Zeilen, Haken, Fortschritt; nach Bezahlung Stempel „BEZAHLT“. Zeichnet nur neu, wenn sich etwas ändert.
import * as THREE from 'three';
import { getLang } from './i18n.js';
import { kindId } from './assets.js';
import { lineName } from './interact.js';

const D2R = Math.PI / 180, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2;
const _v = new THREE.Vector3(), _v2 = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4();
const FOV = 44, FILL = .74, MIN_H = 680, FLY_IN = .8, FLY_OUT = .62, FAR = 6.5, CUT = .2;

const CSS = `
#lt3d { position: fixed; inset: 0; z-index: 20; pointer-events: none !important; }
#lt3d .lt3d-wrap { pointer-events: auto; background: #0b0f12; }
#lt3d .lt3d-wrap.closing, #lt3d .lt3d-wrap.closing * { pointer-events: none !important; }
#laptop.l3d { position: absolute; inset: 0; z-index: auto; display: block; background: none; backdrop-filter: none; -webkit-backdrop-filter: none; }
#laptop.l3d .lt-frame { width: 100%; height: 100%; padding: 0; border: 0; border-radius: 0; box-shadow: none; animation: none; background: #11171b; }
#laptop.l3d .lt-screen { border-radius: 0; }
#lt3d .lt3d-glare { position: absolute; inset: 0; pointer-events: none; z-index: 5;
  background: linear-gradient(112deg, rgba(255,255,255,.075) 0%, rgba(255,255,255,.025) 24%, rgba(255,255,255,0) 38%, rgba(255,255,255,0) 72%, rgba(255,255,255,.03) 86%, rgba(255,255,255,0) 100%),
    radial-gradient(ellipse 85% 80% at 50% 45%, rgba(0,0,0,0) 62%, rgba(0,0,0,.32) 100%);
  box-shadow: inset 0 0 0 2px rgba(0,0,0,.65), inset 0 0 26px rgba(0,0,0,.5); }
#lt3d-fade { position: fixed; inset: 0; z-index: 30; background: #050607; opacity: 0; pointer-events: none; }
#ui.l3d-on[data-mode=laptop] #hud { opacity: 0; }
#ui.l3d-on[data-mode=laptop] .h-prompt, #ui.l3d-on[data-mode=laptop] .cross { display: none; }`;

export class Laptop3D {
  constructor() { this.name = 'laptop3d'; this.st = 'off'; this.k = 0; this.docked = 0; this.active = false; this.nearT = 0; }
  init(app) {
    this.app = app; app.laptop3d = this;
    const css = document.createElement('style'); css.id = 'lt3d-css'; css.textContent = CSS; document.head.appendChild(css);
    this.el = document.createElement('div'); this.el.id = 'lt3d'; this.el.style.display = 'none';
    this.ui = document.getElementById('ui'); this.ui.insertBefore(this.el, this.ui.querySelector('#modal'));
    this.wrap = document.createElement('div'); this.wrap.className = 'lt3d-wrap';
    this.glare = document.createElement('div'); this.glare.className = 'lt3d-glare';
    Object.assign(this.wrap.style, { position: 'absolute', left: '0', top: '0', transformOrigin: '0 0' }); this.el.appendChild(this.wrap);
    this.fadeEl = Object.assign(document.createElement('div'), { id: 'lt3d-fade' }); document.body.appendChild(this.fadeEl);
    // Bildschirmschein: immer sichtbar (Lichtzahl bleibt gleich → kein Neuübersetzen der Shader, kein Ruckler), Stärke 0 außer beim Arbeiten
    this.glow = new THREE.PointLight('#bcd9ff', 0, 2.4, 2); this.glow.visible = false; app.scene.add(this.glow);   // aus = unsichtbar (sonst kostet es in jedem Shader; three.js cached beide Varianten)
    addEventListener('resize', () => { if (this.active) this._size(); });
  }
  // 3D erlaubt? (sonst flacher Laptop wie bisher)
  wants() {
    const a = this.app;
    if (!a.gfx('laptop3d')) return false;
    if (navigator.webdriver && a.settings.laptop3d !== true) return false;
    if (innerWidth < 960 || innerHeight < 540) return false;
    if (a.player?.ride || !a.stations?.desk?.marks?.m_screen) return false;
    return true;
  }
  // Zielpose vor dem Bildschirm: Mitte C, Normale n, oben u; Kamera etwas über der Mitte, leicht nach unten (Platz für Hände unten)
  _screen() {
    const st = this.app.stations.desk, m = this.app.world.markWorld(st, 'm_screen'), ud = st.marks.m_screen.ud || {};
    const n = new THREE.Vector3(0, 0, 1).applyQuaternion(m.q), u = new THREE.Vector3(0, 1, 0).applyQuaternion(m.q);
    return { c: m.p, q: m.q, n, u, w: +ud.w || .564, h: +ud.h || .325 };
  }
  _target(S = this._screen()) {
    const t = Math.tan(FOV / 2 * D2R), asp = innerWidth / innerHeight;
    const d = Math.max(S.h / (FILL * 2 * t), S.w / (.9 * 2 * t * asp));
    const p = S.c.clone().addScaledVector(S.n, d).addScaledVector(S.u, d * .04);   // Bildschirm leicht über der Bildmitte, unten Platz für Hände/Tastatur
    const look = S.c.clone().addScaledVector(S.u, -d * .1);
    _m.lookAt(p, look, S.u); const q = new THREE.Quaternion().setFromRotationMatrix(_m);
    return { p, q, fov: FOV, d };
  }
  // DOM-Größe = Bildschirmgröße in Bildpunkten am Zielpunkt (mind. MIN_H hoch → Oberfläche wie gewohnt), Maßstab auf Meter
  _size() {
    const S = this._screen(), T = this._target(S), t = Math.tan(FOV / 2 * D2R);
    const px = S.h / (2 * T.d * t) * innerHeight, H = Math.round(Math.max(MIN_H, px)), W = Math.round(H * S.w / S.h);
    this.wrap.style.width = W + 'px'; this.wrap.style.height = H + 'px';
    this.W = W; this.H = H;
    this.glow.position.copy(S.c).addScaledVector(S.n, .32).addScaledVector(S.u, -.14);
  }
  open() {
    const a = this.app, cam = a.camera;
    if (this.st === 'out' || this.st === 'cutOut') { this._from(); this.st = 'in'; this.k = 0; this.far = false; this.fadeEl.style.opacity = '0'; this.wrap.classList.remove('closing'); return true; }
    if (this.active) return true;
    if (!this.wants()) return false;
    const L = document.getElementById('laptop'); if (!L) return false;
    this.active = true; this.ui.classList.add('l3d-on');
    this.wrap.appendChild(L); this.wrap.appendChild(this.glare); L.classList.add('l3d'); L.classList.remove('in');
    this.el.style.display = ''; this.wrap.classList.remove('closing');
    this._size(); this.wrap.style.opacity = '0'; this._place();
    if (a.interact?.view) a.interact.view.visible = false;
    const S = this._screen(); this.far = cam.position.distanceTo(S.c) > FAR;
    if (this.far) { this.st = 'cut'; this.k = 0; this.home = { p: cam.position.clone(), q: cam.quaternion.clone(), fov: cam.fov }; }
    else { this._from(); this.st = 'in'; this.k = 0; }
    a.audio?.play('whoosh', { vol: .25 });
    return true;
  }
  _from() { const c = this.app.camera; this.from = { p: c.position.clone(), q: c.quaternion.clone(), fov: c.fov }; }
  // Anflug aus der Ferne: Startpunkt 1,5 m vor dem Schreibtisch (hinter dem Stuhl), Blick auf den Bildschirm
  _approach() {
    const S = this._screen(), p = S.c.clone().addScaledVector(S.n, 1.55).add(_v.set(0, .45, 0));
    _m.lookAt(p, S.c, new THREE.Vector3(0, 1, 0)); return { p, q: new THREE.Quaternion().setFromRotationMatrix(_m), fov: this.app.settings.fov };
  }
  _startOut() { this._from(); this.st = 'out'; this.k = 0; this.wrap.classList.add('closing'); if (this.app.player) this.app.player.enabled = false; }
  _end() {
    const a = this.app, cam = a.camera, L = document.getElementById('laptop');
    this.st = 'off'; this.active = false; this.docked = 0; this.ui.classList.remove('l3d-on');
    if (L && L.parentNode === this.wrap) { L.classList.remove('l3d'); this.ui.insertBefore(L, this.el); if (a.ui?.mode !== 'laptop') L.hidden = true; }
    this.el.style.display = 'none'; this.wrap.classList.remove('closing'); this.fadeEl.style.opacity = '0';
    cam.fov = a.settings.fov; cam.updateProjectionMatrix();
    this.glow.intensity = 0; this.glow.visible = false;
    if (a.ui?.mode === 'play') { if (a.player) { a.player.enabled = true; a.player.keys = {}; } if (a.interact?.view) a.interact.view.visible = true; }
  }
  _pose(p, q, fov) { const c = this.app.camera; c.position.copy(p); c.quaternion.copy(q); if (Math.abs(c.fov - fov) > 1e-3) { c.fov = fov; c.updateProjectionMatrix(); } c.updateMatrixWorld(); }
  _lerp(A, B, e, arc = 0) {
    _v.copy(A.p).lerp(B.p, e); if (arc) _v.y += Math.sin(e * Math.PI) * arc;
    _q.copy(A.q).slerp(B.q, e); this._pose(_v, _q, A.fov + (B.fov - A.fov) * e);
  }
  // Schein-Licht vor den Bildschirm setzen (einmal, sobald der Schreibtisch steht)
  _near(dt) {
    if (this.placed || (this.nearT -= dt) > 0) return; this.nearT = 1;
    if (!this.app.stations?.desk?.marks?.m_screen) return;
    const S = this._screen(); this.glow.position.copy(S.c).addScaledVector(S.n, .32).addScaledVector(S.u, -.14); this.placed = true;
  }
  frame(dt) {
    const a = this.app, mode = a.ui?.mode;
    this._near(dt);
    if (this.st === 'off') return;
    // Laptop wurde anders geschlossen (Pause/Menü) → sofort zurück; normal (Spiel) → Rückfahrt
    if (mode !== 'laptop' && (this.st === 'in' || this.st === 'on' || this.st === 'cut')) {
      if (mode === 'play') { if (this.st === 'cut') { this._end(); return; } this._startOut(); }
      else { if (this.home && this.far) this._pose(this.home.p, this.home.q, a.settings.fov); this._end(); return; }
    }
    const S = this._screen(), T = this._target(S);
    let op = 1;
    if (this.st === 'cut') {          // abblenden, dann Anflug vom Stuhl aus
      this.k += dt / CUT; this.fadeEl.style.opacity = clamp(this.k, 0, 1).toFixed(3); op = 0;
      if (this.k >= 1) { this.from = this._approach(); this._pose(this.from.p, this.from.q, this.from.fov); this.st = 'in'; this.k = 0; }
      else { this._place(); return; }
    }
    if (this.st === 'in') {
      this.k = Math.min(1, this.k + dt / FLY_IN); const e = ease(this.k);
      this._lerp(this.from, T, e, this.far ? 0 : .06); op = clamp((e - .2) / .55, 0, 1); this.docked = e;
      if (this.far) this.fadeEl.style.opacity = (1 - clamp(this.k / .45, 0, 1)).toFixed(3);
      if (this.k >= 1) { this.st = 'on'; this.fadeEl.style.opacity = '0'; }
    } else if (this.st === 'on') {
      this._pose(T.p, T.q, T.fov); this.docked = 1;
    } else if (this.st === 'out') {
      this.k = Math.min(1, this.k + dt / FLY_OUT); const e = ease(this.k);
      const to = this.far ? this._approach() : { p: a.camera.position.clone(), q: a.camera.quaternion.clone(), fov: a.settings.fov };   // Spieler-Pose dieses Bildes
      this._lerp(this.from, to, e, this.far ? 0 : .05); op = 1 - clamp((e - .05) / .5, 0, 1); this.docked = 1 - e;
      if (this.far) this.fadeEl.style.opacity = clamp((this.k - .55) / .45, 0, 1).toFixed(3);
      if (this.k >= 1) { if (this.far) { this.st = 'cutOut'; this.k = 0; } else { this._end(); return; } }
    } else if (this.st === 'cutOut') {   // schwarz → zurück zum Spieler, aufblenden
      this.k += dt / CUT; op = 0; this.fadeEl.style.opacity = (1 - clamp(this.k, 0, 1)).toFixed(3);
      if (this.k >= 1) { this._end(); return; }
    }
    const ov = op.toFixed(3); if (this.wrap.style.opacity !== ov) this.wrap.style.opacity = ov;
    this.glow.intensity = .85 * this.docked; this.glow.visible = this.glow.intensity > .01;
    this._place();
  }
  // Oberfläche (W × H px) auf die projizierten Bildschirmecken legen (Homographie → CSS matrix3d, transform-origin 0 0)
  _place() {
    const cam = this.app.camera, S = this._screen(), r = _v2.crossVectors(S.u, S.n).normalize(), hw = S.w * .496, hh = S.h * .496;
    cam.updateMatrixWorld(); const P = [];
    for (const [sx, sy] of [[-1, 1], [1, 1], [1, -1], [-1, -1]]) {   // oben links, oben rechts, unten rechts, unten links
      _v.copy(S.c).addScaledVector(S.n, .0025).addScaledVector(r, sx * hw).addScaledVector(S.u, sy * hh);
      const d = _v.clone().applyMatrix4(cam.matrixWorldInverse); if (d.z > -.02) { this.wrap.style.visibility = 'hidden'; return; }   // Ecke hinter der Kamera (Anflug)
      _v.project(cam); P.push([(_v.x + 1) / 2 * innerWidth, (1 - _v.y) / 2 * innerHeight]);
    }
    const m = homography(this.W || 1, this.H || 1, P); if (!m) { this.wrap.style.visibility = 'hidden'; return; }
    this.wrap.style.visibility = ''; if (this.wrap.style.transform !== m) this.wrap.style.transform = m;
  }
}

// Rechteck (0,0)–(w,h) → Viereck P (4 Punkte, im Uhrzeigersinn ab oben links) als CSS matrix3d; null bei entarteten Punkten
function homography(w, h, P) {
  const src = [[0, 0], [w, 0], [w, h], [0, h]], A = [], b = [];
  for (let i = 0; i < 4; i++) { const [x, y] = src[i], [u, v] = P[i]; A.push([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.push(u); A.push([0, 0, 0, x, y, 1, -v * x, -v * y]); b.push(v); }
  for (let c = 0; c < 8; c++) {   // Gauß mit Pivotsuche
    let p = c; for (let r = c + 1; r < 8; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
    if (Math.abs(A[p][c]) < 1e-12) return null;
    [A[c], A[p]] = [A[p], A[c]]; [b[c], b[p]] = [b[p], b[c]];
    for (let r = 0; r < 8; r++) if (r !== c) { const f = A[r][c] / A[c][c]; for (let k = c; k < 8; k++) A[r][k] -= f * A[c][k]; b[r] -= f * b[c]; }
  }
  const H = b.map((v, i) => v / A[i][i]), f = n => +n.toFixed(9);
  return `matrix3d(${f(H[0])},${f(H[3])},0,${f(H[6])},${f(H[1])},${f(H[4])},0,${f(H[7])},0,0,1,0,${f(H[2])},${f(H[5])},0,1)`;
}

// =====================================================================
// Klemmbrett mit der Auftragskarte
// =====================================================================
const PW = 512, PH = 680;
export class Clipboard {
  constructor() { this.name = 'clipboard'; this.t = 0; this.sig = ''; this.paid = null; }
  init(app) {
    this.app = app; app.clipboard = this;
    const cv = this.cv = document.createElement('canvas'); cv.width = PW; cv.height = PH;
    const tex = this.tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const g = this.grp = new THREE.Group(); g.name = 'clipboard';
    const M = (c, r = .7, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
    const board = new THREE.Mesh(new THREE.BoxGeometry(.24, .335, .007), M('#7a4f2c', .78)); board.castShadow = true; board.receiveShadow = true; g.add(board);
    const edge = new THREE.Mesh(new THREE.BoxGeometry(.244, .339, .004), M('#5a381d', .85)); edge.position.z = -.0015; g.add(edge);
    const paper = new THREE.Mesh(new THREE.PlaneGeometry(.218, .29), new THREE.MeshStandardMaterial({ map: tex, roughness: .92, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: .1 }));
    paper.position.set(0, -.012, .0042); paper.receiveShadow = true; g.add(paper);
    const under = new THREE.Mesh(new THREE.PlaneGeometry(.214, .286), M('#e9e3d2', .95)); under.position.set(.003, -.016, .0038); under.rotation.z = -.02; g.add(under);   // Blatt darunter
    const steel = M('#9ea3a8', .32, .85), dark = M('#2a2c30', .5, .4);
    const clip = new THREE.Mesh(new THREE.BoxGeometry(.11, .042, .014), steel); clip.position.set(0, .142, .009); clip.castShadow = true; g.add(clip);
    const lever = new THREE.Mesh(new THREE.TorusGeometry(.03, .004, 6, 14, Math.PI), steel); lever.position.set(0, .162, .018); lever.rotation.x = -.5; g.add(lever);
    for (const x of [-.042, .042]) { const r = new THREE.Mesh(new THREE.CylinderGeometry(.0045, .0045, .006, 8), dark); r.rotation.x = Math.PI / 2; r.position.set(x, .135, .017); g.add(r); }
    const hook = new THREE.Mesh(new THREE.CylinderGeometry(.004, .004, .05, 6), dark); hook.rotation.x = Math.PI / 2; hook.position.set(0, .175, -.012); g.add(hook);
    const hole = new THREE.Mesh(new THREE.CircleGeometry(.009, 10), dark); hole.position.set(0, .158, .0036); g.add(hole);
    this.paperMat = paper.material;
    app.on((name, d) => {
      if (name === 'paid') for (const c of d.contracts || []) if (c?.lines) this.paid = { c: JSON.parse(JSON.stringify(c)), at: performance.now(), seed: Math.random() };
      if (name === 'newGame' || name === 'loaded') this.paid = null;
      this.t = 0;   // gleich neu prüfen
    });
    document.fonts?.ready?.then(() => { this.sig = ''; });
    this.draw(null);
  }
  // an die Lochwand der ersten Werkbank (Mitte zwischen den Waffenhaken), etwas schräg hängend
  refresh() {
    const b = this.app.stations?.benches?.[0]?.st; if (!b || this.grp.parent === b.obj) return;
    const hz = b.marks.m_hang_0?.p?.z ?? -.385;
    this.grp.position.set(0, 1.535, hz + .03); this.grp.rotation.set(-.045, 0, .025); this.grp.scale.setScalar(.88);   // freie Mittelspalte zwischen den Waffenhaken, über dem Notizblock der Deko
    b.obj.add(this.grp); this.sig = '';
  }
  // Daten wie die HUD-Karte (ui.focusContract / cases.status)
  view() {
    const a = this.app, ui = a.ui, eco = a.eco; if (!eco || !ui?.focusContract) return null;
    const now = performance.now(), f = ui.focusContract();
    if (this.paid && (now - this.paid.at < 25000 || !f)) return this.card(this.paid.c, true);
    return f ? this.card(f, false) : null;
  }
  card(c, paid) {
    const a = this.app, t = a.t, C = paid ? null : a.cases.ofContract(c.id), sealed = !paid && c.status !== 'open', s = C && !sealed ? a.cases.status(C) : null;
    const lines = c.lines.map(l => {
      const left = paid || sealed ? 0 : s ? (s.rem.find(r => r.key === l.key && kindId(r.key, r.mods) === kindId(l.key, l.mods))?.qty || 0) : l.qty;
      return { name: lineName(t, l), n: l.qty - left, q: l.qty };
    });
    const extra = (s?.extra || []).map(e => lineName(t, e));
    return { id: c.id, client: t('client.' + c.client), pay: c.pay, lines, extra, sealed, paid, done: !!s?.done, noCase: !paid && !sealed && !C, lang: getLang() };
  }
  frame(dt) {
    if ((this.t -= dt) > 0 || !this.grp.parent) return; this.t = .4;
    const v = this.view(), sig = JSON.stringify(v);
    if (sig !== this.sig) { this.sig = sig; this.draw(v); }
  }
  draw(v) {
    const g = this.cv.getContext('2d'), t = this.app.t, de = getLang() === 'de';
    const money = n => '$' + Math.round(n).toLocaleString(de ? 'de-DE' : 'en-US');
    // Papier: leicht gelblich, feine Linien, Lochrand oben
    g.fillStyle = '#f3efe3'; g.fillRect(0, 0, PW, PH);
    const gr = g.createLinearGradient(0, 0, PW, PH); gr.addColorStop(0, 'rgba(255,255,255,.25)'); gr.addColorStop(1, 'rgba(120,100,60,.12)'); g.fillStyle = gr; g.fillRect(0, 0, PW, PH);
    g.strokeStyle = 'rgba(70,110,170,.18)'; g.lineWidth = 2; for (let y = 202; y < PH - 30; y += 52) { g.beginPath(); g.moveTo(24, y); g.lineTo(PW - 24, y); g.stroke(); }
    g.strokeStyle = 'rgba(200,70,60,.25)'; g.beginPath(); g.moveTo(62, 100); g.lineTo(62, PH - 10); g.stroke();
    const F = (w, s) => `${w} ${s}px "Barlow Condensed", "Arial Narrow", sans-serif`;
    g.textBaseline = 'alphabetic';
    if (!v) {
      g.fillStyle = '#2a2c2e'; g.font = F(700, 40); g.textAlign = 'center'; g.fillText(t('clip.none'), PW / 2, 300);
      g.font = F(500, 28); g.fillStyle = '#5a5d60'; g.fillText(t('clip.hint'), PW / 2, 350);
      this.tex.needsUpdate = true; return;
    }
    // Kopf
    g.textAlign = 'left'; g.fillStyle = '#6b6f73'; g.font = F(600, 24); g.fillText(t('clip.order').toUpperCase(), 72, 58);
    g.fillStyle = '#1c1e20'; g.font = F(700, 58); g.fillText('#' + String(v.id).padStart(3, '0'), 72, 112);
    g.textAlign = 'right'; g.fillStyle = '#2b6a37'; g.font = F(700, 50); g.fillText(money(v.pay), PW - 28, 112);
    g.fillStyle = '#3a3d40'; g.font = F(600, 32); let cl = v.client; while (g.measureText(cl).width > PW - 200 && cl.length > 4) cl = cl.slice(0, -2); g.fillText(cl === v.client ? cl : cl + '…', PW - 28, 58);
    g.strokeStyle = '#2a2c2e'; g.lineWidth = 3; g.beginPath(); g.moveTo(24, 132); g.lineTo(PW - 24, 132); g.stroke();
    // Zeilen mit Kästchen und Haken (Kugelschreiber)
    let y = 192; const ink = '#1f4fa0';
    const all = v.lines.reduce((s, l) => s + l.q, 0), have = v.lines.reduce((s, l) => s + l.n, 0);
    for (const l of v.lines.slice(0, 8)) {
      const ok = l.n >= l.q;
      g.strokeStyle = '#3a3d40'; g.lineWidth = 3; g.strokeRect(22, y - 30, 32, 32);
      if (ok) { g.strokeStyle = ink; g.lineWidth = 6; g.lineCap = 'round'; g.beginPath(); g.moveTo(25, y - 14); g.lineTo(37, y - 1); g.lineTo(61, y - 40); g.stroke(); }
      else if (l.n) { g.fillStyle = 'rgba(31,79,160,.35)'; g.fillRect(25, y - 27, 26 * l.n / l.q, 26); }
      g.textAlign = 'left'; g.fillStyle = ok ? '#55595d' : '#1c1e20'; g.font = F(600, 36);
      let name = l.name; while (g.measureText(name).width > PW - 72 - 110 && name.length > 4) name = name.slice(0, -2);
      if (name !== l.name) name += '…';
      g.fillText(name, 72, y);
      if (ok) { g.strokeStyle = 'rgba(40,40,40,.55)'; g.lineWidth = 2; g.beginPath(); g.moveTo(72, y - 10); g.lineTo(72 + g.measureText(name).width, y - 10); g.stroke(); }
      g.textAlign = 'right'; g.fillStyle = ok ? ink : '#1c1e20'; g.font = F(700, 36); g.fillText(`${l.n}/${l.q}`, PW - 28, y);
      y += 52;
    }
    for (const e of v.extra.slice(0, 3)) { g.textAlign = 'left'; g.fillStyle = '#b3261e'; g.font = F(700, 34); g.fillText('✕ ' + e, 72, y); y += 48; }
    // Fortschritt + Fuß
    const fy = PH - 70;
    g.fillStyle = 'rgba(0,0,0,.1)'; g.fillRect(24, fy - 22, PW - 48, 12); g.fillStyle = v.done || v.sealed || v.paid ? '#3f8f45' : ink; g.fillRect(24, fy - 22, (PW - 48) * (all ? have / all : 0), 12);
    g.textAlign = 'left'; g.font = F(600, 32); g.fillStyle = '#3a3d40';
    g.fillText(v.paid ? t('clip.shipped') : v.sealed ? t('oc.sealed') : v.done ? t('clip.done') : v.extra.length ? t('oc.extra') : v.noCase ? t('oc.noCase') : t('clip.left', { n: all - have }), 24, fy + 30);
    if (v.paid) this.stamp(g, t('clip.paid'), de);
    this.tex.needsUpdate = true;
  }
  // Stempel „BEZAHLT“: schräg, rot, mit Rahmen und Fehlstellen
  stamp(g, text, de) {
    g.save(); g.translate(PW / 2 + 8, PH - 215); g.rotate(-.22); g.scale(1.3, 1.3);
    const col = 'rgba(184,32,36,.82)'; g.strokeStyle = col; g.fillStyle = col; g.lineWidth = 9;
    g.font = `700 ${de ? 92 : 104}px "Black Ops One", Impact, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
    const w = Math.min(360, g.measureText(text).width + 56);
    g.strokeRect(-w / 2, -70, w, 140); g.lineWidth = 3; g.strokeRect(-w / 2 + 10, -60, w - 20, 120);
    g.fillText(text, 0, 6);
    g.globalCompositeOperation = 'destination-out';
    let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 260; i++) { g.globalAlpha = .25 + rnd() * .6; g.beginPath(); g.arc(-w / 2 + rnd() * w, -70 + rnd() * 140, 1 + rnd() * 3.5, 0, 7); g.fill(); }
    g.restore(); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    // Papier wieder unter die Fehlstellen
    g.save(); g.globalCompositeOperation = 'destination-over'; g.fillStyle = '#f3efe3'; g.fillRect(0, 0, PW, PH); g.restore();
  }
}
