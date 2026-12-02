// Schaltpult am Lieferschacht im headless Chromium: Bestellung → Lampe blinkt grün → E am Pult (interact.use) → Hebel geht runter,
// Ware fällt, Lampe gelb, danach aus · mit Förderband: Hebel schaltet Automatik ↔ Hand, im Hand-Modus wartet die Ware · Speichern/Laden.
//   node crate/tools/panel-test.mjs [ausgabeordner]   → endet mit PANEL OK (Bilder aus der Ich-Sicht nach work/crate-panel/)
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-panel'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } else if (m.type() === 'warning' && /\[assets\]|\[world\]/.test(m.text())) console.log('  ' + m.text()); });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const E = (f, a) => page.evaluate(f, a), W = (ms = 400) => page.waitForTimeout(ms);
const shot = async n => { const f = path.join(out, n + '.png'); await page.screenshot({ path: f }); console.log('  📷 ' + f); };
const until = async (cond, sec, arg) => { try { await page.waitForFunction(cond, arg, { timeout: sec * 1000, polling: 100 }); return true; } catch { return false; } };

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.pause(false); window.__ev = []; __cc.listeners.push(n => __ev.push(n));
  // Spieler an die Marke m_stand vor dem Pult, Blick auf den Hebelknauf (Ich-Sicht wie im Spiel)
  window.__stand = (look = 'm_lever', dy = 0) => {
    const S = __cc.stations, W = __cc.world, st = S.panel, P = __cc.player;
    const s = W.markWorld(st, 'm_stand').p, t = look === 'pile' ? W.spots.spot_pad.p.clone().setY(.3) : W.markWorld(st, look).p;
    P.spawn(s.clone().setY(0), Math.atan2(-(t.x - s.x), -(t.z - s.z)));
    P.pitch = Math.atan2(t.y + dy - (P.eye + s.y), Math.hypot(t.x - s.x, t.z - s.z)); P.sync(0);
  };
});
const st0 = await E(() => { const S = __cc.stations, p = S.panel; return p && { type: p.type, spot: p.spot, parts: Object.keys(p.parts), marks: Object.keys(p.marks), lamp: Object.keys(S.lampMats || {}), pull: S.leverPull, pos: p.obj.position.toArray().map(v => +v.toFixed(2)), fromHall: !!__cc.world.spots.spot_chute_panel?.ud && Object.keys(__cc.world.spots.spot_chute_panel.ud).length > 0 }; });
ok(st0 && st0.type === 'chutepanel', 'Pult aufgestellt ' + JSON.stringify(st0));
ok(st0 && st0.parts.includes('lever') && st0.parts.includes('lamp') && st0.lamp.length === 2 && st0.pull > .5, 'Teile lever + lamp, Lampenmaterialien g/y, pull ' + st0?.pull);
// Laufwege: Netz-Knoten rund um die Abladefläche frei, Pult steht nicht im Weg
const nav = await E(() => {
  const N = __cc.staff?.nav; if (!N) return null; N.build();
  const near = N.nodes.filter(n => n.p.distanceTo(__cc.stations.panel.obj.position) < 4.5);
  const pth = N.path(__cc.world.spots.spot_spawn.p, __cc.world.markWorld(__cc.stations.panel, 'm_stand').p);
  return { near: near.map(n => n.n + (n.ok ? '' : '!') + ':' + n.links.size), bad: near.filter(n => !n.ok || !n.links.size).length, path: !!pth };
});
if (nav) ok(nav.bad === 0 && nav.path, 'Laufwege frei, Weg Spawn → Pult: ' + JSON.stringify(nav));

// ---------- Lieferung ohne Band ----------
await E(() => { const o = __cc.eco.offers()[0]; __cc.acceptOffer(o.id); __cc.order({ 'k:kestrel': 2, 'w:vexp9': 2, 'a:a9': 3, 'm:reddot': 2 }); });
await E(() => { for (let i = 0; i < 240; i++) __cc.eco.update(.05).forEach(ev => ev.type === 'delivery' && __cc.stations.queueDelivery(ev.order)); });
const N9 = await E(async () => 2 * (await import('./js/data.js')).partsOf('kestrel').length + 7);   // Bausätze kommen als Einzelteile
const n0 = await E(() => __cc.stations.chuteQueue.length); ok(n0 === N9, 'Lieferung wartet im Schacht: ' + n0);
await E(() => __stand());
const blink = await E(async () => { const seen = new Set(); for (let i = 0; i < 16; i++) { seen.add(__cc.stations.panelState().lamp.g); await new Promise(r => setTimeout(r, 70)); } return [...seen]; });
ok(blink.includes(1) && blink.includes(0) && (await E(() => __cc.stations.panelState().lamp.y)) === 0, 'Lampe blinkt grün: ' + blink);
const pr = await E(() => { __cc.interact.aim(); const P = __cc.interact.prompt(); return { tgt: __cc.interact.tStation()?.type, title: P.title, sub: P.sub, keys: P.keys }; });
ok(pr.tgt === 'chutepanel' && pr.keys.some(k => k[0] === 'E'), 'Blick aufs Pult, Hinweis: ' + JSON.stringify(pr));
await until(() => __cc.stations.panelState().lamp.g === 1, 2); await shot('01-pult-wartet');
const free0 = await E(() => __cc.items.byState('free').length);
let lever = []; await E(() => { window.__lv = []; __cc.interact.aim(); __cc.interact.use(); const t0 = __cc.time; const f = () => { __lv.push([Math.round((__cc.time - t0) * 1000), +__cc.stations.lever.f.toFixed(2), __cc.stations.dropping]); if (__lv.length < 70) requestAnimationFrame(f); }; f(); });
await W(330); await shot('02-hebel-unten');
await W(250); await shot('03-ware-faellt');
await W(1300); lever = await E(() => __lv);
const maxF = Math.max(...lever.map(x => x[1])), tDown = lever.find(x => x[1] >= 1)?.[0], tDrop = lever.find(x => x[2])?.[0];
ok(maxF === 1 && tDown > 300 && tDown < 600, `Hebel unten nach ${tDown} ms Spielzeit`);
ok(tDrop != null && tDrop >= tDown - 40, `Schacht öffnet, wenn der Hebel unten ist (${tDrop} ms)`);
ok(lever[lever.length - 1][1] < maxF, 'Hebel federt zurück (f ' + lever[lever.length - 1][1] + ')');
ok(await until(() => __cc.stations.chuteQueue.length === 0 && !__cc.stations.dropping, 6), 'Schacht leer');
await W(1500);
const free1 = await E(() => __cc.items.byState('free').length); ok(free1 - free0 === N9, `Ware gefallen: ${free1 - free0}`);
const ps = await E(() => __cc.stations.panelState()); ok(ps.lamp.g === 0 && ps.lamp.y === 0 && ps.lever === 0 && !ps.busy, 'danach: Lampe aus, Hebel oben ' + JSON.stringify(ps));
await E(() => __stand('pile')); await W(400); await shot('04-blick-haufen');
ok(await E(() => __ev.includes('lever') && __ev.includes('delivered')), 'Ereignisse lever + delivered (Tutorial)');
// leeres Pult: Hebel lässt sich ziehen, nichts passiert, Meldung „leer“
const em = await E(() => __cc.stations.pullLever()); ok(!em.ok && em.err === 'empty', 'leerer Schacht: ' + JSON.stringify(em));
await W(1200);

// ---------- mit Förderband: Automatik ↔ Hand ----------
const b = await E(() => { const S = __cc.eco.S; S.money = 2e6; S.xp = 20000; __cc.buyUpgrade('z_racks'); const r = __cc.buyUpgrade('belt'); return { ok: r.ok, err: r.err, belt: !!__cc.automation?.belt }; });
ok(b.ok && b.belt, 'Förderband gekauft ' + JSON.stringify(b));
await E(() => __stand());
const m1 = await E(() => { __cc.interact.aim(); __cc.interact.use(); return __cc.stations.chuteAuto; }); ok(m1 === false, 'Hebel → Hand');
await until(() => __cc.stations.panelState().lever === 1, 4); await W(600);
const lk = await E(() => __cc.stations.panelState()); ok(lk.lever === 1 && !lk.busy, 'Hand-Modus: Hebel bleibt unten eingerastet ' + JSON.stringify(lk));
const ph = await E(() => { __cc.interact.aim(); return __cc.interact.prompt(); }); ok(/Hand|Manual/.test(ph.sub), 'Hinweis zeigt Hand: ' + ph.sub);
await E(() => { __cc.order({ 'a:a9': 3, 'm:reddot': 1 }); for (let i = 0; i < 240; i++) __cc.eco.update(.05).forEach(ev => ev.type === 'delivery' && __cc.stations.queueDelivery(ev.order)); });
await W(1500);
const hq = await E(() => ({ q: __cc.stations.chuteQueue.length, belt: __cc.automation.counts().belt, drop: __cc.stations.dropping }));
ok(hq.q === 4 && hq.belt === 0 && !hq.drop, 'Hand-Modus: Ware wartet trotz Band ' + JSON.stringify(hq));
await until(() => __cc.stations.panelState().lamp.g === 1, 2); await shot('05-hand-wartet');
const sv = await E(() => { __cc.save('9'); __cc.load('9'); const S = __cc.stations; return { auto: S.chuteAuto, q: S.chuteQueue.length, panel: !!S.panel, n: __cc.world.byType.chutepanel?.length }; });
ok(sv.auto === false && sv.q === 4 && sv.panel && sv.n === 1, 'Speichern/Laden behält Hand-Modus ' + JSON.stringify(sv));
await E(() => __stand());
const m2 = await E(() => { __cc.interact.aim(); __cc.interact.use(); return __cc.stations.chuteAuto; }); ok(m2 === true, 'Hebel → Automatik');
ok(await until(() => __cc.stations.chuteQueue.length === 0, 8), 'Automatik: Ware läuft aufs Band');
const ab = await E(() => ({ belt: __cc.automation.counts().belt, lamp: __cc.stations.panelState().lamp }));
ok(ab.belt >= 1, 'auf dem Band: ' + JSON.stringify(ab));
await W(800); ok((await E(() => __cc.stations.panelState().lamp.g)) > 0, 'Automatik bereit: grün an');
await shot('06-automatik');

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'PANEL FAIL' : 'PANEL OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
