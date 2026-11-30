// Bildprüfung der Atmosphäre: Lichtstrahlen, Rauchstoß am Schacht (mehrere Zeitpunkte), Werkbank, Tore/Hof, Morgen/Abend, Intro-Fahrt, Titelmenü, Tauben.
// Misst am Ende die Bildrate je Grafikstufe (volle Halle).
//   node crate/tools/look-shots.mjs [ausgabeordner] [--only=name,name] [--nofps]   → Bilder nach work/crate-look/
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'work/crate-look'); fs.mkdirSync(out, { recursive: true });
const only = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean), nofps = process.argv.includes('--nofps');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let errs = 0;
page.on('pageerror', e => { errs++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')); });
page.on('console', m => { if ((m.type() === 'error' || /GL_INVALID|Feedback loop/.test(m.text())) && !/404|fonts|fehlt/.test(m.text())) { errs++; console.log('  console: ' + m.text().slice(0, 200)); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const want = n => !only.length || only.includes(n);
const snap = async n => { await page.screenshot({ path: path.join(out, n + '.png') }); console.log('📷 ' + path.join(out, n + '.png')); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });

// Titelmenü (Kamerafahrt)
if (want('menu')) { await W(4500); await snap('menu'); }
// Intro-Fahrt: drei Zeitpunkte
if (want('intro-1') || want('intro-2') || want('intro-3')) {
  await E(() => { __cc.settings.intro = true; __cc.newGame(); __cc.ui.play(); });
  for (const [n, t] of [['intro-1', 1.1], ['intro-2', 3.3], ['intro-3', 5.6]]) { await E(t => { __cc.pause(true); __cc.cine.introAt(t); }, t); await W(n === 'intro-1' ? 1000 : 350); if (want(n)) await snap(n); }
  await E(() => { __cc.cine.introAt(99); __cc.pause(false); delete __cc.settings.intro; });
  await W(600);
}
// Spiel ohne Oberfläche, Kamera frei
await E(() => { __cc.settings.intro = false; __cc.newGame(); __cc.ui.play(); __cc.pause(false); delete __cc.settings.intro; document.getElementById('ui').style.visibility = 'hidden';
  window.__cam = (eye, at) => { __cc.player.enabled = false; __cc.player.sync = () => {}; const c = __cc.camera; c.position.set(...eye); c.lookAt(...at); }; });
// volle Halle: Auftrag, Lieferung bereit, Werkbank
await E(async () => {
  const A = __cc; A.acceptOffer(A.eco.offers()[0].id); A.eco.S.money = 50000; A.eco.S.xp = 99999;
  A.order({ 'k:kestrel': 2, 'w:vexp9': 3, 'a:a9': 6, 'a:a762': 3, 'm:reddot': 3, 'w:falcon': 2, 'w:brute': 2, 'm:supp_r': 2, 'a:a12': 6 });
  for (let i = 0; i < 300; i++) A.eco.update(.05).forEach(ev => ev.type === 'delivery' && A.stations.queueDelivery(ev.order));
  const S = A.stations, b = S.benches[0]; S.startKit(b, 'falcon'); for (let i = 0; i < 6; i++) { S.stepKit(b); await new Promise(r => setTimeout(r, 300)); }
  S.attachMod(b, A.items.create('m:reddot'));
});
const shot = async (name, eye, at, wait = 500, pre = null) => { if (!want(name)) return; if (pre) await E(pre); await E(([e, a]) => __cam(e, a), [eye, at]); await W(wait); await snap(name); };
const tod = x => E(x => __cc.light.setTime(x), x);

// Schacht: Rauchstoß beim Hebel, mehrere Zeitpunkte
if (['smoke-0', 'smoke-1', 'smoke-2', 'smoke-3', 'smoke-4'].some(want)) {
  await tod(.62); await E(() => __cam([-7.4, 2.1, 1.2], [-12.3, 1.7, -2.6])); await W(400);
  await E(() => __cc.stations.releaseChute());
  let t0 = 0;
  for (const [n, t] of [['smoke-0', .25], ['smoke-1', .8], ['smoke-2', 1.8], ['smoke-3', 3.2], ['smoke-4', 5.5]]) { await W((t - t0) * 1000); t0 = t; if (want(n)) await snap(n); }
}
await tod(.62);
await shot('hall-rays', [-13, 1.7, -8.4], [0, 2.2, 4], 600);
await shot('hall-high', [-14, 5.8, -9.5], [2, 1, 3], 500);
await shot('bench', [4.6, 1.75, 6.6], [3, 1, 10.4], 500, () => __cc.light.setTime(.5));
// Tore: Morgensonne durch offene Rolltore (Lkw unterwegs → Tor offen)
await shot('docks-morning', [-2, 1.8, -3.5], [16, 1.4, 1.5], 900, () => { __cc.light.setTime(.1); for (const T of __cc.stations.trucks) if (T) T.open = 1; });
await shot('yard', [33, 2.2, -9], [16, 2.4, 2], 900, () => { __cc.light.setTime(.45); });
await shot('evening', [-13, 1.7, -8.4], [0, 2.2, 4], 900, () => __cc.light.setTime(1));
await shot('evening-bench', [4.6, 1.75, 6.6], [3, 1, 10.4], 600);
// Tauben: Kamera zu einer Sitzstange
if (want('birds')) { const p = await E(() => { const b = __cc.life.birds.find(b => b.st === 'perch' && b.g.visible); return b ? b.g.position.toArray() : null; });
  if (p) await shot('birds', [p[0] + 1.1, p[1] + .55, p[2] + 1.1], [p[0], p[1] + .05, p[2]], 500, () => __cc.light.setTime(.62)); }
// Abgas: Lkw fährt los
if (want('exhaust')) {
  await tod(.55);
  await E(() => { const T = __cc.stations.trucks[0]; for (let i = 0; i < 40; i++) __cc.fx.exhaust(T); });
  await shot('exhaust', [25, 1.9, -.5], [20.5, 1, 4.5], 1200);
}

// Bildrate je Stufe (volle Halle, Blick über die Halle)
if (!nofps) {
  const fps = await E(async () => {
    const A = __cc, wait = ms => new Promise(r => setTimeout(r, ms)), res = {};
    A.light.setTime(.62, false); __cam([-13, 1.7, -8.4], [0, 2.2, 4]);
    for (const q of ['high', 'mid', 'low']) {
      A.settings.quality = q; A.applySettings(); await wait(1200);
      let n = 0; const t0 = performance.now(); await new Promise(r => { const f = () => { n++; if (performance.now() - t0 < 4000) requestAnimationFrame(f); else r(); }; requestAnimationFrame(f); });
      res[q] = Math.round(n / ((performance.now() - t0) / 1000));
    }
    A.settings.quality = 'high'; A.applySettings(); return res;
  });
  console.log(`fps hoch ${fps.high} · mittel ${fps.mid} · niedrig ${fps.low}`);
}
console.log(errs ? `LOOK FAIL (${errs} Fehler)` : 'LOOK OK');
await browser.close(); srv.close(); process.exit(errs ? 1 : 0);
