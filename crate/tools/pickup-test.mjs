// Aufheben in Mengen (Leon 02.12.2026): LMB-Klick nimmt 1 Stück, LMB halten sammelt alle 0,2 s weitere gleiche Ware aus derselben Umgebung
// (Regalfach, Abladefläche, Holzkiste, Mod-Schale der Werkbank, Boden neben einer Auftragskiste), bis die Hände voll sind; Loslassen stoppt.
// Nie genommen: reservierte Ware (automation.busyIt, staff.res), Ware in einem Nachbarfach, Ware in einer Auftragskiste, andere Warenart.
// Dazu Bündel-Regel (5 gleiche Langwaffen, 8 Kurzwaffen; andere Waffe abgelehnt), HUD-Zähler „n / max“, Speichern/Laden.
//   node crate/tools/pickup-test.mjs [ausgabeordner]   → endet mit PICKUP OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-pickup'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.xp = 1e7; A.eco.S.money = 2e6;
  const V = A.camera.position.constructor, Q = A.camera.quaternion.constructor;
  window.V3 = V;
  window.__mk = (key, p, mods = []) => { const it = A.items.create(key, mods); A.items.free(it, p.clone(), new Q(), { sleep: true }); return it; };
  window.__clear = () => { const I = A.interact; for (const it of I.allHand()) A.items.remove(it); I.hand = []; I._view(); I.lmb = false; I.gather = null; I.holdMode = null; };
  // vor ein Stück stellen (1,3 m), Kamera darauf, Ziel = dieses Stück (wie der Strahl aus der Bildmitte)
  window.__face = it => { const p = it.pose.p, c = new V(p.x, Math.max(1.55, p.y + .5), p.z + 1.3), I = A.interact;
    A.player.spawn(new V(c.x, 0, c.z), 0); A.camera.position.copy(c); A.camera.lookAt(p); A.camera.updateMatrixWorld(true);
    I.origin = c.clone(); I.dir = p.clone().sub(c).normalize(); I.target = { owner: it, point: p.clone(), normal: new V(0, 1, 0), toi: c.distanceTo(p) }; };
  // Mausdruck (Klick) und gehaltene Taste: Schritte wie in interact.update (je 0,21 s ein Sammelschritt)
  window.__down = it => { const I = A.interact; __face(it); I.lmb = true; I.rep = 0; I.lmbN = I.handCount(); I.primary(true); return I.handCount(); };
  window.__hold = (n, it) => { const I = A.interact; for (let k = 0; k < n; k++) { I.update(.21); if (it) __face(it); } return I.handCount(); };
  window.__up = () => { dispatchEvent(new MouseEvent('mouseup', { button: 0 })); return A.interact.handCount(); };
  A.pause(true);   // Physik steht: die Ware liegt, wo sie hingelegt wurde
});
await W(500);

// ---------- 1. Regalfach: Klick = 1, Halten sammelt nur 9 mm aus diesem Fach, reservierte bleibt ----------
const r1 = await E(() => {
  const A = __cc, Z = A.zones, sl = Z.slots().filter(s => s.kind === 'rack').sort((a, b) => a.p.y - b.p.y), s0 = sl[0], s1 = sl.find(s => s !== s0 && s.st === s0.st) || sl[1];
  const up = new V3(0, 3, 0), mk = (k, s) => { const it = __mk(k, s0.p.clone().add(up)); if (!Z.placeInto(s.id, it)) return null; return it; };
  const nine = [0, 1, 2, 3, 4, 5].map(() => mk('a:a9', s0)), other = [mk('a:a45', s0), mk('a:a45', s0)], next = [mk('a:a9', s1), mk('a:a9', s1)];
  A.automation.busyIt.add(nine[4].id); A.staff.res.set('i' + nine[5].id, { id: 'test' });   // gerade vom Packroboter bzw. Lageristen reserviert
  const inSlot = Z.itemsIn(s0).length;
  const n1 = __down(nine[0]);
  const hud = A.interact.gatherHud();
  const n2 = __hold(6);
  A.pause(false); A.ui.update(.016); const txt = document.querySelector('.h-hand .hd-gat')?.textContent || ''; A.pause(true);
  const n3 = __up();
  const res = { inSlot, n1, n2, n3, hud, txt, keys: A.interact.hand.map(i => i.key), reservedLeft: nine[4].state === 'free' && nine[5].state === 'free' ? 'free' : 'taken', otherLeft: other.every(i => i.state === 'free'), nextLeft: next.every(i => i.state === 'free'), slot: s0.id };
  A.automation.busyIt.delete(nine[4].id); A.staff.res.delete('i' + nine[5].id);
  return res;
});
ok(r1.n1 === 1, `Regalfach ${r1.slot}: Klick nimmt 1 Stück (${r1.inSlot} Teile im Fach)`);
ok(r1.n2 === 4 && r1.keys.every(k => k === 'a:a9'), `Halten sammelt die übrigen 9 mm aus dem Fach: ${r1.n2} in der Hand`);
ok(r1.reservedLeft === 'free' && r1.otherLeft && r1.nextLeft, 'reservierte Packungen (Automat, Personal), .45-Munition und das Nachbarfach bleiben liegen');
ok(r1.hud && r1.hud.n === 1 && r1.hud.max === 6 && /4 \/ 6/.test(r1.txt), `HUD-Zähler beim Sammeln: ${JSON.stringify(r1.hud)} → „${r1.txt}“`);
await E(() => { __cc.pause(false); }); await W(700); await snap('01-regal-gesammelt'); await E(() => __cc.pause(true));

// ---------- 2. Loslassen stoppt; Hände voll stoppt ----------
const r2 = await E(() => {
  const A = __cc, sp = A.world.spots.spot_pad.p, its = [];
  __clear();
  for (let i = 0; i < 6; i++) its.push(__mk('a:a762', new V3(sp.x + 1.2 + (i % 3) * .32, .1, sp.z + (i < 3 ? -.2 : .2))));
  const n1 = __down(its[0]), n2 = __hold(1), n3 = __up(), n4 = __hold(4);
  __down(its[3]); const n5 = __hold(8); const holdAfter = A.interact.holdMode; __up();
  return { n1, n2, n3, n4, n5, holdAfter, left: its.filter(i => i.state === 'free').length };
});
ok(r2.n1 === 1 && r2.n2 === 2 && r2.n4 === 2, `Abladefläche: Klick 1, ein Schritt gehalten 2, nach dem Loslassen keine weitere (${r2.n4})`);
ok(r2.n5 === 3 && r2.left === 3 && r2.holdAfter === 'done', `erneut gehalten: bei 3 Kisten 7,62 mm (je 2 Plätze) sind die Hände voll, Sammeln hört auf (${r2.n5}, ${r2.left} liegen noch)`);

// ---------- 3. Abladefläche: 8 gleiche Gewehre → 5 passen (Bündel), Hände voll; andere Waffe nicht dazu ----------
const r3 = await E(() => {
  const A = __cc, sp = A.world.spots.spot_pad.p, its = [];
  __clear();
  for (let i = 0; i < 8; i++) its.push(__mk('w:kestrel', new V3(sp.x - .9 + (i % 4) * .15, .08 + Math.floor(i / 4) * .08, sp.z + 1.0 + (i % 2) * .25), i === 0 ? ['reddot'] : []));
  const fal = __mk('w:falcon', new V3(sp.x - .6, .08, sp.z + 1.6));
  __down(its[0]); const n = __hold(10); __up();
  const nf = A.interact.take(fal);
  return { n, w: A.interact.handWeight(), left: its.filter(i => i.state === 'free').length, nf, mods: A.interact.hand.some(i => i.mods.length) };
});
ok(r3.n === 5 && Math.abs(r3.w - 6) < 1e-6 && r3.left === 3, `8 Gewehre auf der Abladefläche: 5 gesammelt (Bündel, Platz ${r3.w}/6), 3 bleiben liegen`);
ok(!r3.nf && r3.mods, 'Gewehre mit/ohne Mods gebündelt, andere Waffe (Falcon) nicht dazu');
await E(() => { __cc.pause(false); __cc.player.pitch = -.1; }); await W(900); await snap('02-fuenf-gewehre'); await E(() => __cc.pause(true));

// ---------- 4. Holzkiste: 5 Pistolen hinein, Klick + Halten holt alle 5 (und in der Hand passen 8) ----------
const r4 = await E(async () => {
  const A = __cc; __clear(); A.pause(false);
  for (const u of ['jack', 'forklift']) A.buyUpgrade(u);
  await new Promise(r => setTimeout(r, 2500));
  const WC = A.woodcrate, W = WC.byId(WC.spots.w.cur); if (!W) return { err: 'keine Holzkiste' };
  A.pause(true);
  const p = W.obj.position, put = [];
  for (let i = 0; i < 5; i++) { const it = __mk('w:vexp9', new V3(p.x, p.y + 2, p.z)); const r = WC.put(W, it); put.push(r.ok); }
  const ins = WC.itemsIn(W); if (!ins.length) return { err: 'leer', put };
  const n1 = __down(ins[0]), n2 = __hold(8); __up();
  const more = []; for (let i = 0; i < 4; i++) { const it = __mk('w:vexp9', new V3(p.x + 2, .2, p.z + 2)); more.push(A.interact.take(it)); }
  return { put, n1, n2, left: WC.itemsIn(W).length, total: A.interact.handCount(), more };
});
ok(!r4.err && r4.n1 === 1 && r4.n2 === 5 && r4.left === 0, 'Holzkiste: Klick 1, Halten holt alle 5 Pistolen ' + JSON.stringify(r4));
ok(r4.total === 8 && r4.more?.filter(Boolean).length === 3, `8 Pistolen passen in die Hände, die 9. nicht (${r4.total})`);
await E(() => { __cc.pause(false); __cc.player.pitch = -.1; }); await W(900); await snap('03-acht-pistolen'); await E(() => __cc.pause(true));

// ---------- 5. Mod-Schale der Werkbank: gleiche Mods nacheinander, anderer Mod bleibt ----------
const r5 = await E(() => {
  const A = __cc, S = A.stations, b = S.benches[0]; __clear();
  const its = ['m:reddot', 'm:reddot', 'm:rmr', 'm:reddot'].map(k => { const it = __mk(k, b.st.obj.position.clone().add(new V3(0, 2, 0))); return S.addMod(b, it) ? it : null; });
  if (its.some(x => !x)) return { err: 'Mod-Schale', n: its.filter(Boolean).length };
  const n1 = __down(its[0]), n2 = __hold(5); __up();
  return { n1, n2, rmr: its[2].state, keys: A.interact.hand.map(i => i.key) };
});
ok(!r5.err && r5.n1 === 1 && r5.n2 === 3 && r5.rmr === 'bench' && r5.keys.every(k => k === 'm:reddot'), 'Mod-Schale: 3 Rotpunkte nacheinander, RMR bleibt liegen ' + JSON.stringify(r5));

// ---------- 6. Boden neben einer offenen Auftragskiste: deren Inhalt wird nicht angefasst ----------
const r6 = await E(() => {
  const A = __cc; __clear();
  const off = A.eco.offers()[0], r = A.acceptOffer(off.id), C = A.cases.ofContract(r.contract.id), I = A.cases.inner(C);
  const inC = __mk('a:a12', I.c.clone());
  const fl = [0, 1, 2].map(i => __mk('a:a12', C.obj.position.clone().add(new V3(.75 + i * .2, .06, .0))));
  const inside0 = A.cases.itemsIn(C).includes(inC);
  __down(fl[0]); const n = __hold(6); __up();
  return { inside0, n, inCase: inC.state, insideNow: A.cases.itemsIn(C).includes(inC) };
});
ok(r6.inside0 && r6.n === 3 && r6.inCase === 'free' && r6.insideNow, 'Boden neben der Auftragskiste: 3 Schachteln gesammelt, die in der Kiste bleibt ' + JSON.stringify(r6));

// ---------- 7. Speichern/Laden mit gesammeltem Stapel ----------
const r7 = await E(() => { const A = __cc, before = A.interact.hand.map(i => i.key).join(); A.save('3'); A.load('3'); A.ui.play(); A.pause(false); return { before, after: A.interact.hand.map(i => i.key).join() }; });
ok(r7.before && r7.before === r7.after, 'Speichern/Laden: gesammelter Stapel bleibt in den Händen (' + r7.after + ')');

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'PICKUP FAIL' : 'PICKUP OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
