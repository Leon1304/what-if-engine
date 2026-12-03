// Test des Großabnehmers (Ankauf ganzer Holzkisten, woodcrate.js + Economy.buyer*) im headless Chromium:
// M markiert eine volle Waffen- und Munitionskiste (Deckel zu, Verkaufszettel + Sprühzeichen, kein Bestand mehr), leere Kiste abgewiesen;
// unmarkiert auf der Pritsche ohne Auftrag → alter Fehler (wcNone); markiert → Lkw fährt ohne Auftrag, Preis festgeschrieben, Geld bei Ankunft
// (Meldung, Logbuch), Kisten verschwinden; gemischte Pritsche (Auftragskisten + Ankauf): unmarkierte überzählige Kiste → wcExtra, markiert →
// Auftrag geliefert und Ankauf bezahlt; Speichern/Laden mit markierter Kiste, alter Stand ohne Spalte; Markierung aufheben / Kiste leeren;
// Koop-Zeile; Laptop (Flotte: Kurse, markierte Kisten, Ladung unterwegs). Bilder: Zettel vorn, Deckel, Pritsche, Laptop.
//   node crate/tools/buyer-test.mjs [ausgabeordner]   → endet mit BUYER OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-buyer'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async (n, ui = false) => { await E(u => { document.getElementById('ui').style.visibility = u ? 'visible' : 'hidden'; const tb = document.getElementById('toasts'); if (tb) tb.innerHTML = ''; }, ui); await W(300); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png')); };
const cam = (eye, at) => E(([e, a]) => { __cc.__free = true; const c = __cc.camera; c.position.set(...e); c.lookAt(...a); }, [eye, at]);
const free = () => E(() => { __cc.__free = false; });

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  const A = __cc; A.newGame(); A.ui.play?.(); A.pause(false); A.cine?.introAt?.(999); A.ui.tut?.skip?.(); A.eco.S.pcTour = 'done';
  const sy = A.player.sync.bind(A.player); A.player.sync = dt => { if (!A.__free) sy(dt); };
  A.eco.S.money = 2e6; A.eco.S.xp = 1e7;
  const V3 = A.camera.position.constructor, sleep = ms => new Promise(r => setTimeout(r, ms));
  window.__sleep = sleep; window.V3 = V3;
  A.__toasts = []; const T0 = A.ui.toast.bind(A.ui); A.ui.toast = (x, k) => { A.__toasts.push(String(x)); return T0(x, k); };
  window.__aim = p => { const c = A.camera.getWorldPosition(new V3()), d = new V3(p.x, p.y, p.z).sub(c); A.player.yaw = Math.atan2(-d.x, -d.z); A.player.pitch = Math.atan2(d.y, Math.hypot(d.x, d.z)); A.player.sync(0); A.camera.updateMatrixWorld(true); A.interact.aim(); return A.interact.target; };
  window.__mk = (key, mods = []) => { const it = A.items.create(key, mods); A.items.free(it, A.player.pos.clone().add(new V3(0, 3 + Math.random(), 0)), it.pose?.q || new A.camera.quaternion.constructor(), { sleep: true }); return it; };
  window.__wc = k => A.woodcrate.byId(A.woodcrate.spots[k].cur);
  // M an einer Kiste drücken (wie die Taste: Haken der Erweiterungen)
  window.__keyM = W => { const p = W.obj.position, sz = A.woodcrate.size(W); A.player.spawn(new V3(p.x, 0, p.z + sz.z / 2 + 1.1), 0); A.player.sync(0); __aim(new V3(p.x, p.y + sz.y * .55, p.z + sz.z / 2 - .05)); const hit = A.interact.target?.owner?.type; const r = A.interact._hook('key', 'KeyM'); return { hit, r }; };
  // Pritsche: Ort in Lkw-Koordinaten → Welt; Kiste samt Inhalt dorthin versetzen
  window.__bed = T => {
    T.obj.updateMatrixWorld(true);
    const bm = Object.entries(T.marks).filter(([n]) => n.startsWith('bed_')).map(([, m]) => m.p), bz = bm.reduce((s, p) => s + p.z, 0) / bm.length, by = bm[0].y;
    const tinv = T.obj.matrixWorld.clone().invert(); let bx0 = Math.min(...bm.map(p => p.x)) - .8;
    for (let i = 0; i < T.body.numColliders(); i++) { const c = T.body.collider(i), h = c.halfExtents(), t = new V3().copy(c.translation()).applyMatrix4(tinv); if (Math.abs(t.y + h.y - by) < .06 && h.x > 1) bx0 = t.x - h.x; }
    return { bx0, bx1: Math.max(...bm.map(p => p.x)), bz, by };
  };
  window.__toBed = (T, W, lx, lz) => {
    const B = __bed(T), tg = new V3(lx, B.by + .03, B.bz + (lz || 0)).applyMatrix4(T.obj.matrixWorld), d = tg.sub(W.obj.position), its = A.woodcrate.itemsIn(W);
    const q = T.obj.quaternion.clone();   // Kiste längs zum Lkw drehen (Vorderseite zur Seite)
    const dq = q.clone().multiply(W.obj.quaternion.clone().invert()), c0 = W.obj.position.clone();
    W.body.setTranslation(c0.clone().add(d), true); W.body.setRotation(q, true); W.body.setLinvel({ x: 0, y: 0, z: 0 }, true); W.body.setAngvel({ x: 0, y: 0, z: 0 }, true);
    W.obj.position.copy(c0.clone().add(d)); W.obj.quaternion.copy(q);
    for (const it of its) A.items.free(it, it.pose.p.clone().sub(c0).applyQuaternion(dq).add(c0).add(d), dq.clone().multiply(it.pose.q), { sleep: true });
  };
  // Lkw sofort ankommen lassen (ohne Vorfall), Wirtschaft läuft im Spiel weiter (onEco: Meldung, Ereignis)
  window.__arrive = i => { const tr = A.eco.S.trucks[i]; tr.ev = null; tr.delay = 0; tr.t0 = A.eco.S.time - tr.dur + .05; };
  window.__home = i => { const tr = A.eco.S.trucks[i]; if (tr.status !== 'dock') { tr.ev = null; tr.delay = 0; tr.t0 = A.eco.S.time - 2 * tr.dur - 1; } };
});
await E(() => { for (const u of ['jack', 'forklift', 'z_racks', 'hall2']) if (!__cc.buyUpgrade(u).ok) console.error('Ausbau fehlgeschlagen: ' + u); });
await W(2500);

// ---------- 1. Kisten füllen, M markiert (Deckel zu, Zettel, kein Bestand), leere Kiste abgewiesen ----------
const s1 = await E(async () => {
  const A = __cc, WC = A.woodcrate, w = __wc('w'), a = __wc('a');
  const em = __keyM(w); await __sleep(100);
  const emptyDenied = !w.sell && A.__toasts.some(x => /Leere Kisten|Nobody buys/.test(x));
  const keys = [['w:vexp9', ['reddot']], ['w:vexp9', []], ['w:vexp9', []], ['w:kestrel', []], ['w:kestrel', []]];
  for (const [k, m] of keys) WC.put(w, __mk(k, m));
  for (let i = 0; i < 12; i++) WC.put(a, __mk('a:a9'));
  await __sleep(1500);
  const stock0 = A.zones.stock(), nW = WC.itemsIn(w).length, nA = WC.itemsIn(a).length, fullW = WC.isFull(w), fullA = WC.isFull(a);
  const qw = WC.quote(w), qa = WC.quote(a), rw = A.eco.buyerRate('w'), ra = A.eco.buyerRate('a');
  const mw = __keyM(w); await __sleep(50);
  const P = A.interact.prompt();
  const ma = __keyM(a); await __sleep(900);
  const stock1 = A.zones.stock(), k9 = Object.keys(stock0).find(k => k.startsWith('a:a9'));
  let tagMeshes = 0; w.obj.traverse(o => { if (o.isMesh) tagMeshes++; });
  return { em, emptyDenied, nW, nA, fullW, fullA, qw, qa, rw, ra, mw, ma, sellW: w.sell, sellA: a.sell, wantW: w.want, openW: +w.open.toFixed(2), tagMeshes, spray: !!w.tag?.spray,
    keys: P.keys.map(k => k[0] + ':' + k[1]).join(' | '), list: P.list.join(' / '), s0: stock0[k9] || 0, s1: stock1[k9] || 0, toasts: A.__toasts.slice(-2), hint: A.hints?.state?.() };
});
console.log('  Kurs heute: Waffen ' + s1.rw + ' · Munition ' + s1.ra + ' · Angebot Waffenkiste ' + JSON.stringify(s1.qw) + ' · Munitionskiste ' + JSON.stringify(s1.qa));
ok(s1.em.hit === 'wcrate' && s1.em.r && s1.emptyDenied, 'M an einer leeren Kiste: abgewiesen („Leere Kisten kauft niemand“)');
ok(s1.nW === 5 && s1.nA === 12 && s1.fullW && s1.fullA, `Kisten voll: ${s1.nW} Waffen, ${s1.nA} Schachteln`);
ok(s1.qw.full && s1.qa.full && Math.abs(s1.qw.rate - (s1.rw + .1)) < 1e-9 && s1.qw.pay < s1.qw.base && s1.qa.pay < s1.qa.base, `Preis unter Einkauf: Waffen $${s1.qw.pay} von $${s1.qw.base}, Munition $${s1.qa.pay} von $${s1.qa.base} (volle Kiste +10 %)`);
ok(s1.mw.r && s1.ma.r && s1.sellW && s1.sellA && s1.wantW === 0, 'M markiert beide Kisten, Deckel geht zu');
ok(s1.tagMeshes >= 6 && s1.spray, `Verkaufszettel mit Heftklammern (${s1.tagMeshes} Teile) + Sprühzeichen auf dem Deckel`);
ok(/M:/.test(s1.keys) && /Ankauf|Bulk sale/.test(s1.list), `Anzeige: ${s1.keys} · ${s1.list}`);
ok(s1.s0 >= 12 && s1.s1 === s1.s0 - 12, `markierte Kiste ist kein Bestand mehr (9 mm: ${s1.s0} → ${s1.s1})`);
ok(s1.toasts.some(x => /Großabnehmer|bulk buyer/i.test(x)), 'Meldung beim Markieren: ' + s1.toasts.at(-1));
ok(s1.hint && (s1.hint.cur === 'buyer' || s1.hint.queue.includes('buyer') || s1.hint.seen.includes('buyer')), 'Erstmals-Hinweis „Großabnehmer“');
{ const p = await E(() => { const w = __wc('w'); return w.obj.position.toArray(); }); await cam([p[0] + .5, p[1] + .75, p[2] + 1.25], [p[0] + .2, p[1] + .25, p[2]]); await shot('01-tag-front'); }
{ const p = await E(() => { const w = __wc('w'); return w.obj.position.toArray(); }); await cam([p[0] + .9, p[1] + 2.1, p[2] + 1.4], [p[0], p[1] + .4, p[2]]); await shot('02-tag-lid'); await free(); }

// ---------- 2. Speichern/Laden mit markierter Kiste; alter Stand ohne Spalte; Koop-Zeile ----------
const s2 = await E(async () => {
  const A = __cc, WC = A.woodcrate, ids = [__wc('w').id, __wc('a').id];
  const q0 = ids.map(id => WC.quote(WC.byId(id)).pay);
  A.save('buyer_t'); await __sleep(200); A.load('buyer_t'); await __sleep(1500);
  const Ws = ids.map(id => WC.byId(id)), q1 = Ws.map(W => W && WC.quote(W).pay), sell = Ws.map(W => !!W?.sell), tags = Ws.map(W => !!W?.tag);
  const row = WC.coopState().find(r => r[0] === ids[0]);
  // alter Stand: Kistenzeilen ohne 11. Spalte → unmarkiert
  const d = JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k => k.endsWith('buyer_t'))));
  for (const r of d.mods.woodcrate.c) r.length = 10;
  localStorage.setItem(Object.keys(localStorage).find(k => k.endsWith('buyer_t')), JSON.stringify(d)); A.load('buyer_t'); await __sleep(1200);
  const oldSell = ids.map(id => !!WC.byId(id)?.sell);
  for (const id of ids) WC.mark(WC.byId(id), true, true);   // wieder markiert für die weiteren Schritte
  await __sleep(600);
  return { q0, q1, sell, tags, row, oldSell };
});
ok(s2.sell.every(Boolean) && s2.tags.every(Boolean) && JSON.stringify(s2.q0) === JSON.stringify(s2.q1), `Laden: beide Kisten markiert, Zettel da, gleicher Preis ($${s2.q1.join(' / $')})`);
ok(s2.row?.length === 12 && s2.row[11] === 1, 'Koop-Zeile trägt die Markierung');
ok(s2.oldSell.every(x => !x), 'alter Stand ohne Markierungsspalte: Kisten unmarkiert');

// ---------- 3. Ohne Auftrag: unmarkiert → alter Fehler, markiert → Lkw fährt, Geld bei Ankunft ----------
const s3 = await E(async () => {
  const A = __cc, WC = A.woodcrate, S = A.stations, T = S.trucks[0], eco = A.eco;
  const w = __wc('w'), a = __wc('a'), B = __bed(T);
  WC.mark(w, false, true); WC.mark(a, false, true);
  __toBed(T, w, B.bx0 + .8); __toBed(T, a, B.bx1 - .1);
  await __sleep(2000);
  const onBed = WC.onBed(T).length, bad = S.dispatch(T), stillDock = eco.S.trucks[0].status === 'dock';
  // auf der Pritsche markieren (M)
  const m1 = WC.mark(w, true), m2 = WC.mark(a, true); await __sleep(400);
  const exp = WC.quote(w).pay + WC.quote(a).pay, nItems = WC.itemsIn(w).length + WC.itemsIn(a).length;
  const ids = [w.id, a.id], m0 = eco.S.money, rev0 = eco.S.stats.buyerRevenue;
  const r = A.dispatchTruck(0); await __sleep(300);
  const tr = eco.S.trucks[0], afterDispatch = { status: tr.status, sale: tr.sale ? { ...tr.sale } : null, stops: tr.stops.join(), onTruck: ids.map(id => WC.byId(id)?.truck), fuel: m0 - eco.S.money };
  window.__s3 = { ids };
  return { onBed, bad, stillDock, m1, m2, exp, nItems, r, afterDispatch };
});
ok(s3.onBed === 2 && !s3.bad.ok && s3.bad.err === 'wcNone' && s3.stillDock, `unmarkierte Kisten ohne Auftrag: alter Fehler (${s3.bad.err}), Lkw bleibt`);
ok(s3.m1 && s3.m2 && s3.r.ok && s3.r.sale?.pay === s3.exp && s3.r.sale.n === s3.nItems, `markiert → Lkw fährt ohne Auftrag (Ankauf $${s3.r.sale?.pay}, ${s3.r.sale?.n} Teile)`);
ok(s3.afterDispatch.status === 'out' && s3.afterDispatch.stops === 'buyer' && s3.afterDispatch.sale?.pay === s3.exp && s3.afterDispatch.onTruck.every(x => x === 0), 'Lkw unterwegs zum Großabnehmer, Kisten am Lkw, Preis festgeschrieben');
{ await E(() => { const A = __cc; A.ui.tab = 'fleet'; A.settings.laptop3d = false; A.ui.openLaptop(); }); await W(900); await shot('06-laptop-on-road', true);
  const html = await E(() => document.querySelector('.lt-body')?.innerHTML || '');
  ok(/class="evlog buyer"/.test(html) && /Unterwegs zum Großabnehmer|On the way to the bulk buyer/.test(html) && /reg buyer on/.test(html), 'Laptop Flotte: Großabnehmer-Kasten, Ladung unterwegs, Ort auf der Karte');
  await E(() => __cc.ui.closeLaptop()); await W(300); }
const s3b = await E(async () => {
  const A = __cc, WC = A.woodcrate, eco = A.eco, m0 = eco.S.money, rev0 = eco.S.stats.buyerRevenue, xp0 = eco.S.xp, del0 = eco.S.stats.delivered, n0 = A.__toasts.length;
  const pay = eco.S.trucks[0].sale.pay; __arrive(0); await __sleep(1500);
  const tr = eco.S.trucks[0];
  return { pay, rev: eco.S.stats.buyerRevenue - rev0, earned: eco.S.money - m0, xp: eco.S.xp - xp0, del: eco.S.stats.delivered - del0, status: tr.status, sale: tr.sale,
    gone: window.__s3.ids.every(id => !WC.byId(id)), toasts: A.__toasts.slice(n0), log: eco.S.log.slice(-4).map(l => l.why + ':' + l.n) };
});
ok(s3b.rev === s3b.pay && s3b.earned >= s3b.pay - 50 && s3b.xp === 0 && s3b.del === 0 && s3b.status === 'back' && s3b.sale === null, `Ankunft: +$${s3b.rev} vom Großabnehmer (Geld +${s3b.earned}), keine Erfahrung, kein Auftrag`);
ok(s3b.toasts.some(x => /Großabnehmer zahlt|Bulk buyer paid/.test(x)) && !s3b.toasts.some(x => /Auftrag bezahlt|Order paid/.test(x)), 'Meldung „Großabnehmer zahlt“, kein „Auftrag bezahlt“: ' + s3b.toasts.join(' | '));
ok(s3b.log.includes('buyer:' + s3b.pay), 'Logbuch: ' + s3b.log.join(', '));
ok(s3b.gone, 'Ankauf-Kisten verschwinden mit der Lieferung');

// ---------- 4. Gemischt: Auftragskisten + überzählige Kiste (unmarkiert → wcExtra, markiert → beides) ----------
const s4a = await E(async () => {
  const A = __cc, WC = A.woodcrate, S = A.stations, T = S.trucks[0], eco = A.eco;
  __home(0); await __sleep(1500);
  const r = A.acceptOffer(eco.offers()[0].id), c = r.contract;   // Tutorial-Auftrag: 2× kestrel+reddot, 2× vexp9, 3× a9, 2× a762
  const w = __wc('w'), a = __wc('a'); for (const W of [w, a]) for (const it of WC.itemsIn(W)) A.items.remove(it);
  for (const l of c.lines) for (let i = 0; i < l.qty; i++) WC.put(l.key.startsWith('w:') ? w : a, __mk(l.key, l.mods));
  // dritte Kiste (Munition, extra): 8× .45
  const p0 = a.obj.position.clone().add(new V3(2.4, .02, 1.2)), x = WC._make('a', p0, a.obj.quaternion.clone()); await __sleep(300);
  for (let i = 0; i < 8; i++) WC.put(x, __mk('a:a45'));
  await __sleep(1500);
  const B = __bed(T);
  __toBed(T, w, B.bx0 + .8); __toBed(T, a, B.bx1 - .1, -.4); __toBed(T, x, B.bx1 - .1, .4);
  await __sleep(2200);
  const onBed = WC.onBed(T).length, extra = S.dispatch(T);
  WC.mark(x, true); await __sleep(800);
  window.__x = x; window.__c = c;
  return { cid: c.id, pay: c.pay, onBed, extra, region: c.region, bed: new V3(B.bx1 - .7, B.by, B.bz).applyMatrix4(T.obj.matrixWorld).toArray() };
});
{ const p = s4a.bed; await cam([p[0] + 2.4, p[1] + 2.1, p[2] + 2.9], [p[0] - .2, p[1] + .3, p[2]]); await shot('03-truck-bed'); await free(); }
const s4 = await E(async () => {
  const A = __cc, WC = A.woodcrate, S = A.stations, T = S.trucks[0], eco = A.eco, x = window.__x, c = window.__c;
  const qx = WC.quote(x), full = qx.full, del0 = eco.S.stats.delivered, rev0 = eco.S.stats.buyerRevenue;
  const go = S.dispatch(T); await __sleep(300);
  const tr = eco.S.trucks[0], st = eco.contract(c.id)?.status, sale = tr.sale ? { ...tr.sale } : null, load = tr.load.slice(), stops = tr.stops.join();
  return { cid: c.id, qx, full, go, st, sale, load, stops, region: c.region, del0, rev0 };
});
ok(s4a.onBed === 3 && !s4a.extra.ok && s4a.extra.err === 'wcExtra' && s4a.extra.n === 8, `gemischte Pritsche, dritte Kiste unmarkiert: alter Fehler (${s4a.extra.err}, ${s4a.extra.n} Teile)`);
ok(s4.go.ok && s4.st === 'loaded' && s4.load.includes(s4.cid) && s4.sale?.pay === s4.qx.pay && s4.sale.n === 8 && !s4.full, `markiert: Auftrag ${s4.cid} geladen + Ankauf $${s4.sale?.pay} (angebrochene Kiste, Kurs ${s4.qx.rate})`);
ok(s4.stops === s4.region + ',buyer', 'Halte: ' + s4.stops);
const s4b = await E(async ({ cid, del0, rev0 }) => {
  const A = __cc, eco = A.eco, WC = A.woodcrate, n0 = A.__toasts.length;
  __arrive(0); await __sleep(1500);
  return { del: eco.S.stats.delivered - del0, rev: eco.S.stats.buyerRevenue - rev0, gone: !eco.contract(cid), crates: WC.list.filter(W => W.truck != null).length, toasts: A.__toasts.slice(n0) };
}, s4);
ok(s4b.del === 1 && s4b.rev === s4.sale?.pay && s4b.gone && s4b.crates === 0, `Ankunft: Auftrag geliefert (+1) und Ankauf $${s4b.rev} bezahlt, alle Holzkisten weg`);
ok(s4b.toasts.some(x => /Auftrag bezahlt|Order paid/.test(x)) && s4b.toasts.some(x => /Großabnehmer zahlt|Bulk buyer paid/.test(x)), 'zwei Meldungen: ' + s4b.toasts.join(' | '));

// ---------- 5. Markierung aufheben (M), leere Kiste verliert die Markierung, Laptop-Liste ----------
const s5 = await E(async () => {
  const A = __cc, WC = A.woodcrate, eco = A.eco; __home(0); await __sleep(2000);
  const w = __wc('w'), a = __wc('a');
  for (let i = 0; i < 3; i++) WC.put(w, __mk('w:duke45')); for (let i = 0; i < 4; i++) WC.put(a, __mk('a:a762'));
  await __sleep(1200);
  __keyM(w); __keyM(a); await __sleep(300);
  const marked = [w.sell, a.sell];
  const un = __keyM(w); await __sleep(200);
  const afterUn = { sell: w.sell, tag: !!w.tag, inSlots: WC.slots().some(s => s.wc === w) };
  __keyM(w); await __sleep(200);
  for (const it of WC.itemsIn(a)) A.items.remove(it); await __sleep(900);
  return { marked, un, afterUn, emptied: a.sell, tagA: !!a.tag, still: w.sell };
});
ok(s5.marked.every(Boolean) && s5.un.r && !s5.afterUn.sell && !s5.afterUn.tag && s5.afterUn.inSlots, 'M nochmal: Markierung weg, Zettel weg, wieder Bestand');
ok(!s5.emptied && !s5.tagA, 'markierte Kiste leer geräumt → Markierung fällt weg');
{ await E(() => { const A = __cc; A.setLang('de'); A.ui.tab = 'fleet'; A.ui.openLaptop(); }); await W(900); await shot('04-laptop-fleet-de', true);
  const L = await E(() => { const b = document.querySelector('.evlog.buyer'); return { txt: b?.innerText || '', li: b?.querySelectorAll('li').length || 0, rates: b?.querySelectorAll('.br').length || 0 }; });
  ok(L.rates === 3 && L.li === 1 && /angebrochen|partial/i.test(L.txt) && /\$/.test(L.txt), `Laptop: Kurse (${L.rates}), markierte Kiste in der Liste (${L.li}), Summe`);
  await E(() => __cc.ui.closeLaptop()); await W(800); }
{ const p = await E(() => { const w = __wc('w'); return w.obj.position.toArray(); }); await cam([p[0] + .45, p[1] + .7, p[2] + 1.1], [p[0] + .25, p[1] + .25, p[2]]); await shot('05-tag-de'); await free(); }

console.log(fails ? `BUYER FAIL (${fails})` : 'BUYER OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
