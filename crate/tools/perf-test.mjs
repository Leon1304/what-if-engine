// Leistungs-Test (Leon 02.12.2026: „wenn alles freigeschaltet ist, laggt das Spiel“): alle Ausbauten kaufen, dann
//   1) immer gleich viele Punktlichter beim Rendern (lightpool.js) – auch wenn Labor-/Laden-Lampen an- und ausgehen → keine Shader-Neuübersetzung
//   2) Bündelung ruhender Teile greift (batch.js); ein bewegtes und ein versteckt-geschaltetes Original fallen sofort heraus, das Bündel wird neu gebaut
//   3) Bild mit und ohne Bündelung gleich (mittlere Abweichung klein)
//   4) beim Herumlaufen entstehen keine neuen Shader mehr (nach dem Vorübersetzen)
//   node crate/tools/perf-test.mjs [--burglary]   → endet mit PERF OK
//   --burglary: alles bei laufendem Einbruch (3 Einbrecher), Spieler mit Weste und gezogener Waffe, schießt beim Herumlaufen (Mündungsfeuer, Treffer, Blut)
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.quality = 'high'; A.applySettings(); A.newGame(); A.ui.play?.(); A.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  A.eco.S.money = 1e9; A.eco.S.xp = 1e7; let go = true; while (go) { go = false; for (const u of A.eco.upgradeList()) if (!u.owned && A.buyUpgrade(u.id).ok) go = true; } });
ok(await E(() => __cc.eco.upgradeList().every(u => u.owned)), 'alle Ausbauten gekauft');
const BURG = process.argv.includes('--burglary');
if (BURG) await E(() => { const A = __cc, D = A.defense, ia = A.interact; A.burglars.start(3, 1, true);
  const v = A.items.create('v:medium', []); D.wear(v, ia); const g = A.items.create('w:falcon', ['reddot', 'laser']); A.items.stash(g, 'hand'); ia.hand.push(g);
  for (let i = 0; i < 4; i++) { const m = A.items.create('g:r556', []); D.setRounds(m, 30); A.items.stash(m, 'belt', { o: 0, s: i }); D.S(0).belt[i] = m.id; }
  D.arm(g, ia); D.reloadNow(ia); });
await W(9000);
if (BURG) ok(await E(() => !!__cc.burglars.R && __cc.burglars.R.list.length > 0 && __cc.defense.S(0).armed), 'Einbruch läuft, Waffe im Anschlag');
// 1) Lichterzahl beim Rendern an mehreren Stellen (Labor-/Ladennähe schaltet deren Lampen)
const spots = [[-2, -4], [0, 4], [-6, 8], [12, -6], [-12, -8], [4, 9]];
const counts = await E(async spots => { const A = __cc, LP = A.lightPool, out = [];
  for (const [x, z] of spots) { A.player.pos.set(x, 1.6, z); await new Promise(r => setTimeout(r, 350));
    LP.apply(A.camera); let n = 0; A.scene.traverseVisible(o => { if (o.isPointLight) n++; }); LP.restore(); out.push(n); }
  return { out, N: LP.n }; }, spots);
ok(counts.out.every(n => n === counts.N), `immer ${counts.N} Punktlichter beim Rendern: ${counts.out.join(' ')}`);
// 2) Bündelung
const st = await E(() => __cc.batch.stats());
ok(st.batched > 500 && st.batches < st.batched, `ruhende Teile gebündelt: ${st.batched} Teile in ${st.batches} Bündeln`);
const ej = await E(async () => { const A = __cc, B = A.batch, list = [...B.src.keys()]; const a = list[0], b = list[list.length >> 1];
  const ka = B.src.get(a).key, kb = B.src.get(b).key, wait = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => requestAnimationFrame(r))));
  a.position.y += .5; b.visible = false; await wait();
  const r = { aOut: !B.src.has(a) && a.layers.mask === 1, bOut: !B.src.has(b) && b.layers.mask === 1, ga: !B.groups.get(ka)?.srcs.has(a), gb: !B.groups.get(kb)?.srcs.has(b) };
  a.position.y -= .5; b.visible = true; return r; });
ok(ej.aOut && ej.ga, 'bewegtes Teil fällt aus dem Bündel (wieder einzeln sichtbar)');
ok(ej.bOut && ej.gb, 'versteckt geschaltetes Teil fällt aus dem Bündel');
// 3) Bild gleich mit/ohne Bündelung (ruhige Kamera, Mittelwert über das ganze Bild)
// (mit --burglary: Einbrecher laufen und blinken → für den Bildvergleich kurz abbrechen, danach neu starten)
if (BURG) await E(() => { __cc.burglars.clear(); __cc.burglars.R = null; __cc.defense.toggleDraw(); });   // Waffe ins Holster (Hände wippen sonst zwischen den Bildern)
if (BURG) { await W(1500); await E(() => __cc.pause(true)); }   // Personal läuft nach dem Einbruch aus der Pausenecke zurück → Spiel anhalten (Bild läuft weiter, Bündeln auch)
const shot = async () => { await W(1200); const b = await page.screenshot(); return b; };
await E(() => { const A = __cc; A.player.pos.set(-2, 1.6, -4); A.player.yaw = Math.PI; A.player.pitch = -.05; A.light?.setHour?.(13); });
// Spieler setzt sich nach dem Versetzen noch (Kamera wippt 1 px → Kanten im ganzen Bild): erst landen lassen, dann Spiel anhalten (Bild und Bündeln laufen weiter)
if (!BURG) { await W(1500); await E(() => __cc.pause(true)); }
const img1 = await shot();
await E(() => { const B = __cc.batch; B.on = false; B.clear(); });
const img2 = await shot();
await E(() => { __cc.batch.on = true; });
await E(() => __cc.pause(false));
const diff = await E(async ([a, b]) => { const load = s => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = 'data:image/png;base64,' + s; });
  const [ia, ib] = await Promise.all([load(a), load(b)]); const c = document.createElement('canvas'); c.width = ia.width; c.height = ia.height; const g = c.getContext('2d', { willReadFrequently: true });
  g.drawImage(ia, 0, 0); const da = g.getImageData(0, 0, c.width, c.height).data; g.drawImage(ib, 0, 0); const db = g.getImageData(0, 0, c.width, c.height).data;
  let s = 0, big = 0; for (let i = 0; i < da.length; i += 4) { const d = (Math.abs(da[i] - db[i]) + Math.abs(da[i + 1] - db[i + 1]) + Math.abs(da[i + 2] - db[i + 2])) / 3; s += d; if (d > 40) big++; }
  return { mean: +(s / (da.length / 4)).toFixed(2), big: +(100 * big / (da.length / 4)).toFixed(2) }; }, [img1.toString('base64'), img2.toString('base64')]);
ok(diff.mean < 4 && diff.big < 1.5, `Bild mit/ohne Bündelung gleich (mittlere Abweichung ${diff.mean}, stark abweichend ${diff.big} %)`);
// 4) keine neuen Shader beim Herumlaufen
if (BURG) await E(() => { __cc.burglars.start(3, 1, true); __cc.defense.toggleDraw(); });
await W(6000);
const progs = await E(async () => { const A = __cc, R = A.renderer, p0 = R.info.programs.length, t0 = performance.now();
  let shotT = 0, shots = 0;
  while (performance.now() - t0 < 8000) { const t = performance.now(); A.player.yaw += .05; A.player.pos.set(-2 + 8 * Math.sin(t / 1500), 1.6, -2 + 7 * Math.cos(t / 1900));
    if (A.burglars?.R && t - shotT > 300) { shotT = t; const D = A.defense; D.S(0).hp = 100; const g = D.gun(); if (g && D.loaded(g) <= 0) D.reloadNow(); A.interact.aim(); if (D.fire()) shots++; }
    await new Promise(r => requestAnimationFrame(r)); }
  return [p0, R.info.programs.length, shots]; });
if (BURG) ok(progs[2] > 10, `beim Herumlaufen geschossen: ${progs[2]} Schüsse`);
ok(progs[1] - progs[0] <= 2, `beim Herumlaufen kaum neue Shader: ${progs[0]} → ${progs[1]}`);
await browser.close(); srv.close();
console.log(fails ? `PERF FAIL (${fails})` : 'PERF OK'); process.exit(fails ? 1 : 0);
