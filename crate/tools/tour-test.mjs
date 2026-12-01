// PC-Führung (pctour.js): startet beim ersten Öffnen des Laptops im Tutorial, geht durch alle Reiter (Reiter offen + hervorgehoben),
// Tasten → / ← , Schließen = Pause, „?“ startet neu, Überspringen, Spielstand behält 'done', alte Stände ohne Tutorial starten sie nicht von selbst.
//   node crate/tools/tour-test.mjs [ausgabeordner] [--3d]   → Bilder je Schritt, endet mit TOUR OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'work/crate-tour'); fs.mkdirSync(out, { recursive: true });
const D3 = process.argv.includes('--3d');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1320, height: 860 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
const st = () => E(() => { const U = __cc.ui, el = document.querySelector('.tour'); return { s: __cc.eco.S.pcTour, tab: U.tab, card: !!el, title: el?.querySelector('.tour-h b')?.textContent,
  hl: [...document.querySelectorAll('.tour-on')].map(b => b.dataset.tab || b.className.split(' ')[0]), mode: U.mode }; });
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => document.fonts.ready);
await E(d3 => { const A = __cc; A.settings.intro = false; A.settings.laptop3d = d3; A.newGame(); A.ui.play(); A.pause(false); }, D3);
await W(600);
const s0 = await E(() => __cc.eco.S.pcTour);
ok(s0 === undefined, 'neues Spiel: Führung noch nicht gesehen');
await E(() => __cc.ui.openLaptop()); await W(D3 ? 2600 : 700);
let s = await st(); ok(s.s === 0 && s.card && s.mode === 'laptop', 'erstes Öffnen im Tutorial: Führung startet ' + JSON.stringify(s));
const { TOUR } = await E(() => import('./js/pctour.js').then(m => ({ TOUR: m.TOUR })));
const seen = [];
for (let i = 0; i < TOUR.length; i++) {
  s = await st(); seen.push(s.title);
  const want = TOUR[i];
  ok(s.s === i && (!want.tab || (s.tab === want.tab && s.hl.includes(want.tab))) && (want.hl !== 'top' || s.hl.length >= 2), `Schritt ${i + 1} ${want.id}: Reiter ${s.tab}, hervorgehoben ${s.hl.join(',') || '–'} · „${s.title}“`);
  await W(350); await snap(String(i + 1).padStart(2, '0') + '-' + want.id);
  if (i < TOUR.length - 1) await page.keyboard.press('ArrowRight');
}
ok(new Set(seen).size === TOUR.length && seen.every(x => x && !x.startsWith('tour.')), 'alle Titel übersetzt und verschieden');
await page.keyboard.press('ArrowLeft'); s = await st(); ok(s.s === TOUR.length - 2, '← geht zurück');
await page.keyboard.press('Enter'); await page.keyboard.press('Enter'); await W(200);
s = await st(); ok(s.s === 'done' && !s.card && s.tab === 'contracts', 'letzter Schritt → fertig, zurück zu Aufträge ' + JSON.stringify(s));
// Neu starten mit „?“, mittendrin schließen und wieder öffnen
await page.click('.lt-help'); await page.keyboard.press('ArrowRight'); await page.keyboard.press('ArrowRight'); s = await st();
ok(s.s === 2 && s.tab === 'shop', '„?“ startet neu, zwei Schritte weiter: Großhandel');
await E(() => __cc.ui.closeLaptop()); await W(D3 ? 1500 : 300); await E(() => __cc.ui.openLaptop()); await W(D3 ? 2600 : 600);
s = await st(); ok(s.s === 2 && s.card && s.tab === 'shop', 'Schließen/Öffnen: Führung geht beim selben Schritt weiter');
await page.click('[data-act="tourSkip"]'); s = await st(); ok(s.s === 'done' && !s.card, 'Überspringen beendet die Führung');
// Speichern/Laden: bleibt fertig
await E(() => { __cc.ui.closeLaptop(); __cc.save('3'); __cc.load('3'); __cc.ui.play(); __cc.pause(false); }); await W(400);
await E(() => __cc.ui.openLaptop()); await W(D3 ? 2600 : 600); s = await st(); ok(s.s === 'done' && !s.card, 'nach dem Laden kein erneuter Start');
// alter Stand ohne pcTour, Tutorial fertig → kein Autostart
await E(() => { const A = __cc; A.ui.closeLaptop(); A.save('3'); const d = JSON.parse(localStorage.getItem('crate.save.3')); delete d.eco.pcTour; d.eco.tut = 99; localStorage.setItem('crate.save.3', JSON.stringify(d)); A.load('3'); A.ui.play(); A.pause(false); });
await W(400); await E(() => __cc.ui.openLaptop()); await W(D3 ? 2600 : 600); s = await st();
ok(s.s === undefined && !s.card, 'alter Stand (Tutorial fertig): keine Führung von selbst');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'TOUR FAIL' : 'TOUR OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
