// Waffen-Einzelteile: Bausatz kommt lose aus dem Schacht (Teile je Waffe aus dem Modell), alle Teile einer Waffe passen in eine Hand,
// an der Werkbank Teil für Teil auf die Ablage → vollständig = Montage, Teil zurücknehmen, Speichern/Laden mit halbem Satz,
// Monteur baut aus einem Satz vom Abladeplatz, Montageautomat nimmt Einzelteile, Nachbestellen zählt Sätze als Bausatz.
//   node crate/tools/parts-test.mjs [ausgabeordner]   → endet mit PARTS OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-parts'); fs.mkdirSync(out, { recursive: true });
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
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.money = 1e6; });
await W(500);
// 1) Bestellung eines Bausatzes → EIN Teilesatz-Tablett im Schacht (Leon 02.12.2026); lose Einzelteile gibt es nur noch aus alten Ständen
const q = await E(async () => { const A = __cc, D = await import('./js/data.js'); const r = A.order({ 'k:kestrel': 1 });
  A.eco.S.orders.forEach(o => o.at = A.eco.S.time + .1); await new Promise(r => setTimeout(r, 800));
  return { ok: r.ok, q: A.stations.chuteQueue.map(d => d.key), parts: D.partsOf('kestrel') }; });
ok(q.ok && q.q.length <= 1 && q.q.every(k => k === 'k:kestrel') && !q.q.some(k => k.startsWith('p:')) && q.parts.includes('receiver'), `Bausatz Kestrel → ein Tablett im Schacht (${q.q.join(', ')}), ${q.parts.length} Teile darin`);
await E(() => __cc.stations.releaseChute()); await W(6000);
const tray = await E(() => [...__cc.items.map.values()].filter(i => i.state === 'free' && i.key === 'k:kestrel').map(i => i.key));
ok(tray.length === 1, `Tablett aus dem Schacht gefallen (${tray.length})`);
// alter Stand: lose Teile liegen auf der Abladefläche (Tablett wird entfernt, die Teile kommen an seine Stelle)
const drop = await E(async () => { const A = __cc, D = await import('./js/data.js'), I = A.items; const t = [...I.map.values()].find(i => i.state === 'free' && i.key === 'k:kestrel'); const at = t.pose.p.clone(); I.remove(t);
  D.partsOf('kestrel').forEach((pt, i) => { const it = I.create(D.partKey('kestrel', pt)); I.free(it, at.clone().add(new at.constructor((i % 4) * .3 - .45, .3 + Math.floor(i / 4) * .2, 0)), it.pose.q); });
  await new Promise(r => setTimeout(r, 1500)); return [...I.map.values()].filter(i => i.state === 'free' && i.key.startsWith('p:kestrel.')).map(i => i.key); });
ok(drop.length === q.parts.length, `alter Stand: ${drop.length} lose Teile auf der Abladefläche`);
// Bild: Teile auf der Abladefläche
await E(() => { const A = __cc, V = A.camera.position.constructor, its = [...A.items.map.values()].filter(i => i.key.startsWith('p:')); const c = its.reduce((s, i) => s.add(i.pose.p), new V()).multiplyScalar(1 / its.length);
  A.player.spawn(new V(c.x + 1.6, 0, c.z + 1.6), Math.atan2(-(-1.6), -(-1.6))); A.player.update(0); A.player.pitch = -.75; document.getElementById('ui').style.visibility = 'hidden'; });
await W(900); await snap('01-teile-aus-dem-schacht'); await E(() => document.getElementById('ui').style.visibility = '');
// 2) alle Teile auf einen Stapel (eine Art)
const h = await E(() => { const A = __cc, I = A.interact; for (const it of [...A.items.map.values()].filter(i => i.state === 'free' && i.key.startsWith('p:kestrel.'))) I.take(it); return { R: I.hand.length, L: 0, name: document.querySelector('.h-hand')?.textContent }; });
ok(h.R === q.parts.length && h.L === 0, 'alle Teile der Kestrel in einer Hand ' + JSON.stringify(h));
// 3) an der Werkbank einlegen (bis auf eins), Bild, ein Teil zurücknehmen, Speichern/Laden
const b1 = await E(() => { const A = __cc, I = A.interact, S = A.stations, b = S.benches[0], V = A.camera.position.constructor;
  const tray = A.world.markWorld(b.st, 'm_tray').p, fwd = new V(0, 0, 1).applyQuaternion(b.st.obj.quaternion); const from = tray.clone().addScaledVector(fwd, 1.3); from.y = 0;
  A.player.spawn(from, Math.atan2(-(tray.x - from.x), -(tray.z - from.z))); A.player.update(0); const c = A.camera.getWorldPosition(new V()); A.player.pitch = Math.atan2(tray.y - c.y, Math.hypot(tray.x - c.x, tray.z - c.z)); A.player.update(0); I.aim();
  const n = I.hand.length; for (let i = 0; i < n - 1; i++) I.secondary();
  return { onTray: b.parts?.have.length, inHand: I.hand.length, asm: !!b.asm, prompt: I.prompt().sub, bench: !!I.benchFor() }; });
ok(b1.bench && b1.onTray === q.parts.length - 1 && b1.inHand === 1 && !b1.asm && /fehlt|missing/i.test(b1.prompt || ''), 'Teile auf der Ablage, eins fehlt noch – Hinweis zeigt es ' + JSON.stringify(b1));
await W(600); await snap('02-teile-auf-der-werkbank');
const b2 = await E(() => { const A = __cc, I = A.interact, b = A.stations.benches[0]; I.aim(); I.primary(); return { onTray: b.parts?.have.length, inHand: I.hand.length }; });
ok(b2.onTray === q.parts.length - 2 && b2.inHand === 2, 'LMB nimmt das letzte Teil zurück in die Hand ' + JSON.stringify(b2));
const b3 = await E(() => { const A = __cc; A.save('3'); A.load('3'); A.ui.play(); A.pause(false); const b = A.stations.benches[0]; return { onTray: b.parts?.have.length, inHand: A.interact.handCount(), vis: !!b.parts?.grp }; });
ok(b3.onTray === q.parts.length - 2 && b3.inHand === 2 && b3.vis, 'Speichern/Laden: halber Satz liegt weiter auf der Ablage ' + JSON.stringify(b3));
const b4 = await E(async () => { const A = __cc, I = A.interact, S = A.stations, b = S.benches[0]; I.aim(); I.secondary(); I.aim(); I.secondary();
  const started = !!b.asm; for (let i = 0; i < 12 && b.asm; i++) { S.stepKit(b); await new Promise(r => setTimeout(r, 450)); } await new Promise(r => setTimeout(r, 800));
  return { started, done: !b.asm, hung: S.hung(b).map(i => i.key) }; });
ok(b4.started && b4.done && b4.hung.includes('w:kestrel'), 'letztes Teil → Montage startet, mit E fertig montiert, Waffe hängt an der Lochwand ' + JSON.stringify(b4));
// 4) Nachbestellen zählt vollständige Sätze als Bausatz
const st = await E(async () => { const A = __cc, D = { V: A.camera.position.constructor }, Q = new (A.camera.quaternion.constructor)();
  for (const pt of (await import('./js/data.js')).partsOf('vexp9')) A.items.free(A.items.create('p:vexp9.' + pt), new D.V(-3, .4, 0), Q);
  A.eco.S.upgrades.sw_reorder = true; return A.automation._stockAll()['k:vexp9'] || 0; });
ok(st === 1, 'Lagerzählung: ein vollständiger Vex-Satz zählt als 1 Bausatz (Nachbestellen) ' + st);
// 5) Monteur baut aus einem Satz vom Abladeplatz (ohne offenen Auftrag: Regel „nur für Aufträge“ aus, sonst lässt er die Teile liegen – staff-test)
const f = await E(async () => { const A = __cc, V = A.camera.position.constructor, Q = new (A.camera.quaternion.constructor)(), pad = A.world.spots.spot_pad;
  for (const it of [...A.items.map.values()]) if (it.key.startsWith('p:')) A.items.remove(it);
  for (const pt of (await import('./js/data.js')).partsOf('vexp9')) A.items.free(A.items.create('p:vexp9.' + pt), pad.p.clone().add(new V(Math.random() * .6, .5, Math.random() * .6)), Q);
  A.eco.S.xp = 1e6; for (const u of ['z_workshop']) A.buyUpgrade(u); A.eco.setRule('fitter', { orders: false }); A.eco.hire('fitter'); A.timeScale = 4;
  const t0 = performance.now(); while (performance.now() - t0 < 60000) { await new Promise(r => setTimeout(r, 500)); if ([...A.items.map.values()].some(i => i.key === 'w:vexp9')) break; }
  A.timeScale = 1; A.eco.fire('fitter'); A.eco.setRule('fitter', { orders: true });
  return { built: [...A.items.map.values()].some(i => i.key === 'w:vexp9'), left: [...A.items.map.values()].filter(i => i.key.startsWith('p:vexp9')).length }; });
ok(f.built && f.left === 0, 'Monteur holt den Teilesatz vom Abladeplatz und montiert die Vex P9 ' + JSON.stringify(f));
// 6) Montageautomat: Einzelteile per Hand in den Trichter → Waffe
const m = await E(async () => { const A = __cc, V = A.camera.position.constructor, Q = new (A.camera.quaternion.constructor)(); A.buyUpgrade('assembler'); A.refresh();
  await new Promise(r => setTimeout(r, 600)); const M = A.automation.asm; if (!M) return { asm: false };
  for (const pt of (await import('./js/data.js')).partsOf('duke45')) { const it = A.items.create('p:duke45.' + pt); A.items.stash(it, 'machine'); M.queue.push(it); }
  const has = () => [...A.items.map.values()].some(i => i.key === 'w:duke45');
  A.timeScale = 4; const t0 = performance.now(); while (performance.now() - t0 < 30000 && !M.cur) await new Promise(r => setTimeout(r, 100));
  const cur = !!M.cur?.set; while (performance.now() - t0 < 30000 && !has()) await new Promise(r => setTimeout(r, 200)); A.timeScale = 1;
  return { asm: true, cur, built: has(), queue: M.queue.length, partsLeft: [...A.items.map.values()].filter(i => i.key.startsWith('p:duke45')).length }; });
ok(m.asm && m.cur && m.built && m.queue === 0 && m.partsLeft === 0, 'Montageautomat montiert aus einem Teilesatz ' + JSON.stringify(m));
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'PARTS FAIL' : 'PARTS OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
