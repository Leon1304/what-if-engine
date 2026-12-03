// Personal-Test im headless Chromium: alle 4 Rollen einstellen, Etiketten, Bestellung + Schacht → Lagerist räumt ein → Monteur baut →
// Auftrag annehmen → Monteur rüstet nach, Packer packt + versiegelt → Fahrer lädt + schickt los → bezahlt. Zeitraffer über app.timeScale.
// Monteur baut nur für offene Aufträge (Regel fitter.orders, Standard): ohne Auftrag bleiben Bausätze liegen, keine Überproduktion,
// zwei Monteure an zwei Werkbänken bauen nicht doppelt für denselben Bedarf.
// Prüft laufend: Mengenbilanz (nichts verloren/doppelt), keine Figur > 5 s ohne Fortschritt, keine Figur in Möbeln/Wänden; dazu Speichern/Laden
// mit getragener Ware, Hinweiszeile beim Anschauen, Streik. Bilder nach work/crate-staff/.
//   node crate/tools/staff-test.mjs [ausgabeordner]   → endet mit STAFF OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-staff'); fs.mkdirSync(out, { recursive: true });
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
const until = async (f, ms, what, arg = null) => { try { await page.waitForFunction(f, arg, { timeout: ms, polling: 100 }); return true; } catch (e) { ok(false, 'Zeitüberschreitung: ' + what); console.log('  ' + JSON.stringify(await E(() => __cc.staff.info()))); return false; } };
// Bild einer Figur: Spiel anhalten, Kamera seitlich vor die Figur
const shotOf = async (name, sel, ang = .75) => {
  const r = await E(([sel, ang]) => {
    const w = __cc.staff.workers.find(new Function('w', 'return ' + sel)); if (!w) return null;
    __cc.pause(true); const c = __cc.camera, h = w.heading + ang, d = 2.6;
    c.position.set(w.pos.x + Math.sin(h) * d, 1.75, w.pos.z + Math.cos(h) * d); c.lookAt(w.pos.x, .95, w.pos.z);
    return { role: w.role, task: w.task, act: w.act?.kind || null, carry: w.carry.length, case: !!w.case };
  }, [sel, ang]);
  if (!r) { ok(false, 'keine Figur für Bild ' + name); await E(() => __cc.pause(false)); return; }
  await W(350); await page.screenshot({ path: path.join(out, name + '.png') }); console.log('  📷 ' + path.join(out, name + '.png') + ' ' + JSON.stringify(r));
  await E(() => __cc.pause(false));
};
// sobald eine Figur passt, sofort anhalten – sonst kann sie bis zum Bild (nächster Aufruf) schon wieder stehen/abgelegt haben
const waitShot = async (name, sel, ms, ang) => { if (await until(new Function('const ok = __cc.staff.workers.some(w => ' + sel + '); if (ok) __cc.pause(true); return ok;'), ms, 'Bild ' + name)) await shotOf(name, sel, ang); };

await page.goto(URL0);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  const P = __cc.player; P.enabled = false; P.sync = () => {}; P.spawn(new __cc.camera.position.constructor(-14, 0, 9.4), 0);   // Spieler im Büro, aus dem Weg
  __cc.eco.S.money = 500000; __cc.eco.S.xp = 20000;
  window.__hire = ['stocker', 'fitter', 'packer', 'trucker'].map(r => __cc.eco.hire(r).ok);
  // Prüfungen je Spielschritt: Mengenbilanz, Figur in fester Kollision
  const S = __cc.staff, up = S.update.bind(S);
  window.__chk = { inside: [], dup: 0, frames: 0, stuck: [] };
  S.update = dt => {
    up(dt); const K = window.__chk; K.frames++;
    for (const w of S.workers) if ((w.np || 0) > 4 && K.stuck.length < 10) K.stuck.push([w.role, w.task, +w.np.toFixed(1), w.blockedBy === 'player' ? 'player' : w.blockedBy?.role || null, +w.pos.x.toFixed(2), +w.pos.z.toFixed(2), w.path ? w.path.length : 0]);
    for (const w of S.workers) if (!w.sit && !S.nav.free(w.pos, .15)) { if (K.inside.length < 20) K.inside.push([w.role, w.task, +w.pos.x.toFixed(2), +w.pos.z.toFixed(2)]); }
    const seen = new Set(); for (const w of S.workers) for (const it of w.carry) { if (seen.has(it.id) || it.state !== 'staff' || __cc.items.map.get(it.id) !== it) K.dup++; seen.add(it.id); }
  };
  // Grundeinheiten: Bausatz und Waffe zählen als dieselbe Waffe, angebaute Mods als Mod
  window.__bal = () => {
    const u = {}, add = (k, n = 1) => { u[k] = (u[k] || 0) + n; }, unit = (key, mods) => { const [t, id] = key.split(':'); if (t === 'e') return;   // Leergut entsteht beim Bauen (eigene Bilanz im tray-test)
    if (t === 'p') { const wid = id.split('.')[0]; add('W:' + wid, 1 / window.__NP[wid]); } else add(t === 'k' || t === 'w' ? 'W:' + id : key); for (const m of mods || []) add('m:' + m); };   // Einzelteile anteilig
    for (const b of __cc.stations.benches) if (b.parts) add('W:' + b.parts.wid, b.parts.have.length / window.__NP[b.parts.wid]);
    for (const it of __cc.items.map.values()) if (it.state !== 'gone') unit(it.key, it.mods);
    for (const C of __cc.cases.all()) if (C.sealed) for (const c of C.contents) unit(c.key, c.mods);
    for (const b of __cc.stations.benches) if (b.asm) add('W:' + b.asm.wid);
    for (const q of __cc.stations.chuteQueue) unit(q.key, q.mods);
    for (const k in u) u[k] = Math.round(u[k] * 1000) / 1000;   // Einzelteile: 7 × 1/7 = 1
    return u;
  };
});
ok((await E(() => window.__hire)).every(Boolean), 'alle 4 Rollen eingestellt');
await W(500);
ok(await E(() => __cc.staff.workers.length === 4 && __cc.staff.workers.every(w => w.model)), 'vier Figuren aus staff.glb: ' + (await E(() => __cc.staff.workers.map(w => w.name + '/' + w.role).join(', '))));
ok(await E(() => __cc.staff.nav.nodes.filter(n => n.ok).length > 10), 'Laufwege-Netz: ' + (await E(() => __cc.staff.nav.nodes.filter(n => n.ok).length + ' Knoten')));
await E(async () => { const D = await import('./js/data.js'); window.__NP = Object.fromEntries(Object.keys(D.WEAPONS).map(w => [w, D.partsOf(w).length])); });
const NPK = await E(() => __NP.kestrel);
await E(() => { __cc.zones.labelSlot('rack_1:slot_1_1', 'k:kestrel'); __cc.zones.labelSlot('rack_2:slot_1_0', 'a:a9'); });
const EXP = { 'W:kestrel': 2, 'W:vexp9': 2, 'a:a9': 3, 'a:a762': 2, 'm:reddot': 2, 'c:bucket': 1, 'c:mop': 1 };   // + Putzzeug der Putzecke (ab Spielbeginn, Personal fasst es nicht an)
const ord = await E(() => __cc.order({ 'k:kestrel': 2, 'w:vexp9': 2, 'a:a9': 3, 'a:a762': 2, 'm:reddot': 2 }));
ok(ord.ok, 'bestellt');
await E(() => { __cc.timeScale = 4; });
await until(() => __cc.stations.chuteQueue.length === 9 + 2, 30000, 'Lieferung');   // 2 Teilesatz-Tabletts (je ein Stück)
await E(() => __cc.stations.releaseChute());
const balOk = async label => { const b = await E(() => window.__bal()); const good = Object.keys(EXP).every(k => b[k] === EXP[k]) && Object.keys(b).every(k => EXP[k]); return ok(good, 'Mengenbilanz ' + label + ': ' + JSON.stringify(b)); };
// Kestrel-Zähler: fertige Waffen (lose, im Fach, in Kisten) und alles „in Arbeit“ (Montage, Tablett, Fächer, Teile-Ablage, getragene Bausätze)
await E(() => { window.__kest = () => {
  const A = __cc; let made = 0, kits = 0, prog = 0;
  for (const it of A.items.map.values()) { if (it.state === 'gone') continue; if (it.key === 'w:kestrel') made++; if (it.key === 'k:kestrel' && it.state !== 'staff' && it.slot >= 0) kits++; }
  for (const C of A.cases.all()) if (C.sealed) made += C.contents.filter(c => c.key === 'w:kestrel').length;
  for (const b of A.stations.benches) { if (b.asm?.wid === 'kestrel') prog++; else if (b.cur && !b.cur.used && b.cur.wid === 'kestrel') prog++; prog += (b.bays || []).filter(x => x?.key === 'k:kestrel').length; if (b.parts?.wid === 'kestrel' && !b.asm) prog++; }
  for (const w of A.staff.workers) prog += w.carry.filter(x => x.key === 'k:kestrel').length;
  return { made, kits, prog, fit: A.staff.workers.filter(w => w.role === 'fitter').map(w => w.jobKind || 'none') };
}; });
// Bilder unterwegs
await waitShot('02-tragen', "w.role === 'stocker' && w.carry.length >= 2 && w.speedNow > 1", 60000);
// Lagerist fertig: Haufen leer, Etiketten beachtet
await until(() => __cc.staff._padItems(null).length === 0 && __cc.staff.workers.every(w => !w.carry.length) && !__cc.stations.chuteQueue.length, 120000, 'Lagerist räumt ein');
const lab = await E(() => ({ a9: __cc.zones.slots().filter(s => s.label === 'a:a9').reduce((n, s) => n + __cc.zones.itemsIn(s).filter(i => i.key === 'a:a9').length, 0), stock: __cc.zones.stock() }));   // jedes 9-mm-Fach (auch Start-Etiketten)
ok(lab.a9 === 3, 'Munition 9 mm im etikettierten Fach (' + lab.a9 + '/3)');
await balOk('nach Einräumen');
// ohne Auftrag: Monteur baut nichts, Bausätze bleiben im Fach
await W(5000);
const k0 = await E(() => window.__kest());
ok(k0.made === 0 && k0.prog === 0 && k0.kits === 2 && k0.fit.every(j => j === 'idle' || j === 'none'), 'ohne Auftrag baut der Monteur nichts (Bausätze bleiben liegen) ' + JSON.stringify(k0));
// Auftrag annehmen (2× Kestrel + Rotpunkt) → Monteur baut genau 2 und rüstet nach, Packer packt
const acc = await E(() => { const o = __cc.eco.offers().find(o => o.tutorial) || __cc.eco.offers()[0]; return __cc.acceptOffer(o.id); });
ok(acc.ok, 'Auftrag angenommen #' + acc.contract?.id);
await waitShot('01-laufen', "w.role === 'fitter' && w.speedNow > 1.5 && !w.act", 60000);
await waitShot('03-werkbank', "w.role === 'fitter' && (w.act?.kind === 'screw' || w.act?.kind === 'hammer')", 90000, Math.PI - .7);
// Speichern/Laden, während jemand Ware trägt
if (await until(() => __cc.staff.workers.some(w => w.carry.length && w.role === 'packer'), 60000, 'Packer trägt')) {
  const r = await E(() => { const before = window.__bal(), carried = __cc.staff.workers.reduce((s, w) => s + w.carry.length, 0); __cc.save('stafftest'); __cc.load('stafftest');
    return { before, after: window.__bal(), carried, n: __cc.staff.workers.length, still: __cc.staff.workers.reduce((s, w) => s + w.carry.length, 0), res: __cc.staff.res.size }; });
  const srt = o => JSON.stringify(Object.keys(o).sort().map(k => [k, o[k]]));
  ok(srt(r.before) === srt(r.after) && r.n === 4 && r.still === 0 && r.res === 0, `Speichern/Laden mit ${r.carried} getragenen Teilen: Bilanz gleich, Ware vor der Figur abgelegt, Reservierungen leer` + (srt(r.before) === srt(r.after) ? '' : ' ' + srt(r.before) + ' → ' + srt(r.after)) + ` (${r.n} Figuren, ${r.still} getragen, ${r.res} Reservierungen)`);
  await E(() => { const S = __cc.staff, up = S.update; void up; });
}
await until(() => __cc.cases.all().some(C => C.sealed), 240000, 'Packer versiegelt die Kiste');
{ const k = await E(() => window.__kest()); ok(k.made === 2 && k.kits === 0 && k.prog === 0, 'Monteur: genau 2 Kestrel für den Auftrag gebaut ' + JSON.stringify(k)); }
ok(await E(() => __cc.cases.all().some(C => C.sealed && C.contents.some(c => c.key === 'w:kestrel' && c.mods.includes('reddot')))), 'Kiste enthält Kestrel + Rotpunkt (Monteur hat nachgerüstet)');
await balOk('versiegelt');
await waitShot('04-kiste', "w.role === 'trucker' && w.case && w.speedNow > .5", 90000);
await until(() => __cc.eco.S.trucks[0].status === 'out', 120000, 'Fahrer lädt und schickt los');
ok(await E(() => __cc.eco.S.trucks[0].status === 'out'), 'Lkw unterwegs');
const d0 = await E(() => __cc.eco.S.stats.delivered);
await until(() => __cc.eco.S.stats.delivered > 0, 120000, 'Auftrag bezahlt');
ok(await E(() => __cc.eco.S.stats.delivered) > d0, 'Auftrag ausgeliefert und bezahlt');
// Pausenecke
// sitzen, wo der Stuhl vom Wegenetz aus erreichbar ist; sonst (Stuhl eingebaut, z. B. Leergut-Box schließt die Lücke am Pausentisch) daneben stehen
await until(() => __cc.staff.workers.every(w => { const sp = __cc.staff._breakSpot(w); return sp.sit ? w.sit && w.sit.k >= 1 : w.act?.kind === 'coffee' && w.pos.distanceTo(sp.p) < .5; }), 90000, 'alle in der Pausenecke');
const brk = await E(() => __cc.staff.workers.map(w => { const sp = __cc.staff._breakSpot(w); return { role: w.role, sit: !!sp.sit, reach: __cc.staff._reach(sp.stand || sp.p) }; }));
ok(brk.every(b => b.reach), 'Pausenplätze vom Wegenetz aus erreichbar (' + brk.map(b => b.role + (b.sit ? ' sitzt' : ' steht')).join(', ') + ')');
await E(() => { __cc.pause(true); const c = __cc.camera; c.position.set(-11.2, 1.8, 4.3); c.lookAt(-13.9, .8, 2.4); }); await W(350);
await page.screenshot({ path: path.join(out, '05-pause.png') }); console.log('  📷 ' + path.join(out, '05-pause.png'));
// Hinweiszeile beim Anschauen
const pr = await E(() => { const w = __cc.staff.workers[0], c = __cc.camera; c.position.set(w.pos.x + 2, 1.5, w.pos.z + .6); c.lookAt(w.pos.x, 1.0, w.pos.z); c.updateMatrixWorld(true); __cc.interact.aim(); return { P: __cc.interact.prompt(), names: __cc.staff.workers.map(x => x.name) }; });
ok(pr.names.some(n => pr.P.title?.startsWith(n + ' · ')) && !!pr.P.sub, 'Hinweis beim Anschauen: ' + pr.P.title + ' – ' + pr.P.sub);
await E(() => __cc.pause(false));
// Streik
await E(() => { window.__m = __cc.eco.S.money; __cc.eco.S.money = -100; });
await until(() => __cc.staff.workers.every(w => w.task === 'strike' && w.bubbleTxt), 20000, 'Streik');
ok(true, 'Streik: alle in der Pausenecke mit Sprechblase');
await E(() => { __cc.eco.S.money = window.__m; });
await until(() => __cc.staff.workers.every(w => w.task !== 'strike'), 20000, 'Streik vorbei');
// Nur für Aufträge mit zwei Monteuren an zwei Werkbänken: 3 Bausätze im Fach, Auftrag über 1 Kestrel → genau 1 gebaut, 2 bleiben liegen
await E(() => { const A = __cc; A.buyUpgrade('z_workshop'); A.buyUpgrade('bench2'); A.eco.S.staff.fitter = 2; A.refresh(); A.timeScale = 4; });
await until(() => __cc.stations.benches.length >= 2 && __cc.staff.workers.filter(w => w.role === 'fitter').length === 2, 20000, 'zweite Werkbank + zweiter Monteur');
const put = await E(() => { const A = __cc, sl = A.zones.slots().find(s => s.label === 'k:kestrel'); let n = 0; for (let i = 0; i < 3; i++) { const it = A.items.create('k:kestrel'); if (A.zones.placeInto(sl.id, it)) n++; } return n; });
ok(put === 3, '3 Kestrel-Bausätze ins Fach gelegt');
await W(5000);
const k1 = await E(() => window.__kest());
ok(k1.made === 0 && k1.prog === 0 && k1.kits === 3, 'ohne Bedarf: beide Monteure lassen die Bausätze liegen ' + JSON.stringify(k1));
await E(() => { window.__kmax = 0; window.__kmaxT = setInterval(() => { const k = window.__kest(); window.__kmax = Math.max(window.__kmax, k.made + k.prog); }, 50); });
const acc2 = await E(() => { const o = __cc.eco.offers()[0]; o.lines = [{ key: 'w:kestrel', mods: [], qty: 1 }]; return __cc.acceptOffer(o.id); });
ok(acc2.ok, 'Auftrag über 1 Kestrel angenommen #' + acc2.contract?.id);
await until(() => { const k = window.__kest(); return k.made >= 1 && !k.prog; }, 120000, 'ein Kestrel gebaut');
await W(8000);
const k2 = await E(() => { clearInterval(window.__kmaxT); return { ...window.__kest(), max: window.__kmax }; });
ok(k2.made === 1 && k2.max === 1 && k2.kits === 2, 'Bedarf 1 → genau 1 gebaut, nie 2 gleichzeitig in Arbeit, 2 Bausätze liegen noch ' + JSON.stringify(k2));
// Spieler legt Tabletts ohne Auftrag an die Werkbank (Platte + Fach): Monteur baut sie nicht zusammen (Leon 03.12.2026: „sind wirklich weg“)
const pl = await E(() => { const A = __cc, b = A.stations.benches[0]; const r = []; for (let i = 0; i < 2; i++) r.push(A.stations.addTray(b, A.items.create('k:vexp9'))); return r; });
await W(10000);
const pv = await E(() => { const A = __cc, b = A.stations.benches[0]; return { cur: b.cur && !b.cur.used ? b.cur.wid : null, bays: b.bays.filter(x => x?.key === 'k:vexp9').length, built: [...A.items.map.values()].filter(it => it.key === 'w:vexp9' && it.state !== 'gone').length }; });
ok(pl.join() === 'cur,bay' && pv.cur === 'vexp9' && pv.bays === 1, 'ohne Auftrag: Tabletts des Spielers auf Platte/Fach bleiben liegen ' + JSON.stringify({ pl, ...pv }));
await E(() => { const A = __cc, b = A.stations.benches[0]; for (const it of b.bays.filter(x => x?.key === 'k:vexp9')) { A.stations.releaseBench(it); A.items.remove(it); } A.stations._closeCur(b); });
// Regel aus → Monteure bauen wieder auf Vorrat
await E(() => __cc.eco.setRule('fitter', { orders: false }));
await until(() => window.__kest().kits < 2, 60000, 'Regel aus: Monteur baut auf Vorrat');
ok(true, 'Regel „nur für Aufträge“ aus: Monteur baut wieder auf Vorrat');
await E(() => __cc.eco.setRule('fitter', { orders: true }));
// Gesamtprüfungen
const K = await E(() => ({ ...window.__chk, maxStuck: __cc.staff.stats.maxStuck }));
ok(K.maxStuck < 5, `keine Figur steckt fest (max. ${K.maxStuck.toFixed(1)} s ohne Fortschritt)` + (K.stuck.length ? ' ' + JSON.stringify(K.stuck) : ''));
ok(!K.inside.length, `keine Figur in Möbeln/Wänden (${K.frames} Schritte geprüft)` + (K.inside.length ? ' ' + JSON.stringify(K.inside) : ''));
ok(!K.dup, 'keine Ware doppelt getragen');
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'STAFF FAIL' : 'STAFF OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
