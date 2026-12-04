// Radiomusik (Leon 04.12.2026: „Radio mit verschiedenen aktuellen Liedern“): eingebaute, selbst komponierte Lieder in heutigen Stilen –
// Dance-Pop, Country, Hip-Hop/Trap, Rock, Synthwave – plus Talk. Alles WebAudio-Synthese, keine Dateien, keine Rechte Dritter.
//   Ein Lied = Stil + Tempo + Tonart (Dur/Moll) + Akkordfolge + Form (Intro, Strophe, Refrain, Bridge, Outro) + Seed. Aus dem Seed entstehen
//   einmal je Lied Strophen-Melodie, Refrain-Hook (wiederholt sich → wiedererkennbar) und Rhythmus-Varianten. Gesang = Sägezahn durch drei
//   Formantfilter (Vokale a/e/i/o/u, Vibrato), Rap = kurze Silben mit Konsonant-Rauschen, Talk = Sprechmelodie.
// Kosten: je Takt und Spur EIN Oszillator mit Automationen (einstimmig, alle Töne des Takts), Akkorde teilen sich eine Hüllkurve,
//   Schlagzeug teilt sich eine Rauschquelle → ca. 25–35 kurzlebige Knoten je Takt (≈ 2 s) und Sender. Nicht hörbare Sender werden nicht erzeugt.
// Schnittstelle: STATIONS (Frequenz, Farbe, Playlist) · songLen(song) · barLen(song) · new Broadcast(ctx, noiseBuf)
//   .out(s) Ausgang je Sender (Radios hängen sich an) · .pump(s) plant Takte bis kurz voraus, gibt neu begonnenes Lied zurück · .stop(s) · .advance(dt)
//   · playBar(kit, out, song, bar, t0) einzelner Takt (Tests: OfflineAudioContext)

const mtof = m => 440 * 2 ** ((m - 69) / 12);
const MAJ = [0, 2, 4, 5, 7, 9, 11], MIN = [0, 2, 3, 5, 7, 8, 10];
const SEC = { I: 4, V: 8, C: 8, B: 4, O: 4, T: 16 };
// Formanten (Hz) und Pegel je Vokal
const VOW = { a: [[800, 1150, 2800], [1, .5, .18]], e: [[480, 2000, 2700], [1, .35, .2]], i: [[330, 2300, 3000], [1, .25, .2]], o: [[500, 850, 2600], [1, .45, .12]], u: [[340, 760, 2500], [1, .3, .08]] };
const VKEYS = ['a', 'e', 'i', 'o', 'u'];

// ---------- Playlists (Titel/Künstler frei erfunden) ----------
// k: Grundton (MIDI), m: Moll, p: Akkordfolge (Stufen 0–6), f: Form, v: Stimmlage (0 hoch, -12 tief), s: Seed
const S = (t, a, bpm, k, m, p, s, o = {}) => ({ t, a, bpm, k, m, p, s, f: o.f || 'IVCVCBCO', v: o.v ?? 0, ...o });
export const STATIONS = [
  { f: '88,4', col: '#ffb347', style: 'pop', list: [
    S('Forklift Heart', 'Nova Lane', 118, 60, 0, [0, 4, 5, 3], 11),
    S('Bubble Wrap Summer', 'The Pallets', 124, 62, 0, [5, 3, 0, 4], 12),
    S('Overnight Delivery', 'Mira Sol', 112, 57, 1, [0, 5, 2, 6], 13),
    S('Box Me Up', 'Jaye & the Tape', 120, 64, 0, [0, 3, 5, 4], 14) ] },
  { f: '101,7', col: '#d8c27a', style: 'country', list: [
    S('Diesel & Dust', 'Hank Crate', 104, 55, 0, [0, 3, 0, 4], 21, { v: -12 }),
    S('Loading Dock Lullaby', 'Dolly Pallet', 96, 62, 0, [0, 4, 5, 3], 22),
    S('Eighteen Wheels of Blue', 'Rusty Holloway', 110, 57, 0, [0, 3, 4, 0], 23, { v: -12 }),
    S('My Truck Won’t Start', 'Kurt & the Crowbars', 116, 60, 0, [0, 0, 3, 4], 24, { v: -12 }) ] },
  { f: '93,1', col: '#7fc8ff', style: 'talk', list: [
    S('Kanal Kai', 'Kai', 120, 50, 0, [0, 0, 0, 0], 31, { f: 'T' }), S('Kanal Kai', 'Kai', 120, 47, 0, [0, 0, 0, 0], 32, { f: 'T' }) ] },
  { f: '104,2', col: '#c88cff', style: 'trap', list: [
    S('Stack It Up', 'Lil Palette', 140, 49, 1, [0, 5, 2, 6], 41),
    S('Night Shift', 'K-Rate', 136, 52, 1, [0, 5, 3, 4], 42),
    S('No Receipts', 'Concrete Kid', 144, 50, 1, [0, 3, 5, 4], 43),
    S('Bubble Wrap Drip', 'Young Forklift', 132, 54, 1, [0, 6, 5, 6], 44) ] },
  { f: '99,9', col: '#ff6b5a', style: 'rock', list: [
    S('Steel Toe Boots', 'Rust Machine', 132, 52, 0, [0, 6, 3, 0], 51, { v: -12 }),
    S('Hazard Stripes', 'The Riveters', 144, 57, 1, [0, 6, 5, 6], 52, { v: -12 }),
    S('Shutter Door Blues', 'Loud Inventory', 118, 55, 0, [0, 3, 4, 3], 53, { v: -12 }),
    S('Overtime', 'Gasket', 150, 59, 0, [0, 4, 5, 3], 54) ] },
  { f: '97,3', col: '#ff4fd8', style: 'synth', list: [
    S('Midnight Inventory', 'Neon Forklift', 104, 57, 1, [0, 5, 3, 4], 61),
    S('Laser Scanner', 'Vapor Docks', 112, 52, 1, [0, 5, 2, 6], 62, { v: -12 }),
    S('Chrome Horizon', 'Kassette 84', 98, 60, 1, [5, 3, 0, 4], 63),
    S('Afterhours', 'Lumen', 108, 55, 1, [0, 6, 5, 4], 64) ] },
];
export const STATION_N = STATIONS.length, TALK = 2;

// ---------- Zufall (deterministisch) ----------
function rng(seed) { let a = seed * 2654435761 >>> 0; return () => { a = a + 0x6d2b79f5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const hash = (...xs) => { let h = 0x811c9dc5; for (const x of xs) { h ^= x | 0; h = Math.imul(h, 16777619); h ^= h >>> 13; } return (h >>> 0) / 4294967296; };
const pick = (r, a) => a[Math.floor(r() * a.length)];

// ---------- Lied-Aufbau (einmal je Lied, zwischengespeichert) ----------
export const barLen = song => 4 * 60 / song.bpm;
export function sections(song) {
  if (song._sec) return song._sec;
  const out = [], seen = {}; for (const k of song.f) { const n = SEC[k]; for (let i = 0; i < n; i++) out.push({ k, i, n, rep: seen[k] || 0 }); seen[k] = (seen[k] || 0) + 1; }
  return (song._sec = out);
}
export const songBars = song => sections(song).length;
export const songLen = song => songBars(song) * barLen(song);
const scale = song => song.m ? MIN : MAJ;
// Stufe (Skalenindex, auch > 6 / < 0) → MIDI
const deg = (song, i) => song.k + scale(song)[((i % 7) + 7) % 7] + 12 * Math.floor(i / 7);
const chordIdx = (d, n = 3) => Array.from({ length: n }, (_, j) => d + 2 * j);   // Terzschichtung
// Strophe: Akkordfolge um zwei verschoben (I V vi IV → vi IV I V), Refrain/Bridge/Intro: Originalfolge
const chordOf = (song, sec) => { const p = song.p, i = sec.i % 4; return sec.k === 'V' && song.p[0] !== song.p[2] ? p[(i + 2) % 4] : p[i]; };

// Melodien: 4 Takte (Akkordzyklus), 8tel-Raster; Refrain-Takt 3 = Takt 1 (Hook), Schluss auf Grundton
function melody(song, kind) {
  const key = '_mel' + kind; if (song[key]) return song[key];
  const r = rng(song.s * 7 + (kind === 'C' ? 3 : 1));
  const RH = kind === 'C' ? [[0, 2, 3, 4, 6], [0, 1, 2, 4, 6], [0, 2, 4, 5, 6], [0, 3, 4, 6], [1, 2, 4, 6, 7]] : [[0, 1, 2, 3, 4, 6], [1, 2, 3, 5, 6], [0, 2, 3, 4, 5, 6], [0, 1, 3, 4, 6, 7], [0, 2, 3, 5]];
  const r1 = pick(r, RH), r2 = pick(r, RH);
  let prev = kind === 'C' ? 9 : 7; const bars = [];
  for (let b = 0; b < 4; b++) {
    const d = kind === 'V' && song.p[0] !== song.p[2] ? song.p[(b + 2) % 4] : song.p[b], ct = chordIdx(d).flatMap(x => [x, x + 7, x - 7]);
    const R = b % 2 ? r2 : r1, bar = [];
    R.forEach((s, i) => {
      let n;
      if (s % 4 === 0 || r() < .35) { n = ct.reduce((a, x) => Math.abs(x - prev) < Math.abs(a - prev) ? x : a, ct[0]); if (r() < .3) n += pick(r, [-2, 2]); }
      else n = prev + pick(r, [-2, -1, -1, 1, 1, 2, 0]);
      n = Math.max(kind === 'C' ? 6 : 4, Math.min(kind === 'C' ? 13 : 11, n));
      const nx = R[i + 1] ?? 8; bar.push([s, Math.min(nx - s, 3), n, pick(r, VKEYS)]); prev = n;
    });
    bars.push(bar);
  }
  if (kind === 'C') bars[2] = bars[0].map(x => x.slice());
  const last = bars[3][bars[3].length - 1]; last[2] = chordIdx(song.p[3])[0] + 7; last[1] = 8 - last[0];
  return (song[key] = bars);
}

// ---------- Bausteine (alle Zeiten absolut, Sekunden) ----------
// Einstimmige Spur: ein Oszillator spielt notes [[t, dur, midi, vel]] (sortiert, ohne Überlappung)
function voice(K, out, type, notes, o = {}) {
  if (!notes.length) return null;
  const c = K.c, osc = c.createOscillator(), g = c.createGain(), a = o.a ?? .005, d = o.d ?? .2, s = o.s ?? .6, rel = o.r ?? .06;
  osc.type = type; if (o.det) osc.detune.value = o.det; g.gain.value = 0; osc.connect(g); g.connect(out);
  notes.forEach(([t, du, m, v], i) => {
    const f = mtof(m), nx = notes[i + 1]; du = Math.max(.02, nx ? Math.min(du, nx[0] - t - .015) : du);
    if (o.glide && i) osc.frequency.setTargetAtTime(f, t, o.glide); else osc.frequency.setValueAtTime(f, t);
    if (o.pitchDrop) { osc.frequency.setValueAtTime(f * o.pitchDrop, t); osc.frequency.exponentialRampToValueAtTime(f, t + .03); }
    g.gain.setTargetAtTime(0, t - .012, .003); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + a);
    g.gain.setTargetAtTime(v * s, t + a, d); g.gain.setTargetAtTime(0, t + du, rel);
  });
  const t0 = notes[0][0], t1 = notes[notes.length - 1][0] + notes[notes.length - 1][1] + rel * 6;
  osc.start(Math.max(0, t0 - .02)); osc.stop(t1 + .05); return osc;
}
// Akkord-Spur: n Oszillatoren (je Akkordton) teilen sich Filter + Hüllkurve; hits [[t, dur, [midis], vel]]
function chords(K, out, type, hits, o = {}) {
  if (!hits.length) return;
  const c = K.c, g = c.createGain(), n = Math.max(...hits.map(h => h[2].length)); g.gain.value = 0;
  let dst = g; if (o.lp) { const f = c.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = o.lp; f.Q.value = o.q ?? .7; f.connect(g); dst = f;
    if (o.fenv) hits.forEach(([t]) => { f.frequency.setValueAtTime(o.lp * o.fenv, t); f.frequency.setTargetAtTime(o.lp, t, o.fdec ?? .08); }); }
  g.connect(out); const a = o.a ?? .004, d = o.d ?? .25, s = o.s ?? .3, rel = o.r ?? .08;
  const t1 = hits[hits.length - 1][0] + hits[hits.length - 1][1] + rel * 6;
  for (let j = 0; j < n; j++) {
    const osc = c.createOscillator(); osc.type = type; osc.detune.value = (o.spread || 0) * (j - (n - 1) / 2); osc.connect(dst);
    hits.forEach(([t, , ms]) => osc.frequency.setValueAtTime(mtof(ms[Math.min(j, ms.length - 1)]), t + (o.strum || 0) * j));
    osc.start(Math.max(0, hits[0][0] - .02)); osc.stop(t1 + .05);
  }
  hits.forEach(([t, du, , v], i) => {
    const nx = hits[i + 1]; du = Math.max(.03, nx ? Math.min(du, nx[0] - t - .012) : du);
    g.gain.setTargetAtTime(0, t - .01, .003); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + a); g.gain.setTargetAtTime(v * s, t + a, d); g.gain.setTargetAtTime(0, t + du, rel);
  });
}
// Bassdrum (Sinus mit Tonhöhen-Fall)
function kick(K, out, ts, o = {}) {
  if (!ts.length) return; const c = K.c, osc = c.createOscillator(), g = c.createGain(), f0 = o.f0 ?? 150, f1 = o.f1 ?? 45, v = o.v ?? .9, dec = o.dec ?? .07;
  osc.connect(g); g.connect(out); g.gain.value = 0;
  for (const t of ts) { osc.frequency.setValueAtTime(f0, t); osc.frequency.exponentialRampToValueAtTime(f1, t + .11); g.gain.setTargetAtTime(0, t - .006, .002); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .003); g.gain.setTargetAtTime(0, t + .01, dec); }
  osc.start(Math.max(0, ts[0] - .01)); osc.stop(ts[ts.length - 1] + dec * 8);
}
// Rausch-Instrumente (Snare, Clap, Hi-Hat, Crash): eine Quelle je Takt, je Instrument Filter + Hüllkurve
function noises(K, out, insts, t0, len) {
  const c = K.c, used = insts.filter(x => x.ts.length); if (!used.length) return;
  const src = c.createBufferSource(); src.buffer = K.noise; src.loop = true;
  for (const I of used) {
    I.ts.sort((a, b) => a[0] - b[0]); I.ts = I.ts.filter((h, i) => !i || h[0] - I.ts[i - 1][0] > .008);
    const f = c.createBiquadFilter(), g = c.createGain(); f.type = I.type || 'bandpass'; f.frequency.value = I.f; f.Q.value = I.q ?? .8; g.gain.value = 0;
    src.connect(f); f.connect(g); g.connect(out);
    for (const [t, v] of I.ts) {
      g.gain.setTargetAtTime(0, t - .004, .0015); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v * (I.v ?? 1), t + .002); g.gain.setTargetAtTime(0, t + .004, I.dec);
      if (I.clap) for (const dd of [.011, .022]) { g.gain.setValueAtTime(v * (I.v ?? 1) * .8, t + dd); g.gain.setTargetAtTime(0, t + dd + .002, .006); }
    }
  }
  src.start(t0, hash(t0 * 1000) * 1.5); src.stop(t0 + len + 1.2);
}
// Gesang/Rap/Sprache: Sägezahn (Vibrato) → 3 Formanten (Bandpässe, Frequenz je Vokal automatisiert) → Hüllkurve; Rap/Sprache mit Konsonanten
function vocal(K, out, notes, o = {}) {
  if (!notes.length) return;
  const c = K.c, osc = c.createOscillator(), env = c.createGain(), mix = c.createGain(); osc.type = 'sawtooth'; env.gain.value = 0; mix.gain.value = o.gain ?? .5;
  const t0 = notes[0][0], t1 = notes[notes.length - 1][0] + notes[notes.length - 1][1] + .5;
  if (o.vib) { const l = c.createOscillator(), lg = c.createGain(); l.frequency.value = 5.3; lg.gain.value = o.vib; l.connect(lg); lg.connect(osc.detune); l.start(t0); l.stop(t1); }
  osc.connect(env); const F = [0, 1, 2].map(j => { const f = c.createBiquadFilter(), g = c.createGain(); f.type = 'bandpass'; f.Q.value = [7, 9, 11][j]; env.connect(f); f.connect(g); g.connect(mix); return [f, g]; });
  mix.connect(out);
  notes.forEach(([t, du, m, v, vw], i) => {
    const nx = notes[i + 1]; du = Math.max(.04, nx ? Math.min(du, nx[0] - t - (o.legato ? .005 : .03)) : du);
    const f = mtof(m); if (i && o.glide) osc.frequency.setTargetAtTime(f, t - .01, o.glide); else osc.frequency.setValueAtTime(f, t);
    if (o.fall && (!nx || nx[0] - (t + du) > .15)) osc.frequency.setTargetAtTime(f * .82, t + du * .5, du * .4);   // Satzende fällt (Sprache)
    const [fr, am] = VOW[vw] || VOW.a; F.forEach(([fl, g], j) => { fl.frequency.setTargetAtTime(fr[j] * (o.fmul || 1), t, .015); g.gain.setTargetAtTime(am[j] * 3, t, .015); });
    const a = o.a ?? .03; env.gain.setTargetAtTime(0, t - .012, .004); env.gain.setValueAtTime(0, t); env.gain.linearRampToValueAtTime(v, t + a); env.gain.setTargetAtTime(v * .8, t + a, .2); env.gain.setTargetAtTime(0, t + du, o.rel ?? .06);
  });
  osc.start(Math.max(0, t0 - .02)); osc.stop(t1);
  if (o.cons) noises(K, out, [{ type: 'highpass', f: 3200, q: .7, dec: .012, v: o.cons, ts: notes.map(n => [n[0] - .012, 1]) }], t0 - .02, t1 - t0);
}
// Verzerrung (Rock-Gitarre, 808)
function shaper(K, out, amt, gain = .3) { const w = K.c.createWaveShaper(), g = K.c.createGain(); w.curve = K.curve(amt); w.oversample = 'none'; g.gain.value = gain; w.connect(g); g.connect(out); return w; }

// ---------- Ein Takt ----------
// kit = { c: AudioContext, noise: AudioBuffer, curve(amt) }; gibt die Taktdauer zurück
export function playBar(K, out, song, bar, t0) {
  const L = barLen(song), B = L / 4, secs = sections(song), sec = secs[Math.min(bar, secs.length - 1)], st = song.style;
  const bg = K.c.createGain(); bg.connect(out);
  const fade = sec.k === 'O' ? 1 - sec.i / sec.n : sec.k === 'I' ? .75 + .25 * sec.i / sec.n : 1;
  bg.gain.setValueAtTime(fade, t0); if (sec.k === 'O') bg.gain.linearRampToValueAtTime(Math.max(0, 1 - (sec.i + 1) / sec.n), t0 + L);
  const d = chordOf(song, sec), root = deg(song, d), triad = chordIdx(d).map(i => deg(song, i)), seventh = chordIdx(d, 4).map(i => deg(song, i));
  const r = rng(song.s * 1000 + bar), E = { I: .5, V: .75, C: 1, B: .55, O: .8, T: 0 }[sec.k];
  const at = (b, len, m, v) => [t0 + b * B, len * B, m, v];
  const band = K.c.createGain(); band.gain.value = BAND[st] ?? 1; band.connect(bg);
  if (!K.noBand || st === 'talk') (STYLE[st] || STYLE.pop)(K, band, { song, sec, bar, t0, L, B, d, root, triad, seventh, r, E, at });
  // Gesang
  if (st === 'talk' || K.noVoc) return L;
  const voc = song.v + 12, wantV = sec.k === 'V' || sec.k === 'C' || (sec.k === 'B' && st !== 'trap');
  if (wantV) {
    if (st === 'trap' && sec.k !== 'C') rap(K, bg, song, sec, t0, B, r);
    else {
      const M = melody(song, sec.k === 'C' || sec.k === 'B' ? 'C' : 'V')[sec.i % 4], last = sec.i === sec.n - 1;
      if (!(sec.k === 'V' && sec.i % 4 === 3 && !last && r() < .5)) {   // Atempause in der Strophe
        const notes = M.map(([s, len, n, vw]) => [t0 + s * B / 2, len * B / 2 * (sec.k === 'B' ? 1.6 : 1), deg(song, n) + voc - 12, sec.k === 'B' ? .5 : .85, sec.k === 'B' ? 'u' : vw]);
        vocal(K, bg, notes, { vib: st === 'trap' ? 0 : 18, glide: st === 'trap' ? .008 : .025, gain: (VOX[st] ?? .85) * (sec.k === 'B' ? .7 : 1), fmul: song.v < 0 ? .9 : 1.08, legato: true });
        if (sec.k === 'C' && st !== 'country') vocal(K, bg, notes.map(n => [n[0], n[1], n[2] - 5, n[3] * .45, n[4]]), { vib: 12, glide: .03, gain: (VOX[st] ?? .85) * .5, fmul: 1, legato: true });   // zweite Stimme
      }
    }
  }
  return L;
}
// Rap: 16tel-Silben, Tonhöhe um die Quinte, Pausen; Satzenden länger
function rap(K, out, song, sec, t0, B, r) {
  const base = deg(song, 4) + song.v - 12, notes = [], dens = sec.k === 'B' ? .45 : .7, rr = rng(song.s * 31 + (sec.i % 4));
  for (let s = 0; s < 16; s++) {
    if (s === 15 || rr() > dens) continue;
    const len = rr() < .2 ? 2 : 1; notes.push([t0 + s * B / 4 + (s % 2 ? B * .03 : 0), len * B / 4 * .8, base + pick(rr, [0, 0, -1, 1, 2, -3]), .8 + rr() * .2, pick(rr, VKEYS)]);
  }
  vocal(K, out, notes, { gain: .95, fmul: .95, glide: .01, cons: .3, a: .008, rel: .03 });
}
// Sprache (Talk): Phrasen aus Silben, fallende Satzmelodie, Pausen
function talk(K, out, x) {
  const { t0, L, song, bar } = x, rr = rng(song.s * 97 + bar), notes = [], base = song.k;
  let t = t0 + rr() * .2;
  while (t < t0 + L - .3) {
    const n = 3 + Math.floor(rr() * 7);
    for (let i = 0; i < n && t < t0 + L - .15; i++) { const du = .09 + rr() * .1; notes.push([t, du, base + Math.round((1 - i / n) * 4 + rr() * 2), .7 + rr() * .3, pick(rr, VKEYS)]); t += du + .02 + rr() * .04; }
    t += .18 + rr() * .45;
  }
  vocal(K, out, notes, { gain: .62, fmul: .92, glide: .02, cons: .22, a: .012, rel: .04, fall: true });
}

// ---------- Stile ----------
const STYLE = {
  talk(K, out, x) {
    talk(K, out, x);
    if (x.bar % 8 === 0) chords(K, out, 'sine', [x.at(0, 4, x.triad.map(m => m + 12), .05)], { a: .4, d: 2, s: .8, r: .6 });   // leiser Teppich
  },
  pop(K, out, x) {
    const { sec, B, E, root, triad, seventh, at, r } = x, full = sec.k === 'C' || sec.k === 'V', drums = sec.k !== 'B' && !(sec.k === 'I' && sec.i < 2);
    if (drums) kick(K, out, (sec.k === 'I' ? [0, 2] : [0, 1, 2, 3]).map(b => x.t0 + b * B), { v: .85 });
    const hats = [], claps = [];
    if (drums) { for (let i = 0; i < 8; i++) if (i % 2 || sec.k === 'C') hats.push([x.t0 + i * B / 2, i % 2 ? .5 : .22]); if (sec.k !== 'I') for (const b of [1, 3]) claps.push([x.t0 + b * B, .8]); }
    if (sec.k === 'B') for (let i = 0; i < (sec.i === 3 ? 8 : 4); i++) claps.push([x.t0 + i * B / (sec.i === 3 ? 2 : 1), .35 + .1 * i / 8]);   // Aufbau
    noises(K, out, [{ type: 'highpass', f: 8000, dec: .025, v: .32, ts: hats }, { f: 1500, q: 1.1, dec: .06, v: .7, ts: claps, clap: true }], x.t0, x.L);
    // Bass: Achtel auf der Off-Zählzeit (Oktave)
    if (sec.k !== 'I' || sec.i >= 2) voice(K, lp(K, out, 700), 'sawtooth', [0, 1, 2, 3].flatMap(b => [at(b, .45, root - 24, .5), at(b + .5, .45, root - 12, .38)]), { d: .12, s: .4 });
    // Pluck-Akkorde (synkopiert), im Refrain heller
    const R = sec.k === 'C' ? [0, .75, 1.5, 2, 2.75, 3.5] : sec.k === 'V' ? [0, 1.5, 2.5] : [0];
    chords(K, out, 'sawtooth', R.map((b, i) => at(b, sec.k === 'I' || sec.k === 'B' ? 4 : .6, (full ? triad : seventh).map(m => m + 12), .16)), { lp: sec.k === 'C' ? 2600 : 1500, fenv: 2.2, fdec: .07, spread: 8, d: .18, s: sec.k === 'B' || sec.k === 'I' ? .7 : .15, a: sec.k === 'B' ? .3 : sec.k === 'I' ? .05 : .004 });
    if (sec.k === 'C' && sec.i % 2 === 0) voice(K, out, [at(0, 3.8, triad[2] + 24, .05)], { a: .2, s: .9, d: 1 });   // Glanz
  },
  country(K, out, x) {
    const { sec, B, root, triad, at } = x, drums = sec.k !== 'I' || sec.i >= 2;
    if (drums) kick(K, out, [0, 2].map(b => x.t0 + b * B), { v: .7, f0: 110, f1: 50, dec: .06 });
    const sn = [], hats = [];
    if (drums && sec.k !== 'B') { for (const b of [1, 3]) sn.push([x.t0 + b * B, .7]); for (let i = 0; i < 8; i++) hats.push([x.t0 + i * B / 2 + (i % 2 ? B * .08 : 0), i % 2 ? .3 : .5]); }
    noises(K, out, [{ f: 2600, q: .6, dec: .05, v: .55, ts: sn }, { type: 'highpass', f: 6500, dec: .02, v: .22, ts: hats }], x.t0, x.L);
    // Wechselbass (Grundton – Quinte)
    voice(K, out, [at(0, .9, root - 24, .55), at(1, .9, root - 17, .45), at(2, .9, root - 24, .55), at(3, .9, root - 17, .45)], { d: .25, s: .3 });
    // Akustikgitarre: Schlagmuster ab-ab, gestaffelte Saiten
    const strum = [0, 1, 1.5, 2.5, 3, 3.5], ns = [root - 12, ...triad, triad[0] + 12];
    chords(K, lp(K, out, 2600), 'triangle', strum.map((b, i) => at(b, .5, i % 2 ? ns.slice().reverse() : ns, i % 2 ? .1 : .14)), { strum: .011, d: .12, s: .12, spread: 6 });
    // Banjo-Picking (Intro/Bridge/Refrain)
    if (sec.k !== 'V') { const P = [0, 1, 2, 1, 0, 2, 1, 2]; voice(K, lp(K, out, 3200), 'sawtooth', P.map((j, k) => at(k / 2, .4, triad[j] + 12, .09)), { d: .07, s: .05 }); }
    // Fiedel im Refrain (lange Töne, Vibrato über Glide)
    if (sec.k === 'C') voice(K, lp(K, out, 2400), 'sawtooth', [at(0, 2, triad[1] + 12, .07), at(2, 2, triad[2] + 12, .07)], { a: .12, s: .9, d: .5, glide: .05 });
  },
  trap(K, out, x) {
    const { sec, B, root, triad, at, r } = x, drop = sec.k === 'C', drums = sec.k !== 'I' || sec.i >= 2, hr = rng(x.song.s * 13 + x.bar);
    // 808: Grundton auf den Kick-Schlägen, gelegentlich Gleiten zur Oktave
    const KP = [[0, 1.75, 2.5], [0, .75, 2.5, 3.25], [0, 2.25, 2.75]][(x.song.s + (sec.i % 2)) % 3];
    if (drums) {
      kick(K, out, KP.map(b => x.t0 + b * B), { v: .55, f0: 120, dec: .05 });
      const bass = KP.map((b, i) => at(b, (KP[i + 1] ?? 4) - b, root - 24 + (hr() < .2 && i ? 12 : 0), .7));
      voice(K, shaper(K, lp(K, out, 900), 2, .55), 'sine', bass, { d: .6, s: .7, glide: .03, r: .1 });
    }
    // Hi-Hats: Achtel, Rollen (16tel/Triolen-32tel) am Taktende
    const hats = [], sn = [];
    if (drums && sec.k !== 'B') {
      for (let i = 0; i < 6; i++) hats.push([x.t0 + i * B / 2, i % 2 ? .3 : .45]);
      const roll = hr() < .5 ? 6 : 4; for (let i = 0; i < roll; i++) hats.push([x.t0 + 3 * B + i * B / roll, .3 + .2 * i / roll]);
      sn.push([x.t0 + 2 * B, 1]);
    }
    noises(K, out, [{ type: 'highpass', f: 9000, dec: .018, v: .35, ts: hats }, { f: 1700, q: .9, dec: .09, v: .8, ts: sn, clap: true }], x.t0, x.L);
    // dunkle Glocken-Melodie (Schleife je Lied), im Intro gedämpft
    const mr = rng(x.song.s * 5), seq = Array.from({ length: 8 }, () => pick(mr, [0, 1, 2, 1, 2, 0, 3]));
    const bell = seq.map((j, k) => at(k / 2, .5, (j === 3 ? triad[0] + 12 : triad[j]) + 12, .11));
    voice(K, lp(K, out, sec.k === 'I' ? 1400 : 4200), 'triangle', bell, { d: .15, s: .1 });
    voice(K, out, bell.map(n => [n[0], n[1], n[2] + 19, .018]), { d: .06, s: 0 });   // Glockenoberton
    if (drop || sec.k === 'B' || sec.k === 'I') chords(K, lp(K, out, 1200), 'sawtooth', [at(0, 4, triad, sec.k === 'I' ? .09 : .05)], { a: .5, s: .9, d: 1, spread: 14 });
  },
  rock(K, out, x) {
    const { sec, B, root, triad, at } = x, drums = sec.k !== 'I' || sec.i >= 1;
    const kickT = sec.k === 'C' ? [0, 1, 2, 2.5, 3] : [0, 2, 2.5], sn = [], hats = [], crash = [];
    if (drums) { kick(K, out, kickT.map(b => x.t0 + b * B), { v: .8, f0: 130, dec: .06 }); for (const b of [1, 3]) sn.push([x.t0 + b * B, .9]); for (let i = 0; i < 8; i++) hats.push([x.t0 + i * B / 2, i % 2 ? .25 : .4]); }
    if (sec.i === 0 && sec.k !== 'I') crash.push([x.t0, 1]);
    if (sec.i === sec.n - 1 && sec.k !== 'O') for (let i = 0; i < 4; i++) sn.push([x.t0 + 3 * B + i * B / 4, .5 + i * .12]);   // Fill
    noises(K, out, [{ f: 1900, q: .7, dec: .08, v: .85, ts: sn }, { type: 'highpass', f: sec.k === 'C' ? 5000 : 7500, dec: sec.k === 'C' ? .08 : .03, v: .26, ts: hats }, { type: 'highpass', f: 4200, dec: .45, v: .45, ts: crash }], x.t0, x.L);
    // Bass: Achtel Grundton
    voice(K, lp(K, out, 800), 'sawtooth', Array.from({ length: 8 }, (_, i) => at(i / 2, .45, root - 24, .5)), { d: .1, s: .5 });
    // Verzerrte Powerchords: Strophe gedämpfte Achtel, Refrain lange Schläge, Intro Riff
    const pc = [root - 12, root - 5, root];
    const G = shaper(K, lp(K, out, sec.k === 'V' ? 1300 : 2800), 6, .22);
    if (sec.k === 'V') chords(K, G, 'sawtooth', Array.from({ length: 8 }, (_, i) => at(i / 2, .3, pc, .12)), { d: .06, s: .2, spread: 10 });
    else if (sec.k === 'I') { const rf = [0, 0, 2, 0, 3, 2, 0, 1]; voice(K, G, rf.map((j, i) => at(i / 2, .45, [root - 12, triad[1] - 12, triad[2] - 12, root][j], .14)), { d: .15, s: .4 }); }
    else chords(K, G, 'sawtooth', [at(0, 1.5, pc, .14), at(1.5, 1, pc, .13), at(2.5, 1.5, pc, .14)], { d: .5, s: .7, spread: 12 });
  },
  synth(K, out, x) {
    const { sec, B, root, triad, seventh, at } = x, drums = sec.k !== 'I' || sec.i >= 2;
    const sn = [], hats = [];
    if (drums && sec.k !== 'B') { kick(K, out, [0, 2].map(b => x.t0 + b * B), { v: .85, f0: 140, dec: .08 }); for (const b of [1, 3]) sn.push([x.t0 + b * B, .9]); for (let i = 0; i < 16; i++) hats.push([x.t0 + i * B / 4, i % 4 === 2 ? .35 : .15]); }
    noises(K, out, [{ f: 1400, q: .6, dec: .16, v: .75, ts: sn }, { type: 'highpass', f: 8500, dec: .015, v: .3, ts: hats }], x.t0, x.L);   // große Snare (Gated-Hall-Gefühl)
    // treibender Oktav-Bass in Achteln
    voice(K, lp(K, out, 900), 'sawtooth', Array.from({ length: 8 }, (_, i) => at(i / 2, .45, root - 24 + (i % 2 ? 12 : 0), .45)), { d: .1, s: .45 });
    // Arpeggio in 16teln (resonanter Tiefpass)
    if (sec.k !== 'B') { const ar = [0, 1, 2, 3, 2, 1, 0, 1]; voice(K, lp(K, out, sec.k === 'C' ? 3000 : 1800, 5), 'sawtooth', Array.from({ length: 16 }, (_, i) => at(i / 4, .22, seventh[ar[i % 8]] + 12, .09)), { d: .06, s: .2 }); }
    // Flächen
    chords(K, lp(K, out, 1600), 'sawtooth', [at(0, 4, seventh, .07)], { a: .35, s: .9, d: 1, spread: 16, r: .3 });
    if (sec.k === 'C') voice(K, lp(K, out, 3400), 'square', [at(0, 1.5, triad[2] + 12, .05), at(1.5, 1, triad[1] + 12, .05), at(2.5, 1.5, triad[0] + 24, .05)], { a: .03, s: .8, d: .4, glide: .04 });
  },
};
const BAND = { country: 1.45, rock: .85, trap: 1.25 }, VOX = { pop: .9, country: .62, trap: .9, rock: .8, synth: .62 };
function lp(K, out, f, q = .7) { const b = K.c.createBiquadFilter(); b.type = 'lowpass'; b.frequency.value = f; b.Q.value = q; b.connect(out); return b; }

// ---------- Sendebetrieb ----------
// Jeder Sender läuft „live“ weiter (Uhr clk je Sender), auch wenn niemand zuhört; erzeugt wird nur, was hörbar ist.
export class Broadcast {
  constructor(ctx, noise) {
    this.c = ctx; this.clk = STATIONS.map((S_, i) => hash(i, 77) * totalLen(i)); this.cur = []; this.outs = [];
    const cache = new Map();
    this.kit = { c: ctx, noise, curve: amt => { if (cache.has(amt)) return cache.get(amt); const n = 1024, a = new Float32Array(n); for (let i = 0; i < n; i++) { const x = i / (n - 1) * 2 - 1; a[i] = Math.tanh(x * amt) / Math.tanh(amt); } cache.set(amt, a); return a; } };
  }
  // Ausgang eines Senders: Radiolautsprecher (Hochpass, etwas Präsenz, Tiefpass)
  out(s) {
    if (this.outs[s]) return this.outs[s].end;
    const c = this.c, inp = c.createGain(), hp = c.createBiquadFilter(), pk = c.createBiquadFilter(), lpf = c.createBiquadFilter(), end = c.createGain();
    inp.gain.value = .42; hp.type = 'highpass'; hp.frequency.value = 95; pk.type = 'peaking'; pk.frequency.value = 2200; pk.gain.value = 3; pk.Q.value = .8; lpf.type = 'lowpass'; lpf.frequency.value = 7500;
    inp.connect(hp); hp.connect(pk); pk.connect(lpf); lpf.connect(end);
    this.outs[s] = { inp, end }; return end;
  }
  advance(dt) { for (let s = 0; s < STATION_N; s++) if (!this.cur[s]) this.clk[s] += dt; }
  // Lied/Takt zur Senderuhr
  locate(s) {
    const L = STATIONS[s].list, T = totalLen(s); let t = ((this.clk[s] % T) + T) % T;
    for (let i = 0; i < L.length; i++) { const d = songLen(L[i]); if (t < d) return { song: i, bar: Math.floor(t / barLen(L[i])) }; t -= d; }
    return { song: 0, bar: 0 };
  }
  // plant Takte bis ahead s voraus; gibt { song, s } zurück, wenn dabei ein Lied neu beginnt (oder beim Einschalten)
  pump(s, ahead = .35) {
    const c = this.c; if (!c) return null; this.out(s);
    let P = this.cur[s], ev = null;
    if (!P) { const p = this.locate(s); P = this.cur[s] = { song: p.song, bar: p.bar, t: c.currentTime + .06 }; ev = { s, song: STATIONS[s].list[P.song], tune: true }; }
    let guard = 0;
    while (P.t < c.currentTime + ahead && guard++ < 8) {
      const L = STATIONS[s].list, song = L[P.song]; song.style = STATIONS[s].style;
      if (P.bar === 0 && !ev) ev = { s, song };
      const d = playBar(this.kit, this.outs[s].inp, song, P.bar, P.t);
      P.t += d; this.clk[s] += d; P.bar++;
      if (P.bar >= songBars(song)) { P.bar = 0; P.song = (P.song + 1) % L.length; }
    }
    if (P.t < c.currentTime) P.t = c.currentTime + .05;   // nach Pause/verdecktem Tab nicht nachholen
    return ev;
  }
  stop(s) { this.cur[s] = null; }
  now(s) { const P = this.cur[s]; if (P) return STATIONS[s].list[P.song]; return STATIONS[s].list[this.locate(s).song]; }
}
function totalLen(s) { return STATIONS[s].list.reduce((a, x) => a + songLen(x), 0); }
for (const S_ of STATIONS) for (const x of S_.list) x.style = S_.style;
