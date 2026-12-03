// Türschalter der Labor-Geheimtür im headless Chromium (Leon 02.12.2026): Schalter in der Halle und im Gang (p_labswitch aus labkit.glb),
// Zielen + E (interact.use) öffnet/schließt, Hebel/Lampen folgen, Kollision (zu = Spieler kommt nicht durch, offen = frei),
// Personal-Durchgang hält die Tür kurz auf (Laufnetz führt auch bei geschlossener Tür durch), Koop-Zustand, Speichern/Laden (auch alte Stände).
//   node crate/tools/labdoor-test.mjs [ausgabeordner]   → endet mit LABDOOR OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-labdoor'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async name => { await W(300); await page.screenshot({ path: path.join(out, name + '.png') }); console.log('  📷 ' + path.join(out, name + '.png')); };
// Spieler vor einen Schalter stellen (Blick auf den Hebel), zielen; gibt Ziel + Hinweiszeile zurück
const aimAt = side => E(side => {
  const A = __cc, S = A.lab.sw.find(s => s.side === side), P = A.player, V = A.camera.position.constructor;
  const f = new V(0, 0, 1).applyQuaternion(S.obj.quaternion), p = S.obj.position.clone().addScaledVector(f, 1.05).setY(0);
  P.spawn(p, Math.atan2(f.x, f.z)); P.pitch = Math.atan2(S.obj.position.y + .165 - 1.62, 1.05); P.sync(0); A.interact.aim();
  const o = A.interact.target?.owner, pr = A.interact.prompt();
  return { type: o?.type || null, side: o?.side || null, title: pr.title, sub: pr.sub, keys: pr.keys.map(k => k.join(' ')).join(', ') };
}, side);
const st = () => E(() => __cc.lab.state());

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { __cc.newGame(); __cc.ui.play?.(); __cc.ui.tut?.skip?.(); __cc.pause(false); __cc.eco.S.money = 2e6; __cc.eco.S.xp = 20000; });
ok(await E(() => __cc.lab.sw.length === 2 && __cc.lab.sw.every(s => !s.obj.visible && !s.cols.some(c => c.isEnabled()))), 'ohne Labor: zwei Schalter angelegt, unsichtbar, ohne Kollision');
ok(await E(() => ['z_racks', 'hall2', 'z_lab'].every(id => __cc.buyUpgrade(id).ok)), 'Halle 2 + Laborraum gekauft');
await W(300);
let s = await st();
ok(s.switches.length === 2 && s.switches.every(x => x.vis && x.col && x.model), 'Schalter sichtbar, Kollision an, Modell p_labswitch: ' + JSON.stringify(s.switches.map(x => x.side)));
ok(!s.door && s.switches.every(x => x.red && !x.green && x.lever === 0), 'Tür zu: rote Lampe, Hebel unten');
// Schalter hängt an der Wand (Rückseite ≈ Wandfläche, nichts schwebt), nicht im Türblatt und nicht im Weg nav_lab_0 → nav_lab_1
const geo = await E(() => { const L = __cc.lab, S = __cc.world.spots, out = {};
  for (const sw of L.sw) { const box = new L.box.constructor().setFromObject(sw.obj); out[sw.side] = { min: box.min.toArray().map(v => +v.toFixed(3)), max: box.max.toArray().map(v => +v.toFixed(3)) }; }
  const db = new __cc.lab.box.constructor().setFromObject(L.door.obj); out.door = { min: db.min.toArray().map(v => +v.toFixed(3)), max: db.max.toArray().map(v => +v.toFixed(3)) };
  out.navZ = S.nav_lab_0.p.z; return out; });
ok(Math.abs(geo.h.min[0] - -36.3) < .01 && Math.abs(geo.g.max[0] - -36.76) < .01, `Rückseiten an den Wandflächen (Halle x ${geo.h.min[0]}, Gang x ${geo.g.max[0]})`);
ok(geo.h.max[2] < geo.door.min[2] - .05 && geo.g.max[2] < geo.door.min[2] - .05, `Schalter neben dem Türblatt (Schalter z ≤ ${Math.max(geo.h.max[2], geo.g.max[2])}, Tür ab z ${geo.door.min[2]})`);
ok(geo.h.min[1] > .9 && geo.h.max[1] < 2, `Höhe ${geo.h.min[1]}…${geo.h.max[1]} m`);

// ---------- Halle: zielen + E ----------
let a = await aimAt('h');
ok(a.type === 'labswitch' && a.side === 'h', 'Halle: Fadenkreuz auf dem Schalter: ' + JSON.stringify(a));
ok(/Lab door switch|Türschalter/.test(a.title) && /Open|Öffnen/.test(a.keys), 'Hinweiszeile: ' + a.title + ' · ' + a.sub + ' · ' + a.keys);
await shot('01-halle-zu');
// zu: Spieler läuft gegen die Tür und kommt nicht durch
const walk = () => E(async () => {
  const A = __cc, S = A.world.spots, sleep = ms => new Promise(r => setTimeout(r, ms)), V = A.camera.position.constructor, p0 = S.nav_lab_0.p, p1 = S.nav_lab_1.p;
  A.player.spawn(new V(p0.x + 1.2, 0, p0.z), 0); await sleep(250);
  const t0 = performance.now(); while (performance.now() - t0 < 3500) { const p = A.player.pos, dx = p1.x - p.x, dz = p1.z - p.z; if (Math.hypot(dx, dz) < .35) break; A.player.yaw = Math.atan2(-dx, -dz); A.player.keys.KeyW = true; await sleep(40); }
  A.player.keys.KeyW = false; await sleep(150); return +A.player.pos.x.toFixed(2);
});
let x = await walk();
ok(x > -36.2, 'Tür zu: Spieler bleibt in der Halle (x ' + x + ')');
// E am Schalter
a = await aimAt('h');
await E(() => { window.__lv = []; __cc.interact.use(); const t0 = __cc.time; const f = () => { __lv.push([+(__cc.time - t0).toFixed(2), __cc.lab.door.sw, __cc.lab.door.a]); if (__lv.length < 90) requestAnimationFrame(f); }; f(); });
await W(1800);
const lv = await E(() => __lv);
s = await st();
ok(s.door && s.doorA > .95, `E öffnet die Tür (a ${s.doorA})`);
ok(s.switches.every(x => x.green && !x.red && x.lever === 1), 'Hebel oben, grüne Lampe');
const mid = lv.filter(v => v[2] > .05 && v[2] < .95).length, jumps = lv.slice(1).filter((v, i) => Math.abs(v[2] - lv[i][2]) > .25).length;
ok(mid >= 5 && !jumps, `Tür fährt weich auf (${mid} Zwischenbilder, ${jumps} Sprünge)`);
ok(await E(() => __cc.lab.door.cols.every(c => !c.isEnabled())), 'offen: Türkollision aus');
await E(() => { const C = __cc.camera; __cc.pause(true); C.position.set(-33.4, 1.75, -.4); C.lookAt(-36.3, 1.1, -1.4); }); await shot('02-halle-offen'); await E(() => __cc.pause(false));
x = await walk();
ok(x < -37, 'offen: Spieler läuft durch die Öffnung in den Gang (x ' + x + ')');

// ---------- Gang: zielen + E schließt ----------
a = await aimAt('g');
ok(a.type === 'labswitch' && a.side === 'g' && /Close|Schließen/.test(a.keys), 'Gang: Schalter erreichbar: ' + JSON.stringify(a));
await shot('03-gang-offen');
await E(() => __cc.interact.use());
await W(150);
s = await st();
ok(!s.door && s.switches.every(x => x.lever < 1), 'E im Gang schließt (Hebel geht runter)');
await W(1600);
s = await st();
ok(s.doorA < .03 && s.switches.every(x => x.red && !x.green && x.lever === 0), `Tür zu (a ${s.doorA}), rote Lampe`);
ok(await E(() => __cc.lab.door.cols.every(c => c.isEnabled())), 'zu: Türkollision wieder an');
await shot('04-gang-zu');
// direkt an der Tür (wie bisher) geht es weiter
ok(await E(() => { __cc.lab.setDoor(true); return __cc.lab.door.open; }) && await E(() => { __cc.lab.setDoor(false); return !__cc.lab.door.open; }), 'Geheimtür selbst (E an der Tür) schaltet weiter');
await W(1500);

// ---------- Personal: Laufnetz führt durch, Durchgang hält die Tür auf ----------
const nv = await E(() => { const A = __cc, nav = A.staff.nav, V = A.camera.position.constructor, c = A.lab.inner.getCenter(new V()).setY(0), h = A.world.spots.nav_h2_4.p.clone().setY(0); nav.build(); const p = nav.path(c, h); return { n: p?.length || 0, cross: !!p && p.some(q => q.x > -36.3) }; });
ok(nv.n > 0 && nv.cross, 'Laufnetz Labor → Halle 2 auch bei geschlossener Tür (' + nv.n + ' Punkte)');
const hold = await E(async () => {
  const A = __cc, L = A.lab, V = A.camera.position.constructor, sleep = ms => new Promise(r => setTimeout(r, ms)), S = A.world.spots;
  const fake = { pos: S.nav_lab_1.p.clone().setY(0).add(new V(-1.6, 0, 0)), path: null, pi: 0 }, figs = L._figs.bind(L); L._figs = () => [...figs(), fake];
  const log = [];
  fake.path = A.staff.nav.path(fake.pos, S.nav_h2_4.p) || [];
  for (let i = 0; i < 70; i++) {   // Figur läuft mit 2,6 m/s den Weg entlang
    const tg = fake.path[fake.pi]; if (tg) { const d = tg.clone().setY(0).sub(fake.pos); const st = Math.min(d.length(), 2.6 * .05); if (d.length() < .05) fake.pi++; else fake.pos.addScaledVector(d.normalize(), st); }
    log.push({ x: +fake.pos.x.toFixed(2), a: +L.door.a.toFixed(2), h: L.door.hold, col: L.door.cols[0].isEnabled() });
    await sleep(50);
  }
  await sleep(2500); log.push({ x: +fake.pos.x.toFixed(2), a: +L.door.a.toFixed(2), h: L.door.hold, col: L.door.cols[0].isEnabled() });
  L._figs = figs; return log;
});
const inDoor = hold.filter(v => v.x < -36.2 && v.x > -36.9), last = hold[hold.length - 1];
ok(inDoor.length && inDoor.every(v => v.a > .6 && !v.col), `Figur im Durchgang: Tür offen (a ≥ ${Math.min(...inDoor.map(v => v.a))}), keine Kollision`);
ok(last.x > -35.5 && !last.h && last.a < .03 && last.col && !(await st()).door, 'danach schließt sie wieder (Schalter bleibt auf zu)');

// ---------- Koop: Zustand wandert mit ----------
const co = await E(() => { const L = __cc.lab; L.setDoor(true); const s1 = L.coopState(); L.setDoor(false); L.coopApply(s1); const r1 = L.door.open; const s2 = L.coopState(); L.coopApply({ ...s2, d: 0, h: 1 }); const r2 = L.door.hold; L.coopApply({ ...s2, d: 0, h: 0 }); return { d: s1.d, r1, r2, r3: L.door.open, h3: L.door.hold }; });
ok(co.d === 1 && co.r1 && co.r2 && !co.r3 && !co.h3, 'Koop: Tür (d) und Durchgang (h) werden übernommen ' + JSON.stringify(co));

// ---------- Speichern / Laden ----------
await W(1500);
const sv = await E(() => {
  const A = __cc, L = A.lab, out = {};
  L.toggleSwitch(); A.save('5'); A.load('5'); out.open = { door: L.door.open, a: L.door.a, sw: L.door.sw, green: L.sw.every(s => s.parts.lamp_g.visible), col: L.door.cols.every(c => !c.isEnabled()), vis: L.sw.every(s => s.obj.visible) };
  L.toggleSwitch(); A.save('5'); A.load('5'); out.closed = { door: L.door.open, sw: L.door.sw, red: L.sw.every(s => s.parts.lamp_r.visible), col: L.door.cols.every(c => c.isEnabled()) };
  // alter Stand (vor dem Schalter): Labor-Daten im alten Format mit offener Tür / ganz ohne Labor-Daten
  const raw = JSON.parse(localStorage.getItem('crate.save.5')); raw.mods.lab = { v: 1, door: true, qual: {}, st: [] }; localStorage.setItem('crate.save.5', JSON.stringify(raw));
  A.load('5'); out.old = { door: L.door.open, sw: L.door.sw, vis: L.sw.every(s => s.obj.visible) };
  delete raw.mods.lab; localStorage.setItem('crate.save.5', JSON.stringify(raw)); A.load('5'); out.none = { door: L.door.open, sw: L.door.sw, vis: L.sw.every(s => s.obj.visible) };
  return out;
});
ok(sv.open.door && sv.open.a === 1 && sv.open.sw === 1 && sv.open.green && sv.open.col && sv.open.vis, 'Laden: offen bleibt offen (Hebel oben, grün, keine Kollision) ' + JSON.stringify(sv.open));
ok(!sv.closed.door && sv.closed.sw === 0 && sv.closed.red && sv.closed.col, 'Laden: zu bleibt zu ' + JSON.stringify(sv.closed));
ok(sv.old.door && sv.old.sw === 1 && sv.old.vis && !sv.none.door && sv.none.sw === 0 && sv.none.vis, 'alte Stände laden (ohne/mit Labor-Daten) ' + JSON.stringify([sv.old, sv.none]));
await E(() => { const C = __cc.camera; __cc.pause(true); C.position.set(-35.0, 1.55, -2.35); C.lookAt(-36.3, 1.15, -1.75); }); await shot('05-nach-laden');

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'LABDOOR FAIL' : 'LABDOOR OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
