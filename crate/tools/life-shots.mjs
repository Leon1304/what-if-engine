// Bilder + Prüfungen „Leben draußen“ und „Laptop im Bild“: Laptop auf dem Büro-Bildschirm (Anflug, angedockt, Klick auf Reiter, Rückfahrt),
// Klemmbrett (offener Auftrag, Stempel BEZAHLT), Tauben im Hof (am Boden, auffliegend), Verkehr Tag/Nacht, Passanten, Wind (zwei Zeitpunkte),
// Ausweichen: Lkw kreuzt → Autos halten vor der Haltelinie; Razzia → Autos fahren rechts ran.
//   node crate/tools/life-shots.mjs [ausgabeordner]   → Bilder nach work/crate-life/, endet mit LIFE OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'work/crate-life'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')); });
page.on('console', m => { if ((m.type() === 'error' || /GL_INVALID/.test(m.text())) && !/404|fonts|fehlt/.test(m.text())) { fails++; console.log('  console: ' + m.text().slice(0, 300)); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const until = (f, ms = 20000) => page.waitForFunction(f, null, { timeout: ms }).then(() => true, () => false);   // auf Zustand warten (langsame Rechner)
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => document.fonts.ready);

// ---------- Laptop im Bild ----------
await E(() => { const A = __cc; A.settings.intro = false; A.settings.laptop3d = true; A.newGame(); A.ui.play(); A.pause(false); A.light.setTime(.55);
  A.eco.S.money = 25000; A.acceptOffer(A.eco.offers()[0].id);
  // vor den Schreibtisch stellen (2,2 m), Blick auf den Bildschirm
  const st = A.stations.desk, m = A.world.markWorld(st, 'm_screen'), p = m.p.clone().add({ x: .3, y: 0, z: 2.2 }); p.y = 0;
  A.player.spawn(p, Math.atan2(-(m.p.x - p.x), -(m.p.z - p.z)));
  window.__ev = []; A.on((n, d) => { if (n === 'laptop') __ev.push(d); }); });
await W(500);
await E(() => __cc.ui.openLaptop());
await W(380); await snap('laptop-fly-in');
await W(900); await snap('laptop-docked');
const st3 = await E(() => ({ st: __cc.laptop3d.st, d3: __cc.laptop3d.active, ev: __ev[0], inWrap: !!document.querySelector('#lt3d #laptop'), fov: __cc.camera.fov }));
ok(st3.st === 'on' && st3.d3 && st3.inWrap, `Laptop angedockt (${st3.st}, DOM im CSS3D: ${st3.inWrap})`);
ok(st3.ev?.open === true && st3.ev?.d3 === true, 'Ereignis laptop {open: true, d3: true}');
await page.click('[data-act=tab][data-tab=shop]'); await W(500);
ok(await E(() => __cc.ui.tab === 'shop'), 'Klick auf Reiter „Einkauf“ im 3D-Bildschirm wirkt');
await snap('laptop-docked-shop');
await page.click('[data-act=tab][data-tab=contracts]'); await W(300);
await E(() => __cc.ui.closeLaptop()); await W(300); await snap('laptop-fly-out');
await until(() => __cc.laptop3d.st === 'off');
const back = await E(() => ({ st: __cc.laptop3d.st, mode: __cc.ui.mode, fov: __cc.camera.fov, set: __cc.settings.fov, hidden: document.getElementById('laptop').hidden, inUi: document.getElementById('laptop').parentNode.id, en: __cc.player.enabled, ev: __ev[__ev.length - 1] }));
ok(back.st === 'off' && back.mode === 'play' && back.hidden && back.inUi === 'ui' && Math.abs(back.fov - back.set) < .01 && back.en, `zurückgefahren (${JSON.stringify(back)})`);
ok(back.ev?.open === false, 'Ereignis laptop {open: false}');
// weit weg: Abblende statt Fahrt
await E(() => { const A = __cc, sp = A.world.spawnPose(); A.player.spawn(sp.p, sp.yaw); }); await W(300);
await E(() => __cc.ui.openLaptop()); await until(() => __cc.laptop3d.st === 'on');
ok(await E(() => __cc.laptop3d.st === 'on' && __cc.laptop3d.far), 'aus der Ferne: Abblende, dann angedockt');
await E(() => __cc.ui.closeLaptop()); await until(() => __cc.laptop3d.st === 'off');
ok(await E(() => __cc.laptop3d.st === 'off' && __cc.camera.position.distanceTo(__cc.player.pos) < 2.5), 'aus der Ferne: zurück beim Spieler');
// flach bei niedriger Qualität
await E(() => { __cc.settings.quality = 'low'; delete __cc.settings.laptop3d; __cc.applySettings(); __cc.ui.openLaptop(); }); await W(400);
ok(await E(() => !__cc.laptop3d.active && !document.getElementById('laptop').hidden), 'niedrig: flacher Laptop');
await E(() => { __cc.ui.closeLaptop(); __cc.settings.quality = 'high'; __cc.settings.laptop3d = true; __cc.applySettings(); }); await W(300);

// ---------- Klemmbrett ----------
await E(() => { const A = __cc, b = A.stations.benches[0].st, p = b.obj.localToWorld(b.obj.position.clone().set(0, 1.47, .55)); window.__cam = (eye, at) => { A.player.enabled = false; A.player.sync = () => {}; A.camera.position.set(...eye); A.camera.lookAt(...at); };
  const c = A.clipboard.grp.getWorldPosition(p.clone()); window.__clip = c.toArray(); document.getElementById('ui').style.visibility = 'hidden'; A.light.setTime(.5); });
const cp = await E(() => __clip);
await E(c => __cam([c[0] - .25, c[1] + .05, c[2] - .75], c), cp); await W(900); await snap('clipboard');
await E(() => { const A = __cc, c = A.eco.contracts()[0]; A.events('paid', { contracts: [JSON.parse(JSON.stringify(c))], pay: c.pay }); }); await W(900);
await snap('clipboard-paid');
ok(await E(() => !!__cc.clipboard.paid && __cc.clipboard.grp.parent === __cc.stations.benches[0].st.obj), 'Klemmbrett an der Werkbank, Stempel nach Bezahlung');

// ---------- Tauben im Hof ----------
await E(() => { __cc.light.setTime(.45); }); await W(2500);
const dv = await E(() => __cc.outdoor.state());
ok(dv.ground > 10 && dv.perches > 3, `Hof vermessen: ${dv.ground} Bodenplätze, ${dv.perches} Sitzplätze`);
const c0 = await E(() => __cc.outdoor.center?.toArray());
if (c0) {
  await E(c => __cam([c[0] + 2.6, 1.1, c[2] + 2.2], [c[0], .15, c[2]]), c0); await W(1500); await snap('doves-ground');
  await E(c => { __cc.outdoor.scareAt({ x: c[0], y: 0, z: c[2] }, 20); }, c0); await W(220); await snap('doves-takeoff');
  await W(2600);
  const fl = await E(() => __cc.outdoor.state().doves.map(d => d.st));
  ok(fl.filter(s => s === 'perch' || s === 'fly').length >= 3, 'Tauben fliegen auf (' + fl.join(',') + ')');
  const pp = await E(() => { const d = __cc.outdoor.doves.find(d => d.st === 'perch'); return d ? d.g.position.toArray() : null; });
  if (pp) { await E(p => __cam([p[0] + 1.6, p[1] + .7, p[2] + 1.6], p), pp); await W(500); await snap('doves-perch'); }
}

// ---------- Verkehr ----------
await E(() => { const O = __cc.outdoor; for (const c of O.cars) O._park(c); O.carT = 999; O.spawnCar('v_sedan', 0, -2); O.spawnCar('v_van', 1, 18); O.spawnCar('v_pickup', 1, 45); O.spawnCar('v_hatch', 0, -30); __cc.light.setTime(.45); });
await E(() => __cam([43.4, 1.65, 16], [47.5, 1, -2])); await W(600); await snap('traffic-day');
await E(() => { const O = __cc.outdoor; for (const c of O.cars) O._park(c); O.spawnCar('v_sedan', 0, -22); O.spawnCar('v_hatch', 1, 30); O.spawnCar('v_pickup', 0, -55); __cc.light.setTime(1); });
await E(() => __cam([43.4, 1.65, 16], [47.5, 1, -2])); await W(1400); await snap('traffic-night');
const nk = await E(() => __cc.outdoor.dark());
ok(nk > .5, 'abends: Scheinwerfer an (dunkel ' + nk.toFixed(2) + ')');
// Lkw kreuzt → Autos halten an der Haltelinie
await E(() => { const O = __cc.outdoor; for (const c of O.cars) O._park(c); O.crossing = () => true; O.spawnCar('v_sedan', 0, -60); O.spawnCar('v_hatch', 1, 60); __cc.light.setTime(.45); });
await until(() => { const c = __cc.outdoor.state().cars; return c.length === 2 && c.every(c => c.v < .3); }, 40000);
const xs = await E(() => __cc.outdoor.state());
ok(xs.cars.length === 2 && xs.cars.every(c => Math.abs(c.z) >= 11.5 && c.v < .3), 'Lkw kreuzt: Autos warten vor der Einmündung ' + JSON.stringify(xs.cars));
await E(() => __cam([44, 3.2, -24], [48, 0, -6])); await W(300); await snap('traffic-yield');
await E(() => { delete __cc.outdoor.crossing; }); await W(2500);
ok(await E(() => __cc.outdoor.state().cars.some(c => c.v > 2)), 'Einmündung frei: Autos fahren weiter');
// Razzia → rechts ran
await E(() => { const O = __cc.outdoor; for (const c of O.cars) O._park(c); O.spawnCar('v_sedan', 0, -70); O.spawnCar('v_van', 1, 30); O.policeMoving = () => true; });
await until(() => __cc.outdoor.state().cars.every(c => c.v < .3), 30000); await W(1500);
const pr = await E(() => __cc.outdoor.state());
ok(pr.cars.every(c => c.v < .3) && pr.cars.some(c => Math.abs(c.x - 46.4) > 1.5 || Math.abs(c.x - 50.1) > 1), 'Streifenwagen: Autos halten rechts ' + JSON.stringify(pr.cars));
await E(() => { delete __cc.outdoor.policeMoving; });

// ---------- Passanten ----------
await E(() => { const O = __cc.outdoor; for (const w of O.walkers) {} O.spawnWalker(-6, 0); O.spawnWalker(10, 1); O.walkT = 999; });
await E(() => __cam([49.5, 1.6, -9], [53.3, 1, 2])); await W(1600); await snap('walkers');
const wk = await E(() => __cc.outdoor.state().walkers);
ok(wk.length >= 2 && wk.every(w => w.x > 52 && w.x < 54.5), 'Passanten auf dem Gehweg ' + JSON.stringify(wk));

// ---------- Wind ----------
const tree = await E(() => { let best = null; __cc.scene.traverse(o => { if (o.isMesh && /^hall_leaf_a$/.test(o.material?.name || '')) best = o; }); return best ? best.material.userData.wind ? 'wind' : 'kein' : 'fehlt'; });
ok(tree === 'wind', 'Bäume mit Wind-Material: ' + tree);
await E(() => __cam([30, 3, -12], [24, 4, -24])); await E(() => { __cc.outdoor.t = 10; }); await W(250); await snap('wind-a');
await E(() => { __cc.outdoor.t = 11.3; }); await W(250); await snap('wind-b');

// ---------- Bildrate (Hof mit Verkehr, Tauben) ----------
const fps = await E(async () => { __cam([33, 2, -9], [46, 1, 4]); __cc.outdoor.carT = 0; let n = 0; const t0 = performance.now(); await new Promise(r => { const f = () => { n++; if (performance.now() - t0 < 4000) requestAnimationFrame(f); else r(); }; requestAnimationFrame(f); }); return Math.round(n / ((performance.now() - t0) / 1000)); });
console.log('fps Hof: ' + fps);
console.log(fails ? `LIFE FAIL (${fails})` : 'LIFE OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
