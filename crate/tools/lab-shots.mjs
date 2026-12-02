// Labor-Bilder (Optik-Kontrolle): alle Labor-Ausbauten kaufen, Tür auf, feste Kameras im Raum + Blick aus Halle 2.
//   node crate/tools/lab-shots.mjs [ausgabeordner]   → Bilder nach work/crate-lab-shots/
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-lab-shots'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let errs = 0;
page.on('pageerror', e => { console.log('PAGE ERROR: ' + e.message); errs++; });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('console error: ' + m.text()); errs++; } });
const E = (f, a) => page.evaluate(f, a);
// Eigene Kameras/Ausbauten: LAB_CAMS='{"name":{"p":[x,h,-y],"l":[…]}}' (three-Koordinaten), LAB_UPS='extractor,shroom'
if (process.env.LAB_CAMS || process.env.LAB_UPS) await page.addInitScript(([c, u]) => { if (c) window.__labCams = JSON.parse(c); if (u) window.__labUps = u.split(','); }, [process.env.LAB_CAMS || '', process.env.LAB_UPS || '']);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
const ups = await E(() => {
  const A = __cc; A.newGame(); A.ui.play?.(); A.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  A.eco.S.money = 5e6; A.eco.S.xp = 50000;
  const want = ['z_racks', 'hall2', 'z_lab', 'growbox1', 'growbox2', 'dryrack', 'packtable', 'stash', 'reactor', 'press', ...(window.__labUps || [])];
  const res = [...new Set(want)].map(id => [id, A.buyUpgrade(id).ok]); A.lab.setDoor(true);
  // Ware in die Laborregale
  return res;
});
console.log('Ausbauten: ' + JSON.stringify(ups));
await page.waitForTimeout(1500);
const cams = await E(() => {
  // Blender (x, y, z) → three (x, z, −y): Labor x −48,05…−39,00, Blender-y −4,05…4,05
  const V = (x, by, h) => [x, h, -by];
  const C = window.__labCams || {
    '01-eingang': { p: V(-39.4, 0.9, 1.7), l: V(-47.5, 0.0, 1.0) },
    '02-west': { p: V(-47.7, 0.6, 1.7), l: V(-39.5, -0.5, 1.0) },
    '03-ecke-no': { p: V(-39.4, 3.7, 2.4), l: V(-46.0, -2.5, 0.5) },
    '04-ecke-sw': { p: V(-47.8, -3.7, 2.4), l: V(-41.0, 2.5, 0.5) },
    '05-ecke-nw': { p: V(-47.8, 3.7, 2.4), l: V(-41.0, -2.5, 0.5) },
    '06-ecke-so': { p: V(-39.4, -3.7, 2.4), l: V(-46.0, 2.5, 0.5) },
    '07-halle2': { p: V(-32.0, -1.5, 1.7), l: V(-37.0, 1.0, 1.2) },
    '08-gang': { p: V(-36.9, 1.0, 1.7), l: V(-39.5, 1.0, 1.3) },
  };
  return C;
});
for (const [n, cam] of Object.entries(cams)) {
  await E(c => { const C = __cc.camera; __cc.pause(true); C.position.set(...c.p); C.lookAt(...c.l); C.updateMatrixWorld(); }, cam);
  await page.waitForTimeout(700); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('📷 ' + path.join(out, n + '.png'));
}
await browser.close(); srv.close(); console.log(errs ? 'SHOTS mit Fehlern: ' + errs : 'SHOTS OK');
