// Großlieferungen: ab BIG.min Stück abwechselnd per Lieferwagen (Paletten im Hof) und als Sammellieferung im Schacht (ein Schwall);
// kleine Bestellungen normal; Lieferwagen/Paletten überstehen Speichern/Laden. Bilder vom Lieferwagen und den Paletten.
//   node crate/tools/bulk-test.mjs [ausgabeordner]   → endet mit BULK OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-bulk'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(1, 4).join('\n')); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.money = 1e6; A.eco.S.xp = 1e6;
  window.__arrive = cart => { const r = A.order(cart); A.eco.S.orders.forEach(o => o.at = A.eco.S.time + .05); return r.ok; };
  window.__look = (e, t) => { const P = A.player, V = A.camera.position.constructor; P.spawn(new V(e[0], 0, e[1]), Math.atan2(-(t[0] - e[0]), -(t[2] - e[1]))); P.update(0); const c = A.camera.getWorldPosition(new V()); P.pitch = Math.atan2(t[1] - c.y, Math.hypot(t[0] - c.x, t[2] - c.z)); };
  document.getElementById('ui').style.visibility = 'hidden'; });
await W(500);
// 1) kleine Bestellung → normal
const s1 = await E(async () => { __arrive({ 'a:a9': 3 }); await new Promise(r => setTimeout(r, 700)); const A = __cc; return { q: A.stations.chuteQueue.length, bulk: A.stations.chuteQueue.some(d => d.bulk), runs: A.bulk.runs.length }; });
ok(s1.q === 3 && !s1.bulk && !s1.runs, 'kleine Bestellung: normal im Schacht ' + JSON.stringify(s1));
await E(() => { __cc.stations.chuteQueue = []; });
// 2) große Bestellung → Lieferwagen
const s2 = await E(async () => { __arrive({ 'a:a9': 12, 'k:kestrel': 2, 'w:vexp9': 6 }); await new Promise(r => setTimeout(r, 700)); const A = __cc; return { q: A.stations.chuteQueue.length, runs: A.bulk.runs.length, keys: A.bulk.runs[0]?.keys.length }; });
ok(s2.runs === 1 && s2.q === 0 && s2.keys === 12 + 14 + 6, 'Großlieferung #1 per Lieferwagen (Bausätze schon als Einzelteile) ' + JSON.stringify(s2));
await E(() => { __cc.timeScale = 1; }); await W(4500);
await E(() => __look([30, -18], [33, 1, -6])); await W(400); await snap('01-lieferwagen-faehrt-ein');
// Speichern/Laden während der Fahrt
const s3 = await E(() => { const A = __cc; A.save('3'); A.load('3'); A.ui.play(); A.pause(false); return { runs: A.bulk.runs.length }; });
ok(s3.runs === 1, 'Speichern/Laden: Lieferwagen ist weiter unterwegs');
await E(async () => { const A = __cc; A.timeScale = 3; while (A.bulk.runs.length && !A.bulk.runs[0].dropped) await new Promise(r => setTimeout(r, 100)); A.timeScale = 1; });
await W(800);
await E(() => __look([19.6, -15.2], [23.1, .4, -12.0])); await W(500); await snap('02-paletten-abgeladen');
const s4 = await E(() => { const A = __cc, pal = A.vehicles.pallets.filter(P => P.del), its = [...A.items.map.values()].filter(i => i.state === 'free' && i.pose.p.x > 19 && i.pose.p.z < -9);
  return { pallets: pal.length, items: its.length, onTop: its.every(i => { const THREE = A.camera.position.constructor; const c = i.K.center.clone().applyQuaternion(i.pose.q).add(i.pose.p); return c.y > .16; }), parts: its.filter(i => i.key.startsWith('p:')).length }; });
ok(s4.pallets >= 1 && s4.items === 32 && s4.onTop && s4.parts === 14, 'Ware liegt geordnet auf Lieferpaletten im Hof ' + JSON.stringify(s4));
await E(async () => { const A = __cc; A.timeScale = 3; while (A.bulk.runs.length) await new Promise(r => setTimeout(r, 100)); A.timeScale = 1; });
const s5 = await E(() => ({ van: !!__cc.bulk.van?.obj?.visible }));
ok(!s5.van, 'Lieferwagen wieder weg');
// 3) zweite Großlieferung → Sammellieferung im Schacht (ein Schwall)
const s6 = await E(async () => { __arrive({ 'a:a556': 24 }); await new Promise(r => setTimeout(r, 700)); const A = __cc; const q = A.stations.chuteQueue.length, bulk = A.stations.chuteQueue.every(d => d.bulk);
  const t0 = performance.now(); A.stations.releaseChute(); while (A.stations.chuteQueue.length && performance.now() - t0 < 10000) await new Promise(r => setTimeout(r, 50));
  return { q, bulk, sec: +((performance.now() - t0) / 1000).toFixed(1), runs: A.bulk.runs.length }; });
ok(s6.q === 24 && s6.bulk && s6.sec < 2.2 && !s6.runs, 'Großlieferung #2 als Sammellieferung im Schacht, fällt in einem Schwall ' + JSON.stringify(s6));
await W(1200); await E(() => { const A = __cc, d = A.world.markWorld(A.stations.chute, 'm_drop').p; __look([d.x + 3, d.z + 3], [d.x, .3, d.z]); }); await W(500); await snap('03-sammellieferung-schacht');
// 4) dritte → wieder Lieferwagen
const s7 = await E(async () => { __arrive({ 'a:a556': 20 }); await new Promise(r => setTimeout(r, 700)); return __cc.bulk.runs.length; });
ok(s7 === 1, 'Großlieferung #3 wieder per Lieferwagen');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'BULK FAIL' : 'BULK OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
