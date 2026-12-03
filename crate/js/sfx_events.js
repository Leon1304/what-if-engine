// Klänge der Hallen-Ereignisse (synthetisch, wie audio.js): ergänzt Audio.prototype um s_<name>-Funktionen.
// Gummihuhn (squeak), Klatschen (clap), Donner (thunder), Hebel/Sicherung (breaker), Stromausfall (powerdown/powerup), Hupe (honk), Anlasser (crank, start),
// Schnarchen (snore), Tropfen (plink, plinkb = in den Eimer), Katze (meow, purr, hiss_cat), Jingle (jingle), Wischen (wipe), Schaufel (shovel), Erfolg (achieve),
// Zerbrechen/Plumpsen (thud), Radio-Rauschen (static). Aufruf wie gewohnt: app.audio.play('squeak', { vol, pan })
import { Audio } from './audio.js';

const P = Audio.prototype;
P.s_squeak = function (t, o) {   // Gummihuhn: Luft durch die Pfeife – hoch, nasal, mit Kieksern; o.k = Druck 0..1
  const k = o.k ?? 1, b = this._bus(.34 * (o.vol ?? 1), .2, o.pan || 0), bp = this.ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 1500; bp.Q.value = 3; bp.connect(b);
  const f0 = 620 + Math.random() * 140, d = .28 + .35 * k;
  this._osc(bp, 'sawtooth', f0, t, d, { gain: .5, f2: f0 * (1.9 + Math.random() * .5), a: .02, curve: 'lin' });
  this._osc(bp, 'square', f0 * 1.5, t + .03, d * .8, { gain: .18, f2: f0 * 2.4, a: .02, curve: 'lin' });
  this._nz(b, t, d, { f: 3000, q: 1.2, gain: .12 });
  return d + .2;
};
P.s_clap = function (t, o) {
  const b = this._bus(.55 * (o.vol ?? 1), .45, o.pan || 0);
  for (const [d, g] of [[0, 1], [.012, .6], [.025, .4]]) this._nz(b, t + d, .09, { f: 1300 + Math.random() * 300, q: .8, gain: .8 * g, a: .001 });
  return .4;
};
P.s_thunder = function (t, o) {   // Donner: Knall (nah) + langes Grollen aus braunem Rauschen
  const n = o.near ?? .5, b = this._bus(.9 * (o.vol ?? 1), .5), lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 160 + n * 500; lp.connect(b);
  if (n > .4) this._nz(b, t, .35, { type: 'lowpass', f: 2400, gain: .9 * n, a: .002 });
  for (let i = 0; i < 6; i++) this._nz(lp, t + i * .35 + Math.random() * .3, 2.4 - i * .25, { type: 'lowpass', f: 120 + Math.random() * 90, gain: .9 - i * .1, a: .15, brown: true });
  return 4;
};
P.s_breaker = function (t) {   // schwerer Hauptschalter rastet ein
  const b = this._bus(.7, .3);
  this._metal(b, t, 310, .25, .25, [1, 2.4, 3.9]); this._nz(b, t, .06, { f: 2200, q: 1.5, gain: .6, a: .001 }); this._osc(b, 'sine', 90, t, .18, { gain: .5, f2: 50 });
  return .5;
};
P.s_powerdown = function (t) {   // Brummen fällt ab, Relais klackt
  const b = this._bus(.55, .4);
  this._osc(b, 'sawtooth', 100, t, 1.6, { gain: .22, f2: 18, a: .01, curve: 'lin' }); this._osc(b, 'sine', 50, t, 1.4, { gain: .35, f2: 12, curve: 'lin' });
  this._nz(b, t, .05, { f: 2600, q: 2, gain: .5, a: .001 }); this._metal(b, t + .02, 520, .2, .2);
  return 1.8;
};
P.s_powerup = function (t) {   // Röhren zünden nacheinander (Klicken + Brummen steigt)
  const b = this._bus(.5, .4);
  for (let i = 0; i < 6; i++) this._nz(b, t + i * .14 + Math.random() * .05, .04, { f: 3200, q: 3, gain: .35, a: .001 });
  this._osc(b, 'sawtooth', 30, t, 1.2, { gain: .15, f2: 100, a: .3, curve: 'lin' });
  return 1.4;
};
P.s_honk = function (t, o) {   // Lkw-Hupe: zwei verstimmte Töne
  const b = this._bus(.45 * (o.vol ?? 1), .35, o.pan || 0), d = o.long ? 1.1 : .45;
  for (const f of [233, 294]) { this._osc(b, 'sawtooth', f, t, d, { gain: .22, a: .02, curve: 'lin' }); this._osc(b, 'square', f * 1.005, t, d, { gain: .08, a: .02, curve: 'lin' }); }
  return d + .2;
};
P.s_crank = function (t, o) {   // Anlasser orgelt, springt nicht an
  const b = this._bus(.5 * (o.vol ?? 1), .25, o.pan || 0), n = 7;
  for (let i = 0; i < n; i++) { this._nz(b, t + i * .16, .12, { type: 'lowpass', f: 380, gain: .7, a: .01, brown: true }); this._osc(b, 'square', 48 + (i % 2) * 6, t + i * .16, .12, { gain: .12 }); }
  return n * .16 + .2;
};
P.s_start = function (t, o) {   // Motor springt an: Orgeln, dann Brummen
  const b = this._bus(.55 * (o.vol ?? 1), .25, o.pan || 0);
  for (let i = 0; i < 3; i++) this._nz(b, t + i * .15, .12, { type: 'lowpass', f: 380, gain: .7, brown: true });
  this._osc(b, 'sawtooth', 38, t + .45, 1.4, { gain: .3, f2: 55, a: .05, curve: 'lin' }); this._nz(b, t + .45, 1.3, { type: 'lowpass', f: 600, gain: .5, brown: true, a: .05 });
  return 2;
};
P.s_snore = function (t, o) {   // Einatmen (Schnarchen, rau) + Ausatmen (Pfeifen)
  const b = this._bus(.35 * (o.vol ?? 1), .3, o.pan || 0), lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 700; lp.connect(b);
  this._osc(lp, 'sawtooth', 70, t, 1.1, { gain: .35, f2: 85, a: .35, curve: 'lin' }); this._nz(lp, t, 1.1, { f: 300, q: 2, gain: .35, a: .3, brown: true });
  this._osc(b, 'sine', 900, t + 1.4, .6, { gain: .05, f2: 600, a: .15, curve: 'lin' });
  return 2.1;
};
P.s_plink = function (t, o) {   // Tropfen auf Beton/Ware
  const b = this._bus(.3 * (o.vol ?? 1), .45, o.pan || 0), f = 1400 + Math.random() * 700;
  this._osc(b, 'sine', f, t, .09, { gain: .35, f2: f * 1.8, a: .001 }); this._nz(b, t, .03, { f: 4000, q: 2, gain: .1 });
  return .2;
};
P.s_plinkb = function (t, o) {   // Tropfen in den Eimer (Blech/Kunststoff, Wasser)
  const b = this._bus(.32 * (o.vol ?? 1), .4, o.pan || 0), f = 700 + Math.random() * 250;
  this._osc(b, 'sine', f, t, .18, { gain: .3, f2: f * 1.4, a: .001 }); this._metal(b, t, 1800, .12, .05, [1, 2.1, 3.3]);
  return .25;
};
P.s_meow = function (t, o) {   // Miau: Tonhöhe steigt und fällt, Formant „i-a-u“
  const b = this._bus(.3 * (o.vol ?? 1), .35, o.pan || 0), bp = this.ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.Q.value = 4; bp.connect(b);
  const f0 = 520 + Math.random() * 120, d = .55 + Math.random() * .25, c = this.ctx;
  bp.frequency.setValueAtTime(1700, t); bp.frequency.linearRampToValueAtTime(1100, t + d * .5); bp.frequency.linearRampToValueAtTime(700, t + d);
  const os = c.createOscillator(), g = c.createGain(); os.type = 'sawtooth';
  os.frequency.setValueAtTime(f0 * .8, t); os.frequency.linearRampToValueAtTime(f0 * 1.15, t + d * .35); os.frequency.linearRampToValueAtTime(f0 * .7, t + d);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.4, t + .06); g.gain.setValueAtTime(.4, t + d * .7); g.gain.linearRampToValueAtTime(0, t + d);
  os.connect(g); g.connect(bp); os.start(t); os.stop(t + d + .05);
  return d + .1;
};
P.s_purr = function (t, o) {   // Schnurren: gepulstes tiefes Rauschen (~25 Hz)
  const b = this._bus(.4 * (o.vol ?? 1), .1, o.pan || 0), d = o.dur || 2;
  for (let i = 0; i < d * 24; i++) this._nz(b, t + i / 24, .035, { type: 'lowpass', f: 170, gain: .5 * (i % 48 < 24 ? 1 : .6), a: .008, brown: true });
  return d + .1;
};
P.s_hiss_cat = function (t, o) { const b = this._bus(.3 * (o.vol ?? 1), .2, o.pan || 0); this._nz(b, t, .6, { type: 'highpass', f: 2500, gain: .5, a: .02 }); return .7; };
P.s_jingle = function (t, o) {   // Radio-Jingle: kurze Dur-Melodie (je Sender o.st anders)
  const b = this._bus(.28 * (o.vol ?? 1), .3, o.pan || 0), lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 3200; lp.connect(b);
  const st = o.st || 0, mel = [[72, 76, 79, 84], [67, 71, 74, 79, 78, 79], [60, 64, 67, 72, 67, 72]][st % 3], dt = [.13, .1, .16][st % 3];
  mel.forEach((m, i) => { const f = 440 * 2 ** ((m - 69) / 12); this._osc(lp, st === 1 ? 'square' : 'triangle', f, t + i * dt, dt * 1.6, { gain: .3 }); this._osc(lp, 'sine', f / 2, t + i * dt, dt * 1.4, { gain: .12 }); });
  return mel.length * dt + .4;
};
P.s_static = function (t, o) { const b = this._bus(.18 * (o.vol ?? 1), .1, o.pan || 0); this._nz(b, t, .35, { type: 'bandpass', f: 2600, q: .6, gain: .5, a: .01 }); return .4; };
P.s_wipe = function (t, o) { const b = this._bus(.4 * (o.vol ?? 1), .15, o.pan || 0); for (let i = 0; i < 3; i++) this._nz(b, t + i * .12, .1, { f: 2600 + i * 400, q: 1.1, gain: .4, a: .02 }); return .45; };
P.s_shovel = function (t, o) { const b = this._bus(.5 * (o.vol ?? 1), .2, o.pan || 0); this._nz(b, t, .28, { type: 'lowpass', f: 1100, gain: .7, a: .03 }); this._metal(b, t + .02, 900, .15, .08); return .35; };
P.s_achieve = function (t) {   // Erfolg: Fanfare + Glöckchen
  const b = this._bus(.4, .45);
  [[0, 72], [.1, 76], [.2, 79], [.34, 84]].forEach(([d, m]) => { const f = 440 * 2 ** ((m - 69) / 12); this._osc(b, 'triangle', f, t + d, .5, { gain: .28 }); this._osc(b, 'sine', f * 2, t + d, .3, { gain: .06 }); });
  this._metal(b, t + .34, 2093, 1, .1, [1, 2.0, 2.76]);
  return 1.3;
};
P.s_zap = function (t, o) { const b = this._bus(.4 * (o.vol ?? 1), .3, o.pan || 0); this._nz(b, t, .25, { f: 5200, f2: 900, q: 3, gain: .5, a: .002 }); this._osc(b, 'square', 120, t, .2, { gain: .12, f2: 60 }); return .3; };
P.s_cheer = function (t) {   // Personal jubelt (Geburtstag): Klatschen + „Hurra“-Vokale
  const b = this._bus(.35, .45);
  for (let i = 0; i < 14; i++) this._nz(b, t + i * .07 + Math.random() * .05, .06, { f: 1200 + Math.random() * 500, q: .8, gain: .5, a: .001 });
  for (const f of [220, 277, 330]) this._osc(b, 'sawtooth', f, t + .1, .6, { gain: .05, f2: f * 1.1, a: .08, curve: 'lin' });
  return 1.2;
};
P.s_bday = function (t, o) {   // „Happy Birthday“ auf der Blockflöte (Kuchen im Pausenraum)
  const b = this._bus(.3 * (o.vol ?? 1), .35, o.pan || 0), N = [[67, .75], [67, .25], [69, 1], [67, 1], [72, 1], [71, 2], [67, .75], [67, .25], [69, 1], [67, 1], [74, 1], [72, 2]];
  let d = 0; for (const [m, l] of N) { const f = 440 * 2 ** ((m - 69) / 12), len = l * .3; this._osc(b, 'triangle', f, t + d, len * .95, { gain: .26, a: .02 }); this._osc(b, 'sine', f * 2, t + d, len * .6, { gain: .05, a: .02 }); d += len; }
  return d + .3;
};
// Radio: ein Takt Musik je Aufruf (radio.js reiht Takte aneinander). o.st = Sender (0 Pop, 1 Country, 2 Talk), o.bar = Taktnummer, o.vol
const CH = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]];   // C, Am, F, G
P.s_radiobar = function (t, o) {
  const st = o.st || 0, bar = o.bar || 0, b = this._bus(.22 * (o.vol ?? 1), .12, o.pan || 0), lp = this.ctx.createBiquadFilter(), hp = this.ctx.createBiquadFilter();
  lp.type = 'lowpass'; lp.frequency.value = 3400; hp.type = 'highpass'; hp.frequency.value = 260; lp.connect(hp); hp.connect(b);   // kleiner Radiolautsprecher
  const hz = m => 440 * 2 ** ((m - 69) / 12);
  if (st === 2) {   // Talk: Sprechsilben (Formant-Rauschen) + leiser Teppich
    for (let i = 0; i < 7; i++) { const d = i * .26 + Math.random() * .08; this._nz(lp, t + d, .16 + Math.random() * .1, { f: 500 + Math.random() * 900, q: 4, gain: .5, a: .02 }); this._osc(lp, 'sawtooth', 110 + Math.random() * 30, t + d, .14, { gain: .05 }); }
    return 2.0;
  }
  const L = st === 1 ? 2.0 : 1.8, ch = CH[(bar + (st === 1 ? 2 : 0)) % 4];
  if (st === 0) {   // Pop: Viertel-Akkorde, Bass auf 1 und 3, Hi-Hat, kleine Melodie
    for (let k = 0; k < 4; k++) { for (const m of ch) this._osc(lp, 'square', hz(m), t + k * L / 4, L / 4 * .7, { gain: .05 }); this._nz(lp, t + k * L / 4 + L / 8, .04, { type: 'highpass', f: 6000, gain: .12 }); }
    for (const k of [0, 2]) this._osc(lp, 'triangle', hz(ch[0] - 24), t + k * L / 4, L / 4, { gain: .35 });
    const mel = [ch[2] + 12, ch[1] + 12, ch[2] + 12, ch[0] + 12 + (bar % 2 ? 2 : 0)]; mel.forEach((m, i) => this._osc(lp, 'triangle', hz(m), t + i * L / 4, L / 4 * .8, { gain: .16, a: .01 }));
  } else {   // Country: Banjo-Picking (Achtel, gezupft), Wechselbass
    for (let k = 0; k < 8; k++) { const m = ch[[0, 1, 2, 1, 0, 2, 1, 2][k]] + 12; this._osc(lp, 'sawtooth', hz(m), t + k * L / 8, .22, { gain: .1, a: .002 }); }
    for (let k = 0; k < 4; k++) this._osc(lp, 'triangle', hz((k % 2 ? ch[2] : ch[0]) - 24), t + k * L / 4, L / 4 * .9, { gain: .3 });
  }
  return L + .1;
};
// Grenzen (gleichzeitig) für die neuen Klänge: audio.js liest LIMIT nur für bekannte Namen; Standard 4 reicht, Donner/Schnurren einzeln
P._evLimit = { thunder: 2, purr: 1, snore: 2, crank: 1, start: 1, jingle: 1, bday: 1, radiobar: 3 };
const play0 = P.play;
P.play = function (name, opt = {}) {
  const lim = this._evLimit[name]; if (lim && (this.active[name] || 0) >= lim) return;
  return play0.call(this, name, opt);
};
export const EV_SOUNDS = ['squeak', 'clap', 'thunder', 'breaker', 'powerdown', 'powerup', 'honk', 'crank', 'start', 'snore', 'plink', 'plinkb', 'meow', 'purr', 'hiss_cat', 'jingle', 'static', 'wipe', 'shovel', 'achieve', 'zap', 'cheer', 'bday', 'radiobar'];   // thud: vorhandener Klang aus audio.js
