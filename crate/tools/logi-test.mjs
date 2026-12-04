// Logistik-Hilfen (logistics.js): Fachleuchten (Auftrag/Rohware/leer), Füllstand, Lager-Reiter (Suche, Zeigen, Mindestbestand),
// Wegweiser beim Tragen, Bau-Tafel + Fehlendes in den Warenkorb, Ausbau „Direkt in die Kiste“, Lieferschein, Lkw-Ladeplan.
//   node crate/tools/logi-test.mjs [ausgabeordner]   → Bilder, endet mit LOGI OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-logi'); fs.mkdirSync(out, { recursive: true });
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
// Blick von p (Augenhöhe) auf q
const look = (p, q) => E(([p, q]) => { const P = __cc.player, y = P.pos.y, eye = __cc.camera.getWorldPosition(P.pos.clone()).y - y; P.spawn(P.pos.clone().set(p[0], y, p[2])); const dx = q[0] - p[0], dz = q[2] - p[2], dy = q[1] - (y + eye);
  P.yaw = Math.atan2(-dx, -dz); P.pitch = Math.atan2(dy, Math.hypot(dx, dz)); }, [p, q]);

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => document.fonts.ready);
await E(() => { const A = __cc; A.settings.intro = false; A.settings.hints = false; A.newGame(); A.tut?.skip?.(); A.ui.play(); A.pause(false); A.hallEvents && (A.hallEvents.auto = false); });
await W(600);

// ---------- Auftrag annehmen, Ware ins Regal ----------
let s = await E(() => {
  const A = __cc, eco = A.eco; eco.S.money = 200000; eco.S.xp = 1e6;
  const off = eco.offers().find(o => o.lines.some(l => l.key.startsWith('w:') && l.mods?.length)) || eco.offers()[0];
  const r = A.acceptOffer(off.id); const c = r.contract, l = c.lines.find(x => x.key.startsWith('w:')) || c.lines[0];
  const Z = A.zones, sl = Z.slots().filter(x => x.kind === 'rack');
  const it = A.items.create(l.key, l.mods || []); const okP = Z.placeInto(sl[0].id, it);
  Z.labelSlot(sl[3].id, 'a:a9');   // Etikett ohne Ware → rot
  window.__T = { cid: c.id, line: l, slot0: sl[0].id, slot3: sl[3].id, slot5: sl[5].id };
  return { ok: r.ok, okP, line: l, n: sl.length };
});
ok(s.ok && s.okP, 'Auftrag angenommen, Auftragsware im Regal ' + JSON.stringify(s.line));
await page.waitForFunction(() => __cc.logi.state.get(__T.slot0) === 'pick', null, { timeout: 8000 }).catch(() => {}); await W(300);   // Abtastung alle 0,5 s Spielzeit (unter Last langsamer)
s = await E(() => { const L = __cc.logi, T = __T; return { a: L.state.get(T.slot0), b: L.state.get(T.slot3), bar: L.bars.get(T.slot0)?.visible, col: L.bars.get(T.slot0)?.material.color.getHexString() }; });
ok(s.a === 'pick' && s.bar, 'Pick-to-Light: Fach mit Auftragsware leuchtet grün ' + JSON.stringify(s));
ok(s.b === 'empty', 'Etikett ohne Ware: Fach rot');
s = await E(() => { const Z = __cc.zones, sl = Z.slot(__T.slot0); return Z.fillInfo(sl); });
ok(s && s.n === 1 && s.room > 0, 'Füllstand: 1 Stück, Platz für ' + s?.room + ' weitere');
s = await E(() => __cc.logi.slotName(__cc.zones.slot(__T.slot0)));
ok(/Regal \d+ · Ebene \d+ · Fach \d+|Rack \d+ · level \d+ · bay \d+/.test(s), 'Fachname lesbar: ' + s);
await E(() => { const sl = __cc.zones.slot(__T.slot0), p = sl.p.clone().addScaledVector(sl.front, 2.6); window.__look = [[p.x, 0, p.z], [sl.p.x, sl.p.y + .2, sl.p.z]]; });
await look(...await E(() => __look)); await W(700); await snap('01-pick-to-light');

// ---------- Lieferschein an der Kiste ----------
s = await E(() => { const A = __cc, C = A.cases.ofContract(__T.cid), S = A.logi.sheets.get(C.id), v = A.logi.sheetView(C); return { has: !!S, lines: v.lines, id: v.id }; });
ok(s.has && s.lines.length && s.lines.some(l => l.w), 'Lieferschein an der Kiste: Zeilen mit Fach ' + JSON.stringify(s.lines[0]));
await E(() => { const C = __cc.cases.ofContract(__T.cid), p = C.obj.position, f = __cc.player.pos.clone().set(0, 0, 1).applyQuaternion(C.obj.quaternion); window.__look = [[p.x + f.x * 1.5, 0, p.z + f.z * 1.5], [p.x, .75, p.z]]; }).catch(() => {});
const lk = await E(() => window.__look); if (lk) { await look(...lk); await W(700); await snap('02-lieferschein'); }

// ---------- Lager-Reiter ----------
await E(() => { __cc.ui.openLaptop(); __cc.ui.tab = 'stock'; __cc.ui.renderLaptop(); });
await W(500);
s = await E(() => ({ mode: __cc.ui.mode, rows: document.querySelectorAll('#laptop .st-tbl tbody tr').length, tab: !!document.querySelector('[data-tab="stock"]'), empty: document.querySelector('#laptop .st-kpi.bad b')?.textContent, want: String(__cc.zones.slots().filter(x => x.label && !__cc.zones.itemsIn(x).length).length) }));
ok(s.tab && s.rows >= 2, 'Lager-Reiter: Tabelle mit ' + s.rows + ' Zeilen');
ok(s.empty === s.want, 'Lager-Reiter: Fächer mit Etikett, aber leer = ' + s.want);
await snap('03-lager-reiter');
await page.fill('#stQ', 'zzzz'); await W(200);
ok(await E(() => /Nichts|Nothing/.test(document.querySelector('#laptop .st-list').textContent)), 'Suche ohne Treffer');
await page.fill('#stQ', ''); await W(200);
await E(() => document.querySelector('#laptop [data-act="logiFind"]')?.click()); await W(300);
s = await E(() => ({ find: __cc.logi.find?.k }));
ok(!!s.find, 'Zeigen: Ware wird gesucht ' + s.find);
// Mindestbestand (braucht Software)
await E(() => __cc.buyUpgrade('sw_reorder')); await W(100);
await E(() => { __cc.ui.renderLaptop(); document.querySelector('#laptop [data-act="logiMin"][data-n="1"]')?.click(); }); await W(300);
s = await E(() => { const b = document.querySelector('#laptop [data-act="logiMin"][data-n="1"]'); return { k: b?.dataset.k, v: __cc.eco.rules().reorder[b?.dataset.k] }; });
ok(s.v === 1, 'Mindestbestand per + gesetzt: ' + JSON.stringify(s));
await E(() => { __cc.ui.play(); __cc.pause(false); }); await W(300);

// ---------- Wegweiser ----------
await E(() => { const sl = __cc.zones.slot(__T.slot0); window.__look = [[sl.p.x + 6, 0, sl.p.z + 8], [sl.p.x, 1.4, sl.p.z]]; });
await look(...await E(() => __look)); await W(600);
s = await E(() => ({ t: __cc.logi.target?.why, hud: !document.querySelector('#hud .h-dir').hidden, txt: document.querySelector('#hud .h-dir').textContent, mk: __cc.logi.marker.visible }));
ok(s.t === 'find' && s.hud && s.mk, 'Gesuchte Ware: Pfeil im HUD + Markierung ' + s.txt);
await snap('04-wegweiser');
await E(() => { __cc.logi.find = null; const A = __cc, Z = A.zones; Z.labelSlot(__T.slot5, 'a:a9'); const it = A.items.create('a:a9'); A.interact.take(it, true); }); await W(700);
s = await E(() => ({ t: __cc.logi.target?.why, id: __cc.logi.target?.id, hand: __cc.interact.handKind()?.key, lab: __cc.zones.slots().filter(x => x.label).map(x => x.id + '=' + x.label) }));
ok(s.t === 'sort', 'Ware mit Etikett-Fach in der Hand: Wegweiser zum Fach ' + JSON.stringify(s));
await E(() => { const ia = __cc.interact; for (const it of ia.allHand()) __cc.items.remove(it); ia._hand.length = 0; });

// ---------- Bau-Tafel + Fehlendes ----------
await W(800);
s = await E(() => { const L = __cc.logi, v = L.benchView(__cc.stations.benches[0], 0); return { boards: L.boards.length, v, sf: L.shortfall(true) }; });
ok(s.boards >= 1 && s.v.title, 'Bau-Tafel über der Werkbank');
const nNeed = Object.values(s.sf).reduce((a, b) => a + b, 0);
s = await E(() => { const ui = __cc.ui; ui.cart = {}; const n = __cc.logi.toCart(); return { n, cart: ui.cart }; });
ok(nNeed === 0 ? s.n === 0 : s.n === nNeed && Object.keys(s.cart).length > 0, 'Fehlendes in den Warenkorb: ' + JSON.stringify(s.cart));
await E(() => { const b = __cc.stations.benches[0].st.obj, p = b.localToWorld(__cc.player.pos.clone().set(0, 0, 1.6)), q = b.localToWorld(__cc.player.pos.clone().set(0, 1.75, -.38)); window.__look = [[p.x, 0, p.z], [q.x, q.y, q.z]]; }).catch(() => {});
const lb = await E(() => window.__look); await look(...lb); await W(900);
s = await E(() => { const ia = __cc.interact, L = __cc.logi; ia.aim?.(); const bp = L.boards[0]?.mesh.getWorldPosition(__cc.player.pos.clone()); return { hit: !!L._boardAt(ia), p: ia.prompt?.()?.title, pt: ia.target?.point && [ia.target.point.x, ia.target.point.y, ia.target.point.z].map(v => +v.toFixed(2)), bp: bp && [bp.x, bp.y, bp.z].map(v => +v.toFixed(2)), cam: [__cc.player.pos.x, __cc.player.pos.y, __cc.player.pos.z].map(v => +v.toFixed(2)) }; });
ok(s.hit, 'Blick auf die Tafel: E-Hinweis ' + JSON.stringify(s));
// Erstmals-Hinweise (im Test sonst aus) und Koop-Gast: E an der Tafel füllt den eigenen Warenkorb (coop._guestUse)
s = await E(() => { const A = __cc, H = A.hints, ia = A.interact; A.settings.hints = true; H.reset(); ia.prompt?.(); A.logi._scan();
  const q = [...H.queue.map(x => x.id), H.cur?.id].filter(Boolean); A.settings.hints = false; H.drop();
  A.ui.cart = {}; const g = A.coop._guestUse(ia); return { q, g, cart: Object.keys(A.ui.cart).length, need: Object.keys(A.logi.shortfall(true)).length }; });
ok(s.q.includes('logiBoard') && s.q.includes('logiLights'), 'Erstmals-Hinweise Bau-Tafel + Fachleuchten: ' + s.q.join(', '));
ok(s.g === true && s.cart === s.need, 'Koop-Gast: E an der Tafel → eigener Warenkorb ' + JSON.stringify(s));
await snap('05-bau-tafel');

// ---------- Direkt in die Kiste ----------
s = await E(() => {
  const A = __cc, T = __T, l = T.line; if (!l.key.startsWith('w:')) return { skip: 1 };
  const C = A.cases.ofContract(T.cid), before = A.cases.itemsIn(C).length;
  A.stations.finishKit(A.stations.benches[0], l.key.slice(2), null, l.mods || []); const noUp = A.cases.itemsIn(C).length;
  A.buyUpgrade('directpack'); A.stations.finishKit(A.stations.benches[0], l.key.slice(2), null, l.mods || []);
  return { before, noUp, after: A.cases.itemsIn(C).length, rem: A.cases.status(C).rem.reduce((s, x) => s + x.qty, 0) };
});
ok(s.skip || (s.noUp === s.before && s.after === s.before + 1), 'Direkt in die Kiste: ohne Ausbau Lochwand, mit Ausbau in der Kiste ' + JSON.stringify(s));

// ---------- Lkw-Ladeplan ----------
s = await E(() => { const A = __cc, T = A.stations.trucks[0]; if (!T?.obj) return { none: 1 }; const p = T.obj.localToWorld(A.player.pos.clone().set(-1.5, 0, 0)); A.player.spawn(A.player.pos.clone().set(p.x + 4, A.player.pos.y, p.z + 4)); return { st: A.eco.S.trucks[0]?.status }; });
await W(600);
s = await E(() => { const A = __cc, L = A.logi, G = L.ghosts[0] || []; return { st: A.eco.S.trucks[0]?.status, ghosts: G.filter(g => g.visible).length, cap: A.eco.truckCap(), tag: L.truckTags[0]?.sp.visible }; });
ok(s.st !== 'dock' || (s.ghosts === Math.min(s.cap, 4) && s.tag), 'Lkw-Ladeplan: freie Plätze markiert + Ladung angezeigt ' + JSON.stringify(s));
await E(() => { const A = __cc, T = A.stations.trucks[0]; const b = T.obj.localToWorld(A.player.pos.clone().set(-1.5, 1.2, 0)), p = T.obj.localToWorld(A.player.pos.clone().set(-4.6, 0, .4)); window.__look = [[p.x, 0, p.z], [b.x, b.y, b.z]]; });
await look(...await E(() => __look)); await W(700);
if (process.env.LOGI_DEBUG) console.log(JSON.stringify(await E(() => { const A = __cc, T = A.stations.trucks[0], G = A.logi.ghosts[0]; return { scale: T.obj.scale.toArray(), marks: Object.entries(T.marks).filter(([n]) => n.startsWith('bed_')).map(([n, m]) => n + ':' + m.p.toArray().map(v => v.toFixed(2))), g: G.map(g => ({ v: g.visible, y: g.userData.y, w: g.getWorldPosition(A.player.pos.clone()).toArray().map(v => +v.toFixed(2)), op: g.material.opacity.toFixed(2) })), cam: A.camera.getWorldPosition(A.player.pos.clone()).toArray().map(v => +v.toFixed(2)) }; })));
await snap('06-lkw-ladeplan');

// ---------- Handbuch › Lager ----------
s = await E(() => { const A = __cc, h = A.ui.manSection('storage'); return { has: h.includes(A.t('man.st.logi')) && h.includes(A.t('up.directpack')) && h.includes(A.t('up.sw_reorder')), bad: /undefined|\[object|NaN/.test(h), n: (h.match(/<li>/g) || []).length }; });
ok(s.has && !s.bad, 'Handbuch › Lager: Abschnitt Logistik-Hilfen ' + JSON.stringify(s));
// ---------- Sprache ----------
s = await E(() => { const A = __cc; A.settings.lang = 'en'; A.applySettings?.(); return { n: A.logi.slotName(A.zones.slot(__T.slot0)), b: A.t('logi.board', { n: 1 }) }; });
ok(/Rack/.test(s.n) && s.b === 'Workbench 1', 'Englisch: ' + s.n);
await E(() => { __cc.settings.lang = 'de'; __cc.applySettings?.(); });

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'LOGI FAIL' : 'LOGI OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
