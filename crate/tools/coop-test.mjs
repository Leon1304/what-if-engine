// Koop-Test (Etappe 1): zwei Tabs im headless Chromium, verbunden über den lokalen Testkanal (?net=local, BroadcastChannel).
// Host öffnet Raum → Gast tritt bei (bekommt die Welt) → beide sehen sich, Bewegung kommt an → Gast darf nichts anfassen/speichern
// → Gast geht (Host merkt sich seinen Platz) → Gast kommt wieder (steht am alten Platz) → Host schließt (Gast landet im Menü, speichert nicht).
//   node crate/tools/coop-test.mjs [ausgabeordner] [--peer]   → endet mit COOP OK   (--peer: echter PeerJS-Weg übers Internet)
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const args = process.argv.slice(2), PEER = args.includes('--peer');
const out = path.resolve(args.find(a => !a.startsWith('--')) || 'work/crate-coop'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html${PEER ? '' : '?net=local'}`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const ctx = await browser.newContext({ viewport: { width: 960, height: 540 } });
const W = ms => new Promise(r => setTimeout(r, ms));
async function open(tag) {
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log(`  [${tag}] console error: ` + m.text()); fails++; } });
  page.on('pageerror', e => { console.log(`  [${tag}] PAGE ERROR: ` + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')); fails++; });
  await page.goto(URL0);
  await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 180000 });
  await page.evaluate(() => { __cc.settings.quality = 'low'; __cc.settings.intro = false; __cc.applySettings(); });
  return page;
}
const shot = async (page, n) => { await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png')); };
// Kamera hinter die eigene Figur, Blick auf die andere (nur fürs Bild)
const look = (page, id) => page.evaluate(id => { const a = __cc, P = a.coop.players.get(id), tp = P.w.pos, me = a.player.pos, c = a.camera;
  a.pause(true); const d = tp.clone().sub(me).setY(0).normalize(); c.position.set(me.x - d.x * 1.2, me.y + 2.1, me.z - d.z * 1.2); c.lookAt(tp.x, tp.y + 1.2, tp.z); }, id);

const A = await open('host'), B = await open('gast');
ok(true, 'beide Tabs im Menü');
await A.evaluate(() => { __cc.newGame(); __cc.ui.tut?.skip?.(); __cc.ui.play(); __cc.pause(false); });
// etwas Ware in die Halle (damit der Gast eine echte Welt bekommt)
await A.evaluate(() => { const a = __cc; a.acceptOffer(a.eco.offers()[0].id); a.order({ 'k:kestrel': 2, 'w:vexp9': 2, 'a:a9': 3 });
  for (let i = 0; i < 240; i++) a.eco.update(.05).forEach(ev => ev.type === 'delivery' && a.stations.queueDelivery(ev.order)); a.stations.releaseChute(); });
await W(4500);
// Gast: Schreibzugriffe auf Spielstände zählen
await B.evaluate(() => { window.__writes = 0; const f = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (/^crate\.save\./.test(k) && window.__cc.coopLock) window.__writes++; return f.call(this, k, v); }; });

// Raum öffnen (über die Menüseite wie ein Spieler)
await A.evaluate(() => { __cc.ui.openPause(); __cc.ui.setPage('coop'); });
await A.evaluate(() => document.querySelector('[data-do=open]').click());
await A.waitForFunction(() => __cc.coop.host, null, { timeout: 30000 });
const code = await A.evaluate(() => __cc.coop.code);
ok(/^[A-Z2-9]{5}$/.test(code), 'Raum offen, Code ' + code);
await shot(A, '01-host-raum');
await A.evaluate(() => __cc.ui.play());

// Gast tritt über das Titelmenü bei
await B.evaluate(() => { __cc.ui.setPage('coop'); });
await B.evaluate(c => { document.getElementById('coName').value = 'Bea'; document.querySelector('[data-do=look][data-v="2"]').click(); document.getElementById('coCode').value = c.toLowerCase(); }, code);
await shot(B, '02-gast-beitreten');
await B.evaluate(() => document.querySelector('[data-do=join]').click());
await B.waitForFunction(() => __cc.coop.guest && __cc.ui.mode === 'play', null, { timeout: 30000 });
ok(true, 'Gast ist drin');
await W(1200);
const st = await Promise.all([A, B].map(p => p.evaluate(() => ({ n: __cc.items.count(), money: __cc.eco.S.money, cases: __cc.cases.all().length, mates: [...__cc.coop.players.values()].filter(x => x.w).length, name: __cc.coop.list().map(x => x.name).join(',') }))));
ok(st[0].n > 0 && st[0].n === st[1].n && st[0].cases === st[1].cases, `Welt übernommen: ${st[0].n}/${st[1].n} Teile, ${st[0].cases}/${st[1].cases} Kisten`);
ok(st[0].money === st[1].money, 'Kontostand gleich: ' + st[1].money);
ok(st[0].mates === 1 && st[1].mates === 1, `je eine Mitspieler-Figur (Host ${st[0].mates}, Gast ${st[1].mates}) · ${st[1].name}`);

// Bewegung kommt an (beide Richtungen), Gang läuft
await A.evaluate(() => { const p = __cc.player.pos.clone(); p.x += 2.5; __cc.player.spawn(p, 1.2); });
await B.evaluate(() => { const p = __cc.player.pos.clone(); p.z += 1.5; __cc.player.spawn(p, -.4); });
await W(1200);
const dA = await A.evaluate(() => { const P = __cc.coop.players.get([...__cc.coop.players.keys()][0]); return P.w.pos.distanceTo(P.tgt.p); });
const pos = await Promise.all([A, B].map(p => p.evaluate(() => __cc.player.pos.toArray())));
const seenA = await B.evaluate(() => __cc.coop.players.get(0).w.pos.toArray()), seenB = await A.evaluate(() => [...__cc.coop.players.values()][0].w.pos.toArray());
const dist = (p, q) => Math.hypot(p[0] - q[0], p[2] - q[2]);
ok(dist(seenA, pos[0]) < .15, `Gast sieht Host an der richtigen Stelle (${dist(seenA, pos[0]).toFixed(3)} m)`);
ok(dist(seenB, pos[1]) < .15 && dA < .15, `Host sieht Gast an der richtigen Stelle (${dist(seenB, pos[1]).toFixed(3)} m)`);
// Gast läuft per Taste: Figur beim Host bewegt die Beine
const d0 = await A.evaluate(() => [...__cc.coop.players.values()][0].w.dist);
await B.evaluate(() => { __cc.player.keys.KeyW = true; });
await W(1500);
await B.evaluate(() => { __cc.player.keys.KeyW = false; });
await W(500);
const d1 = await A.evaluate(() => [...__cc.coop.players.values()][0].w.dist);
ok(d1 - d0 > 1, `Gang-Animation beim Host (${(d1 - d0).toFixed(2)} m Schrittweg)`);

// Gast: nichts anfassen, kein Laptop, kein Speichern
const g = await B.evaluate(() => { __cc.ui.openLaptop(); const lap = __cc.ui.mode; return { lap, hook: __cc.interact._hook('use'), save: __cc.save('1'), auto: __cc.save('auto') }; });
ok(g.lap === 'play' && g.hook === true, 'Gast: Laptop/Benutzen gesperrt');
ok(g.save === false && g.auto === false, 'Gast speichert nicht');

// Bilder: jeder sieht den anderen (Gast 2,2 m vor den Host)
await B.evaluate(p => { const THREE = __cc.player.pos.constructor; __cc.player.spawn(new THREE(p[0] - Math.sin(1.2) * 2.2, p[1], p[2] - Math.cos(1.2) * 2.2), 1.2 + Math.PI); }, pos[0]);
await W(900);
await look(A, [...(await A.evaluate(() => [...__cc.coop.players.keys()]))][0]); await W(600); await shot(A, '03-host-sieht-gast');
await look(B, 0); await W(600); await shot(B, '04-gast-sieht-host');
await A.evaluate(() => __cc.pause(false)); await B.evaluate(() => __cc.pause(false));
await B.evaluate(() => { __cc.ui.openPause(); __cc.ui.setPage('coop'); }); await W(400); await shot(B, '05-gast-pause');
await A.evaluate(() => { __cc.ui.openPause(); __cc.ui.setPage('coop'); }); await W(400); await shot(A, '06-host-pause');
await A.evaluate(() => __cc.ui.play()); await B.evaluate(() => __cc.ui.play());

// Gast geht → Host merkt sich den Platz
const gp = await B.evaluate(() => __cc.player.pos.toArray());
await B.evaluate(() => __cc.coop.leave());
await W(800);
const left = await A.evaluate(() => { __cc.save('auto'); const d = JSON.parse(localStorage.getItem('crate.save.auto')); return { n: __cc.coop.players.size, known: d.mods?.coop?.players?.Bea }; });
ok(left.n === 0, 'Host: Gast ist weg');
ok(left.known && dist(left.known.p, gp) < .3, 'Host-Spielstand merkt sich den Platz des Gasts');
ok(await B.evaluate(() => __cc.ui.mode === 'menu' && __cc.coopLock === true), 'Gast zurück im Menü, Speichersperre an');

// Wiederkommen → alter Platz
const r = await B.evaluate(c => __cc.coop.joinRoom(c, 'Bea', 2), code);
await W(600);
const gp2 = await B.evaluate(() => __cc.player.pos.toArray());
ok(r.ok && dist(gp, gp2) < .3, `Gast wieder da, am alten Platz (${dist(gp, gp2).toFixed(2)} m)`);

// Host lädt einen anderen Stand → Gast bekommt ihn
await A.evaluate(() => { __cc.save('2'); __cc.load('2'); });
await W(1000);
ok(await B.evaluate(() => __cc.coop.guest), 'Host lädt neu: Gast bleibt verbunden');

// Host schließt → Gast im Menü, keine Schreibzugriffe, eigener Stand lädt wieder
await A.evaluate(() => __cc.coop.leave());
await B.waitForFunction(() => !__cc.coop.active && __cc.ui.mode === 'menu', null, { timeout: 10000 }).catch(() => {});
ok(await B.evaluate(() => !__cc.coop.active && __cc.ui.mode === 'menu'), 'Host schließt: Gast landet im Menü');
ok(await B.evaluate(() => window.__writes === 0 && __cc.save('auto') === false), 'Gast hat nie einen Spielstand geschrieben');
ok(await B.evaluate(() => __cc.load('auto') && __cc.save('auto')), 'danach eigener Stand: laden und speichern geht wieder');
ok(await A.evaluate(() => __cc.save('auto') && __cc.coop.players.size === 0), 'Host spielt solo weiter');

// Falscher Code
const bad = await B.evaluate(() => __cc.coop.joinRoom('ZZZZZ', 'Bea', 2));
ok(!bad.ok && bad.err === 'notfound', 'falscher Code: ' + bad.err);

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'COOP FAIL' : 'COOP OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
