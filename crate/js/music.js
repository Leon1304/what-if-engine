// Hintergrundmusik, rein synthetisch (WebAudio), Leon 04.12.2026 „Musik verbessern“. Vier Stimmungen, die das Spiel selbst wählt (audiodir.js):
//   menu    – ruhig, Flächen + E-Piano-Arpeggio, kaum Schlagzeug (Titel, Pause)
//   day     – Lo-Fi-Hip-Hop, Swing, FM-E-Piano, Vibraphon-Melodie, Zupf-Gegenstimme (Arbeitstag)
//   night   – langsamer Jazz: gehender Kontrabass, Besen, Ride-Becken, Vibraphon (abends/nachts)
//   tension – treibend in d-Moll: pochender Bass, Streicher, Toms, Schlag beim Einstieg (Einbruch, Razzia)
// Statt Zufallsnoten: Songform aus Abschnitten zu 8 Takten (Intro/Pause 4; intro · A · A2 · B · brk · solo …), Melodie-Motive über 2 Takte, die sich
// wiederholen und abwandeln (Saat je Abschnitt → wiederkehrende Motive), Akkordtöne auf schweren Zählzeiten, Swing + leichte Ungenauigkeit.
// Klangkette: Stimmungs-Busse → Mischung (+ eigener Hall) → Bandmaschine (Leiern) → Ton-Tiefpass je Stimmung → Ducking (Schüsse) → Radio-Absenkung
// → Pause-Dämpfung → audio.mus. Plattenknistern als Dauerschleife (je Stimmung lauter/leiser).
// Wechsel der Stimmung am nächsten Taktanfang mit Überblendung; „tension“ setzt sofort ein (mit Schlag).
// Schnittstelle (audio.js): new Music(audio) · build(ctx, out) · set(mood) · tick(now, ahead) · duck(k, sec) · near(v 0..1) · muffle(on) · mood (aktuell)
// Tests: tools/audio-test.mjs rendert jede Stimmung offline (Pegel, Übersteuerung, Lücken) und schreibt Hörproben als WAV.
const mtof = m => 440 * 2 ** ((m - 69) / 12);
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const Ch = (r, ...v) => ({ r, v });   // Akkord: r = Basston (MIDI), v = Stimmen

// Akkordfolgen je Abschnittsart (4 Akkorde, je 1 Takt; ein Abschnitt = 2 Durchläufe). gain = Pegel der Stimmung (im Test abgeglichen)
export const MOODS = {
  menu: {
    bpm: 64, swing: .5, gain: 1.6, tone: 6500, verb: .55, crackle: .45, form: ['A', 'A', 'B', 'A2'], loop: 0,
    prog: {
      A: [Ch(36, 55, 59, 62, 64), Ch(33, 55, 60, 64, 67), Ch(41, 57, 60, 64, 67), Ch(43, 55, 59, 62, 64)],   // Cmaj9 · Am9 · Fmaj9 · G6
      B: [Ch(40, 55, 59, 62, 64), Ch(41, 57, 60, 64, 65), Ch(38, 57, 60, 64, 65), Ch(43, 55, 60, 62, 65)],   // Em7 · Fmaj7 · Dm9 · G7sus
    },
    scale: [60, 62, 64, 67, 69, 72, 74, 76, 79],
  },
  day: {
    bpm: 80, swing: .6, gain: 1.9, tone: 4300, verb: .28, crackle: .75, form: ['intro', 'A', 'A2', 'B', 'A', 'brk', 'B', 'A2'], loop: 1, len: { intro: 4, brk: 4 },
    prog: {
      A: [Ch(33, 60, 64, 67, 71), Ch(41, 57, 60, 64, 67), Ch(36, 55, 59, 62, 64), Ch(40, 52, 55, 59, 62)],   // Am9 · Fmaj9 · Cmaj9 · Em7
      A2: [Ch(38, 57, 60, 64, 65), Ch(43, 53, 57, 59, 64), Ch(36, 52, 55, 59, 62), Ch(33, 55, 60, 64, 67)],  // Dm9 · G13 · Cmaj9 · Am7
      B: [Ch(38, 53, 57, 60, 64), Ch(40, 55, 59, 62, 64), Ch(41, 57, 60, 64, 65), Ch(43, 55, 60, 62, 65)],   // Dm7 · Em7 · Fmaj7 · G7sus
    },
    scale: [57, 60, 62, 64, 67, 69, 72, 74, 76],   // a-Moll-Pentatonik
  },
  night: {
    bpm: 68, swing: .66, gain: 1.75, tone: 5200, verb: .4, crackle: .55, form: ['A', 'A', 'B', 'solo', 'A2', 'B'], loop: 0,
    prog: {
      A: [Ch(38, 57, 60, 64, 65), Ch(43, 53, 57, 59, 64), Ch(36, 52, 55, 59, 62), Ch(45, 55, 58, 61, 64)],   // Dm9 · G13 · Cmaj9 · A7♭9
      B: [Ch(46, 53, 57, 58, 62), Ch(45, 55, 60, 64, 67), Ch(43, 53, 58, 62, 65), Ch(36, 52, 58, 62, 64)],   // B♭maj7 · Am7 · Gm7 · C9
    },
    scale: [62, 65, 67, 69, 72, 74, 77, 79],   // d-dorisch, pentatonisch
  },
  tension: {
    bpm: 104, swing: .5, gain: 1.25, tone: 9000, verb: .3, crackle: 0, form: ['A', 'A', 'B', 'brk', 'A', 'B'], loop: 0, len: { brk: 4 },
    prog: {
      A: [Ch(38, 50, 53, 57, 62), Ch(34, 50, 53, 58, 62), Ch(36, 52, 55, 60, 64), Ch(33, 49, 52, 57, 61)],   // Dm · B♭ · C · A
      B: [Ch(43, 50, 55, 58, 62), Ch(38, 50, 53, 57, 62), Ch(39, 51, 55, 58, 63), Ch(33, 49, 52, 57, 61)],   // Gm · Dm · E♭ · A
    },
    scale: [62, 64, 65, 69, 70, 73, 74, 77],   // d-harmonisch-Moll
  },
};

export class Music {
  constructor(au) { this.au = au; this.mood = null; this.want = 'menu'; this.nextT = 0; this.seed = (Math.random() * 1e9) | 0; this.st = null; this.played = new Set(); }
  get c() { return this.au.ctx; }
  build(c, out) {
    const g = v => { const n = c.createGain(); n.gain.value = v; return n; }, lp = f => { const n = c.createBiquadFilter(); n.type = 'lowpass'; n.frequency.value = f; n.Q.value = .5; return n; };
    this.mix = g(1); this.verbIn = g(1);
    this.verb = c.createConvolver(); this.verb.buffer = this._plate(c, 1.9); const vr = g(.8); this.verbIn.connect(this.verb); this.verb.connect(vr); vr.connect(this.mix);
    // Bandmaschine: kurze Verzögerung, deren Länge langsam (Leiern) und schnell (Flattern) schwankt
    const dl = c.createDelay(.1); dl.delayTime.value = .014;
    for (const [f, d] of [[.53, .0011], [6.7, .00004]]) { const o = c.createOscillator(), og = g(d); o.frequency.value = f; o.connect(og); og.connect(dl.delayTime); o.start(); }
    this.tone = lp(MOODS.menu.tone); this.duckG = g(1); this.radioG = g(1); this.muffleLP = lp(20000); this.muffleG = g(1);
    this.mix.connect(dl); dl.connect(this.tone); this.tone.connect(this.duckG); this.duckG.connect(this.radioG); this.radioG.connect(this.muffleLP); this.muffleLP.connect(this.muffleG); this.muffleG.connect(out);
    // Plattenknistern
    const cr = c.createBufferSource(); cr.buffer = this._crackle(c, 5); cr.loop = true; this.crackG = g(0); cr.connect(this.crackG); this.crackG.connect(this.tone); cr.start();
    // je Stimmung ein Bus (Überblendung) mit eigenem Hallanteil
    this.bus = {}; this.send = {};
    for (const [m, M] of Object.entries(MOODS)) { const b = this.bus[m] = g(0), s = this.send[m] = g(M.verb); b.connect(this.mix); b.connect(s); s.connect(this.verbIn); }
  }
  _plate(c, sec) {
    const n = Math.floor(c.sampleRate * sec), b = c.createBuffer(2, n, c.sampleRate), pre = Math.floor(c.sampleRate * .018);
    for (let ch = 0; ch < 2; ch++) { const d = b.getChannelData(ch); let l = 0; for (let i = pre; i < n; i++) { const x = (i - pre) / (n - pre); l += ((Math.random() * 2 - 1) - l) * .55; d[i] = l * (1 - x) ** 3.2 * .5; } }
    return b;
  }
  _crackle(c, sec) {
    const n = Math.floor(c.sampleRate * sec), b = c.createBuffer(2, n, c.sampleRate);
    for (let ch = 0; ch < 2; ch++) { const d = b.getChannelData(ch); let hiss = 0;
      for (let i = 0; i < n; i++) { hiss += ((Math.random() * 2 - 1) - hiss) * .3; d[i] = hiss * .006; }
      for (let k = 0; k < sec * 9; k++) { const at = Math.floor(Math.random() * (n - 200)), a = (.05 + Math.random() ** 3 * .35) * (Math.random() < .5 ? -1 : 1), len = 6 + Math.floor(Math.random() * 40); for (let j = 0; j < len; j++) d[at + j] += a * Math.exp(-j / (len * .25)) * (j % 2 ? -.6 : 1); }
    }
    return b;
  }
  // ---------- Steuerung ----------
  set(m, now = this.c?.currentTime) {
    if (!MOODS[m] || m === this.want) return; this.want = m;
    if (m === 'tension' && this.mood && this.mood !== 'tension' && now != null) { const t = now + .05; if (this.nextT > t) this.nextT = t; }   // Gefahr: sofort, nicht erst am Taktende
  }
  barLen(m = this.mood || this.want) { return 240 / MOODS[m].bpm; }
  tick(now, ahead = .4) {
    if (!this.nextT || this.nextT < now - .5) this.nextT = now + .1;   // nach Stummschalten/Hänger nicht nachholen
    while (this.nextT < now + ahead) { const t = this.nextT; this._bar(t); this.nextT = t + this.barLen(); }
  }
  duck(k = .5, sec = .25) { if (!this.duckG) return; const t = this.c.currentTime, p = this.duckG.gain; p.cancelScheduledValues(t); p.setTargetAtTime(1 - k, t, .012); p.setTargetAtTime(1, t + sec, .45); }
  near(v) { this.radioG?.gain.setTargetAtTime(1 - .85 * Math.max(0, Math.min(1, v)), this.c.currentTime, .5); }   // Radio in Hörweite → Hintergrundmusik weicht
  muffle(on) { if (!this.muffleLP || this.muffled === !!on) return; this.muffled = !!on; const t = this.c.currentTime; this.muffleLP.frequency.setTargetAtTime(on ? 700 : 20000, t, .25); this.muffleG.gain.setTargetAtTime(on ? .7 : 1, t, .25); }
  _switch(t) {
    const old = this.mood, m = this.want, M = MOODS[m];
    if (old) { const p = this.bus[old].gain; p.cancelScheduledValues(t); p.setTargetAtTime(0, t, m === 'tension' ? .25 : .9); }
    const p = this.bus[m].gain; p.cancelScheduledValues(t); p.setValueAtTime(p.value, t); p.setTargetAtTime(M.gain, t, old ? (m === 'tension' ? .05 : .6) : .02);
    this.tone.frequency.setTargetAtTime(M.tone, t, .8); this.crackG.gain.setTargetAtTime(M.crackle * .5, t, 1.2);
    this.mood = m; this.st = { sec: this.played.has(m) ? M.loop : 0, bar: 0, cycle: 0 }; this.played.add(m);
    if (m === 'tension' && old) this.boom(this.bus[m], t);
  }
  // ---------- Takt ----------
  _bar(t0) {
    if (this.want !== this.mood) this._switch(t0);
    const m = this.mood, M = MOODS[m], st = this.st, kind = M.form[st.sec % M.form.length], P = M.prog[kind] || M.prog.A;
    const beat = 60 / M.bpm, ch = P[st.bar % P.length];
    const L = M.len?.[kind] || 8, end = st.bar === L - 1, nk = end ? M.form[(st.sec + 1) % M.form.length] : kind, nx = end ? (M.prog[nk] || M.prog.A)[0] : P[(st.bar + 1) % P.length];
    const secSeed = this.seed + st.cycle * 7919 + st.sec * 104729 + m.length * 13;
    const I = { m, M, kind, bar: st.bar, ch, nx, beat, s16: beat / 4, last: end, R: rng(secSeed * 31 + st.bar), secR: rng(secSeed)(), secSeed, t0 };
    this['_' + m](this.bus[m], I);
    if (++st.bar >= L) { st.bar = 0; st.sec++; if (st.sec >= M.form.length) { st.sec = M.loop; st.cycle++; } }
  }
  // Zeit einer Sechzehntel im Takt (Swing auf den Achteln, kleine Ungenauigkeit)
  at(I, s, hum = .006) {
    const q = Math.floor(s / 4), p = s % 4, sw = I.M.swing, frac = [0, sw / 2, sw, sw + (1 - sw) / 2][p] ?? p / 4;
    return I.t0 + (q + frac) * I.beat + (hum ? (I.R() - .5) * hum : 0);
  }
  // Motiv über 2 Takte (Achtel 0..15): Tonleiterstufen, Schritte statt Sprünge, Länge bis zur nächsten Note
  motif(seed, M, dens = .38) {
    const R = rng(seed), out = []; let n = 2 + Math.floor(R() * 3);
    for (let s = 0; s < 16; s++) {
      const p = s % 4 === 0 ? dens + .25 : s % 2 ? dens * .55 : dens;
      if (s === 0 || R() < p) { n = Math.max(0, Math.min(M.scale.length - 1, n + [-2, -1, -1, 0, 1, 1, 2][Math.floor(R() * 7)])); out.push({ s, n, d: 1 }); }
    }
    out.forEach((x, i) => { x.d = Math.min(4, (out[i + 1]?.s ?? 16) - x.s); });
    return out;
  }
  // Melodie des Takts: Paare A A' B A(Schluss auf dem Grundton); schwere Zählzeit → nächster Akkordton
  melody(I, play, { dens = .38, oct = 0, from = 0 } = {}) {
    if (I.bar < from) return;
    const pair = I.bar >> 1, half = I.bar & 1, mA = this.motif(I.secSeed, I.M, dens), mB = this.motif(I.secSeed + 17, I.M, dens);
    let mot = pair === 2 ? mB : mA;
    if (pair === 3) { mot = mA.map(x => ({ ...x })); const lastN = mot.filter(x => x.s >= 8); if (lastN.length) { const L = lastN[lastN.length - 1]; L.n = 0; L.d = 16 - L.s; } }
    if (pair === 1) mot = mot.filter((x, i) => x.s < 12 || i % 2 === 0);   // Wiederholung leicht ausgedünnt
    const pcs = I.ch.v.map(v => v % 12);
    for (const x of mot) {
      if (x.s < half * 8 || x.s >= half * 8 + 8) continue;
      let midi = I.M.scale[x.n] + oct * 12;
      if (x.s % 8 === 0 || x.s % 8 === 4) { for (const d of [0, -1, 1, -2, 2]) if (pcs.includes(((midi + d) % 12 + 12) % 12)) { midi += d; break; } }
      play(this.at(I, (x.s - half * 8) * 2, .01), midi, x.d * I.beat / 2);
    }
  }
  // ---------- Stimmungen ----------
  _menu(B, I) {
    const { ch, bar, kind, beat } = I;
    this.pad(B, I.t0, ch.v, beat * 4, .8);
    this.sub(B, I.t0, ch.r, beat * 4, .7);
    if (bar % 2 === 1 || kind === 'A2') ch.v.concat(ch.v[1] + 12).forEach((n, i) => this.ep(B, this.at(I, i * 2 + 4, .012), n + 12, beat * 1.5, .32 + I.R() * .1));
    if (kind === 'B' || kind === 'A2') this.melody(I, (t, n, l) => this.bell(B, t, n + 12, l + beat, .5), { dens: .22 });
    if (kind === 'A2') for (const s of [4, 12]) this.shaker(B, this.at(I, s), .18);
  }
  _day(B, I) {
    const { ch, nx, kind, bar, beat, s16, last, R } = I, drums = kind !== 'intro' && kind !== 'brk';
    // E-Piano: Begleitrhythmus je Abschnitt (16tel-Position, Länge in 16teln, Anschlag)
    const comps = [[[0, 6, .9], [7, 6, .6]], [[0, 3, .9], [6, 2, .55], [10, 5, .7]], [[0, 10, .85], [14, 2, .5]]];
    for (const [s, l, v] of comps[Math.floor(I.secR * comps.length)]) this.chordEP(B, this.at(I, s), ch.v, l * s16, v * (kind === 'brk' ? .75 : 1));
    if (kind === 'brk') this.pad(B, I.t0, ch.v, beat * 4, .55);
    // Bass: Grundton, Quinte, Annäherung an den nächsten Akkord
    if (kind !== 'intro') {
      this.bass(B, this.at(I, 0), ch.r, 5 * s16, 1);
      if (kind !== 'brk') { this.bass(B, this.at(I, 7), ch.r + (R() < .5 ? 7 : 12), 2 * s16, .65); this.bass(B, this.at(I, 10), ch.r, 3 * s16, .8); }
      if (R() < .55) this.bass(B, this.at(I, 14), nx.r + (R() < .5 ? -1 : 2), 2 * s16, .55);
    }
    if (drums) {
      this.kick(B, this.at(I, 0, 0), 1); this.kick(B, this.at(I, 10), .8); if (R() < .35) this.kick(B, this.at(I, 7), .45);
      this.snare(B, this.at(I, 4), .9); this.snare(B, this.at(I, 12), 1);
      for (let s = 0; s < 16; s += 2) if (!(last && s === 14)) this.hat(B, this.at(I, s), (s % 4 ? .3 : .5) * (.8 + R() * .4));
      if (R() < .3) this.snare(B, this.at(I, 15), .22);
      if (last) { this.hat(B, this.at(I, 14), .45, true); for (const s of [13, 14, 15]) this.snare(B, this.at(I, s), .25 + (s - 13) * .12); }
    } else if (kind === 'intro' && bar >= 4) for (let s = 2; s < 16; s += 4) this.hat(B, this.at(I, s), .22);
    if (kind === 'A2' || kind === 'B') this.melody(I, (t, n, l) => this.bell(B, t, n + 12, l, .75), { dens: kind === 'B' ? .42 : .34 });
    if (kind === 'B') ch.v.forEach((n, i) => this.pluck(B, this.at(I, 8 + i * 2), n + 12, s16 * 1.5, .35));
  }
  _night(B, I) {
    const { ch, nx, kind, bar, beat, s16, R } = I;
    // E-Piano: lang auf der Eins, manchmal vorgezogen
    this.chordEP(B, this.at(I, 0), ch.v, beat * 3, .7);
    if (R() < .5) this.chordEP(B, this.at(I, 10), ch.v.map(n => n + (R() < .3 ? 2 : 0)), beat * 1.4, .4);
    if (kind === 'A' && bar < 4) this.pad(B, I.t0, ch.v, beat * 4, .35);
    // gehender Bass: Grundton · Akkordton · Akkordton · chromatisch zum nächsten Grundton
    const tones = [ch.r, ch.r + (R() < .5 ? 7 : 3 + (ch.v.some(v => (v - ch.r) % 12 === 4) ? 1 : 0)), ch.r + (R() < .5 ? 12 : 10), nx.r + (R() < .5 ? 1 : -1)];
    tones.forEach((n, i) => this.upright(B, this.at(I, i * 4), n, beat * .9, i === 0 ? 1 : .75));
    // Besen + Ride: ding · ding-ga · ding · ding-ga
    for (const s of [0, 4, 6, 8, 12, 14]) this.ride(B, this.at(I, s), s % 4 ? .35 : .55);
    for (const s of [4, 12]) this.brush(B, this.at(I, s), .7);
    this.kick(B, this.at(I, 0, 0), .35); if (R() < .4) this.kick(B, this.at(I, 8), .25);
    if (kind === 'B' || kind === 'solo' || kind === 'A2') this.melody(I, (t, n, l) => this.vibes(B, t, n, l + beat * .5, .8), { dens: kind === 'solo' ? .5 : .32 });
  }
  _tension(B, I) {
    const { ch, kind, bar, beat, s16, last, R } = I, brk = kind === 'brk';
    this.strings(B, I.t0, ch.v, beat * 4, brk ? 1 : .75);
    if (!brk) {
      for (let s = 0; s < 16; s += 2) this.bass(B, this.at(I, s, 0), ch.r + (s % 4 === 2 ? 12 : 0), s16 * 1.6, s % 4 ? .55 : .9, true);
      const K = kind === 'B' ? [0, 3, 6, 8, 11] : [0, 6, 8];
      for (const s of K) this.kick(B, this.at(I, s, 0), s === 0 ? 1 : .8);
      for (const s of [4, 12]) this.snare(B, this.at(I, s, 0), 1, true);
      for (let s = 0; s < 16; s++) this.hat(B, this.at(I, s, 0), s % 2 ? .14 : .26);
      const arp = [0, 2, 1, 3]; for (let s = 0; s < 16; s++) this.pluck(B, this.at(I, s, 0), ch.v[arp[s % 4] % ch.v.length] + 12, s16 * .8, s % 4 ? .32 : .48);
      if (last || bar === 3) for (const [s, n] of [[8, 50], [10, 47], [12, 45], [14, 41]]) this.tom(B, this.at(I, s, 0), n, .8);
    } else { this.tom(B, I.t0, 38, 1); if (bar % 2) this.tom(B, this.at(I, 10, 0), 41, .6); }
    if (bar === 0 && kind !== 'A') this.stab(B, I.t0, ch.v, .8);
    if (kind === 'B') this.melody(I, (t, n, l) => this.lead(B, t, n, l, .7), { dens: .28 });
  }
  // ---------- Instrumente (o = Ausgang, t = Startzeit, m = MIDI) ----------
  _g(o, t, peak, a, dec, len, rel = .08) {   // Hüllkurve: Anstieg a, abklingen (Zeitkonstante dec) bis zum Ende, dann loslassen
    const g = this.c.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(peak, t + a);
    if (dec) g.gain.setTargetAtTime(0, t + a, dec);
    g.gain.setTargetAtTime(0, t + Math.max(a, len), rel); g.connect(o); return g;
  }
  _o(type, f, t, end, out) { const o = this.c.createOscillator(); o.type = type; o.frequency.setValueAtTime(f, t); o.connect(out); o.start(t); o.stop(end); return o; }
  ep(o, t, m, len, vel = .8) {   // FM-E-Piano: Träger + Modulator 1:1 (weicher Anschlag), heller Zinken
    const c = this.c, f = mtof(m), end = t + len + .9, g = this._g(o, t, .085 * vel, .004, .9, len, .14);
    const car = this._o('sine', f, t, end, g), mod = c.createOscillator(), mg = c.createGain();
    mod.frequency.value = f; mg.gain.setValueAtTime(f * (.9 + vel * 1.3), t); mg.gain.setTargetAtTime(f * .12, t, .18); mod.connect(mg); mg.connect(car.frequency); mod.start(t); mod.stop(end);
    const tg = this._g(o, t, .018 * vel, .002, .05, .2, .05); this._o('sine', f * 4.02, t, t + .4, tg);
  }
  chordEP(o, t, v, len, vel) { v.forEach((m, i) => this.ep(o, t + i * .009, m, len, vel * (i === 0 ? .85 : 1))); }
  pad(o, t, v, len, vel = .7) {   // Fläche: verstimmte Sägezähne durch weichen Tiefpass, langsamer Anstieg
    const c = this.c, lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.setValueAtTime(500, t); lp.frequency.linearRampToValueAtTime(1100, t + len * .6); lp.Q.value = .6;
    const g = this._g(o, t, .03 * vel, Math.min(.9, len * .3), 0, len, .5); lp.connect(g);
    for (const m of v) for (const d of [-7, 7]) { const x = this._o('sawtooth', mtof(m), t, t + len + 2.5, lp); x.detune.value = d; }
  }
  strings(o, t, v, len, vel = .8) {   // Streicher (tension): heller, schneller Anstieg, leichtes Vibrato
    const c = this.c, lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 1700; lp.Q.value = .7;
    const g = this._g(o, t, .026 * vel, .18, 0, len, .3); lp.connect(g);
    const vib = c.createOscillator(), vg = c.createGain(); vib.frequency.value = 5.2; vg.gain.value = 6; vib.connect(vg); vib.start(t); vib.stop(t + len + 1.5);
    for (const m of v) for (const d of [-9, 9]) { const x = this._o('sawtooth', mtof(m), t, t + len + 1.5, lp); x.detune.value = d; vg.connect(x.detune); }
  }
  sub(o, t, m, len, vel = .8) { const g = this._g(o, t, .2 * vel, .05, 0, len, .3); this._o('sine', mtof(m), t, t + len + 1.5, g); }
  bass(o, t, m, len, vel = .8, hard = false) {   // E-Bass: Sinus + Oberton durch Tiefpass
    const c = this.c, f = mtof(m), lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.setValueAtTime(hard ? 900 : 650, t); lp.frequency.setTargetAtTime(hard ? 300 : 380, t, .12);
    const g = this._g(o, t, .2 * vel, .008, .6, len, .05); lp.connect(g);
    this._o('sine', f, t, t + len + .4, lp); const tr = c.createGain(); tr.gain.value = hard ? .5 : .25; tr.connect(lp); this._o(hard ? 'sawtooth' : 'triangle', f, t, t + len + .4, tr);
  }
  upright(o, t, m, len, vel = .8) {   // Kontrabass: gezupft, Tonhöhe fällt beim Anschlag kurz, dunkel
    const c = this.c, f = mtof(m), lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.setValueAtTime(1500, t); lp.frequency.setTargetAtTime(330, t, .06);
    const g = this._g(o, t, .26 * vel, .006, .4, len, .07); lp.connect(g);
    for (const [ty, k, a] of [['triangle', 1, 1], ['sine', 2, .25]]) { const x = c.createOscillator(), xg = c.createGain(); x.type = ty; x.frequency.setValueAtTime(f * k * 1.025, t); x.frequency.setTargetAtTime(f * k, t, .02); xg.gain.value = a; x.connect(xg); xg.connect(lp); x.start(t); x.stop(t + len + .5); }
  }
  bell(o, t, m, len, vel = .7) {   // Glocke/Celesta: FM 1:3,5, kurz und hell
    const c = this.c, f = mtof(m), end = t + len + 1.2, g = this._g(o, t, .05 * vel, .003, .45, len, .3);
    const car = this._o('sine', f, t, end, g), mod = c.createOscillator(), mg = c.createGain(); mod.frequency.value = f * 3.5; mg.gain.setValueAtTime(f * 1.2, t); mg.gain.setTargetAtTime(0, t, .25); mod.connect(mg); mg.connect(car.frequency); mod.start(t); mod.stop(end);
  }
  vibes(o, t, m, len, vel = .7) {   // Vibraphon: Grundton + 4. Teilton, Motor-Tremolo
    const c = this.c, f = mtof(m), end = t + len + 1.5, g = this._g(o, t, .06 * vel, .003, .9, len, .35), tr = c.createGain(); tr.gain.value = .8; tr.connect(g);
    const l = c.createOscillator(), lg = c.createGain(); l.frequency.value = 5.5; lg.gain.value = .2; l.connect(lg); lg.connect(tr.gain); l.start(t); l.stop(end);
    this._o('sine', f, t, end, tr); const hg = this._g(tr, t, .25, .002, .12, .3, .1); this._o('sine', f * 4, t, t + .6, hg);
  }
  pluck(o, t, m, len, vel = .5) {   // gezupft (Gitarre/Synth): Sägezahn, Filter schließt schnell
    const c = this.c, lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.setValueAtTime(3200, t); lp.frequency.setTargetAtTime(350, t, .07); lp.Q.value = 2;
    const g = this._g(o, t, .045 * vel, .002, .14, len, .05); lp.connect(g); this._o('sawtooth', mtof(m), t, t + len + .5, lp);
  }
  lead(o, t, m, len, vel = .7) {   // Melodie über Streichern (tension): Rechteck + Sägezahn, weich gefiltert
    const c = this.c, lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 2200; const g = this._g(o, t, .03 * vel, .03, 0, len * .9, .15); lp.connect(g);
    for (const [ty, d] of [['square', -5], ['sawtooth', 5]]) { const x = this._o(ty, mtof(m), t, t + len + 1, lp); x.detune.value = d; }
  }
  stab(o, t, v, vel = .8) {   // Bläser-Akzent: Akkord, Filter auf und zu
    const c = this.c, lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.setValueAtTime(400, t); lp.frequency.linearRampToValueAtTime(2600, t + .05); lp.frequency.setTargetAtTime(500, t + .06, .15);
    const g = this._g(o, t, .03 * vel, .01, .3, .5, .2); lp.connect(g); for (const m of v) this._o('sawtooth', mtof(m), t, t + 1.4, lp);
  }
  boom(o, t) {   // Einstieg in die Gefahr: tiefer Schlag + Rauschen
    const g = this._g(o, t, .55, .004, .55, 1.4, .4), x = this._o('sine', 72, t, t + 2.2, g); x.frequency.setTargetAtTime(30, t, .3);
    this.au._nz(o, t, 1.4, { type: 'lowpass', f: 500, f2: 90, gain: .35, brown: true });
  }
  kick(o, t, vel = 1) {
    const g = this._g(o, t, .55 * vel, .002, .13, .4, .05), x = this._o('sine', 150, t, t + .6, g); x.frequency.setTargetAtTime(46, t, .03);
    this.au._nz(o, t, .012, { type: 'highpass', f: 2500, gain: .08 * vel });
  }
  snare(o, t, vel = 1, big = false) {
    this.au._nz(o, t, big ? .26 : .17, { f: 1900, q: .7, gain: .22 * vel }); this.au._nz(o, t, .06, { type: 'highpass', f: 5000, gain: .07 * vel });
    const g = this._g(o, t, .11 * vel, .002, .05, .12, .03), x = this._o('triangle', 195, t, t + .3, g); x.frequency.setTargetAtTime(165, t, .03);
  }
  hat(o, t, vel = .4, open = false) { this.au._nz(o, t, open ? .3 : .035, { type: 'highpass', f: 7600, gain: .12 * vel }); }
  shaker(o, t, vel = .3) { this.au._nz(o, t, .08, { f: 6200, q: 1.2, gain: .2 * vel, a: .025 }); }
  brush(o, t, vel = .6) { this.au._nz(o, t, .32, { f: 2900, q: .5, gain: .12 * vel, a: .05 }); this.au._nz(o, t, .03, { f: 4200, q: 1, gain: .07 * vel }); }
  ride(o, t, vel = .5) { this.au._metal(o, t, 3100 + Math.random() * 60, .7, .022 * vel, [1, 1.47, 2.09, 2.56]); this.au._nz(o, t, .25, { type: 'highpass', f: 6500, gain: .045 * vel }); }
  tom(o, t, m, vel = .8) { const g = this._g(o, t, .4 * vel, .003, .18, .5, .1), x = this._o('sine', mtof(m) * 1.5, t, t + .8, g); x.frequency.setTargetAtTime(mtof(m), t, .04); this.au._nz(o, t, .08, { type: 'lowpass', f: 900, gain: .12 * vel }); }
}
