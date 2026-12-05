// Bildzeit-Messung (Leon 03.12.2026: „auf hoher Grafik spielen, ohne dass das Spiel laggt“).
// Alles freigeschaltet, Personal eingestellt, Aufträge + Lieferungen laufen, ~400 Teile Ware in der Halle. Für jede Grafikstufe und jeden
// Blickpunkt (Halle, Docks mit Band, Halle 2, Labor, Hof, Büro) 3 s Rundumblick; gemessen je Bild:
//   Bildabstand (echte Bildzeit, Mittel + 95-%-Wert) und die CPU-Anteile Logik (Module, Physik) und Render (Aufrufe an die GPU).
// Retina wie auf dem Mac: 1440×900 bei deviceScaleFactor 2 (Pixelverhältnis im Spiel = 2 auf jeder Stufe; „Auflösung automatisch“ senkt es bei Bedarf bis 1,5,
// --fixed schaltet das ab und misst die volle Auflösung).
//   node crate/tools/fps-test.mjs [--only=high] [--budget=30] [--fixed]   → endet mit FPS OK, wenn auf „hoch“ jeder Blickpunkt im Mittel ≤ Budget liegt
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const ONLY = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean);
const FIXED = process.argv.includes('--fixed');
const BUDGET = +((process.argv.find(a => a.startsWith('--budget=')) || '').slice(9) || 30);   // 30 ms ≈ 33 fps im Headless-Browser (eigener Grundaufwand: leere Szene dort nur ~48 fps; echter Chrome deutlich schneller)
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message); });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(f => { window.__fixed = f; }, FIXED);
await E(async () => {
  const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.pcTour = 'done'; A.eco.S.xp = 1e8; A.eco.S.money = 1e9;
  if (window.__fixed) A.settings.autoRes = false;
  const { UPGRADE_IDS } = await import('./js/data.js'); for (const u of UPGRADE_IDS) A.eco.S.upgrades[u] = true; A.refresh();
  for (const r of ['stocker', 'fitter', 'packer', 'trucker', 'clerk', 'chemist']) try { A.eco.hire?.(r); A.eco.hire?.(r); } catch (e) { }
  A.refresh();
  for (const o of A.eco.offers().slice(0, 3)) A.acceptOffer(o.id);
  A.order({ 'k:kestrel': 6, 'w:vexp9': 10, 'a:a9': 30, 'a:a762': 20, 'm:reddot': 10, 'w:falcon': 6, 'a:a12': 20 });
  const V = A.camera.position.constructor, Q = A.camera.quaternion.constructor, keys = ['a:a9', 'a:a45', 'w:vexp9', 'm:reddot', 'a:a12', 'k:kestrel'];
  for (let i = 0; i < 400; i++) { const it = A.items.create(keys[i % keys.length]); A.items.free(it, new V(-10 + (i % 20) * .5, .3 + Math.floor(i / 200) * .3, -6 + Math.floor(i / 20) % 10 * .6), new Q(), { sleep: true }); }
  document.getElementById('ui').style.visibility = 'hidden';
  // Messhaken: Logik (Schleifenteil vor post.render) und Render (+ gl.finish)
  const P = A.post, r0 = P.render.bind(P);
  window.__ft = []; let tFrame = performance.now();
  // ohne gl.finish (das würde CPU und GPU gegeneinander warten lassen): Bildabstand = echte Bildzeit; Logik/Render = CPU-Anteile
  let tPrev = 0;
  P.render = dt => { const t0 = performance.now(); r0(dt); const t1 = performance.now(); if (tPrev) window.__ft.push({ logic: t0 - tFrame, render: t1 - t0, frame: tFrame - tPrev }); tPrev = tFrame; };
  const loop0 = requestAnimationFrame; window.requestAnimationFrame = f => loop0(ts => { tFrame = performance.now(); f(ts); });
});
await W(12000);   // Aufbau, Shader, Bündelung
const VIEWS = { halle: [0, 0, 2, 0], docks: [12, 0, 0, -1.57], halle2: [-26, 0, 0, 1.57], labor: [-44, 0, 0, 1.57], hof: [30, 0, 0, -1.57], buero: [-12, 0, 6, 3.14] };
const res = {};
for (const q of ['low', 'mid', 'high']) {
  if (ONLY.length && !ONLY.includes(q)) continue;
  await E(q => { __cc.settings.quality = q; __cc.applySettings(); }, q); await W(2500);
  res[q] = {};
  for (const [n, [x, y, z, yaw]] of Object.entries(VIEWS)) {
    await E(([x, y, z, yaw]) => { const A = __cc, V = A.camera.position.constructor; A.player.spawn(new V(x, y, z), yaw); window.__yaw0 = yaw; window.__spin = true;
      const f = () => { if (!window.__spin) return; A.player.yaw += .012; requestAnimationFrame(f); }; requestAnimationFrame(f); }, [x, y, z, yaw]);
    await W(FIXED ? 800 : 7000); await E(() => { window.__ft = []; }); await W(3000);
    const r = await E(() => { window.__spin = false; const f = window.__ft.slice(2), s = k => f.map(x => x[k]).sort((a, b) => a - b), avg = a => a.reduce((x, y) => x + y, 0) / a.length, p95 = a => a[Math.floor(a.length * .95)];
      const L = s('logic'), Rr = s('render'), T = s('frame');
      return { n: f.length, logic: +avg(L).toFixed(1), render: +avg(Rr).toFixed(1), total: +avg(T).toFixed(1), p95: +p95(T).toFixed(1), pr: +__cc.renderer.getPixelRatio().toFixed(3) };
    });
    res[q][n] = r;
    console.log(`${q.padEnd(4)} ${n.padEnd(7)} Bild ${String(r.total).padStart(5)} ms = ${Math.round(1000 / r.total)} fps (95 %: ${r.p95} ms) · CPU Logik ${r.logic} ms, Render ${r.render} ms · Pixelverhältnis ${r.pr}`);
  }
}
if (res.high) for (const [n, r] of Object.entries(res.high)) ok(r.total <= BUDGET, `hoch · ${n}: ${r.total} ms im Mittel (Budget ${BUDGET} ms)`);
if (process.env.FPS_OUT) fs.writeFileSync(process.env.FPS_OUT, JSON.stringify(res, null, 1));
await browser.close(); srv.close();
console.log(fails ? `FPS FEHLER (${fails})` : 'FPS OK'); process.exit(fails ? 1 : 0);
