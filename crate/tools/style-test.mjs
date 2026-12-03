// Gestaltung (custom.js, Laptop-Reiter „Gestalten“): Bereiche gesperrt/frei, Ruf-Stufe, Preis, Vorschau ohne Kosten, Farbe nur an den Hallen-Teilstücken
// (Hof/Nachbarhäuser unverändert, Lightmap bleibt), Lampen getönt (bunte nicht), Speichern/Laden, Neues Spiel = Original, Reiter zeichnet, Aufwand je Bild.
//   node crate/tools/style-test.mjs   → endet mit STYLE OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 960, height: 540 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(1, 4).join('\n')); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text().slice(0, 300)); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });

const r = await E(async () => {
  const A = __cc, AS = await import('./js/assets.js'), C = A.custom, out = {}, sleep = ms => new Promise(r => setTimeout(r, ms));
  A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.pcTour = 'done'; A.eco.S.tut = 99; await sleep(500);
  const hex = tag => AS.styleMaterials(tag).map(m => m.color.getHexString()), yard = () => AS.allMaterials().filter(m => m.name === 'tin_red' && !m.userData.style).map(m => m.color.getHexString()).join();
  out.mats = ['hall.wall', 'hall.floor', 'hall.beam', 'hall2.wall', 'lab.wall', 'lab.floor'].map(k => [k, AS.styleMaterials(k).length, AS.styleMaterials(k).every(m => !m.userData.gi || m.lightMap !== undefined)]);
  out.lm = AS.styleMaterials('hall.wall').some(m => m.lightMap);
  const yard0 = yard(), wall0 = hex('hall.wall').join();
  // gesperrt: Halle 2/Labor ohne Ausbau, Stufe zu niedrig, kein Geld
  out.area = A.styleAct('pick', 'hall2', 'wall', 'grey').err;
  out.lvl = A.styleAct('pick', 'hall', 'wall', 'black').err;
  A.eco.S.money = 100; out.money = A.styleAct('pick', 'hall', 'wall', 'grey').err;
  A.eco.S.money = 1e6; A.eco.S.xp = 1e7; A.eco.S.upgrades.hall2 = true; A.refresh(); await sleep(300);
  // Vorschau kostet nichts
  A.ui.openLaptop(); await sleep(300); A.ui.tab = 'style'; A.ui.renderLaptop();
  const m0 = A.eco.S.money; await C.uiAct({ op: 'pick', s: 'wall', id: 'petrol' }); await sleep(80);
  out.pv = { col: hex('hall.wall')[0], paid: m0 - A.eco.S.money, html: !!document.querySelector('.tab-style .sy-pv') || (A.ui.renderLaptop(), !!document.querySelector('.lt-body .sy-pv')) };
  await C.uiAct({ op: 'drop' }); await sleep(80); out.pvBack = hex('hall.wall')[0] === wall0.split(',')[0];
  // kaufen + wählen
  const r1 = A.styleAct('pick', 'hall', 'wall', 'petrol'), r2 = A.styleAct('pick', 'hall', 'floor', 'epoxy_green'), r3 = A.styleAct('pick', 'hall', 'light', 'cool');
  const r4 = A.styleAct('pick', 'hall2', 'wall', 'petrol');   // schon gekauft → gratis
  await sleep(200);
  out.buy = { ok: r1.ok && r2.ok && r3.ok && r4.ok, cost: [r1.cost, r2.cost, r3.cost, r4.cost], wall: hex('hall.wall')[0], h2: hex('hall2.wall')[0], floorR: AS.styleMaterials('hall.floor')[0].roughness, yardSame: yard() === yard0 };
  const lt = C.lights.filter(([L, a]) => a === 'hall'), tinted = lt.filter(([L]) => L.userData.scA).length;
  out.lights = { n: lt.length, tinted };
  out.tab = (A.ui.renderLaptop(), document.querySelectorAll('.lt-body .sy-sw button').length);
  A.ui.closeLaptop?.();
  // Aufwand: frame() 300× (inkl. 1 Lampen-Suche)
  let t0 = performance.now(); for (let i = 0; i < 300; i++) C.frame(1 / 60); const per = (performance.now() - t0) / 300;
  t0 = performance.now(); C._scan(); out.cost = { frameMs: +per.toFixed(3), scanMs: +(performance.now() - t0).toFixed(2) };
  // Speichern / Laden / Neues Spiel
  A.save('styleqa'); A.newGame(); await sleep(300); out.fresh = { wall: hex('hall.wall')[0] === wall0.split(',')[0], own: Object.keys(A.eco.S.style.own).length };
  A.load('styleqa'); await sleep(300); out.loaded = { wall: hex('hall.wall')[0], h2: hex('hall2.wall')[0], own: Object.keys(A.eco.S.style.own).length };
  // Bereich zurücksetzen
  A.styleAct('reset', 'hall'); await sleep(100); out.reset = hex('hall.wall')[0] === wall0.split(',')[0];
  out.why = A.eco.S.log.filter(e => String(e.why).startsWith('style:')).length;
  // Firmenname & Logo: Schilder kaufen (Stufe, Geld), danach gratis ändern, Eingaben geprüft
  const xp = A.eco.S.xp; A.eco.S.xp = 0; out.bLvl = A.styleAct('signs').err; A.eco.S.xp = xp;
  A.eco.S.money = 100; out.bMoney = A.styleAct('signs').err; A.eco.S.money = 1e6;
  const s1 = A.styleAct('signs'), s2 = A.styleAct('signs'), m1 = A.eco.S.money;
  A.styleAct('brand', { name: '<b>Iron</b> Harbor Supply Company Ltd', sym: 'bolt', c1: '#e7b21e', bg: '#ff00ff', font: 'block' });
  await sleep(300);
  const B = A.eco.S.style.brand, Sg = C.signs, P = A.phys, V = (await import('three')).Vector3;
  const hit = P.ray(new V(44, 4.15, 3), new V(-1, 0, 0), 6);
  out.brand = { cost: [s1.cost, s2.cost], free: m1 === A.eco.S.money, name: B.name, sym: B.sym, bg: B.bg, font: B.font, vis: Sg.root.visible,
    neonHidden: A.stations.neon?.obj ? A.stations.neon.obj.visible === false : 'kein Neon', pyl: hit ? +hit.toi.toFixed(2) : null,
    sig: Sg.sig.includes('Iron') };
  // zweiter Lkw dazugekauft → bekommt seinen Aufkleber
  for (const u of ['z_dock2', 'truck2']) A.eco.S.upgrades[u] = true; A.refresh(); await sleep(300);
  out.brand.decals = A.stations.trucks.filter(T => T.obj).map(T => !!T.obj.userData.brandDecal?.visible);
  // Name im Laptop eintippen
  A.ui.openLaptop(); await sleep(200); A.ui.tab = 'style'; A.ui.renderLaptop(); await sleep(100);
  const inp = document.getElementById('styName'); out.ui = { inp: !!inp, syms: document.querySelectorAll('.lt-body .sy-sym').length, dots: document.querySelectorAll('.lt-body .sy-dot').length };
  if (inp) { inp.value = 'Night Owl Arms'; inp.dispatchEvent(new Event('input', { bubbles: true })); inp.dispatchEvent(new Event('change', { bubbles: true })); }
  await sleep(150); out.ui.name = A.eco.S.style.brand.name; A.ui.closeLaptop?.();
  A.save('styleqa'); A.newGame(); await sleep(300);
  out.bFresh = { vis: C.signs.root.visible, cols: C.signs.cols.length, name: A.eco.S.style.brand.name, on: A.eco.S.style.brand.on, decals: A.stations.trucks.some(T => T.obj?.userData.brandDecal?.visible) };
  A.load('styleqa'); await sleep(300);
  out.bLoad = { vis: C.signs.root.visible, cols: C.signs.cols.length, name: A.eco.S.style.brand.name, sym: A.eco.S.style.brand.sym };
  return out;
});
ok(r.mats.every(([k, n]) => n > 0), 'eigene Materialien je Bereich: ' + r.mats.map(([k, n]) => k + '×' + n).join(', '));
ok(r.lm, 'Lightmap bleibt auf den Hallenwänden');
ok(r.area === 'area' && r.lvl === 'level' && r.money === 'money', `gesperrt: Bereich (${r.area}), Ruf-Stufe (${r.lvl}), Geld (${r.money})`);
ok(r.pv.col === '1f5661' && r.pv.paid === 0 && r.pvBack, `Vorschau zeigt die Farbe (${r.pv.col}) ohne Kosten (${r.pv.paid}), Verwerfen stellt zurück (${r.pvBack})`);
ok(r.buy.ok && r.buy.cost[0] > 0 && r.buy.cost[3] === 0 && r.buy.wall === '1f5661' && r.buy.h2 === '1f5661' && r.buy.floorR < .4, `gekauft/gewählt (${r.buy.cost.join(', ')}), Halle 2 nutzt gekaufte Farbe gratis`);
ok(r.buy.yardSame, 'Hof/Nachbarhäuser behalten ihre Farbe');
ok(r.lights.n >= 8 && r.lights.tinted >= r.lights.n * .6, `Lampen in Halle 1 getönt: ${r.lights.tinted}/${r.lights.n}`);
ok(r.tab > 30, `Reiter zeigt ${r.tab} Farbfelder`);
ok(r.cost.frameMs < .15 && r.cost.scanMs < 8, `Aufwand: ${r.cost.frameMs} ms je Bild, Lampensuche ${r.cost.scanMs} ms (alle 3 s)`);
ok(r.fresh.wall && r.fresh.own === 0, 'Neues Spiel: Original-Farben, nichts gekauft');
ok(r.loaded.wall === '1f5661' && r.loaded.h2 === '1f5661' && r.loaded.own === 3, `Laden stellt Auswahl und Käufe wieder her (${r.loaded.own} gekauft)`);
ok(r.reset && r.why >= 3, `Bereich zurücksetzen · Kassenbuch ${r.why} Einträge`);
ok(r.bLvl === 'level' && r.bMoney === 'money', `Schilder gesperrt: Ruf-Stufe (${r.bLvl}), Geld (${r.bMoney})`);
ok(r.brand.cost[0] > 0 && r.brand.cost[1] === 0 && r.brand.free, `Schilder einmal kaufen (${r.brand.cost.join(', ')}), Ändern gratis`);
ok(r.brand.name.startsWith('bIron/b Harbor') && r.brand.name.length <= 22 && r.brand.name === r.brand.name.trim() && !/[<>]/.test(r.brand.name), `Name bereinigt/gekürzt: "${r.brand.name}"`);
ok(r.brand.sym === 'bolt' && r.brand.font === 'block' && r.brand.bg !== '#ff00ff', `Zeichen/Schrift gesetzt, ungültige Farbe abgelehnt (${r.brand.bg})`);
ok(r.brand.vis && r.brand.sig && r.brand.neonHidden !== false, `Schilder sichtbar und neu gezeichnet, Leuchtreklame ersetzt (${r.brand.neonHidden})`);
ok(r.brand.pyl && r.brand.pyl > 4 && r.brand.pyl < 4.6, `Firmenschild im Hof hat eine Hitbox (Treffer nach ${r.brand.pyl} m)`);
ok(r.brand.decals.length >= 2 && r.brand.decals.every(Boolean), `Aufkleber auf allen Lkw, auch dazugekauften (${r.brand.decals.filter(Boolean).length}/${r.brand.decals.length})`);
ok(r.ui.inp && r.ui.syms === 9 && r.ui.dots >= 36 && r.ui.name === 'Night Owl Arms', `Laptop: Namensfeld, ${r.ui.syms} Zeichen, ${r.ui.dots} Farbpunkte, Eingabe übernommen ("${r.ui.name}")`);
ok(!r.bFresh.vis && !r.bFresh.cols && !r.bFresh.name && !r.bFresh.on && !r.bFresh.decals, 'Neues Spiel: keine Schilder, keine Hitbox, kein Name');
ok(r.bLoad.vis && r.bLoad.cols > 0 && r.bLoad.name === 'Night Owl Arms' && r.bLoad.sym === 'bolt', `Laden stellt Schilder und Namen wieder her ("${r.bLoad.name}")`);
await browser.close(); srv.close();
console.log(fails ? `STYLE FAIL (${fails})` : 'STYLE OK'); process.exit(fails ? 1 : 0);
