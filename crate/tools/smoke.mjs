// Schnelltest im headless Chromium: Start → neues Spiel → Ablauf per API (Auftrag, Bestellung, Schacht, Montage, Mod) → Speichern/Laden.
//   node crate/tools/smoke.mjs [ausgabeordner]   → endet mit SMOKE OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-smoke'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } else if (m.type() === 'warning' && /\[assets\]|\[world\]/.test(m.text())) console.log('  ' + m.text()); });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), shot = async n => { await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png')); };
const E = (f, a) => page.evaluate(f, a);
await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
ok(true, 'Menü erreicht'); await shot('01-menu');
await E(() => { __cc.newGame(); __cc.ui.play?.(); __cc.pause(false); });
await W(1500); await shot('02-start');
ok(true, 'fps ' + Math.round(await E(() => __cc.fps) || 0));
const acc = await E(() => { const o = __cc.eco.offers()[0]; return __cc.acceptOffer(o.id); });
ok(acc.ok, 'Tutorial-Auftrag angenommen');
const ord = await E(() => __cc.order({ 'k:kestrel': 2, 'w:vexp9': 2, 'a:a9': 3, 'a:a762': 2, 'm:reddot': 2 }));
ok(ord.ok, 'bestellt ' + (ord.err || ''));
await E(() => { for (let i = 0; i < 240; i++) __cc.eco.update(.05).forEach(ev => ev.type === 'delivery' && __cc.stations.queueDelivery(ev.order)); });
const NQ = await E(async () => 2 * (await import('./js/data.js')).partsOf('kestrel').length + 9);   // Bausätze kommen als Einzelteile
ok(await E(n => __cc.stations.chuteQueue.length === n, NQ), 'Lieferung im Schacht (' + NQ + ' Stück, Bausätze als Einzelteile)');
await E(() => __cc.stations.releaseChute()); await W(4000);
const free = await E(() => __cc.items.byState('free').length); ok(free === NQ, 'Ware gefallen: ' + free);
await E(() => { const p = __cc.world.spots.spot_pad.p, c = __cc.camera; c.position.set(p.x + 4, 2.6, p.z + 3); c.lookAt(p); __cc.pause(true); }); await W(300); await shot('03-pile'); await E(() => __cc.pause(false));
const b = await E(async () => {
  const S = __cc.stations, b = S.benches[0], D = await import('./js/data.js');
  for (const pt of D.partsOf('kestrel')) S.addPart(b, __cc.items.byState('free').find(i => i.key === D.partKey('kestrel', pt)), true);   // ein Satz Einzelteile → Montage
  for (let i = 0; i < 8; i++) { S.stepKit(b); await new Promise(r => setTimeout(r, 450)); }
  return { mounted: !!b.mounted, key: b.mounted?.key };
});
ok(b.mounted, 'Bausatz montiert: ' + b.key);
const md = await E(() => { const S = __cc.stations, b = S.benches[0], m = __cc.items.byState('free').find(i => i.key === 'm:reddot'); const r = S.attachMod(b, m); if (r) { __cc.items.stash(m, 'gone'); __cc.items.map.delete(m.id); } return b.mounted.mods; });
ok(md.includes('reddot'), 'Rotpunkt angebaut');
await E(() => { const b = __cc.stations.benches[0], p = __cc.world.markWorld(b.st, 'm_vise').p; const c = __cc.camera; c.position.set(p.x, p.y + .6, p.z + 1.1); c.lookAt(p); __cc.pause(true); }); await W(300); await shot('04-bench'); await E(() => __cc.pause(false));
const sv = await E(() => { __cc.save('1'); const n = __cc.items.count(); __cc.load('1'); return [n, __cc.items.count()]; });
ok(sv[0] === sv[1], `Speichern/Laden: ${sv[0]} → ${sv[1]} Teile`);
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'SMOKE FAIL' : 'SMOKE OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
