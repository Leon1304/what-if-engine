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
const s1 = await E(async () => { __arrive({ 'a:a9': 39 }); await new Promise(r => setTimeout(r, 700)); const A = __cc; return { q: A.stations.chuteQueue.length, bulk: A.stations.chuteQueue.some(d => d.bulk), runs: A.bulk.runs.length }; });
ok(s1.q === 39 && !s1.bulk && !s1.runs, 'Bestellung unter 40 Stück: normal im Schacht ' + JSON.stringify(s1));
await E(() => { __cc.stations.chuteQueue = []; });
// 2) große Bestellung → Lieferwagen
const s2 = await E(async () => { __arrive({ 'a:a9': 22, 'a:a556': 8, 'k:kestrel': 4, 'k:brute': 2, 'm:reddot': 4, 'w:vexp9': 6 }); await new Promise(r => setTimeout(r, 700)); const A = __cc; return { q: A.stations.chuteQueue.length, runs: A.bulk.runs.length, keys: A.bulk.runs[0]?.keys.length }; });
ok(s2.runs === 1 && s2.q === 0 && s2.keys === 46, 'Großlieferung #1 per Lieferwagen (Bausatz = ein Teilesatz-Tablett) ' + JSON.stringify(s2));
await E(() => { __cc.timeScale = 1; }); await W(4500);
await E(() => __look([30, -18], [33, 1, -6])); await W(400); await snap('01-lieferwagen-faehrt-ein');
// Speichern/Laden während der Fahrt
const s3 = await E(() => { const A = __cc; A.save('3'); A.load('3'); A.ui.play(); A.pause(false); return { runs: A.bulk.runs.length }; });
ok(s3.runs === 1, 'Speichern/Laden: Lieferwagen ist weiter unterwegs');
await E(async () => { const A = __cc; A.timeScale = 3; while (A.bulk.runs.length && !A.bulk.runs[0].dropped) await new Promise(r => setTimeout(r, 100)); A.timeScale = 1; });
await W(800);
await E(() => __look([19.6, -15.2], [23.1, .4, -12.0])); await W(500); await snap('02-paletten-abgeladen');
const s4 = await E(() => { const A = __cc, pal = A.vehicles.pallets.filter(P => P.del), its = [...A.items.map.values()].filter(i => i.state === 'free' && i.pose.p.x > 19 && i.pose.p.z < -9);
  return { pallets: pal.length, items: its.length, onTop: its.every(i => { const THREE = A.camera.position.constructor; const c = i.K.center.clone().applyQuaternion(i.pose.q).add(i.pose.p); return c.y > .16; }), kits: its.filter(i => i.key.startsWith('k:')).length }; });
ok(s4.pallets >= 1 && s4.items === 46 && s4.onTop && s4.kits === 6, 'Ware liegt geordnet auf Lieferpaletten im Hof ' + JSON.stringify(s4));
// Liegt alles ruhig? (Leon 04.12.2026 „Ware auf der Palette verbuggt“): alle Teile aufwecken, Physik laufen lassen → nichts rutscht, fällt oder ragt über den Rand
const st0 = await E(() => { const A = __cc; window.__pal = [...A.items.map.values()].filter(i => i.state === 'free' && i.pose.p.x > 19 && i.pose.p.z < -9).map(i => ({ i, p: i.pose.p.clone(), q: i.pose.q.clone() }));
  for (const o of __pal) o.i.body?.wakeUp?.(true);
  const pals = A.vehicles.pallets.filter(P => P.del), THREE = { V: A.camera.position.constructor };
  let over = 0, maxTop = 0; for (const { i } of __pal) { i.mesh?.updateMatrixWorld?.(true);
    const c = i.K.center.clone().applyQuaternion(i.pose.q).add(i.pose.p), P = pals.reduce((b, P) => !b || P.obj.position.distanceTo(c) < b.obj.position.distanceTo(c) ? P : b, null);
    const loc = c.clone().sub(P.obj.position).applyQuaternion(P.obj.quaternion.clone().invert()), hs = i.K.size.clone().multiplyScalar(.5).applyQuaternion(i.pose.q.clone().premultiply(P.obj.quaternion.clone().invert()));
    if (Math.abs(loc.x) + Math.abs(hs.x) > .62 || Math.abs(loc.z) + Math.abs(hs.z) > .42) over++; maxTop = Math.max(maxTop, c.y + Math.abs(hs.y)); }
  return { n: __pal.length, over, maxTop: +maxTop.toFixed(2) }; });
await W(3500);
const st1 = await E(() => { const d = __pal.map(o => Math.hypot(o.i.pose.p.x - o.p.x, o.i.pose.p.z - o.p.z)), r = __pal.map(o => o.i.pose.q.angleTo(o.q));   // senkrechtes Nachsacken (~1 cm je Lage) ist normal
  return { moved: d.filter(x => x > .03).length, tilted: r.filter(x => x > .15).length, max: +Math.max(...d).toFixed(3), ground: __pal.filter(o => o.i.pose.p.y < .1).length }; });
ok(st0.n === 46 && !st0.over && st0.maxTop < 1.5, 'Paletten: nichts ragt über den Rand, Stapel ≤ 1,5 m ' + JSON.stringify(st0));
ok(!st1.moved && !st1.tilted && !st1.ground, 'Paletten: geweckte Ware bleibt liegen (nichts rutscht oder fällt) ' + JSON.stringify(st1));
await E(() => __look([19.6, -15.2], [23.1, .4, -12.0])); await W(300); await snap('02b-paletten-nach-physik');
await E(async () => { const A = __cc; A.timeScale = 3; while (A.bulk.runs.length) await new Promise(r => setTimeout(r, 100)); A.timeScale = 1; });
const s5 = await E(() => ({ van: !!__cc.bulk.van?.obj?.visible }));
ok(!s5.van, 'Lieferwagen wieder weg');
// 3) zweite Großlieferung → Sammellieferung im Schacht (ein Schwall)
const s6 = await E(async () => { __arrive({ 'a:a556': 44 }); await new Promise(r => setTimeout(r, 700)); const A = __cc; const q = A.stations.chuteQueue.length, bulk = A.stations.chuteQueue.every(d => d.bulk);
  const t0 = performance.now(); A.stations.releaseChute(); while (A.stations.chuteQueue.length && performance.now() - t0 < 10000) await new Promise(r => setTimeout(r, 50));
  return { q, bulk, sec: +((performance.now() - t0) / 1000).toFixed(1), runs: A.bulk.runs.length }; });
ok(s6.q === 44 && s6.bulk && s6.sec < 3 && !s6.runs, 'Großlieferung #2 als Sammellieferung im Schacht, fällt in einem Schwall ' + JSON.stringify(s6));
await W(1200); await E(() => { const A = __cc, d = A.world.markWorld(A.stations.chute, 'm_drop').p; __look([d.x + 3, d.z + 3], [d.x, .3, d.z]); }); await W(500); await snap('03-sammellieferung-schacht');
// 4) dritte → wieder Lieferwagen
// 4) dritte → wieder Lieferwagen: lose Waffen (nur auf dem Palettenboden oder auf der gleichen Waffe) + 60 kleine Munitionskisten (keine schmalen Türme)
await E(() => { for (const i of [...__cc.items.map.values()]) if (i.state === 'free' && i.pose.p.x > 17 && i.pose.p.z < -6) __cc.items.remove?.(i); });
const LONG = ['longshot', 'reaper', 'anvil', 'marksman', 'sabre', 'brute', 'coach', 'riot', 'kestrel', 'falcon'], cartG = { 'a:a9': 60 }; for (let i = 0; i < 30; i++) cartG['w:' + LONG[i % 10]] = (cartG['w:' + LONG[i % 10]] || 0) + 1;
const pal0 = await E(() => __cc.vehicles.pallets.filter(P => P.del).length);
const s7 = await E(async c => { __arrive(c); await new Promise(r => setTimeout(r, 700)); return __cc.bulk.runs.length; }, cartG);
ok(s7 === 1, 'Großlieferung #3 wieder per Lieferwagen');
await E(async () => { const A = __cc; A.timeScale = 3; while (A.bulk.runs.length && !A.bulk.runs[0].dropped) await new Promise(r => setTimeout(r, 100)); A.timeScale = 1; });
await W(500);
const g0 = await E(() => { const A = __cc; window.__pal = [...A.items.map.values()].filter(i => i.state === 'free' && i.pose.p.x > 17 && i.pose.p.z < -6).map(i => ({ i, p: i.pose.p.clone(), q: i.pose.q.clone() }));
  for (const o of __pal) o.i.body?.wakeUp?.(true); return { n: __pal.length, pallets: A.vehicles.pallets.filter(P => P.del).length }; });
await W(3500);
const g1 = await E(() => { const bad = __pal.filter(o => Math.hypot(o.i.pose.p.x - o.p.x, o.i.pose.p.z - o.p.z) > .04 || o.i.pose.q.angleTo(o.q) > (o.i.key.startsWith('w:') ? .3 : .15)).map(o => o.i.key);
  return { bad, ground: __pal.filter(o => o.i.pose.p.y < .1).length }; });
g0.pallets -= pal0;
ok(g0.n === 90 && g0.pallets <= 5 && !g1.bad.length && !g1.ground, 'Waffen + Munition: alles auf ≤ 5 Paletten, bleibt geweckt liegen ' + JSON.stringify({ ...g0, ...g1 }));
await E(() => __look([19.6, -15.2], [23.1, .4, -12.0])); await W(300); await snap('04-waffen-munition-paletten');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'BULK FAIL' : 'BULK OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
