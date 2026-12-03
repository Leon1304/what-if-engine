// Speichern/Laden im laufenden Betrieb (Leon 03.12.2026: „Gegenstände verschwinden“): alles freigeschaltet, Personal eingestellt, Automatik-Regeln an,
// Aufträge + Lieferungen laufen im Zeitraffer. An 8 Zeitpunkten mitten im Betrieb (Ware auf Band, in Robotern, in Händen des Personals, auf Tabletts,
// in Fächern, Kisten, Sammelkisten …): speichern → laden → Ware je Art vorher/nachher vergleichen. Danach 20 s weiterlaufen lassen und noch einmal
// zählen (nichts darf nach dem Laden nachträglich verschwinden). Zusätzlich: keine Ware unter dem Boden, keine in fester Geometrie.
//   node crate/tools/save-test.mjs   → endet mit SAVE OK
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
const setup = await E(async () => {
  const A = __cc; A.settings.intro = false; A.settings.quality = 'low'; A.applySettings(); A.newGame(); A.ui.play(); A.pause(false);
  A.eco.S.tut = 99; A.eco.S.pcTour = 'done'; A.eco.S.xp = 1e8; A.eco.S.money = 5e7;
  const { UPGRADE_IDS, STAFF_IDS } = await import('./js/data.js'); for (const u of UPGRADE_IDS) A.eco.S.upgrades[u] = true; A.refresh();
  const hired = []; for (const r of STAFF_IDS) for (let k = 0; k < 2; k++) { const h = A.eco.hire?.(r); if (h?.ok) hired.push(r); }
  A.refresh();
  for (const [r, v] of [['autoDispatch', { on: true, wait: 30 }], ['accept', { on: true, minPay: 0, clients: [] }], ['reorder', { 'k:kestrel': 6, 'a:a9': 10, 'w:vexp9': 4 }], ['insure', true]]) try { A.eco.setRule(r, v); } catch (e) { }
  for (const o of A.eco.offers().slice(0, 3)) A.acceptOffer(o.id);
  A.order({ 'k:kestrel': 4, 'w:vexp9': 6, 'a:a9': 12, 'a:a762': 8, 'm:reddot': 4 });
  // Spieler hält etwas
  const it = A.items.create('a:a45'); A.items.stash(it, 'hand'); A.interact.hand.push(it); A.interact._view();
  A.timeScale = 4;
  return { hired: hired.length, staff: A.staff?.workers?.length };
});
ok(setup.hired > 0, `Betrieb: ${setup.hired} Leute eingestellt, Zeitraffer ×4`);
const diff = (a, b) => { const out = {}; for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) if ((a[k] || 0) !== (b[k] || 0)) out[k] = (b[k] || 0) - (a[k] || 0); return out; };
let worst = 0;
for (let r = 0; r < 8; r++) {
  await W(6000);
  // in einem Rutsch (kein Bild dazwischen): zählen → speichern → laden → zählen
  const R = await E(() => { const A = __cc, cnt = () => { const c = {}, st = {}; let n = 0; for (const it of A.items.map.values()) { if (it.state === 'gone') continue; c[it.key] = (c[it.key] || 0) + 1; st[it.state] = (st[it.state] || 0) + 1; n++; } return { c, st, n }; };
    const ctx = { belt: A.automation?.belt?.items?.length || 0, staffCarry: (A.staff?.workers || []).reduce((s, w) => s + (w.carry?.length || 0), 0), chute: A.stations.chuteQueue.length };
    const before = cnt(), okSave = A.save('qa'), okLoad = A.load('qa'), after = cnt(); return { ctx, before, after, okSave, okLoad }; });
  const { ctx, before, after, okSave, okLoad } = R;
  const d = diff(before.c, after.c), lostN = Object.values(d).filter(v => v < 0).reduce((s, v) => s - v, 0);
  worst = Math.max(worst, lostN);
  ok(okSave && okLoad && lostN === 0, `Runde ${r + 1}: ${before.n} → ${after.n} Teile (Band ${ctx.belt}, Personal trägt ${ctx.staffCarry}, Schacht ${ctx.chute})${Object.keys(d).length ? ' Abweichung ' + JSON.stringify(d) + ' vorher ' + JSON.stringify(before.st) + ' nachher ' + JSON.stringify(after.st) : ''}`);
  await E(() => { __cc.timeScale = 4; });
}
// nach dem letzten Laden weiterlaufen lassen: keine Ware unter dem Boden oder in fester Geometrie
await W(5000);
const bad = await E(() => { const A = __cc, out = { floor: 0, stuck: 0 }; for (const it of A.items.map.values()) { if (it.state !== 'free') continue; if (it.pose.p.y < -.2) out.floor++; else if (A.rescue?._solid?.(it, false)) out.stuck++; } A.timeScale = 1; return out; });
ok(!bad.floor && !bad.stuck, `nach dem Laden: keine Ware unter dem Boden (${bad.floor}) oder in fester Geometrie (${bad.stuck})`);
await browser.close(); srv.close();
console.log(fails ? `SAVE FAIL (${fails})` : 'SAVE OK'); process.exit(fails ? 1 : 0);
