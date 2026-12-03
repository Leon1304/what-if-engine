// Werkbank/Kiste/Etiketten/Sammelkiste im headless Chromium (Bedienung über die echten Interaktions-Funktionen mit gesetztem Ziel):
//  Lochwand: 3 Waffen aufhängen (Hand mit gleicher Waffe, verschiedenen Mods), an 2 Waffen Mods anbauen, Fehlversuch, abnehmen (F), Bausatz → hängt automatisch, LMB nimmt ab.
//  Auftragskiste: Ware hineinwerfen → automatisch eingeräumt, HUD-Karte hakt ab. Regalfach: automatisch eingeräumt. Etikett-Bilder.
//  Sammelkiste: 3 Teile hinein, tragen, über der Auftragskiste auskippen (nur Passendes), Bilanz. Speichern/Laden (auch alte Stände).
//   node crate/tools/bench-test.mjs [ausgabeordner]   → endet mit BENCH OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-bench'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text().slice(0, 300)); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async (n, eye, at) => {
  await E(([eye, at]) => { __cc.pause(true); if (eye) { const c = __cc.camera; c.position.set(...eye); c.lookAt(...at); } }, [eye, at]);
  await W(450); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png'));
};
const until = async (f, ms, what, arg) => { try { await page.waitForFunction(f, arg, { timeout: ms, polling: 100 }); return true; } catch (e) { ok(false, 'Zeitüberschreitung: ' + what); return false; } };

await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.ui.tut?.skip?.(); __cc.pause(false); __cc.cine?.introAt?.(999);   // Intro-Fahrt überspringen
  const P = __cc.player; P.enabled = false; P.sync = () => {};
  __cc.eco.S.money = 200000;
  // Helfer im Browser: Ziel setzen (ohne Strahl), Teile erzeugen, Bilanz
  window.__T = {
    aimAt(owner, point, normal = [0, 1, 0]) { const V = __cc.camera.position.constructor; const ia = __cc.interact; ia.target = { owner, point: point.clone ? point.clone() : new V(...point), normal: new V(...normal), toi: 1 }; ia.origin = __cc.camera.position.clone(); ia.dir = new V(0, -.3, -1).normalize(); },
    give(key, mods = []) { const it = __cc.items.create(key, mods); __cc.items.stash(it, 'hand'); __cc.interact.hand.push(it); __cc.interact._view(); return it; },
    units() { let n = 0; for (const it of __cc.items.map.values()) if (it.state !== 'gone') n++; for (const C of __cc.cases.all()) if (C.sealed) n += C.contents.length; return n; },
  };
});
await W(800);

// ---------- 1. Start-Etiketten mit Warenbildern ----------
const lab = await E(() => ({ n: __cc.zones.plaques.size, icons: __cc.icons.cv.size, img: [...__cc.zones.plaques.values()].every(m => m.material.userData.img), url: __cc.icons.get('a:a9').length,
  r1: __cc.eco.labels()['rack_1:slot_0_0'], r2: __cc.eco.labels()['rack_2:slot_0_0'] }));
ok(lab.n === 11 && lab.img && lab.icons >= 11 && lab.url > 1000, `Start-Etiketten: ${lab.n} Schilder mit Bild (${lab.icons} Warenbilder, DataURL ${lab.url} B), Regal 1 → ${lab.r1}, Regal 2 → ${lab.r2}`);
const rk = await E(() => { const s = __cc.zones.slot('rack_1:slot_1_1'), f = s.front; return [[s.p.x + f.x * 1.25 + .35, s.p.y + .35, s.p.z + f.z * 1.25], [s.p.x, s.p.y + .05, s.p.z]]; });
await shot('01-labels-close', ...rk);
const rk2 = await E(() => { const st = __cc.stations.racks[0].obj, f = new st.position.constructor(0, 0, 1).applyQuaternion(st.quaternion); return [[st.position.x + f.x * 4.2 + 1.2, 1.7, st.position.z + f.z * 4.2], [st.position.x + 1.6, 1.0, st.position.z]]; });
await shot('02-racks', ...rk2);
await E(() => __cc.pause(false));

// ---------- 2. Lochwand: 3 Waffen aufhängen (Hand: 2× Vex P9 mit verschiedenen Mods) ----------
const hang = await E(() => {
  const S = __cc.stations, b = S.benches[0], ia = __cc.interact, T = window.__T, p = __cc.world.markWorld(b.st, 'm_vise').p;
  ia.hand = []; const free = (k, m) => { const it = __cc.items.create(k, m); __cc.items.free(it, p.clone().setY(1.3), it.pose.q); return it; };
  const a = free('w:vexp9', []), c = free('w:vexp9', ['comp_p']); const tk = [ia.take(a), ia.take(c)];
  const mixed = ia.hand.length === 2 && ia.hand[0].mods.length !== ia.hand[1].mods.length;
  const hud = (__cc.ui.updateHud(0), document.querySelector('.h-hand').textContent);
  T.aimAt(b.st, p); ia.secondary(); T.aimAt(b.st, p); ia.secondary();
  T.give('w:kestrel'); T.aimAt(b.st, p); ia.secondary();
  return { tk, mixed, hud, hung: S.hung(b).map(it => it.key + '|' + it.mods.join(',') + '@' + it.ref.hang), hand: ia.hand.length };
});
ok(hang.tk.every(Boolean) && hang.mixed && /mixed|gemischt/.test(hang.hud), 'Hand: 2× Vex P9 mit verschiedenen Mods zusammen getragen – HUD „' + hang.hud.replace(/\s+/g, ' ').trim() + '“');
ok(hang.hung.length === 3 && hang.hand === 0, '3 Waffen hängen: ' + hang.hung.join(' · '));
const mod = await E(() => {
  const S = __cc.stations, b = S.benches[0], ia = __cc.interact, T = window.__T, [v1, v2, k] = S.hung(b);
  const P = { title: '', sub: '', keys: [] };
  T.give('m:reddot'); T.aimAt(k, k.pose.p); const pr = ia.prompt(); ia.secondary();
  T.give('m:light_p'); T.aimAt(v1, v1.pose.p); ia.secondary();
  T.give('m:bipod'); T.aimAt(v2, v2.pose.p); const prBad = ia.prompt(); ia.secondary(); const badHand = ia.hand.length; ia.hand = [];
  void P;
  return { k: k.mods, v1: v1.mods, v2: v2.mods, badHand, sub: pr.sub, keys: pr.keys.map(x => x.join(':')).join(' · '), bad: prBad.keys.map(x => x.join(':')).join(' · '), title: pr.title };
});
ok(mod.k.includes('reddot') && mod.v1.includes('light_p') && mod.badHand === 1 && !mod.v2.includes('bipod'), `Mods an 2 Waffen: Kestrel [${mod.k}], Vex P9 [${mod.v1}]; Zweibein passt nicht (bleibt in der Hand)`);
ok(/RMB/.test(mod.keys) && mod.sub && /RMB/.test(mod.bad), `Hinweiszeile: „${mod.title}“ – ${mod.sub} – ${mod.keys} | falsch: ${mod.bad}`);
const un = await E(() => {
  const S = __cc.stations, b = S.benches[0], ia = __cc.interact, T = window.__T, k = S.hung(b)[2];
  T.aimAt(k, k.pose.p); ia.unmod();
  const out = __cc.world.markWorld(b.st, 'm_out').p, dropped = [...__cc.items.map.values()].filter(it => it.key === 'm:reddot' && it.state === 'free' && it.pose.p.distanceTo(out) < .6).length;
  return { mods: k.mods, dropped, hang: k.ref.hang, still: S.isHung(b, k) };
});
ok(!un.mods.length && un.dropped === 1 && un.still, 'F: Rotpunkt wieder abgenommen, liegt auf der Ablage; Waffe hängt weiter an Haken ' + un.hang);
await E(async () => {
  const S = __cc.stations, b = S.benches[0], ia = __cc.interact, T = window.__T, p = __cc.world.markWorld(b.st, 'm_vise').p;
  T.give('k:duke45'); T.aimAt(b.st, p); ia.secondary();   // Teilesatz-Tablett klappt auf, E halten baut
  b.hold = 1e9;
});
await until(() => { const S = __cc.stations, b = S.benches[0]; return !b.asm && S.hung(b).some(x => x.key === 'w:duke45'); }, 20000, 'Montage');
await E(() => { __cc.stations.benches[0].hold = 0; });
const kit = await E(() => { const S = __cc.stations, b = S.benches[0]; return { hung: S.hung(b).map(it => it.key + '@' + it.ref.hang) }; });
ok(kit.hung.length === 4 && kit.hung.some(x => x.startsWith('w:duke45')), 'Bausatz montiert → hängt automatisch: ' + kit.hung.join(' · '));
const bv = await E(() => { const b = __cc.stations.benches[0], st = b.st.obj, f = new st.position.constructor(0, 0, 1).applyQuaternion(st.quaternion), m = __cc.world.markWorld(b.st, 'm_vise').p;
  return [[m.x + f.x * 2.1 + .3, 1.75, m.z + f.z * 2.1], [m.x, 1.3, m.z]]; });
await shot('03-bench', ...bv);
await E(() => __cc.pause(false));
const tk = await E(() => { const S = __cc.stations, b = S.benches[0], ia = __cc.interact, T = window.__T, v = S.hung(b)[0]; ia.hand = []; T.aimAt(v, v.pose.p); ia.primary(); return { hand: ia.hand.map(x => x.key), hung: S.hung(b).length, free: S.freeHook(b) }; });
ok(tk.hand[0] === 'w:vexp9' && tk.hung === 3 && tk.free === 0, 'LMB nimmt die angezielte Waffe ab (Haken 0 wieder frei)');
await E(() => { __cc.interact.hand = []; __cc.interact._view(); });

// ---------- 3. Auftragskiste: Ware hineinwerfen → automatisch einräumen, Karte hakt ab ----------
const acc = await E(() => { const o = __cc.eco.offers().find(o => o.tutorial) || __cc.eco.offers()[0]; const r = __cc.acceptOffer(o.id); __cc.ui.focusCid = r.contract?.id; return { ok: r.ok, y: __cc.cases.all()[0]?.obj.position.y }; });
ok(acc.ok && acc.y < .5, `Auftrag angenommen, Kiste steht tief (y = ${acc.y?.toFixed(2)} m)`);
await W(800);
const thr = await E(() => {
  const C = __cc.cases.all()[0], I = __cc.cases.inner(C), V = I.c.constructor; window.__tidy = 0; __cc.on(n => { if (n === 'autoTidy') window.__tidy++; });
  const keys = ['a:a9', 'a:a9', 'a:a762', 'w:vexp9'];
  keys.forEach((k, i) => { const it = __cc.items.create(k); __cc.items.free(it, I.c.clone().add(new V((i - 1.5) * .15, .55 + i * .12, 0)), I.q.clone(), { lin: { x: Math.random() - .5, y: -1, z: Math.random() - .5 }, ang: { x: 3, y: 1, z: 2 } }); });
  return keys.length;
});
await until(() => window.__tidy >= 1 && __cc.items.byState('free').every(it => !it.body || it.body.isSleeping() || Math.hypot(...Object.values(it.body.linvel())) < .05), 9000, 'automatisch einräumen');
const ct = await E(() => {
  const C = __cc.cases.all()[0], its = __cc.cases.itemsIn(C), sig = its.map(i => i.id).sort((a, b) => a - b).join(',');
  __cc.ui.renderSide();
  const li = [...document.querySelectorAll('.oc-l li')].map(l => l.className + ':' + l.querySelector('em').textContent);
  return { n: its.length, tidied: window.__tidy, sig: __cc.cases.auto.m.get(C.id)?.sig === sig, li, img: document.querySelectorAll('.oc-l li img').length };
});
ok(ct.n === 4 && ct.tidied >= 1 && ct.sig, `4 Teile hineingeworfen → automatisch eingeräumt (${ct.tidied}×), keine Endlosschleife`);
ok(ct.li.filter(x => x.startsWith('part')).length === 3 && !ct.li.some(x => x.startsWith('ok')) && ct.img >= 4, 'HUD-Karte zählt mit: ' + ct.li.join(' · '));
const tid2 = await E(async () => { const n = window.__tidy; await new Promise(r => setTimeout(r, 1500)); return window.__tidy - n; });
ok(tid2 === 0, 'danach ruhig (kein erneutes Einräumen)');
const cv = await E(() => { const C = __cc.cases.all()[0], p = C.obj.position, f = new p.constructor(0, 0, 1).applyQuaternion(C.obj.quaternion); return [[p.x + f.x * 1.6 + .2, 1.55, p.z + f.z * 1.6], [p.x, p.y + .2, p.z]]; });
await shot('04-case-hud', ...cv);
await E(() => __cc.pause(false));

// ---------- 4. Regalfach: Ware hineinlegen → automatisch eingeräumt ----------
const rs = await E(() => { const s = __cc.zones.slot('rack_1:slot_0_0'), V = s.p.constructor; for (let i = 0; i < 4; i++) { const it = __cc.items.create('a:a9'); __cc.items.free(it, s.p.clone().add(new V((i - 1.5) * .2, .25 + i * .08, .1)), it.pose.q, { ang: { x: 2, y: 1, z: 0 } }); } return s.id; });
await until(id => { const Z = __cc.zones, its = Z.itemsIn(id), e = Z.auto.m.get(id); return its.length === 4 && e && e.sig === its.map(i => i.id).sort((a, b) => a - b).join(','); }, 8000, 'Fach eingeräumt', rs);
ok(true, 'Regalfach: 4 Teile automatisch eingeräumt');

// ---------- 5. Sammelkiste: füllen, tragen, auskippen ----------
const tf = await E(() => {
  const T = __cc.tote.list[0], I = __cc.tote.inner(T), V = I.floor.constructor;
  ['a:a762', 'a:a9', 'm:vgrip'].forEach((k, i) => { const it = __cc.items.create(k); __cc.items.free(it, I.floor.clone().add(new V((i - 1) * .2, .3 + i * .1, 0)), it.pose.q); });
  return { home: T.obj.position.toArray().map(v => +v.toFixed(2)) };
});
await until(() => { const T = __cc.tote.list[0], its = __cc.tote.itemsIn(T), e = __cc.tote.auto.m.get(T.i); return its.length === 3 && e && e.sig === its.map(i => i.id).sort((a, b) => a - b).join(','); }, 8000, 'Sammelkiste eingeräumt');
const U0 = await E(() => window.__T.units());
const tv = await E(() => { const T = __cc.tote.list[0], p = T.obj.position, f = new p.constructor(0, 0, 1).applyQuaternion(T.obj.quaternion); return [[p.x + f.x * 1.3 + .5, 1.45, p.z + f.z * 1.3 + .3], [p.x, .2, p.z]]; });
await shot('05-tote', ...tv);
const hold = await E(() => { const it = __cc.tote.itemsIn(__cc.tote.list[0])[0]; return { holds: __cc.tote.holds(it) }; });
ok(hold.holds, 'Inhalt der Sammelkiste gehört nicht zum Lagerbestand (holds)');
await E(() => __cc.pause(false));
const pk = await E(() => {
  const ia = __cc.interact, T = __cc.tote.list[0], C = __cc.cases.all()[0]; ia.hand = [];
  window.__T.aimAt({ type: 'tote', T }, T.obj.position); ia.primary();
  const carried = __cc.tote.carry === T, load = T.load.length;
  // vor die Auftragskiste stellen (Spieler) und darauf zielen
  const p = C.obj.position, f = new p.constructor(0, 0, 1).applyQuaternion(C.obj.quaternion), P = __cc.player;
  P.pos.set(p.x + f.x * 1.3, 0, p.z + f.z * 1.3); P.yaw = Math.atan2(f.x, f.z); P.pitch = -.5;
  const c = __cc.camera; c.position.set(P.pos.x, 1.62, P.pos.z); c.rotation.set(P.pitch, P.yaw, 0, 'YXZ');
  __cc.ui.updateHud(0); const hud = document.querySelector('.h-hand').textContent;
  window.__T.aimAt({ type: 'case', C }, p.clone().setY(p.y + .4));
  const pr = ia.prompt(); ia.use();
  return { carried, load, hud, keys: pr.keys.map(k => k.join(':')).join(' · '), pouring: !!T.pour };
});
ok(pk.carried && pk.load === 3 && pk.pouring, `Sammelkiste getragen (3 Teile, HUD „${pk.hud.replace(/\s+/g, ' ').trim()}“), Auskippen gestartet (${pk.keys})`);
await W(650);
await shot('06-tote-pour');
await E(() => __cc.pause(false));
await until(() => !__cc.tote.carry?.pour, 6000, 'Auskippen fertig');
await W(2500);
const po = await E(() => {
  const C = __cc.cases.all()[0], T = __cc.tote.list[0], its = __cc.cases.itemsIn(C).map(i => i.key).sort();
  __cc.ui.renderSide(); const li = [...document.querySelectorAll('.oc-l li')].map(l => l.className.split(' ')[0] + ':' + l.querySelector('span').textContent + ' ' + l.querySelector('em').textContent);
  return { its, left: T.load.map(e => e.it.key), li, units: window.__T.units() };
});
ok(po.its.filter(k => k === 'a:a762').length === 2 && po.its.filter(k => k === 'a:a9').length === 3 && po.left.length === 1 && po.left[0] === 'm:vgrip', `ausgekippt: Kiste [${po.its.join(', ')}], in der Sammelkiste bleibt ${po.left.join(', ')}`);
ok(po.li.filter(x => x.startsWith('ok')).length >= 2, 'Karte hakt ab: ' + po.li.join(' · '));
ok(po.units === U0, `Warenbilanz: ${U0} → ${po.units}`);
await shot('07-after-pour', ...cv);
await E(() => __cc.pause(false));

// ---------- 6. Speichern/Laden: getragene Sammelkiste, Haken ----------
const sv = await E(() => {
  const S = __cc.stations, snap = () => ({ units: window.__T.units(), hung: S.hung(S.benches[0]).map(it => it.key + '|' + it.mods.join(',') + '@' + it.ref.hang).sort().join(' '), labels: Object.keys(__cc.eco.labels()).length });
  const a = snap(); __cc.save('bt'); __cc.load('bt'); const T = __cc.tote.list[0];
  return { a, b: snap(), carry: !!__cc.tote.carry, inTote: __cc.tote.itemsIn(T).map(i => i.key) };
});
ok(JSON.stringify(sv.a) === JSON.stringify(sv.b) && !sv.carry && sv.inTote.includes('m:vgrip'), `Speichern/Laden: ${JSON.stringify(sv.a)} → ${JSON.stringify(sv.b)} · getragene Kiste abgestellt, Inhalt [${sv.inTote}]`);
const old = await E(() => {
  const d = JSON.parse(localStorage.getItem('crate.save.bt')); const it = d.items.find(s => s.s === 'mount');
  d.items = d.items.filter(s => s.s !== 'mount' || s === it); it.ref = { bench: 0 }; d.st.benches = [{ asm: null, mounted: it.id }];
  localStorage.setItem('crate.save.bt_old', JSON.stringify(d)); __cc.load('bt_old');
  const b = __cc.stations.benches[0], h = __cc.stations.hung(b); return h.map(x => x.ref.hang);
});
ok(old.length === 1 && old[0] === 0, 'alter Stand (Waffe im Schraubstock, ohne hang) → Haken 0');
// Laptop-Großhandel mit Warenbildern
await E(() => { __cc.pause(false); __cc.ui.tab = 'shop'; __cc.ui.openLaptop(); });
await until(() => !__cc.icons.tm && document.querySelectorAll('.shop-grid .it-img').length > 5 && document.querySelectorAll('.shop-grid .it-img').length === document.querySelectorAll('.shop-grid .it').length, 20000, 'Warenbilder im Großhandel');
await W(400); await page.screenshot({ path: path.join(out, '08-shop.png') }); console.log('  📷 ' + path.join(out, '08-shop.png'));
ok(await E(() => document.querySelectorAll('.shop-grid .it-img').length > 5), 'Großhandel zeigt gerenderte Warenbilder');
await E(() => __cc.ui.closeLaptop?.());
const ng = await E(() => { __cc.newGame(); return { plaques: __cc.zones.plaques.size, hung: __cc.stations.hung(__cc.stations.benches[0]).length, totes: __cc.tote.list.length }; });
ok(ng.plaques === 11 && ng.hung === 0 && ng.totes >= 1, 'neues Spiel: Start-Etiketten, leere Lochwand, Sammelkiste je Werkbank');

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'BENCH FAIL' : 'BENCH OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
