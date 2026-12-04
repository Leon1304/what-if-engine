// Konsumgüter & Pausenecke (js/consume.js, Modelle consume.glb) im headless Chromium:
//  Stationen stehen je nach Ausbau (Grundausstattung, Pausenecke, Humidor, Laden), ohne Überschneidung, Standplatz frei und erreichbar,
//  Spieler zielt jede Station an (echter Strahl), Hinweiszeile, E holt Ware (Automat kostet, Vorrat zählt runter), F verzehrt,
//  Wirkungen (Faktoren je Wirkung), gleiche Wirkung verlängert statt verstärkt, Nachteile (Zittern, Absturz, satt), Wasser hebt auf,
//  Pizza in 8 Stück, Nachfüllset füllt auf, Dart (Wertung, 501 mit Bust/Double-Out, echter Wurf von der Linie), Lieferdienst (Kurier legt die
//  Pizza auf den Pausentisch), HUD-Anzeige, Laptop-Reiter, Speichern/Laden, alter Spielstand ohne consume, Englisch.
//   node crate/tools/consume-test.mjs [ausgabeordner]   → endet mit CONSUME OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const args = process.argv.slice(2);
const out = path.resolve(args.find(a => !a.startsWith('--')) || 'work/crate-consume'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html?net=local`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
const W = ms => new Promise(r => setTimeout(r, ms));
async function openPage(tag) {
  const p = await ctx.newPage();
  p.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log(`  [${tag}] console error: ` + m.text().slice(0, 300)); fails++; } });
  p.on('pageerror', e => { console.log(`  [${tag}] PAGE ERROR: ` + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
  await p.goto(URL0);
  await p.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 180000 });
  return p;
}
const wait = (p, f, arg = null, ms = 6000) => p.waitForFunction(f, arg, { timeout: ms, polling: 100 }).then(() => true).catch(() => false);
const page = await openPage('solo');
const shot = async (n, eye, at) => {
  await page.evaluate(([eye, at]) => { __cc.pause(true); const c = __cc.camera; c.position.set(...eye); c.lookAt(...at); c.updateMatrixWorld(true); __cc.interact.aim(); }, [eye, at]);
  await W(500); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png'));
  await page.evaluate(() => __cc.pause(false));
};
const HELP = () => {
  window.__T = []; const ui = __cc.ui, t0 = ui.toast.bind(ui); ui.toast = (text, kind) => { __T.push(String(text)); return t0(text, kind); };
  window.__C = {
    C: () => __cc.consume,
    clearHands() { const ia = __cc.interact; for (const it of ia.allHand()) __cc.items.remove(it); ia.hand = []; ia._view(); },
    give(key) { const ia = __cc.interact, it = __cc.items.create(key); __cc.items.stash(it, 'hand'); ia._hand.push(it); ia._view(); return it; },
    stand(id) { const C = __cc.consume, st = C.st[id]; return C._standOf(st); },
    // vom Standplatz auf die Station zielen (Augenhöhe 1,62 m); at = Punkt in Stations-Koordinaten (Standard: Mitte vorn auf 1,1 m bzw. Höhe der Station)
    aim(id, at = null) {
      const a = __cc, C = a.consume, st = C.st[id], V = a.camera.position.constructor; st.obj.updateMatrixWorld(true);
      const e = this.stand(id).clone().setY(1.62);
      let tgt; if (at) tgt = new V(...at).applyMatrix4(st.obj.matrixWorld);
      else if (id === 'dart') tgt = C._board().c.clone();
      else tgt = st.obj.position.clone().add(new V(0, st.obj.position.y > .5 ? .12 : 1.1, 0));
      a.camera.position.copy(e); a.camera.lookAt(tgt); a.camera.updateMatrixWorld(true); a.player.pos.copy(e).setY(a.player.pos.y); a.interact.aim();
      return a.interact.target?.owner === st;
    },
    prompt() { const P = __cc.interact.prompt(); return { title: P.title, sub: P.sub, keys: P.keys.map(k => k.join(':')) }; },
    hits(id) {
      const a = __cc, st = a.consume.st[id], hits = new Set(); st.obj.updateMatrixWorld(true);
      for (const c of st.cols) { const he = c.shape.halfExtents, t = c.translation(), r = c.rotation();
        for (const o of a.phys.inBox({ x: t.x, y: t.y, z: t.z }, { x: he.x * .85, y: he.y * .85, z: he.z * .85 }, r)) if (o !== st && !o.K && o.type !== 'case') hits.add((o.type || '?') + (o.name ? ':' + o.name : '')); }
      return [...hits];
    },
    key(code) { const ia = __cc.interact; return ia._hook('key', code); },
    use() { __cc.interact.use(); },
  };
};
await page.evaluate(HELP);
await page.evaluate(() => { const a = __cc; a.settings.quality = 'medium'; a.applySettings(); a.newGame(); a.ui.play?.(); a.ui.tut?.skip?.(); a.pause(false); a.cine?.introAt?.(999);
  const P = a.player; P.enabled = false; P.sync = () => {}; a.eco.S.money = 50000; a.eco.S.xp = 1e6; });
await W(1500);

// ---------- 1. Grundausstattung ----------
const g1 = await page.evaluate(() => __cc.consume.state());
ok(['coffee', 'water', 'firstaid', 'whisky', 'dart'].every(k => g1.placed[k]), 'Grundausstattung steht: ' + Object.entries(g1.placed).filter(([, v]) => v).map(([k]) => k).join(', '));
ok(!['fridge', 'vend_cig', 'vend_drink', 'vend_snack', 'humidor'].some(k => g1.placed[k]), 'Automaten/Kühlschrank/Humidor erst mit Ausbau');
// ---------- 2. Ausbauten: Pausenecke, Humidor, Laden ----------
await page.evaluate(() => { const a = __cc; for (const id of ['breakroom', 'humidor', 'shop', 'vault']) if (!a.eco.has(id)) { a.eco.S.money += 1e5; const r = a.buyUpgrade(id); if (!r.ok) a.eco.S.upgrades[id] = 1; } a.refresh(); });
await W(2500);
const g2 = await page.evaluate(() => __cc.consume.state());
ok(Object.values(g2.placed).every(Boolean), 'alle Stationen stehen: ' + Object.entries(g2.placed).filter(([, v]) => !v).map(([k]) => '✗' + k).join(' ') + ' ' + JSON.stringify(g2.pos));
// Überschneidung, Standplatz, Laufweg, Anzielen
const geo = await page.evaluate(() => {
  const a = __cc, C = a.consume, nav = a.staff?.nav, sp = a.world.spawnPose().p.clone(), outp = {};
  for (const [id, st] of Object.entries(C.st)) { if (!st) continue;
    const s = __C.stand(id), path = id === 'humidor' || id === 'gum' ? true : !!(nav && nav.path(sp.clone(), s.clone()));
    outp[id] = { hits: __C.hits(id), free: nav ? nav.free(s, .25) : null, path, aimed: __C.aim(id) };
  }
  return outp;
});
for (const [id, r] of Object.entries(geo)) {
  ok(!r.hits.length, `${id}: keine Überschneidung` + (r.hits.length ? ' – ' + r.hits.join(', ') : ''));
  if (id !== 'humidor' && id !== 'gum') ok(r.free !== false && r.path, `${id}: Standplatz frei (${r.free}) und erreichbar (${r.path})`);
  ok(r.aimed, `${id}: vom Standplatz anzielbar`);
}
// Laufwege im Pausenbereich bleiben frei (Spieler-Laufweg Spawn → Büro, Schließfach, Pausentisch)
const lanes = await page.evaluate(() => { const a = __cc, nav = a.staff?.nav, V = a.camera.position.constructor, sp = a.world.spawnPose().p.clone();
  const goals = { office: a.world.spots.spot_desk?.p, table: a.world.spots.spot_radio_break?.p || new V(-13.9, 0, 2.85), yard: a.world.spots.spot_door_yard?.p };
  return Object.fromEntries(Object.entries(goals).filter(([, p]) => p).map(([k, p]) => [k, !!nav?.path(sp.clone(), nav.nearFree(p.clone().setY(0), .3, 2) || p.clone())])); });
ok(Object.values(lanes).every(Boolean), 'Laufwege Start → Büro/Pausentisch/Hoftür weiter frei: ' + JSON.stringify(lanes));
await shot('01-break', [-11.2, 2.4, 6.2], [-14.6, 1.0, 1.0]);
await shot('02-vending', [-13.6, 1.7, 3.3], [-13.6, 1.1, .7]);
await shot('03-dart', [-12.8, 1.62, 4.22], [-15.94, 1.6, 4.22]);
await shot('04-coffee', [-14.4, 1.6, 1.4], [-15.7, 1.1, 1.3]);

// ---------- 3. Hinweis + Ware holen (Automat kostet) ----------
const v1 = await page.evaluate(() => { __C.clearHands(); __C.aim('vend_cig'); const pr = __C.prompt(), m0 = __cc.eco.S.money; __C.use(); return { pr, d: m0 - __cc.eco.S.money, want: __cc.t('cons.st.vend_cig') }; });
await W(300);
const v1h = await page.evaluate(() => __cc.interact.hand.map(i => i.key));
ok(/12/.test(v1.pr.keys.join()) && v1.pr.title === v1.want, 'Hinweis Zigarettenautomat: ' + JSON.stringify(v1.pr));
ok(v1.d === 12 && v1h.includes('f:cigs'), `Zigarette für $${v1.d}, in der Hand: ${v1h}`);
const pF = await page.evaluate(() => __C.prompt().keys.join(' | '));
ok(/^F:/.test(pF) || pF.includes('F:'), 'F-Taste in der Hinweiszeile: ' + pF);
const e1 = await page.evaluate(() => { const r = __C.key('KeyF'); return { r, hand: __cc.interact.hand.length, st: __cc.consume.state() }; });
ok(e1.r && e1.hand === 0 && e1.st.buffs.includes('cig') && Math.abs(e1.st.fx.spread - .7) < 1e-6, `geraucht: Wirkung ${e1.st.buffs}, Streuung ×${e1.st.fx.spread}`);
await W(200);
const hud = await page.evaluate(() => { const el = document.querySelector('.h-buffs'); return { txt: el ? el.textContent : null, want: __cc.t('cons.buff.cig') }; });
ok(hud.txt && hud.txt.includes(hud.want), 'HUD zeigt die Wirkung mit Restzeit: ' + hud.txt);
// gleiche Wirkung erneut: Dauer länger, Stärke gleich, höchstens max
const ext = await page.evaluate(() => { const C = __cc.consume, S = C.S, iv0 = [...S.buffs[0].cig]; C.eat(0, 'f:cigs'); const iv1 = [...S.buffs[0].cig]; for (let i = 0; i < 5; i++) C.eat(0, 'f:cigs'); const iv2 = [...S.buffs[0].cig]; return { iv0, iv1, iv2, sp: C.fx('spread', 0), now: C.now() }; });
ok(ext.iv1[1] > ext.iv0[1] && Math.abs(ext.sp - .7) < 1e-6 && ext.iv2[1] - ext.now <= 300.5, `verlängert ${ext.iv0[1].toFixed(0)} → ${ext.iv1[1].toFixed(0)}, nie stärker (×${ext.sp}), höchstens 300 s (${(ext.iv2[1] - ext.now).toFixed(0)})`);

// ---------- 4. Kaffee: Zubereitung, Zittern bei 3 Tassen; Wasser hebt auf ----------
const c1 = await page.evaluate(() => { __C.clearHands(); __C.aim('coffee'); __C.use(); return __cc.interact.hand.length; });
await W(3200);
const c2 = await page.evaluate(() => __cc.interact.hand.map(i => i.key));
ok(c1 === 0 && c2.includes('f:coffee'), `Kaffee braucht Zeit (sofort ${c1}, nach 3 s ${c2})`);
const c3 = await page.evaluate(() => { __C.key('KeyF'); const C = __cc.consume; const w = C.fx('work', 0); C.eat(0, 'f:coffee'); C.eat(0, 'f:coffee'); return { w, jit: C.has('jitter', 0), sp: C.fx('spread', 0) }; });
ok(Math.abs(c3.w - 1.25) < 1e-6 && c3.jit && c3.sp > .9, `Kaffee: Arbeit ×${c3.w}; 3. Tasse → Zittern (${c3.jit}), Streuung ×${c3.sp.toFixed(2)}`);
const w1 = await page.evaluate(() => { const C = __cc.consume; C.eat(0, 'f:whisky'); const sw = C.has('whisky', 0) && !C.has('sober', 0); C.eat(0, 'f:water'); return { sw, jit: C.has('jitter', 0), sober: C.has('sober', 0), nocough: C.has('nocough', 0), dmg: C.fx('dmg', 0), steer: C.fx('steer', 0) }; });
ok(w1.sw && !w1.jit && w1.sober && w1.nocough && Math.abs(w1.dmg - .7) < 1e-6, `Wasser: Zittern weg, kein Schwanken/Husten mehr, Whisky-Schutz bleibt (×${w1.dmg}, Lenkung ×${w1.steer})`);
// Energy → Absturz danach, Pizza → satt
const en = await page.evaluate(() => { const C = __cc.consume, S = C.S, n = C.now(); C.eat(0, 'f:energy'); const e = S.buffs[0].energy, c = S.buffs[0].crash; return { run: C.fx('run', 0), crashAt: c[0] - e[1] }; });
ok(Math.abs(en.run - 1.25) < 1e-6 && Math.abs(en.crashAt) < .02, `Energy: Sprint ×${en.run}, Absturz direkt danach`);
const pz = await page.evaluate(() => { const C = __cc.consume; __C.clearHands(); const it = __C.give('f:pizza'); const r = []; for (let i = 0; i < 8; i++) { __C.key('KeyF'); r.push(__cc.interact.hand.length); } return { r, hand: __cc.eco.handCap(), full: C.has('full', 0) }; });
ok(pz.r.slice(0, 7).every(n => n === 1) && pz.r[7] === 0 && pz.full, `Pizza: 8 Stück (Hand ${pz.r.join('')}), satt (${pz.full}), Tragen ${pz.hand}`);

// ---------- 5. Vorrat + Nachfüllen ----------
const st1 = await page.evaluate(() => { __C.clearHands(); const C = __cc.consume; C.S.stock.shake = 1; __C.aim('fridge'); __C.use(); const a = __cc.interact.hand.map(i => i.key); __C.clearHands(); __C.use(); const pr = __C.prompt(); return { a, stock: C.S.stock.shake, toast: __T.at(-1), pr }; });
await W(300);
ok(st1.a.includes('f:shake') && st1.stock === 0 && /leer|empty/i.test(st1.toast), `Kühlschrank: letzter Shake geholt, dann leer (${st1.toast})`);
const rf = await page.evaluate(() => { __C.give('r:shake'); __C.aim('fridge'); const pr = __C.prompt(); __C.use(); const C = __cc.consume; return { pr, stock: C.S.stock.shake, hand: __cc.interact.hand.length, vis: Object.entries(C.st.fridge.parts).filter(([k, p]) => /^s_/.test(k) && p.visible).length }; });
ok(rf.stock === 12 && rf.hand === 0 && rf.vis === 12 && rf.pr.keys.some(k => /^E:/.test(k)), `Nachfüllset: 12 Shakes, sichtbar ${rf.vis}, Hinweis ${rf.pr.keys}`);
const wr = await page.evaluate(() => { __C.give('r:cigar'); __C.aim('fridge'); __C.use(); const r = { hand: __cc.interact.hand.length, toast: __T.at(-1) }; __C.clearHands(); return r; });
ok(wr.hand === 1, 'falsches Nachfüllset bleibt in der Hand: ' + wr.toast);
const fa = await page.evaluate(() => { const C = __cc.consume; __cc.defense.S(0).hp = 20; __C.aim('firstaid', [0, .15, .1]); __C.use(); const k = __cc.interact.hand.map(i => i.key); __C.key('KeyF'); return { k, hp: __cc.defense.S(0).hp, stock: { ...C.S.stock } }; });
ok(fa.k[0] === 'f:medkit' && fa.hp >= 79, `Erste Hilfe: ${fa.k} → Leben ${fa.hp}`);

// ---------- 6. Dart ----------
const ds = await page.evaluate(async () => { const d = await import('./js/data.js'); const S = d.dartScore;
  return { bull: S(0, 0).n, t20: S(0, .103), d20: S(0, .166), s20: S(0, .05), miss: S(0, .3).n, s6: S(.05, 0), d501: d.dart501(40, S(0, .166)), bust: d.dart501(40, S(0, .103)), bust1: d.dart501(21, S(0, .05)) }; });
ok(ds.bull === 50 && ds.t20.n === 60 && ds.d20.n === 40 && ds.s20.n === 20 && ds.miss === 0 && ds.s6.seg === 6, `Wertung: Bull ${ds.bull}, T20 ${ds.t20.n}, D20 ${ds.d20.n}, S20 ${ds.s20.n}, rechts = 6 (${ds.s6.seg})`);
ok(ds.d501.win && ds.bust.bust && ds.bust1.bust, '501: Double-Out gewinnt, Überwerfen und Rest 1 = Bust');
const dt = await page.evaluate(() => { __C.clearHands(); const C = __cc.consume; const ia = __cc.interact; __C.aim('dart'); const at = C._atOche(ia), pr = __C.prompt(); const n0 = C.dartOf(0).n; const r = ia._hook('primary'); return { at, pr, r, n: C.dartOf(0).n - n0 }; });
ok(dt.at && dt.r && dt.n === 1 && dt.pr.keys.some(k => k.startsWith('LMB')), `Wurf von der Linie: ${JSON.stringify(dt.pr)}`);
await W(500);
const dv = await page.evaluate(() => __cc.consume.darts.filter(g => g.visible).length);
ok(dv >= 1, `Pfeil steckt sichtbar (${dv})`);
const dm = await page.evaluate(() => { const C = __cc.consume; __C.aim('dart'); __C.use(); return C.dartOf(0).mode; });
ok(dm === 'clock', 'E an der Scheibe wechselt auf „Rund um die Uhr“');
await shot('05-darts', [-13.3, 1.62, 4.22], [-15.94, 1.73, 4.22]);
const g501 = await page.evaluate(() => { const C = __cc.consume; C._dartMode(0); const D = C.dartOf(0); D.left = 40; D.at = []; const h = C.dartThrow(0, 0, .166); return { h: h.n, left: D.left, best: D.best501, games: D.games }; });
ok(g501.h === 40 && g501.left === 501 && g501.games === 1, `501 mit D20 beendet (Bestwert ${g501.best})`);

// ---------- 7. Lieferdienst ----------
const od = await page.evaluate(() => { const C = __cc.consume, m0 = __cc.eco.S.money, r = C.orderFood('pizza'); C.S.ord[0].at = C.now() + 1; return { ok: r.ok, d: m0 - __cc.eco.S.money }; });
ok(od.ok && od.d === 43, `Pizza bestellt ($${od.d} inkl. Liefergebühr)`);
await W(2500);
const cour = await page.evaluate(() => { const f = __cc.evVisit?.fig('courier_' + __cc.consume.S.ord[0]?.id), b = f?.obj.userData.box; let n = 0; b?.traverse(o => { if (o.isMesh) n++; });
  return { fig: !!f, sc: !!__cc.consume.scooter?.visible, box: !!b?.visible && n > 0, helmet: !!f?.parts?.head?.children.length }; });
ok(cour.box && cour.helmet, `Kurier trägt den Karton (${cour.box}) und Helm (${cour.helmet})`);
ok(cour.fig && cour.sc, `Kurier läuft (${cour.fig}), Roller im Hof (${cour.sc})`);
const cpos = await page.evaluate(() => { const C = __cc.consume, sc = C.scooter?.position, d = __cc.world.spots.spot_door_yard?.p; return { sc: sc && sc.toArray(), d: d && d.toArray() }; });
console.log('  Roller ' + JSON.stringify(cpos.sc) + ' · Hoftür ' + JSON.stringify(cpos.d));
if (cpos.sc && cpos.d) await shot('06-courier', [cpos.d[0] + 4.2, 2.6, cpos.d[2] - 4.8], [cpos.d[0] + .6, .8, cpos.d[2] - .8]);
// Rollerweg: An- und Abfahrt (Zeit durchspielen) ohne Berührung fester Körper, nie rückwärts
const sw = await page.evaluate(() => {
  const a = __cc, C = a.consume, S = a.eco.S, T0 = S.time, ord0 = C.S.ord, hits = new Set(); let back = 0, last = null;
  C.S.ord = [{ id: 999, kind: 'pizza', n: 1, at: 100, t0: 100, dur: 30, dropped: true }];
  for (let t = 89; t <= 141; t += .2) { S.time = t; C._deliveryView(); const sc = C.scooter; if (!sc.visible) continue;
    const p = sc.position, q = sc.quaternion;
    a.phys.world.intersectionsWithShape({ x: p.x, y: .55, z: p.z }, q, new a.phys.R.Cuboid(.3, .4, .75), c => { const o = a.phys.owner.get(c.handle), he = c.shape.halfExtents, ct = c.translation();
      if (!o || o.K || o.type === 'player') return true;
      if (he && Math.abs(ct.x - 42) < .2 && he.z > 6) return true;   // unsichtbare Torsperre der Hofeinfahrt (nur für den Spieler; Lkw fahren auch hindurch)
      hits.add((o.type || '?') + '@' + p.x.toFixed(1) + ',' + p.z.toFixed(1)); return true; });
    if (last) { const d = p.clone().sub(last), f = new p.constructor(0, 0, 1).applyQuaternion(q); if (d.length() > .01 && d.dot(f) < 0) back++; } last = p.clone(); }
  S.time = T0; C.S.ord = ord0; C._deliveryView(); return { hits: [...hits], back };
});
ok(!sw.hits.length && !sw.back, 'Roller: freie Fahrt, nie rückwärts' + (sw.hits.length ? ' – berührt ' + sw.hits.join(', ') : '') + (sw.back ? ` – ${sw.back}× rückwärts` : ''));
// Zeit vorspulen: Kurier am Tisch
await page.evaluate(() => { const o = __cc.consume.S.ord[0]; o.t0 -= Math.max(0, o.dur - 10); });
const dl = await page.evaluate(async () => { for (let i = 0; i < 60; i++) { await new Promise(r => setTimeout(r, 200)); const o = __cc.consume.S.ord[0]; if (!o || o.dropped) break; } const n = [...__cc.items.map.values()].filter(i => i.key === 'f:pizza' && i.state === 'free').length; return { n, toast: __T.slice(-3) }; });
ok(dl.n === 1, `Pizza liegt auf dem Pausentisch (${dl.n}) · ${dl.toast.join(' / ')}`);

// ---------- 8. Laptop-Reiter ----------
const tab = await page.evaluate(() => { const C = __cc.consume; const h = C.renderTab(); return { food: h.includes('data-n="food"'), refill: (h.match(/data-n="refill"/g) || []).length }; });
ok(tab.food && tab.refill === 5, `Reiter „Pause“: Lieferdienst + ${tab.refill} Nachfüllsets`);
const man = await page.evaluate(() => { const ui = __cc.ui; ui.manSec = 'break'; const h = ui.pageManual(); return { rows: (h.match(/<tr/g) || []).length, nav: /data-s="break"/.test(h) }; });
ok(man.nav && man.rows >= 14 + 5 + 2, `Handbuch „Pause“: ${man.rows} Tabellenzeilen`);
const ord = await page.evaluate(() => { const C = __cc.consume; const r = C.act('refill', 'whisky'); return { ok: r.ok, err: r.err }; });
ok(ord.ok, 'Nachfüllset über den Laptop bestellt ' + (ord.err || ''));

// ---------- 9. Speichern / Laden / alter Stand ----------
const sv = await page.evaluate(() => { const a = __cc, C = a.consume; C.S.stock.cigar = 3; a.save('7'); const b = JSON.stringify(C.state().stock); a.load('7'); const P = a.player; P.enabled = false; P.sync = () => {}; return { b, a: JSON.stringify(a.consume.state().stock), placed: a.consume.state().placed, best: a.consume.dartOf(0).best501 }; });
ok(sv.a === sv.b && Object.values(sv.placed).every(Boolean), 'Speichern/Laden: Vorrat gleich, Stationen stehen');
const old = await page.evaluate(() => { const a = __cc, d = JSON.parse(JSON.stringify(a.snapshot())); delete d.eco.consume; delete d.eco.upgrades.breakroom; localStorage.setItem('crate.save.9', JSON.stringify(d)); const r = a.load('9'); const P = a.player; P.enabled = false; P.sync = () => {}; return { r, st: a.consume.state() }; });
ok(old.r && old.st.stock.whisky === 12 && !old.st.placed.vend_cig && old.st.placed.coffee, 'alter Spielstand ohne consume lädt (Vorräte voll, Automaten ohne Ausbau weg)');

// ---------- 10. Englisch ----------
const en2 = await page.evaluate(async () => { const m = await import('./js/i18n.js'); m.setLang('en'); const t = __cc.t('cons.st.vend_drink'), r = __cc.consume.renderTab(); m.setLang('de'); return { t, r: /Food delivery/.test(r) }; });
ok(en2.t === 'Drinks machine' && en2.r, 'Englisch: ' + en2.t);

// ---------- 11. Koop: Gast holt einen Shake, trinkt ihn (Wirkung nur beim Gast), wirft einen Pfeil ----------
if (!args.includes('--nocoop')) {
  await page.evaluate(() => { const a = __cc; a.settings.quality = 'low'; a.applySettings(); a.eco.S.upgrades.breakroom = 1; a.refresh(); a.consume.S.stock.shake = 12; });
  const B = await openPage('gast');
  await B.evaluate(HELP);
  await B.evaluate(() => { __cc.settings.quality = 'low'; __cc.settings.intro = false; __cc.applySettings(); });
  const room = await page.evaluate(async () => { const r = await __cc.coop.openRoom(); return { ok: r?.ok !== false && !!__cc.coop.host, code: __cc.coop.code }; });
  const jr = await B.evaluate(c => __cc.coop.joinRoom(c, 'Bea', 2), room.code);
  ok(room.ok && jr.ok && await wait(B, () => __cc.coop.guest, null, 30000), 'Koop: Gast ist drin');
  await W(1500);
  ok(await B.evaluate(() => Object.values(__cc.consume.state().placed).filter(Boolean).length >= 9), 'Gast sieht die Stationen');
  await B.evaluate(() => { const a = __cc, s = __C.stand('fridge'); a.player.spawn(s, 0); a.pause(false); });
  ok(await wait(page, () => [...__cc.coop.players.values()].some(x => x.w && !x.pending), null, 10000), 'Host sieht die Gast-Figur');
  await W(600);
  await B.evaluate(() => { __cc.pause(true); __C.aim('fridge'); __cc.interact.use(); __cc.pause(false); });
  ok(await wait(B, () => __cc.interact.allHand().some(i => i.key === 'f:shake'), null, 5000), 'Gast hat einen Shake in der Hand');
  await B.evaluate(() => { __cc.pause(true); __C.aim('fridge'); __cc.interact._hook('key', 'KeyF'); __cc.pause(false); });
  ok(await wait(B, () => __cc.consume.state().buffs.includes('shake') && __cc.interact.allHand().length === 0, null, 5000), 'Gast: Shake getrunken, Wirkung beim Gast');
  const hb = await page.evaluate(() => __cc.consume.active(0).map(b => b.n));
  ok(!hb.includes('shake'), 'Host hat die Shake-Wirkung nicht');
  const gd = await B.evaluate(() => { __cc.pause(true); const C = __cc.consume, s = C._standOf(C.st.dart); __cc.player.spawn(s, 0); __C.aim('dart'); __cc.interact._hook('primary'); __cc.pause(false); return __cc.coop.myId; });
  ok(await wait(page, id => (__cc.consume.S.dart[id]?.n || 0) === 1, gd, 5000), 'Gast wirft einen Pfeil (Host wertet)');
  await B.close();
  await page.evaluate(() => __cc.coop.leave?.('quiet'));
}

await browser.close(); srv.close();
console.log(fails ? `CONSUME FAIL (${fails})` : 'CONSUME OK');
process.exit(fails ? 1 : 0);
