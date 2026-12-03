// Tragen (Leon 02.12.2026): ein Stapel zwischen beiden Händen, nur eine Warenart; gleiche Waffen als Bündel (data.js handLoad/bundleMax).
// Prüft: zweite Art abgelehnt, HUD eine Zeile, 8 Pistolen / 5 Gewehre passen (Grundausstattung), Mods egal, andere Waffe abgelehnt,
// Ausbau carry1 vergrößert das Bündel, Kiste tragen nur mit freien Händen, Speichern/Laden, alter Stand mit zwei Händen
// (zweite Art liegt danach vor dem Spieler, nichts geht verloren). Bilder der Trage-Ansicht.
//   node crate/tools/carry-test.mjs [ausgabeordner]   → endet mit CARRY OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-carry'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.xp = 1e6;
  const Q = new (A.camera.quaternion.constructor)();
  window.__give = (k, mods = []) => { const it = A.items.create(k, mods); A.items.free(it, A.player.pos.clone().setY(.4), Q); const r = A.interact.take(it); if (!r) A.items.remove(it); return r; };
  window.__clear = () => { const I = A.interact; for (const it of I.allHand()) A.items.remove(it); I.hand = []; I._view(); };
  window.__st = () => { const I = A.interact; return { keys: I.hand.map(i => i.key), n: I.handCount(), w: I.handWeight() }; }; });
await W(600);
// 1) eine Warenart
const s1 = await E(() => { __give('w:vexp9'); __give('w:vexp9'); const third = __give('a:a9'); return { ...__st(), third }; });
ok(s1.n === 2 && !s1.third && s1.keys.every(k => k === 'w:vexp9'), 'Pistolen auf dem Stapel, Munition als zweite Art abgelehnt ' + JSON.stringify(s1));
const hud = await E(() => { __cc.ui.update(.016); const el = document.querySelector('.h-hand'); return { rows: el.querySelectorAll('.hd-n').length, sw: !!el.querySelector('.hd-sw'), txt: el.textContent }; });
ok(hud.rows === 1 && !hud.sw, 'HUD: eine Zeile, kein Handwechsel ' + JSON.stringify(hud));
const noX = await E(() => { const I = __cc.interact; return typeof I.switchHand === 'undefined' && !('hands' in I); });
ok(noX, 'keine linke/rechte Hand mehr (switchHand/hands entfallen)');
// 2) Bündel: 8 Pistolen, 9. nicht; 5 Gewehre (Mods egal), 6. nicht; andere Waffe nicht
const s2 = await E(() => { __clear(); const r = []; for (let i = 0; i < 9; i++) r.push(__give('w:vexp9', i % 3 ? [] : ['rmr'])); return { ...__st(), r }; });
ok(s2.n === 8 && s2.r.filter(Boolean).length === 8 && Math.abs(s2.w - 5.9) < 1e-6, '8 Pistolen passen (Platz 5,9 von 6), die 9. nicht ' + JSON.stringify({ n: s2.n, w: s2.w }));
await E(() => __cc.player.pitch = -.1); await W(800); await snap('01-acht-pistolen');
const s3 = await E(() => { __clear(); const r = []; for (let i = 0; i < 6; i++) r.push(__give('w:kestrel', i === 2 ? ['reddot'] : [])); const other = __give('w:falcon'); return { ...__st(), r, other }; });
ok(s3.n === 5 && s3.r.filter(Boolean).length === 5 && !s3.other && Math.abs(s3.w - 6) < 1e-6, '5 Gewehre (mit/ohne Mods) passen, das 6. und eine andere Waffe nicht ' + JSON.stringify({ n: s3.n, w: s3.w }));
await W(800); await snap('02-fuenf-gewehre');
const s4 = await E(() => { __clear(); const r = []; for (let i = 0; i < 3; i++) r.push(__give('w:longshot')); return { ...__st(), r }; });
ok(s4.n === 3 && s4.r.every(Boolean), '3 Präzisionsgewehre passen ' + JSON.stringify(s4));
const s5 = await E(() => { __clear(); __cc.eco.S.upgrades.carry1 = true; const r = []; for (let i = 0; i < 12; i++) r.push(__give('w:vexp9')); const n = __cc.interact.handCount(); delete __cc.eco.S.upgrades.carry1; return { n, max: __cc.eco.bundleMax('pistol') }; });
ok(s5.n === 10 && s5.max === 8, 'Arbeitshandschuhe (carry1): Bündel 10 Pistolen, ohne wieder 8 ' + JSON.stringify(s5));
const s6 = await E(() => { __clear(); for (let i = 0; i < 7; i++) __give('a:a9'); return __st(); });
ok(s6.n === 6, 'Munition: 6 Schachteln (Platz 6) wie bisher ' + JSON.stringify({ n: s6.n }));
await W(800); await snap('03-munition');
// 3) Kiste tragen nur mit freien Händen
const s7 = await E(() => { const A = __cc; const off = A.eco.offers()[0]; const r = A.acceptOffer(off.id); const C = A.cases.ofContract(r.contract.id); C.sealed = true; A.cases._rebody(C);
  const p = C.obj.position, V = A.camera.position.constructor; A.player.spawn(new V(p.x, 0, p.z + 1.6), 0); A.player.update(0); A.player.pitch = -.6; A.interact.aim(); A.interact.primary(); return { carry: !!A.interact.carry, target: !!A.interact.tCase() }; });
ok(!s7.carry, 'Kiste tragen mit Ware in den Händen → nicht möglich ' + JSON.stringify(s7));
// 4) Speichern/Laden
const s8 = await E(() => { const A = __cc; A.save('3'); A.load('3'); A.ui.play(); A.pause(false); return __st(); });
ok(s8.n === 6 && s8.keys.every(k => k === 'a:a9'), 'Speichern/Laden: Stapel bleibt ' + JSON.stringify(s8));
// 5) alter Stand mit zwei Händen (zwei Arten, h = Seite): erste Art in den Händen, zweite liegt vor dem Spieler
const s9 = await E(() => { const A = __cc; A.save('3'); const d = JSON.parse(localStorage.getItem('crate.save.3'));
  const hand = d.items.filter(x => x.s === 'hand'); const tpl = hand[0]; let id = Math.max(...d.items.map(x => x.id)) + 1;
  for (let i = 0; i < 2; i++) d.items.push({ ...tpl, id: id++, key: 'w:kestrel', mods: [], h: 1 });
  localStorage.setItem('crate.save.3', JSON.stringify(d)); A.load('3'); A.ui.play(); A.pause(false);
  const free = [...A.items.map.values()].filter(it => it.key === 'w:kestrel' && it.state === 'free' && it.pose.p.distanceTo(A.player.pos) < 2.5).length;
  return { ...__st(), free }; });
ok(s9.n === 6 && s9.keys.every(k => k === 'a:a9') && s9.free === 2, 'alter Stand mit zwei Arten: Munition in den Händen, 2 Gewehre liegen vor dem Spieler ' + JSON.stringify(s9));
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'CARRY FAIL' : 'CARRY OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
