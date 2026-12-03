// Leergut-Rückgabe (js/returns.js, Modell p_returns in bench.glb) im headless Chromium:
//  Station steht neben dem Schaltpult (keine Überschneidung mit Gitter/Pult/Pausenecke, Laufweg frei, Spieler zielt sie an),
//  RMB mit Leergut zahlt 15 $ je Tablett / 25 $ je langem Tablett, Hand leer, Stapel sichtbar, nur Leergut, andere Hand (X), Box voll (8),
//  lose hineingeworfenes Tablett zählt, Speichern/Laden, Abholung mit der nächsten Lieferung, Koop (Gast gibt ab, Host bucht einmal).
//   node crate/tools/returns-test.mjs [ausgabeordner] [--nocoop]   → endet mit RETURNS OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const args = process.argv.slice(2), NOCOOP = args.includes('--nocoop');
const out = path.resolve(args.find(a => !a.startsWith('--')) || 'work/crate-returns'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html?net=local`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
const W = ms => new Promise(r => setTimeout(r, ms));
async function open(tag) {
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log(`  [${tag}] console error: ` + m.text().slice(0, 300)); fails++; } });
  page.on('pageerror', e => { console.log(`  [${tag}] PAGE ERROR: ` + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
  await page.goto(URL0);
  await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 180000 });
  return page;
}
const shot = async (page, n, eye, at) => {
  await page.evaluate(([eye, at]) => { __cc.pause(true); if (eye) { const c = __cc.camera; c.position.set(...eye); c.lookAt(...at); c.updateMatrixWorld(true); __cc.interact.aim(); } }, [eye, at]);
  await W(450); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png'));
  await page.evaluate(() => __cc.pause(false));
};
const wait = (page, f, arg = null, ms = 6000) => page.waitForFunction(f, arg, { timeout: ms, polling: 100 }).then(() => true).catch(() => false);
// Helfer im Browser: Ware in eine Hand legen, vom Standplatz vor der Box auf sie zielen (echter Strahl), Hinweiszeile
const HELP = () => {
  window.__R = {
    st: () => __cc.returns.st,
    give(key, n = 1) { const ia = __cc.interact, out = []; for (let i = 0; i < n; i++) { const it = __cc.items.create(key); __cc.items.stash(it, 'hand'); ia.hand.push(it); out.push(it); } ia._view(); return out.map(x => x.id); },
    clearHands() { const ia = __cc.interact; for (const it of ia.allHand()) __cc.items.remove(it); ia.hand = []; ia._view(); },
    stand() { const o = __cc.returns.st.obj, f = new o.position.constructor(0, 0, 1).applyQuaternion(o.quaternion); return o.position.clone().addScaledVector(f, 1.05); },
    aim() { const a = __cc, V = a.camera.position.constructor, e = this.stand().setY(1.62), o = a.returns.st.obj; a.camera.position.copy(e); a.camera.lookAt(o.position.clone().add(new V(0, .62, 0))); a.camera.updateMatrixWorld(true); a.interact.aim(); return a.interact.target?.owner === a.returns.st; },
    prompt() { const P = __cc.interact.prompt(); return { title: P.title, sub: P.sub, keys: P.keys.map(k => k.join(':')) }; },
    rmb() { const a = __cc, m0 = a.eco.S.money, n0 = a.returns.state().n; this.aim(); a.interact.secondary(); return { d: a.eco.S.money - m0, box: a.returns.state().n - n0, hand: a.interact.hand.length }; },
  };
};

const A = await open('solo');
await A.evaluate(HELP);
await A.evaluate(() => { __cc.settings.quality = 'medium'; __cc.applySettings(); __cc.newGame(); __cc.ui.play?.(); __cc.ui.tut?.skip?.(); __cc.pause(false); __cc.cine?.introAt?.(999); const P = __cc.player; P.enabled = false; P.sync = () => {}; __cc.eco.S.money = 50000; });
await W(1200);

// ---------- 1. Station steht, ohne Überschneidung, Spieler kommt hin ----------
const s1 = await A.evaluate(() => {
  const a = __cc, R = a.returns, st = R.st, S = R.state(), V = a.camera.position.constructor, panel = a.stations.panel;
  // eigene col-Quader (Welt) gegen alle anderen festen Körper der Welt
  const hits = new Set(); st.obj.updateMatrixWorld(true);
  for (const c of st.cols) {
    const sh = c.shape, he = sh.halfExtents, t = c.translation(), r = c.rotation();
    for (const o of a.phys.inBox({ x: t.x, y: t.y, z: t.z }, { x: he.x * .97, y: he.y * .97, z: he.z * .97 }, r)) if (o !== st && !o.K && o.type !== 'case') hits.add(o.type + (o.name ? ':' + o.name : ''));
  }
  const pp = panel.obj.position, d = st.obj.position.clone().sub(pp);
  const stand = __R.stand(), nav = a.staff?.nav, free = nav ? nav.free(stand, .3) : null;
  // Laufweg C0 (−8,8 | 2,0) – ST (−12,2 | 2,4): beide Knoten noch verbunden
  const nn = p => nav?.nodes.reduce((b, n, i) => (n.p.distanceTo(p) < (b ? nav.nodes[b].p.distanceTo(p) : 1e9) ? i : b), null);
  const c0 = nn(new V(-8.8, 0, 2.0)), sT = nn(new V(-12.2, 0, 2.4)), link = nav && c0 != null && sT != null ? nav.nodes[c0].links.has(sT) : null;
  // Hallen-Umbau (Vorschlag A): mit Marke spot_returns in hall.glb steht die Box dort (Fußweg West), sonst am Ersatzplatz neben dem Pult
  const sp = a.world.spots.spot_returns, mk = !!sp?.ud?.foot;   // Hallen-Marke trägt foot, der Ersatzplatz nicht
  const onSpot = sp ? st.obj.position.distanceTo(sp.p) : null;
  return { S, hits: [...hits], d: d.toArray().map(v => +v.toFixed(2)), free, link, aimed: __R.aim(), cols: st.cols.length, mk, onSpot };
});
ok(s1.S.placed && s1.S.model, `Station p_returns steht (${s1.S.pos}), ${s1.cols} col-Quader`);
if (s1.mk) ok(s1.onSpot != null && s1.onSpot < .02, `auf der Hallen-Marke spot_returns (Abstand ${s1.onSpot?.toFixed(3)} m)`);
else ok(Math.abs(s1.d[0] + 1.05) < .05 && Math.abs(s1.d[2] + .09) < .05, `westlich neben dem Schaltpult (Abstand ${s1.d})`);
ok(!s1.hits.length, 'keine Überschneidung mit Gitter, Pult, Pausenecke, Poller' + (s1.hits.length ? ': ' + s1.hits.join(', ') : ''));
ok(s1.free === true, 'Standplatz vor der Box ist frei');
ok(s1.link === true, 'Laufweg C0–ST (Pausenecke) bleibt verbunden');
ok(s1.aimed, 'vom Standplatz zielt der Spieler die Box an (echter Strahl)');
await shot(A, '01-station', [-9.4, 2.9, 4.2], [-11.9, .4, .8]);

// ---------- 2. Hinweis ohne Leergut ----------
const p0 = await A.evaluate(() => { __R.aim(); return { ...__R.prompt(), want: __cc.t('st.returns') }; });
ok(p0.title === p0.want && /\$15/.test(p0.sub) && /\$25/.test(p0.sub) && !p0.keys.some(k => k.startsWith('RMB')), 'Hinweis ohne Leergut: ' + JSON.stringify(p0));

// ---------- 3. Abgeben: 2 lange (2 × 25) und 3 normale Tabletts (3 × 15) ----------
const d1 = await A.evaluate(() => { __R.give('e:tray_long', 2); __R.aim(); const pr = __R.prompt(); return { pr, r: __R.rmb(), why: __cc.eco.S.log.at(-1)?.why, ids: __cc.items.count() }; });
ok(d1.pr.keys.some(k => /^RMB:.*\$50/.test(k)), 'Hinweis mit Leergut: ' + d1.pr.keys.join(' | '));
ok(d1.r.d === 50 && d1.r.box === 2 && d1.r.hand === 0 && d1.why === 'deposit', `2 lange Tabletts: +$${d1.r.d} (Buchung ${d1.why}), Box +${d1.r.box}, Hand ${d1.r.hand}`);
const d2 = await A.evaluate(() => { __R.give('e:tray', 3); return __R.rmb(); });
ok(d2.d === 45 && d2.box === 3 && d2.hand === 0, `3 Tabletts: +$${d2.d}, Box +${d2.box}, Hand ${d2.hand}`);
await wait(A, () => __cc.returns.state().shown === 5, null, 3000);
const v1 = await A.evaluate(() => __cc.returns.state());
ok(v1.n === 5 && v1.shown === 5 && v1.paid === 95, `Stapel sichtbar: ${v1.shown} von ${v1.n} Tabletts, Pfand gesamt $${v1.paid}`);
await shot(A, '02-stack', [-11.3, 1.75, 2.75], [-11.8, .55, .8]);

// ---------- 4. Nur Leergut; eine Warenart in den Händen ----------
const d3 = await A.evaluate(() => { __R.give('a:a9', 1); const pr = __R.prompt(); const r = __R.rmb(); return { pr, r }; });
ok(d3.r.d === 0 && d3.r.box === 0 && d3.r.hand === 1 && d3.pr.keys.some(k => k.startsWith('RMB:')), 'andere Ware wird nicht angenommen (Hand behält sie): ' + d3.pr.keys.join(' | '));
const d4 = await A.evaluate(() => { const a = __cc, ia = a.interact, it = a.items.create('e:tray'); a.items.free(it, a.player.pos.clone().setY(.4), a.camera.quaternion.clone().identity()); const took = ia.take(it); if (!took) a.items.remove(it); return { took, n: ia.hand.length }; });
ok(!d4.took && d4.n === 1, 'eine Warenart: Leergut kommt nicht zur Munition dazu ' + JSON.stringify(d4));
const d5 = await A.evaluate(() => { __R.clearHands(); __R.give('e:tray', 1); return __R.rmb(); });
ok(d5.d === 15 && d5.box === 1, `Leergut allein in den Händen abgegeben: +$${d5.d}`);
await A.evaluate(() => __R.clearHands());

// ---------- 5. Box voll (8) ----------
const d6 = await A.evaluate(() => { __R.give('e:tray', 4); return { r: __R.rmb(), pr: __R.prompt(), st: __cc.returns.state() }; });
ok(d6.r.d === 30 && d6.r.box === 2 && d6.r.hand === 2 && d6.st.n === 8, `nur bis voll angenommen: +$${d6.r.d}, Box ${d6.st.n}/8, ${d6.r.hand} bleiben in der Hand`);
const d7 = await A.evaluate(() => __R.rmb());
ok(d7.d === 0 && d7.box === 0 && d7.hand === 2, 'volle Box nimmt nichts mehr');
ok(/8/.test(d6.pr.sub) && d6.pr.keys.some(k => k.startsWith('RMB:')), 'Hinweis „voll“: ' + d6.pr.sub);
await wait(A, () => __cc.returns.state().shown === 8, null, 3000);
ok(await A.evaluate(() => __cc.returns.state().shown === 8), 'Stapel zeigt 8 Tabletts');
await shot(A, '03-full', [-11.25, 1.7, 2.6], [-11.8, .6, .8]);
await A.evaluate(() => __R.clearHands());

// ---------- 6. Speichern / Laden ----------
const sl = await A.evaluate(() => {
  const a = __cc, before = a.returns.state(); a.save('2');
  a.newGame(); const fresh = a.returns.state();
  a.load('2'); const after = a.returns.state(); const P = a.player; P.enabled = false; P.sync = () => {};
  return { before, fresh, after };
});
ok(sl.fresh.n === 0, 'neues Spiel: Box leer');
ok(sl.after.n === 8 && sl.after.paid === sl.before.paid && sl.after.box.join() === sl.before.box.join(), `geladen: ${sl.after.n} Tabletts (${sl.after.box.join(',')}), Pfand $${sl.after.paid}`);
ok(await wait(A, () => __cc.returns.state().shown === 8, null, 9000), 'nach dem Laden wieder 8 Tabletts sichtbar ');

// ---------- 7. Abholung mit der nächsten Lieferung ----------
await A.evaluate(() => { __cc.pause(false); __cc.order({ 'a:a9': 1 }); __cc.timeScale = 6; });
const picked = await wait(A, () => __cc.returns.state().n === 0, null, 15000);
await A.evaluate(() => { __cc.timeScale = 1; });
const pk = await A.evaluate(() => __cc.returns.state());
ok(picked && pk.picked === 8 && pk.paid === sl.before.paid, `Lieferung kam: Box geleert (abgeholt ${pk.picked}), Pfand bleibt $${pk.paid}`);
ok(await wait(A, () => __cc.returns.state().shown === 0, null, 2000), 'Stapel nach der Abholung leer');
await shot(A, '04-picked', [-11.3, 1.75, 2.75], [-11.8, .55, .8]);

// ---------- 8. Lose hineingeworfenes Tablett zählt ----------
const m0 = await A.evaluate(() => { const a = __cc, st = a.returns.st, m = a.world.markWorld(st, 'm_in'), it = a.items.create('e:tray');
  a.items.free(it, m.p.clone().add(new m.p.constructor(0, .35, 0)), st.obj.quaternion.clone()); return a.returns.state().paid; });
ok(await wait(A, () => __cc.returns.state().n === 1, null, 8000), 'hineingeworfenes Tablett wird eingesammelt');
ok(await A.evaluate(p => __cc.returns.state().paid - p === 15 && ![...__cc.items.map.values()].some(it => it.key === 'e:tray' && it.state === 'free'), m0), 'und bringt $15 Pfand');

// ---------- 9. Koop: Gast gibt ab, Host bucht einmal, Gast sieht den Stapel ----------
if (!NOCOOP) {
  await A.evaluate(() => { __cc.settings.quality = 'low'; __cc.applySettings(); });
  const B = await open('gast');
  await B.evaluate(HELP);
  await B.evaluate(() => { __cc.settings.quality = 'low'; __cc.settings.intro = false; __cc.applySettings(); });
  const room = await A.evaluate(async () => { const r = await __cc.coop.openRoom(); return { ok: r?.ok !== false && !!__cc.coop.host, code: __cc.coop.code }; });
  ok(room.ok, 'Koop-Raum offen ' + room.code);
  const jr = await B.evaluate(c => __cc.coop.joinRoom(c, 'Bea', 2), room.code);
  ok(jr.ok && await wait(B, () => __cc.coop.guest, null, 30000), 'Gast ist drin');
  await W(1200);
  ok(await B.evaluate(() => __cc.returns.state().n === 1 && !!__cc.returns.st), 'Gast sieht dieselbe Box (1 Tablett)');
  await B.evaluate(() => { const a = __cc, s = __R.stand(); a.player.spawn(s, 0); a.pause(false); });
  await W(900);
  ok(await wait(A, () => [...__cc.coop.players.values()].some(x => x.w && !x.pending), null, 10000), 'Host sieht die Gast-Figur');
  const gid = await A.evaluate(() => { const P = [...__cc.coop.players.values()].find(x => x.w && !x.pending); const ids = [];
    for (let i = 0; i < 2; i++) { const it = __cc.items.create('e:tray_long'); __cc.items.stash(it, 'hand'); it.side = 0; ids.push(it); } P.hand = ids; P.act = 0; __cc.coop.sync.hostTick(0, true); return P.id; });
  ok(await wait(B, () => __cc.interact.hand.length === 2, null, 4000), 'Gast hält 2 lange Tabletts');
  const h0 = await A.evaluate(() => ({ paid: __cc.returns.state().paid, n: __cc.returns.state().n, log: __cc.eco.S.log.filter(e => e.why === 'deposit').length, money: __cc.eco.S.money }));
  await B.evaluate(() => { __cc.pause(true); __R.aim(); __cc.interact.secondary(); __cc.pause(false); });
  ok(await wait(A, n => __cc.returns.state().n === n + 2, h0.n, 4000), 'Host: 2 Tabletts in der Box');
  await B.evaluate(() => { __cc.pause(true); __R.aim(); __cc.interact.secondary(); __cc.interact.secondary(); __cc.pause(false); });   // nochmal mit leerer Hand
  await W(800);
  const h1 = await A.evaluate(id => ({ paid: __cc.returns.state().paid, n: __cc.returns.state().n, log: __cc.eco.S.log.filter(e => e.why === 'deposit').length, hand: __cc.coop.players.get(id).hand.length }), gid);
  ok(h1.paid - h0.paid === 50 && h1.log - h0.log === 1 && h1.n === h0.n + 2 && h1.hand === 0, `Host bucht genau einmal: +$${h1.paid - h0.paid}, ${h1.log - h0.log} Buchung, Gast-Hand ${h1.hand}`);
  ok(await A.evaluate(() => __cc.interact.allHand().length === 0), 'Host-Hände bleiben unberührt');
  ok(await wait(B, n => __cc.returns.state().n === n && __cc.returns.state().shown === n && __cc.interact.hand.length === 0, h1.n, 4000), 'Gast sieht den Stapel (3) und hat leere Hände');
  const gm = await Promise.all([A, B].map(p => p.evaluate(() => __cc.eco.S.returns.paid)));
  ok(gm[0] === gm[1], `Pfand-Stand gleich bei Host und Gast ($${gm[0]})`);
  await shot(B, '05-coop-guest', [-11.3, 1.75, 2.75], [-11.8, .55, .8]);
}

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'RETURNS FAIL' : 'RETURNS OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
