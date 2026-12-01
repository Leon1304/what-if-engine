// Laden-Test im headless Chromium (crate/LABOR.md §3): Rollgitter zu ohne Ausbau → Laden kaufen → Ladenfächer (Etikett, Ware) →
// Kundschaft kommt von selbst (Rate) → Verkauf per Spieler-RMB (echter Weg: Hand, Zielen) und per API → Geld steigt → zu teuer / Geduld → verärgert
// → Verkäufer (clerk) bedient aus den Fächern → Speichern/Laden (Kunden nicht gespeichert, Fächer bleiben) → Warenbilanz. Bilder nach work/crate-shop/.
//   node crate/tools/shop-test.mjs [ausgabeordner]   → endet mit SHOP OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-shop'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const until = async (f, ms, what, a) => { try { await page.waitForFunction(f, a, { timeout: ms, polling: 50 }); return true; } catch (e) { ok(false, 'Zeitüberschreitung: ' + what); console.log('  ' + JSON.stringify(await E(() => __cc.shop.state()))); return false; } };
const shot = async (name, cam) => {
  await E(c => { if (c) { __cc.pause(true); __cc.camera.position.set(...c.p); __cc.camera.lookAt(...c.l); } }, cam);
  await W(450); await page.screenshot({ path: path.join(out, name + '.png') }); console.log('  📷 ' + path.join(out, name + '.png'));
  if (cam) await E(() => __cc.pause(false));
};
// Blick von außen auf Fenster + Schlange
const outside = () => E(() => { const S = __cc.world.spots, w = S.spot_shop_window.p, c = S.spot_shop_counter.p, d = w.clone().sub(c).setY(0).normalize(), side = new w.constructor(-d.z, 0, d.x);
  return { p: w.clone().addScaledVector(d, 4.2).addScaledVector(side, 2.2).setY(2.1).toArray(), l: w.clone().addScaledVector(d, .6).setY(1.2).toArray() }; });

await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  __cc.eco.S.money = 500000; __cc.eco.S.xp = 20000; __cc.buyUpgrade('z_lab');
  window.__mk = key => __cc.items.create(key);
  window.__units = () => { const u = {}; for (const it of __cc.items.map.values()) if (it.state !== 'gone' && /^[dw]:/.test(it.key)) u[it.key] = (u[it.key] || 0) + 1; return u; };
});
const closed = await E(() => ({ open: __cc.shop.open, vis: __cc.shop.grp.visible, real: !!__cc.shop.real, sign: __cc.shop.sign.visible, slots: __cc.shop.slots().length, rate: __cc.eco.customerRate?.({}) }));
ok(closed.open < .05 && (closed.real ? !closed.vis && !closed.slots : closed.sign) && !closed.rate, 'ohne Ausbau: ' + (closed.real ? 'shop.glb unsichtbar, keine Fächer' : 'Rollgitter zu, Schild „bald“') + ', keine Kundschaft');
await shot('01-zu', await outside());
const b = await E(() => ['shop', 'shop_neon', 'shop_case', 'shop_cam'].map(id => [id, __cc.buyUpgrade(id).ok]));
ok(b.every(x => x[1]), 'Ausbauten shop, shop_neon, shop_case, shop_cam gekauft');
await W(2500);
const st1 = await E(() => __cc.shop.state());
ok(st1.open && st1.slots.length >= 6, `Laden offen, ${st1.slots.length} Ladenfächer (inkl. Vitrine)`);

// Fächer bestücken (Fach-API: Etikett + Ware) – Blue Ice, Pink Panther, 9-mm-Munition
const fill = await E(() => {
  const Z = __cc.zones, sl = __cc.shop.slots(), plan = [['d:ice', 8], ['d:pills_p', 6], ['a:a9', 4]];
  return plan.map(([k, n], i) => { const s = sl[i]; Z.labelSlot(s.id, k); let m = 0; for (let j = 0; j < n; j++) if (Z.placeInto(s.id, __mk(k))) m++; return [s.id, k, m, Z.itemsIn(s).length]; });
});
ok(fill.every(f => f[2] === f[3] && f[2] > 0), 'Ladenfächer bestückt: ' + JSON.stringify(fill));
await W(1200);
const st2 = await E(() => __cc.shop.state());
ok(st2.stock.length === 3 && st2.rate > 0, `Sortiment ${st2.stock.map(s => s.key + '×' + s.n).join(', ')} · ${st2.rate.toFixed(2)} Kunden/min`);
ok(await E(() => __cc.zones.plaques.size > 0 && [...__cc.zones.plaques.keys()].some(k => __cc.shop.slots().some(s => s.id === k))), 'Etiketten (mit Warenbild) an den Ladenfächern');
{ const g = await E(() => { const s = __cc.shop.slots()[1]; return { p: s.p.clone().addScaledVector(s.front, 1.8).setY(s.p.y + .5).toArray(), l: s.p.toArray() }; }); await shot('02-faecher', g); }

// Kundschaft kommt von selbst
await E(() => { __cc.timeScale = 6; });
await until(() => __cc.shop.customers.length > 0, 90000, 'erster Kunde');
await until(() => __cc.shop.customers.some(c => c.st === 'window'), 60000, 'Kunde am Fenster');
await E(() => { __cc.timeScale = 1; });
await W(500);
await shot('03-kundschaft', await outside());

// Verkauf durch den Spieler: Ware in die Hand, hinter der Theke auf den Kunden zielen, RMB
const sale = await E(async () => {
  const S = __cc.shop, c = S.front(), ia = __cc.interact, P = __cc.player, cp = __cc.world.spots.spot_shop_counter.p;
  for (const x of [...ia.hand]) __cc.items.remove(x); ia.hand = [];
  for (let i = 0; i < c.qty; i++) { const it = __mk(c.want); __cc.items.stash(it, 'hand'); ia.hand.push(it); } ia._view();
  P.spawn(cp.clone(), Math.atan2(-(c.w.pos.x - cp.x), -(c.w.pos.z - cp.z))); P.pitch = -.12; P.sync(0);
  await new Promise(r => setTimeout(r, 300));
  ia.aim(); const prompt = ia.prompt(); const m0 = __cc.eco.S.money, want = c.want, qty = c.qty;
  ia.secondary();
  return { want, qty, prompt: prompt.title + ' / ' + prompt.sub + ' / ' + prompt.keys.map(k => k.join(':')).join(','), earned: __cc.eco.S.money - m0, hand: ia.hand.length, st: c.st, mood: c.mood };
});
ok(sale.earned > 0 && sale.hand === 0 && sale.st === 'leave' && sale.mood === 'happy', `Spieler verkauft ${sale.qty}× ${sale.want} per RMB: +$${sale.earned} (${sale.prompt})`);
await W(600); await page.screenshot({ path: path.join(out, '04-theke.png') }); console.log('  📷 ' + path.join(out, '04-theke.png'));

// Verkauf per API, Geld steigt; zu teuer → Ablehnung; Geduld abgelaufen → verärgert
await E(() => { for (const c of [...__cc.shop.customers]) __cc.shop._drop(c); });
const api = await E(async () => {
  const S = __cc.shop, eco = __cc.eco, wait = c => new Promise(r => { const t0 = Date.now(), f = () => c.st === 'window' || Date.now() - t0 > 30000 ? r() : setTimeout(f, 50); f(); });
  __cc.timeScale = 4;
  const c1 = S.spawn({ want: 'd:pills_p', qty: 2, patience: 200, maxF: 1.5 }); await wait(c1);
  const m0 = eco.S.money, r1 = S.give(c1, [__mk('d:pills_p'), __mk('d:pills_p')]);
  eco.setShopPrice('d:ice', 1.5);
  const c2 = S.spawn({ want: 'd:ice', qty: 1, patience: 200, maxF: 1.0 }); await wait(c2);
  const it = __mk('d:ice'), r2 = S.give(c2, [it]); __cc.items.remove(it);
  eco.setShopPrice('d:ice', 1);
  const miss0 = eco.S.stats.shopMissed, c3 = S.spawn({ want: 'a:a9', qty: 1, patience: 2, maxF: 1.5 }); await wait(c3);
  await new Promise(r => setTimeout(r, 1500));
  __cc.timeScale = 1;
  return { dbg: [c1, c2, c3].map(c => [c.st, c.slot, +c.w.pos.x.toFixed(1), +c.w.pos.z.toFixed(1), c.w.path?.length, __cc.paused]), r1: r1.ok, gain: eco.S.money - m0, c1: c1.mood, r2: r2.err, c2: c2.mood, c3: c3.mood, missed: eco.S.stats.shopMissed - miss0 };
});
ok(api.r1 && api.gain > 0 && api.c1 === 'happy', 'Verkauf per API: +$' + api.gain + (api.r1 ? '' : ' ' + JSON.stringify(api.dbg)));
ok(api.r2 === 'price' && api.c2 === 'angry', 'zu teuer → Kunde lehnt ab, geht verärgert');
ok(api.c3 === 'angry' && api.missed >= 1, 'Geduld abgelaufen → verärgert, eco.shopMissed');

// Verkäufer bedient selbst aus den Ladenfächern
const u0 = await E(() => { for (const c of [...__cc.shop.customers]) __cc.shop._drop(c); return { hire: __cc.eco.hire('clerk').ok, n: __cc.shop.stockItems().filter(i => i.key === 'd:ice').length, m: __cc.eco.S.money }; });
ok(u0.hire, 'Verkäufer eingestellt');
await E(() => { __cc.timeScale = 3; __cc.shop.spawn({ want: 'd:ice', qty: 2, patience: 300, maxF: 1.5 }); });
await until(() => __cc.shop.clerk?.job?.phase === 'serve' || __cc.shop.customers.some(c => c.mood === 'happy'), 60000, 'Verkäufer holt Ware');
await E(() => { __cc.timeScale = 1; });
{ const g = await E(() => { const w = __cc.shop.clerk.w, S = __cc.world.spots, win = S.spot_shop_window.p, d = win.clone().sub(S.spot_shop_counter.p).setY(0).normalize(); return { p: win.clone().addScaledVector(d, .6).setY(1.75).toArray(), l: [w.pos.x, 1.1, w.pos.z] }; }); await shot('05-verkaeufer', g); }
await until(() => __cc.shop.customers.some(c => c.mood === 'happy'), 40000, 'Verkäufer verkauft');
const u1 = await E(() => ({ n: __cc.shop.stockItems().filter(i => i.key === 'd:ice').length, m: __cc.eco.S.money, model: __cc.shop.clerk?.w.model }));
ok(u1.n === u0.n - 2 && u1.m > u0.m, `Verkäufer: ${u0.n - u1.n}× Blue Ice aus dem Fach verkauft, +$${Math.round(u1.m - u0.m)}` + (u1.model ? ' (Figur aus people.glb)' : ' (Ersatzfigur)'));

// Speichern/Laden: Kunden weg, Fächer + Etiketten bleiben
await E(() => { __cc.eco.fire('clerk'); });   // Verkäufer entlassen: getragene Ware geht zurück ins Fach
await W(300);
ok(await E(() => !__cc.shop.clerk && ![...__cc.items.map.values()].some(i => i.state === 'clerk')), 'Verkäufer entlassen, nichts bleibt in seinen Händen');
await E(() => __cc.shop.spawn({ want: 'a:a9', qty: 1, patience: 300 }));
const sv = await E(() => { const a = { u: __units(), st: __cc.shop.state() }; __cc.save('2'); __cc.load('2'); return { a, b: { u: __units(), st: __cc.shop.state() } }; });
ok(sv.b.st.customers.length === 0, 'Kundschaft wird nicht gespeichert');
ok(JSON.stringify(sv.a.st.stock) === JSON.stringify(sv.b.st.stock) && sv.b.st.slots.filter(s => s.label).length === sv.a.st.slots.filter(s => s.label).length, 'Ladenfächer + Etiketten nach dem Laden gleich: ' + JSON.stringify(sv.b.st.stock));
ok(JSON.stringify(sv.a.u) === JSON.stringify(sv.b.u), 'Warenbilanz Speichern/Laden: ' + JSON.stringify(sv.b.u));
ok(await E(() => __cc.shop.open > .5 || __cc.eco.has('shop')), 'Laden nach dem Laden offen');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'SHOP FAIL' : 'SHOP OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
