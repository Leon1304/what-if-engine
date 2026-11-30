// Bilder der Oberfläche im headless Chromium (wie smoke.mjs): Menü, Einstellungen, Laden, Bestätigung, HUD mit Hinweis, Laptop (7 Reiter), Pausemenü – in DE und EN.
// Dazu Ausbau-Unterreiter, Personal einstellen (Klick + Bestätigung), Software-Regeln per Klick, Halt unterwegs, Mengenrabatt, HUD mit Lohn/Streik.
// Prüft nebenbei: keine Seitenfehler, alle Klänge spielbar, Sprache schaltet um.
//   node crate/tools/ui-shots.mjs [ausgabeordner]   → Bilder nach work/crate-ui/, endet mit UI-SHOTS OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-ui'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('  📷 ' + p); };

await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
ok(true, 'Menü erreicht');
await page.evaluate(() => document.fonts.ready);
// Audio freischalten und jeden Klang einmal spielen
await page.mouse.click(1200, 40);
const snd = await E(async () => {
  const A = __cc.audio; A.unlock(); await A.ctx?.resume?.();
  const names = ['step', 'pick', 'put', 'throw', 'whoosh', 'clack', 'click', 'done', 'deny', 'lever', 'rattle', 'truck', 'lid', 'tidy', 'lift', 'thud', 'bell', 'cash', 'cash_out', 'ui_ok', 'ui_click', 'upgrade', 'level'];
  for (const n of names) A.play(n, { vol: .5 });
  for (const c of ['pistol', 'smg', 'rifle', 'shotgun', 'precision', 'heavy']) A.play('shot', { cls: c });
  for (let i = 0; i < 12; i++) A.play('rattle');
  const r = { state: A.ctx?.state, rattle: A.active.rattle, missing: names.filter(n => typeof A['s_' + n] !== 'function') };
  A.setVolume(0, 0); return r;
});
ok(snd.state === 'running' && !snd.missing.length, `Klänge: ${snd.state}, fehlend: ${snd.missing.join(',') || '–'}`);
ok(snd.rattle <= 6, 'rattle begrenzt auf 6 gleichzeitig: ' + snd.rattle);

// Spielstände für das Laden-Fenster
await E(() => { __cc.newGame(); __cc.eco.S.money = 18420; __cc.eco.S.xp = 1240; __cc.eco.S.time = 5400; __cc.save('1'); __cc.eco.S.money = 3500; __cc.eco.S.xp = 0; __cc.eco.S.time = 0; __cc.newGame(); __cc.save('auto'); __cc.ui.showMenu(); });

for (const L of ['de', 'en']) {
  await E(l => { __cc.setLang(l); __cc.ui.relabel(); __cc.ui.hideLockHint = true; if (__cc.ui.mode !== 'menu') __cc.ui.showMenu(); }, L);
  await W(1300); await shot(`${L}-01-menu`);
  ok(await E(l => document.querySelector('.mbtn b')?.textContent === (l === 'de' ? 'Weiterspielen' : 'Continue'), L), `${L}: Menü beschriftet`);
  await page.click('[data-act=page][data-p=settings]'); await W(500); await shot(`${L}-02-settings`);
  await page.click('[data-act=page][data-p=load]'); await W(500); await shot(`${L}-03-load`);
  await page.click('[data-act=page][data-p=manual]'); await W(500); await shot(`${L}-04-manual`);
  await page.click('.menu-page [data-act=page]'); await W(200);
  await page.click('[data-act=new]'); await W(400); await shot(`${L}-05-confirm`);
  ok(await E(() => !document.getElementById('modal').hidden), `${L}: eigene Bestätigung offen`);
  await page.click('#modal [data-m="0"]'); await W(200);
  ok(await E(() => document.getElementById('modal').hidden && __cc.ui.mode === 'menu'), `${L}: Abbrechen schließt`);

  // Spiel: neuer Stand, Tutorial-Auftrag, Bestellung unterwegs, Ware in der Hand, Blick auf die Kiste
  await E(() => { __cc.newGame(); __cc.ui.play(); });
  await W(400);
  ok(await E(() => __cc.ui.mode === 'play'), `${L}: ohne Pointer Lock bleibt das Spiel aktiv`);
  // Laptop direkt nach dem Start: Tutorial-Angebot markiert
  await E(() => { __cc.ui.openLaptop(); __cc.ui.tab = 'contracts'; __cc.ui.renderLaptop(); }); await W(600); await shot(`${L}-07-laptop-contracts`);
  ok(await E(() => !!document.querySelector('.ticket.tut.pulse')), `${L}: Tutorial-Angebot hervorgehoben`);
  await E(() => {
    const a = __cc; a.acceptOffer(a.eco.offers()[0].id); a.order({ 'k:kestrel': 2, 'm:reddot': 2, 'k:vexp9': 2, 'a:a9': 3, 'a:a762': 2 }); a.ui.closeLaptop();
    const it = a.items.create('m:reddot', []); a.items.stash(it, 'hand'); a.interact.hand.push(it);
    const it2 = a.items.create('m:reddot', []); a.items.stash(it2, 'hand'); a.interact.hand.push(it2); a.interact._view();
    // Standpunkt suchen, von dem aus der Strahl die Kiste trifft
    const C = a.cases.all()[0], tp = C.obj.position, P = a.player;
    for (let k = 0; k < 16; k++) {
      const ang = k / 16 * Math.PI * 2, d = 1.5, p = tp.clone(); p.x += Math.sin(ang) * d; p.z += Math.cos(ang) * d; p.y = 0;
      P.spawn(p, 0); const eye = P.pos.clone(); eye.y += P.eye;
      const dx = tp.x - eye.x, dz = tp.z - eye.z; P.yaw = Math.atan2(-dx, -dz); P.pitch = Math.atan2(tp.y + .35 - eye.y, Math.hypot(dx, dz)); P.sync(0);
      a.camera.updateMatrixWorld(true); a.interact.aim();
      if (a.interact.tCase() === C) break;
    }
    a.ui.toast(a.t('lt.accepted', { n: '#001' }), 'good'); a.ui.toast(a.t('toast.delivery'), 'info');
  });
  await W(900); await shot(`${L}-06-hud`);
  const tut = await E(() => { const a = __cc, s0 = a.eco.S.tut; a.save('3'); a.load('3'); const s1 = a.eco.S.tut; a.ui.play(); return [s0, s1, a.ui.tut.id()]; });
  ok(tut[0] === 3 && tut[1] === 3 && tut[2] === 'lever', `${L}: Tutorial-Fortschritt ${tut[0]} → nach Laden ${tut[1]} (${tut[2]})`);
  ok(await E(() => !!document.querySelector('.h-prompt .pr-t') && !!document.querySelector('.h-obj:not([hidden])')), `${L}: HUD mit Hinweis und Tutorial-Ziel`);

  // Laptop: alle Reiter
  await E(() => { __cc.ui.openLaptop(); __cc.ui.tab = 'contracts'; __cc.ui.renderLaptop(); }); await W(500); await shot(`${L}-07b-laptop-active`);
  // Fortgeschrittener Stand für Ausbau/Personal/Software: Stufe 6, genug Geld, ein paar Ausbauten
  await E(() => { const a = __cc, e = a.eco; e.S.xp = 3400; e.S.money = 90000; for (const id of ['z_racks', 'rack3', 'carry1', 'carry2', 'z_workshop', 'z_dock2', 'bigtruck', 'belt']) a.buyUpgrade(id); });
  await E(() => { const u = __cc.ui; u.tab = 'shop'; u.shopCat = 'k'; u.cart = { 'k:kestrel': 22, 'm:reddot': 2, 'a:a762': 47, 'a:a9': 55 }; u.shopSel = 'k:kestrel'; u.renderLaptop(); }); await W(400); await shot(`${L}-08-laptop-shop`);
  ok(await E(() => { const r = document.querySelectorAll('.cart-l li.disc').length, s = document.querySelector('.cart-l li.disc s'); return r === 3 && !!s && !!document.querySelector('.bulkbar span'); }), `${L}: Mengenrabatt im Warenkorb (durchgestrichen)`);
  ok(await E(() => { const e = __cc.eco; return e.price('a:a9', 55) === Math.round(24 * 55 * .85) && e.price('k:kestrel', 22) === Math.round(400 * 22 * .92); }), `${L}: price() mit Rabatt`);
  await E(() => {
    // Lkw unterwegs für die Karte: Auftrag direkt als geladen losschicken
    const a = __cc, e = a.eco, c = e.contracts()[0];
    if (c && e.S.trucks[0].status === 'dock') { e.setStatus(c.id, 'loaded'); e.dispatch(0, [c.id]); e.update(20); }
    a.ui.tab = 'fleet'; a.ui.renderLaptop();
  }); await W(500); await shot(`${L}-09-laptop-fleet`);
  // Halt unterwegs (Zoll) + Überfall-Meldung
  const hold = await E(() => {
    const a = __cc, e = a.eco, x = e.S.trucks[0];
    if (x.status !== 'out') return { err: 'kein Lkw unterwegs: ' + x.status };
    x.delay = 30; x.ev = { kind: 'customs', at: e.S.time + .5, done: false };
    for (const ev of e.update(x.ev.at - e.S.time + 4)) a.events(ev.type, ev);
    a.ui.onEvent('tripEvent', { truck: { id: 1, dest: 'islands' }, kind: 'robbery', value: 2380, refund: 1904, contracts: [{}] });
    a.ui.tab = 'fleet'; a.ui.renderLaptop();
    return { hold: e.truckPhase(x).hold, card: !!document.querySelector('.trk-c.held .hold.customs'), map: !!document.querySelector('.map .trk.hold'), toast: [...document.querySelectorAll('.toast span')].map(s => s.textContent).join(' | ') };
  });
  await W(400); await shot(`${L}-09b-laptop-fleet-hold`);
  ok(hold.hold === 'customs' && hold.card && hold.map && /Zoll|customs/i.test(hold.toast), `${L}: Halt sichtbar (${hold.hold || hold.err}) + Meldung`);
  // Ausbau: Unterreiter per Klick, fehlende Voraussetzungen
  await E(() => { __cc.ui.tab = 'upgrades'; __cc.ui.upCat = 'hall'; __cc.ui.renderLaptop(); }); await W(400); await shot(`${L}-10-laptop-upgrades`);
  await page.click('[data-act=upCat][data-c=auto]'); await W(300); await shot(`${L}-10b-laptop-upgrades-auto`);
  ok(await E(() => __cc.ui.upCat === 'auto' && !!document.querySelector('.up[data-up=packbot] .reqs li.miss') && !!document.querySelector('.up.owned[data-up=belt]')), `${L}: Ausbau-Unterreiter Automaten (fehlt/gekauft)`);
  // Personal: einstellen per Klick mit eigener Bestätigung
  await E(() => { __cc.ui.tab = 'staff'; __cc.ui.renderLaptop(); }); await W(300);
  await page.click('[data-act=hire][data-role=stocker]'); await W(300);
  ok(await E(() => !document.getElementById('modal').hidden), `${L}: Bestätigung vor dem Einstellen`);
  await page.click('#modal [data-m="1"]'); await W(400);
  await page.click('[data-act=hire][data-role=fitter]'); await W(200); await page.click('#modal [data-m="1"]'); await W(900);
  ok(await E(() => __cc.eco.staffCount('stocker') === 1 && __cc.eco.staffCount('fitter') === 1 && __cc.staff.workers.length === 2), `${L}: Lagerist + Monteur eingestellt`);
  await W(800); await E(() => __cc.ui.tickStaff()); await shot(`${L}-15-laptop-staff`);
  // Software: erst gesperrt, dann Regeln per Klick setzen
  await E(() => { __cc.ui.tab = 'software'; __cc.ui.renderLaptop(); }); await W(300); await shot(`${L}-16a-laptop-software-locked`);
  ok(await E(() => document.querySelectorAll('.sw.off').length === 4), `${L}: Software ohne Ausbau gesperrt`);
  await E(() => { for (const id of ['sw_dispatch', 'sw_reorder', 'sw_accept', 'insurance']) __cc.buyUpgrade(id); __cc.ui.renderLaptop(); }); await W(300);
  await page.click('[data-act=rule][data-rule=autoDispatch]'); await W(150);
  await page.click('[data-act=rule][data-rule=insure]'); await W(150);
  await page.click('[data-act=rule][data-rule=accept]'); await W(150);
  await page.click('[data-act=ruleClient][data-c=starfall]'); await W(150);
  await page.click('[data-act=ruleClient][data-c=vance]'); await W(150);
  await page.selectOption('#reoSel', 'k:kestrel'); await page.click('[data-act=reoAdd]'); await W(150);
  await page.selectOption('#reoSel', 'a:a762'); await page.click('[data-act=reoAdd]'); await W(150);
  await page.click('[data-act=reoStep][data-key="k:kestrel"][data-n="1"]'); await W(150);
  await page.click('[data-act=reoStep][data-key="a:a762"][data-n="5"]'); await W(150);
  await E(() => { const r = document.querySelector('input[data-rule=autoDispatch][data-k=wait]'); r.value = 90; r.dispatchEvent(new Event('input', { bubbles: true })); r.dispatchEvent(new Event('change', { bubbles: true })); });
  await E(() => { const r = document.querySelector('input[data-rule=accept][data-k=minPay]'); r.value = 1500; r.dispatchEvent(new Event('change', { bubbles: true })); });
  await W(300);
  const R = await E(() => JSON.parse(JSON.stringify(__cc.eco.rules())));
  ok(R.autoDispatch.on === true && R.autoDispatch.wait === 90 && R.insure === true && R.accept.on === true && R.accept.minPay === 1500 && R.accept.clients.join() === 'starfall,vance'
    && R.reorder['k:kestrel'] === 6 && R.reorder['a:a762'] === 10, `${L}: Regeln per Klick gesetzt ${JSON.stringify(R)}`);
  ok(await E(() => ['autoDispatch', 'reorder', 'accept', 'insure'].every(r => __cc.eco.ruleActive(r))), `${L}: alle Regeln aktiv`);
  await shot(`${L}-16-laptop-software`);
  await E(() => { __cc.ui.tab = 'books'; __cc.ui.renderLaptop(); }); await W(400); await shot(`${L}-11-laptop-books`);
  ok(await E(() => !!document.querySelector('.ledger tr.ev.robbery')), `${L}: Überfall im Logbuch`);
  ok(await E(() => document.querySelectorAll('.lt-tabs button').length === 7), `${L}: Laptop mit 7 Reitern`);
  await E(() => __cc.ui.closeLaptop());
  // HUD: Lohn-Puls, Streik, Personal-Zeile
  await E(() => { const a = __cc, e = a.eco; e.S.money = -400; for (const ev of e.update(.1)) a.events(ev.type, ev); a.ui.onEvent('wage', { n: 75 }); });
  await W(500); await shot(`${L}-14-hud-staff`);
  ok(await E(() => !document.querySelector('.h-strike').hidden && !document.querySelector('.h-wage').hidden && document.querySelectorAll('.h-side .sc.staff').length === 2), `${L}: HUD Streik + Lohn + Personal`);
  await E(() => { const a = __cc, e = a.eco; e.S.money = 5000; for (const ev of e.update(.1)) a.events(ev.type, ev); });
  // Pausemenü
  await E(() => __cc.ui.openPause()); await W(700); await shot(`${L}-12-pause`);
  ok(await E(() => __cc.ui.mode === 'pause' && __cc.paused), `${L}: Pause hält das Spiel an`);
  await E(() => { __cc.ui.page = 'save'; __cc.ui.renderMenu(); }); await W(400); await shot(`${L}-13-pause-save`);
  await E(() => __cc.ui.showMenu());
}
// Tutorial überspringen + Spielstand-Platz 3 aufräumen
const sk = await E(() => { const a = __cc; a.newGame(); a.ui.play(); a.ui.tut.skip(); const r = a.ui.tut.active(); localStorage.removeItem('crate.save.3'); return r; });
ok(sk === false, 'Tutorial lässt sich überspringen');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'UI-SHOTS FAIL' : 'UI-SHOTS OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
