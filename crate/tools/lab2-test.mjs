// Labor 2.0 im headless Chromium (crate/LABOR.md Abschnitt „Labor 2.0“): Laborerweiterung z_lab2 (Anbau West erscheint, alte Hintertür
// verschwindet samt Kollision, zu Fuß hinein) → Extraktor (Temperatur-Minispiel simuliert) → Pilzkammer (Bewässerung pflegt selbst)
// → Mischstation (Neon Drops, Rühren simuliert) → Strecken (Zwischenprodukt + Füllstoff → 2, Qualität × CUT_Q) → Packtisch mit
// Vakuumierer (6 statt 5) und Analysegerät (Prime ab 72 %) → Laborant (belädt + bedient Extraktor ohne Minispiel, nie Prime, packt ab)
// → Verkäufer holt Ware aus dem Labor in den Laden → Speichern/Laden. Bilder nach work/crate-lab2/.
//   node crate/tools/lab2-test.mjs [ausgabeordner]   → endet mit LAB2 OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-lab2'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const until = async (f, ms, what, a) => { try { await page.waitForFunction(f, a, { timeout: ms, polling: 50 }); return true; } catch (e) {
  ok(false, 'Zeitüberschreitung: ' + what); console.log('  ' + JSON.stringify(await E(() => __cc.lab.state().stations.map(s => [s.type, s.phase, s.load, s.progress])))); return false; } };
const shot = async (name, cam) => {
  await E(c => { const C = __cc.camera; if (c) { __cc.pause(true); C.position.set(...c.p); C.lookAt(...c.l); } }, cam);
  await W(500); await page.screenshot({ path: path.join(out, name + '.png') }); console.log('  📷 ' + path.join(out, name + '.png'));
  if (cam) await E(() => __cc.pause(false));
};
const standAt = (type, d = 1.9, h = 1.62) => E(([type, d, h]) => {
  const st = __cc.lab.byType(type)[0], P = __cc.player, f = new __cc.camera.position.constructor(0, 0, 1).applyQuaternion(st.obj.quaternion);
  const p = st.obj.position.clone().addScaledVector(f, d); P.spawn(p, Math.atan2(f.x, f.z)); P.pitch = -.28; P.eye = h; P.sync(0);
}, [type, d, h]);
const stView = (type, d = 2.2, y = 1.7) => E(([type, d, y]) => { const st = __cc.lab.byType(type)[0], f = new __cc.camera.position.constructor(0, 0, 1).applyQuaternion(st.obj.quaternion);
  return { p: st.obj.position.clone().addScaledVector(f, d).setY(y).toArray(), l: st.obj.position.clone().setY(.9).toArray() }; }, [type, d, y]);
const SS = type => E(t => __cc.lab.state().stations.find(s => s.type === t), type);

await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  __cc.eco.S.money = 5e6; __cc.eco.S.xp = 60000;
  window.__drugs = () => { const u = {}; for (const it of __cc.items.map.values()) if (it.state !== 'gone' && /^[ibd]:/.test(it.key)) u[it.key] = (u[it.key] || 0) + 1; return u; };
  window.__mk = (key, p, q) => { const it = __cc.items.create(key); if (p) __cc.items.free(it, new __cc.camera.position.constructor(...p), new __cc.camera.quaternion.constructor()); if (q != null) __cc.lab.qual[it.id] = q; return it; };
  window.__in = (type, key, q) => __cc.lab.insert(__cc.lab.byType(type)[0], __mk(key, null, q));
  window.__ofKey = key => [...__cc.items.map.values()].filter(i => i.key === key && i.state !== 'gone');
});
const b1 = await E(() => ['z_racks', 'hall2', 'z_lab', 'growbox1', 'dryrack', 'packtable', 'stash', 'reactor', 'press'].map(id => [id, __cc.buyUpgrade(id).ok]));
ok(b1.every(b => b[1]), 'Grundlabor gekauft: ' + JSON.stringify(b1.filter(b => !b[1])));
await W(300);
const pre = await E(() => { const L = __cc.lab, o = n => L.opt.find(x => x.name === n);
  return { ext: L.ext(), wing: o('wing')?.g.visible, back: o('backdoor')?.g.visible, yard: o('yard')?.g.visible, wcol: o('wing')?.cols.some(c => c.isEnabled()), bcol: o('backdoor')?.cols.some(c => c.isEnabled()) }; });
ok(!pre.ext && pre.wing === false && pre.back && pre.yard && !pre.wcol && pre.bcol, 'ohne z_lab2: Anbau unsichtbar + ohne Kollision, alte Hintertür da: ' + JSON.stringify(pre));
const b2 = await E(() => ['z_lab2', 'extractor', 'shroom', 'mixer', 'sprinkler', 'vacuum', 'analyzer', 'climate'].map(id => [id, __cc.buyUpgrade(id).ok]));
ok(b2.every(b => b[1]), 'Labor 2.0 gekauft (Erweiterung, 3 Stationen, 4 Helfer): ' + JSON.stringify(b2.filter(b => !b[1])));
await W(400);
const post = await E(() => { const L = __cc.lab, o = n => L.opt.find(x => x.name === n);
  return { ext: L.ext(), wing: o('wing')?.g.visible, back: o('backdoor')?.g.visible, yard: o('yard')?.g.visible, wcol: o('wing')?.cols.some(c => c.isEnabled()), bcol: o('backdoor')?.cols.some(c => c.isEnabled()),
    types: L.st.map(s => s.type), model: L.state().model }; });
ok(post.ext && post.wing && !post.back && !post.yard && post.wcol && !post.bcol, 'mit z_lab2: Anbau sichtbar + Kollision, Hintertür/Gerümpel weg: ' + JSON.stringify({ ...post, types: undefined }));
ok(['extractor', 'shroom', 'mixer', 'sprinkler', 'vacuum', 'analyzer', 'climate'].every(t => post.types.includes(t)) && post.types.length === 13, `13 Stationen: ${post.types.join(', ')}`);
ok(await E(() => __cc.lab.setDoor(true) && __cc.lab.door.open), 'Geheimtür auf');
await W(1200);
// zu Fuß durch den Durchbruch in den Anbau (echte Kollision der Spielfigur)
const walk = await E(async () => {
  const A = __cc, S = A.world.spots, sleep = ms => new Promise(r => setTimeout(r, ms));
  const names = ['nav_lab_3', 'nav_lab_13', 'nav_lab_14', 'nav_lab_15', 'nav_lab_22', 'nav_lab_21'], path = names.filter(n => S[n]).map(n => [S[n].p.x, S[n].p.z]);
  const s3 = S.nav_lab_3.p; A.player.spawn(new A.camera.position.constructor(s3.x + .6, 0, s3.z), 0); await sleep(300);
  for (const [x, z] of path) { const t0 = performance.now(); while (performance.now() - t0 < 6000) { const p = A.player.pos, dx = x - p.x, dz = z - p.z; if (Math.hypot(dx, dz) < .35) break;
    A.player.yaw = Math.atan2(-dx, -dz); A.player.keys.KeyW = true; await sleep(30); } }
  A.player.keys.KeyW = false; await sleep(200);
  const p = A.player.pos, end = S.nav_lab_21.p;
  return { nodes: path.length, d: +Math.hypot(p.x - end.x, p.z - end.z).toFixed(2), x: +p.x.toFixed(2), inLab: A.lab.inLab(p.clone().setY(1)) };
});
ok(walk.nodes === 6 && walk.d < .6 && walk.x < -48.5 && walk.inLab, 'zu Fuß durch den Durchbruch in den Anbau: ' + JSON.stringify(walk));
const wingCam = await E(() => { const S = __cc.world.spots, a = S.nav_lab_15.p, b = S.nav_lab_18.p; return { p: [a.x + .2, 2.15, a.z + .3], l: [b.x, .8, b.z] }; });
await shot('01-anbau', wingCam);
await shot('02-anbau-2', await E(() => { const S = __cc.world.spots, a = S.nav_lab_17.p, b = S.nav_lab_21.p; return { p: [a.x - .3, 2.1, a.z + .3], l: [b.x, .9, b.z] }; }));
await shot('03-durchbruch', await E(() => { const S = __cc.world.spots, a = S.nav_lab_3.p, b = S.nav_lab_14.p; return { p: [a.x, 1.75, a.z], l: [b.x, 1.1, b.z] }; }));

// ---------- Extraktor: 2× Green Haze + Lösemittel, Temperatur im wandernden Band halten ----------
ok(await E(() => __in('extractor', 'b:haze', .9) && __in('extractor', 'b:haze', .9) && __in('extractor', 'i:solv')), 'Extraktor: 2× Green Haze + Lösemittel Mist');
ok(await E(() => { const it = __mk('i:seeds'), r = __cc.lab.insert(__cc.lab.byType('extractor')[0], it); __cc.items.remove(it); return !r; }), 'falsche Zutat wird abgelehnt');
await standAt('extractor');
ok(await E(() => __cc.lab.use(__cc.lab.byType('extractor')[0]).ok && __cc.lab.mini?.type === 'extractor'), 'Extraktor-Minispiel gestartet');
await E(() => { window.__ctl = setInterval(() => { const M = __cc.lab.mini, st = __cc.lab.byType('extractor')[0]; st.S.autoHold = !!M && M.type === 'extractor' && M.v < M.c; }, 30); });
await W(5000); await page.screenshot({ path: path.join(out, '04-extraktor.png') }); console.log('  📷 ' + path.join(out, '04-extraktor.png'));
await E(() => { __cc.timeScale = 3; });
await until(() => !__cc.lab.mini, 40000, 'Extraktor fertig');
await E(() => { clearInterval(window.__ctl); __cc.lab.byType('extractor')[0].S.autoHold = false; __cc.timeScale = 1; });
const wax = await E(() => __ofKey('b:wax').map(i => __cc.lab.quality(i)));
ok(wax.length === 1 && wax[0] >= .8, 'b:wax (Amber Wax) entstanden, Qualität ' + Math.round((wax[0] || 0) * 100) + ' %');
ok(await E(() => !__ofKey('b:haze').length && !__ofKey('i:solv').length), 'Zutaten verbraucht');

// ---------- Pilzkammer: Sporen + Substrat; Bewässerung pflegt selbst ----------
ok(await E(() => __in('shroom', 'i:spores') && __in('shroom', 'i:substr')), 'Pilzkammer: Sporen-Set + Substrat');
ok(await E(() => __cc.lab.use(__cc.lab.byType('shroom')[0]).ok), 'Pilzkammer gestartet');
await E(() => { __cc.timeScale = 10; });
await until(() => __cc.lab.state().stations.find(s => s.type === 'shroom').progress > .6, 90000, 'Pilze wachsen');
await E(() => { __cc.timeScale = 1; }); await shot('05-pilzkammer', await stView('shroom', 2.0)); await E(() => { __cc.timeScale = 10; });
await until(() => __cc.lab.state().stations.find(s => s.type === 'shroom').phase === 'ready', 90000, 'Pilze erntereif');
await E(() => { __cc.timeScale = 1; });
const sh = await SS('shroom');
ok(sh.auto >= 3 && !sh.care && sh.q >= .78, `Bewässerung + Klimagerät: ${sh.auto} Pflege-Fenster selbst erledigt, Qualität ${Math.round(sh.q * 100)} %`);
ok(await E(() => __cc.lab.use(__cc.lab.byType('shroom')[0]).ok), 'Pilze geerntet');
const caps = await E(() => __ofKey('b:caps').map(i => __cc.lab.quality(i)));
ok(caps.length === 3, `${caps.length}× b:caps (Violet Cap) direkt als Zwischenprodukt`);

// ---------- Mischstation: Neon Drops (Rühren im Band) ----------
ok(await E(() => __in('mixer', 'i:syrup') && __in('mixer', 'i:flav') && __in('mixer', 'i:dye')), 'Mischstation: Grundsirup + Aroma + Farbstoff');
await standAt('mixer');
ok(await E(() => __cc.lab.use(__cc.lab.byType('mixer')[0]).ok && __cc.lab.mini?.type === 'mixer'), 'Rühr-Minispiel gestartet');
await E(() => { window.__ctl = setInterval(() => { const M = __cc.lab.mini; if (M?.type === 'mixer' && M.v < (M.lo + M.hi) / 2 - .02) __cc.lab.press(); }, 40); });
await W(4000); await page.screenshot({ path: path.join(out, '06-mischstation.png') }); console.log('  📷 ' + path.join(out, '06-mischstation.png'));
await until(() => !__cc.lab.mini, 40000, 'Mischstation fertig');
await E(() => clearInterval(window.__ctl));
const drops = await E(() => __ofKey('b:drops').map(i => __cc.lab.quality(i)));
ok(drops.length === 1 && drops[0] >= .75, 'b:drops (Neon Drops) entstanden, Qualität ' + Math.round((drops[0] || 0) * 100) + ' %');

// ---------- Strecken: Zwischenprodukt + Füllstoff → 2 Stück, Qualität × CUT_Q ----------
const cut0 = await E(() => { const it = __mk('b:ice', null, .9), st = __cc.lab.byType('mixer')[0]; const a = __cc.lab.insert(st, it), b = __cc.lab.insert(st, __mk('i:filler')); return { a, b, mode: __cc.lab.mode(st)?.m, n: __ofKey('b:ice').length }; });
ok(cut0.a && cut0.b && cut0.mode === 'cut', 'Strecken: Blue Ice + Füllstoff Chalk → Modus cut');
ok(await E(() => __cc.lab.use(__cc.lab.byType('mixer')[0]).ok && !__cc.lab.mini), 'Strecken läuft ohne Minispiel');
await E(() => { __cc.timeScale = 4; });
await until(() => __ofKey('b:ice').length === 2, 30000, 'gestreckt');
await E(() => { __cc.timeScale = 1; });
const cut = await E(() => __ofKey('b:ice').map(i => +__cc.lab.quality(i).toFixed(3)));
ok(cut.length === 2 && cut.every(q => Math.abs(q - .63) < .011), 'Strecken: 2× b:ice, Qualität 90 % × 0,7 = ' + JSON.stringify(cut));

// ---------- Packtisch mit Vakuumierer (+1) und Analysegerät (Prime ab 72 %) ----------
const pack = async (key, pick) => {
  const r = await E(([key, pick]) => { const its = __ofKey(key).sort((a, b) => (__cc.lab.quality(a) - __cc.lab.quality(b)) * (pick === 'low' ? 1 : -1)); const st = __cc.lab.byType('packtable')[0];
    const a = __cc.lab.insert(st, its[0]), b = __cc.lab.insert(st, __mk('i:bags')); __cc.lab.hold(true); return a && b; }, [key, pick]);
  await until(() => !Object.keys(__cc.lab.state().stations.find(s => s.type === 'packtable').load).length, 15000, 'abgepackt ' + key);
  await E(() => __cc.lab.hold(false)); await W(300);
  return r;
};
await standAt('packtable', 1.5);
const ana = await E(() => __cc.lab.state().primeQ);
ok(Math.abs(ana - .72) < 1e-6, 'Analysegerät: Prime-Grenze ' + Math.round(ana * 100) + ' %');
ok(await pack('b:wax', 'high'), 'Packtisch: Amber Wax + Verpackung');
await pack('b:caps', 'high'); await pack('b:drops', 'high'); await pack('b:ice', 'high');
const after = await E(() => __drugs());
ok(after['d:wax_p'] === 6, `Vakuumierer: 6 statt 5 je Zwischenprodukt (d:wax_p ${after['d:wax_p']})`);
ok(after['d:caps_p'] === 6 && after['d:drops_p'] === 6, `Violet Cap Prime ${after['d:caps_p']}, Neon Drops Prime ${after['d:drops_p']}`);
ok(after['d:ice'] === 6 && !after['d:ice_p'], `gestreckte Ware nie Prime: d:ice ${after['d:ice']}`);
await shot('07-packtisch', await stView('packtable', 1.4, 1.8));
ok(await E(() => ['d:wax', 'd:wax_p', 'd:caps_p', 'd:drops'].every(k => __cc.eco.shopSellable?.(k) !== false && (__cc.eco.wareValue?.(k) ?? __cc.eco.shopPrice?.(k) ?? 1) > 0)), 'neue Ware hat einen Preis');

// ---------- Laborant: belädt + bedient den Extraktor ohne Minispiel (feste Qualität, nie Prime), packt ab ----------
await E(() => { for (const it of [...__cc.items.map.values()]) if (/^[bd]:/.test(it.key) && it.state === 'free') __cc.items.remove(it); });   // nur das, was der Laborant macht
const lab0 = await E(() => {
  const Z = __cc.zones, L = __cc.lab, ls = Z.xslots().filter(s => !s.st.shop && L.inLab(s.p.clone().setY(1)));
  const s = ls.find(s => !Z.itemsIn(s).length); if (!s) return { err: 'kein freies Laborfach', n: ls.length };
  Z.labelSlot(s.id, 'b:haze'); for (let j = 0; j < 2; j++) Z.placeInto(s.id, __mk('b:haze', null, .9));
  const s2 = ls.find(x => x !== s && !Z.itemsIn(x).length); Z.labelSlot(s2.id, 'i:solv'); Z.placeInto(s2.id, __mk('i:solv'));
  const s3 = ls.find(x => x !== s && x !== s2 && !Z.itemsIn(x).length); Z.labelSlot(s3.id, 'i:bags'); Z.placeInto(s3.id, __mk('i:bags'));
  return { labSlots: ls.length, ok: __cc.eco.hire('chemist').ok };
});
ok(lab0.ok, 'Laborant eingestellt, Zutaten im Laborregal: ' + JSON.stringify(lab0));
await E(() => { __cc.timeScale = 4; });
await until(() => __ofKey('b:wax').length >= 1 || __ofKey('d:wax').length >= 1, 120000, 'Laborant macht Amber Wax');
await E(() => { __cc.timeScale = 1; });
{ const g = await E(() => { const w = __cc.staff.workers.find(w => w.role === 'chemist'); return w ? { p: [w.pos.x + 1.8, 1.9, w.pos.z + 1.4], l: [w.pos.x, 1.0, w.pos.z] } : null; }); if (g) await shot('09-laborant', g); }
const cq = await E(() => __ofKey('b:wax').map(i => +__cc.lab.quality(i).toFixed(2)));
ok(!cq.length || cq.every(q => Math.abs(q - .62) < .02), 'Laborant: feste Qualität 62 % ' + JSON.stringify(cq));
await E(() => { __cc.timeScale = 4; });
await until(() => __ofKey('d:wax').length >= 6, 120000, 'Laborant packt ab');
await E(() => { __cc.timeScale = 1; });
const cw = await E(() => ({ d: __ofKey('d:wax').length, p: __ofKey('d:wax_p').length }));
ok(cw.d === 6 && !cw.p, `Laborant: ${cw.d}× d:wax, nie Prime`) || console.log('  ' + JSON.stringify(await E(() => ({ drugs: __drugs(), w: __cc.staff.workers.filter(w => w.role === 'chemist').map(w => [w.jobKind, w.note, w.carry.map(i => i.key)]) }))));

// ---------- Verkäufer füllt den Laden aus dem Labor nach (Geheimtür offen) ----------
const sh0 = await E(() => { const b = ['shop'].map(id => __cc.buyUpgrade(id).ok); for (const c of [...__cc.shop.customers]) __cc.shop._drop(c); return { b, hire: __cc.eco.hire('clerk').ok, slots: __cc.shop.slots().length }; });
ok(sh0.b[0] && sh0.hire && sh0.slots > 0, 'Laden + Verkäufer: ' + JSON.stringify(sh0));
await E(() => { __cc.timeScale = 4; __cc.lab.setDoor(true); });
await until(() => __cc.shop.stockItems().some(i => i.key === 'd:wax'), 150000, 'Verkäufer räumt Amber Wax in den Laden');
await E(() => { __cc.timeScale = 1; });
const rs = await E(() => ({ shop: __cc.shop.stockItems().filter(i => i.key === 'd:wax').length, total: __ofKey('d:wax').length }));
ok(rs.shop > 0 && rs.total === 6, `Nachschub: ${rs.shop}× Amber Wax im Laden, Bilanz ${rs.total}/6`);

// neue Sorten im Regal: je Sorte ein Fach (durchsichtige Päckchen)
const rk = await E(() => { const Z = __cc.zones, ss = Z.slots().filter(s => !Z.itemsIn(s).length).slice(0, 6), ks = ['d:wax', 'd:wax_p', 'd:caps', 'd:caps_p', 'd:drops', 'd:drops_p'], n = [];
  ss.forEach((s, i) => { Z.labelSlot(s.id, ks[i]); for (let j = 0; j < 6; j++) Z.placeInto(s.id, __mk(ks[i])); n.push(Z.itemsIn(s).filter(it => it.key === ks[i]).length); });
  return { ids: ss.map(s => s.id), n }; });
ok(rk.n.length === 6 && rk.n.every(n => n >= 4), 'Regal: neue Sorten je Fach ' + JSON.stringify(rk.n));
await W(1200);
await shot('08-regal', await E(ids => { const a = __cc.zones.slot(ids[0]), b = __cc.zones.slot(ids[Math.min(2, ids.length - 1)]), c = a.p.clone().lerp(b.p, .5); return { p: c.clone().addScaledVector(a.front, 1.6).setY(c.y + .6).toArray(), l: c.toArray() }; }, rk.ids));

// ---------- Speichern/Laden: Erweiterung, Helfer, Laborant, Pilzkammer mitten im Wachsen ----------
await E(() => { __in('shroom', 'i:spores'); __in('shroom', 'i:substr'); __cc.lab.use(__cc.lab.byType('shroom')[0]); __in('extractor', 'b:haze', .8); });
await W(800);
const sv = await E(() => { const n0 = __drugs(); __cc.save('3'); __cc.load('3'); const L = __cc.lab;
  return { n0, n1: __drugs(), ext: L.ext(), wing: L.opt.find(x => x.name === 'wing')?.g.visible, types: L.st.length, shroom: L.byType('shroom')[0]?.S.phase,
    load: L.byType('extractor')[0]?.S.load, chem: __cc.eco.staffCount?.('chemist') }; });
ok(sv.ext && sv.wing && sv.types === 13, `nach dem Laden: Erweiterung + 13 Stationen (${sv.types})`);
ok(sv.shroom === 'grow' && sv.load?.['b:haze'] === 1, 'Pilzkammer wächst weiter, Extraktor-Beladung bleibt: ' + JSON.stringify(sv.load));
ok(sv.chem === 1, 'Laborant bleibt eingestellt');
ok(JSON.stringify(Object.entries(sv.n0).sort()) === JSON.stringify(Object.entries(sv.n1).sort()), 'Warenbilanz vor/nach dem Laden gleich');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'LAB2 FAIL' : 'LAB2 OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
