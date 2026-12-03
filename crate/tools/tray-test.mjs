// Teilesatz-Tabletts an der Werkbank (Leon 02.12.2026) im headless Chromium, Bedienung über die echten Interaktions-Funktionen:
//  Tablett RMB → klappt auf der Platte auf, weitere → Fächer 1–4, Aufsatz → Mod-Schale, E halten → Teile fliegen in den Schraubstock,
//  Aufsatz wird angebaut, Waffe hängt an der Lochwand, leeres Tablett → Leergut, nächstes Tablett rückt aus dem Fach nach,
//  LMB nimmt Leergut/Fach-Tablett/offenes Tablett, Speichern/Laden, alte Stände mit losen Teilen → Tabletts. Bilder.
//   node crate/tools/tray-test.mjs [ausgabeordner]   → endet mit TRAY OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-tray'); fs.mkdirSync(out, { recursive: true });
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

const view = await E(() => { const b = __cc.stations.benches[0], st = b.st.obj, f = new st.position.constructor(0, 0, 1).applyQuaternion(st.quaternion), p = st.position;
  return { eye: [p.x + f.x * 1.25, 1.75, p.z + f.z * 1.25], at: [p.x - f.x * .1, .95, p.z - f.z * .1], eyeLow: [p.x + f.x * 1.5, .75, p.z + f.z * 1.5], atLow: [p.x, .35, p.z] }; });

// ---------- 1. Tablett auf die Platte, zwei in die Fächer, Aufsatz in die Schale ----------
const r1 = await E(() => {
  const S = __cc.stations, b = S.benches[0], ia = __cc.interact, T = window.__T, p = __cc.world.markWorld(b.st, 'm_vise').p;
  ia.hand = []; T.give('k:kestrel'); T.aimAt(b.st, p); ia.secondary();
  const cur = b.cur?.wid, hand0 = ia.hand.length;
  T.give('k:vexp9'); T.give('k:vexp9'); T.aimAt(b.st, p); ia.secondary();
  const mid = Object.keys(__cc.data?.MODS || {}).length ? null : null;
  return { cur, hand0, hand1: ia.hand.length, bays: b.bays.filter(Boolean).map(x => x.key + '@' + x.ref.i), bayN: S.bayCount(b), mtN: S.mtCount(b) };
});
ok(r1.cur === 'kestrel' && r1.hand0 === 0, `Tablett klappt auf der Platte auf (${r1.cur}), Hand leer`);
ok(r1.bays.length === 2 && r1.hand1 === 0 && r1.bayN === 4 && r1.mtN === 6, `2 Tabletts in den Fächern: ${r1.bays.join(', ')} (Fächer ${r1.bayN}, Mod-Mulden ${r1.mtN})`);
const mod = await E(async () => {
  const D = await import('./js/data.js'), S = __cc.stations, b = S.benches[0], ia = __cc.interact, T = window.__T, p = __cc.world.markWorld(b.st, 'm_vise').p;
  const mid = Object.keys(D.MODS).find(m => D.fitsMod('kestrel', m)); T.give('m:' + mid); T.aimAt(b.st, p); ia.secondary();
  const other = Object.keys(D.MODS).find(m => !D.fitsMod('kestrel', m) && D.fitsMod('vexp9', m)); if (other) { T.give('m:' + other); T.aimAt(b.st, p); ia.secondary(); }
  return { mid, other, mt: b.mt.filter(Boolean).map(x => x.key), hand: ia.hand.length };
});
ok(mod.mt.length === (mod.other ? 2 : 1) && mod.hand === 0, `Aufsätze in der Mod-Schale: ${mod.mt.join(', ')}`);
await W(1200);
await shot('01-tray-open', view.eye, view.at);
await shot('02-bays', view.eyeLow, view.atLow);
await E(() => __cc.pause(false));
const pr = await E(() => { const S = __cc.stations, b = S.benches[0]; window.__T.aimAt(b.st, __cc.world.markWorld(b.st, 'm_vise').p); return __cc.interact.prompt(); });
ok(pr.keys.some(k => k[0] === 'E') && /Kestrel/i.test(pr.sub), `Hinweis: ${pr.sub} · ${pr.keys.map(k => k.join(' ')).join(' | ')}`);

// ---------- 2. E halten → bauen, Aufsatz dran, Waffe an der Lochwand, Leergut, nächstes Tablett ----------
await E(() => { const b = __cc.stations.benches[0]; window.__T.aimAt(b.st, __cc.world.markWorld(b.st, 'm_vise').p); __cc.interact.eHeld = true; });
await W(500);
const mid1 = await E(() => { const b = __cc.stations.benches[0]; return { asm: !!b.asm, step: b.asm?.step, n: b.asm?.list.length }; });
ok(mid1.asm, `Montage läuft beim Halten (${mid1.step} / ${mid1.n})`);
await shot('03-assembling', view.eye, view.at); await E(() => __cc.pause(false));
await E(() => { __cc.interact.eHeld = false; }); await W(700);
const stalled = await E(() => { const b = __cc.stations.benches[0]; return b.asm?.step; });
await W(700);
const stalled2 = await E(() => { const b = __cc.stations.benches[0]; return b.asm?.step; });
ok(stalled === stalled2, `Loslassen hält die Montage an (${stalled} → ${stalled2})`);
await E(() => { const b = __cc.stations.benches[0]; window.__T.aimAt(b.st, __cc.world.markWorld(b.st, 'm_vise').p); __cc.interact.eHeld = true; });
await until(() => __cc.stations.hung(__cc.stations.benches[0]).some(x => x.key === 'w:kestrel'), 20000, 'Kestrel hängt');
await E(() => { __cc.interact.eHeld = false; }); await W(1800);
const r2 = await E(() => { const S = __cc.stations, b = S.benches[0]; __cc.interact.eHeld = false;
  const w = S.hung(b).find(x => x.key === 'w:kestrel');
  return { mods: w?.mods || [], mt: b.mt.filter(Boolean).map(x => x.key), empty: b.empty.filter(Boolean).map(x => x.key + '@' + x.state), cur: b.cur?.wid, used: b.cur?.used, bays: b.bays.filter(Boolean).length }; });
ok(r2.mods.length === 1 && r2.mt.length === (mod.other ? 1 : 0), `Kestrel mit Aufsatz ${r2.mods.join(',')} an der Lochwand, Schale: ${r2.mt.join(', ') || 'leer'}`);
ok(r2.empty.length === 1 && r2.empty[0].startsWith('e:tray_long@bench'), `leeres Tablett liegt im Leergut: ${r2.empty.join(', ')}`);
ok(r2.cur === 'vexp9' && !r2.used && r2.bays === 1, `nächstes Tablett aus dem Fach aufgeklappt (${r2.cur}), noch ${r2.bays} im Fach`);
await shot('04-done', view.eye, view.at);
await shot('05-empties', view.eyeLow, view.atLow);
await E(() => __cc.pause(false));

// ---------- 3. Speichern/Laden ----------
const sv = await E(() => { const S = __cc.stations, b = S.benches[0]; const before = { cur: b.cur?.wid, bays: b.bays.filter(Boolean).length, mt: b.mt.filter(Boolean).length, empty: b.empty.filter(Boolean).length, money: __cc.eco.S.money };
  __cc.save('tt'); __cc.load('tt'); const c = __cc.stations.benches[0];
  return { before, after: { cur: c.cur?.wid, bays: c.bays.filter(Boolean).length, mt: c.mt.filter(Boolean).length, empty: c.empty.filter(Boolean).length } }; });
ok(JSON.stringify(sv.before.cur) === JSON.stringify(sv.after.cur) && sv.before.bays === sv.after.bays && sv.before.mt === sv.after.mt && sv.before.empty === sv.after.empty,
  `Speichern/Laden: ${JSON.stringify(sv.after)}`);

// ---------- 4. LMB: Leergut nehmen, offenes Tablett zuklappen und nehmen ----------
const r4 = await E(() => { const S = __cc.stations, b = S.benches[0], ia = __cc.interact, T = window.__T; ia.hand = [];
  const e = b.empty.find(Boolean); T.aimAt(e, e.pose.p); ia.primary(); const h1 = ia.hand.map(x => x.key);
  ia.hand = []; T.aimAt(b.st, __cc.world.markWorld(b.st, 'm_vise').p); ia.primary(); const h2 = ia.hand.map(x => x.key);
  const bay = b.bays.find(Boolean); ia.hand = []; if (bay) { T.aimAt(bay, bay.pose.p); ia.primary(); }
  return { h1, h2, h3: ia.hand.map(x => x.key), cur: b.cur, empty: b.empty.filter(Boolean).length, bays: b.bays.filter(Boolean).length }; });
ok(r4.h1[0] === 'e:tray_long' && r4.empty === 0, `LMB nimmt Leergut (${r4.h1})`);
ok(r4.h2[0] === 'k:vexp9' && !r4.cur, `LMB klappt das offene Tablett zu und nimmt es (${r4.h2})`);
ok(r4.h3[0] === 'k:vexp9' && r4.bays === 0, `LMB nimmt ein Tablett aus dem Fach (${r4.h3})`);

// ---------- 5. Lieferung: ein Bausatz kommt als ein Tablett, alte lose Teile werden zu Tabletts ----------
const r5 = await E(async () => { const St = await import('./js/stations.js'), D = await import('./js/data.js');
  const q = St.expandKit({ key: 'k:kestrel', mods: [] }); const parts = D.partsOf('kestrel').map(pt => ({ key: D.partKey('kestrel', pt), mods: [] }));
  const packed = St.packParts([...parts, parts[0], { key: 'a:a9', mods: [] }]);
  const I = __cc.items, at = __cc.world.markWorld(__cc.stations.benches[0].st, 'm_out').p; const ids = parts.map(x => { const it = I.create(x.key); I.free(it, at.clone().setY(2), it.pose.q); return it.id; });
  const n = __cc.stations.packLooseParts();
  return { q: q.map(x => x.key), packed: packed.map(x => x.key), n, gone: ids.every(id => !I.map.has(id)), kits: [...I.map.values()].filter(x => x.key === 'k:kestrel' && x.state === 'free').length }; });
ok(r5.q.length === 1 && r5.q[0] === 'k:kestrel', `Lieferung: Bausatz = ein Tablett (${r5.q})`);
ok(r5.packed.filter(k => k === 'k:kestrel').length === 1 && r5.packed.length === 3, `alter Schacht: lose Teile → ${r5.packed.join(', ')}`);
ok(r5.n === 1 && r5.gone && r5.kits >= 1, `alte lose Teile in der Halle → ${r5.n} Tablett`);

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'TRAY FAIL' : 'TRAY OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
