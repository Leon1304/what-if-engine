// Regressionsprüfungen (Fehlersuche Labor/Laden/Polizei/Hände/Laptop/Wetter/Licht): gezielte Abläufe im headless Chromium, die früher
// Ware verloren, Ressourcen angehäuft oder Zustände hängen gelassen haben.
//   node crate/tools/regress.mjs   → endet mit REGRESS OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg', '.ktx2': 'application/octet-stream' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const until = async (f, ms, what, a) => { try { await page.waitForFunction(f, a, { timeout: ms, polling: 50 }); return true; } catch (e) { return ok(false, 'Zeitüberschreitung: ' + what); } };

await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  // Zählwerte für „häuft sich etwas an?“ (Szene, Lampen, Effekt-Materialien, Ereignis-Empfänger, Physik)
  window.__probe = () => {
    const A = __cc; let lights = 0, lights0 = 0, objs = 0;
    // zufällig kommende Figuren (Passanten, Kundschaft) nicht mitzählen
    const skip = new Set([A.outdoor?.root, ...(A.shop?.customers || []).map(c => c.w.obj), A.shop?.clerk?.w.obj].filter(Boolean));
    const walk = o => { if (skip.has(o)) return; objs++; if (o.isLight && !o.isAmbientLight && o.visible) { lights++; if (!(o.intensity > 0) && o !== A.fx.flashL) lights0++; } for (const c of o.children) walk(c); };
    walk(A.scene);
    return { objs, lights, lights0, mats: A.fx.mats.length, scene2: A.fx.scene2.children.length, listeners: A.listeners.length, hooks: A.hooks.length, items: A.items.map.size,
      colliders: A.phys.world.colliders.len(), bodies: A.phys.world.bodies.len(), cam: A.camera.children.length };
  };
  window.__units = () => { const u = {}; for (const it of __cc.items.map.values()) if (it.state !== 'gone') u[it.key] = (u[it.key] || 0) + 1; return u; };
});
const P0 = await E(() => __probe());
const same = (a, b, ks) => ks.every(k => a[k] === b[k]);
const KS = ['objs', 'lights', 'mats', 'scene2', 'listeners', 'hooks', 'items', 'colliders', 'bodies', 'cam'];

// ---------- 1) Ressourcen bleiben gleich: Laden, Grafikstufe, neues Spiel ----------
await E(() => { const A = __cc; A.newGame(); A.ui.play(); A.pause(false); document.getElementById('ui').style.visibility = 'hidden'; A.eco.S.money = 2e6; A.eco.S.xp = 20000;
  for (const id of ['z_racks', 'hall2', 'z_lab', 'growbox1', 'growbox2', 'dryrack', 'reactor', 'press', 'packtable', 'stash', 'shop', 'shop_neon', 'shop_case', 'shop_cam', 'jack', 'forklift', 'z_workshop', 'cart']) A.buyUpgrade(id); });
await W(2500);
await E(() => __cc.save('3'));
await E(() => __cc.load('3')); await W(400);
const L1 = await E(() => __probe());
for (let i = 0; i < 3; i++) { await E(() => __cc.load('3')); await W(400); }
const L3 = await E(() => __probe());
if (process.env.RDBG) console.log('L1', JSON.stringify(L1));
ok(same(L1, L3, KS), 'Laden ×3: Szene, Lichter, Materialien, Ereignis-Empfänger, Kollision gleich ' + JSON.stringify(L3));
ok(L3.lights0 === 0, `keine sichtbare Lampe mit Stärke 0 (außer Mündungsblitz): ${L3.lights0}`);
for (const q of ['low', 'mid', 'high', 'low', 'high']) { await E(q => { __cc.settings.quality = q; __cc.applySettings(); }, q); await W(250); }
const Q5 = await E(() => __probe());
ok(Q5.mats === L3.mats && Q5.scene2 === L3.scene2, `Grafikstufe ×5: Effekt-Materialien bleiben ${L3.mats} (jetzt ${Q5.mats}), Effekt-Szene ${Q5.scene2}`);
await E(() => __cc.newGame()); await W(300);
const N1 = await E(() => __probe());
for (let i = 0; i < 3; i++) { await E(() => __cc.newGame()); await W(200); }
const N3 = await E(() => __probe());
ok(same(N1, N3, KS) && N3.listeners === P0.listeners && N3.hooks === P0.hooks, 'Neues Spiel ×3: nichts häuft sich an ' + JSON.stringify(N3));

// ---------- 2) Verkäufer trägt Ware, Kunde geht → Ware zurück ins Fach (nicht unsichtbar im Zustand 'clerk') ----------
await E(() => { const A = __cc; A.ui.play(); A.pause(false); A.eco.S.money = 2e6; A.eco.S.xp = 20000; for (const id of ['z_racks', 'hall2', 'z_lab', 'shop', 'dryrack', 'reactor']) A.buyUpgrade(id); });
await W(1500);
const filled = await E(() => { const Z = __cc.zones, s = __cc.shop.slots()[0]; Z.labelSlot(s.id, 'd:ice'); for (let j = 0; j < 4; j++) Z.placeInto(s.id, __cc.items.create('d:ice')); return Z.itemsIn(s).length; });
ok(filled === 4, 'Ladenfach mit 4× Blue Ice');
await W(800);
await E(() => { __cc.eco.hire('clerk'); __cc.timeScale = 3; __cc.shop.spawn({ want: 'd:ice', qty: 2, patience: 400, maxF: 1.5 }); });
await until(() => { const J = __cc.shop.clerk?.job; if (J?.phase !== 'serve' || !J.took?.length) return false; window.__k1 = J.took.length; __cc.shop._leave(J.c, 'angry'); return true; }, 90000, 'Verkäufer trägt Ware');
const k1 = await E(() => window.__k1);
await W(600);
const k2 = await E(() => ({ clerk: [...__cc.items.map.values()].filter(i => i.state === 'clerk').length, u: __units()['d:ice'] || 0, free: __cc.items.byState('free').filter(i => i.key === 'd:ice').length }));
ok(k1 > 0 && k2.clerk === 0 && k2.u === 4 && k2.free === 4, `Kunde geht, während der Verkäufer ${k1} Teile trägt → Ware wieder frei (${k2.free}/4, ${k2.clerk} unsichtbar)`);
// Kunde braucht weniger, als der Verkäufer geholt hat (Spieler hat inzwischen verkauft) → Rest zurück
await E(() => { for (const c of [...__cc.shop.customers]) __cc.shop._drop(c); __cc.shop.spawn({ want: 'd:ice', qty: 2, patience: 400, maxF: 1.5 }); });
// im selben Bild prüfen und verkaufen (sonst kann der Verkäufer dazwischen schon fertig sein)
await until(() => { const J = __cc.shop.clerk?.job; if (J?.phase !== 'serve' || J.took?.length !== 2 || J.c.st !== 'window') return false; window.__k3 = __cc.shop.give(J.c, [__cc.items.create('d:ice')]).ok; return true; }, 90000, 'Verkäufer trägt 2 Teile, Kunde am Fenster');
const k3 = await E(() => window.__k3);
await until(() => !__cc.shop.clerk?.job, 30000, 'Verkäufer fertig');
await W(300);
const k4 = await E(() => ({ clerk: [...__cc.items.map.values()].filter(i => i.state === 'clerk').length, u: __units()['d:ice'] || 0 }));
ok(k3 && k4.clerk === 0 && k4.u === 3, `Teilverkauf: Spieler 1, Verkäufer 1, Rest frei (${k4.u}× Blue Ice da, ${k4.clerk} unsichtbar)`);
await E(() => { __cc.timeScale = 1; __cc.eco.fire('clerk'); for (const c of [...__cc.shop.customers]) __cc.shop._drop(c); });

// ---------- 3) Minispiel-Anzeige verschwindet in Pause/Hauptmenü ----------
const hud = await E(async () => {
  const A = __cc, L = A.lab, st = L.byType('reactor')[0], wait = ms => new Promise(r => setTimeout(r, ms));
  for (const k of ['i:reag_a', 'i:reag_b', 'i:cat']) L.insert(st, A.items.create(k));
  const p = st.obj.position; A.player.spawn(new p.constructor(p.x + 1.4, 0, p.z + 1.4), 0);
  L.use(st); await wait(400);
  const on = L.hudEl?.style.display === 'block';
  A.ui.openPause(); await wait(300); const paused = L.hudEl?.style.display !== 'block';
  A.ui.play(); await wait(300); const back = L.hudEl?.style.display === 'block';
  A.ui.showMenu(); await wait(300); const menu = L.hudEl?.style.display !== 'block';
  A.ui.play(); L.mini = null; st.S.phase = 'idle'; st.S.used = null;
  return { on, paused, back, menu };
});
ok(hud.on && hud.paused && hud.back && hud.menu, 'Reaktor-Anzeige: im Spiel sichtbar, in Pause/Hauptmenü weg ' + JSON.stringify(hud));

// ---------- 4) Razzia im offenen Labor: Trockengestell zählt jedes Bündel (n × b:haze) ----------
const dry = await E(async () => {
  const A = __cc, P = A.police, st = A.lab.byType('dryrack')[0], { kindOf } = await import('./js/data.js'); A.pause(true);
  st.S.batches = [{ t0: A.eco.S.time, q: .9, n: 4 }, { t0: A.eco.S.time, q: .7, n: 4 }]; A.lab._dryVis(st);
  P.R = { phase: 'search', n: 0, value: 0, cops: [] };
  P._seizeNear({ route: [{ why: 'lab', p: st.obj.position.clone().setY(0) }], wi: 0, flying: [] }, st.obj.position, .1);
  const r = { n: P.R.n, value: P.R.value, left: st.S.batches.length, vis: st.vis.length, want: 8 * kindOf('b:haze').buy };
  P.R = null; A.pause(false); return r;
});
ok(dry.n === 8 && dry.value === dry.want && !dry.left && !dry.vis, `Razzia am Trockengestell: ${dry.n} Bündel, $${dry.value} (erwartet 8 / $${dry.want})`);

// ---------- 5) Einfarbige Ersatz-/Hilfsmaterialien (flatMat) auf Geometrie ohne Vertexfarben sind nicht schwarz (Beweiskiste der Polizei) ----------
const px = await E(async () => {
  const THREE = await import('three'), A = await import('./js/assets.js'), R = __cc.renderer;
  const sc = new THREE.Scene(); sc.add(new THREE.AmbientLight(0xffffff, 3));
  const cam = new THREE.PerspectiveCamera(50, 1, .1, 10); cam.position.set(0, 0, 2);
  const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), A.flatMat('police_box', 0x9a7a52, .8)); sc.add(m);
  const rt = new THREE.WebGLRenderTarget(16, 16), p = new Uint8Array(4), prev = R.getRenderTarget();
  R.setRenderTarget(rt); R.render(sc, cam); R.readRenderTargetPixels(rt, 8, 8, 1, 1, p); R.setRenderTarget(prev); rt.dispose(); m.geometry.dispose();
  return [...p];
});
ok(px[0] > 30 && px[0] > px[2], 'Beweiskiste (flatMat ohne Vertexfarben) hat ihre Farbe statt Schwarz: rgb ' + px.slice(0, 3).join(','));

// ---------- 6) Alter Spielstand (v2: ohne Labor/Laden/Wetter/Polizei-Daten, ohne Hitze/Kosten) lädt ohne Fehler ----------
const old = await E(() => {
  const A = __cc; A.save('3'); const d = JSON.parse(localStorage.getItem('crate.save.3'));
  d.v = 2; d.eco.v = 2; for (const k of ['shop', 'heat', 'heatWarn', 'patrolAt', 'raid', 'costs']) delete d.eco[k];
  for (const k of ['lab', 'shop', 'weather', 'police']) delete d.mods[k];
  localStorage.setItem('crate.save.3', JSON.stringify(d));
  const r = A.load('3'); A.pause(false);
  return { r, heat: A.eco.heat(), shop: A.shop.state().open, lab: A.lab.state().stations.length, rain: A.weather.rain, raid: !!A.police.R };
});
await W(800);
ok(old.r && old.heat === 0 && old.lab > 0 && old.rain === 0 && !old.raid, 'alter Stand (v2) lädt: ' + JSON.stringify(old));

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'REGRESS FAIL' : 'REGRESS OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
