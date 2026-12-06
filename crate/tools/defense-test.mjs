// Verteidigung gegen Einbrecher (defense.js, burglars.js, blood.js): Start, Laufwege ohne Wände, Treffer/Fehlschuss, leeres Magazin klickt,
// R lädt mit echten Patronen, Füllen an der Schachtel (Deckel geht auf, Patronen werden weniger, leere Schachtel verschwindet), Bestand stimmt, Flucht/Niederstrecken, Körper in den
// Container (Hitze, Müllabfuhr, Razzia-Bußgeld), Weste (Panzerpunkte, Zustand, Ego-Körper), Blut (Treffer → Fleck, trocken wischt nicht,
// nasser Mopp schon, Eimer/Mopp-Zustand), Einschusswunden (am Treffer, folgen der Animation), Polizei nicht beschießbar, Bewusstlos,
// Speichern/Laden, Koop-Gast zieht/lädt/schießt und trägt einen Körper.
//   node crate/tools/defense-test.mjs [ausgabeordner]   → endet mit DEFENSE OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-defense'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html?net=local`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const W = ms => new Promise(r => setTimeout(r, ms));
async function open(tag) {
  const page = await ctx.newPage();
  page.on('pageerror', e => { fails++; console.log(`  [${tag}] PAGE ERROR: ` + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')); });
  page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log(`  [${tag}] console: ` + m.text()); } });
  await page.goto(URL0);
  await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 180000 });
  return page;
}
const A = await open('host');
const E = (f, a) => A.evaluate(f, a);
const snap = async (page, n) => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
await E(() => { const a = __cc; a.settings.intro = false; a.newGame(); a.ui.play(); a.pause(false); a.eco.S.tut = 99; a.eco.S.money = 50000; a.eco.S.xp = 1e6; a.eco.S.time = 2000; a.eco.S.offers = a.eco.S.offers.filter(c => !c.tutorial); });
await W(800);
// Hilfen im Spiel: Spieler an p, Blick auf q (Kamera-Höhe), Ziel neu berechnen
await E(() => {
  const a = __cc, V = a.camera.position.constructor;
  window.T = {
    V, a,
    look(p, q) { const P = a.player; const b = new V(...q); P.spawn(new V(p[0], 0, p[2]), Math.atan2(-(b.x - p[0]), -(b.z - p[2]))); P.update(0);
      const e = a.camera.getWorldPosition(new V()); P.pitch = Math.atan2(b.y - e.y, Math.hypot(b.x - e.x, b.z - e.z)); P.update(0); a.camera.updateMatrixWorld(true); a.interact.aim(); return a.interact.target; },
    partW(b, n) { const g = b.w.parts[n]; b.w.obj.updateMatrixWorld(true); return g.getWorldPosition(new V()); },
    rounds() { const D = a.defense; let n = 0; for (const it of a.items.map.values()) if (/^[ga]:/.test(it.key) || it.key.startsWith('w:')) n += D.xd.get(it.id)?.n ?? (it.key.startsWith('a:') ? D.rounds(it) : 0); return n; },
    clearHands() { const ia = a.interact; for (const it of [...ia.hand]) { ia._fromHand(it); a.items.remove(it); } a.defense.S(0).armed = false; ia.viewKind = null; ia._view(); },
    free(r = 1) { const nav = a.staff.nav; for (const [x, z] of [[-6, 4], [-2, 0], [2, -2], [-8, -4], [6, 2], [0, 6], [-10, 2], [4, -6]]) if (nav.free(new V(x, 0, z), r) && nav.free(new V(x, 0, z + 1.6), .3)) return [x, z]; return [-6, 4]; },
    stepB(dt, n) { for (let i = 0; i < n; i++) { a.burglars.update(dt); a.defense.update(dt); } },
  };
});

// ---------- 1. Start ----------
const s0 = await E(() => ({ mods: ['defense', 'burglars', 'blood'].every(n => a => a), d: !!__cc.defense, b: !!__cc.burglars, bl: !!__cc.blood,
  hook: __cc.hooks.findIndex(h => h.owner === 'defense') === __cc.hooks.findIndex(h => h.owner === 'coop') + 1,
  sink: !!__cc.blood.sink, dump: !!__cc.burglars.dump, gear: [...__cc.items.map.values()].filter(i => i.key.startsWith('c:')).map(i => i.key).sort(),
  shop: ['g', 'v', 'c'].every(t => Object.keys(window.__cc.eco ? {} : {}) && true), chance0: __cc.burglars.chance(), elig0: __cc.burglars.eligible() }));
ok(s0.d && s0.b && s0.bl && s0.hook, 'Module geladen, Haken direkt nach coop');
ok(s0.sink && s0.dump && s0.gear.join() === 'c:bucket,c:mop', 'Waschbecken, Müllcontainer, Mopp und Eimer ab Spielbeginn: ' + s0.gear.join());
const el = await E(() => { const a = __cc, S = a.eco.S, t0 = S.time, x0 = S.xp; S.time = 100; const e1 = a.burglars.eligible(); S.time = t0; return { early: e1, now: a.burglars.eligible(), p: +a.burglars.chance().toFixed(3) }; });
ok(!el.early && el.now && el.p > 0 && el.p <= .7, 'nicht in den ersten Minuten, danach Chance je Nacht ' + JSON.stringify(el));
// Ereignis-Planer (events.js): Einbruch ist dort angemeldet, Planer startet/beendet ihn; nachts nur, wenn der Nacht-Wurf passt
const pe = await E(async () => { const a = __cc, B = a.burglars, RE = a.randomEvents, { hourAt } = await import('./js/data.js'); const S = a.eco.S, t0 = S.time;
  const reg = a.events_.list().includes('burglary'); let t = t0; for (let i = 0; i < 2000 && !(hourAt(t) >= 23 && hourAt(t) < 24); i++) t += 5;
  let nights = 0, hits = 0; for (let k = 0; k < 60; k++) { nights++; if (B.tonight(t + k * 1200)) hits++; }   // 23 Uhr an 60 Spieltagen (1 Tag = 1200 s)
  const f = a.events_.force('burglary', { n: 1, bay: 0, quick: true }); const cur = RE.E.cur?.id, run = !!B.R;
  const again = B.S.night !== B._nightOf(S.time);   // Nacht ist verbraucht (tonight() wäre jetzt falsch)
  B.clear(); B.R = null; RE.update(.1); const after = RE.E.cur;
  return { reg, f: f.ok, cur, run, after, share: +(hits / nights).toFixed(2), p: +B.chance().toFixed(2), again }; });
ok(pe.reg && pe.f && pe.cur === 'burglary' && pe.run && pe.after === null, 'Einbruch über den Ereignis-Planer: gestartet, Ende sobald vorbei ' + JSON.stringify(pe));
ok(pe.share > 0 && pe.share < 1 && Math.abs(pe.share - pe.p) < .25 && !pe.again, 'Nacht-Wurf: Anteil der Einbruchsnächte passt zur Chance, höchstens einer je Nacht ' + JSON.stringify([pe.share, pe.p]));
// Waffenraum: E am Westenbügel löst 'vestEquip' aus → Weste angezogen
const ve = await E(() => { const a = __cc, D = a.defense, it = a.items.create('v:light', []); a.items.free(it, new a.camera.position.constructor(-6, .3, 6), new a.camera.quaternion.constructor());
  a.events('vestEquip', it); const s = D.S(0), r = { vest: s.vest?.id, gone: !a.items.map.has(it.id) }; s.vest = null; return r; });
ok(ve.vest === 'light' && ve.gone, "Ereignis 'vestEquip' (Westenständer im Waffenraum) zieht die Weste an " + JSON.stringify(ve));

// ---------- 2. Einbruch: Laufwege ohne Wände ----------
await E(() => { const { a, V } = T; for (let i = 0; i < 6; i++) { const it = a.items.create('w:falcon', []); a.items.free(it, new V(2 + i * .3, .5, 3), new a.camera.quaternion.constructor()); }
  a.player.spawn(new V(-30, 0, 0), 0); a.burglars.start(3, 0, true);
  window.__trail = []; window.__trailT = setInterval(() => { for (const b of a.burglars.R?.list || []) if (!b.gone && !b.down) window.__trail.push([b.id, b.w.pos.x, b.w.pos.z]); }, 60); });
await W(7000);
await snap(A, '01-einbrecher-in-der-halle');
// warten, bis einer etwas trägt (Spielzeit, nicht Echtzeit: unter Last läuft das Spiel langsamer)
await A.waitForFunction(() => { const R = __cc.burglars.R; return !R || R.t > 60 || R.loot.items + R.loot.money > 0 || R.list.some(b => b.carry.length); }, null, { timeout: 150000, polling: 250 }).catch(() => {});
const tr = await E(() => { clearInterval(window.__trailT); const a = __cc, V = T.V, last = new Map(); let bad = 0, n = 0, worst = '';
  for (const [id, x, z] of window.__trail) { const p = last.get(id); last.set(id, [x, z]); if (!p) continue; const d = Math.hypot(x - p[0], z - p[1]); if (d < 1e-3) continue; n++;
    const o = new V(p[0], 1, p[1]), dir = new V(x - p[0], 0, z - p[1]).normalize(), h = a.phys.ray(o, dir, d, ((0xffff) << 16) | 1); if (h && h.toi < d - .02) { bad++; worst = [p, [x, z]].flat().map(v => v.toFixed(2)).join(','); } }
  return { n, bad, worst, raid: a.burglars.state().raid }; });
ok(tr.n > 50 && tr.bad === 0, `Einbrecher laufen nicht durch Wände/Regale (${tr.n} Schritte, ${tr.bad} durch Geometrie ${tr.worst})`);
ok(tr.raid && tr.raid.loot.items + tr.raid.list.reduce((s, b) => s + b.carry, 0) > 0, 'Einbrecher holen Ware (ohne Gegenwehr): ' + JSON.stringify(tr.raid?.loot) + ' getragen ' + tr.raid?.list.map(b => b.carry).join('/'));
await E(() => { __cc.burglars.clear(); __cc.burglars.R = null; });

// ---------- 3. Waffe, Gürtel, Nachladen, Füllen ----------
await E(() => { const { a } = T, D = a.defense, ia = a.interact; T.clearHands();
  const box = D.give('a:a9', 1)[0]; window.__box = box.id;
  // Füllen: Schachtel liegt vor dem Spieler (erst nach einem Physik-Schritt anzielbar), Magazine in der Hand
  const [X, Z] = T.free(); window.__fp = [X, Z]; ia._fromHand(box); a.items.free(box, new T.V(X, .05, Z), new a.camera.quaternion.constructor(), { sleep: true }); });
await W(400);
const g1 = await E(() => { const { a } = T, D = a.defense, ia = a.interact, box = a.items.map.get(window.__box), [X, Z] = window.__fp;
  D.give('g:p9', 2, 0); const r0 = D.rounds(box);
  T.look([X, 0, Z + 1.2], [X, .05, Z]); const tgt = ia.tItem() === box;
  const n = D.fillFrom(box, ia); return { r0, n, box: D.rounds(box), tgt, mags: ia.hand.map(m => D.rounds(m)) }; });
ok(g1.tgt && g1.r0 === 50 && g1.n === 30 && g1.box === 20 && g1.mags.join() === '15,15', 'Magazine an der Schachtel füllen: 30 Patronen aus 50 → ' + JSON.stringify(g1));
// Offene Schachtel (ammobox.js): angebrochen → eigene Darstellung offen (Instanz versteckt), weniger Patronen → weniger sichtbar;
// Füllen öffnet eine volle Schachtel (Deckel dreht auf), abgebrochenes Füllen ohne Entnahme schließt wieder; Aufheben → Instanz zurück
const ab = await E(() => { const { a, V } = T, D = a.defense, ia = a.interact, AB = a.ammobox, box = a.items.map.get(window.__box), Q = a.camera.quaternion.constructor;
  const step = (n, dt = .05) => { for (let i = 0; i < n; i++) { AB.scanT = Math.min(AB.scanT, dt); AB.frame(dt); } };
  const inst = it => { const P = a.items.pools.get(it.K.id), m = new a.camera.matrix.constructor(); P.meshes[0].getMatrixAt(it.slot, m); return m.elements[0] !== 0 || m.elements[5] !== 0; };
  step(12); const i1 = AB.info(box.id), vis1 = inst(box);
  D.setRounds(box, 6); step(2); const i2 = AB.info(box.id); D.setRounds(box, 20); step(2);
  const [X, Z] = window.__fp, full = a.items.create('a:a9', []), full2 = a.items.create('a:a556', []);
  a.items.free(full, new V(X + .45, .05, Z), new Q(), { sleep: true }); a.items.free(full2, new V(X - .45, .05, Z), new Q(), { sleep: true });
  step(6); const c0 = AB.info(full.id), v0 = inst(full);
  T.clearHands(); D.give('g:p9', 2, 0); const s = D.S(0);
  s.fill = { box: full.id, t: 0 }; step(3); const c1 = AB.info(full.id);
  step(10); const c2 = AB.info(full.id); D.fillFrom(full, ia, 12); step(1); const c3 = AB.info(full.id);
  s.fill = null; step(20); const c4 = AB.info(full.id);
  s.fill = { box: full2.id, t: 0 }; step(10); const d1 = AB.info(full2.id); s.fill = null; step(20); const d2 = AB.info(full2.id), dv = inst(full2);
  T.clearHands(); ia.take(full); step(2); const h1 = AB.info(full.id), hh = full.hide;
  ia._fromHand(full); a.items.free(full, new V(X + .45, .05, Z), new Q(), { sleep: true }); step(4); const h2 = AB.info(full.id), hv = inst(full);
  for (const it of [full, full2]) a.items.remove(it); step(2); T.clearHands();
  return { i1, vis1, i2, c0, v0, c1, c2, c3, c4, d1, d2, dv, h1, hh, h2, hv, views: AB.views.size }; });
ok(ab.i1?.open && ab.i1.lid > 1.5 && ab.i1.shown === 20 && ab.i1.hidden && !ab.vis1, 'angebrochene Schachtel (20/50) offen, Instanz versteckt ' + JSON.stringify(ab.i1));
ok(ab.i2?.shown === 6, 'weniger Patronen → weniger sichtbar (6) ' + JSON.stringify(ab.i2?.shown));
ok(!ab.c0 && ab.v0, 'volle, unberührte Schachtel bleibt zu (Instanz)');
ok(ab.c1 && ab.c1.lid > .2 && ab.c1.lid < 1.9 && ab.c2.lid > 1.8 && ab.c3.shown === 38, 'Füllen öffnet den Deckel (' + ab.c1?.lid.toFixed(2) + ' → ' + ab.c2?.lid.toFixed(2) + ' rad), Patronen 50 → ' + ab.c3?.shown);
ok(ab.c4?.open && ab.c4.lid > 1.8, 'nach dem Füllen bleibt die angebrochene Schachtel offen');
ok(ab.d1?.lid > 1.5 && !ab.d2 && ab.dv, 'Dose: Füllen ohne Entnahme abgebrochen → Deckel zu, Instanz wieder sichtbar ' + JSON.stringify([ab.d1?.lid, ab.d2]));
ok(!ab.h1 && !ab.hh && ab.h2?.open && ab.h2.shown === 38 && !ab.hv, 'aufheben → eigene Darstellung weg; wieder abgelegt → offen mit 38 Patronen');
const g1b = await E(async () => { const { a } = T, D = a.defense, ia = a.interact; const box = a.items.map.get(window.__box);
  // E halten (7 Patronen/s) mit zwei leeren Magazinen: Schachtel (20) wird leer und verschwindet
  T.clearHands(); D.give('g:p9', 2, 0); const [X, Z] = window.__fp; T.look([X, 0, Z + 1.2], [X, .05, Z]); ia.eHeld = true; ia.use(); const n0 = D.rounds(box);
  for (let i = 0; i < 40; i++) { D.update(.25); } ia.eHeld = false;
  return { n0, gone: !a.items.map.get(box.id), mags: ia.hand.map(m => D.rounds(m)), fill: D.S(0).fill, tgt: ia.tItem()?.key || ia.target?.owner?.type || null }; });
ok(g1b.gone && g1b.mags.reduce((x, y) => x + y, 0) === 20, 'E halten füllt Patrone für Patrone; leere Schachtel verschwindet ' + JSON.stringify(g1b));
// Anschlag: aus einem Bündel genau eine Waffe ziehen (Rest wird abgestellt), Mündung nach vorn, Rechtsklick bringt das Visier in die Bildmitte
const an = await E(() => { const { a, V } = T, D = a.defense, ia = a.interact, H = a.hands; T.clearHands(); a.pause(true);
  const [X, Z] = T.free(); T.look([X, 0, Z + 1.2], [X, 1.4, Z - 5]); D.give('w:vexp9', 3); const n0 = ia.hand.length; const d = D.toggleDraw(ia);
  H.frame(.016); D.frame(.016); const hold = H.hold, m = hold?.meshes?.[0], fwd = m ? new V(1, 0, 0).applyQuaternion(m.quaternion) : null;
  const left = [...a.items.map.values()].filter(i => i.key === 'w:vexp9' && i.state === 'free').length;
  const s = D.S(0); s.ads = true; for (let i = 0; i < 40; i++) { H.frame(.05); D.frame(.05); }
  const sx = ia.view.position.x - hold.ads.x, sy = ia.view.position.y - hold.ads.y;   // Visierpunkt (Kamera) nach dem Zielen
  s.ads = false; for (let i = 0; i < 40; i++) { H.frame(.05); D.frame(.05); }
  const hip = [ia.view.position.x - hold.ads.x, ia.view.position.y - hold.ads.y];
  T.clearHands(); for (const it of [...a.items.map.values()]) if (it.key === 'w:vexp9') a.items.remove(it); H.frame(.016); D.frame(.016); a.pause(false);
  return { n0, d, hand1: true, left, mode: hold?.mode, fz: fwd && +fwd.z.toFixed(3), sight: [+sx.toFixed(3), +sy.toFixed(3)], hip: hip.map(v => +v.toFixed(3)), after: H.hold?.mode || null }; });
ok(an.d && an.n0 === 3 && an.left === 2 && an.mode === 'aim' && an.fz < -.98, 'Anschlag: eine Waffe aus dem Bündel gezogen (2 abgestellt), Mündung nach vorn ' + JSON.stringify(an));
ok(Math.abs(an.sight[0]) < .02 && Math.abs(an.sight[1]) < .02 && (Math.abs(an.hip[0]) > .05 || Math.abs(an.hip[1]) > .05), 'Rechtsklick: Visierlinie in der Bildmitte (aus der Hüfte daneben) ' + JSON.stringify([an.sight, an.hip]));
// Schießstand: LMB mit Waffe → Anschlag, Hausmunition (kein Bestand), Scheibe wertet
const rg = await E(() => { const { a, V } = T, D = a.defense, S = a.stations, ia = a.interact; if (!S.range) { a.eco.S.upgrades.z_range = 1; a.eco.S.upgrades.range = 1; a.refresh(); } const r = S.range; if (!r) return { none: true };
  T.clearHands(); a.pause(true); const sh = a.world.markWorld(r.st, 'm_shooter'), tg = a.world.markWorld(r.st, 'm_target');
  T.look([sh.p.x, 0, sh.p.z], tg.p.toArray()); const can = S.canShoot(a.player.pos); D.give('w:vexp9'); const r0 = T.rounds(), h0 = r.holes.length, sc0 = r.score;
  D.S(0).shotT = -9; ia.primary(true); const armed = D.S(0).armed, mode = a.hands.hold?.mode; const out = { can, armed, mode, used: r0 - T.rounds(), holes: r.holes.length - h0, score: r.score - sc0 };
  T.clearHands(); for (const it of [...a.items.map.values()]) if (it.key === 'w:vexp9') a.items.remove(it); a.pause(false); return out; });
ok(rg.none || (rg.can && rg.armed && rg.mode === 'aim' && rg.used === 0 && rg.holes > 0), 'Schießstand: LMB zieht in den Anschlag, Hausmunition, Scheibe wertet ' + JSON.stringify(rg));
const g2 = await E(() => { const { a } = T, D = a.defense, ia = a.interact; T.clearHands(); D.give('g:p9', 2, 15);
  const b = D.toBelt(ia); D.give('w:vexp9'); const d = D.toggleDraw(ia); const s = D.state();
  return { b, d, belt: s.belt.map(x => x && x.n), gun: s.gun, armed: s.armed, hand: ia.hand.map(i => i.key) }; });
ok(g2.b && g2.belt.filter(Boolean).length === 2 && g2.armed && g2.gun.n === 0, 'B: Magazine in die Gürteltaschen, H: Waffe in den Anschlag (leer) ' + JSON.stringify(g2.belt));
const g3 = await E(() => { const { a } = T, D = a.defense, ia = a.interact, r0 = T.rounds(); a.pause(true);
  T.look([0, 0, 2.4], [0, 1.4, -5]); D.S(0).shotT = -9; let dry = 0; a.on(n => { if (n === 'dryFire') dry++; }); D.fire(ia);
  const before = D.state().gun.n; const ok1 = D.reloadNow(ia); const after = D.state(); a.pause(false);
  return { dry, before, after: after.gun, belt: after.belt.map(x => x && x.n), r0, r1: T.rounds() }; });
ok(g3.dry === 1 && g3.before === 0, 'leeres Magazin: Klick, kein Schuss');
ok(g3.after.n === 15 && g3.after.mag != null && g3.belt.filter(x => x === 15).length === 1 && g3.r0 === g3.r1, 'R: volles Magazin aus dem Gürtel eingesetzt (15), Patronen bleiben gleich ' + JSON.stringify(g3.belt));
const rl = await E(async () => { const { a } = T, D = a.defense, ia = a.interact; D.S(0).shotT = -9; D.fire(ia); D.S(0).shotT = -9; D.fire(ia);
  const t0 = D.state().gun.n; const r = D.reload(ia); const mid = D.state().reload; for (let k = 0; k < 40 && D.S(0).reload; k++) await new Promise(r => setTimeout(r, 200)); return { t0, r, mid: !!mid, n: D.state().gun.n, belt: D.state().belt.map(x => x && x.n) }; });
ok(rl.r && rl.mid && rl.n === 15 && rl.belt.includes(13), 'Nachladen dauert (Animation), angebrochenes Magazin kommt zurück in die Tasche ' + JSON.stringify(rl));

// ---------- 4. Treffer, Fehlschuss, Blut, Wunde, Flucht, Niederstrecken ----------
await E(() => { const { a, V } = T; a.player.spawn(new V(-30, 0, 0), 0); a.burglars.start(2, 1, true); });
await E(async () => { const a = __cc; for (let i = 0; i < 600 && ((a.burglars.R?.list.length || 0) < 2 || a.burglars.R.list[0].st === 'enter'); i++) await new Promise(r => setTimeout(r, 100)); });   // unter Last länger warten
await W(1200);
const h1 = await E(() => { const { a, V } = T, D = a.defense, B = a.burglars, ia = a.interact; a.pause(true); const b = B.R.list[0];
  const c = T.partW(b, 'torso'), from = [c.x + Math.sin(b.w.heading) * 5, 0, c.z + Math.cos(b.w.heading) * 5]; const tc = c.clone().add(new V(0, .12, 0));
  const r0 = T.rounds(), st0 = a.blood.stains.length;
  const others = B.R.list.filter(x => x !== b && !x.gone); for (const x of others) x.gone = true;   // nur dieser eine steht in der Schusslinie (unter Last stehen sie mal hintereinander)
  T.look(from, tc.toArray()); D.S(0).shotT = -9; let hit = null; const off = a.on((n, d) => { if (n === 'burglarHit') hit = d; }); D.fire(ia);
  const wound = b.w.parts[hit?.part]?.children.filter(m => m.userData.wound).at(-1); const wp = wound ? wound.getWorldPosition(new V()) : null;
  const r1 = T.rounds();
  T.look(from, [tc.x + 3, tc.y + 2.5, tc.z + 3]); D.S(0).shotT = -9; const hp1 = b.hp; D.fire(ia); const hp2 = b.hp; for (const x of others) x.gone = false;
  return { bid: b.id, hit, hp: [b.hp, hp1, hp2], used: r0 - r1, used2: r1 - T.rounds(), st: [st0, a.blood.stains.length], wd: wp && hit?.p ? +wp.distanceTo(new V(...hit.p)).toFixed(3) : null, wn: b.wounds.length }; });
ok(h1.hit && h1.hp[1] < 100 && h1.used === 1, 'Treffer: Einbrecher verliert LP, eine Patrone weniger ' + JSON.stringify(h1));
ok(h1.hp[2] === h1.hp[1] && h1.used2 === 1, 'Fehlschuss: keine LP verloren, Patrone trotzdem weg');
ok(h1.st[1] > h1.st[0], `Treffer → Blutflecken (${h1.st[0]} → ${h1.st[1]})`);
ok(h1.wn === 1 && h1.wd != null && h1.wd < .05, 'Einschusswunde am Treffpunkt (Abstand zum Einschuss ' + h1.wd + ' m)');
await E(() => __cc.pause(false));
await W(400);
const wf = await E(async () => { const { a, V } = T, b = a.burglars.R.list[0], w = b.w.parts[b.wounds[0].part].children.filter(m => m.userData.wound).at(-1);
  const g = b.w.parts[b.wounds[0].part], p0 = w.getWorldPosition(new V()), l0 = g.worldToLocal(p0.clone()); a.player.spawn(new V(-30, 0, 0), 0);
  // zu einem 4–9 m entfernten Wegpunkt gehen lassen (Zustand 'cover': kein Wechsel, bis er ankommt)
  const nav = a.staff.nav, to = (nav.nodes || []).filter(n => n.ok).map(n => n.p).filter(p => p.distanceTo(b.w.pos) > 4 && p.distanceTo(b.w.pos) < 9)[0] || new V(0, 0, 0);
  b.st = 'cover'; b.coverT = 0; a.burglars._go(b, to);
  await new Promise(r => setTimeout(r, 1200)); const p1 = w.getWorldPosition(new V()), l1 = g.worldToLocal(p1.clone());
  return { moved: +p1.distanceTo(p0).toFixed(2), local: +l1.distanceTo(l0).toFixed(4) }; });
ok(wf.moved > .2 && wf.local < .002, 'Wunde folgt dem Körperteil beim Gehen ' + JSON.stringify(wf));
await snap(A, '02-treffer');
const fl = await E(() => { const { a, V } = T, B = a.burglars, b = B.R.list[0]; const dir = new V(0, 0, 1);
  B.damage(b, b.hp - BURGLARY_HP_FLEE(b), { part: 'torso', local: new V(0, .2, .1), normal: new V(0, 0, 1), point: T.partW(b, 'torso') }, dir, 0);
  function BURGLARY_HP_FLEE(b) { return 20; }
  const fleeing = b.st; B.damage(b, 50, { part: 'head', local: new V(0, .12, .1), normal: new V(0, 0, 1), point: T.partW(b, 'head') }, dir, 0);
  return { fleeing, down: !!b.down, bodies: B.bodies.length, pool: a.blood.stains.some(s => s.k === 'pool') }; });
ok(fl.fleeing === 'flee', 'unter 30 % LP flieht der Einbrecher');
ok(fl.down && fl.bodies === 1 && fl.pool, 'bei 0 LP bleibt er liegen (Körper + Blutlache)');
await A.waitForFunction(() => { const B = __cc.burglars.bodies[0]; return !B || __cc.time - (B.fallFrom ?? -9) > .8; }, null, { timeout: 30000, polling: 200 }).catch(() => {});   // Fallen fertig (Spielzeit)
await W(300);
const ly = await E(() => { const { a, V } = T, B = a.burglars.bodies[0]; const p0 = B.w.obj.position.clone(), q0 = B.w.parts.arm_l.quaternion.clone();
  return new Promise(r => setTimeout(() => r({ still: B.w.obj.position.distanceTo(p0) < 1e-4 && B.w.parts.arm_l.quaternion.angleTo(q0) < 1e-4, y: +B.w.obj.position.y.toFixed(3) }), 600)); });
ok(ly.still, 'Liegepose ruhig (kein Zucken) ' + JSON.stringify(ly));

// ---------- 5. Polizei nicht beschießbar ----------
const pc = await E(() => { const { a, V } = T, D = a.defense, ia = a.interact, P = a.police; P.start({ fine: 0 });
  for (let i = 0; i < 3000 && !(P.R?.cops?.length && P.R.cops.some(C => C.w.pos.x < 14 && C.w.pos.x > -15)); i++) P.update(.1);
  const C = P.R?.cops?.find(C => C.w.pos.x < 14 && C.w.pos.x > -15); if (!C) return { cop: false, ph: P.R?.phase };
  a.pause(true); const c = C.w.pos; T.look([c.x + 3, 0, c.z], [c.x, 1.3, c.z]); const s = D.S(0); s.shotT = -9; const n0 = D.state().gun?.n; D.fire(ia); const n1 = D.state().gun?.n;
  const low = s.lowT > a.time; a.pause(false); P.clear?.(); P.R = null; return { cop: true, n0, n1, low }; });
ok(pc.cop && pc.n0 === pc.n1 && pc.low, 'Polizei in der Schusslinie: Waffe gesenkt, kein Schuss ' + JSON.stringify(pc));

// ---------- 6. Weste ----------
const v1 = await E(() => { const { a } = T, D = a.defense, ia = a.interact; const keepGun = ia.hand.slice(); D.S(0).armed = false; for (const it of keepGun) ia._fromHand(it);
  window.__gun = keepGun.map(i => i.id); const [v] = D.give('v:medium'); a.interact.target = null; const w = D.wear(v, ia); const s = D.state();
  const hp0 = s.hp; D.hurt(0, 40); const s2 = D.state(); a.defense.frame(.016); const shown = D.vestG.children.length;
  return { w, ap0: s.vest?.ap, ap1: s2.vest?.ap, hp: [hp0, s2.hp], shown, hand: ia.hand.length }; });
ok(v1.w && v1.ap0 === 100 && v1.hand === 0, 'Weste angezogen (eigener Platz, Hand leer), 100 Panzerpunkte');
ok(Math.abs(v1.ap1 - 68) < .01 && Math.abs(v1.hp[1] - (v1.hp[0] - 8)) < .01, 'Treffer 40: Weste fängt 80 % ab (AP 100 → 68, LP −8) ' + JSON.stringify(v1));
const v2 = await E(() => { const { a } = T, D = a.defense, ia = a.interact; const r = D.unwear(ia); const it = ia.hand[0]; const c = D.xd.get(it?.id)?.cond;
  const r2 = D.wear(it, ia); const s = D.state(); D.unwear(ia); const it2 = ia.hand[0]; ia._fromHand(it2); a.items.remove(it2);
  for (const id of window.__gun) { const g = a.items.map.get(id); if (g) { a.items.stash(g, 'hand'); ia.hand.push(g); } } D.S(0).armed = true; ia.viewKind = null; ia._view();
  return { r, key: it?.key, c: +(c ?? 0).toFixed(2), r2, ap: s.vest?.ap }; });
ok(v2.r && v2.key === 'v:medium' && v2.c === .68 && v2.r2 && Math.abs(v2.ap - 68) < .5, 'Weste ausziehen: Ware mit Zustand 68 %, wieder anziehen → 68 AP ' + JSON.stringify(v2));

// ---------- 7. Körper tragen, Container, Hitze, Müllabfuhr, Razzia ----------
const bd = await E(() => { const { a, V } = T, B = a.burglars, ia = a.interact, D = a.defense; const body = B.bodies[0];
  D.S(0).armed = false; for (const it of [...ia.hand]) { ia._fromHand(it); a.items.free(it, a.player.pos.clone().add(new V(.5, .5, 0)), new a.camera.quaternion.constructor()); }
  if (B.R) { for (const b of B.R.list) if (!b.down && !b.gone) B._escape(b); B._end(); }
  const h0 = a.eco.S.heat; B.update(60); const h1 = a.eco.S.heat;
  const c = body.p, h = body.h, cc = [c.x - Math.sin(h) * .8, .2, c.z - Math.cos(h) * .8]; a.pause(true);
  // Blickpunkt reihum suchen: liegt der Körper an der Rampe, stünde die Kamera sonst im angedockten Lkw (Strahl trifft den Lkw bei 0 m)
  for (let k = 0; k < 12; k++) { const g = Math.atan2(.4, 1.6) + k / 12 * Math.PI * 2; T.look([cc[0] + Math.cos(g) * 1.65, 0, cc[2] + Math.sin(g) * 1.65], cc); ia.aim?.();
    const bb = ia.origin && B.bodyAt(ia.origin, ia.dir); if (bb === body && !(ia.target && ia.target.toi < body.p.distanceTo(ia.origin) - 1.2)) break; }
  const pick = ia.primary() !== undefined; const by = body.by; a.pause(false);
  return { heat: +(h1 - h0).toFixed(2), by, slow: a.player.slow }; });
ok(bd.heat >= 2.4, 'liegender Körper treibt die Hitze (+' + bd.heat + ' je Minute)');
ok(bd.by === 0 && bd.slow < 1, 'LMB: Körper über die Schulter, langsamer ' + JSON.stringify(bd));
await W(400);
await snap(A, '03-koerper-tragen');
const dp = await E(async () => { const { a, V } = T, B = a.burglars, ia = a.interact; const D = B.dump.st.obj.position;
  const st0 = a.blood.stains.length; for (let i = 0; i < 8; i++) { a.player.pos.x += .7; B.frame(.1); }
  T.look([D.x - 1.5, 0, D.z + 1.2], [D.x, 1, D.z]); const r = ia.secondary(); await new Promise(r => setTimeout(r, 1000));
  return { drips: a.blood.stains.length - st0, n: B.S.dumpN, bodies: B.bodies.length, slow: a.player.slow, lid: +B.dump.lid.toFixed(2) }; });
ok(dp.drips > 0, 'beim Tragen tropft Blut (' + dp.drips + ' Tropfen)');
ok(dp.n === 1 && dp.bodies === 0 && dp.slow === 1 && dp.lid > .3, 'RMB am Container: Körper hinein, Deckel klappt ' + JSON.stringify(dp));
await snap(A, '04-container');
const gb = await E(async () => { const { a } = T, B = a.burglars, { hourAt } = await import('./js/data.js'); const S = a.eco.S; let t = S.time;
  for (let i = 0; i < 2000 && !(hourAt(t) >= 6 && hourAt(t) < 7); i++) t += 5; S.time = t; B.update(.1); const n = B.S.dumpN;
  if (B.R) { B.clear(); B.R = null; } B.S.plan = null; return { n, h: hourAt(t) }; });
ok(gb.n === 0, 'Müllabfuhr leert den Container morgens ' + JSON.stringify(gb));
const rf = await E(() => { const { a, V } = T, B = a.burglars; B._spawnBody({ role: 'burglar_1', p: [4, 0, -2], h: 1, wounds: [] }); const m0 = a.eco.S.money; a.events('raidStart', {}); const fine = m0 - a.eco.S.money;
  const st = a.blood.visibleCount(); return { fine, st, n: B.bodies.length }; });
ok(rf.fine >= 2500 + rf.st * 250 - 1, 'Razzia mit Körper/Blut: hohes Bußgeld $' + rf.fine + ' (' + rf.n + ' Körper, ' + rf.st + ' Flecken)');

// ---------- 8. Blut wegwischen ----------
await E(() => { const { a, V } = T, ia = a.interact, Bl = a.blood, nav = a.staff.nav; T.clearHands(); a.pause(true);
  let X = -6, Z = 4; for (const [x, z] of [[-6, 4], [-2, 0], [2, -2], [-8, -4], [6, 2], [0, 6], [-10, 2]]) if (nav.free(new V(x, 0, z), 1) && nav.free(new V(x, 0, z + 1.6), .3)) { X = x; Z = z; break; }
  const st = Bl.splat(new V(X, .004, Z), new V(0, 1, 0), .3, 'splat');
  // ein Stapel, eine Warenart: Eimer am Waschbecken füllen, neben dem Fleck abstellen, dann den Mopp nehmen
  const [bucket] = a.defense.give('c:bucket');
  const sk = Bl.sink.obj.position, sf = new V(0, 0, 1).applyQuaternion(Bl.sink.obj.quaternion); T.look([sk.x + sf.x * 1.2, 0, sk.z + sf.z * 1.2], [sk.x, .9, sk.z]); const atSink = ia.tStation()?.type; ia.use(); const water = Bl.gear(bucket).water;
  ia._fromHand(bucket); a.items.free(bucket, new V(X + .9, .01, Z + .5), new a.camera.quaternion.constructor());
  window.__cl = { X, Z, st, bucket: bucket.id, atSink, water }; a.pause(false); });
await W(500);
const cl = await E(() => { const { a, V } = T, ia = a.interact, Bl = a.blood, { X, Z, st, atSink, water } = window.__cl, bucket = a.items.map.get(window.__cl.bucket); a.pause(true);
  const [mop] = a.defense.give('c:mop');
  const dip = () => { T.look([X, 0, Z + 1.6], [X + .9, .2, Z + .5]); const on = ia.tItem() === bucket; ia.use(); T.look([X, 0, Z + 1.6], [X, 0, Z]); return on; };
  T.look([X, 0, Z + 1.6], [X, 0, Z]); const a0 = st.a; ia.primary(); const a1 = st.a, autoWet = Bl.gear(mop).wet;   // trocken + Eimer in der Nähe: taucht von selbst ein
  Bl.gear(mop).wet = 0; const onB = dip(); const wet = Bl.gear(mop).wet;
  ia.primary(); const a2 = st.a, m = { ...Bl.gear(mop) };
  const sp = Bl.splat(new V(X + .25, .004, Z - .1), new V(0, 1, 0), .1, 'splat');   // Spritzer daneben: derselbe Zug nimmt ihn mit
  dip(); const red = Bl.gear(bucket).red; let n = 1;
  const trace = []; for (; n < 30 && (Bl.stains.includes(st) || Bl.stains.includes(sp)); n++) { ia.primary(); trace.push([+st.a.toFixed(2), +sp.a.toFixed(2), +sp.p.distanceTo(st.p).toFixed(2)]); }
  a.pause(false); return { a0, a1, autoWet, atSink, water, onB, wet, a2: +a2.toFixed(2), m, red: +red.toFixed(2), gone: !Bl.stains.includes(st), sp: !Bl.stains.includes(sp), n, trace: trace.slice(0, 8) }; });
ok(cl.a1 === cl.a0 && cl.autoWet === 1, 'trockener Mopp wischt nicht, taucht in den nahen Eimer ' + JSON.stringify([cl.a1, cl.autoWet]));
ok(cl.atSink === 'sink' && cl.water === 1, 'Eimer am Waschbecken gefüllt ' + JSON.stringify([cl.atSink, cl.water]));
ok(cl.onB && cl.wet === 1 && cl.a2 < cl.a0 && cl.m.dirt > 0 && cl.m.wet < 1, 'nasser Mopp: Fleck verblasst (' + cl.a2 + '), Mopp schmutziger/trockener ' + JSON.stringify(cl.m));
ok(cl.red > 0 && cl.gone && cl.sp && cl.n <= 6, 'Eintauchen färbt das Wasser (' + cl.red + '), Fleck und Spritzer daneben nach ' + cl.n + ' Zügen weg (≤ 6, unter 1 s gehalten) ' + JSON.stringify([cl.gone, cl.sp, cl.trace]));
await snap(A, '05-putzen');

// ---------- 9. Bewusstlos ----------
await E(() => { const { a, V } = T; a.burglars.clear(); a.burglars.R = null; for (let i = 0; i < 8; i++) { const it = a.items.create('w:kestrel', []); a.items.free(it, new V(-2 + i * .3, .5, -3), new a.camera.quaternion.constructor()); }
  a.player.spawn(new V(-30, 0, 0), 0); a.burglars.start(3, 2, true); });
await E(async () => { const a = __cc; for (let i = 0; i < 100 && (a.burglars.R?.list.length || 0) < 3; i++) await new Promise(r => setTimeout(r, 100)); });
const ko = await E(async () => { const { a } = T, D = a.defense, v0 = a.burglars.stockValue(); D.hurt(0, 999); const k = D.state().ko; for (let i = 0; i < 150 && !(+getComputedStyle(D.q('.ko')).opacity > .9 && !a.burglars.R); i++) await new Promise(r => setTimeout(r, 100));
  const mid = getComputedStyle(D.q('.ko')).opacity; return { k: !!k, v0, mid: +mid, last: a.burglars.last, raid: !!a.burglars.R }; });
ok(ko.k && ko.mid > .9 && !ko.raid, 'LP 0: bewusstlos, Abblende, Einbrecher sind weg');
ok(ko.last && ko.last.ko && ko.last.value <= Math.min(8000, ko.v0 * .12) * 1.1 + 1, 'Beute begrenzt (' + ko.last?.value + ' von Lagerwert ' + Math.round(ko.v0) + ')');
await A.waitForFunction(() => !__cc.defense.state().ko, null, { timeout: 60000, polling: 200 }).catch(() => {});   // Aufwachen nach 4,5 s Spielzeit
await W(600);
const wk = await E(() => { const { a } = T, D = a.defense, d = a.world.spots.spot_desk.p; return { hp: D.state().hp, ko: D.state().ko, dist: +a.player.pos.distanceTo(d).toFixed(2), rep: getComputedStyle(D.q('.rep')).display }; });
ok(!wk.ko && wk.hp === 60 && wk.dist < 2 && wk.rep !== 'none', 'Aufwachen im Büro (60 LP) mit Bericht ' + JSON.stringify(wk));
await snap(A, '06-ko-bericht');

// ---------- 10. Speichern / Laden ----------
const sv = await E(() => { const { a, V } = T, D = a.defense, B = a.burglars, Bl = a.blood, ia = a.interact; T.clearHands();
  D.give('g:p9', 2, 11); D.toBelt(ia); D.give('w:duke45'); D.toggleDraw(ia); D.toggleDraw(ia); const [v] = D.give('v:heavy'); D.wear(v, ia); D.hurt(0, 20);
  const bucket = [...a.items.map.values()].find(i => i.key === 'c:bucket'); Bl.gear(bucket).water = .7; Bl.gear(bucket).red = .3;
  B._spawnBody({ role: 'burglar_2', p: [-4, 0, -6], h: .4, wounds: [{ part: 'torso', p: [0, .2, .1], n: [0, 0, 1] }] }); B.start(2, 0, true);
  const pp = a.player.pos, pb = a.items.create('a:a45', []); D.setRounds(pb, 17); a.items.free(pb, new V(pp.x + .7, .05, pp.z + .3), new a.camera.quaternion.constructor(), { sleep: true });
  const before = { st: D.state(), bodies: B.bodies.length, stains: Bl.stains.length, bk: { ...Bl.gear(bucket) }, bid: bucket.id };
  a.save('3'); a.load('3');
  const bk2 = Bl.cx.get(before.bid), AB = a.ammobox; for (let i = 0; i < 12; i++) { AB.scanT = 0; AB.frame(.05); }
  return { before, after: { st: D.state(), bodies: B.bodies.length, wounds: B.bodies.map(x => x.wounds.length), stains: Bl.stains.length, bk: bk2, raid: !!B.R, ab: AB.info(pb.id) } }; });
const SB = sv.before.st, SA = sv.after.st;
ok(JSON.stringify(SB.belt.map(x => x && x.n)) === JSON.stringify(SA.belt.map(x => x && x.n)) && SA.holster === 'w:duke45', 'Gürtel (Patronen je Magazin) und Holster überstehen Speichern/Laden ' + JSON.stringify(SA.belt.map(x => x && x.n)));
ok(SA.vest?.id === 'heavy' && Math.round(SA.vest.ap) === Math.round(SB.vest.ap) && Math.round(SA.hp) === Math.round(SB.hp), 'Weste und LP gespeichert ' + JSON.stringify([SA.vest, SA.hp]));
ok(sv.after.bodies === sv.before.bodies && sv.after.wounds.every(n => n >= 0) && sv.after.wounds.includes(1), 'Körper samt Wunden gespeichert (' + sv.after.bodies + ')');
ok(sv.after.stains === sv.before.stains && sv.after.bk?.water === .7 && sv.after.bk?.red === .3, 'Blutflecken und Eimer gespeichert');
ok(sv.after.raid, 'laufender Einbruch beginnt nach dem Laden neu');
ok(sv.after.ab?.open && sv.after.ab.n === 17 && sv.after.ab.shown === 17 && sv.after.ab.lid > 1.5, 'angebrochene Schachtel nach dem Laden offen mit 17 Patronen ' + JSON.stringify(sv.after.ab));
await E(() => { __cc.burglars.R && (__cc.burglars.clear(), __cc.burglars.R = null); });

// ---------- 11. Koop: Gast zieht, lädt, schießt, trägt ----------
await E(() => { __cc.ui.openPause(); __cc.ui.setPage('coop'); });
await E(() => document.querySelector('[data-do=open]').click());
await A.waitForFunction(() => __cc.coop.host, null, { timeout: 30000 });
const code = await E(() => __cc.coop.code); await E(() => __cc.ui.play());
const Bp = await open('gast');
await Bp.evaluate(() => { __cc.settings.intro = false; __cc.ui.setPage('coop'); });
await Bp.evaluate(c => { document.getElementById('coName').value = 'Bea'; document.getElementById('coCode').value = c.toLowerCase(); }, code);
await Bp.evaluate(() => document.querySelector('[data-do=join]').click());
await Bp.waitForFunction(() => __cc.coop.guest && __cc.ui.mode === 'play', null, { timeout: 30000 }).catch(async e => { console.log('  Gast:', JSON.stringify(await Bp.evaluate(() => ({ mode: __cc.ui.mode, guest: __cc.coop.guest, st: __cc.coop.status ?? null, err: __cc.coop.err || '', msg: document.querySelector('#coMsg, .coMsg, .msg')?.textContent || '' })))); });   // Neuversuch unten
await W(1500);
let gid = await Bp.evaluate(() => __cc.coop.myId);
await A.waitForFunction(id => !!__cc.coop.players.get(id)?.name, gid, { timeout: 20000 }).catch(() => {});   // Host kennt den Gast
// öffentlicher PeerJS-Vermittler + ausgelasteter Rechner: Verbindung kann abreißen → bis zu zweimal neu beitreten
for (let k = 0; k < 2 && !(await E(id => !!__cc.coop.players.get(id)?.name && __cc.coop.players.size > 0, gid)); k++) {
  console.log('  Gast neu verbinden (' + (k + 1) + ')');
  await Bp.evaluate(() => { if (__cc.coop.active) __cc.coop.leave('quiet'); });
  await W(1500);
  await Bp.evaluate(c => __cc.coop.joinRoom(c, 'Bea'), code).catch(() => {});
  await Bp.waitForFunction(() => __cc.coop.guest && __cc.ui.mode === 'play', null, { timeout: 30000 }).catch(() => {});
  await W(1500); gid = await Bp.evaluate(() => __cc.coop.myId);
  await A.waitForFunction(id => !!__cc.coop.players.get(id)?.name, gid, { timeout: 20000 }).catch(() => {});
}
console.log('  Gast-Id ' + gid + ', Host ' + JSON.stringify(await E(() => ({ pl: [...__cc.coop.players.keys()], role: __cc.coop.role, st: __cc.coop.status, paused: __cc.paused, mode: __cc.ui.mode }))) + ' Gast ' + JSON.stringify(await Bp.evaluate(() => ({ st: __cc.coop.status, mode: __cc.ui.mode }))));
// Host: Einbruch mit 1 Einbrecher, Gast bekommt Waffe + 2 volle Magazine in die Hand
await E(id => { const { a, V } = T; a.player.spawn(new V(-30, 0, 0), 0); a.burglars.start(1, 1, true);
  const P = a.coop.players.get(id); P.hand ||= []; const mk = (k, n) => { const it = a.items.create(k, []); if (n != null) a.defense.setRounds(it, n); a.items.stash(it, 'hand'); P.hand.push(it); return it; };
  mk('g:p9', 15); mk('g:p9', 15); }, gid);
await Bp.evaluate(() => __cc.coop.sync.send('key', 'KeyB')); await W(500);
await E(id => { const { a } = T, P = a.coop.players.get(id), it = a.items.create('w:vexp9', []); a.items.stash(it, 'hand'); (P.hand ||= []).push(it); }, gid);
await Bp.evaluate(() => __cc.coop.sync.send('key', 'KeyH')); await W(400);
await Bp.evaluate(() => __cc.coop.sync.send('key', 'KeyR')); await W(2200);
const cg = await E(id => { const s = __cc.defense.state(id), P = __cc.coop.players.get(id), w = P.hand.find(i => i.key === 'w:vexp9'); return { armed: s.armed, belt: s.belt.map(x => x && x.n), n: w ? __cc.defense.loaded(w) : -1 }; }, gid);
ok(cg.armed && cg.n === 15 && cg.belt.filter(x => x === 15).length === 1, 'Gast: B/H/R über den Gast-Weg (Gürtel, ziehen, nachladen) ' + JSON.stringify(cg));
// Koop-Gast: angebrochene Schachtel (Patronen über 'dx', Ware über den Spiegel) erscheint offen mit der richtigen Zahl
const gbx = await E(() => { const a = __cc, [X, Z] = T.free(), it = a.items.create('a:a9', []); a.defense.setRounds(it, 23); a.items.free(it, new T.V(X, .05, Z), new a.camera.quaternion.constructor(), { sleep: true }); return { id: it.id, p: [X, Z] }; });
await W(1500);
const gab = await Bp.evaluate(async b => { const a = __cc, V = a.camera.position.constructor; a.player.spawn(new V(b.p[0], 0, b.p[1] + 1.2), 0); a.player.update(0);
  await new Promise(r => setTimeout(r, 900)); return { has: !!a.items.map.get(b.id), info: a.ammobox.info(b.id) }; }, gbx);
ok(gab.info?.open && gab.info.shown === 23, 'Koop-Gast sieht die angebrochene Schachtel offen mit 23 Patronen ' + JSON.stringify(gab));
await E(id => { const it = __cc.items.map.get(id); if (it) __cc.items.remove(it); }, gbx.id);
await E(async () => { const a = __cc; for (let i = 0; i < 100 && !a.burglars.R?.list.length; i++) await new Promise(r => setTimeout(r, 100)); a.burglars.R.list[0].st = 'hold'; a.burglars.R.list[0].w.path = null; });
await W(600);
// Gast stellt sich vor den Einbrecher (Spiegel) und schießt
const gs = await Bp.evaluate(async () => { const a = __cc, V = a.camera.position.constructor; let pup = null; for (let i = 0; i < 50 && !(pup = [...a.burglars.puppets.values()][0]); i++) await new Promise(r => setTimeout(r, 100));
  if (!pup) return { pup: false }; const c = pup.pos.clone(), P = a.player; P.spawn(new V(c.x - 4, 0, c.z), Math.atan2(4, 0)); P.update(0);
  await new Promise(r => setTimeout(r, 600));
  const tc = pup.parts.torso.getWorldPosition(new V()).add(new V(0, .12, 0)); P.yaw = Math.atan2(-(tc.x - P.pos.x), -(tc.z - P.pos.z)); P.update(0); const e = a.camera.getWorldPosition(new V());
  P.pitch = Math.atan2(tc.y - e.y, Math.hypot(tc.x - e.x, tc.z - e.z)); P.update(0); a.camera.updateMatrixWorld(true); a.interact.aim(); await new Promise(r => setTimeout(r, 400));
  a.interact.aim(); a.interact.primary(); await new Promise(r => setTimeout(r, 700)); return { pup: true, mir: a.defense.mir?.P?.[a.coop.myId] || null, aims: a.defense.aims(), hud: a.defense._me().gun?.key || null, keys: (() => { const P = { keys: [] }; a.defense._prompt(a.interact, P); return P.keys.map(k => k[0]).join(''); })() }; });
const hs = await E(id => { const b = __cc.burglars.R?.list[0]; const P = __cc.coop.players.get(id), w = P.hand.find(i => i.key === 'w:vexp9'); return { hp: b?.hp, n: w ? __cc.defense.loaded(w) : -1 }; }, gid);
ok(gs.pup && hs.n === 14 && hs.hp < 100, 'Koop-Gast schießt: Treffer beim Host (LP ' + hs.hp + '), Patrone verbraucht');
ok(gs.aims && gs.hud === 'w:vexp9' && gs.keys === 'LMBRMBRH', 'Gast hält die gezogene Waffe im Anschlag (nicht quer wie Ware) und sieht Waffenanzeige + Schieß-Tasten ' + JSON.stringify([gs.aims, gs.hud, gs.keys]));
ok(gs.mir && gs.mir.g === 1 && gs.mir.n === 14 && gs.mir.hp > 0, 'Gast sieht eigenen Zustand gespiegelt ' + JSON.stringify(gs.mir && { g: gs.mir.g, n: gs.mir.n, hp: gs.mir.hp }));
await E(id => { const a = __cc, b = a.burglars.R.list[0]; a.burglars.damage(b, 500, { part: 'torso', local: new T.V(0, .2, .1), normal: new T.V(0, 0, 1), point: T.partW(b, 'torso') }, new T.V(1, 0, 0), id); }, gid);
await W(1500);
await Bp.evaluate(() => __cc.coop.sync.send('key', 'KeyH')); await W(400);
const gc = await Bp.evaluate(async () => { const a = __cc, V = a.camera.position.constructor; let pup = null; for (let i = 0; i < 30 && !(pup = [...a.burglars.puppets.values()].find(w => w.lying)); i++) await new Promise(r => setTimeout(r, 100));
  if (!pup) return { lying: false }; const L = pup.lying, P = a.player, c = new V(L.x - Math.sin(L.h) * .8, .2, L.z - Math.cos(L.h) * .8);
  // Blickpunkt reihum (an der Rampe stünde die Kamera sonst im angedockten Lkw)
  for (let k = 0; k < 12; k++) { const g = Math.atan2(.3, 1.5) + k / 12 * Math.PI * 2; P.spawn(new V(c.x + Math.cos(g) * 1.55, 0, c.z + Math.sin(g) * 1.55), 0); P.update(0); if (!k) await new Promise(r => setTimeout(r, 500));
    P.yaw = Math.atan2(-(c.x - P.pos.x), -(c.z - P.pos.z)); P.update(0); const e = a.camera.getWorldPosition(new V()); P.pitch = Math.atan2(c.y - e.y, Math.hypot(c.x - e.x, c.z - e.z)); P.update(0);
    a.camera.updateMatrixWorld(true); a.interact.aim(); const tg = a.interact.target; if (!(tg && tg.toi < e.distanceTo(c) - 1.2)) break; }
  a.interact.primary(); await new Promise(r => setTimeout(r, 700)); return { lying: true, by: [...a.burglars.puppets.values()].find(w => w.lying)?.lying.by }; });
const hc = await E(() => __cc.burglars.bodies.map(B => B.by));
ok(gc.lying && hc.includes(gid) && gc.by === gid, 'Koop-Gast hebt einen Körper auf (Host + Spiegel) ' + JSON.stringify([hc, gc.by]));
await snap(Bp, '07-gast');
// Gast verlässt das Spiel (Waffe gezogen, Magazin am Gürtel) → Host verwahrt die Ausrüstung → Wiedereinstieg unter gleichem Namen: alles wieder da
const free0 = await E(() => [...__cc.items.map.values()].filter(i => i.key === 'w:vexp9' && i.state === 'free').length);
await Bp.evaluate(() => __cc.coop.leave('quiet')); await W(1500);
await A.waitForFunction(id => !__cc.coop.players.get(id), gid, { timeout: 15000 }).catch(() => {});
const pk = await E(() => { const d = __cc.defense, S = d.parked.get('Bea'), sv = d.save(); return { S: S ? { h: d.item(S.holster)?.key || null, b: S.belt.filter(x => x != null).length } : null, saved: !!sv.parked?.Bea, free: [...__cc.items.map.values()].filter(i => i.key === 'w:vexp9' && i.state === 'free').length }; });
ok(pk.S && pk.S.h === 'w:vexp9' && pk.S.b >= 1 && pk.saved && pk.free === free0, 'Gast weg: Waffe ins Holster, Gürtel verwahrt (nicht auf dem Boden), im Spielstand ' + JSON.stringify(pk));
await Bp.evaluate(c => __cc.coop.joinRoom(c, 'Bea'), code).catch(() => {});
await Bp.waitForFunction(() => __cc.coop.guest && __cc.ui.mode === 'play', null, { timeout: 30000 }).catch(() => {});
await W(1500); gid = await Bp.evaluate(() => __cc.coop.myId);
await A.waitForFunction(id => !!__cc.coop.players.get(id)?.name, gid, { timeout: 20000 }).catch(() => {});
const rj = await E(id => { const d = __cc.defense, s = d.state(id); return { holster: s.holster, belt: s.belt.filter(Boolean).map(x => x.n), parked: d.parked.has('Bea') }; }, gid);
ok(rj.holster === 'w:vexp9' && rj.belt.length >= 1 && !rj.parked, 'Wiedereinstieg: Waffe im Holster und Gürtel wieder beim Gast ' + JSON.stringify(rj));
await Bp.evaluate(() => __cc.coop.sync.send('key', 'KeyH')); await W(600);
const dr = await E(id => ({ armed: __cc.defense.state(id).armed, gun: !!__cc.coop.players.get(id)?.hand?.some(i => i.key === 'w:vexp9') }), gid);
ok(dr.armed && dr.gun, 'Wiedereinstieg: H zieht die Waffe wieder ' + JSON.stringify(dr));
await Bp.close();

await browser.close(); srv.close();
console.log(fails ? `\n${fails} FEHLER` : '\nDEFENSE OK');
process.exit(fails ? 1 : 0);
