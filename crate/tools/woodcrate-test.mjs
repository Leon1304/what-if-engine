// Test der Holzkisten (woodcrate.js) im headless Chromium: Füllplätze mit leerer Kiste, Hineinlegen/Herausnehmen (Haken RMB/LMB),
// Waffenkiste 5 / Munitionskiste 12, falsche Art abgewiesen, Bestand (zones.stock/findFor, kein Doppelzählen im Hochregal),
// Stapler hebt Kiste samt Inhalt → Halle 2 → neue leere Kiste am Füllplatz, Hubwagen passt unter die Kiste, Speichern/Laden,
// volle Kisten per Stapler auf den Lkw → Losschicken erfüllt den Auftrag (Überzähliges wird abgewiesen), Kisten fahren mit und verschwinden.
// Dazu: InstancedMesh-Darstellung (feste Zeichenaufrufe, Dreiecke je Kiste), Kistenlager Halle 2 (Stapler setzt schief ab → rastet ein, zweite Kiste
// obendrauf, dritte nicht, Stapel ruht, Laden), Ersatzkisten am Füllplatz (begrenzt), Teillieferung abgewiesen / Auftragskisten-Inhalt nicht mitgeliefert.
//   node crate/tools/woodcrate-test.mjs [ausgabeordner]   → endet mit WOODCRATE OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-woodcrate'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async (n, ui = false) => { await E(u => { document.getElementById('ui').style.visibility = u ? 'visible' : 'hidden'; }, ui); await W(250); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png')); };
const cam = (eye, at) => E(([e, a]) => { __cc.__free = true; const c = __cc.camera; c.position.set(...e); c.lookAt(...a); }, [eye, at]);
const free = () => E(() => { __cc.__free = false; });

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  const A = __cc; A.newGame(); A.ui.play?.(); A.pause(false); A.cine?.introAt?.(999);
  const sy = A.player.sync.bind(A.player); A.player.sync = dt => { if (!A.__free) sy(dt); };
  const dc = A.vehicles._driveCam.bind(A.vehicles); A.vehicles._driveCam = V => { const c = A.camera, p = c.position.clone(), q = c.quaternion.clone(); dc(V); if (A.__free) { c.position.copy(p); c.quaternion.copy(q); } };
  A.eco.S.money = 2e6; A.eco.S.xp = 1e7;
  const V3 = A.camera.position.constructor, sleep = ms => new Promise(r => setTimeout(r, ms));
  window.__sleep = sleep; window.V3 = V3;
  window.__aim = p => { const c = A.camera.getWorldPosition(new V3()), d = new V3(p.x, p.y, p.z).sub(c); A.player.yaw = Math.atan2(-d.x, -d.z); A.player.pitch = Math.atan2(d.y, Math.hypot(d.x, d.z)); A.player.sync(0); A.camera.updateMatrixWorld(true); A.interact.aim(); return A.interact.target; };
  window.__mk = (key, mods = []) => { const it = A.items.create(key, mods); A.items.free(it, A.player.pos.clone().add(new V3(0, 3 + Math.random(), 0)), it.pose?.q || new A.camera.quaternion.constructor(), { sleep: true }); return it; };
  window.__ff = (cond, max = 4000) => { for (let i = 0; i < max && !cond(); i++) for (const ev of A.eco.update(.5)) if (ev.type === 'truckArrived') for (const c of ev.contracts) A.cases.delivered(c.id ?? c); return cond(); };
  window.__wc = k => A.woodcrate.byId(A.woodcrate.spots[k].cur);
});
await W(600);

// ---------- 1. ohne Stapler/Hubwagen keine Füllplätze; nach dem Kauf: je Art eine leere Kiste am Füllplatz ----------
ok(await E(() => __cc.woodcrate.list.length === 0 && __cc.woodcrate.deco.length === 0), 'neues Spiel ohne Stapler/Hubwagen: keine Holzkisten, kein Füllplatz');
await E(() => { for (const u of ['jack', 'forklift', 'z_racks', 'hall2', 'hrack1']) if (!__cc.buyUpgrade(u).ok) console.error('Ausbau fehlgeschlagen: ' + u); });
await W(2500);
const s1 = await E(() => {
  const A = __cc, WC = A.woodcrate, w = __wc('w'), a = __wc('a'), pw = WC.spotPose('w').p, pa = WC.spotPose('a').p;
  return { n: WC.list.length, deco: WC.deco.length, w: !!w, a: !!a, dw: w ? w.obj.position.distanceTo(pw) : 9, da: a ? a.obj.position.distanceTo(pa) : 9, open: w?.want, glb: !A.assets?.missing?.has?.('woodcrate'),
    mass: w ? +w.body.mass().toFixed(0) : 0, areaW: WC.tpl('w').area, areaA: WC.tpl('a').area, sizeW: WC.tpl('w').size.toArray().map(v => +v.toFixed(3)), sizeA: WC.tpl('a').size.toArray().map(v => +v.toFixed(3)), items: [w, a].map(x => x ? WC.itemsIn(x).length : -1) };
});
ok(s1.n === 2 && s1.deco === 2 && s1.w && s1.a && s1.dw < .1 && s1.da < .1 && s1.open === 1, `zwei leere Kisten mit offenem Deckel an den Füllplätzen (Abweichung ${s1.dw.toFixed(3)} / ${s1.da.toFixed(3)} m), Markierung + Schild`);
ok(s1.mass >= 80, `Waffenkiste leer ${s1.mass} kg (schwer zu schieben)`);
console.log('  Innenraum Waffenkiste ' + JSON.stringify(s1.areaW) + ' · Munitionskiste ' + JSON.stringify(s1.areaA) + ' · Außenmaß B×H×T Waffenkiste ' + s1.sizeW.join(' × ') + ' m · Munitionskiste ' + s1.sizeA.join(' × ') + ' m');
{ await cam([-2.6, 2.3, .4], [-2.6, .2, -3.1]); await shot('01-fill-spots'); await free(); }

// ---------- 2. Haken: RMB legt hinein, LMB nimmt heraus, falsche Art abgewiesen ----------
const s2 = await E(async () => {
  const A = __cc, WC = A.woodcrate, ia = A.interact, w = __wc('w'), p = w.obj.position;
  A.player.spawn(new V3(p.x, 0, p.z + 1.6), 0); await __sleep(300);
  const g = __mk('w:kestrel'); await __sleep(100); ia.take(g);
  const tg = __aim(new V3(p.x, p.y + .35, p.z)); const hit = tg?.owner?.type;
  ia.secondary(); await __sleep(100);
  const n1 = WC.itemsIn(w).length, hand1 = ia.handCount();
  __aim(new V3(p.x + .3, p.y + .2, p.z + .5)); const tg2 = ia.target?.owner?.type;
  ia.primary(); await __sleep(100);
  const n2 = WC.itemsIn(w).length, hand2 = ia.handCount();
  ia.secondary(); await __sleep(100);
  const am = __mk('a:a9'); await __sleep(50); const r3 = WC.put(w, am);
  // Prompt mit Füllstand
  __aim(new V3(p.x, p.y + .35, p.z)); const P = ia.prompt();
  return { hit, tg2, n1, hand1, n2, hand2, n3: WC.itemsIn(w).length, wrong: r3.err, title: P.title, sub: P.sub, keys: P.keys.map(k => k[0]).join(',') };
});
ok(s2.hit === 'wcrate' && s2.n1 === 1 && s2.hand1 === 0, `RMB auf die Kiste: Waffe liegt drin (${s2.n1}), Hand leer`);
ok(s2.n2 === 0 && s2.hand2 === 1, `LMB auf die Kiste: Waffe wieder in der Hand (Ziel ${s2.tg2})`);
ok(s2.n3 === 1 && s2.wrong === 'wc.onlyW', `Munition in der Waffenkiste abgewiesen (${s2.wrong})`);
ok(/Waffenkiste|Weapon crate/.test(s2.title) && /1 \/ 5/.test(s2.sub) && s2.keys.includes('E'), `Anzeige: „${s2.title}“ · „${s2.sub}“ · Tasten ${s2.keys}`);

// ---------- 3. Kapazität: 5 Waffen (auch die größten), 6. abgewiesen · Munitionskiste 12, 13. abgewiesen ----------
const s3 = await E(async () => {
  const A = __cc, WC = A.woodcrate, w = __wc('w'), a = __wc('a'), D = await import('./js/data.js');
  const big = Object.entries(D.WEAPONS).sort((x, y) => y[1].L * y[1].H - x[1].L * x[1].H).map(([k]) => 'w:' + k);
  const keys = ['w:anvil', 'w:anvil', big[0], big[1]].filter(Boolean), res = [];
  for (const k of keys) res.push(WC.put(w, __mk(k)).ok);
  await __sleep(100);
  const sixth = WC.put(w, __mk('w:vexp9'));
  const ammo = []; for (let i = 0; i < 12; i++) ammo.push(WC.put(a, __mk(i < 8 ? 'a:a9' : 'a:a762')).ok);
  const thirteenth = WC.put(a, __mk('a:a9'));
  // je 12 Schachteln der größten Munition (.50 BMG, 40 mm) passen ordentlich in eine Munitionskiste
  const fitBig = {}; for (const k of ['a:a50', 'a:a40', 'a:a762']) { const b = []; for (let i = 0; i < 12; i++) b.push(__mk(k)); fitBig[k] = WC.fits(a, b); for (const it of b) A.items.remove(it); }
  const fit50 = Object.values(fitBig).every(Boolean);
  await __sleep(1500);
  const iw = WC.itemsIn(w), ia_ = WC.itemsIn(a), I = WC.inner(w);
  const outside = iw.concat(ia_).filter(it => it.pose.p.y < I.floor.y - .05).length;
  return { res, nW: iw.length, sixth: sixth.err, ammo: ammo.filter(Boolean).length, nA: ia_.length, thirteenth: thirteenth.err, fit50, fitBig, outside, keys };
});
ok(s3.res.every(Boolean) && s3.nW === 5, `5 Waffen in der Waffenkiste (${s3.keys.join(', ')} + kestrel)`);
ok(s3.sixth === 'wc.full', '6. Waffe abgewiesen (voll)');
ok(s3.ammo === 12 && s3.nA === 12 && s3.thirteenth === 'wc.full', `12 Schachteln in der Munitionskiste, 13. abgewiesen`);
ok(s3.fit50, '12 Schachteln passen auch bei der größten Munition: ' + JSON.stringify(s3.fitBig));
ok(s3.outside === 0, 'Ware liegt im Innenraum (nichts durchgefallen)');
{ const p = await E(() => __wc('w').obj.position.toArray()); await cam([p[0] + .4, 1.9, p[2] + 1.3], [p[0], .3, p[2]]); await shot('02-weapon-crate-full'); await free(); }

// ---------- 4. Bestand: Kisten zählen als Lager, Personal findet die Ware ----------
const s4 = await E(() => {
  const A = __cc, Z = A.zones, w = __wc('w'), st = Z.stock(), ff = Z.findFor('w:anvil'), id = 'wc:' + w.id;
  return { anvil: st['w:anvil'] || 0, a9: st['a:a9'] || 0, a762: st['a:a762'] || 0, ff, slot: !!Z.slot(id), inS: Z.itemsIn(id).length, notInSlots: !Z.slots().some(s => s.id === id) };
});
ok(s4.anvil >= 2 && s4.a9 === 8 && s4.a762 === 4, `zones.stock() zählt den Kisteninhalt (anvil ${s4.anvil}, a9 ${s4.a9}, a762 ${s4.a762})`);
ok(s4.ff.some(x => x.startsWith('wc:')) && s4.slot && s4.inS === 5 && s4.notInSlots, `findFor('w:anvil') → ${s4.ff.join(', ')}; slot()/itemsIn() der Kiste: ${s4.inS} Teile; nicht in slots() (niemand räumt automatisch hinein)`);

// ---------- 5. Hubwagen passt in die Gabeltaschen ----------
const s5 = await E(async () => {
  const A = __cc, VH = A.vehicles, J = VH.V.jack, w = __wc('w'), fm = J.M.marks.m_fork, p = w.obj.position;
  const j0 = [J.pos.clone(), J.yaw];
  J.yaw = 0; J.pos.set(p.x - fm.p.x, 0, p.z - fm.p.z + .1); J.lift = 0; VH._apply(J, true); J.obj.updateMatrixWorld(true); await __sleep(100);
  const on = VH.onForks(J).some(e => e.ref === w);
  J.yaw = Math.PI / 2; VH._apply(J, true); J.obj.updateMatrixWorld(true); const side = VH.onForks(J).some(e => e.ref === w);
  J.pos.copy(j0[0]); J.yaw = j0[1]; VH._apply(J, true); await __sleep(200);
  return { on, side };
});
ok(s5.on && !s5.side, 'Hubwagen: Gabeln passen von vorn in die Taschen, von der Seite nicht');

// ---------- 6. Stapler hebt die volle Waffenkiste samt Inhalt, fährt nach Halle 2 → neue leere Kiste am Füllplatz ----------
const s6 = await E(async () => {
  const A = __cc, VH = A.vehicles, F = VH.V.forklift, WC = A.woodcrate, w = __wc('w'), id0 = w.id, fm = F.M.marks.m_fork, p = w.obj.position.clone();
  A.player.spawn(F.pos.clone().add(new V3(0, 0, 1.8)), 0); await __sleep(100); VH.enter(F); await __sleep(200);
  F.yaw = 0; F.pos.set(p.x - fm.p.x, 0, p.z - fm.p.z + .1); F.h = 0; F.v = 0; VH._apply(F, true); F.obj.updateMatrixWorld(true); await __sleep(300);
  const under = VH.onForks(F).some(e => e.ref === w);
  A.player.keys.KeyR = true; const t0 = performance.now(); while (fm.p.y + F.h < .45 && performance.now() - t0 < 6000) await __sleep(30); A.player.keys.KeyR = false; await __sleep(500);
  const coupled = F.carry?.list.length || 0, lifted = w.obj.position.y, lid = w.want;
  // Ziel: Bodenplatz eines Hochregals in Halle 2 (dort zählt das Regal den Kisteninhalt nicht noch einmal)
  const hs = A.zones.slots().filter(s => s.kind === 'hrack' && s.p.y < .3).sort((a, b) => a.p.x - b.p.x)[0];
  const tgt = hs ? hs.p.clone() : new V3(-22, 0, 2);
  window.__hs = hs?.id || null; window.__hsY = hs ? hs.p.y : 0;
  const d = tgt.clone().sub(w.obj.position).setY(0); F.pos.add(d); VH._apply(F, true); await __sleep(400);
  const moved = w.obj.position.distanceTo(p), itsUp = WC.itemsIn(w).length;
  A.player.keys.KeyF = true; const t1 = performance.now(); while (F.h > 0 && performance.now() - t1 < 8000) await __sleep(30); A.player.keys.KeyF = false; await __sleep(900);
  const down = !F.carry; A.player.keys.KeyS = true; await __sleep(700); A.player.keys.KeyS = false; await __sleep(300); VH.exit(); await __sleep(2600);
  const nw = __wc('w');
  return { under, coupled, lifted, lid, moved, itsUp, down, y: w.obj.position.y, its: WC.itemsIn(w).length, cur: nw?.id, id0, newEmpty: nw ? WC.itemsIn(nw).length : -1, newAt: nw ? nw.obj.position.distanceTo(WC.spotPose('w').p) : 9, hs: window.__hs, hsY: window.__hsY,
    pos: w.obj.position.toArray() };
});
ok(s6.under, 'Stapler: Gabeln in den Taschen der Waffenkiste');
ok(s6.coupled === 6 && s6.lifted > .3 && s6.lid === 0, `Kiste mit 5 Waffen gehoben (${s6.coupled} Körper gekoppelt, y ${s6.lifted.toFixed(2)} m), Deckel zu`);
ok(s6.moved > 15 && s6.itsUp === 5, `nach Halle 2 gefahren (${s6.moved.toFixed(1)} m), Inhalt fährt mit (${s6.itsUp})`);
ok(s6.down && Math.abs(s6.y - s6.hsY) < .05 && s6.its === 5, `abgesetzt (${s6.hs || 'Boden'}), y ${s6.y.toFixed(3)} (Platz ${s6.hsY.toFixed(3)}), 5 Waffen noch in der Kiste`);
ok(s6.cur && s6.cur !== s6.id0 && s6.newEmpty === 0 && s6.newAt < .1, `eingelagert → neue leere Waffenkiste am Füllplatz (Kiste ${s6.cur})`);
{ const p = s6.pos; await cam([p[0] + 2.2, 2.2, p[2] + 2.6], [p[0], .4, p[2]]); await shot('03-stored-hall2'); await free(); }
const s6b = await E(() => {
  const A = __cc, Z = A.zones, st = Z.stock(), hs = window.__hs ? Z.itemsIn(window.__hs).length : 0;
  return { anvil: st['w:anvil'] || 0, hs, blocked: !!window.__hs && !Z.slots().some(s => s.id === window.__hs) };
});
ok(s6b.anvil === s4.anvil && s6b.hs === 0 && s6b.blocked, `Bestand unverändert nach dem Einlagern (anvil ${s6b.anvil}), Hochregal-Platz zählt die Kiste nicht doppelt (${s6b.hs}) und ist kein Fach mehr (Personal räumt nicht hinein)`);

// ---------- 7. Speichern / Laden ----------
const pre = await E(() => { const A = __cc, WC = A.woodcrate; return { n: WC.list.length, cur: { ...WC.spots.w, ...{} }.cur, curA: WC.spots.a.cur, ps: WC.list.map(W => [W.id, ...W.obj.position.toArray()]), its: WC.list.map(W => WC.itemsIn(W).length), stock: A.zones.stock() }; });
const post = await E(async () => {
  const A = __cc; A.save('1'); A.load('1'); await __sleep(2500); const WC = A.woodcrate;
  return { n: WC.list.length, cur: WC.spots.w.cur, curA: WC.spots.a.cur, ps: WC.list.map(W => [W.id, ...W.obj.position.toArray()]), its: WC.list.map(W => WC.itemsIn(W).length), stock: A.zones.stock(), deco: WC.deco.length };
});
const dpos = Math.max(...pre.ps.map(a => { const b = post.ps.find(x => x[0] === a[0]); return b ? Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]) : 9; }));
ok(post.n === pre.n && post.cur === pre.cur && post.curA === pre.curA && dpos < .03 && post.deco === 2, `Laden: ${post.n} Kisten an gleicher Stelle (max ${dpos.toFixed(3)} m), Füllplätze unverändert`);
ok(JSON.stringify(post.its) === JSON.stringify(pre.its) && JSON.stringify(post.stock) === JSON.stringify(pre.stock), `Inhalt und Bestand gleich (${post.its.join('/')})`);

// ---------- 8. Volle Kisten per Stapler auf den Lkw → Losschicken erfüllt den Auftrag ----------
const s8 = await E(async () => {
  const A = __cc, WC = A.woodcrate, VH = A.vehicles, F = VH.V.forklift, S = A.stations, T = S.trucks[0];
  const r = A.acceptOffer(A.eco.offers()[0].id), c = r.contract;   // Tutorial-Auftrag: 2× kestrel+reddot, 2× vexp9, 3× a9, 2× a762
  const w = __wc('w'), a = __wc('a');
  for (const it of WC.itemsIn(a)) A.items.remove(it);
  await __sleep(200);
  const put = [];
  for (const l of c.lines) for (let i = 0; i < l.qty; i++) put.push(WC.put(l.key.startsWith('w:') ? w : a, __mk(l.key, l.mods)).ok);
  const extra = WC.put(a, __mk('a:a9')).ok;
  await __sleep(1500);
  // Waffenkiste mit dem Stapler von hinten auf die Pritsche (Lkw-Längsachse = lokal x, Heck = Ende der bed_*-Marken mit kleinem x)
  T.obj.updateMatrixWorld(true);
  const bm = Object.entries(T.marks).filter(([n]) => n.startsWith('bed_')).map(([, m]) => m.p), bz = bm.reduce((s, p) => s + p.z, 0) / bm.length, by = bm[0].y;
  // Heck = Hinterkante des Pritschenbodens (Collider, dessen Oberkante auf Pritschenhöhe liegt)
  const tinv = T.obj.matrixWorld.clone().invert(); let bx0 = Math.min(...bm.map(p => p.x)) - .8;
  for (let i = 0; i < T.body.numColliders(); i++) { const c = T.body.collider(i), h = c.halfExtents(), t = new V3().copy(c.translation()).applyMatrix4(tinv); if (Math.abs(t.y + h.y - by) < .06 && h.x > 1) bx0 = t.x - h.x; }
  const bedWp = new V3(bx0 + .62, by, bz).applyMatrix4(T.obj.matrixWorld), bedA = new V3(Math.max(...bm.map(p => p.x)), by, bz).applyMatrix4(T.obj.matrixWorld);
  const ax = new V3(1, 0, 0).applyQuaternion(T.obj.quaternion), yawT = Math.atan2(-ax.x, -ax.z);   // Stapler blickt zum Führerhaus
  const fm = F.M.marks.m_fork, p = w.obj.position.clone();
  A.player.spawn(F.pos.clone().add(new V3(0, 0, 1.8)), 0); await __sleep(100); VH.enter(F); await __sleep(200);
  F.yaw = 0; F.pos.set(p.x - fm.p.x, 0, p.z - fm.p.z + .1); F.h = 0; VH._apply(F, true); F.obj.updateMatrixWorld(true); await __sleep(300);
  A.player.keys.KeyR = true; let t0 = performance.now(); while (fm.p.y + F.h < by + .3 && performance.now() - t0 < 9000) await __sleep(30); A.player.keys.KeyR = false; await __sleep(400);
  const up = F.carry?.list.length || 0;
  // ans Heck des Lkw: Kiste (fest an der Gabel) landet über der Pritsche
  F.obj.updateMatrixWorld(true); const lp = w.obj.position.clone().applyMatrix4(F.obj.matrixWorld.clone().invert()).setY(0);
  F.yaw = yawT; F.pos.copy(bedWp).setY(0).sub(lp.applyAxisAngle(new V3(0, 1, 0), yawT)); VH._apply(F, true); await __sleep(600);
  const above = WC.onBed(T).length;
  A.player.keys.KeyF = true; t0 = performance.now(); while (F.carry && performance.now() - t0 < 8000) await __sleep(30); A.player.keys.KeyF = false; await __sleep(300);
  const set = !F.carry;
  A.player.keys.KeyS = true; await __sleep(700); A.player.keys.KeyS = false; await __sleep(300); VH.exit(); await __sleep(1200);
  window.__shotBed = [bedWp.x, bedWp.y, bedWp.z];
  // Munitionskiste direkt daneben (API: Kiste samt Inhalt versetzen)
  const da = bedA.clone().setY(bedA.y + .03).sub(a.obj.position), ain = WC.itemsIn(a);
  a.body.setTranslation({ x: a.obj.position.x + da.x, y: a.obj.position.y + da.y, z: a.obj.position.z + da.z }, true); a.body.setLinvel({ x: 0, y: 0, z: 0 }, true);
  for (const it of ain) A.items.free(it, it.pose.p.clone().add(da), it.pose.q.clone(), { sleep: true });
  await __sleep(1800);
  const onBed = WC.onBed(T).length, wy = w.obj.position.y;
  const bad = S.dispatch(T);
  const ex = WC.itemsIn(a).find(it => it.key === 'a:a9'); if (ex) A.items.remove(ex); await __sleep(300);
  window.__bedIds = [w.id, a.id];
  return { cid: c.id, put: put.every(Boolean) && put.length, extra, up, above, set, onBed, wy, bed: bedWp.y, bad, lines: c.lines.length };
});
ok(s8.put === 9 && s8.extra, `Auftrag ${s8.cid}: ${s8.put} Teile in Waffen- und Munitionskiste (+1 überzählige Schachtel)`);
ok(s8.up >= 5 && s8.set && s8.onBed === 2 && Math.abs(s8.wy - s8.bed) < .1, `Waffenkiste per Stapler von hinten auf die Pritsche gesetzt (${s8.up} Körper, y ${s8.wy.toFixed(2)}, Pritsche ${s8.bed.toFixed(2)}), beide Kisten auf dem Lkw (${s8.onBed})`);
ok(!s8.bad.ok && s8.bad.err === 'wcExtra' && s8.bad.n === 1, `Losschicken mit überzähliger Schachtel abgewiesen (${s8.bad.err}, ${s8.bad.n})`);
{ const p = await E(() => window.__shotBed); await cam([p[0] + 2.5, p[1] + 2.2, p[2] + 3.2], [p[0] - .5, p[1] + .2, p[2]]); await shot('04-crates-on-truck'); await free(); }
const s9 = await E(async cid => {
  const A = __cc, WC = A.woodcrate, S = A.stations, T = S.trucks[0];
  const r = S.dispatch(T); await __sleep(200);
  const st = A.eco.contract(cid)?.status, onTruck = WC.list.filter(W => W.truck === 0).length, items = window.__bedIds.map(id => WC.byId(id)).filter(Boolean).map(W => WC.itemsIn(W).length);
  await __sleep(2500);
  const nw = __wc('w'), na = __wc('a'), fresh = !!nw && !!na && !window.__bedIds.includes(nw.id) && !window.__bedIds.includes(na.id);
  const money0 = A.eco.S.money, done = __ff(() => !A.eco.contract(cid)); await __sleep(1200);
  return { r, st, onTruck, items, fresh, done, paid: A.eco.S.money > money0, gone: window.__bedIds.every(id => !WC.byId(id)), n: WC.list.length };
}, s8.cid);
if (!s9.r.ok) console.log('  dispatch: ' + JSON.stringify(s9.r));
ok(s9.r.ok && s9.st === 'loaded' && s9.onTruck === 2, `Lkw fährt los (${s9.r.n} Kisten), Auftrag „${s9.st}“, beide Holzkisten am Lkw`);
ok(s9.fresh, 'Füllplätze: neue leere Kisten, sobald die vollen weg sind');
ok(s9.done && s9.paid && s9.gone, `Lieferung bezahlt, Holzkisten verschwinden mit der Lieferung (${s9.n} Kisten übrig)`);
// alter Spielstand ohne Holzkisten-Eintrag: neue Kisten erscheinen
const s10 = await E(async () => {
  const A = __cc, raw = localStorage.getItem(Object.keys(localStorage).find(k => /1$/.test(k) && /crate/.test(k)) || '');
  const WC = A.woodcrate; WC.load(undefined); await __sleep(2500);
  return { n: WC.list.length, w: !!__wc('w'), a: !!__wc('a'), raw: !!raw };
});
ok(s10.w && s10.a, `Stand ohne Holzkisten-Daten: Füllplätze bekommen neue Kisten (${s10.n})`);

// ---------- 11. Darstellung: alle Kisten teilen sich InstancedMeshes (feste Zahl Zeichenaufrufe), Dreiecke je Kiste ----------
const s11 = await E(async () => {
  const A = __cc, WC = A.woodcrate, st0 = WC.stats(), meshes = WC.list.reduce((n, W) => { let m = 0; W.obj.traverse(o => { if (o.isMesh) m++; }); return n + m; }, 0);
  const extra = []; for (let i = 0; i < 20; i++) extra.push(WC._make(i % 2 ? 'a' : 'w', new V3(-30 + (i % 10) * 1.6, 0, -7.65 + Math.floor(i / 10) * 1.2 - .6), new A.camera.quaternion.constructor()));
  await __sleep(300); const st1 = WC.stats();
  for (const W of extra) WC._remove(W); await __sleep(200); const st2 = WC.stats();
  return { st0, st1, st2, meshes };
});
console.log('  Holzkisten-Darstellung: ' + JSON.stringify(s11.st1));
ok(s11.meshes === 0 && s11.st1.calls === s11.st0.calls && s11.st1.calls > 0 && s11.st1.calls <= 50, `${s11.st1.crates} Kisten → ${s11.st1.calls} InstancedMeshes (wie bei ${s11.st0.crates}), keine Einzel-Meshes je Kiste`);
ok(s11.st1.w.tri < 20000 && s11.st1.a.tri < 20000, `Dreiecke je Kiste: Waffenkiste ${s11.st1.w.tri}, Munitionskiste ${s11.st1.a.tri}`);
ok(s11.st2.w.used === s11.st0.w.used && s11.st2.a.used === s11.st0.a.used, `Instanz-Plätze werden beim Entfernen frei (${s11.st2.w.used}/${s11.st2.w.cap})`);

// ---------- 12. Kistenlager Halle 2: per Stapler auf spot_crate_w_1 → rastet ein; zweite Kiste obendrauf; dritte nicht; Ruhe; Laden ----------
await E(() => { if (!__cc.buyUpgrade('cratestore').ok) console.error('Ausbau fehlgeschlagen: cratestore'); });
await W(1500);
// Stapler hebt die Kiste am Füllplatz, setzt sie (leicht versetzt/verdreht) über dem Lagerplatz ab, fährt zurück
await E(() => {
  window.__forkTo = async (W, tgt, yawOff = 0, lift = .45) => {
    const A = __cc, VH = A.vehicles, F = VH.V.forklift, fm = F.M.marks.m_fork, p = W.obj.position.clone(), y0 = Math.atan2(new V3(0, 0, 1).applyQuaternion(W.obj.quaternion).x, new V3(0, 0, 1).applyQuaternion(W.obj.quaternion).z);
    A.player.spawn(F.pos.clone().add(new V3(0, 0, 1.8)), 0); await __sleep(100); if (VH.drive !== F) VH.enter(F); await __sleep(200);
    F.yaw = y0; F.h = 0; F.v = 0; F.pos.copy(p).sub(new V3(fm.p.x, 0, fm.p.z - .1).applyAxisAngle(new V3(0, 1, 0), y0)).setY(0); VH._apply(F, true); F.obj.updateMatrixWorld(true); await __sleep(300);
    A.player.keys.KeyR = true; let t0 = performance.now(); while (fm.p.y + F.h < lift && performance.now() - t0 < 8000) await __sleep(30); A.player.keys.KeyR = false; await __sleep(300);
    const up = F.carry?.list.length || 0;
    F.yaw += yawOff; VH._apply(F, true); await __sleep(150);
    F.pos.add(tgt.clone().sub(W.obj.position).setY(0)); VH._apply(F, true); await __sleep(300);
    F.pos.add(tgt.clone().sub(W.obj.position).setY(0)); VH._apply(F, true); await __sleep(300);
    A.player.keys.KeyF = true; t0 = performance.now(); while (F.carry && performance.now() - t0 < 8000) await __sleep(30); A.player.keys.KeyF = false; await __sleep(300);
    const down = !F.carry; A.player.keys.KeyS = true; await __sleep(700); A.player.keys.KeyS = false; await __sleep(200);
    A.player.keys.KeyF = true; await __sleep(600); A.player.keys.KeyF = false; VH.exit(); await __sleep(1500);
    return { up, down };
  };
});
const s12 = await E(async () => {
  const A = __cc, WC = A.woodcrate, S = A.world.spots.spot_crate_w_1, w1 = __wc('w');
  for (const k of ['w:kestrel', 'w:vexp9']) WC.put(w1, __mk(k)); await __sleep(1200);
  const n1 = WC.itemsIn(w1).length, f1 = await __forkTo(w1, S.p.clone().add(new V3(.22, 0, -.14)), .12);
  const snap1 = { slot: w1.slot, d: Math.hypot(w1.obj.position.x - S.p.x, w1.obj.position.z - S.p.z), y: w1.obj.position.y - S.p.y, dq: w1.obj.quaternion.angleTo(S.q), fixed: WC._fixed(w1), its: WC.itemsIn(w1).length };
  await __sleep(2600);   // neue Kiste am Füllplatz
  const w2 = __wc('w'); if (!w2 || w2 === w1) return { err: 'keine neue Kiste', snap1, f1 };
  WC.put(w2, __mk('w:anvil')); await __sleep(1200);
  const top = WC.tpl('w').top, f2 = await __forkTo(w2, S.p.clone().add(new V3(-.15, 0, .12)), -.1, top + .4);
  const snap2 = { slot: w2.slot, d: Math.hypot(w2.obj.position.x - S.p.x, w2.obj.position.z - S.p.z), y: w2.obj.position.y - S.p.y - top, dq: w2.obj.quaternion.angleTo(S.q), fixed: WC._fixed(w2), its: WC.itemsIn(w2).length };
  window.__stack = [w1.id, w2.id];
  return { n1, f1, f2, snap1, snap2, top };
});
if (s12.err) console.log('  ' + JSON.stringify(s12));
ok(s12.f1?.up >= 3 && s12.f1.down && s12.snap1.slot?.n === 'spot_crate_w_1' && s12.snap1.slot.l === 0 && s12.snap1.d < .005 && Math.abs(s12.snap1.y) < .005 && s12.snap1.dq < .01 && s12.snap1.fixed && s12.snap1.its === s12.n1,
  `Stapler setzt die Kiste schief neben spot_crate_w_1 ab → rastet ein (Abweichung ${(s12.snap1.d * 1000).toFixed(1)} mm, ${s12.snap1.dq.toFixed(4)} rad), fester Körper, Inhalt ${s12.snap1.its}/${s12.n1}`);
ok(s12.f2?.down && s12.snap2.slot?.l === 1 && s12.snap2.d < .005 && Math.abs(s12.snap2.y) < .005 && s12.snap2.dq < .01 && s12.snap2.fixed && s12.snap2.its === 1,
  `zweite Kiste per Stapler obendrauf → Ebene 2 eingerastet (Höhe ±${(Math.abs(s12.snap2.y) * 1000).toFixed(1)} mm), Inhalt ${s12.snap2.its}`);
const s12b = await E(async () => {
  const A = __cc, WC = A.woodcrate, [w1, w2] = window.__stack.map(id => WC.byId(id)), top = WC.tpl('w').top;
  const pose = () => [w1, w2].map(W => [...W.obj.position.toArray(), ...W.obj.quaternion.toArray()]), its = () => [w1, w2].flatMap(W => WC.itemsIn(W).map(it => it.pose.p.toArray()));
  // dritte Kiste obendrauf (per API): stack = 2 → rastet nicht ein, Meldung
  const w3 = WC._make('w', w2.obj.position.clone().setY(w2.obj.position.y + top + .03), w2.obj.quaternion.clone()); WC.setLid(w3, false);
  let toast = ''; const tf = A.ui.toast; A.ui.toast = (m, k) => { toast += m + ' '; return tf.call(A.ui, m, k); };
  await __sleep(1500); A.ui.toast = tf;
  const third = { slot: w3.slot, full: w3.full, toast };
  WC._remove(w3); await __sleep(300);
  const p0 = pose(), i0 = its(); await __sleep(3000); const p1 = pose(), i1 = its();
  const dp = Math.max(...p0.map((a, i) => Math.max(...a.map((v, j) => Math.abs(v - p1[i][j]))))), di = Math.max(0, ...i0.map((a, i) => Math.hypot(a[0] - i1[i][0], a[1] - i1[i][1], a[2] - i1[i][2])));
  const covered = WC.covered(w1), put = WC.put(w1, __mk('w:kestrel')).err, lid = w1.want;
  A.items.remove([...A.items.map.values()].filter(it => it.state === 'free' && it.key === 'w:kestrel' && it.pose.p.y > 2.5)[0] || { id: -1 });
  return { third, dp, di, covered, put, lid, n: [WC.itemsIn(w1).length, WC.itemsIn(w2).length] };
});
ok(!s12b.third.slot && s12b.third.full === 2 && /höchstens 2|At most 2/.test(s12b.third.toast), `dritte Kiste auf dem Stapel rastet nicht ein („${s12b.third.toast.trim()}“)`);
ok(s12b.dp < 1e-4 && s12b.di < .002, `Stapel steht still (3 s: Kisten ±${s12b.dp.toExponential(1)}, Ware ±${(s12b.di * 1000).toFixed(2)} mm), Inhalt ${s12b.n.join('/')}`);
ok(s12b.covered && s12b.put === 'wc.covered' && s12b.lid === 0, 'untere Kiste: Deckel zu, Hineinlegen gesperrt (Kiste obendrauf)');
{ const p = await E(() => __cc.world.spots.spot_crate_w_1.p.toArray()); await cam([p[0] + 3.2, 2.6, p[2] + 3.6], [p[0] + .3, .5, p[2]]); await shot('05-crate-stack-hall2'); await cam([p[0] + 6, 4.2, p[2] + 6.5], [p[0] + 3, .4, p[2] - .5]); await shot('06-crate-store-overview'); await free(); }
const s12c = await E(async () => {
  const A = __cc, WC = A.woodcrate; A.save('2'); A.load('2'); await __sleep(2500);
  const [w1, w2] = window.__stack.map(id => WC.byId(id)), S = A.world.spots.spot_crate_w_1;
  return { ok: !!w1 && !!w2, s1: w1?.slot, s2: w2?.slot, f: [w1, w2].map(W => W && WC._fixed(W)), y: w2 ? w2.obj.position.y - S.p.y - WC.tpl('w').top : 9, n: [w1, w2].map(W => W ? WC.itemsIn(W).length : -1) };
});
ok(s12c.ok && s12c.s1?.l === 0 && s12c.s2?.l === 1 && s12c.f.every(Boolean) && Math.abs(s12c.y) < .005 && s12c.n.join() === '2,1', `nach dem Laden: Stapel wieder eingerastet (${JSON.stringify([s12c.s1, s12c.s2])}), Inhalt ${s12c.n.join('/')}`);

// ---------- 13. Ersatzkisten: leer weggefahren / weg → neue am Füllplatz, aber höchstens EMPTY_MAX leere je Art ----------
const s13 = await E(async () => {
  const A = __cc, WC = A.woodcrate, Q = A.camera.quaternion.constructor, log = [];
  const away = async (W, i) => { const p = new V3(-31 + i * 2.2, .02, -7.65); W.body.setTranslation(p, true); W.body.setRotation(new Q(), true); W.body.setLinvel({ x: 0, y: 0, z: 0 }, true); await __sleep(2600); };
  const empt = () => WC.empties('a');
  for (let i = 0; i < 3; i++) { const W = __wc('a'); if (!W) { log.push('kein cur'); break; } await away(W, i); log.push({ cur: WC.spots.a.cur, prev: W.id, empt: empt() }); }
  const capped = { cur: WC.spots.a.cur, empt: empt(), n: WC.list.filter(W => W.k === 'a').length };
  await __sleep(2500); const capped2 = { cur: WC.spots.a.cur, n: WC.list.filter(W => W.k === 'a').length };
  // eine der leeren Kisten wird zerstört (z. B. verschrottet) → wieder Platz für Ersatz
  const gone = WC.list.find(W => W.k === 'a' && W.id !== WC.spots.a.cur && !WC.itemsIn(W).length); WC._remove(gone); await __sleep(2600);
  const after = { cur: WC.spots.a.cur, empt: empt(), at: __wc('a') ? __wc('a').obj.position.distanceTo(WC.spotPose('a').p) : 9 };
  // aktuelle (leere) Füllplatz-Kiste zerstört → sofort Ersatz
  const c0 = WC.spots.a.cur; if (c0 != null) WC._remove(WC.byId(c0)); await __sleep(2600);
  const destroyed = { cur: WC.spots.a.cur, c0, empt: empt() };
  return { log, capped, capped2, after, destroyed, max: 3 };
});
console.log('  Ersatz: ' + JSON.stringify(s13.log));
ok(s13.log.length === 3 && s13.log[0].cur != null && s13.log[0].cur !== s13.log[0].prev && s13.log[1].cur != null, `leere Kiste weggefahren → neue leere Kiste am Füllplatz (${s13.log.map(x => x.empt).join(' → ')} leere)`);
ok(s13.capped.cur == null && s13.capped.empt === s13.max && s13.capped2.cur == null && s13.capped2.n === s13.capped.n, `höchstens ${s13.max} leere Munitionskisten: kein weiterer Ersatz, kein Vermehren (${s13.capped2.n} Kisten)`);
ok(s13.after.cur != null && s13.after.empt === s13.max && s13.after.at < .1, `eine leere Kiste zerstört → wieder eine am Füllplatz (${s13.after.empt} leere)`);
ok(s13.destroyed.cur != null && s13.destroyed.cur !== s13.destroyed.c0, 'Füllplatz-Kiste zerstört → Ersatz');
{ const p = await E(() => __cc.woodcrate.spotPose('a').p.toArray()); await cam([p[0] - 1.2, 2.3, p[2] + 2.6], [p[0] - .8, .3, p[2]]); await shot('07-replacement-fill-spot'); await free(); }

// ---------- 14. Teillieferung: Holzkisten decken einen Auftrag nur teilweise → abgewiesen, Auftrag bleibt offen; Auftragskiste-Inhalt wird nicht mitgeliefert ----------
const s14 = await E(async () => {
  const A = __cc, WC = A.woodcrate, S = A.stations, T = S.trucks[0], eco = A.eco;
  __ff(() => eco.S.trucks[0].status === 'dock');
  for (const c of eco.contracts().filter(c => c.status === 'open')) { await A.cancelContract(c.id); }
  // Auftrag nur aus Waffen (≤ 5) und Munition (≤ 12)
  let off = null; for (let i = 0; i < 400 && !off; i++) { const o = eco.genOffer(); const w = o.lines.filter(l => l.key.startsWith('w:')).reduce((n, l) => n + l.qty, 0), a = o.lines.filter(l => l.key.startsWith('a:')).reduce((n, l) => n + l.qty, 0);
    if (o.lines.every(l => /^[wa]:/.test(l.key)) && w >= 1 && w <= 5 && a <= 12 && o.lines.reduce((n, l) => n + l.qty, 0) >= 2) off = o; }
  if (!off) return { err: 'kein passendes Angebot' };
  eco.S.offers.push(off); const r = A.acceptOffer(off.id); if (!r.ok) return { err: 'annehmen ' + r.err }; const c = r.contract;
  const w = __wc('w'), a = __wc('a'); for (const W of [w, a]) for (const it of WC.itemsIn(W)) A.items.remove(it);
  const all = []; for (const l of c.lines) for (let i = 0; i < l.qty; i++) all.push(l);
  const skip = all.findIndex(l => l.key.startsWith('w:'));   // eine Waffe fehlt
  for (let i = 0; i < all.length; i++) if (i !== skip) WC.put(all[i].key.startsWith('w:') ? w : a, __mk(all[i].key, all[i].mods));
  await __sleep(1500);
  // beide Kisten (samt Inhalt) auf die Pritsche
  T.obj.updateMatrixWorld(true);
  const bm = Object.entries(T.marks).filter(([n]) => n.startsWith('bed_')).map(([, m]) => m.p), bz = bm.reduce((s, p) => s + p.z, 0) / bm.length, by = bm[0].y;
  const tinv = T.obj.matrixWorld.clone().invert(); let bx0 = Math.min(...bm.map(p => p.x)) - .8;
  for (let i = 0; i < T.body.numColliders(); i++) { const cc = T.body.collider(i), h = cc.halfExtents(), t = new V3().copy(cc.translation()).applyMatrix4(tinv); if (Math.abs(t.y + h.y - by) < .06 && h.x > 1) bx0 = t.x - h.x; }
  const put = (W, lx) => { const tg = new V3(lx, by + .03, bz).applyMatrix4(T.obj.matrixWorld), d = tg.sub(W.obj.position), its = WC.itemsIn(W);
    W.body.setTranslation(W.obj.position.clone().add(d), true); W.body.setLinvel({ x: 0, y: 0, z: 0 }, true);
    for (const it of its) A.items.free(it, it.pose.p.clone().add(d), it.pose.q.clone(), { sleep: true }); };
  put(w, bx0 + .75); put(a, Math.max(...bm.map(p => p.x)));
  await __sleep(2000);
  const onBed = WC.onBed(T).length, deliv0 = eco.S.stats.delivered, earned0 = eco.S.stats.earned;
  const short = S.dispatch(T); await __sleep(200);
  const st1 = eco.contract(c.id)?.status, still = WC.list.filter(W => W.truck != null).length;
  // fehlende Waffe in die (offene) Auftragskiste statt in die Holzkiste: zählt nicht → weiter abgewiesen
  const C = A.cases.ofContract(c.id);
  const miss = __mk(all[skip].key, all[skip].mods); await __sleep(50);
  const cp = C.obj.position.clone().add(new V3(0, .35, 0)); A.items.free(miss, cp, miss.pose.q.clone()); await __sleep(1500);
  const inCase = A.cases.itemsIn(C).some(it => it === miss), short2 = S.dispatch(T);
  // jetzt eine zweite gleiche Waffe in die Holzkiste → vollständig; die Waffe in der Auftragskiste wird NICHT mitgeliefert
  const wi = WC.inner(w), add = __mk(all[skip].key, all[skip].mods); A.items.free(add, wi.floor.clone().add(new V3(0, .25, 0)), add.pose.q.clone()); await __sleep(1800);
  const nW = WC.itemsIn(w).length, ok3 = S.dispatch(T); await __sleep(300);
  const caseGone = !A.cases.ofContract(c.id), missLeft = A.items.map.get(miss.id)?.state === 'free', st2 = eco.contract(c.id)?.status;
  const done = __ff(() => !eco.contract(c.id)); await __sleep(600);
  return { cid: c.id, lines: c.lines.map(l => l.qty + '×' + l.key).join(', '), onBed, short, st1, still, inCase, short2, nW, ok3, caseGone, missLeft, st2, done,
    deliv: eco.S.stats.delivered - deliv0, paid: eco.S.stats.earned - earned0, pay: c.pay, missP: A.items.map.get(miss.id)?.pose.p.y };
});
if (s14.err) console.log('  ' + s14.err);
console.log('  Auftrag ' + s14.cid + ': ' + s14.lines);
ok(s14.onBed === 2 && !s14.short?.ok && s14.short.err === 'wcShort' && s14.short.id === s14.cid && s14.short.n === 1 && s14.st1 === 'open' && s14.still === 0,
  `Holzkisten mit einer fehlenden Waffe: Losschicken abgewiesen (${s14.short?.err}, fehlt ${s14.short?.n}), Auftrag bleibt „${s14.st1}“, nichts fährt los`);
ok(s14.inCase && !s14.short2?.ok && s14.short2.err === 'wcShort', 'fehlende Waffe in der Auftragskiste zählt nicht für die Holzkisten-Lieferung');
ok(s14.ok3?.ok && s14.st2 === 'loaded' && s14.caseGone && s14.missLeft, `vollständig → Lkw fährt; offene Auftragskiste weg, ihre Waffe bleibt als Ware liegen (nicht mitgeliefert, y ${s14.missP?.toFixed(2)})`);
ok(s14.done && s14.deliv === 1 && s14.paid >= s14.pay, `Lieferung: Statistik „Geliefert“ +${s14.deliv}, Einnahmen +${s14.paid} (Auftrag ${s14.pay})`);

console.log(fails ? `WOODCRATE FAIL (${fails})` : 'WOODCRATE OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
