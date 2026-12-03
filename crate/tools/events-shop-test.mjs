// Zufallsereignisse „Laden & Unterwelt“ im headless Chromium (crate/EVENTS.md, js/events.js):
// Planer (nie im Tutorial, Häufigkeit über 3 Spieltage) → jedes Ereignis erzwingen und über die echten Haken spielen (RMB = übergeben,
// E = prüfen/annehmen/kaufen/schrubben, F = ablehnen): Sonderkunde, VIP (pünktlich / zu spät / weg), Falschgeld mit UV-Lampe
// (prüfen, ablehnen, angenommene Blüte fliegt später auf, Geldprüfgerät), Zivilfahnder (verkaufen = Hitze, ablehnen = XP, nervöser Zahnarzt),
// Schwarzhändler (Lieferwagen nachts, kaufen, heiße Ware beschlagnahmbar), Bande (Deal liefern, Schutzgeld ablehnen → Graffiti schrubben,
// Reifen-Sabotage am nächsten Lkw), Speichern/Laden mitten im Ereignis. Bilder je Ereignis in den Ausgabeordner.
//   node crate/tools/events-shop-test.mjs [ausgabeordner]   → endet mit EVENTS-SHOP OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-events-shop'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const until = async (f, ms, what, a) => { try { await page.waitForFunction(f, a, { timeout: ms, polling: 50 }); return true; } catch (e) { ok(false, 'Zeitüberschreitung: ' + what); console.log('  ' + JSON.stringify(await E(() => __cc.randomEvents.state()))); return false; } };
const shot = async (name, cam) => {
  await E(c => { __cc.pause(true); if (c) { __cc.camera.position.set(...c.p); __cc.camera.lookAt(...c.l); } }, cam);
  await W(500); await page.screenshot({ path: path.join(out, name + '.png') }); console.log('  📷 ' + path.join(out, name + '.png'));
  await E(() => __cc.pause(false));
};
const atWindow = (ms = 40000) => until(() => __cc.randomEvents.cust()?.st === 'window', ms, 'Sonderkunde am Fenster');
const fast = n => E(k => { __cc.timeScale = k; }, n);

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  const a = __cc; a.newGame(); a.ui.play?.(); a.ui.tut?.skip?.(); a.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  const P = a.player; P.enabled = false; P.sync = () => {};
  a.eco.S.money = 500000; a.eco.S.xp = 6000;   // Stufe 7
  for (const id of ['z_lab', 'shop', 'shop_neon']) a.buyUpgrade(id);
  const S = a.world.spots, w = S.spot_shop_window.p, c = S.spot_shop_counter.p, d = w.clone().sub(c).setY(0).normalize();
  window.__V = (x, y, z) => w.clone().set(x, y, z);
  // Kamera = Blick des Spielers; ia.aim() wie im Spiel, dann Tasten über die echten Haken
  window.__look = (eye, at) => { const cam = a.camera; cam.position.copy(eye); cam.lookAt(at); cam.updateMatrixWorld(true); a.player.pos.copy(eye).setY(0); a.interact.aim(); };
  window.__counter = () => c.clone().addScaledVector(d, .1).setY(1.62);
  window.__aimCust = () => { const cu = a.randomEvents.cust(); __look(__counter(), cu.w.pos.clone().setY(1.35)); return !!a.randomEvents._target(a.interact); };
  window.__hand = (key, n, mods = []) => { const ia = a.interact; for (const it of ia._hand.splice(0)) a.items.remove(it); for (let i = 0; i < n; i++) { const it = a.items.create(key, mods); a.items.stash(it, 'hand'); ia._hand.push(it); } ia.viewKind = null; ia._view(); return n; };
  window.__E = () => { const ia = a.interact; if (!ia._hook('key', 'KeyE')) ia.use(); };
  window.__F = () => { const ia = a.interact; if (!ia._hook('key', 'KeyF')) ia.unmod(); };
  window.__RMB = () => a.interact.secondary();
  window.__outside = () => ({ p: w.clone().addScaledVector(d, 3.1).add(__V(-1.3, 0, 0)).setY(1.85).toArray(), l: w.clone().addScaledVector(d, .25).setY(1.25).toArray() });
  window.__inside = () => ({ p: c.clone().addScaledVector(d, -.35).setY(1.75).toArray(), l: w.clone().setY(1.2).toArray() });
});

// ---------- Planer: nie im Tutorial, Häufigkeit ----------
{
  const r = await E(() => { const a = __cc, M = a.randomEvents, S = a.eco.S; S.tut = 0; const n0 = M.E.n || 0, t0 = S.time;
    for (let i = 0; i < 1200; i++) { S.time += 1; M.update(1); } const inTut = { n: (M.E.n || 0) - n0, blocked: M.blocked() };
    a.ui.tut?.skip?.(); S.time = t0; return inTut; });
  ok(r.n === 0 && r.blocked, 'Tutorial läuft: Planer gesperrt, 20 Spielminuten ohne Ereignis');
  const r2 = await E(() => { const a = __cc, M = a.randomEvents, S = a.eco.S, n0 = M.E.n || 0; let t = 0; while (!(M.E.n > n0) && t < 1500) { S.time += 1; t++; M.update(1); } const id = M.E.cur?.id; if (M.E.cur) M.finish('test'); M.E.gap = 0; M.E.cd = {}; return { id, t }; });
  ok(!!r2.id, `nach dem Tutorial startet der Planer von selbst ein Ereignis (${r2.id} nach ${r2.t} s)`);
  const fq = await E(() => { const M = __cc.randomEvents; return { shop: M.dryRun(0, 3 * 1200, { shop: true, level: 6, heat: 30, lab: true }), noShop: M.dryRun(0, 3 * 1200, { shop: false, level: 6, heat: 10 }), again: M.dryRun(0, 3 * 1200, { shop: true, level: 6, heat: 30, lab: true }) }; });
  console.log('  Häufigkeit 3 Spieltage mit Laden: ' + JSON.stringify(fq.shop) + ' · ohne Laden: ' + JSON.stringify(fq.noShop));
  ok(fq.shop.n >= 8 && fq.shop.n <= 30 && Object.keys(fq.shop.by).length >= 5, `Häufigkeit plausibel: ${fq.shop.n} Ereignisse in 3 Spieltagen (${(fq.shop.n / 3).toFixed(1)}/Tag), ${Object.keys(fq.shop.by).length} Arten`);
  ok(Object.keys(fq.noShop.by).every(k => k === 'blackMarket' || k === 'burglary') && fq.noShop.n >= 1 && fq.noShop.n <= 6, `ohne Laden nur Schwarzhändler (nachts) und Einbruch: ${fq.noShop.n}`);
  ok(JSON.stringify(fq.shop) === JSON.stringify(fq.again), 'Planer deterministisch (Seed + Spielzeit)');
  ok(await E(() => __cc.randomEvents.register({ id: 'x_test', weight: 0, when: () => true }) && __cc.events_.list().includes('x_test')), 'register(): fremdes Ereignis eingetragen (Schnittstelle für andere Module)');
}

// ---------- 1) Sonderkunde: Oma Hilde (Schrot gegen Tauben) ----------
{
  await E(() => { __cc.eco.S.time = 400; __cc.events_.force('oddCustomer', { type: 'granny' }); }); await fast(6); await atWindow(); await fast(1);
  const s0 = await E(() => ({ m: __cc.eco.S.money, rep: __cc.eco.streetRep(), role: __cc.randomEvents.cust()?.w.role, say: __cc.randomEvents.E.say?.k, acc: Object.keys(__cc.randomEvents.cust()?.w.acc || {}) }));
  ok(s0.role === 'ev_granny' && s0.acc.length >= 4, 'Oma Hilde am Fenster, eigene Figur mit Requisiten: ' + s0.acc.join(', '));
  await E(() => { __cc.randomEvents.E.say.at = __cc.eco.S.time; });
  await shot('01-oma-hilde', await E(() => __outside()));
  const w1 = await E(() => { __hand('a:a9', 1); __aimCust(); __RMB(); return __cc.randomEvents.cust()?.lines[0].got; });
  ok(w1 === 0, 'falsche Ware (9 mm) wird nicht angenommen');
  const r = await E(() => { __hand('a:a12', 2); __aimCust(); __RMB(); const M = __cc.randomEvents; return { m: __cc.eco.S.money, rep: __cc.eco.streetRep(), res: M.E.cur?.res, st: M.cust()?.st, hand: __cc.interact.handCount() }; });
  ok(r.res === 'sold' && r.st === 'leave' && r.hand === 0 && r.m > s0.m, `2× Schrot übergeben (RMB): +$${Math.round(r.m - s0.m)} inkl. Trinkgeld, Ruf ${s0.rep.toFixed(1)} → ${r.rep.toFixed(1)}`);
  await fast(6); await until(() => !__cc.randomEvents.E.cur, 30000, 'Oma geht, Ereignis endet'); await fast(1);
  ok(await E(() => __cc.randomEvents.E.cd.oddCustomer > __cc.eco.S.time), 'Abklingzeit gesetzt');
  // alle 10 Sonderkunden lassen sich erzeugen (Figur + Bestellung)
  const all = await E(async () => { const M = __cc.randomEvents, out = {}; for (const id of ['prepper', 'hero', 'collector', 'yogi', 'tourist', 'bureaucrat', 'knight', 'influencer', 'neighbor']) { const r = M.force('oddCustomer', { type: id }); out[id] = r.ok ? M.cust()?.w.role + ':' + M.linesText(M.E.cur.lines) : 'x'; } M.finish('test'); return out; });
  ok(Object.values(all).every(v => v.startsWith('ev_')), '9 weitere Sonderkunden: ' + Object.entries(all).map(([k, v]) => k + '=' + v.split(':')[1]).join(' · '));
  // Sammler: genau EIN Anbauteil
  await E(() => { __cc.randomEvents.E.cd = {}; __cc.events_.force('oddCustomer', { type: 'collector' }); }); await fast(6); await atWindow(); await fast(1);
  const col = await E(() => { const m0 = __cc.eco.S.money; __hand('w:vexp9', 1, ['rmr', 'comp_p']); __aimCust(); __RMB(); const two = __cc.randomEvents.cust()?.lines[0].got; __hand('w:vexp9', 1, ['comp_p']); __aimCust(); __RMB(); return { two, res: __cc.randomEvents.E.cur?.res, d: __cc.eco.S.money - m0 }; });
  ok(col.two === 0 && col.res === 'sold' && col.d > 0, `Sammler: 2 Anbauteile abgelehnt („vulgär“), 1 Anbauteil gekauft (+$${Math.round(col.d)}, ×1,6)`);
  await E(() => __cc.randomEvents.finish('test'));
}

// ---------- 2) VIP mit Countdown ----------
{
  await E(() => { __cc.randomEvents.E.cd = {}; __cc.events_.force('vip', { lines: [{ key: 'a:a9', n: 2 }], time: 120 }); }); await fast(6); await atWindow(); await fast(1);
  const v0 = await E(() => ({ m: __cc.eco.S.money, front: __cc.shop.customers[0] === __cc.randomEvents.cust(), clock: getComputedStyle(document.querySelector('#evhud .ev-clock')).display, txt: document.querySelector('#evhud .ev-clock span').textContent }));
  ok(v0.front && v0.clock === 'flex', `VIP drängelt vor, Countdown oben sichtbar (${v0.txt})`);
  await E(() => { __cc.randomEvents.E.say.at = __cc.eco.S.time; }); await shot('02-vip-countdown', await E(() => __inside()));
  const p = await E(() => { __hand('a:a9', 1); __aimCust(); __RMB(); return __cc.randomEvents.cust()?.lines[0].got; });
  ok(p === 1, 'VIP: Teillieferung angenommen (1 von 2)');
  const v1 = await E(() => { __hand('a:a9', 1); __aimCust(); __RMB(); return { d: __cc.eco.S.money - 0, res: __cc.randomEvents.E.cur?.res }; });
  ok(v1.res === 'ok' && v1.d - v0.m >= 800, `VIP pünktlich: +$${Math.round(v1.d - v0.m)} (Bonus mind. $800)`);
  await E(() => __cc.randomEvents.finish('test'));
  // zu spät (30 s): halber Bonus
  await E(() => { __cc.events_.force('vip', { lines: [{ key: 'a:a9', n: 1 }], time: 120 }); }); await fast(6); await atWindow(); await fast(1);
  const v2 = await E(() => { const M = __cc.randomEvents, m0 = __cc.eco.S.money; M.E.cur.dl = __cc.eco.S.time - 30; __hand('a:a9', 1); __aimCust(); __RMB(); return { d: __cc.eco.S.money - m0, res: M.E.cur?.res }; });
  ok(v2.res === 'lateOk' && v2.d > 300 && v2.d < 800, `VIP 30 s zu spät: nur Teil-Bonus (+$${Math.round(v2.d)})`);
  await E(() => __cc.randomEvents.finish('test'));
  // über 60 s zu spät: geht, Ruf −8, Rechnung $500
  await E(() => { __cc.events_.force('vip', { lines: [{ key: 'a:a45', n: 3 }], time: 120 }); }); await fast(6); await atWindow(); await fast(1);
  const v3 = await E(() => { const M = __cc.randomEvents, e = __cc.eco, m0 = e.S.money, r0 = e.streetRep(); M.E.cur.dl = e.S.time - 61; M.update(.016); return { d: e.S.money - m0, rep: e.streetRep() - r0, res: M.E.cur?.res, st: M.cust()?.st, log: e.S.log.slice(-1)[0]?.why }; });
  ok(v3.res === 'late' && v3.st === 'leave' && Math.round(v3.d) === -500 && v3.rep <= -7.9 && v3.log === 'event:vipFee', `VIP über 60 s zu spät: geht, $${Math.round(v3.d)}, Ruf ${v3.rep.toFixed(1)}, Logbuch ${v3.log}`);
  await fast(6); await until(() => !__cc.randomEvents.E.cur, 30000, 'VIP-Ereignis endet'); await fast(1);
}

// ---------- 3) Falschgeld + UV-Prüflampe ----------
{
  await E(() => { __cc.randomEvents.E.cd = {}; __cc.events_.force('fakeMoney', { fake: true, want: 'a:a9', qty: 1 }); }); await fast(6); await atWindow(); await fast(1);
  await W(200);
  const f0 = await E(() => { const M = __cc.randomEvents; return { cash: M.V.cash?.obj.visible, win: M.E.cur.win, lamp: M.V.lamp?.obj.visible }; });
  ok(f0.lamp && f0.cash && f0.win, 'UV-Lampe auf der Theke, Scheine liegen auf dem Wechselteller');
  const chk = await E(() => { const M = __cc.randomEvents, L = M.V.lamp; __look(__counter(), L.center); const tg = M._target(__cc.interact)?.type; __E(); return { tg, chk: M.E.cur.chk != null }; });
  ok(chk.tg === 'lamp' && chk.chk, 'E auf die UV-Lampe: Scheine werden geprüft');
  await E(() => { __cc.eco.S.time += .6; }); await W(300);
  const f1 = await E(() => { const M = __cc.randomEvents; return { strip: M.V.cash.strip?.visible, tube: M.V.lamp.mats.ev_uv_tube?.emissiveIntensity, glow: M.V.lamp.glow.material.opacity }; });
  ok(f1.strip === false && f1.tube > 1 && f1.glow > .2, `Blüte: Röhre leuchtet (${f1.tube?.toFixed(1)}), kein Sicherheitsstreifen`);
  await shot('03-uv-bluete', await E(() => { const L = __cc.randomEvents.V.lamp; return { p: L.note.clone().addScaledVector(L.front, .36).setY(L.note.y + .17).toArray(), l: L.note.toArray() }; }));
  const ref = await E(() => { const e = __cc.eco, x0 = e.S.xp, r0 = e.streetRep(); __aimCust(); __F(); return { xp: e.S.xp - x0, rep: e.streetRep() - r0, res: __cc.randomEvents.E.cur?.res, mood: __cc.randomEvents.cust()?.mood }; });
  ok(ref.res === 'refusedFake' && ref.xp === 15 && ref.rep >= 0 && ref.mood === 'busted', `F: Blüten abgelehnt → +${ref.xp} XP, kein Ruf-Verlust, Kunde schimpft und geht`);
  await E(() => __cc.randomEvents.finish('test'));
  // echtes Geld: Streifen leuchtet; ablehnen kostet Ruf
  await E(() => { __cc.events_.force('fakeMoney', { fake: false, want: 'a:a9', qty: 1 }); }); await fast(6); await atWindow(); await fast(1);
  const g = await E(() => { const M = __cc.randomEvents; __look(__counter(), M.V.lamp.center); __E(); __cc.eco.S.time += .6; return true; }); void g; await W(300);
  const g1 = await E(() => { const M = __cc.randomEvents; return { strip: M.V.cash.strip?.visible, e: M.V.cash.strip?.material.emissiveIntensity }; });
  ok(g1.strip === true && g1.e > 3, `echte Scheine: Sicherheitsstreifen leuchtet unter UV (${g1.e?.toFixed(1)})`);
  await shot('03b-uv-echt', await E(() => { const L = __cc.randomEvents.V.lamp; return { p: L.note.clone().addScaledVector(L.front, .36).setY(L.note.y + .17).toArray(), l: L.note.toArray() }; }));
  const gr = await E(() => { const e = __cc.eco, r0 = e.streetRep(); __aimCust(); __F(); return { rep: e.streetRep() - r0, res: __cc.randomEvents.E.cur?.res }; });
  ok(gr.res === 'refusedReal' && gr.rep < 0, `echtes Geld abgelehnt → Ruf ${gr.rep.toFixed(1)}`);
  await E(() => __cc.randomEvents.finish('test'));
  // Blüte ungeprüft angenommen → später Verlust im Logbuch
  await E(() => { __cc.events_.force('fakeMoney', { fake: true, want: 'a:a9', qty: 2 }); }); await fast(6); await atWindow(); await fast(1);
  const acc = await E(() => { const M = __cc.randomEvents, e = __cc.eco, m0 = e.S.money; __hand('a:a9', 2); __aimCust(); __RMB(); const f = M.E.fake.slice(-1)[0]; return { d: e.S.money - m0, res: M.E.cur?.res, f }; });
  ok(acc.res === 'acceptedFake' && acc.d > 0 && acc.f?.n > 0, `Blüten angenommen: erst +$${Math.round(acc.d)}, Verlust $${acc.f?.n} fällig in ${Math.round(acc.f?.at - (await E(() => __cc.eco.S.time)))} s`);
  const loss = await E(() => { const M = __cc.randomEvents, e = __cc.eco, m0 = e.S.money; for (const f of M.E.fake) f.at = e.S.time; M.update(.016); return { d: e.S.money - m0, log: e.S.log.slice(-1)[0], left: M.E.fake.length }; });
  ok(Math.round(-loss.d) === acc.f.n && loss.log.why === 'event:counterfeit' && !loss.left, `Bank meldet Falschgeld: −$${Math.round(-loss.d)}, Logbuch „${loss.log.why}“`);
  await fast(6); await until(() => !__cc.randomEvents.E.cur, 30000, 'Falschgeld-Ereignis endet'); await fast(1);
  // Geldprüfgerät (Ausbau shop_uv): prüft von selbst
  const up = await E(() => __cc.buyUpgrade('shop_uv').ok);
  await E(() => { __cc.randomEvents.E.cd = {}; __cc.events_.force('fakeMoney', { fake: true, want: 'a:a9', qty: 1 }); }); await fast(6); await atWindow(); await fast(1);
  ok(up && await E(() => __cc.randomEvents.E.cur.chk != null), 'Geldprüfgerät gekauft: Scheine werden am Fenster von selbst geprüft');
  await E(() => __cc.randomEvents.finish('test'));
}

// ---------- 4) Zivilfahnder ----------
{
  await E(() => { __cc.randomEvents.E.cd = {}; __cc.eco.S.heat = 20; __cc.events_.force('undercover', { cop: true, want: 'w:vexp9' }); }); await fast(6); await atWindow(); await fast(1);
  const u0 = await E(() => ({ role: __cc.randomEvents.cust()?.w.role, acc: Object.keys(__cc.randomEvents.cust()?.w.acc || {}) }));
  ok(u0.role === 'ev_cop' && ['earpiece', 'radio', 'note', 'pricetag'].every(x => u0.acc.includes(x)), 'Zivilfahnder mit Merkmalen: ' + u0.acc.join(', '));
  await E(() => { __cc.randomEvents.say('radio', 'radio'); });
  await shot('04-zivilfahnder', await E(() => { const c = __cc.randomEvents.cust().w.pos; return { p: c.clone().add(__V(1.1, 1.5, 1.2)).toArray(), l: c.clone().setY(1.2).toArray() }; }));
  const s1 = await E(() => { const e = __cc.eco, h0 = e.heat(); __hand('w:vexp9', 1); __aimCust(); __RMB(); return { dh: e.heat() - h0, res: __cc.randomEvents.E.cur?.res }; });
  ok(s1.res === 'soldCop' && s1.dh >= 34, `an Zivilfahnder verkauft → Hitze +${Math.round(s1.dh)}`);
  await E(() => __cc.randomEvents.finish('test'));
  await E(() => { __cc.eco.S.heat = 20; __cc.events_.force('undercover', { cop: true, want: 'w:vexp9' }); }); await fast(6); await atWindow(); await fast(1);
  const s2 = await E(() => { const e = __cc.eco, x0 = e.S.xp, h0 = e.heat(); __aimCust(); __F(); return { xp: e.S.xp - x0, dh: e.heat() - h0, res: __cc.randomEvents.E.cur?.res }; });
  ok(s2.res === 'refusedCop' && s2.xp === 25 && s2.dh <= 0, `Zivilfahnder abgelehnt → „Gute Nase“ +${s2.xp} XP, keine Hitze`);
  await E(() => __cc.randomEvents.finish('test'));
  await E(() => { __cc.events_.force('undercover', { cop: false, want: 'w:vexp9' }); }); await fast(6); await atWindow(); await fast(1);
  const s3 = await E(() => { const e = __cc.eco, r0 = e.streetRep(); const acc = Object.keys(__cc.randomEvents.cust().w.acc || {}); __aimCust(); __F(); return { rep: e.streetRep() - r0, res: __cc.randomEvents.E.cur?.res, acc }; });
  ok(s3.res === 'refusedNervous' && s3.rep < 0 && !s3.acc.includes('earpiece'), `nervöser Zahnarzt (ohne Ohrhörer/Funk) abgelehnt → Ruf ${s3.rep.toFixed(1)}`);
  await E(() => __cc.randomEvents.finish('test'));
}

// ---------- 5) Schwarzhändler nachts im Hof ----------
{
  await E(() => { const S = __cc.eco.S; let t = S.time; while (Math.abs(((__cc.eco.hour(t) - 22.5) + 24) % 24) > .2) t += 5; S.time = t; __cc.eco.S.heat = 10; __cc.randomEvents.E.cd = {}; __cc.events_.force('blackMarket', { n: 5, stay: 400 }); });
  await fast(5); await until(() => __cc.randomEvents.V.vanPh === 'park' && !!__cc.randomEvents.live.dealer, 40000, 'Lieferwagen parkt, Händler steht hinten'); await fast(1);
  const b0 = await E(() => { const M = __cc.randomEvents; return { goods: M.E.cur.goods.map(g => g.key + ' $' + g.p), cols: !!M.V.van.cols, hour: __cc.eco.hour().toFixed(1) }; });
  ok(b0.goods.length === 5 && b0.cols, `Lieferwagen im Hof (${b0.hour} Uhr), Kollision an, Ware: ${b0.goods.join(', ')}`);
  await shot('05-schwarzhaendler', await E(() => { const M = __cc.randomEvents, r = M.vanWorld('m_rear'), c = M.V.van.obj.position, d = r.clone().sub(c).setY(0).normalize(); return { p: r.clone().addScaledVector(d, 3.4).add(__V(1.6, 1.9 - r.y, .9)).toArray(), l: r.clone().addScaledVector(d, -1.2).setY(1.05).toArray() }; }));
  const buy = await E(() => { const M = __cc.randomEvents, e = __cc.eco, V = M.V.van, g = V.goods[0].getWorldPosition(V.goods[0].position.clone()), r = M.vanWorld('m_rear'), c = V.obj.position, d = r.clone().sub(c).setY(0).normalize();
    __look(r.clone().addScaledVector(d, .9).setY(1.6), g.clone().setY(g.y + .06)); const tg = M._target(__cc.interact); const m0 = e.S.money, h0 = e.heat(), n0 = __cc.items.count(); __E();
    const it = [...__cc.items.map.values()].pop(); return { tg: tg?.type, d: e.S.money - m0, dh: e.heat() - h0, n: __cc.items.count() - n0, key: it.key, hot: M.isHot(it), seize: __cc.police.contraband().includes(it), near: it.pose.p.distanceTo(r) < 2.5, sold: M.E.cur.goods[0].sold }; });
  ok(buy.tg === 'good' && buy.n === 1 && buy.d < 0 && buy.sold && buy.near, `E auf Ware im Wagen: ${buy.key} gekauft (−$${Math.round(-buy.d)}), liegt hinter dem Wagen`);
  ok(buy.hot && buy.seize && buy.dh >= 4, `heiße Ware: Hitze +${Math.round(buy.dh)}, Polizei würde sie bei einer Razzia beschlagnahmen`);
  // Speichern/Laden mitten im Ereignis: Wagen + Händler + Restware bleiben
  const sv = await E(() => { const a = __cc; a.save('3'); a.load('3'); const M = a.randomEvents; return { cur: M.E.cur?.id, sold: M.E.cur?.goods.filter(g => g.sold).length }; });
  await W(600);
  ok(sv.cur === 'blackMarket' && sv.sold === 1, 'Speichern/Laden: Schwarzhändler läuft weiter (1 Ware verkauft)');
  await until(() => __cc.randomEvents.V.vanPh === 'park' && !!__cc.randomEvents.live.dealer, 20000, 'nach dem Laden: Wagen + Händler wieder da');
  ok(await E(() => [...__cc.items.map.values()].some(it => __cc.randomEvents.isHot(it))), 'nach dem Laden: gekaufte Ware noch heiß');
  const sh = await E(() => { const M = __cc.randomEvents, dl = M.live.dealer; __look(dl.pos.clone().add(__V(1.6, 1.6, 1.6)), dl.pos.clone().setY(1.2)); __F(); return M.E.cur?.leaveAt != null; });
  ok(sh, 'F auf den Händler: er fährt los');
  await fast(5); await until(() => !__cc.randomEvents.E.cur && !__cc.randomEvents.V.van, 60000, 'Lieferwagen fährt weg, Ereignis endet'); await fast(1);
  ok(await E(() => !__cc.randomEvents.live.dealer && !__cc.randomEvents.V.van), 'Wagen und Händler sind weg (Kollision entfernt)');
}

// ---------- 6) Rivalisierende Bande ----------
{
  await E(() => { const S = __cc.eco.S; let t = S.time; while (Math.abs(__cc.eco.hour(t) - 16) > .3) t += 5; S.time = t; __cc.randomEvents.E.cd = {}; __cc.events_.force('rivals', { mode: 'deal', want: 'a:a9', qty: 3 }); });
  await fast(6); await atWindow(); await fast(1); await W(200);
  ok(await E(() => __cc.randomEvents.E.cur.phase === 'offer' && __cc.randomEvents.cust().w.role === 'ev_rival'), 'Bandenchef am Fenster mit Angebot');
  await E(() => { __cc.randomEvents.E.say.at = __cc.eco.S.time; }); await shot('06-bande-angebot', await E(() => __outside()));
  const d1 = await E(() => { __aimCust(); __E(); const M = __cc.randomEvents; return { ph: M.E.cur.phase, dl: M.E.cur.dl - __cc.eco.S.time }; });
  ok(d1.ph === 'deal' && Math.round(d1.dl) === 180, 'E: Deal angenommen, 3 Minuten Zeit');
  const d2 = await E(() => { const e = __cc.eco, m0 = e.S.money, r0 = e.streetRep(); __hand('a:a9', 3); __aimCust(); __RMB(); return { d: e.S.money - m0, rep: e.streetRep() - r0, res: __cc.randomEvents.E.cur?.res, truce: __cc.randomEvents.E.rival.truce - e.S.time }; });
  ok(d2.res === 'delivered' && d2.d > 0 && d2.rep >= 9.9 && d2.truce > 2000, `Deal geliefert: +$${Math.round(d2.d)} (70 %), Ruf +${d2.rep.toFixed(0)}, zwei Tage Ruhe`);
  await E(() => __cc.randomEvents.finish('test'));
  // Schutzgeld abgelehnt → Sabotage
  await E(() => { __cc.events_.force('rivals', { mode: 'protect' }); }); await fast(6); await atWindow(); await fast(1); await W(200);
  const p1 = await E(() => { __aimCust(); __F(); const M = __cc.randomEvents; return { res: M.E.cur?.res, sab: M.E.rival.sab.map(s => s.kind + '@' + Math.round(s.at - __cc.eco.S.time)) }; });
  ok(p1.res === 'refused' && p1.sab.length === 1, 'F: Schutzgeld abgelehnt → Sabotage geplant: ' + p1.sab.join());
  await E(() => __cc.randomEvents.finish('test'));
  // beide Sabotage-Arten sofort auslösen
  const sb = await E(() => { const M = __cc.randomEvents, S = __cc.eco.S, now = S.time; M.E.rival.sab = [{ kind: 'graffiti', at: now }, { kind: 'tires', at: now }]; M.update(.016);
    const T = S.trucks[0]; Object.assign(T, { status: 'out', t0: now + .5, dur: 300, ev: null, delay: 0, load: [], stops: [], dest: T.dest || 'north' }); S.time += 1; M.update(.016);
    return { graf: !!M.E.rival.graf, ev: T.ev?.kind, delay: T.delay, armed: !!M.E.rival.tires }; });
  ok(sb.graf, 'Sabotage Graffiti: Ladenwand besprüht');
  ok(sb.ev === 'sabotage' && sb.delay === 45 && !sb.armed, 'Sabotage Reifen: nächster Lkw bekommt Vorfall „sabotage“ (+45 s)');
  await W(300);
  await shot('06b-graffiti', await E(() => { const G = __cc.randomEvents.V.graf; return { p: G.mesh.position.clone().addScaledVector(G.n, 2.6).add(__V(0, -.35, 0)).addScaledVector(G.side, .5).toArray(), l: G.mesh.position.toArray() }; }));
  const rep0 = await E(() => __cc.eco.streetRep());
  await E(() => { const M = __cc.randomEvents; M.E.rival.graf.drift -= 61; M.update(.016); });
  ok(await E(r => __cc.eco.streetRep() < r, rep0), 'Graffiti kostet laufend Ruf');
  const sc = await E(() => { const M = __cc.randomEvents, G = M.V.graf, out = []; for (let i = 0; i < 4; i++) { __look(G.mesh.position.clone().addScaledVector(G.n, 1.6).setY(1.6), G.mesh.position); out.push(M._target(__cc.interact)?.type); __E(); } return { out, graf: M.E.rival.graf }; });
  ok(sc.out.every(x => x === 'graf') && !sc.graf, '4× E: Graffiti abgeschrubbt');
  // Lkw-Vorfall „sabotage“ wird gemeldet (economy → ui2.ev.sabotage)
  const tv = await E(() => { const S = __cc.eco.S, T = S.trucks[0]; S.time = T.ev.at + .1; return true; }); void tv; await W(400);
  ok(await E(() => __cc.eco.S.trucks[0].ev.done && __cc.eco.S.log.some(l => l.why === 'event:sabotage')), 'Lkw-Vorfall Reifen gemeldet und im Logbuch');
  await E(() => { const T = __cc.eco.S.trucks[0]; Object.assign(T, { status: 'dock', load: [], stops: [], dest: null, fuelDue: 0, delay: 0, ev: null }); });
}

// ---------- Speichern/Laden: VIP läuft weiter, Kundenereignis ohne Kunde bricht sauber ab ----------
{
  await E(() => { __cc.randomEvents.E.cd = {}; __cc.events_.force('vip', { lines: [{ key: 'a:a9', n: 2 }], time: 200 }); }); await fast(6); await atWindow(); await fast(1);
  const a = await E(() => { const M = __cc.randomEvents, dl = M.E.cur.dl; __cc.save('3'); __cc.load('3'); return { dl, dl2: M.E.cur?.dl, cust: M.cust()?.w.role }; });
  ok(a.dl === a.dl2 && a.cust === 'ev_vip', 'Speichern/Laden: VIP kommt wieder, Frist bleibt');
  await E(() => __cc.randomEvents.finish('test'));
  await E(() => { __cc.events_.force('fakeMoney', { fake: true }); });
  const b = await E(() => { const M = __cc.randomEvents; __cc.save('3'); __cc.load('3'); return { cur: M.E.cur, cd: M.E.cd.fakeMoney > __cc.eco.S.time }; });
  ok(!b.cur && b.cd, 'Speichern/Laden: Falschgeld-Kunde wird sauber abgebrochen (Abklingzeit gesetzt)');
  ok(await E(() => !__cc.randomEvents.blocked() || __cc.randomEvents.tut()), 'Planer nach dem Laden wieder bereit');
}
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'EVENTS-SHOP FAIL' : 'EVENTS-SHOP OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
