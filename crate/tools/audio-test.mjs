// Klangtest im headless Chromium (OfflineAudioContext, kein Lautsprecher nötig): jeder Klang (audio.js + Erweiterungen) und jede Musik-Stimmung
// (music.js) wird gerendert und geprüft: keine NaN, keine Übersteuerung, hörbar; Musik: Pegel der Stimmungen nah beieinander, keine Lücken,
// Wechsel Tag → Gefahr; Raumklang: Richtung (rechts/links), Entfernung (leiser + dumpfer), Hof trockener als Halle; Material bei pick/put.
// Schreibt Hörproben (WAV) in den Ausgabeordner: musik-<stimmung>.wav, musik-wechsel.wav, atmo-*.wav, sfx-*.wav
//   node crate/tools/audio-test.mjs [ausgabeordner]   → endet mit AUDIO OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-audio'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const page = await (await browser.newContext({ viewport: { width: 960, height: 540 } })).newPage();
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message); fails++; });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
// Werkzeuge in der Seite: frische Audio-Instanz auf einem OfflineAudioContext, Auswertung, WAV
await page.evaluate(() => {
  const AC = __cc.audio.constructor, extra = Object.fromEntries(Object.entries(__cc.audio).filter(([k, v]) => k.startsWith('s_') && typeof v === 'function'));
  const SR = 44100;
  window.__AT = {
    names: [...new Set([...Object.getOwnPropertyNames(AC.prototype), ...Object.keys(extra)].filter(k => k.startsWith('s_')).map(k => k.slice(2)))].sort(),
    mk(sec, { sfx = 1, music = 0, amb = false } = {}) {
      const off = new OfflineAudioContext(2, Math.ceil(SR * sec), SR), A = new AC(); Object.assign(A, extra); A.vol = sfx; A.music = music; A._build(off);
      if (!amb) { A.amb.disconnect(); A.outG.disconnect(); } A.M.crackG.gain.value = 0;
      return { off, A };
    },
    // wie play(), aber ohne Laufzeit-Prüfung (OfflineContext läuft erst beim Rendern)
    fire(A, name, t, opt = {}) { const sp = A._spatial(opt); if (sp === false) return 0; A._sp = sp ? sp.S : null; try { return A['s_' + name].call(A, t, sp ? sp.opt : opt); } finally { A._sp = null; } },
    stats(buf, from = 0, to = buf.length / SR) {
      const L = buf.getChannelData(0), R = buf.getChannelData(1), a = Math.floor(from * SR), b = Math.min(L.length, Math.floor(to * SR));
      let pk = 0, sl = 0, sr = 0, nan = false, hf = 0, prev = 0;
      for (let i = a; i < b; i++) { const l = L[i], r = R[i]; if (!Number.isFinite(l) || !Number.isFinite(r)) { nan = true; continue; } pk = Math.max(pk, Math.abs(l), Math.abs(r)); sl += l * l; sr += r * r; const m = (l + r) / 2; hf += (m - prev) ** 2; prev = m; }
      const n = Math.max(1, b - a), rms = Math.sqrt((sl + sr) / 2 / n);
      return { pk, rms, db: 20 * Math.log10(rms + 1e-9), L: Math.sqrt(sl / n), R: Math.sqrt(sr / n), nan, bright: Math.sqrt(hf / n) / (rms + 1e-9) };
    },
    secs(buf, w = 1) { const out = []; for (let s = 0; s + w <= buf.length / SR + 1e-6; s += w) out.push(Math.round(this.stats(buf, s, s + w).db)); return out; },
    wav(buf) {
      const n = buf.length, L = buf.getChannelData(0), R = buf.getChannelData(1), dv = new DataView(new ArrayBuffer(44 + n * 4)); let o = 0;
      const s = x => { for (const ch of x) dv.setUint8(o++, ch.charCodeAt(0)); }, u32 = v => { dv.setUint32(o, v, true); o += 4; }, u16 = v => { dv.setUint16(o, v, true); o += 2; };
      s('RIFF'); u32(36 + n * 4); s('WAVE'); s('fmt '); u32(16); u16(1); u16(2); u32(SR); u32(SR * 4); u16(4); u16(16); s('data'); u32(n * 4);
      for (let i = 0; i < n; i++) for (const C of [L, R]) { const v = Math.max(-1, Math.min(1, C[i] || 0)); dv.setInt16(o, v * 32767, true); o += 2; }
      const by = new Uint8Array(dv.buffer); let bin = ''; for (let i = 0; i < by.length; i += 32768) bin += String.fromCharCode.apply(null, by.subarray(i, i + 32768)); return btoa(bin);
    },
  };
});
const save = (name, b64) => { fs.writeFileSync(path.join(out, name), Buffer.from(b64, 'base64')); };

// ---------- 1. jeder Klang einzeln ----------
const all = await page.evaluate(async () => {
  const AT = __AT, res = [], OPT = { shot: { cls: 'rifle' }, radiobar: { st: 0, bar: 0, vol: 1 }, siren: { vol: 1 } };
  for (const n of AT.names) {
    const { off, A } = AT.mk(8); let dur = 0, err = null;
    try { dur = AT.fire(A, n, .05, { vol: 1, ...(OPT[n] || {}) }); } catch (e) { err = e.message; }
    const st = AT.stats(await off.startRendering());
    res.push({ n, dur, err, ...st });
  }
  return res;
});
const bad = all.filter(r => r.err || r.nan), clip = all.filter(r => r.pk > .99), quiet = all.filter(r => !r.err && r.pk < .004);
ok(!bad.length, `${all.length} Klänge laufen fehlerfrei` + (bad.length ? ' – ' + bad.map(r => r.n + ': ' + (r.err || 'NaN')).join(', ') : ''));
ok(!clip.length, 'keine Übersteuerung' + (clip.length ? ' – ' + clip.map(r => `${r.n} ${r.pk.toFixed(2)}`).join(', ') : ''));
ok(!quiet.length, 'alle hörbar' + (quiet.length ? ' – zu leise: ' + quiet.map(r => `${r.n} ${r.pk.toFixed(4)}`).join(', ') : ''));
console.log('  lauteste: ' + all.slice().sort((a, b) => b.pk - a.pk).slice(0, 5).map(r => `${r.n} ${r.pk.toFixed(2)}`).join(', '));

// ---------- 2. Raumklang, Raum, Material ----------
const sp = await page.evaluate(async () => {
  const AT = __AT, R = {};
  const one = async (setup, name, opt, sec = 3) => { const { off, A } = AT.mk(sec); A.listen(0, 1.6, 0, 0); setup?.(A); AT.fire(A, name, .05, opt); return AT.stats(await off.startRendering()); };
  R.right = await one(null, 'put', { pos: { x: 3, y: 1.6, z: 0 } });        // Blick nach -z → +x ist rechts
  R.left = await one(null, 'put', { pos: { x: -3, y: 1.6, z: 0 } });
  R.near = await one(null, 'shot', { cls: 'pistol', pos: { x: 0, y: 1.6, z: -2 } });
  R.far = await one(null, 'shot', { cls: 'pistol', pos: { x: 0, y: 1.6, z: -14 } });
  R.gone = await one(null, 'shot', { cls: 'pistol', pos: { x: 0, y: 1.6, z: -40 } });
  const tail = async out => { const { off, A } = AT.mk(3); A.setRoom(out, 14, true); AT.fire(A, 'shot', .05, { cls: 'pistol' }); const b = await off.startRendering(); return AT.stats(b, .9, 2.5).db; };
  R.tailHall = await tail(false); R.tailOut = await tail(true);
  R.mat = {}; for (const k of ['w:kestrel', 'a:a9', 'm:reddot', 'k:kestrel']) R.mat[k] = (await one(null, 'pick', { key: k }, 1)).bright;
  const st = async out => { const { off, A } = AT.mk(1); A.setRoom(out, 14, true); AT.fire(A, 'step', .05, { vol: .8 }); return AT.stats(await off.startRendering()).bright; };
  R.stepHall = await st(false); R.stepOut = await st(true);
  return R;
});
ok(sp.right.R > sp.right.L * 1.5 && sp.left.L > sp.left.R * 1.5, `Richtung: rechts R/L ${(sp.right.R / sp.right.L).toFixed(1)}, links L/R ${(sp.left.L / sp.left.R).toFixed(1)}`);
ok(sp.far.rms < sp.near.rms * .5 && sp.far.bright < sp.near.bright, `Entfernung: 14 m leiser (${sp.near.db.toFixed(0)} → ${sp.far.db.toFixed(0)} dB) und dumpfer (${sp.near.bright.toFixed(2)} → ${sp.far.bright.toFixed(2)})`);
ok(sp.gone.pk < .001, 'außer Hörweite (40 m) still');
ok(sp.tailOut < sp.tailHall - 4, `Hof trockener als Halle: Nachhall ${sp.tailHall.toFixed(0)} dB → ${sp.tailOut.toFixed(0)} dB`);
const mv = Object.values(sp.mat);
ok(Math.max(...mv) / Math.min(...mv) > 1.3, 'Aufheben klingt je Ware anders ' + JSON.stringify(Object.fromEntries(Object.entries(sp.mat).map(([k, v]) => [k, +v.toFixed(2)]))));
ok(sp.stepOut > sp.stepHall * 1.1, `Schritte im Hof knirschen (Helligkeit ${sp.stepHall.toFixed(2)} → ${sp.stepOut.toFixed(2)})`);

// ---------- 3. Musik ----------
const MOODS = ['menu', 'day', 'night', 'tension'], SEC = 32, lv = {};
for (const m of MOODS) {
  const r = await page.evaluate(async ({ m, SEC }) => {
    const AT = __AT, { off, A } = AT.mk(SEC, { sfx: 0, music: .4 }); A.M.crackG.gain.value = .3;
    A.M.set(m, 0); A.M.tick(0, SEC); const b = await off.startRendering();
    return { st: AT.stats(b, 2), secs: AT.secs(b).slice(2, -1), wav: AT.wav(b), form: A.M.st };
  }, { m, SEC });
  save(`musik-${m}.wav`, r.wav); lv[m] = r.st.db;
  const gap = Math.min(...r.secs);
  ok(!r.st.nan && r.st.pk < .99 && gap > r.st.db - 22, `Musik ${m}: ${r.st.db.toFixed(1)} dB, Spitze ${r.st.pk.toFixed(2)}, leisestes Sekundenstück ${gap} dB`);
}
const dbs = Object.values(lv), spread = Math.max(...dbs) - Math.min(...dbs);
ok(spread < 6, `Stimmungen gleich laut (Spanne ${spread.toFixed(1)} dB: ${MOODS.map(m => m + ' ' + lv[m].toFixed(1)).join(', ')})`);
const tr = await page.evaluate(async () => {
  const AT = __AT, { off, A } = AT.mk(22, { sfx: 0, music: .4 }); A.M.set('day', 0); A.M.tick(0, 10); A.M.set('tension', 10); A.M.tick(10.05, 7.95); A.M.set('day', 18); A.M.tick(18, 4);
  const b = await off.startRendering(); return { before: AT.stats(b, 6, 9.8).db, after: AT.stats(b, 10.3, 14).db, wav: AT.wav(b), mood: A.M.mood, secs: AT.secs(b, .5) };
});
save('musik-wechsel.wav', tr.wav);
ok(tr.after > tr.before - 3 && tr.mood === 'day', `Wechsel Tag → Gefahr nach 10 s (sofort, ${tr.before.toFixed(0)} → ${tr.after.toFixed(0)} dB) → Tag`);

// ---------- 4. Hörproben: Atmosphäre und Effekte ----------
const amb = await page.evaluate(async () => {
  const AT = __AT, R = {};
  for (const [k, out, night] of [['atmo-halle', false, 0], ['atmo-hof-tag', true, 0], ['atmo-hof-nacht', true, 1]]) {
    const { off, A } = AT.mk(12, { amb: true }); A.state = ''; A.mood('play'); A.setRoom(out, 14, true); A.setNight(night);
    for (const t of [1.5, 5, 8.5]) A._ambEvent(t);
    const b = await off.startRendering(); R[k] = { wav: AT.wav(b), db: AT.stats(b).db };
  }
  // Effekte nacheinander: Aufheben/Ablegen je Ware, Schritte Halle/Hof, Schuss Halle/Hof, Schuss von rechts nah/fern
  const seq = [['pick', { key: 'w:kestrel' }], ['put', { key: 'w:kestrel' }], ['pick', { key: 'a:a9' }], ['put', { key: 'a:a9' }], ['pick', { key: 'm:reddot' }], ['put', { key: 'm:reddot' }], ['pick', { key: 'k:kestrel' }], ['put', { key: 'k:kestrel' }]];
  { const { off, A } = AT.mk(seq.length * .8 + 1); seq.forEach(([n, o], i) => AT.fire(A, n, .2 + i * .8, o)); R['sfx-ware'] = { wav: AT.wav(await off.startRendering()) }; }
  for (const [k, out] of [['sfx-schritte-halle', false], ['sfx-schritte-hof', true]]) { const { off, A } = AT.mk(4.5); A.setRoom(out, 14, true); for (let i = 0; i < 8; i++) AT.fire(A, 'step', .2 + i * .48, { vol: .8 }); AT.fire(A, 'step', 4.1, { vol: 1.4 }); R[k] = { wav: AT.wav(await off.startRendering()) }; }
  for (const [k, out] of [['sfx-schuss-halle', false], ['sfx-schuss-hof', true]]) { const { off, A } = AT.mk(6); A.setRoom(out, 14, true); ['pistol', 'rifle', 'shotgun'].forEach((c, i) => AT.fire(A, 'shot', .2 + i * 1.8, { cls: c })); R[k] = { wav: AT.wav(await off.startRendering()) }; }
  { const { off, A } = AT.mk(6); A.listen(0, 1.6, 0, 0); [[-4, -2], [4, -2], [12, -10]].forEach(([x, z], i) => AT.fire(A, 'shot', .2 + i * 1.9, { cls: 'pistol', pos: { x, y: 1.6, z } })); R['sfx-schuss-links-rechts-fern'] = { wav: AT.wav(await off.startRendering()) }; }
  return R;
});
for (const [k, v] of Object.entries(amb)) save(k + '.wav', v.wav);
ok(amb['atmo-hof-nacht'].db > -70 && amb['atmo-halle'].db > -70, `Atmosphäre hörbar (Halle ${amb['atmo-halle'].db.toFixed(0)} dB, Hof Tag ${amb['atmo-hof-tag'].db.toFixed(0)} dB, Hof Nacht ${amb['atmo-hof-nacht'].db.toFixed(0)} dB)`);

// ---------- 5. im Spiel: Regie wählt Stimmung und Raum ----------
await page.evaluate(() => { __cc.newGame(); __cc.ui.play(); __cc.pause(false); });
await page.mouse.click(480, 270); await page.waitForTimeout(1500);
const live = await page.evaluate(async () => {
  const a = __cc, D = a.audioDir, r = {}; a.audio.unlock(); await new Promise(f => setTimeout(f, 600)); r.start = D.state();
  const P = a.player, THREE = P.pos.constructor, home = P.pos.clone();
  P.spawn(new THREE(30, 0, 25), 0); await new Promise(f => setTimeout(f, 900)); r.yard = D.state();
  P.spawn(home, 0); a.light.setHour(23); await new Promise(f => setTimeout(f, 900)); r.night = D.state();
  a.events('burglaryStart', {}); await new Promise(f => setTimeout(f, 400)); r.tense = D.state(); a.events('burglaryEnd', {});
  a.ui.openPause(); await new Promise(f => setTimeout(f, 300)); r.pause = D.state(); r.muffled = a.audio.M.muffled; a.ui.play();
  r.ctx = a.audio.ctx?.state; r.mood = a.audio.M.mood;
  return r;
});
ok(live.start.music === 'day' && live.start.room === 'hall', 'im Spiel: Tag-Musik, Halle ' + JSON.stringify(live.start));
ok(live.yard.room === 'out', 'im Hof erkannt ' + JSON.stringify(live.yard));
ok(live.night.music === 'night' && live.night.night > .5, 'nachts Nacht-Musik ' + JSON.stringify(live.night));
ok(live.tense.music === 'tension', 'Einbruch → Gefahr-Musik');
ok(live.pause.music === 'menu' && live.muffled, 'Pause: ruhige Musik, gedämpft');
console.log('  Hörproben: ' + out);
await browser.close(); srv.close();
console.log(fails ? 'AUDIO FAIL' : 'AUDIO OK'); process.exit(fails ? 1 : 0);
