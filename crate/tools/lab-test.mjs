// Labor-Test im headless Chromium (crate/LABOR.md): Ausbauten kaufen → Geheimtür → Growbox (Pflege) → Trockengestell → Reaktor- und
// Pressen-Minispiel (simuliert) → Packtisch (Prime-Grenze) → Versteck + Razzia (Ware außerhalb weg, im Versteck/geschlossenen Labor bleibt)
// → Speichern/Laden mitten im Minispiel (Zutaten zurück). Warenbilanz je Schritt. Bilder nach work/crate-lab/.
//   node crate/tools/lab-test.mjs [ausgabeordner]   → endet mit LAB OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-lab'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const until = async (f, ms, what, a) => { try { await page.waitForFunction(f, a, { timeout: ms, polling: 50 }); return true; } catch (e) { ok(false, 'Zeitüberschreitung: ' + what); console.log('  ' + JSON.stringify(await E(() => __cc.lab.state()))); return false; } };
const shot = async (name, cam) => {
  await E(c => { const C = __cc.camera; if (c) { __cc.pause(true); C.position.set(...c.p); C.lookAt(...c.l); } }, cam);
  await W(400); await page.screenshot({ path: path.join(out, name + '.png') }); console.log('  📷 ' + path.join(out, name + '.png'));
  if (cam) await E(() => __cc.pause(false));
};
// Spieler vor eine Station stellen (Blick auf m_in), für HUD-Bilder
const standAt = (type, d = 1.9, h = 1.62) => E(([type, d, h]) => {
  const st = __cc.lab.byType(type)[0], P = __cc.player, f = new __cc.camera.position.constructor(0, 0, 1).applyQuaternion(st.obj.quaternion);
  const p = st.obj.position.clone().addScaledVector(f, d); P.spawn(p, Math.atan2(f.x, f.z)); P.pitch = -.28; P.eye = h; P.sync(0);
}, [type, d, h]);

await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
ok(await E(() => { __cc.newGame(); return !__cc.lab.grp.visible && !__cc.lab.avail() && !__cc.lab.cols.some(c => c.isEnabled()); }), 'ohne Ausbau: Laborraum unsichtbar, keine Kollision');
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  __cc.eco.S.money = 2e6; __cc.eco.S.xp = 20000;
  window.__drugs = () => { const u = {}; for (const it of __cc.items.map.values()) if (it.state !== 'gone' && /^[ibd]:/.test(it.key)) u[it.key] = (u[it.key] || 0) + 1; return u; };
  window.__mk = (key, p) => { const it = __cc.items.create(key); if (p) __cc.items.free(it, new __cc.camera.position.constructor(...p), new __cc.camera.quaternion.constructor()); return it; };
  window.__in = (type, key) => __cc.lab.insert(__cc.lab.byType(type)[0], __mk(key));
});
const bought = await E(() => ['z_racks', 'hall2', 'z_lab', 'growbox1', 'dryrack', 'packtable', 'stash', 'reactor', 'press'].map(id => [id, __cc.buyUpgrade(id).ok]));
ok(bought.every(b => b[1]), 'Ausbauten gekauft: ' + JSON.stringify(bought.filter(b => !b[1])));
ok(await E(() => __cc.lab.grp.visible && __cc.lab.avail()), 'Laborraum sichtbar (Halle 2 + z_lab)');
await W(300);
const st0 = await E(() => __cc.lab.state());
ok(st0.room && st0.stations.length === 6, 'Labor + 6 Stationen: ' + st0.stations.map(s => s.type).join(', ') + (st0.model ? ' (lab.glb)' : ' (Ersatz-Raum)'));
ok(await E(() => __cc.lab.setDoor(true) && __cc.lab.door.open), 'Geheimtür geht auf');
await W(1200);
// Blick von der Geheimtür in den Raum
const room = await E(() => { const S = __cc.world.spots; if (S.nav_lab_2 && S.nav_lab_5) return { p: S.nav_lab_2.p.clone().setY(2.3).toArray(), l: S.nav_lab_5.p.clone().setY(.6).toArray() };
  const d = S.spot_lab_door.p, c = __cc.lab.inner.getCenter(d.clone()), dir = c.clone().sub(d).setY(0).normalize();
  return { p: d.clone().addScaledVector(dir, 1.6).setY(2.3).toArray(), l: c.clone().addScaledVector(dir, 2).setY(.7).toArray() }; });
await shot('01-labor', room);
// zu Fuß aus Halle 2 durch die offene Geheimtür bis in die Labormitte (echte Kollision der Spielfigur)
const walkIn = await E(async () => {
  const A = __cc, S = A.world.spots, sleep = ms => new Promise(r => setTimeout(r, ms)), path = ['nav_lab_0', 'nav_lab_1', 'nav_lab_2', 'nav_lab_3'].filter(n => S[n]).map(n => [S[n].p.x, S[n].p.z]);
  const c = A.lab.inner.getCenter(new A.camera.position.constructor()); path.push([c.x, c.z]);
  const h2 = S.nav_lab_0.p; A.player.spawn(new A.camera.position.constructor(h2.x + 2.5, 0, h2.z), 0); await sleep(300);
  for (const [x, z] of path) { const t0 = performance.now(); while (performance.now() - t0 < 6000) { const p = A.player.pos, dx = x - p.x, dz = z - p.z; if (Math.hypot(dx, dz) < .35) break; A.player.yaw = Math.atan2(-dx, -dz); A.player.keys.KeyW = true; await sleep(40); } }
  A.player.keys.KeyW = false; await sleep(200);
  return { inLab: A.lab.inLab(A.player.pos.clone().setY(1)), p: A.player.pos.toArray().map(v => +v.toFixed(2)), path: path.length };
});
ok(walkIn.inLab, 'zu Fuß durch die Geheimtür ins Labor: ' + JSON.stringify(walkIn));

// ---------- Growbox ----------
ok(await E(() => __in('growbox', 'i:seeds') && __in('growbox', 'i:fert')), 'Growbox: Setzlinge + Nährlösung eingelegt');
ok(await E(() => { const it = __mk('i:dye'), r = __cc.lab.insert(__cc.lab.byType('growbox')[0], it); __cc.items.remove(it); return !r; }), 'falsche Zutat wird abgelehnt');
ok(await E(() => __cc.lab.use(__cc.lab.byType('growbox')[0]).ok), 'Growbox gestartet');
await E(() => { __cc.timeScale = 8; });
// Pflege: jedes offene Tropfen-Fenster sofort gießen
await E(() => { window.__care = setInterval(() => { const st = __cc.lab.byType('growbox')[0]; if (__cc.lab.state().stations.find(s => s.type === 'growbox').careOpen) __cc.lab.water(st); }, 40); });
await until(() => __cc.lab.state().stations.find(s => s.type === 'growbox').progress > .5, 60000, 'Growbox halb');
{ const g = await E(() => { const st = __cc.lab.byType('growbox')[0], f = new __cc.camera.position.constructor(0, 0, 1).applyQuaternion(st.obj.quaternion); return { p: st.obj.position.clone().addScaledVector(f, 2.2).toArray(), l: st.obj.position.toArray() }; });
  g.p[1] = 1.7; g.l[1] = .9; await shot('02-growbox', g); }
await until(() => __cc.lab.state().stations.find(s => s.type === 'growbox').phase === 'ready', 90000, 'Growbox erntereif');
await E(() => clearInterval(window.__care));
const gq = await E(() => __cc.lab.state().stations.find(s => s.type === 'growbox'));
ok(gq.care === 4 && gq.q >= .8, `Pflege: ${gq.care}/4 Treffer, Qualität ${Math.round(gq.q * 100)} %`);
ok(await E(() => __cc.lab.use(__cc.lab.byType('growbox')[0]).ok), 'geerntet → Trockengestell');
await until(() => Object.keys(__drugs()).includes('b:haze'), 60000, 'getrocknete Ernte b:haze');
const hz = await E(() => { const its = [...__cc.items.map.values()].filter(i => i.key === 'b:haze'); return { q: Math.min(...its.map(it => __cc.lab.quality(it))), n: its.length }; });
ok(hz.q >= .8 && hz.n === 4, `${hz.n}× b:haze (1 Bündel je Pflanze), Qualität ${Math.round(hz.q * 100)} %`);
await E(() => { __cc.timeScale = 1; });

// ---------- Reaktor (Minispiel simuliert: Druck ablassen, sobald er über die Mitte des grünen Bereichs steigt) ----------
ok(await E(() => __in('reactor', 'i:reag_a') && __in('reactor', 'i:reag_b') && __in('reactor', 'i:cat')), 'Reaktor: Azur + Kobalt + Katalysator');
await standAt('reactor');
ok(await E(() => __cc.lab.use(__cc.lab.byType('reactor')[0]).ok), 'Reaktor-Minispiel gestartet');
await E(() => { window.__ctl = setInterval(() => { const m = __cc.lab.mini; if (m?.type === 'reactor' && m.v > (m.lo + m.hi) / 2 + .02 && m.vel > -.05) __cc.lab.press(); }, 30); });
await W(6000); await page.screenshot({ path: path.join(out, '03-reaktor.png') }); console.log('  📷 ' + path.join(out, '03-reaktor.png'));
await E(() => { __cc.timeScale = 3; });
await until(() => !__cc.lab.mini, 40000, 'Reaktor fertig');
await E(() => { clearInterval(window.__ctl); __cc.timeScale = 1; });
const ice = await E(() => { const it = [...__cc.items.map.values()].find(i => i.key === 'b:ice'); return it ? __cc.lab.quality(it) : null; });
ok(ice != null && ice >= .8, 'b:ice entstanden, Qualität ' + Math.round((ice || 0) * 100) + ' %');

// ---------- Presse (Takt: drücken, wenn der Ring den Zielkreis trifft) ----------
ok(await E(() => __in('press', 'i:base') && __in('press', 'i:dye')), 'Presse: Pressbasis + Farbstoff');
await standAt('press');
ok(await E(() => __cc.lab.use(__cc.lab.byType('press')[0]).ok), 'Pressen-Minispiel gestartet');
await E(() => { const f = () => { const m = __cc.lab.mini; if (m?.type === 'press') { const s = __cc.lab.state().mini; if (!m.judged && Math.abs(s.ring - s.target) < .04) __cc.lab.press(); requestAnimationFrame(f); } }; requestAnimationFrame(f); });
await W(3300); await page.screenshot({ path: path.join(out, '04-presse.png') }); console.log('  📷 ' + path.join(out, '04-presse.png'));
await until(() => !__cc.lab.mini, 30000, 'Presse fertig');
const pills = await E(() => { const it = [...__cc.items.map.values()].find(i => i.key === 'b:pills'); return it ? __cc.lab.quality(it) : null; });
ok(pills != null && pills >= .8, 'b:pills entstanden, Qualität ' + Math.round((pills || 0) * 100) + ' %');

// ---------- schlechter Reaktor-Durchgang (nichts tun) → unter der Prime-Grenze ----------
await E(() => { __in('reactor', 'i:reag_a'); __in('reactor', 'i:reag_b'); __in('reactor', 'i:cat'); __cc.lab.use(__cc.lab.byType('reactor')[0]); __cc.timeScale = 4; });
await until(() => !__cc.lab.mini, 30000, 'Reaktor (schlecht) fertig');
await E(() => { __cc.timeScale = 1; });
const bad = await E(() => [...__cc.items.map.values()].filter(i => i.key === 'b:ice').map(i => ({ id: i.id, q: __cc.lab.quality(i) })).sort((a, b) => a.q - b.q)[0]);
ok(bad && bad.q < .8, 'ohne Gegensteuern Qualität ' + Math.round((bad?.q || 0) * 100) + ' % (< 80)');

// ---------- Packtisch: E halten → 5 Einheiten, Prime-Grenze ----------
const pack = async (key, pick) => {
  const r = await E(([key, pick]) => { const its = [...__cc.items.map.values()].filter(i => i.key === key).sort((a, b) => (__cc.lab.quality(a) - __cc.lab.quality(b)) * (pick === 'low' ? 1 : -1)); const st = __cc.lab.byType('packtable')[0];
    const a = __cc.lab.insert(st, its[0]), b = __cc.lab.insert(st, __mk('i:bags')); __cc.lab.hold(true); return a && b; }, [key, pick]);
  await until(() => !Object.keys(__cc.lab.state().stations.find(s => s.type === 'packtable').load).length, 15000, 'abgepackt ' + key);
  await E(() => __cc.lab.hold(false)); await W(300);
  return r;
};
await standAt('packtable', 1.5);
const before = await E(() => __drugs());
ok(await pack('b:ice', 'high'), 'Packtisch: Blue Ice (gut) + Verpackung');
await pack('b:ice', 'low'); await pack('b:haze', 'high'); await pack('b:pills', 'high');
const after = await E(() => __drugs());
ok(after['d:ice_p'] === 5 && after['d:ice'] === 5, `Prime-Grenze: d:ice_p ${after['d:ice_p']} / d:ice ${after['d:ice']}`);
ok(after['d:haze_p'] === 5 && after['d:pills_p'] === 5, `Haze Prime ${after['d:haze_p']}, Pink Panther Prime ${after['d:pills_p']}`);
ok(!after['b:ice'] && after['b:haze'] === 3 && !after['b:pills'] && (after['i:bags'] || 0) === (before['i:bags'] || 0), 'Warenbilanz: Zwischenprodukte + Verpackung verbraucht: ' + JSON.stringify(after));
{ const g = await E(() => { const st = __cc.lab.byType('packtable')[0], f = new __cc.camera.position.constructor(0, 0, 1).applyQuaternion(st.obj.quaternion); return { p: st.obj.position.clone().addScaledVector(f, 1.3).toArray(), l: st.obj.position.toArray() }; });
  g.p[1] = 1.8; g.l[1] = .9; await shot('05-packtisch', g); }

// ---------- Regal: Ware lagerbar wie andere, Etikett mit Bild ----------
const rk = await E(() => { const Z = __cc.zones, s = Z.slots()[0], its = [...__cc.items.map.values()].filter(i => i.key === 'd:ice_p').slice(0, 3); Z.labelSlot(s.id, 'd:ice_p'); for (const it of its) Z.placeInto(s.id, it); return { id: s.id, n: Z.itemsIn(s).filter(i => i.key === 'd:ice_p').length, img: !!__cc.icons.canvas('d:ice_p') }; });
ok(rk.n === 3 && rk.img, `Regalfach ${rk.id}: ${rk.n}× Blue Ice Prime, Etikett mit Bild`);
await W(800);
{ const g = await E(id => { const s = __cc.zones.slot(id); return { p: s.p.clone().addScaledVector(s.front, 1.5).setY(s.p.y + .5).toArray(), l: s.p.toArray() }; }, rk.id); await shot('06-regal', g); }
// je Sorte ein eigenes Fach: durchsichtige Päckchen, Sorten unterscheidbar
const rk2 = await E(() => { const Z = __cc.zones, ss = Z.slots().filter(s => !Z.itemsIn(s).length).slice(0, 6), ks = ['d:haze', 'd:haze_p', 'd:ice', 'd:ice_p', 'd:pills', 'd:pills_p'], out = [];
  ss.forEach((s, i) => { Z.labelSlot(s.id, ks[i]); for (let j = 0; j < 6; j++) Z.placeInto(s.id, __mk(ks[i])); out.push(Z.itemsIn(s).filter(it => it.key === ks[i]).length); });
  return { ids: ss.map(s => s.id), n: out }; });
ok(rk2.n.length === 6 && rk2.n.every(n => n >= 4), 'Regal: je Sorte ein Fach mit Päckchen ' + JSON.stringify(rk2.n));
await W(1200);
{ const g = await E(ids => { const a = __cc.zones.slot(ids[0]), b = __cc.zones.slot(ids[Math.min(2, ids.length - 1)]), c = a.p.clone().lerp(b.p, .5); return { p: c.clone().addScaledVector(a.front, 1.6).setY(c.y + .6).toArray(), l: c.toArray() }; }, rk2.ids); await shot('06b-regal-sorten', g); }

// ---------- Versteck + Razzia ----------
const setup = await E(() => {
  const L = __cc.lab, st = L.byType('stash')[0]; L.use(st);   // Luke auf
  const B = L.stashBoxes()[0], hp = __cc.world.spots.spot_pad.p;
  const inS = __mk('d:haze_p', [B.c.x, B.c.y + .1, B.c.z]);
  const hall = __mk('d:pills', [hp.x, .3, hp.z]), hall2 = __mk('b:ice', [hp.x + .4, .3, hp.z]);
  const pt = L.byType('packtable')[0].obj.position, inLab = __mk('d:ice', [pt.x, 1.2, pt.z]);
  const gun = __mk('w:vexp9', [hp.x - .4, .3, hp.z]);
  return { inS: inS.id, hall: hall.id, hall2: hall2.id, inLab: inLab.id, gun: gun.id };
});
await W(1500);
ok(await E(id => __cc.lab.inStash(__cc.items.map.get(id).pose.p), setup.inS), 'Teil liegt im Versteck');
await E(() => { __cc.lab.use(__cc.lab.byType('stash')[0]); __cc.lab.setDoor(false); });   // Luke zu, Labor zu
await W(1500);
const drugs0 = await E(() => __drugs());
await E(() => { __cc.eco.S.heat = 100; __cc.timeScale = 4; });
await until(() => !!__cc.police.R, 60000, 'Razzia beginnt');
await E(() => { __cc.timeScale = 1; });
await until(() => __cc.police.R?.phase === 'search', 20000, 'Polizei sucht');
// Beamte laufen nie durch Wände/Regale: Stichproben, ob ihre Position frei ist; Wege nur über das Laufnetz
await E(() => { window.__copBad = []; window.__copN = 0; window.__copIv = setInterval(() => { const R = __cc.police.R, nav = __cc.staff?.nav; if (!R || !nav) return;
  for (const C of R.cops) { __copN++; if (!nav.free(C.w.pos, .12)) __copBad.push(C.w.pos.toArray().map(v => +v.toFixed(2)).join('/')); } }, 100); });
await W(2500);
{ const g = await E(() => { const c = __cc.police.R.cops[0].w; return { p: [c.pos.x + 3, 2.2, c.pos.z + 2.5], l: [c.pos.x, 1, c.pos.z] }; }); await shot('07-razzia', g); }
await E(() => { __cc.timeScale = 3; });
await until(() => !__cc.police.R, 120000, 'Razzia vorbei');
{ const cb = await E(() => { clearInterval(__copIv); return { n: __copN, bad: [...new Set(__copBad)], nop: __cc.police.noPath || 0 }; });
  ok(cb.n > 20 && cb.bad.length <= 2, `Beamte nie in Wänden/Regalen (${cb.n} Stichproben, ${cb.bad.length} schlecht${cb.bad.length ? ': ' + cb.bad.slice(0, 5).join(' ') : ''}; ohne Weg: ${cb.nop})`); }
await E(() => { __cc.timeScale = 1; });
const res = await E(s => { const m = __cc.items.map; return { inS: m.has(s.inS), hall: m.has(s.hall), hall2: m.has(s.hall2), inLab: m.has(s.inLab), gun: m.has(s.gun), raid: __cc.eco.S.raid }; }, setup);
ok(res.inS, 'Versteck: Ware bleibt'); ok(!res.hall && !res.hall2, 'Halle: Ware + Zwischenprodukt beschlagnahmt'); ok(res.inLab, 'geschlossenes Labor: Ware bleibt'); ok(res.gun, 'Waffen bleiben');
ok(res.raid?.done && res.raid.seized > 0, 'eco.raidDone gemeldet: $' + res.raid?.seized);
const drugs1 = await E(() => __drugs());
const left = Object.entries(drugs1).filter(([k]) => /^[db]:/.test(k));
ok(left.length && Object.values(drugs1).reduce((a, b) => a + b, 0) < Object.values(drugs0).reduce((a, b) => a + b, 0), 'Bilanz nach Razzia: ' + JSON.stringify(drugs1));

// ---------- Speichern/Laden mitten im Minispiel ----------
await E(() => { __in('reactor', 'i:reag_a'); __in('reactor', 'i:reag_b'); __in('reactor', 'i:cat'); __in('growbox', 'i:seeds'); __in('growbox', 'i:fert'); __cc.lab.use(__cc.lab.byType('growbox')[0]); __cc.lab.use(__cc.lab.byType('reactor')[0]); });
await W(1000);
const sv = await E(() => { const hz = __mk('b:haze', [__cc.world.spots.spot_pad.p.x, .3, __cc.world.spots.spot_pad.p.z]); __cc.lab.qual[hz.id] = .91; const n0 = __drugs(); __cc.save('3'); __cc.load('3'); return { n0, n1: __drugs(), mini: !!__cc.lab.mini, st: __cc.lab.state().stations.map(s => [s.type, s.phase]), qual: __cc.lab.quality(hz.id) }; });
ok(!sv.mini, 'nach dem Laden kein Minispiel');
ok(sv.n1['i:reag_a'] === (sv.n0['i:reag_a'] || 0) + 1 && sv.n1['i:cat'] === (sv.n0['i:cat'] || 0) + 1, 'Reaktor-Zutaten zurück: ' + JSON.stringify(sv.n1));
ok(sv.st.find(s => s[0] === 'growbox')[1] === 'grow', 'Growbox wächst nach dem Laden weiter');
ok(sv.qual === .91, 'Qualität eines Zwischenprodukts gespeichert: ' + sv.qual);
ok(await E(() => __cc.lab.state().room && __cc.lab.st.length === 6), 'Stationen nach dem Laden wieder da');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'LAB FAIL' : 'LAB OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
