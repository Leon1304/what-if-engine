// Vorher/Nachher-Bilder der Oberflächen (surface.js, post.js): Abnutzung/Decals, Korn, Bodenspiegelung, Kantenglättung.
// Feste Kameras: Hallenboden mit Lampen (Tag/Abend), Docks innen + außen (Spuren), Hof, Regalgang/Gitter ruhend + in Bewegung, Halle 2, Labor.
//   node crate/tools/surface-shots.mjs [ausgabeordner] [--only=name,name] [--set=k:v,k:v] [--q=high|mid|low] [--map] [--fps]
//   --set schaltet Grafik-Schalter (decals:0, grain:0, floorRefl:0, aa:fxaa …) → gleiche Kamera mit/ohne Effekt
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const arg = k => (process.argv.find(a => a.startsWith('--' + k + '=')) || '').slice(k.length + 3);
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'work/crate-surface'); fs.mkdirSync(out, { recursive: true });
const only = arg('only').split(',').filter(Boolean), q = arg('q') || 'high', map = process.argv.includes('--map'), fps = process.argv.includes('--fps');
const set = Object.fromEntries(arg('set').split(',').filter(Boolean).map(s => { const [k, v] = s.split(':'); return [k, v === '1' ? true : v === '0' ? false : v]; }));
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((rq, r) => { const f = path.join(ROOT, decodeURIComponent(rq.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let errs = 0;
page.on('pageerror', e => { errs++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')); });
page.on('console', m => { if ((m.type() === 'error' || /GL_INVALID|Feedback loop/.test(m.text())) && !/404|fonts|fehlt/.test(m.text())) { errs++; console.log('  console: ' + m.text().slice(0, 200)); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms), want = n => !only.length || only.includes(n);
const snap = async n => { await page.screenshot({ path: path.join(out, n + '.png') }); console.log('📷 ' + path.join(out, n + '.png')); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(([q, set]) => {
  const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); delete A.settings.intro; document.getElementById('ui').style.visibility = 'hidden';
  A.eco.S.money = 2e6; A.eco.S.xp = 99999; for (const id of ['z_racks', 'hall2', 'z_lab', 'z_dock2', 'z_dock3', 'z_workshop', 'z_showroom', 'z_range']) { const r = A.buyUpgrade(id); if (!r.ok) console.warn('[surface-shots] Ausbau', id, r.err); }
  A.settings.quality = q; Object.assign(A.settings, set); A.applySettings();
  window.__cam = (eye, at) => { A.player.enabled = false; A.player.sync = () => {}; const c = A.camera; c.position.set(...eye); c.lookAt(...at); };
}, [q, set]);
if (arg('eval')) await E(arg('eval'));
const shot = async (name, eye, at, tod = .62, wait = 1500) => { if (!want(name)) return; await E(x => __cc.light.setTime(x), tod); await E(([e, a]) => __cam(e, a), [eye, at]); await W(wait); await snap(name); };
// Kamera fährt seitlich (Bild mitten in der Bewegung → Geisterbilder/Flimmern der Kantenglättung sichtbar)
const moving = async (name, eye, at, dir, speed = 1.2) => { if (!want(name)) return;
  await E(([e, a, d, s]) => { const t0 = performance.now(); window.__mv = true; const f = () => { if (!window.__mv) return; const k = (performance.now() - t0) / 1000 * s; __cam(e.map((v, i) => v + d[i] * k), a.map((v, i) => v + d[i] * k)); requestAnimationFrame(f); }; f(); }, [eye, at, dir, speed]);
  await W(1100); await snap(name); await E(() => { window.__mv = false; }); };

if (map) {   // Draufsicht (nur zur Planung)
  await E(() => { const A = __cc, C = A.camera; A.light.setTime(.5); __cam([0, 120, 0.01], [0, 0, 0]); C.fov = 30; C.updateProjectionMatrix(); });
  await W(800); await snap('map');
  await E(() => { __cam([0, 38, 0.01], [0, 0, 0]); }); await W(500); await snap('map-hall');
  await E(() => { __cam([-30, 45, 0.01], [-30, 0, 0]); }); await W(500); await snap('map-hall2');
  await E(() => { __cam([30, 50, 0.01], [30, 0, 0]); }); await W(500); await snap('map-yard');
  await E(() => { const C = __cc.camera; C.fov = __cc.settings.fov; C.updateProjectionMatrix(); });
}
await shot('floor-day', [-13.5, 1.65, 2.6], [8, .2, -1.5]);
await shot('floor-evening', [-13.5, 1.65, 2.6], [8, .2, -1.5], 1);
await shot('floor-lamps', [10.4, 1.65, -.6], [-10, .2, 1.2], .9);
await shot('docks-in', [6.5, 1.7, 2.5], [15.5, .1, -1.5]);
await shot('docks-out', [33, 1.75, 1.5], [19, -.2, -.5]);
await shot('yard', [33, 2.2, -9], [16, 2.4, 2]);
await shot('yard-ground', [28, 1.6, 12], [22, 0, 4]);
await shot('dropzone', [-7.5, 1.65, 3.2], [-13, .6, -2.5]);
await shot('aisle', [-7.1, 1.65, -5.6], [-7.1, 1.2, -11]);
await moving('aisle-move', [-9.5, 1.65, -4.8], [-9.5, 1.2, -11], [1, 0, 0]);
await shot('fence-still', [-7.6, 1.6, -1.2], [-13, 1.1, -3]);
await moving('fence-move', [-7.6, 1.6, 1.2], [-13, 1.1, -1], [0, 0, -1.5], 1);
await shot('hall2', [-18.5, 1.7, 6], [-32, .3, -3]);
await E(() => __cc.lab.setDoor(true)); await W(1300);
await shot('lab', [-39.2, 1.6, -1.2], [-46.5, .2, .8]);
await shot('walls', [-2, 1.6, 4], [-14, 1, 10.8]);
await shot('close-dock', [13.2, .9, 1.6], [15.6, 0, -.4]);
await shot('close-butts', [36.6, 1.1, 22.3], [37.6, 0, 20.9]);
await shot('close-oil', [-5.2, 1.2, -1.6], [-6.8, 0, -4.2]);
// Regen: weiche Effekte müssen an Wänden enden (TAA darf die Szenentiefe nicht löschen)
if (want('rain-in') || want('rain-out')) { await E(() => { const W = __cc.modules.find(m => m.name === 'weather'); W?.set(1); }); await W(1500);
  await shot('rain-in', [6.5, 1.7, 2.5], [15.5, .8, -1.5], .45); await shot('rain-out', [33, 1.75, 1.5], [19, 1, -.5], .45); }

if (fps) {
  const r = await E(async () => {
    const A = __cc, wait = ms => new Promise(r => setTimeout(r, ms)), res = {};
    A.light.setTime(.62, false); __cam([-13, 1.7, -8.4], [0, 2.2, 4]);
    for (const q of ['high', 'mid', 'low']) {
      A.settings.quality = q; A.applySettings(); await wait(1200);
      let n = 0; const t0 = performance.now(); await new Promise(r => { const f = () => { n++; if (performance.now() - t0 < 4000) requestAnimationFrame(f); else r(); }; requestAnimationFrame(f); });
      res[q] = Math.round(n / ((performance.now() - t0) / 1000));
    }
    return res;
  });
  console.log(`fps hoch ${r.high} · mittel ${r.mid} · niedrig ${r.low}`);
}
console.log(errs ? `SURFACE FAIL (${errs} Fehler)` : 'SURFACE OK');
await browser.close(); srv.close(); process.exit(errs ? 1 : 0);
