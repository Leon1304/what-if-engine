// Versteckter Knopf hinter dem Büro-Schreibtisch: von vorn/von weitem nicht anvisierbar, von hinten mit Blick nach unten schon;
// Drücken → +100 000 $ (einmal je Sperrzeit), Logbuch „secret“, Bild der Nahansicht.
//   node crate/tools/secret-test.mjs [ausgabeordner]   → endet mit SECRET OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-secret'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); });
await W(800);
// Spieler an p stellen und auf den Knopf blicken (oder auf q)
const look = (p, q) => E(([p, q]) => { const A = __cc, V = A.camera.position.constructor, P = A.player;
  const b = q ? new V(...q) : A.secret.obj.getWorldPosition(new V()); P.spawn(new V(p[0], 0, p[2]), Math.atan2(-(b.x - p[0]), -(b.z - p[2])));
  P.update(0); const e = A.camera.getWorldPosition(new V()); P.pitch = Math.atan2(b.y - e.y, Math.hypot(b.x - e.x, b.z - e.z)); P.update(0); A.camera.updateMatrixWorld(true);
  const ia = A.interact; ia.aim(); return { hit: A.secret._hit(ia), title: ia.prompt().title }; }, [p, q]);
const b = await E(() => __cc.secret.obj.getWorldPosition(new (__cc.camera.position.constructor)()).toArray());
ok(Math.abs(b[2] - 7.23) < .05 && b[1] < .2, 'Knopf unten an der Rückseite des Schreibtischs: ' + b.map(v => v.toFixed(2)));
const front = await look([-13.4, 0, 10]); ok(!front.hit, 'von vorn (durch den Schreibtisch) nicht anvisierbar');
const far = await look([-13.4, 0, 3.2]); ok(!far.hit, 'von weiter als Armlänge nicht anvisierbar');
const back = await look([-13.4, 0, 6.2]); ok(back.hit && /button|Knopf/.test(back.title), 'von hinten, Blick nach unten: ' + back.title);
await W(300); await snap('01-hinter-dem-schreibtisch');
const r = await E(async () => { const A = __cc, m0 = A.eco.S.money; A.interact.use(); const m1 = A.eco.S.money; A.interact.use(); const m2 = A.eco.S.money;
  await new Promise(r => setTimeout(r, 900)); A.interact.aim(); A.interact.primary(); return { d1: m1 - m0, d2: m2 - m1, d3: A.eco.S.money - m2, log: A.eco.S.log.at(-1)?.why }; });
ok(r.d1 === 100000 && r.d2 === 0 && r.d3 === 100000 && r.log === 'secret', 'Drücken: +100 000 $, Sperre gegen Doppeldruck, auch per Linksklick ' + JSON.stringify(r));
await W(100); await snap('02-gedrueckt');
// Nahansicht
await E(() => { const A = __cc; document.getElementById('ui').style.visibility = 'hidden'; }); await look([-13.4, 0, 6.75]); await W(400); await snap('03-nah');
// nach Neuem Spiel/Laden weiter da (genau einmal)
await E(() => { __cc.save('3'); __cc.load('3'); __cc.newGame(); });
const n = await E(() => { let k = 0; __cc.scene.traverse(o => { if (o.name === 'secret_button') k++; }); return k; });
ok(n === 1, 'nach Laden/Neuem Spiel genau ein Knopf: ' + n);
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'SECRET FAIL' : 'SECRET OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
