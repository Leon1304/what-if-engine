// Versteckter Knopf unter der Tischplatte des Büro-Schreibtischs: im Stehen von nirgends anvisierbar, nur kniend (C halten) schräg von vorn;
// Drücken → +100 000 $ (einmal je Sperrzeit) und Erfahrung (500 beim ersten Fund), Logbuch „secret“, Bild der Nahansicht.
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
// Spieler an p (Schreibtisch-lokal) stellen, Augenhöhe eye, auf den Knopf blicken
const look = (p, eye = 1.62) => E(([p, eye]) => { const A = __cc, V = A.camera.position.constructor, P = A.player, desk = A.stations.desk.obj;
  const w = desk.localToWorld(new V(...p)), b = A.secret._pose().c; P.spawn(new V(w.x, 0, w.z), 0); P.eye = eye;
  P.yaw = Math.atan2(-(b.x - w.x), -(b.z - w.z)); P.pitch = Math.atan2(b.y - eye, Math.hypot(b.x - w.x, b.z - w.z)); P.sync(0); A.camera.updateMatrixWorld(true);
  const ia = A.interact; ia.aim(); return { hit: A.secret._hit(ia), title: ia.prompt().title }; }, [p, eye]);
const b = await E(() => { const A = __cc, V = A.camera.position.constructor, c = A.secret._pose().c, desk = A.stations.desk.obj; return { w: c.toArray(), l: desk.worldToLocal(c.clone()).toArray() }; });
ok(b.l[1] > .6 && b.l[1] < .72, 'Knopf unter der Tischplatte (Höhe ' + b.l[1].toFixed(2) + ' m im Tisch, Welt ' + b.w.map(v => v.toFixed(2)) + ')');
// im Stehen: von vorn, von hinten, von der Seite, von weit weg nicht anvisierbar
const stand = [];
for (const p of [[-.45, 0, 1.0], [-.45, 0, -.9], [.9, 0, .2], [-1.6, 0, .4], [-.45, 0, 3.0], [-.2, 0, .75]]) stand.push((await look(p)).hit);
ok(stand.every(h => !h), 'im Stehen von vorn/hinten/seitlich/weit nicht anvisierbar ' + JSON.stringify(stand));
// kniend (C halten) schräg von vorn: anvisierbar
await E(async () => { __cc.player.keys.KeyC = true; await new Promise(r => setTimeout(r, 900)); });
const eye = await E(() => __cc.player.eye);
const kn = await look([-.6, 0, 1.35], eye);
ok(eye < .7 && kn.hit && /button|Knopf/.test(kn.title), `kniend (Augenhöhe ${eye.toFixed(2)} m) sichtbar: ` + kn.title);
await W(300); await snap('01-kniend-unter-dem-tisch');
const r = await E(async () => { const A = __cc, m0 = A.eco.S.money, x0 = A.eco.S.xp; A.interact.use(); const m1 = A.eco.S.money, x1 = A.eco.S.xp; A.interact.use(); const m2 = A.eco.S.money;
  await new Promise(r => setTimeout(r, 900)); A.interact.aim(); A.interact.primary(); return { d1: m1 - m0, xp: x1 - x0, d2: m2 - m1, d3: A.eco.S.money - m2, xp2: A.eco.S.xp - x1, log: A.eco.S.log.at(-1)?.why, btn: A.eco.S.vault?.btn }; });
ok(r.d1 === 100000 && r.d2 === 0 && r.d3 === 100000 && r.log === 'secret', 'Drücken: +100 000 $, Sperre gegen Doppeldruck, auch per Linksklick ' + JSON.stringify(r));
ok(r.xp === 500 && r.xp2 === 0 && r.btn, 'Erfahrung: +500 EP beim ersten Fund, danach nicht gleich wieder');
await W(100); await snap('02-gedrueckt');
// Nahansicht
await E(() => { document.getElementById('ui').style.visibility = 'hidden'; }); await look([-.5, 0, .85], eye); await W(400); await snap('03-nah');
await E(() => { document.getElementById('ui').style.visibility = ''; __cc.player.keys.KeyC = false; }); await W(700);
ok(await E(() => __cc.player.eye) > 1.55, 'C losgelassen: wieder Stehhöhe');
// nach Neuem Spiel/Laden weiter da (genau einmal)
await E(() => { __cc.save('3'); __cc.load('3'); __cc.newGame(); });
const n = await E(() => { let k = 0; __cc.scene.traverse(o => { if (o.name === 'secret_button') k++; }); return k; });
ok(n === 1, 'nach Laden/Neuem Spiel genau ein Knopf: ' + n);
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'SECRET FAIL' : 'SECRET OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
