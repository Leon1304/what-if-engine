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
// Kamera frei setzen (Spiel angehalten): von → auf
const camAt = (page, from, to) => page.evaluate(([f, t]) => { const a = __cc, c = a.camera; a.pause(true); c.position.set(...f); c.lookAt(...t); c.updateMatrixWorld(true); }, [from, to]);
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
await B.evaluate(() => { window.__writes = 0; const f = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (/^crate\.save\.(?!coop$)/.test(k) && window.__cc.coopLock) window.__writes++; return f.call(this, k, v); }; });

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
// Mitspieler sind durchlässig: Host läuft geradewegs durch die Gast-Figur (Leon 07.12.2026: man blieb aneinander hängen)
const thru = await A.evaluate(async () => {
  const pl = __cc.player, P = [...__cc.coop.players.values()][0], g = P.w.pos.clone(), y = .3;
  const s = g.clone().add({ x: Math.sin(y) * 1.4, y: 0, z: Math.cos(y) * 1.4 }); pl.spawn(s, y);
  const d = g.clone().sub(s).setY(0).normalize(); pl.keys.KeyW = true;
  await new Promise(r => setTimeout(r, 1300)); pl.keys.KeyW = false;
  const e = pl.pos.clone(); return { past: +e.clone().sub(g).dot(d).toFixed(2), side: +Math.abs(e.clone().sub(g).cross(d).y).toFixed(2) };
});
ok(thru.past > .4 && thru.side < .6, 'Host läuft durch den Gast hindurch, ohne hängenzubleiben ' + JSON.stringify(thru));
await A.evaluate(p => __cc.player.spawn(new __cc.player.pos.constructor(...p), 1.2), pos[0]); await W(600);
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
const inst = await B.evaluate(() => { __cc.interact.primary(); return { n: __cc.interact.hand.length, pred: __cc.coop.sync.pred.size }; }); await resume(B);
ok(inst.n === 1 && inst.pred === 1, 'Sofort-Reaktion: Ware liegt beim Gast ohne Warten auf den Host in der Hand ' + JSON.stringify(inst));
ok(await wait(B, () => __cc.interact.hand.length === 1 && __cc.coop.sync.pred.size === 0), 'Gast hat die Ware in der Hand (Host hat bestätigt)');
const held = await B.evaluate(() => __cc.interact.hand[0]?.id);   // im Haufen kann es auch die Nachbar-Packung sein
const hostSees = await A.evaluate(id => { const P = [...__cc.coop.players.values()].find(x => x.name === 'Bea'); return { hand: P.hand?.map(i => i.id), st: __cc.items.map.get(id)?.state, carryView: P.w.carry.length }; }, held);
ok(hostSees.hand?.[0] === held && hostSees.st === 'hand' && hostSees.carryView === 1, 'Host: Ware in der Hand der Gast-Figur ' + JSON.stringify(hostSees));
ok(await A.evaluate(() => __cc.interact.hand.length === 0), 'Host-Hand bleibt leer');
// Speichern beim Host, während der Gast etwas hält → im Spielstand liegt es frei
const sv = await A.evaluate(id => { __cc.save('3'); const d = JSON.parse(localStorage.getItem('crate.save.3')); return d.items.find(x => x.id === id)?.s; }, held);
ok(sv === 'free', 'Spielstand des Hosts: Ware aus Gast-Hand liegt frei (' + sv + ')');
// Gast legt ab (rechte Maus)
await aimAt(B, [target.p[0], 0, target.p[2] + .8]); const instP = await B.evaluate(() => { __cc.interact.secondary(); return __cc.interact.hand.length; }); await resume(B);
ok(instP === 0, 'Sofort-Reaktion: Hand ist beim Ablegen sofort leer');
ok(await wait(B, () => __cc.interact.hand.length === 0 && __cc.coop.sync.pred.size === 0), 'Gast legt ab (Host hat bestätigt)');
ok(await A.evaluate(id => __cc.items.map.get(id).state === 'free', held), 'Host: Ware liegt wieder frei');
// Vorhersage ohne Antwort (Aktion geht verloren / Host lehnt ab) → nach kurzer Zeit wieder an Ort und Stelle, Hand leer
const lt = await B.evaluate(() => { const it = __cc.items.byState('free').filter(i => i.key === 'a:a9').sort((x, y) => x.pose.p.distanceTo(__cc.player.pos) - y.pose.p.distanceTo(__cc.player.pos))[0]; return it ? it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).toArray() : null; });
ok(!!lt && await aimAt(B, lt), 'Gast zielt auf ein freies Stück (für den Ablehnungs-Fall)');
const lost = await B.evaluate(() => { const S = __cc.coop.sync, f = S.send.bind(S); S.send = (act, c) => { if (act !== 'primary') f(act, c); S.send = f; }; __cc.interact.primary(); const it = __cc.interact.hand[0]; return { n: __cc.interact.hand.length, id: it?.id, p: it ? null : null }; });
await resume(B); await W(2600);
const back = await B.evaluate(id => ({ n: __cc.interact.hand.length, st: __cc.items.map.get(id)?.state, pred: __cc.coop.sync.pred.size }), lost.id);
ok(lost.n === 1 && back.n === 0 && back.st === 'free' && back.pred === 0, 'Ohne Bestätigung springt die Vorhersage zurück (Ware wieder frei) ' + JSON.stringify([lost, back]));
// Gast sammelt: Klick nimmt 1, LMB gehalten schickt alle 0,2 s 'lhold' an den Host → weitere gleiche Munition von der Abladefläche;
// nach dem Loslassen keine weitere; der Stapel des Hosts bleibt dabei unberührt
const hh = await A.evaluate(() => { const A = __cc, I = A.interact, give = k => { const it = A.items.create(k); A.items.free(it, A.player.pos.clone().setY(.4), A.camera.quaternion.clone().identity()); return I.take(it); };
  give('m:reddot'); give('m:reddot'); return I.allHand().map(i => i.key).join(); });
const gHome = await B.evaluate(() => [__cc.player.pos.toArray(), __cc.player.yaw, __cc.player.pitch]);   // danach zurück (folgende Prüfungen gehen von hier aus)
const g0 = await A.evaluate(() => { const its = __cc.items.byState('free').filter(i => i.key === 'a:a9'), nb = x => its.filter(y => y.pose.p.distanceTo(x.pose.p) < 2.5).length, it = its.sort((a, b) => nb(b) - nb(a))[0]; return { n: its.length, p: it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).toArray() }; });
await B.evaluate(p => { const THREE = __cc.player.pos.constructor; __cc.player.spawn(new THREE(p[0] + 1.1, 0, p[2] + .3), 0); }, g0.p); await resume(B); await W(400);
ok(await aimAt(B, g0.p), 'Gast zielt auf den Munitionshaufen (' + g0.n + ' Schachteln 9 mm frei)');
await B.evaluate(() => { const I = __cc.interact; I.lmb = true; I.rep = 0; I.lmbN = I.handCount(); I.primary(true); }); await resume(B);
ok(await wait(B, () => __cc.interact.hand.length >= 1, null, 3000), 'Gast: Klick nimmt das erste Stück');
const gh = await wait(B, n => __cc.interact.hand.length >= n, Math.min(3, g0.n), 5000);
const gHud = await B.evaluate(() => { __cc.ui.update(.016); return document.querySelector('.h-hand .hd-gat')?.textContent || ''; });
await B.evaluate(() => { __cc.interact.lmb = false; });
await W(500); const gN = await B.evaluate(() => __cc.interact.hand.length); await W(700);
const gN2 = await B.evaluate(() => __cc.interact.hand.length), gK = await B.evaluate(() => __cc.interact.hand.map(i => i.key));
ok(gh && gN >= 2 && gN2 === gN && gK.every(k => k === 'a:a9'), `Gast hält LMB: Host sammelt ${gN} Schachteln 9 mm, nach dem Loslassen keine weitere (${gN2}) · HUD „${gHud}“`);
const hh2 = await A.evaluate(() => __cc.interact.allHand().map(i => i.key).join());
ok(hh === hh2 && hh === 'm:reddot,m:reddot', 'Host behält seinen Stapel bei Gast-Aktionen ' + JSON.stringify([hh, hh2]));
await B.evaluate(() => { __cc.player.pitch = -1.1; }); await resume(B); await W(200);
for (let k = 0; k < gN; k++) { await B.evaluate(() => __cc.coop.sync.send('put1')); await W(150); }
ok(await wait(B, () => __cc.interact.hand.length === 0, null, 4000), 'Gast legt die gesammelte Munition wieder ab');
await B.evaluate(([p, y, pi]) => { const V = __cc.player.pos.constructor; __cc.player.spawn(new V(p[0], 0, p[2]), y); __cc.player.pitch = pi; }, gHome); await resume(B); await W(400);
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
const carried = await wait(B, id => __cc.interact.carry?.id === id, cs.id, 3000);
ok(carried, 'Gast trägt die Kiste' + (carried ? '' : ' ' + JSON.stringify(await B.evaluate(() => ({ hand: __cc.interact.hand.map(i => i.id), pred: [...__cc.coop.sync.pred.keys()], tgt: __cc.interact.target?.owner?.type || (__cc.interact.tItem()?.key) }))) + ' host ' + JSON.stringify(await A.evaluate(() => { const P = [...__cc.coop.players.values()].find(x => x.name === 'Bea'); return { hand: (P.hand || []).map(i => i.id), carry: P.carry?.id }; }))));
ok(await A.evaluate(id => { const P = [...__cc.coop.players.values()].find(x => x.name === 'Bea'); return P.carry?.id === id && __cc.interact.carry == null && P.carry.obj.parent === P.w.obj; }, cs.id), 'Host: Kiste an der Gast-Figur');
await B.evaluate(() => { __cc.player.keys.KeyW = true; }); await W(700); await B.evaluate(() => { __cc.player.keys.KeyW = false; });
const free = await A.evaluate(g => { const a = __cc, V = a.player.pos.constructor, Q = a.camera.quaternion.constructor; const out = [];   // freien Platz suchen (Spielregel: nicht auf Ware/in Regale)
  for (let i = 0; i < 24; i++) { const ang = i / 24 * Math.PI * 2, r = 1.5 + (i % 3) * .2, p = new V(g[0] + Math.sin(ang) * r, .04, g[2] + Math.cos(ang) * r);
    const yaw = Math.atan2(g[0] - p.x, g[2] - p.z) + Math.PI, q = new Q().setFromAxisAngle(new V(0, 1, 0), yaw); if (a.cases.fits(p, q)) out.push([p.x, 0, p.z]); } return out; }, await B.evaluate(() => __cc.player.pos.toArray()));
ok(free.length > 0, 'freier Platz zum Abstellen gefunden (' + free.length + ')');
// Der Host prüft nur den Boden; beim Gast kann Sicht/Reichweite einen Platz ausschließen → nacheinander probieren
let placed = false;
for (const f of free.slice(0, 6)) {
  await aimAt(B, f); await B.evaluate(() => __cc.interact.secondary()); await resume(B);
  if (await wait(B, () => !__cc.interact.carry, null, 1500)) { placed = true; break; }
}
ok(placed, 'Gast stellt die Kiste ab');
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

// ---------- Etappe 3: Fahrzeuge, Sammelkiste, Labor ----------
const gid = await B.evaluate(() => __cc.coop.myId);
// freier Stehplatz um einen Punkt (für den Gast)
const spotNear = (p, r = 1.6) => A.evaluate(([p, r]) => { const V = __cc.player.pos.constructor; for (let i = 0; i < 32; i++) { const a = i / 32 * Math.PI * 2, rr = r + (i % 4) * .25, q = new V(p[0] + Math.sin(a) * rr, 0, p[2] + Math.cos(a) * rr); if (__cc.coop._free(q)) return q.toArray(); } return null; }, [p, r]);
const putGuest = (p, yaw = 0) => B.evaluate(([p, y]) => { const THREE = __cc.player.pos.constructor; __cc.player.spawn(new THREE(p[0], 0, p[2]), y); }, [p, yaw]);
const tgtType = () => B.evaluate(() => { const o = __cc.interact.target?.owner; return o?.type === 'vehicle' ? 'vehicle:' + o.V.kind : o?.type || (o?.K ? 'item' : o ? 'x' : null); });   // Fahrzeug mit Art (Karre/Hubwagen/Stapler stehen nah beieinander)
// Gast so hinstellen, dass er auf ein Ding der Art type zielt (Stehplätze rundum, mehrere Höhen)
const aimFind = async (p, type, ys = [.3, .6, 1, .15], r0 = 1.1) => {
  for (const r of [r0, r0 + .5, r0 + 1]) for (let i = 0; i < 16; i++) {
    const q = await A.evaluate(([p, r, i]) => { const V = __cc.player.pos.constructor, a = i / 16 * Math.PI * 2, q = new V(p[0] + Math.sin(a) * r, 0, p[2] + Math.cos(a) * r); return __cc.coop._free(q) ? q.toArray() : null; }, [p, r, i]);
    if (!q) continue; await putGuest(q); await resume(B); await W(150);
    for (const y of ys) { await aimAt(B, [p[0], y, p[2]]); if (await tgtType() === type) return true; }
  }
  return false;
};
await A.evaluate(() => { const a = __cc; a.eco.S.money = Math.max(a.eco.S.money, 1e6); a.eco.S.xp = Math.max(a.eco.S.xp, 1e6);
  for (const u of ['cart', 'jack', 'forklift', 'z_racks', 'hall2', 'z_lab', 'growbox1', 'dryrack', 'packtable', 'stash', 'reactor', 'press']) a.buyUpgrade(u); });
// 12 Ausbauten auf einmal: Halle 2/Labor aufbauen und Shader übersetzen dauert in beiden Tabs (bei paralleler Last) mehrere Sekunden
ok(await wait(B, () => !!__cc.vehicles.V.forklift && !!__cc.vehicles.V.cart && __cc.lab.st.length >= 6, null, 20000), 'Gast hat Fahrzeuge und Labor-Stationen (Ausbau vom Host) ' + JSON.stringify(await Promise.all([A, B].map(p => p.evaluate(() => [Object.keys(__cc.vehicles.V).join(), __cc.lab.st.length, __cc.lab.avail()])))));
await W(800);
const pal = await Promise.all([A, B].map(p => p.evaluate(() => __cc.vehicles.pallets.map(P => P.id + '@' + P.obj.position.toArray().map(v => v.toFixed(2)).join(',')).sort().join(' '))));
ok(pal[0] && pal[0] === pal[1], 'Paletten bei beiden gleich (' + pal[0].split(' ').length + ')');

// Sackkarre: Gast greift (E), läuft, die Karre fährt beim Host mit
const cartP = await A.evaluate(() => __cc.vehicles.V.cart.pos.toArray());
const tt0 = await aimFind(cartP, 'vehicle:cart', [.7, .4, 1]) ? 'vehicle:cart' : await tgtType();
await B.evaluate(() => __cc.interact.use()); await resume(B);
ok(await wait(A, id => __cc.vehicles.V.cart.by === id && __cc.vehicles.V.cart.mode === 'push', gid, 6000), 'Gast schiebt die Sackkarre (Ziel ' + tt0 + ')');
ok(await wait(B, () => __cc.vehicles.push === __cc.vehicles.V.cart && !__cc.interact.view.visible, null, 6000), 'Gast: Karre in den Händen, Hände ausgeblendet');
const c0 = await A.evaluate(() => __cc.vehicles.V.cart.pos.toArray());
await B.evaluate(() => { __cc.player.keys.KeyW = true; }); await W(1100); await B.evaluate(() => { __cc.player.keys.KeyW = false; }); await W(900);
const c1 = await Promise.all([A, B].map(p => p.evaluate(() => __cc.vehicles.V.cart.pos.toArray())));
ok(dist(c0, c1[0]) > .4, `Karre fährt beim Host mit (${dist(c0, c1[0]).toFixed(2)} m)`);
// Beim Schieben rechnet der Gast seine Karre selbst voraus (Host korrigiert erst ab 1,2 m, sonst ruckelt sie); stößt sie nur beim Host an, weichen beide etwas ab
ok(dist(c1[0], c1[1]) < .3, `Karre beim Schieben bei beiden nah beieinander (${(dist(c1[0], c1[1]) * 100).toFixed(1)} cm, Vorhersage des Gasts)`);
if (dist(c1[0], c1[1]) >= .3) console.log('  KARRE ' + JSON.stringify({
  host: await A.evaluate(id => { const V = __cc.vehicles.V.cart, P = __cc.coop.players.get(id); return { pos: V.pos.toArray().map(v => +v.toFixed(3)), yaw: +V.yaw.toFixed(3), by: V.by, mode: V.mode, pw: P?.w?.pos?.toArray().map(v => +v.toFixed(3)), ph: P?.w && +P.w.heading.toFixed(3), pyaw: P?.yaw }; }, gid),
  gast: await B.evaluate(() => { const V = __cc.vehicles.V.cart, P = __cc.player; return { pos: V.pos.toArray().map(v => +v.toFixed(3)), yaw: +V.yaw.toFixed(3), by: V.by, mode: V.mode, pp: P.pos.toArray().map(v => +v.toFixed(3)), pyaw: +P.yaw.toFixed(3), push: !!__cc.vehicles.push }; }) }));
ok(await A.evaluate(() => __cc.vehicles.push == null && __cc.interact.view.visible), 'Host-Hände/Fahrzeug unberührt');
await B.evaluate(() => __cc.interact.use()); await resume(B);
ok(await wait(A, () => __cc.vehicles.V.cart.by == null, null, 6000) && await wait(B, () => !__cc.vehicles.push && __cc.interact.view.visible, null, 6000), 'Gast lässt die Karre los');
{ // nach dem Loslassen gilt die Lage vom Host: beide gleich
  let d = 9; for (let i = 0; i < 15 && d >= .03; i++) { await W(200); const c = await Promise.all([A, B].map(p => p.evaluate(() => __cc.vehicles.V.cart.pos.toArray()))); d = dist(c[0], c[1]); }
  ok(d < .03, `Karre steht nach dem Loslassen bei beiden gleich (${(d * 100).toFixed(1)} cm)`); }

// Stapler: einsteigen, fahren (Tasten), Gabel hoch, aussteigen
const flP = await A.evaluate(() => __cc.vehicles.V.forklift.pos.toArray());
const tt1 = await aimFind(flP, 'vehicle:forklift', [.6, 1, .35], 1.7) ? 'vehicle:forklift' : await tgtType();
await B.evaluate(() => __cc.interact.use()); await resume(B);
ok(await wait(A, id => __cc.vehicles.V.forklift.by === id && __cc.vehicles.V.forklift.mode === 'drive' && !__cc.vehicles.drive, gid, 6000), 'Gast sitzt im Stapler (Host fährt nicht selbst) – Ziel ' + tt1);
ok(await wait(B, () => __cc.vehicles.drive === __cc.vehicles.V.forklift && !!__cc.player.ride, null, 6000), 'Gast: Sitz-Kamera, eigener Körper aus');
const f0 = await A.evaluate(() => __cc.vehicles.V.forklift.pos.toArray());
// Richtung mit Platz: vorwärts oder rückwärts
const dirKey = await A.evaluate(() => { const v = __cc.vehicles, V = v.V.forklift, f = new V.pos.constructor(-Math.sin(V.yaw), 0, -Math.cos(V.yaw)); return v._hits(V, V.pos.clone().addScaledVector(f, 1), V.yaw) ? 'KeyS' : 'KeyW'; });
await B.evaluate(k => { __cc.player.keys[k] = true; }, dirKey); await W(1400); await B.evaluate(k => { __cc.player.keys[k] = false; }, dirKey);
await B.evaluate(() => { __cc.player.keys.KeyR = true; }); await W(1200); await B.evaluate(() => { __cc.player.keys.KeyR = false; }); await W(1500);
const f1 = await Promise.all([A, B].map(p => p.evaluate(() => { const V = __cc.vehicles.V.forklift; return [...V.pos.toArray(), V.h, V.yaw]; })));
ok(dist(f0, f1[0]) > .3, `Stapler fährt mit den Tasten des Gasts (${dist(f0, f1[0]).toFixed(2)} m, ${dirKey})`);
ok(f1[0][3] > .2, `Gabel hoch (${f1[0][3].toFixed(2)} m)`);
ok(dist(f1[0], f1[1]) < .05 && Math.abs(f1[0][3] - f1[1][3]) < .03, `Stapler beim Gast gleich (${(dist(f1[0], f1[1]) * 100).toFixed(1)} cm, Gabel ±${Math.abs(f1[0][3] - f1[1][3]).toFixed(3)})`);
const camOk = await B.evaluate(() => { const V = __cc.vehicles.V.forklift; return __cc.camera.position.distanceTo(V.pos) < 3; });
ok(camOk, 'Gast-Kamera sitzt im Stapler');
await shot(B, '07-gast-im-stapler');
const fv = await A.evaluate(() => { const V = __cc.vehicles.V.forklift, s = new V.pos.constructor(Math.cos(V.yaw), 0, -Math.sin(V.yaw)); return [V.pos.clone().addScaledVector(s, 3.2).setY(1.9).toArray(), V.pos.clone().setY(1.1).toArray()]; });
await camAt(A, ...fv); await W(500); await shot(A, '08-host-sieht-gast-im-stapler'); await resume(A);
ok(await A.evaluate(id => { const P = __cc.coop.players.get(id), V = __cc.vehicles.V.forklift; return !!P.w.sit && Math.hypot(P.w.pos.x - V.pos.x, P.w.pos.z - V.pos.z) < 1.2; }, gid), 'Host: Gast-Figur sitzt im Stapler');
await B.evaluate(() => __cc.interact.use()); await resume(B);
ok(await wait(A, () => __cc.vehicles.V.forklift.by == null, null, 6000), 'Gast steigt aus (Host)');
ok(await wait(B, () => !__cc.vehicles.drive && !__cc.player.ride && __cc.phys.pCol.isEnabled(), null, 6000), 'Gast: wieder zu Fuß');
const gpos = await B.evaluate(() => __cc.player.pos.toArray()), fpos = await A.evaluate(() => __cc.vehicles.V.forklift.pos.toArray());
ok(dist(gpos, fpos) < 3.2, `Gast steht neben dem Stapler (${dist(gpos, fpos).toFixed(2)} m)`);

// Sammelkiste: Ware hinein, Gast trägt sie (Inhalt fährt mit), stellt sie ab
const toteP = await A.evaluate(() => { const a = __cc, T = a.tote.list[0], I = a.tote.inner(T); for (let i = 0; i < 2; i++) { const it = a.items.create('a:a9'); a.items.free(it, I.floor.clone().add(new I.floor.constructor(i * .12 - .06, .08, 0)), I.q.clone()); } return T.obj.position.toArray(); });
await W(1500);
const tt2 = await aimFind(toteP, 'tote', [.25, .15, .35]) ? 'tote' : await tgtType();
await B.evaluate(() => { __cc.interact.hand = []; __cc.interact.primary(); }); await resume(B);
ok(await wait(A, id => __cc.tote.list[0].by === id && __cc.tote.carry == null, gid, 6000), 'Gast trägt die Sammelkiste (Host) – Ziel ' + tt2);
ok(await wait(B, () => __cc.tote.carry === __cc.tote.list[0] && __cc.tote.list[0].cam, null, 6000), 'Gast: Sammelkiste vor dem Bauch');
const tl = await A.evaluate(() => __cc.tote.list[0].load.length);
await B.evaluate(() => { __cc.player.keys.KeyD = true; }); await W(700); await B.evaluate(() => { __cc.player.keys.KeyD = false; }); await W(500);
const inT = await B.evaluate(() => { const T = __cc.tote.list[0]; T.obj.updateMatrixWorld(true); return T.load.map(e => e.it.pose.p.distanceTo(e.lp.clone().applyMatrix4(T.obj.matrixWorld))); });
await shot(B, '09-gast-traegt-sammelkiste');
const tv2 = await A.evaluate(id => { const w = __cc.coop.players.get(id).w, f = new w.pos.constructor(Math.sin(w.heading), 0, Math.cos(w.heading)); return [w.pos.clone().addScaledVector(f, 2.4).setY(1.7).toArray(), w.pos.clone().setY(.9).toArray()]; }, gid);
await camAt(A, ...tv2); await W(500); await shot(A, '10-host-sieht-sammelkiste'); await resume(A);
ok(tl >= 2 && inT.length === tl && Math.max(...inT) < .01, `Inhalt fährt beim Gast in der Kiste mit (${tl} Teile, Abweichung ${(Math.max(...inT) * 100).toFixed(2)} cm)`);
await W(400);
const tfree = await A.evaluate(g => { const a = __cc, V = a.player.pos.constructor; for (let i = 0; i < 24; i++) { const an = i / 24 * Math.PI * 2, p = new V(g[0] + Math.sin(an) * 1.5, 0, g[2] + Math.cos(an) * 1.5); if (a.coop._free(p)) return [p.x, 0, p.z]; } return null; }, await B.evaluate(() => __cc.player.pos.toArray()));
await aimAt(B, tfree || toteP); await B.evaluate(() => { __cc.tote.actAt = -9; __cc.interact.secondary(); }); await resume(B);
ok(await wait(A, () => __cc.tote.list[0].by == null && !!__cc.tote.list[0].body, null, 6000), 'Gast stellt die Sammelkiste ab (Host)');
await W(1500);
const tp2 = await Promise.all([A, B].map(p => p.evaluate(() => ({ p: __cc.tote.list[0].obj.position.toArray(), n: __cc.tote.itemsIn(__cc.tote.list[0]).length, cam: !!__cc.tote.carry }))));
ok(dist(tp2[0].p, tp2[1].p) < .05 && !tp2[1].cam, `Sammelkiste steht bei beiden gleich (${(dist(tp2[0].p, tp2[1].p) * 100).toFixed(1)} cm)`);
ok(tp2[0].n === tl, `Inhalt wieder in der Kiste (${tp2[0].n}/${tl})`);

// Labor: Tür (Host), Versteck öffnen (Gast), Reaktor starten und gegensteuern (Gast)
await A.evaluate(() => __cc.lab.setDoor(true)); await W(1200);
ok(await B.evaluate(() => __cc.lab.door.open), 'Gast sieht die offene Labortür');
const rx = await A.evaluate(() => { const L = __cc.lab, st = L.byType('reactor')[0]; st.S.load = { ...L.needs(st) }; L._loadVis(st); return st.obj.position.toArray(); });
ok(await wait(B, () => { const st = __cc.lab.byType('reactor')[0]; return __cc.lab.ready(st); }, null, 6000), 'Gast sieht den gefüllten Reaktor');
const tt3 = await aimFind(rx, 'reactor', [.9, .6, 1.2]) ? 'reactor' : await tgtType();
await B.evaluate(() => __cc.interact.use()); await resume(B);
ok(await wait(A, () => __cc.lab.mini?.type === 'reactor', null, 6000), 'Gast startet den Reaktor (Ziel ' + tt3 + ')');
ok(await wait(B, () => __cc.lab.mini?.type === 'reactor' && document.getElementById('labhud')?.style.display === 'block', null, 6000), 'Gast sieht das Minispiel');
await aimAt(B, [rx[0], .9, rx[2]]); await W(300); await shot(B, '11-gast-reaktor'); await resume(B);
const n0 = await A.evaluate(() => __cc.lab.mini?.n || 0);
for (let i = 0; i < 3; i++) { await B.evaluate(() => __cc.interact._hook('key', 'Space')); await W(150); }
ok(await wait(A, n0 => (__cc.lab.mini?.n || 0) >= n0 + 3, n0, 2000), 'Gast steuert gegen (Leertaste kommt beim Host an)');
await A.evaluate(() => { __cc.lab.mini.t = 29.9; }); await W(1200);
ok(await A.evaluate(() => !__cc.lab.mini && __cc.lab.byType('reactor')[0].S.phase === 'idle'), 'Reaktor fertig (Host)');
ok(await wait(B, () => !__cc.lab.mini && document.getElementById('labhud')?.style.display !== 'block', null, 6000), 'Gast: Minispiel zu');
const st0 = await A.evaluate(() => __cc.lab.byType('stash')[0].obj.position.toArray());
const tt4 = await aimFind(st0, 'stash', [.05, .1, 0]) ? 'stash' : await tgtType();
await B.evaluate(() => __cc.interact.use()); await resume(B);
ok(await wait(A, () => __cc.lab.byType('stash')[0].S.open, null, 6000) && await wait(B, () => __cc.lab.byType('stash')[0].S.open, null, 6000), 'Gast öffnet das Versteck (Ziel ' + tt4 + ')');

// Gast nimmt etwas und geht → Host merkt sich den Platz, Ware fällt auf den Boden
const t2 = await A.evaluate(() => { const it = __cc.items.byState('free').find(i => i.key === 'a:a9'); return { id: it.id, p: it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).toArray() }; });
const near = await A.evaluate(p => { const V = __cc.player.pos.constructor; for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, q = new V(p[0] + Math.sin(a) * 1.3, 0, p[2] + Math.cos(a) * 1.3); if (__cc.coop._free(q)) return q.toArray(); } return [p[0] + 1.3, 0, p[2]]; }, t2.p);
await B.evaluate(p => { const THREE = __cc.player.pos.constructor; __cc.player.spawn(new THREE(p[0], 0, p[2]), 0); }, near); await resume(B); await W(500);
await aimAt(B, t2.p); await B.evaluate(() => __cc.interact.primary()); await resume(B);
ok(await wait(B, () => __cc.interact.hand.length === 1), 'Gast nimmt vor dem Gehen eine Schachtel');
const t2id = await B.evaluate(() => __cc.interact.hand[0]?.id);   // im Haufen kann es auch die Nachbar-Packung sein
const gp = await B.evaluate(() => __cc.player.pos.toArray());
await B.evaluate(() => __cc.coop.leave());
await W(800);
// Koop-Kopie: Angebot annehmen → eigener Platz mit dem Stand der Runde (eigene Hand bleibt, man steht, wo man ging)
ok(await B.evaluate(() => !!document.querySelector('#modal [data-m="1"]')), 'Gast bekommt die Koop-Kopie angeboten');
await B.evaluate(() => document.querySelector('#modal [data-m="1"]').click()); await W(300);
const cpy = await B.evaluate(id => { const d = JSON.parse(localStorage.getItem('crate.save.coop') || 'null'); return d && { hand: d.items.find(x => x.id === id)?.s, p: d.player?.p, lab: d.mods?.lab?.st?.length, veh: d.mods?.vehicles?.v?.length, last: localStorage.getItem('crate.last') }; }, t2id);
ok(cpy && cpy.hand === 'hand' && cpy.lab >= 6 && cpy.veh === 3 && cpy.last !== 'coop', 'Koop-Kopie gespeichert ' + JSON.stringify(cpy));
const left = await A.evaluate(() => { __cc.save('auto'); const d = JSON.parse(localStorage.getItem('crate.save.auto')); return { n: __cc.coop.players.size, known: d.mods?.coop?.players?.Bea }; });
ok(left.n === 0, 'Host: Gast ist weg');
ok(await A.evaluate(id => __cc.items.map.get(id)?.state === 'free', t2id), 'Ware aus der Gast-Hand liegt beim Host auf dem Boden');
ok(left.known && dist(left.known.p, gp) < .3, 'Host-Spielstand merkt sich den Platz des Gasts');
ok(await B.evaluate(() => __cc.ui.mode === 'menu' && __cc.coopLock === true), 'Gast zurück im Menü, Speichersperre an');

// Wiederkommen → alter Platz
const r = await B.evaluate(c => __cc.coop.joinRoom(c, 'Bea', 2), code);
await W(600);
const gp2 = await B.evaluate(() => __cc.player.pos.toArray());
ok(r.ok && dist(gp, gp2) < .3, `Gast wieder da, am alten Platz (${dist(gp, gp2).toFixed(2)} m)`);

// Host-Tab im Hintergrund (Alt-Tab): Spielschleife steht, Lebenszeichen laufen per Timer weiter → niemand fliegt raus, Gast sieht „Host weg“
await A.evaluate(() => { Object.defineProperty(document, 'hidden', { configurable: true, get: () => !!window.__hid }); window.__hid = true; document.dispatchEvent(new Event('visibilitychange'));
  window.__raf = window.requestAnimationFrame; window.requestAnimationFrame = cb => { window.__pend = cb; return 0; }; });
await W(12500);
const bg = await B.evaluate(() => ({ g: __cc.coop.guest, away: !!__cc.coop.players.get(0)?.away }));
await A.evaluate(() => { window.__hid = false; window.requestAnimationFrame = window.__raf; document.dispatchEvent(new Event('visibilitychange')); window.__raf(window.__pend); });
await W(1500);
const bg2 = await Promise.all([B.evaluate(() => !__cc.coop.players.get(0)?.away), A.evaluate(() => __cc.coop.list().some(p => p.name === 'Bea'))]);
ok(bg.g && bg.away && bg2[0] && bg2[1], 'Host 12,5 s im Hintergrund: Gast bleibt, sieht „Host weg“ und danach „zurück“ ' + JSON.stringify([bg, bg2]));
// Verbindung reißt ab (ohne Abmelden) → Gast verbindet sich selbst neu, gleicher Name, alter Platz
const gp3 = await B.evaluate(() => __cc.player.pos.toArray());
await B.evaluate(() => { const C = __cc.coop; C.net.close(); C._gone(0); });
ok(await B.evaluate(() => !!__cc.coop.retry && __cc.ui.mode === 'menu'), 'Abbruch: Gast versucht neu zu verbinden (Menü › Koop)');
await B.waitForFunction(() => __cc.coop.guest && __cc.ui.mode === 'play', null, { timeout: 30000 }).catch(() => {});
await W(600);
const rj = await B.evaluate(() => ({ g: __cc.coop.guest, name: __cc.coop.myName, p: __cc.player.pos.toArray(), modal: !!document.querySelector('#modal [data-m="0"]') }));
const names = await A.evaluate(() => __cc.coop.list().map(x => x.name));
ok(rj.g && rj.name === 'Bea' && names.filter(n => n === 'Bea').length === 1 && dist(gp3, rj.p) < .5 && !rj.modal, `Wiederverbunden als ${rj.name} (${dist(gp3, rj.p).toFixed(2)} m), Host-Liste ${names.join(', ')}`);

// Laufzeit-Anzeige: beide messen alle 2 s, das Koop-Feld zeigt ms je Mitspieler
await W(4500);
const ping = await Promise.all([A.evaluate(() => __cc.coop.list().find(p => p.name === 'Bea')?.ms), B.evaluate(() => __cc.coop.list().find(p => p.host)?.ms), B.evaluate(() => /\d+ ms/.test(document.getElementById('coopBadge')?.textContent || ''))]);
ok(ping[0] >= 0 && ping[1] >= 0 && ping[0] !== undefined && ping[2], 'Laufzeit gemessen und angezeigt: Host→Bea ' + ping[0] + ' ms, Bea→Host ' + ping[1] + ' ms');
// Markieren: Gast drückt X → beide sehen den Pfeil mit Name und Ziel
await B.evaluate(() => { const a = __cc, P = a.player; P.pitch = -.35; a.camera.updateMatrixWorld(true); a.coopMark.mark(a.interact); });
await W(500);
const mk = await Promise.all([A.evaluate(() => { const M = [...__cc.coopMark.list.values()][0]; return M ? { id: M.id, l: M.l, vis: !!M.g.parent } : null; }), B.evaluate(() => __cc.coopMark.list.size)]);
ok(mk[0] && mk[0].vis && mk[1] === 1, 'Gast markiert: Host sieht den Pfeil ' + JSON.stringify(mk[0]));
await W(9500); ok(await A.evaluate(() => __cc.coopMark.list.size === 0), 'Markierung verschwindet nach ein paar Sekunden');
// Lkw-Bordwand: beim Gast läuft vehicles.update nicht – Klappe und ihre Kollision müssen trotzdem wie beim Host stehen (sonst unsichtbare Wand am Heck)
{ const gs = () => (__cc.stations.trucks || []).filter(T => T?.gateBody).map(T => [T.i, +(T.gateOpen ?? 0).toFixed(2), ...Object.values(T.gateBody.rotation()).map(v => +v.toFixed(2))]);
  const g = await Promise.all([A.evaluate(gs), B.evaluate(gs)]);
  ok(g[0].length && JSON.stringify(g[0]) === JSON.stringify(g[1]), 'Lkw-Bordwand (Klappe + Kollision) beim Gast wie beim Host ' + JSON.stringify(g)); }
// Aufträge verteilen: Gast übernimmt einen Auftrag → beim Host eingetragen, Gast hat ihn im Fokus, Karte zeigt „Dein Auftrag“
const cidA = await A.evaluate(() => { const a = __cc; if (a.eco.contracts().filter(c => c.status === 'open').length < 2) for (const o of a.eco.offers().slice(0, 2)) a.acceptOffer(o.id); const l = a.eco.contracts().filter(c => c.status === 'open'); return l[l.length - 1]?.id; });
await W(1200);
await B.evaluate(id => __cc.coop.assign(id, 'Bea'), cidA); await W(1500);
const as = await Promise.all([A.evaluate(id => ({ who: __cc.eco.contract(id)?.who, focus: __cc.ui.focusContract()?.id, other: __cc.eco.contracts().some(c => c.status === 'open' && c.id !== id && !c.who) }), cidA), B.evaluate(id => ({ who: __cc.eco.contract(id)?.who, focus: __cc.ui.focusContract()?.id, card: /Dein Auftrag|Your order/.test(document.querySelector('.h-side')?.textContent || '') }), cidA)]);
ok(as[0].who === 'Bea' && as[1].who === 'Bea' && as[1].focus === cidA && (!as[0].other || as[0].focus !== cidA), 'Auftrag ' + cidA + ' an Bea: beim Host gespeichert, Bea hat ihn vorn ' + JSON.stringify(as));
await A.evaluate(id => __cc.coop.assign(id, ''), cidA); await W(1200);
ok(await B.evaluate(id => !__cc.eco.contract(id)?.who, cidA), 'Host gibt den Auftrag wieder frei');

// Host lädt einen anderen Stand → Gast bekommt ihn
await A.evaluate(() => { __cc.save('2'); __cc.load('2'); });
await W(1000);
ok(await B.evaluate(() => __cc.coop.guest), 'Host lädt neu: Gast bleibt verbunden');

// Host schließt → Gast im Menü, keine Schreibzugriffe, eigener Stand lädt wieder
await A.evaluate(() => __cc.coop.leave());
await B.waitForFunction(() => !__cc.coop.active && __cc.ui.mode === 'menu', null, { timeout: 10000 }).catch(() => {});
ok(await B.evaluate(() => !!document.querySelector('#modal [data-m="0"]')), 'Host schließt: Gast bekommt wieder die Kopie angeboten');
await B.evaluate(() => document.querySelector('#modal [data-m="0"]').click());
ok(await B.evaluate(() => !__cc.coop.active && __cc.ui.mode === 'menu'), 'Host schließt: Gast landet im Menü');
ok(await B.evaluate(() => window.__writes === 0 && __cc.save('auto') === false), 'Gast hat nie einen Spielstand geschrieben');
ok(await B.evaluate(() => __cc.load('auto') && __cc.save('auto')), 'danach eigener Stand: laden und speichern geht wieder');
const lc = await B.evaluate(() => { const ok = __cc.load('coop'); return { ok, slot: __cc.slot, lab: __cc.lab.st.length, fl: !!__cc.vehicles.V.forklift, save: __cc.save() }; });
ok(lc.ok && lc.slot === 'coop' && lc.lab >= 6 && lc.fl && lc.save, 'Koop-Kopie lädt solo (Labor, Stapler) und speichert in ihren Platz ' + JSON.stringify(lc));
await B.evaluate(() => __cc.load('auto'));
ok(await A.evaluate(() => __cc.save('auto') && __cc.coop.players.size === 0), 'Host spielt solo weiter');

// Falscher Code
const bad = await B.evaluate(() => __cc.coop.joinRoom('ZZZZZ', 'Bea', 2));
ok(!bad.ok && bad.err === 'notfound', 'falscher Code: ' + bad.err);

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'COOP FAIL' : 'COOP OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
