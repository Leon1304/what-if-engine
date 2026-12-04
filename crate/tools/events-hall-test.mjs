// Hallen-Ereignisse im headless Chromium: jedes Ereignis erzwingen (app.hallEvents.force, einmal über den Planer app.events_.force) und durchspielen, mittendrin
// speichern/laden, Erfolge auslösen, Radio-Nachrichten prüfen, Personal arbeitet nach Nickerchen/Kuchen/Ups weiter. Zeitraffer über app.timeScale.
// Bilder nach work/crate-evhall/ (oder Ausgabeordner).   node crate/tools/events-hall-test.mjs [ausgabeordner]   → endet mit EVENTS-HALL OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-evhall'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m, x) => { console.log((c ? '✓ ' : '✗ ') + m + (x !== undefined && !c ? '  ' + JSON.stringify(x) : '')); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 300) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
// Spielzeit vorspulen (Zeitraffer, echte Bilder)
const adv = async (sec, scale = 10) => { await E(([s, k]) => { window.__tEnd = __cc.eco.S.time + s; __cc.timeScale = k; }, [sec, scale]); await page.waitForFunction(() => __cc.eco.S.time >= window.__tEnd, null, { timeout: 120000, polling: 100 }); await E(() => { __cc.timeScale = 1; }); };
const shot = async (name, eye, at) => { await E(([e, a]) => { __cc.pause(true); __cc.camera.position.set(...e); __cc.camera.lookAt(...a); }, [eye, at]); await W(450); await page.screenshot({ path: path.join(out, name + '.png') }); await E(() => __cc.pause(false)); console.log('  📷 ' + path.join(out, name + '.png')); };

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.ui.tut?.skip?.(); __cc.pause(false); __cc.cine?.introAt?.(999);
  const P = __cc.player; P.enabled = false; P.sync = () => {}; P.spawn(new __cc.camera.position.constructor(-13, 0, 9.4), 0);
  const e = __cc.eco; e.S.money = 500000; e.S.xp = 3000; e.S.tut = 99;
  window.__H = () => __cc.eco.S.hx; window.__R = () => __cc.hallEvents;
  window.__ev = []; __cc.on((n, d) => window.__ev.push(n));
  __cc.randomEvents.E.gap = 1e12;   // gemeinsamer Planer würfelt im Test nicht (Laden-/Unterwelt-Ereignisse haben eigenen Test); force geht weiter
});
await W(800);

// ---------- Grundlagen ----------
const base = await E(() => ({ defs: [...__R().defs.keys()], hx: !!__H(), auto: __R().auto, props: __cc.world.stations.filter(s => /fusebox|emerg|radio|whiteboard/.test(s.type)).length, tab: !!__cc.ui.extTabs?.find(x => x.id === 'board') }));
ok(['pigeons', 'cat', 'power', 'leak', 'wrongDelivery', 'truckStuck', 'lostDriver', 'storm', 'snow', 'nap', 'cake', 'oops', 'inspector', 'loudRadio'].every(id => base.defs.includes(id)), 'Planer kennt alle 14 Hallen-Ereignisse', base.defs);
ok(base.hx && base.props >= 8 && base.tab, 'Zustand eco.S.hx, Sicherungskasten/Notlichter/Radios/Whiteboard stehen, Pinnwand-Reiter', base);
ok(base.auto === false, 'Hallen-Ereignisse würfeln unter Testautomatik nicht von selbst');
let r = await E(() => { const L = __cc.events_.list(), ids = ['pigeons', 'cat', 'power', 'leak', 'wrongDelivery', 'truckStuck', 'lostDriver', 'storm', 'snow', 'nap', 'cake', 'oops', 'inspector', 'loudRadio'];
  return { all: ids.every(id => L.includes(id)), shop: L.includes('vip'), when: ids.filter(id => __cc.randomEvents.defs.get(id).when(__cc.randomEvents._ctx())) }; });
ok(r.all && r.shop && !r.when.length, 'Alle 14 beim gemeinsamen Planer (events.js) angemeldet, unter Testautomatik nie gewürfelt', r);
r = await E(() => { __R().auto = true; const S = __cc.eco.S, P = __cc.evWeather._plan(), t0 = P.storm; P.storm = S.time - 1; __cc.evWeather.update(); const on = __R().isOn('storm'); __R().stop('storm'); __cc.weather.set(0, 0); P.storm = t0; __R().auto = false; return on; });
ok(r, 'Gewitter kommt nach Vorhersage von selbst (ohne Würfeln)', r);
// Planer würfelt (auto) nicht im Tutorial
const tutBlock = await E(() => { const R = __R(), S = __cc.eco.S, t0 = S.tut; S.tut = 0; const c = R.ctx(); S.tut = t0; return c.tutorial; });
ok(tutBlock, 'Planer erkennt das Tutorial (keine Ereignisse)');

// ---------- Tauben ----------
r = await E(() => { const ok = __R().force('pigeons'); const H = __H(); return { ok, n: H.pig?.birds.length }; });
ok(r.ok && r.n >= 3, 'Tauben fliegen ein', r);
await adv(8);
r = await E(() => {
  const EH = __cc.evHall, H = __H(), b = H.pig.birds[0], st = __cc.stations.racks[b.r];
  // Ware ins oberste Fach unter die Taube → Kot trifft sie
  const slots = __cc.zones.slots().filter(s => s.st === st).sort((a, c) => c.p.y - a.p.y), it = __cc.items.create('a:a9');
  __cc.items.free(it, slots[0].p.clone().setY(slots[0].p.y + .05), new it.pose.q.constructor()); __cc.zones.placeInto(slots[0].id, it);
  b.x = +(it.pose.p.clone().applyMatrix4(st.obj.matrixWorld.clone().invert()).x).toFixed(2);
  EH._poop(b, EH._perch(b, it.pose.p.clone()));
  window.__dirtyId = it.id;
  const modes = H.pig.birds.map(x => EH._pigAt(x, __cc.eco.S.time, {}).mode);
  return { dirty: !!H.dirty[it.id], modes, perch: EH._perch(b, it.pose.p.clone()).y };
});
ok(r.dirty, 'Taubenkot macht Ware darunter schmutzig', r);
ok(r.modes.every(m => m === 'sit' || m === 'peck'), 'Tauben sitzen auf den Regalen', r.modes);
await shot('pigeons', [-7, 2.6, -5.2], [-7, 2.3, -9.3]);
r = await E(() => { const EH = __cc.evHall, H = __H(); EH._clapAt({ origin: __cc.camera.position.clone(), dir: EH._perch(H.pig.birds[0], __cc.camera.position.clone()).sub(__cc.camera.position).normalize() }); return H.pig.birds.filter(b => b.t1).length; });
ok(r >= 1, 'Klatschen (E) verscheucht Tauben', r);
// Abwischen + Reklamation beim Bezahlen
r = await E(() => {
  const EH = __cc.evHall, H = __H(), it = __cc.items.map.get(window.__dirtyId), m0 = __cc.eco.S.money;
  H.pen[999] = { n: 37, m: [] }; __cc.events('paid', { contracts: [{ id: 999 }], pay: 0 });
  const fine = m0 - __cc.eco.S.money;
  const used = EH._use({ tStation: () => null, tItem: () => it, handCount: () => 0 });
  return { fine, used, clean: !H.dirty[it.id] };
});
ok(r.fine === 37 && r.used && r.clean, 'Reklamation bei Bezahlung, Abwischen mit E', r);
await adv(10);
r = await E(() => ({ on: __R().isOn('pigeons'), pig: !!__H().pig }));
ok(!r.on && !r.pig, 'Tauben fliegen ab, Ereignis endet', r);

// ---------- Katze ----------
r = await E(() => { const ok = __R().force('cat'); return { ok, st: __H().cat?.st }; });
ok(r.ok && r.st === 'visit', 'Katze kommt herein', r);
await adv(14);
await shot('cat_visit', ...await E(() => { const p = __cc.evHall.cat.obj.position; return [[p.x + 1.4, 1.1, p.z + 1.4], [p.x, .25, p.z]]; }));
r = await E(() => {
  const EH = __cc.evHall; EH._catFeed(); const trust = __H().cat.trust;
  EH.adopt('Gabel'); const C = __H().cat;
  return { trust, st: C.st, name: C.name, bed: !!__cc.world.stations.find(s => s.type === 'catbed'), bowl: !!__cc.world.stations.find(s => s.type === 'catbowl') };
});
ok(r.trust === 1 && r.st === 'adopted' && r.name === 'Gabel' && r.bed && r.bowl, 'Katze füttern, adoptieren (Name, Korb, Napf)', r);
// Wohnkatze jagt Tauben
await E(() => __R().force('pigeons')); await adv(25);
r = await E(() => ({ hunts: __H().st.catHunts || 0, pig: __H().pig ? __H().pig.birds.filter(b => !b.t1).length : 0 }));
ok(r.hunts >= 1, 'Adoptierte Katze jagt Tauben', r);
r = await E(() => { const m0 = JSON.stringify(__H().mood); __cc.evHall._catFeed(); return { pets: __H().st.catPets, ev: window.__ev.includes('catPet') }; });
ok(r.pets === 1 && r.ev, 'Streicheln (E) → catPet (Laune Personal)', r);
await shot('cat_home', ...await E(() => { const C = __H().cat, b = C.bed; return [[b[0] + 2.2, 1.4, b[1] + 1.4], [b[0], .2, b[1]]]; }));

// ---------- Stromausfall ----------
r = await E(() => { const ok = __R().force('power'); return { ok, out: __cc.power.out, ev: window.__ev.includes('powerOut') }; });
ok(r.ok && r.out && r.ev, 'Stromausfall: app.power.out + Ereignis powerOut', r);
await adv(3);
r = await E(() => { const L = __cc.world.lights.filter(l => l.userData.base > 0); const em = __cc.evHall.emerg.map(s => s._L?.intensity || 0);
  __cc.evHall._key('KeyN', { tItem: () => null }); __cc.evHall._torchFrame();
  return { lit: L.filter(l => l.intensity > .01).length, n: L.length, em: Math.min(...em), torch: __cc.evHall.torch.intensity }; });
ok(r.lit === 0 && r.em > 0 && r.torch > 1, 'Hallenlicht aus, Notlicht an, Taschenlampe (F)', r);
await shot('power_out', [-12.6, 1.7, -7.6], [-14.55, 1.4, -10.88]);
r = await E(() => { const EH = __cc.evHall, ia = { tStation: () => EH.box }; EH._use(ia); const door = __H().power.door; EH._use(ia); return { door, out: __cc.power.out, ev: window.__ev.includes('powerOn') }; });
ok(r.door === 1 && !r.out && r.ev, 'Sicherungskasten: Tür auf, Hebel hoch → Strom da', r);
await adv(4);
r = await E(() => { const L = __cc.world.lights.filter(l => l.userData.base > 0); __cc.evHall._key('KeyN', { tItem: () => null }); return { lit: L.filter(l => l.intensity > .01).length, n: L.length, on: __R().isOn('power') }; });
ok(r.lit > 0 && !r.on, 'Licht wieder an, Ereignis vorbei', r);

// ---------- Dachleck ----------
await E(() => __cc.weather.set(.9, 1));
r = await E(() => { const ok = __R().force('leak'); const L = __H().leak; return { ok, L: L && { x: L.x, z: L.z, y0: L.y0 }, bucket: [...__cc.items.map.values()].some(i => i.key === 't:bucket') }; });
ok(r.ok && r.L && r.bucket, 'Dachleck bei Regen, Eimer liegt bereit', r);
await adv(16);
r = await E(() => { const L = __H().leak; return { pud: L.pud, hits: L.hits, wet: Object.keys(__H().wet).length }; });
ok(r.pud > 0 || r.hits > 0, 'Tropfen treffen Ware bzw. bilden eine Pfütze', r);
await shot('leak', ...await E(() => { const L = __H().leak; return [[L.x + 1.5, 1.9, L.z + 2.6], [L.x, .9, L.z]]; }));
// Eimer unter die Tropfen
r = await E(() => {
  const L = __H().leak, b = [...__cc.items.map.values()].find(i => i.key === 't:bucket'), g = __cc.evHall._leakLand();
  for (const it of [...__cc.items.map.values()]) if (it !== b && it.state !== 'gone' && Math.hypot(it.pose.p.x - L.x, it.pose.p.z - L.z) < .3) __cc.items.remove(it);
  __cc.items.free(b, new b.pose.p.constructor(L.x, .2, L.z), new b.pose.q.constructor()); return { y: g.y };
});
await adv(12);
r = await E(() => __H().leak.caught);
ok(r > 0, 'Eimer fängt die Tropfen', r);
// Speichern/Laden mitten im Dachleck (Katze, Leck, Laune bleiben)
r = await E(() => { __cc.save('evtest'); const a = JSON.stringify({ leak: __H().leak, cat: __H().cat.name }); __cc.load('evtest'); __cc.ui.play?.(); __cc.pause(false); __cc.player.enabled = false;
  const b = JSON.stringify({ leak: __H().leak, cat: __H().cat.name }); return { same: a === b, on: __R().isOn('leak'), bed: !!__cc.world.stations.find(s => s.type === 'catbed'), active: __R().active() }; });
ok(r.same && r.on && r.bed, 'Speichern/Laden mitten im Ereignis: Zustand + laufendes Ereignis + Katzenkorb bleiben', r);
await W(400);
r = await E(() => { const res = __cc.evHall.callRoofer(); return { ok: res.ok, vis: __H().vis?.length || 0 }; });
ok(r.ok && r.vis === 1, 'Dachdecker über die Pinnwand bestellt (Besucher läuft)', r);
await adv(30);
await shot('roofer', ...await E(() => { const L = __H().leak; return [[L.x + 2.4, 1.8, L.z + 3.2], [L.x, 1, L.z]]; }));
await adv(40);
r = await E(() => ({ on: __H().leak?.on, fixed: __H().st.roofFixed }));
ok(!r.on && r.fixed === 1, 'Dach geflickt', r);
await E(() => { __cc.weather.set(0, 0); __cc.evVisit.remove('roofer'); });

// ---------- Fehllieferung (zurückschicken) ----------
r = await E(() => { const o = __cc.order({ 'a:a9': 3 }); const ok = __R().force('wrongDelivery'); o.order.at = __cc.eco.S.time + 1; return { ok, o: o.ok, id: o.order.id }; });
ok(r.ok && r.o, 'Fehllieferung scharf, Bestellung unterwegs', r);
await adv(3);
r = await E(() => { const W0 = __H().wrong; return { st: W0?.st, q: (__cc.stations.chuteQueue.filter(q => q.key === 'x:rubberchicken').length + [...__cc.items.map.values()].filter(i => i.key === 'x:rubberchicken').length + (__cc.bulk?.runs || []).filter(R => !R.dropped).reduce((a, R) => a + R.keys.filter(k => (k.key || k) === 'x:rubberchicken').length, 0)) }; });
ok(r.st === 'here' && r.q === 40, '40 Gummihühner statt der Bestellung', r);
await E(() => { __cc.stations.releaseChute?.(); }); await adv(25);
await shot('chickens', ...await E(() => { const it = [...__cc.items.map.values()].find(i => i.key === 'x:rubberchicken' && i.state === 'free'); const p = it ? it.pose.p : __cc.world.spots.spot_chute?.p || { x: 0, y: 0, z: 0 }; return [[p.x + 2, 1.7, p.z + 2], [p.x, .3, p.z]]; }));
r = await E(() => { const n0 = __cc.eco.S.orders.length, res = __cc.evAct('wrongReturn'); return { res, orders: __cc.eco.S.orders.length - n0, left: (__cc.stations.chuteQueue.filter(q => q.key === 'x:rubberchicken').length + [...__cc.items.map.values()].filter(i => i.key === 'x:rubberchicken').length + (__cc.bulk?.runs || []).filter(R => !R.dropped).reduce((a, R) => a + R.keys.filter(k => (k.key || k) === 'x:rubberchicken').length, 0)) }; });
ok(r.res.ok && r.orders === 1 && r.left === 0, 'Zurückschicken: Hühner weg, richtige Lieferung neu bestellt', r);
await adv(2);
ok(!(await E(() => __R().isOn('wrongDelivery'))), 'Fehllieferung erledigt');
// ---------- Fehllieferung (behalten) + Gummihuhn quietscht + Laden ----------
await E(() => { const o = __cc.order({ 'a:a9': 2 }); __R().force('wrongDelivery'); o.order.at = __cc.eco.S.time + 1; });
await adv(3);
r = await E(() => { const m0 = __cc.eco.S.money, res = __cc.evAct('wrongKeep'); const it = __cc.stations.chuteQueue.length; return { res, refund: __cc.eco.S.money - m0, sellable: __cc.eco.shopSellable('x:rubberchicken'), inKinds: __cc.eco.shopKinds().includes('x:rubberchicken'), price: __cc.eco.shopPrice('x:rubberchicken') }; });
ok(r.res.ok && r.refund > 0 && r.sellable && !r.inKinds && r.price === 15, 'Behalten: Teil-Erstattung, Gummihuhn im Laden verkäuflich (15 $, nur aus dem Regal)', r);
r = await E(() => { const ET = __cc.evTruck, it = __cc.items.create('x:rubberchicken'); __cc.items.free(it, new it.pose.p.constructor(-10, .3, 3), new it.pose.q.constructor()); const s0 = __H().st.squeaks || 0; ET._use({ tTruck: () => null, tItem: () => it, target: {} }); __cc.events('throw', { key: 'x:rubberchicken' }); return { sq: (__H().st.squeaks || 0) - s0, thr: __H().st.chickenThrows }; });
ok(r.sq === 1 && r.thr === 1, 'Gummihuhn quietscht (E drücken, werfen)', r);

// ---------- Lkw steckt fest ----------
r = await E(() => { const ok = __R().force('truckStuck', { now: true, i: 0 }); return { ok, X: __cc.evTruck.stuckInfo() }; });
ok(r.ok && r.X, 'Lkw steckt im Tor', r);
await adv(6);
r = await E(() => { const tr = __cc.eco.S.trucks[0]; return { e: +(__cc.eco.S.time - tr.t0).toFixed(2), st: tr.status }; });
ok(Math.abs(r.e - 1.2) < .2 && r.st === 'out', 'Lkw bleibt im Tor stehen (Fahrt verschiebt sich)', r);
await shot('truck_stuck', ...await E(() => { const T = __cc.stations.trucks[0].obj.position; return [[T.x - 5, 2.4, T.z + 5], [T.x, 1.2, T.z]]; }));
r = await E(() => { const ia = __cc.interact, T = __cc.stations.trucks[0], keep = ia.tTruck; ia.tTruck = () => T; ia.eHeld = true; window.__keepT = keep; return 1; });
await adv(5, 4);
r = await E(() => { const ia = __cc.interact; ia.tTruck = window.__keepT; ia.eHeld = false; return { st: __H().stuck?.st ?? null, pushes: __H().st.pushStarts, on: __R().isOn('truckStuck') }; });
ok(r.pushes === 1 && !r.on, 'Anschieben (E halten) → Lkw fährt', r);

// ---------- Verirrter Fahrer ----------
r = await E(() => { const o = __cc.order({ 'a:a9': 1 }); o.order.at = __cc.eco.S.time + 30; const at0 = o.order.at; const ok = __R().force('lostDriver'); return { ok, d: o.order.at - at0, id: o.order.id }; });
ok(r.ok && r.d >= 40, 'Fahrer verfährt sich (Lieferung später)', r);
await adv(r.d + 35);
r = await E(() => ({ done: !!__H().lost?.done || !__R().isOn('lostDriver'), honk: window.__ev.includes('deliveryReady') }));
ok(r.done && r.honk, 'Lieferung kommt doch noch (Hupe)', r);

// ---------- Gewitter ----------
r = await E(() => { const ok = __R().force('storm'); return { ok, rain: __cc.weather.rain }; });
ok(r.ok && r.rain > .5, 'Gewitter: starker Regen', r);
r = await E(() => { const E2 = __cc.evWeather, X = __H().wx.st; const s = E2._strike(0, X.t0); __cc.eco.S.time = s.t + .03; E2._stormFrame(); const f = E2.flash, k = E2.flick(s.t + .1); return { f, k, d: s.d }; });
ok(r.f > .5 && r.k < 1, 'Blitz (Bildschirm + Licht zuckt)', r);
await shot('storm', [20, 2, 8], [30, 6, -4]);
await adv(10);
r = await E(() => ({ k: __H().wx.st?.k || 0 }));
ok(r.k >= 1, 'Einschläge laufen durch (Donner, ggf. Stromausfall)', r);
await E(() => { __R().stop('storm'); __R().stop('power'); if (__cc.power.out) __cc.evHall._powerOn('test'); __cc.weather.set(0, 0); });

// ---------- Schnee ----------
r = await E(() => { const ok = __R().force('snow'); return { ok }; });
await adv(80);
r = await E(() => { const E2 = __cc.evWeather; return { k: E2.snowK(), fall: E2.fallK(), slipOut: E2._slipAt({ x: 24, z: 4 }), slipIn: E2._slipAt({ x: 0, z: 0 }) }; });
ok(r.k > .9 && r.slipOut > .5 && r.slipIn === 0, 'Schnee: Decke im Hof, draußen glatt, drinnen nicht', r);
await shot('snow', [24, 2.2, 10], [30, 0, -2]);
r = await E(() => { const P = __cc.player, E2 = __cc.evWeather; P.pos.set(24, 0, 4); P.yaw = 0; for (let i = 0; i < 3; i++) { P.yaw = i * 2; E2._shovel(); } return { clr: __H().wx.sn.clr.length, slip: E2._slipAt({ x: 24, z: 3.1 }) }; });
ok(r.clr >= 1, 'Schippen macht freie Stellen', r);
r = await E(() => __cc.evWeather.forecast().map(x => x.k));
ok(r.includes('snow') && r.includes('storm'), 'Wettervorhersage (Pinnwand) kennt Gewitter + Schnee', r);
await E(() => { __R().stop('snow'); __cc.player.spawn(new __cc.camera.position.constructor(-13, 0, 9.4), 0); });

// ---------- Personal: Nickerchen, Kuchen, Ups ----------
await E(() => { for (const r2 of ['stocker', 'packer']) __cc.eco.hire(r2); __cc.eco.S.upgrades.jack = 1; __cc.refresh(); });   // Hubwagen-Ausbau → Palettenstapel zum Schlafen
await adv(4);
r = await E(() => { const ok = __R().force('nap'); return { ok, nap: __H().nap }; });
ok(r.ok && r.nap, 'Nickerchen beginnt', r);
await adv(20); await page.waitForFunction(() => { __cc.timeScale = 10; return __cc.evStaff._napW()?.act?.kind === 'nap'; }, null, { timeout: 60000, polling: 200 }).catch(() => {}); await E(() => { __cc.timeScale = 1; });
r = await E(() => { const w = __cc.evStaff._napW(); return w ? { act: w.act?.kind, job: w.jobKind, x: w.pos.x, z: w.pos.z, h: w.act?.h } : null; });
ok(r && r.act === 'nap' && r.h > .5, 'Figur schläft auf den Paletten (Zs, Schnarchen)', r);
if (r) await shot('nap', [r.x - .6, 2.2, r.z - 2.2], [r.x, .6, r.z]);
r = await E(() => { const w = __cc.evStaff._napW(); __cc.evStaff._wake(w, true); __R().stop('nap'); window.__napW = w.id; return { job: w.jobKind, woke: __H().st.wokeUp }; });
ok(r.woke === 1 && r.job !== 'nap', 'Wecken mit E', r);
await adv(3);
r = await E(() => { const w = __cc.staff.workers.find(x => x.id === window.__napW); return { job: w.jobKind, task: w.task }; });
ok(r.job && r.job !== 'nap', 'Geweckte Figur arbeitet weiter (neuer Auftrag)', r);
r = await E(() => { const res = __cc.events_.force('cake');   // über den gemeinsamen Planer (events.js) → Brücke startet das Hallen-Ereignis
  const ok = res.ok && __R().isOn('cake') && __cc.randomEvents.E.cur?.id === 'cake'; return { ok, cake: !!__cc.evStaff.cake, m0: __cc.evStaff.mood(__cc.staff.workers[0]) }; });
ok(r.ok && r.cake, 'Geburtstagskuchen im Pausenraum', r);
await adv(12);
await shot('cake', [-11.8, 1.7, 4.4], [-13.9, .8, 2.4]);
await adv(20);
r = await E(() => ({ m: __cc.evStaff.mood(__cc.staff.workers[0]), on: __R().isOn('cake'), jobs: __cc.staff.workers.map(w => w.jobKind), sp: __cc.evStaff.info().speeds }));
ok(!r.on && r.m > 70 && !r.jobs.includes('party') && r.sp.every(s => s > 1), 'Nach dem Kuchen: Laune hoch, Tempo > 1, alle wieder bei der Arbeit', r);
r = await E(() => { const w = __cc.staff.workers.find(x => x.role === 'stocker'), it = __cc.items.create('a:a45'); __cc.items.stash(it, 'staff', { who: w.id }); w.carry.push(it); __cc.staff._carryView(w); window.__oopsIt = it.id;
  const ok = __R().force('oops'); return { ok, carry: w.carry.length, st: it.state }; });
ok(r.ok && r.carry === 0 && r.st === 'free', 'Ups: Ware fällt herunter', r);
await adv(25);
r = await E(() => { const it = __cc.items.map.get(window.__oopsIt); return { st: it?.state, loose: __cc.staff.loose.has(window.__oopsIt), slot: !!it && __cc.zones.slots().some(s => __cc.zones.itemsIn(s).includes(it)) }; });
ok(r.st && (r.st !== 'free' || r.loose || r.slot), 'Lagerist kümmert sich um die heruntergefallene Ware', r);

// ---------- Sicherheitsprüfung ----------
r = await E(() => { for (let i = 0; i < 4; i++) { const it = __cc.items.create('a:a9'); __cc.items.free(it, new it.pose.p.constructor(2 + i * .5, .1, 3), new it.pose.q.constructor()); } const ok = __R().force('inspector'); return { ok, vis: __H().vis?.length }; });
ok(r.ok && r.vis >= 1, 'Prüfer kommt (Helm, Klemmbrett)', r);
await adv(12);
await shot('inspector', ...await E(() => { const w = __cc.evVisit.fig('inspector'); const p = w.pos; return [[p.x + 2, 1.7, p.z + 2], [p.x, 1, p.z]]; }));
await page.waitForFunction(() => { __cc.timeScale = 10; return !__H().insp; }, null, { timeout: 120000, polling: 200 });
await E(() => { __cc.timeScale = 1; });
r = await E(() => ({ last: __H().inspLast, log: __cc.eco.S.log.filter(l => /insp_/.test(l.why || '')).map(l => l.why), ev: window.__ev.includes('inspection') }));
ok(r.last && r.last.defects.includes('floor') && r.log.length >= 1 && r.ev, 'Prüfbericht: Mängel (Ware am Boden) mit Strafe im Logbuch', r);

// ---------- Radio ----------
r = await E(() => { const R2 = __cc.evRadio, ia = { tStation: () => R2.rb }; if (R2.R.on.break >= 0) R2._use(ia); R2._use(ia); R2._next('break'); R2._next('break'); const heard = R2.R.heard & 7;   // E an, R Sender 1, 2
  __cc.events('raidStart', { fine: 1 }); __cc.events('vipArrive', {}); const news = R2.R.news.map(n => n.k); const txt = R2._host(2); return { heard, news, txt, on: R2.R.on.break }; });
ok(r.heard === 7 && r.news.includes('raid') && r.news.includes('vip') && r.txt.length > 10, 'Radio: E an, R wechselt Sender (0–2 gehört), Nachrichten reagieren auf das Spiel', r);
r = await E(() => { const ok = __R().force('loudRadio'); const R2 = __cc.evRadio; const loud = R2.R.loud > 0; R2._use({ tStation: () => R2.rb }); return { ok, loud, after: R2.R.loud, down: window.__ev.includes('radioDown') }; });
ok(r.ok && r.loud && !r.after && r.down, 'Radio zu laut → E dreht leiser', r);
await shot('break_radio_board', [-12.2, 1.7, 2.6], [-15.5, 1.3, 1.3]);

// ---------- Erfolge ----------
r = await E(() => { const H = __H(), xp0 = __cc.eco.S.xp; H.st.chickensSold = 25; H.st.pigScared = 20; __cc.achievements.update(); return { have: Object.keys(H.ach), xp: __cc.eco.S.xp - xp0, n: __cc.achievements.list().length }; });
ok(r.have.includes('chickenMogul') && r.have.includes('pigeonWhisperer') && r.xp >= 90 && r.n >= 25 && r.n <= 40, 'Erfolge: freigeschaltet, XP, 25–40 Stück', r);
r = await E(() => { __cc.save('evtest'); __cc.load('evtest'); __cc.ui.play?.(); __cc.pause(false); __cc.player.enabled = false; return Object.keys(__H().ach); });
ok(r.includes('chickenMogul'), 'Erfolge bleiben nach dem Laden', r);
// Pinnwand im Laptop
r = await E(() => { const html = __cc.ui.extTabs.find(x => x.id === 'board').render(); return { len: html.length, ach: (html.match(/eb-ach/g) || []).length }; });
ok(r.len > 2000, 'Pinnwand zeichnet (Wetter, Vorfälle, Prüfbericht, Katze, Logbuch, Erfolge)', r);

// ---------- Personal arbeitet weiter ----------
r = await E(() => __cc.staff.workers.map(w => ({ role: w.role, job: w.jobKind, act: w.act?.kind })));
ok(r.length >= 2 && r.every(w => w.job !== 'nap' && w.job !== 'party' && w.act !== 'nap'), 'Personal nach allen Eigenheiten wieder normal', r);
r = await E(() => __R().active());
console.log('  noch aktiv: ' + JSON.stringify(r));

await browser.close(); srv.close();
console.log(fails ? `EVENTS-HALL FAIL (${fails})` : 'EVENTS-HALL OK');
process.exit(fails ? 1 : 0);
