// Auftragskiste und Lkw: nicht unter die Pritsche abstellbar, auf der Pritsche schon; Kiste, die trotzdem unter/im Lkw steckt, wird daneben gestellt.
//   node crate/tools/case-truck-test.mjs   → endet mit CASETRUCK OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1100, height: 700 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99;
  const off = A.eco.offers()[0]; const r = A.acceptOffer(off.id); const C = A.cases.ofContract(r.contract.id); C.sealed = true; C.want = 0; A.cases._rebody(C); window.__C = C;
  const V = A.camera.position.constructor, T = A.stations.trucks[0]; window.__T = T;
  // Hilfen: Kiste nehmen, auf einen Weltpunkt zielen (Spieler steht bei from)
  window.__carry = () => { const ia = A.interact; if (ia.carry) return true; if (!A.cases.pick(C)) return false; ia.carry = C; A.camera.add(C.obj); C.obj.position.set(0, -.72, -1.05); C.obj.quaternion.identity(); return true; };
  window.__aim = (from, at) => { const P = A.player; P.spawn(new V(from.x, 0, from.z), Math.atan2(-(at.x - from.x), -(at.z - from.z))); P.update(0); const c = A.camera.getWorldPosition(new V());
    P.pitch = Math.atan2(at.y - c.y, Math.hypot(at.x - c.x, at.z - c.z)); P.update(0); A.camera.updateMatrixWorld(true); return A.interact.aim(); };
  window.__bed = (lx, ly, lz) => { const bb = A.stations.bedBox(T), c = bb.getCenter(new V()); return new V(c.x + lx, ly, c.z + lz).applyMatrix4(T.obj.matrixWorld); };
});
await W(800);
// 1) Platzprüfung direkt: unter der Pritsche nein, auf der Pritsche ja, freier Boden ja
const f = await E(() => { const A = __cc, T = __T, bb = A.stations.bedBox(T), V = A.camera.position.constructor, q = T.obj.quaternion.clone();
  const under = __bed(0, .02, 0), on = __bed(-.2, 0, 0); on.y = T.obj.localToWorld(new V(0, bb.min.y + .3 + .02, 0)).y;
  return { under: A.cases.fits(under, q), on: A.cases.fits(on, q), floor: A.cases.fits(new V(-2, .02, -4), q) }; });
ok(!f.under && f.on && f.floor, 'Platzprüfung: unter Pritsche nein, auf Pritsche ja, Hallenboden ja ' + JSON.stringify(f));
// 1b) dicht neben dem Lkw, Blick über die Pritsche hinweg (kein Bodenziel) → Ersatzplatz 1,3 m voraus läge unter dem Lkw → abgelehnt
const r1 = await E(() => { const A = __cc, T = __T, V = A.camera.position.constructor, bb = A.stations.bedBox(T); __carry();
  const lat = new V(0, 0, 1).applyQuaternion(T.obj.quaternion), half = (bb.max.z - bb.min.z) / 2 - .55;
  const edge = __bed(0, 0, half); const from = edge.clone().addScaledVector(lat, .55); from.y = 0;
  const across = __bed(0, 3.5, -half); __aim(from, across); A.interact.placeCase(); return { still: !!A.interact.carry, d: +from.distanceTo(__bed(0, 0, 0).setY(0)).toFixed(2) }; });
ok(r1.still, 'dicht am Lkw ohne Bodenziel → nicht unter den Lkw gestellt, Kiste bleibt in der Hand ' + JSON.stringify(r1));
// 2) Auf die Pritsche → klappt
const r2 = await E(async () => { const A = __cc, T = __T, V = A.camera.position.constructor, bb = A.stations.bedBox(T); __carry();
  const top = __bed(0, 0, 0); const lat = new V(0, 0, 1).applyQuaternion(T.obj.quaternion); const back = new V(-1, 0, 0).applyQuaternion(T.obj.quaternion);
  // hinter dem Lkw stehen, auf die Pritschenmitte zielen
  const bedY = (bb.min.y + .3); const aimAt = __bed(-.2, 0, 0); aimAt.y = T.obj.localToWorld(new V(0, bedY, 0)).y;
  const from = __bed((bb.min.x - bb.max.x) / 2 - 1.2, 0, 0); from.y = 0;
  __aim(from, aimAt); A.interact.placeCase(); await new Promise(r => setTimeout(r, 1500));
  return { placed: !A.interact.carry, onBed: A.stations.casesOnBed(T).includes(__C) }; });
ok(r2.placed && r2.onBed, 'Kiste auf die Pritsche → steht auf dem Lkw ' + JSON.stringify(r2));
// 3) Kiste unter die Pritsche gezwungen (überfahren/durchgerutscht) → wird daneben gestellt
const r3 = await E(async () => { const A = __cc, T = __T, C = __C; if (A.interact.carry) { A.interact.placeCase(); }
  const q = T.obj.quaternion.clone(), p = __bed(0, .02, 0); A.cases.drop(C, p, q); await new Promise(r => setTimeout(r, 2200));
  const V = A.camera.position.constructor, o = C.obj.position.clone(); o.y += 1;
  const roof = A.phys.ray(o, new V(0, 1, 0), 1.5); return { moved: C.obj.position.distanceTo(p) > .8, under: roof?.owner?.type === 'truck', y: +C.obj.position.y.toFixed(2) }; });
ok(r3.moved && !r3.under && r3.y > -.1 && r3.y < .5, 'Kiste unter dem Lkw → neben den Lkw gestellt ' + JSON.stringify(r3));
// 4) normaler Hallenboden → abstellen klappt weiter
const r4 = await E(() => { const A = __cc, V = A.camera.position.constructor; __carry(); __aim(new V(-2, 0, -2), new V(-2, 0, -4)); A.interact.placeCase(); return { placed: !A.interact.carry }; });
ok(r4.placed, 'Kiste auf freien Hallenboden → abgestellt');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'CASETRUCK FAIL' : 'CASETRUCK OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
