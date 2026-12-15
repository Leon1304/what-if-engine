// Musik mit ElevenLabs (Musik-API, Modell music_v2_5, nur Instrumente): erzeugen und fürs Spiel packen. Geprüft wird in tools/sounds.mjs
//   node tools/music.mjs --get [name …]   fehlende Aufnahmen holen (ELEVENLABS_API_KEY, kostet Guthaben). Jedes Stück höchstens zweimal: _0, dann _1
//   node tools/music.mjs --pack           packen: assets/music/<name>.mp3 + js/tunes.js. Rohaufnahmen liegen in assets/raw/music (nicht im Repo)
//   node tools/music.mjs --look           Bilder (Spektrum, Lautstärke) und Hörproben der Rohaufnahmen nach assets/raw/music/look
// Schleifen: Anfang a und Ende b mit dem ähnlichsten Klangverlauf davor und danach suchen, das Ende 2 s lang in das überblenden, was vor a kommt. Die Datei ist dann Vorspiel (0 bis a) + Schleife + PAD s Wiederholung ihres Anfangs:
// abgespielt ab 0 mit loopStart a und loopEnd a + Länge; jedes Fenster dieser Länge um a herum ist nahtlos, auch wenn der MP3-Vorlauf eines Browsers die Stelle um einige ms verschiebt
import { mkdirSync, existsSync, writeFileSync, statSync } from 'node:fs'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const R = fileURLToPath(new URL('..', import.meta.url)), DIR = R + 'assets/raw/music/', OUT = R + 'assets/music/', SR = 44100, PAD = .3, XF = 2;
// Name → [Art, Sekunden beim Erzeugen, Schleifenanfang a von … bis s, Schleifenlänge von … bis s, Lautheit LUFS der Schleife bzw. des Kurzstücks, Text]
export const TUNES = {
  calm0: ['loop', 84, [2.4, 8], [62, 76], -20, 'Gentle medieval folk instrumental for a peaceful village at dawn. Fingerpicked lute arpeggios, a soft wooden recorder melody, light sustained strings underneath, a quiet frame drum keeping time. D dorian, 84 BPM, warm, pastoral and unhurried. Even texture from the first to the last second, no intro, no build-up, no ending, no fade out, so it can loop seamlessly. Instrumental only, no vocals, no choir.'],
  calm1: ['loop', 84, [40, 48], [30, 42], -20, 'Calm medieval folk instrumental for a busy afternoon in a growing village. Plucked lute and small harp ostinato, a wooden transverse flute playing a cheerful mixolydian tune, gentle viola and cello pads, soft tambourine taps. G mixolydian, 92 BPM, relaxed and content. Even texture from the first to the last second, no intro, no build-up, no ending, no fade out, so it can loop seamlessly. Instrumental only, no vocals, no choir.'],
  war: ['loop', 72, [2.4, 36], [34, 64], -18, 'Tense medieval battle instrumental. Pounding deep war drums and frame drums in a driving rhythm, low strings (cellos and double basses) playing a relentless ostinato, short rough horn calls, D minor, 120 BPM, urgent and heavy. Constant full intensity from the first to the last second, no intro, no ending, no fade out, so it can loop seamlessly. Instrumental only, no vocals, no choir.'],
  age: ['sting', 5, 0, 0, -16, 'Short bright medieval brass fanfare announcing a new era: natural trumpets and horns play a proud rising call, timpani roll, ending on one strong sustained major chord that rings out. Starts immediately. Instrumental only, no vocals.'],
  win: ['sting', 8, 0, 0, -16, 'Short triumphant medieval victory finale: trumpets, horns, strings and big drums play a jubilant rising theme and end on a strong final major chord that rings out. Starts immediately. Instrumental only, no vocals.'],
  lose: ['sting', 8, 0, 0, -18, 'Short mournful medieval defeat ending: slow low strings and one lonely horn in a minor key, a single soft deep drum beat, the last chord fades into silence. Starts immediately. Instrumental only, no vocals.'],
};
// Gewählte Aufnahme je Stück (0 oder 1), nach Anhören bzw. Prüfen der Bilder
const PICK = { calm0: 0, calm1: 0, war: 0, age: 0, win: 0, lose: 0 };
const arg = k => process.argv.includes(k), K = process.env.ELEVENLABS_API_KEY, pcm = (f, sr, ch = 2) => { const b = spawnSync('ffmpeg', ['-v', 'error', '-i', f, '-ac', String(ch), '-ar', String(sr), '-f', 'f32le', '-'], { maxBuffer: 1 << 30 }).stdout; return new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + (b.length & ~3))); };
const lufs = (x, sr) => { const r = spawnSync('ffmpeg', ['-hide_banner', '-nostats', '-f', 'f32le', '-ar', String(sr), '-ac', '2', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], { input: Buffer.from(x.buffer, x.byteOffset, x.byteLength), maxBuffer: 1 << 28 }); const m = String(r.stderr).match(/I:\s+(-?[\d.]+) LUFS/g); return m ? +m.at(-1).match(/-?[\d.]+/)[0] : -70; };
const mp3 = (x, f, rate) => { const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'f32le', '-ar', String(SR), '-ac', '2', '-i', '-', '-b:a', rate, f], { input: Buffer.from(x.buffer, x.byteOffset, x.byteLength), maxBuffer: 1 << 28 }); if (r.status) throw Error(String(r.stderr)); };
const soft = v => { const b = Math.abs(v); return b > .7 ? Math.sign(v) * (.7 + .27 * Math.tanh((b - .7) / .27)) : v; };
if (arg('--get')) {
  if (!K) { console.error('ELEVENLABS_API_KEY fehlt'); process.exit(1); } mkdirSync(DIR, { recursive: true });
  const want = process.argv.slice(3).filter(a => TUNES[a]), credits = async () => { try { const r = await fetch('https://api.elevenlabs.io/v1/user/subscription', { headers: { 'xi-api-key': K } }); const j = await r.json(); return j.character_count; } catch { return NaN; } }, c0 = await credits();
  for (const [n, [, sec, , , , text]] of Object.entries(TUNES)) {
    if (want.length && !want.includes(n)) continue; const i = existsSync(DIR + n + '_0.mp3') ? existsSync(DIR + n + '_1.mp3') ? -1 : 1 : 0; if (i < 0 || (!want.length && i > 0)) continue;
    const r = await fetch('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192', { method: 'POST', headers: { 'xi-api-key': K, 'content-type': 'application/json' }, body: JSON.stringify({ model_id: 'music_v2_5', prompt: text, music_length_ms: sec * 1000, force_instrumental: true }) });
    if (!r.ok) { console.log('FEHLER', n, r.status, (await r.text()).slice(0, 300)); process.exitCode = 1; continue; } writeFileSync(DIR + `${n}_${i}.mp3`, Buffer.from(await r.arrayBuffer())); console.log('geholt', `${n}_${i}`);
  }
  const c1 = await credits(); console.log('Guthaben verbraucht:', c1 - c0, `(vorher ${c0}, nachher ${c1})`);
}
if (arg('--look')) {
  // Spektrum und Lautstärkeverlauf als Bild, dazu kurze Hörproben (Anfang, Ende), um die Aufnahmen ohne Lautsprecher zu beurteilen
  const L = DIR + 'look/'; mkdirSync(L, { recursive: true }); for (const n of Object.keys(TUNES)) for (const i of [0, 1]) { const f = DIR + `${n}_${i}.mp3`; if (!existsSync(f)) continue; spawnSync('ffmpeg', ['-v', 'error', '-y', '-i', f, '-lavfi', 'showspectrumpic=s=1200x300:legend=1:scale=log:fscale=log', L + `${n}_${i}.png`]); const x = pcm(f, 8000, 1), w = 4000, e = []; for (let j = 0; j + w <= x.length; j += w) { let s = 0; for (let k = j; k < j + w; k++) s += x[k] * x[k]; e.push((10 * Math.log10(s / w + 1e-12)).toFixed(0)); } console.log(`${n}_${i}`, (x.length / 8000).toFixed(1) + ' s', 'dB je 0,5 s:', e.join(' ')); }
}
if (arg('--pack')) {
  mkdirSync(OUT, { recursive: true }); const LOOPS = {}, STINGS = {}; let size = 0;
  for (const [n, [kind, , from, span, target]] of Object.entries(TUNES)) {
    const f = DIR + `${n}_${PICK[n]}.mp3`; if (!existsSync(f)) { console.log('FEHLT', n); continue; } const x = pcm(f, SR), N = x.length / 2; let y;
    if (kind === 'loop') {
      // Merkmale je 23 ms: Pegel in 24 Bändern (log), je Band vom Mittel befreit, auf Länge 1 gebracht. Gesucht: a und b, um die es vorher (2,5 s) und nachher (1,5 s) am ähnlichsten klingt
      const H = 1024, F = 2048, mono = new Float32Array(N); for (let i = 0; i < N; i++) mono[i] = (x[2 * i] + x[2 * i + 1]) / 2; const M = Math.floor((N - F) / H), B = 24, feat = [], win = new Float32Array(F).map((_, i) => .5 - .5 * Math.cos(2 * Math.PI * i / F));
      const edges = Array.from({ length: B + 1 }, (_, i) => Math.round(40 * (11000 / 40) ** (i / B) * F / SR)); for (let m = 0; m < M; m++) { const re = new Float64Array(F), im = new Float64Array(F); for (let i = 0; i < F; i++) re[i] = mono[m * H + i] * win[i]; fft(re, im); const v = new Float64Array(B); for (let b = 0; b < B; b++) { let s = 0; for (let k = edges[b]; k < Math.max(edges[b] + 1, edges[b + 1]); k++) s += re[k] * re[k] + im[k] * im[k]; v[b] = Math.log(s + 1e-9); } feat.push(v); }
      const mean = new Float64Array(B); for (const v of feat) for (let b = 0; b < B; b++) mean[b] += v[b] / M; for (const v of feat) { let l = 0; for (let b = 0; b < B; b++) { v[b] -= mean[b]; l += v[b] * v[b]; } l = Math.sqrt(l) || 1; for (let b = 0; b < B; b++) v[b] /= l; }
      const fr = s => Math.round(s * SR / H), W1 = fr(XF + .5), W2 = fr(1.5); let best = -9, A = 0, E = 0;
      for (let a = Math.max(W1, fr(from[0])); a <= fr(from[1]); a += 3) for (let b = a + fr(span[0]); b <= Math.min(a + fr(span[1]), M - W2 - 1); b++) { let s = 0; for (let k = -W1; k < W2; k++) { const p = feat[a + k], q = feat[b + k]; let d = 0; for (let j = 0; j < B; j++) d += p[j] * q[j]; s += d; } s /= W1 + W2; if (s > best) { best = s; A = a; E = b; } }
      // Feinabgleich auf die Probe genau: Kreuzkorrelation der Wellenform ±20 ms um das gefundene Ende
      const a0 = A * H, n0 = SR * .25 | 0, X = XF * SR, P = PAD * SR | 0; let b0 = E * H, bc = -1e9, bb = b0; for (let d = -SR * .02 | 0; d <= SR * .02; d++) { let s = 0; for (let i = -n0; i < n0; i++) s += mono[a0 + i] * mono[b0 + d + i]; if (s > bc) { bc = s; bb = b0 + d; } } b0 = bb; const len = b0 - a0;
      // Vorspiel bleibt, die letzten 2 s der Schleife gehen gleichstark in das über, was vor a kommt; hinten PAD s Anfang der Schleife
      const T = a0 + len + P; y = new Float32Array(T * 2); for (let j = 0; j < a0 + len; j++) for (let c = 0; c < 2; c++) { let v = x[2 * j + c]; const k = j - (a0 + len - X); if (k >= 0) { const t = k / X * Math.PI / 2; v = v * Math.cos(t) + x[2 * (a0 - X + k) + c] * Math.sin(t); } y[2 * j + c] = v; } y.copyWithin(2 * (a0 + len), 2 * a0, 2 * (a0 + P));
      // Ein leises Vorspiel (Kampfstück: Aufbau der Spannung) höchstens 1,5 dB unter der Schleife, damit ein Angriff nicht leiser klingt als der Aufbau. Die letzten 2 s davor bleiben unverändert (dort endet auch die Schleife)
      const Ll = lufs(y.subarray(2 * a0, 2 * (a0 + len)), SR), I = a0 - X, Ri = 3 * SR, gi = I > 2 * Ri ? 10 ** (Math.max(0, Ll - 1.5 - lufs(y.subarray(0, 2 * I), SR)) / 20) : 1; for (let j = 0; j < I; j++) { const f = gi + (1 - gi) * Math.max(0, (j - (I - Ri)) / Ri); y[2 * j] *= f; y[2 * j + 1] *= f; }
      const g = 10 ** ((target - Ll) / 20); for (let i = 0; i < y.length; i++) y[i] = soft(y[i] * g); LOOPS[n] = [+(a0 / SR).toFixed(5), +(len / SR).toFixed(5)];
      console.log(`${n}: Vorspiel ${(a0 / SR).toFixed(2)} s (${(20 * Math.log10(gi)).toFixed(1)} dB angehoben), Schleife ${(len / SR).toFixed(2)} s (bis ${(b0 / SR).toFixed(2)} s der Aufnahme), Ähnlichkeit ${best.toFixed(3)}, Verstärkung ${(20 * Math.log10(g)).toFixed(1)} dB`);
    } else {
      // Kurzstücke: Stille vorn weg, hinten nach dem Ausklingen abschneiden, 30 ms Einblenden, 0,4 s Ausblenden
      const e = [], w = SR / 100 | 0; for (let j = 0; j + w <= N; j += w) { let s = 0; for (let k = j; k < j + w; k++) s += x[2 * k] ** 2 + x[2 * k + 1] ** 2; e.push(Math.sqrt(s / w / 2)); } const m = Math.max(...e), a = Math.max(0, e.findIndex(v => v > m * .05) - 2) * w, z = Math.min(N, (e.findLastIndex(v => v > m * .006) + 4) * w), len = z - a, fo = Math.min(len * .3, SR * .4) | 0;
      const s = x.slice(2 * a, 2 * z), g = 10 ** ((target - lufs(s, SR)) / 20); y = new Float32Array(len * 2); for (let i = 0; i < len; i++) for (let c = 0; c < 2; c++) y[2 * i + c] = soft(s[2 * i + c] * g) * Math.min(1, i / (SR * .03), (len - i) / fo); STINGS[n] = +(len / SR).toFixed(3);
      console.log(`${n}: ${(len / SR).toFixed(2)} s ab ${(a / SR).toFixed(2)} s, Verstärkung ${(20 * Math.log10(g)).toFixed(1)} dB`);
    }
    mp3(y, OUT + n + '.mp3', kind === 'loop' ? '112k' : '128k'); size += statSync(OUT + n + '.mp3').size;
  }
  writeFileSync(R + 'js/tunes.js', `// Erzeugt von tools/music.mjs: Musikstücke in assets/music/<name>.mp3. Schleifen: [Beginn der Schleife = Länge des Vorspiels, Länge] in s, dahinter PAD s Wiederholung ihres Anfangs; Kurzstücke: Dauer in s\nexport const LOOPS = ${JSON.stringify(LOOPS)}, STINGS = ${JSON.stringify(STINGS)}, PAD = ${PAD};\n`);
  console.log('gepackt:', Object.keys(LOOPS).length, 'Schleifen,', Object.keys(STINGS).length, 'Kurzstücke,', (size / 1048576).toFixed(2), 'MB');
}
// Schnelle Fourier-Transformation (Radix 2, an Ort und Stelle)
function fft(re, im) { const n = re.length; for (let i = 1, j = 0; i < n; i++) { let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } } for (let l = 2; l <= n; l <<= 1) { const a = -2 * Math.PI / l, wr = Math.cos(a), wi = Math.sin(a); for (let i = 0; i < n; i += l) { let cr = 1, ci = 0; for (let k = 0; k < l / 2; k++) { const u = i + k, v = u + l / 2, tr = re[v] * cr - im[v] * ci, ti = re[v] * ci + im[v] * cr; re[v] = re[u] - tr; im[v] = im[u] - ti; re[u] += tr; im[u] += ti; const t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t; } } } }
