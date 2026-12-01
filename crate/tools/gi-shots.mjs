// Vorher/Nachher-Bilder der Lightmaps (gi.js): gleiche Kamera, einmal ohne (gi aus) und einmal mit vorberechnetem indirektem Licht.
// Halle innen Tag, Halle von oben, Abend, Hof, Halle 2, Labor, Laden. Prüft außerdem, dass alle Lightmaps geladen sind.
//   node crate/tools/gi-shots.mjs [ausgabeordner] [--only=name,name] [--gain=sky:.5,sun:.8]   → work/crate-gi/, endet mit GI OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : path.join(ROOT, '..', 'work', 'crate-gi')); fs.mkdirSync(out, { recursive: true });
const only = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean);
const gain = Object.fromEntries((process.argv.find(a => a.startsWith('--gain=')) || '').slice(7).split(',').filter(Boolean).map(s => { const [k, v] = s.split(':'); return [k, +v]; }));
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.jpg': 'image/jpeg', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message); });
page.on('console', m => { if ((m.type() === 'error' || /GL_INVALID|Feedback loop/.test(m.text())) && !/404|fonts/.test(m.text())) { fails++; console.log('  console: ' + m.text().slice(0, 200)); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await page.waitForFunction(() => window.__cc?.gi?.ready, null, { timeout: 60000 }).catch(() => {});
const info = await E(() => __cc.gi.info());
ok(info.ready && Object.values(info.files).every(f => f.loaded), 'Lightmaps geladen: ' + JSON.stringify(info.files));
await E(g => {
  Object.assign(__cc.gi.gain, g);
  __cc.settings.intro = false; __cc.newGame(); __cc.ui.play(); __cc.pause(false); delete __cc.settings.intro; document.getElementById('ui').style.visibility = 'hidden';
  __cc.eco.S.money = 2e6; __cc.eco.S.xp = 99999; for (const id of ['z_racks', 'hall2', 'z_lab', 'shop']) __cc.buyUpgrade(id);
  window.__cam = (eye, at) => { __cc.player.enabled = false; __cc.player.sync = () => {}; const c = __cc.camera; c.position.set(...eye); c.lookAt(...at); };
}, gain);
await W(800);
const info2 = await E(() => __cc.gi.info());
ok(info2.withMap > 0 && info2.withMap === info2.mats, `Lightmap auf ${info2.withMap}/${info2.mats} Materialien`);
const SHOTS = [
  ['hall-day', .5, [-13, 1.7, -8.4], [0, 2.2, 4]],
  ['hall-high', .62, [-14, 5.8, -9.5], [2, 1, 3]],
  ['hall-corner', .62, [6, 1.7, 2], [15, 1.2, 10.5]],
  ['hall-evening', 1, [-13, 1.7, -8.4], [0, 2.2, 4]],
  ['yard', .45, [33, 2.2, -9], [16, 2.4, 2]],
  ['yard-evening', 1, [33, 2.2, -9], [16, 2.4, 2]],
  ['yard-night', 22, [33, 2.2, -9], [16, 2.4, 2]],
  ['hall-night', 22, [-13, 1.7, -8.4], [0, 2.2, 4]],
  ['hall2', .55, [-22, 1.8, -8], [-36, 1.5, 6]],
  ['lab', .55, [-37.6, 1.6, 2.6], [-46, .7, -2.2]],
  ['shop', .55, [36.6, 1.6, 19.7], [33.6, .9, 16.8]],
  ['shop-alley', .55, [41.5, 1.7, 23.5], [33.5, 1.2, 18]],
];
for (const [name, tod, eye, at] of SHOTS) {
  if (only.length && !only.includes(name)) continue;
  for (const on of [0, 1]) {
    await E(([tod, eye, at, on]) => { if (tod > 1) __cc.light.setHour(tod); else __cc.light.setTime(tod); __cc.settings.gi = !!on; __cc.applySettings(); __cam(eye, at); }, [tod, eye, at, on]);
    await W(900);
    const p = path.join(out, `${name}-${on ? 'gi' : 'vorher'}.png`); await page.screenshot({ path: p }); console.log('📷 ' + p);
  }
}
// Bildrate ohne/mit Lightmaps (hohe Stufe, Blick über die Halle)
if (!process.argv.includes('--nofps')) {
  const fps = await E(async () => {
    const A = __cc, wait = ms => new Promise(r => setTimeout(r, ms)), res = {};
    A.light.setTime(.62, false); __cam([-13, 1.7, -8.4], [0, 2.2, 4]);
    for (const on of [false, true, false, true]) {
      A.settings.gi = on; A.applySettings(); await wait(1500);
      let n = 0; const t0 = performance.now(); await new Promise(r => { const f = () => { n++; if (performance.now() - t0 < 4000) requestAnimationFrame(f); else r(); }; requestAnimationFrame(f); });
      res[on ? 'gi' : 'aus'] = Math.max(res[on ? 'gi' : 'aus'] || 0, Math.round(n / ((performance.now() - t0) / 1000)));
    }
    return res;
  });
  console.log(`fps (hoch) ohne Lightmaps ${fps.aus} · mit ${fps.gi}`);
}
await E(() => { delete __cc.settings.gi; __cc.applySettings(); });
await browser.close(); srv.close();
console.log(fails ? `GI FEHLER (${fails})` : 'GI OK'); process.exit(fails ? 1 : 0);
