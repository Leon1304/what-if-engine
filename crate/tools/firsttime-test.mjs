// Erstmals-Hinweise (firsttime.js): erscheint beim ersten Mal, nicht beim zweiten, nicht nach dem Laden, Warteschlange (nie zwei zugleich),
// nicht in Pause/Laptop, „aus“ unterdrückt, „zurücksetzen“ wirkt (Optionsmenü per Klick), keine Dopplung/Überlappung mit dem geführten Tutorial,
// alte Stände, Koop (Gast-Liste in localStorage, Host leitet Gast-Aktionen weiter), echte Auslöser (Werfen, Laptop), alle Texte DE/EN.
// Bilder von Hinweiskarten in DE und EN.
//   node crate/tools/firsttime-test.mjs [ausgabeordner]   → endet mit FIRSTTIME OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-firsttime'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1320, height: 860 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
const st = () => E(() => __cc.hints.state());
const fire = (id, v) => E(([i, x]) => __cc.firstTime(i, x), [id, v]);
const waitCard = (id, ms = 2500) => page.waitForFunction(i => { const s = __cc.hints.state(); return s.visible && s.shown === i; }, id, { timeout: ms }).then(() => true, () => false);
const clear = () => E(() => { __cc.hints.skip(); __cc.hints.gap = 0; });
const play = () => E(() => { const A = __cc; A.ui.play(); A.pause(false); });

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => document.fonts.ready);
await E(() => { const A = __cc; A.settings.intro = false; A.settings.hints = true; A.setLang('de'); A.ui.relabel(); A.newGame(); A.ui.tut.skip(); A.ui.play(); A.pause(false); });
await W(500);

// --- alle Hinweise haben Texte in beiden Sprachen ---
const miss = await E(() => import('./js/firsttime.js').then(m => { const t = __cc.t, bad = []; for (const l of ['de', 'en']) { __cc.setLang(l); for (const id of m.HINT_IDS) for (const k of ['ft.' + id, 'ftx.' + id]) if (t(k) === k || !String(t(k)).trim()) bad.push(l + ':' + k); } __cc.setLang('de'); return { bad, n: m.HINT_IDS.length }; }));
ok(!miss.bad.length, `${miss.n} Hinweise, alle mit Titel + Text in DE/EN ${miss.bad.join(' ')}`);

// --- echter Auslöser: Werfen (G) → Karte, beim zweiten Mal nicht ---
let s = await st(); ok(!s.cur && !s.seen.length && !s.visible, 'neues Spiel: nichts gesehen, keine Karte');
const thrown = await E(() => { const A = __cc, it = A.items.create('a:a9', [], null); A.items.free(it, A.player.pos.clone().setY(1), new A.camera.quaternion.constructor()); const okT = A.interact.take(it); A.interact.aim(); A.interact.throwOne(); return okT; });
ok(thrown, 'Ware aufgehoben und geworfen (interact.take / throwOne)');
ok(await waitCard('pick'), 'erstes Aufheben → Karte „Aufgehoben“');
s = await st(); ok(s.queue.includes('throw') && s.cur === 'pick', 'Werfen wartet in der Schlange (nie zwei Karten zugleich): ' + JSON.stringify(s));
ok(await E(() => document.querySelectorAll('#ft').length === 1 && document.querySelectorAll('#ft .ft-x kbd, #ft .ft-x .mouse').length >= 3), 'Tasten-Symbole im Text gezeichnet');
await snap('de-1-pick');
await clear(); ok(await waitCard('throw'), 'nach der ersten Karte folgt „Geworfen“');
await clear(); await W(900);
await E(() => { const A = __cc, it = A.items.create('a:a9', [], null); A.items.free(it, A.player.pos.clone().setY(1), new A.camera.quaternion.constructor()); A.interact.take(it); A.interact.throwOne(); });
await W(1200); s = await st(); ok(!s.visible && !s.cur && !s.queue.length, 'zweites Werfen: keine Karte mehr');

// --- Pause und Laptop: Karte wartet ---
await E(() => __cc.ui.openPause()); await fire('rack'); await W(900);
s = await st(); ok(!s.visible && (s.cur === 'rack' || s.queue.includes('rack')), 'Pause: Karte bleibt verborgen und wartet');
await play(); ok(await waitCard('rack'), 'weiter → Karte erscheint');
await clear(); await W(800);
await E(() => __cc.ui.openLaptop()); await W(900);
s = await st(); ok(s.queue.includes('laptop') && !s.visible, 'Laptop offen: Hinweis „Büro-PC“ wartet (nicht über dem Laptop) ' + JSON.stringify(s));
await E(() => __cc.ui.closeLaptop()); ok(await waitCard('laptop'), 'Laptop zu → Karte „Büro-PC“');
await snap('de-2-laptop');
await clear();
// passende Aktion schließt vorzeitig (nach mindestens 3 s)
await fire('handTruck'); ok(await waitCard('handTruck'), 'Sackkarre-Hinweis');
await E(() => __cc.events('cartLoad', {})); await W(1200); s = await st(); ok(s.cur === 'handTruck', 'passende Aktion: Karte bleibt mindestens 3 s');
await W(2600); s = await st(); ok(!s.cur, 'passende Aktion: danach geschlossen (vor Ablauf der vollen Zeit)');
await clear();

// --- Ereignisse → Hinweise (Auswahl) ---
const evs = [['levelUp', 'levelUp', { level: 2 }], ['raidStart', 'raid', { fine: 500 }], ['forkliftIn', 'forklift'], ['wcPut', 'woodcrate', { k: 'w' }], ['tripEvent', 'robbery', { kind: 'robbery' }], ['padFull', 'padFull', { n: 4 }], ['secret', 'moneyButton', { n: 1 }], ['vehicleGrab', 'palletJack', { kind: 'jack' }]];
await E(ids => { for (const id of ids) __cc.hints.set.delete(id); }, evs.map(e => e[1]));   // im laufenden Spiel evtl. schon echt ausgelöst (z. B. Abladefläche voll)
for (const [k, [ev, id, d]] of evs.entries()) {
  await E(([e, x]) => __cc.events(e, x), [ev, d || {}]);
  if (k === 0) for (let i = 0; i < 60 && !(await st()).cur; i++) await W(50);   // erste Karte erscheint im nächsten Bild (unter Last etwas später), dann füllt sich die Schlange
}
s = await st(); ok(s.cur === 'levelUp' && evs.slice(1, 6).every(([, id]) => s.queue.includes(id)) && s.queue.length === 5 && !s.queue.includes('palletJack'), `8 Ereignisse → eine Karte + Schlange (max. 5 gleichzeitig): ${s.cur} | ${s.queue.join(',')}`);
await E(() => __cc.hints.drop());

// --- Speichern/Laden: gesehen bleibt gesehen ---
await E(() => { __cc.save('3'); __cc.load('3'); __cc.ui.play(); __cc.pause(false); }); await W(400);
s = await st(); ok(['pick', 'throw', 'rack', 'laptop', 'handTruck', 'levelUp'].every(x => s.seen.includes(x)), 'nach dem Laden: Gesehen-Liste aus dem Spielstand ' + s.seen.join(','));
await fire('throw'); await fire('levelUp'); await W(1000); s = await st(); ok(!s.visible && !s.cur, 'nach dem Laden: Gesehenes erscheint nicht erneut');
ok(await E(() => JSON.parse(localStorage.getItem('crate.save.3')).mods.firsttime.seen.includes('pick')), 'Spielstand: mods.firsttime.seen (Namen)');

// --- „aus“ unterdrückt (per Klick im Optionsmenü) ---
const settingsPage = async () => { await E(() => { __cc.ui.openPause(); __cc.ui.setPage('settings'); }); await W(300); };
await settingsPage();
ok(await E(() => !!document.querySelector('[data-ft="off"]') && !!document.querySelector('[data-ft="reset"]')), 'Optionsmenü: Schalter Hinweise an/aus + Zurücksetzen');
await E(() => document.querySelector('[data-ft="reset"]').scrollIntoView({ block: 'center' })); await snap('de-3-settings');
await page.click('[data-ft="off"]'); await W(200);
ok(await E(() => __cc.settings.hints === false && JSON.parse(localStorage.getItem('crate.settings')).hints === false), 'Klick „Aus“: settings.hints = false (gespeichert)');
await play(); await fire('safe'); await W(1000); s = await st(); ok(!s.visible && !s.cur && !s.seen.includes('safe'), 'Hinweise aus: keine Karte, nicht als gesehen markiert');
await settingsPage(); await page.click('[data-ft="on"]'); await W(100); ok(await E(() => __cc.settings.hints === true), 'Klick „An“');
// --- zurücksetzen ---
await page.click('[data-ft="reset"]'); await W(200);
s = await st(); ok(!s.seen.length, 'Klick „Hinweise zurücksetzen“: Liste leer');
await play(); await fire('throw'); ok(await waitCard('throw'), 'nach dem Zurücksetzen: „Geworfen“ erscheint wieder');
await clear();

// --- alter Stand ohne Liste ---
await E(() => { const A = __cc; A.save('3'); const d = JSON.parse(localStorage.getItem('crate.save.3')); delete d.mods.firsttime; d.eco.stats.delivered = 3; localStorage.setItem('crate.save.3', JSON.stringify(d)); A.load('3'); A.ui.play(); A.pause(false); });
s = await st(); ok(['pick', 'kit', 'seal', 'laptop'].every(x => s.seen.includes(x)) && !s.seen.includes('forklift'), 'alter Stand mit Lieferungen: Grundlagen gelten als gesehen, Neues nicht');
await E(() => { const A = __cc; const d = JSON.parse(localStorage.getItem('crate.save.3')); delete d.mods.firsttime; d.eco.stats.delivered = 0; localStorage.setItem('crate.save.3', JSON.stringify(d)); A.load('3'); A.ui.play(); A.pause(false); });
s = await st(); ok(!s.seen.length, 'alter Stand ohne Lieferung: alles neu');

// --- geführtes Tutorial: keine Dopplung, keine Überlappung ---
await E(() => { const A = __cc; A.newGame(); A.ui.play(); A.pause(false); }); await W(400);
const tut0 = await E(() => ({ on: __cc.ui.tut.active(), id: __cc.ui.tut.id() }));
ok(tut0.on && tut0.id === 'pc', 'neues Spiel: Tutorial aktiv (Schritt pc)');
await fire('kit'); await W(900); s = await st();
ok(!s.visible && !s.cur && !s.seen.includes('kit'), 'Tutorial erklärt „kit“ erst später: keine Karte, nicht gesehen');
await E(() => { const A = __cc; A.eco.S.tut = 4; }); await fire('kit'); await W(900); s = await st();
ok(!s.visible && !s.cur && s.seen.includes('kit'), 'Tutorial-Schritt „kit“ aktiv: keine Dopplung, gilt als gesehen');
await fire('throw'); ok(await waitCard('throw'), 'anderes Thema im Tutorial: Karte erscheint');
const ov = await E(() => { const a = document.querySelector('#ft').getBoundingClientRect(), b = document.querySelector('.h-obj').getBoundingClientRect(), h = document.querySelector('.h-hand').getBoundingClientRect(), side = document.querySelector('.h-side').getBoundingClientRect();
  const hit = (x, y) => !(x.right <= y.left || y.right <= x.left || x.bottom <= y.top || y.bottom <= x.top); return { obj: hit(a, b), hand: hit(a, h), side: side.width ? hit(a, side) : false, objShown: !document.querySelector('.h-obj').hidden }; });
ok(ov.objShown && !ov.obj && !ov.hand && !ov.side, 'Hinweiskarte überdeckt weder Tutorial-Karte noch Hand-Anzeige noch Seitenliste ' + JSON.stringify(ov));
await snap('de-4-tutorial');
await clear();
// PC-Führung deckt „Büro-PC“ ab
await E(() => __cc.ui.openLaptop()); await W(600); await E(() => __cc.ui.closeLaptop()); await W(900);
s = await st(); ok(!s.visible && s.seen.includes('laptop'), 'Laptop im Tutorial (PC-Führung läuft): kein extra Hinweis');

// --- Koop: Gast-Liste in localStorage, Host leitet Gast-Aktionen weiter ---
const coop = await E(() => {
  const A = __cc, C = A.coop, H = A.hints, role = C.role, send = C._send, players = C.players, sent = [];
  localStorage.removeItem('crate.hints.' + String(A.settings.coopName).trim().toLowerCase());
  try {
    C.role = 'host'; C._send = (id, m) => sent.push([id, m]); C.players = new Map([[5, { id: 5, name: 'Gast' }]]);
    A.remoteActor = C.players.get(5); const r1 = H.fire('forklift'); const r2 = H.fire('forklift'); A.remoteActor = null;
    const hostQueued = H.state().queue.includes('forklift') || H.state().cur === 'forklift';
    H.fire('levelUp'); H.drop(); H.seenSave.delete('levelUp');
    C.role = 'guest'; H.guestSet = null; const g1 = H.fire('forklift'); const q = H.state().queue.slice(); H.drop();
    H.mark('forklift'); const stored = JSON.parse(localStorage.getItem('crate.hints.' + String(A.settings.coopName).trim().toLowerCase()) || '[]');
    const g2 = H.fire('forklift'); const hostSeen = H.seenSave.has('forklift');
    return { r1, r2, hostQueued, sent, g1, q, stored, g2, hostSeen };
  } finally { C.role = role; C._send = send; C.players = players; A.remoteActor = null; H.guestSet = null; H.drop(); }
});
ok(!coop.r1 && !coop.r2 && !coop.hostQueued && coop.sent.filter(([id, m]) => id === 5 && m.t === 'ft' && m.id === 'forklift').length === 1, 'Host: Gast-Aktion → Hinweis einmal an den Gast, nicht beim Host');
ok(coop.sent.some(([id, m]) => id === 5 && m.t === 'ft' && m.id === 'levelUp'), 'Host: Ereignis für alle (Ruf-Stufe) geht auch an Gäste');
ok(coop.g1 && coop.q.includes('forklift') && coop.stored.includes('forklift') && !coop.g2 && !coop.hostSeen, 'Gast: eigene Liste in localStorage (crate.hints.<Name>), unabhängig vom Spielstand des Hosts');

// --- Bilder DE/EN ---
await E(() => { const A = __cc; A.newGame(); A.ui.tut.skip(); A.ui.play(); A.pause(false); }); await W(500);
for (const lang of ['de', 'en']) {
  await E(l => { __cc.setLang(l); __cc.ui.relabel(); __cc.hints.reset(); }, lang); await W(300);
  for (const [id, v] of [['kit'], ['forklift'], ['raid'], ['bigDelivery', { mode: 'truck' }]]) {
    await fire(id, v); ok(await waitCard(id), `${lang}: Karte ${id}`); await W(450);
    const txt = await E(() => document.querySelector('#ft .ft-t').textContent + ' | ' + document.querySelector('#ft .ft-x').textContent);
    ok(!/\bftx?\./.test(txt) && !/\[[A-Z]+\]/.test(txt), `${lang}: ${txt}`);
    await snap(`${lang}-card-${id}`); await clear(); await W(500);
  }
}
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'FIRSTTIME FAIL' : 'FIRSTTIME OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
