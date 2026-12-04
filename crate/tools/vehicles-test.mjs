// Test der Transportmittel im headless Chromium: Sackkarre (2 Kisten Packplatz → Lkw), Hubwagen hebt Palette mit Ware,
// Gabelstapler fährt, hebt Palette auf 2 m und stellt sie ab, Lkw-Tausch nach heavytruck-Kauf, Speichern/Laden.
//   node crate/tools/vehicles-test.mjs [ausgabeordner]   → endet mit VEHICLES OK (Bilder nach work/crate-vehicles/)
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-vehicles'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async (n, ui = false) => { await E(u => { document.getElementById('ui').style.visibility = u ? 'visible' : 'hidden'; }, ui); await W(250); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png')); };
// Kamera frei setzen (Spieler-Kamera aus) bzw. zurück
const cam = (eye, at) => E(([e, a]) => { __cc.__free = true; const c = __cc.camera; c.position.set(...e); c.lookAt(...a); }, [eye, at]);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  const A = __cc; A.newGame(); A.ui.play?.(); A.pause(false);
  // Kamera-Override für Bilder: nach dem Spieler-Update wieder setzen
  const up = A.player.update.bind(A.player), sy = A.player.sync.bind(A.player); let saved = null;
  A.player.sync = dt => { if (!A.__free) sy(dt); };
  // auch beim Fahren: freie Kamera für Außenbilder
  const dc = A.vehicles._driveCam.bind(A.vehicles); A.vehicles._driveCam = V => { const c = A.camera, p = c.position.clone(), q = c.quaternion.clone(); dc(V); if (A.__free) { c.position.copy(p); c.quaternion.copy(q); } };
  A.eco.S.money = 1e6; A.eco.S.xp = 1e7;
  for (const u of ['cart', 'jack', 'forklift']) A.eco.buyUpgrade(u);
  A.refresh();
  // Tasten simulieren: player.keys
  window.__key = (k, v) => { A.player.keys[k] = v; };
});
await W(800);
const vs = await E(() => Object.keys(__cc.vehicles.V));
ok(vs.length === 3, 'Fahrzeuge aufgestellt: ' + vs.join(', '));
ok(await E(() => __cc.vehicles.pallets.length === 6), '6 Europaletten');
const __cc_check_push = x => x;
const vp = k => E(k => { const V = __cc.vehicles.V[k]; return [V.pos.x, V.pos.y, V.pos.z, V.yaw]; }, k);
// Blick aus Welt-Versatz (dx, h, dz) auf ein Fahrzeug / einen Punkt
const near = async (k, dx, h, dz, ay = .7) => { const [x, y, z] = await vp(k); await cam([x + dx, y + h, z + dz], [x, y + ay, z]); };
const look = (p, dx, h, dz, ay = .7) => cam([p[0] + dx, p[1] + h, p[2] + dz], [p[0], p[1] + ay, p[2]]);
await near('cart', 1.6, 1.5, 2.2); await shot('01-cart');
await near('jack', -1.9, 1.7, -2.2, .4); await shot('02-jack-pallets');
await near('forklift', 2.8, 2.4, 3.6, 1); await shot('03-forklift');

// ---------- Hilfen im Browser ----------
await E(() => {
  const A = __cc, V3 = A.camera.position.constructor, sleep = ms => new Promise(r => setTimeout(r, ms));
  window.__sleep = sleep;
  // Spieler läuft (Taste W) über Wegpunkte; Blick dreht zum nächsten Punkt
  window.__walk = async (pts, ms = 15000) => { const t0 = performance.now();
    for (const [x, z] of pts) { while (performance.now() - t0 < ms) { const p = A.player.pos, dx = x - p.x, dz = z - p.z; if (Math.hypot(dx, dz) < .3) break; A.player.yaw = Math.atan2(-dx, -dz); A.player.keys.KeyW = true; await sleep(40); } }
    A.player.keys.KeyW = false; await sleep(150); };
  // Spieler hinter ein Fahrzeug stellen (Fahrzeug an x,z mit Gier yaw)
  window.__behind = (k, x, z, yaw) => { const V = A.vehicles.V[k], d = V.S.grip + V.gripZ; V.pos.set(x, V.pos.y, z); V.yaw = yaw; A.vehicles._apply(V, true); A.player.spawn(new V3(x + Math.sin(yaw) * d, 0, z + Math.cos(yaw) * d), yaw); };
  // Blick auf einen Weltpunkt
  window.__aim = p => { const c = A.camera.getWorldPosition(new V3()), d = new V3(p.x, p.y, p.z).sub(c); A.player.yaw = Math.atan2(-d.x, -d.z); A.player.pitch = Math.atan2(d.y, Math.hypot(d.x, d.z)); A.player.sync(0); A.camera.updateMatrixWorld(true); };
  window.__seal = C => { C.sealed = true; C.want = 0; A.cases._rebody(C); A.eco.setStatus(C.cid, 'sealed'); };
  window.__ff = (cond, max = 4000) => { for (let i = 0; i < max && !cond(); i++) for (const ev of A.eco.update(.5)) if (ev.type === 'truckArrived') for (const c of ev.contracts) A.cases.delivered(c.id ?? c); return cond(); };
});

// ---------- 1. Sackkarre: 2 Kisten vom Packplatz zum Lkw ----------
await E(() => { __cc.__free = false; const V = __cc.vehicles.V.cart; __behind('cart', V.pos.x, V.pos.z, V.yaw); __cc.vehicles.grab(V); }); await W(200);
ok(await E(() => __cc.vehicles.push?.kind === 'cart' && __cc.player.slow < 1), 'Sackkarre gegriffen (langsamer)');
const c0 = await vp('cart');
// Hallen-Umbau Vorschlag A: Parkplatz an den Füllplätzen → Quergang Mitte (Hallen-y 0,6) nach Osten, dann über die Verladezone zum Tor 1
await E(() => __walk([[-5.0, -0.8], [4.0, -0.8], [7.6, -0.8]], 20000));
const c1 = await vp('cart');
ok(Math.hypot(c1[0] - c0[0], c1[2] - c0[2]) > 10 && __cc_check_push(await E(() => !!__cc.vehicles.push)), `Karre geschoben: ${c0.map(v => v.toFixed(1)).slice(0, 3)} → ${c1.map(v => v.toFixed(1)).slice(0, 3)}`);
const cartR = await E(async () => {
  const A = __cc, V = A.vehicles.V.cart, res = [];
  for (let i = 0; i < 2; i++) {
    const r = A.acceptOffer(A.eco.offers()[0].id); if (!r.ok) { res.push('accept:' + r.err); continue; }
    await __sleep(600); const C = A.cases.ofContract(r.contract.id); __seal(C); await __sleep(300);
    __aim(C.obj.position.clone().add({ x: 0, y: .3, z: 0 })); await __sleep(80);
    const via = A.vehicles._rayCase(V) === C;   // Strahl sieht die Kiste trotz Karre
    res.push((A.vehicles.loadCase(V, C) ? 'ok' : 'fail') + (via ? '+ray' : ''));
  }
  return { res, n: V.load.length };
});
ok(cartR.n === 2, 'Karre beladen: ' + cartR.res.join(', '));
await near('cart', 1.8, 1.7, 2.4, .8); await shot('04-cart-loaded'); await E(() => { __cc.__free = false; });
await E(() => { __cc.player.pitch = -.25; }); await W(300); await shot('05-cart-pov', true);
// zum Lkw 1 (Tor z = 6)
await E(() => __walk([[8.9, 1.0], [9.2, 3.2], [10.4, 4.7], [11.4, 5.6], [13.5, 6.0], [15.6, 6.0]], 20000));
const atTruck = await E(() => { const V = __cc.vehicles.V.cart, T = __cc.stations.trucks[0]; return { x: V.pos.x, push: !!__cc.vehicles.push, d: V.pos.distanceTo(T.obj.position) }; });
ok(atTruck.push && atTruck.x > 14.5, `Karre am Lkw (x ${atTruck.x.toFixed(2)}, Abstand ${atTruck.d.toFixed(1)} m)`);
const unl = await E(async () => {
  const A = __cc, V = A.vehicles.V.cart, T = A.stations.trucks[0]; T.obj.updateMatrixWorld(true);
  const m = n => (T.marks[n] ? T.marks[n].p.clone().applyMatrix4(T.obj.matrixWorld) : null), out = [];
  for (const n of ['bed_2', 'bed_3']) { const p = m(n) || T.obj.position.clone().add({ x: -2.5, y: 1.25, z: n === 'bed_2' ? -.5 : .5 }); __aim(p); await __sleep(60); A.vehicles.cool = 0; out.push(A.vehicles.unloadCase(V)); await __sleep(500); }
  await __sleep(1200);
  return { out, on: A.stations.casesOnBed(T).length, left: V.load.length, dbg: JSON.stringify({ beds: Object.entries(T.marks).filter(([n]) => n.startsWith('bed')).map(([n, k]) => [n, ...k.p.clone().applyMatrix4(T.obj.matrixWorld).toArray().map(v => +v.toFixed(2))]), cart: V.pos.toArray().map(v => +v.toFixed(2)), cam: A.camera.position.toArray().map(v => +v.toFixed(2)), cases: A.cases.all().map(C => C.obj.getWorldPosition(new C.obj.position.constructor()).toArray().map(v => +v.toFixed(2))) }) };
});
ok(unl.on === 2 && unl.left === 0, `2 Kisten auf der Pritsche (${unl.out.join(',')}, auf Pritsche ${unl.on})`); if (unl.on !== 2) console.log(unl.dbg);
await look(await E(() => __cc.stations.trucks[0].obj.position.toArray()), -4.2, 3.2, -4.2, 1.2); await shot('06-truck-bed'); await E(() => { __cc.__free = false; });
const dsp = await E(() => __cc.dispatchTruck(0)); ok(dsp.ok && dsp.n === 2, 'Lkw mit 2 Kisten losgeschickt ' + (dsp.err || ''));
await E(() => { __cc.vehicles.release(); });

// ---------- 2. Hubwagen hebt Palette mit Ware ----------
const jk = await E(async () => {
  const A = __cc, VH = A.vehicles, V3 = A.camera.position.constructor;
  // oberste Palette vom Stapel nehmen (E) → frei auf den Boden
  const top = VH.pallets.reduce((a, b) => (b.obj.position.y > a.obj.position.y ? b : a));
  A.player.spawn(new V3(8.0, 0, -2.6), Math.PI / 2); await __sleep(100);   // freie Fläche vor der Bereitstellung (Vorschlag A): Palette landet westlich, Hubwagen kommt von Osten, Stapler später von Westen
  const can = VH.canUnstack(top), un = VH.unstack(top); await __sleep(900);
  const P = top, pc = P.obj.position.clone();
  // Ware auf die Palette
  const keys = ['a:a9', 'a:a9', 'a:a762', 'a:a762', 'k:kestrel', 'm:reddot', 'w:vexp9', 'a:a12'];
  keys.forEach((k, i) => { const it = A.items.create(k); A.items.free(it, pc.clone().add(new V3((i % 4 - 1.5) * .26, .25 + Math.floor(i / 4) * .14, (Math.floor(i / 4) - .5) * .3)), it.pose.q); });
  await __sleep(1800);
  return { can, un, id: P.id, p: pc.toArray(), yaw: Math.atan2(-new V3(1, 0, 0).applyQuaternion(P.obj.quaternion).x, -new V3(1, 0, 0).applyQuaternion(P.obj.quaternion).z) };
});
ok(jk.can && jk.un, 'oberste Palette vom Stapel genommen');
// Hubwagen 1,6 m vor die Palette, dann mit W unter die Palette schieben (Gabeln längs der Palette)
const jr = await E(async ([pid, yaw]) => {
  const A = __cc, VH = A.vehicles, V = VH.V.jack, P = VH.pallets.find(p => p.id === pid), V3 = A.camera.position.constructor;
  const f = new V3(-Math.sin(yaw), 0, -Math.cos(yaw)), pc = P.obj.position.clone(), fz = -V.M.marks.m_fork.p.z;
  const start = pc.clone().addScaledVector(f, -(fz + 1.6)); __behind('jack', start.x, start.z, yaw); VH.grab(V); await __sleep(200);
  const goal = pc.clone().addScaledVector(f, -fz - (V.S.grip + V.gripZ));
  await __walk([[goal.x, goal.z]], 6000);
  const ready = VH.onForks(V).some(e => e.ref === P);
  VH.cool = 0; VH.onSecondary(A.interact); await __sleep(1300);
  const items = [...A.items.map.values()].filter(it => it.state === 'free' && it.pose.p.distanceTo(P.obj.position) < 1);
  return { ready, lifted: P.obj.position.y, coupled: V.carry?.list.length || 0, kin: P.body.bodyType(), n: items.length, y0: pc.y };
}, [jk.id, jk.yaw]);
ok(jr.ready, 'Gabeln unter der Palette');
ok(jr.lifted > jr.y0 + .09 && jr.coupled >= 6, `Palette angehoben (${(jr.lifted - jr.y0).toFixed(3)} m, ${jr.coupled} Körper gekoppelt)`);
await E(() => { __cc.player.pitch = -.35; }); await W(300); await shot('07-jack-pov', true);
const jm = await E(async pid => {
  const A = __cc, VH = A.vehicles, P = VH.pallets.find(p => p.id === pid), p0 = P.obj.position.clone();
  const its = [...A.items.map.values()].filter(it => it.state === 'free' && it.pose.p.distanceTo(p0) < 1), rel0 = its.map(it => it.pose.p.clone().sub(p0));
  const yaw = A.player.yaw; A.player.keys.KeyW = true; await __sleep(1300); A.player.keys.KeyW = false; await __sleep(300);
  const d = P.obj.position.distanceTo(p0), drift = Math.max(...its.map((it, i) => it.pose.p.clone().sub(P.obj.position).distanceTo(rel0[i])));
  return { d, drift, n: its.length, yaw };
}, jk.id);
ok(jm.d > 1.5 && jm.drift < .05, `Palette mit ${jm.n} Teilen gefahren: ${jm.d.toFixed(2)} m, Ware verrutscht max ${(jm.drift * 100).toFixed(1)} cm`);
await near('jack', 1.6, 1.8, -2.2, .3); await shot('08-jack-lifted'); await E(() => { __cc.__free = false; });
const jl = await E(async pid => {
  const A = __cc, VH = A.vehicles, V = VH.V.jack, P = VH.pallets.find(p => p.id === pid);
  VH.cool = 0; VH.onSecondary(A.interact); await __sleep(1500);
  const its = [...A.items.map.values()].filter(it => it.state === 'free' && it.pose.p.distanceTo(P.obj.position) < 1.1);
  return { y: P.obj.position.y, dyn: P.body.bodyType(), carry: !!V.carry, low: Math.min(...its.map(it => it.pose.p.y)), n: its.length };
}, jk.id);
ok(jl.dyn === 0 && !jl.carry && jl.y < .02 && jl.low > .1, `abgesenkt: Palette wieder dynamisch, y ${jl.y.toFixed(3)}, Ware über der Palette (min y ${jl.low.toFixed(2)}, ${jl.n} Teile)`);
await E(() => { const VH = __cc.vehicles; VH.onUse(__cc.interact); });
ok(await E(() => !__cc.vehicles.push && __cc.player.slow === 1), 'Hubwagen losgelassen');

// ---------- 3. Gabelstapler: fahren, Palette auf 2 m heben, absetzen ----------
const fk = await E(async () => {
  const A = __cc, VH = A.vehicles, V = VH.V.forklift; A.player.spawn(V.pos.clone().add({ x: 0, y: 0, z: 1.6 }), 0); await __sleep(100);
  const okIn = VH.enter(V); await __sleep(300);
  const p0 = V.pos.clone(), y0 = V.yaw;
  A.player.keys.KeyW = true; await __sleep(1300); const p1 = V.pos.clone();
  A.player.keys.KeyD = true; await __sleep(1100); A.player.keys.KeyW = false; A.player.keys.KeyD = false; await __sleep(1500);
  return { okIn, ride: !!A.player.ride, col: A.phys.pCol.isEnabled(), d: p1.distanceTo(p0), dyaw: V.yaw - y0, cam: A.camera.position.distanceTo(V.obj.position) };
});
ok(fk.okIn && fk.ride && !fk.col, 'eingestiegen (Spielerkörper aus)');
ok(fk.d > .8 && Math.abs(fk.dyaw) > .2, `gefahren ${fk.d.toFixed(2)} m, gelenkt ${fk.dyaw.toFixed(2)} rad, Kamera am Fahrersitz (${fk.cam.toFixed(2)} m)`);
await E(() => { __cc.player.pitch = -.05; }); await W(300); await shot('09-forklift-drive-pov', true);
const fl = await E(async pid => {
  const A = __cc, VH = A.vehicles, V = VH.V.forklift, P = VH.pallets.find(p => p.id === pid), V3 = A.camera.position.constructor;
  // Stapler von Westen ausrichten: Gabeln unter der Palette
  const pc = P.obj.position.clone(), yaw = -Math.PI / 2, fz = -V.M.marks.m_fork.p.z;
  // Gabelmitte 25 cm vor der Palettenmitte (Mast stößt nicht an überstehende Ware)
  V.pos.set(pc.x - fz - .25, 0, pc.z); V.yaw = yaw; V.h = 0; V.v = 0; VH._apply(V, true); await __sleep(300);
  const under = VH.onForks(V).some(e => e.ref === P);
  const its = [...A.items.map.values()].filter(it => it.state === 'free' && it.pose.p.distanceTo(pc) < 1.1);
  A.player.keys.KeyR = true; const t0 = performance.now();
  while ((V.M.marks.m_fork.p.y + V.h) < 2.0 && performance.now() - t0 < 9000) await __sleep(30);
  A.player.keys.KeyR = false; await __sleep(500);
  const top = V.M.marks.m_fork.p.y + V.h;
  return { under, top, coupled: V.carry?.list.length || 0, py: P.obj.position.y, n: its.length, ids: its.map(it => it.id), minY: Math.min(...its.map(it => it.pose.p.y)) };
}, jk.id);
ok(fl.under, 'Gabeln des Staplers unter der Palette');
ok(fl.coupled >= fl.n + 1 && Math.abs(fl.py - fl.top) < .12 && fl.top >= 2, `Palette auf ${fl.top.toFixed(2)} m gehoben (Palette y ${fl.py.toFixed(2)}, ${fl.coupled} Körper, Ware min y ${fl.minY.toFixed(2)})`);
{ const [x, y, z] = await vp('forklift'); await cam([x - 2.6, 3.4, z + 4.2], [x + 1.2, 1.6, z]); await shot('10-forklift-high'); await E(() => { __cc.__free = false; }); }
await E(() => { __cc.player.pitch = .32; }); await W(300); await shot('11-forklift-high-pov', true);
const fd = await E(async ([pid, ids]) => {
  const A = __cc, VH = A.vehicles, V = VH.V.forklift, P = VH.pallets.find(p => p.id === pid);
  const p0 = V.pos.clone(); A.player.keys.KeyS = true; await __sleep(900); A.player.keys.KeyS = false; await __sleep(1200);
  window.__rel = ids.map(id => A.items.map.get(id)).map(it => [it.key, +(it.pose.p.x - P.obj.position.x).toFixed(2), +(it.pose.p.y - P.obj.position.y).toFixed(2), +(it.pose.p.z - P.obj.position.z).toFixed(2)]);
  const back = V.pos.distanceTo(p0), still = !!V.carry && V.carry.list.some(e => e.ref === P);
  A.player.keys.KeyF = true; const t0 = performance.now();
  while (V.h > 0 && performance.now() - t0 < 12000) await __sleep(30);
  A.player.keys.KeyF = false; await __sleep(1500);
  const its = ids.map(id => A.items.map.get(id)).filter(Boolean), pp = P.obj.position;
  const off = Math.max(...its.map(it => Math.hypot(it.pose.p.x - pp.x, it.pose.p.z - pp.z)));
  const fell = [...A.items.map.values()].filter(it => it.state === 'free' && it.pose.p.y < -.05).length;
  window.__dbg = its.map(it => [it.key, +(it.pose.p.x - pp.x).toFixed(2), +it.pose.p.y.toFixed(2), +(it.pose.p.z - pp.z).toFixed(2)]);
  return { dbg: JSON.stringify(window.__dbg) + ' rel@up ' + JSON.stringify(window.__rel), back, still, carry: !!V.carry, py: pp.y, dyn: P.body.bodyType(), minY: Math.min(...its.map(it => it.pose.p.y)), off, fell, n: its.length };
}, [jk.id, fl.ids]);
ok(fd.back > .2 && fd.still, `rückwärts ${fd.back.toFixed(2)} m mit Last`);
ok(!fd.carry && fd.dyn === 0 && fd.py < .03 && fd.minY > .12 && fd.off < .75 && fd.fell === 0, `abgesetzt: Palette y ${fd.py.toFixed(3)}, Ware auf der Palette (min y ${fd.minY.toFixed(2)}, max ${fd.off.toFixed(2)} m von der Mitte), durchgefallen ${fd.fell}`); if (fd.off >= .75) console.log(fd.dbg);
const ex = await E(() => { const A = __cc, V = A.vehicles.V.forklift, r = A.vehicles.exit(); return { r, ride: !!A.player.ride, col: A.phys.pCol.isEnabled(), d: Math.hypot(A.player.pos.x - V.pos.x, A.player.pos.z - V.pos.z) }; });
ok(ex.r && !ex.ride && ex.col && ex.d < 2.6, `ausgestiegen neben dem Stapler (${ex.d.toFixed(2)} m)`);

// ---------- 4. Lkw-Tausch nach heavytruck-Kauf, Palette fährt mit und kommt leer zurück ----------
const tr = await E(async () => {
  const A = __cc, T = A.stations.trucks[0];
  const back = __ff(() => A.eco.truckPhase(A.eco.S.trucks[0]).phase === 'dock'); await __sleep(500);
  const k0 = T.kind, r1 = A.buyUpgrade('bigtruck'), r2 = A.buyUpgrade('heavytruck'); await __sleep(800);
  return { back, k0, ok: r1.ok && r2.ok, kind: T.kind, beds: Object.keys(T.marks).filter(n => n.startsWith('bed_')).length, cap: A.eco.truckCap() };
});
ok(tr.back, 'Lkw 1 wieder im Dock');
ok(tr.ok && tr.k0 === 'std' && tr.kind === 'heavy' && tr.beds === 6 && tr.cap === 6, `Lkw getauscht: ${tr.k0} → ${tr.kind} (${tr.beds} Kistenplätze)`);
const tp = await E(async skip => {
  const A = __cc, VH = A.vehicles, T = A.stations.trucks[0], V3 = A.camera.position.constructor; T.obj.updateMatrixWorld(true);
  const w = n => T.marks[n].p.clone().applyMatrix4(T.obj.matrixWorld), pos = w('bed_4').add(w('bed_5')).multiplyScalar(.5);
  const P = VH.pallets.filter(p => p.id !== skip && p.body).reduce((a, b) => (b.obj.position.y > a.obj.position.y ? b : a));
  A.phys.removeBody(P.body); VH._palBody(P, pos.clone().add(new V3(0, .02, 0)), T.obj.quaternion.clone());
  const r = A.acceptOffer(A.eco.offers()[0].id); await __sleep(300); const cid = r.contract.id; A.cases.remove(A.cases.ofContract(cid));
  const C = A.cases.create(cid, pos.clone().add(new V3(0, .2, 0)), T.obj.quaternion.clone(), { sealed: true, contents: [] }); A.eco.setStatus(cid, 'sealed');
  await __sleep(1500);
  const on = A.stations.casesOnBed(T).length, caseY = C.obj.position.y, palY = P.obj.position.y;
  const d = A.dispatchTruck(0); await __sleep(200);
  const att = P.truck === 0 && !P.body && P.obj.parent === T.obj;
  const back = __ff(() => A.eco.truckPhase(A.eco.S.trucks[0]).phase === 'dock'); await __sleep(800);
  return { on, caseY, palY, d: d.ok && d.n === 1, att, back, ret: P.truck == null && !!P.body && P.obj.parent === A.scene, y: P.obj.position.y, pid: P.id, dbg: JSON.stringify({ p: P.obj.position, t: T.obj.position, vis: P.obj.visible, ch: P.obj.children.length, bt: P.body.translation() }) };
}, jk.id);
ok(tp.on === 1 && tp.caseY > tp.palY + .1, `Kiste auf Palette auf der Pritsche zählt (Kiste y ${tp.caseY.toFixed(2)}, Palette y ${tp.palY.toFixed(2)})`);
ok(tp.d && tp.att, 'Losgeschickt: Palette fährt mit');
ok(tp.back && tp.ret && tp.y > 1, `Palette leer zurück auf der Pritsche (y ${tp.y.toFixed(2)})`);
await look(await E(() => __cc.stations.trucks[0].obj.position.toArray()), -4.6, 3.6, -4.8, 1.2); await shot('12-heavy-truck'); await E(() => { __cc.__free = false; });

// ---------- 5. Speichern / Laden (Stapler fährt mit gehobener Palette, Kiste auf der Karre) ----------
const pre = await E(async pid => {
  const A = __cc, VH = A.vehicles, F = VH.V.forklift, P = VH.pallets.find(p => p.id === pid);
  const r = A.acceptOffer(A.eco.offers()[0].id); await __sleep(300); const C = A.cases.ofContract(r.contract.id); __seal(C); VH.loadCase(VH.V.cart, C);
  A.player.spawn(F.pos.clone().add({ x: 0, y: 0, z: 1.8 }), 0); VH.enter(F);
  const pc = P.obj.position.clone(), fz = -F.M.marks.m_fork.p.z; F.yaw = -Math.PI / 2; F.pos.set(pc.x - fz - .25, 0, pc.z); F.h = 0; VH._apply(F, true); await __sleep(300);
  A.player.keys.KeyR = true; while (F.M.marks.m_fork.p.y + F.h < 1.0) await __sleep(30); A.player.keys.KeyR = false; await __sleep(400);
  const snap = () => ({ v: Object.fromEntries(Object.entries(VH.V).map(([k, V]) => [k, [V.pos.x, V.pos.z, V.yaw, V.h]])), pal: VH.pallets.map(p => [p.id, ...p.obj.position.toArray()]), items: A.items.count() });
  return { ...snap(), py: P.obj.position.y, carry: !!F.carry, carryN: F.carry?.list.length, cart: VH.V.cart.load.length };
}, jk.id);
ok(pre.carry && pre.py > .9 && pre.cart === 1, `vor dem Speichern: Palette auf ${pre.py.toFixed(2)} m, 1 Kiste auf der Karre`);
const post = await E(async pid => {
  const A = __cc; A.save('1'); A.load('1'); await __sleep(1200);
  const VH = A.vehicles, F = VH.V.forklift, P = VH.pallets.find(p => p.id === pid);
  return { v: Object.fromEntries(Object.entries(VH.V).map(([k, V]) => [k, [V.pos.x, V.pos.z, V.yaw, V.h]])), pal: VH.pallets.map(p => [p.id, ...p.obj.position.toArray()]), items: A.items.count(),
    py: P?.obj.position.y, carry: !!F.carry, carryN: F.carry?.list.length, cart: VH.V.cart.load.length, drive: !!VH.drive, ride: !!A.player.ride, col: A.phys.pCol.isEnabled(), dist: Math.hypot(A.player.pos.x - F.pos.x, A.player.pos.z - F.pos.z),
    fell: [...A.items.map.values()].filter(it => it.state === 'free' && it.pose.p.y < -.05).length };
}, jk.id);
const dv = Math.max(...Object.keys(pre.v).map(k => Math.max(...pre.v[k].map((x, i) => Math.abs(x - post.v[k][i])))));
const dp = Math.max(...pre.pal.map(a => { const b = post.pal.find(x => x[0] === a[0]); return b ? Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]) : 9; }));
ok(dv < .01 && post.v.forklift[3] > .9, `Fahrzeuge an gleicher Stelle (max Abweichung ${dv.toFixed(4)}), Gabel ${post.v.forklift[3].toFixed(2)} m`);
ok(post.pal.length === 6 && dp < .03, `6 Paletten an gleicher Stelle (max ${dp.toFixed(3)} m)`);
ok(post.carry && post.carryN === pre.carryN && Math.abs(post.py - pre.py) < .05 && post.items === pre.items && post.cart === 1, `Last wieder an der Gabel (y ${post.py?.toFixed(2)}, ${post.carryN}/${pre.carryN} Körper gekoppelt), ${post.items} Teile, Kiste auf der Karre`);
ok(!post.drive && !post.ride && post.col && post.dist < 2.6, `nach Laden ausgestiegen neben dem Stapler (${post.dist.toFixed(2)} m)`);
ok(post.fell === 0, 'keine Ware durch den Boden gefallen');
await E(() => { __cc.player.pitch = -.1; const F = __cc.vehicles.V.forklift; const d = F.pos.clone().sub(__cc.player.pos); __cc.player.yaw = Math.atan2(-d.x, -d.z); }); await W(400); await shot('13-after-load', true);

// ---------- 6. Hochregal (Halle 2): Palette einlagern (rastet am Platz pal_1_0 ein) und wieder herausholen ----------
const hr = await E(async pid => {
  const A = __cc, VH = A.vehicles, F = VH.V.forklift, P = VH.pallets.find(p => p.id === pid);
  for (const u of ['z_racks', 'hall2', 'hrack1']) A.buyUpgrade(u); await __sleep(800);
  const s = A.zones?.slots?.().find(x => x.kind === 'hrack' && x.mark === 'pal_1_0'); if (!s) return { none: true };
  A.player.spawn(F.pos.clone().add({ x: 0, y: 0, z: 1.8 }), 0); VH.enter(F); await __sleep(200);
  const yaw = Math.atan2(s.front.x, s.front.z), f = { x: -Math.sin(yaw), z: -Math.cos(yaw) }, fz = -F.M.marks.m_fork.p.z;
  // Palettenmitte liegt 25 cm vor der Gabelmitte (siehe oben) → Stapler so, dass sie über dem Platz steht
  F.yaw = yaw; F.pos.set(s.p.x - f.x * (fz + .25), 0, s.p.z - f.z * (fz + .25)); F.v = 0; F.h = s.p.y + .12 - F.M.marks.m_fork.p.y; VH._apply(F, true); await __sleep(400);
  window.__d6 = JSON.stringify({ bt: P.body.translation(), ty: P.body.bodyType(), sl: P.body.isSleeping(), same: F.carry?.list[0].body === P.body, c: !!F.carry, cl: F.carry?.list.map(e => e.kind + (e.ref === P ? '*' : '')), pp: P.obj.position, fp: F.pos, s: s.p, h: F.h });
  const its = [...A.items.map.values()].filter(it => it.state === 'free' && it.pose.p.distanceTo(P.obj.position) < 1.1);
  A.player.keys.KeyF = true; const t0 = performance.now(); while (F.carry && performance.now() - t0 < 6000) await __sleep(20);
  await __sleep(250); A.player.keys.KeyF = false; await __sleep(1200);
  window.__d6b = JSON.stringify({ pp: P.obj.position, c: !!F.carry, h: F.h });
  const placed = { d: Math.hypot(P.obj.position.x - s.p.x, P.obj.position.z - s.p.z), dy: P.obj.position.y - s.p.y, dyn: P.body.bodyType(), minY: Math.min(...its.map(it => it.pose.p.y)) };
  window.__hrackShot = [s.p.x + s.front.x * 3.2 + 1.6, s.p.y + 1.4, s.p.z + s.front.z * 3.2, s.p.x, s.p.y + .3, s.p.z];
  window.__its = its.map(it => it.id); return { placed };
}, jk.id);
if (!hr.none) { await cam(...(await E(() => [window.__hrackShot.slice(0, 3), window.__hrackShot.slice(3)]))); await shot('14-hrack'); await E(() => { __cc.__free = false; }); }
const hr2 = hr.none ? {} : await E(async pid => {
  const A = __cc, VH = A.vehicles, F = VH.V.forklift, P = VH.pallets.find(p => p.id === pid), its = window.__its.map(id => A.items.map.get(id)).filter(Boolean);
  // wieder anheben und rückwärts heraus
  A.player.keys.KeyR = true; await __sleep(700); A.player.keys.KeyR = false; await __sleep(200);
  const took = !!F.carry && F.carry.list.some(e => e.ref === P);
  const p0 = P.obj.position.clone(); A.player.keys.KeyS = true; await __sleep(900); A.player.keys.KeyS = false; await __sleep(900);
  return { took, out: P.obj.position.distanceTo(p0), n: its.length, fell: [...A.items.map.values()].filter(it => it.state === 'free' && it.pose.p.y < -.05).length };
}, jk.id);
if (hr.none) ok(false, 'Hochregal-Platz pal_1_0 fehlt');
else {
  ok(hr.placed.d < .03 && Math.abs(hr.placed.dy) < .06 && hr.placed.dyn === 0 && hr.placed.minY > hr.placed.dy + 1.5, `Palette im Hochregal eingerastet (Abstand ${hr.placed.d.toFixed(3)} m, Höhe ±${Math.abs(hr.placed.dy).toFixed(3)}, Ware min y ${hr.placed.minY.toFixed(2)})`);
  ok(hr2.took && hr2.out > .4 && hr2.fell === 0, `wieder herausgeholt (${hr2.out.toFixed(2)} m), nichts durchgefallen`);
}

// ---------- Einzelne Palette vom Stapel (Leon 03.12.2026): direkt vor dem Stapel stehen, auf eine untere Palette zielen, E ----------
// Früher wurde nur geradeaus vor dem Spieler abgestellt (= dort, wo der Stapel steht) → E tat nichts. Danach hebt der Hubwagen genau eine Palette.
const us = await E(async () => {
  const A = __cc, VH = A.vehicles, V3 = A.camera.position.constructor;
  if (VH.drive) VH.exit(); if (VH.push) VH.release(); await __sleep(300);
  const piles = VH.pallets.filter(p => p.body && p.truck == null).map(p => VH._stackAt(p)).sort((a, b) => b.length - a.length), st = piles[0];
  if (!st || st.length < 3) return { none: st?.length || 0 };
  const top = st[st.length - 1], n0 = st.length, p = st[0].obj.position; let aimed = null;
  for (let a = 0; a < 16 && !aimed; a++) { const yaw = a * Math.PI / 8; A.player.spawn(new V3(p.x + Math.sin(yaw) * 1.5, 0, p.z + Math.cos(yaw) * 1.5), yaw);
    for (const pitch of [-1, -.8, -.6, -.45, -.3]) { A.player.pitch = pitch; A.player.sync(0); A.camera.updateMatrixWorld(true); A.interact.aim(); const t = A.interact.target?.owner?.P; if (t && t !== top && st.includes(t)) { aimed = t; break; } } }
  if (!aimed) return { noAim: true };
  const P = { keys: [], title: '', sub: '' }; VH.onPrompt(A.interact, P);
  VH.onUse(A.interact); await __sleep(1200);
  const n1 = VH._stackAt(st[0]).length, floor = top.obj.position.y < .05 && top.body.bodyType() === 0;
  // Hubwagen unter genau diese Palette
  const V = VH.V.jack, ax = new V3(1, 0, 0).applyQuaternion(top.obj.quaternion), yaw = Math.atan2(-ax.x, -ax.z), f = new V3(-Math.sin(yaw), 0, -Math.cos(yaw));
  const g = top.obj.position.clone().addScaledVector(f, V.M.marks.m_fork.p.z), d = V.S.grip + V.gripZ;
  V.pos.set(g.x, V.pos.y, g.z); V.yaw = yaw; VH._apply(V, true); A.player.spawn(new V3(g.x + Math.sin(yaw) * d, 0, g.z + Math.cos(yaw) * d), yaw); await __sleep(150);
  VH.grab(V); await __sleep(200); VH.cool = 0; VH.onSecondary(A.interact); await __sleep(1300);
  const lifted = top.obj.position.y, pals = (V.carry?.list || []).filter(e => e.kind === 'pallet').length;
  VH.cool = 0; VH.onSecondary(A.interact); await __sleep(900); VH.release();
  return { n0, n1, floor, hint: P.sub, keys: P.keys.map(k => k[0]), lifted, pals };
});
if (us.none != null || us.noAim) ok(false, 'Palettenstapel für den Einzel-Test fehlt/nicht anvisierbar ' + JSON.stringify(us));
else {
  ok(us.keys.includes('E') && /Stapel|Stack/.test(us.hint), `Hinweis am Stapel: „${us.hint}“ [${us.keys.join(',')}]`);
  ok(us.n1 === us.n0 - 1 && us.floor, `E auf eine untere Palette: oberste liegt am Boden (Stapel ${us.n0} → ${us.n1})`);
  ok(us.lifted > .09 && us.pals === 1, `Hubwagen hebt genau 1 Palette (${us.lifted.toFixed(3)} m, ${us.pals} gekoppelt)`);
}

console.log(fails ? 'VEHICLES FAIL' : 'VEHICLES OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
