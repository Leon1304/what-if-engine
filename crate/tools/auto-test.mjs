// Automatisierung im headless Chromium: Ausbauten kaufen, Etiketten setzen, Bestellung → Schacht → Band → Sortierer → Fächer,
// Bausätze → Montageautomat → Mod-Roboter, Auftrag → Packroboter → Kiste versiegelt → Verladeband → Lkw → automatisch losgeschickt → bezahlt.
// Mengenbilanz nach jedem Abschnitt (kein Teil verloren/doppelt), Speichern/Laden mitten im Betrieb. Bilder nach work/crate-auto/.
//   node crate/tools/auto-test.mjs [ausgabeordner]   → endet mit AUTO OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-auto'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 6).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async (n, cam) => {
  if (cam) await E(c => { const k = __cc.camera; __cc.pause(true); __cc.player.update?.(0); k.position.set(...c.p); k.lookAt(...c.t); }, cam);
  await W(250); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png'));
  if (cam) await E(() => __cc.pause(false));
};
// Warten (Spielzeit läuft im Browser), bis cond() wahr ist
const until = async (cond, sec, arg) => { try { await page.waitForFunction(cond, arg, { timeout: sec * 1000, polling: 200 }); return true; } catch { return false; } };

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
ok(await E(() => window.__cc.automation && !__cc.missing?.has?.('auto')), 'Modul automation geladen');
const bought = await E(() => {
  __cc.newGame(); __cc.ui.tut?.skip?.(); __cc.ui.play?.(); __cc.pause(false);
  const S = __cc.eco.S; S.money = 2e6; S.xp = 20000; const bad = [];
  for (const u of ['z_racks', 'rack3', 'rack4', 'z_workshop', 'z_dock2', 'pack2', 'truck2', 'z_dock3', 'pack3', 'truck3', 'driver', 'air', 'belt', 'sorter', 'assembler', 'modbot', 'packbot', 'loader', 'sw_dispatch', 'sw_reorder', 'sw_accept']) { const r = __cc.buyUpgrade(u); if (!r.ok) bad.push(u + ':' + r.err); }
  __cc.player.spawn(new __cc.camera.position.constructor(-2, 0, 2), 0);
  return bad;
});
ok(!bought.length, 'Ausbauten gekauft ' + bought.join(' '));
await W(2500);
// Gesamtmenge: Teile (+ Mods) in der Welt, in Automaten, in Händen und in versiegelten Kisten
// Einzelteile zählen anteilig (ein Satz = 1 Bausatz), damit die Bilanz beim Montieren aufgeht
await E(async () => { const D = await import('./js/data.js'); window.__u = k => k.startsWith('p:') ? 1 / D.partsOf(k.slice(2).split('.')[0]).length : 1; window.__NP = 1; });   // Bausatz = ein Teilesatz-Tablett (seit 02.12.2026; lose Teile nur aus alten Ständen)
const NP = await E(() => __NP), R3 = x => Math.round(x * 1000) / 1000;
const UNITS = () => E(() => {
  let n = 0; const add = (it) => { n += __u(it.key) + (it.mods?.length || 0); };
  for (const it of __cc.items.map.values()) if (it.state !== 'gone') add(it);
  for (const C of __cc.cases.all()) if (C.sealed) for (const c of C.contents) add(c);
  return Math.round((n + __cc.stations.chuteQueue.reduce((s, d) => s + __u(d.key) + (d.mods?.length || 0), 0)) * 1000) / 1000;
});

await shot('a01-belt', { p: [-8, 3.6, -.5], t: [-11.5, .8, -5] });
await shot('a02-dock', { p: [9, 3.4, -.5], t: [14, .6, 3] });
await shot('a03-workshop', { p: [5, 3, 3.5], t: [8.5, .8, 9] });
await shot('a04-server', { p: [-12, 2.2, 4], t: [-15.4, 1, 6.1] });

// ---------- 1. Etiketten, Auftrag, Bestellung → Schacht → Band → Sortierer ----------
const labels = await E(() => {
  const Z = __cc.zones; for (const s of Z.slots()) if (s.label) Z.labelSlot(s.id, null);   // Start-Etiketten weg, Test setzt eigene
  const L = { 'rack_1:slot_0_0': 'a:a9', 'rack_1:slot_0_1': 'a:a762', 'rack_1:slot_1_0': 'm:reddot', 'rack_1:slot_1_1': 'w:vexp9', 'rack_2:slot_0_0': 'a:a556' };
  for (const [id, k] of Object.entries(L)) Z.labelSlot(id, k);
  return Z.slots().filter(s => s.label).length;
});
ok(labels === 5, 'Etiketten gesetzt: ' + labels);
const U0 = await UNITS();
const acc = await E(() => { const o = __cc.eco.offers().find(o => o.tutorial) || __cc.eco.offers()[0]; return __cc.acceptOffer(o.id); });
ok(acc.ok, 'Auftrag angenommen (Packplatz ' + acc.contract?.station + ')');
await E(() => { __cc.eco.setRule('autoDispatch', { on: true, wait: 4 }); __cc.automation.speed = 3; });
const ord = await E(() => __cc.order({ 'k:kestrel': 2, 'w:vexp9': 2, 'a:a9': 4, 'a:a762': 2, 'm:reddot': 2 }));
ok(ord.ok, 'bestellt: 12 Teile');
// Kurze Zwischenzustände je Bild mitschreiben (läuft das Spiel schnell, verpasst eine Abfrage alle 200 ms sie sonst), Lkw-Ankunft merken
await E(() => {
  const A = __cc.automation, f = A.update.bind(A), S = window.__seen = { belt: 0, asm: false, mb: false, ld: false };
  A.update = (...a) => { const r = f(...a); S.belt = Math.max(S.belt, A.belt.items.length); if (A.asm.cur) S.asm = true; if (A.mb.job) S.mb = true; if (A.loaders.some(L => L.cases.length || L.slide)) S.ld = true; return r; };
  const Ec = __cc.eco, g = Ec.update.bind(Ec); window.__arr = [];
  Ec.update = (...a) => { const evs = g(...a); for (const ev of evs || []) if (ev.type === 'truckArrived') window.__arr.push(ev.pay); return evs; };
});
// Bilanz laufend prüfen (alle 250 ms im Browser), bis der Lkw ankommt (danach ist die Ware weg)
await E(() => { window.__bal = { min: 1e9, max: -1e9 }; window.__balT = setInterval(() => { if (window.__arr.length) return;
  let n = __cc.stations.chuteQueue.reduce((s, d) => s + __u(d.key) + (d.mods?.length || 0), 0);
  for (const it of __cc.items.map.values()) if (it.state !== 'gone') n += __u(it.key) + it.mods.length;
  for (const C of __cc.cases.all()) if (C.sealed) for (const c of C.contents) n += 1 + c.mods.length;
  for (const o of __cc.eco.S.orders) for (const l of o.lines) n += l.qty;   // bestellt, noch unterwegs
  n = Math.round(n * 1000) / 1000; window.__bal.min = Math.min(window.__bal.min, n); window.__bal.max = Math.max(window.__bal.max, n); }, 250); });
ok(await until(() => __cc.stations.chuteQueue.length > 0 || __cc.automation.stats.fed > 0, 30), 'Lieferung im Schacht');
ok(await until(() => window.__seen.belt >= 4, 30), 'Ware fällt einzeln aufs Band (max. ' + await E(() => window.__seen.belt) + ')');
await shot('b01-belt', { p: [-9.6, 2.6, -.6], t: [-12, .8, -4] });
ok(await until(() => __cc.automation.flights.length > 0, 30), 'Sortierer schickt Drohne');
await shot('b02-sorter', { p: [-8.2, 2.7, -4.2], t: [-10.6, 1.2, -6.8] });
ok(await until(n => __cc.automation.stats.fed === 10 + 2 * n && !__cc.automation.belt.items.length && !__cc.automation.sorter.cur, 90, NP), `Band leer, alle ${10 + 2 * NP} Teile sortiert (Bausätze als Tablett)`);
const st1 = await E(() => ({ ...__cc.automation.stats }));
ok(st1.slot === 10 && st1.asm === 2 * NP && st1.pile === 0, `Sortierer: ${st1.slot} ins Fach, ${st1.asm} in den Automaten, ${st1.pile} Haufen`);
await shot('b03-drone', { p: [-4, 3.2, -8.2], t: [-7, 1.2, -9.8] });

// ---------- 2. Montageautomat → Mod-Roboter ----------
ok(await until(() => window.__seen.asm, 30), 'Montageautomat presst');
await shot('c01-assembler', { p: [9, 2.2, 6.2], t: [6.6, 1.1, 7.6] });
ok(await until(() => __cc.automation.stats.built >= 2, 60), 'zwei Kestrel montiert');
ok(await until(() => window.__seen.mb, 40), 'Mod-Roboter arbeitet');
await W(1200); await shot('c02-modbot', { p: [9.6, 2.4, 7.4], t: [9.6, 1, 9.8] });
await W(700); await shot('c03-modbot-side', { p: [7.2, 1.9, 8.6], t: [9.9, 1.1, 9.9] });
ok(await until(() => __cc.automation.stats.modded >= 2, 90), 'Rotpunkt an beide Kestrel');

// ---------- 3. Packroboter → versiegelt → Verladeband → Lkw → losgeschickt → bezahlt ----------
ok(await until(() => __cc.automation.stats.packed >= 3, 90), 'Packroboter legt Ware in die Kiste');
await shot('d01-packbot', { p: [10.4, 2.6, 4.6], t: [13, 1, 2.8] });
ok(await until(() => __cc.automation.stats.sealed >= 1, 150), 'Kiste vollständig + versiegelt');
ok(await until(() => window.__seen.ld, 20), 'Kiste auf dem Verladeband');
await W(1500); await shot('d02-loader', { p: [11, 2.8, -.4], t: [14.5, .8, 1.6] });
ok(await until(() => __cc.automation.stats.loaded >= 1, 60), 'Kiste auf der Pritsche');
await shot('d03-truck', { p: [15.2, 3, -1.8], t: [19, 1.2, 0] });
ok(await until(() => __cc.automation.stats.dispatched >= 1, 60), 'Lkw automatisch losgeschickt');
const bal1 = await E(() => window.__bal);
ok(bal1.min === bal1.max && bal1.max === U0 + 12, `Mengenbilanz im Betrieb: ${bal1.min}…${bal1.max} (soll ${U0 + 12})`);
const pay = await E(() => {
  const m0 = __cc.eco.S.money; let paid = window.__arr[0] || 0;   // schon im Spiel angekommen?
  for (let i = 0; i < 400 && !paid; i++) for (const ev of __cc.eco.update(1)) if (ev.type === 'truckArrived') { for (const c of ev.contracts) __cc.cases.delivered(c.id ?? c); paid = ev.pay; }
  return { paid, gain: __cc.eco.S.money - m0 };
});
ok(pay.paid > 0, 'bezahlt: ' + pay.paid);
const U1 = await UNITS();
ok(U1 === U0 + 12 - 11, `Mengenbilanz nach Lieferung: ${U1} (soll ${U0 + 1}: 12 bestellt − 11 verschickt)`);
await E(() => { clearInterval(window.__balT); });

// ---------- 4. Nachbestellen (Software) + Speichern/Laden mitten auf dem Band ----------
await E(() => __cc.eco.setRule('reorder', { 'a:a556': 6 }));
ok(await until(() => __cc.automation.stats.reorders >= 1, 40), 'automatisch nachbestellt');
ok(await until(() => __cc.automation.belt.items.length >= 2, 60), 'Nachbestellung auf dem Band');
const sl = await E(() => { const n0 = __cc.items.count(), b0 = __cc.automation.counts(); __cc.save('autotest'); __cc.load('autotest'); return { n0, n1: __cc.items.count(), b0, b1: __cc.automation.counts() }; });
ok(sl.n0 === sl.n1 && sl.b1.belt + sl.b1.sorter >= 1, `Speichern/Laden: ${sl.n0} → ${sl.n1} Teile, Band ${sl.b0.belt}+${sl.b0.sorter}+${sl.b0.flights} → ${sl.b1.belt}+${sl.b1.sorter}`);
ok(await until(() => __cc.zones.stock()['a:a556'] === 6 && __cc.automation.idle(), 90), 'Nachbestellung im Fach: ' + await E(() => __cc.zones.stock()['a:a556']));
ok(await UNITS() === U1 + 6, 'Mengenbilanz nach Laden + Sortieren: ' + await UNITS());
await E(() => __cc.eco.setRule('reorder', null));   // Nachbestellen wieder aus: sonst füllt die Regel das Fach nach, wenn der Packroboter unten 5,56 für den Auto-Auftrag holt (Bilanz je nach Zeitpunkt +2)

// ---------- 5. Montage per Hand (RMB in den Trichter), Aufträge automatisch annehmen ----------
const rmb = await E(() => {
  const A = __cc.automation, ia = __cc.interact, it = __cc.items.create('k:vexp9'); __cc.items.stash(it, 'hand'); ia.hand = [it]; ia._view();
  const o = ia.tStation; ia.tStation = () => A.asm.st; ia.secondary(); ia.tStation = o;
  return { hand: ia.hand.length, q: A.asm.queue.length + (A.asm.cur ? 1 : 0) };
});
ok(rmb.hand === 0 && rmb.q === 1, 'Bausatz per RMB in den Trichter');
const asl = await E(() => { const n0 = __cc.items.count(); __cc.save('autotest'); __cc.load('autotest'); const M = __cc.automation.asm; return { n0, n1: __cc.items.count(), q: M.queue.length + (M.cur ? 1 : 0), st: [...__cc.items.map.values()].filter(i => i.key === 'k:vexp9').map(i => i.state).join() }; });
ok(asl.n0 === asl.n1 && asl.q === 1 && asl.st === 'machine', `Speichern/Laden mit Bausatz im Trichter: ${asl.n0} → ${asl.n1}, Trichter ${asl.q} (${asl.st})`);
ok(await until(() => __cc.automation.stats.built >= 3, 30), 'Vex P9 aus dem Automaten');
await E(() => __cc.eco.setRule('accept', { on: true }));
ok(await until(() => __cc.automation.stats.accepted >= 1, 30), 'Auftrag automatisch angenommen');
ok(await until(() => __cc.automation.pbs.some(p => p.warn && p.lamp.material.userData.c !== 0x2bd65a), 20), 'fehlende Ware: Packroboter stockt sichtbar – ' + await E(() => __cc.automation.pbs.map(p => p.warn).filter(Boolean).join(' / ')));
await shot('e00-stall', { p: [10.2, 2.4, 1.2], t: [13, 1, 3] });
// ---------- 6. Last: 60 Teile auf einmal (Stau am Sortierer), Rechenzeit der Automatik je Bild ----------
await E(() => { const A = __cc.automation; A.speed = 1; window.__au = []; const f = A.update.bind(A); A.update = dt => { const t = performance.now(); f(dt); window.__au.push(performance.now() - t); }; __cc.eco.S.bigNext = 'chute'; __cc.order({ 'a:a9': 60 }); });   // Großlieferung als Sammellieferung durch den Schacht (Band)
ok(await until(() => __cc.automation.belt.items.length >= 8, 90), 'Stau auf dem Band: ' + await E(() => __cc.automation.belt.items.length) + ' Teile');
await W(4000); await shot('e01-jam', { p: [-9.4, 2.4, -.8], t: [-11.8, .8, -4.4] });
const au = await E(() => { const a = window.__au.slice(-400).sort((x, y) => x - y); return { avg: a.reduce((s, x) => s + x, 0) / a.length, p95: a[Math.floor(a.length * .95)], n: a.length }; });
ok(au.avg < 1.5 && au.p95 < 4, `Automatik je Bild: Ø ${au.avg.toFixed(2)} ms, 95 % < ${au.p95.toFixed(2)} ms (${au.n} Bilder)`);
await E(() => { __cc.settings.quality = 'medium'; __cc.applySettings(); }); await W(2500);
const fpsM = await E(() => __cc.fps); ok(fpsM > 40, 'fps (Qualität mittel, volle Halle, Band in Betrieb): ' + Math.round(fpsM));
await E(() => { __cc.automation.speed = 4; });
ok(await until(n => __cc.automation.idle() && __cc.automation.stats.fed >= 10 + 2 * n + 6 + 60, 180, NP), 'alles einsortiert');
{ const uE = await UNITS(); ok(uE === U1 + 7 + 60, 'Mengenbilanz am Ende: ' + uE + ' (soll ' + (U1 + 67) + ')');
  if (uE !== U1 + 67) console.log('  Bestand: ' + JSON.stringify(await E(() => { const h = {}; for (const it of __cc.items.map.values()) if (it.state !== 'gone') { const k = it.key + '@' + it.state; h[k] = (h[k] || 0) + 1; } return h; }))); }
// Fächer ohne Etikett, die der Sortierer belegt, beschriftet er selbst → Fach- und Regalschild zeigen das Warenbild (Leon 06.12.2026)
{ const s0 = await E(() => { const A = __cc.automation, Z = __cc.zones, it = __cc.items.create('m:laser');
    __cc.items.free(it, __cc.world.markWorld(A.sorter.st, 'm_out').p.clone().setY(1.2), new __cc.camera.quaternion.constructor());
    const r = A._routeSorted(it); if (r.type !== 'slot') return { type: r.type };
    const was = Z.slot(r.s.id).label; A._send(it, { p: it.pose.p.clone() }, r); window.__lsl = r.s.id; return { type: r.type, id: r.s.id, was, rack: r.s.id.split(':')[0] }; });
  ok(s0.type === 'slot' && !s0.was, 'Zusatzteil ohne Etikett geht in ein freies Fach: ' + JSON.stringify(s0));
  ok(await until(() => __cc.zones.slot(window.__lsl)?.label === 'm:laser' && __cc.zones.plaques.has(window.__lsl), 40), 'Sortierer beschriftet das belegte Fach selbst (Fachschild mit Bild)');
  const sg = await E(r => { const Z = __cc.zones, n = r.replace('rack_', ''); return { sign: !!__cc.world.spots['sign_rack_' + n], labels: Object.entries(__cc.eco.labels?.() || __cc.eco.S.labels).filter(([id]) => id.startsWith(r + ':')).map(([, k]) => k) }; }, s0.rack || 'rack_1');
  ok(!sg.sign || sg.labels.includes('m:laser'), 'Regal-Stirnschild zeigt das neue Warenbild: ' + JSON.stringify(sg));
  await shot('e02-autolabel', await E(id => { const s = __cc.zones.slot(id), p = s.p.clone().addScaledVector(s.front, 1.6).setY(1.5); return { p: p.toArray(), t: s.p.toArray() }; }, s0.id || 'rack_1:slot_0_0')); }
const pr = await E(() => { const ia = __cc.interact, o = ia.tStation, A = __cc.automation, out = {};
  for (const [n, st] of [['server', A.server.st], ['assembler', A.asm.st], ['modbot', A.mb.st], ['belt', A.belt.st]]) { ia.tStation = () => st; const P = { title: '', sub: '', keys: [] }; A._prompt(ia, P); out[n] = P.title + ' · ' + P.sub; }
  ia.tStation = o; return out; });
ok(Object.values(pr).every(x => x && !x.includes('auto.')), 'Hinweise: ' + JSON.stringify(pr));
console.log(fails ? 'AUTO FAIL' : 'AUTO OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
