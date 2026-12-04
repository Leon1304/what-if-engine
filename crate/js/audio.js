// Klänge rein synthetisch (WebAudio, keine Dateien): Effekte, Hallen-Ambiente + Hof-Ambiente, Musik (music.js, vier Stimmungen).
// Schnittstelle: new Audio() · play(name, opt) · setVolume(sfx, music) · mood('menu'|'play') · unlock() · setMusic(stimmung) · muffle(an) · radioNear(0..1)
//   listen(x, y, z, yaw) · setRoom(draußen, größe) · night (0..1) · carry (trägt Schweres) – gesteuert von audiodir.js
// Raumklang (Leon 04.12.2026): play(name, { pos }) → Richtung (Stereo), Lautstärke und Dumpfheit nach Entfernung (opt.range, Standard 18 m);
//   mit opt.vol bleibt die Lautstärke, nur die Richtung kommt dazu. Draußen wenig Hall, dafür Echo von den Wänden; Schritte je Untergrund;
//   pick/put klingen je Ware (opt.key: Waffe, Munition, Aufsatz, Tablett/Teile). Offline-Test: _build(ctx) auf einem OfflineAudioContext (tools/audio-test.mjs)
// AudioContext entsteht erst nach dem ersten Klick/Tastendruck (Browser-Regel). Mehrfach-Abspielen je Klang begrenzt (LIMIT).
const LIMIT = { vend: 2, lighter: 1, drink: 2, canopen: 1, eat: 2, cough: 1, dart: 4, moped: 1, spark: 2, steam: 2, buzz: 2, flap: 3, coo: 2, passby: 2, rattle: 6, step: 2, shot: 4, click: 6, clack: 4, pick: 5, put: 5, truck: 1, bell: 2, cash: 2, level: 1, upgrade: 1, beep: 1, hydraulic: 2, cart: 2, forklift_engine: 1, siren: 2, bubble: 2, hiss: 2, till: 2, shopbell: 1, water: 2, secret_door: 1 };
const mtof = m => 440 * 2 ** ((m - 69) / 12);
import { Music } from './music.js';

export class Audio {
  constructor() {
    this.ctx = null; this.vol = .8; this.music = .4; this.active = {}; this.musicOn = false; this.state = 'menu';
    this.room = 'hall'; this.night = 0; this.L = null; this._sp = null; this.carry = false; this.M = new Music(this);
    const go = () => this.unlock();
    addEventListener('pointerdown', go, true); addEventListener('keydown', go, true);
  }
  // ---------- Aufbau ----------
  unlock() {
    if (this.ctx) { if (this.ctx.state === 'suspended') this.ctx.resume(); return; }
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    this._build(new AC());
    this.timer = setInterval(() => this._schedule(), 60);
  }
  // Klangkette auf einem (auch Offline-)Kontext aufbauen
  _build(c) {
    this.ctx = c;
    this.out = c.createDynamicsCompressor(); this.out.threshold.value = -14; this.out.ratio.value = 4; this.out.connect(c.destination);
    this.sfx = c.createGain(); this.sfx.gain.value = this.vol; this.sfx.connect(this.out);
    this.mus = c.createGain(); this.mus.gain.value = this.music * .55; this.mus.connect(this.out);
    // Hall (Lagerhalle): erzeugte Impulsantwort; draußen fast trocken, dafür Echo (slap) von Hallenwand/Zaun
    this.verb = c.createConvolver(); this.verb.buffer = this._impulse(2.6, 2.4);
    this.wet = c.createGain(); this.wet.gain.value = .9; this.verb.connect(this.wet); this.wet.connect(this.sfx);
    this.slap = c.createDelay(.6); this.slap.delayTime.value = .23; const sl = c.createBiquadFilter(); sl.type = 'lowpass'; sl.frequency.value = 1700; this.slapG = c.createGain(); this.slapG.gain.value = 0;
    this.slap.connect(sl); sl.connect(this.slapG); this.slapG.connect(this.sfx);
    this.noiseBuf = this._noise(2); this.brownBuf = this._brown(4);
    this._ambience(); this._outdoor();
    this.M.build(c, this.mus);
  }
  setVolume(sfx, music) {
    this.vol = sfx ?? this.vol; this.music = music ?? this.music;
    if (!this.ctx) return; const t = this.ctx.currentTime;
    this.sfx.gain.setTargetAtTime(this.vol, t, .05); this.mus.gain.setTargetAtTime(this.music * .55, t, .1);
  }
  mood(m) { if (this.state === m) return; this.state = m; this._ambLevels(); }
  setMusic(m) { this.M.set(m); }
  muffle(on) { if (this.ctx) this.M.muffle(on); }
  radioNear(v) { if (this.ctx) this.M.near(v); }
  listen(x, y, z, yaw) { const L = this.L || (this.L = {}); L.x = x; L.y = y; L.z = z; L.yaw = yaw; }
  // Raum: draußen (Hof) oder drinnen, size = mittlere Entfernung zu den Wänden (m) → Hallanteil
  setRoom(out, size = 14, now = false) {
    const r = out ? 'out' : 'hall'; this.room = r; this.roomSize = size; if (!this.ctx) return;
    const t = this.ctx.currentTime, set = (p, v) => now ? p.setValueAtTime(v, t) : p.setTargetAtTime(v, t, .4);
    set(this.wet.gain, out ? .18 : Math.min(1, .45 + size / 25)); set(this.slapG.gain, out ? .32 : 0);
    this._ambLevels();
  }
  setNight(n) { if (Math.abs(n - this.night) < .05) return; this.night = n; this._ambLevels(); }
  _ambLevels() {
    if (!this.ctx) return; const t = this.ctx.currentTime, play = this.state === 'play', out = this.room === 'out', n = this.night;
    this.amb.gain.setTargetAtTime((play ? .65 : .45) * (out ? .25 : 1), t, .8);
    this.outG.gain.setTargetAtTime((play ? 1 : .5) * (out ? 1 : .14), t, .8);
    this.crk.gain.setTargetAtTime(n * (out ? 1 : .12), t, 1.5);
    this.city.gain.setTargetAtTime(.06 * (1 - n * .5), t, 2);
  }
  _noise(sec) { const c = this.ctx, b = c.createBuffer(1, c.sampleRate * sec, c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; return b; }
  _brown(sec) { const c = this.ctx, b = c.createBuffer(1, c.sampleRate * sec, c.sampleRate), d = b.getChannelData(0); let l = 0; for (let i = 0; i < d.length; i++) { l = (l + .02 * (Math.random() * 2 - 1)) / 1.02; d[i] = l * 3.5; } return b; }
  _impulse(sec, decay) {
    const c = this.ctx, n = c.sampleRate * sec, b = c.createBuffer(2, n, c.sampleRate);
    for (let ch = 0; ch < 2; ch++) { const d = b.getChannelData(ch); for (let i = 0; i < n; i++) { const x = i / n; d[i] = (Math.random() * 2 - 1) * (1 - x) ** decay * (i < c.sampleRate * .012 ? 0 : 1) * .5; }
      // frühe Reflexionen (Wände)
      for (const [ms, g] of [[19, .5], [31, .35], [47, .3], [66, .22]]) d[Math.floor(c.sampleRate * ms / 1000) + ch * 7] += g; }
    return b;
  }
  // ---------- Bausteine ----------
  // Ausgang mit Hallanteil
  _bus(gain = 1, wet = .25, pan = 0) {
    const c = this.ctx, g = c.createGain(), S = this._sp; g.gain.value = gain;
    let node = g;
    if (S) {   // Raumklang: Richtung, in der Ferne dumpfer und halliger
      pan = pan || S.pan; wet *= 1 + S.far * .9; g.gain.value = gain * S.k;
      if (S.far > .12) { const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 900 + 16000 * (1 - S.far) ** 2.2; node.connect(lp); node = lp; }
    }
    if (pan && c.createStereoPanner) { const p = c.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, pan)); node.connect(p); node = p; }
    node.connect(this.sfx);
    if (wet > 0) { const s = c.createGain(); s.gain.value = wet; node.connect(s); s.connect(this.verb); if (this.room === 'out') s.connect(this.slap); }
    return g;
  }
  _osc(out, type, f, t, dur, { gain = .3, f2 = null, a = .003, curve = 'exp', detune = 0 } = {}) {
    const c = this.ctx, o = c.createOscillator(), g = c.createGain();
    o.type = type; o.frequency.setValueAtTime(f, t); if (detune) o.detune.value = detune;
    if (f2) o.frequency.exponentialRampToValueAtTime(Math.max(1, f2), t + dur);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(gain, t + a);
    if (curve === 'exp') g.gain.exponentialRampToValueAtTime(.0001, t + dur); else g.gain.linearRampToValueAtTime(0, t + dur);
    o.connect(g); g.connect(out); o.start(t); o.stop(t + dur + .05); return o;
  }
  _nz(out, t, dur, { type = 'bandpass', f = 1000, f2 = null, q = 1, gain = .3, a = .002, brown = false } = {}) {
    const c = this.ctx, s = c.createBufferSource(), fl = c.createBiquadFilter(), g = c.createGain();
    s.buffer = brown ? this.brownBuf : this.noiseBuf; s.loop = true;
    fl.type = type; fl.frequency.setValueAtTime(f, t); fl.Q.value = q; if (f2) fl.frequency.exponentialRampToValueAtTime(f2, t + dur);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(gain, t + a); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
    s.connect(fl); fl.connect(g); g.connect(out); s.start(t, Math.random() * 1.5); s.stop(t + dur + .05);
  }
  // Metall: unharmonische Teiltöne
  _metal(out, t, f0, dur, gain = .2, ratios = [1, 2.76, 5.4, 8.93]) {
    ratios.forEach((r, i) => this._osc(out, 'sine', f0 * r * (1 + (Math.random() - .5) * .01), t, dur / (1 + i * .6), { gain: gain / (1 + i * .8), a: .001 }));
  }
  // ---------- Abspielen ----------
  play(name, opt = {}) {
    if (!this.ctx || this.ctx.state !== 'running' || this.vol <= 0) return;
    const lim = LIMIT[name] ?? 4; if ((this.active[name] || 0) >= lim) return;
    const f = this['s_' + name]; if (!f) return;
    const sp = this._spatial(opt); if (sp === false) return; if (sp) opt = sp.opt;
    let dur; this._sp = sp ? sp.S : null;
    try { dur = f.call(this, this.ctx.currentTime + .005, opt || {}) || .5; } finally { this._sp = null; }
    this.active[name] = (this.active[name] || 0) + 1;
    setTimeout(() => { this.active[name]--; }, dur * 1000);
    return dur;
  }
  // opt.pos (x/y/z) relativ zum Hörer: Richtung + Entfernung; false = zu weit weg
  _spatial(opt) {
    const p = opt?.pos, L = this.L; if (!p || !L) return null;
    const dx = p.x - L.x, dy = (p.y ?? L.y) - L.y, dz = p.z - L.z, d = Math.hypot(dx, dy, dz), r = opt.range || 18;
    let k = 1; if (opt.vol == null) { k = Math.max(0, 1 - d / r) ** 1.4; if (k < .015) return false; }   // ohne vol: Entfernung regelt den Pegel (in _bus, gilt für jeden Klang)
    const rx = Math.cos(L.yaw), rz = -Math.sin(L.yaw), pan = d > .3 ? (dx * rx + dz * rz) / Math.hypot(dx, dz) * .8 : 0;
    return { opt, S: { pan, far: Math.min(1, d / r), k } };
  }
  // ---------- Effekte (geben die Dauer zurück) ----------
  // Schritt: Ferse + Ballen; Hof = Asphalt mit Splitt (knirscht), Halle = Beton (leichtes Schaben); schwer beladen dumpfer, Landung mit Wumms
  s_step(t, o) {
    const v = Math.min(1.5, o.vol ?? .8), out = (o.surf || (this.room === 'out' ? 'out' : 'hall')) === 'out', heavy = this.carry && !o.pos;
    const b = this._bus(.35 * v * (heavy ? 1.15 : 1), out ? .05 : .09, (Math.random() - .5) * .08);
    this._nz(b, t, .075, { type: 'lowpass', f: (heavy ? 260 : 340) + Math.random() * 140, gain: .85 });
    this._nz(b, t + .026 + Math.random() * .012, .06, { type: 'lowpass', f: 520 + Math.random() * 180, gain: .42 });
    if (out) for (let i = 0; i < 4; i++) this._nz(b, t + .01 + Math.random() * .07, .012 + Math.random() * .015, { type: 'bandpass', f: 3800 + Math.random() * 3500, q: 1.5, gain: .14 + Math.random() * .1 });
    else this._nz(b, t + .02, .05, { type: 'bandpass', f: 2400 + Math.random() * 900, q: 1.4, gain: .1 });
    if (v > 1.3) { this._osc(b, 'sine', 85, t, .22, { gain: .5, f2: 40 }); this._nz(b, t, .12, { type: 'lowpass', f: 600, f2: 150, gain: .4 }); }
    return .15;
  }
  // Ware → Material (Klangfarbe beim Greifen/Ablegen)
  _mat(key) { const c = String(key || '')[0]; return c === 'w' ? 'gun' : c === 'a' ? 'ammo' : c === 'm' ? 'mod' : c === 'k' || c === 'p' ? 'case' : 'misc'; }
  s_pick(t, o = {}) {   // o.n: Sammeln (LMB gehalten) – jedes weitere Stück etwas heller; o.key: Ware
    const b = this._bus(.5, .12, (Math.random() - .5) * .3), up = 1 + Math.min(o.n || 0, 10) * .035, m = this._mat(o.key);
    this._nz(b, t, .04, { f: 2600 * up, q: 1.2, gain: .2 });   // Hand greift
    if (m === 'gun') { this._metal(b, t + .01, (1150 + Math.random() * 250) * up, .16, .09, [1, 2.31, 3.9, 6.2]); this._nz(b, t + .012, .03, { type: 'highpass', f: 3800, gain: .32 }); this._osc(b, 'sine', 210, t, .08, { gain: .2, f2: 150 }); }
    else if (m === 'ammo') { this._nz(b, t + .005, .07, { f: 650, q: 1.4, gain: .42 }); for (let i = 0; i < 3; i++) this._metal(b, t + .02 + i * .022 + Math.random() * .012, (3400 + Math.random() * 1500) * up, .05, .035, [1, 2.7]); }   // Pappe, Patronen klimpern
    else if (m === 'mod') { this._nz(b, t, .02, { type: 'highpass', f: 4200, gain: .38 }); this._osc(b, 'triangle', 1900 * up, t, .05, { gain: .08, f2: 2400 }); this._metal(b, t + .004, 2900 * up, .07, .03); }
    else if (m === 'case') { this._osc(b, 'sine', 240 * up, t, .09, { gain: .3, f2: 180 }); this._nz(b, t, .06, { f: 1100, q: 3, gain: .3 }); this._nz(b, t + .05, .015, { type: 'highpass', f: 3500, gain: .28 }); }   // Kunststoffkoffer, Verschluss
    else { const f = (700 + Math.random() * 300) * up; this._nz(b, t, .05, { f: 3200, q: 2, gain: .4 }); this._osc(b, 'triangle', f, t, .08, { gain: .22, f2: f * 1.5 }); }
    return .14;
  }
  s_put(t, o = {}) {
    const b = this._bus(.55, .18), m = this._mat(o.key);
    this._osc(b, 'sine', m === 'mod' ? 220 : 140, t, .12, { gain: m === 'mod' ? .25 : .5, f2: 70 });   // Aufsetzen
    if (m === 'gun') { this._metal(b, t + .005, 700 + Math.random() * 300, .2, .1, [1, 2.4, 3.7, 5.9]); this._nz(b, t, .05, { type: 'highpass', f: 3000, gain: .3 }); this._metal(b, t + .06, 1300 + Math.random() * 200, .08, .04); }   // klappert nach
    else if (m === 'ammo') { this._nz(b, t, .09, { f: 500, q: 1.2, gain: .5 }); for (let i = 0; i < 4; i++) this._metal(b, t + .015 + Math.random() * .06, 3200 + Math.random() * 1800, .05, .03, [1, 2.7]); }
    else if (m === 'mod') { this._nz(b, t, .025, { type: 'highpass', f: 3600, gain: .35 }); this._metal(b, t + .003, 2400 + Math.random() * 400, .08, .04); }
    else if (m === 'case') { this._nz(b, t, .08, { f: 900, q: 2.5, gain: .4 }); this._osc(b, 'sine', 190, t, .14, { gain: .3, f2: 120 }); }
    else { this._nz(b, t, .07, { f: 1800 + Math.random() * 800, q: 1.5, gain: .35 }); this._metal(b, t + .005, 900 + Math.random() * 500, .12, .06); }
    return .22;
  }
  s_throw(t) { return this.s_whoosh(t); }
  s_whoosh(t) { const b = this._bus(.4, .1); this._nz(b, t, .28, { f: 600, f2: 2600, q: 1.8, gain: .5, a: .08 }); return .3; }
  s_clack(t) {
    const b = this._bus(.55, .2);
    for (const d of [0, .045]) { this._nz(b, t + d, .04, { type: 'highpass', f: 2500, gain: .5 }); this._metal(b, t + d, 1400 + Math.random() * 300, .08, .1); }
    this._osc(b, 'square', 180, t, .05, { gain: .05 });
    return .15;
  }
  s_click(t) { const b = this._bus(.4, .1); this._nz(b, t, .025, { type: 'highpass', f: 4000, gain: .6 }); this._osc(b, 'square', 2200, t, .02, { gain: .06 }); return .05; }
  s_done(t) { const b = this._bus(.4, .3); this._osc(b, 'triangle', 660, t, .25, { gain: .25 }); this._osc(b, 'triangle', 990, t + .09, .35, { gain: .22 }); this._metal(b, t + .09, 1980, .4, .04); return .5; }
  s_deny(t) {
    const b = this._bus(.35, .05), lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 900; lp.connect(b);
    this._osc(lp, 'square', 150, t, .1, { gain: .3, curve: 'lin' }); this._osc(lp, 'square', 120, t + .13, .14, { gain: .3, curve: 'lin' });
    return .3;
  }
  s_lever(t) {
    const b = this._bus(.6, .35);
    for (let i = 0; i < 5; i++) this._nz(b, t + i * .035, .025, { f: 3000 + i * 150, q: 3, gain: .3 });
    this._osc(b, 'sine', 110, t + .2, .25, { gain: .6, f2: 50 }); this._metal(b, t + .2, 320, .5, .12); this._nz(b, t + .22, .4, { type: 'lowpass', f: 1200, f2: 300, gain: .25 });
    return .7;
  }
  // Schaltpult-Hebel: Ratsche beim Ziehen (Sperrklinke über 8 Zähne), Einrasten unten (+ Relais), Federrückstellung oben
  s_ratchet(t) {
    const b = this._bus(.5, .22);
    for (let i = 0; i < 8; i++) {
      const d = t + i * .045 * (1 - i * .03) + Math.random() * .005;
      this._nz(b, d, .016, { type: 'highpass', f: 3600 + i * 110, gain: .32 }); this._metal(b, d, 2100 + Math.random() * 400, .05, .045, [1, 2.4, 4.6]);
    }
    this._nz(b, t, .36, { f: 700, f2: 1100, q: 2, gain: .05, a: .05 });
    return .45;
  }
  s_clunk(t) {
    const b = this._bus(.6, .3);
    this._osc(b, 'sine', 150, t, .16, { gain: .55, f2: 62 }); this._metal(b, t, 410, .28, .11); this._nz(b, t, .05, { f: 1500, q: 1.2, gain: .3 });
    this._nz(b, t + .07, .012, { type: 'highpass', f: 5000, gain: .25 }); this._osc(b, 'square', 950, t + .07, .02, { gain: .04 });
    return .4;
  }
  s_lever_up(t) {
    const b = this._bus(.5, .3);
    this._nz(b, t, .18, { f: 800, f2: 2600, q: 5, gain: .1, a: .02 });
    this._metal(b, t + .15, 540, .24, .1); this._osc(b, 'sine', 190, t + .15, .1, { gain: .35, f2: 95 }); this._nz(b, t + .15, .03, { f: 2400, q: 1.5, gain: .2 });
    return .45;
  }
  // Ware prasselt auf den Haufen: viele kleine Stöße, Metall + Kunststoff, je Aufruf anders
  s_rattle(t, o) {
    const v = o.vol ?? .6, b = this._bus(.5 * v, .4, (Math.random() - .5) * .6), n = 3 + Math.floor(Math.random() * 4);
    for (let i = 0; i < n; i++) {
      const d = t + Math.random() * .22 * (i / n + .2), metal = Math.random() < .6;
      if (metal) this._metal(b, d, 700 + Math.random() * 1900, .12 + Math.random() * .2, .08 + Math.random() * .06, [1, 2.3 + Math.random() * .6, 4.1 + Math.random(), 6.7]);
      else { this._nz(b, d, .05, { f: 900 + Math.random() * 1200, q: 2.5, gain: .35 }); this._osc(b, 'sine', 200 + Math.random() * 160, d, .06, { gain: .2, f2: 120 }); }
      this._nz(b, d, .03, { type: 'highpass', f: 3500, gain: .2 });
    }
    return .5;
  }
  // Schüsse je Klasse
  s_shot(t, o) {
    const P = {
      pistol: { body: 150, crack: 2600, len: .18, g: .8, tail: .9, low: .4 }, smg: { body: 170, crack: 3000, len: .14, g: .65, tail: .7, low: .3 },
      rifle: { body: 120, crack: 2200, len: .26, g: 1, tail: 1.1, low: .6 }, shotgun: { body: 85, crack: 1300, len: .38, g: 1.1, tail: 1.2, low: .9 },
      precision: { body: 95, crack: 2000, len: .42, g: 1.15, tail: 1.5, low: .9 }, heavy: { body: 60, crack: 900, len: .55, g: 1.2, tail: 1.6, low: 1.2 },
    }[o.cls] || { body: 130, crack: 2400, len: .22, g: .9, tail: 1, low: .5 };
    const b = this._bus(.7 * P.g * Math.min(1.3, o.vol ?? 1), .55 * P.tail);
    if ((o.vol ?? 1) * (this._sp?.k ?? 1) > .4) this.M.duck(.55 * Math.min(1, o.vol ?? 1), P.len + .25);   // Musik weicht dem Knall
    this._nz(b, t, .025, { type: 'highpass', f: 1800, gain: 1 });
    this._nz(b, t, P.len, { type: 'lowpass', f: P.crack * 2, f2: 300, gain: .9 });
    this._nz(b, t, P.len * .6, { f: P.crack, q: .8, gain: .5 });
    this._osc(b, 'sine', P.body * 2.2, t, P.len * 1.2, { gain: P.low, f2: P.body * .5 });
    if (o.cls === 'heavy' || o.cls === 'shotgun') this._nz(b, t + .01, .7, { type: 'lowpass', f: 400, f2: 80, gain: .5, brown: true });
    this._metal(b, t + .06, 3800, .1, .03);   // Mechanik
    return P.len + .8;
  }
  s_truck(t) {
    const c = this.ctx, b = this._bus(.55, .3, .4), lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 600; lp.connect(b);
    // Luftdruckbremse lösen
    this._nz(b, t, .5, { type: 'highpass', f: 3000, gain: .25, a: .02 });
    // Motor: Sägezahn + Unterton, dreht hoch und entfernt sich
    for (const [ty, m, g] of [['sawtooth', 1, .22], ['square', .5, .12]]) {
      const o = c.createOscillator(), gg = c.createGain(); o.type = ty;
      o.frequency.setValueAtTime(38 * m, t + .3); o.frequency.linearRampToValueAtTime(62 * m, t + 1.6); o.frequency.linearRampToValueAtTime(48 * m, t + 2.2); o.frequency.linearRampToValueAtTime(70 * m, t + 4.5);
      gg.gain.setValueAtTime(0, t + .3); gg.gain.linearRampToValueAtTime(g, t + .6); gg.gain.setValueAtTime(g, t + 2.6); gg.gain.exponentialRampToValueAtTime(.0005, t + 6.5);
      o.connect(gg); gg.connect(lp); o.start(t + .3); o.stop(t + 6.6);
    }
    lp.frequency.setValueAtTime(700, t + 2.5); lp.frequency.exponentialRampToValueAtTime(220, t + 6.5);
    this._nz(b, t + .3, 6, { type: 'lowpass', f: 300, f2: 120, gain: .3, a: .4, brown: true });
    return 6.6;
  }
  s_lid(t) {
    const b = this._bus(.6, .25);
    this._osc(b, 'sine', 120, t, .16, { gain: .6, f2: 60 }); this._nz(b, t, .1, { type: 'lowpass', f: 900, gain: .5 });
    this._nz(b, t + .12, .03, { type: 'highpass', f: 3000, gain: .5 }); this._metal(b, t + .12, 2100, .1, .07);
    this._nz(b, t + .2, .03, { type: 'highpass', f: 3200, gain: .45 }); this._metal(b, t + .2, 2300, .1, .07);
    return .4;
  }
  s_tidy(t) { const b = this._bus(.45, .15); for (let i = 0; i < 6; i++) { const d = t + i * .06 + Math.random() * .03; this._nz(b, d, .06, { f: 900 + Math.random() * 900, q: 1.2, gain: .3 }); if (i % 2) this._metal(b, d, 1200 + Math.random() * 600, .08, .04); } return .5; }
  s_lift(t) { const b = this._bus(.45, .15); this._nz(b, t, .3, { f: 300, f2: 700, q: 1, gain: .4, a: .05 }); this._osc(b, 'sine', 90, t, .2, { gain: .3, f2: 140 }); this._metal(b, t + .08, 600, .2, .05); return .35; }
  s_thud(t) { const b = this._bus(.7, .3); this._osc(b, 'sine', 95, t, .3, { gain: .9, f2: 42 }); this._nz(b, t, .18, { type: 'lowpass', f: 700, f2: 150, gain: .6 }); this._nz(b, t, .04, { f: 1800, gain: .2 }); return .4; }
  s_bell(t) {
    const b = this._bus(.45, .5);
    for (const [d, f] of [[0, 988], [.28, 784]]) { this._metal(b, t + d, f, 1.3, .3, [1, 2.0, 2.76, 4.07, 5.4]); this._osc(b, 'sine', f / 2, t + d, 1, { gain: .08 }); }
    return 1.8;
  }
  s_cash(t) {
    const b = this._bus(.5, .3);
    this._metal(b, t, 1568, .7, .25, [1, 2, 3.01, 4.2]); this._metal(b, t + .1, 2093, .8, .2, [1, 2, 3.01, 4.2]);
    for (let i = 0; i < 7; i++) { const d = t + .18 + i * .05 + Math.random() * .03; this._metal(b, d, 3200 + Math.random() * 2000, .15, .05); }
    this._nz(b, t + .02, .08, { f: 1500, q: 1, gain: .2 });
    return 1.1;
  }
  s_cash_out(t) {
    const b = this._bus(.4, .2);
    for (let i = 0; i < 6; i++) this._nz(b, t + i * .045, .035, { f: 2600 - i * 120, q: 4, gain: .25 });   // Belegdrucker
    this._metal(b, t + .3, 1318, .35, .14, [1, 2, 3.01]);
    return .7;
  }
  s_mark(t) { const b = this._bus(.32, .2); this._osc(b, 'sine', 1046, t, .12, { gain: .3 }); this._osc(b, 'sine', 1568, t + .09, .24, { gain: .26 }); return .4; }   // Koop-Markierung (coopmark.js)
  s_ui_ok(t) { const b = this._bus(.3, .1); this._osc(b, 'triangle', 880, t, .09, { gain: .25 }); this._osc(b, 'triangle', 1320, t + .06, .14, { gain: .2 }); return .2; }
  s_ui_click(t) { const b = this._bus(.25, 0); this._nz(b, t, .02, { f: 3500, q: 2, gain: .5 }); this._osc(b, 'sine', 1200, t, .03, { gain: .1 }); return .05; }
  s_upgrade(t) {
    const b = this._bus(.4, .35);
    [0, 4, 7, 12].forEach((s, i) => this._osc(b, 'triangle', mtof(64 + s), t + i * .07, .5, { gain: .2 }));
    for (let i = 0; i < 4; i++) this._nz(b, t + .35 + i * .05, .03, { f: 2800, q: 3, gain: .25 });
    this._metal(b, t + .55, 520, .5, .12);
    return 1;
  }
  s_level(t) {
    const b = this._bus(.45, .45);
    [[0, [60, 64, 67]], [.18, [62, 65, 69]], [.36, [64, 67, 72, 76]]].forEach(([d, ch]) => ch.forEach(m => { this._osc(b, 'sawtooth', mtof(m), t + d, .5 + d, { gain: .06, a: .02 }); this._osc(b, 'triangle', mtof(m), t + d, .6 + d, { gain: .1, a: .01 }); }));
    this._metal(b, t + .36, 2093, 1.2, .1);
    return 1.6;
  }
  // ---------- Fahrzeuge (vehicles.js) ----------
  s_beep(t) { const b = this._bus(.3, .2); this._osc(b, 'square', 1030, t, .22, { gain: .18, curve: 'lin', a: .005 }); return .5; }   // Rückfahrwarner
  s_hydraulic(t) {   // Ventil klackt, Pumpe zischt an
    const b = this._bus(.4, .2); this._metal(b, t, 520, .12, .08); this._nz(b, t, .35, { type: 'bandpass', f: 1400, f2: 700, q: 2, gain: .25, a: .03 });
    this._osc(b, 'sawtooth', 140, t + .02, .3, { gain: .08, f2: 190 }); return .4;
  }
  // ---------- Automaten (automation.js); o.vol = Nähe 0..1 ----------
  s_belt(t, o) {   // Bandmotor brummt, Rollen klappern leise
    const v = o.vol ?? .5, b = this._bus(.3 * v, .15), lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 420; lp.connect(b);
    this._osc(lp, 'sawtooth', 58, t, 1.3, { gain: .35, a: .15, curve: 'lin' }); this._osc(lp, 'square', 116, t, 1.3, { gain: .08, a: .15, curve: 'lin' });
    for (let i = 0; i < 5; i++) this._nz(b, t + i * .24 + Math.random() * .05, .04, { f: 1800 + Math.random() * 600, q: 3, gain: .12 });
    return 1.3;
  }
  s_scan(t, o) { const b = this._bus(.3 * (o.vol ?? .6), .1); this._osc(b, 'sine', 1760, t, .07, { gain: .3 }); this._osc(b, 'sine', 2350, t + .08, .1, { gain: .25 }); this._nz(b, t, .05, { type: 'highpass', f: 5000, gain: .1 }); return .2; }
  s_press(t, o) {   // Hydraulikpresse: Zischen, dumpfer Schlag
    const b = this._bus(.55 * (o.vol ?? .6), .3);
    this._nz(b, t, .25, { type: 'bandpass', f: 2200, f2: 900, q: 1.5, gain: .25, a: .03 });
    this._osc(b, 'sine', 80, t + .22, .3, { gain: .8, f2: 38 }); this._metal(b, t + .22, 260, .4, .15); this._nz(b, t + .22, .12, { type: 'lowpass', f: 900, gain: .4 });
    return .6;
  }
  s_servo(t, o) {   // Servomotor des Roboterarms surrt auf und ab
    const b = this._bus(.22 * (o.vol ?? .6), .1);
    this._osc(b, 'sawtooth', 300, t, .55, { gain: .12, f2: 520, a: .05 }); this._osc(b, 'sine', 900, t, .55, { gain: .06, f2: 1300, a: .05 });
    return .6;
  }
  s_drone(t, o) {   // Lagerdrohne hebt ab
    const b = this._bus(.25 * (o.vol ?? .6), .15);
    this._osc(b, 'sawtooth', 180, t, .9, { gain: .1, f2: 240, a: .12 }); this._osc(b, 'sawtooth', 183, t, .9, { gain: .08, f2: 246, a: .12 }); this._nz(b, t, .9, { f: 2600, q: .8, gain: .12, a: .15 });
    return 1;
  }
  s_alarm(t, o) { const b = this._bus(.35 * (o.vol ?? .6), .25); for (let i = 0; i < 3; i++) this._osc(b, 'square', i % 2 ? 660 : 880, t + i * .16, .13, { gain: .14, curve: 'lin' }); return .5; }
  s_cart(t) {   // Räder der Sackkarre/des Hubwagens rattern an
    const b = this._bus(.45, .15);
    for (let i = 0; i < 4; i++) { const d = t + i * .05 + Math.random() * .02; this._nz(b, d, .05, { f: 500 + Math.random() * 400, q: 1.5, gain: .3 }); this._metal(b, d, 900 + Math.random() * 300, .06, .03); }
    return .3;
  }
  s_forklift_engine(t) {   // Anlasser + Motor springt an
    const b = this._bus(.5, .2), lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 500; lp.connect(b);
    for (let i = 0; i < 4; i++) this._osc(lp, 'sawtooth', 22 + i * 2, t + i * .11, .1, { gain: .25 });
    this._osc(lp, 'sawtooth', 30, t + .45, .9, { gain: .4, f2: 46 }); this._nz(b, t + .45, .8, { type: 'lowpass', f: 300, f2: 120, gain: .4, brown: true });
    return 1.4;
  }
  // ---------- Atmosphäre (light.js/life.js/fx.js): opt.vol, opt.pan ----------
  s_shred(t, o) {   // Schredder (recycle.js): Motor läuft an, Walzen knirschen und reißen Metall, Schrott scheppert in die Gitterbox
    const b = this._bus(.6 * (o.vol ?? .8), .25);
    this._osc(b, 'sawtooth', 48, t, 1.05, { gain: .16, f2: 74, a: .08, curve: 'lin' }); this._osc(b, 'square', 96, t + .05, .95, { gain: .05, f2: 140, a: .1 });
    this._nz(b, t + .08, .9, { type: 'bandpass', f: 700, f2: 1300, q: .9, gain: .22, a: .06 });
    for (let i = 0; i < 9; i++) { const d = t + .15 + i * .085 + Math.random() * .04; this._nz(b, d, .05 + Math.random() * .05, { type: 'bandpass', f: 1800 + Math.random() * 2600, q: 2.5, gain: .3 + Math.random() * .2 }); if (i % 3 === 1) this._metal(b, d, 420 + Math.random() * 500, .18, .07); }
    for (let i = 0; i < 4; i++) this._metal(b, t + .62 + i * .07 + Math.random() * .03, 900 + Math.random() * 900, .22, .05);
    return 1.2;
  }
  s_spark(t, o) {   // Funken an der Werkbank: kurzes Knistern + heller Zischer
    const b = this._bus(.35 * (o.vol ?? 1), .2);
    for (let i = 0; i < 7; i++) this._nz(b, t + Math.random() * .22, .02 + Math.random() * .03, { type: 'highpass', f: 3500 + Math.random() * 3000, gain: .25 + Math.random() * .25 });
    this._nz(b, t, .3, { f: 5200, f2: 2400, q: 2, gain: .12, a: .01 }); return .4;
  }
  s_steam(t, o) {   // Druckluftstoß am Schacht: scharfes Zischen, das in Rauschen ausläuft
    const b = this._bus(.55 * (o.vol ?? 1), .45, o.pan || 0);
    this._nz(b, t, 1.9, { type: 'highpass', f: 3800, f2: 900, gain: .5, a: .012 });
    this._nz(b, t, 1.2, { type: 'bandpass', f: 1600, f2: 500, q: .7, gain: .35, a: .02 });
    this._nz(b, t, .35, { type: 'lowpass', f: 420, f2: 120, gain: .6, a: .005, brown: true });
    return 2;
  }
  s_buzz(t, o) {   // Leuchtstoffröhre: Klick + kurzes Brummen
    const b = this._bus(.22 * (o.vol ?? 1), .25, o.pan || 0);
    this._nz(b, t, .03, { type: 'highpass', f: 3000, gain: .5 });
    this._osc(b, 'sawtooth', 100, t, .12 + Math.random() * .15, { gain: .1, curve: 'lin', a: .004 }); this._osc(b, 'square', 200, t, .1, { gain: .03, curve: 'lin' });
    return .3;
  }
  s_flap(t, o) {   // Taube fliegt auf: schnelle Flügelschläge
    const b = this._bus(.3 * (o.vol ?? 1), .35, o.pan || 0), n = 7 + Math.floor(Math.random() * 5);
    for (let i = 0; i < n; i++) this._nz(b, t + i * .075 + Math.random() * .015, .06, { f: 900 + Math.random() * 500, q: .9, gain: .5 * (1 - i / n * .6), a: .004 });
    return .9;
  }
  s_coo(t, o) {   // Gurren: zwei, drei weiche, leicht fallende Töne
    const b = this._bus(.16 * (o.vol ?? 1), .5, o.pan || 0), lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 900; lp.connect(b);
    const f0 = 360 + Math.random() * 60;
    [[0, .32, 1], [.38, .22, .96], [.66, .5, .9]].forEach(([d, l, k]) => { this._osc(lp, 'sine', f0 * k * 1.05, t + d, l, { gain: .5, f2: f0 * k * .9, a: .05 }); this._osc(lp, 'triangle', f0 * k * 2.02, t + d, l * .8, { gain: .06, a: .05 }); });
    return 1.3;
  }
  // ---------- Labor, Laden, Polizei (lab.js, shop.js, police.js) ----------
  s_bubble(t, o) {   // Reaktor blubbert: einzelne aufsteigende Blasen
    const b = this._bus(.3 * (o.vol ?? .6), .25);
    for (let i = 0; i < 4; i++) { const d = t + i * .07 + Math.random() * .05, f = 220 + Math.random() * 260; this._osc(b, 'sine', f, d, .08, { gain: .25, f2: f * 2.2 }); }
    return .45;
  }
  s_hiss(t, o) {   // Überdruckventil zischt
    const b = this._bus(.4 * (o.vol ?? 1), .3); this._nz(b, t, 1.1, { type: 'highpass', f: 2600, f2: 5200, gain: .55, a: .03 }); this._nz(b, t, .6, { f: 900, q: .7, gain: .15 }); return 1.2;
  }
  s_valve(t, o) {   // Handrad/Ventil quietscht kurz
    const b = this._bus(.35 * (o.vol ?? .8), .15); this._metal(b, t, 520 + Math.random() * 120, .2, .1); this._nz(b, t, .16, { f: 3000, q: 3, gain: .2 }); return .25;
  }
  s_pill_press(t) {   // Pillenpresse: Hebel, harter Schlag, Ausstoß
    const b = this._bus(.55, .25);
    this._nz(b, t, .05, { f: 2500, q: 2, gain: .3 }); this._osc(b, 'sine', 160, t + .04, .16, { gain: .7, f2: 60 }); this._metal(b, t + .05, 880, .2, .12);
    this._nz(b, t + .2, .12, { type: 'highpass', f: 3000, gain: .2 }); return .4;
  }
  s_water(t) {   // Gießen: Plätschern
    const b = this._bus(.35, .2);
    for (let i = 0; i < 10; i++) { const d = t + i * .05 + Math.random() * .04; this._osc(b, 'sine', 600 + Math.random() * 900, d, .05, { gain: .12, f2: 1500 + Math.random() * 600 }); }
    this._nz(b, t, .6, { f: 1400, q: .8, gain: .12, a: .05 }); return .7;
  }
  s_till(t) {   // Ladenkasse: Tasten, Glocke, Schublade
    const b = this._bus(.5, .25);
    for (let i = 0; i < 3; i++) this._nz(b, t + i * .06, .03, { f: 3000, q: 2, gain: .3 });
    this._metal(b, t + .22, 2350, .9, .22, [1, 2.4, 3.9]); this._nz(b, t + .3, .25, { type: 'lowpass', f: 900, gain: .4, a: .02 }); this._osc(b, 'sine', 120, t + .48, .12, { gain: .4, f2: 70 });
    return 1.2;
  }
  s_shopbell(t) {   // Türklingel/Kamera-Hinweis: Ding-Dong
    const b = this._bus(.45, .4);
    for (const [d, f] of [[0, 1319], [.32, 1047]]) { this._osc(b, 'sine', f, t + d, .9, { gain: .3 }); this._osc(b, 'sine', f * 2, t + d, .4, { gain: .06 }); }
    return 1.4;
  }
  s_siren(t, o) {   // Polizeisirene (auf- und abschwellend)
    const c = this.ctx, b = this._bus(.28 * (o.vol ?? 1), .35), osc = c.createOscillator(), g = c.createGain();
    osc.type = 'sawtooth'; osc.frequency.setValueAtTime(650, t);
    for (let i = 0; i < 2; i++) { osc.frequency.linearRampToValueAtTime(1150, t + i * .9 + .45); osc.frequency.linearRampToValueAtTime(650, t + i * .9 + .9); }
    const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = o.vol != null && o.vol < .4 ? 1400 : 3000;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.18, t + .1); g.gain.setValueAtTime(.18, t + 1.7); g.gain.linearRampToValueAtTime(0, t + 1.85);
    osc.connect(lp); lp.connect(g); g.connect(b); osc.start(t); osc.stop(t + 1.9); return 1.9;
  }
  s_door(t, o) {   // Stahltür zum Hof: Panikschloss klackt, Band knarrt kurz (o.shut: Tür fällt ins Schloss)
    const b = this._bus(.4 * (o.vol ?? .8), .2);
    if (o.shut) { this._nz(b, t, .09, { type: 'lowpass', f: 420, gain: .9, brown: true }); this._metal(b, t + .01, 240, .18, .12); return .35; }
    this._nz(b, t, .04, { f: 2600, q: 2, gain: .35 }); this._metal(b, t + .03, 640 + Math.random() * 90, .12, .05);
    this._osc(b, 'sawtooth', 210, t + .08, .3, { gain: .025, f2: 260, curve: 'lin' }); return .45;
  }
  s_secret_door(t, o) {   // schwere Regal-Geheimtür: Riegel, Knarren, Rollen
    const b = this._bus(.5 * (o.vol ?? 1), .35);
    this._metal(b, t, 300, .25, .15); this._osc(b, 'sawtooth', 95, t + .08, .7, { gain: .06, f2: 70, curve: 'lin' });
    this._nz(b, t + .1, .8, { type: 'lowpass', f: 500, f2: 250, gain: .35, a: .1, brown: true }); this._nz(b, t + .15, .5, { f: 1800, q: 6, gain: .05 });
    return 1;
  }
  // ---------- Konsumgüter & Pausenecke (consume.js) ----------
  s_vend(t, o = {}) {   // Automat: Spirale dreht, Ware fällt ins Ausgabefach
    const b = this._bus(.5 * (o.vol ?? 1), .25);
    for (let i = 0; i < 6; i++) this._osc(b, 'square', 70 + i * 3, t + i * .09, .07, { gain: .05 });
    this._nz(b, t, .55, { type: 'lowpass', f: 420, gain: .14, a: .05 });
    this._osc(b, 'sine', 120, t + .62, .14, { gain: .5, f2: 55 }); this._metal(b, t + .62, 520, .22, .09); this._nz(b, t + .62, .06, { f: 1300, q: 1.2, gain: .28 });
    return .95;
  }
  s_lighter(t) {   // Reibrad, Flamme, erster Zug
    const b = this._bus(.45, .15);
    this._nz(b, t, .06, { type: 'highpass', f: 3500, gain: .35 }); this._metal(b, t + .005, 2600, .05, .05);
    this._nz(b, t + .1, .5, { f: 900, q: .6, gain: .1, a: .05 }); this._nz(b, t + .7, .9, { type: 'lowpass', f: 700, gain: .09, a: .3 });
    return 1.6;
  }
  s_drink(t) {   // Schluck aus Becher/Flasche
    const b = this._bus(.4, .1);
    for (let i = 0; i < 3; i++) { const d = t + .08 + i * .32; this._osc(b, 'sine', 210 + Math.random() * 30, d, .12, { gain: .3, f2: 120 }); this._nz(b, d, .09, { type: 'lowpass', f: 600, gain: .12 }); }
    this._osc(b, 'sine', 140, t + 1.05, .1, { gain: .12, f2: 90 });
    return 1.2;
  }
  s_canopen(t) {   // Dose: Lasche + Zischen
    const b = this._bus(.5, .12);
    this._metal(b, t, 1800, .06, .08); this._nz(b, t + .01, .03, { type: 'highpass', f: 4000, gain: .4 });
    this._nz(b, t + .03, .45, { type: 'highpass', f: 5200, f2: 2600, gain: .22, a: .01 });
    return .55;
  }
  s_eat(t) {   // Kauen/Knistern
    const b = this._bus(.4, .08);
    for (let i = 0; i < 5; i++) { const d = t + i * .19 + Math.random() * .04; this._nz(b, d, .07, { f: 1700 + Math.random() * 1500, q: 1.3, gain: .17 }); this._nz(b, d, .09, { type: 'lowpass', f: 300, gain: .12, brown: true }); }
    return 1.0;
  }
  s_cough(t) {   // Husten (Zigarette + Sprint)
    const b = this._bus(.55, .2);
    for (let i = 0; i < 3; i++) { const d = t + i * .27; this._nz(b, d, .18, { f: 520 + i * 40, q: .9, gain: .45 - i * .08, a: .008 }); this._osc(b, 'sawtooth', 150 - i * 12, d, .12, { gain: .08, f2: 95 }); }
    return .9;
  }
  s_dart(t, o = {}) {   // Pfeil schlägt in die Sisalscheibe
    const b = this._bus(.55 * (o.vol ?? 1), .2);
    this._nz(b, t, .04, { type: 'lowpass', f: 900, gain: .5, brown: true }); this._osc(b, 'sine', 230, t, .07, { gain: .3, f2: 120 }); this._nz(b, t, .02, { f: 2800, q: 2, gain: .15 });
    return .2;
  }
  s_moped(t, o = {}) {   // Roller (Lieferdienst): kurzes Motorbrummen
    const b = this._bus(.3 * (o.vol ?? 1), .15);
    const f = 62 + Math.random() * 8; this._osc(b, 'sawtooth', f, t, 1.0, { gain: .1, f2: f * 1.15, curve: 'lin', a: .08 });
    this._osc(b, 'square', f * 2, t, 1.0, { gain: .03, f2: f * 2.3, curve: 'lin', a: .08 }); this._nz(b, t, 1.0, { type: 'lowpass', f: 380, gain: .08, a: .1 });
    return 1.0;
  }
  s_passby(t, o) {   // Lkw fährt auf der Straße vorbei: Anschwellen und Abklingen
    const b = this._bus(.4 * (o.vol ?? 1), .2, o.pan || 0), c = this.ctx, g = c.createGain(); g.connect(b);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1, t + 1.6); g.gain.exponentialRampToValueAtTime(.001, t + 4.2);
    const s = c.createBufferSource(), lp = c.createBiquadFilter(); s.buffer = this.brownBuf; s.loop = true; lp.type = 'lowpass'; lp.frequency.setValueAtTime(300, t); lp.frequency.linearRampToValueAtTime(800, t + 1.6); lp.frequency.exponentialRampToValueAtTime(220, t + 4); s.connect(lp); lp.connect(g); s.start(t); s.stop(t + 4.3);
    const e = c.createOscillator(), eg = c.createGain(); e.type = 'sawtooth'; e.frequency.setValueAtTime(52, t); e.frequency.linearRampToValueAtTime(48, t + 1.6); e.frequency.linearRampToValueAtTime(40, t + 4); eg.gain.value = .07; e.connect(eg); eg.connect(lp); e.start(t); e.stop(t + 4.3);
    return 4.3;
  }
  // Dauerklang: hum(id, lautstärke 0..1, tempo) – 'forklift_engine' (Motor), 'hydraulic' (Pumpe), 'cart' (Rollen). Ohne Aufruf (> 0,2 s, z. B. Pause) blendet er aus.
  hum(id, level, rate = 1) {
    if (!this.ctx || this.ctx.state !== 'running') return;
    const c = this.ctx, t = c.currentTime, H = this.hums || (this.hums = {});
    let h = H[id];
    if (!h) {
      if (level <= .001) return;
      const g = c.createGain(); g.gain.value = 0; g.connect(this.sfx); const w = c.createGain(); w.gain.value = .12; g.connect(w); w.connect(this.verb);
      h = H[id] = { g, osc: [], f: [], lp: null, last: 0 };
      const osc = (ty, f, a, out) => { const o = c.createOscillator(), og = c.createGain(); o.type = ty; o.frequency.value = f; og.gain.value = a; o.connect(og); og.connect(out); o.start(); h.osc.push(o); h.f.push(f); };
      const noise = (type, f, a, q = 1) => { const s = c.createBufferSource(), fl = c.createBiquadFilter(), ng = c.createGain(); s.buffer = this.brownBuf; s.loop = true; fl.type = type; fl.frequency.value = f; fl.Q.value = q; ng.gain.value = a; s.connect(fl); fl.connect(ng); ng.connect(g); s.start(); };
      if (id === 'forklift_engine') { const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 420; lp.Q.value = 2; lp.connect(g); h.lp = lp; osc('sawtooth', 34, .5, lp); osc('square', 17, .3, lp); osc('triangle', 68, .22, lp); noise('lowpass', 220, .5); }
      else if (id === 'hydraulic') { const bp = c.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 800; bp.Q.value = 1.5; bp.connect(g); osc('sawtooth', 150, .35, bp); osc('sawtooth', 151.5, .25, bp); noise('highpass', 1800, .25); }
      else if (id === 'rain') {   // Regen: weißes Rauschen durch Tiefpass (rate = Helligkeit: draußen ~7, unterm Blechdach ~2), dazu dumpfes Grollen und unruhiges Prasseln
        const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 2600; lp.Q.value = .4; lp.connect(g); h.lp = lp;
        const w = c.createBufferSource(); w.buffer = this.noiseBuf; w.loop = true; const wg = c.createGain(); wg.gain.value = .5; w.connect(wg); wg.connect(lp); w.start();
        const lfo = c.createOscillator(), lg = c.createGain(); lfo.frequency.value = 7.3; lg.gain.value = .18; lfo.connect(lg); lg.connect(wg.gain); lfo.start();
        const lfo2 = c.createOscillator(), lg2 = c.createGain(); lfo2.frequency.value = .23; lg2.gain.value = .12; lfo2.connect(lg2); lg2.connect(wg.gain); lfo2.start();
        noise('lowpass', 160, .9);
      }
      else if (id === 'wind') {   // Wind/Sturm: Rauschen, Böen über langsame Schwankung von Lautstärke und Tonhöhe
        const bp = c.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 520; bp.Q.value = .7; bp.connect(g); h.lp = bp;
        const w = c.createBufferSource(); w.buffer = this.brownBuf; w.loop = true; const wg = c.createGain(); wg.gain.value = 1.1; w.connect(wg); wg.connect(bp); w.start();
        for (const [f, a] of [[.09, .5], [.23, .3]]) { const l = c.createOscillator(), lg = c.createGain(); l.frequency.value = f; lg.gain.value = a; l.connect(lg); lg.connect(wg.gain); l.start(); }
        const wh = c.createBufferSource(); wh.buffer = this.noiseBuf; wh.loop = true; const hp = c.createBiquadFilter(); hp.type = 'bandpass'; hp.frequency.value = 1900; hp.Q.value = 6; const hg = c.createGain(); hg.gain.value = .05; wh.connect(hp); hp.connect(hg); hg.connect(g); wh.start();   // Pfeifen an Kanten
      }
      else { noise('bandpass', 380, 1.2, 1.2); noise('highpass', 2200, .12); }
      setInterval(() => { if (performance.now() - h.last > 200) h.g.gain.setTargetAtTime(0, this.ctx.currentTime, .08); }, 100);
    }
    h.last = performance.now();
    h.g.gain.setTargetAtTime(Math.max(0, level) * (id === 'forklift_engine' ? .3 : id === 'hydraulic' ? .18 : id === 'rain' ? .3 : .35), t, id === 'rain' ? .6 : .08);
    h.osc.forEach((o, i) => o.frequency.setTargetAtTime(h.f[i] * rate, t, .12));
    if (h.lp) h.lp.frequency.setTargetAtTime(id === 'wind' ? 300 + 90 * rate : 380 * rate, t, id === 'rain' || id === 'wind' ? .8 : .12);
  }
  // ---------- Hallen-Ambiente ----------
  _ambience() {
    const c = this.ctx, g = this.amb = c.createGain(); g.gain.value = .45; g.connect(this.sfx);
    const hum = c.createGain(); hum.gain.value = .022; hum.connect(g);
    for (const [f, a] of [[50, 1], [100, .5], [150, .18]]) { const o = c.createOscillator(), og = c.createGain(); o.frequency.value = f; og.gain.value = a; o.connect(og); og.connect(hum); o.start(); }
    const s = c.createBufferSource(), lp = c.createBiquadFilter(), ng = c.createGain(); s.buffer = this.brownBuf; s.loop = true; lp.type = 'lowpass'; lp.frequency.value = 260; ng.gain.value = .05;
    s.connect(lp); lp.connect(ng); ng.connect(g); s.start();
    this.ambT = c.currentTime + 3;
  }
  // Hof: Wind, ferne Stadt, nachts Grillen (Pegel über _ambLevels nach Raum/Nacht)
  _outdoor() {
    const c = this.ctx, g = this.outG = c.createGain(); g.gain.value = 0; g.connect(this.sfx);
    const s = c.createBufferSource(); s.buffer = this.brownBuf; s.loop = true; const bp = c.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 420; bp.Q.value = .6;
    const wg = c.createGain(); wg.gain.value = .1; s.connect(bp); bp.connect(wg); wg.connect(g); s.start();
    const l1 = c.createOscillator(), l1g = c.createGain(); l1.frequency.value = .07; l1g.gain.value = .06; l1.connect(l1g); l1g.connect(wg.gain); l1.start();
    const l2 = c.createOscillator(), l2g = c.createGain(); l2.frequency.value = .11; l2g.gain.value = 160; l2.connect(l2g); l2g.connect(bp.frequency); l2.start();
    const cs = c.createBufferSource(); cs.buffer = this.brownBuf; cs.loop = true; const clp = c.createBiquadFilter(); clp.type = 'lowpass'; clp.frequency.value = 150;
    this.city = c.createGain(); this.city.gain.value = .06; cs.connect(clp); clp.connect(this.city); this.city.connect(g); cs.start(1.3);
    this.crk = c.createGain(); this.crk.gain.value = 0; this.crk.connect(g);
    for (const [f, am, pulse, pan] of [[4350, 31, 1.7, -.5], [4720, 27, 2.3, .55]]) {   // Grillen: Ton, schnell zerhackt, in Pulsen
      const o = c.createOscillator(); o.frequency.value = f; const a = c.createGain(); a.gain.value = 0; const p = c.createGain(); p.gain.value = 0; const v = c.createGain(); v.gain.value = .012;
      const l = c.createOscillator(); l.frequency.value = am; const lg = c.createGain(); lg.gain.value = 1; l.connect(lg); lg.connect(a.gain);
      const q = c.createOscillator(); q.type = 'square'; q.frequency.value = pulse; const qg = c.createGain(); qg.gain.value = .5; q.connect(qg); qg.connect(p.gain); const off = c.createConstantSource ? c.createConstantSource() : null; if (off) { off.offset.value = .5; off.connect(p.gain); off.start(); }
      o.connect(a); a.connect(p); p.connect(v);
      if (c.createStereoPanner) { const pn = c.createStereoPanner(); pn.pan.value = pan; v.connect(pn); pn.connect(this.crk); } else v.connect(this.crk);
      o.start(); l.start(); q.start();
    }
  }
  _ambEvent(at) {
    const c = this.ctx, t = (at ?? c.currentTime) + .05, far = c.createBiquadFilter(); far.type = 'lowpass'; far.frequency.value = 1400;
    const out = c.createGain(); out.gain.value = this.state === 'play' ? .22 : .12; far.connect(out);
    const pan = c.createStereoPanner ? c.createStereoPanner() : null; if (pan) { pan.pan.value = Math.random() * 1.6 - .8; out.connect(pan); pan.connect(this.verb); pan.connect(this.amb); } else { out.connect(this.verb); out.connect(this.amb); }
    const r = Math.random();
    if (this.room === 'out') {   // Hof: tags Vögel, nachts Hund/Auto in der Ferne
      if (this.night < .5 && r < .7) { const n = 3 + Math.floor(Math.random() * 5), f0 = 2600 + Math.random() * 1400; for (let i = 0; i < n; i++) this._osc(far, 'sine', f0 * (1 + Math.random() * .15), t + i * (.09 + Math.random() * .06), .07, { gain: .18, f2: f0 * (1.25 + Math.random() * .3), a: .01 }); far.frequency.value = 9000; return; }
      if (r < .5) { for (let i = 0; i < 2; i++) { this._osc(far, 'sawtooth', 420 - i * 30, t + i * .38, .16, { gain: .1, f2: 300, a: .01 }); this._nz(far, t + i * .38, .14, { f: 900, q: 2, gain: .2 }); } return; }   // Hund bellt
      this._nz(far, t, 2.5, { type: 'lowpass', f: 500, f2: 200, gain: .3, a: 1, brown: true }); return;   // Auto fährt vorbei
    }
    if (r < .3) this._metal(far, t, 180 + Math.random() * 200, 1.4, .5);                                  // fernes Klonk
    else if (r < .5) for (let i = 0; i < 3; i++) this._osc(far, 'square', 1030, t + i * .55, .3, { gain: .08, curve: 'lin' });   // Stapler rückwärts
    else if (r < .7) for (let i = 0; i < 3 + Math.floor(Math.random() * 3); i++) this._metal(far, t + i * .32, 700 + Math.random() * 80, .25, .25);   // Hämmern
    else if (r < .85) this._nz(far, t, 1.2, { type: 'highpass', f: 2000, gain: .2, a: .1 });              // Druckluft
    else { this._osc(far, 'sine', 70, t, .6, { gain: .4, f2: 40 }); this._nz(far, t, .5, { type: 'lowpass', f: 500, gain: .4 }); }   // Rolltor
  }
  // ---------- Musik (Lo-Fi, prozedural) ----------
  _schedule() {
    const c = this.ctx; if (!c || c.state !== 'running') return;
    if (c.currentTime > this.ambT) { this._ambEvent(); this.ambT = c.currentTime + 6 + Math.random() * 10; }
    if (this.music <= .001) { this.M.nextT = 0; return; }
    this.M.tick(c.currentTime);
  }
}
