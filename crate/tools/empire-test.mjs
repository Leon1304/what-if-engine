// Imperium, Macht & Schutz, Luxus-Käufe (empire.js, EMPIRE.md): Kaufen, Vorteile, Einnahmen, Tageskosten, Rivalen, Wachen, Spielautomat, Speichern/Laden.
//   node crate/tools/empire-test.mjs [ausgabeordner]   → endet mit EMPIRE OK

import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-empire'); fs.mkdirSync(out, { recursive: true });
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
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; });
// 1) Sperren und Kaufen
let r = await E(() => { const A = __cc; A.eco.S.money = 1e7; A.eco.S.xp = 0; return { lvl: A.empAct('buy', 'kiosk').err, money0: A.empire.incDay() }; });
ok(r.lvl === 'lvl' && r.money0 === 0, 'Stufe zu niedrig: kein Kauf ' + JSON.stringify(r));
r = await E(() => { const A = __cc; A.eco.S.xp = 9000; const m = A.eco.S.money; const b = ['kiosk', 'laundry', 'bar', 'depot', 'club'].map(id => A.empAct('buy', id).ok);
  return { b, paid: m - A.eco.S.money, twice: A.empAct('buy', 'kiosk').err, inc: A.empire.incDay(), poor: (A.eco.S.money = 10, A.empAct('buy', 'nightclub').err) }; });
ok(r.b.every(Boolean) && r.paid === 8000 + 22000 + 55000 + 95000 + 70000 && r.twice === 'owned' && r.inc === 900 + 2000 + 4200 + 5200 + 4800 && r.poor === 'money', 'Geschäfte kaufen, Einnahmen je Tag ' + JSON.stringify(r));
// 2) Vorteile wirken in der Wirtschaft
r = await E(() => { const A = __cc, e = A.eco; e.S.money = 1e7; const p0 = e.price('a:a9', 10); const c0 = e.customerRate({ stockKinds: ['a:a9'], hour: 20 });
  const pk = { buy: +e._pk('buy').toFixed(3), cust: +e._pk('customers').toFixed(3), contract: +e._pk('contract').toFixed(3), decay: +e._pk('heatDecay').toFixed(3) };
  A.empire.S.own.depot.dmg = true; const p1 = e.price('a:a9', 10); A.empire.S.own.depot.dmg = false; return { pk, p0, p1 }; });
ok(r.pk.buy === .92 && r.pk.cust === 1.2 && r.pk.contract === 1.06 && r.pk.decay === 1.35 && r.p1 > r.p0, 'Vorteile (Großhandel, Kunden, Aufträge, Hitze), beschädigt ohne Vorteil ' + JSON.stringify(r));
// 3) Ausbau und Einnahmen
r = await E(() => { const A = __cc, e = A.eco, S = A.empire.S; e.S.money = 1e7; const u = A.empAct('up', 'kiosk').ok; const inc = A.empire.incOf('kiosk');
  const m = e.S.money; for (let i = 0; i < 600; i++) { e.S.time += 1; A.empire.update(1); } return { u, inc, got: Math.round(e.S.money - m), day: Math.round(A.empire.incDay() / 2) }; });
ok(r.u && r.inc === 900 * 1.4 && Math.abs(r.got - r.day) <= 40, 'Ausbau +40 %, Einnahmen laufen (halber Tag ≈ halbe Tageseinnahmen) ' + JSON.stringify(r));
// 4) Kontakte + Wachen: Tageskosten, abspringen ohne Geld
r = await E(() => { const A = __cc, e = A.eco, S = A.empire.S; e.S.money = 1e7;
  const c = [A.empAct('cont', 'police').ok, A.empAct('cont', 'mayor').ok]; const need = A.empAct('guard', '', '1').err; A.buyUpgrade('guardhouse'); const g = A.empAct('guard', '', '1').ok && A.empAct('guard', '', '1').ok;
  const rent = +e._pk('rent').toFixed(2), heat = +e._pk('heatGain').toFixed(2), burg = +A.empire.guardF().toFixed(2), bc = A.burglars?.chance?.();
  A.empire.update(.01); const d0 = S.day; let k = 0; while (S.day === d0 && k++ < 100) { e.S.time += 30; A.empire.update(.01); }
  const m = e.S.money; e.S.time += 1200; A.empire.update(.01); const paid = Math.round(m - e.S.money);
  e.S.money = 0; e.S.time += 1300; A.empire.update(.01);
  return { c, need, g, rent, heat, burg, bc: bc != null, paid, after: { cont: Object.keys(S.cont), guards: S.guards } }; });
ok(r.c.every(Boolean) && r.need === 'need' && r.g && r.rent === .6 && r.heat === .7 && r.burg === .45 && r.bc, 'Kontakte + Wachleute (Wachhaus nötig), Vorteile ' + JSON.stringify(r));
ok(r.paid === 4500 + 6500 + 2 * 1800 && r.after.cont.length === 0 && r.after.guards === 0, 'Tageskosten abgebucht, ohne Geld springen alle ab ' + JSON.stringify(r));
// 5) Rivalen: Vorwarnung, Schutzgeld, Wachtrupp, Verlust → Reparatur
r = await E(() => { const A = __cc, e = A.eco, S = A.empire.S; e.S.money = 1e7;
  S.nextAtt = e.S.time; A.empire.update(.01); const a1 = S.att ? { id: S.att.id, warn: Math.round(S.att.until - S.att.at) } : null;
  const po = A.empAct('payoff').ok, gone = !S.att;
  S.nextAtt = e.S.time; A.empire.update(.01); const sq = A.empAct('squad').ok, sq2 = A.empAct('squad').err;
  // Verlust erzwingen: Zufall auf 0
  const rr = e.rand; e.rand = () => 0; S.att.until = e.S.time; const id = S.att.id; A.empire.update(.01); e.rand = rr;
  const dmg = S.own[id].dmg, inc0 = A.empire.incOf(id), up = A.empAct('up', id).err, rep = A.empAct('repair', id).ok;
  return { a1, po, gone, sq, sq2, dmg, inc0, up, rep, fixed: !S.own[id].dmg, stats: S.stats }; });
ok(r.a1 && r.a1.warn === 120 && r.po && r.gone, 'Angriff mit 120 s Vorwarnung, Schutzgeld wendet ab ' + JSON.stringify(r));
ok(r.sq && r.sq2 === 'sent' && r.dmg && r.inc0 === 0 && r.up === 'dmg' && r.rep && r.fixed && r.stats.lost >= 1, 'Wachtrupp einmal, verloren → beschädigt, keine Einnahmen, Reparatur ' + JSON.stringify(r));
// 6) Luxus: Autos, Trophäen, Spielautomat
r = await E(() => { const A = __cc, e = A.eco; e.S.money = 1e7; e.S.xp = 20000;
  const no = [A.empAct('car', 'coupe').err, A.empAct('trophy', 'kestrel').err, A.empAct('slot', '100').err];
  A.buyUpgrade('lot_south'); A.buyUpgrade('garage3'); A.buyUpgrade('lounge');
  const cars = ['coupe', 'muscle', 'suv'].map(id => A.empAct('car', id).ok), full = A.empAct('car', 'hyper').err, sold = A.empAct('sellCar', 'suv').ok;
  const tr = A.empAct('trophy', 'kestrel').ok; let win = 0, n = 0; for (let i = 0; i < 400; i++) { const s = A.empAct('slot', '100'); if (s.ok) { n++; win += s.win; } }
  return { no, cars, full, sold, tr, n, rtp: +(win / (n * 100)).toFixed(2), bad: A.empAct('slot', '7').err }; });
ok(r.no.every(x => x === 'need') && r.cars.every(Boolean) && r.full === 'full' && r.sold && r.tr, 'Autos (3 Plätze, Verkauf), Trophäe, Ausbau nötig ' + JSON.stringify(r));
ok(r.n === 400 && r.rtp > .3 && r.rtp < 1.6 && r.bad === 'bet', 'Spielautomat zahlt aus, Bank gewinnt meist ' + JSON.stringify(r));
// 7) Speichern/Laden, alter Spielstand ohne Imperium
r = await E(() => { const A = __cc; const before = JSON.stringify(A.empire.S.own); A.save('3'); A.newGame(); const empty = Object.keys(A.empire.S.own).length; A.load('3'); A.ui.play(); A.pause(false);
  const after = JSON.stringify(A.empire.S.own); delete A.eco.S.emp; A.save('3'); A.load('3'); A.ui.play(); A.pause(false); return { same: before === after, empty, old: Object.keys(A.empire.S.own).length, perk: A.eco._pk('buy') }; });
ok(r.same && r.empty === 0 && r.old === 0 && r.perk === 1, 'Speichern/Laden, Neues Spiel leer, alter Spielstand lädt ' + JSON.stringify(r));
// 8) Laptop-Reiter
await E(() => { const A = __cc; A.eco.S.money = 1e7; A.eco.S.xp = 20000; ['kiosk', 'bar'].forEach(id => A.empAct('buy', id)); A.ui.openLaptop(); A.ui.tab = 'empire'; A.ui.renderLaptop(); });
await W(500);
r = await E(() => ({ pins: document.querySelectorAll('.tab-empire .pin').length, own: document.querySelectorAll('.tab-empire .pin.own').length, cards: document.querySelectorAll('.tab-empire .em-card').length }));
ok(r.pins === 10 && r.own === 2 && r.cards >= 10, 'Reiter Imperium: Karte mit 10 Geschäften ' + JSON.stringify(r));
await snap('01-imperium');
await E(() => document.querySelector('.tab-empire .pin[data-id="laundry"]')?.dispatchEvent(new MouseEvent('click', { bubbles: true }))); await W(300);
await E(() => document.querySelector('.tab-empire button[data-op="buy"]')?.click()); await W(300);
r = await E(() => Object.keys(__cc.empire.S.own).length); ok(r === 3, 'Kaufen per Knopf im Reiter');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'EMPIRE FAIL' : 'EMPIRE OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
