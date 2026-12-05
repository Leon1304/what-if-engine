// Grundstück Süd, Garage, Lounge, Wachhaus in 3D (estate.js, estate.glb) + Hallentür door_lot (halldoor.js):
// Sichtbarkeit/Kollision je Ausbau, Tor (abgeschlossen → automatisch), Garagen- und Glastüren, Spielautomat, Fernseher, Trophäen, alter Spielstand.
//   node crate/tools/estate-test.mjs [ausgabeordner]   → endet mit ESTATE OK

import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-estate'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(1, 4).join('\n')); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.money = 1e7; A.eco.S.xp = 30000; });
await W(400);
const st = () => E(() => __cc.estate.state());
// Spieler an eine Stelle (Boden), Blick yaw; danach Hinweiszeile
const at = (p, yaw = 0) => E(([p, yaw]) => { const A = __cc, V = A.camera.position.constructor; A.player.spawn(new V(p[0], 0, p[2]), yaw); A.player.pitch = 0; }, [p, yaw]);
const prompt = () => E(() => { const A = __cc; A.interact.aim(); const P = A.interact.prompt(); return { title: P.title, sub: P.sub, keys: P.keys.map(k => k[0] + ':' + k[1]) }; });
const tr = k => E(([k]) => __cc.t(k), [k]);
const waitFor = async (f, ms = 6000) => { const t0 = Date.now(); let r; while (Date.now() - t0 < ms) { r = await f(); if (r) return r; await W(100); } return r; };

// 0) Modell da?
let s = await st();
ok(s.ok, 'estate.glb geladen, Gruppen ' + Object.keys(s.groups).join(', '));
if (!s.ok) { console.log('ESTATE FAIL'); await browser.close(); srv.close(); process.exit(1); }
// 1) Vorher-Zustand
ok(s.groups.base.vis && s.groups.old.vis && s.groups.old.colsOn === s.groups.old.cols && !s.groups.lot.vis && s.groups.lot.colsOn === 0 && s.groups.lot.cols > 0,
  'Vorher: Gasse verwildert sichtbar (Kollision an), Grundstück unsichtbar (Kollision aus) ' + JSON.stringify({ old: s.groups.old, lot: s.groups.lot }));
ok(['garage', 'lounge', 'guard'].every(k => !s.groups[k].vis && s.groups[k].colsOn === 0), 'Vorher: Garage, Lounge, Wachhaus unsichtbar, Kollision aus');
const gate0 = s.doors.lot_gate; ok(gate0 && gate0.locked && gate0.v === 0, 'Tor zu und abgeschlossen ' + JSON.stringify(gate0));
await at([gate0.mid[0] + 1.6, 0, gate0.mid[2]], Math.PI / 2); await W(1500);
s = await st(); let P = await prompt();
ok(s.doors.lot_gate.v === 0, 'abgeschlossenes Tor bleibt bei Nähe zu');
ok(P.title === await tr('est.gate.title') && /Grundstück Süd|south lot/i.test(P.sub), 'Hinweis am abgeschlossenen Tor: ' + JSON.stringify(P));
await snap('01-tor-zu');
// Hallentür door_lot (kommt mit dem Umbau von hall.glb)
const hasLotDoor = await E(() => __cc.hallDoor.state('door_lot').has);
if (!hasLotDoor) console.log('… door_lot fehlt noch in hall.glb – Prüfung der Hallentür übersprungen');
else {
  const d = await E(() => { const A = __cc, D = A.hallDoor.door('door_lot'); return D.mid.toArray(); });
  await at([d[0], 0, d[2] - 1.2], Math.PI); await W(1500);
  const h = await E(() => __cc.hallDoor.state('door_lot')); ok(h.locked && !h.open, 'door_lot vor dem Kauf zu und abgeschlossen ' + JSON.stringify(h));
}
// 2) Grundstück kaufen
let r = await E(() => __cc.buyUpgrade('lot_south')); await W(300); s = await st();
ok(r.ok && !s.groups.old.vis && s.groups.old.colsOn === 0 && s.groups.lot.vis && s.groups.lot.colsOn === s.groups.lot.cols && !s.doors.lot_gate.locked,
  'Nach Kauf lot_south: Grundstück sichtbar (Kollision an), Gasse weg (Kollision aus), Tor offen für Nähe');
ok(s.outs > 0, 'Außenlampen des Grundstücks aktiv (' + s.outs + ')');
await at([gate0.mid[0] + 1.6, 0, gate0.mid[2]], Math.PI / 2);
s = await waitFor(async () => { const x = await st(); return x.doors.lot_gate.v >= 1 ? x : null; }, 9000) || await st();
ok(s.doors.lot_gate.v >= 1 && Math.abs(s.doors.lot_gate.colAt[2] - gate0.colAt[2]) > 5, 'Tor fährt bei Nähe auf, Kollision fährt mit ' + JSON.stringify({ v: s.doors.lot_gate.v, z0: gate0.colAt[2], z1: s.doors.lot_gate.colAt[2] }));
await snap('02-tor-offen');
await at([0, 0, 0], 0);
s = await waitFor(async () => { const x = await st(); return x.doors.lot_gate.v === 0 ? x : null; }, 12000) || await st();
ok(s.doors.lot_gate.v === 0, 'Tor schließt wieder, wenn niemand da ist');
if (hasLotDoor) {
  const d = await E(() => __cc.hallDoor.door('door_lot').mid.toArray());
  await at([d[0], 0, d[2] - 1.2], Math.PI);
  const h = await waitFor(async () => { const x = await E(() => __cc.hallDoor.state('door_lot')); return x.open ? x : null; }, 5000) || await E(() => __cc.hallDoor.state('door_lot'));
  ok(!h.locked && h.open, 'door_lot nach dem Kauf: Automatiktür öffnet ' + JSON.stringify(h));
}
// 3) Garage, Lounge, Wachhaus
r = await E(() => ['garage3', 'lounge', 'guardhouse'].map(id => __cc.buyUpgrade(id).ok)); await W(300); s = await st();
ok(r.every(Boolean) && ['garage', 'lounge', 'guard'].every(k => s.groups[k].vis && s.groups[k].colsOn === s.groups[k].cols), 'garage3/lounge/guardhouse schalten ihre Gruppe (Kollision an) ' + JSON.stringify(r));
ok(s.lamps > 0, 'Innenlichter von Garage/Lounge an (' + s.lamps + ')');
r = await E(() => ({ car: !!__cc.estate.carSpot(0), car2: !!__cc.estate.carSpot(2), guard: !!__cc.estate.guardPost() }));
ok(r.car && r.car2 && r.guard, 'Hooks: Stellplätze car_0..2 und Wachposten ' + JSON.stringify(r));
// Bilder: Grundstück am Tag und nachts (Außenlampen über light.js, Innenlichter über lightpool)
await at([12, 0, 19], Math.PI / 2); await W(700); await snap('03a-grundstueck-tag');
await E(() => __cc.light?.setHour?.(22)); await W(900); await snap('03b-grundstueck-nacht');
await at([-12, 0, 28], Math.PI / 2); await W(900); await snap('03c-lounge-nacht'); await E(() => { const L = __cc.light; if (L) L.fixed = null; });
for (const [n, dz] of [['gdoor_1', 2.2], ['ldoor_l', -2]]) {
  const m = s.doors[n].mid; await at([m[0], 0, m[2] + dz], 0);
  const x = await waitFor(async () => { const y = await st(); return y.doors[n].v >= 1 ? y : null; }, 6000) || await st();
  ok(x.doors[n].v >= 1, `${n} öffnet bei Nähe (v ${x.doors[n].v})`);
  if (n !== 'gdoor_1') continue;
  // Garagentor = Sektional-/Deckenlauf: offen waagrecht unter der Decke, Durchfahrt ≥ 2,2 m (Blatt und Kollider);
  // unterwegs bleibt die Unterkante in der Torebene und die Oberkante auf Laufschienenhöhe (kein Ausschwenken nach außen)
  const g = await E(n => { const A = __cc, E = A.estate, D = E.doors.find(d => d.name === n), B = A.camera.position.constructor, r2 = v => Math.round(v * 1000) / 1000;
    const wb = () => { D.obj.updateMatrixWorld(true); let lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; const v = new B();
      D.obj.traverse(o => { if (!o.isMesh) return; const P = o.geometry.attributes.position; for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld); const a = v.toArray(); for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], a[k]); hi[k] = Math.max(hi[k], a[k]); } } });
      return { lo: lo.map(r2), hi: hi.map(r2) }; };
    const colLo = () => Math.min(...D.cols.map(c => { const t = c.translation(), h = c.halfExtents(), q = c.rotation(), Q = new A.camera.quaternion.constructor(q.x, q.y, q.z, q.w); let m = 1e9;
      for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [-1, 1]) m = Math.min(m, new B(sx * h.x, sy * h.y, sz * h.z).applyQuaternion(Q).y + t.y); return m; }));
    const open = { ...wb(), col: r2(colLo()) }, v0 = D.v, mid = [];
    for (const v of [0, .25, .5, .75]) { D.v = v; E._pose(D); mid.push({ v, ...wb() }); }
    D.v = v0; E._pose(D);
    return { open, mid, back: wb() }; }, n);
  const o = g.open, flat = o.hi[1] - o.lo[1], c0 = g.mid[0];
  ok(flat < .2 && o.lo[1] >= 2.2 && g.open.col >= 2.2, `gdoor_1 ganz offen: waagrecht unter der Decke (Dicke ${flat.toFixed(2)} m, Unterkante ${o.lo[1]} m, Kollider ab ${g.open.col} m – Durchfahrt ≥ 2,2 m)`);
  // Torebene = geschlossene Lage (dünnste Achse x oder z); unterwegs darf nichts nach außen ragen und die Oberkante nicht sinken
  const ax = (c0.hi[0] - c0.lo[0]) < (c0.hi[2] - c0.lo[2]) ? 0 : 2, plane = [c0.lo[ax], c0.hi[ax]];
  const inward = Math.sign(((o.lo[ax] + o.hi[ax]) / 2) - (plane[0] + plane[1]) / 2);
  const bad = g.mid.slice(1).filter(m => (inward > 0 ? m.lo[ax] < plane[0] - .06 : m.hi[ax] > plane[1] + .06) || m.hi[1] < c0.hi[1] - .08 || m.hi[1] > c0.hi[1] + .25);
  ok(!bad.length, 'gdoor_1 unterwegs: Unterkante in der Torebene, Oberkante gleitet waagrecht nach innen (nichts schwenkt nach außen) ' + JSON.stringify(bad.length ? bad : g.mid.map(m => [m.v, m.lo[1], m.hi[1], m.lo[ax], m.hi[ax]])));
  await at([s.doors[n].mid[0] + 1.5, 0, s.doors[n].mid[2] + 4.5], 0); await E(() => { __cc.player.pitch = .35; }); await W(500); await snap('03g-garagentor-offen');
}
await snap('03-lounge-tuer');
// 4) Spielautomat
const m0 = await E(() => { const m = __cc.estate.G.lounge.marks.m_slot_0; return m ? m.p.toArray() : null; });
ok(!!m0, 'Marke m_slot_0 vorhanden');
if (m0) {
  await at(m0, 0); await W(500);
  P = await prompt(); ok(P.title === await tr('est.slot.title') && P.keys.some(k => k.startsWith('E:')) && P.keys.some(k => k.startsWith('T:')), 'Hinweis am Spielautomaten ' + JSON.stringify(P));
  r = await E(() => { const A = __cc, ia = A.interact; ia.aim(); ia._hook('key', 'KeyT'); const bet = A.estate.bet, S = A.empire.S.stats, i0 = S.slotIn, o0 = S.slotOut, mny = A.eco.S.money;
    ia.use(); const st = A.estate.state(); return { bet, dIn: S.slotIn - i0, win: S.slotOut - o0, dm: A.eco.S.money - mny, busy: st.busy, reels: st.reels }; });
  ok(r.bet === 1000 && r.dIn === 1000 && r.dm === r.win - 1000 && r.busy && r.reels?.length === 3, 'T wählt Einsatz 1 000, E zieht: Einsatz abgebucht, Gewinn gutgeschrieben ' + JSON.stringify(r));
  await W(900); await snap('04-automat-dreht');
  s = await waitFor(async () => { const x = await st(); return !x.busy ? x : null; }, 5000) || await st();
  ok(!s.busy && JSON.stringify(s.shown) === JSON.stringify(r.reels), 'Walzen stehen auf dem Ergebnis ' + JSON.stringify({ shown: s.shown, reels: r.reels }));
  await snap('05-automat-steht');
  r = await E(() => { const A = __cc; A.eco.S.money = 50; A.estate.setBet(2); const m = A.eco.S.money; A.interact.aim(); A.interact.use(); return { busy: A.estate.state().busy, same: A.eco.S.money === m }; });
  ok(!r.busy && r.same, 'ohne Geld: kein Spiel ' + JSON.stringify(r));
  await E(() => { __cc.eco.S.money = 1e7; __cc.estate.setBet(0); });
}
// 5) Fernseher
const tv = await E(() => { const m = __cc.estate.G.lounge.marks.m_tv; if (!m) return null; const f = new m.p.constructor(0, 0, 1).applyQuaternion(m.q); return { p: m.p.toArray(), f: f.toArray() }; });
if (tv) {
  await at([tv.p[0] + tv.f[0] * 2.2, 0, tv.p[2] + tv.f[2] * 2.2], Math.atan2(tv.f[0], tv.f[2])); await E(() => { __cc.player.pitch = .12; }); await W(600);
  P = await prompt(); const on0 = (await st()).tv;
  ok(P.title === await tr('est.tv.title') && on0.on && on0.vis, 'Fernseher an, Hinweis ' + JSON.stringify(P));
  await snap('06-fernseher');
  r = await E(() => { const A = __cc; A.interact.aim(); A.interact.use(); const a = A.estate.state().tv.on; A.interact.use(); return [a, A.estate.state().tv.on]; });
  ok(r[0] === false && r[1] === true, 'E schaltet den Fernseher aus und wieder an');
} else ok(false, 'Marke m_tv fehlt');
// 6) Trophäe
r = await E(() => { const A = __cc; const b = A.empAct('trophy', 'kestrel'); return b.ok; }); await W(300); s = await st();
const tb = await E(() => { const A = __cc, T = A.estate.troph.kestrel; if (!T?.mesh) return null; const B = new (A.camera.position.constructor)(), mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9];
  T.mesh.updateMatrixWorld(true);   // Eckpunkte im Rahmen der Marke (x = Nischenbreite, y = Höhe, z = Tiefe)
  const inv = T.m.q.clone().invert();
  T.mesh.traverse(o => { if (!o.isMesh) return; const pos = o.geometry.attributes.position; for (let i = 0; i < pos.count; i += 7) { B.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld).sub(T.m.p).applyQuaternion(inv);
    ['x', 'y', 'z'].forEach((k, n) => { mn[n] = Math.min(mn[n], B[k]); mx[n] = Math.max(mx[n], B[k]); }); } });
  return { c: mn.map((v, i) => +((v + mx[i]) / 2).toFixed(3)), size: mx.map((v, i) => +(v - mn[i]).toFixed(3)), w: +T.m.ud.w, h: +T.m.ud.h }; });
ok(r && s.troph.includes('kestrel') && tb && Math.hypot(...tb.c) < .08 && tb.size[0] <= tb.w && tb.size[1] <= tb.h && tb.size[2] <= .13, 'Goldene Trophäe erscheint mittig in der Nische ' + JSON.stringify(tb));
await E(() => { const A = __cc, m = A.estate.troph.kestrel.m, V = A.camera.position.constructor, f = new V(0, 0, 1).applyQuaternion(m.q); A.player.spawn(new V(m.p.x + f.x * 1.6, 0, m.p.z + f.z * 1.6), Math.atan2(f.x, f.z)); A.player.pitch = -.05; });
await W(700); await snap('07-trophaee');
// 7) Speichern/Laden: alter Spielstand ohne Imperium/Estate-Daten lädt, Gruppen folgen den Ausbauten
r = await E(() => { const A = __cc; A.save('3'); const k = 'crate.save.3', d = JSON.parse(localStorage.getItem(k)); delete d.eco.emp; if (d.mods) delete d.mods.estate;
  localStorage.setItem(k, JSON.stringify(d)); const l = A.load('3'); A.ui.play(); A.pause(false); return { l, st: A.estate.state() }; });
await W(300); s = await st();
ok(r.l && s.groups.lot.vis && s.groups.lounge.vis && !s.groups.old.vis && s.troph.length === 0 && s.groups.lot.colsOn === s.groups.lot.cols, 'alter Spielstand (ohne emp) lädt: Ausbauten sichtbar, keine Trophäe');
r = await E(() => { const A = __cc, k = 'crate.save.3', d = JSON.parse(localStorage.getItem(k)); for (const id of ['lot_south', 'garage3', 'lounge', 'guardhouse']) delete d.eco.upgrades[id];
  localStorage.setItem(k, JSON.stringify(d)); const l = A.load('3'); A.ui.play(); A.pause(false); return l; });
await W(300); s = await st();
ok(r && s.groups.old.vis && !s.groups.lot.vis && s.groups.lot.colsOn === 0 && !s.groups.lounge.vis && s.doors.lot_gate.locked, 'Spielstand ohne Grundstück: Vorher-Zustand, Tor abgeschlossen');
ok(fails === 0, 'keine Seitenfehler'); console.log(fails ? 'ESTATE FAIL' : 'ESTATE OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
