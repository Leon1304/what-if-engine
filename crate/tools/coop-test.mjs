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

// Gast speichert nie
const g = await B.evaluate(() => ({ save: __cc.save('1'), auto: __cc.save('auto') }));
ok(g.save === false && g.auto === false, 'Gast speichert nicht');

// ---------- gemeinsame Welt (Etappe 2/3) ----------
// Gast zielt auf ein Ziel (Kamera kurz von Hand, Spiel beim Gast angehalten) und löst eine Aktion aus
const aimAt = (page, p) => page.evaluate(p => { const a = __cc, THREE = a.player.pos.constructor; a.pause(true); const e = a.player.pos.clone().add(new THREE(0, 1.62, 0));
  a.camera.position.copy(e); a.camera.lookAt(new THREE(...p)); a.camera.updateMatrixWorld(true); a.interact.aim(); return !!a.interact.target; }, p);
const resume = page => page.evaluate(() => __cc.pause(false));
const wait = (page, f, arg = null, ms = 4000) => page.waitForFunction(f, arg, { timeout: ms }).then(() => true).catch(() => false);

// Host bestellt → Gast sieht Bestellung, Lieferung im Schacht, fallende Ware
await A.evaluate(() => { const a = __cc; a.order({ 'a:a9': 4, 'm:reddot': 1 });
  for (let i = 0; i < 240; i++) a.eco.update(.05).forEach(ev => ev.type === 'delivery' && a.stations.queueDelivery(ev.order)); });
ok(await wait(B, () => __cc.stations.chuteQueue.length === 5), 'Gast sieht die Lieferung im Schacht');
await A.evaluate(() => __cc.stations.releaseChute()); await W(3000);
await wait(A, () => __cc.awake === 0, null, 15000); await W(600);
const cnt = await Promise.all([A, B].map(p => p.evaluate(() => __cc.items.byState('free').length)));
ok(cnt[0] === cnt[1] && cnt[0] >= 12, `Ware fällt bei beiden: Host ${cnt[0]}, Gast ${cnt[1]} freie Teile`);
const drift = await A.evaluate(() => [...__cc.items.map.values()].filter(it => it.state === 'free').map(it => [it.id, ...it.pose.p.toArray()]));
const gd = await B.evaluate(ids => ids.map(([id, x, y, z]) => { const it = __cc.items.map.get(id); return it ? it.pose.p.distanceTo(new it.pose.p.constructor(x, y, z)) : 9; }), drift);
ok(Math.max(...gd) < .02, `Ware liegt beim Gast an derselben Stelle (max ${(Math.max(...gd) * 100).toFixed(1)} cm)`);

// Gast hebt Ware auf (zum Haufen stellen, draufzielen, linke Maus)
const target = await A.evaluate(() => { const it = __cc.items.byState('free').find(i => i.key === 'a:a9'); return { id: it.id, p: it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).toArray() }; });
await B.evaluate(p => { const THREE = __cc.player.pos.constructor; __cc.player.spawn(new THREE(p[0] + 1.3, 0, p[2] + .4), 0); }, target.p); await resume(B); await W(500);
ok(await aimAt(B, target.p), 'Gast zielt auf Ware');
await B.evaluate(() => __cc.interact.primary()); await resume(B);
ok(await wait(B, () => __cc.interact.hand.length === 1), 'Gast hat die Ware in der Hand');
const held = await B.evaluate(() => __cc.interact.hand[0]?.id);   // im Haufen kann es auch die Nachbar-Packung sein
const hostSees = await A.evaluate(id => { const P = [...__cc.coop.players.values()].find(x => x.name === 'Bea'); return { hand: P.hand?.map(i => i.id), st: __cc.items.map.get(id)?.state, carryView: P.w.carry.length }; }, held);
ok(hostSees.hand?.[0] === held && hostSees.st === 'hand' && hostSees.carryView === 1, 'Host: Ware in der Hand der Gast-Figur ' + JSON.stringify(hostSees));
ok(await A.evaluate(() => __cc.interact.hand.length === 0), 'Host-Hand bleibt leer');
// Speichern beim Host, während der Gast etwas hält → im Spielstand liegt es frei
const sv = await A.evaluate(id => { __cc.save('3'); const d = JSON.parse(localStorage.getItem('crate.save.3')); return d.items.find(x => x.id === id)?.s; }, held);
ok(sv === 'free', 'Spielstand des Hosts: Ware aus Gast-Hand liegt frei (' + sv + ')');
// Gast legt ab (rechte Maus)
await aimAt(B, [target.p[0], 0, target.p[2] + .8]); await B.evaluate(() => __cc.interact.secondary()); await resume(B);
ok(await wait(B, () => __cc.interact.hand.length === 0), 'Gast legt ab');
ok(await A.evaluate(id => __cc.items.map.get(id).state === 'free', held), 'Host: Ware liegt wieder frei');
// Zwei Hände: Gast-Aktion lässt beide Hände des Hosts unberührt; der Gast wechselt die Hand mit X
const hh = await A.evaluate(() => { const A = __cc, I = A.interact, give = k => { const it = A.items.create(k); A.items.free(it, A.player.pos.clone().setY(.4), A.camera.quaternion.clone().identity()); return I.take(it); };
  give('a:a9'); give('a:a9'); I.switchHand(); give('m:reddot'); return { n: I.handCount(), act: I.act, s0: I.hands[0].length, s1: I.hands[1].length }; });
await B.evaluate(() => __cc.coop.sync.send('key', 'KeyX')); await new Promise(r => setTimeout(r, 600));
const hh2 = await A.evaluate(() => { const I = __cc.interact; return { n: I.handCount(), act: I.act, s0: I.hands[0].length, s1: I.hands[1].length }; });
ok(hh.n === 3 && hh.s0 && hh.s1 && JSON.stringify(hh) === JSON.stringify(hh2), 'Host behält beide Hände bei Gast-Aktion ' + JSON.stringify([hh, hh2]));
await A.evaluate(() => { const A = __cc, I = A.interact; for (const it of I.allHand()) A.items.remove(it); I.hand = []; I._view(); });

// Gast am Laptop: Auftrag annehmen und bestellen (Anfrage an den Host)
const acc = await B.evaluate(async () => { const c0 = __cc.eco.contracts()[0]; if (c0) await __cc.cancelContract(c0.id); const o = __cc.eco.offers()[0]; const r = await __cc.acceptOffer(o.id); return { ok: r.ok, err: r.err, cid: r.contract?.id }; });
ok(acc.ok, 'Gast nimmt Auftrag an ' + (acc.err || '#' + acc.cid));
ok(await A.evaluate(cid => !!__cc.eco.contract(cid) && !!__cc.cases.ofContract(cid), acc.cid), 'Host: Auftrag + Kiste da');
ok(await wait(B, cid => !!__cc.cases.ofContract(cid), acc.cid, 3000), 'Gast sieht die neue Kiste');
const m0 = await A.evaluate(() => __cc.eco.S.money);
const ord = await B.evaluate(async () => { const r = await __cc.order({ 'a:a762': 2 }); return r.ok; });
ok(ord && await A.evaluate(m0 => __cc.eco.S.money < m0, m0), 'Gast bestellt am Laptop, Host-Konto sinkt');
ok(await wait(B, m0 => __cc.eco.S.money < m0, m0, 3000), 'Kontostand beim Gast');

// Gast trägt eine versiegelte Kiste
const cs = await A.evaluate(p => { const a = __cc, THREE = a.player.pos.constructor, cid = a.eco.contracts()[0].id; const ex = a.cases.ofContract(cid); if (ex) a.cases.remove(ex);
  const C = a.cases.create(cid, new THREE(p[0] - 1.6, .05, p[2] + .4), new (a.camera.quaternion.constructor)(), { sealed: true, contents: [] }); return { id: C.id, p: C.obj.position.toArray() }; }, await B.evaluate(() => __cc.player.pos.toArray()));
await W(600);
ok(await aimAt(B, [cs.p[0], .35, cs.p[2]]), 'Gast zielt auf die Kiste');
await B.evaluate(() => __cc.interact.primary()); await resume(B);
ok(await wait(B, id => __cc.interact.carry?.id === id, cs.id, 3000), 'Gast trägt die Kiste');
ok(await A.evaluate(id => { const P = [...__cc.coop.players.values()].find(x => x.name === 'Bea'); return P.carry?.id === id && __cc.interact.carry == null && P.carry.obj.parent === P.w.obj; }, cs.id), 'Host: Kiste an der Gast-Figur');
await B.evaluate(() => { __cc.player.keys.KeyW = true; }); await W(700); await B.evaluate(() => { __cc.player.keys.KeyW = false; });
const free = await A.evaluate(g => { const a = __cc, V = a.player.pos.constructor, Q = a.camera.quaternion.constructor;   // freien Platz suchen (Spielregel: nicht auf Ware/in Regale)
  for (let i = 0; i < 24; i++) { const ang = i / 24 * Math.PI * 2, r = 1.5 + (i % 3) * .2, p = new V(g[0] + Math.sin(ang) * r, .04, g[2] + Math.cos(ang) * r);
    const yaw = Math.atan2(g[0] - p.x, g[2] - p.z) + Math.PI, q = new Q().setFromAxisAngle(new V(0, 1, 0), yaw); if (a.cases.fits(p, q)) return [p.x, 0, p.z]; } return null; }, await B.evaluate(() => __cc.player.pos.toArray()));
ok(!!free, 'freier Platz zum Abstellen gefunden');
await aimAt(B, free || cs.p);
await B.evaluate(() => __cc.interact.secondary()); await resume(B);
ok(await wait(B, () => !__cc.interact.carry, null, 3000), 'Gast stellt die Kiste ab');
await W(800);
const cp = await Promise.all([A, B].map(p => p.evaluate(id => __cc.cases.list.get(id)?.obj.position.toArray(), cs.id)));
ok(cp[0] && cp[1] && dist(cp[0], cp[1]) < .05, `Kiste steht bei beiden an derselben Stelle (${cp[0] && cp[1] ? (dist(cp[0], cp[1]) * 100).toFixed(1) : '?'} cm)`);

// Bilder: jeder sieht den anderen (Gast 2,2 m vor den Host)
await B.evaluate(p => { const THREE = __cc.player.pos.constructor; __cc.player.spawn(new THREE(p[0] - Math.sin(1.2) * 2.2, p[1], p[2] - Math.cos(1.2) * 2.2), 1.2 + Math.PI); }, pos[0]);
await W(900);
await look(A, [...(await A.evaluate(() => [...__cc.coop.players.keys()]))][0]); await W(600); await shot(A, '03-host-sieht-gast');
await look(B, 0); await W(600); await shot(B, '04-gast-sieht-host');
await A.evaluate(() => __cc.pause(false)); await B.evaluate(() => __cc.pause(false));
await B.evaluate(() => { __cc.ui.openPause(); __cc.ui.setPage('coop'); }); await W(400); await shot(B, '05-gast-pause');
await A.evaluate(() => { __cc.ui.openPause(); __cc.ui.setPage('coop'); }); await W(400); await shot(A, '06-host-pause');
await A.evaluate(() => __cc.ui.play()); await B.evaluate(() => __cc.ui.play());

// Personal: Host stellt ein → Gast sieht die Figur dort, wo sie beim Host läuft
await A.evaluate(() => { __cc.eco.S.money = Math.max(__cc.eco.S.money, 1e5); __cc.eco.S.xp = Math.max(__cc.eco.S.xp, 1e5); }); await W(700);   // Ruf-Stufe für Personal
const hr = await B.evaluate(async () => __cc.eco.hire('stocker'));
ok(hr.ok, 'Gast stellt am Laptop Personal ein ' + (hr.err || ''));
if (hr.ok) {
  await W(2500);
  const hw = await A.evaluate(() => __cc.staff.workers.map(w => w.pos.toArray()));
  const pw = await B.evaluate(() => ({ n: __cc.coop.sync.puppets.size, p: [...__cc.coop.sync.puppets.values()].map(w => w.pos.toArray()), local: __cc.staff.workers.filter(w => w.obj.visible).length }));
  ok(pw.n === hw.length && pw.local === 0, `Gast: ${pw.n} Personal-Figur(en) vom Host, eigene ausgeblendet`);
  ok(hw.length && pw.p.length && Math.min(...pw.p.map(q => dist(q, hw[0]))) < .5, 'Personal läuft beim Gast an derselben Stelle');
}

// Gast nimmt etwas und geht → Host merkt sich den Platz, Ware fällt auf den Boden
const t2 = await A.evaluate(() => { const it = __cc.items.byState('free').find(i => i.key === 'a:a9'); return { id: it.id, p: it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).toArray() }; });
const near = await A.evaluate(p => { const V = __cc.player.pos.constructor; for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, q = new V(p[0] + Math.sin(a) * 1.3, 0, p[2] + Math.cos(a) * 1.3); if (__cc.coop._free(q)) return q.toArray(); } return [p[0] + 1.3, 0, p[2]]; }, t2.p);
await B.evaluate(p => { const THREE = __cc.player.pos.constructor; __cc.player.spawn(new THREE(p[0], 0, p[2]), 0); }, near); await resume(B); await W(500);
await aimAt(B, t2.p); await B.evaluate(() => __cc.interact.primary()); await resume(B);
await wait(B, () => __cc.interact.hand.length === 1);
const gp = await B.evaluate(() => __cc.player.pos.toArray());
await B.evaluate(() => __cc.coop.leave());
await W(800);
const left = await A.evaluate(() => { __cc.save('auto'); const d = JSON.parse(localStorage.getItem('crate.save.auto')); return { n: __cc.coop.players.size, known: d.mods?.coop?.players?.Bea }; });
ok(left.n === 0, 'Host: Gast ist weg');
ok(await A.evaluate(id => __cc.items.map.get(id)?.state === 'free', t2.id), 'Ware aus der Gast-Hand liegt beim Host auf dem Boden');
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
