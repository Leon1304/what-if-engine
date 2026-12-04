// Kamera-Regie: Intro-Fahrt beim neuen Spiel (Tore → Werkbank → Regale → Schacht → weich in die Ich-Sicht, Titel, Kinobalken, überspringbar),
// Titelmenü mit mehreren Kamerafahrten und weichen Abblenden statt Kreisen, dezentes Nachschwingen beim Laufen/Landen.
// Modul (app.use): init · update(dt) (nach player.update) · frame(dt) · applySettings() · menuCam(dt) → true (ui.js ruft das im Menü auf)
// Test: cine.intro() startet die Fahrt, cine.introAt(t) setzt sie auf Zeitpunkt t (s).
import * as THREE from 'three';

const ease = t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2;
const smooth = t => t * t * (3 - 2 * t);
const V = (x, y, z) => new THREE.Vector3(x, y, z);
// Menü-Einstellungen: [Augen-Pfad, Blick-Pfad, Dauer] (Motiv eher rechts, links liegt das Menü)
const SHOTS = [
  [[V(-9.5, 1.25, -3.2), V(-4, 1.45, -3.6), V(1.5, 1.7, -3.9)], [V(-6, 1.2, -9), V(-1, 1.1, -9), V(4.5, 1.2, -8.5)], 14],
  [[V(-6.8, 1.1, 1.8), V(-7.6, 2.2, 1.6), V(-8.4, 3.4, 1.9)], [V(-12.3, 1, -2.6), V(-12.3, 1.8, -2.6), V(-12.3, 2.7, -2.6)], 12],
  [[V(14, 4.9, 9.6), V(12.5, 4.5, 8.2), V(10.8, 4.1, 6.9)], [V(-3, 1, -4), V(-5, 1.2, -3.6), V(-7, 1.4, -3.2)], 14],
  [[V(6.2, 1.9, 5.2), V(5.4, 1.65, 6.6), V(4.6, 1.45, 7.7)], [V(4, 1.1, 10.6), V(3.4, 1.05, 10.6), V(2.8, 1, 10.6)], 12],
  [[V(5, 1.5, -2), V(7.5, 1.7, -.2), V(9.6, 1.9, 1.8)], [V(16, 1.8, -3), V(16, 1.9, 0), V(16.5, 2, 3)], 13],
];
// Intro: Zeit, Auge, Blick (letzter Punkt = Ich-Sicht, wird beim Start eingesetzt). Reihenfolge Tore → Werkbank → Regale → Schacht,
// damit die Fahrt ohne Schnitt am Startplatz (neben dem Schacht) in der Ich-Sicht endet.
const INTRO = [
  [0, V(12.6, 5.4, -8.6), V(-2, 1.4, 3)],
  [1.7, V(8.8, 2.9, 5.4), V(4, 1.1, 10.4)],
  [3.1, V(2.4, 2.4, .6), V(-3, 1.3, -8.4)],
  [4.5, V(-5.9, 3.1, -3.4), V(-12.3, 2.2, -2.6)],
  [5.8, V(-10.7, 2.35, -6.5), V(-9, 1.7, -4.2)],
  [6.9, null, null],
];

export class Cine {
  constructor() { this.name = 'cine'; this.shot = -1; this.st = 0; this.fadeT = 0; this.run = null; this.sway = { y: 0, vy: 0, roll: 0, pitch: 0, lat: 0, air: 0, wasG: true, last: new THREE.Vector3() }; }
  init(app) {
    this.app = app;
    const css = document.createElement('style'); css.textContent = `
      #cc-fade { position: fixed; inset: 0; background: #050505; opacity: 0; pointer-events: none; transition: none; }
      #cc-cine { position: fixed; inset: 0; pointer-events: none; display: none; }
      #cc-cine.on { display: block; }
      #cc-cine .bar { position: absolute; left: 0; right: 0; height: 10.5vh; background: #050505; transform: scaleY(0); transition: transform .9s cubic-bezier(.2,.7,.2,1); }
      #cc-cine .bar.t { top: 0; transform-origin: top; } #cc-cine .bar.b { bottom: 0; transform-origin: bottom; }
      #cc-cine.bars .bar { transform: scaleY(1); }
      #cc-cine .ttl { position: absolute; left: 0; right: 0; top: 50%; transform: translateY(-50%); text-align: center; opacity: 0; transition: opacity 1.1s, letter-spacing 4s ease-out; letter-spacing: .02em;
        font: clamp(44px, 8vw, 120px)/1 'Black Ops One', Impact, sans-serif; color: #ece4cf; text-shadow: 0 4px 30px rgba(0,0,0,.6), 0 2px 0 rgba(0,0,0,.4); }
      #cc-cine .ttl em { color: #e7b21e; font-style: normal; padding: 0 .12em; }
      #cc-cine .ttl small { display: block; margin-top: 18px; font: 600 clamp(13px, 1.3vw, 18px)/1 'Barlow Condensed', sans-serif; letter-spacing: .5em; color: #d8c49a; text-transform: uppercase;
        width: max-content; margin: 18px auto 0; padding: 7px 10px 7px 1.1em; background: rgba(8,8,8,.72); -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); border-radius: 3px; text-shadow: 0 1px 3px rgba(0,0,0,.8); }   /* Untertitel auf dunklem Band: lief sonst über helle Schilder der Halle */
      #cc-cine.title .ttl { opacity: 1; letter-spacing: .08em; }
      #cc-cine .skip { position: absolute; right: 28px; bottom: calc(10.5vh + 14px); font: 600 13px 'Barlow Condensed', sans-serif; letter-spacing: .12em; text-transform: uppercase; color: rgba(236,228,207,.55); opacity: 0; transition: opacity .6s; }
      #cc-cine.bars .skip { opacity: 1; }
      #ui.cc-intro #hud { opacity: 0; } #ui #hud { transition: opacity .6s; }`;
    document.head.appendChild(css);
    const ui = document.getElementById('ui');
    this.fadeEl = Object.assign(document.createElement('div'), { id: 'cc-fade' });
    this.cineEl = Object.assign(document.createElement('div'), { id: 'cc-cine' });
    this.cineEl.innerHTML = '<div class="bar t"></div><div class="bar b"></div><div class="ttl">CRATE<em>&amp;</em>CALIBER<small></small></div><div class="skip"></div>';
    document.body.insertBefore(this.fadeEl, ui); document.body.insertBefore(this.cineEl, ui);
    // automatische Tests (Playwright: navigator.webdriver) ohne Intro, außer ausdrücklich eingeschaltet (settings.intro === true)
    this.auto = !!navigator.webdriver;
    app.on(name => { if (name === 'newGame' && app.gfx('intro') && (!this.auto || app.settings.intro === true)) this.intro(); });
    const skip = e => { if (!this.run || this.run.skip) return; if (e.type === 'keydown' && ['Escape', 'Tab'].includes(e.code)) return; this.run.skip = true; this.run.t = Math.max(this.run.t, this.run.dur - .9); };
    addEventListener('keydown', skip, true); addEventListener('mousedown', skip, true);
    this.curves = SHOTS.map(([e, l, d]) => ({ e: new THREE.CatmullRomCurve3(e, false, 'centripetal'), l: new THREE.CatmullRomCurve3(l, false, 'centripetal'), d }));
  }
  applySettings() { this.app.player && (this.app.player.bobAmt = this.app.gfx('camBob') ? 1 : 0); }

  // ---------- Titelmenü: Einstellungen nacheinander, Abblende zwischen den Schnitten ----------
  menuCam(dt) {
    const c = this.app.camera;
    if (this.shot < 0) { this.shot = Math.floor(Math.random() * this.curves.length); this.st = 0; this.fadeT = 1; }
    const S = this.curves[this.shot]; this.st += dt;
    const k = Math.min(1, this.st / S.d), e = smooth(k) * .7 + k * .3;
    S.e.getPoint(e, c.position); c.lookAt(S.l.getPoint(e, this._v || (this._v = new THREE.Vector3())));
    // Abblende: am Ende raus, am Anfang rein
    const out = Math.max(0, (this.st - (S.d - .8)) / .8), inn = Math.max(0, 1 - this.st / .9);
    this._fade(this.auto ? 0 : Math.max(out, inn * this.fadeT));   // in Tests harte Schnitte (keine dunklen Bilder)
    if (this.st >= S.d) { this.shot = (this.shot + 1 + Math.floor(Math.random() * (this.curves.length - 1))) % this.curves.length; this.st = 0; this.fadeT = 1; }
    this.inMenu = true;
    return true;
  }
  _fade(v) { v = Math.min(1, Math.max(0, v)); if (this._fv !== v) { this._fv = v; this.fadeEl.style.opacity = v.toFixed(3); } }

  // ---------- Intro ----------
  intro() {
    const p = this.app.player; if (!p) return;
    // Blick zur Hallenmitte statt an die Wand
    const sp = p.pos, dx = -6 - sp.x, dz = -2 - sp.z; p.yaw = Math.atan2(-dx, -dz); p.pitch = -.05; p.sync(0);
    const eye = this.app.camera.position.clone(), look = eye.clone().add(p.forward(new THREE.Vector3()).multiplyScalar(4));
    const pts = INTRO.map(([t, e, l]) => [t, e || eye, l || look]);
    this.run = { t: 0, dur: pts[pts.length - 1][0], e: new THREE.CatmullRomCurve3(pts.map(x => x[1]), false, 'centripetal', .5), l: new THREE.CatmullRomCurve3(pts.map(x => x[2]), false, 'centripetal', .5), times: pts.map(x => x[0]), skip: false, eye, look };
    p.enabled = false;
    const t = this.app.t;
    this.cineEl.querySelector('small').textContent = t('cine.sub'); this.cineEl.querySelector('.skip').textContent = t('cine.skip');
    this.cineEl.classList.add('on'); requestAnimationFrame(() => this.cineEl.classList.add('bars'));
    document.getElementById('ui')?.classList.add('cc-intro');
    this._fade(1); this.app.audio?.play('whoosh');
  }
  introAt(t) { if (this.run) { this.run.t = t; this._intro(0); } }
  _intro(dt) {
    const R = this.run, a = this.app, ui = a.ui?.mode;
    if (ui === 'menu') return this._endIntro(true);
    if (a.player) a.player.enabled = false;   // ui.play() schaltet die Steuerung direkt nach newGame wieder an
    if (!a.paused) R.t += dt;
    const k = Math.min(1, R.t / R.dur);
    // Zeit → Kurvenparameter (stückweise linear über die Stützpunkte, gesamt weich)
    const tt = ease(k) * R.dur, ts = R.times; let i = 0; while (i < ts.length - 2 && tt > ts[i + 1]) i++;
    const u = (i + Math.min(1, (tt - ts[i]) / (ts[i + 1] - ts[i]))) / (ts.length - 1);
    const c = a.camera; R.e.getPoint(u, c.position); c.up.set(0, 1, 0); c.lookAt(R.l.getPoint(u, this._v || (this._v = new THREE.Vector3())));
    c.rotateZ(Math.sin(k * Math.PI) * .035);   // leichte Schräglage in der Kurve
    this._fade(Math.max(0, 1 - R.t / .7));
    this.cineEl.classList.toggle('title', R.t > .35 && R.t < 3.6 && !R.skip);
    if (R.t > R.dur - 1.1) this.cineEl.classList.remove('bars');
    if (k >= 1) this._endIntro();
  }
  _endIntro(abort = false) {
    const p = this.app.player; this.run = null;
    this.cineEl.classList.remove('bars', 'title'); setTimeout(() => { if (!this.run) this.cineEl.classList.remove('on'); }, 1000);
    document.getElementById('ui')?.classList.remove('cc-intro'); this._fade(0);
    if (p && !abort) { p.enabled = true; p.keys = {}; p.sync(0); }
    this.app.events?.('introDone');
  }
  get busy() { return !!this.run; }

  // ---------- Nachschwingen (nach player.update) ----------
  update(dt) {
    const p = this.app.player, c = this.app.camera, S = this.sway;
    if (this.run || !p || p.ride || !p.enabled || !this.app.gfx('camBob') || dt <= 0) { S.last.copy(p?.pos || S.last); S.y = S.vy = S.roll = S.pitch = 0; return; }
    // Landen: Federung nach unten, ausschwingen
    if (!p.grounded) S.air = Math.min(S.air, p.vy);
    if (p.grounded && !S.wasG) { S.vy -= Math.min(2.4, Math.max(0, -S.air - 2) * .32); }
    if (p.grounded) S.air = 0; S.wasG = p.grounded;
    const acc = -90 * S.y - 13 * S.vy; S.vy += acc * dt; S.y += S.vy * dt;
    // seitliche Bewegung → leichte Neigung, Beschleunigung → kleines Nicken (geglättet)
    const vx = (p.pos.x - S.last.x) / dt, vz = (p.pos.z - S.last.z) / dt; S.last.copy(p.pos);
    const sy = Math.sin(p.yaw), cy = Math.cos(p.yaw), lat = vx * cy - vz * sy, fwd = -vx * sy - vz * cy;
    const k = 1 - Math.exp(-dt * 6);
    S.roll += (-lat * .0042 - S.roll) * k;
    const df = (fwd - (S.fwd || 0)) / dt; S.fwd = fwd;
    S.pitch += (Math.max(-.012, Math.min(.012, -df * .0016)) - S.pitch) * (1 - Math.exp(-dt * 4));
    const br = Math.sin(this.app.time * 1.3) * .0015;
    c.position.y += S.y;
    c.rotation.x += S.pitch + br; c.rotation.z += S.roll;
  }
  frame(dt) {
    if (this.run) this._intro(dt);
    if (this.app.ui?.mode !== 'menu' && this.inMenu) { this.inMenu = false; this.shot = -1; if (!this.run) this._fade(0); }
  }
}
